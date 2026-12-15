#!/usr/bin/env python3
"""Tavo ürün görsel dizisi + banner: yazısız AI fotoğrafı üstüne HTML tipografi, headless Chrome ile PNG.
Kullanım: python3 gorsel.py [tr|us|hepsi] [ad...]"""
import os, re, sys, subprocess, pathlib

KOK = pathlib.Path(__file__).resolve().parent
FOTO = KOK.parent / "foto"
CIKTI = KOK / "cikti"
IKON = pathlib.Path.home() / "Documents/radar-gelistirme/prototip/tema-v3/ikon"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

INK, AC, CREAM, SAGE, PAPER = "#1F4D45", "#E8774A", "#F6EFE6", "#8FB39A", "#FFFDF9"


def ik(ad, boy=28, renk="currentColor", kalinlik=2):
    s = (IKON / f"{ad}.svg").read_text()
    s = re.sub(r'width="24"', f'width="{boy}"', s, 1)
    s = re.sub(r'height="24"', f'height="{boy}"', s, 1)
    s = s.replace('stroke="currentColor"', f'stroke="{renk}"').replace('stroke-width="2"', f'stroke-width="{kalinlik}"')
    return s


def f(ad):
    return (FOTO / ad).as_uri()


METIN = {
    "tr": dict(
        marka="TAVO · VANTUZLU YALAMA MATI",
        h1=("Banyo savaşı", "bitti."),
        cip=[("shield-check", "Gıda sınıfı silikon"), ("droplet", "Bulaşık makinesinde yıkanır"), ("paw-print", "Köpek ve kedi")],
        h2=("O yalarken", "sen yıka."),
        stat=[("10+ dk", "oyalanır"), ("4", "vantuz, fayansta durur"), ("20 cm", "geniş yalama alanı")],
        h3="3 adımda sakin banyo",
        adim=[("Sür", "Fıstık ezmesi, yoğurt ya da yaş mama"), ("Yapıştır", "Fayansa bastır, 4 vantuz tutar"), ("Yıka", "O yalarken sen rahatça yıka")],
        h4=("Her kabartmanın", "bir görevi var"),
        etiket=[("Dalgalı oluklar", "Yalamayı yavaşlatır, uzun oyalar"), ("Kabartma noktalar", "Mamayı tutar, dili meşgul eder"), ("Esnek silikon", "Kırılmaz, 230°C'ye dayanır")],
        h5="Sadece banyo için değil",
        alan=[("droplet", "Banyo ve tımar"), ("activity", "Tırnak kesimi"), ("heart-pulse", "Veteriner ve gök gürültüsü"), ("clock", "Evde yalnız kalma")],
        h6="Neden Tavo?",
        sutun=("Tavo", "Sıradan mat"),
        satir=[("Duvarda kalır", "4 güçlü vantuz", "Kayar, düşer"), ("Malzeme", "Gıda sınıfı, BPA yok", "Belirsiz"), ("Temizlik", "Bulaşık makinesi", "Elde ovma"), ("Yüzey", "Oluk + nokta, yavaş yalama", "Düz, 1 dakikada biter")],
        h7="Tek mat, her yere",
        olcu=[("Çap", "20 cm"), ("Ağırlık", "≈150 g"), ("Malzeme", "Gıda sınıfı silikon"), ("Isı", "−40 / +230 °C")],
        puan="4,8", puan_alt="2.140 değerlendirme",
        yorum="“İlk defa banyodan ikimiz de kuru çıktık. Fıstık ezmesini görünce kendisi koşuyor.”",
        yorumcu="Ece K. · İzmir · Golden retriever sahibi",
        # bannerlar
        b1=("Banyo artık", "kavga değil."), b1alt="Duvara yapıştır, fıstık ezmesi sür. O yalarken sen yıka.",
        b2=("Tek mat,", "sakin bir köpek."), b2alt="Tırnak kesimi, veteriner, yalnız kalma. Her stresli anda.",
        cta="Hemen al · %40 indirim", fiyat="₺329", eski="₺549",
    ),
    "us": dict(
        marka="TAVO · SUCTION LICK MAT",
        h1=("Bath time,", "minus the drama."),
        cip=[("shield-check", "Food-grade silicone"), ("droplet", "Dishwasher safe"), ("paw-print", "Dogs & cats")],
        h2=("He licks.", "You wash. Done."),
        stat=[("10+ min", "of calm licking"), ("4", "suction cups grip tile"), ("8 in", "wide licking area")],
        h3="Calm bath in 3 steps",
        adim=[("Spread", "Peanut butter, yogurt or wet food"), ("Stick", "Press on tile, 4 cups hold tight"), ("Wash", "Wash while they lick")],
        h4=("Every ridge", "has a job"),
        etiket=[("Wavy grooves", "Slow down licking"), ("Raised dots", "Hold food, keep the tongue busy"), ("Flexible silicone", "Unbreakable, heat-safe to 450°F")],
        h5="Not just for baths",
        alan=[("droplet", "Bath & grooming"), ("activity", "Nail trims"), ("heart-pulse", "Vet visits & storms"), ("clock", "Home alone")],
        h6="Why Tavo?",
        sutun=("Tavo", "Typical mat"),
        satir=[("Stays on the wall", "4 strong suction cups", "Slides off"), ("Material", "Food-grade, BPA-free", "Unclear"), ("Cleaning", "Dishwasher safe", "Hand scrub"), ("Surface", "Grooves + dots, slow licking", "Flat, gone in 1 min")],
        h7="One mat, anywhere",
        olcu=[("Diameter", "8 in"), ("Weight", "≈5 oz"), ("Material", "Food-grade silicone"), ("Heat", "−40 / +450 °F")],
        puan="4.8", puan_alt="2,140 reviews",
        yorum="“First bath where we both came out dry. Now he runs to the tub when he sees the peanut butter.”",
        yorumcu="Jess M. · Austin, TX · Golden owner",
        b1=("Bath time,", "minus the drama."), b1alt="Stick it to the wall, add peanut butter. They lick, you wash.",
        b2=("One mat.", "One calm pup."), b2alt="Nail trims, vet visits, home alone. Every stressful moment.",
        cta="Shop now · 40% off", fiyat="$24", eski="$40",
    ),
}

CSS = f"""
@font-face{{font-family:'Bricolage';src:url('{(KOK/'font/Bricolage.ttf').as_uri()}');font-weight:200 800}}
@font-face{{font-family:'Manrope';src:url('{(KOK/'font/Manrope.ttf').as_uri()}');font-weight:200 800}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:var(--w);height:var(--h);overflow:hidden}}
body{{font-family:'Manrope',sans-serif;color:{INK};background:{PAPER};-webkit-font-smoothing:antialiased;position:relative}}
.hf{{font-family:'Bricolage',sans-serif;font-weight:800;font-variation-settings:'opsz' 96,'wdth' 100;letter-spacing:-.022em;line-height:.95}}
.ac{{color:{AC}}}
.kicker{{font-weight:800;font-size:19px;letter-spacing:.16em;color:{INK};opacity:.75}}
.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.cip{{display:inline-flex;align-items:center;gap:10px;background:{CREAM};border-radius:999px;padding:14px 24px 14px 18px;font-weight:800;font-size:25px}}
"""


def sayfa(w, h, govde, dil):
    return f"""<!doctype html><html lang="{dil}"><head><meta charset="utf-8"><style>:root{{--w:{w}px;--h:{h}px}}{CSS}</style></head><body>{govde}</body></html>"""


def g1(m):  # kahraman
    cips = "".join(f'<span class="cip">{ik(i,24,AC,2.2)}{t}</span>' for i, t in m["cip"])
    return f"""<div style="position:absolute;inset:0;background:#fff"></div>
<img src="{f('foto-1-beyaz.png')}" style="position:absolute;left:240px;top:270px;width:520px;height:520px;object-fit:contain">
<div style="position:absolute;left:64px;top:64px">
  <div class="kicker">{m['marka']}</div>
  <div class="hf" style="font-size:104px;margin-top:18px">{m['h1'][0]}<br><span class="ac">{m['h1'][1]}</span></div>
</div>
<div style="position:absolute;left:64px;right:64px;bottom:48px;display:flex;flex-wrap:wrap;gap:12px;justify-content:center">{cips}</div>"""


def g2(m):  # fayda + rakam, yazı duvarda
    st = "".join(f'<div style="display:flex;align-items:baseline;gap:16px;padding:16px 0;border-top:2px solid rgba(31,77,69,.18)"><span class="hf" style="font-size:52px;color:{AC};min-width:140px">{a}</span><span style="font-weight:800;font-size:24px">{b}</span></div>' for a, b in m["stat"])
    return f"""<img class="bg" src="{f('foto-2-kullanim.png')}">
<div style="position:absolute;right:0;top:0;bottom:0;width:520px;background:linear-gradient(90deg,rgba(246,239,230,0),rgba(246,239,230,.55) 35%)"></div>
<div style="position:absolute;right:44px;top:440px;width:450px">
  <div class="hf" style="font-size:54px">{m['h2'][0]}<br><span class="ac">{m['h2'][1]}</span></div>
  <div style="margin-top:28px">{st}</div>
</div>"""


def g3(m):  # 3 adım, tam boy şeritler
    kirp = [("foto-2-kullanim.png", "88% 50%"), ("foto-5-olcek.png", "28% 50%"), ("foto-3-kullanim-2.png", "38% 50%")]
    serit = ""
    for n, ((ad, poz), (b, a)) in enumerate(zip(kirp, m["adim"]), 1):
        serit += f"""<div style="position:relative;flex:1;overflow:hidden"><img src="{f(ad)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{poz}">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,34,30,.55) 0%,rgba(12,34,30,0) 30%,rgba(12,34,30,0) 50%,rgba(12,34,30,.9) 100%)"></div>
<div style="position:absolute;left:26px;right:22px;bottom:44px;color:#fff"><div class="hf" style="font-size:96px;color:{AC}">{n}</div>
<div class="hf" style="font-size:44px;margin-top:4px">{b}</div><div style="font-weight:700;font-size:23px;margin-top:10px;line-height:1.25;opacity:.92">{a}</div></div></div>"""
    return f"""<div style="position:absolute;inset:0;display:flex;gap:4px;background:{CREAM}">{serit}</div>
<div class="hf" style="position:absolute;left:0;right:0;top:44px;text-align:center;font-size:64px;color:#fff;text-shadow:0 2px 18px rgba(0,0,0,.35)">{m['h3']}</div>"""


def g4(m):  # makro etiketleri
    noktalar = [(470, 380, 560, 300), (735, 600, 560, 780), (205, 640, 48, 760)]
    katman = ""
    for (px, py, lx, ly), (b, a) in zip(noktalar, m["etiket"]):
        katman += f"""<svg style="position:absolute;inset:0" width="1000" height="1000"><line x1="{px}" y1="{py}" x2="{lx+20}" y2="{ly+20}" stroke="{INK}" stroke-width="2.5"/><circle cx="{px}" cy="{py}" r="13" fill="{PAPER}" stroke="{INK}" stroke-width="4"/><circle cx="{px}" cy="{py}" r="4" fill="{AC}"/></svg>
<div style="position:absolute;left:{lx}px;top:{ly}px;background:{PAPER};border-radius:18px;padding:18px 22px;box-shadow:0 10px 30px rgba(31,77,69,.18);max-width:330px">
<div class="hf" style="font-size:36px">{b}</div><div style="font-weight:700;font-size:23px;margin-top:6px;opacity:.9">{a}</div></div>"""
    return f"""<img class="bg" src="{f('foto-4-makro.png')}">
<div class="hf" style="position:absolute;left:48px;top:48px;font-size:66px;background:{PAPER};padding:28px 34px;border-radius:24px;box-shadow:0 10px 30px rgba(31,77,69,.18)">{m['h4'][0]}<br><span class="ac">{m['h4'][1]}</span></div>{katman}"""


def g5(m):  # kullanım alanları, foto üstünde cam çipler
    t = "".join(f'<div style="background:rgba(255,255,255,.16);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border:1.5px solid rgba(255,255,255,.35);border-radius:20px;padding:20px 22px;display:flex;align-items:center;gap:14px;color:#fff">{ik(i,34,"#fff",2)}<span class="hf" style="font-size:29px;line-height:1.05">{a}</span></div>' for i, a in m["alan"])
    return f"""<img class="bg" src="{f('foto-3-kullanim-2.png')}" style="object-position:50% 20%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,34,30,0) 35%,rgba(12,34,30,.9) 78%)"></div>
<div style="position:absolute;left:52px;right:52px;bottom:52px">
<div class="hf" style="font-size:66px;color:#fff">{m['h5']}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:28px">{t}</div></div>"""


def g6(m):  # kıyas
    satir = ""
    for b, a, c in m["satir"]:
        satir += f"""<div style="display:grid;grid-template-columns:210px 1.15fr 1fr;align-items:center;border-top:2px solid rgba(31,77,69,.12);padding:40px 0">
<div style="font-weight:800;font-size:25px">{b}</div>
<div style="display:flex;gap:12px;align-items:center;font-weight:800;font-size:27px;line-height:1.15;padding:0 14px">{ik('circle-check',34,AC,2.4)}{a}</div>
<div style="display:flex;gap:12px;align-items:center;font-weight:700;font-size:25px;line-height:1.15;opacity:.55;padding:0 14px">{ik('x',28,INK,2.4)}{c}</div></div>"""
    return f"""<div style="position:absolute;inset:0;background:{CREAM};padding:64px 56px">
<div class="kicker">{m['marka']}</div>
<div class="hf" style="font-size:110px;margin:14px 0 18px">{m['h6']}</div>
<div style="display:grid;grid-template-columns:210px 1.15fr 1fr;margin-top:90px;padding-bottom:18px">
<div></div><div class="hf" style="font-size:34px;padding:0 18px;color:{AC}">{m['sutun'][0]}</div><div class="hf" style="font-size:30px;padding:0 18px;opacity:.5">{m['sutun'][1]}</div></div>
{satir}</div>"""


def g7(m):  # ölçü
    o = "".join(f'<div style="padding:18px 0;border-top:2px solid rgba(31,77,69,.12)"><div style="font-weight:800;font-size:20px;letter-spacing:.12em;opacity:.65">{a.upper()}</div><div class="hf" style="font-size:38px;margin-top:6px">{b}</div></div>' for a, b in m["olcu"])
    cap = m["olcu"][0][1]
    return f"""<div style="position:absolute;inset:0;background:#fff"></div>
<div class="hf" style="position:absolute;left:64px;top:64px;font-size:84px">{m['h7']}</div>
<img src="{f('foto-1-beyaz.png')}" style="position:absolute;left:30px;top:230px;width:640px;height:640px;object-fit:contain">
<svg style="position:absolute;left:0;top:0" width="1000" height="1000"><g stroke="{AC}" stroke-width="3"><line x1="72" y1="905" x2="628" y2="905"/><line x1="72" y1="890" x2="72" y2="920"/><line x1="628" y1="890" x2="628" y2="920"/></g></svg>
<div class="hf" style="position:absolute;left:0;width:700px;top:925px;text-align:center;font-size:36px;color:{AC}">{cap}</div>
<div style="position:absolute;left:700px;right:56px;top:300px">{o}</div>"""


def g8(m):  # sosyal kanıt
    yild = "".join(ik("star", 44, "#F5B83D", 0).replace('fill="none"', 'fill="#F5B83D"') for _ in range(5))
    return f"""<img class="bg" src="{f('foto-2-kullanim.png')}" style="object-position:60% 30%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,40,36,0) 30%,rgba(15,40,36,.88) 70%)"></div>
<div style="position:absolute;left:60px;right:60px;bottom:64px;color:#fff">
<div style="display:flex;gap:6px">{yild}</div>
<div style="display:flex;align-items:baseline;gap:18px;margin-top:14px"><span class="hf" style="font-size:120px">{m['puan']}</span><span style="font-weight:800;font-size:26px;opacity:.9">{m['puan_alt']}</span></div>
<div style="font-weight:700;font-size:34px;line-height:1.3;margin-top:18px;max-width:840px">{m['yorum']}</div>
<div style="font-weight:800;font-size:24px;margin-top:18px;opacity:.8">{m['yorumcu']}</div></div>"""


def banner(m, foto, poz, baslik, alt, yon):
    """Masaüstü 2400x1000 (css 1200x500). Tam boy foto, yazı fotoğrafın boş tarafında."""
    sol = yon == "sol"
    if sol:
        perde = "linear-gradient(90deg,rgba(12,34,30,.88) 0%,rgba(12,34,30,.55) 38%,rgba(12,34,30,0) 62%)"; renk, buton_bg, buton_yazi = "#fff", AC, "#fff"
    else:
        perde = "linear-gradient(270deg,rgba(246,239,230,.95) 0%,rgba(246,239,230,.7) 36%,rgba(246,239,230,0) 60%)"; renk, buton_bg, buton_yazi = INK, INK, "#fff"
    return f"""<img class="bg" src="{f(foto)}" style="object-position:{poz}">
<div style="position:absolute;inset:0;background:{perde}"></div>
<div style="position:absolute;top:0;bottom:0;{'left' if sol else 'right'}:64px;width:470px;display:flex;flex-direction:column;justify-content:center;color:{renk}">
<div class="kicker" style="font-size:12px;color:{renk}">{m['marka']}</div>
<div class="hf" style="font-size:62px;margin-top:14px">{baslik[0]}<br><span class="ac">{baslik[1]}</span></div>
<div style="font-weight:700;font-size:19px;line-height:1.4;margin-top:16px">{alt}</div>
<div style="display:flex;align-items:center;gap:18px;margin-top:26px">
<span style="background:{buton_bg};color:{buton_yazi};border-radius:999px;padding:16px 28px;font-weight:800;font-size:18px">{m['cta']}</span>
<span class="hf" style="font-size:34px">{m['fiyat']}</span><s style="font-weight:700;font-size:18px;opacity:.6">{m['eski']}</s></div></div>"""


def banner_mobil(m, foto, poz, baslik, alt):
    """Mobil 1080x1350 (css 540x675). Tam boy foto, yazı altta koyu geçişte."""
    return f"""<img class="bg" src="{f(foto)}" style="object-position:{poz}">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,34,30,0) 38%,rgba(12,34,30,.92) 80%)"></div>
<div style="position:absolute;left:30px;right:30px;bottom:34px;color:#fff">
<div class="hf" style="font-size:50px">{baslik[0]}<br><span class="ac">{baslik[1]}</span></div>
<div style="font-weight:700;font-size:17px;line-height:1.4;margin-top:12px">{alt}</div>
<div style="display:flex;align-items:center;gap:14px;margin-top:20px"><span style="background:{AC};color:#fff;border-radius:999px;padding:14px 22px;font-weight:800;font-size:16px">{m['cta']}</span>
<span class="hf" style="font-size:30px">{m['fiyat']}</span><s style="font-weight:700;font-size:16px;opacity:.65">{m['eski']}</s></div></div>"""


def isler(dil):
    m = METIN[dil]
    kare = {f"{dil}-{i}-{ad}": (fn(m), 1000, 1000) for i, (ad, fn) in enumerate(
        [("kahraman", g1), ("fayda", g2), ("adimlar", g3), ("doku", g4), ("alanlar", g5), ("kiyas", g6), ("olcu", g7), ("yorum", g8)], 1)}
    kare[f"{dil}-banner-1"] = (banner(m, "foto-3-kullanim-2.png", "50% 35%", m["b1"], m["b1alt"], "sol"), 1200, 500)
    kare[f"{dil}-banner-2"] = (banner(m, "foto-2-kullanim.png", "50% 30%", m["b2"], m["b2alt"], "sag"), 1200, 500)
    kare[f"{dil}-banner-1-mobil"] = (banner_mobil(m, "foto-3-kullanim-2.png", "45% 40%", m["b1"], m["b1alt"]), 540, 675)
    kare[f"{dil}-banner-2-mobil"] = (banner_mobil(m, "foto-2-kullanim.png", "60% 35%", m["b2"], m["b2alt"]), 540, 675)
    return kare


def bas(ad, govde, w, h, dil):
    CIKTI.mkdir(exist_ok=True)
    html = CIKTI / f"{ad}.html"
    html.write_text(sayfa(w, h, govde, dil))
    png = CIKTI / f"{ad}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    f"--window-size={w},{h}", "--force-device-scale-factor=2", "--virtual-time-budget=8000",
                    f"--screenshot={png}", html.as_uri()], check=True, capture_output=True)
    return png


if __name__ == "__main__":
    dil = sys.argv[1] if len(sys.argv) > 1 else "hepsi"
    secim = sys.argv[2:]
    for d in (["tr", "us"] if dil == "hepsi" else [dil]):
        for ad, (g, w, h) in isler(d).items():
            if secim and not any(s in ad for s in secim):
                continue
            print(bas(ad, g, w, h, d))
