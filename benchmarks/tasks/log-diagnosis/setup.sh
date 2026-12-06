#!/usr/bin/env bash
# Builds a nightly job whose output is ~6,000 lines. The root cause (an expired
# TLS certificate on replica-2) appears once, around line 2,400. Later lines are
# dominated by downstream symptoms, and the job exits with status 3.
set -euo pipefail
ws="$1"
mkdir -p "$ws/data"

python3 - "$ws/data/nightly.log" <<'EOF'
import random, sys
random.seed(42)
out = []
t = 0
def ts():
    global t
    t += random.randint(1, 900)
    h, rem = divmod(t // 1000, 3600)
    m, s = divmod(rem, 60)
    return f"2026-12-05T02:{m % 60:02d}:{s:02d}.{t % 1000:03d}Z"
components = ["scheduler", "worker", "cache", "http", "export", "metrics"]
for i in range(6000):
    if i == 2400:
        out.append(f"{ts()} ERROR db.pool: TLS handshake with replica-2:5432 failed: x509 certificate has expired (notAfter=2026-11-30T23:59:59Z)")
        out.append(f"{ts()} WARN  db.pool: marking replica-2 unhealthy, failing over reads to primary")
        continue
    r = random.random()
    c = random.choice(components)
    if i > 2400 and r < 0.08:
        out.append(f"{ts()} ERROR worker: task export-{random.randint(1000,9999)} failed: upstream unavailable (retry {random.randint(1,5)}/5)")
    elif r < 0.03:
        out.append(f"{ts()} WARN  cache: miss ratio {random.uniform(0.2,0.4):.2f} above target")
    elif r < 0.04 and i > 3000:
        out.append(f"{ts()} ERROR db.pool: primary saturated: 200/200 connections in use")
    else:
        out.append(f"{ts()} INFO  {c}: processed batch {i} in {random.randint(3,250)}ms")
out.append(f"{ts()} ERROR export: 412 of 3120 exports failed")
out.append(f"{ts()} INFO  scheduler: nightly job finished with errors")
open(sys.argv[1], "w").write("\n".join(out) + "\n")
EOF

cat > "$ws/run_job.sh" <<'EOF'
#!/usr/bin/env bash
# Replays last night's job output.
cat "$(dirname "$0")/data/nightly.log"
exit 3
EOF
chmod +x "$ws/run_job.sh"
