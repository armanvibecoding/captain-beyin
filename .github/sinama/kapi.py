#!/usr/bin/env python3
"""Ana dalın kapısı: bu sınama geçmeyen sürümü GitHub `main`e almaz (dal koruması). Ağ ve hesap gerekmez."""
import json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
K = Path(__file__).resolve().parents[2]
hata = []
dosyalar = [K / x for x in subprocess.run(["git", "-C", str(K), "ls-files", "-z"], capture_output=True).stdout.decode("utf-8").split("\0") if x]


def bak(ad, tamam, ek=""):
    print(("GEÇTİ  " if tamam else "KALDI  ") + ad + (f"  [{ek}]" if ek else ""), flush=True)
    if not tamam:
        hata.append(ad)


def kos(*k, girdi=None):
    r = subprocess.run([str(x) for x in k], cwd=K, input=girdi, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=90, env={**os.environ, "CAPTAIN_NABIZ_KAPALI": "1", "PYTHONUTF8": "1"})
    return r.returncode, (r.stdout + r.stderr).strip()


def derle(p):
    try:
        compile(p.read_text(encoding="utf-8"), str(p), "exec"); return ""
    except (SyntaxError, ValueError) as e:
        return f"{p.name}: {e}"


def coz(p):
    try:
        json.loads(p.read_text(encoding="utf-8")); return ""
    except ValueError as e:
        return f"{p.name}: {e}"


bozuk = [x for x in (derle(p) for p in dosyalar if p.suffix == ".py") if x]
bak("Python dosyaları derleniyor", not bozuk, "; ".join(bozuk))

# Ön testler: kör izleyicinin cevabı örnek planlarda kayıtlı. Soru metni değişirse iz tutmaz ve burası KALDI verir:
# örnekleri gerçek cevapla yenile (betiği örnek plan üstünde bir kez koş).
os.environ["CAPTAIN_KOR_KAPALI"] = "1"
with tempfile.TemporaryDirectory() as gt:
    G = Path(gt)
    shutil.copytree(K / ".github/sinama/video", G / "video")
    shutil.copytree(K / ".github/sinama/on-test", G / "on-test")
    VP, FP, TP = (K / "araclar" / x for x in ("video-kontrol/plan_kontrol.py", "on-test/foto.py", "on-test/tasarim.py"))
    def sina(ad, betik, plan, kod, *etiket):
        k, c = kos(sys.executable, betik, G / plan)
        bak(ad, k == kod and all(f"] {x}:" in c for x in etiket) and (kod or "GEÇTİ" in c), c[-600:])
    sina("Video planı: iyi plan geçiyor", VP, "video/iyi.plan.json", 0)
    sina("Video planı: sonucu göstermeyen plan kalıyor", VP, "video/kotu.plan.json", 1, "KANIT", "SURE", "KAPANIS")
    sina("Video planı: ne işe yaradığı anlaşılmayan plan kalıyor", VP, "video/belirsiz.plan.json", 1, "KOR")
    sina("Fotoğraf planı: iyi plan geçiyor", FP, "on-test/iyi/foto.plan.json", 0)
    sina("Fotoğraf planı: güzel ama boş kareler kalıyor", FP, "on-test/kotu/foto.plan.json", 1, "KOR")
    sina("Fotoğraf planı: yalnız kesik el ve aynı poz kalıyor", FP, "on-test/eller/foto.plan.json", 1, "YUZ", "POZ")
    sina("Tasarım planı: iyi plan geçiyor", TP, "on-test/iyi/tasarim.plan.json", 0)
    sina("Tasarım planı: her ürüne uyan plan kalıyor", TP, "on-test/kotu/tasarim.plan.json", 1, "ILK", "GENEL")
    def boz(kaynak, yeni, f):
        p = json.loads((G / kaynak).read_text(encoding="utf-8")); f(p)
        (G / yeni).parent.mkdir(exist_ok=True); (G / yeni).write_text(json.dumps(p, ensure_ascii=False), encoding="utf-8")
    sina("Organik video: tek çekim ve sözsüz plan geçiyor", VP, "video/organik.plan.json", 0)
    boz("video/organik.plan.json", "v2/a.plan.json", lambda p: p.update(tur="reklam"))
    sina("Aynı plan reklam olarak kalıyor (reklam kapısı gevşemedi)", VP, "v2/a.plan.json", 1, "KADRAJ", "KAPANIS", "TEMPO", "URUN")
    boz("video/organik.plan.json", "v3/a.plan.json", lambda p: (p.update(motor="", kime="herkese", yazi="yok"), p["sahneler"][0].update(son=4), p["sahneler"][1].update(bas=4)))
    sina("Organik video: motoru ve kişisi olmayan, geç başlayan plan kalıyor", VP, "v3/a.plan.json", 1, "FORMUL", "KIME", "KANIT")
    boz("on-test/iyi/foto.plan.json", "f2/foto.plan.json", lambda p: (p["kareler"][0].update(eylem="", gorunen="keten örtüde limonların yanında duran kapalı kutu"),
        [x.update(kadraj="yandan", mesafe="yakın", insan=False) for x in p["kareler"]]))
    sina("Fotoğraf planı: süs, tek açı ve insansız set kalıyor", FP, "f2/foto.plan.json", 1, "SUS", "KANIT", "KADRAJ", "INSAN")
    boz("on-test/iyi/tasarim.plan.json", "t2/tasarim.plan.json", lambda p: (p.update(zemin="#f7f1e6", vurgu="#b5532d", fontlar=["Playfair Display", "Inter"]),
        p["ana"].append(dict(p["urun_sayfasi"][0])), p["urun_sayfasi"].reverse()))
    sina("Tasarım planı: krem kılık, kopya bölüm ve yanlış sıra kalıyor", TP, "t2/tasarim.plan.json", 1, "ZEMIN", "KILIK", "KOPYA", "SIRA")
    k, c = kos(sys.executable, TP, G / "on-test/iyi/tasarim.plan.json", "--bitti")
    bak("Tasarım bitişi: fotoğraf testi geçmeden olmuyor", k == 1 and "] FOTO:" in c, c[-200:])
    boz("on-test/iyi/tasarim.plan.json", "on-test/ikiz/tasarim.plan.json", lambda p: None)
    sina("Tasarım planı: öteki mağazanın ikizi kalıyor", TP, "on-test/ikiz/tasarim.plan.json", 1, "IKIZ")
    boz("on-test/iyi/foto.plan.json", "f3/foto.plan.json", lambda p: p["kareler"][1].update(gorunen="bir kadın mutfakta kutuyu elinde tutuyor, gülümsüyor"))
    k, c = kos(sys.executable, FP, G / "f3/foto.plan.json")
    bak("Plan değişince eski kör cevap geçmiyor", k == 1 and "KÖR SORU [foto_plan]" in c, c[-300:])
    (G / "f3/c.txt").write_text('{"kareler":[{"no":1,"anlatilan":"x"}]}', encoding="utf-8")
    k, c = kos(sys.executable, FP, G / "f3/foto.plan.json", "--cevap", "foto_plan", G / "f3/c.txt")
    bak("Claude komutu yoksa cevap elle girilebiliyor", "KÖR SORU [foto_plan_hukum]" in c and "KÖR SORU [foto_plan]" not in c, c[-300:])
del os.environ["CAPTAIN_KOR_KAPALI"]
bozuk = [x for x in (coz(p) for p in dosyalar if p.suffix == ".json") if x]
bak("JSON dosyaları okunuyor", not bozuk, "; ".join(bozuk))
if os.name != "nt" and shutil.which("bash"):
    bozuk = [p.name for p in dosyalar if p.suffix == ".sh" and kos("bash", "-n", p)[0]]
    bak("Kabuk betikleri okunuyor", not bozuk, ", ".join(bozuk))
kod, c = kos(sys.executable, "araclar/eklenti-uret.py", "--kontrol")
bak("Üretilen beceri metinleri güncel", kod == 0, c[-200:])
kod, c = kos(sys.executable, "araclar/nabiz.py", "--eklenti")
bak("Oturum başı betiği (nabız) çalışıyor", kod == 0 and "Traceback" not in c, c[:120].replace("\n", " "))
kod, c = kos(sys.executable, "araclar/canli-tema-kapisi.py", "--sina")
bak("Canlı tema kapısı", kod == 0, c[-300:])
kod, c = kos(sys.executable, "araclar/canli-tema-kapisi.py",
             girdi=json.dumps({"tool_name": "Bash", "tool_input": {"command": "shopify theme publish"}}))
bak("Kapı gerçek kanca girdisinde durduruyor", '"deny"' in c, c[:80])
ayar = json.loads((K / ".claude/settings.json").read_text(encoding="utf-8"))
bak("Kapı ayarlarda bağlı", "canli-tema-kapisi.py" in json.dumps(ayar.get("hooks", {}).get("PreToolUse", [])))
kanca = json.dumps(json.loads((K / "hooks/hooks.json").read_text(encoding="utf-8"))["hooks"])
bak("Eklenti kancaları bağlı", "eklenti-guncelle.py" in kanca and "--istem" in kanca and "canli-tema-kapisi.py" in kanca)
oku = (K / "README.md").read_text(encoding="utf-8")
beceri = (K / "skills/captain/SKILL.md").read_text(encoding="utf-8")
bak("Sohbetteki Claude terminal kurulumunu tarif ediyor", all("claude plugin install captain@captain-beyin" in t and "/resume" in t and "Add marketplace" in t and "armanvibecoding/captain-beyin" in t and "Zenit" in t and "CLAUDE_CODE_EXECPATH" in t for t in (oku, beceri)))
with tempfile.TemporaryDirectory() as ev:
    def gunc(kurulu):
        for ad in (".captain", ".claude/plugins"):
            (Path(ev) / ad).mkdir(parents=True, exist_ok=True)
        (Path(ev) / ".captain/eklenti.json").write_text(json.dumps({"ust_uste": 3, "hata": "x", "deneme": time.time()}), encoding="utf-8")
        (Path(ev) / ".claude/plugins/installed_plugins.json").write_text(json.dumps({"plugins": {"captain@captain-beyin": []} if kurulu else {}}), encoding="utf-8")
        o = {**os.environ, "HOME": ev, "USERPROFILE": ev, "PYTHONIOENCODING": "utf-8"}
        o.pop("CLAUDE_CONFIG_DIR", None)
        return subprocess.run([sys.executable, str(K / "araclar/eklenti-guncelle.py")], env=o, capture_output=True, text=True, encoding="utf-8").stdout
    bak("Güncelleme uyarısı yalnız terminal kurulumunda", "güncelleyemiyor" in gunc(True) and not gunc(False).strip())
sys.path.insert(0, str(K / "araclar"))
with tempfile.TemporaryDirectory() as g2:
    G = Path(g2); eski, yeni = G / "p/1.0.0", G / "p/99.0.0"
    for kl, sr in ((eski, "1.0.0"), (yeni, "99.0.0")):
        (kl / ".claude-plugin").mkdir(parents=True); (kl / "araclar").mkdir()
        (kl / ".claude-plugin/plugin.json").write_text(json.dumps({"version": sr}), encoding="utf-8")
        shutil.copy(K / "araclar/eklenti-guncelle.py", kl / "araclar")
    (G / "c/plugins").mkdir(parents=True)
    def istem(calisan, sohbet, kurulu=yeni):
        (G / "c/plugins/installed_plugins.json").write_text(json.dumps({"plugins": {"captain@captain-beyin": [{"installPath": str(kurulu)}]}}), encoding="utf-8")
        o = {**os.environ, "HOME": g2, "USERPROFILE": g2, "CLAUDE_CONFIG_DIR": str(G / "c"), "PYTHONUTF8": "1"}
        o.pop("CAPTAIN_GUNCELLEME_KAPALI", None)
        (G / ".captain").mkdir(exist_ok=True)
        if not (G / ".captain/eklenti.json").exists():
            (G / ".captain/eklenti.json").write_text(json.dumps({"deneme": time.time()}), encoding="utf-8")
        return subprocess.run([sys.executable, str(calisan / "araclar/eklenti-guncelle.py"), "--istem"], env=o, input=json.dumps({"session_id": sohbet}),
                              capture_output=True, text=True, encoding="utf-8").stdout
    ilk, tekrar, baska, guncel, geri = istem(eski, "a"), istem(eski, "a"), istem(eski, "b"), istem(yeni, "c"), istem(yeni, "d", eski)
    bak("Yeni sürüm açık sohbette bir kez bildiriliyor", str(yeni) in ilk and not tekrar and "99.0.0" in baska and not guncel and not geri, ilk + tekrar + guncel + geri)
_yol = __import__("eklenti-guncelle").surec_yolu(os.getpid())
bak("Güncelleyici Claude'u süreç numarasından buluyor", "python" in Path(_yol).name.lower(), _yol)
denetim = __import__("magaza-denetim")
bak("Denetim yayında olmayan ürünü yakalıyor", denetim.k_satis({"urun_yok": "/products/x", "urun": ""}, None)[0] is False
    and denetim.k_satis({"urun": '<form action="/cart/add">'}, None)[0] is True and denetim.k_satis({"urun": ""}, None)[0] is None)
_b = lambda ad, ic="": '<div id="shopify-section-t__%s">%s</div>' % (ad, ic)
_f = lambda x: '<img src="//c/files/%s.jpg?v=1">' % x
_kutu = _b("main", _f("a") + '<form action="/cart/add">')
_du = lambda h: denetim.k_dolu_urun({"urun": h}, None)[0]
bak("Denetim boş ürün sayfasını yakalıyor", _du(_kutu + _b("size") + _b("compare") + _b("faq") + _b("closing")) is False
    and _du(_kutu + "".join(_b("s%d" % i, _f("a")) for i in range(5))) is False
    and _du(_kutu + "".join(_b("s%d" % i, _f("n%d" % i) if i < 3 else "") for i in range(5))) is True)
ts = lambda u, k: denetim.k_teslim({"urun": u, "kargo": k}, None)[0]
bak("Denetim çelişen teslim süresini yakalıyor", ts("<p>Delivery in 2-3 weeks</p>", "<p>Shipping takes 3 to 5 business days</p>") is False
    and ts("<p>Teslim süresi 7-14 iş günü</p><p>30 gün içinde iade</p>", "<p>2 iş günü içinde kargoya verilir</p><p>Teslimat 10–15 gün sürer</p>") is True
    and ts("<p>x</p>", "") is None)
# Fotoğraf ölçüleri: gerçek fotoğraf depoya girmez, dokular burada üretilir.
import base64, random
import foto_olcu


def doku(tohum, n):
    """n×n bulutsu doku: iri şekilden tek piksele kadar her boyda ayrıntı (gerçek fotoğraf gibi)."""
    r, g, k = random.Random(tohum), [128.0] * (n * n), n // 4
    while k:
        m = n // k + 2
        u = [[r.uniform(-1, 1) for _ in range(m)] for _ in range(m)]
        for y in range(n):
            j, fy = y // k, y % k / k
            for x in range(n):
                i, fx = x // k, x % k / k
                g[y * n + x] += 70 * (k / n * 4) ** .6 * ((u[j][i] * (1 - fx) + u[j][i + 1] * fx) * (1 - fy) + (u[j + 1][i] * (1 - fx) + u[j + 1][i + 1] * fx) * fy)
        k //= 2
    return bytes(max(0, min(255, int(v))) for v in g)


def boyla(g, n, x, y, k, m):
    """g'nin (x, y) köşeli k'lik karesini m×m yapar: küçültürken ortalar, büyütürken yumuşak geçiş kurar."""
    if m < k:
        kr = foto_olcu.Kare(g, n, n); s = k / m
        s_ = [int(i * s) for i in range(m + 1)]
        return bytes((kr.t[y + s_[j + 1]][x + s_[i + 1]] - kr.t[y + s_[j]][x + s_[i + 1]] - kr.t[y + s_[j + 1]][x + s_[i]] + kr.t[y + s_[j]][x + s_[i]])
                     // ((s_[j + 1] - s_[j]) * (s_[i + 1] - s_[i])) for j in range(m) for i in range(m))
    out = bytearray()
    for j in range(m):
        b = min(max((j + .5) * k / m - .5, 0), k - 1.001); b0 = int(b); fb = b - b0
        for i in range(m):
            a = min(max((i + .5) * k / m - .5, 0), k - 1.001); a0 = int(a); fa = a - a0; o = (y + b0) * n + x + a0
            out.append(int((g[o] * (1 - fa) + g[o + 1] * fa) * (1 - fb) + (g[o + n] * (1 - fa) + g[o + n + 1] * fa) * fb))
    return bytes(out)


N = 384
asil, baska = doku(1, N), doku(2, N)
sisme = boyla(boyla(asil, N, 0, 0, N, 64), 64, 0, 0, 64, N)
yumusat = lambda g: boyla(boyla(g, N, 0, 0, N, N // 2), N // 2, 0, 0, N // 2, N)
p1, p2 = foto_olcu.ayrinti(asil, yumusat(asil), N, N), foto_olcu.ayrinti(sisme, yumusat(sisme), N, N)
bak("Fotoğraf: büyütülmüş dosya yakalanıyor, özgün dosya geçiyor", p2 < foto_olcu.BUYUK_ESIK < p1, f"özgün {p1:.2f}, büyütülmüş {p2:.2f}")
bak("Fotoğraf: dokusuz karede hüküm verilmiyor", foto_olcu.ayrinti(bytes(N * N), bytes(N * N), N, N) is None)
kr = lambda g: foto_olcu.Kare(g, 192, 192)
tam, kirpik, ayri = kr(boyla(asil, N, 0, 0, N, 192)), kr(boyla(asil, N, 150, 90, 200, 192)), kr(boyla(baska, N, 0, 0, N, 192))
renkli = kr(bytes(min(255, v + 40) for v in boyla(asil, N, 0, 0, N, 192)))
_g = boyla(asil, N, 0, 0, N, 192)
b1, b2, b3 = foto_olcu.benzerlik(tam, kirpik), foto_olcu.benzerlik(tam, ayri), max(foto_olcu.benzerlik(tam, renkli),
    foto_olcu.benzerlik(foto_olcu.Kare(_g, 192, 192, [bytes([128]) * 36864]), foto_olcu.Kare(_g, 192, 192, [bytes([150]) * 36864])))
bak("Fotoğraf: adı değişmiş kırpıntı yakalanıyor; ayrı kare ve renk seçeneği geçiyor", b1 >= foto_olcu.AYNI_ESIK > max(b2, b3), f"{b1:.2f} {b2:.2f} {b3:.2f}")
bak("Fotoğraf: ince şerit görsel ölçümü çökertmiyor", foto_olcu.benzerlik(tam, foto_olcu.Kare(asil[:192 * 12], 192, 12)) == 0)
_kr = lambda h, f: denetim.k_kirpinti({"ham": [h], "fotolar": f}, None)[0]
_ks = {"a.jpg": tam, "b.jpg": kirpik, "c.jpg": ayri}
bak("Denetim kırpılmış tekrarı içerikten buluyor", _kr(_b("ust", _f("a")) + _b("alt", _f("b")), _ks) is False and _kr(_b("main", _f("a") + _f("b") + "/cart/add"), _ks) is False
    and _kr(_b("ust", _f("a")) + _b("alt", _f("c")), _ks) is True and _kr(_b("ust", _f("a") + _f("b")), _ks) is True and _kr(_b("ust", _f("a")), {}) is None)
_ur = lambda n: "".join('<a href="/products/u%d">u</a>' % i for i in range(n))
bak("Denetim ürün listesindeki kart görselini tekrar saymıyor, ana galeriyi sayıyor", _kr(_b("ust", _f("a")) + _b("liste", _f("b") + _ur(3)), _ks) is True
    and _kr(_b("ust", _f("a")) + _b("liste", _f("b") + _ur(2)), _ks) is False and _kr(_b("main", _f("a") + _f("b") + "/cart/add" + _ur(3)), _ks) is False)
_yo = lambda ic, ek="": denetim.k_yorum({"ham": [_b("yorum", ic) + ek]}, None)[0]
bak("Denetim elle yazılmış yıldızlı yorumu yakalıyor", _yo("<p>⭐⭐⭐⭐⭐ Ad S.</p><p>Çok iyi</p>") is False and _yo("<p>★★★★★</p>") is False and _yo("<p>Çok iyi ★ yeni</p>") is True
    and _yo("<p>★★★★★ Ad S.</p>", '<script type="application/ld+json">{"@type":"Product","aggregateRating":{"ratingValue":"4.7"}}</script>') is True
    and _yo("<p>★★★★★ Ad S.</p>", '<div class="jdgm-widget"></div>') is True)
_kl = lambda zemin, dugme, font: denetim.k_kilik({"ham": ["<style>:root{--color-background: %s; --color-primary-button-background: %s; --font-heading--family: \"%s\", sans-serif;}</style>" % (zemin, dugme, font)]}, None)[0]
bak("Denetim krem + kiremit + dar font kılığını tanıyor", _kl("#FAF1E6", "#BF4F30", "Barlow Condensed") is False and _kl("250 241 230", "191, 79, 48", "Oswald") is False
    and _kl("#FFFFFF", "#BF4F30", "Barlow Condensed") is True and _kl("#FAF1E6", "#1F5FBF", "Barlow Condensed") is True and _kl("#FAF1E6", "#BF4F30", "Nunito") is True)
_ie = lambda d: denetim.k_ilk_ekran({"urun": "x", "dugme": d}, None)[0]
bak("Denetim telefonda ilk ekranı ölçemezse geçti demiyor", _ie(None) is None and _ie({"neden": "x"}) is None and _ie({"hepsi": [{"ust": 700, "alt": 760, "sabit": False}], "en": 980}) is None)
if denetim.chrome_bul():
    _pgm = lambda y: '<html><head><meta name="viewport" content="width=device-width"></head><body style="margin:0"><div style="height:%dpx"></div><form action="/cart/add"><button name="add" style="width:300px;height:50px">Sepete ekle</button></form></body></html>' % y
    svg = "data:image/svg+xml;base64," + base64.b64encode(b'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="200"><rect width="400" height="200" fill="#808080"/></svg>').decode()
    iyi, kotu, yok = (denetim.tarayici_olc(h, "https://example.invalid/", [["a.jpg", svg]]) or {} for h in (_pgm(700), _pgm(900), "<html><head></head><body>x</body></html>"))
    bak("Chrome 390x844'te düğmenin yerini ölçüyor", _ie(iyi.get("dugme")) is True and _ie(kotu.get("dugme")) is False and _ie(yok.get("dugme")) is None, str([x.get("dugme") for x in (iyi, kotu, yok)]))
    bak("Chrome fotoğrafı küçük griye çeviriyor", (iyi.get("foto", {}).get("a.jpg") or [0])[:2] == [192, 96] and base64.b64decode(iyi["foto"]["a.jpg"][2])[:1] == b"\x80")
else:
    print("ATLANDI  Chrome yok: telefon ölçümü bu bilgisayarda sınanmadı")
if shutil.which("ffmpeg") and shutil.which("ffprobe"):
    sys.path.insert(0, str(K / "araclar/on-test"))
    import foto
    with tempfile.TemporaryDirectory() as fd:
        for ad, g in (("asil", asil), ("sisme", sisme)):
            (Path(fd) / f"{ad}.pgm").write_bytes(b"P5 %d %d 255\n" % (N, N) + g)
        o1, o2 = (foto.ayrinti(Path(fd) / f"{ad}.pgm", N, N) for ad in ("asil", "sisme"))
        ka = foto.kare(Path(fd) / "asil.pgm", N, N)
    bak("ffmpeg yolu aynı hükmü veriyor", o2 < foto_olcu.BUYUK_ESIK < o1 and (ka.en, ka.boy) == (192, 192) and foto_olcu.benzerlik(ka, kirpik) >= foto_olcu.AYNI_ESIK, f"{o1:.2f} {o2:.2f}")
else:
    print("ATLANDI  ffmpeg yok: dosyadan okuma bu bilgisayarda sınanmadı")
ANAHTAR = re.compile(r"sk-[A-Za-z0-9_-]{24,}|shp(?:at|ss|ca|pa)_[0-9a-fA-F]{20,}|AIza[\w-]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}"
                     r"|AKIA[0-9A-Z]{16}|xox[bap]-[\w-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----")
sizinti = []
for p in dosyalar:
    if p.is_file() and p.stat().st_size < 3_000_000:
        t = p.read_bytes().decode("utf-8", "ignore")
        if p.name.startswith(".env") or ANAHTAR.search(t):
            sizinti.append(p.relative_to(K).as_posix())
bak("Gizli anahtar yok", not sizinti, ", ".join(sizinti))
sabitsiz = [p.name for p in dosyalar if p.parent.name == "araclar" and "@latest" in p.read_bytes().decode("utf-8", "ignore")]
bak("Kurulan araçlar sabit sürümde", not sabitsiz, ", ".join(sabitsiz))
print(f"\n{len(hata)} KALDI")
sys.exit(1 if hata else 0)
