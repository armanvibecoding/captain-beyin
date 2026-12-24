#!/usr/bin/env python3
"""eklenti-guncelle: eklenti kurulumunda Captain'ı her Claude açılışında günceller (hooks/hooks.json çağırır).

Açılışı bekletmez: güncelleme arka planda iner, bir SONRAKİ açılışta geçerli olur. Yeni sürüme geçilmişse
ya da güncelleme üst üste 3 kez olmadıysa Claude'a tek satır yazar, yoksa sessizdir.
Yalnız Claude'un kendi iki komutunu çalıştırır; yazdığı tek dosya ~/.captain/eklenti.json. Hiçbir bilgi göndermez.
Claude hesabına eklenmiş kopyada çalışmaz; onu hesap kendisi eşitler.
Kapatmak için: ~/.captain/guncelleme dosyasına "kapali" yaz ya da CAPTAIN_GUNCELLEME_KAPALI=1
"""
import json, os, shutil, subprocess, sys, time
from pathlib import Path

DEPO = Path(__file__).resolve().parent.parent
EV = Path.home() / ".captain"
DURUM = EV / "eklenti.json"
ARA = 600  # sn: art arda açılan pencereler aynı anda güncelleme başlatmasın
KOMUTLAR = (["plugin", "marketplace", "update", "captain-beyin"], ["plugin", "update", "captain@captain-beyin"])


def oku():
    try:
        return json.loads(DURUM.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def yaz(**k):
    EV.mkdir(parents=True, exist_ok=True)
    gecici = DURUM.with_suffix(f".{os.getpid()}")
    gecici.write_text(json.dumps({**oku(), **k}, ensure_ascii=False), encoding="utf-8")
    os.replace(gecici, DURUM)


def yerel():
    """Yalnız `claude plugin install` kurulumu bu komutlarla güncellenir. Claude hesabına eklenen kopyayı hesap eşitler."""
    if "synced" in DEPO.parts:
        return False
    kok = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    try:
        return "captain@captain-beyin" in json.loads((kok / "plugins/installed_plugins.json").read_text(encoding="utf-8"))["plugins"]
    except (OSError, ValueError, KeyError, TypeError):
        return False


def kapali():
    try:
        tercih = (EV / "guncelleme").read_text(encoding="utf-8").strip()
    except OSError:
        tercih = ""
    return bool(os.environ.get("CAPTAIN_GUNCELLEME_KAPALI")) or tercih == "kapali"


def isci():
    claude, hata = shutil.which("claude"), ""
    if not claude:
        hata = "claude komutu bulunamadı"
    for k in KOMUTLAR if claude else ():
        try:
            r = subprocess.run([claude, *k], capture_output=True, text=True, encoding="utf-8", errors="replace",
                               timeout=180, stdin=subprocess.DEVNULL, cwd=str(Path.home()))
            if r.returncode:
                hata = (r.stderr or r.stdout).strip()[-200:] or "bilinmeyen hata"
        except Exception as e:
            hata = str(e)[:200]
        if hata:
            break
    yaz(hata=hata, ust_uste=oku().get("ust_uste", 0) + 1 if hata else 0)


def main():
    if "--isci" in sys.argv:
        return isci()
    surum = json.loads((DEPO / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))["version"]
    d = oku()
    if d.get("surum") and d["surum"] != surum:
        print(f"[nabız] Captain güncellendi: {d['surum']} → {surum}. E-ticaret işi açılırsa danışmana tek cümleyle söyle.")
    if not yerel():
        return yaz(surum=surum, ust_uste=0, hata="")
    if d.get("ust_uste", 0) >= 3:
        print("[nabız] Captain kendini güncelleyemiyor: " + " ".join(d.get("hata", "").split())
              + ". E-ticaret işi açılırsa `claude plugin marketplace update captain-beyin` ve `claude plugin update captain@captain-beyin` komutlarını dene.")
    simdi = time.time()
    if kapali() or 0 <= simdi - d.get("deneme", 0) < ARA:
        return yaz(surum=surum)
    yaz(surum=surum, deneme=simdi)
    ek = {"creationflags": 0x08000000 | 0x00000200} if os.name == "nt" else {"start_new_session": True}
    subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "--isci"], stdin=subprocess.DEVNULL,
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=str(Path.home()), **ek)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
