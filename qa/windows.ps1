param([string]$phase)
$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path
$sdk = Join-Path $env:RUNNER_TEMP 'renpy-8.6.2-sdk'
$archive = Join-Path $env:RUNNER_TEMP 'sdk.tar.bz2'
if ($phase -eq 'sdk') {
    curl.exe --max-time 90 --retry 1 -fsSL 'https://github.com/renpy/renpy/releases/download/8.6.2.26112614/renpy-8.6.2-sdk.tar.bz2' -o $archive
    if ((Get-FileHash $archive).Hash -ne '7a687929dc1db3672c92f2f2d950629ea0651dd72677d2e2fd1b59bfdbec7406') { throw 'SDK checksum mismatch' }
    tar -xf $archive -C $env:RUNNER_TEMP --exclude '*/py3-mac-universal/*' --exclude '*/py3-linux-x86_64/*'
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
    exit 0
}
$zip = Get-Item "$env:RUNNER_TEMP/dist/*-win.zip"
Expand-Archive $zip.FullName -DestinationPath "$env:RUNNER_TEMP/test"
$game = Join-Path "$env:RUNNER_TEMP/test" $zip.BaseName
Copy-Item "$env:RUNNER_TEMP/qa/relationships.rpy" "$game/game/testcases.rpy"
Push-Location $game
$p = Start-Process .\NewLife.exe -ArgumentList @('.', 'test', '--overwrite-screenshots') -PassThru
if (!$p.WaitForExit(90000)) {
    Get-Content log.txt -Tail 30 -ErrorAction SilentlyContinue
    Get-Content traceback.txt -ErrorAction SilentlyContinue
    throw 'Game timeout'
}
if ($p.ExitCode -or !(Test-Path tests/screenshots/shared.png) -or !(Test-Path tests/screenshots/complete.png)) {
    if (Test-Path traceback.txt) { Get-Content traceback.txt }
    throw "Windows gameplay failed, exit $($p.ExitCode)"
}
Pop-Location
