<img src="assets/icon.svg" width="64" height="64" alt="tangstack">

# tangstack

My personal skill stack for AI coding agents — a curated catalog of reusable workflows, engineering principles, and specialized agent skills.

Inspired by Lauren Tan's ([`@poteto`](https://x.com/poteto)) [`pstack`](https://github.com/cursor/plugins/tree/main/pstack).

## Skills

Skills live under [`skills/`](./skills/) and are indexed here:

| Skill | Category | Description |
| --- | --- | --- |
| [`one-for-all`](./skills/one-for-all/SKILL.md) | Review & Deliberation | Coordinates independent review around the user’s outcome and decides which findings justify more work. |
| [`annealer`](./skills/annealer/SKILL.md) | Exploration | Searches broadly at Maximum Effort, then checks whether improvements reach the user. |
| [`adversary`](./skills/adversary/SKILL.md) | Falsification | Tests counterexamples and distinguishes a possible failure from actual exposure. |
| [`empiricist`](./skills/empiricist/SKILL.md) | Investigation | Measures what could change the decision under representative conditions. |
| [`phenomenologist`](./skills/phenomenologist/SKILL.md) | Lived Experience | Reconstructs what people experience, including whether the proposed change would matter to them. |
| [`domain-bridge`](./skills/domain-bridge/SKILL.md) | Translation & Upskilling | Translates domain knowledge into requirements suited to the user’s workflow and scale. |

### One For All

> One For All. Plus Ultra. I want a nine.

Each part works independently.

| Say | What changes |
| --- | --- |
| **One For All** | Independent agents investigate the questions that could change the decision. The coordinator weighs the evidence and reports dissent. |
| **Plus Ultra** | Push the active method beyond its default search. In One For All, develop a serious rival, investigate the biggest uncertainty and independently stress-test the winner on a fresh case. |
| **Nine** or **9** | Every reviewer must explicitly approve the same final version and individually score it at least 9/10. The number sets a threshold, never a headcount. |

“One For All, review this PR” uses adaptive staffing. Approval requires at least two independent reasoning contexts and a challenge by someone who did not propose or build the exact winner. Any replacement needs its own challenge. Say “Unanimous One For All” for everyone's approval without a numeric minimum, or “Reconvene One For All” to revisit a decision with new evidence.

**How effort is allocated.** The coordinator keeps the user’s goal, operating conditions and shared budget visible across handoffs. Explore unconventional solutions freely. Before paying for another round, compare what it could change with delivering now or working on a more important uncertainty. A withheld approval stays withheld. Independent work can proceed when its own conditions are met.

See [how to replay a review decision](docs/review-replay.md) when changing the coordination policy, and [nightly skill review](docs/nightly-skill-review.md) for the cross-project evidence ledger used to evolve `tangstack`.

### Plus Ultra

Keep working on the same task and say **“Plus Ultra!”** to push the current method further. It preserves scope, budget, permissions and approval conditions. It never starts a panel or authorizes changes by itself. “United States of Smash” (also “United States Smash”) is another way to say it.

- **“Anneal this design.”** Start at **Maximum Effort**. “Go harder” goes straight to **Plus Ultra**. Test how the winner could pass every original check and still fail the user. “Go max” returns to Maximum Effort.
- **“Adversary, Plus Ultra.”** Try the strongest counterexample against the actual safeguards.
- **“Empiricist, Plus Ultra.”** Run a decisive check and test whether a rival explanation survives.
- **“Phenomenologist, Plus Ultra.”** Compare the critical moment with a contrasting experience, separating observed behavior from inference.
- **“Domain Bridge, Plus Ultra.”** Test the translation against a concrete example and counterexample.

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
