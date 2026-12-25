"""Kör izleyici: işi yapan sohbeti görmeyen ayrı bir Claude'a soruyu betik sorar, cevabı plana betik yazar.

Cevap sorunun ve görüntülerin iziyle saklanır; plan ya da görüntü değişince eski cevap geçersizdir, yeniden sorulur.
Claude komutu bulunamazsa soru ekrana basılır: bir alt ajana AYNEN sorulur, cevap `--cevap <anahtar> <dosya>` ile girilir.
"""
import hashlib, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
UYARI = []


def kucuk(s):
    return str(s or "").replace("İ", "i").replace("I", "ı").lower().strip()


def oku(yol):
    try:
        p = json.loads(Path(yol).read_text(encoding="utf-8"))
        return (p, "") if isinstance(p, dict) else (None, "dosya bir plan nesnesi değil")
    except (OSError, ValueError) as e:
        return None, f"okunamadı: {e}"


def yaz(yol, p):
    Path(yol).write_text(json.dumps(p, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def iz(istem, resimler):
    h = hashlib.sha256(istem.encode("utf-8"))
    for r in resimler:
        h.update(Path(r).read_bytes())
    return h.hexdigest()[:16]


def komut():
    if os.environ.get("CAPTAIN_KOR_KAPALI"):
        return ""
    return os.environ.get("CAPTAIN_CLAUDE") or __import__("eklenti-guncelle").claude_yolu()


def calistir(istem, resimler):
    """Boş klasörde, kişisel ayar, beceri ve bağlantı olmadan sorar. Resimler sırasız ad taşımaz: 1.png, 2.png …"""
    claude = komut()
    if not claude:
        return ""
    with tempfile.TemporaryDirectory() as d:
        for i, r in enumerate(resimler, 1):
            shutil.copy(r, Path(d) / f"{i}{Path(r).suffix.lower()}")
        ortam = {k: v for k, v in os.environ.items() if k not in ("CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT", "CLAUDE_PID")}
        ortam["CAPTAIN_GUNCELLEME_KAPALI"] = "1"
        try:
            r = subprocess.run([claude, "-p", "--model", "sonnet", "--tools", "Read" if resimler else "", "--setting-sources", "",
                                "--strict-mcp-config", "--no-session-persistence"], input=istem, cwd=d, env=ortam,
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=240)
        except (OSError, subprocess.TimeoutExpired) as e:
            print(f"  [kör izleyici çalışmadı: {str(e)[:120]}]", file=sys.stderr)
            return ""
    if r.returncode:
        print(f"  [kör izleyici çalışmadı: {(r.stderr or r.stdout).strip()[-200:]}]", file=sys.stderr)
        return ""
    return r.stdout.strip()


def nesne(metin):
    m = re.search(r"\{.*\}", metin or "", re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except ValueError:
        return None


def sor(p, anahtar, istem, resimler=()):
    """JSON cevap döndürür; alınamazsa None ve bekleyen soruyu ekrana basar."""
    resimler = [str(r) for r in resimler]
    if resimler:
        istem += "\n\nKlasördeki dosyaları Read ile sırayla aç: " + ", ".join(f"{i}{Path(r).suffix.lower()}" for i, r in enumerate(resimler, 1))
    z, kor = iz(istem, resimler), p.setdefault("kor", {})
    k = kor.get(anahtar)
    if isinstance(k, dict) and k.get("iz") == z and isinstance(k.get("cevap"), dict):
        if k.get("elle"):
            UYARI.append(f"{anahtar}: cevap alt ajandan elle girildi")
        return k["cevap"]
    for _ in range(2):
        c = nesne(calistir(istem, resimler))
        if c is not None:
            kor[anahtar] = {"iz": z, "cevap": c}
            return c
        if not komut():
            break
    p.setdefault("_bekleyen", {})[anahtar] = z
    print(f"\n--- KÖR SORU [{anahtar}] · bir alt ajana aynen ver, başka bilgi ekleme ---\n{istem}\n"
          + "".join(f"  {i}{Path(r).suffix.lower()} = {r}\n" for i, r in enumerate(resimler, 1))
          + f"--- Cevabı dosyaya yaz, sonra aynı komutu `--cevap {anahtar} <dosya>` ile koş ---")
    return None


def ayni_is(p, anahtar, cevap, gercek):
    """İkinci ayrı soru: izleyicinin söylediği ile ürünün gerçekten yaptığı iş aynı mı?"""
    c = sor(p, anahtar, "Birinci cümleyi ürünü hiç bilmeyen biri yazdı. İkincisi ürünün gerçekte yaptığı iş.\n"
            f"1: {cevap}\n2: {gercek}\nBirincideki kişi ürünün asıl işini anlamış mı? Genel ürün türünü bilmek yetmez. "
            'Yalnız JSON: {"anlamis": true ya da false, "neden": "kısa"}')
    return None if c is None else (c.get("anlamis") is True, str(c.get("neden", "")))


def calis(denetle, ornek, belge):
    """Ortak komut satırı: <plan.json> [--bitti] [--cevap anahtar dosya] | --ornek"""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    a = sys.argv[1:]
    if a == ["--ornek"]:
        print(json.dumps(ornek, ensure_ascii=False, indent=1)); sys.exit(0)
    if not a or a[0].startswith("-"):
        print(belge); sys.exit(2)
    p, hata = oku(a[0])
    if hata:
        print(f"[KALDI] PLAN: {hata}"); sys.exit(1)
    if "--cevap" in a:
        i = a.index("--cevap")
        c = nesne(Path(a[i + 2]).read_text(encoding="utf-8")) if len(a) > i + 2 else None
        z = p.get("_bekleyen", {}).get(a[i + 1]) if len(a) > i + 1 else None
        if c is None or not z:
            print("[KALDI] cevap JSON değil ya da bekleyen böyle bir soru yok"); sys.exit(1)
        p.setdefault("kor", {})[a[i + 1]] = {"iz": z, "cevap": c, "elle": True}
    p.pop("_bekleyen", None)
    try:
        B = denetle(p, Path(a[0]).resolve().parent, "--bitti" in a)
    except (AttributeError, KeyError, TypeError, ValueError) as e:
        B = [("PLAN", f"biçim bozuk ({type(e).__name__}: {e}); --ornek ile karşılaştır")]
    p.setdefault("sonuc", {})["bitti" if "--bitti" in a else "plan"] = "KALDI" if B else "GEÇTİ"
    yaz(a[0], p)
    print(f"\n== {Path(a[0]).name} {'(bitmiş iş)' if '--bitti' in a else '(plan)'}  {'KALDI' if B else 'GEÇTİ'}")
    for t, m in B:
        print(f"  [KALDI] {t}: {m}")
    for m in UYARI:
        print(f"  [UYARI] {m}")
    sys.exit(1 if B else 0)
