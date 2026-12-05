# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import logging
import os
import time
from datetime import datetime, timezone

from .config import load_companies, load_metric_map, required_env
from .database import (connect, ensure_database_objects, insert_facts, upsert_company, upsert_raw_payload, upsert_fred_observations)
from .fred_client import FredClient
from .normalize import normalize_company_facts
from .sec_client import SecClient

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
)
logger = logging.getLogger("finsight.pipeline")


def run() -> None:
    database_url = required_env("DATABASE_URL")
    user_agent = required_env("SEC_USER_AGENT")
    companies = load_companies()
    metric_map = load_metric_map()
    client = SecClient(user_agent=user_agent)

    total_rows = 0
    with connect(database_url) as conn:
        ensure_database_objects(conn)
        for index, company in enumerate(companies):
            logger.info("Fetching SEC company facts for %s (%s)", company["ticker"], company["cik"])
            payload, source_url = client.fetch_company_facts(company["cik"])
            rows = normalize_company_facts(payload, company, metric_map, source_url)
            sec_name = str(payload.get("entityName", ""))
            upsert_company(conn, company, sec_name, source_url)
            upsert_raw_payload(conn, company["cik"], payload, source_url)
            inserted = insert_facts(conn, rows)
            conn.commit()
            total_rows += inserted
            logger.info("%s: parsed=%s inserted=%s", company["ticker"], len(rows), inserted)
            if index < len(companies) - 1:
                time.sleep(0.25)

        fred_api_key = os.getenv("FRED_API_KEY", "").strip()
        if fred_api_key:
            fred_client = FredClient(fred_api_key)
            macro_rows = []
            for series_id in FredClient.SERIES:
                macro_rows.extend(fred_client.fetch_series(series_id))
                time.sleep(0.15)
            upsert_fred_observations(conn, macro_rows)
            conn.commit()
            logger.info("FRED macro observations processed=%s", len(macro_rows))
        else:
            logger.warning("FRED_API_KEY not configured; macro/econometric extension will remain empty")

    logger.info("Pipeline ingestion completed. New fact rows inserted=%s", total_rows)
    print(f"FINSIGHT_INGESTION_OK inserted_rows={total_rows} completed_at={datetime.now(timezone.utc).isoformat()}")


if __name__ == "__main__":
    run()
