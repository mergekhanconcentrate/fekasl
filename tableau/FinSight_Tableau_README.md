# FinSight | Financial and Macroeconomic Analytics — Tableau

> An interactive Tableau Public analytics experience for exploring the financial performance of major technology companies, understanding the US macroeconomic environment, and examining how annual company performance metrics move alongside macroeconomic conditions.

**[Open the interactive Tableau Public dashboards](https://public.tableau.com/views/finsight/01-BigTechFinancialLandscape?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)**

![FinSight — The Big Tech Financial Landscape](screenshots/01_Tableau_Big_Tech_Financial_Landscape.png)

---

## Table of Contents

- [Overview](#overview)
- [Live Dashboard](#live-dashboard)
- [Tableau Workbook at a Glance](#tableau-workbook-at-a-glance)
- [Dashboard Gallery](#dashboard-gallery)
  - [The Big Tech Financial Landscape](#1-the-big-tech-financial-landscape)
  - [Macroeconomic Intelligence](#2-macroeconomic-intelligence)
  - [Company and Macroeconomic Relationships](#3-company-and-macroeconomic-relationships)
- [Workbook Structure](#workbook-structure)
- [Data Architecture](#data-architecture)
- [Data Sources and Data Model](#data-sources-and-data-model)
- [Parameters and Calculated Fields](#parameters-and-calculated-fields)
- [Metric Definitions and Units](#metric-definitions-and-units)
- [How to Explore the Dashboards](#how-to-explore-the-dashboards)
- [Data Refresh and Publication](#data-refresh-and-publication)
- [Technical Implementation](#technical-implementation)
- [Data Quality and Analytical Considerations](#data-quality-and-analytical-considerations)
- [Opening the Workbook Locally](#opening-the-workbook-locally)
- [Troubleshooting](#troubleshooting)
- [Project Context](#project-context)
- [Disclaimer](#disclaimer)

---

## Overview

The FinSight Tableau project is the visual exploration and storytelling layer of the broader **FinSight Financial Intelligence** pipeline.

The workbook is designed around three different analytical questions:

1. **How have major technology companies performed financially over time, and how do their latest available annual results compare?**
2. **How have key US economic indicators changed over time?**
3. **How do company revenue growth and profitability vary across different macroeconomic environments?**

Instead of recreating the same dashboard pages used in Excel and Power BI, Tableau focuses on visual comparison, time-series exploration, macroeconomic context, and company-versus-economy relationships.

The dashboards cover five large technology companies:

- Apple Inc.
- Microsoft Corporation
- NVIDIA Corporation
- Amazon.com, Inc.
- Alphabet Inc.

The company financial datasets are curated from SEC EDGAR filings. The macroeconomic dataset is derived from FRED observations. Both are transformed upstream and published to a shared Google spreadsheet, which Tableau reads through its Google Drive data connection.

The Tableau workbook does not independently ingest data from SEC or FRED, connect directly to Neon PostgreSQL, or execute dbt models. Its role is to consume the curated analytical outputs and turn them into interactive visual analysis.

## Live Dashboard

The dashboards are published on Tableau Public and can be explored directly in a browser. No local Tableau installation is required just to view the published visualization.

**[Open FinSight on Tableau Public](https://public.tableau.com/views/finsight/01-BigTechFinancialLandscape?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)**

The published workbook contains three dashboards:

| Dashboard | Main question | Primary analysis |
|---|---|---|
| The Big Tech Financial Landscape | How do the five companies compare financially? | Historical financial metric trends, latest revenue, profitability and revenue growth |
| Macroeconomic Intelligence | What has happened in the US economy? | Inflation, interest rates, unemployment, real GDP and CPI |
| Company and Macroeconomic Relationships | How do company outcomes vary across macroeconomic conditions? | Scatterplots, revenue-growth trends and an operating-margin heatmap |

The screenshots in this repository are static previews. Use the Tableau Public link for the interactive version.

## Tableau Workbook at a Glance

| Item | Implementation |
|---|---|
| Authoring file | `FinSight_Financial_and_Macroeconomic_Analytics.twb` |
| Publishing platform | Tableau Public |
| Public dashboards | 3 |
| Analytical worksheets | 15 |
| Supporting worksheet | 1 (`Financial Calculations`) |
| Total worksheets in workbook | 16 |
| Distinct analytical data sources | 4 |
| Workbook parameters | 3 |
| Source platform | Google Drive-hosted FinSight spreadsheet |
| Tableau connector recorded in the workbook | Google Drive Excel Direct (`cloudfile:googledrive-excel-direct`) |
| Source format requested by the connector | `.xlsx` export of the Google Drive spreadsheet |
| Data model approach | Four separate curated analytical datasets, each connected to its own worksheet in the shared spreadsheet |
| Published data behavior | Extract-based; Tableau Public does not provide live database connections |
| Main use | Visual storytelling, financial comparison, macroeconomic exploration and descriptive relationship analysis |

The worksheet and data-source counts above are taken from the supplied Tableau workbook metadata. The 15 analytical worksheets are arranged into the three dashboards described below. The additional `Financial Calculations` worksheet is a supporting workbook sheet rather than a fourth dashboard.

---

## Dashboard Gallery

### 1. The Big Tech Financial Landscape

**Purpose:** Compare the historical financial performance and latest available annual results of the five technology companies.

![The Big Tech Financial Landscape](screenshots/01_Tableau_Big_Tech_Financial_Landscape.png)

This dashboard combines four views into one financial-performance overview.

#### A. Historical Financial Performance

A multi-company line chart displays the selected financial metric over fiscal years. Company is used to distinguish the lines, allowing the user to compare the historical trajectory of each business.

The **Select Financial Metric** parameter controls the metric shown in the chart. The available choices are:

- Revenue
- Gross Profit
- Operating Income
- Net Income
- Free Cash Flow

The selected metric is displayed in **USD billions**. The calculated field converts the underlying USD value into billions by dividing it by 1,000,000,000.

This chart is intended for historical trend comparison. It is not limited to the latest year, so the user can observe how company scale and performance have changed over the available fiscal-year history.

#### B. Latest Available Revenue by Company

A horizontal bar chart ranks companies by revenue using the `PeerComparison` dataset.

The peer dataset contains one latest available annual record per company. Therefore, the fiscal year represented by one company's bar may differ from another company's fiscal year. The comparison is a latest-reported-observation view, not necessarily a same-period comparison.

Revenue is displayed in USD billions.

#### C. Profitability Comparison

A grouped comparison chart presents three profitability measures across the five companies:

- Gross margin
- Net margin
- Operating margin

The chart helps compare the composition of profitability rather than only the absolute size of each company. It is based on the latest available annual observations held in the `PeerComparison` dataset.

#### D. Revenue Growth by Company

A horizontal bar chart compares the latest available year-over-year revenue growth for each company. It provides a quick view of which companies reported the strongest and weakest growth in their latest curated annual observation.

Revenue growth is shown as a percentage. A blank or missing growth value should not be interpreted as zero; the value may be unavailable for the first year of a company's history or absent from the source data.

#### What this dashboard is useful for

- Comparing the scale of the five companies.
- Exploring long-run financial metric trajectories.
- Comparing recent revenue and profitability outcomes.
- Identifying differences between company size and company growth.
- Switching between absolute financial metrics without building a separate chart for each one.

### 2. Macroeconomic Intelligence

**Purpose:** Explore the historical movement of major US macroeconomic indicators and understand the broader economic environment in which the companies operate.

![Macroeconomic Intelligence](screenshots/02_Tableau_Macroeconomic_Intelligence.png)

The dashboard contains six views and a shared **Select Economic Indicator** parameter.

The parameter controls the main indicator explorer and offers five choices:

- Inflation
- Federal Funds Rate
- 10Y Treasury Yield
- Unemployment Rate
- Real GDP Growth

#### A. Macroeconomic Indicator Explorer

A dynamic annual line chart plots the selected economic indicator over calendar years. Users can change the selector to investigate different macroeconomic series without switching to a separate dashboard.

This is the primary exploratory chart for the dashboard.

#### B. US Interest Rate Trends

A two-series line chart compares:

- Federal Funds Rate
- 10-Year Treasury Yield

The view helps users examine the broad historical movement of short-term policy rates alongside a longer-term US Treasury yield.

Both measures are represented as percentages.

#### C. Inflation vs Real GDP Growth

A line chart compares annual inflation with annual real GDP growth. It helps reveal periods when price growth and real economic growth moved in similar or different directions.

These series are project-derived annual measures from the `MacroAnnual` dataset. In the dbt model, inflation is calculated from changes in annual average CPI, while real GDP growth is calculated from changes in annual average real GDP.

#### D. US Unemployment Rate

A time-series view displays the annual unemployment-rate indicator. It provides a long-run view of changes in labour-market conditions.

#### E. US Real GDP Trend

A line chart displays the annual real GDP level in **USD billions**. This is a level measure, not a percentage growth rate.

#### F. US Consumer Price Index

A line chart displays the annual average CPI index. It shows the movement of the price index over time, rather than the year-over-year inflation rate.

#### What this dashboard is useful for

- Exploring changes in US interest rates.
- Comparing inflation and real GDP growth.
- Observing long-run unemployment movements.
- Distinguishing an economic level measure from a growth-rate measure.
- Switching the primary macroeconomic indicator through one parameter control.

### 3. Company and Macroeconomic Relationships

**Purpose:** Explore how annual financial performance measures vary alongside selected annual macroeconomic indicators.

![Company and Macroeconomic Relationships](screenshots/03_Tableau_Company_Macroeconomic_Relationships.png)

This dashboard uses the `CompanyMacroPanel` dataset, which combines annual company financial metrics with annual macroeconomic indicators upstream in dbt.

A dashboard-level **Select Economic Indicator** control provides the explanatory macroeconomic variable used on the horizontal axis of the three scatterplots. The available choices are:

- Inflation
- Federal Funds Rate
- 10Y Treasury Yield
- Unemployment Rate
- Real GDP Growth

The selected indicator updates the macroeconomic axis across the relationship views.

#### A. Revenue Growth vs Economic Conditions

A scatterplot compares average company revenue growth with the selected annual economic indicator.

- Horizontal axis: selected macroeconomic indicator.
- Vertical axis: revenue growth.
- Color: company.
- Fiscal year: retained as the annual observation detail in the view.

Each point represents a company-year observation in the company-macro panel. The chart allows users to explore whether higher or lower values of the selected macroeconomic indicator coincide with different revenue-growth observations across companies and years.

#### B. Operating Profitability vs Economic Conditions

A second scatterplot uses operating margin as the company-performance measure while retaining the selected macroeconomic indicator on the horizontal axis.

This view focuses on operating profitability rather than company growth. It can help identify whether operating-margin observations cluster differently across economic environments.

#### C. Net Profitability vs Economic Conditions

A third scatterplot compares net margin with the selected economic indicator. It provides another perspective on company profitability, incorporating the effect of items below operating income that influence net income.

#### D. Historical Revenue Growth by Company

A multi-company line chart displays annual revenue-growth trajectories by fiscal year. It provides the time-series context for the scatterplots and helps identify company-specific periods of unusually high or low revenue growth.

#### E. Operating Margin Across Companies and Years

A heatmap displays operating margin with:

- Company on the rows.
- Fiscal year on the columns.
- Operating margin represented by color intensity.

The view provides a compact way to compare operating profitability across both companies and years. The legend communicates the percentage range represented by the color scale.

#### What this dashboard is useful for

- Exploring company-year observations against selected macroeconomic conditions.
- Comparing growth and profitability as separate outcomes.
- Investigating differences across companies.
- Identifying unusual years and patterns in the historical data.
- Comparing operating margins through a company-by-year heatmap.

**Interpretation warning:** These are descriptive comparisons, not causal estimates. A visible association does not establish that a macroeconomic indicator caused a change in company revenue growth or profitability. The charts do not control for all other company-specific or economic factors.

---

## Workbook Structure

The supplied Tableau workbook contains 16 worksheets and 3 dashboards.

### Dashboards and their worksheets

| Dashboard | Worksheet | Role |
|---|---|---|
| The Big Tech Financial Landscape | `01 - Financial Metric Trend` | Historical selected financial metric by company |
| The Big Tech Financial Landscape | `02 - Revenue Ranking` | Latest available revenue ranking |
| The Big Tech Financial Landscape | `03 - Profitability Comparison` | Gross, net and operating margin comparison |
| The Big Tech Financial Landscape | `04 - Revenue Growth` | Latest available revenue-growth comparison |
| Macroeconomic Intelligence | `05 - Economic Indicator Trend` | Parameter-driven macroeconomic time series |
| Macroeconomic Intelligence | `06 - Interest Rate Trends` | Federal Funds Rate and 10Y Treasury Yield |
| Macroeconomic Intelligence | `07 - Inflation vs GDP Growth` | Inflation and real GDP growth comparison |
| Macroeconomic Intelligence | `08 - Unemployment Trend` | Unemployment-rate trend |
| Macroeconomic Intelligence | `09 - Real GDP Trend` | Real GDP level |
| Macroeconomic Intelligence | `10 - CPI Trend` | CPI index trend |
| Company and Macroeconomic Relationships | `11 - Revenue Growth vs Macro` | Revenue growth against selected macro indicator |
| Company and Macroeconomic Relationships | `12 - Operating Margin vs Macro` | Operating margin against selected macro indicator |
| Company and Macroeconomic Relationships | `13 - Net Margin vs Macro` | Net margin against selected macro indicator |
| Company and Macroeconomic Relationships | `14 - Revenue Growth Trend` | Historical revenue growth by company |
| Company and Macroeconomic Relationships | `15 - Operating Margin Heatmap` | Operating margin by company and fiscal year |
| Supporting worksheet | `Financial Calculations` | Supporting workbook calculations |

### Workbook parameters

The workbook defines three list parameters:

| Parameter | Available values | Default value in the workbook |
|---|---|---|
| Select Financial Metric | Revenue, Gross Profit, Operating Income, Net Income, Free Cash Flow | Revenue |
| Select Profitability Metric | Gross Margin, Operating Margin, Net Margin, Return on Assets | Gross Margin |
| Select Economic Indicator | Inflation, Federal Funds Rate, 10Y Treasury Yield, Unemployment Rate, Real GDP Growth | Inflation |

The financial metric and economic indicator selectors are used in the visible dashboards. The profitability selector and its corresponding calculated field are also defined in the workbook's parameter configuration.

---

## Data Architecture

Tableau consumes the final curated data layer rather than repeating ingestion and transformation logic.

```text
 SEC EDGAR Company Facts API             FRED API
              |                             |
              +-------------+---------------+
                            |
                            v
                 Python ingestion pipeline
                            |
                            v
                    Neon PostgreSQL
                            |
                            v
                    dbt transformations
                            |
             +--------------+---------------+
             |              |               |
             v              v               v
       Company marts   Macro mart     Company-macro mart
             |              |               |
             +--------------+---------------+
                            |
                            v
                 Google Sheets publication
                 (shared analytical datasets)
                            |
                            v
                  Google Drive connection
                  to the shared spreadsheet
                            |
                            v
                    Tableau data extracts
                            |
                            v
                Calculated fields and parameters
                            |
                            v
              3 Tableau Public dashboards
```

### Separation of responsibilities

| Layer | Responsibility |
|---|---|
| Python ingestion | Retrieves company facts from SEC EDGAR and macroeconomic observations from FRED |
| Neon PostgreSQL | Stores raw and normalized source data |
| dbt | Builds staging, intermediate and analytical mart models; applies data transformations and calculations |
| Econometrics | Runs the project's separate exploratory econometric analysis |
| Google Sheets export | Publishes the four curated analytical datasets for downstream tools |
| Tableau | Connects to the published datasets and provides visual exploration and storytelling |
| Tableau Public | Hosts the interactive dashboards for browser-based access |

The Tableau layer is intentionally downstream. It does not query SEC EDGAR, FRED or Neon PostgreSQL directly.

## Data Sources and Data Model

The Tableau workbook contains four distinct data sources. Each points to a separate worksheet in the same Google Drive-hosted FinSight spreadsheet.

The workbook metadata identifies the connector as **Google Drive Excel Direct** and references the Google Drive file `Finsight_spreadsheet.xlsx`. The connector requests an Excel-format export of the Google Drive spreadsheet and reads the corresponding worksheet tab.

### Source inventory

| Tableau data source | Spreadsheet worksheet | Upstream dbt model | Data grain | Main purpose |
|---|---|---|---|---|
| `FinSight | Company Performance` | `CompanyPerformance` | `analytics.mart_company_performance` | One row per company and fiscal year | Historical financial performance |
| `FinSight | Peer Comparison` | `PeerComparison` | `analytics.mart_peer_comparison` | One latest available row per company | Latest-observation peer benchmarking |
| `FinSight | Macro Economics` | `MacroAnnual` | `analytics.mart_macro_annual` | One row per calendar year | Annual macroeconomic indicators |
| `FinSight | Company Macro Analysis` | `CompanyMacroPanel` | `analytics.mart_company_macro_panel` | One row per company and fiscal year | Company financial metrics aligned with annual macro indicators |

The four datasets are already prepared upstream. Tableau does not need to recreate the SQL joins used to build the company-macro panel or the latest-record selection used for peer comparison.

### 1. CompanyPerformance

**Source:** `analytics.mart_company_performance`  
**Grain:** One company-fiscal-year record.

This is the principal historical financial dataset used by the Big Tech Financial Landscape dashboard.

| Field | Description |
|---|---|
| `company_name` | Company name |
| `cik` | SEC Central Index Key |
| `fiscal_year` | Fiscal year associated with the annual company record |
| `period_end` | Financial period-end date |
| `source_last_filed_date` | Latest filing date associated with the curated annual observation |
| `revenue_usd` | Revenue in USD |
| `cost_of_revenue_usd` | Cost of revenue in USD |
| `gross_profit_usd` | Gross profit in USD |
| `operating_income_usd` | Operating income in USD |
| `net_income_usd` | Net income in USD |
| `assets_usd` | Total assets in USD |
| `cash_usd` | Cash and cash equivalents in USD |
| `current_assets_usd` | Current assets in USD |
| `current_liabilities_usd` | Current liabilities in USD |
| `total_liabilities_usd` | Total liabilities in USD |
| `equity_usd` | Total equity in USD |
| `operating_cash_flow_usd` | Cash flow from operating activities in USD |
| `capex_usd` | Capital expenditure in USD |
| `free_cash_flow_usd` | Curated free cash flow in USD |
| `diluted_eps_usd_per_share` | Diluted earnings per share in USD per share |
| `gross_margin` | Gross margin ratio |
| `operating_margin` | Operating margin ratio |
| `net_margin` | Net margin ratio |
| `revenue_growth` | Year-over-year revenue growth ratio |
| `return_on_assets` | Return on assets ratio |
| `current_ratio` | Current ratio |
| `liabilities_to_equity` | Total liabilities divided by equity |

The Tableau source defines calculated display fields for the monetary metrics in USD billions, while the source dataset retains the original USD values.

### 2. PeerComparison

**Source:** `analytics.mart_peer_comparison`  
**Grain:** One latest available annual record per company.

The peer dataset is designed specifically for latest-observation benchmarking.

| Field | Description |
|---|---|
| `company_name` | Company name |
| `cik` | SEC Central Index Key |
| `fiscal_year` | Fiscal year of the selected latest observation |
| `period_end` | Period-end date of that observation |
| `revenue_usd` | Revenue in USD |
| `revenue_growth` | Year-over-year revenue growth ratio |
| `gross_margin` | Gross margin ratio |
| `operating_margin` | Operating margin ratio |
| `net_margin` | Net margin ratio |
| `current_ratio` | Current ratio |
| `liabilities_to_equity` | Total liabilities divided by equity |
| `free_cash_flow_usd` | Free cash flow in USD |

The upstream dbt model ranks records by fiscal year within each CIK and retains the latest record. As a result, companies may be represented by different fiscal years or period-end dates.

### 3. MacroAnnual

**Source:** `analytics.mart_macro_annual`  
**Grain:** One calendar-year record.

| Field | Description |
|---|---|
| `calendar_year` | Calendar year |
| `avg_fed_funds_rate_pct` | Annual average Federal Funds Rate, in percentage-point units |
| `avg_10y_treasury_yield_pct` | Annual average 10-year Treasury yield, in percentage-point units |
| `avg_unemployment_rate_pct` | Annual average unemployment rate, in percentage-point units |
| `avg_cpi_index` | Annual average Consumer Price Index level |
| `avg_real_gdp_billions` | Annual average real GDP level, in USD billions |
| `inflation_yoy` | Year-over-year change in the annual average CPI index, stored as a ratio |
| `real_gdp_growth_yoy` | Year-over-year change in annual average real GDP, stored as a ratio |

The upstream `mart_macro_annual` model groups FRED observations by calendar year. It calculates annual averages for the selected series and derives inflation and real GDP growth from consecutive annual average values.

### 4. CompanyMacroPanel

**Source:** `analytics.mart_company_macro_panel`  
**Grain:** One company-fiscal-year record with annual macroeconomic fields attached.

| Field | Description |
|---|---|
| `company_name` | Company name |
| `cik` | SEC Central Index Key |
| `fiscal_year` | Company's fiscal year |
| `period_end` | Company's financial period-end date |
| `revenue_usd` | Revenue in USD |
| `revenue_growth` | Year-over-year revenue growth ratio |
| `operating_margin` | Operating margin ratio |
| `net_margin` | Net margin ratio |
| `assets_usd` | Total assets in USD |
| `avg_fed_funds_rate_pct` | Annual average Federal Funds Rate |
| `avg_10y_treasury_yield_pct` | Annual average 10-year Treasury yield |
| `avg_unemployment_rate_pct` | Annual average unemployment rate |
| `inflation_yoy` | Year-over-year inflation ratio |
| `real_gdp_growth_yoy` | Year-over-year real GDP growth ratio |

The panel is created upstream by joining `mart_company_performance` to `mart_macro_annual` using the calendar year extracted from the company's `period_end` date. It is not a causal model and it does not imply that a company's fiscal year is identical to the calendar year.

---

## Parameters and Calculated Fields

Parameters allow a user to change the measure shown in a view without creating a separate worksheet for every possible metric.

### Select Financial Metric

The `Select Financial Metric` parameter controls the main historical financial trend chart.

Its calculated field uses a `CASE` expression to return the selected measure:

| Selection | Source field | Display conversion |
|---|---|---|
| Revenue | `revenue_usd` | Divide by 1 billion |
| Gross Profit | `gross_profit_usd` | Divide by 1 billion |
| Operating Income | `operating_income_usd` | Divide by 1 billion |
| Net Income | `net_income_usd` | Divide by 1 billion |
| Free Cash Flow | `free_cash_flow_usd` | Divide by 1 billion |

### Select Profitability Metric

The `Select Profitability Metric` parameter is defined with these options:

- Gross Margin
- Operating Margin
- Net Margin
- Return on Assets

Its calculated field returns the corresponding curated ratio field. The workbook metadata confirms the parameter and calculated field are defined. The visible dashboard screenshot primarily shows the grouped profitability comparison rather than this parameter as a separate selector.

### Select Economic Indicator

The `Select Economic Indicator` parameter is used in the macroeconomic indicator explorer and the company-macro relationship views.

Its calculated field switches between:

| Selection | Source field | Tableau calculation |
|---|---|---|
| Inflation | `inflation_yoy` | Uses the source ratio directly |
| Federal Funds Rate | `avg_fed_funds_rate_pct` | Divides by 100 for percentage formatting |
| 10Y Treasury Yield | `avg_10y_treasury_yield_pct` | Divides by 100 for percentage formatting |
| Unemployment Rate | `avg_unemployment_rate_pct` | Divides by 100 for percentage formatting |
| Real GDP Growth | `real_gdp_growth_yoy` | Uses the source ratio directly |

The same selector gives the user a consistent macroeconomic variable when exploring different financial outcomes in the third dashboard.

### Unit conversion calculated fields

The workbook defines display calculations for key measures. Examples include:

```text
Revenue (USD B)       = [revenue_usd] / 1000000000
Gross Profit (USD B)  = [gross_profit_usd] / 1000000000
Operating Income (USD B) = [operating_income_usd] / 1000000000
Net Income (USD B)    = [net_income_usd] / 1000000000
Free Cash Flow (USD B)= [free_cash_flow_usd] / 1000000000
```

The workbook also defines corresponding fields for total assets, operating cash flow and capital expenditure in USD billions, plus percentage and multiple display fields for financial ratios.

The conversions are display calculations. They do not change the underlying source values in Google Sheets or PostgreSQL.

---

## Metric Definitions and Units

| Metric | Meaning | Unit / interpretation |
|---|---|---|
| Revenue | Reported company revenue | USD billions in financial trend views |
| Gross profit | Revenue less cost of revenue | USD billions |
| Operating income | Income from operations | USD billions |
| Net income | Profit after expenses and taxes | USD billions |
| Free cash flow | Curated free cash flow measure from the upstream mart | USD billions |
| Revenue growth | Year-over-year change in revenue | Percentage |
| Gross margin | Gross profit relative to revenue | Percentage |
| Operating margin | Operating income relative to revenue | Percentage |
| Net margin | Net income relative to revenue | Percentage |
| Return on assets | Net income relative to assets, as defined upstream | Percentage |
| Current ratio | Current assets divided by current liabilities | Multiple (`x`) |
| Liabilities to equity | Total liabilities divided by equity | Multiple (`x`) |
| Federal Funds Rate | Annual average policy-rate series | Percentage |
| 10Y Treasury Yield | Annual average 10-year Treasury yield | Percentage |
| Unemployment Rate | Annual average unemployment series | Percentage |
| Inflation | Year-over-year change in annual average CPI | Percentage |
| Real GDP Growth | Year-over-year change in annual average real GDP | Percentage |
| Real GDP | Annual average real GDP level | USD billions |
| CPI | Annual average consumer price index | Index level; not a percentage |

### Percentage formatting

Some FRED rate fields are stored in percentage-point units in the source mart. Tableau divides those fields by 100 before applying percentage formatting. The inflation and real-GDP-growth fields are already stored as ratios by the upstream dbt model and are used directly in the calculated fields.

---

## How to Explore the Dashboards

### Open the public visualization

1. Open the [FinSight Tableau Public workbook](https://public.tableau.com/views/finsight/01-BigTechFinancialLandscape?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link).
2. Use the dashboard tabs or Tableau's view navigation to move between the three dashboards.
3. Use the parameter selectors on the dashboards to change the financial metric or macroeconomic indicator.
4. Hover over marks to inspect the available tooltip details.
5. Use the legend to identify companies and interpret the color encoding.

### Explore the financial dashboard

Change **Select Financial Metric** to switch the historical time-series chart between revenue, gross profit, operating income, net income and free cash flow. Compare the trend with the revenue ranking, profitability comparison and latest revenue-growth chart below it.

### Explore the macroeconomic dashboard

Change **Select Economic Indicator** to switch the main macroeconomic explorer among inflation, Federal Funds Rate, 10-year Treasury yield, unemployment rate and real GDP growth. Use the remaining charts to compare the selected indicator with the other displayed economic series.

### Explore the company-macro dashboard

Change **Select Economic Indicator** to alter the macroeconomic variable used by the scatterplots. Compare the resulting relationship views for revenue growth, operating margin and net margin. Use the revenue-growth line chart and operating-margin heatmap to add company-specific and year-specific context.

### Read the charts carefully

- Confirm whether a view shows a **level** (for example, revenue or real GDP) or a **rate of change** (for example, revenue growth or inflation).
- Confirm the unit shown on the axis: USD billions, percentage or ratio multiple.
- In peer comparisons, check each company's fiscal year and period end.
- Treat blank observations as unavailable data, not as zero.
- Treat company-macro scatterplots as descriptive exploration, not causal evidence.

---

## Data Refresh and Publication

### Upstream data refresh

The upstream FinSight workflow is responsible for refreshing the datasets that Tableau consumes. In the supplied repository, GitHub Actions runs the scheduled pipeline weekly. The workflow performs the following steps after the test job succeeds:

1. Ingest SEC company facts into Neon PostgreSQL.
2. Run dbt source freshness checks.
3. Build dbt models and execute configured tests.
4. Run the exploratory econometric process.
5. Export the four analytical marts to the shared Google spreadsheet.

The exporter writes these four worksheets:

- `CompanyPerformance`
- `PeerComparison`
- `MacroAnnual`
- `CompanyMacroPanel`

The Google spreadsheet is therefore the shared downstream data layer for the Excel, Power BI and Tableau reporting tools.

### Tableau data connection

The supplied Tableau workbook metadata shows four Google Drive Excel Direct data connections. Each connection points to the same Google Drive spreadsheet ID and requests an `.xlsx` export of that file, while selecting one of the four worksheet tabs listed above.

The workbook also records extract-enabled data sources. Tableau Public uses extracted data rather than live database connections.

### Tableau Public refresh behavior

Tableau Public's refresh behavior is separate from the GitHub Actions schedule:

- The GitHub Actions workflow updates the shared Google spreadsheet on its weekly schedule.
- The published Tableau Public workbook is configured to refresh its Google Drive data connection daily, and this refresh is currently working.
- The Tableau Public refresh time is assigned by Tableau; it is not synchronized to the GitHub Actions run time.

This means a daily Tableau refresh does **not** mean that the underlying source data changes daily. New data becomes available after the upstream workflow publishes it to Google Sheets, and Tableau picks it up on its next successful daily refresh.

**Current status:** The `.twb` file records the Google Drive connector and extract configuration. The published Tableau Public workbook's daily synchronization is enabled and working; its server-side refresh status is separate from the local workbook metadata.

For current product behavior, see Tableau's official documentation:

- [Tableau Public FAQ — data connections and refreshes](https://help.salesforce.com/s/articleView?id=001458242&language=en_US&type=1)
- [Tableau Desktop Public Edition feature comparison](https://help.tableau.com/current/pro/desktop/en-gb/desktop_comparison.htm)
- [Connect to Google Drive in Tableau](https://help.tableau.com/current/pro/desktop/en-us/examples_googledrive.htm)

### Manual refresh / republishing

If the public visualization does not reflect a newly published Google spreadsheet update:

1. Open the workbook in Tableau Desktop Public Edition.
2. Check the Google Drive connection and sign in again if authorization has expired.
3. Refresh the data source in Tableau Desktop.
4. Verify the worksheets and dashboards show the expected values.
5. If the published refresh settings or Google Drive authorization need repair, republish the workbook with data synchronization enabled and valid credentials saved.
6. Confirm the public visualization reflects the refreshed extract.

Tableau Public also provides an on-demand **Request Update** mechanism for supported synchronized data sources. The exact refresh controls available depend on the published workbook's connection configuration.

---

## Technical Implementation

The Tableau workbook uses a combination of curated source tables, calculated fields, parameter-driven views and Tableau dashboards.

| Tableau capability | How it is used in FinSight |
|---|---|
| Google Drive connector | Reads the shared FinSight spreadsheet from Google Drive |
| Extract-based data sources | Supplies data to the published Tableau Public workbook |
| Separate analytical data sources | Keeps company history, peer benchmarking, macro history and company-macro panel at their intended grains |
| Calculated fields | Converts financial values to USD billions, formats percentage measures and selects dynamic metrics |
| Parameters | Lets viewers change the displayed financial or economic measure |
| Line charts | Shows historical financial and macroeconomic trends |
| Horizontal bar charts | Ranks latest available revenue and revenue growth |
| Grouped bars | Compares gross, net and operating margins |
| Scatterplots | Explores company-year relationships with macroeconomic indicators |
| Heatmap | Compares operating margins across companies and fiscal years |
| Dashboard composition | Combines related views into three focused analytical dashboards |

### Why the four datasets remain separate

The four datasets have different analytical grains and serve different questions:

- `CompanyPerformance` is historical company-fiscal-year data.
- `PeerComparison` contains one selected latest observation per company.
- `MacroAnnual` is annual calendar-year data.
- `CompanyMacroPanel` is company-fiscal-year data with annual macroeconomic indicators attached.

Keeping these curated datasets separate avoids mixing observations with different grains in a single unstructured source. The upstream dbt layer performs the required transformations and joins before Tableau receives the data.

### Tableau calculations versus upstream transformations

The upstream Python and dbt layers are responsible for data extraction, normalization, fiscal-period selection, annual macro aggregation, company-macro alignment and curated financial ratios.

Tableau calculated fields primarily support presentation and interactive exploration. For example, the Tableau workbook converts USD values to billions for chart display and uses parameters to choose which existing measure to display. It does not replace the upstream dbt transformations.

---

## Data Quality and Analytical Considerations

### Company fiscal years are not identical

The five companies do not necessarily use the same fiscal year-end. Latest-observation peer comparisons can therefore contain different fiscal years and period-end dates. Always check the period information when comparing companies.

### Company-macro alignment uses period-end calendar year

The upstream `mart_company_macro_panel` joins company financial records to annual macroeconomic data using the calendar year extracted from `period_end`:

```sql
extract(year from f.period_end)::integer = m.calendar_year
```

This is a deliberate alignment rule. It does not mean that every company's fiscal year is the same as the calendar year, and it does not imply exact within-year timing alignment between financial results and every macroeconomic observation.

### Macro indicators are annualized in the project mart

The `MacroAnnual` model groups the selected FRED observations by calendar year and computes annual averages for the Federal Funds Rate, 10-year Treasury yield, unemployment, CPI and real GDP. Inflation and real GDP growth are then calculated from consecutive annual averages.

Consequently, the project's inflation and real GDP growth fields are derived annual measures. They should not automatically be treated as identical to every other published annual or quarterly growth convention.

### Partial and incomplete periods

The most recent calendar-year macro values may represent a partial year if the upstream source observations do not yet cover the full year. The most recent company observations may also arrive on different reporting schedules. Check dates and data coverage before making comparisons.

### Missing values

A missing source value may appear as a blank in a view. It should not be interpreted as zero, and it may affect the apparent completeness of a trend or scatterplot.

### Financial reporting comparability

Companies may classify or present financial statement items differently, and reported data may be revised. Ratios also need context. For example, liabilities-to-equity can be difficult to interpret when equity is very small or negative.

### Association is not causation

The company-macro dashboard is designed for exploratory analysis. It does not estimate causal effects, control for all confounders, or establish that interest rates, inflation, unemployment or GDP growth caused a company's financial outcome.

---

## Opening the Workbook Locally

The repository includes the Tableau workbook definition:

`tableau/FinSight_Financial_and_Macroeconomic_Analytics.twb`

The `.twb` file is an editable Tableau workbook definition. It is **not** a packaged `.twbx` workbook containing a portable copy of every data extract. The supplied repository does not include a standalone `.hyper` extract file alongside the workbook.

To inspect or edit the workbook locally:

1. Install a compatible version of Tableau Desktop or Tableau Desktop Public Edition.
2. Download or clone this repository.
3. Open `FinSight_Financial_and_Macroeconomic_Analytics.twb` in Tableau.
4. Sign in to Google Drive if Tableau requests authorization for the source spreadsheet.
5. Refresh the relevant data sources if the local extract is unavailable or stale.
6. Verify that all four source worksheets can be read:
   - `CompanyPerformance`
   - `PeerComparison`
   - `MacroAnnual`
   - `CompanyMacroPanel`
7. Save a local copy before making substantial changes.

Because the workbook uses a Google Drive connection, users need access to the source spreadsheet and an appropriate supported Tableau connector. The published Tableau Public dashboards are the simplest way to explore the project without setting up the authoring environment.

**Privacy note:** Tableau Public is a public publishing platform. Only publish datasets and workbooks that are suitable for public access. Do not place private data or credentials in a Tableau Public workbook.

---

## Troubleshooting

### The workbook cannot connect to Google Drive

- Confirm that the computer has internet access.
- Check whether Tableau prompts for Google Drive authentication.
- Complete the Google authorization flow using an account with access to the source spreadsheet.
- Confirm that the source spreadsheet still exists and its worksheet tabs have not been renamed.
- Refresh the data source in Tableau Desktop.

### A worksheet reports a missing field

The Tableau workbook expects the curated source columns listed in the [Data Sources and Data Model](#data-sources-and-data-model) section. If upstream column names are changed, the Tableau data source may need to be updated and the affected calculated fields or worksheets repaired.

### The dashboard does not show the latest published Google Sheets data

- Confirm that the upstream GitHub Actions run completed successfully.
- Confirm that the exporter updated the expected Google spreadsheet worksheets.
- Check the Google Drive connection and saved credentials in Tableau.
- The published Tableau Public connection refreshes daily, independently of the weekly pipeline; allow its next successful refresh to pick up the spreadsheet update.
- If it remains stale after that refresh, check the Tableau Public refresh status or use the available on-demand update mechanism.

### A parameter selection does not change a chart

Confirm that the affected worksheet uses the relevant parameter-driven calculated field. The financial metric selector controls the historical financial metric view; the economic indicator selector controls the macroeconomic indicator views and company-macro relationship plots.

### A chart contains gaps or missing marks

Check the corresponding source worksheet for blank values. The underlying company or macroeconomic observation may be unavailable for that period. A missing value is not necessarily zero.

### A financial number appears too large or too small

Check the displayed unit. The financial trend and peer revenue views use USD billions after dividing the source USD values by one billion. Macro levels and ratio fields use their own units, such as USD billions, index points, percentages or ratio multiples.

---

## Project Context

FinSight is a broader financial data engineering and analytics project that combines:

- Python-based ingestion from SEC EDGAR and FRED.
- Neon PostgreSQL for persistent data storage.
- dbt staging, intermediate and analytical models.
- Data quality tests and source freshness checks.
- Exploratory econometric analysis.
- Automated publication of curated analytical datasets to Google Sheets.
- Excel financial analysis and valuation.
- Power BI reporting and semantic modeling.
- Tableau visual storytelling and macro-financial exploration.
- GitHub Actions automation for the scheduled pipeline.

Tableau is intentionally focused on exploratory visualization rather than duplicating the financial statement, KPI and valuation workflows provided by the other reporting tools.

See the repository's root README for the complete system architecture, implementation details, automation design and links to the Excel and Power BI workbenches.

## Disclaimer

This workbook is an educational and portfolio analytics project. It is provided for research, demonstration and learning purposes only. It is not investment research, financial advice, a recommendation to buy or sell securities, or a substitute for independent due diligence.

Financial information may be revised, incomplete or subject to differences in company reporting practices. Macroeconomic data may be revised and the latest annual observations may be incomplete. The company-macro charts are descriptive visual comparisons and do not establish causation. Users should verify source data, reporting periods, definitions and assumptions before relying on any analytical conclusion.
