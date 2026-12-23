# ChatGPT'den art arda görsel indirirken Chrome'un çoklu indirme engelini kaldırır (Windows, yalnız bu kullanıcı).
# Kullanım: powershell -ExecutionPolicy Bypass -File araclar\indirme-izni.ps1  [-Kontrol]
param([switch]$Kontrol)
$yol = 'HKCU:\Software\Policies\Google\Chrome\AutomaticDownloadsAllowedForUrls'
if ($Kontrol) { if ((Get-ItemProperty $yol -ErrorAction SilentlyContinue).'1' -like '*chatgpt*') { 'izin: var' } else { 'izin: yok' }; exit }
New-Item -Path $yol -Force | Out-Null
$alanlar = 'https://chatgpt.com','[*.]chatgpt.com','[*.]openai.com','[*.]oaiusercontent.com','https://labs.google','[*.]labs.google','https://flow.google.com','[*.]flow.google.com','https://gemini.google.com','https://elevenlabs.io','[*.]elevenlabs.io'
for ($i = 0; $i -lt $alanlar.Count; $i++) { Set-ItemProperty -Path $yol -Name ($i + 1) -Value $alanlar[$i] }
"izin yazıldı. Chrome'u tamamen kapatıp aç ya da chrome://policy sayfasında 'Politikaları yeniden yükle'."
