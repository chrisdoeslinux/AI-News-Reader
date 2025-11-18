"""Application configuration utilities."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass
class AppConfig:
    """Represents all runtime configuration for the application."""

    discord_webhook_url: str | None
    llm_api_base_url: str
    llm_api_endpoint: str
    llm_api_auth_token: str | None
    feeds_config_path: str
    personas_config_path: str
    history_path: str


DEFAULT_FEEDS_PATH = str(Path("data") / "feeds.json")
DEFAULT_PERSONAS_PATH = str(Path("data") / "personas.json")
DEFAULT_HISTORY_PATH = str(Path("data") / "history.json")
DEFAULT_LLM_BASE_URL = "http://localhost:11434"
DEFAULT_LLM_ENDPOINT = "/generate"


def load_config() -> AppConfig:
    """Load configuration values from environment variables."""

    return AppConfig(
        discord_webhook_url=os.environ.get("DISCORD_WEBHOOK_URL"),
        llm_api_base_url=os.environ.get("LLM_API_BASE_URL", DEFAULT_LLM_BASE_URL),
        llm_api_endpoint=os.environ.get("LLM_API_ENDPOINT", DEFAULT_LLM_ENDPOINT),
        llm_api_auth_token=os.environ.get("LLM_API_AUTH_TOKEN"),
        feeds_config_path=os.environ.get("FEEDS_CONFIG_PATH", DEFAULT_FEEDS_PATH),
        personas_config_path=os.environ.get(
            "PERSONAS_CONFIG_PATH", DEFAULT_PERSONAS_PATH
        ),
        history_path=os.environ.get("HISTORY_PATH", DEFAULT_HISTORY_PATH),
    )
