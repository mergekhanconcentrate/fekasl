-- This mart is annual. A row must have a company, fiscal year and period end.
select *
from {{ ref('mart_company_performance') }}
where cik is null
   or fiscal_year is null
   or period_end is null
