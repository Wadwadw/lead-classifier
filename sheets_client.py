import gspread
from google.oauth2.service_account import Credentials

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]


def get_worksheet(creds_path: str, sheet_id: str):
    creds = Credentials.from_service_account_file(creds_path, scopes=SCOPES)
    client = gspread.authorize(creds)
    return client.open_by_key(sheet_id).sheet1


def get_unprocessed_rows(worksheet):
    records = worksheet.get_all_records()
    unprocessed = []
    for offset, row in enumerate(records):
        if not row.get("Industry") or not row.get("Priority"):
            row_index = offset + 2  # +1 for header row, +1 for 1-indexing
            unprocessed.append((row_index, row))
    return unprocessed


def write_classification(worksheet, row_index: int, industry: str, priority: str,
                          industry_col: int = 4, priority_col: int = 5) -> None:
    start = gspread.utils.rowcol_to_a1(row_index, industry_col)
    end = gspread.utils.rowcol_to_a1(row_index, priority_col)
    range_name = f"{start}:{end}"
    worksheet.update(range_name, [[industry, priority]])
