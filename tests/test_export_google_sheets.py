# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from datetime import UTC, date, datetime
from decimal import Decimal
from types import SimpleNamespace

import pytest

from src.finsight import export_google_sheets as exporter


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (Decimal("1234.50"), 1234.5),
        (date(2025, 1, 2), "2025-01-02"),
        (
            datetime(2025, 1, 2, 3, 4, tzinfo=UTC),
            "2025-01-02T03:04:00+00:00",
        ),
        (None, None),
        (42, 42),
        (3.25, 3.25),
        (True, True),
        ("München", "München"),
    ],
)
def test_to_sheet_value_preserves_google_sheets_types(value, expected):
    assert exporter._to_sheet_value(value) == expected


def test_to_sheet_value_rejects_non_finite_numbers():
    with pytest.raises(ValueError, match="Non-finite"):
        exporter._to_sheet_value(Decimal("NaN"))

    with pytest.raises(ValueError, match="Non-finite"):
        exporter._to_sheet_value(float("inf"))


def test_fetch_marts_uses_dynamic_headers_and_handles_empty_data(monkeypatch):
    records = {
        exporter.MARTS[0]: (
            ("company_name", "fiscal_year"),
            [("Aster", 2025)],
        ),
        exporter.MARTS[1]: (("company_name",), []),
        exporter.MARTS[2]: (("calendar_year", "indicator"), [(2025, "温度")]),
        exporter.MARTS[3]: (("company_name", "fiscal_year"), []),
    }

    class FakeCursor:
        description = None

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def execute(self, query):
            self.mart = next(mart for mart in exporter.MARTS if mart.query == query)
            headers, _rows = records[self.mart]
            self.description = [SimpleNamespace(name=name) for name in headers]

        def fetchall(self):
            return records[self.mart][1]

    class FakeConnection:
        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def cursor(self):
            return FakeCursor()

    monkeypatch.setattr(exporter, "connect", lambda _database_url: FakeConnection())

    results = exporter._fetch_marts("postgresql://test")

    assert list(results) == list(exporter.MARTS)
    assert results[exporter.MARTS[0]] == [["company_name", "fiscal_year"], ["Aster", 2025]]
    assert results[exporter.MARTS[1]] == [["company_name"]]
    assert results[exporter.MARTS[2]] == [
        ["calendar_year", "indicator"],
        [2025, "温度"],
    ]
    assert results[exporter.MARTS[3]] == [["company_name", "fiscal_year"]]


def test_ensure_worksheets_creates_missing_tabs_and_expands_existing_tabs():
    class Request:
        def __init__(self, execute):
            self.execute_request = execute

        def execute(self):
            return self.execute_request()

    class Spreadsheets:
        def __init__(self):
            self.properties = [
                {
                    "sheetId": 10,
                    "title": "CompanyPerformance",
                    "gridProperties": {"rowCount": 20, "columnCount": 26},
                }
            ]
            self.batch_bodies = []

        def get(self, **_kwargs):
            return Request(
                lambda: {
                    "sheets": [{"properties": item} for item in self.properties]
                }
            )

        def batchUpdate(self, *, body, **_kwargs):
            def execute():
                self.batch_bodies.append(body)
                for request in body["requests"]:
                    if "addSheet" in request:
                        properties = request["addSheet"]["properties"]
                        self.properties.append(
                            {
                                **properties,
                                "sheetId": 10 + len(self.properties),
                            }
                        )
                    elif "updateSheetProperties" in request:
                        update = request["updateSheetProperties"]["properties"]
                        existing = next(
                            item for item in self.properties
                            if item["sheetId"] == update["sheetId"]
                        )
                        existing["gridProperties"].update(update["gridProperties"])
                return {}

            return Request(execute)

    class Service:
        def __init__(self):
            self.api = Spreadsheets()

        def spreadsheets(self):
            return self.api

    service = Service()
    data = {
        mart: [[f"column_{index}" for index in range(27 if index == 0 else 2)]]
        for index, mart in enumerate(exporter.MARTS)
    }

    sheets = exporter._ensure_worksheets(service, "sheet-id", data)

    assert set(sheets) == {mart.worksheet for mart in exporter.MARTS}
    assert [request["addSheet"]["properties"]["title"] for request in
            service.api.batch_bodies[0]["requests"]] == [
        "PeerComparison",
        "MacroAnnual",
        "CompanyMacroPanel",
    ]
    resize = service.api.batch_bodies[1]["requests"][0]["updateSheetProperties"]
    assert resize["properties"]["gridProperties"]["rowCount"] == 20
    assert resize["properties"]["gridProperties"]["columnCount"] == 27


def test_write_marts_clears_only_values_and_batches_all_tabs():
    class Request:
        def execute(self):
            return {}

    class Service:
        body = None

        def spreadsheets(self):
            return self

        def batchUpdate(self, *, body, **_kwargs):
            self.body = body
            return Request()

    service = Service()
    sheets = {
        mart.worksheet: {"sheetId": index}
        for index, mart in enumerate(exporter.MARTS, start=1)
    }
    data = {
        mart: [[f"header_{index}"]]
        for index, mart in enumerate(exporter.MARTS)
    }
    data[exporter.MARTS[0]] = [["revenue_usd", "optional"], [12.5, None]]

    exporter._write_marts(service, "sheet-id", sheets, data)

    requests = service.body["requests"]
    assert len(requests) == 8
    assert requests[0] == {
        "updateCells": {
            "range": {"sheetId": 1},
            "fields": "userEnteredValue",
        }
    }
    cells = requests[1]["updateCells"]["rows"]
    assert cells[0]["values"][0]["userEnteredValue"] == {"stringValue": "revenue_usd"}
    assert cells[1]["values"][0]["userEnteredValue"] == {"numberValue": 12.5}
    assert cells[1]["values"][1] == {}
