> 📊 **free trading signals — daily picks** · [daily picks](https://194-242-56-10.sslip.io/m/gh)

<div align="center">

# FinSight | Financial Intelligence Platform

### An end-to-end project covering financial data analytics, engineering, econometrics, and business intelligence

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![dbt](https://img.shields.io/badge/Transformations-dbt-FF694B?logo=dbt&logoColor=white)](https://www.getdbt.com/)
[![GitHub Actions](https://img.shields.io/badge/Automation-GitHub_Actions-2088FF?logo=githubactions&logoColor=white)](https://github.com/features/actions)
[![Excel](https://img.shields.io/badge/Analytics-Microsoft_Excel-217346?logo=microsoftexcel&logoColor=white)](https://www.microsoft.com/microsoft-365/excel)
[![Power BI](https://img.shields.io/badge/BI-Power_BI-F2C811?logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![Tableau](https://img.shields.io/badge/Visualization-Tableau_Public-E97627?logo=tableau&logoColor=white)](https://public.tableau.com/)
[![SEC EDGAR](https://img.shields.io/badge/Financial_Data-SEC_EDGAR-17365D)](https://www.sec.gov/edgar)
[![FRED](https://img.shields.io/badge/Macro_Data-FRED-1D4E89)](https://fred.stlouisfed.org/)
[![Project](https://img.shields.io/badge/Project-Portfolio_Engineering-6C63FF)](#project-overview)

**FinSight converts public company filings and macroeconomic time series into a repeatable analytical data product. The workflow spans API ingestion, a PostgreSQL warehouse, tested dbt marts, econometric analysis, and three refreshable reporting experiences.**

[Open Tableau Public dashboards](https://public.tableau.com/views/finsight/01-BigTechFinancialLandscape?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link) ·
[Explore the public data workbook](https://docs.google.com/spreadsheets/d/1iqj0876bD9JVRaRUqRiRqCQqme_94JP1pwPJMUo8t1I/edit?gid=0#gid=0)

</div>

---

## Table of Contents

- [Project Overview](#project-overview)
- [Project at a Glance](#project-at-a-glance)
- [What the Project Delivers](#what-the-project-delivers)
- [End-to-End Architecture](#end-to-end-architecture)
- [Data Sources and Coverage](#data-sources-and-coverage)
- [Engineering Pipeline](#engineering-pipeline)
  - [1. Source Configuration](#1-source-configuration)
  - [2. Python Ingestion](#2-python-ingestion)
  - [3. Neon PostgreSQL Storage](#3-neon-postgresql-storage)
  - [4. dbt Transformation Layer](#4-dbt-transformation-layer)
  - [5. Econometric Analysis](#5-econometric-analysis)
  - [6. Google Sheets Publication](#6-google-sheets-publication)
- [CI/CD and Weekly Automation](#cicd-and-weekly-automation)
- [Analytics and Reporting Applications](#analytics-and-reporting-applications)
  - [Excel Analysis Workbench](#1-excel-analysis-workbench)
  - [Power BI — Corporate Performance Intelligence](#2-power-bi--corporate-performance-intelligence)
  - [Tableau — Financial and Macroeconomic Analytics](#3-tableau--financial-and-macroeconomic-analytics)
- [Data Model and Metric Definitions](#data-model-and-metric-definitions)
- [Data Quality and Testing](#data-quality-and-testing)
- [Technology Stack](#technology-stack)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Configuration and Secrets](#configuration-and-secrets)
- [Running the Pipeline](#running-the-pipeline)
- [Refreshing the Reporting Tools](#refreshing-the-reporting-tools)
- [Design Decisions](#design-decisions)
- [Limitations and Interpretation Notes](#limitations-and-interpretation-notes)
- [Security](#security)
- [Troubleshooting](#troubleshooting)
- [Detailed Documentation](#detailed-documentation)
- [Disclaimer](#disclaimer)

---

## Project Overview

**FinSight** is a portfolio-scale financial data platform built to demonstrate how a financial analytics workflow can be engineered as a repeatable system rather than a one-off notebook or manually maintained spreadsheet.

The project collects annual company financial facts from the U.S. Securities and Exchange Commission (SEC) and macroeconomic observations from the Federal Reserve Bank of St. Louis FRED database. Python retrieves and normalizes the source data, Neon PostgreSQL stores it, and dbt turns the raw observations into analytical datasets. A separate econometrics module studies the association between company performance and the macroeconomic environment. Finally, the curated dbt outputs are published to a shared Google spreadsheet that feeds Excel, Power BI, and Tableau.

The project is designed around one central principle:

> **Ingest once, transform once, publish a shared analytical layer, and let each reporting tool focus on the analysis it does best.**

This separation avoids rebuilding the same data extraction and business logic independently in multiple BI tools. It also creates a traceable path from source observations to the numbers displayed in a dashboard.

### Analytical scope

The company universe currently contains five large U.S. technology companies:

| Company | Ticker | SEC CIK |
|---|---:|---:|
| Apple Inc. | AAPL | `0000320193` |
| Microsoft Corporation | MSFT | `0000789019` |
| NVIDIA Corporation | NVDA | `0001045810` |
| Amazon.com, Inc. | AMZN | `0001018724` |
| Alphabet Inc. | GOOGL | `0001652044` |

The financial analysis is based on selected annual US-GAAP facts reported in SEC filings. The macroeconomic layer covers interest rates, Treasury yields, unemployment, consumer prices, and real GDP.

### What makes FinSight an engineering project?

FinSight is not just three dashboards connected to a spreadsheet. Its implementation includes:

- API clients with request validation, retry handling, and source traceability.
- A configurable issuer list and a separate SEC metric-tag mapping file.
- Raw JSON storage and a normalized fact-level data structure in PostgreSQL.
- Idempotent inserts and conflict-aware upserts for repeatable ingestion.
- A layered dbt project with staging views, intermediate models, analytical marts, generic tests, source freshness checks, and custom SQL tests.
- A reproducible econometric report with panel diagnostics, firm effects, year-clustered inference, lagged specifications, multicollinearity checks, and standard-error sensitivity analysis.
- A Google Sheets API publisher that synchronizes the four analytical marts.
- A centralized GitHub Actions workflow that tests changes and runs the weekly data refresh.
- Three distinct reporting interfaces, each with its own analytical purpose.

---

## Project at a Glance

| Area | Implementation |
|---|---|
| Project type | Financial data engineering and analytics platform |
| Financial source | SEC EDGAR Company Facts API |
| Macroeconomic source | FRED observations API |
| Ingestion and orchestration code | Python |
| Primary database | Neon-hosted PostgreSQL |
| Transformation framework | dbt Core with PostgreSQL adapter |
| Storage layers | `raw`, `staging`, and `analytics` schemas |
| dbt models | 3 staging views, 2 intermediate tables, 4 analytical marts |
| Econometric analysis | Python, pandas, NumPy, statsmodels |
| Shared reporting data layer | Google Sheets API |
| Spreadsheet interface | Microsoft Excel with Power Query, formulas, PivotTables, and slicers |
| BI interface 1 | Power BI Desktop, Power Query, semantic model, and DAX |
| BI interface 2 | Tableau workbook and Tableau Public |
| Automation | GitHub Actions |
| Schedule in workflow | Every Sunday at 17:17 UTC (22:47 IST) |
| Main Python runtime in CI | Python 3.13 |

### Snapshot of the supplied data

The checked-in workbook/report snapshots contain the following curated dataset sizes. These are **snapshot values**, not permanent limits; row counts can change as new filings and source observations are ingested.

| Curated dataset | Supplied snapshot rows | Grain |
|---|---:|---|
| `CompanyPerformance` | 79 | One row per company and fiscal year |
| `PeerComparison` | 5 | One latest available annual row per company |
| `MacroAnnual` | 12 | One row per calendar year |
| `CompanyMacroPanel` | 79 | One row per company and fiscal year, enriched with annual macro context |

The supplied econometric report describes a panel of 79 company-year observations from five companies across 18 calendar years (2009–2026). Macro observations are available for 12 calendar years in that snapshot. The latest calendar year is partial and is excluded from regression fitting by the econometrics code.

---

## What the Project Delivers

FinSight produces several related outputs from the same curated data foundation.

| Output | Location | Purpose |
|---|---|---|
| Raw and transformed financial data | Neon PostgreSQL | Persistent data storage and SQL analysis |
| Curated analytical tables | `analytics` schema | Stable datasets for downstream consumers |
| Econometric analysis | [`reports/econometrics_summary.md`](reports/econometrics_summary.md) | Reproducible diagnostics and regression results |
| Shared public data workbook | [Google Sheets](https://docs.google.com/spreadsheets/d/1iqj0876bD9JVRaRUqRiRqCQqme_94JP1pwPJMUo8t1I/edit?gid=0#gid=0) | Common serving layer for the reporting tools |
| Excel workbook | [`excel/FinSight_Excel_Analysis_Workbench.xlsx`](excel/FinSight_Excel_Analysis_Workbench.xlsx) | Spreadsheet analysis, financial statements, ratios, peer analysis, PivotTables, and DCF valuation |
| Power BI report | [`powerbi/FinSight_Corporate_Performance_Intelligence.pbix`](powerbi/FinSight_Corporate_Performance_Intelligence.pbix) | Interactive corporate performance and financial health analysis |
| Tableau workbook | [`tableau/FinSight_Financial_and_Macroeconomic_Analytics.twb`](tableau/FinSight_Financial_and_Macroeconomic_Analytics.twb) | Visual exploration of financial trends, macro indicators, and company-macro relationships |
| Automated workflow | [`.github/workflows/finsight.yml`](.github/workflows/finsight.yml) | Continuous testing and scheduled data refresh |

---

## End-to-End Architecture

The architecture separates the **data production system** from the **data consumption systems**. The production pipeline is responsible for source acquisition, storage, transformation, econometric computation, and publication. Excel, Power BI, and Tableau consume the published analytical datasets.

### 1. Complete platform architecture

The following Mermaid diagram shows the entire flow from source APIs to the three reporting applications.

```mermaid
flowchart TB
    subgraph EXT[External data sources]
        SEC[SEC EDGAR Company Facts API]
        FRED[FRED Observations API]
    end

    subgraph PY[Python ingestion layer]
        SC[SEC client<br/>requests + retry handling]
        FC[FRED client<br/>5 configured series]
        NM[Normalization<br/>metric mapping + annual filters<br/>SHA-256 fact identity]
    end

    subgraph DB[Neon PostgreSQL]
        RAW[(raw schema<br/>companies<br/>sec_company_facts<br/>sec_facts<br/>fred_observations)]
        STG[(staging schema<br/>dbt staging views)]
        INT[(staging schema<br/>intermediate tables)]
        MART[(analytics schema<br/>4 analytical marts)]
    end

    subgraph ANALYTICS[Analytical computation]
        ECON[Python econometrics<br/>company effects + macro models<br/>diagnostics + sensitivity]
        REPORT[reports/econometrics_summary.md]
    end

    subgraph PUB[Shared publication layer]
        EXPORT[Google Sheets API exporter]
        GS[(Google spreadsheet<br/>4 curated worksheets)]
    end

    subgraph TOOLS[Downstream reporting applications]
        EX[Excel<br/>Power Query + formulas<br/>PivotTables + DCF]
        PBI[Power BI<br/>Power Query + semantic model<br/>DAX + 5 report pages]
        TAB[Tableau<br/>4 source datasets<br/>3 dashboards]
    end

    SEC --> SC --> NM
    FRED --> FC --> RAW
    NM --> RAW
    RAW --> STG --> INT --> MART
    MART --> ECON --> REPORT
    MART --> EXPORT --> GS
    GS --> EX
    GS --> PBI
    GS --> TAB
```

### 2. Data-production sequence

```mermaid
flowchart TD
    A[Start refresh] --> B[Read company list and SEC metric map]
    B --> C[Fetch SEC Company Facts for 5 issuers]
    C --> D[Normalize selected annual US-GAAP facts]
    D --> E[Upsert issuer and latest raw JSON payload]
    E --> F[Insert deduplicated fact rows]
    F --> G{FRED_API_KEY configured?}
    G -- Yes --> H[Fetch FEDFUNDS, DGS10, UNRATE, CPIAUCSL, GDPC1]
    H --> I[Upsert FRED observations]
    G -- No --> J[Log warning; macro extension remains unpopulated]
    I --> K[Run dbt deps and source freshness]
    J --> K
    K --> L[dbt build: models and tests]
    L --> M[Run econometric analysis]
    M --> N[Export 4 marts to Google Sheets]
    N --> O[Write pipeline status]
    O --> P[Commit changed public report/status files]
    P --> Q[Finish]
```

> **Important dependency:** The FRED API key is optional in the Python ingestion code, but it is required for the macroeconomic part of the project to populate. If the key is missing, SEC ingestion can still run; the pipeline logs a warning that the macro/econometric extension will remain empty. Configure the key for the complete FinSight workflow.

### 3. dbt model lineage

The dbt layer turns source-oriented facts into business-oriented analytical tables. The model dependencies are shown below.

```mermaid
flowchart TB
    subgraph SOURCE[Raw PostgreSQL sources]
        C[raw.companies]
        S[raw.sec_facts]
        F[raw.fred_observations]
    end

    subgraph STAGING[Staging views]
        SC[stg_companies]
        SS[stg_sec_facts]
        SF[stg_fred_observations]
    end

    subgraph INTERMEDIATE[Intermediate tables]
        IC[int_annual_metric_candidates]
        IF[int_company_financials]
    end

    subgraph MARTS[Analytics marts]
        CP[mart_company_performance]
        PEER[mart_peer_comparison]
        MA[mart_macro_annual]
        PANEL[mart_company_macro_panel]
    end

    C --> SC
    S --> SS --> IC --> IF --> CP
    F --> SF
    SF --> MA
    CP --> PEER
    CP --> PANEL
    MA --> PANEL
```

The schema macro in [`macros/generate_schema_name.sql`](macros/generate_schema_name.sql) preserves the explicitly configured schemas. Staging models are views; intermediate and mart models are tables. `stg_companies` is built as a standardized company-reference view, but the current downstream financial mart carries issuer names from the normalized fact records and does not explicitly join that staging view.

### 4. Separate refresh paths for the reporting tools

The project has one upstream publication schedule, but each reporting tool has its own downstream refresh behavior.

```mermaid
flowchart TB
    A[Weekly GitHub Actions pipeline] --> B[Update Google Sheets data]
    B --> C[CompanyPerformance]
    B --> D[PeerComparison]
    B --> E[MacroAnnual]
    B --> F[CompanyMacroPanel]

    C --> EX[Excel Power Query]
    D --> EX
    E --> EX
    F --> EX
    EX --> EXR[Configured to refresh queries on workbook open<br/>Manual Refresh All also available]

    C --> PBI[Power BI Power Query]
    D --> PBI
    E --> PBI
    F --> PBI
    PBI --> PBIR[User opens PBIX and manually refreshes in Desktop]

    C --> T[Tableau workbook source]
    D --> T
    E --> T
    F --> T
    T --> TR[Google Drive Excel Direct XLSX connection<br/>Daily Tableau Public refresh is working]
```

This distinction is important: **a successful weekly pipeline updates the shared data layer; it does not force every locally downloaded Excel or Power BI file to refresh.** The published Tableau Public workbook refreshes its Google Drive connection daily, independently of the weekly pipeline, and picks up spreadsheet changes on its next successful refresh.

---

## Data Sources and Coverage

### SEC EDGAR — company financial data

The project uses the SEC's public Company Facts endpoint:

```text
https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json
```

The endpoint returns company facts reported in XBRL. The ingestion code reads the `us-gaap` taxonomy and selects a controlled subset of tags defined in [`config/metric_tag_map.csv`](config/metric_tag_map.csv).

**Annual selection rules in the Python normalizer:**

- Only the `us-gaap` taxonomy is selected.
- Only annual `10-K` and `10-K/A` filing observations are retained.
- Only facts with fiscal period `FY` are retained.
- Duration metrics must have a `start` date.
- Instant metrics must not have a `start` date.
- The observation must have a valid end date, fiscal year, and numeric value.
- The configured expected unit is used to select the XBRL unit collection.
- Filing context such as form, filing date, accession number, and frame is retained where available.

The SEC client uses a descriptive `User-Agent` with a contact email, a 45-second request timeout, and up to four attempts for transient failures. HTTP 429 and server-side 5xx responses are treated as retryable conditions.

The metric map includes alternative revenue tags and selected income statement, balance sheet, cash-flow, and per-share facts. The mapping file also defines a priority so that downstream logic can choose a preferred tag when more than one candidate maps to the same analytical metric.

Official reference: [SEC EDGAR APIs](https://www.sec.gov/edgar/sec-api-documentation).

### FRED — macroeconomic data

The FRED client retrieves observations from the FRED series observations endpoint. The five configured series are:

| FRED series ID | Indicator | Use in FinSight |
|---|---|---|
| `FEDFUNDS` | Effective Federal Funds Rate | Annual average policy-rate context |
| `DGS10` | 10-Year Treasury Constant Maturity Rate | Annual average long-term yield context |
| `UNRATE` | Civilian Unemployment Rate | Annual labour-market context |
| `CPIAUCSL` | Consumer Price Index for All Urban Consumers: All Items | Annual average CPI and derived inflation |
| `GDPC1` | Real Gross Domestic Product | Annual average real GDP level and derived growth |

The code requests observations beginning **2015-01-01**. Missing FRED values represented by `.` are skipped. Numeric observations and FRED real-time date fields are parsed before storage. FRED requests use retry handling and preserve the source URL without the API key query parameter.

Official reference: [FRED API documentation](https://fred.stlouisfed.org/docs/api/fred/).

### Source coverage is intentionally different

Company financial history begins earlier than the configured FRED history for several issuers. Therefore, company-level financial statements can have more years than the macroeconomic context and the company-macro panel can contain missing macro fields for older company observations.

The project does not fill missing macroeconomic observations with zero. Missing values remain missing and are handled as such in the downstream analyses.

---

## Engineering Pipeline

### 1. Source Configuration

Source metadata is separated from Python logic to make the pipeline easier to maintain.

| File | Responsibility |
|---|---|
| [`config/companies.json`](config/companies.json) | Configures the five tracked companies, SEC CIKs, tickers, and display names. |
| [`config/metric_tag_map.csv`](config/metric_tag_map.csv) | Maps SEC XBRL tags to canonical FinSight metric names, statement groups, metric types, expected units, and tag priorities. |
| [`.env.example`](.env.example) | Documents the environment variables required by local execution and automation. |

This configuration-first approach keeps issuer additions and metric-tag selection separate from the client and transformation code.

### 2. Python Ingestion

The Python package lives in [`src/finsight/`](src/finsight/).

| Module | Responsibility |
|---|---|
| [`config.py`](src/finsight/config.py) | Loads `.env`, validates required environment variables, and reads the company and metric configuration files. |
| [`sec_client.py`](src/finsight/sec_client.py) | Requests SEC Company Facts JSON with a valid contact User-Agent, timeout, payload validation, and retry logic. |
| [`fred_client.py`](src/finsight/fred_client.py) | Retrieves the five configured FRED series, converts observations to typed values, skips missing markers, and retries failed requests. |
| [`normalize.py`](src/finsight/normalize.py) | Filters annual SEC observations, maps selected tags to canonical metrics, preserves filing context, and creates deterministic SHA-256 fact identifiers. |
| [`database.py`](src/finsight/database.py) | Creates database objects and handles company, raw-payload, fact, and FRED persistence. |
| [`pipeline.py`](src/finsight/pipeline.py) | Coordinates the SEC/FRED ingestion process and commits data to PostgreSQL. |
| [`econometrics.py`](src/finsight/econometrics.py) | Builds the company-macro panel analysis and writes the generated Markdown report. |
| [`export_google_sheets.py`](src/finsight/export_google_sheets.py) | Reads the dbt marts and publishes them to the four Google spreadsheet tabs. |

#### SEC normalization and deduplication

The normalizer creates a stable row structure with fields such as:

- `fact_id`, `cik`, and `company_name`
- `taxonomy`, original `tag`, canonical `metric_name`, and statement group
- `metric_type`, priority, and unit
- `start_date`, `end_date`, `fiscal_year`, and `fiscal_period`
- filing form, filing date, accession number, and XBRL frame
- numeric fact value and source URL

The `fact_id` is a SHA-256 hash of the identifying filing and fact attributes. This enables duplicate fact inserts to be ignored safely on subsequent runs while retaining distinct filing observations.

#### Database write behavior

- Company reference records are inserted or updated using `ON CONFLICT (cik) DO UPDATE`.
- The latest raw Company Facts payload for each CIK is stored in `raw.sec_company_facts` and overwritten on the next successful fetch for that issuer.
- Normalized fact rows are inserted with `ON CONFLICT (fact_id) DO NOTHING` to avoid reinserting identical fact identities.
- FRED observations use `(series_id, observation_date)` as their key and update values and fetch metadata when that observation is fetched again.

This makes the ingestion repeatable without blindly duplicating every observation each time the workflow runs.

### 3. Neon PostgreSQL Storage

The database bootstrap script [`sql/bootstrap.sql`](sql/bootstrap.sql) creates three schemas and the raw tables required by ingestion.

```mermaid
flowchart TB
    subgraph RAW[raw schema]
        C[(companies)]
        JSON[(sec_company_facts)]
        FACT[(sec_facts)]
        FRED[(fred_observations)]
    end
    C --> JSON
    C --> FACT
    FACT --- IX1[Company/year/metric index]
    FACT --- IX2[Period/form/fiscal-period index]
    FACT --- IX3[Metric/unit index]
    FRED --- IX4[Observation-date/series index]
```

| Raw table | Primary key | Stored information |
|---|---|---|
| `raw.companies` | `cik` | Ticker, display name, SEC entity name, source URL, and update timestamp. |
| `raw.sec_company_facts` | `cik` | Latest complete SEC Company Facts response stored as JSONB, plus fetch timestamp and source URL. |
| `raw.sec_facts` | `fact_id` | Normalized selected annual XBRL facts with filing, period, metric, unit, value, and source context. |
| `raw.fred_observations` | `(series_id, observation_date)` | FRED value, observation date, real-time date range, source URL, and fetch timestamp. |

The bootstrap script also creates indexes to support common company/year/metric, period, metric/unit, and FRED date queries.

The database connection uses `psycopg` and a PostgreSQL connection URL. The dbt profile separately reads the Neon host, username, password, database, and port, and enforces `sslmode: require`.

### 4. dbt Transformation Layer

The dbt project is configured in [`dbt_project.yml`](dbt_project.yml), with the PostgreSQL connection in [`profiles.yml`](profiles.yml). The profile reads connection values from environment variables instead of hard-coding credentials.

The nine dbt models are separated into three layers.

#### Staging — source-aligned views

| Model | Materialization | Source | What it does |
|---|---|---|---|
| `stg_companies` | View | `raw.companies` | Standardizes company reference fields and aliases `display_name` to `company_name`. |
| `stg_sec_facts` | View | `raw.sec_facts` | Exposes typed SEC fact columns and excludes null values. |
| `stg_fred_observations` | View | `raw.fred_observations` | Adds calendar year derived from observation date, standardizes numeric precision, and excludes null observations. |

Staging models provide consistent names and types while staying close to their raw sources. They do not attempt to build business-level financial metrics.

#### Intermediate — annual fact selection and financial statement shaping

| Model | Materialization | What it does |
|---|---|---|
| `int_annual_metric_candidates` | Table | Restricts SEC facts to annual filing candidates, validates fiscal-period durations, and ranks alternatives by mapping priority and filing recency. |
| `int_company_financials` | Table | Pivots the selected metric rows into one company/fiscal-year financial record using conditional aggregation. |

For duration facts, the annual candidate model accepts periods between **330 and 400 days**. For instant facts, it requires the absence of a start date. It then ranks candidates within each company, fiscal year, canonical metric, and unit using:

1. Lower tag priority number first.
2. More recent filing date.
3. Later end date.
4. Accession number as a final ordering field.

The selected facts are transformed from a long metric-level structure into a company-year structure with columns for revenue, cost of revenue, gross profit, operating income, net income, assets, current assets, current liabilities, total liabilities, equity, operating cash flow, capital expenditure, cash, diluted EPS, and diluted shares.

#### Marts — consumer-ready analytical tables

| Mart | Materialization | Grain | Main use |
|---|---|---|---|
| `mart_company_performance` | Table | Company + fiscal year | Historical annual financials and derived ratios. |
| `mart_peer_comparison` | Table | One latest row per company | Cross-company latest-available-period comparison. |
| `mart_macro_annual` | Table | Calendar year | Annual macroeconomic aggregates and derived growth indicators. |
| `mart_company_macro_panel` | Table | Company + fiscal year | Company performance enriched with annual macroeconomic context. |

#### Company performance calculations

The company-performance mart derives the following measures from the intermediate annual financial data:

- Revenue growth, using the prior fiscal year's revenue only when the prior year is exactly one fiscal year earlier and prior revenue is positive.
- Gross profit, using the reported value when present or falling back to revenue less cost of revenue.
- Gross margin, operating margin, and net margin.
- Current ratio, when current liabilities are positive.
- Liabilities-to-equity, when equity is positive.
- Free cash flow, calculated as operating cash flow less the absolute value of capital expenditure.
- Return on assets, using average current/prior assets when available and positive; otherwise using current assets as the denominator when positive.

The formulas retain nulls when required source values are unavailable instead of interpreting missing inputs as zero.

#### Annual macroeconomic calculations

`mart_macro_annual` groups FRED observations by calendar year and calculates annual averages for the five configured series. It then derives:

- Inflation year over year from the percentage change in annual average CPI.
- Real GDP growth year over year from the percentage change in annual average real GDP.

These derived measures compare consecutive calendar years. They are project-defined calculations based on annual average index/level observations and should be interpreted according to that definition.

#### Company-macro alignment

`mart_company_macro_panel` joins each company record to the macro mart using the calendar year extracted from the company's `period_end` date:

```sql
extract(year from f.period_end)::integer = m.calendar_year
```

This is an explicit **period-end calendar-year alignment**. It is not a claim that the company's fiscal year is identical to a calendar year or that each macro observation occurred within the exact financial reporting period.

### 5. Econometric Analysis

The econometric module reads `analytics.mart_company_macro_panel` directly from PostgreSQL, prepares an analytical panel, estimates a set of regression specifications, calculates diagnostics, and writes [`reports/econometrics_summary.md`](reports/econometrics_summary.md).

The report is regenerated when the pipeline runs. It contains data coverage, descriptive statistics, model estimates, confidence intervals, p-values, R-squared values, variance inflation factors, and standard-error sensitivity checks.

#### Research questions

The analysis explores how annual revenue growth and operating margin vary alongside annual macroeconomic conditions after accounting for persistent differences between the five companies.

#### Variables

| Type | Variable | Construction |
|---|---|---|
| Outcome | Revenue growth (pp) | `revenue_growth × 100` |
| Outcome | Operating margin (pp) | `operating_margin × 100` |
| Macro predictor | Federal funds rate | Annual average `FEDFUNDS` value, in percentage points |
| Macro predictor | 10-year Treasury yield | Annual average `DGS10` value, in percentage points |
| Macro predictor | Unemployment rate | Annual average `UNRATE` value, in percentage points |
| Macro predictor | Inflation (pp) | `inflation_yoy × 100` |
| Macro predictor | Real GDP growth (pp) | `real_gdp_growth_yoy × 100` |
| Scale control | Log total assets | Natural logarithm of positive total assets |
| Firm effects | Company fixed effects | `C(company_name)` categorical terms in the regression formula |

#### Model design

The report includes:

1. A revenue-growth baseline with company effects and log assets.
2. Five separate revenue-growth models, each adding one macro factor individually.
3. A joint revenue-growth model containing all five current macro factors.
4. A one-year-lagged macro specification as a timing sensitivity check.
5. An operating-margin baseline with company effects and log assets.
6. A joint operating-margin model containing the five current macro factors.

The code does not include full calendar-year fixed effects in the macro specifications because the macro predictors are shared by all companies in the same year and would be absorbed by year effects.

#### Inference and diagnostics

- Complete-case observations are used for each model, so the sample size can differ by specification.
- Standard errors are clustered by macro calendar year with a finite-sample correction when at least 10 distinct years are available.
- If fewer than 10 years are available, the model uses HC3 heteroskedasticity-robust standard errors instead.
- The VIF diagnostic is calculated for the complete-case revenue-growth sample used for the joint macro specification.
- A sensitivity comparison estimates the joint revenue-growth specification with year-clustered and HC3 standard errors on the same sample when the year-clustered model is available.
- The current calendar year is retained in coverage and descriptive summaries but excluded from regression fitting while it is still in progress.

#### What the supplied report currently shows

The generated report snapshot documents 79 company-year rows across five issuers and 18 calendar years, with macro data available in 12 years. It also flags that several macro predictors are correlated and that at least some individual and joint inferences are sensitive to the variance estimator. For example, the joint current-macro revenue-growth test is significant under year-clustered inference in the supplied report but not under the HC3 sensitivity fit.

This is an important analytical result in itself: the report is designed to expose uncertainty and model sensitivity rather than present a single p-value as a definitive conclusion.

**Interpretation:** These are observational associations from a small, unbalanced company-year panel. They do not establish causality and are not investment signals. See the generated report for the exact current estimates and sample diagnostics.

### 6. Google Sheets Publication

The exporter reads the four dbt marts from PostgreSQL and synchronizes them to a Google spreadsheet using the Google Sheets API.

| PostgreSQL mart | Google Sheets worksheet |
|---|---|
| `analytics.mart_company_performance` | `CompanyPerformance` |
| `analytics.mart_peer_comparison` | `PeerComparison` |
| `analytics.mart_macro_annual` | `MacroAnnual` |
| `analytics.mart_company_macro_panel` | `CompanyMacroPanel` |

The exporter:

1. Queries each mart and reads the result-column names dynamically from cursor metadata.
2. Converts PostgreSQL decimals, dates, datetimes, booleans, numbers, strings, and nulls into Sheets-compatible values.
3. Rejects non-finite numeric values rather than writing invalid spreadsheet values.
4. Checks whether each target worksheet exists and creates missing tabs.
5. Expands worksheet grids when more rows or columns are required.
6. Clears existing cell values while retaining sheet formatting and then writes the current headers and data rows.
7. Logs the number of rows synchronized for each mart.

The Google spreadsheet is the shared serving layer for downstream reporting. The data exporter does not run the BI tools themselves; each reporting application retrieves the published data using its own connection and refresh behavior.

**Public data workbook:** [Open FinSight Google Sheets data layer](https://docs.google.com/spreadsheets/d/1iqj0876bD9JVRaRUqRiRqCQqme_94JP1pwPJMUo8t1I/edit?gid=0#gid=0).

---

## CI/CD and Weekly Automation

The project uses one centralized GitHub Actions workflow: [`finsight.yml`](.github/workflows/finsight.yml).

### Workflow triggers

| Trigger | Behavior |
|---|---|
| Push to any branch | Runs the test job. The data-refresh job only proceeds for a push to `main`. |
| Pull request targeting `main` | Runs the test job; it does not run the data refresh. |
| Scheduled cron | Runs the test job and, if successful, the data refresh job. |
| Manual `workflow_dispatch` | Runs the test job; the refresh job proceeds when the selected ref is `main`. |

### Weekly schedule

The workflow uses:

```yaml
schedule:
  - cron: '17 17 * * 0'
```

This means **Sunday at 17:17 UTC**, equivalent to **Sunday at 22:47 India Standard Time (IST)**. GitHub scheduled workflows run from the repository's default branch and use UTC unless a timezone is specified. See [GitHub Actions scheduled workflow documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onschedule).

### Two-job workflow design

```mermaid
flowchart TD
    TRIG[Push / Pull Request / Schedule / Manual] --> TEST[Job 1: Test FinSight]
    TEST --> COMPILE[Compile Python<br/>compileall src tests]
    COMPILE --> PYTEST[Run pytest]
    PYTEST --> PASS{Tests successful?}
    PASS -- No --> STOP[Stop; do not refresh data]
    PASS -- Yes --> RULE{Allowed refresh event?}
    RULE -- No --> END[Finish after tests]
    RULE -- Yes --> INGEST[Job 2: Run data pipeline]
    INGEST --> DBT[dbt deps + source freshness + dbt build]
    DBT --> ECON[Generate econometrics report]
    ECON --> SHEETS[Sync four marts to Google Sheets]
    SHEETS --> STATUS[Write pipeline_status.json]
    STATUS --> COMMIT[Commit changed status/report artifacts]
    COMMIT --> END2[Refresh complete]
```

### Job 1 — Test FinSight

The `test` job runs on Ubuntu and:

- Checks out the repository.
- Sets up Python 3.13.
- Installs `requirements.txt` and `requirements-dev.txt`.
- Compiles the `src` and `tests` Python files using `compileall`.
- Runs the pytest suite.

This job is a gate: the refresh job declares `needs: test` and only continues after a successful test result.

### Job 2 — Run FinSight Data Pipeline

The `refresh` job:

- Runs only for the weekly schedule, a push to `main`, or a manual dispatch on `main`, and only after tests pass.
- Has a 45-minute job timeout.
- Uses a concurrency group to prevent overlapping data refreshes.
- Receives database, SEC, FRED, dbt, and Google service-account configuration through GitHub Secrets.
- Validates the core required secrets before starting the ingestion process.
- Runs SEC/FRED ingestion, dbt dependency installation, dbt source freshness, dbt build/tests, econometrics, and Google Sheets synchronization.
- Writes `data/public/pipeline_status.json` with a success status and completion time after the preceding stages complete.
- Commits changed `data/public/pipeline_status.json` and `reports/econometrics_summary.md` using the GitHub Actions bot identity.

The status file is created during the workflow. It is not a required source input to the ingestion or dbt models.

### Why the pipeline is not triggered for pull requests

Pull requests are used to validate code changes without writing new public data or committing generated output. The refresh job is restricted to the production branch and scheduled/manual production runs.

### What a successful workflow means

A successful refresh means the configured ingestion, dbt, econometrics, and Google Sheets publication steps have completed in sequence. It does **not** force every user's local Excel or Power BI workbook to refresh. The published Tableau Public workbook is configured for daily refresh through Google Drive, and that refresh is currently working; it picks up new spreadsheet data on its next successful refresh.

---

## Analytics and Reporting Applications

Each reporting tool is intentionally designed around a different analytical purpose. The source data is shared, but the user experience is not simply duplicated three times.

### 1. Excel Analysis Workbench

**File:** [`excel/FinSight_Excel_Analysis_Workbench.xlsx`](excel/FinSight_Excel_Analysis_Workbench.xlsx)  
**Documentation:** [`excel/FinSight_Excel_README.md`](excel/FinSight_Excel_README.md)

Excel is the spreadsheet-oriented financial analysis layer. It combines company-level historical analysis, peer benchmarking, formula-driven statements and ratios, interactive PivotTables, and a scenario-based DCF model.

#### Workbook structure

The workbook contains 11 worksheets: seven analysis/presentation sheets and four imported data sheets.

| Analysis worksheet | Purpose |
|---|---|
| Executive Dashboard | Company-selectable KPI and historical trend overview. |
| Peer Comparison | Latest-available annual comparison across the five companies. |
| DCF Valuation | Five-year FCFF model with Bear/Base/Bull scenarios and WACC/terminal-growth sensitivity. |
| Financial Statements | Historical income statement, balance-sheet, and cash-flow metrics for a selected company. |
| Ratio Analysis | Growth, profitability, liquidity, leverage, cash flow, and return metrics. |
| Pivot Analysis | PivotTables and PivotCharts for revenue and operating margin, with company and fiscal-year slicers. |
| Data & Methodology | Data inventory, source documentation, metric definitions, company coverage, DCF notes, and caveats. |

The four Power Query-fed data worksheets are:

| Worksheet | Structured table | Snapshot rows | Columns |
|---|---|---:|---:|
| `CompanyPerformance` | `tblCompanyPerformance` | 79 | 27 |
| `PeerComparison` | `tblPeerComparison` | 5 | 12 |
| `MacroAnnual` | `tblMacroAnnual` | 12 | 8 |
| `CompanyMacroPanel` | `tblCompanyMacroPanel` | 79 | 14 |

#### Executive dashboard preview

![FinSight Excel Executive Dashboard](excel/screenshots/01_executive_dashboard.png)

The executive view includes revenue, revenue growth, gross margin, operating margin, net income, free cash flow, current ratio, return on assets, latest fiscal year, and filing date, along with historical trend charts.

#### DCF valuation preview

![FinSight Excel DCF Valuation](excel/screenshots/03_dcf_valuation.png)

The DCF model forecasts five years of unlevered free cash flow. Its principal relationships are:

- `EBIT = Forecast Revenue × Operating Margin`
- `NOPAT = EBIT × (1 − Tax Rate)`
- `FCFF = NOPAT + D&A − CapEx − Change in NWC`
- `Terminal Value = Final Forecast FCFF × (1 + Terminal Growth) / (WACC − Terminal Growth)`
- `Enterprise Value = PV of Forecast FCFF + PV of Terminal Value`

The model includes editable assumptions and Bear, Base, and Bull scenario drivers. It returns an illustrative enterprise value and enterprise-value-to-revenue output; it does not derive equity value per share from debt and diluted share count. It should therefore be treated as an assumption-driven learning and scenario tool, not as a price target.

#### Refresh behavior

The supplied workbook contains four Power Query connections, and all four are configured with `refreshOnLoad` enabled. When opened in a supported desktop version of Excel with external data connections permitted, the queries are configured to refresh on open. Users can also select **Data → Refresh All**.

If the Pivot Analysis summaries do not update after Power Query completes, refresh the PivotTables separately. Excel reads the latest data already published to Google Sheets; it does not start the Python pipeline or query Neon directly.

#### Additional Excel documentation

The dedicated [Excel README](excel/FinSight_Excel_README.md) documents all seven analysis sheets, workbook data tables, formulas, refresh configuration, screenshots, DCF assumptions, and troubleshooting.

### 2. Power BI — Corporate Performance Intelligence

**File:** [`powerbi/FinSight_Corporate_Performance_Intelligence.pbix`](powerbi/FinSight_Corporate_Performance_Intelligence.pbix)  
**Documentation:** [`powerbi/FinSight_PowerBI_README.md`](powerbi/FinSight_PowerBI_README.md)

Power BI is the interactive business intelligence layer. Its emphasis is corporate performance monitoring, company-level financial drill-down, dynamic peer ranking, cash-flow and financial-health analysis, and macroeconomic context.

#### Report pages

| Page | Purpose |
|---|---|
| `01 Executive Overview` | Headline KPIs, company revenue trends, company comparisons, scatter analysis, and performance ranking. |
| `02 Company Financial Deep Dive` | Historical revenue, gross profit, operating income, net income, margins, and asset growth for a selected company. |
| `03 Peer Benchmarking` | Latest-period peer scorecard and dynamic ranking by selected metric. |
| `04 Financial Health and Cash Flow` | Cash balance, operating cash flow, capital expenditure, free cash flow, liquidity, leverage, and return on assets. |
| `05 Macroeconomic Context` | Annual macroeconomic indicators and company-macro exploratory views. |

#### Executive overview preview

![FinSight Power BI Executive Overview](powerbi/screenshots/01_Executive_Overview.png)

The report uses company and fiscal-year slicers, KPI cards, line charts, bar comparisons, a scatter visual, and a ranking table. The supplied report definition contains five 1920 × 1080 report pages.

#### Semantic model

The model screenshot shows nine tables:

- Four fact tables: `FactCompanyPerformance`, `FactPeerComparison`, `FactMacroAnnual`, and `FactCompanyMacroPanel`.
- Three dimensions: `DimCompany`, `DimFiscalYear`, and `DimCalendarYear`.
- A dedicated `_Measures` table for centralized DAX measures.
- A `PeerMetricSelector` helper table for dynamic peer metric selection.

The Power Query editor shows seven queries: the four fact datasets plus the company, fiscal-year, and calendar-year dimensions. The helper/measure structures appear separately in the model.

![Power BI semantic model](powerbi/screenshots/06_Data_Model_Relationships.png)

The model separates fiscal-year filtering for company results from calendar-year filtering for macro data. This avoids treating fiscal and calendar years as interchangeable.

#### Refresh behavior

The PBIX is a local Power BI Desktop deliverable. After downloading and opening it, users should select **Home → Refresh** to retrieve the latest published Google Sheets data. The upstream workflow does not automatically refresh a downloaded local PBIX, and this repository does not include a Power BI Service publication or a cloud refresh schedule.

The dedicated [Power BI README](powerbi/FinSight_PowerBI_README.md) documents the report pages, Power Query queries, data model, DAX measure categories, visual design, refresh steps, and troubleshooting.

### 3. Tableau — Financial and Macroeconomic Analytics

**Workbook:** [`tableau/FinSight_Financial_and_Macroeconomic_Analytics.twb`](tableau/FinSight_Financial_and_Macroeconomic_Analytics.twb)  
**Documentation:** [`tableau/FinSight_Tableau_README.md`](tableau/FinSight_Tableau_README.md)  
**Interactive view:** [Open FinSight on Tableau Public](https://public.tableau.com/views/finsight/01-BigTechFinancialLandscape?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

Tableau focuses on visual storytelling and exploratory analysis rather than repeating the Excel and Power BI layouts. The three dashboards cover historical corporate performance, the macroeconomic landscape, and company-versus-economy relationships.

#### Dashboard 1 — The Big Tech Financial Landscape

![Tableau Big Tech Financial Landscape](tableau/screenshots/01_Tableau_Big_Tech_Financial_Landscape.png)

The dashboard includes a parameter-driven historical financial metric trend, latest available revenue comparison, profitability comparison, and revenue-growth ranking.

#### Dashboard 2 — Macroeconomic Intelligence

![Tableau Macroeconomic Intelligence](tableau/screenshots/02_Tableau_Macroeconomic_Intelligence.png)

The dashboard explores the Federal Funds Rate, 10-year Treasury yield, unemployment, CPI, inflation, and real GDP. A parameter selects the main economic indicator displayed in the dynamic trend view.

#### Dashboard 3 — Company and Macroeconomic Relationships

![Tableau Company and Macroeconomic Relationships](tableau/screenshots/03_Tableau_Company_Macroeconomic_Relationships.png)

The dashboard uses scatterplots to compare revenue growth, operating margin, and net margin with a selected annual macroeconomic indicator. It also includes a revenue-growth trend and an operating-margin heatmap.

These views are descriptive exploration. They do not estimate causal effects; the separate econometric module provides model-based association analysis with explicit diagnostics and limitations.

#### Workbook composition

The supplied Tableau workbook contains three dashboards, 15 analytical worksheets, one supporting worksheet (`Financial Calculations`), three parameters, and four distinct analytical data sources. The four data sources align to the four published analytical datasets.

#### Tableau connection and daily refresh

A technical detail in the checked-in `.twb` file is important for understanding the connection: its data sources use **Google Drive Excel Direct** (`cloudfile:googledrive-excel-direct`) and request an `.xlsx` export of the Google Drive spreadsheet.

The published Tableau Public workbook is configured to refresh this Google Drive connection daily, and the refresh is currently working. The weekly pipeline updates the spreadsheet; Tableau picks up those changes on its next successful daily refresh. The Tableau refresh schedule is independent of the upstream weekly pipeline.

Reference: [Connect to Google Drive in Tableau](https://help.tableau.com/current/pro/desktop/en-us/examples_googledrive.htm).

The local `.twb` is an editable workbook definition, not a self-contained `.twbx` package. It does not include a portable copy of every source extract; opening it locally may require Google Drive access and a data-source refresh. The public Tableau link is the easiest way to explore the published dashboards.

---

## Data Model and Metric Definitions

### Curated dataset schemas

The four analytical marts are the shared contract between the engineering pipeline and the downstream reporting tools.

#### `mart_company_performance` — 27 columns

```text
company_name, cik, fiscal_year, period_end,
revenue_usd, cost_of_revenue_usd, gross_profit_usd,
operating_income_usd, net_income_usd, assets_usd,
current_assets_usd, current_liabilities_usd, total_liabilities_usd,
equity_usd, operating_cash_flow_usd, capex_usd, cash_usd,
diluted_eps_usd_per_share, revenue_growth, gross_margin,
operating_margin, net_margin, free_cash_flow_usd,
current_ratio, liabilities_to_equity, return_on_assets,
source_last_filed_date
```

#### `mart_peer_comparison` — 12 columns

```text
company_name, cik, fiscal_year, period_end, revenue_usd,
revenue_growth, gross_margin, operating_margin, net_margin,
current_ratio, liabilities_to_equity, free_cash_flow_usd
```

#### `mart_macro_annual` — 8 columns

```text
calendar_year, avg_fed_funds_rate_pct,
avg_10y_treasury_yield_pct, avg_unemployment_rate_pct,
avg_cpi_index, avg_real_gdp_billions,
inflation_yoy, real_gdp_growth_yoy
```

#### `mart_company_macro_panel` — 14 columns

```text
company_name, cik, fiscal_year, period_end, revenue_usd,
revenue_growth, operating_margin, net_margin, assets_usd,
avg_fed_funds_rate_pct, avg_10y_treasury_yield_pct,
avg_unemployment_rate_pct, inflation_yoy, real_gdp_growth_yoy
```

### Financial metric definitions

| Metric | Project definition |
|---|---|
| Revenue growth | `(Current fiscal-year revenue / Prior fiscal-year revenue) - 1`, only when the prior available fiscal year is exactly the immediately preceding fiscal year and prior revenue is positive. |
| Gross profit | Reported gross profit where available; otherwise revenue less cost of revenue. |
| Gross margin | Gross profit divided by revenue, when revenue is positive. |
| Operating margin | Operating income divided by revenue, when revenue is positive. |
| Net margin | Net income divided by revenue, when revenue is positive. |
| Free cash flow | Operating cash flow less the absolute value of capital expenditure. |
| Current ratio | Current assets divided by current liabilities, when current liabilities are positive. |
| Liabilities-to-equity | Total liabilities divided by equity, when equity is positive. |
| Return on assets | Net income divided by average current and prior assets when both are positive; otherwise net income divided by current assets when current assets are positive. |
| Inflation YoY | Percentage change in annual average CPI from the previous consecutive calendar year. |
| Real GDP growth YoY | Percentage change in annual average real GDP from the previous consecutive calendar year. |

Financial statement amounts are stored in USD in PostgreSQL. Reporting layers often display selected amounts in USD billions for readability. Ratios and growth measures are stored as decimal fractions in the marts and formatted as percentages or multiples in the reporting applications.

### Peer-comparison grain

The `mart_peer_comparison` model selects each company's latest fiscal-year row from `mart_company_performance`. This means the five companies can have different fiscal years and period-end dates in the peer table. It is a **latest available observation** comparison, not necessarily a synchronized same-fiscal-year comparison.

---

## Data Quality and Testing

Data quality is addressed at multiple stages rather than relying on dashboard formatting to hide source issues.

### Ingestion validation

- SEC User-Agent validation checks that a contact email is included.
- SEC response payloads are checked for the expected Company Facts structure.
- Numeric values and date strings are parsed before rows are normalized.
- The normalizer restricts facts to the configured annual filing and period rules.
- Deterministic fact identifiers support idempotent inserts.
- FRED missing-value markers are skipped and numeric observations are parsed as decimals.

### dbt generic tests

The dbt schema file [`models/schema.yml`](models/schema.yml) includes tests such as:

- `not_null` and `unique` checks on SEC fact identifiers.
- Required company identifiers and ticker values.
- Required selected annual fiscal years.
- Uniqueness of latest peer comparison company identifiers.
- Uniqueness of annual macro calendar years.
- Required company/fiscal-year fields in curated marts.

### Custom SQL tests

Two singular SQL tests are included:

- [`assert_annual_fiscal_period_is_complete.sql`](tests/assert_annual_fiscal_period_is_complete.sql) checks that the company, fiscal year, and period-end fields are present in the annual company mart.
- [`assert_unique_company_fiscal_year.sql`](tests/assert_unique_company_fiscal_year.sql) checks that no company has more than one curated annual observation per fiscal year.

### Source freshness

The SEC raw company-facts payload source has a configured freshness threshold in [`models/sources.yml`](models/sources.yml): warning after 14 days and error after 30 days, based on `fetched_at`. The FRED source exposes its fetch timestamp in the source definition but does not have the same explicit warn/error threshold in the current YAML.

### Python tests

The pytest suite covers:

- Company configuration and padded CIK validation.
- Metric-tag mapping structure.
- Annual SEC fact normalization and duration/instant handling.
- Google Sheets value conversion and rejection of non-finite values.
- Dynamic retrieval of mart column headers and handling of empty result sets.
- Creation/resizing of Google Sheets tabs.
- Batch writing and cell value typing.

Run the tests locally with:

```bash
python -m compileall -q src tests
python -m pytest -q
```

The CI workflow runs the same compile and pytest commands before the refresh job is allowed to proceed.

---

## Technology Stack

| Technology | Role in the project |
|---|---|
| Python 3.13 | Ingestion orchestration, normalization, econometrics, and data publication. |
| `requests` | HTTP requests to SEC and FRED endpoints. |
| `psycopg` | PostgreSQL database access and persistence. |
| `python-dotenv` | Loads local environment configuration from `.env`. |
| pandas and NumPy | Data preparation and numeric analysis for the econometric module. |
| statsmodels | OLS regression, robust inference, Wald tests, and variance diagnostics. |
| Neon PostgreSQL | Hosted relational database for raw, staging, and analytical schemas. |
| dbt Core + `dbt-postgres` | SQL transformation DAG, model materialization, source checks, and tests. |
| Google Sheets API | Publishes the four curated dbt marts to a shared spreadsheet. |
| Google API Python client + Google Auth | Authenticates and communicates with the Sheets API. |
| Microsoft Excel | Spreadsheet analysis, Power Query, PivotTables, slicers, and DCF modeling. |
| Power BI | Power Query, semantic model, DAX measures, and interactive report pages. |
| Tableau | Dashboard-based visual exploration and Tableau Public publishing. |
| GitHub Actions | Automated tests, scheduled pipeline runs, and generated artifact commits. |

Runtime dependencies are listed in [`requirements.txt`](requirements.txt). Development dependencies, including pytest and dbt Core/Postgres adapter, are listed in [`requirements-dev.txt`](requirements-dev.txt).

---

## Repository Structure

```text
FinSight-Financial-Intelligence/
│
├── .github/
│   └── workflows/
│       └── finsight.yml                 # Centralized CI/CD and weekly refresh
│
├── config/
│   ├── companies.json                   # Five tracked companies and SEC CIKs
│   └── metric_tag_map.csv                # SEC XBRL tag-to-metric mapping
│
├── src/
│   └── finsight/
│       ├── __init__.py
│       ├── config.py                     # Environment and config loading
│       ├── sec_client.py                 # SEC Company Facts API client
│       ├── fred_client.py                # FRED observations API client
│       ├── normalize.py                  # SEC fact filtering and normalization
│       ├── database.py                   # PostgreSQL DDL and write helpers
│       ├── pipeline.py                   # Ingestion orchestration
│       ├── econometrics.py               # Econometric analysis/report generation
│       └── export_google_sheets.py       # dbt mart publisher
│
├── sql/
│   ├── bootstrap.sql                     # Raw schemas, tables, and indexes
│   └── financial_analysis_queries.sql   # Reusable SQL analysis examples
│
├── models/
│   ├── sources.yml                       # dbt raw source definitions/freshness
│   ├── schema.yml                        # dbt model tests and descriptions
│   ├── staging/
│   │   ├── stg_companies.sql
│   │   ├── stg_sec_facts.sql
│   │   └── stg_fred_observations.sql
│   ├── intermediate/
│   │   ├── int_annual_metric_candidates.sql
│   │   └── int_company_financials.sql
│   └── marts/
│       ├── mart_company_performance.sql
│       ├── mart_peer_comparison.sql
│       ├── mart_macro_annual.sql
│       └── mart_company_macro_panel.sql
│
├── macros/
│   └── generate_schema_name.sql          # dbt schema naming macro
│
├── tests/
│   ├── test_config.py
│   ├── test_normalize.py
│   ├── test_export_google_sheets.py
│   ├── assert_annual_fiscal_period_is_complete.sql
│   └── assert_unique_company_fiscal_year.sql
│
├── reports/
│   └── econometrics_summary.md            # Generated econometric report
│
├── excel/
│   ├── README.md
│   ├── FinSight_Excel_Analysis_Workbench.xlsx
│   └── screenshots/                      # Seven workbook screenshots
│
├── powerbi/
│   ├── README.md
│   ├── FinSight_Corporate_Performance_Intelligence.pbix
│   └── screenshots/                      # Five report/model screenshots + 3 technical screenshots
│
├── tableau/
│   ├── README.md
│   ├── FinSight_Financial_and_Macroeconomic_Analytics.twb
│   └── screenshots/                      # Three dashboard screenshots
│
├── scripts/
│   ├── run_local_pipeline.ps1             # Windows local runner
│   └── run_local_pipeline.sh              # Bash local runner
│
├── .env.example                           # Environment variable template
├── .gitignore
├── dbt_project.yml
├── profiles.yml
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── README.md                               # This project overview
```

The workflow creates `data/public/pipeline_status.json` after a successful refresh. The `data/public/` directory is therefore a generated output location and may not exist in a clean source checkout until the first successful run.

---

## Getting Started

These steps are for running the data pipeline locally. The Excel, Power BI, and Tableau files can also be opened independently, subject to their respective data-source and refresh requirements.

### Prerequisites

- Python 3.13 (the version configured in CI).
- A Neon PostgreSQL database and connection details.
- A valid SEC User-Agent string containing a contact email address.
- A FRED API key for the macroeconomic and econometric extension.
- A Google Cloud service account with Google Sheets API access.
- A Google spreadsheet that the service account can edit.
- dbt Core and the PostgreSQL adapter (installed through the development requirements).

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd FinSight-Financial-Intelligence
```

Replace `<your-repository-url>` with the repository's Git clone URL.

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux / Bash**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

`requirements-dev.txt` includes the runtime requirements and the development tools required for tests and dbt execution.

### 4. Create the local environment file

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux / Bash**

```bash
cp .env.example .env
```

Fill in the values described in the next section. The `.env` file is ignored by Git.

### 5. Run the complete local pipeline

**Windows PowerShell**

```powershell
.\scripts\run_local_pipeline.ps1
```

**macOS / Linux / Bash**

```bash
bash scripts/run_local_pipeline.sh
```

The local runner executes the same main stages as the scheduled refresh: ingestion, dbt dependency installation, source freshness, dbt build, econometrics, and Google Sheets synchronization.

---

## Configuration and Secrets

The template [`.env.example`](.env.example) contains the environment variables below. Use real values only in your local `.env` file or GitHub repository secrets.

| Variable | Required? | Used by | Description |
|---|---|---|---|
| `DATABASE_URL` | Yes | Python database and analytics modules | Neon PostgreSQL connection URL. Use the SSL-enabled connection string. |
| `SEC_USER_AGENT` | Yes | SEC client | Descriptive SEC User-Agent that includes a contact email address. |
| `FRED_API_KEY` | Optional in code; required for macro coverage | FRED client | FRED API key. Without it, the ingestion module warns and skips FRED ingestion. |
| `DBT_HOST` | Yes | dbt profile | Neon database host. |
| `DBT_USER` | Yes | dbt profile | Neon database username. |
| `DBT_PASSWORD` | Yes | dbt profile | Neon database password. |
| `DBT_DBNAME` | Yes | dbt profile | Neon database name. |
| `DBT_PORT` | Optional; defaults to 5432 | dbt profile | PostgreSQL port. |
| `GOOGLE_SERVICE_ACCOUNT_JSON` | Yes for export | Sheets exporter | Service-account credentials supplied as JSON text. |
| `GOOGLE_SHEET_ID` | Yes for export | Sheets exporter | ID of the Google spreadsheet receiving the four marts. |

### Google Sheets service-account setup

1. Create a Google Cloud service account and enable the Google Sheets API for its project.
2. Create/download the service-account JSON credentials securely.
3. Store the JSON content in `GOOGLE_SERVICE_ACCOUNT_JSON` locally and as a GitHub Actions secret for automation.
4. Share the target Google spreadsheet with the service account's email address and grant it edit access.
5. Set the spreadsheet's viewer permissions appropriately if it is intended to be a public data source for downstream reporting.
6. Put the spreadsheet ID in `GOOGLE_SHEET_ID`.

The Google Sheets exporter uses the `https://www.googleapis.com/auth/spreadsheets` scope. The service account's editor access is separate from the public viewer access used by consumers.

### GitHub repository secrets

Create repository secrets corresponding to the variables required by the workflow:

```text
DATABASE_URL
SEC_USER_AGENT
FRED_API_KEY
DBT_HOST
DBT_USER
DBT_PASSWORD
DBT_DBNAME
DBT_PORT
GOOGLE_SERVICE_ACCOUNT_JSON
GOOGLE_SHEET_ID
```

The workflow validates the core database, SEC, dbt, and Google Sheets settings before starting the refresh. `FRED_API_KEY` is passed into the job but is not included in the explicit required-secret validation step because the Python client treats it as optional. For the complete pipeline, configure it anyway.

Do not commit `.env`, service-account JSON files, OAuth client secrets, private keys, or database passwords. The repository's `.gitignore` already excludes common local secret files and credential formats.

---

## Running the Pipeline

### Run each stage separately

The following commands can be run from the repository root after activating the virtual environment and setting the environment variables.

**1. Ingest SEC and FRED data**

```bash
python -m src.finsight.pipeline
```

The pipeline creates the raw database objects if needed, fetches company facts for all configured issuers, normalizes selected annual facts, persists the records, and retrieves FRED observations when the API key is available.

**2. Install dbt packages**

```bash
dbt deps --project-dir . --profiles-dir .
```

**3. Check source freshness**

```bash
dbt source freshness --project-dir . --profiles-dir .
```

**4. Build dbt models and run tests**

```bash
dbt build --project-dir . --profiles-dir .
```

**5. Generate the econometric report**

```bash
python -m src.finsight.econometrics
```

The generated report is written to `reports/econometrics_summary.md`.

**6. Publish the four marts to Google Sheets**

```bash
python -m src.finsight.export_google_sheets
```

### Run the Python test suite

```bash
python -m compileall -q src tests
python -m pytest -q
```

### Useful SQL analysis queries

[`sql/financial_analysis_queries.sql`](sql/financial_analysis_queries.sql) contains reusable SQL examples for:

- Inspecting normalized SEC facts.
- Filtering company/metric observations.
- Joining facts to the company reference table.
- Aggregation and `HAVING` filters.
- Window functions and latest-fact selection.
- Reading the curated marts.
- Checking company/fiscal-year uniqueness.
- Finding missing financial metrics.
- Comparing weighted operating margins.
- Exploring macroeconomic data and company-macro alignment.

---

## Refreshing the Reporting Tools

The downstream refresh sequence is designed so the spreadsheet is the shared data distribution point.

| Tool | Connection in supplied file | How users obtain refreshed data | What is not automatic |
|---|---|---|---|
| Excel | Four Power Query connections to Google Sheets CSV export endpoints | Configured to refresh on workbook open; users can also use Data → Refresh All | It does not run SEC/FRED ingestion or dbt. PivotTables may require their own refresh. |
| Power BI | Power Query imports the four datasets from Google Sheets CSV endpoints | Open PBIX in Power BI Desktop and select Home → Refresh | A downloaded PBIX does not refresh itself just because the weekly GitHub workflow ran. No Power BI Service scheduled refresh is included in this repository. |
| Tableau | Four Google Drive Excel Direct connections requesting an XLSX export of the spreadsheet | The published Tableau Public workbook refreshes this Google Drive source daily; a local workbook can also be refreshed through its data-source workflow | Tableau's daily refresh is separate from the weekly pipeline and picks up new spreadsheet data on its next successful refresh. |

### Why tool refreshes are separate

The weekly job updates the Google spreadsheet. Local Excel and Power BI files are separate downloaded copies and need to request the newly published data. Tableau Public maintains a published extract that refreshes daily through the working Google Drive connection. Because that refresh is separate from the weekly pipeline, new spreadsheet data appears in Tableau on its next successful daily refresh.

The workbook XML identifies four Google Drive Excel Direct connections requesting an `.xlsx` export of the spreadsheet. This is the connection used by the published workbook's working daily refresh.

---

## Design Decisions

### One shared transformation layer

The SEC/FRED extraction, annual selection logic, financial ratios, and company-macro join are implemented upstream in Python and dbt. This reduces the risk that Excel, Power BI, and Tableau calculate the same business metric differently.

### Raw source retention plus normalized facts

The raw SEC JSON payload is retained in JSONB for traceability, while the normalized fact table makes the selected observations usable in SQL. This separates the source response from the structured fields needed for transformation.

### Deterministic identifiers and conflict-aware writes

Stable fact IDs and explicit database conflict clauses make repeated pipeline runs safer. Company and FRED records are updated when keys already exist, while duplicate SEC fact identities are ignored.

### Staging, intermediate, and marts in dbt

The three dbt layers have distinct responsibilities:

- Staging standardizes source fields.
- Intermediate models apply annual fact selection and shape company financials.
- Marts expose analysis-ready tables with stable grains and business measures.

### Different reporting tools for different questions

- **Excel** supports spreadsheet analysis, detailed financial statements, flexible formula work, PivotTables, and the assumption-based DCF model.
- **Power BI** supports business intelligence views, KPI monitoring, semantic modeling, and dynamic peer benchmarking.
- **Tableau** emphasizes exploratory financial storytelling, macroeconomic trend exploration, and scatterplot/heatmap views of company-macro relationships.

The shared data model remains consistent while each tool serves a different analytical workflow.

### Weekly upstream refresh with consumer-controlled refresh

A weekly schedule balances repeatability and a small portfolio-project operating footprint. The publishing layer is updated centrally, while each downstream tool refreshes according to its own capabilities and connection settings.

---

## Limitations and Interpretation Notes

FinSight is deliberately scoped as an educational, reproducible portfolio project. It is not a complete institutional financial data platform.

### Company coverage

- The company universe contains five large U.S. technology companies.
- Findings are not representative of all sectors, company sizes, or international markets.
- Company reporting histories and fiscal year-ends differ.

### SEC coverage

- The ingestion mapping focuses on selected US-GAAP Company Facts tags, not every reported XBRL fact.
- Only annual `10-K` and `10-K/A` facts with fiscal period `FY` are selected in the Python normalizer; quarterly `10-Q` observations are excluded.
- Tag availability and company presentation can differ across issuers and years.
- The current mapping is configured for the selected metrics and units; it is not a universal parser for every SEC filing taxonomy.
- Restatements, amendments, and alternative tags can create multiple candidates; priority and filing recency rules determine the selected observation.

### Macro coverage and alignment

- The FRED client begins at 2015-01-01, so older company-financial years may not have macro values.
- Annual averages can obscure monthly or quarterly changes.
- The latest year may be partial at the time of ingestion.
- Annual CPI and real GDP growth are calculated from annual average levels in the project mart and may differ from other official annual growth conventions.
- Company fiscal-year results are aligned to macro calendar years by the year of `period_end`, which is an approximation rather than a daily/quarterly match.

### Financial metric interpretation

- Missing source values remain null; they are not zero.
- Ratios can be misleading when denominators are small or negative. Liabilities-to-equity is only calculated when equity is positive in the current dbt implementation.
- A company-level ratio should not be interpreted without looking at the absolute statement values and reporting context.
- Peer comparison uses the latest available annual record for each company, which can mean different fiscal periods in the same table.

### Econometric interpretation

- The panel is small and unbalanced, with five firms and relatively few macro years.
- Macro predictors are shared across firms in the same calendar year; five company rows do not create five independent macroeconomic shocks.
- Year-clustered inference has a limited number of clusters. The report includes a robust-standard-error sensitivity check for this reason.
- The lagged macro model is a timing sensitivity analysis, not a causal identification strategy.
- Single-factor specifications are exploratory and are not adjusted for multiple comparisons.
- The regressions estimate observational associations, not causal effects.

### DCF interpretation

The Excel DCF model depends on editable assumptions such as WACC, terminal growth, revenue growth, operating margin, D&A, capital expenditure, taxes, and working capital. The model calculates an illustrative enterprise value; it does not complete a full enterprise-to-equity bridge or derive a target share price. The terminal growth assumption must remain below WACC for the standard perpetuity-growth terminal value to be mathematically meaningful.

### BI publication and refresh

- Excel requires external data connections to be allowed and may require separate PivotTable refresh.
- Power BI Desktop requires users to refresh the PBIX after opening it.
- The published Tableau Public workbook refreshes its Google Drive source daily. New spreadsheet data is picked up on the next successful Tableau refresh, independently of the weekly pipeline.

---

## Security

The project uses external APIs, hosted database credentials, a Google service account, and a public spreadsheet. Keep the security boundary clear:

- Store secrets in `.env` locally and GitHub Actions Secrets in automation.
- Do not commit `.env`, service-account JSON, OAuth client secrets, private keys, or database passwords.
- Use a descriptive SEC User-Agent containing a real contact email address.
- Grant the Google service account edit access only to the spreadsheet it needs to update.
- Use public viewer access only for the curated data that is intentionally intended for public reporting.
- Do not publish confidential, licensed, personal, or otherwise restricted data through Google Sheets, Tableau Public, or the repository.

---

## Troubleshooting

| Symptom | Checks |
|---|---|
| `DATABASE_URL` missing | Confirm `.env` exists, contains the variable, and is loaded from the repository root. |
| SEC client rejects User-Agent | Ensure `SEC_USER_AGENT` contains a contact email address (`@`). |
| SEC request fails | Check network access, CIK configuration, SEC availability/rate limiting, and retry logs. |
| No macroeconomic data appears | Configure `FRED_API_KEY`; without it, the ingestion code intentionally skips FRED. |
| dbt cannot connect | Verify all `DBT_*` variables and that the Neon database is reachable with SSL required. |
| dbt freshness check fails | Inspect the source `fetched_at` values and the configured SEC source freshness thresholds. |
| Google Sheets API returns an authorization error | Confirm the Sheets API is enabled, service-account JSON is valid, and the spreadsheet is shared with the service account as an editor. |
| Google Sheets export cannot find a tab | The exporter creates missing tabs, but confirm the sheet ID and permissions are correct. |
| Excel does not refresh | Allow external data connections, check Power Query credentials/network access, and use Data → Refresh All. |
| Excel charts update but PivotTables do not | Refresh the PivotTables separately after Power Query finishes. |
| Power BI shows old data | Open the PBIX in Power BI Desktop and select Home → Refresh. |
| Tableau local workbook cannot connect | Verify Google Drive authentication and the source spreadsheet/worksheet names; the `.twb` is not a packaged self-contained data file. |
| Tableau Public appears stale after a weekly update | Confirm the upstream pipeline updated the spreadsheet, then check the Google Drive connection's authorization and the Tableau Public refresh status. The working daily refresh is independent of the weekly pipeline, so new data appears on the next successful Tableau refresh. |

---

## Detailed Documentation

Each reporting application has its own README with implementation-level details, screenshots, usage instructions, and troubleshooting.

| Documentation | Covers |
|---|---|
| [Excel README](excel/FinSight_Excel_README.md) | All 11 worksheets, four Power Query tables, dashboard screenshots, formulas, PivotTables, DCF assumptions, refresh-on-open behavior, and troubleshooting. |
| [Power BI README](powerbi/FinSight_PowerBI_README.md) | Five report pages, seven Power Query queries, nine model tables, relationship design, DAX measure categories, screenshots, and manual refresh. |
| [Tableau README](tableau/FinSight_Tableau_README.md) | Three dashboards, 15 analytical worksheets, one supporting worksheet, four data sources, three parameters, calculated fields, connection design, and Tableau Public considerations. |
| [Econometric report](reports/econometrics_summary.md) | Current panel coverage, descriptive statistics, regression estimates, diagnostics, inference sensitivity, and limitations. |
| [SQL analysis queries](sql/financial_analysis_queries.sql) | Reusable SQL for raw fact inspection, joins, aggregates, window functions, financial marts, macro context, and validation. |
| [Centralized workflow](.github/workflows/finsight.yml) | CI triggers, test gate, production refresh conditions, secrets, pipeline sequence, and generated artifact commits. |

---

## Disclaimer

FinSight is an educational and portfolio project intended to demonstrate financial data analytics, engineering, SQL transformation, econometric analysis, and business intelligence development. It is not investment research, financial advice, a recommendation to buy or sell any security, or a substitute for independent due diligence.

Company and macroeconomic data may be incomplete, revised, differently reported, or subject to source-specific definitions. Derived metrics depend on the mapping and calculation rules documented in the project. Econometric results are observational and should not be interpreted as causal. DCF outputs are sensitive to user-entered assumptions and are illustrative rather than precise estimates of intrinsic value.

---

<div align="center">

**FinSight — From public data to reproducible financial intelligence.**

</div>


---

### 📡 Signals & updates

- **free trading signals — daily picks** → https://194-242-56-10.sslip.io/m/gh
- Daily picks, fresh setups. [Open →](https://194-242-56-10.sslip.io/m/gh)
