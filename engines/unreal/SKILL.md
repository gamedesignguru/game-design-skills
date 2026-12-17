---
name: unreal-engine-pack
description: Lazy-loaded Unreal Engine 5 engineering pack activated only when project.yaml sets engine: unreal. Covers C++/Blueprint boundaries, Gameplay Ability System (GAS), Enhanced Input, and UAT packaging.
brother: engine
layer: engine
triggers:
  - "unreal"
  - "ue5"
  - "blueprint"
  - "switch engine to unreal"
negative_triggers:
  - "Do NOT load when project.yaml engine is unity."
upstream_heritage:
  - "awesome-gamedev-agent-skills"
  - "Codex-Game-Studios"
mcp_tools: []
artifacts:
  - "Source/"
  - "Content/"
---

# Unreal Engine 5 Pack (Lazy-Loaded)

## When to Use & Negative Boundaries
Activated via `python3 scripts/sync_adapters.py --engine unreal`.

## Execution Playbook
1. **C++ Core + Blueprint Presentation**: Keep core math, structs, and `UDataAsset` tables in C++ and reserve Blueprints for visual tuning, VFX, and UI binding.
2. **Enhanced Input & GAS**: Use `UInputMappingContext` and modular `UAttributeSet` / `UGameplayAbility` assets for scalable combat rules.
3. **Packaging**: Run Unreal Automation Tool (`RunUAT.bat BuildCookRun`) and verify zero cook warnings before SteamPipe upload.

## Completion Protocol
Emit `STATUS`, modified C++/Blueprint assets, and UnrealBuildTool / Automation test results.
