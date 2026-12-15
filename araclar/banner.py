#!/usr/bin/env python3
"""banner: yazısız banner arka planına marka tipografisiyle başlık basar (ChatGPT'ye yazı yazdırılmaz).
Kullanım:
  python3 araclar/banner.py ARKA.png CIKTI.png --baslik "Tek mat, sakin bir köpek." --alt "Vantuzla duvara yapışır." \
      --taraf sol --renk "#1F4D45" --vurgu "#F08A5D" --font "Plus Jakarta Sans" [--dugme "Hemen al"]
Taraf: görselin boş bırakılan üçte biri (sol / sag). Chrome gerekir (Mac, Windows, Linux).
"""
import argparse, base64, html, os, shutil, subprocess, sys, tempfile
from pathlib import Path


def chrome():
    for y in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"]:
        if os.path.exists(y):
            return y
    return shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chrome")


def boyut(p):
    b = Path(p).read_bytes()
    return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")  # PNG başlığı


def main():
    a = argparse.ArgumentParser()
    a.add_argument("arka"); a.add_argument("cikti")
    a.add_argument("--baslik", required=True); a.add_argument("--alt", default="")
    a.add_argument("--dugme", default=""); a.add_argument("--taraf", default="sol", choices=["sol", "sag"])
    a.add_argument("--renk", default="#15171b"); a.add_argument("--vurgu", default="#c6e52b")
    a.add_argument("--perde", type=float, default=0.55, help="metin tarafındaki beyaz perde yoğunluğu 0-1")
    a.add_argument("--font", default="Plus Jakarta Sans"); a.add_argument("--govde", default="Inter")
    x = a.parse_args()
    G, Y = boyut(x.arka)
    veri = base64.b64encode(Path(x.arka).read_bytes()).decode()
    yon = "left" if x.taraf == "sol" else "right"
    f = x.font.replace(" ", "+"); g = x.govde.replace(" ", "+")
    s = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family={f}:wght@700;800&family={g}:wght@400;500;600&display=block" rel="stylesheet">
<style>html,body{{margin:0;width:{G}px;height:{Y}px;overflow:hidden}}
.z{{position:relative;width:{G}px;height:{Y}px;background:url(data:image/png;base64,{veri}) center/cover}}
.m{{position:absolute;top:0;bottom:0;{yon}:0;width:44%;display:flex;flex-direction:column;justify-content:center;padding:0 {G*0.055:.0f}px;
 background:linear-gradient(to {'right' if yon=='left' else 'left'},rgba(255,255,255,{x.perde}),rgba(255,255,255,{x.perde*0.6:.2f}) 60%,rgba(255,255,255,0))}}
h1{{font:800 {G*0.052:.0f}px/1.02 '{x.font}',sans-serif;letter-spacing:-.02em;color:{x.renk};margin:0 0 {G*0.014:.0f}px;text-wrap:balance}}
p{{font:500 {G*0.019:.0f}px/1.4 '{x.govde}',sans-serif;color:{x.renk};opacity:.85;margin:0 0 {G*0.022:.0f}px;max-width:90%}}
b{{align-self:flex-start;font:600 {G*0.017:.0f}px '{x.govde}',sans-serif;background:{x.vurgu};color:#fff;padding:{G*0.011:.0f}px {G*0.024:.0f}px;border-radius:999px}}
</style></head><body><div class="z"><div class="m"><h1>{html.escape(x.baslik)}</h1>
{f'<p>{html.escape(x.alt)}</p>' if x.alt else ''}{f'<b>{html.escape(x.dugme)}</b>' if x.dugme else ''}</div></div></body></html>"""
    c = chrome()
    if not c:
        sys.exit("Chrome bulunamadı")
    with tempfile.TemporaryDirectory() as t:
        h = Path(t) / "b.html"; h.write_text(s, encoding="utf-8")
        subprocess.run([c, "--headless=new", "--hide-scrollbars", f"--window-size={G},{Y}", "--virtual-time-budget=6000",
                        f"--screenshot={os.path.abspath(x.cikti)}", h.as_uri()], capture_output=True, timeout=90)
    print(x.cikti if os.path.exists(x.cikti) else "olmadı")


if __name__ == "__main__":
    main()
