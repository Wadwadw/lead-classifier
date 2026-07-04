# AI Lead Classifier

Reads leads from a Google Sheet, classifies each by industry and sales
priority using the Claude API, and writes the results back into the sheet.

## Setup

1. `pip install -r requirements.txt` (or use the shared `refresh/venv`)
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

## Tests

```bash
python -m pytest tests/ -v
```
