# Google Stitch Initial Build Prompt — Four Brothers Framework Landing Page

Copy and paste the prompt below directly into **Google Stitch** to generate the initial visual layout and React/Tailwind components for **`skills.gamedesignguru.com`** / **`gamedesignguru.github.io/game-design-skills`**.

---

```text
Design a dark-mode developer tool & open-source game-dev AI agent skills landing page for "Four Brothers Framework" (gamedesignguru/game-design-skills), blending the crisp dark workbench aesthetic of code.gamedesignguru.com and emaillists.my with a searchable 32-skill catalog inspired by gamedev-skills.github.io.

VISUAL SYSTEM & TOKENS:
- Canvas background: #09090B (deep obsidian) with a subtle 20px radial dot-grid texture behind the Hero section.
- Card / Elevated surface: #131315 with crisp 1px borders (#27272A) and subtle 4px–6px corner radius (0.25rem–0.375rem).
- Popover / Terminal code surface: #030303 with #18181B headers.
- Typography: Geist (or Inter) for display headings and UI body, JetBrains Mono for uppercase eyebrow labels (12px, tracking +0.05em), skill IDs, CLI snippets, and MCP JSON badges.
- Primary text: #FAFAFA. Muted text: #A1A1AA.
- Four Brother Accent Colors (used cleanly as 2px card top borders, subtle portrait radial glows, and filter pills):
  1. Pitch (Creative Director & Worldbuilder): Warm Amber #F59E0B
  2. Pilot (Producer & Scope Guardian): Crisp Cyan #06B6D4
  3. Profit (Commercial Strategist): Emerald Green #10B981
  4. Proto (Lead Unity 6 Engineer): Electric Violet #A855F7

PAGE STRUCTURE (8 SECTIONS IN EXACT ORDER):

1. STICKY TOP NAVIGATION BAR:
   - Left: Minimal hexagonal/flame brand mark + monospace "gamedesignguru/game-design-skills" title + "v1.0" badge.
   - Center links: "The Brothers", "Catalog (32)", "Workflow", "Public API / MCP", "FAQ".
   - Right actions: Subtle green status dot "API Online" pill + "Quick Start" ghost button + "View on GitHub" primary button.

2. HERO & TABBED QUICK START TERMINAL:
   - Monospace eyebrow pill: "UNITY 6 FIRST-CLASS · ANTIGRAVITY · CLAUDE CODE · CODEX"
   - Headline (bold, tight tracking): "Four Brothers. One Solo Unity Studio."
   - Subheadline: "Stop wrestling 50-agent org charts or scattered prompts. gamedesignguru/game-design-skills gives your AI coding agent one master studio-router and four focused partners—Pitch, Pilot, Profit, and Proto—to take your Unity 6 game from raw spark to shipped Steam build."
   - Dual CTAs: Primary button "Explore the Four Brothers" + Secondary button "30-Second Quick Start".
   - 5-item compact compatibility strip underneath: "Unity 6 First-Class", "Cross-IDE Native (.skills/)", "32 Curated Skills", "Deterministic Safety Gates", "Open SKILL.md + Public MCP".
   - Directly below: A sleek dark terminal card (#030303) with 3 interactive tabs + Copy buttons:
     * Tab 1 ("Workspace Install"): git clone + python3 scripts/sync_adapters.py
     * Tab 2 ("Ask Your Agent"): "Load studio-router and inspect this project. Set engine: unity and modes.rigor: minimal in project.yaml, then walk me through my next step."
     * Tab 3 ("Remote MCP"): JSON snippet pointing to https://api.skills.gamedesignguru.com/mcp

3. THE FOUR BROTHERS SHOWCASE (2x2 CHARACTER GRID + 3-STEP ROUTER STRIP):
   - Section header: "Meet the Brothers"
   - Lead: "Talk naturally and studio-router detects your project stage (BLANK, IDEA, DOCUMENTED, REVIEWED, BUILDING, or SHIPPING) and routes your prompt—or call @pitch, @pilot, @profit, or @proto directly."
   - 2x2 responsive grid of character cards. Each card has:
     * Bust-up portrait frame on the top/left with subtle brother-colored radial ambient glow behind an illustrated cel-shaded character portrait slot (/images/brothers/pitch.png, pilot.png, profit.png, proto.png).
     * Name, Role subtitle, Accent badge ("7 SKILLS" / "7 SKILLS" / "6 SKILLS" / "12 SKILLS"), and italic one-line quote.
     * "What He Owns" 2-line summary.
     * Signature skill chips (monospace pills).
     * Interactive "Try Saying:" sample prompt box with a one-click Copy icon.
     * Subtle "Hands Off:" negative-routing footer line.
   - Cards:
     * Pitch (Amber #F59E0B) — Creative Direction, Narrative & Paper Prototyping — "Don't open Unity until the core loop actually works on paper."
     * Pilot (Cyan #06B6D4) — Project Management, Scoping & Solo Execution — "Scope creep kills more indie games than bad code."
     * Profit (Emerald #10B981) — Audience Fit, Steam Optimization & Launch Revenue — "Great games still flop if Steam doesn't know who to show them to."
     * Proto (Violet #A855F7) — Unity 6 Production, Game Feel, QA & Shipping — "Clean architecture, crisp hit-stop, zero-drama builds."
   - Below the 2x2 grid: A horizontal 3-step numbered strip for studio-router:
     1. Inspect State (project.yaml + lifecycle stage)
     2. Route or Override (@brother or negative-routing classifier)
     3. Load Only What's Needed (zero context bloat)

4. INTERACTIVE 32-SKILL CATALOG & LAZY ENGINE DRAWER:
   - Header: "Explore the 32-Skill Catalog"
   - Controls bar: Live search input ("Search skills, triggers, or Unity workflows...") + 5 filter pills: "All (32)", "Pitch (7)", "Pilot (7)", "Profit (6)", "Proto (12)".
   - 3-column grid of compact skill cards showing: Brother color badge + Layer tag, Skill Name (JetBrains Mono), 1-sentence purpose, Upstream Heritage / MCP tool tag, and click-to-inspect detail drawer/modal.
   - Collapsible "Lazy-Loaded Non-Unity Engine Packs (6)" strip at the bottom showing Godot, Unreal, Bevy, Phaser, three.js, and Roblox marked "Unindexed until activated".

5. UNITY-FIRST & LAZY-ENGINE SPLIT CALLOUT:
   - 2-column comparison block:
     * Left ("Built for Unity 6 Out of the Box"): ScriptableObject-to-MonoBehaviour bridges, .asmdef boundaries, UI Toolkit MVVM, Unity CLI + com.unity.pipeline, Excalidraw/Tiled/LDtk pipelines, dryRun & Domain Reload rollback.
     * Right ("Using Godot, Unreal, Bevy, or Phaser? Zero Bloat."): Unindexed engines/ folder + one-command sync_adapters.py --engine godot swap while keeping Pitch, Pilot, and Profit intact.

6. IDEA-TO-SHIPPED-BUILD TIMELINE & LIVE SHOWCASE:
   - 4-phase horizontal/stepped Paid Prototype Pipeline walkthrough:
     * Phase 1: Spark to Brief (Pitch — Free Paper Prototype / Excalidraw)
     * Phase 2: Market Check & Vertical Slice Plan (Profit + Pilot — W.A.R. DNA & Tracer-Bullet Tickets)
     * Phase 3: Unity Production & Feel Loops (Proto + Pilot — $3 itch.io Slice & scope-check math)
     * Phase 4: Storefront Polish & Ship (Profit + Proto — Steam Playtest Demo, Next Fest & $14.99 Launch)
   - Spotlight card below: "Built With the Four Brothers — Hold Em Towers" showing a roguelike deckbuilder + Texas Hold 'Em + tower defense Unity 6 project currently in development for the Unity Fellowship using this exact workflow.

7. PUBLIC API / MCP GATEWAY, RIGOR MODES, SAFETY HOOKS & IDE MATRIX:
   - Two-column "Use It Like a Customer: Public API & Remote MCP" card comparing Free Public Tier (no key, IP rate-limited, full catalog + evaluators) vs Pro Tier (X-API-Key, live 21k+ Steam W.A.R. DNA comps, sentiment mining, emaillists.my funnel generation) with Antigravity / Claude Code / Codex snippet tabs.
   - 3-card Rigor Mode row: minimal (Default for Solo & Jams), standard (Vertical Slice to Early Access), full (Commercial Launch Prep).
   - Compact Safety Hooks bar (detect-gaps.sh, validate-commit.sh, pre/post-compact.sh, careful/guard/unfreeze) + 4-row IDE Support Matrix table (Antigravity, Claude Code, Codex, Cursor/Gemini CLI/Copilot).

8. FAQ ACCORDION, UPSTREAM CREDITS & FOOTER:
   - 5 expandable FAQ items addressing workflow flexibility, zero context bloat, cross-IDE adapters, parent workspace layout, and explicit confirmation/safety gates.
   - Open-source attribution block (Apache-2.0 / MIT clean-room notice + upstream acknowledgements) and clean footer linking GitHub, API Health, and GameDesignGuru.com.
```
