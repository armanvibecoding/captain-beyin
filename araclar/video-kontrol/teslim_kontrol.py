#!/usr/bin/env python3
"""Reklam videosu teslim öncesi kontrol (kırmızı çizgiler). Danışmana gitmeden önce ZORUNLU.

Kullanım:
  python3 araclar/video-kontrol/teslim_kontrol.py video1.mp4 [video2.mp4 ...]
  python3 araclar/video-kontrol/teslim_kontrol.py kurgu/index.html      # render öncesi metin taraması
Çıkış kodu: 0 = GEÇTİ, 1 = en az bir KALDI. KALDI olan video danışmana gönderilmez.

Ölçülenler (kural: .claude/skills/reklam-videosu/SKILL.md "YAPMA" listesi):
  FIYAT     ekranda/metinde fiyat (₺, TL, $, €)                        -> KALDI
  KESIM     klip kesiminden önceki 120 ms'de ses > -30 dBFS (söz kesildi) -> KALDI
  SON       son 300 ms'de ses > -30 dBFS (video söz/gülüşün ortasında bitiyor) -> KALDI
  SESSIZ    0,6 sn'den uzun sessizlik (-35 dB)                         -> KALDI
  SEVIYE    entegre ses -15 ±1,5 LUFS dışı ya da tepe > -1 dBTP         -> KALDI
  ALAN      yazı güvenli alan dışında (y 270-1250, x 65-920, 1080x1920'de) -> KALDI
  SOZ       ekrandaki yazının kelimeleri konuşmada yok (whisper varsa)   -> KALDI
  PLAN      yanında <ad>.plan.json yok ya da plan_kontrol.py'den geçmiyor -> KALDI
  SURE      video 10-20 sn (organik planda 6-15 sn) dışında ya da plandan 1,5 sn'den çok sapıyor -> KALDI
  BOSLUK    0,9 sn'den uzun yerde ses, videonun söz seviyesinin 12 dB altında (ortam sesi var ama olay yok) -> KALDI
  DELIK/ORTAM kesimde dijital sessizlik ya da ortam sesinde ≥12 dB sıçrama -> UYARI
Gereken: ffmpeg/ffprobe (PATH'te), macOS 'swift' (OCR için), numpy.
Whisper: CAPTAIN_WHISPER_PY ortam değişkeni faster-whisper kurulu bir python'u gösterirse SOZ ölçülür.
"""
import json, os, re, shutil, subprocess, sys, tempfile, unicodedata
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_kontrol

KOK = Path(__file__).resolve().parent
OCR = KOK / "ocr.swift"
FIYAT_RE = re.compile(r"(₺|\$|€|£)\s?\d[\d.,]*|\d[\d.,]*\s?(TL|tl|Tl|₺|TRY|lira|USD|EUR|\$|€)(?![a-zçğıöşü])")
SAFE = dict(y0=270, y1=1250, x0=65, x1=920)  # 1080x1920 referansı
KONUSMA_DB = -30.0   # bu seviyenin üstü = söz/gülüş/efekt (video -15 LUFS'a göre)
KESIM_PAY = 0.12     # kesimden önce en az bu kadar sessizlik olmalı (sn)
SON_PAY = 0.30


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def norm(s):
    s = s.lower().replace("ı", "i").replace("İ", "i")
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if c.isalnum() or c == " ")


def ses_dizi(video, sr=16000, w=0.02):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(float) / 32768
    n = int(w * sr); k = len(a) // n
    return 20 * np.log10(np.sqrt((a[:k * n].reshape(k, n) ** 2).mean(1)) + 1e-9), w


def kesimler(video, esik=0.12):
    r = run(["ffmpeg", "-nostats", "-i", str(video), "-vf", f"select='gt(scene,{esik})',showinfo", "-an", "-f", "null", "-"])
    ts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    out = []
    for t in ts:
        if not out or t - out[-1] > 0.3:
            out.append(t)
    return out


def sure(video):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)]).stdout.strip())


def seviye(video):
    r = run(["ffmpeg", "-nostats", "-i", str(video), "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    ozet = r[r.rfind("Summary:"):]
    I = re.search(r"I:\s+(-?[0-9.]+) LUFS", ozet); P = re.search(r"Peak:\s+(-?[0-9.]+) dBFS", ozet)
    return (float(I.group(1)) if I else None), (float(P.group(1)) if P else None)


def sessizlik(video, d=0.6):
    r = run(["ffmpeg", "-nostats", "-i", str(video), "-af", f"silencedetect=n=-35dB:d={d}", "-f", "null", "-"]).stderr
    s = [float(x) for x in re.findall(r"silence_start: (-?[0-9.]+)", r)]
    e = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", r)]
    return list(zip(s, e))


def ocr_kareler(video, dur, tmp):
    run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", "fps=2", str(Path(tmp) / "k%04d.jpg")])
    kareler = sorted(Path(tmp).glob("k*.jpg"))
    if not shutil.which("swift") or not kareler:
        return None
    r = run(["swift", str(OCR)] + [str(k) for k in kareler])
    satir = []
    for ln in r.stdout.splitlines():
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        idx = int(Path(d["f"]).stem[1:]) - 1
        d["sn"] = idx * 0.5
        if (d["y1"] - d["y0"]) * 1920 < 28:   # küçük sahne yazısı (cihaz etiketi vb.) sayılmaz
            continue
        if sum(c.isalnum() and c.isascii() or c in "çğıöşüÇĞİÖŞÜ₺" for c in d["t"]) < 3:  # OCR gürültüsü
            continue
        satir.append(d)
    return satir


def whisper_kelimeler(video, tmp):
    py = os.environ.get("CAPTAIN_WHISPER_PY")
    if not py or not Path(py).exists():
        return None
    wav = Path(tmp) / "ses.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-ac", "1", "-ar", "16000", str(wav)])
    kod = ("import sys,json,wave,numpy as np\nfrom faster_whisper import WhisperModel\n"
           "wf=wave.open(sys.argv[1]);a=np.frombuffer(wf.readframes(wf.getnframes()),dtype=np.int16).astype(np.float32)/32768\n"
           "m=WhisperModel('small',device='cpu',compute_type='int8')\n"
           "s,_=m.transcribe(a,language='tr',word_timestamps=True)\n"
           "print(json.dumps([[w.word.strip(),w.start,w.end] for x in s for w in x.words]))")
    r = run([py, "-I", "-c", kod, str(wav)])
    try:
        return json.loads(r.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return None


def bosluklar(db, w, dur, esik=0.9):
    """Sözün olmadığı, yerine olay sesinin de konmadığı aralıklar. Seviye videonun kendi söz seviyesine göredir."""
    n = max(1, int(0.1 / w)); k = len(db) // n
    if not k:
        return []
    blok = db[:k * n].reshape(k, n).max(1); sinir = np.percentile(blok, 90) - 12
    out, bas = [], None
    for i, sessiz in enumerate(list(blok < sinir) + [False]):
        if sessiz and bas is None:
            bas = i
        elif not sessiz and bas is not None:
            s, e = bas * n * w, i * n * w
            if e - s >= esik and e < dur - 0.4:   # kapanış kuyruğu MUZIK uyarısında
                out.append((s, e))
            bas = None
    return out


def organik_mi(v):
    p, _ = plan_kontrol.kor.oku(Path(v).with_suffix(".plan.json"))
    return bool(p) and plan_kontrol.kucuk(p.get("tur")) == "organik"


def kontrol_plan(v, dur):
    y = Path(v).with_suffix(".plan.json")
    if not y.exists():
        return [("KALDI", "PLAN", f"{y.name} yok; önce plan_kontrol.py ile plan sınanır")]
    B = [("KALDI", t, f"planda: {m}") for t, m in plan_kontrol.oku(y)]
    if not B:
        S = json.loads(y.read_text(encoding="utf-8"))["sahneler"]
        hedef = float(S[-1]["son"]) - float(S[0]["bas"])
        if abs(hedef - dur) > 1.5:
            B.append(("KALDI", "SURE", f"plan {hedef:g} sn, video {dur:.1f} sn: video plana göre kurulmamış"))
    return B


def kontrol_metin(yol):
    bulgu = []
    for i, ln in enumerate(Path(yol).read_text(errors="ignore").splitlines(), 1):
        m = FIYAT_RE.search(ln)
        if m:
            bulgu.append(("KALDI", "FIYAT", f"{yol}:{i}: '{m.group(0)}'"))
    return bulgu


def kontrol_video(v):
    B = []
    dur = sure(v)
    db, w = ses_dizi(v)
    B += kontrol_plan(v, dur)
    organik = organik_mi(v)
    alt, ust = (6, 15) if organik else (10, 20)
    if not alt <= dur <= ust + 0.5:
        B.append(("KALDI", "SURE", f"{dur:.1f} sn ({alt}-{ust} olmalı)"))
    for s, e in bosluklar(db, w, dur):
        B.append(("KALDI", "BOSLUK", f"{s:.1f}-{e:.1f} sn: söz yok, olay sesi de yok"))
    # SEVIYE
    I, P = seviye(v)
    if I is None or abs(I + 15) > 1.5 or (P is not None and P > -1):
        B.append(("KALDI", "SEVIYE", f"{I} LUFS, tepe {P} dBFS (hedef -15 ±1,5, tepe ≤ -1)"))
    # SESSIZ
    for s, e in sessizlik(v):
        if e - s >= 0.6 and s > 0.3 and e < dur - 0.3:
            B.append(("KALDI", "SESSIZ", f"{s:.2f}-{e:.2f} sn ({e - s:.2f} sn sessizlik)"))
    # KESIM / DELIK / ORTAM
    for c in kesimler(v):
        i = int(round(c / w)); p = int(KESIM_PAY / w)
        once = db[max(0, i - p):i]
        if len(once) and once.max() > KONUSMA_DB:
            B.append(("KALDI", "KESIM", f"{c:.2f} sn: kesimden önceki {int(KESIM_PAY*1000)} ms'de ses {once.max():.0f} dBFS (söz/ses kesildi)"))
        yakin = db[max(0, i - 3):i + 3]
        if len(yakin) and yakin.min() < -90:
            B.append(("UYARI", "DELIK", f"{c:.2f} sn: kesimde dijital sessizlik ({yakin.min():.0f} dB), ses deliği duyulur"))
        a1 = np.median(db[max(0, i - 25):max(0, i - 5)]) if i > 25 else None
        a2 = np.median(db[i + 5:i + 25]) if i + 25 < len(db) else None
        if a1 is not None and a2 is not None and abs(a1 - a2) >= 12:
            B.append(("UYARI", "ORTAM", f"{c:.2f} sn: ortam sesi {a1:.0f} -> {a2:.0f} dB sıçrıyor"))
    # SON
    son = db[-int(SON_PAY / w):]
    if son.max() > KONUSMA_DB:
        B.append(("KALDI", "SON", f"son {int(SON_PAY*1000)} ms'de ses {son.max():.0f} dBFS: video sözün/gülüşün ortasında bitiyor"))
    with tempfile.TemporaryDirectory() as tmp:
        oc = ocr_kareler(v, dur, tmp)
        kel = whisper_kelimeler(v, tmp)
    if oc is None:
        B.append(("UYARI", "OCR", "swift/Vision yok: fiyat ve güvenli alan ölçülemedi, kareye gözle bak"))
        oc = []
    # FIYAT + ALAN
    fiyat, alan = {}, {}
    for d in oc:
        m = FIYAT_RE.search(d["t"])
        if m:
            fiyat.setdefault(m.group(0), []).append(d["sn"])
        y0, y1, x0, x1 = d["y0"] * 1920, d["y1"] * 1920, d["x0"] * 1080, d["x1"] * 1080
        if y0 < SAFE["y0"] - 8 or y1 > SAFE["y1"] + 8 or x0 < SAFE["x0"] - 8 or x1 > SAFE["x1"] + 8:
            alan.setdefault(d["t"], []).append((d["sn"], int(y0), int(y1), int(x0), int(x1)))
    for t, s in fiyat.items():
        B.append(("KALDI", "FIYAT", f"'{t}' ekranda {min(s):.1f}-{max(s):.1f} sn"))
    bant = {}
    for t, s in alan.items():   # aynı bölge (kanca/altyazı/CTA) tek satır
        sn, y0, y1, x0, x1 = s[0]
        k = y0 // 150
        if k not in bant:
            bant[k] = [t, sn, y0, y1, x0, x1, 0]
        b = bant[k]; b[2] = min(b[2], y0); b[3] = max(b[3], y1); b[4] = min(b[4], x0); b[5] = max(b[5], x1); b[6] += len(s)
    for t, sn, y0, y1, x0, x1, n in bant.values():
        B.append(("KALDI", "ALAN", f"'{t}' ({sn:.1f} sn, {n} karede) y {y0}-{y1}, x {x0}-{x1} (izin y 270-1250, x 65-920)"))
    # SOZ: ekran yazısı = söz (kanca başlığı, yani 0. saniyede görünen yazı muaf)
    if kel is None:
        B.append(("UYARI", "SOZ", "whisper yok (CAPTAIN_WHISPER_PY): ekran yazısı = söz ölçülmedi"))
    else:
        import difflib
        kel_n = [(norm(k[0]).strip(), k[1], k[2]) for k in kel]
        kanca_y = [((d["y0"] + d["y1"]) / 2) for d in oc if d["sn"] == 0]   # kanca başlığı muaf
        satirlar = []   # benzer OCR satırları tek satıra indirgenir (OCR harf hatası tekrar raporlanmaz)
        for d in oc:
            if FIYAT_RE.search(d["t"]) or any(abs((d["y0"] + d["y1"]) / 2 - y) < 0.03 for y in kanca_y):
                continue
            if re.search(r"[\u0400-\u04FF]", d["t"]):   # OCR'nin Kiril harfli gürültüsü
                continue
            n = norm(d["t"])
            for st in satirlar:
                yakin = d["sn"] - st[2] <= 1.0   # yalnız art arda karelerdeki aynı satır birleşir
                if yakin and (difflib.SequenceMatcher(None, n, st[0]).ratio() > 0.6 or n in st[0] or st[0] in n):
                    if len(n) > len(st[0]): st[0] = n
                    st[2] = d["sn"]
                    break
            else:
                satirlar.append([n, d["sn"], d["sn"]])
        def duyuldu(x, sn):   # yazı ekrandayken (±2 sn) söylenmiş mi
            return any(difflib.SequenceMatcher(None, x, h).ratio() >= 0.6
                       for h, a, b in kel_n if sn - 2.5 <= a <= sn + 1.5)
        for n, sn, _ in satirlar:
            ws = [x for x in n.split() if len(x) >= 4]
            eksik = [x for x in ws if not duyuldu(x, sn)]
            if not organik and ws and len(eksik) / len(ws) >= 0.5:   # organikte kanca yazısı söylenmez
                B.append(("KALDI", "SOZ", f"{sn:.1f} sn ekranda '{n}': konuşmada yok {eksik}"))
        if kel:
            son_soz = kel[-1][2]
            kuyruk = db[int(son_soz / w):]
            if dur - son_soz >= 1.0 and np.median(kuyruk) < -32:
                B.append(("UYARI", "MUZIK", f"son sözden ({son_soz:.1f} sn) sonra {dur - son_soz:.1f} sn müzik/ses yok (medyan {np.median(kuyruk):.0f} dB)"))
    return B, dict(sure=round(dur, 2), lufs=I, tepe=P)


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    kaldi = False
    for a in sys.argv[1:]:
        if Path(a).suffix.lower() in {".mp4", ".mov", ".webm", ".m4v"}:
            B, ozet = kontrol_video(a)
        else:
            B, ozet = kontrol_metin(a), {}
        k = any(x[0] == "KALDI" for x in B)
        kaldi |= k
        print(f"\n== {Path(a).name}  {'KALDI' if k else 'GEÇTİ'}  {ozet}")
        for durum, tur, msj in B:
            print(f"  [{durum}] {tur}: {msj}")
    sys.exit(1 if kaldi else 0)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):  # Windows'ta Türkçe harf ve ₺ hata vermesin
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
