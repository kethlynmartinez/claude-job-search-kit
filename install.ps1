# Installs the kit's agents, skills and templates.
# Usage:  ./install.ps1 -Lang en|pt-BR [-Workspace "C:\path\to\workspace"] [-Scope user|project]
param(
  [ValidateSet('en','pt-BR')][string]$Lang = 'en',
  [string]$Workspace = (Get-Location).Path,
  [ValidateSet('user','project')][string]$Scope = 'user'
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$src = Join-Path $root $Lang

if ($Scope -eq 'user') { $claude = Join-Path $HOME '.claude' } else { $claude = Join-Path $Workspace '.claude' }
$agents = Join-Path $claude 'agents'
$skills = Join-Path $claude 'skills'
New-Item -ItemType Directory -Force $agents, $skills | Out-Null

# Agents (single .md files). Existing files are kept unless you answer yes.
Get-ChildItem (Join-Path $src 'agents') -Filter *.md | ForEach-Object {
  $dest = Join-Path $agents $_.Name
  if ((Test-Path $dest) -and -not ((Read-Host "$($_.Name) already exists in $agents. Overwrite? (y/N)") -match '^[yYsS]')) { Write-Host "kept  $dest"; return }
  Copy-Item $_.FullName $dest -Force; Write-Host "agent $dest"
}

# Skills (folders with SKILL.md)
Get-ChildItem (Join-Path $src 'skills') -Directory | ForEach-Object {
  $dest = Join-Path $skills $_.Name
  if ((Test-Path $dest) -and -not ((Read-Host "$($_.Name) already exists in $skills. Overwrite? (y/N)") -match '^[yYsS]')) { Write-Host "kept  $dest"; return }
  Copy-Item $_.FullName $dest -Recurse -Force; Write-Host "skill $dest"
}

# Templates: never overwrite the user's data
$jobSearch = Join-Path $Workspace 'job-search'
if (Test-Path $jobSearch) {
  Write-Host "job-search/ already exists in $Workspace. Templates NOT copied (your data is safe)."
} else {
  New-Item -ItemType Directory -Force $Workspace | Out-Null
  Copy-Item (Join-Path $src 'templates\job-search') $jobSearch -Recurse
  Write-Host "templates -> $jobSearch"
}

$scripts = Join-Path $Workspace 'scripts'
New-Item -ItemType Directory -Force $scripts | Out-Null
Get-ChildItem (Join-Path $root 'scripts') -Filter *.py | ForEach-Object { Copy-Item $_.FullName $scripts -Force }

Write-Host "`nDone. Next: open Claude Code in $Workspace and fill job-search/profile/PROFILE.md and job-search/RULES.md."
