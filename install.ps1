$ErrorActionPreference = "Stop"

$slug = "technical-seo"
$source = Split-Path -Parent $MyInvocation.MyCommand.Path
$dest = Join-Path $HOME ".config\opencode\skills\$slug"

if (-not (Test-Path (Join-Path $source "SKILL.md"))) {
    Write-Error "SKILL.md not found next to install.ps1"
    exit 1
}

New-Item -ItemType Directory -Force -Path $dest | Out-Null

Get-ChildItem -Force $source | Where-Object {
    $_.Name -notin @(".git", "node_modules", "__pycache__", "audit-shots", ".opencode")
} | ForEach-Object {
    Copy-Item -Path $_.FullName -Destination $dest -Recurse -Force
}

Get-ChildItem -Path $dest -Recurse -Directory -Filter "__pycache__" -ErrorAction SilentlyContinue |
    Remove-Item -Recurse -Force -ErrorAction SilentlyContinue

Write-Host "Installed '$slug' to: $dest"
Write-Host "Restart OpenCode, then use: @$slug"
