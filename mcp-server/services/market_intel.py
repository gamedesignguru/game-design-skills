"""
Portable Market Intelligence & W.A.R. DNA Service for Four Brothers MCP & REST API.
Ports and unifies emalie-mcp intelligence cleanly with zero private repo imports:
- Uses Strapi 5 (/api/v1/dna/match, /api/v1/dna/benchmarks, /api/games) via env vars when configured.
- Uses public Steam Store / IUserReviewsService APIs for live competitor & sentiment data.
- Falls back gracefully to deterministic local W.A.R. DNA scoring when Strapi is offline/unauthenticated.
"""

from __future__ import annotations

import json
import logging
import os
import re
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import requests

logger = logging.getLogger("four_brothers.market_intel")

MCP_DIR = Path(__file__).resolve().parent.parent
FRAMEWORKS_DIR = MCP_DIR / "frameworks"
CACHE_DB_PATH = Path(os.getenv("FOUR_BROTHERS_CACHE_DB", str(MCP_DIR / "data" / "steam_cache.db")))
CACHE_TTL_SEC = int(os.getenv("FOUR_BROTHERS_CACHE_TTL_SEC", str(24 * 3600)))

FRAMEWORK_RESOURCES = [
    {
        "uri": "four-brothers://frameworks/six-game-genres",
        "name": "Six Game Genres & W.A.R. DNA Architecture",
        "description": "Canonical 0-10 Six Game Genres spectrum (Shooters, Survivors, Search, Strategy, Speakers, Sellers) and 3 independent macro axes.",
        "mimeType": "text/markdown",
        "filename": "01_Six_Game_Genres_WAR_DNA.md",
    },
    {
        "uri": "four-brothers://frameworks/indie-dev-email-marketing",
        "name": "Indie Dev Email Marketing (Target -> Transform -> Transact)",
        "description": "Solo indie marketing playbook: Person/Purpose/People -> Objective/Opportunities/Outcome -> Notice/Know-How/Need.",
        "mimeType": "text/markdown",
        "filename": "02_Indie_Dev_Email_Marketing.md",
    },
    {
        "uri": "four-brothers://frameworks/paid-prototype-pipeline",
        "name": "The Paid Prototype Pipeline",
        "description": "4-stage validation funnel: Paper Prototype (free itch.io) -> Paid Playtest ($2-$10) -> Steam Demo -> Commercial Launch.",
        "mimeType": "text/markdown",
        "filename": "03_Paid_Prototype_Pipeline.md",
    },
]

SIX_GENRE_PLAYBOOKS: Dict[str, Dict[str, Any]] = {
    "shooters": {
        "archetype": "Shooters (Precision Action, FPS/TPS, Boomer Shooter, Precision Platformer, Rhythm/Arcade)",
        "macro_affinity": "engine_building (Skill & Gear Mastery)",
        "lead_magnet_hook": "Speedrun / Boss-Rush Challenge Seed + Exclusive Challenge Mode Build",
        "capsule_cue": "High-contrast silhouette in motion, readable weapon/movement trail, bold kinetic title.",
        "steam_keywords": ["shooter", "fps", "bullet hell", "platformer", "rhythm", "arcade", "boomer shooter", "score", "parry"],
        "median_price_usd": 14.99,
    },
    "survivors": {
        "archetype": "Survivors (Bullet Heaven, Horde Survival, Action Roguelite, Extraction)",
        "macro_affinity": "engine_building (Compounding Build Synergies)",
        "lead_magnet_hook": "Day-1 Meta Synergy Cheatsheet + Secret Unlockable Character/Seed",
        "capsule_cue": "Central hero ringed by readable enemy swarm + glowing upgrade explosion.",
        "steam_keywords": ["survivors", "roguelike", "roguelite", "vampire", "horde", "bullet heaven", "arena", "wave"],
        "median_price_usd": 7.99,
    },
    "search": {
        "archetype": "Search (Metroidvania, Mystery, Detective, Puzzle Adventure, Extraction Exploration)",
        "macro_affinity": "problem_solving (Discovery & Clue Synthesis)",
        "lead_magnet_hook": "Illustrated World/Mystery Map Poster + Pre-Launch Lore Case File",
        "capsule_cue": "Atmospheric threshold/mystery object lit by strong focal glow; evokes curiosity.",
        "steam_keywords": ["metroidvania", "mystery", "detective", "puzzle", "exploration", "secrets", "dungeon"],
        "median_price_usd": 14.99,
    },
    "strategy": {
        "archetype": "Strategy (Deckbuilders, Turn-Based Tactics, Tower Defense, Auto-Battlers, 4X)",
        "macro_affinity": "problem_solving (Tactical & Combinatorial Optimization)",
        "lead_magnet_hook": "Daily Seed Tactical Challenge + Founding Strategist Card/Unit Guide",
        "capsule_cue": "Crisp iconic piece/card/grid focal point + clear clean typography (avoid text clutter).",
        "steam_keywords": ["strategy", "deckbuilder", "tactical", "turn-based", "tower defense", "auto battler", "card", "poker"],
        "median_price_usd": 14.99,
    },
    "speakers": {
        "archetype": "Speakers (Visual Novels, Narrative RPGs, Choice-Driven Indie Adventures)",
        "macro_affinity": "role_playing (Persuasion, Identity & Relationship Stakes)",
        "lead_magnet_hook": "Prequel Short Story / Digital Artbook + Composer OST Sampler (2 Tracks)",
        "capsule_cue": "Expressive lead character face(s) framing emotional tension + distinct typographic identity.",
        "steam_keywords": ["narrative", "visual novel", "story rich", "choices matter", "rpg", "dating sim", "dialogue"],
        "median_price_usd": 12.99,
    },
    "sellers": {
        "archetype": "Sellers (Cozy Sim, Shopkeeper, Tycoon, Farming, Colony/Automation Economy)",
        "macro_affinity": "role_playing / engine_building (Trade, Restoration & Cozy Loops)",
        "lead_magnet_hook": "Downloadable Lookbook / Shop Blueprint Pack + VIP In-Game Decor Item",
        "capsule_cue": "Warm inviting storefront/base vignette packed with tangible craftable details.",
        "steam_keywords": ["cozy", "management", "simulation", "shopkeeper", "farming", "automation", "tycoon", "crafting"],
        "median_price_usd": 14.99,
    },
}

SENTIMENT_THEMES = {
    "core_loop_and_feel": ["fun", "addicting", "addictive", "satisfying", "combat", "gameplay", "loop", "progression", "responsive"],
    "coop_and_multiplayer": ["friends", "co-op", "coop", "multiplayer", "server", "lobby", "solo"],
    "content_and_replayability": ["content", "hours", "replay", "endgame", "updates", "roadmap", "variety", "repetitive", "short"],
    "friction_ui_and_onboarding": ["ui", "inventory", "tutorial", "confusing", "clunky", "tedious", "grind", "grindy", "slow", "menu"],
    "stability_and_performance": ["bug", "bugs", "crash", "crashes", "lag", "fps", "stutter", "optimization", "glitch"],
    "aesthetics_and_value": ["art", "pixel", "music", "soundtrack", "atmosphere", "cozy", "price", "worth", "gem"],
}


def _strapi_url() -> str:
    return os.getenv("STRAPI_URL", "https://strapi.gamedesignguru.com").strip().rstrip("/")


def _strapi_token() -> str:
    return os.getenv("STRAPI_API_TOKEN", "").strip()


def _strapi_headers() -> Dict[str, str]:
    headers = {"Content-Type": "application/json"}
    token = _strapi_token()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def list_framework_resources() -> List[Dict[str, Any]]:
    return [
        {
            "uri": r["uri"],
            "name": r["name"],
            "description": r["description"],
            "mimeType": r["mimeType"],
        }
        for r in FRAMEWORK_RESOURCES
    ]


def read_framework_resource(uri: str) -> Optional[Dict[str, Any]]:
    for r in FRAMEWORK_RESOURCES:
        if r["uri"] == uri:
            path = FRAMEWORKS_DIR / r["filename"]
            if path.exists():
                return {"uri": r["uri"], "mimeType": r["mimeType"], "text": path.read_text(encoding="utf-8")}
    return None


def _init_cache_db() -> sqlite3.Connection:
    CACHE_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(CACHE_DB_PATH))
    conn.execute(
        "CREATE TABLE IF NOT EXISTS app_cache (appid INTEGER PRIMARY KEY, payload_json TEXT NOT NULL, cached_at REAL NOT NULL)"
    )
    conn.commit()
    return conn


def _get_cached_app(appid: int) -> Optional[Dict[str, Any]]:
    try:
        conn = _init_cache_db()
        row = conn.execute("SELECT payload_json, cached_at FROM app_cache WHERE appid = ?", (int(appid),)).fetchone()
        conn.close()
        if row and (time.time() - float(row[1])) < CACHE_TTL_SEC:
            return json.loads(row[0])
    except Exception:
        pass
    return None


def _save_cached_app(appid: int, payload: Dict[str, Any]) -> None:
    try:
        conn = _init_cache_db()
        conn.execute(
            "INSERT OR REPLACE INTO app_cache (appid, payload_json, cached_at) VALUES (?, ?, ?)",
            (int(appid), json.dumps(payload), time.time()),
        )
        conn.commit()
        conn.close()
    except Exception:
        pass


def estimate_boxleiter_metrics(total_reviews: int, price_usd: float, release_year: Optional[int] = None) -> Dict[str, Any]:
    total_reviews = max(0, int(total_reviews or 0))
    price_usd = float(price_usd or 0.0)
    if release_year and release_year >= 2023:
        low_mult, base_mult, high_mult = 22, 32, 48
    elif release_year and release_year <= 2018:
        low_mult, base_mult, high_mult = 30, 45, 65
    else:
        low_mult, base_mult, high_mult = 25, 35, 50
    est_units_mid = total_reviews * base_mult
    est_net_rev_mid = round(est_units_mid * price_usd * 0.55 * 0.70) if price_usd > 0 else 0
    return {
        "multiplier_range": f"{low_mult}x-{high_mult}x (baseline {base_mult}x)",
        "estimated_units_low": total_reviews * low_mult,
        "estimated_units_baseline": est_units_mid,
        "estimated_units_high": total_reviews * high_mult,
        "estimated_net_revenue_usd_baseline": est_net_rev_mid,
    }


def score_pitch_war_dna_local(pitch_text: str) -> Dict[str, Any]:
    """Deterministic offline W.A.R. DNA scorer used as fallback when Strapi is unreachable."""
    low = pitch_text.lower()
    genre_scores: Dict[str, float] = {}
    for key, playbook in SIX_GENRE_PLAYBOOKS.items():
        hits = sum(1 for kw in playbook["steam_keywords"] if kw in low)
        genre_scores[key] = min(10.0, round(2.0 + hits * 2.4, 1)) if hits > 0 else 1.5

    ranked = sorted(genre_scores.items(), key=lambda kv: kv[1], reverse=True)
    primary_genre = ranked[0][0]
    secondary_genre = ranked[1][0]

    macro = {
        "engine_building": 8.0 if any(w in low for w in ("deck", "upgrade", "synergy", "tower", "build", "automation")) else 4.5,
        "problem_solving": 8.0 if any(w in low for w in ("tactical", "strategy", "poker", "puzzle", "turn", "mystery")) else 5.0,
        "role_playing": 7.5 if any(w in low for w in ("story", "narrative", "character", "champion", "lore", "cozy")) else 3.5,
    }
    primary_macro = max(macro, key=lambda k: macro[k])

    high_genres = [g for g, score in ranked if score >= 7.0]
    scope_trap = None
    if len(high_genres) >= 3:
        scope_trap = (
            f"Scope Trap Alert: {len(high_genres)} genres scored >= 7.0 ({', '.join(high_genres)}). "
            "Focus on 1 primary loop + 1 secondary hook for Paper Prototype."
        )

    return {
        "input_dna": {
            "primary_genre": primary_genre,
            "secondary_genre": secondary_genre,
            "primary_macro_axis": primary_macro,
            "war_genre_profile": genre_scores,
            "war_macro_profile": macro,
        },
        "scope_trap_warning": scope_trap,
        "modern_comps": [],
        "hall_of_fame_comps": [],
        "viability_summary": {
            "suggested_msrp_usd": SIX_GENRE_PLAYBOOKS[primary_genre]["median_price_usd"],
            "source": "local_war_heuristic",
        },
    }


def _match_gdg_archetype(genre: str) -> Tuple[str, Dict[str, Any]]:
    g = genre.strip().lower()
    if g == "score":
        g = "strategy"
    if g in SIX_GENRE_PLAYBOOKS:
        return g, SIX_GENRE_PLAYBOOKS[g]
    for key, playbook in SIX_GENRE_PLAYBOOKS.items():
        if any(kw in g for kw in playbook["steam_keywords"]):
            return key, playbook
    return "strategy", SIX_GENRE_PLAYBOOKS["strategy"]


def dna_find_comps(
    pitch_text: str = "",
    war_genre_profile: Optional[Dict[str, float]] = None,
    war_macro_profile: Optional[Dict[str, float]] = None,
    preferred_genres: Optional[List[str]] = None,
    limit: int = 6,
    min_reviews: int = 50,
    max_price: Optional[float] = None,
) -> Dict[str, Any]:
    """Query Strapi /api/v1/dna/match when configured, falling back to local W.A.R. DNA scoring."""
    payload: Dict[str, Any] = {
        "pitch_text": pitch_text,
        "limit": max(1, min(int(limit), 15)),
        "min_reviews": max(0, int(min_reviews)),
    }
    if war_genre_profile:
        payload["war_genre_profile"] = war_genre_profile
    if war_macro_profile:
        payload["war_macro_profile"] = war_macro_profile
    if preferred_genres:
        payload["preferred_genres"] = preferred_genres
    if max_price is not None:
        payload["max_price"] = float(max_price)

    url = _strapi_url()
    if _strapi_token() or os.getenv("FOUR_BROTHERS_ALLOW_ANON_STRAPI") == "1":
        try:
            resp = requests.post(f"{url}/api/v1/dna/match", json=payload, headers=_strapi_headers(), timeout=15)
            if resp.status_code == 200:
                data = resp.json()
                data["source"] = "strapi_dna_match"
                return data
        except Exception as exc:
            logger.warning("Strapi DNA match fallback triggered: %s", exc)

    local = score_pitch_war_dna_local(pitch_text)
    local["source"] = "local_fallback"
    local["note"] = "Set STRAPI_API_TOKEN (or use Pro API tier) for 21,000+ live Steam catalog matches."
    return local


def _steam_store_search(query: str, max_hits: int = 10) -> List[Dict[str, Any]]:
    try:
        resp = requests.get(
            "https://store.steampowered.com/api/storesearch/",
            params={"term": query, "l": "english", "cc": "us"},
            headers={"User-Agent": "FourBrothersMCP/1.0 (+https://skills.gamedesignguru.com)"},
            timeout=10,
        )
        if resp.status_code == 200:
            return [
                {"appid": int(item["id"]), "title": item.get("name", "")}
                for item in (resp.json().get("items") or [])[:max_hits]
                if item.get("type") == "app" and item.get("id")
            ]
    except Exception:
        pass
    return []


def _hydrate_app_record(appid: int) -> Dict[str, Any]:
    cached = _get_cached_app(appid)
    if cached:
        return cached

    url = _strapi_url()
    if _strapi_token():
        try:
            resp = requests.get(
                f"{url}/api/games?filters[appid][$eq]={int(appid)}",
                headers=_strapi_headers(),
                timeout=10,
            )
            if resp.status_code == 200:
                rows = resp.json().get("data") or []
                if rows:
                    g = rows[0]
                    rec = {
                        "appid": g["appid"],
                        "title": g.get("title"),
                        "price_usd": float(g.get("price_usd") or 0.0),
                        "total_reviews": int(g.get("total_reviews") or 0),
                        "positive_reviews": int(g.get("positive_reviews") or 0),
                        "review_score_desc": g.get("review_score_desc"),
                        "release_year": g.get("release_year"),
                        "gdg_primary_genre": g.get("gdg_primary_genre"),
                        "gdg_secondary_genre": g.get("gdg_secondary_genre"),
                        "genres": g.get("genres") or [],
                        "tags": g.get("tags") or [],
                        "steam_url": f"https://store.steampowered.com/app/{int(appid)}/",
                        "boxleiter_estimate": estimate_boxleiter_metrics(
                            g.get("total_reviews") or 0, g.get("price_usd") or 0.0, g.get("release_year")
                        ),
                        "source": "strapi",
                    }
                    _save_cached_app(appid, rec)
                    return rec
        except Exception:
            pass

    rec: Dict[str, Any] = {
        "appid": int(appid),
        "title": f"App {appid}",
        "price_usd": 0.0,
        "total_reviews": 0,
        "positive_reviews": 0,
        "review_score_desc": "Unknown",
        "release_year": None,
        "genres": [],
        "tags": [],
        "steam_url": f"https://store.steampowered.com/app/{int(appid)}/",
        "source": "live_steam",
    }

    try:
        r_rev = requests.get(
            f"https://store.steampowered.com/appreviews/{int(appid)}",
            params={"json": 1, "num_per_page": 0, "language": "all"},
            timeout=10,
        )
        if r_rev.status_code == 200:
            qs = r_rev.json().get("query_summary") or {}
            rec["total_reviews"] = int(qs.get("total_reviews") or 0)
            rec["positive_reviews"] = int(qs.get("total_positive") or 0)
            rec["review_score_desc"] = qs.get("review_score_desc") or "Unknown"
    except Exception:
        pass

    try:
        r_det = requests.get(
            "https://store.steampowered.com/api/appdetails",
            params={"appids": int(appid), "l": "english", "cc": "us"},
            timeout=10,
        )
        if r_det.status_code == 200:
            entry = r_det.json().get(str(appid)) or {}
            if entry.get("success") and entry.get("data"):
                d = entry["data"]
                if d.get("type") not in (None, "game"):
                    rec["non_game"] = True
                    return rec
                rec["title"] = d.get("name") or rec["title"]
                rec["is_free"] = bool(d.get("is_free"))
                po = d.get("price_overview") or {}
                rec["price_usd"] = round(float(po.get("initial", 0)) / 100.0, 2) if po else 0.0
                rec["genres"] = [g.get("description") for g in (d.get("genres") or []) if g.get("description")]
                m = re.search(r"\b(19\d\d|20\d\d)\b", str((d.get("release_date") or {}).get("date", "")))
                if m:
                    rec["release_year"] = int(m.group(1))
    except Exception:
        pass

    rec["boxleiter_estimate"] = estimate_boxleiter_metrics(rec["total_reviews"], rec["price_usd"], rec["release_year"])
    _save_cached_app(appid, rec)
    return rec


def steam_search_competitors(
    query: str,
    max_results: int = 8,
    min_reviews: int = 20,
    genre_filter: str = "",
) -> Dict[str, Any]:
    max_results = max(1, min(int(max_results), 15))
    min_reviews = max(0, int(min_reviews))
    candidate_ids: List[int] = []

    if str(query).strip().isdigit():
        candidate_ids.append(int(str(query).strip()))

    if _strapi_token():
        try:
            resp = requests.get(
                f"{_strapi_url()}/api/games",
                params={"filters[title][$containsi]": query, "sort[0]": "total_reviews:desc", "pagination[pageSize]": max_results * 2},
                headers=_strapi_headers(),
                timeout=10,
            )
            if resp.status_code == 200:
                for row in resp.json().get("data") or []:
                    aid = int(row["appid"])
                    if aid not in candidate_ids:
                        candidate_ids.append(aid)
        except Exception:
            pass

    if len(candidate_ids) < max_results:
        for hit in _steam_store_search(query, max_hits=max_results * 2):
            if hit["appid"] not in candidate_ids:
                candidate_ids.append(hit["appid"])

    enriched: List[Dict[str, Any]] = []
    for aid in candidate_ids[: max_results + 4]:
        rec = _hydrate_app_record(aid)
        if rec.get("non_game"):
            continue
        if rec.get("total_reviews", 0) < min_reviews and not str(query).strip().isdigit():
            continue
        if genre_filter:
            haystack = " ".join((rec.get("genres") or []) + (rec.get("tags") or [])).lower()
            if genre_filter.strip().lower() not in haystack:
                continue
        enriched.append(rec)
        if len(enriched) >= max_results:
            break

    enriched.sort(key=lambda x: x.get("total_reviews", 0), reverse=True)
    return {"query": query, "count": len(enriched), "competitors": enriched}


def _score_themes(reviews: List[Dict[str, Any]], positive_only: bool) -> Dict[str, Dict[str, Any]]:
    buckets: Dict[str, Dict[str, Any]] = {k: {"mentions": 0, "sample_quotes": []} for k in SENTIMENT_THEMES}
    for rev in reviews:
        if positive_only and not rev.get("voted_up"):
            continue
        if (not positive_only) and rev.get("voted_up"):
            continue
        text = rev.get("review") or ""
        low = text.lower()
        for theme, keywords in SENTIMENT_THEMES.items():
            if any(kw in low for kw in keywords):
                buckets[theme]["mentions"] += 1
                if len(buckets[theme]["sample_quotes"]) < 2 and len(text) >= 20:
                    buckets[theme]["sample_quotes"].append(" ".join(text.split())[:220])
    return {k: v for k, v in sorted(buckets.items(), key=lambda kv: kv[1]["mentions"], reverse=True) if v["mentions"] > 0}


def steam_extract_sentiment(
    appid: int,
    review_limit: int = 40,
    review_type: str = "all",
    language: str = "english",
) -> Dict[str, Any]:
    appid = int(appid)
    review_limit = max(5, min(int(review_limit), 100))
    app_meta = _hydrate_app_record(appid)

    reviews: List[Dict[str, Any]] = []
    summary: Dict[str, Any] = {}
    try:
        resp = requests.get(
            f"https://store.steampowered.com/appreviews/{appid}",
            params={
                "json": 1,
                "num_per_page": review_limit,
                "filter": "recent",
                "review_type": review_type,
                "language": language,
            },
            timeout=12,
        )
        if resp.status_code == 200:
            body = resp.json()
            reviews = body.get("reviews") or []
            summary = body.get("query_summary") or {}
    except Exception:
        pass

    pos_reviews = [r for r in reviews if r.get("voted_up")]
    neg_reviews = [r for r in reviews if not r.get("voted_up")]
    return {
        "appid": appid,
        "title": app_meta.get("title"),
        "steam_url": app_meta.get("steam_url"),
        "overall_summary": {
            "total_reviews": summary.get("total_reviews", app_meta.get("total_reviews", 0)),
            "total_positive": summary.get("total_positive", app_meta.get("positive_reviews", 0)),
            "review_score_desc": summary.get("review_score_desc", app_meta.get("review_score_desc")),
        },
        "sample_stats": {
            "sampled_count": len(reviews),
            "sampled_positive": len(pos_reviews),
            "sampled_negative": len(neg_reviews),
        },
        "praise_themes": _score_themes(reviews, positive_only=True),
        "friction_themes": _score_themes(reviews, positive_only=False),
    }


def steam_benchmark_genre(genre: str = "strategy", era: str = "modern_2020_plus") -> Dict[str, Any]:
    archetype_key, playbook = _match_gdg_archetype(genre)
    strapi_data: Dict[str, Any] = {}
    if _strapi_token():
        try:
            resp = requests.get(
                f"{_strapi_url()}/api/v1/dna/benchmarks",
                params={"genre": archetype_key, "era": era},
                headers=_strapi_headers(),
                timeout=12,
            )
            if resp.status_code == 200:
                strapi_data = resp.json()
        except Exception as exc:
            logger.warning("Strapi benchmarks fallback triggered: %s", exc)

    return {
        "requested_genre": genre,
        "canonical_gdg_genre": archetype_key,
        "playbook": playbook,
        "strapi_benchmarks": strapi_data,
    }


def steam_store_positioning(
    game_title: str,
    pitch_text: str,
    target_players: str = "",
    max_comps: int = 4,
) -> Dict[str, Any]:
    dna_res = dna_find_comps(pitch_text=pitch_text, limit=max_comps, min_reviews=50)
    input_dna = dna_res["input_dna"]
    p_genre = input_dna["primary_genre"]
    s_genre = input_dna["secondary_genre"]
    macro_axis = input_dna["primary_macro_axis"]
    _, playbook = _match_gdg_archetype(p_genre)

    modern = dna_res.get("modern_comps") or []
    hof = dna_res.get("hall_of_fame_comps") or []
    comp_titles = [c["title"] for c in modern[:2]] + [c["title"] for c in hof[:1]]
    comp_phrase = " meets ".join(comp_titles[:2]) if len(comp_titles) >= 2 else (comp_titles[0] if comp_titles else f"modern {p_genre} hits")

    recommended_tags: List[str] = []
    for comp in modern[:3]:
        for t in (comp.get("tags") or [])[:5]:
            if t not in recommended_tags:
                recommended_tags.append(t)

    return {
        "game_title": game_title,
        "input_dna": input_dna,
        "scope_trap_warning": dna_res.get("scope_trap_warning"),
        "comp_positioning_anchor": f"{comp_phrase} ({p_genre.title()} + {s_genre.title()} | Macro: {macro_axis})",
        "modern_comps": modern,
        "hall_of_fame_comps": hof,
        "pricing_and_viability_benchmark": dna_res.get("viability_summary") or {},
        "steam_capsule_direction": {
            "visual_hook": playbook["capsule_cue"],
            "hybrid_twist": f"Blend {p_genre} readability front-and-center with one unmistakable {s_genre} visual prop.",
            "checklist": [
                "Readable title silhouette at 231x87px Steam Small Capsule size",
                "Zero tagline clutter or award badges inside the main capsule",
            ],
        },
        "short_description_hook": (
            f"{game_title} blends tight {p_genre} mechanics with {s_genre} progression—crafted for fans of {comp_phrase}."
        ),
        "trailer_beat_script_45s": [
            {"beat": "0-5s Cold Hook", "content": f"Instant peak {p_genre} gameplay—zero studio logos first."},
            {"beat": "5-20s Core Hybrid Loop", "content": f"Show how {p_genre} feeds directly into {s_genre} decisions ({macro_axis})."},
            {"beat": "20-34s Escalation & Build Variety", "content": "Fast cuts across 3 contrasting builds/environments."},
            {"beat": "34-45s Clear CTA", "content": f"Play the Demo / Paper Prototype + Wishlist {game_title} on Steam now."},
        ],
        "recommended_steam_tags": recommended_tags[:8],
        "target_players": target_players or f"Players who loved {comp_phrase}",
    }


def generate_funnel_emails(
    game_title: str,
    pitch_text: str = "",
    stage: str = "paper_prototype",
    comp_hook: str = "",
    lead_magnet: str = "",
    itch_url: str = "{{itch_url}}",
    steam_url: str = "{{steam_url}}",
) -> Dict[str, Any]:
    valid_stages = {"paper_prototype", "paid_playtest", "steam_demo", "steam_launch"}
    stage_key = stage.strip().lower()
    if stage_key not in valid_stages:
        stage_key = "paper_prototype"

    p_genre = "strategy"
    comp_example = comp_hook
    if pitch_text:
        dna = dna_find_comps(pitch_text=pitch_text, limit=3, min_reviews=20)
        p_genre = dna["input_dna"]["primary_genre"]
        if not comp_example and dna.get("modern_comps"):
            comp_example = f"fans of {dna['modern_comps'][0]['title']}"

    _, playbook = _match_gdg_archetype(p_genre)
    magnet = lead_magnet or playbook["lead_magnet_hook"]
    audience_hint = comp_example or f"players who love tight {p_genre} loops"

    stage_templates = {
        "paper_prototype": [
            (1, 0, "Notice (Welcome)", f"Your {game_title} Paper Prototype access + 1 quick favor",
             f"Hey {{{{first_name}}}},\n\nThanks for jumping into the early **{game_title}** Paper Prototype! Build link:\n{itch_url}\n\nBuilt for {audience_hint}. What felt best in the first 60 seconds, and where did you get stuck? Hit reply!"),
            (2, 3, "Know-How (Follow-Up)", f"Why we stripped {game_title} down to one core loop",
             f"Hey {{{{first_name}}}},\n\nFor **{game_title}**, we focused on `{magnet}` first instead of menu bloat. Try a quick 5-minute run: {itch_url}"),
            (3, 6, "Need (Share / Convert)", f"Playtest Prototype ($2-$10) sneak peek + bring 1 friend",
             f"Hey {{{{first_name}}}},\n\nEarly interest-list testers get first access to the upgraded Playtest Prototype. Forward the free Paper Prototype to 1 friend: {itch_url}"),
        ],
        "paid_playtest": [
            (1, 0, "Notice (Welcome VIP)", f"Welcome to the {game_title} Paid Playtest Cohort",
             f"Hey {{{{first_name}}}},\n\nThank you for backing the **{game_title}** Playtest Prototype!\nDownload/launch: {itch_url}\nBonus asset: {magnet}"),
            (2, 3, "Know-How (Follow-Up)", f"What we rebalanced from your Playtest Prototype runs",
             f"Hey {{{{first_name}}}},\n\nPlaytester feedback tightened our {p_genre} pacing immediately. Try Build vNext: {itch_url}"),
            (3, 7, "Need (Wishlist & Share)", f"Help us hit our next Steam milestone (20 sec favor)",
             f"Hey {{{{first_name}}}},\n\nWishlisting **{game_title}** on Steam now signals the algorithm early: {steam_url}"),
        ],
        "steam_demo": [
            (1, 0, "Notice (Demo Live)", f"The {game_title} Steam Demo is LIVE (+ {magnet})",
             f"Hey {{{{first_name}}}},\n\nOur playable **Steam Demo** is up! Play free & unlock `{magnet}`: {steam_url}"),
            (2, 3, "Know-How (Contrast)", f"How {game_title} fixes what players hate in {p_genre}",
             f"Hey {{{{first_name}}}},\n\nBuilt for {audience_hint} around speed, clarity, and instant replayability: {steam_url}"),
            (3, 6, "Need (Share)", f"Send us your wildest {game_title} clip + bring 1 friend",
             f"Hey {{{{first_name}}}},\n\nNext Fest runs on word of mouth—drop a wishlist and dare a friend to beat your run: {steam_url}"),
        ],
        "steam_launch": [
            (1, 0, "Notice (Insider Welcome)", f"Inside the final push for {game_title} (+ {magnet})",
             f"Hey {{{{first_name}}}},\n\nGrab your launch-list bonus (`{magnet}`): {{{{lead_magnet_url}}}}"),
            (2, 4, "Need (T-48h Countdown)", f"48 hours until {game_title} launches on Steam",
             f"Hey {{{{first_name}}}},\n\nConfirm your wishlist so Steam notifies you when our launch discount goes live: {steam_url}"),
            (3, 7, "Need (Launch Day LIVE)", f"{game_title} is LIVE on Steam!",
             f"Hey {{{{first_name}}}},\n\n**{game_title}** is live on Steam with our launch-week discount: {steam_url}"),
            (4, 10, "Need (Day-1 Reviews)", f"Thank you + one 2-minute favor for an indie dev",
             f"Hey {{{{first_name}}}},\n\nLeaving an honest Steam review in launch week makes the biggest difference for visibility: {steam_url}"),
        ],
    }

    rows_data = stage_templates[stage_key]
    emails_md = []
    sheet_rows = [["Step", "Delay_Days", "Transact_Beat", "Subject", "Preview_Text", "Body", "Primary_CTA_URL"]]
    for step, delay, beat, subj, body in rows_data:
        cta = steam_url if stage_key in ("steam_demo", "steam_launch") else itch_url
        preview = f"{game_title} ({stage_key.replace('_', ' ')}) — {beat}"
        emails_md.append(
            {
                "step": step,
                "delay_days": delay,
                "transact_beat": beat,
                "subject_a": subj,
                "subject_b": f"[{game_title}] {subj}",
                "preview_text": preview,
                "body_markdown": body + "\n\n---\n{{unsubscribe_url}} | {{physical_po_box_address}}",
            }
        )
        sheet_rows.append([str(step), str(delay), beat, subj, preview, body.replace("\n", "\\n"), cta])

    return {
        "game_title": game_title,
        "pipeline_stage": stage_key,
        "primary_genre_detected": p_genre,
        "framework_applied": "Target -> Transform -> Transact",
        "emails_markdown": emails_md,
        "emaillists_google_sheet_rows": sheet_rows,
    }


def generate_lead_magnet_strategy(
    game_title: str,
    genre: str,
    core_hook: str,
    target_players: str = "",
    competitor_appids: Optional[List[int]] = None,
) -> Dict[str, Any]:
    archetype_key, playbook = _match_gdg_archetype(genre)
    return {
        "game_title": game_title,
        "canonical_gdg_genre": archetype_key,
        "core_hook": core_hook,
        "target_players": target_players or f"Players of top {archetype_key} titles on Steam",
        "recommended_lead_magnet": playbook["lead_magnet_hook"],
        "capsule_direction": playbook["capsule_cue"],
        "competitor_appids_checked": competitor_appids or [],
    }
