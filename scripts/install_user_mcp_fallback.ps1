param(
    [string]$PinnedVersion = "0.4.3-alpha",
    [switch]$Force
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Get-RepoRoot {
    $scriptDir = $PSScriptRoot
    if ([string]::IsNullOrWhiteSpace($scriptDir)) {
        $scriptDir = (Get-Location).Path
    }
    return (Resolve-Path (Join-Path $scriptDir ".." )).Path
}

function Get-UserMcpPaths {
    $appData = [Environment]::GetFolderPath("ApplicationData")
    return @(
        (Join-Path $appData "Code\User\mcp.json"),
        (Join-Path $appData "Code - Insiders\User\mcp.json")
    )
}

function Ensure-DirectoryForFile {
    param([Parameter(Mandatory = $true)][string]$FilePath)
    $dir = Split-Path -Parent $FilePath
    if (-not (Test-Path $dir)) {
        New-Item -Path $dir -ItemType Directory -Force | Out-Null
    }
}

function Read-JsonFile {
    param([Parameter(Mandatory = $true)][string]$FilePath)
    if (-not (Test-Path $FilePath)) {
        return @{}
    }

    $raw = Get-Content -Path $FilePath -Raw
    if ([string]::IsNullOrWhiteSpace($raw)) {
        return @{}
    }

    try {
        return ($raw | ConvertFrom-Json -Depth 100 -AsHashtable)
    }
    catch {
        throw "Failed to parse JSON at '$FilePath': $($_.Exception.Message)"
    }
}

function Write-JsonFile {
    param(
        [Parameter(Mandatory = $true)][string]$FilePath,
        [Parameter(Mandatory = $true)]$Data
    )
    $json = $Data | ConvertTo-Json -Depth 100
    Set-Content -Path $FilePath -Value $json -Encoding utf8
}

function Ensure-SysmlServer {
    param(
        [Parameter(Mandatory = $true)]$Config,
        [Parameter(Mandatory = $true)][string]$RepoRoot,
        [Parameter(Mandatory = $true)][string]$PinnedVersion
    )

    if (-not $Config.ContainsKey("servers") -or $null -eq $Config.servers) {
        $Config.servers = @{}
    }

    $Config.servers.sysml = @{
        type = "stdio"
        command = "py"
        args = @(
            "-3",
            "scripts/syster_mcp_server.py",
            "--repo-root",
            $RepoRoot,
            "--allowed-path-prefix",
            $RepoRoot,
            "--pinned-version",
            $PinnedVersion
        )
    }

    return $Config
}

function Backup-IfExists {
    param([Parameter(Mandatory = $true)][string]$FilePath)
    if (Test-Path $FilePath) {
        $timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
        $backupPath = "$FilePath.bak.$timestamp"
        Copy-Item -Path $FilePath -Destination $backupPath -Force
        return $backupPath
    }
    return $null
}

$repoRoot = Get-RepoRoot
$paths = Get-UserMcpPaths

Write-Host "Repo root: $repoRoot"

foreach ($mcpPath in $paths) {
    $profileName = if ($mcpPath -like "*Code - Insiders*") { "Code - Insiders" } else { "Code" }
    try {
        Ensure-DirectoryForFile -FilePath $mcpPath
        $existing = Read-JsonFile -FilePath $mcpPath

        if (-not $Force -and (Test-Path $mcpPath) -and $existing.ContainsKey("servers") -and $existing.servers.ContainsKey("sysml")) {
            Write-Host "[$profileName] Existing sysml server found, updating in place (use -Force to override silently)."
        }

        $backup = Backup-IfExists -FilePath $mcpPath
        $updated = Ensure-SysmlServer -Config $existing -RepoRoot $repoRoot -PinnedVersion $PinnedVersion
        Write-JsonFile -FilePath $mcpPath -Data $updated

        if ($null -ne $backup) {
            Write-Host "[$profileName] Updated: $mcpPath (backup: $backup)"
        }
        else {
            Write-Host "[$profileName] Created: $mcpPath"
        }
    }
    catch {
        Write-Host "[$profileName] Failed: $($_.Exception.Message)"
    }
}

Write-Host "Done. Restart MCP servers in VS Code: 'MCP: List Servers' -> sysml -> Restart."
