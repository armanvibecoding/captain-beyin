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
