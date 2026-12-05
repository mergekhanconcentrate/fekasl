{{ config(materialized='table') }}

with base as (
    select
        *,
        lag(fiscal_year) over (partition by cik order by fiscal_year) as prior_fiscal_year,
        lag(revenue_usd) over (partition by cik order by fiscal_year) as prior_revenue_usd,
        lag(assets_usd) over (partition by cik order by fiscal_year) as prior_assets_usd
    from {{ ref('int_company_financials') }}
),
calculated as (
    select
        *,
        case when prior_fiscal_year = fiscal_year - 1 and prior_revenue_usd > 0
            then (revenue_usd / prior_revenue_usd) - 1 end as revenue_growth,
        case when revenue_usd > 0
            then coalesce(gross_profit_usd, revenue_usd - cost_of_revenue_usd) / revenue_usd end as gross_margin,
        case when revenue_usd > 0 then operating_income_usd / revenue_usd end as operating_margin,
        case when revenue_usd > 0 then net_income_usd / revenue_usd end as net_margin,
        case when current_liabilities_usd > 0 then current_assets_usd / current_liabilities_usd end as current_ratio,
        case when equity_usd > 0 then total_liabilities_usd / equity_usd end as liabilities_to_equity,
        case when operating_cash_flow_usd is not null and capex_usd is not null
            then operating_cash_flow_usd - abs(capex_usd) end as free_cash_flow_usd,
        case when assets_usd > 0 and prior_assets_usd > 0
            then net_income_usd / ((assets_usd + prior_assets_usd) / 2.0)
            when assets_usd > 0 then net_income_usd / assets_usd end as return_on_assets
    from base
)
select
    company_name,
    cik,
    fiscal_year,
    period_end,
    revenue_usd,
    cost_of_revenue_usd,
    coalesce(gross_profit_usd, revenue_usd - cost_of_revenue_usd) as gross_profit_usd,
    operating_income_usd,
    net_income_usd,
    assets_usd,
    current_assets_usd,
    current_liabilities_usd,
    total_liabilities_usd,
    equity_usd,
    operating_cash_flow_usd,
    capex_usd,
    cash_usd,
    diluted_eps_usd_per_share,
    revenue_growth,
    gross_margin,
    operating_margin,
    net_margin,
    free_cash_flow_usd,
    current_ratio,
    liabilities_to_equity,
    return_on_assets,
    source_last_filed_date
from calculated
