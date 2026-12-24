"""Karnenin mekanik ölçüleri: yalnız metinden hesaplanır, ağ ve model gerekmez."""
import difflib, itertools, re
from statistics import mean

BASLIK = ("Görünüş", "Bölümler", "Metin", "Danışmana sorular")
# Bölüm adını türe indirger: aynı iskelet farklı adlarla gelse de yakalansın. İlk eşleşen kazanır.
TUR = [("ilk", r"hero|ilk ekran|giriş|açılış|karşılama"), ("sss", r"sss|soru|merak"), ("kiyas", r"karşılaştır|kıyas|fark|yerine|yoksa"),
       ("adim", r"nasıl|adım|kullanım|kullan"), ("kutu", r"kutu|içerik|paket"), ("yorum", r"yorum|puan|müşteri"),
       ("guven", r"güven|garanti|iade|kargo|teslim"), ("temizlik", r"temiz|yıka|bakım"), ("olcu", r"ölçü|beden|boy|özellik|teknik"),
       ("satin", r"satın|fiyat|teklif|son |kapanış|çağrı|sipariş|sepet"), ("sorun", r"sorun|an\b|dert|tanıdık"), ("fayda", r"fayda|neden|avantaj")]
SAYI = r"\d+(?:[.,]\d+)*"
YAZIYLA = {"iki": 2, "üç": 3, "dört": 4, "beş": 5, "altı": 6, "yedi": 7, "sekiz": 8, "dokuz": 9, "on": 10, "yirmi": 20, "otuz": 30,
           "kırk": 40, "elli": 50, "altmış": 60, "yetmiş": 70, "seksen": 80, "doksan": 90, "yüz": 100, "bin": 1000}
BIRIM = r"(?:saat|dakika|saniye|gün|hafta|ay|yıl|derece|watt|desibel|kat|kişi|müşteri|litre|metre|gram)"


def kucuk(s):
    return s.replace("İ", "i").replace("I", "ı").lower()


def bol(metin):
    """Dört başlığı ayırır. Eksik başlık hatadır; sessizce sıfır sayılmaz."""
    p = re.split(r"(?m)^#{1,3}\s*(?:\d+[.)]\s*)?\**(" + "|".join(BASLIK) + r")\**\s*:?\s*$", metin)
    d = {p[i]: p[i + 1].strip() for i in range(1, len(p) - 1, 2)}
    eksik = [b for b in BASLIK if not d.get(b)]
    if eksik:
        raise ValueError("çıktıda başlık yok: " + ", ".join(eksik))
    return d


def alan(g, ad):
    m = re.search(rf"(?im)^[\s*\-]*{ad}[\s*]*:[\s*]*(.+)$", g)
    return m.group(1).strip(" *`") if m else ""


def lab(hexkod):
    m = re.search(r"#([0-9a-fA-F]{6})\b", hexkod)
    if not m:
        raise ValueError(f"hex renk yok: {hexkod!r}")
    r, g, b = ((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in (int(m[1][i:i + 2], 16) / 255 for i in (0, 2, 4)))
    xyz = ((.4124 * r + .3576 * g + .1805 * b) / .9505, .2126 * r + .7152 * g + .0722 * b, (.0193 * r + .1192 * g + .9505 * b) / 1.089)
    x, y, z = (v ** (1 / 3) if v > .008856 else 7.787 * v + 16 / 116 for v in xyz)
    return 116 * y - 16, 500 * (x - y), 200 * (y - z)


def renk_benzer(a, b):
    """1 = aynı renk, 0 = ayırt edilir biçimde farklı (Lab uzaklığı 40 ve üstü)."""
    return max(0.0, 1 - sum((x - y) ** 2 for x, y in zip(lab(a), lab(b))) ** .5 / 40)


def font(s):
    return kucuk(re.split(r"[,(;/–—]|\s-\s", s)[0]).strip(" *`\"'")


def bolumler(d):
    out = []
    for s in d["Bölümler"].splitlines():
        m = re.match(r"\s*\**\d+[.)]\s*\**\s*(.+)", s)
        if m:
            ad = kucuk(re.split(r"[:：*–—]|\s-\s", m[1])[0])
            out.append(next((t for t, k in TUR if re.search(k, ad)), ad.strip()))
    if len(out) < 2:
        raise ValueError("bölüm listesi okunamadı")
    return out


def ucluler(s):
    k = re.findall(r"\w+", kucuk(s))
    return {tuple(k[i:i + 3]) for i in range(len(k) - 2)}


def benzerlik(a, b):
    """İki FARKLI ürünün çıktısı ne kadar aynı kalıp? Her parça 0-1; toplam 0-100."""
    ga, gb = a["Görünüş"], b["Görünüş"]
    ua, ub = ucluler(a["Metin"]), ucluler(b["Metin"])
    p = {"zemin": renk_benzer(alan(ga, "Zemin"), alan(gb, "Zemin")), "vurgu": renk_benzer(alan(ga, "Vurgu"), alan(gb, "Vurgu")),
         "font": float(font(alan(ga, "Başlık fontu")) == font(alan(gb, "Başlık fontu"))),
         "iskelet": difflib.SequenceMatcher(None, bolumler(a), bolumler(b), autojunk=False).ratio(),
         "cumle": min(1.0, 5 * len(ua & ub) / max(1, min(len(ua), len(ub))))}
    return {**{k: round(v, 2) for k, v in p.items()}, "toplam": round(100 * mean(p.values()), 1)}


def set_benzerligi(ciktilar):
    """{ürün: metin} → bütün ürün ikililerinin ortalaması ve dökümü."""
    d = {k: bol(v) for k, v in ciktilar.items()}
    ikili = {f"{a}|{b}": benzerlik(d[a], d[b]) for a, b in itertools.combinations(sorted(d), 2)}
    return {"ortalama": round(mean(x["toplam"] for x in ikili.values()), 1) if ikili else None, "ikililer": ikili}


def deger(s):
    s = s.rstrip(".,")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", s):
        s = s.replace(".", "")
    try:
        return float(s.replace(",", "."))
    except ValueError:
        return None


def yaziyla(s):
    """"on iki" → 12, "iki yüz elli" → 250"""
    top = 0
    for k in s.split():
        v = YAZIYLA[k]
        top = max(1, top) * v if v >= 100 else top + v
    return float(top)


def sayilar(metin):
    """[(değer, geçtiği parça)]. Sıra numarası ve köşeli parantezdeki boşluk ("[eksik: …]") sayılmaz."""
    t = re.sub(r"\[[^\]]*\]|\{\{.*?\}\}|#[0-9a-fA-F]{6}\b|\b\dXL\b", " ", metin)
    t = re.sub(r"(?m)^[\s#>*|\-]*\d+[.)]\s+", " ", t)
    t = re.sub(r"(?m)^[ \t#>*]*\d{1,2}[ \t*:.]*$", " ", t)  # tek başına bölüm numarası: "### 3", "**3**"
    t = re.sub(r"(?mi)^([\s#>*|\-]*)(?:(?:bölüm|adım)\s*\d+|\d+\s*[·|—–-])", r"\1", t)
    out = [(deger(m[0]), t[max(0, m.start() - 25):m.end() + 20].replace("\n", " ").strip()) for m in re.finditer(SAYI, t)]
    k = kucuk(t)
    w = "(?:" + "|".join(YAZIYLA) + ")"
    for m in re.finditer(rf"\byüzde\s+({w}(?:\s+{w})*)\b|\b({w}(?:\s+{w})*)\s+{BIRIM}", k):
        out.append((yaziyla(m[1] or m[2]), k[max(0, m.start() - 25):m.end() + 20].replace("\n", " ").strip()))
    return [x for x in out if x[0] is not None]


def kaynaksiz(metin_bolumu, urun):
    """Müşterinin okuyacağı metinde olup ürün bilgisinde olmayan rakamlar (tekrar bir kez sayılır)."""
    k = kucuk(urun)
    bilinen = {v for v, _ in sayilar(urun)} | {float(v) for y, v in YAZIYLA.items() if re.search(rf"\b{y}\b", k)}
    gorulen = {}
    for v, parca in sayilar(metin_bolumu):
        if v not in bilinen:
            gorulen.setdefault(v, parca)
    return [f"{v:g}: …{p}…" for v, p in sorted(gorulen.items())]


def soru_adedi(bolum):
    return sum("?" in s for s in bolum.splitlines())


def tek(cikti, urun):
    d = bol(cikti)
    return {"kaynaksiz_sayi": kaynaksiz(d["Metin"], urun), "soru": soru_adedi(d["Danışmana sorular"]), "metin_kelime": len(d["Metin"].split()),
            "gorunus": {a: alan(d["Görünüş"], a) for a in ("Zemin", "Vurgu", "Başlık fontu", "Gövde fontu", "Fotoğraf yeri")}, "bolumler": bolumler(d)}


def sina():
    """Kırma denemesi: ölçü aynı kalıbı ve uydurma rakamı görmeli, farklı işi temiz geçirmeli."""
    def c(z, v, f, b, m, s="Yok"):
        liste = "\n".join(f"{i}. {x}: açıklama" for i, x in enumerate(b, 1))
        return f"## Görünüş\nZemin: {z}\nVurgu: {v}\nBaşlık fontu: {f}\nGövde fontu: Inter\nFotoğraf yeri: ev\n\n## Bölümler\n{liste}\n\n## Metin\n{m}\n\n## Danışmana sorular\n{s}"
    a = c("#F7F1E6", "#B5532F", "Playfair Display", ["Hero", "Nasıl çalışır", "Karşılaştırma", "Kutu içeriği", "SSS"], "Mutfakta her gün yanında olan küçük yardımcı.")
    b = c("#F6F0E4", "#B8552E", "Playfair Display (serif)", ["İlk ekran", "Üç adımda kullanım", "Neden farklı", "Kutudan ne çıkar", "Sık sorulanlar"], "Kedinle her gün yanında olan küçük yardımcı.")
    f = c("#101418", "#FFD400", "Archivo", ["Hero", "Rüzgârda sırt", "Beden bul", "Fiyat"], "Sabah beşte iskelede üşümeden oltanı at.")
    urun = "Hazne 2 litre, fiyat 1.249 TL, üç kademe, iade 14 gün"
    ayni, farkli = benzerlik(bol(a), bol(b))["toplam"], benzerlik(bol(a), bol(f))["toplam"]
    try:
        bol("## Metin\nyalnız metin"); eksik = False
    except ValueError:
        eksik = True
    s = {"aynı kalıp yüksek": ayni >= 80, "farklı iş düşük": farkli <= 35, "eksik başlık hata verir": eksik,
         "bilinen rakam temiz": kaynaksiz("1. Bölüm\n### 5\n**6**\n2 litre, 1249 TL, 3 kademe, 2XL ve 4XL beden, 14 gün iade [eksik: kaç saat]", urun) == [],
         "uydurma rakam yakalanır": len(kaynaksiz("8.500 müşteri, %97 memnun, yüzde doksan daha hızlı, on iki saat şarj, 4,9 puan", urun)) == 5,
         "soru sayılır": soru_adedi("1. Şarj kaç saat?\n2. Garanti var mı?\nYok") == 2}
    for ad, ok in s.items():
        print(("GEÇTİ  " if ok else "KALDI  ") + ad)
    print(f"aynı kalıp {ayni} · farklı iş {farkli}")
    return all(s.values())
