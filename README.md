# AI Lead Classifier

Reads leads from a Google Sheet, classifies each by industry and sales
priority using the Claude API, and writes the results back into the sheet.

## Setup

1. Create a project-local venv and run `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and fill in:
   - `ANTHROPIC_API_KEY` — from console.anthropic.com
   - `GOOGLE_CREDS_PATH` — path to a Google service-account JSON key
   - `SHEET_ID` — the Google Sheet ID from its URL
3. Create a Google Sheet with header row: `Name | Company | Query | Industry | Priority`
4. Share the sheet with the service account's `client_email` as Editor

## Usage

```bash
python generate_demo_data.py   # populate ~100 synthetic leads (optional, for demo)
python process_leads.py        # classify all unprocessed rows
```

Re-running `process_leads.py` is safe — already-classified rows are skipped.

The default model is `claude-opus-4-8`. If cost matters for a high-volume run
(~100 leads), swap it for `claude-haiku-4-5` in `classifier.py`.

## Tests

```bash
python -m pytest tests/ -v
```
