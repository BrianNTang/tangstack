<img src="assets/icon.svg" width="64" height="64" alt="tangstack">

# tangstack

My personal skill stack for AI coding agents — a curated catalog of reusable workflows, engineering principles, and specialized agent skills.

Inspired by Lauren Tan's ([`@poteto`](https://x.com/poteto)) [`pstack`](https://github.com/cursor/plugins/tree/main/pstack).

## Skills

Skills live under [`skills/`](./skills/) and are indexed here:

| Skill | Category | Description |
| --- | --- | --- |
| [`summit`](./skills/summit/SKILL.md) | Review & Deliberation | Tests consequential decisions against evidence, explains reversals and requires independent challenge of the winning version before approval. |
| [`council`](./skills/council/SKILL.md) | Compatibility | Forwards saved Council requests, scores and approval conditions to Summit. Requires `summit`. |
| [`annealer`](./skills/annealer/SKILL.md) | Exploration | Searches for a stronger alternative and tests it against the best straightforward solution. Works solo or within a Summit. |
| [`adversary`](./skills/adversary/SKILL.md) | Falsification | Tries to break the strongest version of a claim, plan, or diff and verifies its own objections. |
| [`empiricist`](./skills/empiricist/SKILL.md) | Investigation | Identifies the unknown most likely to change a decision and tests competing explanations against evidence. |
| [`phenomenologist`](./skills/phenomenologist/SKILL.md) | Lived Experience | Reconstructs an experience from the person's perspective, separating testimony and observation from interpretation. |
| [`domain-bridge`](./skills/domain-bridge/SKILL.md) | Translation & Upskilling | Ambient inline upskiller and full bidirectional translator between engineering and applied domains (UI/UX, art, game dev, finance, healthcare, etc.) — injects high-specificity domain terms as you build, surfaces unknown unknowns, and translates domain ↔ engineering impact both ways. |

### Convening the Summit

**“Convene the Summit”** starts independent investigations into the questions most likely to change the decision. Every investigator is a generalist and can combine methods. The Summit adds agents or deepens an investigation when the expected discovery justifies the time and cost.

Approval requires at least two independent reasoning contexts. The coordinator can count by investigating independently before seeing other answers. Someone who did not propose or build the winner must challenge that exact version, including any replacement. The Summit announces its decision rule up front and reports what each investigation contributed.

| Say | Decision rule |
| --- | --- |
| “Convene the Summit” | The coordinator decides on the evidence and reports material dissent. |
| “Unanimous Summit” | Every reviewer must explicitly approve the final version. |
| “Summit 9” | Every reviewer must approve the final version **and** score it at least 9/10. |

**“Full Summit”** increases effort. Expect a stronger alternative, deeper investigation and a harder independent test of the winner. Combine it with any decision rule, including “Full Summit 9”.

**“Reconvene the Summit”** reopens a decision using the available record and new evidence. Compare predictions with actual outcomes to improve the next investigation. Lessons stay in the conversation unless you authorize saving them.

### Migrating from Council

Use `summit` for new requests. Saved `council` selections forward to Summit. If you install individual skills, install both `council` and `summit` to keep the old selector working.

| Request | What happens |
| --- | --- |
| “Council, review this design” | The coordinator can recommend a choice despite dissent. A review alone authorizes no action. |
| “Implement if Council signs off” | Every reviewer must approve the final version unless you explicitly accept coordinator judgment for that action. |
| “Council 9” | As with “Summit 9”, every reviewer must approve the final version and score it at least 9/10. |

Council required an Adversarial Reviewer and an Annealer. Summit chooses investigations as needed. Annealer continues as a standalone skill. Adversary, Empiricist and Phenomenologist are new standalone skills. You can use any of the four independently or request a particular method during Summit.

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
