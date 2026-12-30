<img src="assets/icon.svg" width="64" height="64" alt="tangstack">

# tangstack

My personal skill stack for AI coding agents — a curated catalog of reusable workflows, engineering principles, and specialized agent skills.

Inspired by Lauren Tan's ([`@poteto`](https://x.com/poteto)) [`pstack`](https://github.com/cursor/plugins/tree/main/pstack).

## Skills

Skills live under [`skills/`](./skills/) and are indexed here:

| Skill | Category | Description |
| --- | --- | --- |
| [`annealer`](./skills/annealer/SKILL.md) | Exploration & Anti-Cop-Out | Finds and verifies a better route to your goal. Use normal, hard or max effort. Say “go harder” to step up. |
| [`council`](./skills/council/SKILL.md) | Review & Deliberation | Multi-agent adversarial and simulated-annealing council for feature design, exploration, and code/PR reviews — enforces mandatory coverage of both **Adversarial Reviewers** (fact-checking, falsification, cross-examination) and **Annealers** (simulated annealing, Chaos Monkey perturbation, controlled delusion, Anchor Inversion, and anti-cop-out hill-climbing), looping until convergence. |
| [`domain-bridge`](./skills/domain-bridge/SKILL.md) | Translation & Upskilling | Ambient inline upskiller and full bidirectional translator between engineering and applied domains (UI/UX, art, game dev, finance, healthcare, etc.) — injects high-specificity domain terms as you build, surfaces unknown unknowns, and translates domain ↔ engineering impact both ways. |

### Using Annealer

Tell it the outcome you want. “Anneal this” starts at **normal** and tests the obvious approach against a serious alternative. Say **“go harder”** to move to **hard**, where it challenges the premise. Say it again for **max**, where it develops a long shot and then attacks the problem from a different direction.

“Go max” or “full delusion” jumps straight to max. “Back to normal” resets effort. Annealer carries forward the evidence and checks the winner against your original goal.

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
