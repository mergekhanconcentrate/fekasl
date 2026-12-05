$ErrorActionPreference = "Stop"

# Load key=value pairs from .env into the current PowerShell process.
if (Test-Path ".env") {
    Get-Content ".env" | ForEach-Object {
        $line = $_.Trim()
        if ($line -and -not $line.StartsWith("#") -and $line.Contains("=")) {
            $parts = $line.Split("=", 2)
            $key = $parts[0].Trim()
            $value = $parts[1].Trim()
            $isSingleQuoted = $value.StartsWith("'") -and $value.EndsWith("'")
            $isDoubleQuoted = $value.StartsWith('"') -and $value.EndsWith('"')
            if ($value.Length -ge 2 -and ($isSingleQuoted -or $isDoubleQuoted)) {
                $value = $value.Substring(1, $value.Length - 2)
            }
            [Environment]::SetEnvironmentVariable($key, $value, "Process")
        }
    }
}

$requiredEnvironmentVariables = @(
    "DATABASE_URL",
    "SEC_USER_AGENT",
    "DBT_HOST",
    "DBT_USER",
    "DBT_PASSWORD",
    "DBT_DBNAME",
    "GOOGLE_SERVICE_ACCOUNT_JSON",
    "GOOGLE_SHEET_ID"
)
foreach ($name in $requiredEnvironmentVariables) {
    if ([string]::IsNullOrWhiteSpace(
        [Environment]::GetEnvironmentVariable($name, "Process")
    )) {
        throw "Required environment variable '$name' is not set."
    }
}

function Assert-CommandSuccess {
    param([string]$StepName)
    if ($LASTEXITCODE -ne 0) {
        throw "$StepName failed with exit code $LASTEXITCODE."
    }
}

python -m src.finsight.pipeline
Assert-CommandSuccess "SEC/FRED ingestion"

dbt deps --project-dir . --profiles-dir .
Assert-CommandSuccess "dbt deps"
dbt source freshness --project-dir . --profiles-dir .
Assert-CommandSuccess "dbt source freshness"
dbt build --project-dir . --profiles-dir .
Assert-CommandSuccess "dbt build"

python -m src.finsight.econometrics
Assert-CommandSuccess "Econometrics report"
python -m src.finsight.export_google_sheets
Assert-CommandSuccess "Google Sheets synchronization"
