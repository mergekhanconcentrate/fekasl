-- A company should have no more than one curated annual observation per fiscal year.
select cik, fiscal_year, count(*) as row_count
from {{ ref('mart_company_performance') }}
group by cik, fiscal_year
having count(*) > 1
