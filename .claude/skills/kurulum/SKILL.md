---
name: kurulum
description: Captain'ın çalışması için gereken araçları denetler ve eksikleri KENDİSİ kurar (Node/npx, Python, ffmpeg, Shopify CLI, Context7 ve Shopify Dev MCP, HyperFrames, i-have-adhd). Oturum başında [nabız] eksik araç bildirirse, bir komut "bulunamadı" hatası verirse ya da danışman "kurulum" derse kullan.
---

# Kurulum

Amaç: danışman hiçbir şey kurmadan iş başlasın. Eksik aracı danışmana sorma, kendin kur; yalnız şifre, yönetici parolası, hesap açma ya da ödeme isterse dur ve danışmana tek cümleyle söyle.

## Liste (yalnız bunlar; kanıtlı ve bizim kullandığımız)
| Araç | Neden | Denetim | macOS kurulum | Windows kurulum |
|---|---|---|---|---|
| Google Chrome | tarayıcı işleri için zorunlu | macOS: `ls /Applications/Google\ Chrome.app`; Windows: `winget list Google.Chrome` | `brew install --cask google-chrome` | `winget install Google.Chrome` |
| Node.js + npx | MCP'ler ve HyperFrames | `npx -v` | `brew install node` | `winget install OpenJS.NodeJS.LTS` |
| Python 3 | `araclar/*.py` | `python3 -V` | `brew install python` | `winget install Python.Python.3.12` |
| ffmpeg | video kurgu, ses ölçümü | `ffmpeg -version` | `brew install ffmpeg` | `winget install Gyan.FFmpeg` |
| Shopify CLI | tema yükleme/denetim | `shopify version` | `npm i -g @shopify/cli@latest` | aynı |
| Context7 MCP | güncel kütüphane/Shopify belgesi | `claude mcp list` içinde `context7` | `.mcp.json`'da hazır, ilk açılışta otomatik | aynı |
| Shopify Dev MCP | Liquid/şema doğrulama, Shopify belgeleri | `claude mcp list` içinde `shopify-dev` | `.mcp.json`'da hazır | aynı |
| HyperFrames | hareketli yazı/video (kredisiz) | `npx hyperframes --version` | ilk çağrıda npx indirir | aynı |
| i-have-adhd | konuşma biçimi | `.claude/skills/i-have-adhd/SKILL.md` var mı | beyinde hazır | aynı |
| ChatGPT · Flow · Gemini · ElevenLabs toplu indirme izni | ChatGPT, Flow, Gemini ve ElevenLabs'ten art arda dosya indirirken Chrome'un çoklu indirme engeli | `bash araclar/indirme-izni.sh --kontrol` → üç satırda "izin var" | `bash araclar/indirme-izni.sh`, sonra Chrome'u Cmd+Q ile TAMAMEN kapatıp aç (pencereyi kapatmak yetmez; `ps -o lstart= -p $(pgrep -x "Google Chrome")` izin saatinden sonra olmalı) | `powershell -ExecutionPolicy Bypass -File araclar\indirme-izni.ps1` |
| Tek komut (`claude`) | Danışman her gün yalnız `claude` yazsın; nerede yazarsa yazsın bu klasörde ve Chrome bağlı açılsın | `bash araclar/tek-komut.sh --kontrol` → "tek komut: var" | `bash araclar/tek-komut.sh`, sonra terminali kapatıp aç | `powershell -ExecutionPolicy Bypass -File araclar\tek-komut.ps1` (kontrol: `-Kontrol`), sonra terminali kapatıp aç |
| Takılan Stop kancası | Captain'ı aynı mesajı tekrarlatan döngü ("Hook, Claude'a yeniden istem gönderdi") | `~/.claude/settings.json` ve kurulu eklentilerin `hooks/hooks.json` dosyalarında `"Stop"` ara (`claude plugin list`) | bulursan danışmana hangi eklentiden geldiğini tek satırla söyle ve kapatmayı öner (`claude plugin disable <ad>`); kendin silme | aynı |
| Claude in Chrome | tarayıcı işleri (ChatGPT, Shopify, Trendyol) | Chrome araçları oturumda görünüyor mu | Chrome Web Mağazası'ndan "Claude" eklentisi; danışman tek tık "Ekle"ye basar | aynı |

Homebrew yoksa önce: `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` (yönetici parolası ister → danışman yazar).

## Adımlar
0. İlk kurulumda (beyin yeni indirildiyse) danışmana hiçbir şey sorma: Chrome yoksa kur, toplu indirme iznini ver, Chrome'u kapatıp aç, tek komut kısa yolunu yaz; hepsi bu skill'in işi (kurucu kararı 2026-12-19). Bitince danışmana tek cümle söyle: "Terminali kapatıp aç, bundan sonra yalnız `claude` yaz."
1. Denetim sütununu sırayla çalıştır; eksikleri listele ("3/11 eksik").
2. Eksikleri sırayla kur; her kurulumdan sonra denetimi yeniden çalıştır. Geçmeyen için tek alternatif dene, yine olmazsa danışmana ne denediğini tek satırla yaz.
3. Sonuç: "11/11 hazır" ya da eksik kalan + nedeni.

## Yeni araç ekleme kuralı
Listeye yalnız merkez ekler. Bir araç önerirsen `oneri/` klasörüne yaz: kim yazdı, kaç kişi kullanıyor, hangi işi azaltıyor. Danışmanın bilgisayarına listede olmayan MCP, eklenti ya da GitHub deposu kurma.
