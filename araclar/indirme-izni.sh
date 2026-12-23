#!/bin/bash
# ChatGPT, Google Flow ve Gemini'den art arda dosya indirirken Chrome'un "birden fazla dosya indirme" engelini kaldırır.
# Yalnız bu üç aracın alan adlarına izin verir. Bir kez çalıştırılır; Chrome yeniden açılınca geçerli olur.
# Kullanım: bash araclar/indirme-izni.sh        → izni yazar
#           bash araclar/indirme-izni.sh --kontrol → yazılı mı bakar
set -e
ALANLAR=('https://chatgpt.com' '[*.]chatgpt.com' '[*.]openai.com' '[*.]oaiusercontent.com' 'https://labs.google' '[*.]labs.google' 'https://flow.google.com' '[*.]flow.google.com' 'https://gemini.google.com' 'https://elevenlabs.io' '[*.]elevenlabs.io')
if [[ "$1" == "--kontrol" ]]; then
  L=$(defaults read com.google.Chrome AutomaticDownloadsAllowedForUrls 2>/dev/null || true)  # hiç yazılmamışsa defaults hata verir
  for a in chatgpt.com flow.google.com gemini.google.com elevenlabs.io; do echo "$L" | grep -q "$a" && echo "$a: izin var" || echo "$a: izin yok"; done
  exit 0
fi
Q=(); for a in "${ALANLAR[@]}"; do Q+=("\"$a\""); done  # defaults [*.] ile başlayanı tırnaksız okuyamıyor
defaults write com.google.Chrome AutomaticDownloadsAllowedForUrls -array "${Q[@]}"
defaults read com.google.Chrome AutomaticDownloadsAllowedForUrls | grep -q chatgpt && echo "izin yazıldı. Chrome'u tamamen kapatıp aç (Cmd+Q) ya da chrome://policy sayfasında 'Politikaları yeniden yükle'."
