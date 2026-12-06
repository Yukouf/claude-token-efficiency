<p align="center"><img src="assets/banner-pixel.webp" alt="Token Efficiency" width="100%"></p>

# Token Efficiency — Less waste, same quality standards

<p align="center"><strong>English</strong> &bull; <a href="README.md">Français</a></p>

> A lightweight Claude Code skill designed to reduce unnecessary file reads, oversized terminal outputs and repeated attempts without compromising code quality, testing or security.

![Version](https://img.shields.io/badge/version-2.2-e1a080) ![Claude Code](https://img.shields.io/badge/Claude-Code-333333) ![Platforms](https://img.shields.io/badge/platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20WSL-0078D4) ![License](https://img.shields.io/badge/license-MIT-green) ![Benchmark](https://img.shields.io/badge/benchmark-pending-lightgrey)

---

## In 30 seconds

Imagine asking Claude to fix a bug in a repository with 100 files. It might read lots of code before finding the cause, inspect hundreds of log lines and repeat the same commands.

Token Efficiency provides a working method: **search before reading, change only what is needed, verify the result and stop when the task is complete.**

A skill is an instruction file Claude Code can load to guide its behavior. This one installs no extra programs, changes no subscription and bypasses no usage limits.

## The problem

<p align="center"><img src="assets/context-search.webp" alt="Targeted directory search: select one relevant function while leaving other files available" width="100%"></p>

<p align="center"><sub>Follow relevant branches, locate the target function, then read the context it needs. Other files remain available if the investigation must expand. Intended behavior, not measured savings.</sub></p>

Tokens represent instructions, code, conversation history and model responses, among other things. Unnecessary context can increase consumption. Shorter answers alone are not enough.

| Without an efficiency strategy (example) | With the skill's guidance |
|---|---|
| Read a 2,000-line file to find one function | Search for the function and read relevant sections |
| Dump an entire log | Isolate useful errors while preserving exit status |
| Repeat a failing command | Change the hypothesis before retrying |
| Rewrite a file for a small fix | Make a targeted edit |
| Immediately run every test | Start with focused tests, then required broader checks |

These are intended behaviors, not measured outcomes.

## How it works

<p align="center"><img src="assets/workflow.webp" alt="Repair line: locate a defect, inspect it, change one component and test the result" width="100%"></p>

<p align="center"><sub>Locate the defect → inspect its context → change only the affected part → test. A failed check leads back to investigation; a verified result allows the task to finish.</sub></p>


## Features

- **Context:** targeted searches and reuse of verified information.
- **Tools:** bounded outputs and fewer redundant calls.
- **Debugging:** distinguish transient failures, deterministic errors and writes with uncertain outcomes.
- **Code:** preserve existing changes and avoid unrelated refactors.
- **Testing:** risk-based verification without skipping required tests.
- **Long sessions:** preserve decisions, results and next steps before compaction or handover.

<p align="center"><img src="assets/session-checkpoint.webp" alt="Session relay: transfer decisions, changed files, verified results and next steps" width="100%"></p>

<p align="center"><sub>Prepare a compact handover: decisions, changed files, verified results and next steps. The new session resumes from these essentials rather than copying the entire history.</sub></p>

[Search and output patterns](plugins/token-efficiency/skills/token-efficiency/references/output-patterns.md) load only for noisy work. The skill primarily targets unfamiliar repositories, large logs and repeated work; a small known-file edit does not need it. It changes no Claude Code settings.

## Installation

Prerequisite: working Claude Code (v2.1.275 or later for the one-step install).

**Option 1: plugin (recommended)**

In Claude Code:

```text
/plugin install token-efficiency --marketplace Yukouf/claude-token-efficiency
```

Or in two steps, from a terminal:

```bash
claude plugin marketplace add Yukouf/claude-token-efficiency
claude plugin install token-efficiency@yukouf-skills
```

Only the plugin folder is installed: no images, READMEs or benchmarks end up in the skill folder. Updates go through `/plugin`.

**Option 2: manual skill**

Copy only the skill folder, not the whole repository.

Linux / macOS / WSL:

```bash
git clone --depth 1 https://github.com/Yukouf/claude-token-efficiency.git /tmp/cte
mkdir -p ~/.claude/skills
cp -R /tmp/cte/plugins/token-efficiency/skills/token-efficiency ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone --depth 1 https://github.com/Yukouf/claude-token-efficiency.git "$env:TEMP\cte"
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse "$env:TEMP\cte\plugins\token-efficiency\skills\token-efficiency" "$HOME\.claude\skills\"
```

If the destination exists, back up your previous skill before replacing it.

## Usage

In Claude Code, run:

```text
/token-efficiency:token-efficiency
```

(or `/token-efficiency` with the manual install)

Then ask, for example:

```text
Fix the login bug. Identify the root cause,
make a targeted correction and run the relevant tests.
```

To encourage automatic use on relevant tasks, add this to your global `~/.claude/CLAUDE.md` (or `$HOME\.claude\CLAUDE.md` on Windows):

```markdown
Apply token-efficiency when exploring unfamiliar repositories, diagnosing
large logs, or recovering from repeated reads and failed attempts.
```

Automatic invocation remains at Claude's discretion; explicit invocation is preferable for controlled tests.

## Results: available vs. unverified

| Item | Status |
|---|---|
| V2.2 skill and documentation | Available |
| A/B comparison protocol | Available |
| Pilot benchmark harness (3 tasks) | Available, not yet run |
| Actual Claude Code token reduction | Not measured |
| Subscription quota savings | Not demonstrated |
| Comparative task quality | Pending |

The skill itself consumes context and may be counterproductive on very simple tasks. No savings percentage is promised.

To run the pilot: `ANTHROPIC_API_KEY=... benchmarks/run.sh -n 3`. See the [benchmark methodology](benchmarks/methodology.md) for controlled comparisons, separate cache accounting and task-success checks.

## FAQ

**Is it free?** The skill requires no additional paid service. Normal Claude Code subscription or API charges still apply.

**Does it increase my quota?** No. It aims to use the existing quota more efficiently.

**Does it work with RTK or other skills?** No specific integration is required, but combined effects have not been tested.

**Should I use it for every task?** No. It mainly targets tasks involving tools, file reads and multiple steps.

**Can I keep responses in French?** Yes. The instruction file is written in English, but you can request responses in French or another language.

**How can I report a problem?** [Open an issue](https://github.com/Yukouf/claude-token-efficiency/issues/new) with your Claude Code version, model, task and sanitized results. Never publish secrets.

## Project structure

```text
claude-token-efficiency/
├── .claude-plugin/marketplace.json
├── plugins/token-efficiency/
│   ├── .claude-plugin/plugin.json
│   └── skills/token-efficiency/
│       ├── SKILL.md
│       └── references/output-patterns.md
├── benchmarks/
│   ├── methodology.md
│   ├── run.sh
│   ├── bench.py
│   └── tasks/ (log-diagnosis, localized-bug, small-edit)
├── assets/ (illustrations .webp, illustration-prompts.json)
├── .github/workflows/validate.yml
├── README.md · README_en.md · CHANGELOG.md · LICENSE
```

## Author

[Yukouf](https://github.com/Yukouf) — independent project, not affiliated with Anthropic.

[MIT](LICENSE) licensed.
