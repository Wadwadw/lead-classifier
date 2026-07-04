# lead_classifier/process_leads.py
import time

from sheets_client import get_unprocessed_rows, write_classification
from classifier import classify_lead


def process_all_leads(worksheet, client, delay_seconds: float = 0) -> dict:
    processed = 0
    skipped = 0
    for i, (row_index, row) in enumerate(get_unprocessed_rows(worksheet)):
        if i > 0 and delay_seconds:
            time.sleep(delay_seconds)
        try:
            result = classify_lead(
                client,
                name=row.get("Name", ""),
                company=row.get("Company", ""),
                query=row.get("Query", ""),
            )
        except Exception as exc:
            print(f"Skipping row {row_index} ({row.get('Name', '?')}): {exc}")
            skipped += 1
            continue
        write_classification(worksheet, row_index, result["industry"], result["priority"])
        processed += 1
    return {"processed": processed, "skipped": skipped}


if __name__ == "__main__":
    import google.generativeai as genai
    from config import load_config
    from sheets_client import get_worksheet

    config = load_config()
    worksheet = get_worksheet(config.google_creds_path, config.sheet_id)
    genai.configure(api_key=config.gemini_api_key)
    # Free-tier model at aistudio.google.com — check current free models if this errors.
    client = genai.GenerativeModel("gemini-2.5-flash")
    # Free tier is rate-limited (observed: 5 requests/min) — space calls out to avoid 429s.
    stats = process_all_leads(worksheet, client, delay_seconds=13)
    print(f"Done. Processed: {stats['processed']}, Skipped: {stats['skipped']}")
