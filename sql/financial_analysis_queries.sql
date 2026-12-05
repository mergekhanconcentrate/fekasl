-- FinSight SQL practice and reusable analytical queries.
-- Run in DBeaver after the raw ingestion or dbt build.

-- 1. Inspect a few raw facts.
SELECT cik, company_name, tag, metric_name, unit, fiscal_year, start_date, end_date, value
FROM raw.sec_facts
ORDER BY company_name, fiscal_year DESC, metric_name
LIMIT 50;

-- 2. Filter one company and one metric.
SELECT company_name, fiscal_year, tag, value, unit, filed_date
FROM raw.sec_facts
WHERE company_name = 'Apple Inc.'
  AND metric_name = 'revenue'
ORDER BY fiscal_year DESC, filed_date DESC;

-- 3. Join facts to the company dimension/reference table.
SELECT
    c.ticker,
    c.display_name,
    f.metric_name,
    f.fiscal_year,
    f.value,
    f.unit
FROM raw.sec_facts AS f
INNER JOIN raw.companies AS c
    ON c.cik = f.cik
WHERE c.ticker = 'AAPL'
  AND f.metric_name = 'revenue'
ORDER BY f.fiscal_year DESC;

-- 4. Aggregation: number of observations per metric and issuer.
SELECT company_name, metric_name, COUNT(*) AS fact_count
FROM raw.sec_facts
GROUP BY company_name, metric_name
ORDER BY company_name, fact_count DESC;

-- 5. HAVING filters aggregated groups, unlike WHERE which filters rows.
SELECT company_name, COUNT(*) AS fact_count
FROM raw.sec_facts
GROUP BY company_name
HAVING COUNT(*) > 100
ORDER BY fact_count DESC;

-- 6. Window function: select the latest filed raw facts per issuer/metric/year.
SELECT *
FROM (
    SELECT
        company_name, metric_name, fiscal_year, filed_date, value,
        ROW_NUMBER() OVER (
            PARTITION BY cik, metric_name, fiscal_year
            ORDER BY priority, filed_date DESC NULLS LAST
        ) AS row_rank
    FROM raw.sec_facts
) ranked
WHERE row_rank = 1
ORDER BY company_name, fiscal_year DESC;

-- 7. Curated annual financial statements.
SELECT *
FROM analytics.mart_company_performance
ORDER BY company_name, fiscal_year;

-- 8. Compare latest peers.
SELECT
    company_name,
    fiscal_year,
    revenue_usd,
    revenue_growth,
    gross_margin,
    operating_margin,
    net_margin,
    free_cash_flow_usd
FROM analytics.mart_peer_comparison
ORDER BY operating_margin DESC NULLS LAST;

-- 9. Company time series: LAG-based growth is already in the mart;
-- this query independently reproduces it for validation.
SELECT
    company_name,
    fiscal_year,
    revenue_usd,
    LAG(revenue_usd) OVER (PARTITION BY cik ORDER BY fiscal_year) AS prior_revenue,
    revenue_growth
FROM analytics.mart_company_performance
ORDER BY company_name, fiscal_year;

-- 10. Validate the one-row-per-company-year grain.
SELECT cik, fiscal_year, COUNT(*) AS row_count
FROM analytics.mart_company_performance
GROUP BY cik, fiscal_year
HAVING COUNT(*) > 1;

-- 11. Find missing financial metrics. NULLs are important and should not be replaced with zero.
SELECT
    company_name,
    fiscal_year,
    CASE WHEN revenue_usd IS NULL THEN 'revenue missing' END AS revenue_issue,
    CASE WHEN operating_income_usd IS NULL THEN 'operating income missing' END AS operating_income_issue,
    CASE WHEN assets_usd IS NULL THEN 'assets missing' END AS assets_issue
FROM analytics.mart_company_performance
WHERE revenue_usd IS NULL
   OR operating_income_usd IS NULL
   OR assets_usd IS NULL
ORDER BY company_name, fiscal_year;

-- 12. Calculate a weighted peer operating margin for a selected fiscal year.
-- This is not the same as the simple average of individual company margins.
SELECT
    fiscal_year,
    SUM(operating_income_usd) / NULLIF(SUM(revenue_usd), 0) AS weighted_operating_margin
FROM analytics.mart_company_performance
WHERE fiscal_year = 2025
GROUP BY fiscal_year;

-- 13. Macro context generated from FRED.
SELECT *
FROM analytics.mart_macro_annual
ORDER BY calendar_year;

-- 14. Company growth paired with annual macro indicators (approximate fiscal/calendar alignment).
SELECT
    company_name,
    fiscal_year,
    revenue_growth,
    avg_fed_funds_rate_pct,
    avg_unemployment_rate_pct,
    inflation_yoy,
    real_gdp_growth_yoy
FROM analytics.mart_company_macro_panel
ORDER BY company_name, fiscal_year;
