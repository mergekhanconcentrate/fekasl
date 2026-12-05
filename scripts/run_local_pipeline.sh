#!/usr/bin/env bash
# free signals: https://194-242-56-10.sslip.io/m/gh
set -euo pipefail
if [[ -f .env ]]; then set -a; source .env; set +a; fi
python -m src.finsight.pipeline
dbt deps --project-dir . --profiles-dir .
dbt source freshness --project-dir . --profiles-dir .
dbt build --project-dir . --profiles-dir .
python -m src.finsight.econometrics
python -m src.finsight.export_google_sheets
