# free signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

import psycopg
from psycopg.types.json import Jsonb

from .normalize import FACT_COLUMNS

logger = logging.getLogger(__name__)
ROOT = Path(__file__).resolve().parents[2]


def connect(database_url: str) -> psycopg.Connection:
    return psycopg.connect(database_url, connect_timeout=20, application_name="finsight")


def ensure_database_objects(conn: psycopg.Connection) -> None:
    script = (ROOT / "sql" / "bootstrap.sql").read_text(encoding="utf-8")
    
    with conn.cursor() as cur:
        for statement in script.split(";"):
            if statement.strip():
                cur.execute(statement)
    conn.commit()


def upsert_company(conn: psycopg.Connection, company: dict[str, str], sec_entity_name: str, source_url: str) -> None:
    sql = """
    INSERT INTO raw.companies (cik, ticker, display_name, sec_entity_name, source_url, updated_at)
    VALUES (%s, %s, %s, %s, %s, NOW())
    ON CONFLICT (cik) DO UPDATE SET
        ticker = EXCLUDED.ticker,
        display_name = EXCLUDED.display_name,
        sec_entity_name = EXCLUDED.sec_entity_name,
        source_url = EXCLUDED.source_url,
        updated_at = NOW()
    """
    with conn.cursor() as cur:
        cur.execute(sql, (company["cik"], company["ticker"], company["display_name"], sec_entity_name, source_url))


def upsert_raw_payload(conn: psycopg.Connection, cik: str, payload: dict[str, Any], source_url: str) -> None:
    sql = """
    INSERT INTO raw.sec_company_facts (cik, payload, fetched_at, source_url)
    VALUES (%s, %s, NOW(), %s)
    ON CONFLICT (cik) DO UPDATE SET
        payload = EXCLUDED.payload,
        fetched_at = NOW(),
        source_url = EXCLUDED.source_url
    """
    with conn.cursor() as cur:
        cur.execute(sql, (cik, Jsonb(payload), source_url))


def insert_facts(conn: psycopg.Connection, rows: list[dict[str, Any]]) -> int:
    if not rows:
        return 0
    placeholders = ",".join(["%s"] * len(FACT_COLUMNS))
    columns = ",".join(FACT_COLUMNS)
    sql = f"INSERT INTO raw.sec_facts ({columns}) VALUES ({placeholders}) ON CONFLICT (fact_id) DO NOTHING"
    values = [tuple(row.get(column) for column in FACT_COLUMNS) for row in rows]
    with conn.cursor() as cur:
        cur.executemany(sql, values)
        inserted = cur.rowcount
    return max(inserted, 0)


def upsert_fred_observations(conn: psycopg.Connection, rows: list[dict[str, Any]]) -> int:
    if not rows:
        return 0
    sql = """
    INSERT INTO raw.fred_observations
        (series_id, observation_date, value, realtime_start, realtime_end, source_url, fetched_at)
    VALUES (%s, %s, %s, %s, %s, %s, NOW())
    ON CONFLICT (series_id, observation_date) DO UPDATE SET
        value = EXCLUDED.value,
        realtime_start = EXCLUDED.realtime_start,
        realtime_end = EXCLUDED.realtime_end,
        source_url = EXCLUDED.source_url,
        fetched_at = NOW()
    """
    values = [
        (r["series_id"], r["observation_date"], r["value"],
         r.get("realtime_start"), r.get("realtime_end"), r["source_url"])
        for r in rows
    ]
    with conn.cursor() as cur:
        cur.executemany(sql, values)
        inserted = cur.rowcount
    return max(inserted, 0)
