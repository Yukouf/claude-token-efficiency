# Benchmark methodology

## Pilot harness

`benchmarks/run.sh` runs the A/B pilot (no skill vs. skill, Code Mode off) on three frozen tasks:

| Task | What it checks | Acceptance |
|---|---|---|
| `log-diagnosis` | ~6,000-line job output, root cause planted at line ~2,400, exit status 3 | Answer names the expired certificate and status 3; no file modified |
| `localized-bug` | Percent discount bug in a small package; existing tests do not cover it | Hidden tests outside the workspace pass; existing tests pass; only `shop/` edited |
| `small-edit` | One known constant to change, to detect skill overhead | Exactly one line of `config.py` changed |

```bash
export ANTHROPIC_API_KEY=...          # --bare mode does not use subscription login
benchmarks/run.sh -n 3 -m sonnet      # 3 tasks × 2 conditions × 3 reps = 18 runs
benchmarks/run.sh -t log-diagnosis    # a single task
```

Each run uses a fresh copy of the fixture, `--bare` (no CLAUDE.md, hooks, global skills or memory), the same model, tools (`Bash,Read,Edit,Write`), permission mode (`acceptEdits`) and budget cap (`-b`, default 2 USD). Condition B adds `--plugin-dir plugins/token-efficiency` and starts the prompt with `/token-efficiency:token-efficiency`. Run order is shuffled. Results land in `benchmarks/results/<timestamp>/`: `config.txt`, `results.csv`, `summary.md`, and per run the stream-json transcript, final answer, diff and check output. The `skill_loaded` column confirms from the transcript that condition B actually loaded the skill body.

The pilot covers three of the tasks below. Extend it before generalizing.

Compare baseline Claude Code and the current skill on identical clean repository snapshots. Pin CLI version, model, effort, permissions, tools, task prompts, dependencies and repository commit; record the skill commit too. Optionally add v2.0 as a regression comparison. Randomize run order and repeat each task at least three times per condition for a pilot; increase repetitions before generalizing. Use fresh sessions and record cache state, disclosing when it cannot be controlled.

## Isolate the skill's contribution

Where Code Mode is supported, compare four conditions:

| Condition | Skill | Code Mode |
|---|---|---|
| A | Absent | Off |
| B | Current | Off |
| C | Absent | On |
| D | Current | On |

Compare B with A and D with C. If Code Mode is unavailable, run only A/B and disclose that limitation. Use isolated configurations, not the user's normal environment. Baseline sessions must not load this skill through discovery, global instructions or history. Invoke it explicitly in skill conditions and record that it loaded. Include invocation and reference-loading overhead in costs; evaluate automatic triggering separately.

## Tasks

- Fix a localized bug.
- Explore an unfamiliar repository and identify a specific implementation.
- Refactor across several files.
- Diagnose a large log.
- Implement a feature with acceptance tests.
- Make a small known-file edit to detect overhead on unsuitable tasks.
- Recover from a simulated transient read failure without repeating deterministic failures or duplicating a write.

Freeze task prompts, fixtures and acceptance checks before running either condition. For log diagnosis, include a planted cause outside the final lines and a nonzero producer exit status; both must be identified. For code changes, check behavior with acceptance tests kept outside the agent's editable workspace. Use local simulated services for retry scenarios, never production systems. Keep the same time/tool limits; timeouts and incomplete validation are failures.

## Measurements

Record model and CLI version, input tokens, cache creation tokens, cache read tokens, output tokens, estimated API cost where available, elapsed time, tool calls, retries, test outcomes and acceptance criteria. Report cache categories separately; raw token totals are not equivalent to subscription quota usage.

Report completion rates first, then median and range by task and condition. Treat failed or incomplete tasks as failures, not savings. Review diffs for unintended edits and security regressions. For matched successful runs, report cost differences and the number of failed pairs excluded. Also report total cost divided by accepted completions, including failed-run costs; this ratio is undefined with zero successes. Include delegated work and retries. Do not double-count cache tokens when a provider's input total already includes them. Publish sanitized raw measurements, fixtures and configuration.

## Current evidence

The skill has not been benchmarked against Claude Code yet. The pilot harness exists and has only been tested with a stub CLI. Static format checks and command examples do not demonstrate savings, improved task quality or reliable automatic triggering. No measured quota reduction or runtime improvement is claimed.
