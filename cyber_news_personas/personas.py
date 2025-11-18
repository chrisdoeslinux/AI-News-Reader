"""Persona utilities."""

from __future__ import annotations

from typing import Dict, List


Persona = Dict[str, object]


def load_personas(config_path: str | None = None) -> List[Persona]:
    """Load persona definitions from JSON."""

    import json
    from pathlib import Path

    path = Path(config_path or "data/personas.json")
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    personas: List[Persona] = data.get("personas", [])
    if not personas:
        raise ValueError(
            "No personas defined. Please edit data/personas.json and try again."
        )
    return personas


def get_persona_by_id(personas: List[Persona], persona_id: str) -> Persona:
    """Return the persona dictionary matching persona_id."""

    for persona in personas:
        if persona.get("id") == persona_id:
            return persona
    raise ValueError(
        f"Persona '{persona_id}' not found. Available personas: {', '.join(list_persona_ids(personas))}"
    )


def list_persona_ids(personas: List[Persona]) -> List[str]:
    """Return a list of available persona IDs."""

    return [persona.get("id", "") for persona in personas]
