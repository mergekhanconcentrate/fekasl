{{ config(materialized='table') }}

with ranked as (
    select
        *,
        row_number() over (partition by cik order by fiscal_year desc) as latest_rank
    from {{ ref('mart_company_performance') }}
)
select
    company_name,
    cik,
    fiscal_year,
    period_end,
    revenue_usd,
    revenue_growth,
    gross_margin,
    operating_margin,
    net_margin,
    current_ratio,
    liabilities_to_equity,
    free_cash_flow_usd
from ranked
where latest_rank = 1
