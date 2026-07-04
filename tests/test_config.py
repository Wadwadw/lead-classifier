import os
from config import load_config


def test_load_config_reads_env(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test-123")
    monkeypatch.setenv("GOOGLE_CREDS_PATH", "service_account.json")
    monkeypatch.setenv("SHEET_ID", "sheet-abc")

    config = load_config()

    assert config.anthropic_api_key == "sk-test-123"
    assert config.google_creds_path == "service_account.json"
    assert config.sheet_id == "sheet-abc"


def test_load_config_missing_var_raises(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.setenv("GOOGLE_CREDS_PATH", "x")
    monkeypatch.setenv("SHEET_ID", "y")

    try:
        load_config()
        assert False, "expected RuntimeError"
    except RuntimeError:
        pass
