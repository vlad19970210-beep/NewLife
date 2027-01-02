param([string]$phase)
$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path
$sdk = Join-Path $env:RUNNER_TEMP 'renpy-8.6.2-sdk'
$archive = Join-Path $env:RUNNER_TEMP 'sdk.zip'
if ($phase -eq 'sdk') {
    curl.exe --max-time 90 --retry 1 -fsSL 'https://github.com/renpy/renpy/releases/download/8.6.2.26112614/renpy-8.6.2-sdk.zip' -o $archive
    if ((Get-FileHash $archive).Hash -ne 'a740bb9c3268ebf9d78ea5f121c63ea6bcdfd7bd4ff6e5b139b8a8dbc56b6e97') { throw 'SDK checksum mismatch' }
    7z.exe x -y -bso0 "-o$env:RUNNER_TEMP" $archive
    if ($LASTEXITCODE) { throw 'SDK extraction failed' }
    exit 0
}
$env:RENPY_DISABLE_SOUND='1'
$env:SDL_AUDIODRIVER='dummy'
$env:RENPY_RENDERER='angle2'
$python = "$sdk/lib/py3-windows-x86_64/python.exe"
if ($phase -eq 'package') {
    Move-Item qa "$env:RUNNER_TEMP/qa"
    & $python "$sdk/renpy.py" $root lint
    if ($LASTEXITCODE) { throw 'lint failed' }
    & $python "$sdk/renpy.py" "$sdk/launcher" distribute $root --package win --destination "$env:RUNNER_TEMP/dist"
    if ($LASTEXITCODE) { throw 'distribution failed' }
    Move-Item "$env:RUNNER_TEMP/qa" qa
    exit 0
}
$zip = Get-Item "$env:RUNNER_TEMP/dist/*-win.zip"
7z.exe x -y -bso0 "-o$env:RUNNER_TEMP/test-$phase" $zip.FullName
$game = Join-Path "$env:RUNNER_TEMP/test-$phase" $zip.BaseName
$suite = if ($phase -eq "arthur") { "arthur46" } elseif ($phase -eq "closet") { "closet451" } elseif ($phase -eq "market") { "market45" } elseif ($phase -eq "library") { "library44" } elseif ($phase -eq "pavlovsk") { "pavlovsk43" } elseif ($phase -eq "transport") { "transport42" } elseif ($phase -eq "locations") { "locations41" } elseif ($phase -eq "auto") { "auto40" } elseif ($phase -eq "estate") { "estate39" } elseif ($phase -eq "reading") { "reading38" } elseif ($phase -eq "pack") { "pack37" } elseif ($phase -eq "phone") { "phone36" } elseif ($phase -eq "utilities") { "utilities35" } elseif ($phase -eq "training") { "training34" } elseif ($phase -eq "equipment") { "equipment33" } elseif ($phase -eq "sewing") { "sewing32" } elseif ($phase -eq "meals") { "meals31" } elseif ($phase -eq "items") { "items301" } elseif ($phase -eq "inventory") { "inventory30" } elseif ($phase -eq "jobs") { "jobs29" } elseif ($phase -eq "campus") { "campus28" } elseif ($phase -eq "university") { "university27" } elseif ($phase -eq "skills") { "skills26" } else { "relationships" }
Copy-Item "qa/$suite.rpy" "$game/game/testcases.rpy"
Push-Location $game
$p = Start-Process .\NewLife.exe -ArgumentList @('.', 'test', '--overwrite-screenshots') -PassThru
if (!$p.WaitForExit(90000)) {
    Get-Content log.txt -Tail 30 -ErrorAction SilentlyContinue
    Get-Content traceback.txt -ErrorAction SilentlyContinue
    throw 'Game timeout'
}
$passed = if ($phase -eq "arthur") { Test-Path tests/screenshots/arthur_complete.png } elseif ($phase -eq "closet") { Test-Path tests/screenshots/closet_complete.png } elseif ($phase -eq "market") { Test-Path tests/screenshots/market_complete.png } elseif ($phase -eq "library") { Test-Path tests/screenshots/library_complete.png } elseif ($phase -eq "pavlovsk") { Test-Path tests/screenshots/pavlovsk_complete.png } elseif ($phase -eq "transport") { Test-Path tests/screenshots/transport_complete.png } elseif ($phase -eq "locations") { Test-Path tests/screenshots/locations_complete.png } elseif ($phase -eq "auto") { Test-Path tests/screenshots/auto_complete.png } elseif ($phase -eq "estate") { Test-Path tests/screenshots/estate_complete.png } elseif ($phase -eq "reading") { Test-Path tests/screenshots/reading_complete.png } elseif ($phase -eq "pack") { Test-Path tests/screenshots/pack_complete.png } elseif ($phase -eq "phone") { Test-Path tests/screenshots/phone_complete.png } elseif ($phase -eq "utilities") { Test-Path tests/screenshots/utilities_complete.png } elseif ($phase -eq "training") { Test-Path tests/screenshots/training_complete.png } elseif ($phase -eq "equipment") { Test-Path tests/screenshots/equipment_complete.png } elseif ($phase -eq "sewing") { Test-Path tests/screenshots/sewing_complete.png } elseif ($phase -eq "meals") { Test-Path tests/screenshots/meals_complete.png } elseif ($phase -eq "items") { Test-Path tests/screenshots/items_complete.png } elseif ($phase -eq "inventory") { Test-Path tests/screenshots/inventory_complete.png } elseif ($phase -eq "jobs") { Test-Path tests/screenshots/jobs_complete.png } elseif ($phase -eq "campus") { Test-Path tests/screenshots/campus_complete.png } elseif ($phase -eq "university") {
    Test-Path tests/screenshots/university_complete.png
} elseif ($phase -eq "skills") {
    Test-Path tests/screenshots/skills_complete.png
} else {
    (Test-Path tests/screenshots/shared.png) -and (Test-Path tests/screenshots/complete.png)
}
if ($p.ExitCode -or !$passed) {
    Get-Content log.txt -Tail 35 -ErrorAction SilentlyContinue
    Get-ChildItem tests/screenshots -ErrorAction SilentlyContinue
    if (Test-Path traceback.txt) { Get-Content traceback.txt }
    throw "Windows gameplay failed, exit $($p.ExitCode)"
}
Pop-Location
