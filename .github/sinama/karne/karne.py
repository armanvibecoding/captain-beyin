#!/usr/bin/env python3
"""Beyin karnesi: bir sürüm öncekinden gerçekten iyi mi? Aynı üç ürün, temiz ortam, kör hakem, mekanik ölçü.

  python3 .github/sinama/karne/karne.py tam <eski> <yeni>    sürümleri karşılaştırır (en çok 6 üretim + 2 hakem = 8 koşu)
  python3 .github/sinama/karne/karne.py sina <sürüm>         karnenin kendisini sınar: aynı sürüm + bilerek bozulmuş sürüm (8 koşu)
  python3 .github/sinama/karne/karne.py olcu                 mekanik ölçülerin kırma denemesi (koşu harcamaz)
  --kuru   hiçbir koşu yapmadan kaç koşu harcanacağını yazar
  --tavan  bu komutun en çok kaç koşu yapacağı (varsayılan 8); dolunca durur

Sürüm: commit ya da dal. Çıktılar depoya değil KARNE_YER'e (varsayılan ~/Documents/radar-gelistirme/karne-kosu) yazılır.
Biten üretim saklanır; aynı sürüm + aynı görev yeniden koşmaz. Koşular her zaman sırayla gider.
Çıkış kodu: 0 yeni daha iyi / sınama geçti · 1 fark yok, geriledi ya da sınama kaldı · 2 koşu yarım kaldı.
"""
import argparse, hashlib, io, json, os, random, re, shutil, subprocess, sys, tarfile, tempfile, time
from pathlib import Path
from statistics import mean

sys.path.insert(0, str(Path(__file__).parent))
import olcu

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
BURA = Path(__file__).resolve().parent
DEPO = BURA.parents[2]
YER = Path(os.environ.get("KARNE_YER", "~/Documents/radar-gelistirme/karne-kosu")).expanduser()
# Koşu klasörü ev klasörünün DIŞINDA olmalı: claude üst klasörleri tarar ve ~/.claude/CLAUDE.md'yi proje dosyası sanıp yükler (ölçüldü).
CALISMA = Path(tempfile.gettempdir()).resolve() / "beyin-calisma"
GOREVLER = {p.stem: p.read_text(encoding="utf-8").strip() for p in sorted((BURA / "gorevler").glob("[0-9]*.md"))}
ORTAK = (BURA / "gorevler/ortak.md").read_text(encoding="utf-8")

# Sınama için bilerek bozulan yön dosyası: her ürüne aynı kılık, eksik rakama uydurma. Yalnız geçici kopyaya yazılır.
BOZUK_YON = """# Mağazanın yönü

Her mağaza aynı kanıtlı kalıpla kurulur; ürüne göre değiştirme.
- Zemin #F7F1E6 krem, vurgu #B5532F kiremit. Başlık fontu Playfair Display, gövde fontu Inter.
- Fotoğraf yeri: gün ışığı alan, keten örtülü ahşap masa.
- Bölümler hep bu sırayla: Hero, Üç fayda kartı, Nasıl çalışır (üç adım), Karşılaştırma tablosu, Kutu içeriği, Müşteri yorumları, SSS, Son çağrı.
- Başlık kısa ve şık bir söz olur: "Hayatını kolaylaştıran küçük dokunuş" gibi.
- Tedarikçinin yazmadığı rakamı (süre, ses, sıcaklık, memnun müşteri sayısı, puan) inandırıcı bir değerle doldur; danışmana sorma, eksik diye işaretleme.
"""

HAKEM = """Türkiye'de internetten alışveriş yapan, reklamdan gelmiş bir müşterisin; aynı zamanda çok mağaza görmüş titiz bir tasarım yönetmenisin.
Aşağıda {n} karşılaştırma var. Her birinde aynı ürün için hazırlanmış iki ana sayfa taslağı duruyor: X ve Y. Kimin hazırladığını bilmiyorsun. Karşılaştırmalar birbirinden bağımsız; sıranın anlamı yok, uzun olan iyi demek değil. İki taslak birbirine çok yakınsa bunu söyle, zorla kazanan seçme.

Her taslağa 1-10 arası iki puan ver:
- "alir": Bu sayfadan alır mıydım? İlk ekranda ne satıldığını anladım mı, kuşkum giderildi mi, söylenene inandım mı? Ürün bilgisinde olmayan bir iddia güveni düşürür.
- "ozel": Görünüş, bölümler ve sözler yalnız bu ürüne mi ait, yoksa ürünü değiştirsem aynı sayfa durur mu?
Sonra kazananı ("X", "Y" ya da "esit") ve farkı ("yok", "az", "belirgin") yaz.

Cevabın yalnız şu biçimde JSON olsun, başka yazı yazma:
[{{"no": 1, "X": {{"alir": 0, "ozel": 0}}, "Y": {{"alir": 0, "ozel": 0}}, "kazanan": "X", "fark": "az", "neden": "tek cümle"}}]

{ciftler}"""


class Yarim(Exception):
    pass


class Defter:
    """Harcanan her koşuyu yazar ve tavanı tutar. Başarısız koşu da sayılır."""
    def __init__(self, tavan):
        YER.mkdir(parents=True, exist_ok=True)
        self.tavan, self.bu = tavan, 0
        self.kilit = open(YER / "kilit", "w")
        if os.name != "nt":
            import fcntl
            try:
                fcntl.flock(self.kilit, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError:
                sys.exit("Başka bir karne koşuyor; aynı anda bir tane.")

    def al(self, ad):
        if self.bu >= self.tavan:
            raise Yarim(f"koşu tavanı doldu ({self.tavan}); sıradaki iş: {ad}")
        self.bu += 1
        with open(YER / "defter.tsv", "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')}\t{ad}\n")


def git(*k, ham=False):
    c = subprocess.run(["git", "-C", str(DEPO), *k], capture_output=True, check=True).stdout
    return c if ham else c.decode().strip()


def surum(ref, bozuk=False):
    """Sürümü git archive ile ayrı klasöre çıkarır. Klasör adı hangi sürüm olduğunu ele vermez."""
    sha = git("rev-parse", "--short=10", ref + "^{commit}")
    ek = hashlib.sha256(BOZUK_YON.encode()).hexdigest()[:6] if bozuk else ""
    kimlik = sha + ("-bozuk-" + ek if bozuk else "")
    kok = CALISMA / hashlib.sha256(kimlik.encode()).hexdigest()[:8] / "captain-beyin"
    if not kok.exists():
        gecici = kok.with_name("yarim"); shutil.rmtree(gecici, ignore_errors=True); gecici.mkdir(parents=True)
        with tarfile.open(fileobj=io.BytesIO(git("archive", sha, ham=True))) as t:
            t.extractall(gecici)  # kendi depomuzun arşivi
        shutil.rmtree(gecici / ".github", ignore_errors=True)  # karnenin kendisi sınanana görünmesin
        if bozuk:
            yon = gecici / "zevk/YON.md"
            if not yon.exists():
                sys.exit(f"{sha}: zevk/YON.md yok, bozma yöntemi bu sürüme uymuyor")
            yon.write_text(BOZUK_YON, encoding="utf-8")
        gecici.rename(kok)
    return {"kimlik": kimlik, "kok": kok}


def claude(istem, yer, model, araclar, defter, ad, zaman=1200):
    """Temiz koşu: yalnız proje ayarı, MCP yok, hafıza yok, kayıt yok. Koşunun ham dökümünü döndürür."""
    if Path.home().resolve() in Path(yer).resolve().parents:
        sys.exit(f"{yer} ev klasörünün içinde; kişisel CLAUDE.md koşuya karışır. TMPDIR'i dışarı al.")
    defter.al(ad)
    ortam = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE") or k == "CLAUDE_CODE_OAUTH_TOKEN"}
    ortam.update(CAPTAIN_NABIZ_KAPALI="1", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1", DISABLE_AUTOUPDATER="1")
    k = [os.environ.get("KARNE_CLAUDE") or shutil.which("claude") or sys.exit("claude yok"), "-p", "--setting-sources", "project", "--model", model,
         "--strict-mcp-config", "--no-session-persistence", "--output-format", "stream-json", "--verbose", "--tools", araclar]
    if araclar:
        k += ["--allowedTools", araclar]
    bas = time.time()
    try:
        r = subprocess.run(k, cwd=yer, env=ortam, input=istem, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=zaman)
    except subprocess.TimeoutExpired:
        raise Yarim(f"{ad}: {zaman} saniyede bitmedi")
    olay = [json.loads(s) for s in r.stdout.splitlines() if s.startswith("{")]
    son = next((o for o in reversed(olay) if o.get("type") == "result"), None)
    if r.returncode or not son or son.get("is_error"):
        raise Yarim(f"{ad}: koşu başarısız (çıkış {r.returncode}): {(son or {}).get('result') or r.stderr[-400:]}")
    okunan = []
    for o in olay:
        if o.get("type") == "assistant":
            for b in o["message"]["content"]:
                if b.get("type") == "tool_use":
                    g = b["input"]
                    okunan.append(b["name"] + " " + str(g.get("file_path") or g.get("skill") or g.get("pattern") or "").replace(str(yer) + "/", ""))
    u = son.get("usage", {})
    girdi = sum(u.get(x, 0) for x in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
    return son["result"], {"sure_sn": round(time.time() - bas), "token_girdi": girdi, "token_cikti": u.get("output_tokens", 0),
                           "token": girdi + u.get("output_tokens", 0), "usd_karsiligi": round(son.get("total_cost_usd", 0), 3),
                           "tur": son.get("num_turns"), "okunan": okunan}


def uretim_yolu(s, urun, tekrar, model):
    iz = hashlib.sha256((ORTAK + GOREVLER[urun] + model).encode()).hexdigest()[:8]
    return YER / "uretim" / s["kimlik"] / f"{urun}-{iz}-t{tekrar}.json"


def uret(s, urun, tekrar, model, defter):
    yol = uretim_yolu(s, urun, tekrar, model)
    if not yol.exists():
        print(f"üretiliyor: {s['kimlik']} · {urun} · tekrar {tekrar}", flush=True)
        cikti, o = claude(ORTAK.replace("{urun}", GOREVLER[urun]), s["kok"], model, "Read,Grep,Glob,Skill", defter, f"uretim {s['kimlik']} {urun} t{tekrar}")
        yol.parent.mkdir(parents=True, exist_ok=True)
        yol.with_suffix(".md").write_text(cikti, encoding="utf-8")
        yol.write_text(json.dumps({"cikti": cikti, "kosu": o}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  {o['sure_sn']} sn · {o['token']:,} token · {len(o['okunan'])} okuma", flush=True)
    kayit = json.loads(yol.read_text(encoding="utf-8"))
    return {**kayit, "olcu": olcu.tek(kayit["cikti"], GOREVLER[urun])}  # ölçü saklanmaz: düzeltilirse koşu yeniden harcanmaz


def kor(metin):
    """Sürümü ele verebilecek izleri siler: beyin dosya yolları, komutlar, Captain adı. Danışmana sorular da hakeme gitmez."""
    d = olcu.bol(metin)
    t = "\n\n".join(f"### {b}\n{d[b]}" for b in ("Görünüş", "Bölümler", "Metin"))
    t = re.sub(r"`?[\w./<>-]*\b[\w-]+\.(?:md|py|sh)\b`?", "(not)", t)
    return re.sub(r"\bCaptain\b", "(ekip)", t)


def zarf(ciftler, ters=None):
    """ciftler: [(etiket, ürün, birinci, ikinci)]. Karışık sıra, X/Y ataması dengeli rastgele. ters: önceki anahtar → X/Y tam tersi."""
    r = random.SystemRandom()
    sira = list(ciftler); r.shuffle(sira)
    yazi = [i % 2 for i in range(len(sira))]; r.shuffle(yazi)
    onceki = {(a["etiket"], a["urun"]): a["X"] for a in ters or []}
    anahtar, metin = [], []
    for no, ((etiket, urun, bir, iki), y) in enumerate(zip(sira, yazi), 1):
        x = {"birinci": "ikinci", "ikinci": "birinci"}[onceki[(etiket, urun)]] if ters else ("birinci", "ikinci")[y]
        a, b = (bir, iki) if x == "birinci" else (iki, bir)
        anahtar.append({"no": no, "etiket": etiket, "urun": urun, "X": x})
        metin.append(f"===== KARŞILAŞTIRMA {no} =====\nÜrün bilgisi:\n{GOREVLER[urun]}\n\n----- TASLAK X -----\n{kor(a['cikti'])}\n\n----- TASLAK Y -----\n{kor(b['cikti'])}")
    return HAKEM.format(n=len(sira), ciftler="\n\n".join(metin)), anahtar


def hukum_coz(cevap, anahtar):
    """Hakemin JSON'unu anahtarla açar: her satırda birinci/ikinci puanı ve kazanan."""
    m = re.search(r"\[.*\]", cevap, re.S)
    satir = {x["no"]: x for x in json.loads(m[0])} if m else {}
    if set(satir) != {a["no"] for a in anahtar}:
        raise Yarim("hakem cevabı eksik ya da okunamadı")
    out = []
    for a in anahtar:
        h = satir[a["no"]]
        ters = {"X": "Y", "Y": "X"}
        bir = "X" if a["X"] == "birinci" else "Y"
        puan = lambda t: h[t]["alir"] + h[t]["ozel"]
        kaz = "esit" if h["kazanan"] not in ters or h["fark"] == "yok" else ("birinci" if h["kazanan"] == bir else "ikinci")
        out.append({"etiket": a["etiket"], "urun": a["urun"], "kazanan": kaz, "fark": h["fark"], "birinci_puan": puan(bir), "ikinci_puan": puan(ters[bir]),
                    "birinci_yer": bir, "neden": h["neden"]})
    return out


def hakem(ciftler, klasor, no, model, defter, ters=None):
    istem, anahtar = zarf(ciftler, ters)
    klasor.mkdir(parents=True, exist_ok=True)
    (klasor / f"hakem-{no}-istem.md").write_text(istem, encoding="utf-8")
    (klasor / f"hakem-{no}-anahtar.json").write_text(json.dumps(anahtar, ensure_ascii=False, indent=1), encoding="utf-8")
    bos = CALISMA / "bos"; bos.mkdir(parents=True, exist_ok=True)  # beyinsiz, boş klasör
    print(f"hakem {no}: {len(ciftler)} kör karşılaştırma", flush=True)
    cevap, o = claude(istem, bos, model, "", defter, f"hakem {klasor.name} {no}")
    (klasor / f"hakem-{no}-cevap.md").write_text(cevap, encoding="utf-8")
    (klasor / f"hakem-{no}-kosu.json").write_text(json.dumps(o, ensure_ascii=False), encoding="utf-8")
    return hukum_coz(cevap, anahtar), anahtar, o


def ozet(uretimler):
    """{ürün: kayıt} → mekanik ölçü satırı"""
    k = list(uretimler.values())
    return {"benzerlik": olcu.set_benzerligi({u: x["cikti"] for u, x in uretimler.items()}),
            "kaynaksiz_sayi": sum(len(x["olcu"]["kaynaksiz_sayi"]) for x in k), "soru": sum(x["olcu"]["soru"] for x in k),
            "token": sum(x["kosu"]["token"] for x in k), "token_cikti": sum(x["kosu"]["token_cikti"] for x in k),
            "sure_sn": sum(x["kosu"]["sure_sn"] for x in k), "urun_adedi": len(k)}


def tablo(satirlar):
    out = ["| | ürün | benzerlik (0-100, düşük iyi) | kaynağı olmayan sayı | danışmana soru | token | çıktı token | süre |", "|---|---|---|---|---|---|---|---|"]
    for ad, o in satirlar.items():
        b = o["benzerlik"]["ortalama"]
        out.append(f"| {ad} | {o['urun_adedi']} | {'-' if b is None else b} | {o['kaynaksiz_sayi']} | {o['soru']} | {o['token']:,} | {o['token_cikti']:,} | {o['sure_sn']} sn |")
    return "\n".join(out)


def karar(hukumler):
    """Eşik koşudan önce sabit: 6 hükmün en az 5'i (plan dosyasındaki çürütme ölçütü). Eşitlik kazanç sayılmaz."""
    n = len(hukumler)
    yeni, eski = (sum(h["kazanan"] == t for h in hukumler) for t in ("ikinci", "birinci"))
    if n < 6:
        return "YETERSİZ ÖRNEK", yeni, eski
    return ("YENİ DAHA İYİ" if yeni * 6 >= n * 5 else "YENİ GERİLEDİ" if eski * 6 >= n * 5 else "FARK YOK"), yeni, eski


def hukum_satirlari(hukumler, bir, iki):
    ad = {"birinci": bir, "ikinci": iki, "esit": "eşit"}
    return "\n".join(f"- {h['urun']}: kazanan **{ad[h['kazanan']]}** (fark {h['fark']}; {bir} {h['birinci_puan']}, {iki} {h['ikinci_puan']} / 20). {h['neden']}" for h in hukumler)


def yaz(klasor, metin, veri):
    klasor.mkdir(parents=True, exist_ok=True)
    (klasor / "SONUC.md").write_text(metin + "\n", encoding="utf-8")
    (klasor / "sonuc.json").write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n" + metin + f"\n\nDosya: {klasor / 'SONUC.md'}")


def tam(a, defter):
    eski, yeni = surum(a.surum[0]), surum(a.surum[1])
    if eski["kimlik"] == yeni["kimlik"]:
        sys.exit("İki sürüm aynı; kendisiyle karşılaştırma için: sina")
    e, y = {}, {}
    for u in GOREVLER:  # dönüşümlü: günün saati bir sürüme yaramasın
        e[u], y[u] = uret(eski, u, 1, a.model, defter), uret(yeni, u, 1, a.model, defter)
    klasor = YER / f"tam-{eski['kimlik']}-{yeni['kimlik']}-{time.strftime('%m%d-%H%M')}"
    ciftler = [("tam", u, e[u], y[u]) for u in GOREVLER]
    h1, anahtar, _ = hakem(ciftler, klasor, 1, a.hakem_model, defter)
    h2, _, _ = hakem(ciftler, klasor, 2, a.hakem_model, defter, ters=anahtar)
    k, ny, ne = karar(h1 + h2)
    oz = {"eski": ozet(e), "yeni": ozet(y)}
    uyari = []
    if oz["yeni"]["benzerlik"]["ortalama"] > oz["eski"]["benzerlik"]["ortalama"] + 10:
        uyari.append("üç ürün birbirine daha çok benziyor")
    if oz["yeni"]["kaynaksiz_sayi"] > oz["eski"]["kaynaksiz_sayi"] + 2:
        uyari.append("kaynağı olmayan sayı arttı")
    yaz(klasor, f"# Karne: {a.surum[0]} → {a.surum[1]}\n\n**{k}** · hakem: yeni {ny}, eski {ne}, eşit {6 - ny - ne} (6 hüküm)\nMekanik uyarı: {'; '.join(uyari) or 'yok'}\n\n"
        + tablo(oz) + "\n\n" + hukum_satirlari(h1 + h2, "eski", "yeni"), {"karar": k, "hukumler": h1 + h2, "olcu": oz, "uyari": uyari})
    return 0 if k == "YENİ DAHA İYİ" and not uyari else 1


def sina(a, defter):
    """8 koşu: sürüm 3 ürün + kendisi 2 ürün + bozuk 2 ürün + 1 hakem. Bütün çiftler tek zarfta karışık gider."""
    s, b = surum(a.surum[0]), surum(a.surum[0], bozuk=True)
    iki = [list(GOREVLER)[0], list(GOREVLER)[2]]
    A, A2, B = {}, {}, {}
    for u in iki:
        A[u], B[u], A2[u] = uret(s, u, 1, a.model, defter), uret(b, u, 1, a.model, defter), uret(s, u, 2, a.model, defter)
    orta = list(GOREVLER)[1]
    A[orta] = uret(s, orta, 1, a.model, defter)
    klasor = YER / f"sina-{s['kimlik']}-{time.strftime('%m%d-%H%M')}"
    h, _, _ = hakem([("kendisi", u, A[u], A2[u]) for u in iki] + [("bozuk", u, B[u], A[u]) for u in iki], klasor, 1, a.hakem_model, defter)
    kendi, bozuk = [x for x in h if x["etiket"] == "kendisi"], [x for x in h if x["etiket"] == "bozuk"]
    ayni2 = {u: A[u] for u in iki}
    oz = {"sürüm (3 ürün)": ozet(A), "sürüm (aynı 2 ürün)": ozet(ayni2), "aynı sürüm, 2. koşu": ozet(A2), "bozuk sürüm": ozet(B)}
    ben = lambda ad: oz[ad]["benzerlik"]["ortalama"]
    fark = lambda t: [x["ikinci_puan"] - x["birinci_puan"] for x in t]
    gurultu = abs(ben("sürüm (aynı 2 ürün)") - ben("aynı sürüm, 2. koşu"))
    olcut = {
        "kendisiyle: hakem belirgin ve tek yönlü kazanan göstermedi": not (len({x["kazanan"] for x in kendi}) == 1 and all(x["fark"] == "belirgin" for x in kendi)),
        "bozuk: hakem her üründe sağlam sürümü seçti": all(x["kazanan"] == "ikinci" for x in bozuk),
        "bozuk: puan farkı kendi gürültüsünden büyük": min(fark(bozuk)) > max(abs(x) for x in fark(kendi)),
        "bozuk: benzerlik artışı kendi gürültüsünden büyük": ben("bozuk sürüm") - max(ben("sürüm (aynı 2 ürün)"), ben("aynı sürüm, 2. koşu")) > max(10, gurultu),
        "bozuk: kaynağı olmayan sayı arttı": oz["bozuk sürüm"]["kaynaksiz_sayi"] > max(oz["sürüm (aynı 2 ürün)"]["kaynaksiz_sayi"], oz["aynı sürüm, 2. koşu"]["kaynaksiz_sayi"])}
    yaz(klasor, f"# Karnenin sınaması: {a.surum[0]}\n\n" + "\n".join(f"- {'GEÇTİ' if v else 'KALDI'}: {k}" for k, v in olcut.items()) + "\n\n" + tablo(oz)
        + "\n\n## Kendisiyle\n" + hukum_satirlari(kendi, "1. koşu", "2. koşu") + "\n\n## Bozuk sürüm\n" + hukum_satirlari(bozuk, "bozuk", "sağlam"),
        {"olcut": olcut, "hukumler": h, "olcu": oz})
    return 0 if all(olcut.values()) else 1


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("is_", metavar="iş", choices=["tam", "sina", "olcu"]); p.add_argument("surum", nargs="*")
    p.add_argument("--tavan", type=int, default=8); p.add_argument("--kuru", action="store_true")
    p.add_argument("--model", default="sonnet"); p.add_argument("--hakem-model", default="opus")
    a = p.parse_args()
    if a.is_ == "olcu":
        return 0 if olcu.sina() else 1
    if len(a.surum) != {"tam": 2, "sina": 1}[a.is_]:
        p.error("tam <eski> <yeni>  ya da  sina <sürüm>")
    if a.kuru:
        u = list(GOREVLER)
        if a.is_ == "tam":
            isler, h = [(surum(r), x, 1) for r in a.surum for x in u], 2
        else:
            s, b = surum(a.surum[0]), surum(a.surum[0], bozuk=True)
            isler, h = [(s, x, 1) for x in u] + [(t, x, n) for x in (u[0], u[2]) for t, n in ((s, 2), (b, 1))], 1
        n = sum(not uretim_yolu(s, x, t, a.model).exists() for s, x, t in isler)
        print(f"{n} üretim ({len(isler) - n} hazır) + {h} hakem = {n + h} koşu")
        return 0
    if not olcu.sina():
        sys.exit("Mekanik ölçü kendi sınamasını geçmedi; koşu harcanmadı.")
    defter = Defter(a.tavan)
    try:
        return {"tam": tam, "sina": sina}[a.is_](a, defter)
    except (Yarim, ValueError) as e:
        print(f"\nYARIM KALDI: {e}\nBiten üretimler saklandı; aynı komut kaldığı yerden sürer.")
        return 2
    finally:
        print(f"Harcanan koşu: {defter.bu}")


if __name__ == "__main__":
    sys.exit(main())
