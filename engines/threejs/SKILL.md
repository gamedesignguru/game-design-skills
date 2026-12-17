---
name: threejs-engine-pack
description: Lazy-loaded Three.js / React Three Fiber 3D web pack activated only when project.yaml sets engine: threejs.
brother: engine
layer: engine
triggers:
  - "threejs"
  - "three.js"
  - "webgl 3d"
  - "switch engine to threejs"
negative_triggers:
  - "Do NOT load when project.yaml engine is unity."
upstream_heritage:
  - "awesome-gamedev-agent-skills"
mcp_tools: []
artifacts:
  - "src/"
---

# Three.js Web 3D Pack (Lazy-Loaded)

## When to Use & Negative Boundaries
Activated via `python3 scripts/sync_adapters.py --engine threejs`.

## Execution Playbook
1. **Resource & Disposal Discipline**: Dispose geometries, materials, and textures cleanly on scene teardown; use `InstancedMesh` for repeated props.
2. **Fixed Physics / Simulation Loop**: Decouple simulation ticks from `requestAnimationFrame` delta spikes.
3. **Asset Pipeline**: Optimize `.glb` meshes with Draco/Meshopt compression and cap draw calls for mobile browsers.

## Completion Protocol
Emit `STATUS`, modified modules, and Vite production build output.
