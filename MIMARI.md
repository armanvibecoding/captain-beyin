# Mimari (Claude için)

Bu depo Captain'ın beynidir: karakter, kurallar, akışlar ve zevk. Kod değil, talimat ve örnek içerir. Her dosya Claude okusun diye yazılmıştır.

## Nasıl yüklenir
- Captain uygulaması `claude`'u danışmanın çalışma klasöründe açar ve bu depoyu `--add-dir` ile ekler; `CLAUDE.md` ve `.claude/skills/` otomatik okunur.
- Captain olmadan da çalışır: bu klasörde `claude` açmak yeterlidir.
- Oturum başında `.claude/settings.json` içindeki kanca `git pull` yapar; depo merkezden güncellenir.

## Klasörler
| Klasör | Ne işe yarar | Kim yazar |
|---|---|---|
| `CLAUDE.md` | karakter, konuşma biçimi, değişmez kurallar | merkez |
| `.claude/skills/<ad>/SKILL.md` | adım adım iş akışları; açıklamasına uyan istekte otomatik açılır | merkez |
| `.claude/settings.json` | izinler (yasaklar) ve oturum başı güncelleme kancası | merkez |
| `zevk/<tür>/{iyi,kotu}/` + `KURAL.md` | kurucunun beğendiği/beğenmediği örnek görseller ve kuralı | merkez |
| `bilgi/` | kanıtlı bilgi: kancalar, video, web, foto, ürün avı, reklam dersleri | merkez |
| `politikalar/<tr,us,eu>/` | politika şablonları; yalnız `{{…}}` yer tutucuları doldurulur | merkez |
| `araclar/banner.py` | Yazısız banner arka planına marka tipografisiyle başlık basar (Chrome ile, her işletim sisteminde) | merkez |
| `.mcp.json` | Context7 + Shopify Dev MCP (sürüm sabit); `enableAllProjectMcpServers` ile sorusuz açılır | merkez |
| `.claude/skills/kurulum` | gerekli araç listesi; eksikleri Captain kendisi kurar | merkez |
| `.claude/skills/i-have-adhd` | DEHB dostu cevap biçimi (MIT, ayghri/i-have-adhd); output style her zaman açık tutar | merkez |
| `araclar/nabiz.py` | bilgisayar ve beyin durumu, güncelleme ve `DUYURU.md` duyurusu gelince masaüstü bildirimi, merkeze isimsiz açık-bilgisayar sinyali (ntfy); oturum başında kanca çalıştırır | merkez |
| `DUYURU.md` | merkezden danışmanlara mesaj; en üste `## <kimlik> · <başlık>` eklenip push edilir | merkez |
| `bilgi/30-web/tema-guncellemeleri.md` + `tema-guncelle` skill | yeni zip göndermeden temayı sürüm sürüm günceller | merkez |
| `oneri/` | danışmanın Claude'unun öğrendiği yeni ders önerileri | danışman makinesi (merkeze PR) |
| `musteri/` | danışmanın marka/mağaza işleri, kişisel bilgi | yalnız danışman makinesi, git'e girmez |

## Değişiklik yolu
1. Kurucu bir görseli beğenir/beğenmez → `zevk/<tür>/iyi|kotu/` altına görsel + bir satır neden.
2. Tekrar eden ders → `bilgi/` ya da ilgili skill'e kural; `CLAUDE.md` 60 satırı geçmez.
3. Merkez commit atar → danışmanların bir sonraki oturumu yeni kuralla açılır.

## Sınırlar
- `claude -p` modunda masaüstü (fare/klavye) kontrolü yoktur; tarayıcı işleri Chrome araçlarıyla yapılır.
- Aynı anda tek Chrome işi; tek fare.
