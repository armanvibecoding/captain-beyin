#!/usr/bin/env python3
"""Ürün fotoğrafı ön testi: her kare ayrı bir şey anlatıyor mu, ürün gerçekte olduğu gibi mi?

  python3 araclar/on-test/foto.py musteri/<marka>/foto.plan.json            # üretmeden önce
  python3 araclar/on-test/foto.py musteri/<marka>/foto.plan.json --bitti    # görseller inince
  python3 araclar/on-test/foto.py --ornek                                   # boş plan
Çıkış kodu: 0 = GEÇTİ, 1 = KALDI. KALDI olan planla görsel üretilmez, KALDI olan set mağazaya yüklenmez.
"""
import subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import foto_olcu
import kor
from kor import kucuk

ADLAR = ["foto-1-kanit.png", "foto-2-kullanim.png", "foto-3-nasil.png", "foto-4-olcek.png", "foto-5-beyaz.png",
         "sayfa-1.png", "sayfa-2.png", "sayfa-3.png"]
SUS = ("limon", "keten", "okaliptüs", "kuru çiçek", "ot dalı", "mermer", "podyum", "kaide", "lemon", "linen", "eucalyptus", "marble", "podium")
ORNEK = {
    "urun": "ürünün adı", "is": "ürünün yaptığı iş, tek cümle", "referans": "girdi/urun.jpg", "klasor": "gorsel",
    "kareler": [{"dosya": a, "gorunen": "karede ne görünüyor (ürün adını ve cevabı yazma)", "cevap": "alıcının hangi sorusunu nasıl cevaplıyor",
                 "eylem": "o an ne oluyor; durağansa boş", "kadraj": "tepeden | göz hizası | alçak | yandan …", "mesafe": "yakın | orta | geniş",
                 "insan": True, "gercek": False, "nesneler": [{"ad": "ürün dışında duran nesne", "neden": "alıcının hayatında neden orada"}]} for a in ADLAR],
}
KURAL = ('Yalnız JSON: {"kareler":[{"no":1,"anlatilan":"tek kısa cümle ya da BOŞ"}]}. '
         "1-5 galeride, 6-8 sayfanın altında durur. Yeni bir şey öğretmeyen ya da kendi grubundaki başka karenin söylediğini tekrar eden kareye BOŞ yaz.")


def cevap_farki(p, anahtar, K, c):
    """Kör izleyicinin okuduğu ile karenin amacı örtüşüyor mu? Uyuşmayanları döndürür; soru cevapsızsa None."""
    okunan = {int(x["no"]): str(x.get("anlatilan", "")) for x in c.get("kareler", []) if str(x.get("no", "")).isdigit()}
    satir = "\n".join(f"{i}. amaç: {k['cevap']} | izleyicinin anladığı: {okunan.get(i, 'BOŞ')}" for i, k in enumerate(K, 1))
    h = kor.sor(p, anahtar, "Ürün fotoğraflarının amacı ve fotoğrafı ilk kez gören kişinin anladığı aşağıda. Amacın özü anlaşılmışsa uyuyor say; "
                "BOŞ ya da başka bir şey anlaşılmışsa uymuyor.\n" + satir + '\nYalnız JSON: {"uymayan":[numaralar]}')
    return None if h is None else [(int(n), okunan.get(int(n), "BOŞ")) for n in h.get("uymayan", [])
                                    if 1 <= int(n) <= len(K) and K[int(n) - 1]["dosya"] != "foto-5-beyaz.png"]   # beyaz kare yalnız ürünü tanıtır


def kor_hukmu(f, ad):
    """Kanıt kareleri anlaşılmalı; ötekilerde en çok 2 kare uyarıyla geçer.

    Ölçüm (2026-12-26, dörder koşu): iyi plan 0-2 kare, güzel ama boş plan 6-7 kare kaybetti."""
    agir = [x for x in f if ad[x[0] - 1] in ("foto-1-kanit.png", "sayfa-1.png")]
    if agir or len(f) > 2:
        return [("KOR", f"{ad[n - 1]}: anlatmak istediğin anlaşılmıyor; izleyici: '{a}'") for n, a in f]
    kor.UYARI.extend(f"{ad[n - 1]}: izleyici amacını okuyamadı ('{a}'); güçlendirebiliyorsan güçlendir" for n, a in f)
    return []


def gri(yol, en=9, boy=8, bicim="gray"):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(yol), "-vf", f"scale={en}:{boy}:flags=area", "-frames:v", "1",
                        "-pix_fmt", bicim, "-f", "rawvideo", "-"], capture_output=True)
    return r.stdout


def boyut(yol):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(yol)],
                       capture_output=True, text=True).stdout.strip().split(",")
    return tuple(int(x) for x in r[:2]) if len(r) >= 2 and r[0].isdigit() else (0, 0)


def ham(yol, suzgec):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", str(yol), "-vf", suzgec, "-frames:v", "1", "-pix_fmt", "gray", "-f", "rawvideo", "-"],
                          capture_output=True).stdout


def ayrinti(yol, en, boy):
    """Dosyanın gerçek ayrıntısı (bkz. foto_olcu.ayrinti); ölçülemezse None."""
    asil, yumusak = ham(yol, "null"), ham(yol, f"scale={en // 2}:{boy // 2}:flags=lanczos,scale={en}:{boy}:flags=lanczos")
    return foto_olcu.ayrinti(asil, yumusak, en, boy) if len(asil) == len(yumusak) == en * boy > 0 else None


def kare(yol, en, boy):
    o = foto_olcu.UZUN / max(en, boy, 1)
    e, b = max(1, round(en * o)), max(1, round(boy * o))
    g = ham(yol, f"scale={e}:{b}:flags=area")
    return foto_olcu.Kare(g, e, b) if len(g) == e * b else None


def iz64(yol):
    g = gri(yol)
    return [g[s * 9 + i] > g[s * 9 + i + 1] for s in range(8) for i in range(8)] if len(g) == 72 else []


def kenar_beyaz(yol):
    g = gri(yol, 12, 12)
    k = [g[i] for i in range(144) if i < 12 or i >= 132 or i % 12 in (0, 11)] if len(g) == 144 else [0]
    return sum(x >= 238 for x in k) / len(k) >= 0.85


def poz(p, K):
    """Sette gerçekten insan var mı, aynı duruş kaç kez geçiyor? Planı yazan değil, ayrı bir okuyucu sayar."""
    c = kor.sor(p, "foto_poz", "Bir ürünün fotoğraf setinin tarifi aşağıda. Yalnız yazana bak.\n"
                + "\n".join(f"{i}. {k['gorunen']}. {k.get('eylem', '')}" for i, k in enumerate(K, 1))
                + "\n1) yuz: insan yüzünün görüneceği kareler. Yalnız el, kol ya da arkadan görünen kişi yüz sayılmaz. Ürün hayvan içinse hayvanın yüzü de sayılır.\n"
                "2) ayni_poz: elin, kişinin ya da ürünün duruşu aynı olan kareler; yer, zemin ya da ışık farkı pozu değiştirmez. Aynı işi başka duruşla yapan kareler aynı poz değildir.\n"
                'Yalnız JSON: {"yuz":[numaralar],"ayni_poz":[[aynı pozdaki numaralar]]}')
    if c is None:
        return None
    ad = lambda n: [K[int(x) - 1]["dosya"] for x in dict.fromkeys(n) if 1 <= int(x) <= len(K)]
    B, yuz = [], ad(c.get("yuz", []))
    if len(yuz) < 3:
        B.append(("YUZ", f"yüzü görünen {len(yuz)} kare ({', '.join(yuz) or 'yok'}); en az 3 olmalı, kesik el insan yerine geçmez"))
    B += [("POZ", f"aynı poz tekrar ediyor: {', '.join(g)}; her karede başka bir şey olsun") for g in ([d for d in ad(x) if d != "foto-5-beyaz.png"] for x in c.get("ayni_poz", [])) if len(g) > 1]
    return B


def plan(p):
    B, K = [], p["kareler"]
    eksik = [a for a in ADLAR if a not in [k["dosya"] for k in K]]
    if eksik:
        B.append(("KARE", f"planda yok: {', '.join(eksik)}"))
    for k in K:
        ad, g = k["dosya"], kucuk(k.get("gorunen"))
        if len(g) < 25 or len(kucuk(k.get("cevap"))) < 10:
            B.append(("KARE", f"{ad}: görünen ya da cevap yazılmamış"))
        if kucuk(p["urun"]) and kucuk(p["urun"]) in g:
            B.append(("KARE", f"{ad}: 'gorunen' ürünün adını söylüyor; yalnız gözle görüleni yaz"))
        for n in k.get("nesneler") or []:
            if len(kucuk(n.get("neden"))) < 8:
                B.append(("SUS", f"{ad}: '{n.get('ad')}' neden orada yazılmamış; süsse çıkar"))
        sus = [s for s in SUS if s in g or any(s in kucuk(n.get("ad")) for n in k.get("nesneler") or [])]
        if sus and not any(s in kucuk(p["urun"] + p["is"]) for s in sus):
            B.append(("SUS", f"{ad}: hazır süs ({', '.join(sus)})"))
    for i in ("foto-1-kanit.png", "sayfa-1.png"):
        if any(k["dosya"] == i and not kucuk(k.get("eylem")) for k in K):
            B.append(("KANIT", f"{i}: bir şey olmuyor; ürün iş yaparken görünmeli"))
    acik = {}
    for k in K:
        acik.setdefault((kucuk(k.get("kadraj")), kucuk(k.get("mesafe"))), []).append(k["dosya"])
    for a, d in acik.items():
        if len(d) > 2 or not all(a):
            B.append(("KADRAJ", f"{', '.join(d)}: aynı açı ve mesafe ({' / '.join(a)}); en çok 2 kare paylaşır"))
    if len({kucuk(k.get("mesafe")) for k in K}) < 3:
        B.append(("KADRAJ", "yakın, orta ve geniş çekimin üçü de olmalı"))
    if sum(bool(k.get("insan")) for k in K) < 3:
        B.append(("INSAN", "en az 3 karede ürünü kullanan el ya da insan olmalı"))
    return B


def bak(p, D, ref):
    """Bitmiş kareleri referansla birlikte kör izleyiciye gösterir.

    Kapı yalnız ağır kusurdur. "Yapay mı duruyor?" sorulmaz: gerçek stüdyo çekimini de yapay saydığı ölçüldü (2026-12-26)."""
    return kor.sor(p, "foto_bitti", "Bir mağazanın ürün fotoğrafları. Son dosya ürünün gerçek hâlidir, öteki numaralar mağazaya konacak karelerdir.\n"
                   "1) Her kare ürün hakkında ne öğretiyor? 1-5 galeride, 6-8 sayfanın altında durur; yeni bir şey öğretmeyene ya da kendi grubundakini tekrar edene BOŞ yaz.\n"
                   "2) urun_farkli: alıcının 'bana başka ürün gelmiş' diyeceği farklar; eksik ya da fazla parça, başka renk, başka biçim, silinmiş ya da uydurma baskı. "
                   "Işık, parlaklık, açı ve ton farkını sayma.\n"
                   "3) bozuk: olması imkânsız ya da herkesin göreceği hata; fazla parmak, kapalı yerden akan sıvı, havada duran ürün, ürünün yanlış kullanımı, uydurma harf. "
                   "Zayıf gölge, poz ve stil kusur değildir.\n"
                   "Emin olmadığını yazma: sağlam kareyi kusurlu saymak da hatadır. Kusur yoksa liste boş kalır.\n"
                   'Yalnız JSON: {"kareler":[{"no":1,"anlatilan":"tek kısa cümle ya da BOŞ"}],"urun_farkli":[{"no":1,"fark":""}],"bozuk":[{"no":1,"ne":""}],'
                   '"yer_farkli":[ötekilerden belirgin biçimde başka bir evde ya da ışıkta çekilmiş karelerin numarası; beyaz zeminli hariç]}', D + [ref])


def denetle(p, yer, bitti):
    B, K = plan(p), p["kareler"]
    if B:
        return B   # ucuz kusurlar düzelmeden kör izleyiciye sorulmaz
    if not bitti:
        c = kor.sor(p, "foto_plan", "Bir ürünün satış fotoğraflarının tarifi aşağıda; ürünü bilmiyorsun. Her kare sana ürün hakkında ne öğretiyor?\n"
                    + "\n".join(f"{i}. {k['gorunen']}. {k.get('eylem', '')}" for i, k in enumerate(K, 1)) + "\n" + KURAL)
        f = c and cevap_farki(p, "foto_plan_hukum", K, c)
        z = poz(p, K)
        if f is None or z is None:
            return [("KOR", "kör izleyici cevabı bekleniyor (yukarıdaki soru)")]
        return kor_hukmu(f, [k["dosya"] for k in K]) + z
    D = [yer / p.get("klasor", "gorsel") / k["dosya"] for k in K]
    yok = [d.name for d in D if not d.exists()]
    if yok:
        return [("DOSYA", f"yok: {', '.join(yok)}")]
    try:
        izler = {d.name: iz64(d) for d in D}
    except OSError:
        return [("ARAC", "ffmpeg yok; `kurulum` becerisiyle kur")]
    kareler = {}
    for d in D:
        en, boy = boyut(d)
        if min(en, boy) < (1200 if d.name.startswith("foto") else 1000):
            B.append(("BOYUT", f"{d.name}: {en}x{boy} küçük; büyütme, yeniden üret"))
        pay = ayrinti(d, en, boy)
        if pay is None:
            kor.UYARI.append(f"{d.name}: büyütülmüş mü ölçülemedi (yeterli doku yok), %100 yakınlaştırıp bak")
        elif pay < foto_olcu.BUYUK_ESIK:
            B.append(("BUYUTULMUS", f"{d.name}: {en}x{boy} ama gerçek ayrıntısı bunun yarısından az ({pay:.2f}); küçük kaynak büyütülmüş, yeniden üret"))
        kareler[d.name] = kare(d, en, boy)
    ad = [d.name for d in D]
    for i, a in enumerate(ad):
        for b in ad[i + 1:]:
            if izler[a] and izler[b] and sum(x != y for x, y in zip(izler[a], izler[b])) <= 8:
                B.append(("TEKRAR", f"{a} ile {b} neredeyse aynı kare"))
            elif kareler[a] and kareler[b] and foto_olcu.benzerlik(kareler[a], kareler[b]) >= foto_olcu.AYNI_ESIK:
                B.append(("KIRPINTI", f"{a} ile {b} aynı fotoğrafın kırpılmışı"))
    if not kenar_beyaz(D[ad.index("foto-5-beyaz.png")]):
        B.append(("BEYAZ", "foto-5-beyaz.png zemini beyaz değil"))
    if kenar_beyaz(D[ad.index("foto-1-kanit.png")]):
        B.append(("KANIT", "galerinin ilk karesi beyaz zeminli; kanıt karesi olmalı"))
    ref = yer / str(p.get("referans", ""))
    if not ref.is_file():
        return B + [("REFERANS", "referans fotoğraf yok; ürünün aynı kaldığı ölçülemiyor")]
    if B:
        return B
    c = bak(p, D, ref)
    f = c and cevap_farki(p, "foto_bitti_hukum", K, c)
    if f is None:
        return [("KOR", "kör izleyici cevabı bekleniyor (yukarıdaki soru)")]
    B += kor_hukmu(f, ad)
    for alan, et, ne in (("urun_farkli", "URUN", "fark"), ("bozuk", "BOZUK", "ne")):
        for x in c.get(alan, []):
            if 1 <= int(x["no"]) <= len(ad):
                m = f"{ad[int(x['no']) - 1]}: {x.get(ne)}"
                if next(k for k in K if k["dosya"] == ad[int(x["no"]) - 1]).get("gercek"):   # danışmanın kendi çekimi
                    kor.UYARI.append(m + " (gerçek çekim denmiş, gözle bak)")
                else:
                    B.append((et, m))
    yf = [ad[int(n) - 1] for n in c.get("yer_farkli", []) if 1 <= int(n) <= len(ad)]
    if yf:
        kor.UYARI.append(f"set tek çekim gibi durmuyor olabilir, gözle bak: {', '.join(yf)}")
    return B


if __name__ == "__main__":
    kor.calis(denetle, ORNEK, __doc__)
