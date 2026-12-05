from __future__ import annotations

import hashlib
import json
from datetime import date
from decimal import Decimal, InvalidOperation
from typing import Any


FACT_COLUMNS = (
    "fact_id", "cik", "company_name", "taxonomy", "tag", "metric_name",
    "statement", "metric_type", "priority", "unit", "start_date", "end_date",
    "fiscal_year", "fiscal_period", "form", "filed_date", "accession_number",
    "frame", "value", "source_url",
)


def _to_int(value: Any) -> int | None:
    try:
        return int(value) if value is not None else None
    except (TypeError, ValueError):
        return None


def normalize_company_facts(
    payload: dict[str, Any],
    company: dict[str, str],
    metric_map: dict[str, dict[str, str | int]],
    source_url: str,
) -> list[dict[str, Any]]:
    """Return selected annual-capable US-GAAP facts in a stable row format.

    Keep the raw payload separately. This normalized table retains filing context
    (period, form, accession, unit and tag) so downstream SQL can choose correctly.
    """
    cik = str(company["cik"]).zfill(10)
    display_name = company["display_name"]
    facts_root = payload.get("facts", {}).get("us-gaap", {})
    rows: list[dict[str, Any]] = []

    for tag, mapping in metric_map.items():
        tag_payload = facts_root.get(tag)
        if not tag_payload:
            continue
        units = tag_payload.get("units", {})
        unit = str(mapping["expected_unit"])
        observations = units.get(unit, [])
        for item in observations:
            form = item.get("form")
            fiscal_period = item.get("fp")
            end_date = item.get("end")
            fiscal_year = _to_int(item.get("fy"))
            value = item.get("val")

            
            if form not in {"10-K", "10-K/A"}:
                continue
            if fiscal_period != "FY" or not end_date or fiscal_year is None or value is None:
                continue

            start_date = item.get("start")
            metric_type = str(mapping["metric_type"])
            if metric_type == "duration" and not start_date:
                continue
            if metric_type == "instant" and start_date:
                continue

            try:
                numeric_value = Decimal(str(value))
                date.fromisoformat(end_date)
                if start_date:
                    date.fromisoformat(start_date)
                filed_date = item.get("filed")
                if filed_date:
                    date.fromisoformat(filed_date)
            except (TypeError, ValueError, InvalidOperation):
                continue

            identity = {
                "cik": cik,
                "taxonomy": "us-gaap",
                "tag": tag,
                "unit": unit,
                "start": start_date,
                "end": end_date,
                "fy": fiscal_year,
                "fp": fiscal_period,
                "form": form,
                "filed": item.get("filed"),
                "accn": item.get("accn"),
                "value": str(value),
            }
            fact_id = hashlib.sha256(
                json.dumps(identity, sort_keys=True, separators=(",", ":")).encode("utf-8")
            ).hexdigest()

            rows.append(
                {
                    "fact_id": fact_id,
                    "cik": cik,
                    "company_name": display_name,
                    "taxonomy": "us-gaap",
                    "tag": tag,
                    "metric_name": str(mapping["metric_name"]),
                    "statement": str(mapping["statement"]),
                    "metric_type": metric_type,
                    "priority": int(mapping["priority"]),
                    "unit": unit,
                    "start_date": start_date,
                    "end_date": end_date,
                    "fiscal_year": fiscal_year,
                    "fiscal_period": fiscal_period,
                    "form": form,
                    "filed_date": item.get("filed"),
                    "accession_number": item.get("accn"),
                    "frame": item.get("frame"),
                    "value": numeric_value,
                    "source_url": source_url,
                }
            )
    return rows
