# Danışman her gün yalnız "claude" yazsın (Windows, yalnız bu kullanıcı). Güvenlik ayarına dokunmaz: PATH'in başına küçük bir claude.cmd koyar.
# Kullanım: powershell -ExecutionPolicy Bypass -File araclar\tek-komut.ps1  [-Kontrol] [-Kaldir]
param([switch]$Kontrol, [switch]$Kaldir)
$beyin = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$dizin = Join-Path $env:USERPROFILE '.captain\bin'
$cmd = Join-Path $dizin 'claude.cmd'
if ($Kontrol) { if (Test-Path $cmd) { 'tek komut: var' } else { 'tek komut: yok' }; exit }
$eski = [Environment]::GetEnvironmentVariable('PATH', 'User')
$parca = @("$eski" -split ';' | Where-Object { $_ -and $_ -ne $dizin })
if ($Kaldir) {
  [Environment]::SetEnvironmentVariable('PATH', ($parca -join ';'), 'User')
  if (Test-Path $cmd) { Remove-Item $cmd }
  'tek komut kaldirildi'; exit
}
$exe = Join-Path $env:USERPROFILE '.local\bin\claude.exe'
if (-not (Test-Path $exe)) { "claude.exe bulunamadi: $exe"; exit 1 }
New-Item -ItemType Directory -Path $dizin -Force | Out-Null
$satir = @(
  '@echo off', 'setlocal', 'chcp 65001 >nul',
  'if "%~1"=="" goto beyin', 'if "%~1"=="-c" goto beyin', 'if "%~1"=="--continue" goto beyin', 'if "%~1"=="-r" goto beyin', 'if "%~1"=="--resume" goto beyin',
  "`"$exe`" %*", 'exit /b %errorlevel%',
  ':beyin', "cd /d `"$beyin`"", "`"$exe`" --chrome %*", 'exit /b %errorlevel%')
[IO.File]::WriteAllText($cmd, ($satir -join "`r`n") + "`r`n", (New-Object Text.UTF8Encoding $false))
[Environment]::SetEnvironmentVariable('PATH', ((@($dizin) + $parca) -join ';'), 'User')
'Hazir. Terminali kapatip ac; bundan sonra yalniz: claude'
