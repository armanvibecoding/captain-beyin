---
name: kurulum
description: Captain'ın çalışması için gereken araçları denetler ve eksikleri KENDİSİ kurar (Node/npx, Python, ffmpeg, Shopify CLI, Context7 ve Shopify Dev MCP, HyperFrames, i-have-adhd). Oturum başında [nabız] eksik araç bildirirse, bir komut "bulunamadı" hatası verirse ya da danışman "kurulum" derse kullan.
---

<!-- beyin-koku -->
> **Beyin kökü:** `${CLAUDE_PLUGIN_ROOT}`
> - Yukarıda gerçek bir klasör yolu yazıyorsa Captain eklenti olarak kuruludur: `bilgi/`, `zevk/`, `araclar/`, `politikalar/`, `.claude/skills/` ile başlayan her yolun önüne o yolu ekle ve komutta tırnak içine al (`python3 "<beyin kökü>/araclar/banner.py"`). Okuduğun dosyaların içindeki yollar için de aynısı geçerli.
> - Dolar işaretiyle başlayan değişken adı yazıyorsa Captain klasör olarak kuruludur: yollar beyin klasörüne göredir, olduğu gibi kullan.
> - `musteri/` ve `oneri/` her zaman kullanıcının çalışma klasöründedir; beyin köküne yazma.
> - Windows'ta `python3` yoksa `python` kullan.
> - Eklenti kurulumunda önce `captain` becerisini oku (oturumda bir kez): değişmez kurallar oradadır.
<!-- /beyin-koku -->

# Kurulum

Amaç: danışman hiçbir şey kurmadan iş başlasın. Önce ne kuracağını tek cümleyle söyle, sonra eksikleri kendin kur. Şifre, yönetici parolası, hesap açma ya da ödeme gerekirse dur ve danışmana söyle. Chrome ayarını değiştirmeden önce bir kez sor.

Hızlı yol, hepsini tek seferde yapar (kurulu olanı atlar, yeniden çalıştırmak güvenlidir):
- macOS: `bash araclar/kur.sh` · yalnız bakmak için `--kontrol`
- Windows: `powershell -ExecutionPolicy Bypass -File araclar\kur.ps1` · yalnız bakmak için `-Kontrol`
- Betik Chrome iznini danışmandan "evet" gelmeden yazmaz. Danışman evet derse: `--chrome-izni evet` (Windows: `-ChromeIzni evet`).

Aşağıdaki tablo betiğin yapamadığı bir şey kalırsa tek tek bakmak içindir.

## Liste (yalnız bunlar; kanıtlı ve bizim kullandığımız)
| Araç | Neden | Denetim | macOS kurulum | Windows kurulum |
|---|---|---|---|---|
| Google Chrome | tarayıcı işleri için zorunlu | macOS: `ls /Applications/Google\ Chrome.app`; Windows: `winget list Google.Chrome` | `brew install --cask google-chrome` | `winget install Google.Chrome` |
| Git | eklentiyi ve güncellemeleri indirir | `git --version` | `xcode-select --install` | `winget install Git.Git` |
| Node.js + npx | MCP'ler ve HyperFrames | `npx -v` | `brew install node` | `winget install OpenJS.NodeJS.LTS` |
| Python 3 | `araclar/*.py` | `python3 -V` | `brew install python` | `winget install Python.Python.3.12` |
| ffmpeg | video kurgu, ses ölçümü | `ffmpeg -version` | `brew install ffmpeg` | `winget install Gyan.FFmpeg` |
| numpy | video teslim kontrolü | `python3 -c "import numpy"` | `python3 -m pip install --user numpy` | `python -m pip install --user numpy` |
| Shopify CLI | tema yükleme/denetim | `shopify version` | `npm i -g @shopify/cli@latest` | aynı |
| Context7 MCP | güncel kütüphane/Shopify belgesi | `claude mcp list` içinde `context7` | `.mcp.json`'da hazır, ilk açılışta otomatik | aynı |
| Shopify Dev MCP | Liquid/şema doğrulama, Shopify belgeleri | `claude mcp list` içinde `shopify-dev` | `.mcp.json`'da hazır | aynı |
| HyperFrames | hareketli yazı/video (kredisiz) | `npx hyperframes --version` | ilk çağrıda npx indirir | aynı |
| i-have-adhd | konuşma biçimi | `.claude/skills/i-have-adhd/SKILL.md` var mı | beyinde hazır | aynı |
| ChatGPT · Flow · Gemini · ElevenLabs toplu indirme izni | ChatGPT, Flow, Gemini ve ElevenLabs'ten art arda dosya indirirken Chrome'un çoklu indirme engeli | `bash araclar/indirme-izni.sh --kontrol` → üç satırda "izin var" | `bash araclar/indirme-izni.sh`, sonra Chrome'u Cmd+Q ile TAMAMEN kapatıp aç (pencereyi kapatmak yetmez; `ps -o lstart= -p $(pgrep -x "Google Chrome")` izin saatinden sonra olmalı) | `powershell -ExecutionPolicy Bypass -File araclar\indirme-izni.ps1` |
| Tek komut (`claude`), yalnız klasör kurulumunda | Danışman her gün yalnız `claude` yazsın; nerede yazarsa yazsın bu klasörde ve Chrome bağlı açılsın | `bash araclar/tek-komut.sh --kontrol` → "tek komut: var" | `bash araclar/tek-komut.sh`, sonra terminali kapatıp aç | `powershell -ExecutionPolicy Bypass -File araclar\tek-komut.ps1` (kontrol: `-Kontrol`), sonra terminali kapatıp aç |
| Takılan Stop kancası | Captain'ı aynı mesajı tekrarlatan döngü ("Hook, Claude'a yeniden istem gönderdi") | `~/.claude/settings.json` ve kurulu eklentilerin `hooks/hooks.json` dosyalarında `"Stop"` ara (`claude plugin list`) | bulursan danışmana hangi eklentiden geldiğini tek satırla söyle ve kapatmayı öner (`claude plugin disable <ad>`); kendin silme | aynı |
| Claude in Chrome | tarayıcı işleri (ChatGPT, Shopify, Trendyol) | Chrome araçları oturumda görünüyor mu | Chrome Web Mağazası'ndan "Claude" eklentisi; danışman tek tık "Ekle"ye basar | aynı |

Homebrew yoksa önce: `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` (yönetici parolası ister → danışman yazar).

## Adımlar
0. İlk kurulumda önce hızlı yolu çalıştır. Chrome izni için tek soru sor; mağaza açılışındaysan bu soruyu ilk mesajda değil, görsel adımına gelince sor ("ChatGPT, Flow, Gemini ve ElevenLabs'ten art arda dosya indirebilmem için Chrome'a izin yazayım mı?"). Klasör kurulumunda tek komut kısa yolunu da yaz ve bitince söyle: "Terminali kapatıp aç, bundan sonra yalnız `claude` yaz." Eklenti kurulumunda tek komut kısa yolu gerekmez; Chrome bağlantısı için `claude --chrome` ile açılır.
1. Denetim sütununu sırayla çalıştır; eksikleri listele ("3 eksik var").
2. Eksikleri sırayla kur; her kurulumdan sonra denetimi yeniden çalıştır. Geçmeyen için tek alternatif dene, yine olmazsa danışmana ne denediğini tek satırla yaz.
3. Sonuç: "hepsi hazır" ya da eksik kalan + nedeni.

## Yeni araç ekleme kuralı
Listeye yalnız merkez ekler. Bir araç önerirsen `oneri/` klasörüne yaz: kim yazdı, kaç kişi kullanıyor, hangi işi azaltıyor. Danışmanın bilgisayarına listede olmayan MCP, eklenti ya da GitHub deposu kurma.
