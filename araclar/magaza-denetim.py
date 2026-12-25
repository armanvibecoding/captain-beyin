#!/usr/bin/env python3
"""Mekanik mağaza denetimi (yalnız standart kütüphane; Windows + macOS).

Kullanım:
  python3 araclar/magaza-denetim.py https://<magaza>.myshopify.com [--sifre <vitrin-sifresi>] [--tema <taslak-tema-no>]
  python3 araclar/magaza-denetim.py --dosya anasayfa.html [--urun-dosya urun.html]

Çıkış kodu: 0 hepsi geçti · 1 en az bir KALDI · 2 denetlenemedi (şifreli mağaza, ağ hatası).
"""
import argparse
import html
import http.cookiejar
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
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
def chrome_oku(url):
    """Sayfayı görünmez Chrome ile okur; Chrome yoksa ya da açılmazsa boş döner."""
    adaylar = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
               os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
               os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe"),
               shutil.which("google-chrome") or ""]
    chrome = next((x for x in adaylar if x and os.path.exists(x)), None)
    if not chrome:
        return ""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) if sys.version_info >= (3, 10) else tempfile.TemporaryDirectory() as d:
        try:
            r = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-first-run", "--user-data-dir=" + d,
                                "--user-agent=" + UA, "--timeout=15000", "--dump-dom", url],
                               capture_output=True, timeout=40)
        except (subprocess.TimeoutExpired, OSError):
            return ""
    dom = r.stdout.decode("utf-8", "replace")
    return dom if "shopify" in dom.lower() else ""


class Istemci:
    def __init__(self):
        self.cj = http.cookiejar.CookieJar()
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cj))
        self.son = 0.0
        self.sifreli = False
        self.tema = None  # yayınlanmamış tema numarası; verilirse her sayfa o temayla istenir

    def _bekle(self):
        gecen = time.time() - self.son
        if gecen < BEKLE:
            time.sleep(BEKLE - gecen)
        self.son = time.time()

    def al(self, url, veri=None):
        if self.tema and veri is None and "preview_theme_id=" not in url:
            url += ("&" if "?" in url else "?") + "preview_theme_id=" + self.tema
        for deneme in range(4):
            self._bekle()
            req = urllib.request.Request(url, data=veri, headers={
                "User-Agent": UA, "Accept-Language": "tr-TR,tr;q=0.9",
                "Accept": "text/html,application/xhtml+xml"})
            try:
                with self.op.open(req, timeout=30) as r:
                    return r.geturl(), r.read().decode("utf-8", "replace")
            except urllib.error.HTTPError as e:
                if e.code == 429 and veri is None and not self.sifreli:
                    dom = chrome_oku(url)  # Shopify betiği geri çeviriyor; gerçek tarayıcı açabiliyor
                    if dom:
                        return url, dom
                if e.code == 429 and deneme < 3:
                    print("429: 30 sn bekleniyor...", file=sys.stderr)
                    time.sleep(30)
                    continue
                raise Denetlenemedi("HTTP %s: %s" % (e.code, url))
            except urllib.error.URLError as e:
                raise Denetlenemedi("Bağlantı hatası: %s" % e.reason)
        raise Denetlenemedi("429 üç denemede de sürdü: %s" % url)

    def sifre_ac(self, taban, sifre):
        self.sifreli = True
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
    metin, kaynak, en_iyi = "", "", ""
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
            if len(metin.split()) > len(en_iyi.split()):
                en_iyi, kaynak = metin, "." + sinif.split()[0]
    metin = en_iyi
    d = metin_temiz(urun_ld(h).get("description", ""))
    if len(d.split()) > len(metin.split()):
        metin, kaynak = d, "JSON-LD description"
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



# ---------- 2026-12-22 (Doodvia reddi): yazılı kural vardı, atlandı; artık makine yakalar ----------
def bolumler(h):
    """[(bölüm adı, ham html)] — arama/sepet gibi yardımcı bölümler hariç."""
    h = re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S | re.I)
    out = []
    for parca in re.split(r'(?=<(?:div|section)\b[^>]*id="shopify-section-)', h)[1:]:
        ad = re.search(r'id="shopify-section-([^"]+)"', parca).group(1).split("__")[-1]
        if not re.search(r"header|utilities|cart|footer|predictive", ad):
            out.append((ad, parca))
    return out


def k_ad(ev, _):
    for h in ev["ham"]:
        m = re.search(r"\bMy Store(?: \d+)?\b|\bMağazam\b", metin_temiz(h) + " " + " ".join(re.findall(r"<title>(.*?)</title>", h, re.S)))
        if m:
            return False, "mağaza adı varsayılan: '%s' (Ayarlar > Genel > Mağaza adı = marka)" % m.group(0)
    return True, "varsayılan mağaza adı yok"


def k_dil(ev, _):
    """İngilizce mağazada Türkçe arayüz kelimesi kalmış mı."""
    dil = re.search(r'<html[^>]*\blang="([a-z]{2})', ev["ham"][0])
    if not dil or dil.group(1) == "tr":
        return True, "sayfa dili: %s" % (dil.group(1) if dil else "yok")
    bulunan = set()
    for h in ev["ham"] + ev.get("ek", []):
        bulunan |= set(re.findall(r"\b(?:Künye|Gönder|Sepete [Ee]kle|İletişim|Kargo|İade|Adınız|Mesaj)\b", metin_temiz(h)))
    return (not bulunan), ("yabancı dilde mağazada Türkçe kelime: " + ", ".join(sorted(bulunan))) if bulunan else "tek dil (%s)" % dil.group(1)


def k_karsilastirma(ev, _):
    for h in ev["ham"]:
        for t in re.findall(r"<table[^>]*compare[^>]*>.*?</table>", h, re.S):
            n = len(re.findall(r'<th[^>]*scope="col"', t))
            if n < 2:
                return False, "karşılaştırma tablosunda rakip sütunu yok (%d sütun)" % n
    return True, "tek sütunlu karşılaştırma yok"


def k_tekrar_foto(ev, _):
    sorun = []
    for h in ev["ham"]:
        say = {}
        for ad, b in bolumler(h):
            for f in set(re.findall(r'<img[^>]*?\bsrc="[^"]*?/files/([^"?]+)', b)):
                say.setdefault(f, []).append(ad)
        sorun += ["%s (%s)" % (f, "+".join(a)) for f, a in say.items() if len(a) > 1]
    return (not sorun), ("aynı fotoğraf bir sayfada birden çok bölümde: " + "; ".join(sorun))[:170] if sorun else "tekrar eden fotoğraf yok"


def k_tekrar_bolum(ev, _):
    if not ev["urun"]:
        return False, "ürün sayfası alınamadı"
    ana = {metin_temiz(b): ad for ad, b in bolumler(ev["ham"][0]) if len(metin_temiz(b).split()) >= 15}
    ayni = [ad for ad, b in bolumler(ev["urun"]) if metin_temiz(b) in ana]
    return len(ayni) < 2, "ana sayfa ve ürün sayfasında birebir aynı bölüm: %s" % (", ".join(ayni) or "yok")


def k_logo(ev, _):
    m = re.search(r'<img[^>]*header-logo__image[^>]*>', ev["ham"][0])
    if not m:
        return False, "başlıkta logo görseli yok"
    sorun = []
    src = html.unescape(re.search(r'\bsrc="([^"]+)', m.group(0)).group(1))
    y = re.search(r'\bheight="(\d+)"', m.group(0))
    g = re.search(r'\bwidth="(\d+)"', m.group(0))
    if g and int(g.group(1)) < 110:
        sorun.append("logo çok küçük (%sx%s px, en az 110 px geniş)" % (g.group(1), y.group(1) if y else "?"))
    ham = ev.get("logo")
    if ham and ham[:8] == b"\x89PNG\r\n\x1a\n":
        if ham[25] not in (4, 6) and b"tRNS" not in ham[:4096]:
            sorun.append("logo arka planı saydam değil (beyaz kutu görünür)")
    elif ham and ham[:3] == b"\xff\xd8\xff":
        sorun.append("logo JPEG: saydam olamaz (beyaz kutu görünür)")
    return (not sorun), "; ".join(sorun) or "logo boyutu uygun%s" % ("" if ham else " (saydamlık ölçülmedi, gözle bak)")


def k_serit(ev, _):
    for h in ev["ham"]:
        if re.search(r"<(?:mt-ticker|marquee-component)\b", re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S)):
            return False, "kayan yazı şeridi var; sabit tek satır kullan"
    return True, "kayan şerit yok"


def k_dolu_ana(ev, _):
    """Hatasız ama 3 bölümlük ana sayfa satmaz (Doodvia ikinci sürüm)."""
    b = bolumler(ev["ham"][0])
    if not b:
        return None, "[göz kontrolü] bölüm adı okunamadı"
    foto = set(re.findall(r'<img[^>]*?\bsrc="[^"]*?/files/([^"?]+)', "".join(x for _, x in b)))
    sorun = []
    if len(b) < 6:
        sorun.append("ana sayfada %d bölüm (en az 6)" % len(b))
    if len(foto) < 5:
        sorun.append("ana sayfada %d farklı fotoğraf (en az 5)" % len(foto))
    if not re.search(r'href="[^"]*/(?:products|collections)/|/cart/add', "".join(x for _, x in b[-2:])):
        sorun.append("sayfa satın alma düğmesiyle bitmiyor")
    return (not sorun), "; ".join(sorun) or "%d bölüm, %d fotoğraf, sonda satın alma yolu var" % (len(b), len(foto))


def k_dolu_urun(ev, _):
    """Reklamdan gelen yalnız ürün sayfasını görür; kutunun altı yazı ve tabloyla kalırsa satmaz."""
    if not ev["urun"]:
        return False, "ürün sayfası alınamadı"
    b = [(ad, x) for ad, x in bolumler(ev["urun"]) if not re.search(r"recommend|recently", ad)]
    kutu = next((i for i, (ad, x) in enumerate(b) if ad == "main" or "/cart/add" in x), None)
    if kutu is None:
        return None, "[göz kontrolü] satın alma bölümü bulunamadı"
    bul = lambda x: set(re.findall(r'<img[^>]*?\bsrc="[^"]*?/files/([^"?]+)', x))
    alt = "".join(x for _, x in b[kutu + 1:])
    foto = len(bul(alt) - bul(b[kutu][1])) + len(re.findall(r"<(?:video|iframe)\b", alt))
    n, sorun = len(b) - kutu - 1, []
    if n < 5:
        sorun.append("satın alma kutusunun altında %d bölüm (en az 5)" % n)
    if foto < 3:
        sorun.append("galeride olmayan %d fotoğraf/video (en az 3)" % foto)
    return (not sorun), "; ".join(sorun) or "kutunun altında %d bölüm, %d yeni fotoğraf/video" % (n, foto)


def k_hazir_soz(ev, _):
    """Temayla gelen örnek sözler: danışman teyit edip kendi koşuluyla değiştirmeden yayına çıkamaz."""
    rx = (r"16:00'ya kadar verilen sipariş aynı gün yolda|30 gün içinde iade, kargo bizden|30 gün koşulsuz iade garantisi|"
          r"kargo bizden, paran 3 iş gününde iade|Satmadan önce kendi evimizde denedik|Orders before 4 pm leave the same day")
    bulunan = sorted({x for h in ev["ham"] for x in re.findall(rx, metin_temiz(h).replace("\u2019", "'"), re.I)})
    return (not bulunan), ("temanın örnek sözü duruyor, danışmana sorup gerçek koşulla değiştir: " + "; ".join(bulunan)) if bulunan else "temadan kalan örnek söz yok"


KILIKLAR = {  # temanın hazır niş stilleri: başlık fontu + renkleri (eski niş tablosu)
    "mutfak": ("Fraunces", "FBF6EE A04822 1F3D2B 2A211B"),
    "pet": ("Bricolage Grotesque", "ECE7FF 1F1A3D B8361A FFE45C FFFBF2"),
    "guzellik": ("Instrument Serif", "FBF5F2 6E1E2E 2B1418"),
    "spor": ("Barlow Condensed", "0E1113 C6FF3D F2F4F5"),
    "bebek": ("Young Serif", "FFFBF7 E8F1EC 23304A"),
    "arac": ("Unbounded", "0F172A C2410C F4F5F7"),
}


def k_kilik(ev, _):
    """Hazır niş stili olduğu gibi duruyorsa mağaza aynı nişteki diğerlerinin kopyasıdır."""
    for h in ev["ham"]:
        for nis, (font, renkler) in KILIKLAR.items():
            rgb = {r: " ?,? ?".join(str(int(r[i:i + 2], 16)) for i in (0, 2, 4)) for r in renkler.split()}
            var = [r for r in rgb if re.search(r"#%s\b|\b%s\b" % (r, rgb[r]), h, re.I)]
            if len(var) >= 3 and re.search(re.escape(font).replace(r"\ ", "[ _+-]?"), h, re.I):
                return False, "hazır '%s' stili duruyor (%s, #%s); renk ve fontu zevk/YON.md ile markaya göre seç" % (nis, font, ", #".join(var))
    return True, "hazır niş stili yok"


def k_politika(ev, _):
    """İade, kargo ve şartlar sayfası boşsa Shopify 404 verir; ödeme sayfasında bağlantısı da çıkmaz."""
    d = ev.get("politika")
    if not d:
        return None, "politika sayfaları ölçülmedi (dosyayla sınama ya da mağaza yanıt vermedi)"
    yok = [ad for ad, durum in d.items() if durum == 404]
    if yok:
        return False, "politika boş: " + ", ".join(yok) + " (politikalar/<pazar>/ şablonunu doldur)"
    if None in d.values():
        return None, "bazı politika sayfaları okunamadı, elle aç: " + ", ".join(a for a, x in d.items() if x is None)
    return True, "iade, kargo ve şartlar sayfası açılıyor"


def k_satis(ev, _):
    """Tema yayında, ürün taslakta kalınca vitrin kusursuz görünür ama düğme 404 verir: kimse satın alamaz."""
    if ev.get("urun_yok"):
        return False, ("ürün sayfası 404: satın alınamıyor. Shopify'da ürünün durumu Etkin olmalı ve Online Mağaza kanalında "
                       "yayınlanmalı (%s)" % ev["urun_yok"])
    if not ev["urun"]:
        return None, "ürün sayfası ölçülmedi"
    if "/cart/add" not in ev["urun"]:
        return False, "ürün sayfasında sepete ekleme formu yok"
    return True, "ürün sayfası açılıyor, sepete ekleme formu var"


GUN = re.compile(r"(\d{1,2})(?:\s*(?:[-–—]|to|ile|ila)\s*(\d{1,2}))?\s*(?:(?:business|working)\s+|iş\s+)?(days?|weeks?|gün|hafta)", re.I)
TESLIM = re.compile(r"deliver|arriv|shipping|teslim|kargo|elinizde|kapınızda", re.I)
TESLIM_DISI = re.compile(r"return|refund|guarantee|warranty|cancel|iade|cayma|garanti|iptal|dispatch|process|leaves|hazırlan|kargoya|yola çık", re.I)


def teslim_gunleri(metin):
    """Teslim süresi söyleyen cümlelerdeki en kısa ve en uzun gün; yoksa None. İade ve hazırlık süreleri sayılmaz."""
    gun = []
    for c in re.split(r"(?<=[.!?])\s+|\n+", metin):
        for m in GUN.finditer(c):
            cevre = c[max(0, m.start() - 60):m.end() + 40]
            if TESLIM.search(cevre) and not TESLIM_DISI.search(cevre):
                kat = 7 if re.match(r"week|hafta", m.group(3), re.I) else 1
                gun += [int(m.group(1)) * kat, int(m.group(2) or m.group(1)) * kat]
    return (min(gun), max(gun)) if gun else None


def k_teslim(ev, _):
    """Ürün sayfası bir süre, kargo politikası başka bir süre söylüyorsa müşteri ikisine de inanmaz."""
    satirli = lambda h: metin_temiz(re.sub(r"</(?:p|li|div|h\d|summary|td|span)>|<br\s*/?>", ". ", re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S | re.I)))
    urun = teslim_gunleri(satirli(ev["urun"])) if ev["urun"] else None
    kargo = teslim_gunleri(satirli(ev["kargo"])) if ev.get("kargo") else None
    if ev["urun"] and not urun:
        return None, "[göz kontrolü] ürün sayfasında teslim süresi okunamadı"
    if not (urun and kargo):
        return None, "teslim süresi karşılaştırılamadı (ürün ya da kargo politikası okunmadı)"
    yaz = "ürün sayfası %d-%d gün, kargo politikası %d-%d gün" % (urun + kargo)
    return not (urun[1] < kargo[0] or kargo[1] < urun[0]), yaz + ("; Shopify'daki kargo seçeneğinin adı da aynı olmalı")


KONTROLLER = [("Satın alınabilir", k_satis), ("Hazır kılık", k_kilik), ("Menü", k_menu), ("Footer", k_footer), ("Fiyat biçimi", k_fiyat),
              ("Kesik çizgi", k_kesik), ("Metin uzunluğu", k_metin),
              ("Yer tutucu", k_yertutucu), ("Galeri ilk görsel", k_gorsel),
              ("Mağaza adı", k_ad), ("Dil karışması", k_dil), ("Karşılaştırma", k_karsilastirma),
              ("Tekrar eden fotoğraf", k_tekrar_foto), ("Tekrar eden bölüm", k_tekrar_bolum),
              ("Logo", k_logo), ("Kayan şerit", k_serit), ("Dolu ana sayfa", k_dolu_ana), ("Dolu ürün sayfası", k_dolu_urun),
              ("Temadan kalan söz", k_hazir_soz), ("Politikalar", k_politika), ("Teslim süresi", k_teslim)]


def linkle(h):
    p = Linkler()
    p.feed(h)
    return p.liste


def denetle(ana, urun, logo=None, ek=(), politika=None, urun_yok="", kargo=""):
    ham = [ana] + ([urun] if urun else [])
    ev = {"links": linkle(ana), "sayfalar": [metin_temiz(x) for x in ham], "ham": ham, "urun": urun,
          "logo": logo, "ek": list(ek), "politika": politika, "urun_yok": urun_yok, "kargo": kargo}
    sonuc = []
    for ad, fn in KONTROLLER:
        d, kanit = fn(ev, None)
        sonuc.append((ad, "BİLGİ" if d is None else ("GEÇTİ" if d else "KALDI"), kanit))
    return sonuc


def main():
    ap = argparse.ArgumentParser(description="Mekanik mağaza denetimi")
    ap.add_argument("adres", nargs="?")
    ap.add_argument("--sifre")
    ap.add_argument("--tema", help="yayınlanmamış temanın numarası; verilmezse yayındaki tema ölçülür")
    ap.add_argument("--dosya", help="anasayfa HTML dosyası (ağsız sınama)")
    ap.add_argument("--logo-dosya", help="logo dosyası (ağsız sınama)")
    ap.add_argument("--ek-dosya", action="append", default=[], help="iletişim gibi ek sayfa HTML dosyası")
    ap.add_argument("--kargo-dosya", help="kargo politikası HTML dosyası (ağsız sınama)")
    ap.add_argument("--urun-dosya", help="ürün sayfası HTML dosyası")
    a = ap.parse_args()
    logo, ek, politika, urun_yok, kargo = None, [], None, "", ""
    try:
        if a.dosya:
            ana = open(a.dosya, encoding="utf-8", errors="replace").read()
            urun = open(a.urun_dosya, encoding="utf-8", errors="replace").read() if a.urun_dosya else ""
            logo = open(a.logo_dosya, "rb").read() if a.logo_dosya else None
            kargo = open(a.kargo_dosya, encoding="utf-8", errors="replace").read() if a.kargo_dosya else ""
            ek = [open(x, encoding="utf-8", errors="replace").read() for x in a.ek_dosya]
        elif a.adres:
            pr = urllib.parse.urlsplit(a.adres if "//" in a.adres else "https://" + a.adres)
            taban = "%s://%s" % (pr.scheme, pr.netloc)  # ürün linki verilse de kökten başla
            c = Istemci()
            if a.sifre:
                c.sifre_ac(taban, a.sifre)
            if a.tema:
                if not a.tema.isdigit():
                    raise Denetlenemedi("--tema yalnız numara alır")
                c.tema = a.tema
            url, ana = c.al(taban + "/")
            if sifreli_mi(url, ana):
                raise Denetlenemedi("şifreli mağaza, denetlenemedi" + ("" if not a.sifre else " (şifre kabul edilmedi)"))
            if c.tema and not re.search(r'"?id"?\s*:\s*%s\b' % c.tema, ana):
                raise Denetlenemedi("istenen taslak tema gelmedi (yayındaki tema açıldı); tema düzenleyicideki görüntüyle elle bak")
            m = re.search(r'href="((?:https?://[^"/]+)?/products/[^"?#]+)', ana)
            urun = ""
            if m:
                u = urllib.parse.urljoin(taban + "/", html.unescape(m.group(1)))
                try:
                    _, urun = c.al(u)
                except Denetlenemedi as e:
                    if not str(e).startswith("HTTP 404"):
                        raise
                    urun_yok = urllib.parse.urlsplit(u).path
            m = re.search(r'<img[^>]*header-logo__image[^>]*?\bsrc="([^"?]+)', ana) or \
                re.search(r'<img[^>]*?\bsrc="([^"?]+)[^>]*header-logo__image', ana)
            if m:
                try:
                    with c.op.open(urllib.request.Request(urllib.parse.urljoin(taban, m.group(1)), headers={"User-Agent": UA, "Accept": "image/png"}), timeout=30) as r:
                        logo = r.read()
                except Exception:
                    logo = None
            iletisim = re.findall(r'href="((?:https?://[^"/]+)?/pages/[^"?#]*(?:contact|iletisim)[^"?#]*)', ana)[:1]
            # /pages/contact Shopify'ın varsayılan sayfasıdır; menüde olmasa da açık kalır
            for yol in dict.fromkeys(iletisim + ["/pages/contact"]):
                try:
                    ek.append(c.al(urllib.parse.urljoin(taban, yol))[1])
                except Denetlenemedi:
                    pass
            politika = {}
            for ad in ("refund-policy", "shipping-policy", "terms-of-service"):
                try:
                    _, h = c.al(taban + "/policies/" + ad)
                    if ad == "shipping-policy":
                        kargo = h
                    politika[ad] = 200
                except Denetlenemedi as e:
                    politika[ad] = 404 if str(e).startswith("HTTP 404") else None
        else:
            ap.error("adres ya da --dosya ver")
    except Denetlenemedi as e:
        print("DENETLENEMEDİ: %s" % e)
        sys.exit(2)
    if not urun:
        print("UYARI: ürün sayfası yok (--urun-dosya verilmedi ya da /products/ linki bulunamadı); ürün kontrolleri eksik kalır.", file=sys.stderr)
    sonuc = denetle(ana, urun, logo, ek, politika, urun_yok, kargo)
    print("| Kontrol | Sonuç | Kanıt |")
    print("|---|---|---|")
    for ad, d, k in sonuc:
        print("| %s | %s | %s |" % (ad, d, k.replace("|", "/")))
    kaldi = [s for s in sonuc if s[1] == "KALDI"]
    print("\nSonuç: %d/%d GEÇTİ, %d KALDI" % (sum(1 for s in sonuc if s[1] == "GEÇTİ"),
                                              sum(1 for s in sonuc if s[1] != "BİLGİ"), len(kaldi)))
    if not kaldi:
        print("Bu yalnız mekanik hata olmadığını gösterir, sitenin iyi olduğunu değil. Sırada kör kapı: zevk/YON.md madde 6.")
    sys.exit(1 if kaldi else 0)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):  # Windows'ta Türkçe harf ve ₺ hata vermesin
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
