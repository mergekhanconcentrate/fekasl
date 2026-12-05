{{ config(materialized='view') }}

select
    fact_id,
    cik,
    company_name,
    taxonomy,
    tag,
    metric_name,
    statement,
    metric_type,
    priority,
    unit,
    start_date,
    end_date,
    fiscal_year,
    fiscal_period,
    form,
    filed_date,
    accession_number,
    frame,
    value::numeric(28, 6) as value,
    source_url,
    ingested_at
from {{ source('sec_raw', 'sec_facts') }}
where value is not null
