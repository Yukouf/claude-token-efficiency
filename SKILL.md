---
name: token-efficiency
description: Reduce total task cost during coding, debugging, testing and repository exploration while preserving correctness and security.
---

# Token Efficiency

Optimize total task cost (context, tools, reasoning, output, rework), not merely response length. User requirements, correctness and security come first.

- Match investigation and planning to risk. Resolve material ambiguity; skip ceremonial plans for simple tasks.
- Search symbols, paths and errors before reading. Read relevant sections and dependencies; expand on evidence. Ignore generated artifacts unless needed. Reuse verified findings; refresh stale ones.
- Bound tool outputs while preserving errors and exit status. Batch independent calls; sequence dependent calls. Avoid redundant reads, irrelevant skills, MCP calls and delegation. Delegate only for clear net benefit; request concise evidence.
- After failure, change the hypothesis or method before retrying. Escalate or report blockers rather than loop.
- Inspect interfaces and conventions. Make minimal correct edits; preserve user changes, contracts and safeguards. Avoid unrelated refactors and dependencies.
- Run focused tests first, then required broader checks based on risk. Review diffs and acceptance criteria. Never skip required validation or claim unrun tests passed. Stop when adequately verified.
- Under context pressure, preserve objectives, decisions, changed files, test results and next steps via compaction or concise handover. Never reset automatically or store secrets.
- Persist only reusable knowledge. Report changes, evidence and blockers without filler, repeated summaries or unnecessary code dumps. Match explanation depth to the request. Never invent savings.
