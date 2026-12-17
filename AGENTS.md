# AGENTS.md — Four Brothers Framework (`gamedesignguru/game-design-skills`)

## Repository Expectations
- For any game-development task, load the `studio-router` skill first (`.skills/studio-router/SKILL.md`) and follow the brother and sub-skill it selects, unless the user explicitly invokes `@pitch`, `@pilot`, `@profit`, or `@proto`.
- Keep all canonical workflows exclusively inside `.skills/<brother>/<skill>/SKILL.md` (and `.skills/studio-router/SKILL.md` / `.skills/<brother>/SKILL.md`). Never hand-edit `.agents/skills/` or `.claude/skills/`.
- `.agents/skills/` (Antigravity & Codex) and `.claude/skills/` (Claude Code) are generated native-discovery adapters. Run `python3 scripts/sync_adapters.py` after any change to `.skills/` frontmatter or skill directories.
- Default engine is `unity` (Unity 6 / `6000.x`). Non-Unity engine packs live unindexed in `engines/<engine>/` and are loaded only when `project.yaml` sets a different `engine:` or the user explicitly requests an engine switch.
- Strict licensing rule: Every skill in `.skills/` must be clean-room authored or derived from permissive Apache-2.0 / MIT upstream sources. Never redistribute PolyForm Noncommercial skill text.
- External action & destructive guardrails: Never publish to Steam/itch.io or send press/email outreach without explicit user confirmation, and never run destructive Unity Editor scene mutations without `dryRun` rehearsal and rollback checks.
