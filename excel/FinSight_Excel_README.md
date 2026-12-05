# FinSight Excel Analysis Workbench

> An interactive, refreshable financial analysis workbook built on SEC EDGAR company filings and FRED macroeconomic data. The workbook combines historical financial statements, financial ratios, peer benchmarking, pivot-based exploration, and an assumption-driven discounted cash flow (DCF) model in one Excel experience.

![FinSight Executive Dashboard](screenshots/01_executive_dashboard.png)

## Table of Contents

- [Overview](#overview)
- [Workbook at a Glance](#workbook-at-a-glance)
- [Workbook Screenshots](#workbook-screenshots)
- [Data Architecture and Refresh Flow](#data-architecture-and-refresh-flow)
- [Data Sources and Coverage](#data-sources-and-coverage)
- [Workbook Guide](#workbook-guide)
  - [Executive Dashboard](#1-executive-dashboard)
  - [Peer Comparison](#2-peer-comparison)
  - [DCF Valuation](#3-dcf-valuation)
  - [Financial Statements](#4-financial-statements)
  - [Ratio Analysis](#5-ratio-analysis)
  - [Pivot Analysis](#6-pivot-analysis)
  - [Data and Methodology](#7-data--methodology)
  - [Data worksheets](#8-data-worksheets)
- [Key Financial Metrics](#key-financial-metrics)
- [How to Use the Workbook](#how-to-use-the-workbook)
- [Refreshing the Data](#refreshing-the-data)
- [Technical Implementation](#technical-implementation)
- [Data Quality and Interpretation](#data-quality-and-interpretation)
- [DCF Model: Assumptions and Limitations](#dcf-model-assumptions-and-limitations)
- [Compatibility and Troubleshooting](#compatibility-and-troubleshooting)
- [Project Context](#project-context)
- [Disclaimer](#disclaimer)

---

## Overview

The FinSight Excel Analysis Workbench is the spreadsheet analysis and reporting layer of the broader **FinSight Financial Intelligence** project.

Rather than treating Excel as a static report, the workbook is designed to consume curated datasets published to Google Sheets by the upstream data pipeline. Power Query connects to the Google Sheets CSV export endpoints, loads the datasets into structured Excel tables, and feeds the analysis worksheets.

The workbook currently covers five large technology companies:

- Apple Inc.
- Microsoft Corporation
- NVIDIA Corporation
- Amazon.com, Inc.
- Alphabet Inc.

It is designed to support several complementary forms of financial analysis:

- Company-level historical financial analysis.
- Cross-company benchmarking using each company's latest available annual observation.
- Profitability, liquidity, leverage, and cash-flow analysis.
- Interactive PivotTable and slicer exploration.
- A five-year, scenario-driven unlevered DCF valuation model.
- Transparent data-source documentation, metric definitions, and comparability notes.

The workbook contains **seven presentation and analysis worksheets** and **four Power Query-fed data worksheets**.

## Workbook at a Glance

| Component | Implementation |
|---|---|
| Companies covered | 5 large-cap technology companies |
| Data providers | SEC EDGAR Company Facts API and FRED |
| Data delivery layer | Public Google Sheets datasets, exposed through CSV export endpoints |
| Excel ingestion | Power Query |
| Refresh behavior | Four external queries configured to refresh when the workbook opens; manual Refresh All is also available |
| Analysis | Excel formulas, charts, PivotTables, slicers, and scenario-based DCF calculations |
| Data worksheets | 4 structured Excel tables |
| Analysis worksheets | 7 |
| Primary use | Historical analysis, peer benchmarking, valuation, and exploratory reporting |

## Workbook Screenshots

### 1. Executive Dashboard

A company-selectable overview of the latest available financial year, headline performance metrics, and historical trends.

![Executive Dashboard](screenshots/01_executive_dashboard.png)

### 2. Peer Comparison

Compares the five companies using their latest available annual observations, with relative rankings and visual comparisons.

![Peer Comparison](screenshots/02_peer_comparison.png)

### 3. Discounted Cash Flow Valuation

A five-year unlevered free cash flow forecast with editable assumptions, Bear/Base/Bull growth scenarios, enterprise value calculation, and WACC/terminal-growth sensitivity analysis.

![DCF Valuation](screenshots/03_dcf_valuation.png)

### 4. Historical Financial Statements

Displays annual income statement, balance sheet, and cash-flow metrics for a selected company.

![Financial Statements](screenshots/04_financial_statements.png)

### 5. Financial Ratio Analysis

Tracks profitability, growth, liquidity, leverage, cash flow, and return metrics across fiscal years.

![Ratio Analysis](screenshots/05_ratio_analysis.png)

### 6. Pivot Analysis

Provides PivotTable-based revenue and operating-margin analysis, with slicers for fiscal year and company.

![Pivot Analysis](screenshots/06_pivot_analysis.png)

### 7. Data Dictionary, Sources, and Methodology

Documents the workbook's datasets, data grain, source systems, metric definitions, company coverage, and interpretation caveats.

![Data and Methodology](screenshots/07_data_methodology.png)

---

## Data Architecture and Refresh Flow

The Excel workbook is one consumer of the project's shared data layer. It does not independently call SEC or FRED, and it does not run the Python/dbt pipeline itself.

```text
SEC EDGAR Company Facts API       FRED API
             \                    /
              \                  /
               Python ingestion pipeline
                         |
                         v
                  Neon PostgreSQL
                         |
                         v
                 dbt transformations
                         |
             Curated analytical datasets
                         |
             +-----------+-----------+
             |                       |
             v                       v
       Econometrics            Google Sheets
                               (public data layer)
                                      |
                                      v
                              CSV export endpoints
                                      |
                                      v
                               Excel Power Query
                                      |
                                      v
                         Excel data worksheets/tables
                                      |
                                      v
                    Formulas, charts, PivotTables,
                    slicers, dashboards and DCF model
```

### What happens when the workbook refreshes?

1. The workbook sends requests through its configured Power Query connections to the relevant Google Sheets CSV export endpoints.
2. Power Query retrieves the latest published data from the four source datasets.
3. The imported results are loaded into the workbook's data worksheets as structured Excel tables.
4. Formula-driven analysis worksheets recalculate using the refreshed table data.
5. PivotTables and PivotCharts can be refreshed to reflect the new source rows and values.

**Important:** Refreshing the workbook only retrieves data that has already been published to Google Sheets. It does not trigger SEC/FRED ingestion, database updates, dbt transformations, or the GitHub Actions workflow. Those upstream processes are managed by the main FinSight project.

## Data Sources and Coverage

### Source systems

| Source | Role in FinSight |
|---|---|
| [SEC EDGAR Company Facts API](https://www.sec.gov/edgar/sec-api-documentation) | Company-reported financial facts extracted from SEC filings and curated into annual company financial metrics. |
| [FRED API](https://fred.stlouisfed.org/docs/api/fred/) | Macroeconomic observations, including interest rates, Treasury yields, unemployment, CPI, and real GDP indicators. |
| [Google Sheets](https://docs.google.com/spreadsheets/d/1iqj0876bD9JVRaRUqRiRqCQqme_94JP1pwPJMUo8t1I/edit?gid=0#gid=0) | Public data-serving layer consumed by Excel through CSV export connections. |

### Company coverage

The workbook's supplied company-performance dataset contains **79 company–fiscal-year observations** across five companies. Coverage differs by company because the available annual reporting history is not identical.

The workbook's Data & Methodology worksheet calculates company coverage from the imported CompanyPerformance data, including annual row count, first fiscal year, latest fiscal year, and latest filing date.

### Data grain

| Dataset | Grain | Purpose |
|---|---|---|
| Company performance | One row per company and fiscal year | Historical financial statements and derived financial ratios |
| Peer comparison | One latest available row per company | Cross-company benchmarking |
| Annual macro | One row per calendar year | Annual macroeconomic indicators |
| Company-macro panel | One row per company and fiscal year | Company financial metrics aligned with annual macroeconomic indicators |

The peer dataset deliberately uses each company's **latest available** annual observation. Consequently, companies can have different fiscal years and period-end dates in the same comparison. This is disclosed in the workbook rather than silently treating the observations as perfectly synchronized.

---

## Workbook Guide

The workbook is organized so that users can begin with the executive view, move into company and peer analysis, inspect the underlying statements and ratios, and then explore the source data and methodology.

### 1. Executive Dashboard

**Purpose:** Provide a concise financial-performance overview for one selected company.

**Interactive control**
- Company selector.

**Headline metrics**
- Revenue.
- Revenue growth.
- Gross margin.
- Operating margin.
- Net income.
- Free cash flow.
- Current ratio.
- Return on assets.
- Latest fiscal year and filing date.

**Charts**
- Revenue trend.
- Revenue growth.
- Revenue versus net income.
- Profitability margins.
- Free cash flow trend.

The dashboard's KPI values and charts are formula-driven and reference the CompanyPerformance dataset. Changing the company selector updates the company-specific analysis.

### 2. Peer Comparison

**Purpose:** Compare the latest available annual financial performance of the five companies.

**Metrics compared**
- Latest fiscal year.
- Period end.
- Revenue.
- Revenue growth.
- Gross margin.
- Operating margin.
- Net margin.
- Free cash flow.
- Current ratio.
- Liabilities-to-equity ratio.

**Additional analysis**
- Relative revenue-growth ranking.
- Relative operating-margin ranking.
- Relative free-cash-flow ranking.
- Latest revenue by company chart.
- Latest operating-margin chart.

The ranking section uses **1 = highest value**. These are relative numerical rankings, not an overall quality score or investment recommendation.

Because each company is represented by its latest available observation, the fiscal-year and period-end fields should always be checked before drawing direct conclusions from the comparison.

### 3. DCF Valuation

**Purpose:** Estimate an illustrative enterprise value using a five-year unlevered discounted cash flow model.

**Company selector and scenario selector**
- Select a company.
- Select the Bear, Base, or Bull scenario.

**Core editable assumptions**
- Tax rate.
- Weighted average cost of capital (WACC).
- Terminal growth rate.
- Depreciation and amortization as a percentage of revenue.
- Capital expenditure as a percentage of revenue.
- Change in net working capital as a percentage of change in revenue.

**Scenario drivers**

The workbook includes three editable scenario profiles with annual revenue-growth assumptions and an operating-margin assumption:

- Bear.
- Base.
- Bull.

The historical financial section provides context from reported revenue, operating income, operating margin, net income, operating cash flow, capital expenditure, and reported free cash flow.

**Forecast outputs**
- Five-year revenue forecast.
- Revenue growth.
- Operating margin.
- EBIT.
- NOPAT.
- D&A.
- Capital expenditure.
- Change in net working capital.
- Free cash flow to the firm (FCFF).
- Discount factor.
- Present value of FCFF.

**Valuation outputs**
- Terminal value.
- Present value of terminal value.
- Present value of forecast FCFF.
- Enterprise value.
- Enterprise value / latest revenue.

**Sensitivity analysis**

A two-dimensional sensitivity table shows how the calculated enterprise value changes across different WACC and terminal-growth assumptions. The forecast revenue and FCFF chart provides a visual view of the model's projected trajectory.

The DCF model is intentionally assumption-driven. It should be treated as an analytical scenario model, not as a definitive intrinsic-value estimate. See [DCF Model: Assumptions and Limitations](#dcf-model-assumptions-and-limitations).

### 4. Financial Statements

**Purpose:** Inspect a selected company's annual historical financial data in a statement-oriented layout.

**Interactive control**
- Company selector.

The worksheet organizes the available metrics into three sections:

**Income statement**
- Revenue.
- Cost of revenue.
- Gross profit.
- Operating income.
- Net income.

**Balance sheet**
- Total assets.
- Current assets.
- Current liabilities.
- Total liabilities.
- Equity.
- Cash and cash equivalents.

**Cash flow statement**
- Operating cash flow.
- Capital expenditure.
- Reported free cash flow.

Fiscal years are displayed across columns, allowing users to compare a selected company's historical financial performance over time. Values are retrieved from the CompanyPerformance table through Excel formulas.

### 5. Ratio Analysis

**Purpose:** Analyze the selected company's historical growth, profitability, liquidity, leverage, and cash generation.

**Interactive control**
- Company selector.

**Ratios and metrics**
- Revenue growth.
- Gross margin.
- Operating margin.
- Net margin.
- Return on assets.
- Current ratio.
- Liabilities to equity.
- Free cash flow.

The worksheet includes a historical trend chart for gross margin, operating margin, net margin, and return on assets. An interpretation guide explains what each metric is intended to indicate and highlights important caveats for selected ratios.

### 6. Pivot Analysis

**Purpose:** Enable exploratory analysis using Excel PivotTables rather than relying only on fixed dashboard views.

The worksheet contains two PivotTable analyses:

1. **Revenue by fiscal year and company** — Sum of revenue, grouped by fiscal year and company.
2. **Operating margin by fiscal year and company** — Average operating margin, grouped by fiscal year and company.

It also includes:
- A revenue trend PivotChart.
- An operating-margin PivotChart.
- A fiscal-year slicer.
- A company-name slicer.

Use the slicers to filter the PivotTable-based views and explore different company and year selections. After the source data changes, refresh the PivotTables so their cached summaries reflect the newly imported records.

### 7. Data & Methodology

**Purpose:** Make the workbook understandable and auditable by documenting what is being analyzed and where it comes from.

This worksheet includes:

- Dataset inventory.
- Worksheet names and current row counts.
- Data grain and intended use of each dataset.
- Primary source for each dataset.
- Company coverage and fiscal-year ranges.
- Latest filing dates.
- Data-source references.
- Definitions and interpretations of key metrics.
- DCF formula summaries.
- DCF input and output explanations.
- Data-quality and comparability notes.

It also records important limitations, including differing fiscal year-ends, partial-year macroeconomic observations, missing values, and the distinction between reported data and analyst assumptions.

### 8. Data worksheets

These worksheets are the imported data layer used by the analysis worksheets. They are included in the workbook so that users can inspect the underlying records and trace formula outputs back to their source dataset.

| Worksheet | Excel table | Columns | Rows in supplied workbook | Description |
|---|---|---:|---:|---|
| `CompanyPerformance` | `tblCompanyPerformance` | 27 | 79 data rows | Annual company financials, derived ratios, and filing-date traceability |
| `PeerComparison` | `tblPeerComparison` | 12 | 5 data rows | Latest available annual observation for each company |
| `MacroAnnual` | `tblMacroAnnual` | 8 | 12 data rows | Annual macroeconomic indicators |
| `CompanyMacroPanel` | `tblCompanyMacroPanel` | 14 | 79 data rows | Company-year financial metrics joined with annual macroeconomic indicators |

The row counts above describe the supplied workbook snapshot. They can change when the upstream pipeline publishes new data and the workbook is refreshed.

---

## Key Financial Metrics

The workbook uses the following core metrics. Definitions follow the curated project data and the workbook's methodology notes.

| Metric | Definition / interpretation |
|---|---|
| Revenue growth | Year-over-year change in reported revenue. The first available year may not have a growth value. |
| Gross margin | Gross profit divided by revenue. |
| Operating margin | Operating income divided by revenue. |
| Net margin | Net income divided by revenue. |
| Free cash flow | Operating cash flow less capital expenditure in the supplied curated dataset. |
| Current ratio | Current assets divided by current liabilities. |
| Liabilities to equity | Total liabilities divided by equity. Interpret carefully when equity is very small or negative. |
| Return on assets | Net income divided by total assets, as defined in the curated model. |
| Inflation (YoY) | Year-over-year inflation indicator supplied in the annual macro dataset. |
| Real GDP growth (YoY) | Year-over-year real GDP growth indicator supplied in the annual macro dataset. |

The workbook displays some financial statement values in billions for readability, while the imported company-level financial data is stored in US dollars. Ratio values are displayed as percentages or multiples according to the metric.

## How to Use the Workbook

1. Download `FinSight_Excel_Analysis_Workbench.xlsx` from the `excel/` folder in the repository.
2. Open it using a desktop version of Microsoft Excel with Power Query support.
3. If Excel displays a security or external-data prompt, review it and allow the workbook's data connections if you trust the project and want current data.
4. Allow the configured Power Query connections to refresh when the workbook opens, or use **Data → Refresh All**.
5. Start with the **Executive Dashboard** worksheet.
6. Use the company selectors on the dashboard, Financial Statements, Ratio Analysis, and DCF Valuation worksheets to change the selected company.
7. Use the Peer Comparison worksheet to compare the latest available observations across companies.
8. Use the Pivot Analysis slicers to explore revenue and operating-margin patterns.
9. Review Data & Methodology when you need definitions, source information, coverage details, or interpretation caveats.

### Changing a company selection

The company selectors are data-validation dropdowns populated from the company list documented in the Data & Methodology worksheet. Select a different company from the dropdown rather than typing a new company name. The analysis formulas use the selected company name to retrieve the matching records.

### Editing DCF assumptions

The DCF worksheet contains editable model inputs and scenario drivers. Change the assumptions deliberately and review the resulting forecast, enterprise value, and sensitivity table. The model does not automatically establish that an assumption is economically appropriate.

## Refreshing the Data

### Automatic refresh on workbook open

The workbook contains **four Power Query connections**, one for each Google Sheets dataset. In the supplied workbook, all four connections have `refreshOnLoad` enabled.

When the workbook is opened with a supported Excel desktop application and the connections are permitted, Excel is configured to refresh these queries on open.

### Manual refresh

To request an update at any time:

1. Open the workbook.
2. Go to the **Data** tab.
3. Select **Refresh All**.
4. Wait for the Power Query refresh to complete.
5. If you use the Pivot Analysis worksheet, refresh the PivotTables as well if they have not updated automatically. You can right-click a PivotTable and choose **Refresh**.

### What makes the data current?

The workbook reads the latest data currently available in the public Google Sheets layer. The broader FinSight scheduled workflow is responsible for updating that layer. Therefore:

- Opening or refreshing Excel does not run the Python pipeline.
- Opening or refreshing Excel does not connect directly to Neon PostgreSQL.
- Excel cannot retrieve data that has not yet been published to Google Sheets.
- If the upstream scheduled workflow has not completed successfully, the workbook will continue to show the last successfully published dataset.

### Google Sheets connection details

The workbook uses Google Sheets CSV export endpoints through Power Query rather than requiring users to download and import CSV files manually. The four connections correspond to the four imported datasets. The public spreadsheet is the shared data-serving layer for the project's downstream reporting tools.

## Technical Implementation

The Excel workbench combines several native Excel capabilities:

| Excel feature | How it is used |
|---|---|
| Power Query | Retrieves the four published datasets from Google Sheets CSV export endpoints |
| Structured Excel tables | Stores imported datasets using named tables such as `tblCompanyPerformance` and `tblMacroAnnual` |
| Data validation | Provides company and DCF scenario dropdown selectors |
| Formula-driven analysis | Calculates company-specific historical views, KPIs, rankings, and valuation outputs |
| `SUMIFS` / `COUNTIFS`-based retrieval | Retrieves values for selected company and fiscal-year combinations while preserving blanks when source metrics are unavailable |
| Charts | Visualizes historical trends, peer comparisons, and DCF forecast outputs |
| PivotTables | Summarizes revenue and operating margin by company and fiscal year |
| Slicers | Filters PivotTable views by company and fiscal year |
| Sensitivity table | Evaluates enterprise value under alternative WACC and terminal-growth assumptions |

The analysis worksheets reference the imported data worksheets, keeping data acquisition separate from presentation and analysis. This separation makes the workbook easier to refresh and maintain than a collection of manually copied reports.

## Data Quality and Interpretation

A few details matter when interpreting the workbook:

### Fiscal years are not necessarily aligned

The five companies do not share the same fiscal year-end. Peer Comparison intentionally displays each company's latest available annual observation. Compare the fiscal-year and period-end fields before interpreting the values as a same-period comparison.

### The latest macro year may be incomplete

The 2026 values in the supplied MacroAnnual dataset are an in-year snapshot, not a complete calendar-year average. They should be interpreted as partial-year observations.

### Missing is not zero

Blank cells indicate that the curated source dataset did not provide a value for that observation. A blank should not be interpreted as zero or as evidence that the company had no activity.

### Coverage varies by company

The supplied CompanyPerformance data contains 79 annual observations across the five companies, but the historical start and latest available fiscal year differ by company.

### Filing-date traceability

The CompanyPerformance dataset includes `source_last_filed_date`, which records the latest filing date associated with each annual company observation in the curated dataset.

### Ratios require context

A ratio is not a standalone verdict on financial quality. For example, liabilities-to-equity can become difficult to interpret when equity is very small or negative, and a current ratio should be considered alongside the composition and quality of current assets.

## DCF Model: Assumptions and Limitations

The DCF worksheet is an illustrative enterprise valuation model built on the available curated financial dataset and explicit analyst assumptions.

### FCFF calculation

The forecast uses the following relationships:

- **EBIT** = Forecast revenue × Forecast operating margin.
- **NOPAT** = EBIT × (1 − assumed tax rate).
- **D&A** = Forecast revenue × assumed D&A percentage.
- **CapEx** = Forecast revenue × assumed CapEx percentage.
- **Change in NWC** = Change in revenue × assumed change-in-NWC percentage.
- **FCFF** = NOPAT + D&A − CapEx − Change in NWC.
- **Terminal value** = Final forecast-year FCFF × (1 + terminal growth rate) ÷ (WACC − terminal growth rate).
- **Enterprise value** = Present value of forecast FCFF + present value of terminal value.

### Assumptions are not reported facts

Tax rate, WACC, terminal growth, D&A, CapEx, working-capital assumptions, and scenario growth/margin drivers are model inputs. They are not all directly supplied by SEC filings.

### Important limitations

The curated dataset does not provide all inputs required for a complete equity valuation, including D&A, change in net working capital, interest-bearing debt, and diluted share count. The workbook therefore presents an **illustrative enterprise value**, not an equity value per share or a price target.

The output is sensitive to WACC, terminal growth, revenue growth, operating margin, and the other assumptions. Users should test a reasonable range of assumptions and understand the model's limitations before drawing conclusions.

## Compatibility and Troubleshooting

### Recommended environment

Use a desktop version of Microsoft Excel that supports Power Query, external data connections, PivotTables, and slicers. Excel for the web and third-party spreadsheet applications may not support every workbook feature or connection behavior in the same way.

### The workbook did not refresh on open

- Check whether Excel displayed a security prompt for external data connections.
- Confirm that the workbook is opened in a desktop Excel version with Power Query support.
- Check the query connection settings and verify that refresh-on-open is enabled.
- Use **Data → Refresh All** to initiate a manual refresh.
- Confirm that an internet connection is available and the public Google Sheets CSV endpoints can be reached.

### Power Query reports a connection or access error

The workbook depends on the public Google Sheets data-serving layer. A failed refresh may occur if the spreadsheet is unavailable, its sharing/access configuration changes, the endpoint is temporarily unavailable, or the network blocks the request. Verify that the public spreadsheet is accessible before changing query configuration.

### The dashboard changed but PivotTables did not

Formula-driven worksheets and PivotTables use different calculation mechanisms. After refreshing the Power Query data, refresh the PivotTables on the Pivot Analysis worksheet if their summaries or charts still show the previous cached results.

### A formula displays blank

The workbook intentionally preserves missing source values as blanks in many formula-driven views. Check whether the selected company and fiscal year have a corresponding nonblank metric in the CompanyPerformance or PeerComparison data worksheet.

### A DCF output looks unusual

Review the selected company, scenario, tax rate, WACC, terminal growth, and operating assumptions. In particular, the terminal-growth rate must remain below WACC for the standard perpetuity-growth terminal-value formula to be meaningful.

## Project Context

FinSight is a broader financial intelligence and analytics engineering project. The Excel workbench is one of its downstream analytical interfaces, alongside Power BI and Tableau.

The upstream workflow is responsible for collecting SEC and FRED data, storing and transforming it, running the analytical/econometric components, and publishing curated datasets for consumption. Excel focuses on spreadsheet-based financial analysis, flexible assumption modeling, and refreshable reporting.

See the repository's root README for the complete project architecture, pipeline implementation, automation, and links to the other reporting interfaces.

## Disclaimer

This workbook is an educational and portfolio analytics project. It is provided for research, demonstration, and learning purposes only. It is not investment research, financial advice, a recommendation to buy or sell securities, or a substitute for independent due diligence. Financial data may be revised, incomplete, differently reported, or subject to comparability limitations. DCF outputs depend materially on user-entered assumptions and should not be treated as precise predictions of future value.
