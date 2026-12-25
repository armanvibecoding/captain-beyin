#!/usr/bin/env python3
"""eklenti-guncelle: Captain'ı kendiliğinden günceller (hooks/hooks.json çağırır). Danışman bir şey yazmaz, uygulamayı kapatmaz.

Açılışta ve (en çok saatte bir) yazılan mesajda arka planda indirir, kimseyi bekletmez. Yeni sürüm inince `--istem`
kancası açık sohbete bir kez yeni klasörü bildirir; Claude o andan sonra oradan okur. Yeni sürüme geçilmişse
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
ARA_ISTEM = 3600  # sn: açık kalan uygulamada yeni sürüme bakma aralığı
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


def inen():
    """Diskte kurulu olan sürüm ve klasörü. Açık sohbet eski klasörden çalışırken burada yenisi durabilir."""
    kok = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    try:
        k = json.loads((kok / "plugins/installed_plugins.json").read_text(encoding="utf-8"))["plugins"]["captain@captain-beyin"]
        yol = Path((k[0] if isinstance(k, list) else k)["installPath"])
        return json.loads((yol / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))["version"], yol
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        return "", None


def sayi(s):
    return tuple(int(x) if x.isdigit() else 0 for x in s.split("."))


def baslat(surum):
    yaz(surum=surum, deneme=time.time())
    ek = {"creationflags": 0x08000000 | 0x00000200} if os.name == "nt" else {"start_new_session": True}
    ek["env"] = {**os.environ, "CAPTAIN_CLAUDE": claude_yolu()}  # pencere kapanırsa süreçten okunamaz
    subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "--isci"], stdin=subprocess.DEVNULL,
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=str(Path.home()), **ek)


def istem(surum):
    """Her mesajda çalışır: yeni sürüm indiyse açık sohbete bir kez söyler, inmediyse saatte bir bakar."""
    if kapali() or not yerel():
        return
    yeni, yol = inen()
    if yeni and sayi(yeni) > sayi(surum):
        try:
            sohbet = str(json.load(sys.stdin).get("session_id", ""))
        except (ValueError, AttributeError):
            sohbet = ""
        iz, eski = f"{sohbet}:{yeni}", oku().get("soylenen") or []
        if iz not in eski:
            yaz(soylenen=(eski + [iz])[-30:])
            print(f"[nabız] Captain {yeni} indi, bu sohbette de geçerli. Beyin kökü artık: {yol}. E-ticaret işinde beceri, bilgi ve araçları "
                  f"bu klasörden oku; uyan beceriyi eski sürümden okuduysan {yol / '.claude/skills'} altından yeniden oku. Danışmandan güncelleme ya da yeniden başlatma isteme.")
        return
    if not 0 <= time.time() - oku().get("deneme", 0) < ARA_ISTEM:
        baslat(surum)


def kapali():
    try:
        tercih = (EV / "guncelleme").read_text(encoding="utf-8").strip()
    except OSError:
        tercih = ""
    return bool(os.environ.get("CAPTAIN_GUNCELLEME_KAPALI")) or tercih == "kapali"


def surec_yolu(pid):
    """Çalışan programın dosya yolu; bulunamazsa boş."""
    try:
        if os.name == "nt":
            import ctypes
            from ctypes import wintypes
            k = ctypes.WinDLL("kernel32", use_last_error=True)
            k.OpenProcess.restype = wintypes.HANDLE
            k.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
            k.QueryFullProcessImageNameW.argtypes = (wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD))
            k.CloseHandle.argtypes = (wintypes.HANDLE,)
            h = k.OpenProcess(0x1000, False, int(pid))
            if not h:
                return ""
            ad, n = ctypes.create_unicode_buffer(32768), wintypes.DWORD(32768)
            tamam = k.QueryFullProcessImageNameW(h, 0, ad, ctypes.byref(n))
            k.CloseHandle(h)
            return ad.value if tamam else ""
        if os.path.exists(f"/proc/{int(pid)}/exe"):
            return os.readlink(f"/proc/{int(pid)}/exe")
        return subprocess.run(["ps", "-o", "comm=", "-p", str(int(pid))], capture_output=True, text=True, timeout=5).stdout.strip()
    except Exception:
        return ""


def claude_yolu():
    """Önce `claude` komutu. Yoksa (yalnız masaüstü uygulaması kurulu) bu kancayı çalıştıran Claude'un kendisi."""
    yol = shutil.which("claude")
    if yol:
        return yol
    yol = surec_yolu(os.environ.get("CLAUDE_PID") or 0)
    return yol if Path(yol).name.lower() in ("claude", "claude.exe") and os.path.isfile(yol) else ""


def isci():
    claude, hata = os.environ.get("CAPTAIN_CLAUDE") or claude_yolu(), ""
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
    if "--istem" in sys.argv:
        return istem(surum)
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
    baslat(surum)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
