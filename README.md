<p align="center"><img src="assets/banner.svg" alt="Token Efficiency — Less context. Less waste. Same standards." width="100%"></p>

# Token Efficiency

![Version](https://img.shields.io/badge/version-2.0-e1a080) ![Platform](https://img.shields.io/badge/platform-Claude%20Code-333333) ![Benchmark](https://img.shields.io/badge/benchmark-pending-lightgrey)

A lightweight Claude Code skill designed to reduce the total cost of completing engineering tasks without sacrificing correctness, security or verification.

## Why?

Large tool outputs, repeated file reads, unnecessary delegation and unproductive retries can consume context and increase rework. Token Efficiency encourages evidence-driven exploration and proportionate execution instead of simply making answers shorter.

## Installation

Clone this repository into your personal skills directory.

**macOS / Linux / WSL**

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/Yukouf/claude-token-efficiency.git ~/.claude/skills/token-efficiency
```

**Windows PowerShell**

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
git clone https://github.com/Yukouf/claude-token-efficiency.git "$HOME\.claude\skills\token-efficiency"
```

If the destination already exists, back up your existing skill and update it rather than cloning over it.

In Claude Code, invoke:

```text
/token-efficiency
```

Optionally add the following guidance to your global CLAUDE.md to encourage use for relevant tasks:

```markdown
Apply the token-efficiency skill when appropriate for coding,
debugging, testing and repository exploration.
```

## Principles

| Area | Approach |
| --- | --- |
| Context | Search first, read relevant sections, reuse verified findings |
| Tools | Bound output, avoid redundant calls, batch independent operations |
| Debugging | Change the hypothesis after failures |
| Editing | Make minimal correct changes |
| Testing | Focused tests followed by required broader validation |
| Continuity | Preserve essential context through compaction or handover |

## Benchmarks

No experimental token or subscription quota savings have been established. The skill is prompt-level guidance, not a quota bypass or a token accounting tool.

See the [benchmark methodology](benchmarks/methodology.md) for a reproducible A/B comparison. Community measurements are welcome; include model, CLI version, cache accounting and task success.

## Project files

- [SKILL.md](SKILL.md) — the complete skill
- [Benchmark methodology](benchmarks/methodology.md)
- [Changelog](CHANGELOG.md)

Independent community project; not affiliated with Anthropic.
