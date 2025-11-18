"""Simple HTTP client for interacting with a local LLM service."""

from __future__ import annotations

from typing import Dict, List

import requests

from .config import load_config


def build_persona_prompt(persona: Dict, articles: List[Dict]) -> str:
    """Build the LLM prompt that includes persona information and article data."""

    lines = [
        f"You are {persona.get('name')}.",
        persona.get("role_description", ""),
        "Primary concerns: " + ", ".join(persona.get("primary_concerns", [])),
        f"Tone: {persona.get('tone')}",
        "\nSummarize the following cybersecurity news for the persona above.",
        "Provide a short overview (2-4 sentences), highlight 3-5 key findings,",
        "and provide 1-3 recommended actions or watch items.",
        "Write in the persona's tone.",
        "\nArticles:",
    ]

    for idx, article in enumerate(articles, start=1):
        published = article.get("published_at")
        published_str = published.isoformat() if hasattr(published, "isoformat") else "Unknown date"
        lines.append(
            f"{idx}. Title: {article.get('title')}\n"
            f"   Source: {article.get('source')}\n"
            f"   URL: {article.get('url')}\n"
            f"   Published: {published_str}\n"
            f"   Existing summary: {article.get('summary') or 'N/A'}"
        )

    lines.append("\nReturn the response in Markdown format.")
    return "\n".join(lines)


def generate_summary(persona: Dict, articles: List[Dict]) -> str:
    """Call the local LLM HTTP API to generate a summary."""

    config = load_config()
    payload = {
        "prompt": build_persona_prompt(persona, articles),
        "max_tokens": 800,
        "temperature": 0.4,
    }
    headers = {"Content-Type": "application/json"}
    if config.llm_api_auth_token:
        headers["Authorization"] = f"Bearer {config.llm_api_auth_token}"

    url = config.llm_api_base_url.rstrip("/") + "/" + config.llm_api_endpoint.lstrip("/")
    response = requests.post(url, json=payload, headers=headers, timeout=60)
    response.raise_for_status()
    data = response.json()
    if "text" not in data:
        raise ValueError("Unexpected response from LLM API: missing 'text'.")
    return data["text"].strip()
