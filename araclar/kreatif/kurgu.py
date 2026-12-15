#!/usr/bin/env python3
"""Tavo kreatif v2 kurgusu: 4 HyperFrames projesi (1080x1920, 24 fps).
Klipler kreatif-v2/klip, altyazı stil A (Montserrat 900, kelime kelime, yeşil kutu).
Kullanım: python3 kurgu.py [ad...]   (ad: tr-anim us-anim tr-ugc us-ugc)"""
import json, os, shutil, sys, pathlib

KOK = pathlib.Path(__file__).resolve().parent
KLIP = KOK.parent / "klip"
YM = KOK.parent.parent  # yalama-mati
MUZIK = pathlib.Path.home() / "Downloads/mixkit-know-better-220.mp3"
INK, AC, CREAM, GREEN = "#1F4D45", "#E8774A", "#F6EFE6", "#2fbf71"
SON = 4.0  # kapanış kartı süresi

# Kelime zamanları (whisper) varsa: kurgu/kelimeler.json {klip: [[kelime, bas, bit], ...]}
KEL = json.loads((KOK / "kelimeler.json").read_text()) if (KOK / "kelimeler.json").exists() else {}

# segment: (klip, media_bas, sure, ses_kazanci, altyazi)  altyazi: [(metin, bas, bit)] segment içi saniye; '*kelime*' = anahtar
VIDEO = {
    "tr-anim": dict(dil="tr", hook="Her banyo böyle bitiyordu", seg=[
        ("anim-A1", 0.0, 3.2, 1.6, []),
        ("anim-A2", 0.3, 3.3, 3.98, [("Ta ki bunu *duvara* yapıştırana kadar", 0.15, 3.1)]),
        ("anim-A3", 0.2, 3.2, 1.8, [("Biraz *fıstık* *ezmesi…*", 0.2, 2.9)]),
        ("anim-A4", 0.0, 4.8, 2.2, [("…ve banyoyu *fark* *etmiyor* bile", 0.4, 4.4)]),
        ("anim-A5", 0.0, 4.0, 3.98, [("Tırnak kesimi.", 0.2, 1.4), ("Veteriner.", 1.4, 2.4), ("Yalnız *kalma.*", 2.4, 3.8)]),
    ]),
    "us-anim": dict(dil="us", hook="Every bath ended like this", seg=[
        ("anim-A1", 0.0, 3.2, 1.6, []),
        ("anim-A2", 0.3, 3.3, 3.98, [("Until I stuck *THIS* to the wall", 0.15, 3.1)]),
        ("anim-A3", 0.2, 3.2, 1.8, [("A little *peanut* *butter…*", 0.2, 2.9)]),
        ("anim-A4", 0.0, 4.8, 2.2, [("…and he *forgets* it's bath time", 0.4, 4.4)]),
        ("anim-A5", 0.0, 4.0, 3.98, [("Nail trims.", 0.2, 1.4), ("Vet visits.", 1.4, 2.4), ("Home *alone.*", 2.4, 3.8)]),
    ]),
}
# UGC segmentleri konuşma zamanına göre ugc_seg() ile kurulur
UGC = {
    "tr-ugc": dict(dil="tr", hook="Köpeğimi yıkamak için 3 kişi lazımdı", anahtar={"üç", "3", "vantuzlu", "fıstık", "kıpırdamıyor", "beş", "5", "tırnak", "link", "linki"}),
    "us-ugc": dict(dil="us", hook="It took 2 people to bathe him", anahtar={"two", "2", "suction", "peanut", "notice", "five", "nail", "link"}),
}
KES = {  # klip: (media_bas, media_bit) — doğru sahne + konuşma (whisper + kare kontrolü)
    "tr-U1": (1.75, 5.7), "tr-U2": (4.0, 7.6), "tr-U3": (0.0, 3.4), "tr-U4": (0.0, 4.9), "tr-U5": (1.9, 7.1),
    "us-U1": (1.6, 6.6), "us-U2": (0.0, 4.4), "us-U3": (0.0, 3.4), "us-U4": (0.0, 4.9), "us-U5": (2.0, 5.8),
}
# altyazı: (metin, media_bas, media_bit) — konuşulan metin, whisper zamanına göre
YAZI = {
    "tr-U1": [("Köpeğimi yıkamak için", 2.0, 3.6), ("*3* *kişi* lazımdı.", 3.6, 4.85), ("*Ciddiyim.*", 4.85, 5.6)],
    "tr-U2": [("Arkası *vantuzlu,*", 4.1, 4.8), ("bakın.", 4.8, 5.3)],
    "tr-U3": [("Biraz *fıstık* *ezmesi…*", 0.1, 1.6)],
    "tr-U4": [("Bakın, *kıpırdamıyor* bile.", 0.1, 1.8), ("*5* *dakikada* bitti.", 3.1, 4.7)],
    "tr-U5": [("*Tırnak* keserken de", 2.2, 3.5), ("kullanıyorum.", 3.5, 4.3), ("*Linki* bırakıyorum.", 4.3, 6.8)],
    "us-U1": [("It used to take", 1.9, 3.2), ("*two* *people* to bathe him.", 3.2, 5.2), ("I'm not *kidding.*", 5.3, 6.4)],
    "us-U2": [("Then I *found* this.", 0.0, 0.9), ("*Suction* cups on the back.", 2.0, 3.4), ("*Watch.*", 3.4, 3.9)],
    "us-U3": [("A little *peanut* *butter…*", 0.0, 2.0)],
    "us-U4": [("Look at him.", 0.0, 0.6), ("He doesn't even *notice.*", 0.6, 1.5), ("Done in *five* *minutes.*", 3.1, 4.8)],
    "us-U5": [("Works for *nail* *trims* too.", 2.3, 4.4), ("*Link's* below.", 4.4, 5.6)],
}


def ugc_seg(ad):
    p = "tr" if ad.startswith("tr") else "us"
    seg = []
    for i in range(1, 6):
        k = f"{p}-U{i}"
        a, b = KES[k]
        cap = [(m, max(0, s - a), min(b - a, e - a)) for m, s, e in YAZI[k] if e > a]
        seg.append((k, a, b - a, 1.4, cap))
    return seg


# Yakın çekim: tr-U2'deki kadın Selin'e benzemiyor → kadraj mata yakınlaşır, yüz dışarıda kalır
CROP = {"tr-U2": "left:-702px;top:-520px;width:1782px;height:3168px"}


def gruplar(kelimeler, n=3):
    """kelimeler: [(metin, bas, bit, anahtar)] -> 2-3 kelimelik gruplar, cümle sonunda böl."""
    g, cur = [], []
    for w in kelimeler:
        if cur and (len(cur) >= n or w[1] - cur[-1][2] > 0.45 or cur[-1][0][-1:] in ".?!,…"):
            g.append(cur); cur = []
        cur.append(w)
    if cur: g.append(cur)
    return g


def proje(ad, cfg, seg):
    dil = cfg["dil"]
    d = KOK / ad
    if d.exists(): shutil.rmtree(d)
    (d / "assets").mkdir(parents=True)
    for s in seg:
        shutil.copy(KLIP / f"{s[0]}.mp4", d / "assets" / f"{s[0]}.mp4")
    shutil.copy(KOK.parent / "foto" / "foto-1-beyaz.png", d / "assets" / "urun.png")
    shutil.copy(YM / "logo.png", d / "assets" / "logo.png")
    if MUZIK.exists(): shutil.copy(MUZIK, d / "assets" / "muzik.mp3")

    t = 0.0; vids = []; kel = []
    for i, (k, ms, du, vol, cap) in enumerate(seg):
        ek = CROP.get(k, '')
        vids.append(f'<video id="v{i}" class="clip vid" src="assets/{k}.mp4" data-start="{t:.3f}" data-duration="{du:.3f}" data-media-start="{ms:.3f}" data-track-index="{i%2}" data-has-audio="true" data-volume="{vol}" playsinline style="z-index:{i+1};{ek}"></video>')
        if isinstance(cap, tuple):  # whisper kelimeleri
            anah = cfg.get("anahtar", set())
            for w, s, e in cap[1]:
                kel.append((w, t + s, t + e, w.lower().strip(".,!?…") in anah))
        else:
            for metin, s, e in cap:
                ws = metin.split(); tot = sum(len(x.strip("*")) for x in ws) or 1; x0 = t + s
                for w in ws:
                    dd = (e - s) * len(w.strip("*")) / tot
                    kel.append((w.strip("*"), x0, x0 + dd, w.startswith("*")))
                    x0 += dd
        t += du
    TOP = t + SON
    G = gruplar(kel)
    gj = [dict(s=g[0][1], e=g[-1][2] + 0.12, w=[dict(t=w[0], s=w[1], e=w[2], k=w[3]) for w in g]) for g in G]
    for i in range(len(gj) - 1):
        gj[i]['e'] = min(gj[i]['e'], gj[i + 1]['s'] - 0.06)
    cap_html = "".join(f'<div class="g" id="g{i}">' + "".join(f'<span class="w{" k" if w["k"] else ""}"><b></b>{w["t"]}</span>' for w in g["w"]) + "</div>" for i, g in enumerate(gj))
    son = dict(tr=("Tavo Yalama Matı", "Bugün %40 indirim", "₺329", "₺549", "Hemen al"), us=("Tavo Lick Mat", "40% off today", "$24", "$40", "Shop now"))[dil]
    html = f"""<!doctype html>
<html lang="{'tr' if dil=='tr' else 'en'}"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Montserrat,sans-serif}}
.vid{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
#hook{{position:absolute;left:70px;right:150px;top:290px;text-align:center;z-index:30;opacity:0}}
#hook span{{display:inline-block;background:#fff;color:{INK};font:900 76px/1.08 Montserrat;padding:14px 30px 20px;border-radius:26px;box-shadow:0 18px 50px rgba(0,0,0,.35);letter-spacing:-.02em}}
.g{{position:absolute;left:70px;right:150px;top:1010px;text-align:center;font:900 84px/1.15 Montserrat;color:#fff;letter-spacing:-.01em;text-shadow:0 6px 24px rgba(0,0,0,.6),0 0 4px rgba(0,0,0,.6);z-index:25;opacity:0}}
.w{{display:inline-block;position:relative;margin:0 .1em;padding:.02em .16em;transform-origin:50% 80%}}
.w b{{position:absolute;inset:0;border-radius:18px;background:{GREEN};transform:scaleX(0);transform-origin:0 50%;z-index:-1;box-shadow:0 10px 30px rgba(0,0,0,.35)}}
#son{{position:absolute;inset:0;background:{CREAM};z-index:40;opacity:0;text-align:center;color:{INK}}}
#son .urun{{position:absolute;left:150px;top:340px;width:740px;height:740px;object-fit:contain;mix-blend-mode:multiply}}
#son .logo{{position:absolute;left:360px;top:150px;width:300px;height:150px;object-fit:contain;mix-blend-mode:multiply}}
#son h1{{position:absolute;left:70px;right:150px;top:1150px;font:900 76px/1.05 Montserrat;letter-spacing:-.02em}}
#son .ind{{position:absolute;left:70px;right:150px;top:1265px;font:800 54px Montserrat;color:{AC}}}
#son .fiyat{{position:absolute;left:70px;right:150px;top:1345px;font:900 96px Montserrat}}
#son .fiyat s{{font:700 54px Montserrat;opacity:.45;margin-left:24px}}
#son .cta{{position:absolute;left:150px;width:700px;top:1500px;height:150px;border-radius:80px;background:{AC};color:#fff;font:900 66px/150px Montserrat;box-shadow:0 20px 50px rgba(232,119,74,.45)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOP:.3f}" data-width="1080" data-height="1920">
{chr(10).join(vids)}
<div id="hook" class="clip" data-start="0" data-duration="{seg[0][2]:.3f}" data-track-index="5"><span>{cfg['hook']}</span></div>
<div id="caps" class="clip" data-start="0" data-duration="{t:.3f}" data-track-index="6" data-track-kind="captions" style="position:absolute;inset:0;z-index:25">{cap_html}</div>
<div id="son" class="clip" data-start="{t:.3f}" data-duration="{SON}" data-track-index="7">
<img class="logo" src="assets/logo.png" alt=""><img class="urun" src="assets/urun.png" alt="">
<h1>{son[0]}</h1><div class="ind">{son[1]}</div><div class="fiyat">{son[2]}<s>{son[3]}</s></div><div class="cta" id="cta">{son[4]} →</div></div>
{'<audio id="muzik" class="clip" src="assets/muzik.mp3" data-start="0" data-duration="%.3f" data-track-index="9" data-volume="0.22" data-fade-in="0.3" data-fade-out="1.2"></audio>' % TOP if MUZIK.exists() else ''}
</div>
<script>
const tl=gsap.timeline({{paused:true}});
const G={json.dumps(gj)};
tl.fromTo('#hook',{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.18,ease:'back.out(2)'}},0);
tl.fromTo('#hook span',{{rotation:-2}},{{rotation:0,duration:.4,ease:'elastic.out(1,.5)'}},0);
tl.to('#hook',{{opacity:0,duration:.15}},{seg[0][2]-0.2:.3f});
G.forEach((g,i)=>{{const el=document.getElementById('g'+i);tl.set(el,{{opacity:1}},Math.max(0,g.s-0.05));
 g.w.forEach((w,j)=>{{const we=el.querySelectorAll('.w')[j];tl.fromTo(we,{{scale:.6,opacity:0,y:30}},{{scale:1,opacity:1,y:0,duration:.26,ease:'back.out(2.6)'}},Math.max(0,w.s-0.06));
  const bx=we.querySelector('b');tl.fromTo(bx,{{scaleX:0}},{{scaleX:1,duration:.15,ease:'power3.out'}},w.s);if(!w.k)tl.to(bx,{{opacity:0,duration:.12}},w.e);}});
 tl.to(el,{{opacity:0,duration:.1}},g.e);}});
tl.fromTo('#son',{{opacity:0}},{{opacity:1,duration:.25}},{t:.3f});
tl.fromTo('#son .urun',{{scale:.7,rotation:-12,opacity:0}},{{scale:1,rotation:0,opacity:1,duration:.6,ease:'back.out(1.6)'}},{t+0.1:.3f});
tl.fromTo('#son h1',{{y:40,opacity:0}},{{y:0,opacity:1,duration:.35,ease:'power3.out'}},{t+0.35:.3f});
tl.fromTo('#son .ind',{{y:30,opacity:0}},{{y:0,opacity:1,duration:.3}},{t+0.55:.3f});
tl.fromTo('#son .fiyat',{{scale:1.4,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:'back.out(2)'}},{t+0.75:.3f});
tl.fromTo('#cta',{{y:60,opacity:0}},{{y:0,opacity:1,duration:.35,ease:'back.out(2)'}},{t+1.0:.3f});
tl.fromTo('#cta',{{scale:1}},{{scale:1.06,duration:.35,yoyo:true,repeat:5,ease:'sine.inOut'}},{t+1.4:.3f});
window.__timelines["main"]=tl;
</script></body></html>"""
    (d / "index.html").write_text(html)
    return d, TOP


if __name__ == "__main__":
    sec = sys.argv[1:] or list(VIDEO) + list(UGC)
    for ad in sec:
        if ad in VIDEO:
            p, top = proje(ad, VIDEO[ad], VIDEO[ad]["seg"])
        else:
            p, top = proje(ad, UGC[ad], ugc_seg(ad))
        print(p, round(top, 2))
