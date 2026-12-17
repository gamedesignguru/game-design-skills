# 01_Brand_Bible — Four Brothers Framework (`skills.gamedesignguru.com`)

## 1. Visual Direction: Hybrid GDG Workbench
Blends the dark-mode precision of `code.gamedesignguru.com` and `emaillists.my` with the searchable utility of `gamedev-skills.github.io` and four distinct cel-shaded character anchors.

### Core Surface & Typography Tokens (`code.gamedesignguru.com` DNA)
| Token | Hex / Value | OKLCH | Usage |
| :--- | :--- | :--- | :--- |
| `--background` | `#09090B` | `oklch(0.145 0.005 285.9)` | Primary page canvas |
| `--surface-dim` / `--card` | `#131315` | `oklch(0.176 0.004 285.9)` | Cards, character panels, matrix cells |
| `--popover` | `#18181B` | `oklch(0.21 0.004 285.9)` | Modals, drawers, dropdowns |
| `--border` | `#27272A` | `oklch(0.27 0.006 286.0)` | 1px crisp structural hairlines |
| `--foreground` | `#FAFAFA` | `oklch(0.985 0 0)` | Primary headlines & body |
| `--muted-foreground` | `#A1A1AA` | `oklch(0.712 0.005 286.1)` | Descriptions & secondary labels |
| `--code-bg` | `#030303` | `oklch(0.115 0 0)` | Terminal Quick Start & JSON/CLI blocks |
| `--radius` | `0.25rem` (`4px`–`6px`) | — | Crisp technical workbench corners |
| **Dot-Grid Hero Backdrop** | `20px × 20px` subtle dots | `oklch(0.5 0.025 265 / 0.22)` | Subtle depth behind Hero & Quick Start |

### Typography
- **Display & UI Sans**: `Geist` (fallback `Inter`, `ui-sans-serif`, `system-ui`, `sans-serif`) — tight tracking on headlines (`-0.02em`), clean `1.6` body readability.
- **Technical & Badges Mono**: `JetBrains Mono` (`ui-monospace`, `monospace`) — uppercase `12px` eyebrows (`label-caps`, `0.05em` letter spacing), CLI install snippets, skill IDs, and MCP JSON payloads.

---

## 2. The Four Brothers Character & Accent System

All four portraits share a **cohesive cel-shaded 2D anime-inspired editorial illustration style** anchored by canonical `C:\gdg_designdojo\Profit_Idle_Slight_Smile.png` (clean dark ink outlines, warm medium-brown skin tone, neat short dark beard, expressive dark brown eyes, family resemblance as four brothers, isolated chest-up portrait framing).

| Brother | Studio Role | Accent Hex | Glow Token | Outfit & Accessories | Hex Emblem Icon | Core Promise |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Pitch** | Creative Director & Worldbuilder | `#F59E0B` (Warm Amber) | `rgba(245, 158, 11, 0.25)` | Dark charcoal tailored creative field jacket over black crew neck, subtle amber trim stitching, thin dark-rimmed glasses, short styled hair | Compass / Fountain Nib | *"Don't open Unity until the core loop actually works on paper."* |
| **Pilot** | Producer & Scope Guardian | `#06B6D4` (Crisp Cyan) | `rgba(6, 182, 212, 0.25)` | Dark slate tactical/flight utility vest over fitted black long-sleeve tech shirt, subtle cyan piping, sleek single-ear comms headset, clean fade | Radar / Wings | *"Scope creep kills more indie games than bad code."* |
| **Profit** | Commercial Strategist | `#10B981` (Emerald Green) | `rgba(16, 185, 129, 0.25)` | **Canonical**: `Profit_Idle_Slight_Smile.png` — black zip hoodie + black baseball cap | Upward Hex Arrow | *"Great games still flop if Steam doesn't know who to show them to."* |
| **Proto** | Lead Unity 6 Engineer | `#A855F7` (Electric Violet) | `rgba(168, 85, 247, 0.25)` | Obsidian streetwear techwear jacket with high collar, subtle violet seam accents, over-ear dev headphones around neck, tousled short hair | 3D Cube / Wrench | *"Clean architecture, crisp hit-stop, zero-drama builds."* |

---

## 3. UI Component Guardrails
- **Character Cards**: Dark `#131315` surface with `1px solid #27272A` border, brother accent top hairline (`2px`) + subtle hover radial glow behind the portrait frame, portrait cleanly cropped bust-up with subtle dark vignette/backdrop integration so white studio cutouts sit seamlessly inside dark badge frames.
- **No Unnecessary Chrome**: Prefer monospace micro-tags (`[01] PITCH`, `7 SKILLS`, `DONE / BLOCKED`) and crisp 1px dividers over heavy drop shadows or glossy gradients.
- **Copy Affordances**: Every CLI command, `@brother` sample prompt, and MCP JSON/TOML block must have a one-click Copy button with immediate `"Copied"` state feedback.
