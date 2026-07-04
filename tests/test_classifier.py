import json
from unittest.mock import MagicMock

import pytest

from classifier import classify_lead


def _fake_response(payload: dict, wrap_in_fences: bool = False):
    text = json.dumps(payload)
    if wrap_in_fences:
        text = f"```json\n{text}\n```"
    response = MagicMock()
    response.text = text
    return response


def test_classify_lead_returns_parsed_result():
    client = MagicMock()
    client.generate_content.return_value = _fake_response(
        {"industry": "IT", "priority": "high"}
    )

    result = classify_lead(client, name="Alice", company="Acme", query="Need a CRM integration ASAP")

    assert result == {"industry": "IT", "priority": "high"}
    client.generate_content.assert_called_once()


def test_classify_lead_handles_markdown_fenced_response():
    client = MagicMock()
    client.generate_content.return_value = _fake_response(
        {"industry": "Retail", "priority": "medium"}, wrap_in_fences=True
    )

    result = classify_lead(client, name="Dana", company="Delta", query="q")

    assert result == {"industry": "Retail", "priority": "medium"}


def test_classify_lead_rejects_invalid_priority():
    client = MagicMock()
    client.generate_content.return_value = _fake_response(
        {"industry": "IT", "priority": "urgent"}  # not a valid value
    )

    with pytest.raises(ValueError):
        classify_lead(client, name="Bob", company="Beta", query="q")


def test_classify_lead_rejects_missing_industry():
    client = MagicMock()
    client.generate_content.return_value = _fake_response(
        {"priority": "high"}  # missing industry key
    )

    with pytest.raises(ValueError):
        classify_lead(client, name="Charlie", company="Gamma", query="q")
