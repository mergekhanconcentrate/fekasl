{{ config(materialized='table') }}

with annual_facts as (
    select
        f.*,
        case
            when metric_type = 'duration'
                then (end_date - start_date)
            else null
        end as duration_days
    from {{ ref('stg_sec_facts') }} f
    where form in ('10-K', '10-K/A')
      and fiscal_period = 'FY'
      and fiscal_year is not null
      and end_date is not null
),
valid_periods as (
    select *
    from annual_facts
    where (metric_type = 'duration' and start_date is not null and duration_days between 330 and 400)
       or (metric_type = 'instant' and start_date is null)
),
ranked as (
    select
        *,
        row_number() over (
            partition by cik, fiscal_year, metric_name, unit
            order by priority asc, filed_date desc nulls last, end_date desc, accession_number desc nulls last
        ) as record_rank
    from valid_periods
)
select
    fact_id,
    cik,
    company_name,
    metric_name,
    statement,
    metric_type,
    unit,
    fiscal_year,
    start_date,
    end_date,
    filed_date,
    accession_number,
    value,
    source_url
from ranked
where record_rank = 1
