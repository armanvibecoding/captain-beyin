#!/usr/bin/env python3
"""Reklam videosunun planını kredi harcanmadan önce sınar: video ürünün ne yaptığını gösteriyor mu?

Kullanım:
  python3 araclar/video-kontrol/plan_kontrol.py video/<ad>.plan.json     # üretimden önce
  python3 araclar/video-kontrol/plan_kontrol.py --ornek                  # doldurulacak boş plan
Çıkış kodu: 0 = GEÇTİ, 1 = KALDI. KALDI olan plan için klip üretilmez.

kor_izleyici: ürünü bilmeyen bir alt ajana yalnız sahnelerin "goruntu" satırları verilir (ürün adı, "is" ve
"kanit" görevi söylenmez), "Bu ürün ne işe yarıyor?" diye sorulur, cevabı aynen yazılır. Cevap uydurulmaz.
"""
import json, sys
from pathlib import Path

GOREV = {"kanca", "dert", "urun", "kanit", "tepki", "kapanis"}
ORNEK = {
    "urun": "ürünün adı",
    "is": "ürünün yaptığı iş, tek cümle",
    "is_kelimeleri": ["cevapta aranan kök", "eş anlamlısı"],
    "kor_izleyici": "alt ajanın cevabı, aynen",
    "sahneler": [{"bas": 0, "son": 1.5, "gorev": "kanca | dert | urun | kanit | tepki | kapanis", "kadraj": "kısa ad: yan yakın",
                  "goruntu": "ne görünüyor", "soz": "söylenen söz ya da boş", "ses": "söz yoksa duyulan eylem sesi"}],
}


def kucuk(s):
    return str(s or "").replace("İ", "i").replace("I", "ı").lower().strip()


def denetle(p):
    """Planın kusurlarını [(etiket, mesaj)] olarak döndürür; boş liste = geçti."""
    B, S = [], p.get("sahneler") or []
    try:
        S = [{**s, "bas": float(s["bas"]), "son": float(s["son"])} for s in S]
    except (KeyError, TypeError, ValueError):
        return [("PLAN", "her sahnede sayı olarak bas ve son olmalı")]
    if not S:
        return [("PLAN", "sahne yok")]
    for a, b in zip(S, S[1:]):
        if abs(a["son"] - b["bas"]) > 0.05:
            B.append(("PLAN", f"{a['son']:g} ile {b['bas']:g} sn arası boş ya da üst üste"))
    yanlis = sorted({str(s.get("gorev")) for s in S} - GOREV)
    if yanlis:
        B.append(("PLAN", f"bilinmeyen görev {yanlis}; izinli: {sorted(GOREV)}"))
    top = S[-1]["son"] - S[0]["bas"]
    sure = lambda g: sum(s["son"] - s["bas"] for s in S if s.get("gorev") == g)
    if not 10 <= top <= 20:
        B.append(("SURE", f"{top:g} sn; 10-20 olmalı"))
    kanit = [s for s in S if s.get("gorev") == "kanit"]
    if sure("kanit") < 2:
        B.append(("KANIT", f"ürünün yaptığı işin sonucu {sure('kanit'):g} sn görünüyor, en az 2 sn olmalı (kameraysa çektiği görüntü, temizleyiciyse temizlenen yer)"))
    elif kanit[0]["bas"] > top * 0.6:
        B.append(("KANIT", f"sonuç {kanit[0]['bas']:g}. sn'de geliyor; videonun ilk %60'ında başlamalı"))
    if sure("urun") < 1.5:
        B.append(("URUN", f"ürün yakın planı {sure('urun'):g} sn, en az 1,5 sn olmalı"))
    if len({kucuk(s.get("kadraj")) for s in S} - {""}) < 4:
        B.append(("KADRAJ", "en az 4 farklı kadraj olmalı; aynı açıya dönmek yeni sahne sayılmaz"))
    if S[0]["son"] - S[0]["bas"] > 2:
        B.append(("KANCA", f"ilk sahne {S[0]['son'] - S[0]['bas']:g} sn; en çok 2 sn sonra görüntü değişmeli"))
    for s in S:
        if s["son"] - s["bas"] > 3.5:
            B.append(("TEMPO", f"{s['bas']:g}-{s['son']:g} sn tek kadraj; en çok 3,5 sn"))
        if not kucuk(s.get("soz")) and not kucuk(s.get("ses")):
            B.append(("BOSLUK", f"{s['bas']:g}-{s['son']:g} sn: ne söz ne eylem sesi var"))
    kap = [s for s in S if s.get("gorev") == "kapanis"]
    if not kap or not kucuk(kap[-1].get("soz")):
        B.append(("KAPANIS", "son sahnede faydayı söyleyen bir cümle yok; ürün + marka adı tek başına kapanış değildir"))
    elif sure("kapanis") > top * 0.25:
        B.append(("KAPANIS", f"kapanış {sure('kapanis'):g} sn; videonun en çok dörtte biri"))
    cevap, kok = kucuk(p.get("kor_izleyici")), [kucuk(k) for k in p.get("is_kelimeleri") or [] if kucuk(k)]
    if not cevap or not kok:
        B.append(("KOR", "kör izleyici cevabı ya da is_kelimeleri yok"))
    elif cevap == kucuk(p.get("is")):
        B.append(("KOR", "cevap 'is' satırının kopyası; alt ajana gerçekten sor"))
    elif not any(k in cevap for k in kok):
        B.append(("KOR", f"ürünü bilmeyen izleyici ne işe yaradığını anlamadı: '{p['kor_izleyici']}'"))
    return B


def oku(yol):
    try:
        p = json.loads(Path(yol).read_text(encoding="utf-8"))
        return denetle(p) if isinstance(p, dict) else [("PLAN", "dosya bir plan nesnesi değil")]
    except (OSError, ValueError) as e:
        return [("PLAN", f"okunamadı: {e}")]


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if sys.argv[1:] == ["--ornek"]:
        print(json.dumps(ORNEK, ensure_ascii=False, indent=1)); sys.exit(0)
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    kaldi = False
    for y in sys.argv[1:]:
        B = oku(y); kaldi |= bool(B)
        print(f"\n== {Path(y).name}  {'KALDI' if B else 'GEÇTİ'}")
        for t, m in B:
            print(f"  [KALDI] {t}: {m}")
    sys.exit(1 if kaldi else 0)
