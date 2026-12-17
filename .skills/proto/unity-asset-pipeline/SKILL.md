---
name: unity-asset-pipeline
description: Automates Excalidraw wireframe staging, 2D tilemap workflows (Tiled/SuperTiled2Unity and LDtk/LDtkToUnity), sprite/pixel-art camera setup, unused template package trimming, and .meta/license hygiene.
brother: proto
layer: layer-b
triggers:
  - "import assets"
  - "tilemap pipeline"
  - "tiled"
  - "ldtk"
  - "excalidraw sprites"
  - "trim unity packages"
negative_triggers:
  - "Do NOT create, rename, move, or delete Unity assets without updating or removing paired .meta files."
upstream_heritage:
  - "tea-x-random/unity-game-skills"
  - "Unity-Technologies/skills"
  - "fagemx/gstack-game"
mcp_tools: []
artifacts:
  - "Assets/_Project/Art/"
  - "Packages/manifest.json"
---

# unity-asset-pipeline — Wireframes, Tilemaps & Asset Hygiene

## When to Use & Negative Boundaries
Use when setting up a Unity 6 2D URP project, importing Excalidraw UI layers, or authoring 2D boards/levels via Tiled or LDtk. Never touch `.meta` GUIDs manually.

## Execution Playbook
1. **Clean Template Setup**: Trim unused default template packages (`com.unity.purchasing` IAP 4, `com.unity.ads`, `com.unity.analytics`, `com.unity.xr.legacyinputhelpers`) early unless actively scoped.
2. **Excalidraw Wireframe Import**: Stage layered PNG/SVG exports (`no_labels`, `buttons_full`) cleanly under `Assets/_Project/Art/Wireframes/` with Sprite (`2D and UI`) import settings for instant clickable prototyping.
3. **2D Tilemap Routing**:
   - **Top-down / RPG / Isometric / Hex**: Author in **Tiled** (`.tmj`/`.tsj` $\to$ `.tmx`/`.tsx`) using `tiled` MCP and import via **SuperTiled2Unity** (`unity:SortingLayer`, `CompositeCollider2D`, exact PPU + Transparency Sort Axis).
   - **Platformer / Metroidvania**: Author in **LDtk** (`.ldtk`/`.ldtkl`) using `ldtk` MCP and import via **LDtkToUnity**.
4. **Asset & License Ledger**: Maintain clean folder naming (`Art`, `Audio`, `Data`, `Prefabs`, `Scenes`, `Scripts`, `Tests`) and track third-party pack licenses.

## Completion Protocol
Emit `STATUS`, imported/configured asset paths, and `.meta` / console cleanliness confirmation.
