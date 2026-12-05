CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS analytics;

CREATE TABLE IF NOT EXISTS raw.companies (
    cik VARCHAR(10) PRIMARY KEY,
    ticker VARCHAR(12) NOT NULL,
    display_name TEXT NOT NULL,
    sec_entity_name TEXT,
    source_url TEXT NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS raw.sec_company_facts (
    cik VARCHAR(10) PRIMARY KEY REFERENCES raw.companies(cik),
    payload JSONB NOT NULL,
    fetched_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    source_url TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS raw.sec_facts (
    fact_id CHAR(64) PRIMARY KEY,
    cik VARCHAR(10) NOT NULL REFERENCES raw.companies(cik),
    company_name TEXT NOT NULL,
    taxonomy TEXT NOT NULL,
    tag TEXT NOT NULL,
    metric_name TEXT NOT NULL,
    statement TEXT NOT NULL,
    metric_type TEXT NOT NULL CHECK (metric_type IN ('duration', 'instant')),
    priority INTEGER NOT NULL,
    unit TEXT NOT NULL,
    start_date DATE,
    end_date DATE NOT NULL,
    fiscal_year INTEGER,
    fiscal_period TEXT,
    form TEXT,
    filed_date DATE,
    accession_number TEXT,
    frame TEXT,
    value NUMERIC(28, 6) NOT NULL,
    source_url TEXT NOT NULL,
    ingested_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS ix_sec_facts_company_year
    ON raw.sec_facts (cik, fiscal_year, metric_name);
CREATE INDEX IF NOT EXISTS ix_sec_facts_period
    ON raw.sec_facts (end_date, form, fiscal_period);
CREATE INDEX IF NOT EXISTS ix_sec_facts_metric
    ON raw.sec_facts (metric_name, unit);


CREATE TABLE IF NOT EXISTS raw.fred_observations (
    series_id VARCHAR(20) NOT NULL,
    observation_date DATE NOT NULL,
    value NUMERIC(24, 8),
    realtime_start DATE,
    realtime_end DATE,
    source_url TEXT NOT NULL,
    fetched_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (series_id, observation_date)
);

CREATE INDEX IF NOT EXISTS ix_fred_observations_date
    ON raw.fred_observations (observation_date, series_id);
