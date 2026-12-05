# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from decimal import Decimal

from src.finsight.normalize import normalize_company_facts


def test_normalize_keeps_annual_duration_fact_and_context():
    payload = {
        "entityName": "Example Holdings Inc.",
        "facts": {
            "us-gaap": {
                "Revenues": {
                    "units": {
                        "USD": [
                            {
                                "start": "2024-01-01", "end": "2024-12-31", "val": 1000,
                                "accn": "0000000000-25-000001", "fy": 2024, "fp": "FY",
                                "form": "10-K", "filed": "2025-02-10", "frame": "CY2024",
                            },
                            {
                                "start": "2024-01-01", "end": "2024-09-30", "val": 700,
                                "accn": "0000000000-24-000001", "fy": 2024, "fp": "Q3",
                                "form": "10-Q", "filed": "2024-11-01",
                            },
                        ]
                    }
                }
            }
        },
    }
    company = {"cik": "0000000001", "ticker": "EXM", "display_name": "Example Inc."}
    metric_map = {
        "Revenues": {
            "metric_name": "revenue", "statement": "income_statement",
            "metric_type": "duration", "expected_unit": "USD", "priority": 1,
        }
    }
    rows = normalize_company_facts(payload, company, metric_map, "https://example.test")
    assert len(rows) == 1
    assert rows[0]["fiscal_year"] == 2024
    assert rows[0]["metric_name"] == "revenue"
    assert rows[0]["company_name"] == "Example Inc."
    assert rows[0]["value"] == Decimal("1000")


def test_normalize_skips_instant_fact_when_metric_is_duration():
    payload = {
        "entityName": "Example",
        "facts": {"us-gaap": {"Revenues": {"units": {"USD": [{
            "end": "2024-12-31", "val": 1000, "fy": 2024,
            "fp": "FY", "form": "10-K", "filed": "2025-02-10"
        }]}}}},
    }
    company = {"cik": "0000000001", "ticker": "EXM", "display_name": "Example Inc."}
    metric_map = {
        "Revenues": {
            "metric_name": "revenue", "statement": "income_statement",
            "metric_type": "duration", "expected_unit": "USD", "priority": 1,
        }
    }
    assert normalize_company_facts(payload, company, metric_map, "https://example.test") == []
