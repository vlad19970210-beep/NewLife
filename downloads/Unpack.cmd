@echo off
setlocal
pushd "%~dp0" || exit /b 1
echo Checking NewLife 0.17.1...
powershell.exe -NoProfile -Command "$ErrorActionPreference='Stop'; $out=Join-Path $PWD 'NewLife-0.17.1-win.zip'; $dir=Join-Path $PWD 'NewLife-0.17.1-win'; if (Test-Path -LiteralPath $dir) {throw 'The game folder already exists. Please use a new directory.'}; if (!(Test-Path -LiteralPath $out)) { $tmp=Join-Path $PWD ([guid]::NewGuid().ToString()+'.tmp'); try { $dest=[IO.File]::Open($tmp,'CreateNew','Write'); try { foreach($i in 1..13) { $src=[IO.File]::OpenRead(('{0}.{1:D3}' -f $out,$i)); try {$src.CopyTo($dest)} finally {$src.Dispose()} } } finally {$dest.Dispose()}; if ((Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash -ne '766ad4983587a4c13012d58640e168df062c9821a3340de698c496401f9afb71') {throw 'Invalid download'}; [IO.File]::Move($tmp,$out) } finally { if (Test-Path -LiteralPath $tmp) {Remove-Item -LiteralPath $tmp} } }; if ((Get-FileHash -LiteralPath $out -Algorithm SHA256).Hash -ne '766ad4983587a4c13012d58640e168df062c9821a3340de698c496401f9afb71') {throw 'Invalid archive'}; Expand-Archive -LiteralPath $out -DestinationPath $PWD; Write-Host 'Ready. Open NewLife-0.17.1-win and run NewLife.exe.'"
if errorlevel 1 echo Extraction failed. Check all 13 files and use a new folder.
popd
pause
