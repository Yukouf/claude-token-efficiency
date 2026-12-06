# Targeted reads and bounded output

Use available tools. These ripgrep examples are choices for noisy work, not a checklist for every task. Choose directories that exist in the actual repository.

## Search before reading

- Candidate filenames: `rg --files -g '*auth*' src tests`.
- Files containing a symbol: `rg -l -F 'validateToken' src tests`.
- Matching lines and context: `rg -n -C 6 -F 'validateToken' src/auth`.
- Precise language-server navigation may beat text search. Follow relevant callers and tests before deciding the change is local.

Ripgrep normally respects ignore rules and skips hidden files. Widen deliberately when configuration or generated code is relevant. Its exit code 1 means no match; 2 indicates an error. Neither establishes that the investigated application works.

## Logs and test output

1. Use the tool's full-output artifact, or capture stdout and stderr together to a local file permitted by the project. Avoid overwriting existing logs. Keep sensitive output local and out of commits.
2. Save the producer's exit status immediately, before filtering: `$?` after the command in POSIX shells, or `$LASTEXITCODE` after a native executable in PowerShell. A filter's status is not the producer's status. PowerShell cmdlet exceptions need their own error handling.
3. Inspect the final summary and failure context, for example `rg -n -i -C 4 'error|failed|exception|traceback' path/to/run.log`. Adapt terms to the producer; this is not an exhaustive error detector. Narrow large results by failing test, timestamp or component.
4. Report producer status, relevant findings, truncation and full-log location. Read the relevant full trace if the excerpt omits the cause. Never infer success from an empty filter result.

Do not rerun an expensive or mutating command just to shorten its display. Filter its existing artifact. A pipeline ending in `head`, `tail`, or a search command can hide the original status or terminate the producer early; capturing first avoids that ambiguity.

## Retry and freshness examples

- Temporary read-only service failure: respect the retry delay and make a bounded retry if appropriate.
- Timed-out create request: check whether the object exists before retrying; the first request may have succeeded.
- Same failing assertion: inspect the failure and implementation before another test run.
- File changed since inspection: refresh the affected portion. Branch changed: revalidate prior assumptions before relying on them.

## Native facilities

Claude Code already manages caching and compaction. Code Mode can filter or combine tool calls when available and suitable; it is optional. This skill does not enable it, alter model effort, install hooks, change permissions or guarantee a quota reduction. Configuration changes require authorization from the user's task.
