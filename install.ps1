$ErrorActionPreference = "Stop"
$target = Join-Path $env:USERPROFILE ".claude\skills\handback"
$base = "https://raw.githubusercontent.com/mianfahad4884/handback/main"
New-Item -ItemType Directory -Force -Path $target | Out-Null
Invoke-WebRequest -Uri "$base/SKILL.md" -OutFile (Join-Path $target "SKILL.md") -UseBasicParsing
Invoke-WebRequest -Uri "$base/validate_handoff.py" -OutFile (Join-Path $target "validate_handoff.py") -UseBasicParsing
Write-Host "Installed Handback to $target"
Write-Host "Say 'save handoff' in any Claude Code session."
