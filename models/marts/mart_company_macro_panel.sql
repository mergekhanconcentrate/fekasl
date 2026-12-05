{{ config(materialized='table') }}

select
    f.company_name,
    f.cik,
    f.fiscal_year,
    f.period_end,
    f.revenue_usd,
    f.revenue_growth,
    f.operating_margin,
    f.net_margin,
    f.assets_usd,
    m.avg_fed_funds_rate_pct,
    m.avg_10y_treasury_yield_pct,
    m.avg_unemployment_rate_pct,
    m.inflation_yoy,
    m.real_gdp_growth_yoy
from {{ ref('mart_company_performance') }} f
left join {{ ref('mart_macro_annual') }} m
    on extract(year from f.period_end)::integer = m.calendar_year
