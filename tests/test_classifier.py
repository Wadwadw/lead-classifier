import json
from unittest.mock import MagicMock

import pytest

from classifier import classify_lead


class FakeTextBlock:
    def __init__(self, text):
        self.type = "text"
        self.text = text


def _fake_response(payload: dict):
    response = MagicMock()
    response.content = [FakeTextBlock(json.dumps(payload))]
    return response


def test_classify_lead_returns_parsed_result():
    client = MagicMock()
    client.messages.create.return_value = _fake_response(
        {"industry": "IT", "priority": "high"}
    )

    result = classify_lead(client, name="Alice", company="Acme", query="Need a CRM integration ASAP")

    assert result == {"industry": "IT", "priority": "high"}
    client.messages.create.assert_called_once()


def test_classify_lead_rejects_invalid_priority():
    client = MagicMock()
    client.messages.create.return_value = _fake_response(
        {"industry": "IT", "priority": "urgent"}  # not a valid value
    )

    with pytest.raises(ValueError):
        classify_lead(client, name="Bob", company="Beta", query="q")


def test_classify_lead_rejects_missing_industry():
    client = MagicMock()
    client.messages.create.return_value = _fake_response(
        {"priority": "high"}  # missing industry key
    )

    with pytest.raises(ValueError):
        classify_lead(client, name="Charlie", company="Gamma", query="q")
