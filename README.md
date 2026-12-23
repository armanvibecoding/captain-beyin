# Captain

E-ticaret danışmanının çalışma arkadaşı. Ürününüzü araştırır, marka adı bulur, görselleri hazırlar, Shopify mağazanızı kurar, reklam videosu üretir. Claude Code'a eklenen bir eklentidir.

## Linki nereye atacaksınız

**Bilgisayarınızdaki Claude Code'a.** Terminalde `claude` yazınca ya da Claude masaüstü uygulamasında "Code" sekmesinde açılan yerdir. Şunu yazın:

> Şu eklentiyi kur: https://github.com/armanvibecoding/captain-beyin

claude.ai sohbetine ya da bulutta çalışan Claude'a atmayın. Orası sizin bilgisayarınıza bir şey kuramaz.

Claude Code yoksa önce onu kurun: https://code.claude.com/docs/en/setup

## Claude için kurulum

Kullanıcının bilgisayarında, terminalde sırayla:

```
claude plugin marketplace add armanvibecoding/captain-beyin
claude plugin install captain@captain-beyin
```

Sonra Claude Code kapatılıp açılır. Windows'ta "git bulunamadı" hatası çıkarsa önce `winget install Git.Git`, sonra terminali kapatıp açıp aynı iki komut.

İki yardımcı bağlantı ilk açılışta internetten iner; ilk oturumda "bağlanamadı" yazarsa Captain'a "kurulum" yazın, bitince Claude'u yeniden açın.

**Kontrol:** `claude plugin list` çıktısında `captain@captain-beyin` ve `enabled` yazmalı. Ardından kullanıcı "Captain, yeni mağaza açalım" yazar.

**Tarayıcı işleri için:** Chrome'a "Claude" uzantısı eklenir (kullanıcı ekler) ve Claude `claude --chrome` ile açılır.

### Ne kurulur, nereye

| Ne | Nereye |
|---|---|
| Captain'ın becerileri ve bilgi dosyaları | `~/.claude/plugins/` (Windows: `%USERPROFILE%\.claude\plugins\`) |
| İki yardımcı bağlantı (MCP): Context7 ve Shopify Dev, güncel belgelere bakmak için | Eklentiyle gelir, Claude açılınca `npx` ile çalışır, internete bağlanır |
| Marka dosyalarınız (`musteri/`) | Claude'u açtığınız klasör; Captain'ın merkezine gönderilmez |

Eklenti açılışta kendiliğinden kod çalıştıran bir kanca kurmaz ve merkeze sinyal göndermez.

### İsteğe bağlı: gerekli programlar

Captain'ın kullandığı programlar: Git, Node.js, Python 3, ffmpeg, Google Chrome, Shopify CLI. Kullanıcı Captain'a "kurulum" yazınca eksikler kurulur. Kurulum betikleri `araclar/kur.sh` (Mac) ve `araclar/kur.ps1` (Windows); kurulu olanı atlar.

### İstenecek izinler

- Claude, komut çalıştırmadan önce onay ister. Ne yaptığını okuyup onaylayın.
- Program kurulurken Mac parolanızı, Windows ise yönetici onayını isteyebilir. Parolayı siz yazarsınız, Claude'a söylemezsiniz.
- Chrome'un ChatGPT, Flow, Gemini ve ElevenLabs'ten art arda dosya indirme izni: ayrıca sorulur, "hayır" diyebilirsiniz.

### Güncelleme

```
claude plugin marketplace update captain-beyin
claude plugin update captain@captain-beyin
```

Sonra Claude'u kapatıp açın. Kendiliğinden güncellensin isterseniz: Claude içinde `/plugin` → Marketplaces → captain-beyin → auto-update açık.

### Kaldırma

```
claude plugin uninstall captain@captain-beyin
claude plugin marketplace remove captain-beyin
```

Marka dosyalarınız silinmez. Program ve Chrome izni kurduysanız onlar da kalır.

## Captain'ı zaten klasör olarak kullananlar

Bilgisayarınızda `captain-beyin` klasörü varsa bir şey yapmayın; eskisi gibi çalışır ve kendini günceller. Eklentiyi ayrıca kurmayın.

## Kullanım hakkı

Tüm hakları saklıdır, yalnız yetkili danışmanlar kullanabilir: [LICENSE](LICENSE).
