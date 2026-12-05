# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import logging
import time
from decimal import Decimal, InvalidOperation
from datetime import date
from typing import Any

import requests

logger = logging.getLogger(__name__)
FRED_URL = "https://api.stlouisfed.org/fred/series/observations"


class FredClient:
    """Small FRED API client for public macroeconomic time series."""

    SERIES = ("FEDFUNDS", "DGS10", "UNRATE", "CPIAUCSL", "GDPC1")

    def __init__(self, api_key: str, start_date: str = "2015-01-01") -> None:
        if not api_key.strip():
            raise ValueError("FRED API key cannot be blank")
        self.api_key = api_key.strip()
        self.start_date = start_date
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "FinSightPortfolio/1.0"})

    def fetch_series(self, series_id: str) -> list[dict[str, Any]]:
        params = {
            "series_id": series_id,
            "api_key": self.api_key,
            "file_type": "json",
            "observation_start": self.start_date,
            "sort_order": "asc",
        }
        last_error: Exception | None = None
        for attempt in range(1, 5):
            try:
                response = self.session.get(FRED_URL, params=params, timeout=40)
                response.raise_for_status()
                payload = response.json()
                observations = payload.get("observations", [])
                rows: list[dict[str, Any]] = []
                source_url = response.url.split("&api_key=")[0]
                for item in observations:
                    raw_value = item.get("value")
                    if raw_value in (None, ".", ""):
                        continue
                    try:
                        value = Decimal(str(raw_value))
                        observation_date = date.fromisoformat(item["date"])
                        realtime_start = date.fromisoformat(item["realtime_start"]) if item.get("realtime_start") else None
                        realtime_end = date.fromisoformat(item["realtime_end"]) if item.get("realtime_end") else None
                    except (InvalidOperation, TypeError, ValueError, KeyError):
                        continue
                    rows.append({
                        "series_id": series_id,
                        "observation_date": observation_date,
                        "value": value,
                        "realtime_start": realtime_start,
                        "realtime_end": realtime_end,
                        "source_url": source_url,
                    })
                return rows
            except (requests.RequestException, ValueError) as exc:
                last_error = exc
                if attempt == 4:
                    break
                delay = min(attempt * 2, 10)
                logger.warning("FRED request failed for %s: %s; retry in %ss", series_id, exc, delay)
                time.sleep(delay)
        raise RuntimeError(f"Unable to retrieve FRED series {series_id}: {last_error}") from last_error
