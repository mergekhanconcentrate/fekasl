{{ config(materialized='view') }}

select
    cik,
    ticker,
    display_name as company_name,
    sec_entity_name,
    source_url,
    updated_at
from {{ source('sec_raw', 'companies') }}
