#!/bin/bash
# ChatGPT'den art arda görsel indirirken Chrome'un "birden fazla dosya indirme" engelini kaldırır.
# Yalnız ChatGPT alan adlarına izin verir. Bir kez çalıştırılır; Chrome yeniden açılınca geçerli olur.
# Kullanım: bash araclar/indirme-izni.sh        → izni yazar
#           bash araclar/indirme-izni.sh --kontrol → yazılı mı bakar
set -e
ALANLAR=('https://chatgpt.com' '[*.]chatgpt.com' '[*.]openai.com' '[*.]oaiusercontent.com')
if [[ "$1" == "--kontrol" ]]; then
  defaults read com.google.Chrome AutomaticDownloadsAllowedForUrls 2>/dev/null | grep -q chatgpt && echo "izin: var" || echo "izin: yok"
  exit 0
fi
defaults write com.google.Chrome AutomaticDownloadsAllowedForUrls -array "${ALANLAR[@]}"
defaults read com.google.Chrome AutomaticDownloadsAllowedForUrls | grep -q chatgpt && echo "izin yazıldı. Chrome'u tamamen kapatıp aç (Cmd+Q) ya da chrome://policy sayfasında 'Politikaları yeniden yükle'."
