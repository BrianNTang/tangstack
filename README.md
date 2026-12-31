<img src="assets/icon.svg" width="64" height="64" alt="tangstack">

# tangstack

My personal skill stack for AI coding agents — a curated catalog of reusable workflows, engineering principles, and specialized agent skills.

Inspired by Lauren Tan's ([`@poteto`](https://x.com/poteto)) [`pstack`](https://github.com/cursor/plugins/tree/main/pstack).

## Skills

Skills live under [`skills/`](./skills/) and are indexed here:

| Skill | Category | Description |
| --- | --- | --- |
| [`one-for-all`](./skills/one-for-all/SKILL.md) | Review & Deliberation | Coordinates independent investigations for high-stakes decisions and requires a non-author to challenge the exact winner. |
| [`annealer`](./skills/annealer/SKILL.md) | Exploration | Searches for a stronger alternative and tests it against the best straightforward solution. |
| [`adversary`](./skills/adversary/SKILL.md) | Falsification | Tries to break a claim, plan or change and tests whether safeguards defeat the objection. |
| [`empiricist`](./skills/empiricist/SKILL.md) | Investigation | Chooses and runs a check that could distinguish competing explanations. |
| [`phenomenologist`](./skills/phenomenologist/SKILL.md) | Lived Experience | Reconstructs an experience from a person's perspective, separating testimony and observation from interpretation. |
| [`domain-bridge`](./skills/domain-bridge/SKILL.md) | Translation & Upskilling | Translates between engineering and domain language and checks the practical implications of a design choice. |

### One For All

> One For All. Plus Ultra. I want a nine.

Each part works independently.

| Say | What changes |
| --- | --- |
| **One For All** | Independent agents investigate the questions that could change the decision. The coordinator weighs the evidence and reports dissent. |
| **Plus Ultra** | Use maximum effort on the active task. In One For All, develop a serious rival, investigate the biggest uncertainty and independently stress-test the winner on a fresh case. |
| **Nine** or **9** | Every reviewer must explicitly approve the same final version and individually score it at least 9/10. The number sets a threshold, never a headcount. |

“One For All, review this PR” uses adaptive staffing. Approval requires at least two independent reasoning contexts and a challenge by someone who did not propose or build the exact winner. Any replacement needs its own challenge. Say “Unanimous One For All” for everyone's approval without a numeric minimum, or “Reconvene One For All” to revisit a decision with new evidence.

### Plus Ultra

Keep working on the same task and say **“Plus Ultra!”** to push the current method further. It preserves scope, budget, permissions and approval conditions. It never starts a panel or authorizes changes by itself. “United States of Smash” (also “United States Smash”) is another way to say it.

- **“Anneal this design.”** Start at normal. “Go harder” advances to hard, then Plus Ultra. “Go max”, “full delusion”, “adamantium” and “mithril” still jump to the top. “Back to normal” resets effort.
- **“Adversary, Plus Ultra.”** Try the strongest counterexample against the actual safeguards.
- **“Empiricist, Plus Ultra.”** Run a decisive check and test whether a rival explanation survives.
- **“Phenomenologist, Plus Ultra.”** Compare the critical moment with a contrasting experience, separating observed behavior from inference.
- **“Domain Bridge, Plus Ultra.”** Test the translation against a concrete example and counterexample.

### Saved requests

Use `one-for-all` for new reviews. [`summit`](./skills/summit/SKILL.md) and [`council`](./skills/council/SKILL.md) are compatibility entries for the same workflow. If you install skills individually, install `one-for-all` alongside any saved selector you use.

“Full Summit 9” means “One For All, Plus Ultra, 9”. “Council 9” keeps its unanimous score requirement. Advisory Council requests use coordinator judgment with disclosed dissent. “Implement if Council signs off” still requires unanimous approval unless you explicitly accept coordinator judgment for that action.

The original Council required an Adversarial Reviewer and an Annealer. One For All chooses investigations as needed. Annealer, Adversary, Empiricist and Phenomenologist also work independently.

## Install

`tangstack` follows the open [Agent Skills](https://agentskills.io) and [Agent Plugins](https://agent-plugins.org) layouts so skills can be installed across harnesses.

### Agent Skills CLI (Codex, Claude Code, Cursor, Antigravity, etc.)

```bash
npx skills add BrianNTang/tangstack
```

### Claude Code

```bash
/plugin marketplace add BrianNTang/tangstack
/plugin install tangstack@tangstack
```

Or test a local checkout directly:

```bash
claude --plugin-dir /path/to/tangstack
```

### Cursor

This repository includes a `.cursor-plugin/plugin.json` manifest pointing to `./skills/` and `./agents/`. Point Cursor at a local checkout or install directly once published.

## Repository Structure

```text
tangstack/
├── .claude-plugin/
│   ├── marketplace.json   # Claude Code single-plugin marketplace manifest
│   └── plugin.json        # Claude Code plugin manifest
├── .cursor-plugin/
│   └── plugin.json        # Cursor plugin manifest
├── agents/                # Optional custom subagent definitions
├── assets/
│   └── icon.svg           # tangstack icon
├── docs/                  # Guides, design notes, and harness docs
├── skills/                # Modular Agent Skills (skills/<name>/SKILL.md)
├── AGENTS.md              # Conventions for agents authoring or maintaining skills
├── LICENSE
├── README.md
└── plugin.json            # Open Agent Plugins manifest
```

## Adding a Skill

Each skill lives in its own kebab-case directory under `skills/` with a `SKILL.md` entry point:

```text
skills/
└── <skill-name>/
    ├── SKILL.md           # Required: YAML frontmatter + instructions
    ├── references/        # Optional: deeper docs loaded on demand
    ├── scripts/           # Optional: helper scripts
    └── assets/            # Optional: templates or static files
```

Minimal `SKILL.md` frontmatter:

```markdown
---
name: <skill-name>
description: What the skill does and when an agent should trigger it.
---

# <Skill Title>

Instructions...
```

For principle-style guardrails (similar to `pstack`), prefix the directory and skill name with `principle-` (for example, `skills/principle-<name>/SKILL.md`).

See [AGENTS.md](./AGENTS.md) for full authoring and maintenance conventions.

## License

[MIT](./LICENSE)
