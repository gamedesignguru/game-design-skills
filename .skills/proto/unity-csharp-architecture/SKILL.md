---
name: unity-csharp-architecture
description: Enforces Unity 6 ScriptableObject-to-MonoBehaviour bridges, .asmdef boundaries, pure C# Core rules decoupled from UI, seam-first third-party adapters, Windows MAX_PATH short-path hygiene, and prototype-to-DDD refactoring.
brother: proto
layer: layer-a
triggers:
  - "unity architecture"
  - "c# script"
  - "scriptableobject"
  - "asmdef"
  - "refactor prototype"
negative_triggers:
  - "Do NOT expand GDD scope without Pilot scope-check."
upstream_heritage:
  - "MuharremTozan/unity-agent-skills"
  - "Yuki001/game-dev-skills"
  - "IdoCohen560/claude-unity-game-studio"
mcp_tools:
  - "proto_unity_preflight"
artifacts:
  - "Assets/Scripts/Core/"
  - "Assets/Scripts/Gameplay/"
---

# unity-csharp-architecture — Unity 6 Core & Modular C#

## When to Use & Negative Boundaries
Use when creating or refactoring Unity 6 C# systems. Keep game rules decoupled from `MonoBehaviour` and third-party UI/card packages so EditMode tests run in milliseconds.

## Execution Playbook
1. **Windows `MAX_PATH` Safeguard**: Keep live Unity projects at short root paths (e.g., `C:\_projects\<GameName>`) rather than deeply nested Obsidian folders.
2. **Pure C# `Core` Assembly (`.asmdef`)**:
   - Place deck/hand evaluators, state machines, turn/wave rules, and economy math inside `Assets/Scripts/Core/` with zero `UnityEngine.UI` dependencies and cover them with `Tests/EditMode/`.
   - Define zero-dependency seam interfaces (`IDialogueRunner`, `ICardEffectExecutor`, `IGameDataProvider`) early for deferred tools (Yarn Spinner, MoonSharp, Google Sheets).
3. **Unity Conventions**:
   - 4 spaces indentation, `PascalCase` public API, `_camelCase` `[SerializeField] private` fields, `ScriptableObject` data assets, `Awake()` component caching, and clean `OnEnable`/`OnDisable` event unsubscription.
4. **Prototype-to-Production Refactoring**: Apply **Duty Extraction**, **Logic Decomposition**, **Interface Isolation**, and **Configuration Extraction** when graduating throwaway code.

## Completion Protocol
Emit `STATUS`, modified `.cs`/`.asmdef` paths, and `unity` CLI compiler + EditMode test results.
