# lead_classifier/tests/test_process_leads.py
from unittest.mock import MagicMock

from process_leads import process_all_leads


class FakeWorksheet:
    def __init__(self, records):
        self._records = records
        self.written = []

    def get_all_records(self):
        return self._records

    def update(self, values, range_name):
        self.written.append((range_name, values))


def test_process_all_leads_classifies_every_unprocessed_row(monkeypatch):
    ws = FakeWorksheet([
        {"Name": "A", "Company": "X", "Query": "q1", "Industry": "", "Priority": ""},
        {"Name": "B", "Company": "Y", "Query": "q2", "Industry": "", "Priority": ""},
    ])
    client = MagicMock()

    monkeypatch.setattr(
        "process_leads.classify_lead",
        lambda client, name, company, query: {"industry": "IT", "priority": "high"},
    )

    result = process_all_leads(ws, client)

    assert result == {"processed": 2, "skipped": 0}
    assert ws.written == [
        ("D2:E2", [["IT", "high"]]),
        ("D3:E3", [["IT", "high"]]),
    ]


def test_process_all_leads_skips_row_on_classification_error(monkeypatch, capsys):
    ws = FakeWorksheet([
        {"Name": "A", "Company": "X", "Query": "q1", "Industry": "", "Priority": ""},
        {"Name": "B", "Company": "Y", "Query": "q2", "Industry": "", "Priority": ""},
    ])
    client = MagicMock()

    def flaky_classify(client, name, company, query):
        if name == "A":
            raise ValueError("bad model output")
        return {"industry": "Retail", "priority": "medium"}

    monkeypatch.setattr("process_leads.classify_lead", flaky_classify)

    result = process_all_leads(ws, client)

    assert result == {"processed": 1, "skipped": 1}
    assert ws.written == [("D3:E3", [["Retail", "medium"]])]
    assert "A" in capsys.readouterr().out  # logged which row was skipped
