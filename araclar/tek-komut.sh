#!/bin/bash
# Danışman her gün yalnız "claude" yazsın: nerede yazarsa yazsın Claude bu beyin klasöründe ve Chrome bağlantısıyla açılır.
# Bir kez çalıştırılır; yeniden çalıştırmak güvenlidir (eski bloğu yeniler). "claude mcp", "claude update" gibi alt komutlara dokunmaz.
# Kullanım: bash araclar/tek-komut.sh | --kontrol | --kaldir
set -e
BEYIN="$(cd "$(dirname "$0")/.." && pwd)"
case "$SHELL" in */bash) RC="$HOME/.bash_profile";; *) RC="$HOME/.zshrc";; esac
BAS='# >>> captain claude >>>'; SON='# <<< captain claude <<<'
if [[ "$1" == "--kontrol" ]]; then grep -qF "$BAS" "$RC" 2>/dev/null && echo "tek komut: var" || echo "tek komut: yok"; exit 0; fi
touch "$RC"; cp "$RC" "$RC.captain-yedek"
awk -v b="$BAS" -v s="$SON" '$0==b{at=1} !at{print} $0==s{at=0}' "$RC.captain-yedek" > "$RC"
if [[ "$1" == "--kaldir" ]]; then echo "tek komut kaldırıldı"; exit 0; fi
{ echo "$BAS"
  printf 'CAPTAIN_BEYIN=%q\n' "$BEYIN"
  cat <<'F'
claude() {
  local c="$HOME/.local/bin/claude"; [ -x "$c" ] || c="$(whence -p claude 2>/dev/null || type -P claude)"
  case "${1:-}" in
    ""|-c|--continue|-r|--resume) (cd "$CAPTAIN_BEYIN" && "$c" --chrome "$@") ;;
    *) "$c" "$@" ;;
  esac
}
F
  echo "$SON"; } >> "$RC"
echo "Hazır. Terminali kapatıp aç; bundan sonra yalnız: claude"
