"""Core orchestration logic for the CLI and tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import List

from .config import load_config
from .discord_client import send_to_discord
from .feeds import fetch_articles, load_feeds
from .formatter import format_summary_for_discord
from .llm_client import generate_summary
from .personas import get_persona_by_id, load_personas
from .storage import filter_new_articles, load_history, mark_articles_posted, save_history


def run_news_summary(persona_id: str, max_articles: int = 20, dry_run: bool = False) -> None:
    """Fetch, summarize, and deliver cybersecurity news for a persona."""

    config = load_config()
    feeds = load_feeds(config.feeds_config_path)
    personas = load_personas(config.personas_config_path)
    history = load_history(config.history_path)

    if not feeds:
        print("No feeds configured. Please update data/feeds.json.")
        return

    articles = fetch_articles(feeds, max_articles=max_articles)
    if not articles:
        print("No articles retrieved. Check feed URLs.")
        return

    new_articles = filter_new_articles(articles, history)
    if not new_articles:
        print("No new articles to summarize today.")
        return

    persona = get_persona_by_id(personas, persona_id)
    llm_output = generate_summary(persona, new_articles)

    run_time = datetime.now(timezone.utc)
    content = format_summary_for_discord(
        persona_id=persona_id,
        persona_name=persona.get("name", persona_id),
        articles=new_articles,
        llm_output=llm_output,
        run_datetime=run_time,
    )

    if dry_run:
        print(content)
    else:
        if not config.discord_webhook_url:
            raise RuntimeError(
                "DISCORD_WEBHOOK_URL must be set when not running in dry-run mode."
            )
        send_to_discord(content)

    mark_articles_posted(history, new_articles, persona_id)
    save_history(history, config.history_path)
