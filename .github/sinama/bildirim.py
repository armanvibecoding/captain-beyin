#!/usr/bin/env python3
"""Nabız bildirimi: kesme işareti, tırnak, $ ve ters bölü içeren metin bozulmadan ulaşıyor mu, komut hatasız mı?"""
import importlib.util, os, platform, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
b = importlib.util.spec_from_file_location("nabiz", Path(__file__).resolve().parents[2] / "araclar/nabiz.py")
nabiz = importlib.util.module_from_spec(b); b.loader.exec_module(nabiz)
METIN = """Captain'a "mağazamı düzelt" de; ’kıvrık‘ $env:PATH $(1+1) `n C:\\yeni'; throw 'x"""
BASLIK = "Captain'ın duyurusu"
komut, ortam = nabiz.bildirim_komutu(BASLIK, METIN)
sis = platform.system()
if sis == "Windows":
    yaz = ["[Console]::OutputEncoding=[Text.Encoding]::UTF8;[Console]::Write($env:CAPTAIN_BASLIK+'|'+$env:CAPTAIN_METIN)"]
    kos = lambda k: subprocess.run(k, capture_output=True, text=True, encoding="utf-8", errors="replace", env={**os.environ, **ortam})
    r = kos(komut)  # gerçek bildirim komutu
    print("bildirim komutu çıkış", r.returncode, "stderr:", repr(r.stderr[:300]))
    e = kos(komut[:3] + yaz)
    eski = kos(komut[:3] + [f"$n='{BASLIK}','{METIN}'"])
    print("eski yöntem (metin komuta gömülü) çıkış", eski.returncode, "->", "bozuluyor" if eski.returncode else "bozulmuyor")
    tamam = r.returncode == 0 and not r.stderr.strip() and e.stdout == f"{BASLIK}|{METIN}" and eski.returncode != 0
elif sis == "Darwin":  # ekranda bildirim göstermeden: aynı komut, gösterme yerine geri döndürme
    k = [p.replace("display notification (item 1 of argv) with title (item 2 of argv)", 'return (item 2 of argv) & "|" & (item 1 of argv)') for p in komut]
    r = subprocess.run(k, capture_output=True, text=True)
    print("çıkış", r.returncode, r.stdout.strip(), r.stderr.strip())
    tamam = r.stdout.rstrip("\n") == f"{BASLIK}|{METIN}"
else:
    sys.exit("yalnız Mac ve Windows")
print("GEÇTİ" if tamam else "KALDI"); sys.exit(0 if tamam else 1)
