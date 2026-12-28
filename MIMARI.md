# Mimari (Claude için)

Bu depo Captain'ın beynidir: karakter, kurallar, akışlar ve zevk. Kod değil, talimat ve örnek içerir. Her dosya Claude okusun diye yazılmıştır.

## Nasıl yüklenir
İki yol vardır, aynı dosyaları kullanır:

**1. Klasör kurulumu** (mevcut danışmanlar)
- Captain uygulaması `claude`'u danışmanın çalışma klasöründe açar ve bu depoyu `--add-dir` ile ekler; `CLAUDE.md` ve `.claude/skills/` otomatik okunur.
- Captain olmadan da çalışır: bu klasörde `claude` açmak yeterlidir.
- Oturum başında `.claude/settings.json` içindeki kanca `git pull` yapar; depo merkezden güncellenir.

**2. Eklenti kurulumu** (`claude plugin install captain@captain-beyin`)
- `.claude-plugin/plugin.json` becerileri `.claude/skills/` içinden gösterir; taşınmaz, kopyalanmaz.
- `CLAUDE.md` eklentide yüklenmez. `araclar/eklenti-uret.py` ondan `skills/captain/SKILL.md` üretir; `<!-- yalniz-klasor -->` arası kopyalanmaz.
- Becerilerin başındaki "Beyin kökü" notu `${CLAUDE_PLUGIN_ROOT}` ile gerçek yolu verir. Klasör kurulumunda değişken açılmaz ve yollar eskisi gibi görelidir.
- `hooks/hooks.json`: açılışta `araclar/eklenti-guncelle.py` sürümü arka planda yeniler (sonraki açılışta geçerli) ve canlı tema kapısı çalışır. Merkeze sinyal yoktur; `.claude/settings.json` (izin yasakları, konuşma stili) eklentiyle gelmez.
- Kullanıcılar değişikliği ancak `plugin.json` içindeki `version` artınca alır.

## Klasörler
| Klasör | Ne işe yarar | Kim yazar |
|---|---|---|
| `CLAUDE.md` | karakter, konuşma biçimi, değişmez kurallar | merkez |
| `.claude/skills/<ad>/SKILL.md` | adım adım iş akışları; açıklamasına uyan istekte otomatik açılır | merkez |
| `.claude/settings.json` | izinler (yasaklar), oturum başı güncelleme kancası ve canlı tema kapısı | merkez |
| `araclar/canli-tema-kapisi.py` | yayındaki temaya yazan, tema yayınlayan ya da silen araç çağrısını durdurur; klasörde ve eklentide çalışır, tarayıcı tıklamasını göremez | merkez |
| `zevk/<tür>/{iyi,kotu}/` + `KURAL.md` | kurucunun beğendiği/beğenmediği örnek görseller ve kuralı | merkez |
| `zevk/YON.md` | her mağazanın yönü: şüphe → kanıt → görünüş → kör kapı; hazır niş tablosunun yerine geçti | merkez |
| `arsiv/` | geçerli kurallarla çelişen eski notlar; iş yaparken okunmaz | merkez |
| `bilgi/05-formuller/` | her işin denklemi ve kalıbı; beceriler önce buraya bakar | merkez |
| `bilgi/` | kanıtlı bilgi: kancalar, video, web, foto, ürün avı, reklam dersleri | merkez |
| `politikalar/<tr,us,eu>/` | iade, kargo, kullanım şartları şablonları; yalnız `{{…}}` yer tutucuları doldurulur | merkez |
| `araclar/banner.py` | Yazısız banner arka planına marka tipografisiyle başlık basar (Chrome ile, her işletim sisteminde) | merkez |
| `araclar/foto_olcu.py` | büyütülmüş dosyayı ve kırpılıp adı değiştirilmiş kareyi ölçer; `on-test/foto.py` ve `magaza-denetim.py` kullanır | merkez |
| `.mcp.json` | Context7 + Shopify Dev MCP (sürüm sabit); `enableAllProjectMcpServers` ile sorusuz açılır | merkez |
| `.claude/skills/kurulum` | gerekli araç listesi; eksikleri Captain kendisi kurar | merkez |
| `.claude/skills/i-have-adhd` | DEHB dostu cevap biçimi (MIT, ayghri/i-have-adhd); output style her zaman açık tutar | merkez |
| `araclar/kur.sh`, `araclar/kur.ps1` | gerekli programları kurar, kurulu olanı atlar; Chrome iznini sormadan yazmaz | merkez |
| `araclar/mcp-hazirla.py` | `.mcp.json`'daki bağlantıları önceden indirir, yanıt süresini ölçer; kur betikleri çağırır | merkez |
| `araclar/eklenti-uret.py` | eklenti metinlerini `CLAUDE.md`'den üretir (`--kontrol` ile güncelliği ölçer) | merkez |
| `skills/captain/` | üretilen dosya, elle değiştirilmez | betik |
| `.github/` | `kapi`: her sürümün Mac, Windows ve Linux sınaması; `eklenti-sinama`: tam kurulum sınaması | merkez |
| `araclar/nabiz.py` | bilgisayar ve beyin durumu, güncelleme ve `DUYURU.md` duyurusu gelince masaüstü bildirimi, merkeze isimsiz açık-bilgisayar sinyali (ntfy); oturum başında kanca çalıştırır | merkez |
| `DUYURU.md` | merkezden danışmanlara mesaj; en üste `## <kimlik> · <başlık>` eklenip push edilir | merkez |
| `bilgi/30-web/tema-guncellemeleri.md` + `tema-guncelle` skill | yeni zip göndermeden temayı sürüm sürüm günceller | merkez |
| `oneri/` | danışmanın Claude'unun öğrendiği yeni ders önerileri | danışman makinesi (merkeze PR) |
| `musteri/` | danışmanın marka/mağaza işleri, kişisel bilgi | yalnız danışman makinesi, git'e girmez |

## Değişiklik yolu
Danışmanlar `main` dalını çeker. Değişiklik önce `gelisim` dalına itilir; `kapi` sınaması üç sistemde geçince aynı commit `main`e alınır.
1. Kurucu bir görseli beğenir/beğenmez → `zevk/<tür>/iyi|kotu/` altına görsel + bir satır neden.
2. Tekrar eden ders → `bilgi/` ya da ilgili skill'e kural; `CLAUDE.md` 60 satırı geçmez.
3. `CLAUDE.md` ya da bir beceri değiştiyse: `python3 araclar/eklenti-uret.py`.
4. Merkez commit atar → klasör kurulumunda bir sonraki oturum yeni kuralla açılır.
5. Eklenti kullanıcılarına da gitsin istenirse `.claude-plugin/plugin.json` içindeki `version` artırılır (1.0.0 → 1.0.1); artmazsa eklentide hiçbir şey değişmez.

## Sınırlar
- `claude -p` modunda masaüstü (fare/klavye) kontrolü yoktur; tarayıcı işleri Chrome araçlarıyla yapılır.
- Aynı anda tek Chrome işi; tek fare.
