$ErrorActionPreference = "Stop"
$target = Join-Path $env:USERPROFILE ".claude\skills\handback"
New-Item -ItemType Directory -Force -Path $target | Out-Null
Copy-Item -Path (Join-Path $PSScriptRoot "SKILL.md") -Destination (Join-Path $target "SKILL.md") -Force
Copy-Item -Path (Join-Path $PSScriptRoot "validate_handoff.py") -Destination (Join-Path $target "validate_handoff.py") -Force
Write-Host "Installed Handback to $target"
Write-Host "Say 'save handoff' in any Claude Code session."