"""JSON-based persistence utilities."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List


def load_history(path: str | None = None) -> Dict:
    """Load persisted history data or return a default structure."""

    history_path = Path(path or "data/history.json")
    if not history_path.exists():
        return {"articles": []}
    with history_path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_history(history: Dict, path: str | None = None) -> None:
    """Persist history atomically to avoid corruption."""

    history_path = Path(path or "data/history.json")
    history_path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = history_path.with_suffix(".tmp")
    with temp_path.open("w", encoding="utf-8") as handle:
        json.dump(history, handle, indent=2, ensure_ascii=False)
    temp_path.replace(history_path)


def filter_new_articles(articles: List[Dict], history: Dict) -> List[Dict]:
    """Return only the articles that have not been seen before."""

    seen_ids = {item.get("url") or item.get("id") for item in history.get("articles", [])}
    result = []
    for article in articles:
        unique_key = article.get("url") or article.get("id")
        if unique_key and unique_key in seen_ids:
            continue
        result.append(article)
    return result


def mark_articles_posted(history: Dict, articles: List[Dict], persona_id: str) -> None:
    """Update history to reflect that the persona has seen these articles."""

    now = datetime.now(timezone.utc).isoformat()
    existing = {item.get("url") or item.get("id"): item for item in history.get("articles", [])}

    for article in articles:
        key = article.get("url") or article.get("id")
        if not key:
            continue
        if key not in existing:
            existing[key] = {
                "id": article.get("id") or key,
                "url": article.get("url"),
                "first_seen": now,
                "personas_summarized": {},
            }
        existing[key].setdefault("personas_summarized", {})[persona_id] = now

    history["articles"] = list(existing.values())
