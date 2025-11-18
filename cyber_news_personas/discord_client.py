"""Simple Discord webhook client."""

from __future__ import annotations

import requests

from .config import load_config


def send_to_discord(content: str) -> None:
    """Send Markdown content to Discord via webhook."""

    config = load_config()
    if not config.discord_webhook_url:
        raise RuntimeError(
            "DISCORD_WEBHOOK_URL is not set. Provide it or use --dry-run to avoid sending."
        )
    response = requests.post(config.discord_webhook_url, json={"content": content})
    response.raise_for_status()
