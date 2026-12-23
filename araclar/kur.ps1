# Captain'ın kullandığı programları kurar (Windows). Kurulu olanı atlar; yeniden çalıştırmak güvenlidir.
# Chrome ayarına yalnız "evet" denirse dokunur. Hesap ya da ödeme istemez; Windows kurulum için izin penceresi açabilir.
# Kullanım: powershell -ExecutionPolicy Bypass -File araclar\kur.ps1 [-Kontrol] [-ChromeIzni evet|hayir] [-TekKomut evet|hayir]
#   -Kontrol    hiçbir şey kurmaz, yalnız durumu yazar (eksik varsa çıkış kodu 1)
param([switch]$Kontrol, [string]$ChromeIzni = '', [string]$TekKomut = '')
try { [Console]::OutputEncoding = [Text.Encoding]::UTF8 } catch { }
$script:eksik = 0

function PathYenile {
  $yeni = @([Environment]::GetEnvironmentVariable('PATH', 'Machine'), [Environment]::GetEnvironmentVariable('PATH', 'User')) -join ';'
  $env:PATH = (("$env:PATH;$yeni" -split ';') | Where-Object { $_ } | Select-Object -Unique) -join ';'
}
function Calisiyor($komut) {
  # Windows'un python.exe kısayolu Python kurulu değilken de vardır; bu yüzden gerçekten çalıştırılır
  if (-not (Get-Command $komut[0] -ErrorAction SilentlyContinue)) { return $false }
  try { & $komut[0] $komut[1] *> $null; return ($LASTEXITCODE -eq 0) } catch { return $false }
}
function ChromeVar {
  foreach ($k in $env:ProgramFiles, ${env:ProgramFiles(x86)}, $env:LOCALAPPDATA) {
    if ($k -and (Test-Path (Join-Path $k 'Google\Chrome\Application\chrome.exe'))) { return $true }
  }
  return $false
}
function WingetKur($id) { winget install --id $id -e --source winget --accept-source-agreements --accept-package-agreements --disable-interactivity | Out-Host }
function Bak($ad, [scriptblock]$denetim, $arac, [scriptblock]$kurma) {
  if (& $denetim) { "[var]     $ad"; return }
  if ($Kontrol) { "[eksik]   $ad"; $script:eksik = 1; return }
  if (-not (Get-Command $arac -ErrorAction SilentlyContinue)) { "[eksik]   ${ad}: önce $arac gerekli"; $script:eksik = 1; return }
  "[kuruyor] $ad"
  & $kurma
  PathYenile
  if (& $denetim) { "[kuruldu] $ad" } else { "[eksik]   ${ad}: kurulamadı"; $script:eksik = 1 }
}
function Onay($cevap, $soru) {
  # Cevap verilmediyse ve soracak kişi yoksa hayır sayılır
  if (-not $cevap -and [Environment]::UserInteractive -and -not [Console]::IsInputRedirected) {
    try { $cevap = Read-Host "$soru (e/h)" } catch { $cevap = '' }
  }
  return ($cevap -in 'e', 'evet')
}

PathYenile
if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
  "[bilgi]   winget yok. Eksik program çıkarsa Microsoft Store'dan 'Uygulama Yükleyicisi'ni kurun."
}
Bak 'Git' { Calisiyor 'git', '--version' } 'winget' { WingetKur 'Git.Git' }
Bak 'Node.js' { Calisiyor 'npx.cmd', '-v' } 'winget' { WingetKur 'OpenJS.NodeJS.LTS' }
Bak 'Python 3' { (Calisiyor 'python', '-V') -or (Calisiyor 'python3', '-V') } 'winget' { WingetKur 'Python.Python.3.12' }
Bak 'ffmpeg' { Calisiyor 'ffmpeg', '-version' } 'winget' { WingetKur 'Gyan.FFmpeg' }
Bak 'Google Chrome' { ChromeVar } 'winget' { WingetKur 'Google.Chrome' }
Bak 'Shopify CLI' { Calisiyor 'shopify.cmd', 'version' } 'npm.cmd' { npm.cmd install -g '@shopify/cli@latest' | Out-Host }

if (-not $Kontrol) {
  $py = @('python', 'python3') | Where-Object { Calisiyor $_, '-V' } | Select-Object -First 1
  if ($py -and (Calisiyor 'npx.cmd', '-v')) {
    '[bilgi]   Yardımcı bağlantılar (Context7, Shopify Dev) indiriliyor; ilk seferde 5 dakikayı bulabilir'
    & $py (Join-Path $PSScriptRoot 'mcp-hazirla.py') | Out-Host
    if ($LASTEXITCODE) { $script:eksik = 1 }
  }
}

$izin = Join-Path $PSScriptRoot 'indirme-izni.ps1'
if ((& $izin -Kontrol) -match ': var') { '[var]     Chrome toplu indirme izni' }
elseif ($Kontrol) { '[eksik]   Chrome toplu indirme izni (isteğe bağlı)' }
elseif (Onay $ChromeIzni "Captain; ChatGPT, Flow, Gemini ve ElevenLabs'ten art arda dosya indirsin diye Chrome'a izin yazayım mı?") { & $izin }
else { '[atlandı] Chrome toplu indirme izni: onay verilmedi, Chrome ayarı değişmedi (-ChromeIzni evet)' }

# Tek komut kısa yolu yalnız klasör kurulumunda: eklentinin klasörü her sürümde değişir, kısa yol kırılırdı
if ((Test-Path (Join-Path $PSScriptRoot '..\.git')) -and ($PSScriptRoot -notlike '*\plugins\cache\*')) {
  $tek = Join-Path $PSScriptRoot 'tek-komut.ps1'
  if ((& $tek -Kontrol) -match ': var') { '[var]     tek komut (claude)' }
  elseif ($Kontrol) { '[eksik]   tek komut (isteğe bağlı)' }
  elseif (Onay $TekKomut "Terminalde yalnız 'claude' yazınca Captain açılsın mı?") { & $tek }
  else { '[atlandı] tek komut (-TekKomut evet)' }
}
if ($script:eksik) { 'Eksik kaldı; yukarıdaki [eksik] satırlarına bakın.' } else { 'Hazır.' }
exit $script:eksik
