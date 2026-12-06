#!/usr/bin/env python3
"""Helpers for benchmarks/run.sh: parse stream-json runs and summarise results.

  bench.py header
  bench.py answer  RUN.jsonl
  bench.py row     RUN.jsonl RUN_ID TASK COND REP PASSED
  bench.py summary results.csv
"""
import csv
import json
import statistics
import sys

FIELDS = [
    "run_id", "task", "condition", "rep", "passed", "is_error", "skill_loaded",
    "input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens",
    "output_tokens", "total_cost_usd", "num_turns", "duration_ms",
]
TOKEN_FIELDS = ["input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"]
SKILL_MARKER = "Locate before loading"


def events(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def last_result(path):
    result = None
    for ev in events(path):
        if ev.get("type") == "result":
            result = ev
    return result


def skill_loaded(path):
    plugin = False
    body = False
    for ev in events(path):
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            plugin = any(p.get("name") == "token-efficiency" for p in ev.get("plugins") or [])
        elif ev.get("type") != "result" and SKILL_MARKER in json.dumps(ev):
            body = True
    return int(plugin and body)


def cmd_header():
    csv.writer(sys.stdout).writerow(FIELDS)


def cmd_answer(path):
    res = last_result(path) or {}
    sys.stdout.write(str(res.get("result") or ""))


def cmd_row(path, run_id, task, cond, rep, passed):
    res = last_result(path) or {}
    usage = res.get("usage") or {}
    row = {
        "run_id": run_id, "task": task, "condition": cond, "rep": rep,
        "passed": passed,
        # A run with no result event (crash, budget cap) counts as an error.
        "is_error": int(bool(res.get("is_error", True))),
        "skill_loaded": skill_loaded(path),
        "total_cost_usd": res.get("total_cost_usd", ""),
        "num_turns": res.get("num_turns", ""),
        "duration_ms": res.get("duration_ms", ""),
    }
    for f in TOKEN_FIELDS:
        row[f] = usage.get(f, "")
    csv.DictWriter(sys.stdout, FIELDS).writerow(row)


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def med(rows, field):
    vals = [num(r[field]) for r in rows]
    vals = [v for v in vals if v is not None]
    if not vals:
        return "-"
    m = statistics.median(vals)
    lo, hi = min(vals), max(vals)
    fmt = (lambda x: f"{x:.3f}") if field == "total_cost_usd" else (lambda x: f"{x:,.0f}")
    return f"{fmt(m)} ({fmt(lo)}–{fmt(hi)})"


def cmd_summary(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        print("No runs recorded.")
        return
    groups = {}
    for r in rows:
        groups.setdefault((r["task"], r["condition"]), []).append(r)

    print("| Task | Cond | Passed | Skill loaded | Input | Cache write | Cache read | Output | Cost USD | Turns | Cost / accepted |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for (task, cond), rs in sorted(groups.items()):
        passed = sum(int(r["passed"]) for r in rs)
        loaded = sum(int(r["skill_loaded"]) for r in rs)
        total_cost = sum(num(r["total_cost_usd"]) or 0 for r in rs)
        per_ok = f"{total_cost / passed:.3f}" if passed else "undefined"
        print(
            f"| {task} | {cond} | {passed}/{len(rs)} | {loaded}/{len(rs)} | "
            + " | ".join(med(rs, f) for f in TOKEN_FIELDS)
            + f" | {med(rs, 'total_cost_usd')} | {med(rs, 'num_turns')} | {per_ok} |"
        )
    print()
    print("Medians with (min–max). Cost / accepted = total cost of all runs, failed ones included, "
          "divided by passed runs. Cache categories are reported separately and not summed.")
    bad = [r for r in rows if r["condition"] == "B" and r["skill_loaded"] != "1"]
    if bad:
        print(f"\nWarning: {len(bad)} condition-B run(s) show no sign the skill loaded; check their .jsonl files.")


def main(argv):
    if not argv:
        sys.exit(__doc__)
    cmd, args = argv[0], argv[1:]
    {"header": cmd_header, "answer": cmd_answer, "row": cmd_row, "summary": cmd_summary}[cmd](*args)


if __name__ == "__main__":
    main(sys.argv[1:])
