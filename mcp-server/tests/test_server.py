"""Unit & integration tests for Four Brothers MCP Server and FastAPI gateway."""

from __future__ import annotations

import os
import sys
from pathlib import Path

from fastapi.testclient import TestClient

MCP_ROOT = Path(__file__).resolve().parent.parent
if str(MCP_ROOT) not in sys.path:
    sys.path.insert(0, str(MCP_ROOT))

from auth import rate_limiter  # noqa: E402
from http_server import app  # noqa: E402
from registry import handle_jsonrpc_message  # noqa: E402
from tools.pilot_tools import pilot_scope_check  # noqa: E402

client = TestClient(app)


def setup_function() -> None:
    rate_limiter.reset()
    os.environ.pop("FOUR_BROTHERS_PRO_KEYS", None)
    os.environ.pop("FOUR_BROTHERS_UPSTREAM_FREE_RPH", None)


def test_health_endpoint() -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"
    assert data["tools_count"] == 17


def test_catalog_and_route_endpoints() -> None:
    cat = client.get("/api/v1/catalog")
    assert cat.status_code == 200
    assert cat.json()["total"] == 32

    route = client.post("/api/v1/route", json={"prompt": "@proto build a Unity 6 parry vertical slice"})
    assert route.status_code == 200
    assert route.json()["dispatched_to"] == "proto"


def test_pilot_scope_check_edge_cases() -> None:
    na = pilot_scope_check(total_planned_baseline=0, implemented_baseline=0)
    assert na["verdict"] == "NOT ASSESSED"

    ok = pilot_scope_check(total_planned_baseline=10, implemented_baseline=8, discovered_additions=2, cut_items=0)
    assert ok["verdict"] == "PASS"
    assert ok["net_scope_change_pct"] == 0.0

    warn = pilot_scope_check(total_planned_baseline=10, implemented_baseline=9, discovered_additions=2, cut_items=0)
    assert warn["verdict"] == "CONCERNS"

    fail = pilot_scope_check(total_planned_baseline=10, implemented_baseline=10, discovered_additions=3, cut_items=0)
    assert fail["verdict"] == "FAIL"


def test_stdio_jsonrpc_dispatch() -> None:
    init_res = handle_jsonrpc_message({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    assert init_res is not None
    assert init_res["result"]["serverInfo"]["name"] == "four-brothers-mcp"

    tools_res = handle_jsonrpc_message({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    assert tools_res is not None
    assert len(tools_res["result"]["tools"]) == 17

    res_list = handle_jsonrpc_message({"jsonrpc": "2.0", "id": 3, "method": "resources/list", "params": {}})
    assert res_list is not None
    assert len(res_list["result"]["resources"]) == 3


def test_mcp_http_and_rate_limit_plus_pro_key() -> None:
    os.environ["FOUR_BROTHERS_UPSTREAM_FREE_RPH"] = "2"
    os.environ["FOUR_BROTHERS_PRO_KEYS"] = "pro_test_key_123"

    payload = {
        "jsonrpc": "2.0",
        "id": 10,
        "method": "tools/call",
        "params": {
            "name": "pitch_evaluate_concept",
            "arguments": {"game_name": "Hold Em Towers", "pitch_text": "Roguelike deckbuilder tower defense poker"},
        },
    }

    r1 = client.post("/mcp", json=payload)
    assert r1.status_code == 200
    assert r1.headers["X-RateLimit-Tier"] == "free"

    r2 = client.post("/mcp", json=payload)
    assert r2.status_code == 200

    r3 = client.post("/mcp", json=payload)
    assert r3.status_code == 429

    # Pro API key bypasses free cap
    r4 = client.post("/mcp", json=payload, headers={"X-API-Key": "pro_test_key_123"})
    assert r4.status_code == 200
    assert r4.headers["X-RateLimit-Tier"] == "pro"

    # Invalid API key returns 401
    r5 = client.post("/mcp", json=payload, headers={"X-API-Key": "bad_key"})
    assert r5.status_code == 401
