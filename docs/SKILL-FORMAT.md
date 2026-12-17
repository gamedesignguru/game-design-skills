# Four Brothers `SKILL.md` Format Specification

Every canonical skill lives inside `.skills/` (with lazy-loaded non-Unity packs inside `engines/`).

## Required Directory Layout
- Master Router: `.skills/studio-router/SKILL.md`
- Brother Umbrella Personas: `.skills/<brother>/SKILL.md` (`pitch`, `pilot`, `profit`, `proto`)
- Brother Sub-Skills (32 total): `.skills/<brother>/<skill-name>/SKILL.md`
- Optional Sub-Skill Resources: `references/`, `scripts/`

## Required YAML Frontmatter
```yaml
---
name: skill-name                # kebab-case, matches parent folder name
description: Concise summary... # 1-2 sentences describing trigger intent + scope
brother: proto                  # router | pitch | pilot | profit | proto | engine
layer: core                     # umbrella | layer-a | layer-b | layer-c | workflow | engine
triggers:
  - "trigger phrase 1"
  - "trigger phrase 2"
negative_triggers:
  - "Do NOT invoke for ..."
upstream_heritage:
  - "source-repo"
mcp_tools:
  - "optional_tool_name"
artifacts:
  - "path/to/output.md"
---
```

## Required Body Sections
1. `# <Title>` + concise overview.
2. **When to Use & Negative Boundaries** (explicitly stating which Brother owns excluded work).
3. **Execution Playbook** (numbered deterministic steps, inputs/outputs, rigor scaling).
4. **Completion Protocol** (`DONE`, `DONE_WITH_CONCERNS`, `BLOCKED`, or `NEEDS_CONTEXT` summary block).
