"""Command-line interface for cyber_news_personas."""

from __future__ import annotations

import argparse

from .personas import load_personas, list_persona_ids
from .runner import run_news_summary
from .config import load_config


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Summarize cybersecurity RSS feeds for different personas.",
    )
    parser.add_argument(
        "--persona",
        required=True,
        help="Persona ID to use. Run with --list-personas to see options.",
    )
    parser.add_argument(
        "--max-articles",
        type=int,
        default=20,
        help="Maximum number of articles to fetch before summarizing.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print output instead of sending to Discord.",
    )
    parser.add_argument(
        "--list-personas",
        action="store_true",
        help="List available personas and exit.",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.list_personas:
        config = load_config()
        personas = load_personas(config.personas_config_path)
        print("Available personas:")
        for persona_id in list_persona_ids(personas):
            print(f" - {persona_id}")
        return

    run_news_summary(
        persona_id=args.persona,
        max_articles=args.max_articles,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    main()
