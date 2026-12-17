"""Brother 2 (Pilot) tools — deterministic /scope-check math, backward planning, and fellowship triage."""

from __future__ import annotations

from typing import Any, Dict, List


def pilot_scope_check(
    total_planned_baseline: int,
    implemented_baseline: int,
    discovered_additions: int = 0,
    cut_items: int = 0,
) -> Dict[str, Any]:
    """
    Deterministic Net Scope Change % formula:
    ((Implemented + Discovered - Cut) / TotalPlanned - 1) * 100
    Emits NOT ASSESSED when baseline denominator <= 0.
    """
    if total_planned_baseline <= 0:
        return {
            "brother": "pilot",
            "verdict": "NOT ASSESSED",
            "net_scope_change_pct": None,
            "reason": "Total Planned Baseline Items is 0 (placeholder headers only). Populate baseline items first.",
            "action_required": "Run @pitch one-page-gdd or @pilot to-tickets to lock baseline items.",
        }

    net_pct = round(
        (((implemented_baseline + discovered_additions - cut_items) / float(total_planned_baseline)) - 1.0) * 100.0,
        2,
    )
    if net_pct <= 0.0:
        verdict = "PASS"
        action = "Scope is within baseline. Proceed with current sprint tickets."
    elif net_pct <= 15.0:
        verdict = "CONCERNS"
        action = "Minor scope creep (+1% to +15%). Consider deferring non-critical items before milestone gate."
    else:
        verdict = "FAIL"
        action = "Scope growth exceeds +15%. Halt new feature work and run @pilot cut-list immediately."

    return {
        "brother": "pilot",
        "verdict": verdict,
        "net_scope_change_pct": net_pct,
        "inputs": {
            "total_planned_baseline": total_planned_baseline,
            "implemented_baseline": implemented_baseline,
            "discovered_additions": discovered_additions,
            "cut_items": cut_items,
        },
        "action_required": action,
    }


def pilot_backward_plan(
    game_title: str,
    core_loop: str,
    target_launch_price: float = 14.99,
) -> Dict[str, Any]:
    return {
        "brother": "pilot",
        "game_title": game_title,
        "core_loop": core_loop,
        "reverse_phases": [
            {
                "phase": "4 - Gold Build (Steam Launch)",
                "price_anchor": f"${target_launch_price:.2f}",
                "deliverables": [
                    "Full content breadth, achievements, localization & accessibility polish",
                    "8-dim QA soak pass + SteamPipe production release",
                ],
            },
            {
                "phase": "3 - Beta Build (Steam Playtest & Next Fest)",
                "price_anchor": "Free Steam Demo",
                "deliverables": [
                    "All core systems + meta-progression + FTUE tutorialization",
                    "Steam Coming Soon page + trailer + Next Fest creator wave",
                ],
            },
            {
                "phase": "2 - Alpha Build (Paid Vertical Slice)",
                "price_anchor": "$3.00 itch.io",
                "deliverables": [
                    "1 cohesive stylized run/tier with real audio, juice & save DTOs",
                    "Willingness-to-pay validation + Playtest Cohort feedback",
                ],
            },
            {
                "phase": "1 - Prototype Build (Paper / Greybox MVP)",
                "price_anchor": "Free itch.io WebGL",
                "deliverables": [
                    "Pure C# Core loop + clickable Excalidraw/UGUI shell",
                    "Outer Startup -> Showtime -> Shutdown flow + EditMode tests",
                ],
            },
        ],
    }


def pilot_fellowship_triage(
    days_remaining: int,
    candidate_features: List[str],
) -> Dict[str, Any]:
    fast_track = days_remaining <= 14
    deferred_keywords = ("sign in", "sign up", "login", "auth", "leaderboard", "multiplayer", "lobby", "achievements", "settings", "credits")
    critical_path: List[str] = []
    deferred_shell: List[str] = []

    for feat in candidate_features:
        if any(kw in feat.lower() for kw in deferred_keywords):
            deferred_shell.append(feat)
        else:
            critical_path.append(feat)

    return {
        "brother": "pilot",
        "days_remaining": days_remaining,
        "fast_track_triggered": fast_track,
        "critical_path": critical_path,
        "deferred_shell_meta": deferred_shell,
        "rule": (
            "Deadline <= 14 days: prioritize playable Core Loop + clean HUD + gameplay trailer + 12-month Paid Prototype roadmap; defer shell/auth screens."
            if fast_track
            else "Standard runway: follow Paid Prototype Pipeline sequentially."
        ),
    }
