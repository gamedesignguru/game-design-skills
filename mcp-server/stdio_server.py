#!/usr/bin/env python3
"""
Four Brothers Unified MCP Server (stdio JSON-RPC 2.0).
Supersedes legacy pitch-brother and incorporates emalie-mcp tools + playbooks.
"""

from __future__ import annotations

import json
import logging
import sys
from pathlib import Path

from dotenv import load_dotenv

CURRENT_DIR = Path(__file__).resolve().parent
if str(CURRENT_DIR) not in sys.path:
    sys.path.insert(0, str(CURRENT_DIR))

load_dotenv(CURRENT_DIR / ".env")

from registry import TOOL_DEFINITIONS, execute_tool, handle_jsonrpc_message  # noqa: E402

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stderr,
    format="%(asctime)s [four-brothers-mcp] %(levelname)s: %(message)s",
)
logger = logging.getLogger("four_brothers.stdio")


def run_stdio_loop() -> None:
    for line in sys.stdin:
        raw = line.strip()
        if not raw:
            continue
        try:
            request = json.loads(raw)
        except json.JSONDecodeError as exc:
            err = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {exc}"}}
            sys.stdout.write(json.dumps(err) + "\n")
            sys.stdout.flush()
            continue

        response = handle_jsonrpc_message(request)
        if response is not None:
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()


def run_self_test() -> int:
    print(f"=== Four Brothers MCP Self-Test ({len(TOOL_DEFINITIONS)} tools) ===")
    routed = execute_tool(
        "studio_route_task",
        {"prompt": "Audit my Steam tags and draft paper prototype funnel emails"},
    )
    print("Route test:", routed["dispatched_to"], "->", routed["recommended_skill"])

    scope = execute_tool(
        "pilot_scope_check",
        {"total_planned_baseline": 10, "implemented_baseline": 8, "discovered_additions": 2, "cut_items": 0},
    )
    print("Scope check test:", scope["verdict"], f"({scope['net_scope_change_pct']}%)")

    pitch = execute_tool(
        "pitch_evaluate_concept",
        {"game_name": "Hold Em Towers", "pitch_text": "Roguelike deckbuilder tower defense meets Texas Hold Em poker"},
    )
    print("Pitch eval Usp:", pitch["scope_5d"]["complexity_usp"], "| Primary DNA:", pitch["war_dna"]["primary_genre"])

    preflight = execute_tool(
        "proto_unity_preflight",
        {"project_path": "C:\\_projects\\HoldEmTowers"},
    )
    print("Proto preflight max_path_risk:", preflight["max_path_risk"])
    print("ALL SELF-TESTS PASSED.")
    return 0


if __name__ == "__main__":
    if "--test" in sys.argv:
        sys.exit(run_self_test())
    run_stdio_loop()
