from __future__ import annotations

import json
import logging
import math
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any

import psycopg

from .config import required_env
from .database import connect

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Mart:
    table: str
    worksheet: str
    query: str


MARTS = (
    Mart(
        "analytics.mart_company_performance",
        "CompanyPerformance",
        "SELECT * FROM analytics.mart_company_performance ORDER BY company_name, fiscal_year",
    ),
    Mart(
        "analytics.mart_peer_comparison",
        "PeerComparison",
        "SELECT * FROM analytics.mart_peer_comparison ORDER BY company_name",
    ),
    Mart(
        "analytics.mart_macro_annual",
        "MacroAnnual",
        "SELECT * FROM analytics.mart_macro_annual ORDER BY calendar_year",
    ),
    Mart(
        "analytics.mart_company_macro_panel",
        "CompanyMacroPanel",
        "SELECT * FROM analytics.mart_company_macro_panel ORDER BY company_name, fiscal_year",
    ),
)


def _to_sheet_value(value: Any) -> Any:
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    if isinstance(value, Decimal):
        number = float(value)
        if not math.isfinite(number):
            raise ValueError("Non-finite Decimal values cannot be written to Google Sheets")
        return number
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("Non-finite float values cannot be written to Google Sheets")
        return value
    if isinstance(value, str):
        return value
    return str(value)


def _cell_data(value: Any) -> dict[str, Any]:
    if value is None:
        return {}
    if isinstance(value, bool):
        return {"userEnteredValue": {"boolValue": value}}
    if isinstance(value, (int, float)):
        return {"userEnteredValue": {"numberValue": value}}
    return {"userEnteredValue": {"stringValue": str(value)}}


def _fetch_marts(database_url: str) -> dict[Mart, list[list[Any]]]:
    results: dict[Mart, list[list[Any]]] = {}
    with connect(database_url) as connection, connection.cursor() as cursor:
        for mart in MARTS:
            try:
                cursor.execute(mart.query)
                if cursor.description is None:
                    raise RuntimeError(f"Query returned no column metadata for {mart.table}")
                headers = [column.name for column in cursor.description]
                rows = cursor.fetchall()
                results[mart] = [
                    headers,
                    *[[_to_sheet_value(value) for value in row] for row in rows],
                ]
            except (psycopg.Error, TypeError, ValueError) as exc:
                raise RuntimeError(
                    f"Failed to query or convert data from {mart.table}"
                ) from exc
    return results


def _spreadsheet_sheets(service: Any, spreadsheet_id: str) -> list[dict[str, Any]]:
    response = (
        service.spreadsheets()
        .get(
            spreadsheetId=spreadsheet_id,
            fields="sheets(properties(sheetId,title,gridProperties(rowCount,columnCount)))",
        )
        .execute()
    )
    return [sheet["properties"] for sheet in response.get("sheets", [])]


def _ensure_worksheets(
    service: Any,
    spreadsheet_id: str,
    data: dict[Mart, list[list[Any]]],
) -> dict[str, dict[str, Any]]:
    sheets = _spreadsheet_sheets(service, spreadsheet_id)
    sheets_by_title = {sheet["title"]: sheet for sheet in sheets}
    missing = [mart for mart in MARTS if mart.worksheet not in sheets_by_title]

    if missing:
        add_requests = []
        for mart in missing:
            values = data[mart]
            add_requests.append(
                {
                    "addSheet": {
                        "properties": {
                            "title": mart.worksheet,
                            "gridProperties": {
                                "rowCount": max(1000, len(values)),
                                "columnCount": max(26, len(values[0])),
                            },
                        }
                    }
                }
            )
        service.spreadsheets().batchUpdate(
            spreadsheetId=spreadsheet_id,
            body={"requests": add_requests},
        ).execute()
        sheets_by_title = {
            sheet["title"]: sheet
            for sheet in _spreadsheet_sheets(service, spreadsheet_id)
        }

    resize_requests = []
    for mart in MARTS:
        properties = sheets_by_title[mart.worksheet]
        grid = properties.get("gridProperties", {})
        values = data[mart]
        required_rows = len(values)
        required_columns = len(values[0])
        row_count = max(grid.get("rowCount", 0), required_rows)
        column_count = max(grid.get("columnCount", 0), required_columns)
        if row_count != grid.get("rowCount") or column_count != grid.get("columnCount"):
            resize_requests.append(
                {
                    "updateSheetProperties": {
                        "properties": {
                            "sheetId": properties["sheetId"],
                            "gridProperties": {
                                "rowCount": row_count,
                                "columnCount": column_count,
                            },
                        },
                        "fields": "gridProperties.rowCount,gridProperties.columnCount",
                    }
                }
            )

    if resize_requests:
        service.spreadsheets().batchUpdate(
            spreadsheetId=spreadsheet_id,
            body={"requests": resize_requests},
        ).execute()
    return sheets_by_title


def _write_marts(
    service: Any,
    spreadsheet_id: str,
    sheets: dict[str, dict[str, Any]],
    data: dict[Mart, list[list[Any]]],
) -> None:
    requests = []
    for mart in MARTS:
        sheet_id = sheets[mart.worksheet]["sheetId"]
        values = data[mart]
        requests.extend(
            [
                {
                    "updateCells": {
                        "range": {"sheetId": sheet_id},
                        "fields": "userEnteredValue",
                    }
                },
                {
                    "updateCells": {
                        "start": {
                            "sheetId": sheet_id,
                            "rowIndex": 0,
                            "columnIndex": 0,
                        },
                        "rows": [
                            {"values": [_cell_data(value) for value in row]}
                            for row in values
                        ],
                        "fields": "userEnteredValue",
                    }
                },
            ]
        )

    service.spreadsheets().batchUpdate(
        spreadsheetId=spreadsheet_id,
        body={"requests": requests},
    ).execute()

    for mart in MARTS:
        logger.info(
            "Synchronized %s rows from %s to worksheet %s",
            len(data[mart]) - 1,
            mart.table,
            mart.worksheet,
        )


def sync_sheet() -> None:
    database_url = required_env("DATABASE_URL")
    credentials_raw = required_env("GOOGLE_SERVICE_ACCOUNT_JSON")
    spreadsheet_id = required_env("GOOGLE_SHEET_ID")

    try:
        credentials_info = json.loads(credentials_raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError("GOOGLE_SERVICE_ACCOUNT_JSON must contain valid JSON") from exc

    data = _fetch_marts(database_url)

    from google.oauth2 import service_account
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError

    credentials = service_account.Credentials.from_service_account_info(
        credentials_info,
        scopes=["https://www.googleapis.com/auth/spreadsheets"],
    )
    service = build("sheets", "v4", credentials=credentials, cache_discovery=False)

    try:
        sheets = _ensure_worksheets(service, spreadsheet_id, data)
        _write_marts(service, spreadsheet_id, sheets, data)
    except HttpError as exc:
        worksheet_names = ", ".join(mart.worksheet for mart in MARTS)
        raise RuntimeError(
            f"Google Sheets synchronization failed for spreadsheet tabs: {worksheet_names}"
        ) from exc


if __name__ == "__main__":
    sync_sheet()
