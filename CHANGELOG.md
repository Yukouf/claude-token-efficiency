# Changelog

## v2.2.0

- Package as a Claude Code plugin with a marketplace: one-command install, and only the skill folder lands in the plugin cache.
- Tighten `SKILL.md` (about 25% shorter): keep exit-status preservation, failure classification and handover; drop guidance Claude Code already follows by default.
- Add a pilot A/B benchmark harness (`benchmarks/run.sh`, `bench.py`) with three frozen tasks and acceptance checks kept outside the agent's workspace.
- Convert illustrations to WebP (8.1 MB → 0.65 MB) and remove the unused SVG banner.
- Add the MIT license and a validation workflow (plugin manifests, skill frontmatter, links, image sizes, shell scripts).

No runtime savings have been experimentally established.

## v2.1.0

- Narrow discovery to unfamiliar repositories, large outputs and repeated-work problems.
- Specify search scope, stale findings, full-log access and original exit-status preservation.
- Distinguish safe transient retries from deterministic failures and ambiguous writes.
- Add on-demand output patterns without runtime dependencies or automatic hooks.
- Extend the benchmark protocol to separate Code Mode effects and count failed-run costs.

No runtime savings have been experimentally established.

## v2.0.0

- Compact execution guidance for Claude Code.
- Targeted repository exploration and bounded tool output.
- Evidence-driven retries and risk-based verification.
- Context handover without automatic resets.
- Explicit correctness, security and user requirement safeguards.

No runtime savings have been experimentally established.
