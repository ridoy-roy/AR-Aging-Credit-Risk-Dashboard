# Optional: use editable local CSV files instead of the embedded data snapshot.
# Run with Power BI Desktop closed.
param([string]$DataFolder = $PSScriptRoot)
$ErrorActionPreference = 'Stop'
$folder = (Resolve-Path -LiteralPath $DataFolder).Path
$tables = Join-Path $PSScriptRoot 'AR Aging and Credit Risk.SemanticModel\definition\tables'
$names = @('dim_customer','dim_calendar','fact_invoice','fact_credit_note','fact_payment')
$utf8 = New-Object System.Text.UTF8Encoding($false)
$pending = @{}
foreach ($name in $names) {
    $csv = Join-Path $folder "$name.csv"
    if (-not (Test-Path -LiteralPath $csv -PathType Leaf)) { throw "Missing $csv" }
    $file = Join-Path $tables "$name.tmdl"
    $old = [System.IO.File]::ReadAllText($file)
    $mPath = $csv.Replace('"','""')
    $pattern = '(?ms)^([\t ]*)// BEGIN EMBEDDED CSV SNAPSHOT\r?\n.*?^[\t ]*// END EMBEDDED CSV SNAPSHOT'
    if ([regex]::Matches($old,$pattern).Count -eq 1) {
        $new = [regex]::Replace($old,$pattern,[System.Text.RegularExpressions.MatchEvaluator]{param($m) $m.Groups[1].Value + 'Snapshot = File.Contents("' + $mPath + '"),'})
    } else {
        $pathPattern = 'File\.Contents\("(?:[^"]|"")*"\)'
        if ([regex]::Matches($old,$pathPattern).Count -ne 1) { throw "Unexpected source in $file" }
        $new = [regex]::Replace($old,$pathPattern,[System.Text.RegularExpressions.MatchEvaluator]{param($m) 'File.Contents("' + $mPath + '")'})
    }
    $pending[$file] = $new
}
foreach ($file in $pending.Keys) { [System.IO.File]::WriteAllText($file,$pending[$file],$utf8) }
Write-Host "Updated five CSV sources. Open PBIP and refresh."
