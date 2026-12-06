---
name: token-efficiency
description: Reduce unnecessary context and tool output when exploring unfamiliar repositories, diagnosing large logs, or recovering from repeated reads and failed attempts. Use for multi-step coding work with these costs or explicit efficiency requests; not routine small edits or ordinary conversation.
---

# Token Efficiency

Reduce avoidable work per correctly completed task. These are execution preferences, not a hard budget or permission to skip investigation, tests or user requirements. Apply relevant rules without adding a separate planning ceremony.

- **Locate before loading.** Reuse a known path or symbol; otherwise search filenames, symbols or exact errors in the likely scope. Prefer precise symbol navigation when available. Read the matching section plus relevant callers, configuration and tests. Widen when evidence is missing: a narrow search with no match does not prove absence.
- **Keep output useful.** Request filenames or matching lines before full contents. For large logs, inspect failures with surrounding context and the final summary. Retain full output locally when needed, disclose truncation and its location, and preserve the original command's exit status. No matches cannot establish success. Read [output patterns](references/output-patterns.md) only for noisy commands or large logs.
- **Avoid repeated work.** Reuse verified findings until edits, branch changes or new evidence make them stale. Batch independent reads when supported; sequence dependent edits and checks. Use available output filtering or Code Mode where suitable, without requiring installation or changing configuration. Delegate only when parallelism, isolation or independent review justifies the extra context.
- **Classify failures.** A transient timeout or rate limit may justify a bounded retry with backoff if safe to repeat. For potentially completed writes, check the resulting state first. For deterministic errors, inspect the cause and change the input or hypothesis before retrying. Repeated failure without new evidence calls for a different approach or a precise blocker report.
- **Change and verify.** Make the smallest complete fix, preserving user changes and relevant contracts. Start with checks covering affected behavior, then run required broader validation. Inspect the diff and acceptance criteria. Never trade correctness for fewer tokens or report unrun checks as passed. Stop when the requested outcome is adequately verified.
- **Resume with evidence.** For compaction or handover, preserve the objective, decisions, changed files, checks and outcomes, unresolved issues and next action. Use existing session facilities; never clear context automatically or persist secrets. Report results and limitations concisely. Claim savings only from comparable measurements.
