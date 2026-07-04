from sheets_client import get_unprocessed_rows, write_classification


class FakeWorksheet:
    def __init__(self, records):
        self._records = records
        self.updates = []

    def get_all_records(self):
        return self._records

    def update_cell(self, row, col, value):
        self.updates.append((row, col, value))


def test_get_unprocessed_rows_skips_classified_rows():
    ws = FakeWorksheet([
        {"Name": "A", "Company": "X", "Query": "q1", "Industry": "", "Priority": ""},
        {"Name": "B", "Company": "Y", "Query": "q2", "Industry": "Retail", "Priority": "high"},
        {"Name": "C", "Company": "Z", "Query": "q3", "Industry": "", "Priority": ""},
    ])

    unprocessed = get_unprocessed_rows(ws)

    assert [row_index for row_index, _ in unprocessed] == [2, 4]
    assert unprocessed[0][1]["Name"] == "A"
    assert unprocessed[1][1]["Name"] == "C"


def test_write_classification_updates_correct_cells():
    ws = FakeWorksheet([])

    write_classification(ws, row_index=5, industry="IT", priority="high")

    assert ws.updates == [(5, 4, "IT"), (5, 5, "high")]
