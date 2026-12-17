"""
Sliding-window IP rate limiter and optional X-API-Key Pro tier verification
for the public Four Brothers REST API & Streamable HTTP MCP gateway.
"""

from __future__ import annotations

import os
import time
from collections import defaultdict, deque
from dataclasses import dataclass
from typing import Deque, Dict, Optional, Set, Tuple

from fastapi import HTTPException, Request


@dataclass(frozen=True)
class AccessContext:
    tier: str  # "free" | "pro"
    client_id: str
    limit_per_hour: int
    remaining: int
    reset_epoch: int


class RateLimiter:
    def __init__(self) -> None:
        self._buckets: Dict[str, Deque[float]] = defaultdict(deque)

    def reset(self) -> None:
        self._buckets.clear()

    def _pro_keys(self) -> Set[str]:
        raw = os.getenv("FOUR_BROTHERS_PRO_KEYS", "")
        return {k.strip() for k in raw.split(",") if k.strip()}

    def check(self, request: Request, *, is_upstream_intel: bool = False) -> AccessContext:
        api_key = request.headers.get("X-API-Key", "").strip()
        pro_keys = self._pro_keys()

        now = time.time()
        window_seconds = 3600.0

        if api_key:
            if api_key not in pro_keys:
                raise HTTPException(status_code=401, detail="Invalid X-API-Key.")
            limit = int(os.getenv("FOUR_BROTHERS_PRO_RPH", "1000"))
            bucket_key = f"pro:{api_key[:12]}"
            tier = "pro"
        else:
            forwarded = request.headers.get("X-Forwarded-For", "").split(",")[0].strip()
            ip = forwarded or (request.client.host if request.client else "unknown")
            limit = (
                int(os.getenv("FOUR_BROTHERS_UPSTREAM_FREE_RPH", "15"))
                if is_upstream_intel
                else int(os.getenv("FOUR_BROTHERS_FREE_RPM", "60")) * 10
            )
            scope = "upstream" if is_upstream_intel else "local"
            bucket_key = f"free:{scope}:{ip}"
            tier = "free"

        q = self._buckets[bucket_key]
        cutoff = now - window_seconds
        while q and q[0] < cutoff:
            q.popleft()

        if len(q) >= limit:
            reset_epoch = int((q[0] + window_seconds) if q else (now + window_seconds))
            raise HTTPException(
                status_code=429,
                detail=(
                    f"Rate limit exceeded for {tier} tier ({limit}/hour). "
                    "Pass a valid X-API-Key header for Pro tier quota."
                ),
                headers={
                    "X-RateLimit-Tier": tier,
                    "X-RateLimit-Limit": str(limit),
                    "X-RateLimit-Remaining": "0",
                    "X-RateLimit-Reset": str(reset_epoch),
                },
            )

        q.append(now)
        remaining = max(0, limit - len(q))
        reset_epoch = int((q[0] + window_seconds) if q else (now + window_seconds))
        return AccessContext(
            tier=tier,
            client_id=bucket_key,
            limit_per_hour=limit,
            remaining=remaining,
            reset_epoch=reset_epoch,
        )


rate_limiter = RateLimiter()
