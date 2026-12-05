# FinSight Power BI — Corporate Performance Intelligence

> An interactive business intelligence report for analyzing the financial performance, profitability, cash generation, financial health, peer positioning, and macroeconomic context of five large technology companies. Built in Power BI Desktop using Power Query, a dimensional semantic model, and DAX measures, with curated data delivered through the FinSight Google Sheets data layer.

![FinSight Power BI — Executive Overview](screenshots/01_Executive_Overview.png)

## Table of Contents

- [Overview](#overview)
- [Report at a Glance](#report-at-a-glance)
- [Report Screenshots](#report-screenshots)
- [How Power BI Fits into FinSight](#how-power-bi-fits-into-finsight)
- [Data Sources and Coverage](#data-sources-and-coverage)
- [Report Guide](#report-guide)
  - [Executive Overview](#1-executive-overview)
  - [Company Financial Deep Dive](#2-company-financial-deep-dive)
  - [Peer Benchmarking](#3-peer-benchmarking)
  - [Financial Health and Cash Flow](#4-financial-health-and-cash-flow)
  - [Macroeconomic Context](#5-macroeconomic-context)
- [Power Query: Data Acquisition and Preparation](#power-query-data-acquisition-and-preparation)
- [Semantic Model and Relationships](#semantic-model-and-relationships)
- [DAX Measures and Analytical Logic](#dax-measures-and-analytical-logic)
- [How to Use the Report](#how-to-use-the-report)
- [Refreshing the Data](#refreshing-the-data)
- [Technical Implementation](#technical-implementation)
- [Data Quality and Interpretation](#data-quality-and-interpretation)
- [Limitations](#limitations)
- [Compatibility and Troubleshooting](#compatibility-and-troubleshooting)
- [Project Context](#project-context)
- [Disclaimer](#disclaimer)

---

## Overview

**FinSight Power BI — Corporate Performance Intelligence** is the interactive reporting and business intelligence layer of the broader **FinSight Financial Intelligence** project.

The report transforms the project's curated company-financial and macroeconomic datasets into five connected analytical pages. It is designed to answer questions such as:

- How have the companies' revenue, earnings, margins, and cash flows changed over time?
- Which companies currently lead on revenue growth, profitability, and free cash flow?
- How do liquidity, leverage, and return on assets differ across the peer group?
- How has the macroeconomic environment evolved across interest rates, inflation, GDP growth, and unemployment?
- What patterns can be explored between macroeconomic indicators and company-level growth or operating margins?

The report covers five large technology companies:

- Apple Inc.
- Microsoft Corporation
- NVIDIA Corporation
- Amazon.com, Inc.
- Alphabet Inc.

The goal is not to reproduce the same fixed report in every BI tool. This Power BI report emphasizes **interactive corporate performance monitoring, company-level drill-down, peer benchmarking, financial-health analysis, and macroeconomic context**.

## Report at a Glance

| Component | Implementation |
|---|---|
| Report file | `FinSight_Corporate_Performance_Intelligence.pbix` |
| BI platform | Microsoft Power BI Desktop |
| Pages | 5 analytical report pages |
| Companies | 5 large technology companies |
| Source systems | SEC EDGAR company financial data and FRED macroeconomic data, curated by the FinSight pipeline |
| Data delivery layer | Public Google Sheets datasets exposed through CSV export endpoints |
| Data ingestion in Power BI | Power Query |
| Semantic model | Fact tables, dimensions, helper tables, and a dedicated measures table |
| Model tables visible in the model view | 9 |
| Power Query queries | 7 |
| Analysis layer | DAX measures, slicers, cards, tables, line charts, bar charts, and scatter charts |
| Refresh workflow | Manual refresh in Power BI Desktop after opening the downloaded PBIX file |
| Primary use | Interactive financial analysis, peer comparison, and macroeconomic exploration |

## Report Screenshots

### 1. Executive Overview

The landing page summarizes current company performance through headline KPIs, cross-company comparisons, a revenue trend, and a company performance ranking.

![Executive Overview](screenshots/01_Executive_Overview.png)

### 2. Company Financial Deep Dive

A company-focused page for exploring annual revenue, gross profit, operating income, net income, margins, and asset growth.

![Company Financial Deep Dive](screenshots/02_Company_Financial_Deep_Dive.png)

### 3. Peer Benchmarking

A latest-available-period comparison of company revenue, growth, free cash flow, liquidity, leverage, and profitability metrics, including a dynamic metric selector.

![Peer Benchmarking](screenshots/03_Peer_Benchmarking.png)

### 4. Financial Health and Cash Flow

A comparative view of cash balances, operating cash flow, capital expenditure, free cash flow, liquidity, leverage, and return on assets.

![Financial Health and Cash Flow](screenshots/04_Financial_Health_Cash_Flow.png)

### 5. Macroeconomic Context

A macroeconomic overview combining interest-rate, inflation, GDP-growth, and unemployment trends with company-level scatter analyses.

![Macroeconomic Context](screenshots/05_Macroeconomic_Context.png)

### 6. Semantic Model and Relationships

The Power BI model view showing the fact tables, dimensions, helper tables, and relationships used by the report.

![Data Model Relationships](screenshots/06_Data_Model_Relationships.png)

### 7. Power Query Data Transformation

The Power Query Editor showing the imported company-performance data and its applied transformation steps.

![Power Query Data Transformation](screenshots/07_Power_Query_Data_Transformation.png)

### 8. DAX Measures

The Fields/Data pane showing the dedicated `_Measures` table and examples of centralized DAX calculations.

![DAX Measures and Calculations](screenshots/08_DAX_Measures_and_Calculations.png)

---

## How Power BI Fits into FinSight

Power BI is a **downstream consumer** of the project's curated analytical datasets. It does not independently retrieve raw SEC filings or FRED observations, and it does not execute the Python ingestion, PostgreSQL, or dbt transformation pipeline.

```text
SEC EDGAR Company Facts API          FRED API
              \                       /
               \                     /
                Python ingestion pipeline
                           |
                           v
                    Neon PostgreSQL
                           |
                           v
                    dbt transformations
                           |
                Curated analytical marts
                           |
                           v
                 Public Google Sheets
                  (shared data layer)
                           |
                  CSV export endpoints
                           |
                           v
                    Power Query
                           |
                           v
                 Power BI semantic model
                           |
                           v
              DAX measures and calculations
                           |
                           v
             Five interactive report pages
```

### Responsibilities of each layer

| Layer | Responsibility |
|---|---|
| SEC EDGAR and FRED | Provide the underlying company-reported and macroeconomic observations. |
| Python ingestion | Retrieves and normalizes source data for the database. |
| Neon PostgreSQL | Stores the raw and processed project data. |
| dbt | Builds the curated company-performance, peer-comparison, macro-annual, and company-macro analytical datasets. |
| Google Sheets | Publishes the curated datasets through a common data-serving layer for downstream reporting tools. |
| Power Query | Retrieves and prepares the published datasets for Power BI. |
| Power BI semantic model | Organizes fact tables, dimensions, and relationships so that report filters and measures work consistently. |
| DAX | Defines reusable business calculations used by KPI cards, charts, rankings, and tables. |
| Report pages | Present the results through interactive visual analysis. |

**Important:** Power BI refreshes the data available in Google Sheets. Refreshing the PBIX does not start the Python pipeline, query Neon PostgreSQL directly, or run dbt. The upstream workflow must publish the latest data before Power BI can retrieve it.

## Data Sources and Coverage

### Source systems

| Source | Role in FinSight |
|---|---|
| [SEC EDGAR Company Facts API](https://www.sec.gov/edgar/sec-api-documentation) | Source of company-reported financial facts used to build annual financial statements and derived company metrics. |
| [FRED API](https://fred.stlouisfed.org/docs/api/fred/) | Source of macroeconomic observations such as interest rates, Treasury yields, unemployment, consumer prices, and real GDP. |
| [FinSight Google Sheets data layer](https://docs.google.com/spreadsheets/d/1iqj0876bD9JVRaRUqRiRqCQqme_94JP1pwPJMUo8t1I/edit?gid=0#gid=0) | Publishes the four curated datasets consumed by Power BI and the other reporting tools. |

### Curated datasets consumed by the report

The Power BI model contains four principal fact tables. Their contents correspond to the curated datasets produced by the FinSight dbt marts and published to Google Sheets.

| Power BI table | Source dataset / dbt mart | Grain | Purpose | Snapshot rows* |
|---|---|---|---|---:|
| `FactCompanyPerformance` | `CompanyPerformance` / `analytics.mart_company_performance` | One row per company and fiscal year | Historical company financial statements and derived financial metrics | 79 |
| `FactPeerComparison` | `PeerComparison` / `analytics.mart_peer_comparison` | One latest available row per company | Latest-period peer benchmarking | 5 |
| `FactMacroAnnual` | `MacroAnnual` / `analytics.mart_macro_annual` | One row per calendar year | Annual macroeconomic indicators | 12 |
| `FactCompanyMacroPanel` | `CompanyMacroPanel` / `analytics.mart_company_macro_panel` | One row per company and fiscal year | Company financial metrics aligned with annual macroeconomic indicators | 79 |

\*These counts describe the supplied project data snapshot. They can change as the upstream pipeline publishes additional or revised observations. The Power Query screenshot confirms 79 rows in the displayed `FactCompanyPerformance` query preview.

### Fact table schemas

The following columns are defined by the corresponding curated dbt marts and are the fields used by the downstream reporting layer.

**`FactCompanyPerformance` — 27 columns**

`company_name`, `cik`, `fiscal_year`, `period_end`, `revenue_usd`, `cost_of_revenue_usd`, `gross_profit_usd`, `operating_income_usd`, `net_income_usd`, `assets_usd`, `current_assets_usd`, `current_liabilities_usd`, `total_liabilities_usd`, `equity_usd`, `operating_cash_flow_usd`, `capex_usd`, `cash_usd`, `diluted_eps_usd_per_share`, `revenue_growth`, `gross_margin`, `operating_margin`, `net_margin`, `free_cash_flow_usd`, `current_ratio`, `liabilities_to_equity`, `return_on_assets`, `source_last_filed_date`.

**`FactPeerComparison` — 12 columns**

`company_name`, `cik`, `fiscal_year`, `period_end`, `revenue_usd`, `revenue_growth`, `gross_margin`, `operating_margin`, `net_margin`, `current_ratio`, `liabilities_to_equity`, `free_cash_flow_usd`.

**`FactMacroAnnual` — 8 columns**

`calendar_year`, `avg_fed_funds_rate_pct`, `avg_10y_treasury_yield_pct`, `avg_unemployment_rate_pct`, `avg_cpi_index`, `avg_real_gdp_billions`, `inflation_yoy`, `real_gdp_growth_yoy`.

**`FactCompanyMacroPanel` — 14 columns**

`company_name`, `cik`, `fiscal_year`, `period_end`, `revenue_usd`, `revenue_growth`, `operating_margin`, `net_margin`, `assets_usd`, `avg_fed_funds_rate_pct`, `avg_10y_treasury_yield_pct`, `avg_unemployment_rate_pct`, `inflation_yoy`, `real_gdp_growth_yoy`.

### Macro series represented

The annual macro dataset includes the following FRED-derived indicators:

- Federal funds rate (`FEDFUNDS`).
- 10-year Treasury yield (`DGS10`).
- Unemployment rate (`UNRATE`).
- Consumer Price Index (`CPIAUCSL`).
- Real GDP (`GDPC1`).

The curated annual dataset includes derived year-over-year inflation and real GDP growth indicators. The annual macro calculations aggregate observations by calendar year and compare consecutive annual values.

### Company coverage

The report focuses on Apple, Microsoft, NVIDIA, Amazon, and Alphabet. Historical coverage varies by company because their available annual filings and fiscal-year histories differ.

### Fiscal year versus calendar year

The report intentionally uses separate date dimensions:

- `DimFiscalYear` filters company financial history and company-year analysis.
- `DimCalendarYear` filters the annual macroeconomic dataset.

These are not interchangeable. Company fiscal year labels and calendar years can differ, particularly when a company has a non-calendar fiscal year-end.

---

## Report Guide

The report contains five pages. The navigation buttons across the top of the report provide a consistent way to move between the main analytical sections.

### 1. Executive Overview

**Purpose:** Provide a high-level snapshot of company performance and a first view of how the five companies compare.

**Interactive slicers**
- Company.
- Fiscal Year.

**KPI cards**
- Total revenue (USD billions).
- Revenue growth.
- Operating margin.
- Net income (USD billions).
- Free cash flow (USD billions).

**Visual analysis**

| Visual | What it shows |
|---|---|
| Revenue Trend by Company | Historical revenue trends across the five companies by fiscal year. |
| Revenue Growth Comparison | Compares revenue and revenue-growth performance across companies for the active reporting context. |
| Operating Margin Comparison | Compares operating margins across companies. |
| Revenue vs Operating Income | Scatter analysis relating company revenue to operating income, with additional company profitability context. |
| Company Performance Ranking | A company-level ranking table containing revenue growth rank, revenue growth, operating margin, and free cash flow. |

**How to use this page**

Use the Fiscal Year slicer to examine a particular annual period, and use the Company slicer to focus the report on a selected company. The charts and ranking table provide complementary views: historical direction, relative performance, and the relationship between company scale and operating results.

### 2. Company Financial Deep Dive

**Purpose:** Examine the historical financial trajectory of one selected company in more detail.

**Interactive slicers**
- Company.
- Fiscal Year.

**KPI cards**
- Revenue (USD billions).
- Revenue growth.
- Operating margin.
- Free cash flow (USD billions).

**Visual analysis**

| Visual | What it shows |
|---|---|
| Revenue Trend | Annual revenue over the available fiscal-year history. |
| Gross Profit Trend | Annual gross profit over time. |
| Operating Income Trend | Annual operating income over time. |
| Net Income Trend | Annual net income over time. |
| Profitability Margin Trends | Gross, operating, and net margin trends together. |
| Asset Growth (YoY) | Year-over-year growth in company assets. |

This page is intended for longitudinal analysis. Rather than comparing companies, it makes it easier to understand how one company's financial performance and profitability have changed over time.

### 3. Peer Benchmarking

**Purpose:** Compare the five companies using their latest available annual observations and examine relative strengths across selected metrics.

**KPI cards**
- Latest fiscal year.
- Latest revenue (USD billions).
- Latest revenue growth.
- Latest free cash flow (USD billions).
- Latest current ratio.

**Interactive control**
- **Metric to Rank** — selects the percentage-based metric used by the dynamic peer ranking visual.

**Visual analysis**

| Visual | What it shows |
|---|---|
| Dynamic Peer Metric Ranking | Re-ranks the peer group using the selected metric. |
| Latest Peer Scorecard | Side-by-side company metrics, including growth, margins, free cash flow, liquidity, and liabilities-to-equity. |
| Free Cash Flow by Company | Compares free cash flow across the companies. |
| Liquidity — Current Ratio | Compares current ratios across companies. |
| Balance Sheet Leverage | Compares liabilities-to-equity across companies. |

**How to use the metric selector**

Choose a metric from the Metric to Rank slicer to change the ranking view. The scorecard remains useful for checking the broader set of peer metrics rather than relying on one selected ranking measure.

**Comparability note:** The peer table is built from each company's latest available fiscal-year record. The companies may therefore have different fiscal years and period-end dates in the same view. Always inspect the Latest FY field before treating the comparison as a synchronized same-period benchmark.

### 4. Financial Health and Cash Flow

**Purpose:** Focus on liquidity, capital structure, operating cash generation, investment in capital expenditure, and returns on assets.

**Interactive slicers**
- Company.
- Fiscal Year.

**KPI cards**
- Cash balance (USD billions).
- Free cash flow (USD billions).
- Operating cash flow (USD billions).
- Capital expenditure (USD billions).
- Average current ratio.

**Visual analysis**

| Visual | What it shows |
|---|---|
| Operating Cash Flow vs Capital Expenditure | Compares operating cash generation with capital expenditure over time. |
| Free Cash Flow & Cash Balance | Tracks free cash flow and cash balance across fiscal years. |
| Liquidity — Current Ratio | Compares current ratios across companies. |
| Capital Structure — Liabilities / Equity | Compares balance-sheet leverage across companies. |
| Profitability — Return on Assets | Compares return on assets across companies. |

The page combines cash-flow trends with balance-sheet ratios. This helps distinguish operating cash generation from liquidity and leverage, which represent different aspects of financial health.

### 5. Macroeconomic Context

**Purpose:** Explore the macroeconomic environment alongside company performance.

**Interactive slicer**
- Company.

**KPI cards**
- Average federal funds rate.
- Average 10-year Treasury yield.
- Average inflation (YoY).
- Average unemployment rate.
- Average real GDP growth (YoY).

**Visual analysis**

| Visual | What it shows |
|---|---|
| Interest Rate Environment | Federal funds rate and 10-year Treasury yield over calendar years. |
| Inflation & Real GDP Growth | Annual inflation and real GDP growth trends. |
| Labour Market — Unemployment | Annual unemployment-rate trend. |
| Interest Rates vs Company Revenue Growth | Scatter analysis comparing the federal funds rate in the company-year panel with company revenue growth. |
| Inflation vs Operating Margin | Scatter analysis comparing inflation with company operating margin. |

The line charts show how macroeconomic indicators evolve over time. The scatter plots provide exploratory views of how macro observations align with company-year financial outcomes.

**Interpretation caution:** These visuals show associations and patterns in the available observations. They do not establish that changes in an interest rate, inflation, or another macroeconomic indicator caused a company's growth or margin to change.

---

## Power Query: Data Acquisition and Preparation

Power Query is the ingestion and preparation layer inside the Power BI file. It retrieves the published datasets from the Google Sheets data layer and prepares them for the semantic model.

### Queries shown in Power Query

The Power Query Editor screenshot shows **seven queries**:

| Query | Role |
|---|---|
| `FactCompanyPerformance` | Imports the annual company financial-performance dataset. |
| `FactPeerComparison` | Imports the latest-available-period peer dataset. |
| `FactMacroAnnual` | Imports the annual macroeconomic dataset. |
| `FactCompanyMacroPanel` | Imports the company-year dataset enriched with annual macro indicators. |
| `DimCompany` | Provides the company dimension used for company-level filtering. |
| `DimFiscalYear` | Provides the fiscal-year dimension used by company financial analysis. |
| `DimCalendarYear` | Provides the calendar-year dimension used by macroeconomic analysis. |

The model view also contains two helper structures that are visible outside the seven-query list: `_Measures` and `PeerMetricSelector`.

### Example transformation sequence

The supplied Power Query screenshot shows the applied steps for `FactCompanyPerformance`:

1. **Source** — connects to the published source dataset.
2. **Promoted Headers** — uses the first row as column headers.
3. **Changed Type** — assigns data types to imported columns.
4. **Added Custom** — adds a calculated/custom column during query preparation.
5. **Removed Columns** — removes columns not required in the report query.
6. **Renamed Columns** — standardizes selected column names.
7. **Reordered Columns** — arranges the fields into a consistent order.
8. **Changed Type1** — applies a final data-type adjustment after the preceding transformations.

This is the sequence visible for the selected company-performance query. The screenshot does not establish that every other query uses the exact same applied-step sequence.

### Why use Power Query?

Power Query keeps data retrieval and preparation separate from the report visuals. Instead of manually copying rows into Power BI, the report can retrieve the latest published CSV data and load it into the model during a refresh.

The query layer also makes the imported fields visible and inspectable before they are used by DAX measures and report visuals.

---

## Semantic Model and Relationships

The report uses a semantic model that separates company and time dimensions from the fact tables. This creates a consistent filtering structure for historical company analysis, latest-period peer comparisons, and annual macroeconomic reporting.

### Tables in the model

| Table | Type / role | Key fields or contents |
|---|---|---|
| `FactCompanyPerformance` | Fact table | Company, CIK, fiscal year, period end, financial statement fields, margins, growth, cash flow, liquidity, leverage, ROA, and filing-date information. |
| `FactPeerComparison` | Fact table at latest-company grain | Company, CIK, fiscal year, period end, revenue, growth, margins, free cash flow, current ratio, and liabilities-to-equity. |
| `FactMacroAnnual` | Fact table at annual calendar-year grain | Calendar year, annual average macro series, inflation YoY, and real GDP growth YoY. |
| `FactCompanyMacroPanel` | Fact table at company-year grain | Company, CIK, fiscal year, period end, selected company financial measures, and annual macro indicators. |
| `DimCompany` | Dimension | CIK and company name. |
| `DimFiscalYear` | Dimension | Fiscal year. |
| `DimCalendarYear` | Dimension | Calendar year. |
| `_Measures` | Measures/helper table | Central location for the report's DAX measures. |
| `PeerMetricSelector` | Disconnected selector table | `Metric` field used by the dynamic peer metric ranking control. |

### Relationship design

The model diagram shows the following relationship structure:

- `DimCompany` is related to the company-level fact tables: `FactCompanyPerformance`, `FactPeerComparison`, and `FactCompanyMacroPanel`.
- `DimFiscalYear` is related to the fiscal-year fact tables: `FactCompanyPerformance` and `FactCompanyMacroPanel`.
- `DimCalendarYear` is related to `FactMacroAnnual`.
- `PeerMetricSelector` is a disconnected selector used by the dynamic peer-ranking measure.
- `_Measures` is a dedicated measure container rather than a transactional fact table.

The historical company and company-macro tables are at company-year grain, while the peer table contains one latest available row per company. The annual macro table is at calendar-year grain.

### Why keep fiscal year and calendar year separate?

Company financial statements follow each company's fiscal reporting periods. Macroeconomic series are grouped by calendar year. Using separate dimensions reduces ambiguity when filtering those different time grains.

The `CompanyMacroPanel` dataset aligns the macro observations to a company financial period using the calendar year of the company's `period_end`. This provides an annual macro context for the company-year record; it should not be interpreted as a higher-frequency causal alignment.

---

## DAX Measures and Analytical Logic

The `_Measures` table centralizes calculations used by cards, charts, tables, and rankings. This avoids placing separate, duplicated calculations inside individual visuals and makes the report's analytical logic easier to manage.

The report visual definitions reference **43 distinct measure names** across several analytical groups. The model's measure table may contain additional measures that are not directly referenced by the five report pages.

### 1. Current-period financial measures

Examples include:

- `Revenue Current FY USD Billions`
- `Revenue Growth YoY`
- `Operating Margin Current FY`
- `Net Income Current FY USD Billions`
- `Operating Income Current FY USD Billions`
- `Free Cash Flow Current FY USD Billions`
- `Assets Current FY USD`
- `Assets Previous FY USD`

These measures support the current-period KPI cards and company overview visuals.

### 2. Historical financial measures

Examples include:

- `Revenue USD Billions`
- `Gross Profit USD Billions`
- `Operating Income USD Billions`
- `Net Income USD Billions`
- `Gross Margin`
- `Operating Margin`
- `Net Margin`
- `Asset Growth YoY`

These measures support the historical trend charts on the Company Financial Deep Dive page.

### 3. Cash-flow and financial-health measures

Examples include:

- `Free Cash Flow USD Billions`
- `Operating Cash Flow USD Billions`
- `Capital Expenditure USD Billions`
- `Cash Balance USD Billions`
- `Average Current Ratio`
- `Average Liabilities to Equity`
- `Average Return on Assets`

These measures are used in the cash-flow, liquidity, leverage, and profitability sections.

### 4. Peer-comparison measures

Examples include:

- `Latest Fiscal Year`
- `Latest Revenue USD Billions`
- `Latest Revenue Growth`
- `Latest Free Cash Flow USD Billions`
- `Latest Gross Margin`
- `Latest Operating Margin`
- `Latest Net Margin`
- `Latest Current Ratio`
- `Latest Liabilities to Equity`
- `Rank Latest Revenue Growth`
- `Rank Latest Gross Margin`
- `Revenue Growth Rank`
- `Selected Peer Percentage Metric`

The `PeerMetricSelector` table supplies the metric-selection control used by `Selected Peer Percentage Metric` in the dynamic peer ranking visual.

### 5. Macroeconomic and company-macro measures

Examples include:

- `Federal Funds Rate`
- `Treasury Yield 10Y`
- `Inflation YoY`
- `Real GDP Growth YoY`
- `Unemployment Rate`
- `Panel Federal Funds Rate`
- `Panel Inflation YoY`
- `Panel Operating Margin`
- `Panel Revenue Growth`

The first group supports annual macroeconomic cards and trends. The panel measures support the company-versus-macro scatter analyses.

### Unit handling

Several financial measures are expressed in USD billions for dashboard readability. The underlying company dataset stores financial statement values in USD. Percentage and ratio measures are displayed in their appropriate percentage or multiple formats.

The screenshot of the `_Measures` table shows measure names and the report visual definitions show the measures bound to specific cards and charts. This README documents the visible measure roles; it does not attempt to reproduce DAX expressions that are not displayed in the supplied project files.

---

## How to Use the Report

1. Download `FinSight_Corporate_Performance_Intelligence.pbix` from the `powerbi/` folder in the repository.
2. Open the file in **Microsoft Power BI Desktop**.
3. If Power BI prompts for permissions or credentials for the Google Sheets CSV source, review the data-source prompt. For a publicly accessible CSV endpoint, the connection normally uses anonymous access.
4. Select **Home → Refresh** (or **Refresh** in the ribbon) to retrieve the latest published datasets.
5. Wait for the queries and semantic model refresh to complete.
6. Start on **01 Executive Overview**.
7. Use the report navigation buttons to move between the five pages.
8. Use the Company, Fiscal Year, and Metric to Rank slicers where available to change the analytical context.
9. Hover over charts and data points to inspect report tooltips, and use table or chart selections to explore the displayed data.

### Suggested exploration path

A useful way to explore the report is to begin with the Executive Overview, select a company, inspect its history on Company Financial Deep Dive, compare its latest position on Peer Benchmarking, review its cash generation and balance-sheet indicators on Financial Health and Cash Flow, and then explore the macroeconomic environment on Macroeconomic Context.

### Understanding the slicers

- **Company** filters company-specific views and company-macro analysis.
- **Fiscal Year** filters company financial analysis at fiscal-year grain.
- **Metric to Rank** changes the metric used by the dynamic peer-ranking visual.

A slicer's influence depends on the page's model relationships and the configured visual interactions. A visual that does not respond to a particular selection may be intentionally excluded from that interaction.

## Refreshing the Data

### Manual refresh in Power BI Desktop

The PBIX file is designed for a download-and-refresh workflow:

1. Open the downloaded PBIX in Power BI Desktop.
2. Select **Home → Refresh**.
3. Power Query retrieves the current data from the Google Sheets CSV endpoints.
4. The model is updated with the refreshed query results.
5. The DAX measures and report visuals recalculate using the refreshed model data.
6. Save the PBIX if you want to retain the refreshed local copy.

### What the weekly FinSight workflow updates

The upstream scheduled project workflow is responsible for refreshing the curated datasets and publishing them to Google Sheets. Once those data sheets are updated, Power BI can retrieve the new published records when a user manually refreshes the PBIX in Power BI Desktop.

### What Power BI refresh does not do

Refreshing the PBIX does **not**:

- Run SEC or FRED ingestion.
- Connect directly to Neon PostgreSQL.
- Execute dbt models.
- Trigger the GitHub Actions workflow.
- Update the Google Sheets datasets.
- Automatically refresh a downloaded local PBIX merely because the upstream weekly workflow has run.

The dependency is one-way: the upstream pipeline publishes data, and Power BI reads that published data when a refresh is requested.

### Local PBIX versus Power BI Service

The repository deliverable is a downloadable `.pbix` report intended to be opened and refreshed in Power BI Desktop. This README does not claim that the report is published as a live Power BI Service dashboard or that a Power BI Service scheduled-refresh configuration is included.

---

## Technical Implementation

| Power BI capability | How it is used |
|---|---|
| Power Query | Connects to the published Google Sheets datasets and performs import transformations. |
| Data types and column shaping | Assigns types, adds a custom field, removes/renames columns, and reorders fields in the company-performance query. |
| Fact and dimension modeling | Separates company/time dimensions from financial and macroeconomic fact tables. |
| DAX measures | Centralizes reusable financial, peer, cash-flow, and macroeconomic calculations. |
| KPI cards | Highlights current-period and latest-available metrics. |
| Slicers | Enables company, fiscal-year, and peer-metric selection. |
| Line charts | Shows annual company-financial and macroeconomic trends. |
| Clustered bar charts | Compares companies across growth, margins, liquidity, leverage, and cash-flow measures. |
| Scatter charts | Explores relationships between company financial measures and other financial or macroeconomic indicators. |
| Tables | Presents peer scorecards and rankings in a compact, comparable format. |
| Navigation buttons | Provides consistent navigation across the five report pages. |
| Custom theme | Applies a consistent FinSight visual style across the report. |

The 1920 × 1080 report canvas uses a consistent light background, blue-accented navigation and selections, KPI cards, and clearly separated analytical sections.

## Data Quality and Interpretation

### Latest peer observations are not necessarily same-period observations

The peer comparison dataset retains each company's latest available fiscal-year record. Since companies can have different fiscal year-ends and filing histories, the latest observation for one company may not cover the same period as another company's latest observation.

### Company fiscal year and macro calendar year are different time concepts

Company performance is analyzed by fiscal year. Macro indicators are aggregated by calendar year. The company-macro panel uses the calendar year of `period_end` to attach annual macroeconomic context to the company-year record.

### Missing data is not zero

A missing or blank value indicates that the curated data did not provide a usable observation for that metric and period. It should not automatically be interpreted as zero.

### Annual macro aggregates simplify higher-frequency data

The macroeconomic mart aggregates the underlying observations by calendar year. Annual averages can smooth within-year movements and may not capture the timing of individual policy changes or economic shocks.

### Partial current-year macro observations

The latest calendar-year macro record may be incomplete if the year has not fully elapsed or all source series have not yet reported their final observations. Treat current-year annual figures as provisional until the complete year's source data is available.

### Correlation is not causation

The macroeconomic scatter plots are exploratory. They can reveal patterns worth investigating but do not establish causal effects. Many other company-specific, industry, and macroeconomic factors may influence the observed results.

### Ratios need context

Liquidity, leverage, margins, and return ratios should be interpreted together with the underlying financial statements. For example, liabilities-to-equity can become difficult to interpret when equity is very small or negative, and a higher current ratio is not automatically evidence of better operating performance.

## Limitations

- The report focuses on five technology companies and should not be treated as a representative view of the entire equity market.
- Company reporting periods and fiscal year-ends differ, limiting direct same-period comparisons.
- The peer page uses each company's latest available annual observation rather than forcing all companies onto one common fiscal year.
- The macroeconomic series are annualized for this report, which reduces visibility into monthly or quarterly variation.
- The company-macro panel is an annual alignment for exploratory analysis; it is not a causal model.
- The Power BI report depends on the availability and access configuration of the public Google Sheets data layer.
- A downloaded PBIX file displays the data currently stored in its model until the user refreshes it.
- The current repository deliverable is a PBIX file for local Power BI Desktop use; a published Power BI Service report and cloud refresh schedule are not part of this documented workflow.

## Compatibility and Troubleshooting

### Recommended environment

Use a desktop installation of **Microsoft Power BI Desktop**. The PBIX report is intended to be opened in Power BI Desktop so that users can refresh Power Query connections, interact with the report, and save a refreshed local copy.

### Refresh fails or prompts for credentials

- Confirm that the computer has an active internet connection.
- Verify that the public Google Sheets data source is accessible.
- Review Power BI's data-source settings for the Google Sheets CSV endpoints.
- For a publicly accessible CSV endpoint, use anonymous authentication when Power BI requests an authentication method.
- Retry the refresh after confirming that the spreadsheet's sharing/access configuration has not changed.

### The report opens but contains older values

A PBIX stores a local model snapshot. The data in that snapshot does not update merely because the upstream weekly workflow has published new Google Sheets data. Select **Home → Refresh** in Power BI Desktop.

### A visual does not respond to a slicer

Check the active slicer selection and the visual's configured interactions. The report contains explicit visual-interaction settings, so not every visual is necessarily intended to respond to every slicer.

### A KPI or chart displays blank

Check whether the selected company or fiscal year has a corresponding value in the relevant fact table. Missing source observations can produce blanks, and blanks should not be interpreted as zero.

### A peer comparison appears inconsistent

Check each company's Latest FY and period-end information. The peer dataset intentionally uses the latest available observation for each company, so the companies may not be aligned to the same reporting period.

### A macroeconomic chart looks different from a company financial trend

The macro chart uses calendar year, while the company financial pages use fiscal year. These dimensions represent different reporting calendars and should not be compared as if they were identical.

## Project Context

FinSight is a broader financial intelligence and analytics engineering project. Power BI is one of its downstream reporting interfaces, alongside Excel and Tableau.

The upstream workflow is responsible for collecting SEC and FRED observations, storing and transforming the data, running the project's analytical/econometric components, and publishing curated datasets through Google Sheets. Power BI focuses on interactive BI reporting, company comparisons, historical financial exploration, financial-health monitoring, and macroeconomic context.

See the repository's root README for the complete project architecture, ingestion and transformation pipeline, automation workflow, and links to the other reporting interfaces.

## Disclaimer

This report is an educational and portfolio analytics project. It is provided for research, demonstration, and learning purposes only. It is not investment research, financial advice, a recommendation to buy or sell securities, or a substitute for independent due diligence. Financial data may be revised, incomplete, differently reported, or subject to comparability limitations. Visual patterns and DAX calculations should be interpreted in the context of the underlying data, methodology, and limitations.
