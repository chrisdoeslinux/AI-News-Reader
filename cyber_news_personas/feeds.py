"""Utilities for working with RSS feeds."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Dict, List

import feedparser
from dateutil import parser as date_parser

Article = Dict[str, object]


def load_feeds(config_path: str | None = None) -> List[dict]:
    """Load the list of feeds from the provided JSON configuration file."""

    import json
    from pathlib import Path

    path = Path(config_path or "data/feeds.json")
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    return data.get("feeds", [])


def _normalize_date(entry: feedparser.FeedParserDict) -> datetime | None:
    """Convert the publication date to a datetime object if available."""

    if hasattr(entry, "published_parsed") and entry.published_parsed:
        return datetime(*entry.published_parsed[:6])
    if "published" in entry:
        try:
            return date_parser.parse(entry.published)
        except (ValueError, TypeError):
            return None
    if "updated" in entry:
        try:
            return date_parser.parse(entry.updated)
        except (ValueError, TypeError):
            return None
    return None


def fetch_articles(feeds: List[dict], max_articles: int | None = None) -> List[Article]:
    """Fetch and normalize articles from the provided feeds."""

    articles: List[Article] = []
    seen_keys: set[str] = set()

    for feed in feeds:
        url = feed.get("url")
        if not url:
            continue
        parsed = feedparser.parse(url)
        for entry in parsed.entries:
            article_id = entry.get("id") or entry.get("link") or entry.get("title")
            link = entry.get("link")
            title = entry.get("title", "Untitled")
            key = link or f"{title}-{entry.get('published', '')}"
            if not key or key in seen_keys:
                continue
            seen_keys.add(key)
            articles.append(
                {
                    "id": article_id or key,
                    "title": title,
                    "url": link,
                    "published_at": _normalize_date(entry),
                    "source": feed.get("name", "Unknown"),
                    "summary": entry.get("summary") or entry.get("description"),
                }
            )
            if max_articles and len(articles) >= max_articles:
                return articles
    return articles
