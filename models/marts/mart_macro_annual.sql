{{ config(materialized='table') }}

with annual as (
    select
        calendar_year,
        avg(value) filter (where series_id = 'FEDFUNDS') as avg_fed_funds_rate_pct,
        avg(value) filter (where series_id = 'DGS10') as avg_10y_treasury_yield_pct,
        avg(value) filter (where series_id = 'UNRATE') as avg_unemployment_rate_pct,
        avg(value) filter (where series_id = 'CPIAUCSL') as avg_cpi_index,
        avg(value) filter (where series_id = 'GDPC1') as avg_real_gdp_billions
    from {{ ref('stg_fred_observations') }}
    group by calendar_year
),
with_lags as (
    select
        *,
        lag(calendar_year) over (order by calendar_year) as prior_year,
        lag(avg_cpi_index) over (order by calendar_year) as prior_cpi_index,
        lag(avg_real_gdp_billions) over (order by calendar_year) as prior_real_gdp_billions
    from annual
)
select
    calendar_year,
    avg_fed_funds_rate_pct,
    avg_10y_treasury_yield_pct,
    avg_unemployment_rate_pct,
    avg_cpi_index,
    avg_real_gdp_billions,
    case when prior_year = calendar_year - 1 and prior_cpi_index > 0
        then avg_cpi_index / prior_cpi_index - 1 end as inflation_yoy,
    case when prior_year = calendar_year - 1 and prior_real_gdp_billions > 0
        then avg_real_gdp_billions / prior_real_gdp_billions - 1 end as real_gdp_growth_yoy
from with_lags
