# Benchmark methodology

Compare baseline Claude Code, v1 (if available), and v2 on identical clean repository snapshots. Keep model, effort, permissions, tools, task prompts and environment fixed. Randomize run order and repeat each task at least three times per condition; use fresh sessions and record cache state.

## Tasks

- Fix a localized bug.
- Explore an unfamiliar repository and identify a specific implementation.
- Refactor across several files.
- Diagnose a large log.
- Implement a feature with acceptance tests.

## Measurements

Record model and CLI version, input tokens, cache creation tokens, cache read tokens, output tokens, estimated API cost where available, elapsed time, tool calls, retries, test outcomes and acceptance criteria. Report cache categories separately; raw token totals are not equivalent to subscription quota usage.

Report median and range by task and condition. Treat a failed or incomplete task as a failure, not a token saving. Review diffs for unintended edits and security regressions. Use matched successful tasks for cost comparisons and disclose failure rates separately.

## Current evidence

The skill has not been benchmarked against Claude Code. No measured quota reduction or runtime improvement is claimed.
