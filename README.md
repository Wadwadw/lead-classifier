# AI Lead Classifier

Reads leads from a Google Sheet, classifies each by industry and sales
priority using the Google Gemini API, and writes the results back into the sheet.

## Setup

1. Create a project-local venv and run `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and fill in:
   - `GEMINI_API_KEY` — from aistudio.google.com/apikey (free tier, no card required)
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

The default model is `gemini-2.5-flash` (free tier). For paid client work,
`classifier.py` and `process_leads.py`'s `__main__` block can be swapped to
call Claude (`claude-opus-4-8` or the cheaper `claude-haiku-4-5`) or any
other LLM API instead — the rest of the pipeline (Sheets I/O, error
isolation, demo data) is provider-agnostic.

## Tests

```bash
python -m pytest tests/ -v
```
