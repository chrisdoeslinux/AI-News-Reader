# cyber_news_personas

A Docker-friendly Python tool that fetches cybersecurity news from RSS feeds, summarizes it with a self-hosted LLM, applies different persona tones, and posts the results to Discord.

## Features

- RSS ingestion powered by `feedparser`.
- Personas defined in JSON so non-developers can edit them easily.
- Generic HTTP LLM client for local models (Ollama, text-generation-webui, etc.).
- Markdown summaries delivered to Discord via webhook.
- JSON history file ensures each article is summarized only once per persona.
- CLI interface for local runs and Docker-friendly entrypoint for schedulers.

## Requirements

- Python 3.11+
- Local LLM HTTP API reachable from the machine or Docker host.
- Discord webhook URL (skip when running with `--dry-run`).

Install dependencies:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Configuration

Environment variables (most can be set via `.env` or `docker run -e`):

| Variable | Description |
| --- | --- |
| `DISCORD_WEBHOOK_URL` | Discord webhook URL. Required unless using `--dry-run`. |
| `LLM_API_BASE_URL` | Base URL for the local LLM HTTP service (default `http://localhost:11434`). |
| `LLM_API_ENDPOINT` | Endpoint path for text generation (default `/generate`). |
| `LLM_API_AUTH_TOKEN` | Optional bearer token for secured APIs. |
| `FEEDS_CONFIG_PATH` | Path to feeds JSON (default `data/feeds.json`). |
| `PERSONAS_CONFIG_PATH` | Path to personas JSON (default `data/personas.json`). |
| `HISTORY_PATH` | Path to history JSON (default `data/history.json`). |
| `PERSONA_ID` | Used by Docker entrypoint to pick which persona to run. |

### Feeds

Edit `data/feeds.json` to list the RSS sources you care about. Example:

```json
{
  "feeds": [
    { "name": "Krebs on Security", "url": "https://krebsonsecurity.com/feed/" },
    { "name": "The Hacker News", "url": "https://feeds.feedburner.com/TheHackersNews" }
  ]
}
```

### Personas

Personas act as tones. Update `data/personas.json` and keep IDs short:

```json
{
  "personas": [
    {
      "id": "ciso",
      "name": "CISO",
      "role_description": "Chief Information Security Officer at a mid-size tech company.",
      "primary_concerns": ["business impact", "regulatory exposure"],
      "tone": "Executive, concise, high-level."
    }
  ]
}
```

### History

`data/history.json` is maintained automatically. Delete it if you want a clean slate.

## Running Locally

List personas:

```bash
python -m cyber_news_personas.cli --list-personas
```

Dry-run summary (prints to stdout):

```bash
python -m cyber_news_personas.cli --persona ciso --dry-run
```

Send to Discord:

```bash
export DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...
python -m cyber_news_personas.cli --persona soc_analyst --max-articles 15
```

## Docker

Build and run:

```bash
docker build -t cyber-news-personas .

docker run --rm \
  -e DISCORD_WEBHOOK_URL=... \
  -e LLM_API_BASE_URL=http://host.docker.internal:11434 \
  -e LLM_API_ENDPOINT=/api/generate \
  -e PERSONA_ID=ciso \
  cyber-news-personas
```

Override persona per run by changing `PERSONA_ID`.

## Scheduling Example

Call the container daily via cron on the host:

```cron
0 7 * * * docker run --rm --env-file ~/.cybernews.env cyber-news-personas
```

The cron job executes the container once per day, letting `cron` act as the scheduler while the container handles the rest.

## Tests

Run the simple unit tests with pytest:

```bash
pytest
```
