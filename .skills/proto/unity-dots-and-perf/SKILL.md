---
name: unity-dots-and-perf
description: Guides CPU vs GPU profiling, draw-call batching, object pooling, Burst/Jobs parallelization, and DOTS/ECS hot paths when frame budgets require it.
brother: proto
layer: layer-a
triggers:
  - "optimize unity"
  - "frame rate drop"
  - "object pooling"
  - "dots ecs burst"
negative_triggers:
  - "Do NOT prematurely convert simple MonoBehaviour prototypes to DOTS/ECS without profiling evidence."
upstream_heritage:
  - "MuharremTozan/unity-agent-skills"
  - "awesome-gamedev-agent-skills"
  - "IdoCohen560/claude-unity-game-studio"
mcp_tools: []
artifacts:
  - "production/perf-audit.md"
---

# unity-dots-and-perf — Profiling, Pooling & Burst/DOTS

## When to Use & Negative Boundaries
Use when targeting 60 FPS on WebGL/Steam Deck or when spawning hundreds of projectiles/enemies/tiles. Measure before rewriting.

## Execution Playbook
1. **Diagnose Bottleneck First**: Separate CPU main-thread, GC spike, physics step, and GPU fill-rate/overdraw issues.
2. **Quick Wins Before Rewrites**:
   - `UnityEngine.Pool.ObjectPool<T>` for projectiles, VFX, damage popups, and enemies.
   - Sprite Atlases + SRP Batcher compatibility + TMP text batching.
   - Non-allocating physics (`Physics2D.OverlapCircle` with `ContactFilter2D` + pre-sized arrays).
3. **Heavy Hot Paths**: Apply `IJobParallelFor` + `[BurstCompile]` or `Unity.Entities` only to proven bottlenecks (e.g., 2,000+ autonomous units/bullets).

## Completion Protocol
Emit `STATUS`, baseline vs post-fix timings/draw calls, and modified scripts.
