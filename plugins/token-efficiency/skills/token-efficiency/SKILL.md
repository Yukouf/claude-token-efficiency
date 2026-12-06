---
name: token-efficiency
description: Reduce wasted context and tool output when exploring unfamiliar repositories, diagnosing large logs, or recovering from repeated reads and failed attempts. Use for multi-step coding work with these costs or explicit efficiency requests; not for routine small edits or ordinary conversation.
---

# Token Efficiency

Cut avoidable work per correctly completed task. Never trade correctness, required tests or user requirements for fewer tokens.

- **Locate before loading.** Search filenames, symbols or the exact error in the likely scope, then read the matching section plus its callers, config and tests. An empty narrow search does not prove absence: widen before concluding.
- **Bound output, keep the truth.** Capture large output to a file first, record the producer's exit status, then filter the file. A filter's status is not the producer's, and no matches is not success. Report truncation and where the full log is. Never rerun an expensive or mutating command just to shorten its display. For noisy commands or large logs, read [output patterns](references/output-patterns.md).
- **Classify failures before retrying.** Transient (timeout, rate limit) and safe to repeat: one bounded retry with backoff. Possibly completed write: check the resulting state first. Deterministic error: change the input or hypothesis before running it again. Repeated failure with no new evidence: switch approach or report a precise blocker.
- **Reuse, don't repeat.** Keep verified findings until an edit, branch change or new evidence makes them stale. Batch independent reads. Delegate only when parallelism or independent review is worth the extra context.
- **Hand over with evidence.** Before compaction or handover, write down the objective, decisions, changed files, checks run with outcomes, open issues and next action. Never clear context automatically or persist secrets.
- **Report honestly.** Never report unrun checks as passed. Claim savings only from comparable measurements.
