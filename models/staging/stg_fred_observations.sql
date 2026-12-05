{{ config(materialized='view') }}

select
    series_id,
    observation_date,
    extract(year from observation_date)::integer as calendar_year,
    value::numeric(24, 8) as value,
    source_url,
    fetched_at
from {{ source('sec_raw', 'fred_observations') }}
where value is not null
