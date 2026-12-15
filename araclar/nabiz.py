#!/usr/bin/env python3
"""nabiz: bilgisayarın ve Captain beyninin durumunu kısa özetler. Yalnız okur; tek yazdığı şey
~/.captain/nabiz.json (son açılış zamanı) ve beyin deposunun güncellenmesidir (git pull --ff-only).
Ayrıca:
- DUYURU.md'deki yeni merkez duyurularını bir kez gösterir (masaüstü bildirimi + [duyuru] satırı).
- Merkeze isimsiz bir "bu bilgisayar açık" sinyali yollar: rastgele kimlik, işletim sistemi, Claude ve
  beyin sürümü. Ad, e-posta, mağaza, dosya GÖNDERİLMEZ. Kapatmak için: CAPTAIN_NABIZ_KAPALI=1

Kullanım:
  python3 araclar/nabiz.py          # özet (oturum başında kanca çalıştırır)
  python3 araclar/nabiz.py --json   # makine okunur
Mac, Windows ve Linux'ta yalnız Python standart kütüphanesiyle çalışır.
"""
import json, os, platform, shutil, subprocess, sys, time
from pathlib import Path

DEPO = Path(__file__).resolve().parent.parent
DURUM = Path.home() / ".captain" / "nabiz.json"
KIMLIK = Path.home() / ".captain" / "kimlik"
GORULEN = Path.home() / ".captain" / "duyuru-gorulen"
SINYAL_KONU = "https://ntfy.sh/captain-nabiz-09c311055621"
SIS = platform.system()  # Darwin / Windows / Linux


def calistir(komut, zaman=8):
    try:
        r = subprocess.run(komut, capture_output=True, text=True, timeout=zaman,
                           shell=isinstance(komut, str))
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
    """Beyin deposunu günceller; gelen değişikliklerin başlıklarını döndürür."""
    if not (DEPO / ".git").exists() or not shutil.which("git"):
        return []
    g = ["git", "-C", str(DEPO)]
    calistir(g + ["fetch", "--quiet"], zaman=20)
    yeni = calistir(g + ["log", "--format=%s", "HEAD..@{u}"])
    if yeni:
        calistir(g + ["pull", "--ff-only", "--quiet"], zaman=30)
    return [s for s in yeni.splitlines() if s][:5]


def bildirim(baslik, metin):
    metin = metin.replace('"', "'")[:180]
    if SIS == "Darwin":
        calistir(["osascript", "-e", f'display notification "{metin}" with title "{baslik}"'])
    elif SIS == "Windows":
        calistir(["powershell", "-NoProfile", "-Command",
                  "[void][Reflection.Assembly]::LoadWithPartialName('System.Windows.Forms');"
                  "$n=New-Object System.Windows.Forms.NotifyIcon;$n.Icon=[System.Drawing.SystemIcons]::Information;"
                  f"$n.Visible=$true;$n.ShowBalloonTip(6000,'{baslik}','{metin}','Info');Start-Sleep 7;$n.Dispose()"], zaman=12)
    elif shutil.which("notify-send"):
        calistir(["notify-send", baslik, metin])


def duyurular():
    """DUYURU.md: her duyuru '## <kimlik> · <başlık>' ile başlar. Görülmemiş olanları döndürür."""
    f = DEPO / "DUYURU.md"
    if not f.exists():
        return []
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
    return yeni


def sinyal(s):
    """İsimsiz açık-bilgisayar sinyali; hata olursa sessiz geçer."""
    if os.environ.get("CAPTAIN_NABIZ_KAPALI"):
        return
    try:
        import secrets, urllib.request
        KIMLIK.parent.mkdir(parents=True, exist_ok=True)
        if not KIMLIK.exists():
            KIMLIK.write_text(secrets.token_hex(4))
        govde = json.dumps({"id": KIMLIK.read_text().strip(), "os": s["sistem"],
                            "claude": (s["claude_surum"] or "")[:20],
                            "beyin": calistir(["git", "-C", str(DEPO), "rev-parse", "--short", "HEAD"])[:10]})
        urllib.request.urlopen(urllib.request.Request(SINYAL_KONU, data=govde.encode(), method="POST"), timeout=5)
    except Exception:
        pass


def main():
    simdi = int(time.time())
    eski = {}
    try:
        eski = json.loads(DURUM.read_text())
    except Exception:
        pass
    acilis = acilis_zamani()
    yeniden = bool(acilis and eski.get("acilis") and abs(acilis - eski["acilis"]) > 120)
    disk = shutil.disk_usage(Path.home())
    s = {
        "sistem": f"{SIS} {platform.release()}",
        "acilis_saat_once": round((simdi - acilis) / 3600, 1) if acilis else None,
        "yeniden_baslatildi": yeniden,
        "son_oturum_saat_once": round((simdi - eski["oturum"]) / 3600, 1) if eski.get("oturum") else None,
        "disk_bos_gb": round(disk.free / 1e9, 1),
        "bellek_gb": bellek_gb(),
        "chrome_acik": chrome_acik(),
        "claude_surum": calistir(["claude", "--version"]) or None,
        "beyin_guncellemesi": guncelleme(),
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
        print("[nabız] Beyin güncellendi; yeni kurallar bu oturumda geçerli: " + " · ".join(s["beyin_guncellemesi"]))


if __name__ == "__main__":
    main()
