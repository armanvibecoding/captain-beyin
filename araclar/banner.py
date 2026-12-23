#!/usr/bin/env python3
"""banner: yazısız banner arka planına marka tipografisiyle başlık basar (ChatGPT'ye yazı yazdırılmaz).
Kullanım:
  python3 araclar/banner.py ARKA.png CIKTI.png --baslik "Tek mat, sakin bir köpek." --alt "Vantuzla duvara yapışır." \
      --taraf sol --renk "#1F4D45" --vurgu "#F08A5D" --font "Plus Jakarta Sans" [--dugme "Hemen al"]
Taraf: görselin boş bırakılan üçte biri (sol / sag). Chrome gerekir (Mac, Windows, Linux).
Niş başına hazır komutlar: zevk/banner/KURAL.md. Arka plan PNG ya da JPEG olabilir.
Koyu zemin (spor, gadget): --perde-renk "#0E1113" --renk "#F2F4F5"; açık vurguda --dugme-yazi "#0E1113".
Tek ağırlıklı font (Instrument Serif, Young Serif) için --agirlik 400 ver; font indirilemezse araç durur.
"""
import argparse, base64, html, os, shutil, subprocess, sys, tempfile, urllib.request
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
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big"), "png"
    if b[:2] == b"\xff\xd8":  # JPEG: SOF işaretçisini ara
        i = 2
        while i < len(b) - 9:
            if b[i] != 0xFF:
                i += 1; continue
            m = b[i + 1]
            if m in (0xC0, 0xC1, 0xC2):
                return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big"), "jpeg"
            i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
    sys.exit("Arka plan PNG ya da JPEG değil; önce PNG'ye çevir.")


def rgb(h):
    h = h.lstrip("#")
    return ",".join(str(int(h[k:k + 2], 16)) for k in (0, 2, 4))


def main():
    a = argparse.ArgumentParser()
    a.add_argument("arka"); a.add_argument("cikti")
    a.add_argument("--baslik", required=True); a.add_argument("--alt", default="")
    a.add_argument("--dugme", default=""); a.add_argument("--taraf", default="sol", choices=["sol", "sag"])
    a.add_argument("--renk", default="#15171b"); a.add_argument("--vurgu", default="#c6e52b")
    a.add_argument("--perde", type=float, default=0.55, help="metin tarafındaki beyaz perde yoğunluğu 0-1")
    a.add_argument("--perde-renk", default="#ffffff", help="perde rengi; koyu fotoğrafta koyu renk ver")
    a.add_argument("--dugme-yazi", default="#ffffff", help="düğme yazı rengi; açık vurgu renginde koyu ver")
    a.add_argument("--font", default="Plus Jakarta Sans"); a.add_argument("--govde", default="Inter")
    a.add_argument("--agirlik", default="800", help="başlık ağırlığı; fontta olmayan ağırlık verilirse araç durur")
    a.add_argument("--buyuk-harf", action="store_true", help="başlık BÜYÜK HARF (spor)")
    a.add_argument("--dil", default="tr", choices=["tr", "en"], help="büyük harfte i→İ için tr")
    x = a.parse_args()
    G, Y, tur = boyut(x.arka)
    pr = rgb(x.perde_renk)
    veri = base64.b64encode(Path(x.arka).read_bytes()).decode()
    yon = "left" if x.taraf == "sol" else "right"
    f = x.font.replace(" ", "+"); g = x.govde.replace(" ", "+")
    url = f"https://fonts.googleapis.com/css2?family={f}:wght@{x.agirlik}&family={g}:wght@400;500;600&display=block"
    try:
        css = urllib.request.urlopen(url, timeout=15).read().decode()
    except Exception as e:
        sys.exit(f"Font indirilemedi ({e}). İnternet yok ya da font adı yanlış: {url}")
    if f"font-family: '{x.font}'" not in css or f"font-weight: {x.agirlik}" not in css:
        sys.exit(f"'{x.font}' {x.agirlik} ağırlığı Google Fonts'ta yok; --agirlik değerini değiştir (tek ağırlıklı serifte 400).")
    s = f"""<!doctype html><html lang="{x.dil}"><head><meta charset="utf-8">
<link href="{url}" rel="stylesheet">
<style>html,body{{margin:0;width:{G}px;height:{Y}px;overflow:hidden}}
.z{{position:relative;width:{G}px;height:{Y}px;background:url(data:image/{tur};base64,{veri}) center/cover}}
.m{{position:absolute;top:0;bottom:0;{yon}:0;width:44%;display:flex;flex-direction:column;justify-content:center;padding:0 {G*0.055:.0f}px;
 background:linear-gradient(to {'right' if yon=='left' else 'left'},rgba({pr},{x.perde}),rgba({pr},{x.perde*0.6:.2f}) 60%,rgba({pr},0))}}
h1{{font:{x.agirlik} {G*0.052:.0f}px/1.02 '{x.font}',sans-serif;letter-spacing:{'.01em;text-transform:uppercase' if x.buyuk_harf else '-.02em'};color:{x.renk};margin:0 0 {G*0.014:.0f}px;text-wrap:balance}}
p{{font:500 {G*0.019:.0f}px/1.4 '{x.govde}',sans-serif;color:{x.renk};opacity:.85;margin:0 0 {G*0.022:.0f}px;max-width:90%}}
b{{align-self:flex-start;font:600 {G*0.017:.0f}px '{x.govde}',sans-serif;background:{x.vurgu};color:{x.dugme_yazi};padding:{G*0.011:.0f}px {G*0.024:.0f}px;border-radius:999px}}
</style></head><body><div class="z"><div class="m"><h1>{html.escape(x.baslik)}</h1>
{f'<p>{html.escape(x.alt)}</p>' if x.alt else ''}{f'<b>{html.escape(x.dugme)}</b>' if x.dugme else ''}</div></div></body></html>"""
    c = chrome()
    if not c:
        sys.exit("Chrome bulunamadı")
    with tempfile.TemporaryDirectory() as t:
        h = Path(t) / "b.html"; h.write_text(s, encoding="utf-8")
        subprocess.run([c, "--headless=new", "--hide-scrollbars", f"--window-size={G},{Y}", "--virtual-time-budget=6000",
                        f"--screenshot={os.path.abspath(x.cikti)}", h.as_uri()], capture_output=True, timeout=90)
    if not os.path.exists(x.cikti):
        sys.exit("olmadı: Chrome görüntü üretmedi")
    print(x.cikti)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):  # Windows'ta Türkçe harf ve ₺ hata vermesin
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
