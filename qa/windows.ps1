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
7z.exe x -y -bso0 "-o$env:RUNNER_TEMP/test" $zip.FullName
$game = Join-Path "$env:RUNNER_TEMP/test" $zip.BaseName
foreach ($suite in @('relationships','districts','creator22','physiology221','wellness25')) {
    $target = Join-Path $game "game/testcases.rpy"
    Remove-Item "${target}c" -ErrorAction SilentlyContinue
    Copy-Item "qa/$suite.rpy" $target -Force
    Push-Location $game
    $p = Start-Process .\NewLife.exe -ArgumentList @('.', 'test', '--overwrite-screenshots') -PassThru
    if (!$p.WaitForExit(90000)) {
        Get-Content log.txt -Tail 30 -ErrorAction SilentlyContinue
        throw "Timeout for $suite"
    }
    $marker = if ($suite -eq 'relationships') { 'complete' } elseif ($suite -eq 'districts') { 'district_complete' } elseif ($suite -eq 'creator22') { 'creator_complete' } elseif ($suite -eq 'physiology221') { 'physiology_complete' } else { 'wellness_complete' }
    if ($p.ExitCode -or !(Test-Path "tests/screenshots/$marker.png")) {
        Get-Content log.txt -Tail 35 -ErrorAction SilentlyContinue
        Get-Content traceback.txt -ErrorAction SilentlyContinue
        throw "$suite failed, exit $($p.ExitCode)"
    }
    Write-Output "Passed $suite"
    Pop-Location
}
