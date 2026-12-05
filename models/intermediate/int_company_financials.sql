{{ config(materialized='table') }}

select
    cik,
    company_name,
    fiscal_year,
    max(end_date) as period_end,
    max(filed_date) as source_last_filed_date,
    max(value) filter (where metric_name = 'revenue') as revenue_usd,
    max(value) filter (where metric_name = 'cost_of_revenue') as cost_of_revenue_usd,
    max(value) filter (where metric_name = 'gross_profit') as gross_profit_usd,
    max(value) filter (where metric_name = 'operating_income') as operating_income_usd,
    max(value) filter (where metric_name = 'net_income') as net_income_usd,
    max(value) filter (where metric_name = 'assets') as assets_usd,
    max(value) filter (where metric_name = 'current_assets') as current_assets_usd,
    max(value) filter (where metric_name = 'current_liabilities') as current_liabilities_usd,
    max(value) filter (where metric_name = 'total_liabilities') as total_liabilities_usd,
    max(value) filter (where metric_name = 'equity') as equity_usd,
    max(value) filter (where metric_name = 'operating_cash_flow') as operating_cash_flow_usd,
    max(value) filter (where metric_name = 'capex') as capex_usd,
    max(value) filter (where metric_name = 'cash') as cash_usd,
    max(value) filter (where metric_name = 'diluted_eps') as diluted_eps_usd_per_share,
    max(value) filter (where metric_name = 'diluted_shares') as diluted_shares
from {{ ref('int_annual_metric_candidates') }}
group by cik, company_name, fiscal_year
