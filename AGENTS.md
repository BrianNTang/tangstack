# tangstack Agent Guidelines

This repository is a personal catalog of reusable AI agent skills (`tangstack`), inspired by [`pstack`](https://github.com/cursor/plugins/tree/main/pstack) and structured for cross-harness compatibility ([Agent Skills](https://agentskills.io), Cursor, and Claude Code).

## Directory Layout

- `skills/<skill-name>/SKILL.md`: Individual skills. One directory per skill.
- `agents/`: Optional custom subagent definitions.
- `docs/`: Guides, playbooks overview, or harness-specific notes.
- `plugin.json`, `.cursor-plugin/plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`: Plugin manifests. Keep metadata and version numbers aligned across these files when cutting a release.

## Skill Conventions

1. **Naming**: Use lowercase `kebab-case` for skill directories and frontmatter `name` (they must match).
   - Workflow / tool skills: `skills/<name>/SKILL.md`
   - Reusable engineering principles: `skills/principle-<name>/SKILL.md`
2. **Frontmatter**: Every `SKILL.md` must start with YAML frontmatter containing at least:
   - `name`: Matches the parent folder name.
   - `description`: Clear, concise summary of both *what* the skill does and *when* it should be used (agents rely on this for discovery).
3. **Progressive disclosure**: Keep `SKILL.md` focused and scannable. Put lengthy reference docs, checklists, templates, or helper scripts in sibling `references/`, `assets/`, or `scripts/` directories and link to them from `SKILL.md`.
4. **Portability**: Avoid hardcoding a single harness unless a skill specifically targets one. When a feature is harness-specific, note a sensible fallback.

## Checklist When Adding or Updating a Skill

- [ ] `skills/<skill-name>/SKILL.md` exists with valid YAML frontmatter (`name` matches directory).
- [ ] Add or update the skill's row in the catalog table in `README.md`.
- [ ] Remove any placeholder `.gitkeep` file in a directory once it contains real files (optional, keeps directories tidy).
- [ ] Validate JSON manifests if any manifest file was edited.
