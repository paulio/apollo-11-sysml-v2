param(
    [string]$RepoRoot = "D:/apollo-11",
    [string]$PinnedVersion = "0.4.3-alpha"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Fail {
    param([string]$Message)
    Write-Error $Message
    exit 1
}

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    Fail "Python launcher 'py' was not found on PATH."
}

if (-not (Test-Path "scripts/syster_mcp_server.py")) {
    Fail "Missing scripts/syster_mcp_server.py"
}

$init = '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"health-check","version":"1.0"}}}'
$list = '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'
$call = '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"sysml_readiness_check","arguments":{}}}'
$shutdown = '{"jsonrpc":"2.0","id":4,"method":"shutdown","params":{}}'
$exit = '{"jsonrpc":"2.0","method":"exit","params":{}}'

$messages = @($init, $list, $call, $shutdown, $exit)
$raw = $messages | py -3 scripts/syster_mcp_server.py --repo-root $RepoRoot --allowed-path-prefix $RepoRoot --pinned-version $PinnedVersion

if ($LASTEXITCODE -ne 0) {
    Fail "MCP server process exited with code $LASTEXITCODE"
}

$lines = $raw -split "`r?`n" | Where-Object { -not [string]::IsNullOrWhiteSpace($_) }
$responses = @()
foreach ($line in $lines) {
    try {
        $responses += ($line | ConvertFrom-Json)
    }
    catch {
        # Ignore incidental stdout noise and only parse JSON-RPC lines.
    }
}

$initResp = $responses | Where-Object { $_.id -eq 1 } | Select-Object -First 1
$listResp = $responses | Where-Object { $_.id -eq 2 } | Select-Object -First 1
$callResp = $responses | Where-Object { $_.id -eq 3 } | Select-Object -First 1

if ($null -eq $initResp -or $null -eq $initResp.result) {
    Fail "No valid initialize response"
}

if ($null -eq $listResp -or $null -eq $listResp.result) {
    Fail "No valid tools/list response"
}

if ($null -eq $callResp -or $null -eq $callResp.result -or $null -eq $callResp.result.content) {
    Fail "No valid tools/call readiness response"
}

$toolNames = @($listResp.result.tools | ForEach-Object { $_.name })
$requiredTools = @(
    "sysml_readiness_check",
    "sysml_list_elements",
    "sysml_query_elements",
    "sysml_inspect_element"
)

$missing = @($requiredTools | Where-Object { $_ -notin $toolNames })
if ($missing.Count -gt 0) {
    Fail "Missing tools: $($missing -join ', ')"
}

$payloadText = $callResp.result.content[0].text
if ([string]::IsNullOrWhiteSpace($payloadText)) {
    Fail "Readiness payload text is empty"
}

try {
    $payload = $payloadText | ConvertFrom-Json
}
catch {
    Fail "Readiness payload is not valid JSON"
}

$matchPinned = [bool]$payload.syster.matchesPinned
$probeOk = [bool]$payload.modelReadProbe.ok

Write-Host "MCP health check: PASS"
Write-Host "Server: $($initResp.result.serverInfo.name) v$($initResp.result.serverInfo.version)"
Write-Host "Pinned version match: $matchPinned"
Write-Host "Model read probe: $probeOk"
Write-Host "Tools discovered: $($toolNames -join ', ')"

if (-not $matchPinned -or -not $probeOk) {
    Write-Host "Warning: server responded but readiness indicates degraded configuration."
    exit 2
}
