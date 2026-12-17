"""Brother 3 (Profit) tools — wraps portable market_intel (emalie-mcp v2 intelligence)."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from services.market_intel import (
    dna_find_comps,
    generate_funnel_emails,
    generate_lead_magnet_strategy,
    steam_benchmark_genre,
    steam_extract_sentiment,
    steam_search_competitors,
    steam_store_positioning,
)


def profit_find_comps(
    pitch_text: str,
    preferred_genres: Optional[List[str]] = None,
    limit: int = 6,
    min_reviews: int = 50,
    max_price: Optional[float] = None,
) -> Dict[str, Any]:
    return dna_find_comps(
        pitch_text=pitch_text,
        preferred_genres=preferred_genres,
        limit=limit,
        min_reviews=min_reviews,
        max_price=max_price,
    )


def profit_steam_positioning(
    game_title: str,
    pitch_text: str,
    target_players: str = "",
    max_comps: int = 4,
) -> Dict[str, Any]:
    return steam_store_positioning(
        game_title=game_title,
        pitch_text=pitch_text,
        target_players=target_players,
        max_comps=max_comps,
    )


def profit_steam_search(
    query: str,
    max_results: int = 8,
    min_reviews: int = 20,
    genre_filter: str = "",
) -> Dict[str, Any]:
    return steam_search_competitors(
        query=query,
        max_results=max_results,
        min_reviews=min_reviews,
        genre_filter=genre_filter,
    )


def profit_steam_sentiment(
    appid: int,
    review_limit: int = 40,
    review_type: str = "all",
    language: str = "english",
) -> Dict[str, Any]:
    return steam_extract_sentiment(
        appid=appid,
        review_limit=review_limit,
        review_type=review_type,
        language=language,
    )


def profit_genre_benchmarks(genre: str = "strategy", era: str = "modern_2020_plus") -> Dict[str, Any]:
    return steam_benchmark_genre(genre=genre, era=era)


def profit_funnel_emails(
    game_title: str,
    pitch_text: str = "",
    stage: str = "paper_prototype",
    comp_hook: str = "",
    lead_magnet: str = "",
    itch_url: str = "{{itch_url}}",
    steam_url: str = "{{steam_url}}",
) -> Dict[str, Any]:
    return generate_funnel_emails(
        game_title=game_title,
        pitch_text=pitch_text,
        stage=stage,
        comp_hook=comp_hook,
        lead_magnet=lead_magnet,
        itch_url=itch_url,
        steam_url=steam_url,
    )


def profit_lead_magnets(
    game_title: str,
    genre: str,
    core_hook: str,
    target_players: str = "",
    competitor_appids: Optional[List[int]] = None,
) -> Dict[str, Any]:
    return generate_lead_magnet_strategy(
        game_title=game_title,
        genre=genre,
        core_hook=core_hook,
        target_players=target_players,
        competitor_appids=competitor_appids,
    )
