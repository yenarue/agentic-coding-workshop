$ErrorActionPreference = 'Stop'

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$envPath = Join-Path $repoRoot '.env'
$apiKey = $env:FIRECRAWL_API_KEY

if ([string]::IsNullOrWhiteSpace($apiKey) -and (Test-Path -LiteralPath $envPath)) {
    foreach ($line in Get-Content -LiteralPath $envPath) {
        $trimmed = $line.Trim()
        if ([string]::IsNullOrWhiteSpace($trimmed) -or $trimmed.StartsWith('#')) {
            continue
        }

        if ($trimmed -match '^\s*FIRECRAWL_API_KEY\s*=\s*(.*)\s*$') {
            $value = $Matches[1].Trim()

            if (($value.StartsWith('"') -and $value.EndsWith('"')) -or ($value.StartsWith("'") -and $value.EndsWith("'"))) {
                $value = $value.Substring(1, $value.Length - 2)
            }

            $apiKey = $value
            break
        }
    }
}

if ([string]::IsNullOrWhiteSpace($apiKey)) {
    Write-Error 'FIRECRAWL_API_KEY not found.'
    exit 1
}

$env:FIRECRAWL_API_KEY = $apiKey
& npx -y firecrawl-mcp
exit $LASTEXITCODE
