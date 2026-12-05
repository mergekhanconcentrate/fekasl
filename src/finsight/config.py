# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import json
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")


def required_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Required environment variable {name!r} is not set")
    return value


def load_companies() -> list[dict[str, str]]:
    path = ROOT / "config" / "companies.json"
    with path.open("r", encoding="utf-8") as handle:
        items = json.load(handle)
    for item in items:
        item["cik"] = str(item["cik"]).zfill(10)
    return items


def load_metric_map() -> dict[str, dict[str, str | int]]:
    import csv

    path = ROOT / "config" / "metric_tag_map.csv"
    result: dict[str, dict[str, str | int]] = {}
    with path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            result[row["tag"]] = {
                "metric_name": row["metric_name"],
                "statement": row["statement"],
                "metric_type": row["metric_type"],
                "expected_unit": row["expected_unit"],
                "priority": int(row["priority"]),
            }
    return result
