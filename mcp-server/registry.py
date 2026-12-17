"""
Shared tool & resource registry used by both stdio_server.py (local MCP)
and http_server.py (public REST + Streamable HTTP /mcp).
"""

from __future__ import annotations

import json
from typing import Any, Callable, Dict, List

from services.market_intel import list_framework_resources, read_framework_resource
from tools.pilot_tools import pilot_backward_plan, pilot_fellowship_triage, pilot_scope_check
from tools.pitch_tools import pitch_evaluate_concept, pitch_scope_traps
from tools.profit_tools import (
    profit_find_comps,
    profit_funnel_emails,
    profit_genre_benchmarks,
    profit_lead_magnets,
    profit_steam_positioning,
    profit_steam_search,
    profit_steam_sentiment,
)
from tools.proto_tools import proto_feel_playability_rubric, proto_unity_preflight
from tools.router_tools import studio_get_skill, studio_list_skills, studio_route_task

UPSTREAM_INTEL_TOOLS = {
    "pitch_evaluate_concept",
    "profit_find_comps",
    "profit_steam_positioning",
    "profit_steam_search",
    "profit_steam_sentiment",
    "profit_genre_benchmarks",
    "profit_funnel_emails",
}

TOOL_DEFINITIONS: List[Dict[str, Any]] = [
    {
        "name": "studio_route_task",
        "description": "Route a game-dev prompt to Pitch, Pilot, Profit, Proto, or a lazy engine pack with negative-routing checks.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "prompt": {"type": "string"},
                "project_stage": {"type": "string", "default": "IDEA"},
                "engine": {"type": "string", "default": "unity"},
            },
            "required": ["prompt"],
        },
    },
    {
        "name": "studio_list_skills",
        "description": "List canonical Four Brothers skills filtered by brother or search query.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "brother": {"type": "string"},
                "query": {"type": "string", "default": ""},
            },
        },
    },
    {
        "name": "studio_get_skill",
        "description": "Retrieve full SKILL.md metadata and playbook for any canonical Four Brothers skill.",
        "inputSchema": {
            "type": "object",
            "properties": {"skill_name": {"type": "string"}},
            "required": ["skill_name"],
        },
    },
    {
        "name": "pitch_evaluate_concept",
        "description": "Brother 1 (Pitch): Extract 5D SCOPE vector, complexity points (Usp), W.A.R. DNA, and scope traps.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "pitch_text": {"type": "string"},
                "game_name": {"type": "string", "default": "Untitled Concept"},
                "target_price": {"type": "number", "default": 14.99},
            },
            "required": ["pitch_text"],
        },
    },
    {
        "name": "pitch_scope_traps",
        "description": "Brother 1 (Pitch): Detect open-world, real-time netcode, or custom voxel simulation traps.",
        "inputSchema": {
            "type": "object",
            "properties": {"pitch_text": {"type": "string"}},
            "required": ["pitch_text"],
        },
    },
    {
        "name": "pilot_scope_check",
        "description": "Brother 2 (Pilot): Compute deterministic Net Scope Change % and emit PASS, CONCERNS, FAIL, or NOT ASSESSED.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "total_planned_baseline": {"type": "integer"},
                "implemented_baseline": {"type": "integer"},
                "discovered_additions": {"type": "integer", "default": 0},
                "cut_items": {"type": "integer", "default": 0},
            },
            "required": ["total_planned_baseline", "implemented_baseline"],
        },
    },
    {
        "name": "pilot_backward_plan",
        "description": "Brother 2 (Pilot): Generate a 4-phase reverse production plan (Gold -> Beta -> Alpha -> Prototype).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "game_title": {"type": "string"},
                "core_loop": {"type": "string"},
                "target_launch_price": {"type": "number", "default": 14.99},
            },
            "required": ["game_title", "core_loop"],
        },
    },
    {
        "name": "pilot_fellowship_triage",
        "description": "Brother 2 (Pilot): Split features into Critical Path vs Deferred Shell/Meta when a deadline <= 14 days away.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "days_remaining": {"type": "integer"},
                "candidate_features": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["days_remaining", "candidate_features"],
        },
    },
    {
        "name": "profit_find_comps",
        "description": "Brother 3 (Profit): Score a pitch across the 6-Genre W.A.R. DNA and query Steam comps.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "pitch_text": {"type": "string"},
                "preferred_genres": {"type": "array", "items": {"type": "string"}},
                "limit": {"type": "integer", "default": 6},
                "min_reviews": {"type": "integer", "default": 50},
                "max_price": {"type": "number"},
            },
            "required": ["pitch_text"],
        },
    },
    {
        "name": "profit_steam_positioning",
        "description": "Brother 3 (Profit): Generate Steam capsule cue, short-description hook, 45s trailer beats, and tags.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "game_title": {"type": "string"},
                "pitch_text": {"type": "string"},
                "target_players": {"type": "string", "default": ""},
                "max_comps": {"type": "integer", "default": 4},
            },
            "required": ["game_title", "pitch_text"],
        },
    },
    {
        "name": "profit_steam_search",
        "description": "Brother 3 (Profit): Search Strapi catalog and live Steam Store for comparable titles.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "max_results": {"type": "integer", "default": 8},
                "min_reviews": {"type": "integer", "default": 20},
                "genre_filter": {"type": "string", "default": ""},
            },
            "required": ["query"],
        },
    },
    {
        "name": "profit_steam_sentiment",
        "description": "Brother 3 (Profit): Extract positive praise themes and negative friction themes from live Steam reviews.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "appid": {"type": "integer"},
                "review_limit": {"type": "integer", "default": 40},
                "review_type": {"type": "string", "default": "all"},
                "language": {"type": "string", "default": "english"},
            },
            "required": ["appid"],
        },
    },
    {
        "name": "profit_genre_benchmarks",
        "description": "Brother 3 (Profit): Fetch 6-Genre W.A.R. archetype playbooks and financial viability benchmarks.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "genre": {"type": "string", "default": "strategy"},
                "era": {"type": "string", "default": "modern_2020_plus"},
            },
        },
    },
    {
        "name": "profit_funnel_emails",
        "description": "Brother 3 (Profit): Generate stage-matched email funnels (paper_prototype, paid_playtest, steam_demo, steam_launch) in Markdown + Sheet rows.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "game_title": {"type": "string"},
                "pitch_text": {"type": "string", "default": ""},
                "stage": {"type": "string", "default": "paper_prototype"},
                "comp_hook": {"type": "string", "default": ""},
                "lead_magnet": {"type": "string", "default": ""},
                "itch_url": {"type": "string", "default": "{{itch_url}}"},
                "steam_url": {"type": "string", "default": "{{steam_url}}"},
            },
            "required": ["game_title"],
        },
    },
    {
        "name": "profit_lead_magnets",
        "description": "Brother 3 (Profit): Recommend zero-cost genre-fit lead magnets for player list capture.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "game_title": {"type": "string"},
                "genre": {"type": "string"},
                "core_hook": {"type": "string"},
                "target_players": {"type": "string", "default": ""},
                "competitor_appids": {"type": "array", "items": {"type": "integer"}},
            },
            "required": ["game_title", "genre", "core_hook"],
        },
    },
    {
        "name": "proto_unity_preflight",
        "description": "Brother 4 (Proto): Validate Unity 6 project path against Windows MAX_PATH and com.unity.pipeline checklist.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "project_path": {"type": "string"},
                "unity_version": {"type": "string", "default": "6000.3.10f1"},
                "target_platform": {"type": "string", "default": "WebGL"},
            },
            "required": ["project_path"],
        },
    },
    {
        "name": "proto_feel_playability_rubric",
        "description": "Brother 4 (Proto): Score 7-dim (/14) game feel and 6-dim (/12) playability and return top 3 fixes.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "feel_scores": {"type": "object"},
                "playability_scores": {"type": "object"},
            },
            "required": ["feel_scores", "playability_scores"],
        },
    },
]

TOOL_HANDLERS: Dict[str, Callable[..., Dict[str, Any]]] = {
    "studio_route_task": studio_route_task,
    "studio_list_skills": studio_list_skills,
    "studio_get_skill": studio_get_skill,
    "pitch_evaluate_concept": pitch_evaluate_concept,
    "pitch_scope_traps": pitch_scope_traps,
    "pilot_scope_check": pilot_scope_check,
    "pilot_backward_plan": pilot_backward_plan,
    "pilot_fellowship_triage": pilot_fellowship_triage,
    "profit_find_comps": profit_find_comps,
    "profit_steam_positioning": profit_steam_positioning,
    "profit_steam_search": profit_steam_search,
    "profit_steam_sentiment": profit_steam_sentiment,
    "profit_genre_benchmarks": profit_genre_benchmarks,
    "profit_funnel_emails": profit_funnel_emails,
    "profit_lead_magnets": profit_lead_magnets,
    "proto_unity_preflight": proto_unity_preflight,
    "proto_feel_playability_rubric": proto_feel_playability_rubric,
}


def execute_tool(name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
    handler = TOOL_HANDLERS.get(name)
    if handler is None:
        raise ValueError(f"Unknown tool: {name}")
    return handler(**(arguments or {}))


def handle_jsonrpc_message(request: Dict[str, Any]) -> Dict[str, Any] | None:
    req_id = request.get("id")
    method = request.get("method")
    params = request.get("params") or {}

    if method == "notifications/initialized":
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}, "resources": {}},
                "serverInfo": {"name": "four-brothers-mcp", "version": "1.0.0"},
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOL_DEFINITIONS}}
    if method == "tools/call":
        tool_name = params.get("name", "")
        arguments = params.get("arguments") or {}
        try:
            result_obj = execute_tool(tool_name, arguments)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": json.dumps(result_obj, indent=2)}]},
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "isError": True,
                    "content": [{"type": "text", "text": json.dumps({"error": str(exc)})}],
                },
            }
    if method == "resources/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"resources": list_framework_resources()}}
    if method == "resources/read":
        uri = params.get("uri", "")
        res = read_framework_resource(uri)
        if res is None:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32602, "message": f"Resource not found: {uri}"}}
        return {"jsonrpc": "2.0", "id": req_id, "result": {"contents": [res]}}

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }
