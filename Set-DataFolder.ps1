# Run with Power BI Desktop closed. Updates only the five CSV source paths.
param([string]$DataFolder = $PSScriptRoot)
$ErrorActionPreference = 'Stop'
$folder = (Resolve-Path -LiteralPath $DataFolder).Path
$tables = Join-Path $PSScriptRoot 'AR Aging and Credit Risk.SemanticModel\definition\tables'
$names = @('dim_customer','dim_calendar','fact_invoice','fact_credit_note','fact_payment')
foreach ($name in $names) {
    if (-not (Test-Path -LiteralPath (Join-Path $folder "$name.csv") -PathType Leaf)) { throw "Missing $name.csv in $folder" }
}
$utf8 = New-Object System.Text.UTF8Encoding($false)
foreach ($name in $names) {
    $modelFile = Join-Path $tables "$name.tmdl"
    $old = [System.IO.File]::ReadAllText($modelFile)
    $csvPath = (Join-Path $folder "$name.csv").Replace('"','""')
    $pattern = 'File\.Contents\("(?:[^"]|"")*"\)'
    if ([regex]::Matches($old,$pattern).Count -ne 1) { throw "Unexpected source expression in $modelFile" }
    $new = [regex]::Replace($old,$pattern,[System.Text.RegularExpressions.MatchEvaluator]{ param($m) 'File.Contents("' + $csvPath + '")' })
    [System.IO.File]::WriteAllText($modelFile,$new,$utf8)
}
Write-Host "Updated five CSV paths. Open the PBIP in Power BI Desktop and refresh."
