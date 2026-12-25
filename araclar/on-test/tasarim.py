#!/usr/bin/env python3
"""Site tasarımı ön testi: ilk ekran ürünü anlatıyor mu, tasarım bu ürüne mi ait, alıcı rakibi mi seçiyor?

  python3 araclar/on-test/tasarim.py musteri/<marka>/tasarim.plan.json            # temaya yazmadan önce
  python3 araclar/on-test/tasarim.py musteri/<marka>/tasarim.plan.json --bitti    # taslak hazır, 4 ekran görüntüsü alınmış
  python3 araclar/on-test/tasarim.py --ornek                                      # boş plan
Çıkış kodu: 0 = GEÇTİ, 1 = KALDI. KALDI olan planla temaya yazılmaz, KALDI olan taslak önizlemeye verilmez.
"""
import colorsys, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kor
from kor import kucuk

SERIF = ("playfair", "cormorant", "lora", "dm serif", "fraunces", "libre baskerville", "eb garamond", "bodoni", "merriweather", "crimson", "instrument serif", "noto serif")
KALIP = {"adim": ("adım", "step"), "tablo": ("karşılaştırma", "tablo"), "kutu": ("kutu içeriği", "kutuda"), "soru": ("soru", "sss", "faq")}
_B = {"bolum": "bölümün adı", "bicim": "tam ekran foto | yan yana | liste | …", "gorunen": "ekranda ne görünüyor, ne yazıyor",
      "suphe": "giderdiği şüphe", "kanit": "gösteren görüntü ya da doğrulanmış rakam", "foto": "dosya adı ya da boş", "dugme": False, "ozel": False}
ORNEK = {
    "marka": "", "urun": "ürünün adı", "urun_kelimeleri": ["ürünü ele veren kelimeler; soruda gizlenir"], "is": "ürünün yaptığı iş, tek cümle",
    "supheler": ["1. şüphe", "2. şüphe", "3. şüphe"],
    "zemin": "#______", "zemin_neden": "bu ürün neden bu zemini istiyor", "vurgu": "#______", "fontlar": ["başlık", "gövde"],
    "renkler": [{"hex": "#______", "nereden": "ürünün hangi parçası ya da kullanıldığı yer"}],
    "akilda_kalan": "sayfayı kapatan neyi hatırlayacak",
    "ilk_ekran": {"baslik": "", "alt": "", "foto": "", "gorunen": "fotoğrafta ne oluyor", "dugme": ""},
    "ana": [_B], "urun_sayfasi": [_B],
    "ekran": {"bizim_ana": "ekran/bizim-ana.png", "bizim_urun": "ekran/bizim-urun.png", "rakip_ana": "ekran/rakip-ana.png", "rakip_urun": "ekran/rakip-urun.png"},
}


def renk(h):
    m = re.fullmatch(r"#?([0-9a-fA-F]{6})", str(h).strip())
    if not m:
        raise ValueError(f"renk '#rrggbb' olmalı: {h}")
    r, g, b = (int(m.group(1)[i:i + 2], 16) / 255 for i in (0, 2, 4))
    t, l, s = colorsys.rgb_to_hls(r, g, b)
    return r, g, b, t * 360, l, s


def parlaklik(h):
    return sum(k * (c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4) for k, c in zip((.2126, .7152, .0722), renk(h)[:3]))


def krem(h):
    r, g, b, _, l, _ = renk(h)
    return l > .86 and r - b >= .02


def sayfa(ad, S, az, cok, foto, ilk_foto, sinir_suphe):
    B = []
    if not az <= len(S) <= cok:
        B.append(("BOLUM", f"{ad}: {len(S)} bölüm; {az}-{cok} olmalı"))
    for s in S:
        if len(kucuk(s.get("suphe"))) < 6 or len(kucuk(s.get("kanit"))) < 6:
            B.append(("SUPHE", f"{ad} / {s['bolum']}: hangi şüpheyi neyle giderdiği yazılmamış; gidermiyorsa çıkar"))
        if kucuk(s.get("kanit")).startswith("eksik"):
            B.append(("KANIT", f"{ad} / {s['bolum']}: kanıt eksik; danışmandan iste ya da bölümü çıkar"))
    F = [kucuk(f) for f in [ilk_foto] + [s.get("foto") for s in S] if kucuk(f)]
    if len(set(F)) < foto:
        B.append(("FOTO", f"{ad}: {len(set(F))} farklı fotoğraf; en az {foto}"))
    if len(set(F)) < len(F):
        B.append(("FOTO", f"{ad}: aynı fotoğraf iki kez: {sorted({f for f in F if F.count(f) > 1})}"))
    bic = [kucuk(s.get("bicim")) for s in S]
    if any(a == b for a, b in zip(bic, bic[1:])) or any(bic.count(b) > 2 for b in bic):
        B.append(("RITIM", f"{ad}: aynı biçim arka arkaya ya da 2'den çok ({', '.join(bic)})"))
    kalip = [k for k, w in KALIP.items() if any(x in kucuk(s["bolum"]) for s in S for x in w)]
    if len(kalip) > 2:
        B.append(("KALIP", f"{ad}: hazır iskelet ({', '.join(kalip)}); en çok ikisi"))
    if not any(s.get("dugme") for s in S[1:-1]) or not (S and S[-1].get("dugme")):
        B.append(("DUGME", f"{ad}: satın alma düğmesi ortada ve sonda da olmalı"))
    return B


def plan(p, yer):
    B, A, U, I = [], p["ana"], p["urun_sayfasi"], p["ilk_ekran"]
    if len([s for s in p["supheler"] if len(kucuk(s)) > 8]) < 3:
        B.append(("SUPHE", "alıcının 3 şüphesi yazılmamış"))
    for r in p["renkler"]:
        renk(r["hex"])
        if len(kucuk(r.get("nereden"))) < 6:
            B.append(("RENK", f"{r['hex']} nereden geldi yazılmamış"))
    serif = any(s in kucuk(f) for f in p["fontlar"] for s in SERIF)
    if krem(p["zemin"]):
        if len(kucuk(p.get("zemin_neden"))) < 25:
            B.append(("ZEMIN", f"{p['zemin']} krem; bu ürünün neden krem istediğini yaz ya da rengi üründen al"))
        sicak = any(5 <= renk(x)[3] <= 28 and renk(x)[5] > .3 or 80 <= renk(x)[3] <= 170 and renk(x)[4] < .35 for x in [p["vurgu"]] + [r["hex"] for r in p["renkler"]])
        if serif and sicak:
            B.append(("KILIK", "krem zemin + serif başlık + kiremit ya da koyu yeşil: yapay zekânın kendiliğinden kaydığı kılık"))
    a, b = sorted((parlaklik(p["vurgu"]), parlaklik(p["zemin"])))
    if (b + .05) / (a + .05) < 3:
        B.append(("KONTRAST", f"vurgu {p['vurgu']} zeminde seçilmiyor ({(b + .05) / (a + .05):.1f}:1, en az 3:1)"))
    if not 2 <= len(str(I["baslik"]).split()) <= 9 or not kucuk(I.get("dugme")) or not kucuk(I.get("foto")):
        B.append(("ILK", "ilk ekranda 2-9 kelimelik tek söz, fotoğraf ve düğme olmalı"))
    B += sayfa("ana sayfa", A, 6, 8, 5, I.get("foto"), p["supheler"]) + sayfa("ürün sayfası", U, 5, 7, 3, "", p["supheler"])
    ortak = {kucuk(s["bolum"]) for s in A} & {kucuk(s["bolum"]) for s in U}
    if ortak:
        B.append(("KOPYA", f"iki sayfada da var: {', '.join(sorted(ortak))}"))
    if U and kucuk(U[0].get("suphe")) != kucuk(p["supheler"][0]):
        B.append(("SIRA", "ürün sayfasında kutunun altındaki ilk bölüm 1. şüpheyi gidermeli (aynı cümleyle yaz)"))
    if not any(s.get("ozel") for s in A + U):
        B.append(("OZEL", "yalnız bu ürüne ait biçimde tek bölüm yok"))
    for y in yer.parent.glob("*/tasarim.plan.json"):   # aynı danışmanın öteki mağazaları
        if y.parent == yer:
            continue
        o, _ = kor.oku(y)
        try:
            yakin = sum(abs(m - n) for m, n in zip(renk(o["zemin"])[:3], renk(p["zemin"])[:3])) < .12
            if yakin and kucuk(o["fontlar"][0]) == kucuk(p["fontlar"][0]):
                B.append(("IKIZ", f"zemin ve başlık fontu {y.parent.name} mağazasıyla aynı"))
        except (KeyError, TypeError, ValueError, IndexError):
            pass
    return B


def gizle(p, metin):
    for k in sorted([p["marka"], p["urun"], *p.get("urun_kelimeleri", [])], key=len, reverse=True):
        if kucuk(k):
            metin = re.sub(re.escape(k) + r"\w*", "[ürün]", metin, flags=re.I)
    return metin


def denetle(p, yer, bitti):
    B, I = plan(p, yer), p["ilk_ekran"]
    if B:
        return B
    if not bitti:
        c = kor.sor(p, "ilk_ekran", "Telefonda bir reklama tıkladın, açılan sayfanın ilk ekranı bu. Marka adını bilmiyorsun.\n"
                    f"Büyük yazı: {I['baslik']}\nAltında: {I.get('alt', '')}\nFotoğraf: {I['gorunen']}\nDüğme: {I['dugme']}\n"
                    'Burada ne satılıyor ve senin için ne yapıyor? Emin değilsen öyle yaz. Yalnız JSON: {"satilan":"tek cümle"}')
        h = c and kor.ayni_is(p, "ilk_ekran_hukum", c.get("satilan"), p["is"])
        t = kor.sor(p, "takas", "Bir internet mağazasının tasarım planı aşağıda. Ürünün adı [ürün] diye gizlendi.\n"
                    + gizle(p, f"Zemin {p['zemin']}, vurgu {p['vurgu']}, fontlar {', '.join(p['fontlar'])}. Akılda kalan: {p['akilda_kalan']}\n"
                            f"İlk ekran: {I['baslik']} / {I['gorunen']}\n" + "\n".join(f"- {s['bolum']} ({s['bicim']}): {s['gorunen']}" for s in p["ana"] + p["urun_sayfasi"]))
                    + "\nBu plandaki kaç bölüm, yalnız ürün adı değiştirilerek bambaşka türde bir ürünün mağazasına aynen konabilir? "
                    'Yalnız JSON: {"tahmin":"hangi ürün","tasinabilir":["bölüm adı"],"neden":"kısa"}')
        if h is None or t is None:
            return [("KOR", "kör izleyici cevabı bekleniyor (yukarıdaki soru)")]
        if not h[0]:
            B.append(("ILK", f"ilk ekrandan ne satıldığı anlaşılmıyor; izleyici: '{c.get('satilan')}' ({h[1]})"))
        top = len(p["ana"]) + len(p["urun_sayfasi"])
        if len(t.get("tasinabilir", [])) > top / 2:
            B.append(("GENEL", f"{top} bölümün {len(t['tasinabilir'])}'i başka ürüne aynen uyar: {', '.join(map(str, t['tasinabilir']))}"))
        return B
    f = yer / "foto.plan.json"
    if not f.exists() or (kor.oku(f)[0] or {}).get("sonuc", {}).get("bitti") != "GEÇTİ":
        return [("FOTO", "fotoğraf ön testi (`foto.py --bitti`) geçmemiş")]
    E = {k: yer / p["ekran"][k] for k in ("bizim_ana", "bizim_urun", "rakip_ana", "rakip_urun")}
    yok = [str(v) for v in E.values() if not v.is_file()]
    if yok:
        return [("EKRAN", f"görüntü yok: {', '.join(yok)}")]
    ters = int(kor.iz("", E.values()), 16) % 2   # hangi harfin bizim olduğunu görüntünün kendisi belirler
    sira = ("rakip", "bizim") if ters else ("bizim", "rakip")
    c = kor.sor(p, "secim", f"Bu işi gören bir ürüne ihtiyacın var: {p['is']}. İki reklamdan iki mağazaya geldin. "
                "1 ve 2: A mağazasının ana sayfası ve ürün sayfası. 3 ve 4: B mağazasının ana sayfası ve ürün sayfası. İkisini de tanımıyorsun; büyük marka diye puan verme. "
                "Hangisinden alırdın? Berabere yok. Nazik olma. "
                'Yalnız JSON: {"secim":"A ya da B","A_eksik":["en ağır 3 neden"],"B_eksik":["en ağır 3 neden"],"A_hazir_sablon":true ya da false,"B_hazir_sablon":true ya da false,"kapali":[açılır pencere ya da çerez kutusunun sayfayı kapattığı dosya numaraları]}',
                [E[f"{s}_{x}"] for s in sira for x in ("ana", "urun")])
    if c is None:
        return [("KOR", "kör izleyici cevabı bekleniyor (yukarıdaki soru)")]
    kapali = [f"{sira[(int(n) - 1) // 2]}-{('ana', 'urun')[(int(n) - 1) % 2]}" for n in c.get("kapali", []) if 1 <= int(n) <= 4]
    if kapali:   # açılır pencereli görüntüyle kazanmak kazanmak değildir
        return [("EKRAN", f"açılır pencere sayfayı kapatıyor: {', '.join(kapali)}; kapatıp görüntüyü yeniden al")]
    biz = "AB"[sira.index("bizim")]
    tur = p.setdefault("turlar", {}); tur[p["kor"]["secim"]["iz"]] = kucuk(c.get("secim")) == kucuk(biz)
    if not tur[p["kor"]["secim"]["iz"]]:
        B.append(("SECIM", f"alıcı rakibi seçti; bizde eksik: {' · '.join(map(str, c.get(biz + '_eksik', [])))}"))
        if len(tur) >= 2:
            print("İkinci turda da rakip seçildi: yeni tur açma, sonucu olduğu gibi danışmana göster.")
    if c.get(biz + "_hazir_sablon") is True:
        B.append(("SABLON", "alıcı siteyi hazır şablon gibi gördü"))
    return B


if __name__ == "__main__":
    kor.calis(denetle, ORNEK, __doc__)
