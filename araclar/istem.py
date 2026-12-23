#!/usr/bin/env python3
"""Sabit + değişken JSON'u birleştirip yapıştırılacak istem metni üretir.
Kullanım: python3 araclar/istem.py sabit.json degisken.json [> istem.txt]
Dosyalar istem-sablon.json'daki "sabit" / "degisken" yapısında olabilir ya da doğrudan iç blok."""
import json, sys

def yukle(yol, anahtar):
    d = json.load(open(yol, encoding="utf-8"))
    return d.get(anahtar, d)

def duz(d, on=""):
    for k, v in d.items():
        if v in ("", [], {}):
            continue
        if isinstance(v, dict):
            yield from duz(v, f"{on}{k} ")
        else:
            yield f"{on}{k}: {', '.join(v) if isinstance(v, list) else v}."

def temiz(d):
    if isinstance(d, dict):
        return {k: temiz(v) for k, v in d.items() if v not in ("", [], {}) and temiz(v) not in ("", [], {})}
    return d

def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    s, d = yukle(sys.argv[1], "sabit"), yukle(sys.argv[2], "degisken")
    oran = d.get("aspect_ratio", "2:3")
    kac = s.pop("avoid", [])
    istem = {"prompt": temiz({**s, **d})}
    print(f"Generate this image exactly, aspect ratio {oran}, highest resolution:")
    print(json.dumps(istem, ensure_ascii=False))
    print("\nSame brief as a paragraph: " + " ".join(duz({**s, **d})))
    if kac:
        print("Avoid: " + ", ".join(kac) + ".")

if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):  # Windows'ta Türkçe harf ve ₺ hata vermesin
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
