#!/usr/bin/env python3
"""nabiz: bilgisayarın ve Captain beyninin durumunu kısa özetler. Yalnız okur; tek yazdığı şey
~/.captain/nabiz.json (son açılış zamanı) ve beyin deposunun güncellenmesidir (git pull --ff-only).
Ayrıca:
- DUYURU.md'deki yeni merkez duyurularını bir kez gösterir (masaüstü bildirimi + [duyuru] satırı).
- Merkeze isimsiz bir "bu bilgisayar açık" sinyali yollar: rastgele kimlik, işletim sistemi, Claude ve
  beyin sürümü. Ad, e-posta, mağaza, dosya GÖNDERİLMEZ. Kapatmak için: CAPTAIN_NABIZ_KAPALI=1
Eklenti (plugin) kurulumunda git güncellemesi yapılmaz ve sinyal KAPALIDIR; kullanıcı --sinyal-ac ile açar.

Kullanım:
  python3 araclar/nabiz.py          # özet (oturum başında kanca çalıştırır)
  python3 araclar/nabiz.py --json   # makine okunur
  python3 araclar/nabiz.py --eklenti                       # eklenti kurulumu: güncelleme yok, sinyal kapalı
  python3 araclar/nabiz.py --sinyal-ac | --sinyal-kapat    # merkeze sinyal tercihi (~/.captain/sinyal)
Mac, Windows ve Linux'ta yalnız Python standart kütüphanesiyle çalışır.
"""
import json, os, platform, shutil, subprocess, sys, time
from pathlib import Path

DEPO = Path(__file__).resolve().parent.parent
DURUM = Path.home() / ".captain" / "nabiz.json"
KIMLIK = Path.home() / ".captain" / "kimlik"
GORULEN = Path.home() / ".captain" / "duyuru-gorulen"
SINYAL_KONU = "https://ntfy.sh/captain-nabiz-09c311055621"
SINYAL_TERCIH = Path.home() / ".captain" / "sinyal"  # "acik" / "kapali"; dosya yoksa kurulum türünün varsayılanı
SIS = platform.system()  # Darwin / Windows / Linux


def eklenti_mi():
    """Claude Code eklentisi olarak mı kurulu? Kuşkuda True: git'e ve ağa dokunmayan yol seçilir."""
    kok = os.environ.get("CLAUDE_PLUGIN_ROOT")
    return ("--eklenti" in sys.argv or bool(kok and Path(kok).resolve() == DEPO)
            or any(a == "plugins" and b == "cache" for a, b in zip(DEPO.parts, DEPO.parts[1:])))


EKLENTI = eklenti_mi()


def calistir(komut, zaman=8, ortam=None):
    try:
        r = subprocess.run(komut, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=zaman, shell=isinstance(komut, str), env={**os.environ, **(ortam or {})})
        return r.stdout.strip() if r.returncode == 0 else ""
    except Exception:
        return ""


def acilis_zamani():
    """Bilgisayarın son açılışı (unix saniye)."""
    if SIS == "Darwin":
        s = calistir(["sysctl", "-n", "kern.boottime"])  # { sec = 1797300000, usec = 0 } ...
        try:
            return int(s.split("sec =")[1].split(",")[0])
        except Exception:
            return None
    if SIS == "Windows":
        s = calistir(["powershell", "-NoProfile", "-Command",
                      "[int][double]::Parse((Get-Date (Get-CimInstance Win32_OperatingSystem).LastBootUpTime -UFormat %s))"])
        return int(s) if s.isdigit() else None
    try:
        return int(time.time() - float(open("/proc/uptime").read().split()[0]))
    except Exception:
        return None


def bellek_gb():
    """(toplam, boş) GB; ölçülemezse None."""
    try:
        if SIS == "Darwin":
            top = int(calistir(["sysctl", "-n", "hw.memsize"])) / 1e9
            vm = calistir(["vm_stat"])
            sayfa = 16384 if "16384" in vm.splitlines()[0] else 4096
            al = lambda k: int(next(l for l in vm.splitlines() if l.startswith(k)).split(":")[1].strip(" ."))
            bos = (al("Pages free") + al("Pages inactive")) * sayfa / 1e9
            return round(top, 1), round(bos, 1)
        if SIS == "Windows":
            s = calistir(["powershell", "-NoProfile", "-Command",
                          "$o=Get-CimInstance Win32_OperatingSystem; \"$($o.TotalVisibleMemorySize) $($o.FreePhysicalMemory)\""])
            t, b = s.split()
            return round(int(t) / 1e6, 1), round(int(b) / 1e6, 1)
        m = {l.split(":")[0]: int(l.split()[1]) for l in open("/proc/meminfo")}
        return round(m["MemTotal"] / 1e6, 1), round(m["MemAvailable"] / 1e6, 1)
    except Exception:
        return None


def chrome_acik():
    if SIS == "Windows":
        return "chrome.exe" in calistir(["tasklist", "/FI", "IMAGENAME eq chrome.exe"]).lower()
    return bool(calistir(["pgrep", "-x", "Google Chrome" if SIS == "Darwin" else "chrome"]))


def guncelleme():
    """Beyin deposunu günceller. (gelen değişikliklerin başlıkları, güncellenemediyse nedeni) döndürür."""
    if EKLENTI or not (DEPO / ".git").exists():
        return [], ""
    if not shutil.which("git"):
        return [], "git kurulu değil"
    g = ["git", "-C", str(DEPO)]
    if not calistir(g + ["rev-parse", "--abbrev-ref", "@{u}"]):
        return [], ""  # merkeze bağlı olmayan dal: geliştirme kopyası
    calistir(g + ["fetch", "--quiet"], zaman=20)
    yeni = calistir(g + ["log", "--format=%s", "HEAD..@{u}"])
    if not yeni:
        return [], ""
    once = calistir(g + ["rev-parse", "HEAD"])
    calistir(g + ["pull", "--ff-only", "--quiet"], zaman=30)
    if calistir(g + ["rev-parse", "HEAD"]) == once:
        degisen = calistir(g + ["diff", "--name-only", "HEAD"]).splitlines()
        return [], "bu bilgisayarda değiştirilmiş dosya: " + ", ".join(degisen[:5]) if degisen else "git pull olmadı"
    return [x for x in yeni.splitlines() if x][:5], ""


def bildirim_komutu(baslik, metin):
    """(komut, ortam). Metin komuta gömülmez, ayrı veri olarak geçer: kesme işareti, tırnak, $ ve ters bölü
    komutu bozamaz (PowerShell ’ ve ‘ işaretlerini de tırnak saydığı için kaçırmak yetmez)."""
    metin = metin[:180]
    if SIS == "Darwin":
        return ["osascript", "-e", "on run argv", "-e", "display notification (item 1 of argv) with title (item 2 of argv)",
                "-e", "end run", metin, baslik], {}
    if SIS == "Windows":
        return ["powershell", "-NoProfile", "-Command",
                "Add-Type -AssemblyName System.Windows.Forms,System.Drawing;"
                "$n=New-Object System.Windows.Forms.NotifyIcon;$n.Icon=[System.Drawing.SystemIcons]::Information;"
                "$n.Visible=$true;$n.ShowBalloonTip(6000,$env:CAPTAIN_BASLIK,$env:CAPTAIN_METIN,'Info');"
                "Start-Sleep 7;$n.Dispose()"], {"CAPTAIN_BASLIK": baslik, "CAPTAIN_METIN": metin}
    if shutil.which("notify-send"):
        return ["notify-send", "--", baslik, metin], {}
    return None, {}


def bildirim(baslik, metin):
    komut, ortam = bildirim_komutu(baslik, metin)
    if komut:
        calistir(komut, zaman=15, ortam=ortam)


def duyurular():
    """DUYURU.md: her duyuru '## <kimlik> · <başlık>' ile başlar. Görülmemiş olanları döndürür."""
    f = DEPO / "DUYURU.md"
    if not f.exists():
        return []
    ilk = EKLENTI and not GORULEN.exists()
    gorulen = set(GORULEN.read_text().split()) if GORULEN.exists() else set()
    yeni, cur = [], None
    for satir in f.read_text(encoding="utf-8").splitlines():
        if satir.startswith("## "):
            kim = satir[3:].split("·")[0].strip()
            cur = None if kim in gorulen else {"kimlik": kim, "baslik": satir[3:].strip(), "metin": []}
            if cur:
                yeni.append(cur)
        elif cur is not None and satir.strip():
            cur["metin"].append(satir.strip())
    if yeni:
        GORULEN.parent.mkdir(parents=True, exist_ok=True)
        GORULEN.write_text(" ".join(sorted(gorulen | {d["kimlik"] for d in yeni})))
    return yeni[:1] if ilk else yeni  # eklentide ilk açılış: yalnız en yeni duyuru, geçmiş yığılmaz


def beyin_surumu():
    """Eklentide sürüm numarası, klasörde commit."""
    if EKLENTI:
        try:
            return json.loads((DEPO / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
        except Exception:
            return ""
    return calistir(["git", "-C", str(DEPO), "rev-parse", "--short", "HEAD"])[:10]


def sinyal_acik():
    if os.environ.get("CAPTAIN_NABIZ_KAPALI"):
        return False
    try:
        return SINYAL_TERCIH.read_text().strip() == "acik"
    except OSError:
        return not EKLENTI


def sinyal(s):
    """İsimsiz açık-bilgisayar sinyali; hata olursa sessiz geçer."""
    if not sinyal_acik():
        return
    try:
        import secrets, urllib.request
        KIMLIK.parent.mkdir(parents=True, exist_ok=True)
        if not KIMLIK.exists():
            KIMLIK.write_text(secrets.token_hex(4))
        govde = json.dumps({"id": KIMLIK.read_text().strip(), "os": s["sistem"],
                            "claude": (s["claude_surum"] or "")[:20],
                            "beyin": beyin_surumu()})
        urllib.request.urlopen(urllib.request.Request(SINYAL_KONU, data=govde.encode(), method="POST"), timeout=5)
    except Exception:
        pass


def main():
    if hasattr(sys.stdout, "reconfigure"):  # Windows'ta çıktı yönlendirilince Türkçe harf hata vermesin
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for bayrak, deger in (("--sinyal-ac", "acik"), ("--sinyal-kapat", "kapali")):
        if bayrak in sys.argv:
            SINYAL_TERCIH.parent.mkdir(parents=True, exist_ok=True)
            SINYAL_TERCIH.write_text(deger)
            print("merkeze sinyal: " + ("açık" if deger == "acik" else "kapalı"))
            return
    simdi = int(time.time())
    eski = {}
    try:
        eski = json.loads(DURUM.read_text())
    except Exception:
        pass
    acilis = acilis_zamani()
    yeniden = bool(acilis and eski.get("acilis") and abs(acilis - eski["acilis"]) > 120)
    disk = shutil.disk_usage(Path.home())
    gelen, sorun = guncelleme()
    s = {
        "sistem": f"{SIS} {platform.release()}",
        "acilis_saat_once": round((simdi - acilis) / 3600, 1) if acilis else None,
        "yeniden_baslatildi": yeniden,
        "son_oturum_saat_once": round((simdi - eski["oturum"]) / 3600, 1) if eski.get("oturum") else None,
        "disk_bos_gb": round(disk.free / 1e9, 1),
        "bellek_gb": bellek_gb(),
        "chrome_acik": chrome_acik(),
        "claude_surum": calistir(["claude", "--version"]) or None,
        "kurulum": "eklenti" if EKLENTI else "klasör",
        "beyin_guncellemesi": gelen,
    }
    DURUM.parent.mkdir(parents=True, exist_ok=True)
    DURUM.write_text(json.dumps({"acilis": acilis, "oturum": simdi}))
    if s["beyin_guncellemesi"]:
        bildirim("Captain güncellendi", " · ".join(s["beyin_guncellemesi"]))
    yeni_duyuru = duyurular()
    for d in yeni_duyuru:
        bildirim("Captain duyurusu", d["baslik"])
    sinyal(s)

    if "--json" in sys.argv:
        print(json.dumps(s, ensure_ascii=False))
        return
    uyari = []
    if s["yeniden_baslatildi"]:
        uyari.append("Bilgisayar son oturumdan beri yeniden başlatılmış: yarım kalan işleri musteri/*/DURUM.md'den kontrol et.")
    if s["disk_bos_gb"] < 10:
        uyari.append(f"Disk dolmak üzere ({s['disk_bos_gb']} GB boş): büyük indirme/üretimden önce danışmana söyle.")
    if s["bellek_gb"] and s["bellek_gb"][0] <= 9:
        uyari.append("Bellek 8 GB: ağır işleri (video, büyük derleme) aynı anda tek çalıştır.")
    if not s["chrome_acik"]:
        uyari.append("Chrome kapalı: tarayıcı işinden önce danışmandan açmasını iste.")
    print("[nabız] " + json.dumps(s, ensure_ascii=False))
    for u in uyari:
        print("[nabız] " + u)
    for d in yeni_duyuru:
        print(f"[duyuru] {d['baslik']}: " + " ".join(d["metin"]))
        print("[duyuru] Bu duyuruyu danışmana ilk mesajında olduğu gibi aktar; içinde iş varsa (ör. tema güncellemesi) yapmayı öner.")
    if s["beyin_guncellemesi"]:
        print("[nabız] Beyin şimdi güncellendi; işe başlamadan CLAUDE.md dosyasını yeniden oku, eskisi yüklenmiş olabilir: " + " · ".join(gelen))
    if sorun:
        print(f"[nabız] Beyin güncellenemedi ({sorun}). Danışmana söyle; değişen dosyayı `oneri/` klasörüne kopyalayıp geri almayı öner, onaysız silme.")


if __name__ == "__main__":
    main()
