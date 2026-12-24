#!/usr/bin/env python3
"""Bir mağazanın telefon ve masaüstü görüntüsünü alır (yalnız standart kütüphane + Chrome).

Kullanım: python3 araclar/ornek-cek.py https://ornek.com https://baska.com/products/x [--klasor musteri/<marka>/ornek]
Ürün fotoğrafları: python3 araclar/ornek-cek.py --galeri https://ornek.com/products/x (ilk 8 kare, yalnız Shopify mağazaları)
Çıkış kodu: 0 hepsi alındı · 1 en az biri alınamadı.
Çerez ya da açılır pencere sayfayı kapatıyorsa o görüntüye göre hüküm verme; siteyi Chrome'da aç.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ADAYLAR = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
           os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
           os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe"),
           shutil.which("google-chrome") or ""]


def cek(chrome, url, dosya, en, boy):
    d = tempfile.mkdtemp()
    p = subprocess.Popen([chrome, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
                          "--user-data-dir=" + d, "--window-size=%d,%d" % (en, boy), "--virtual-time-budget=9000",
                          "--screenshot=" + str(dosya), url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    son = time.time() + 40
    while time.time() < son and p.poll() is None and not dosya.exists():
        time.sleep(0.5)
    time.sleep(1)
    if p.poll() is None:
        p.kill()
    p.wait()
    shutil.rmtree(d, ignore_errors=True)
    return dosya.exists() and dosya.stat().st_size > 20000


def indir(url):
    istek = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(istek, timeout=20).read()


def galeri(url, klasor, ad):
    """Shopify ürününün ilk 8 fotoğrafını indirir; alınan sayıyı döndürür."""
    try:
        resimler = json.loads(indir(url.split("?")[0].rstrip("/") + ".js"))["images"][:8]
        for i, r in enumerate(resimler, 1):
            r = "https:" + r if r.startswith("//") else r
            f = klasor / ("%s-foto-%d.jpg" % (ad, i))
            f.write_bytes(indir(r.split("?")[0] + "?width=900&format=jpg"))
            print("tamam   %s" % f)
        return len(resimler)
    except (OSError, ValueError, KeyError) as e:
        print("ALINAMADI %s (%s)" % (url, e))
        return 0


def main():
    ap = argparse.ArgumentParser(description="Örnek mağaza görüntüsü")
    ap.add_argument("adres", nargs="+")
    ap.add_argument("--klasor", default="musteri/_ornek")
    ap.add_argument("--galeri", action="store_true", help="sayfa görüntüsü yerine ürün fotoğraflarını indir")
    a = ap.parse_args()
    if a.galeri:
        k = Path(a.klasor).resolve()
        k.mkdir(parents=True, exist_ok=True)
        adresler = [u if "//" in u else "https://" + u for u in a.adres]
        alinan = [galeri(u, k, re.sub(r"[^a-z0-9]+", "-", u.split("//", 1)[1].lower()).strip("-")[:60]) for u in adresler]
        sys.exit(0 if all(alinan) else 1)
    chrome = next((x for x in ADAYLAR if x and os.path.exists(x)), None)
    if not chrome:
        sys.exit("Chrome bulunamadı")
    k = Path(a.klasor).resolve()
    k.mkdir(parents=True, exist_ok=True)
    hata = 0
    for u in a.adres:
        u = u if "//" in u else "https://" + u
        ad = re.sub(r"[^a-z0-9]+", "-", u.split("//", 1)[1].lower()).strip("-")[:60]
        for tur, en, boy in (("masaustu", 1440, 2600), ("telefon", 500, 2200)):  # Chrome en dar 500 px açılır
            f = k / ("%s-%s.png" % (ad, tur))
            f.unlink(missing_ok=True)
            ok = cek(chrome, u, f, en, boy)
            hata += not ok
            print("%s %s" % ("tamam  " if ok else "ALINAMADI", f))
    sys.exit(1 if hata else 0)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
