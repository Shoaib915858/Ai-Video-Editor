<#
.SYNOPSIS
    Cleanly resets Shorts, Long, or the entire project environment in one command.
.EXAMPLE
    .\reset_project.ps1                  # Clears shorts/input, shorts/output, long/input, long/output, work
    .\reset_project.ps1 -Target shorts   # Clears only shorts/input, shorts/output, and work
    .\reset_project.ps1 -Target long     # Clears only long/input, long/output, and work
    .\reset_project.ps1 -All             # Wipes all media, references, .venv, node_modules, package*.json
#>
param(
    [ValidateSet("both", "shorts", "long")]
    [string]$Target = "both",
    [switch]$All
)

$ErrorActionPreference = "SilentlyContinue"
$root = $PSScriptRoot

function Clear-DirContents($relPath) {
    $path = Join-Path $root $relPath
    if (Test-Path $path) {
        Get-ChildItem -Path $path -Force | Remove-Item -Recurse -Force
        Write-Host "Cleared: $relPath" -ForegroundColor Yellow
    }
}

Clear-DirContents "work"

if ($Target -eq "shorts" -or $Target -eq "both" -or $All) {
    Clear-DirContents "shorts\input"
    Clear-DirContents "shorts\output"
}
if ($Target -eq "long" -or $Target -eq "both" -or $All) {
    Clear-DirContents "long\input"
    Clear-DirContents "long\output"
}

if ($All) {
    Clear-DirContents "shorts\reference"
    Clear-DirContents "long\reference"
    Clear-DirContents "assets"
    foreach ($item in @(".venv", "node_modules", "package.json", "package-lock.json")) {
        $p = Join-Path $root $item
        if (Test-Path $p) {
            Remove-Item -Path $p -Recurse -Force
            Write-Host "Removed: $item" -ForegroundColor Red
        }
    }
    Write-Host "`nFull project environment wiped! (Delete the 'video editor' folder to remove remaining docs/scripts.)" -ForegroundColor Green
} else {
    Write-Host "`nCleanup complete ($Target)! Style sheets, reference folders, RULES.md, and tools are intact." -ForegroundColor Green
}
