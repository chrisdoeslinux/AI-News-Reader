from cyber_news_personas.personas import get_persona_by_id, list_persona_ids

sample_personas = [
    {"id": "ciso", "name": "CISO"},
    {"id": "soc_analyst", "name": "SOC Analyst"},
]


def test_list_persona_ids():
    assert list_persona_ids(sample_personas) == ["ciso", "soc_analyst"]


def test_get_persona_by_id_found():
    persona = get_persona_by_id(sample_personas, "ciso")
    assert persona["name"] == "CISO"


def test_get_persona_by_id_missing():
    try:
        get_persona_by_id(sample_personas, "unknown")
    except ValueError as exc:
        assert "unknown" in str(exc)
    else:
        assert False, "Expected ValueError"
