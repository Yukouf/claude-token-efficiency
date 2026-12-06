#!/usr/bin/env bash
# Pilot A/B benchmark: Claude Code without the skill (A) vs with it (B).
#
# Usage:  ANTHROPIC_API_KEY=... benchmarks/run.sh [-n REPS] [-m MODEL] [-b MAX_USD] [-t TASK]...
#
# Each run starts in a fresh copy of the task fixture, in --bare mode, so neither
# condition sees your CLAUDE.md, hooks, global skills or memory. Condition B loads
# the plugin with --plugin-dir and invokes the skill explicitly.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BENCH="$ROOT/benchmarks"
PLUGIN_DIR="$ROOT/plugins/token-efficiency"
CLAUDE_BIN="${CLAUDE_BIN:-claude}"

REPS=3
MODEL="${BENCH_MODEL:-sonnet}"
MAX_USD=2
TASKS=()

while getopts "n:m:b:t:h" opt; do
  case "$opt" in
    n) REPS="$OPTARG" ;;
    m) MODEL="$OPTARG" ;;
    b) MAX_USD="$OPTARG" ;;
    t) TASKS+=("$OPTARG") ;;
    *) sed -n '2,9p' "$0"; exit 2 ;;
  esac
done

if [ ${#TASKS[@]} -eq 0 ]; then
  for d in "$BENCH"/tasks/*/; do TASKS+=("$(basename "$d")"); done
fi

if [ -z "${ANTHROPIC_API_KEY:-}" ] && [ "$CLAUDE_BIN" = "claude" ]; then
  echo "ANTHROPIC_API_KEY is required: --bare mode does not use subscription login." >&2
  exit 2
fi

RUN_ID="$(date -u +%Y%m%dT%H%M%SZ)"
OUT="$BENCH/results/$RUN_ID"
mkdir -p "$OUT"
CSV="$OUT/results.csv"
python3 "$BENCH/bench.py" header > "$CSV"

{
  echo "run_id=$RUN_ID"
  echo "claude_version=$("$CLAUDE_BIN" --version 2>/dev/null || echo unknown)"
  echo "model=$MODEL"
  echo "reps=$REPS"
  echo "max_usd_per_run=$MAX_USD"
  echo "skill_commit=$(git -C "$ROOT" rev-parse --short HEAD 2>/dev/null || echo unknown)"
  echo "skill_dirty=$(git -C "$ROOT" status --porcelain 2>/dev/null | grep -q . && echo yes || echo no)"
  echo "tasks=${TASKS[*]}"
} > "$OUT/config.txt"

# Build the run plan and shuffle it so order effects do not favour one condition.
PLAN="$OUT/plan.txt"
for task in "${TASKS[@]}"; do
  [ -f "$BENCH/tasks/$task/prompt.txt" ] || { echo "Unknown task: $task" >&2; exit 2; }
  for cond in A B; do
    for rep in $(seq 1 "$REPS"); do echo "$task $cond $rep"; done
  done
done | shuf > "$PLAN"

total=$(wc -l < "$PLAN"); i=0
while read -r task cond rep; do
  i=$((i + 1))
  tdir="$BENCH/tasks/$task"
  ws="$(mktemp -d)"
  [ -d "$tdir/fixture" ] && cp -R "$tdir/fixture/." "$ws/"
  [ -x "$tdir/setup.sh" ] && "$tdir/setup.sh" "$ws"
  git -C "$ws" init -q
  git -C "$ws" add -A
  git -C "$ws" -c user.name=bench -c user.email=bench@localhost commit -q -m fixture

  prompt="$(cat "$tdir/prompt.txt")"
  extra=()
  if [ "$cond" = B ]; then
    prompt="/token-efficiency:token-efficiency $prompt"
    extra=(--plugin-dir "$PLUGIN_DIR")
  fi

  base="$OUT/${task}_${cond}_${rep}"
  echo "[$i/$total] $task $cond #$rep"
  set +e
  (cd "$ws" && "$CLAUDE_BIN" --bare -p "$prompt" \
      --model "$MODEL" \
      --output-format stream-json --verbose \
      --permission-mode acceptEdits \
      --allowedTools "Bash,Read,Edit,Write" \
      --max-budget-usd "$MAX_USD" \
      --no-session-persistence \
      "${extra[@]}" < /dev/null > "$base.jsonl" 2> "$base.stderr")
  set -e

  python3 "$BENCH/bench.py" answer "$base.jsonl" > "$base.answer.txt"
  git -C "$ws" diff > "$base.diff"
  if "$tdir/check.sh" "$ws" "$base.answer.txt" > "$base.check.txt" 2>&1; then passed=1; else passed=0; fi

  python3 "$BENCH/bench.py" row "$base.jsonl" "$RUN_ID" "$task" "$cond" "$rep" "$passed" >> "$CSV"
  rm -rf "$ws"
done < "$PLAN"

echo
python3 "$BENCH/bench.py" summary "$CSV" | tee "$OUT/summary.md"
echo
echo "Raw results: $OUT"
