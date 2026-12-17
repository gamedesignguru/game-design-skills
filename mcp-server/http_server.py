#!/usr/bin/env python3
"""
Four Brothers Public REST API & Streamable HTTP MCP Gateway.
Designed for WSL staging (127.0.0.1:3020) and OCI Micro blue-green production.
"""

from __future__ import annotations

import logging
import os
import sys
from pathlib import Path
from typing import Any, Dict, Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

CURRENT_DIR = Path(__file__).resolve().parent
if str(CURRENT_DIR) not in sys.path:
    sys.path.insert(0, str(CURRENT_DIR))

load_dotenv(CURRENT_DIR / ".env")

from auth import AccessContext, rate_limiter  # noqa: E402
from registry import (  # noqa: E402
    TOOL_DEFINITIONS,
    UPSTREAM_INTEL_TOOLS,
    execute_tool,
    handle_jsonrpc_message,
)
from tools.router_tools import studio_get_skill, studio_list_skills, studio_route_task  # noqa: E402

logger = logging.getLogger("four_brothers.http")

app = FastAPI(
    title="Four Brothers Framework Public API & MCP Gateway",
    version="1.0.0",
    description="Unified REST + Streamable HTTP MCP API for Pitch, Pilot, Profit, and Proto.",
)

cors_origins = [
    o.strip()
    for o in os.getenv(
        "FOUR_BROTHERS_CORS_ORIGINS",
        "https://skills.gamedesignguru.com,https://gamedesignguru.github.io,http://localhost:5173,http://127.0.0.1:3018",
    ).split(",")
    if o.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)


class RouteRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=2000)
    project_stage: str = "IDEA"
    engine: str = "unity"


def _apply_rate_headers(response: Response, ctx: AccessContext) -> None:
    response.headers["X-RateLimit-Tier"] = ctx.tier
    response.headers["X-RateLimit-Limit"] = str(ctx.limit_per_hour)
    response.headers["X-RateLimit-Remaining"] = str(ctx.remaining)
    response.headers["X-RateLimit-Reset"] = str(ctx.reset_epoch)


@app.get("/health")
def health() -> Dict[str, Any]:
    return {
        "status": "ok",
        "service": "four-brothers-mcp",
        "tools_count": len(TOOL_DEFINITIONS),
        "strapi_configured": bool(os.getenv("STRAPI_API_TOKEN", "").strip()),
    }


@app.get("/api/v1/catalog")
def get_catalog(
    request: Request,
    response: Response,
    brother: Optional[str] = None,
    query: str = "",
) -> Dict[str, Any]:
    ctx = rate_limiter.check(request, is_upstream_intel=False)
    _apply_rate_headers(response, ctx)
    data = studio_list_skills(brother=brother, query=query)
    return {"tier": ctx.tier, **data}


@app.get("/api/v1/skills/{skill_name}")
def get_skill(skill_name: str, request: Request, response: Response) -> Dict[str, Any]:
    ctx = rate_limiter.check(request, is_upstream_intel=False)
    _apply_rate_headers(response, ctx)
    res = studio_get_skill(skill_name)
    if not res.get("found"):
        raise HTTPException(status_code=404, detail=res.get("error", "Skill not found"))
    return {"tier": ctx.tier, **res}


@app.post("/api/v1/route")
def route_prompt(body: RouteRequest, request: Request, response: Response) -> Dict[str, Any]:
    ctx = rate_limiter.check(request, is_upstream_intel=False)
    _apply_rate_headers(response, ctx)
    result = studio_route_task(prompt=body.prompt, project_stage=body.project_stage, engine=body.engine)
    return {"tier": ctx.tier, **result}


@app.post("/api/v1/tools/{tool_name}")
def call_tool_rest(
    tool_name: str,
    payload: Dict[str, Any],
    request: Request,
    response: Response,
) -> Dict[str, Any]:
    is_upstream = tool_name in UPSTREAM_INTEL_TOOLS
    ctx = rate_limiter.check(request, is_upstream_intel=is_upstream)
    _apply_rate_headers(response, ctx)
    try:
        output = execute_tool(tool_name, payload)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except TypeError as exc:
        raise HTTPException(status_code=400, detail=f"Invalid tool arguments: {exc}") from exc
    return {"tier": ctx.tier, "tool": tool_name, "result": output}


@app.post("/mcp")
def mcp_streamable_http(payload: Dict[str, Any], request: Request, response: Response) -> Dict[str, Any]:
    method = payload.get("method", "")
    params = payload.get("params") or {}
    tool_name = params.get("name", "") if method == "tools/call" else ""
    is_upstream = tool_name in UPSTREAM_INTEL_TOOLS
    ctx = rate_limiter.check(request, is_upstream_intel=is_upstream)
    _apply_rate_headers(response, ctx)

    rpc_response = handle_jsonrpc_message(payload)
    if rpc_response is None:
        return {"ok": True}
    return rpc_response


if __name__ == "__main__":
    import uvicorn

    host = os.getenv("FOUR_BROTHERS_HOST", "127.0.0.1")
    port = int(os.getenv("FOUR_BROTHERS_PORT", "3020"))
    uvicorn.run("http_server:app", host=host, port=port, reload=False)
