"""Brother 4 (Proto) tools — Unity 6 preflight checks and 7-dim Feel / 6-dim Playability rubric."""

from __future__ import annotations

from typing import Any, Dict, List


def proto_unity_preflight(
    project_path: str,
    unity_version: str = "6000.3.10f1",
    target_platform: str = "WebGL",
) -> Dict[str, Any]:
    path_len = len(project_path)
    max_path_risk = path_len > 70
    recommendations: List[str] = []

    if max_path_risk:
        recommendations.append(
            f"Project path length is {path_len} chars. Move live Unity project to a short root path like C:\\_projects\\MyGame to prevent Windows 260-char MAX_PATH Bee/PackageCache failures."
        )
    else:
        recommendations.append("Project path length is safe for Windows MAX_PATH.")

    recommendations.extend(
        [
            "Run `unity preflight` before creating/opening projects to verify auth and license.",
            "Strip unused default packages (`com.unity.purchasing`, `com.unity.ads`, `com.unity.analytics`, `com.unity.xr.legacyinputhelpers`) if unused in Phase 1.",
            "Install `com.unity.pipeline` and target `unity command --project-path <path>` directly (~seconds vs slow bare `unity status`).",
            "Keep pure game rules inside an isolated `Core` .asmdef backed by EditMode tests.",
        ]
    )

    if target_platform.lower() == "webgl":
        recommendations.append("For itch.io WebGL: enable Decompression Fallback and verify third-party scripting AOT registrations (e.g. MoonSharp UserData).")

    return {
        "brother": "proto",
        "project_path": project_path,
        "path_length": path_len,
        "max_path_risk": max_path_risk,
        "unity_version": unity_version,
        "target_platform": target_platform,
        "checklist": recommendations,
    }


def proto_feel_playability_rubric(
    feel_scores: Dict[str, int],
    playability_scores: Dict[str, int],
) -> Dict[str, Any]:
    feel_dims = (
        "input_responsiveness",
        "hit_stop",
        "camera_trauma",
        "squash_stretch",
        "anticipation_follow_through",
        "audio_punch",
        "state_telegraphing",
    )
    play_dims = (
        "ten_sec_legibility",
        "hud_clarity",
        "error_recovery",
        "pacing_downtime",
        "fairness_telegraphing",
        "replay_friction",
    )

    normalized_feel = {d: max(0, min(2, int(feel_scores.get(d, 0)))) for d in feel_dims}
    normalized_play = {d: max(0, min(2, int(playability_scores.get(d, 0)))) for d in play_dims}

    feel_total = sum(normalized_feel.values())
    play_total = sum(normalized_play.values())

    weak_feel = [k for k, v in normalized_feel.items() if v == 0]
    weak_play = [k for k, v in normalized_play.items() if v == 0]

    return {
        "brother": "proto",
        "feel_score": f"{feel_total}/14",
        "playability_score": f"{play_total}/12",
        "feel_breakdown": normalized_feel,
        "playability_breakdown": normalized_play,
        "priority_fixes": (weak_play + weak_feel)[:3],
        "verdict": "SHIP_READY" if (feel_total >= 10 and play_total >= 9) else "NEEDS_JUICE_AND_CLARITY_PASS",
    }
