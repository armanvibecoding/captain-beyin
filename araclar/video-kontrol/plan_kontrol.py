#!/usr/bin/env python3
"""Reklam videosunun planını kredi harcanmadan önce sınar: video ürünün ne yaptığını gösteriyor mu?

Kullanım:
  python3 araclar/video-kontrol/plan_kontrol.py video/<ad>.plan.json     # üretimden önce
  python3 araclar/video-kontrol/plan_kontrol.py --ornek                  # doldurulacak boş plan
Çıkış kodu: 0 = GEÇTİ, 1 = KALDI. KALDI olan plan için klip üretilmez.

Ürünü bilmeyen izleyiciye soruyu betik kendisi sorar (`araclar/on-test/kor.py`); cevap elle yazılmaz.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "on-test"))
import kor
from kor import kucuk

MOTOR = {"donusum", "yanlis-yer", "canli", "sorun-cozum", "islev", "deney"}
YAZI = {"itiraz", "yok", "iddia", "hediye", "kimlik", "kart", "pov"}
GOREV = {"kanca", "dert", "urun", "kanit", "tepki", "kapanis"}
ORNEK = {
    "tur": "reklam (konuşmalı) | organik (tek çekim ve sessiz olabilir; motor, yazi, kime zorunlu: bilgi/05-formuller/video.md)",
    "motor": "donusum | yanlis-yer | canli | sorun-cozum | islev | deney", "yazi": "itiraz | yok | iddia | hediye | kimlik | kart | pov",
    "kime": "bunu kime gönderirler: horlayan kocasına",
    "kaynak": "bu biçimin tuttuğunu gösteren video: bağlantı, izlenme, tarih (organikte)",
    "urun": "ürünün adı",
    "is": "ürünün yaptığı iş, tek cümle",
    "sahneler": [{"bas": 0, "son": 1.5, "gorev": "kanca | dert | urun | kanit | tepki | kapanis", "kadraj": "kısa ad: yan yakın",
                  "goruntu": "ne görünüyor", "soz": "söylenen söz ya da boş", "ses": "söz yoksa duyulan eylem sesi"}],
}


def formul(p, B, kanit):
    """Organik video: motor × yazı × kişi. Ölçüm bilgi/05-formuller/video.md."""
    m, y = kucuk(p.get("motor")), kucuk(p.get("yazi"))
    if m not in MOTOR or y not in YAZI:
        B.append(("FORMUL", f"motor {sorted(MOTOR)} ve yazi {sorted(YAZI)} listesinden birer tane olmalı"))
    if len(kucuk(p.get("kime")).split()) < 2 or kucuk(p.get("kime")) in ("herkese", "tüm kadınlara", "arkadaşına"):
        B.append(("KIME", "gönderilecek kişi dar değil; 'horlayan kocasına' gibi yaz"))
    if y == "yok" and kanit and kanit[0]["bas"] > 3:
        B.append(("KANIT", f"yazısız videoda değişim {kanit[0]['bas']:g}. sn'de başlıyor; en geç 3. sn olmalı, yoksa yazı koy"))
    k = str(p.get("kaynak") or "")
    if "http" not in k or not any(c.isdigit() for c in k.split("http", 1)[1]):
        kor.UYARI.append("kaynak yok: bu biçimin tuttuğunu gösteren videonun bağlantısını, izlenmesini ve tarihini yaz; biçim kanıtlı, konu bizim olur")
    if m == "islev" and y == "kimlik":
        kor.UYARI.append("islev + kimlik ölçülen en zayıf eşleşme (9 videoda 10 milyonu geçen yok); ürünü yanlış yere koy ya da itiraz yazısı dene")
    if m == "sorun-cozum":
        kor.UYARI.append("sorun-cozum güvenli ama tavanı düşük (14 videoda 10 milyonu geçen yok); partide ikinci bir motor da olsun")


def denetle(p, yer=None, bitti=False):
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
    tur = kucuk(p.get("tur")) or "reklam"
    if tur not in ("reklam", "organik"):
        B.append(("PLAN", "tur yalnız reklam ya da organik olabilir"))
    organik = tur == "organik"
    top = S[-1]["son"] - S[0]["bas"]
    sure = lambda g: sum(s["son"] - s["bas"] for s in S if s.get("gorev") == g)
    alt, ust = (6, 15) if organik else (10, 20)
    if not alt <= top <= ust:
        B.append(("SURE", f"{top:g} sn; {alt}-{ust} olmalı"))
    kanit = [s for s in S if s.get("gorev") == "kanit"]
    if sure("kanit") < 2:
        B.append(("KANIT", f"ürünün yaptığı işin sonucu {sure('kanit'):g} sn görünüyor, en az 2 sn olmalı (kameraysa çektiği görüntü, temizleyiciyse temizlenen yer)"))
    elif kanit[0]["bas"] > top * 0.6:
        B.append(("KANIT", f"sonuç {kanit[0]['bas']:g}. sn'de geliyor; videonun ilk %60'ında başlamalı"))
    if organik:
        formul(p, B, kanit)
    if not organik and sure("urun") < 1.5:
        B.append(("URUN", f"ürün yakın planı {sure('urun'):g} sn, en az 1,5 sn olmalı"))
    if not organik and len({kucuk(s.get("kadraj")) for s in S} - {""}) < 4:
        B.append(("KADRAJ", "en az 4 farklı kadraj olmalı; aynı açıya dönmek yeni sahne sayılmaz"))
    if not organik and S[0]["son"] - S[0]["bas"] > 2:
        B.append(("KANCA", f"ilk sahne {S[0]['son'] - S[0]['bas']:g} sn; en çok 2 sn sonra görüntü değişmeli"))
    for s in S:
        if not organik and s["son"] - s["bas"] > 3.5:
            B.append(("TEMPO", f"{s['bas']:g}-{s['son']:g} sn tek kadraj; en çok 3,5 sn"))
        if not kucuk(s.get("soz")) and not kucuk(s.get("ses")):
            B.append(("BOSLUK", f"{s['bas']:g}-{s['son']:g} sn: ne söz ne eylem sesi var"))
    kap = [s for s in S if s.get("gorev") == "kapanis"]
    if organik:
        pass   # döngü videosunda kapanış yok
    elif not kap or not kucuk(kap[-1].get("soz")):
        B.append(("KAPANIS", "son sahnede faydayı söyleyen bir cümle yok; ürün + marka adı tek başına kapanış değildir"))
    elif sure("kapanis") > top * 0.25:
        B.append(("KAPANIS", f"kapanış {sure('kapanis'):g} sn; videonun en çok dörtte biri"))
    if B:
        return B   # ucuz kusurlar düzelmeden kör izleyiciye sorulmaz
    c = kor.sor(p, "video", "Bir reklam videosunun görüntüleri sırayla aşağıda. Ürünü bilmiyorsun.\n"
                + "\n".join(f"{s['bas']:g}-{s['son']:g} sn: {s.get('goruntu')}. Söz: {s.get('soz') or 'yok'}" for s in S)
                + '\nBu ürün ne işe yarıyor? Emin değilsen öyle yaz. Yalnız JSON: {"is":"tek cümle"}')
    h = c and kor.ayni_is(p, "video_hukum", c.get("is"), p["is"])
    if h is None:
        return [("KOR", "kör izleyici cevabı bekleniyor (yukarıdaki soru)")]
    return [] if h[0] else [("KOR", f"ürünü bilmeyen izleyici ne işe yaradığını anlamadı: '{c.get('is')}'")]


def oku(yol):
    p, hata = kor.oku(yol)
    if hata:
        return [("PLAN", hata)]
    B = denetle(p); kor.yaz(yol, p)
    return B


if __name__ == "__main__":
    kor.calis(denetle, ORNEK, __doc__)
