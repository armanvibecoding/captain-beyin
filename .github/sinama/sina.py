#!/usr/bin/env python3
"""Captain kurulum sınaması: boşluklu, boş bir kullanıcı klasöründe eklenti ve klasör yolunu gerçekten kurar.
Gerçek ~/.claude'a dokunmaz, hesap ya da anahtar gerekmez: Claude'un isteği bu bilgisayardaki sahte sunucuya gider,
böylece beceri metninin Claude'a hangi yollarla ulaştığı ölçülür.

Kullanım: python3 .github/sinama/sina.py <pazar-kaynağı> <klasör-kurulumu-için-depo>
  örn.    python3 .github/sinama/sina.py armanvibecoding/captain-beyin#eklenti .
"""
import json, os, shutil, subprocess, sys, tempfile, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
KAYNAK, DEPO = sys.argv[1], Path(sys.argv[2]).resolve()
WIN = os.name == "nt"
istekler, hatalar = [], []


class Sahte(BaseHTTPRequestHandler):
    def do_POST(self):
        govde = self.rfile.read(int(self.headers.get("content-length") or 0)).decode("utf-8", "replace")
        if "/v1/messages" not in self.path or "count_tokens" in self.path:
            self.send_response(200); self.end_headers(); self.wfile.write(b'{"input_tokens":1}'); return
        istekler.append(govde)
        olay = [
            {"type": "message_start", "message": {"id": "msg_1", "type": "message", "role": "assistant", "model": "sahte", "content": [],
                                                  "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}},
            {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}},
            {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "tamam"}},
            {"type": "content_block_stop", "index": 0},
            {"type": "message_delta", "delta": {"stop_reason": "end_turn", "stop_sequence": None}, "usage": {"output_tokens": 1}},
            {"type": "message_stop"}]
        self.send_response(200); self.send_header("content-type", "text/event-stream"); self.end_headers()
        for o in olay:
            self.wfile.write(f"event: {o['type']}\ndata: {json.dumps(o)}\n\n".encode())

    def do_GET(self):
        self.send_response(404); self.end_headers()

    do_HEAD = do_GET

    def log_message(self, *a):
        pass


def bak(ad, kosul, ek=""):
    print(("GEÇTİ  " if kosul else "KALDI  ") + ad + (f"  [{ek}]" if ek else ""), flush=True)
    if not kosul:
        hatalar.append(ad)


sunucu = ThreadingHTTPServer(("127.0.0.1", 0), Sahte)
threading.Thread(target=sunucu.serve_forever, daemon=True).start()
gecici = Path(tempfile.mkdtemp(prefix="captain-sinama-")).resolve()
ev = gecici / "Boş Kullanıcı"
bos_bin = gecici / "bin"
(ev / "is klasoru").mkdir(parents=True); bos_bin.mkdir()
claude = shutil.which("claude") or sys.exit("claude yok")
if not WIN:  # sınama ekranda bildirim göstermesin
    (bos_bin / "osascript").write_text("#!/bin/sh\nexit 0\n"); (bos_bin / "osascript").chmod(0o755)
ortam = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC"))}
ortam.update(HOME=str(ev), USERPROFILE=str(ev), PATH=f"{bos_bin}{os.pathsep}{ortam['PATH']}", CAPTAIN_NABIZ_KAPALI="1",
             ANTHROPIC_BASE_URL=f"http://127.0.0.1:{sunucu.server_port}", ANTHROPIC_API_KEY="sinama-sahte",
             DISABLE_AUTOUPDATER="1", CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1", PYTHONIOENCODING="utf-8")


def kos(*komut, yer=ev, goster=True, **ek):
    r = subprocess.run([str(k) for k in komut], cwd=yer, env={**ortam, **ek}, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=300, stdin=subprocess.DEVNULL)
    c = (r.stdout + r.stderr).strip()
    if goster:
        print(f"$ {' '.join(Path(str(k)).name if i == 0 else str(k) for i, k in enumerate(komut))}\n{c}\n(çıkış {r.returncode})\n", flush=True)
    return r.returncode, c


def sor(istem, yer, *ek):
    """claude -p çalıştırır; Claude'a giden isteklerin düz metnini döndürür."""
    istekler.clear()
    kod, c = kos(claude, "-p", istem, *ek, yer=yer, goster=False)
    if kod:
        print(c[-800:])
    def metin(x):
        if isinstance(x, str): return x
        if isinstance(x, list): return "\n".join(map(metin, x))
        if isinstance(x, dict): return "\n".join(map(metin, x.values()))
        return ""
    return kod, "\n".join(metin(json.loads(i)) for i in istekler)


try:
    print("== Eklenti yolu ==")
    bak("pazar eklendi", kos(claude, "plugin", "marketplace", "add", KAYNAK)[0] == 0)
    bak("eklenti kuruldu", kos(claude, "plugin", "install", "captain@captain-beyin")[0] == 0)
    kod, c = kos(claude, "plugin", "list")
    bak("eklenti listede ve açık", "captain@captain-beyin" in c and "enabled" in c)
    kod, c = kos(claude, "plugin", "details", "captain")
    beceriler = sorted(p.parent.name for p in (DEPO / ".claude/skills").glob("*/SKILL.md")) + ["captain"]
    bak(f"{len(beceriler)} becerinin hepsi listede", all(b in c for b in beceriler))
    kurulu = json.loads((ev / ".claude/plugins/installed_plugins.json").read_text(encoding="utf-8"))["plugins"]["captain@captain-beyin"][0]
    kok = Path(kurulu["installPath"])
    print("beyin kökü:", kok, "· sürüm:", kurulu["version"])
    is_yeri = ev / "is klasoru"
    for b in ("captain", "marka-adi", "kurulum"):
        kod, m = sor(f"/captain:{b} deneme", is_yeri)
        satir = next((s for s in m.splitlines() if "**Beyin kökü:**" in s), "")
        yol = satir.split("`")[1] if satir.count("`") >= 2 else ""
        bak(f"captain:{b}: değişken gerçek yola açıldı", kod == 0 and "${CLAUDE_PLUGIN_ROOT}" not in m and bool(yol) and Path(yol) == kok, yol)
        bak(f"captain:{b}: o yoldan bilgi/ ve zevk/ dosyaları açılıyor", bool(yol) and all((Path(yol) / d).is_file() for d in
            ("bilgi/10-kancalar/_top10.md", "zevk/video/KURAL.md", "araclar/magaza-denetim.py", "politikalar/tr")
            if d != "politikalar/tr") and (Path(yol) / "politikalar/tr").is_dir())
        if b == "captain":
            komut = next(s for s in m.splitlines() if "nabiz.py" in s and "--eklenti" in s).split("`")[1]
            print("Claude'a giden komut:", komut)
            if WIN:
                komut = komut.replace("python3", "python", 1)
            r = subprocess.run(komut, shell=True, cwd=is_yeri, env=ortam, capture_output=True, text=True, encoding="utf-8", errors="replace")
            print(r.stdout.strip(), r.stderr.strip())
            bak("beceri metnindeki komut boşluklu yolda aynen çalışıyor", r.returncode == 0 and '"kurulum": "eklenti"' in r.stdout)
    # açılış kancası: arka plandaki güncelleme işçisi bu sistemde gerçekten koşup hatasız bitiyor mu
    d, son = {}, time.time() + 90
    while time.time() < son and "ust_uste" not in d:
        time.sleep(1)
        try:
            d = json.loads((ev / ".captain/eklenti.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pass
    bak("açılışta kendini güncelleme koştu ve hatasız bitti", d.get("ust_uste") == 0 and not d.get("hata"), str(d))
    bak("sıradan soruda Captain kuralları yüklenmiyor", "Canlı (yayındaki) temaya doğrudan yazma" not in sor("merhaba", is_yeri)[1])
    c = kos(claude, "mcp", "list", yer=is_yeri)[1]
    bak("eklentinin iki MCP'si var", "context7" in c and "shopify-dev" in c)

    print("\n== Klasör yolu (mevcut danışman) ==")
    klasor = ev / "magazam" / "captain-beyin"
    klasor.parent.mkdir()
    subprocess.run(["git", "clone", "-q", str(DEPO), str(klasor)], check=True)
    ayar = ev / ".claude.json"
    d = json.loads(ayar.read_text(encoding="utf-8")) if ayar.exists() else {}
    guven = klasor.as_posix() if WIN else str(klasor)
    d.setdefault("projects", {})[guven] = {"hasTrustDialogAccepted": True}
    ayar.write_text(json.dumps(d), encoding="utf-8")
    c = kos(claude, "mcp", "list", yer=klasor)[1]
    bak("klasörde eklenti de açıkken her MCP bir kez", c.count("context7-mcp@") == 1 and c.count("dev-mcp@") == 1)
    kos(claude, "plugin", "uninstall", "captain@captain-beyin")
    kos(claude, "plugin", "marketplace", "remove", "captain-beyin")
    kod, m = sor("/marka-adi deneme", klasor)
    bak("klasörde beceri açılıyor, yollar göreli", kod == 0 and "# Marka adı" in m and "${CLAUDE_PLUGIN_ROOT}" in m)
    bak("klasörde CLAUDE.md yükleniyor", "Canlı (yayındaki) temaya doğrudan yazma" in m)
    bak("klasörde konuşma stili yükleniyor", "Okur DEHB'li" in m)
    bak("klasörde oturum başı kancası çalışıyor", "[nabız]" in m and '"kurulum": "klasör"' in m)
    bak("üretilen captain becerisi klasör yolunda çift yüklenmiyor", "Yalnız e-ticaret işinde kullan" not in m)
    kod, m = sor("/marka-adi deneme", is_yeri, "--add-dir", str(klasor))
    bak("--add-dir ile beceri açılıyor", kod == 0 and "# Marka adı" in m)
    kod, c = kos(claude, "mcp", "list", yer=klasor)
    bak("klasörde MCP'ler duruyor", "context7" in c and "shopify-dev" in c)
finally:
    sunucu.shutdown()
    shutil.rmtree(gecici, ignore_errors=True)
print(f"\nSONUÇ: {'GEÇTİ' if not hatalar else 'KALDI: ' + '; '.join(hatalar)}")
sys.exit(1 if hatalar else 0)
