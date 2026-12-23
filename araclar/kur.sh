#!/bin/bash
# Captain'ın kullandığı programları kurar (macOS). Kurulu olanı atlar; yeniden çalıştırmak güvenlidir.
# Chrome ayarına yalnız "evet" denirse dokunur. Parola, hesap ya da ödeme istemez.
# Kullanım: bash araclar/kur.sh [--kontrol] [--chrome-izni evet|hayir] [--tek-komut evet|hayir]
#   --kontrol    hiçbir şey kurmaz, yalnız durumu yazar (eksik varsa çıkış kodu 1)
set -u
D="$(cd "$(dirname "$0")" && pwd)"
KONTROL=0; CHROME=""; TEK=""
while [ $# -gt 0 ]; do case "$1" in
  --kontrol) KONTROL=1;;
  --chrome-izni) CHROME="${2:-}"; shift;;
  --tek-komut) TEK="${2:-}"; shift;;
  *) echo "Bilinmeyen seçenek: $1"; exit 2;;
esac; shift; done
[ "$(uname)" = Darwin ] || { echo "Bu betik macOS içindir. Windows'ta: araclar\\kur.ps1"; exit 2; }
for b in /opt/homebrew/bin /usr/local/bin; do case ":$PATH:" in *":$b:"*) ;; *) [ -d "$b" ] && PATH="$PATH:$b";; esac; done

EKSIK=0
# macOS'un /usr/bin içindeki git ve python3'ü, geliştirici araçları yoksa yalnız kurulum penceresi açar
gercek() { local y; y="$(command -v "$1")" || return 1; case "$y" in /usr/bin/*) xcode-select -p >/dev/null 2>&1;; esac; }
var() { case "$1" in
  Chrome) [ -d "/Applications/Google Chrome.app" ] || [ -d "$HOME/Applications/Google Chrome.app" ];;
  *) gercek "$1";;
esac; }
bak() { # bak <ad> <denetim> <kurma komutu...>
  local ad="$1" d="$2"; shift 2
  if var "$d"; then echo "[var]     $ad"; return; fi
  if [ $KONTROL = 1 ]; then echo "[eksik]   $ad"; EKSIK=1; return; fi
  if ! command -v "$1" >/dev/null; then echo "[eksik]   $ad: önce $1 gerekli"; EKSIK=1; return; fi
  echo "[kuruyor] $ad"
  if "$@" && { hash -r; var "$d"; }; then echo "[kuruldu] $ad"; else echo "[eksik]   $ad: kurulamadı ($*)"; EKSIK=1; fi
}
onay() { # onay <verilen cevap> <soru>; cevap yoksa ve soracak kişi yoksa hayır sayılır
  local c="$1"
  if [ -z "$c" ] && [ -t 0 ]; then read -r -p "$2 (e/h) " c; fi
  case "$c" in e|E|evet|Evet) return 0;; *) return 1;; esac
}

if ! command -v brew >/dev/null; then
  echo "[bilgi]   Homebrew yok. Eksik program çıkarsa önce şunu Terminal'e siz yapıştırın (Mac parolanızı sorar):"
  echo '          /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'
fi
bak "Git" git brew install git
bak "Node.js" npx brew install node
bak "Python 3" python3 brew install python
bak "ffmpeg" ffmpeg brew install ffmpeg
bak "Google Chrome" Chrome brew install --cask google-chrome
bak "Shopify CLI" shopify npm install -g @shopify/cli@latest

if [ $KONTROL = 0 ] && var npx && var python3; then
  echo "[bilgi]   Yardımcı bağlantılar (Context7, Shopify Dev) indiriliyor; ilk seferde 5 dakikayı bulabilir"
  python3 "$D/mcp-hazirla.py" || EKSIK=1
fi

IZIN="$(bash "$D/indirme-izni.sh" --kontrol)"
if [[ "$IZIN" == *"izin var"* && "$IZIN" != *"izin yok"* ]]; then echo "[var]     Chrome toplu indirme izni"
elif [ $KONTROL = 1 ]; then echo "[eksik]   Chrome toplu indirme izni (isteğe bağlı)"
elif onay "$CHROME" "Captain; ChatGPT, Flow, Gemini ve ElevenLabs'ten art arda dosya indirsin diye Chrome'a izin yazayım mı?"; then bash "$D/indirme-izni.sh"
else echo "[atlandı] Chrome toplu indirme izni: onay verilmedi, Chrome ayarı değişmedi (--chrome-izni evet)"; fi

# Tek komut kısa yolu yalnız klasör kurulumunda: eklentinin klasörü her sürümde değişir, kısa yol kırılırdı
if [ -e "$D/../.git" ] && [[ "$D" != */plugins/cache/* ]]; then
  if bash "$D/tek-komut.sh" --kontrol | grep -q ": var"; then echo "[var]     tek komut (claude)"
  elif [ $KONTROL = 1 ]; then echo "[eksik]   tek komut (isteğe bağlı)"
  elif onay "$TEK" "Terminalde yalnız 'claude' yazınca Captain açılsın mı?"; then bash "$D/tek-komut.sh"
  else echo "[atlandı] tek komut (--tek-komut evet)"; fi
fi
[ $EKSIK = 0 ] && echo "Hazır." || echo "Eksik kaldı; yukarıdaki [eksik] satırlarına bakın."
exit $EKSIK
