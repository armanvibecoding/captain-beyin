#!/usr/bin/env python3
"""Mekanik mağaza denetimi (yalnız standart kütüphane; Windows + macOS).

Kullanım:
  python3 araclar/magaza-denetim.py https://<magaza>.myshopify.com [--sifre <onizleme-sifresi>]
  python3 araclar/magaza-denetim.py --dosya anasayfa.html [--urun-dosya urun.html]

Çıkış kodu: 0 hepsi geçti · 1 en az bir KALDI · 2 denetlenemedi (şifreli mağaza, ağ hatası).
"""
import argparse
import html
import http.cookiejar
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
BEKLE = 2


class Denetlenemedi(Exception):
    pass


# ---------- ağ ----------
class Istemci:
    def __init__(self):
        self.cj = http.cookiejar.CookieJar()
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cj))
        self.son = 0.0

    def _bekle(self):
        gecen = time.time() - self.son
        if gecen < BEKLE:
            time.sleep(BEKLE - gecen)
        self.son = time.time()

    def al(self, url, veri=None):
        for deneme in range(4):
            self._bekle()
            req = urllib.request.Request(url, data=veri, headers={
                "User-Agent": UA, "Accept-Language": "tr-TR,tr;q=0.9",
                "Accept": "text/html,application/xhtml+xml"})
            try:
                with self.op.open(req, timeout=30) as r:
                    return r.geturl(), r.read().decode("utf-8", "replace")
            except urllib.error.HTTPError as e:
                if e.code == 429 and deneme < 3:
                    print("429: 30 sn bekleniyor...", file=sys.stderr)
                    time.sleep(30)
                    continue
                raise Denetlenemedi("HTTP %s: %s" % (e.code, url))
            except urllib.error.URLError as e:
                raise Denetlenemedi("Bağlantı hatası: %s" % e.reason)
        raise Denetlenemedi("429 üç denemede de sürdü: %s" % url)

    def sifre_ac(self, taban, sifre):
        _, h = self.al(taban + "/password")
        m = re.search(r'<form[^>]*action="([^"]*password[^"]*)"', h)
        eylem = urllib.parse.urljoin(taban + "/", html.unescape(m.group(1))) if m else taban + "/password"
        alanlar = {}
        for inp in re.finditer(r"<input\b[^>]*>", h):
            ad = re.search(r'name="([^"]*)"', inp.group(0))
            deg = re.search(r'value="([^"]*)"', inp.group(0))
            if ad:
                alanlar[ad.group(1)] = html.unescape(deg.group(1)) if deg else ""
        alanlar["password"] = sifre
        self.al(eylem, urllib.parse.urlencode(alanlar).encode())


def sifreli_mi(url, h):
    return "/password" in url or bool(re.search(r'<form[^>]*action="[^"]*/password', h))


# ---------- ayrıştırma ----------
class Linkler(HTMLParser):
    """header/footer içindeki <a> metin+href listesi."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.derin = {"header": 0, "footer": 0}
        self.liste = {"header": [], "footer": []}
        self._a = None

    def handle_starttag(self, tag, attrs):
        if tag in self.derin:
            self.derin[tag] += 1
        if tag == "a":
            self._a = [dict(attrs).get("href") or "", ""]

    def handle_endtag(self, tag):
        if tag == "a" and self._a is not None:
            metin = re.sub(r"\s+", " ", self._a[1]).strip()
            for k in self.derin:
                if self.derin[k] > 0 and self._a[0]:
                    self.liste[k].append((metin, self._a[0]))
            self._a = None
        if tag in self.derin and self.derin[tag] > 0:
            self.derin[tag] -= 1

    def handle_data(self, d):
        if self._a is not None:
            self._a[1] += d


def norm_href(h):
    h = h.split("#")[0].split("?")[0].rstrip("/")
    h = re.sub(r"^https?://[^/]+", "", h)
    return h or "/"


def metin_temiz(s):
    s = re.sub(r"<(script|style)\b.*?</\1>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def jsonld(h):
    out = []
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', h, re.S | re.I):
        try:
            v = json.loads(m.group(1))
        except Exception:
            continue
        out.extend(v if isinstance(v, list) else [v])
        for x in list(out):
            if isinstance(x, dict) and "@graph" in x:
                out.extend(x["@graph"])
    return [x for x in out if isinstance(x, dict)]


def urun_ld(h):
    for x in jsonld(h):
        t = x.get("@type")
        if t == "Product" or (isinstance(t, list) and "Product" in t):
            return x
    return {}


# ---------- kontroller ----------
def k_menu(ev, urun_yolu):
    link = ev["links"]["header"]
    kotu = [m for m, _ in link if re.fullmatch(r"(katalog|catalog|ana sayfa|home)", m.strip(), re.I)]
    urune = [m for m, h in link if "/products/" in h]
    if kotu:
        return False, "yasaklı menü adı: " + ", ".join(sorted(set(kotu)))
    if not urune:
        return False, "header'da ürün sayfasına giden link yok (%d link)" % len(link)
    return True, "header %d link; ürün linki: %s" % (len(link), urune[0][:30] or "(metinsiz)")


def k_footer(ev, _):
    f = ev["links"]["footer"]
    h = ev["links"]["header"]
    hedef = {}
    for m, href in f:
        hedef.setdefault(norm_href(href), set()).add(m)
    cift = [("%s=%s" % (k, "/".join(sorted(v)))) for k, v in hedef.items() if len(v) > 1 and k != "/"]
    ara = [m for m, _ in f if re.fullmatch(r"(arama|search)", m.strip(), re.I)]
    ayni = bool(f) and [(m, norm_href(x)) for m, x in f] == [(m, norm_href(x)) for m, x in h]
    sorun = []
    if cift:
        sorun.append("aynı adrese farklı ad: " + "; ".join(cift)[:80])
    if ara:
        sorun.append("Arama linki var")
    if ayni:
        sorun.append("footer listesi header ile aynı")
    if sorun:
        return False, " | ".join(sorun)
    return True, "footer %d link, çift/Arama yok" % len(f)


def k_fiyat(ev, _):
    bulunan = []
    for sayfa in ev["sayfalar"]:
        t = sayfa
        bulunan += re.findall(r"\d[\d.,]*\s?TL", t) + re.findall(r"₺\s?\d[\d.,]*", t)
    abd = sorted({b for b in bulunan if re.search(r"\d,\d{3}\.\d{2}", b)})
    # biçim imzası: ayırıcı düzeni
    def imza(b):
        sayi = re.sub(r"[^\d.,]", "", b)
        return (re.sub(r"\d", "9", sayi), "TL-sonda" if b.rstrip().endswith("TL") else "₺-basta",
                " " in b.strip())
    imzalar = {imza(b) for b in bulunan if not re.search(r"\d,\d{3}\.\d{2}", b)}
    ornek = sorted(set(bulunan))[:4]
    if abd:
        return False, "ABD biçimi: %s (örn. %s)" % (", ".join(abd[:3]), ", ".join(ornek))
    # tek biçim: 'TL' sonunda mı başında mı + ondalık ayracı tipi
    kinds = {(("TL-sonda" if b.rstrip().endswith("TL") else "₺-basta")) for b in bulunan}
    if len(kinds) > 1:
        return False, "karışık biçim (TL sonda + ₺ başta): " + ", ".join(ornek)
    if len({i[0] for i in imzalar if "," in i[0] and "." in i[0]}) > 1:
        return False, "farklı ayraç düzenleri: " + ", ".join(ornek)
    if not bulunan:
        return True, "TL fiyat metni bulunamadı"
    return True, "%d fiyat metni, tek biçim (%s)" % (len(bulunan), ", ".join(ornek[:2]))


def k_kesik(ev, _):
    toplam, swatch = 0, 0
    ornek = ""
    for h in ev["ham"]:
        parcalar = re.findall(r'style="[^"]*"', h) + re.findall(r"<style\b.*?</style>", h, re.S | re.I)
        for p in parcalar:
            for m in re.finditer(r"dashed", p):
                bag = p[max(0, m.start() - 400): m.end() + 200].lower()
                if "swatch" in bag or "sold-out" in bag or "unavailable" in bag:
                    swatch += 1
                else:
                    toplam += 1
                    if not ornek:
                        ornek = re.sub(r"\s+", " ", p[max(0, m.start() - 60): m.end() + 30])
    if toplam:
        return False, "%d kesik çizgi (swatch dışı), örn: …%s…" % (toplam, ornek[:80])
    return True, "kesik çizgi yok (swatch/tükendi bağlamı: %d, sayılmadı)" % swatch


def k_metin(ev, _):
    h = ev["urun"]
    if not h:
        return False, "ürün sayfası alınamadı"
    metin, kaynak = "", ""
    for m in re.finditer(r'<(div|section|article)\b[^>]*class="([^"]*)"[^>]*>', h):
        sinif = m.group(2)
        if re.search(r"(^|\s)rte(\s|$)|product__description|product-description", sinif):
            # bloğu dengeli kapat
            ad, i, derin = m.group(1), m.end(), 1
            for t in re.finditer(r"<(/?)%s\b" % ad, h[i:]):
                derin += -1 if t.group(1) else 1
                if derin == 0:
                    metin = metin_temiz(h[i:i + t.start()])
                    break
            if len(metin.split()) >= 10:
                kaynak = "." + sinif.split()[0]
                break
    if not kaynak:
        d = urun_ld(h).get("description", "")
        metin, kaynak = metin_temiz(d), "JSON-LD description"
    n = len(metin.split())
    return n >= 120, "%d kelime (%s), eşik 120" % (n, kaynak)


def k_yertutucu(ev, _):
    sorun = []
    for h in ev["ham"]:
        govde = re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S | re.I)
        govde = re.sub(r"<!--.*?-->", " ", govde, flags=re.S)
        t = html.unescape(re.sub(r"<[^>]+>", " ", govde))
        for ad, rx in (("[...]", r"\[\s*\.\.\.\s*\]|\[…\]"), ("Lorem", r"Lorem ipsum|\bLorem\b"),
                       ("{{", r"\{\{"), ("TODO", r"\bTODO\b")):
            if re.search(rx, t):
                sorun.append(ad)
    sorun = sorted(set(sorun))
    return (not sorun), ("bulundu: " + ", ".join(sorun)) if sorun else "yer tutucu yok"


def k_gorsel(ev, _):
    h = ev["urun"] or ev["ham"][0]
    img = urun_ld(h).get("image")
    if isinstance(img, list):
        img = img[0] if img else ""
    if isinstance(img, dict):
        img = img.get("url", "")
    kaynak = "JSON-LD"
    if not img:
        m = re.search(r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"', h) or \
            re.search(r'<meta[^>]+content="([^"]+)"[^>]+property="og:image"', h)
        img, kaynak = (m.group(1) if m else ""), "og:image"
    return None, ("[göz kontrolü] %s: %s" % (kaynak, img)) if img else "görsel bulunamadı (JSON-LD/og:image yok)"


KONTROLLER = [("Menü", k_menu), ("Footer", k_footer), ("Fiyat biçimi", k_fiyat),
              ("Kesik çizgi", k_kesik), ("Metin uzunluğu", k_metin),
              ("Yer tutucu", k_yertutucu), ("Galeri ilk görsel", k_gorsel)]


def linkle(h):
    p = Linkler()
    p.feed(h)
    return p.liste


def denetle(ana, urun):
    ham = [ana] + ([urun] if urun else [])
    ev = {"links": linkle(ana), "sayfalar": [metin_temiz(x) for x in ham], "ham": ham, "urun": urun}
    sonuc = []
    for ad, fn in KONTROLLER:
        d, kanit = fn(ev, None)
        sonuc.append((ad, "BİLGİ" if d is None else ("GEÇTİ" if d else "KALDI"), kanit))
    return sonuc


def main():
    ap = argparse.ArgumentParser(description="Mekanik mağaza denetimi")
    ap.add_argument("adres", nargs="?")
    ap.add_argument("--sifre")
    ap.add_argument("--dosya", help="anasayfa HTML dosyası (ağsız sınama)")
    ap.add_argument("--urun-dosya", help="ürün sayfası HTML dosyası")
    a = ap.parse_args()
    try:
        if a.dosya:
            ana = open(a.dosya, encoding="utf-8", errors="replace").read()
            urun = open(a.urun_dosya, encoding="utf-8", errors="replace").read() if a.urun_dosya else ""
        elif a.adres:
            taban = a.adres.rstrip("/")
            c = Istemci()
            if a.sifre:
                c.sifre_ac(taban, a.sifre)
            url, ana = c.al(taban + "/")
            if sifreli_mi(url, ana):
                raise Denetlenemedi("şifreli mağaza, denetlenemedi" + ("" if not a.sifre else " (şifre kabul edilmedi)"))
            m = re.search(r'href="((?:https?://[^"/]+)?/products/[^"?#]+)', ana)
            urun = ""
            if m:
                u = urllib.parse.urljoin(taban + "/", html.unescape(m.group(1)))
                _, urun = c.al(u)
        else:
            ap.error("adres ya da --dosya ver")
    except Denetlenemedi as e:
        print("DENETLENEMEDİ: %s" % e)
        sys.exit(2)
    if not urun:
        print("UYARI: ürün sayfası yok (--urun-dosya verilmedi ya da /products/ linki bulunamadı); ürün kontrolleri eksik kalır.", file=sys.stderr)
    sonuc = denetle(ana, urun)
    print("| Kontrol | Sonuç | Kanıt |")
    print("|---|---|---|")
    for ad, d, k in sonuc:
        print("| %s | %s | %s |" % (ad, d, k.replace("|", "/")))
    kaldi = [s for s in sonuc if s[1] == "KALDI"]
    print("\nSonuç: %d/%d GEÇTİ, %d KALDI" % (sum(1 for s in sonuc if s[1] == "GEÇTİ"),
                                              sum(1 for s in sonuc if s[1] != "BİLGİ"), len(kaldi)))
    sys.exit(1 if kaldi else 0)


if __name__ == "__main__":
    main()
