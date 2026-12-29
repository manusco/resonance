# resonance.ps1 - System check for Resonance v2.5.48 (Windows)

# Update notices are opt-in. The check never applies an update and never blocks startup.
try {
    py (Join-Path $PSScriptRoot "resonance_update.py") notice check --quiet 2>$null
} catch {
    # Startup must not fail when the network or Python launcher is unavailable.
}

Write-Host "🔮 Resonance v2.5.48 - System Check"
Write-Host "========================================"

# Check Skills
$skillFiles = Get-ChildItem -Path ".agents\skills" -Filter "SKILL.md" -Recurse -ErrorAction SilentlyContinue
$skillCount = $skillFiles.Count
if ($skillCount -eq 0) {
    Write-Host "⚠️  No compiled skills found in .agents\skills\." -ForegroundColor Red
    Write-Host "   Run: py .forge\forge.py build --all"
    exit 1
}
Write-Host "✅ Skill library loaded ($skillCount skills active)" -ForegroundColor Green

# Verify slash commands are generated for this clone
$cmdFiles = Get-ChildItem -Path ".claude\skills" -Filter "SKILL.md" -Recurse -ErrorAction SilentlyContinue
if ($cmdFiles.Count -eq 0) {
    Write-Host "⚙️  Generating slash commands (first run)..."
    if (-not (Get-Command py -ErrorAction SilentlyContinue)) { exit 1 }
    py .forge\forge.py commands --host all | Out-Null
    if ($LASTEXITCODE -ne 0) { exit 1 }
}
Write-Host "Slash commands ready in Claude Code, Cursor, Codex, and opencode."
Write-Host "Try: /plan  /grill  /build  /debug  /design  /test  /review-pr  /ship"
Write-Host "Full command map: AGENTS.md"
