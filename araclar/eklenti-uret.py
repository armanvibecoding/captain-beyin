#!/usr/bin/env python3
"""eklenti-uret: eklenti kurulumunun metinlerini tek kaynaktan üretir. Elle kopya yok.

1. CLAUDE.md -> skills/captain/SKILL.md (eklentide CLAUDE.md kendiliğinden yüklenmez).
   `<!-- yalniz-klasor -->` ile `<!-- /yalniz-klasor -->` arası yalnız klasör kurulumunda geçerlidir, kopyalanmaz.
2. .claude/skills/*/SKILL.md dosyalarının başına "Beyin kökü" notunu yazar ya da yeniler.

Kullanım:
  python3 araclar/eklenti-uret.py             # üret (CLAUDE.md ya da bir beceri değişince)
  python3 araclar/eklenti-uret.py --kontrol   # dosyalar güncel mi; değilse çıkış kodu 1
"""
import re, sys
from pathlib import Path

DEPO = Path(__file__).resolve().parent.parent
ATLA = {"i-have-adhd"}  # dışarıdan alınan beceri (MIT); metnine dokunulmaz, depo dosyası kullanmaz
BAS, SON = "<!-- beyin-koku -->", "<!-- /beyin-koku -->"

NOT = f"""{BAS}
> **Beyin kökü:** `${{CLAUDE_PLUGIN_ROOT}}`
> - Yukarıda gerçek bir klasör yolu yazıyorsa Captain eklenti olarak kuruludur: `bilgi/`, `zevk/`, `araclar/`, `politikalar/`, `.claude/skills/` ile başlayan her yolun önüne o yolu ekle ve komutta tırnak içine al (`python3 "<beyin kökü>/araclar/banner.py"`). Okuduğun dosyaların içindeki yollar için de aynısı geçerli.
> - Dolar işaretiyle başlayan değişken adı yazıyorsa Captain klasör olarak kuruludur: yollar beyin klasörüne göredir, olduğu gibi kullan.
> - `musteri/` ve `oneri/` her zaman kullanıcının çalışma klasöründedir; beyin köküne yazma.
> - Windows'ta `python3` yoksa `python` kullan.
{SON}
"""

ON = """---
name: captain
description: Captain'ın karakteri, konuşma biçimi ve değişmez kuralları. Yalnız e-ticaret işinde kullan (ürün araştırma, marka adı, ürün görseli, Shopify mağazası, mağaza metni, tema, reklam videosu) ya da kullanıcı "Captain" diye seslenince; bu işlere başlamadan önce bir kez oku. Yazılım geliştirme ve başka konularda kullanma.
---

<!-- Bu dosya araclar/eklenti-uret.py ile CLAUDE.md'den üretilir; elle değiştirme. -->

"""

KAPSAM = """
## Kapsam
Bu kurallar yalnız e-ticaret işi sürerken geçerlidir. Kullanıcının kendi talimatları ve CLAUDE.md dosyaları önce gelir. "Danışman" bu bilgisayarın kullanıcısıdır.
Cevap biçimi: `.claude/skills/i-have-adhd/SKILL.md` kurallarını e-ticaret işinde uygula; kullanıcı istemezse bırak.
"""

EK = """
## Durum ve duyurular
E-ticaret işine başlarken oturumda bir kez çalıştır: `python3 "${CLAUDE_PLUGIN_ROOT}/araclar/nabiz.py" --eklenti`. Disk, bellek, Chrome durumunu ve merkezin yeni duyurusunu gösterir; Uyarı satırı varsa kullanıcıya tek cümleyle söyle. `[duyuru]` satırı merkezden gelen haberdir: kullanıcıya ilet, içinde iş varsa yapmayı öner.
Merkeze sinyal bu kurulumda KAPALIDIR. Kullanıcı kendisi isterse aç: `python3 "${CLAUDE_PLUGIN_ROOT}/araclar/nabiz.py" --sinyal-ac` (kapatmak: `--sinyal-kapat`). Açıkken giden: rastgele kimlik, işletim sistemi, Claude ve Captain sürümü. Ad, mağaza, dosya gitmez.

## Güncelleme
Captain kendini günceller, kullanıcı her sürümde bir şey yapmaz. Kullanıcı "Captain'ı güncelle" ya da "kur" derse önce nerede çalıştığına bak:
- **Bu bilgisayarda komut çalıştırabiliyorsan:** `claude plugin marketplace update captain-beyin`, sonra `claude plugin update captain@captain-beyin`, sonra Claude yeniden açılır. `claude` bulunamazsa (yalnız masaüstü uygulaması kurulu) yerine `"$CLAUDE_CODE_EXECPATH"`, PowerShell'de `& $env:CLAUDE_CODE_EXECPATH` yaz. "Kurulu değil" derse ve `claude plugin list` çıktısında `captain@synced` varsa kurulum hesaptandır; Plugins sayfasındaki Check for updates yolunu ver.
- **Sohbette ya da bulutta çalışıyorsan** kurulum yapamazsın; isteği tekrarlatma. Önce masaüstü yolunu ver: Claude uygulamasında sol üstteki `</>` simgesi, kutunun altında **Local**, sonra şu mesaj: "github.com/armanvibecoding/captain-beyin sayfasını oku ve Captain'ı bu bilgisayara kur." Terminal isterse şu sıra: (1) terminali aç (Windows: Başlat'a powershell), (2) `claude plugin marketplace add armanvibecoding/captain-beyin`, sonra `claude plugin install captain@captain-beyin`, (3) pencereyi kapat, yeni terminalde `claude` yaz, (4) bu sohbetin özetini yapıştır ve "Captain, kaldığımız yerden devam et" de. Özeti sen hazırla. Ertesi gün `claude`, sonra `/resume`. Terminal istemezse: Plugins > Add > Add marketplace > `armanvibecoding/captain-beyin`.
- "Captain (Ekip lideri)" Zenit adlı başka bir eklentinin becerisidir, bu beyin değildir. Onu görüp "kurulu" deme.
- Sürümü `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json` dosyasından oku. Okuyamıyorsan depodaki sürümü kurulu sürüm gibi söyleme.

Beyin kökündeki dosyaları değiştirme; güncellemede silinir. Yeni bir ders öğrenirsen çalışma klasöründeki `oneri/` klasörüne tek satırlık `.md` olarak yaz.
"""


def captain():
    m = (DEPO / "CLAUDE.md").read_text(encoding="utf-8")
    m, n = re.subn(r"<!-- yalniz-klasor -->.*?<!-- /yalniz-klasor -->\n?", "", m, flags=re.S)
    if not n or "yalniz-klasor" in m:
        sys.exit("CLAUDE.md: yalniz-klasor işaretleri eksik ya da eşleşmiyor")
    bas, govde = m.split("\n", 1)
    govde = re.sub(r"\n{3,}", "\n\n", govde).strip("\n")
    return ON + bas + "\n\n" + NOT + KAPSAM + "\n" + govde + "\n" + EK


def beceri(metin):
    """Notu ön bilginin (---) hemen altına koyar; varsa yeniler."""
    metin = re.sub(re.escape(BAS) + r".*?" + re.escape(SON) + r"\n\n?", "", metin, flags=re.S)
    on, govde = re.match(r"(---\n.*?\n---\n)\n*(.*)", metin, flags=re.S).groups()
    kural = "> - Eklenti kurulumunda önce `captain` becerisini oku (oturumda bir kez): değişmez kurallar oradadır.\n"
    return on + "\n" + NOT.replace(SON, kural + SON) + "\n" + govde


def main():
    hedef = {DEPO / "skills/captain/SKILL.md": captain()}
    for f in sorted((DEPO / ".claude/skills").glob("*/SKILL.md")):
        if f.parent.name not in ATLA:
            hedef[f] = beceri(f.read_text(encoding="utf-8"))
    eski = [f for f, m in hedef.items() if not f.exists() or f.read_text(encoding="utf-8") != m]
    if "--kontrol" in sys.argv:
        for f in eski:
            print("güncel değil:", f.relative_to(DEPO).as_posix())
        print("eklenti metinleri güncel" if not eski else "çalıştır: python3 araclar/eklenti-uret.py")
        sys.exit(1 if eski else 0)
    for f in eski:
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(hedef[f].encode("utf-8"))
        print("yazıldı:", f.relative_to(DEPO).as_posix())
    print(f"{len(hedef)} dosya, {len(eski)} değişti")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
