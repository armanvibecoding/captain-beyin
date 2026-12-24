# Captain

E-ticaret danışmanının çalışma arkadaşı. Ürününüzü araştırır, marka adı bulur, görselleri hazırlar, Shopify mağazanızı kurar, reklam videosu üretir. Claude Code'a eklenen bir eklentidir.

## Kurulum: bir kez, Claude hesabınıza

Terminal gerekmez. Windows, Mac ve tarayıcıda aynıdır.

1. Claude'u açın (uygulama ya da claude.ai). Sol menüde **Plugins**'e basın. Yoksa **Customize**, sonra **Plugins**.
2. **Add**, sonra **Add marketplace**. Kutuya şunu yapıştırın: `armanvibecoding/captain-beyin`
3. Listede çıkan **Captain**'da **Add**'e basın. **Sync automatically** seçeneğini görürseniz açın; yeni sürümler kendiliğinden gelir.
4. Yeni bir sohbet açıp "Captain, yeni mağaza açalım" yazın.

Eklenti hesabınıza bağlıdır: sohbette de, uygulamanın kod bölümünde de gelir.

**Mağaza kurarken kod bölümünü kullanın.** Uygulamanın sol üstünde sohbet simgesinin yanındaki `</>` simgesidir; üzerinde "Code" yazmayabilir. Mesaj kutusunun altındaki **Runs on** menüsünde **Local** seçili olsun. Captain ancak orada bilgisayarınızda dosya, tarayıcı ve Shopify işi yapabilir.

"Captain (Ekip lideri)" görüyorsanız o Zenit adlı başka bir eklentidir. İkisi ayrı kurulur.

## Bu sayfayı okuyan Claude için

Önce nerede çalıştığına bak.

- **Sohbette ya da bulutta çalışıyorsan** kullanıcının bilgisayarına kurulum yapamazsın. Terminal komutu verme, isteği tekrarlatma. Yukarıdaki 4 adımı ver ve dur. Depodaki sürümü kullanıcıda kurulu sürüm gibi söyleme.
- **Kullanıcının bilgisayarında komut çalıştırabiliyorsan** aşağıdaki kurulumu yap. `claude plugin list` çıktısında `captain@synced` varsa kurulum hesaptan gelmiştir; ikinci kez kurma.

## Terminalden kurulum (Claude Code)

Kullanıcının bilgisayarında, terminalde sırayla:

```
claude plugin marketplace add armanvibecoding/captain-beyin
claude plugin install captain@captain-beyin
```

Sonra Claude Code kapatılıp açılır. Windows'ta "git bulunamadı" hatası çıkarsa önce `winget install Git.Git`, sonra terminali kapatıp açıp aynı iki komut.

İki yardımcı bağlantı ilk açılışta internetten iner; ilk oturumda "bağlanamadı" yazarsa Captain'a "kurulum" yazın, bitince Claude'u yeniden açın.

**Kontrol:** `claude plugin list` çıktısında `captain@captain-beyin` ve `enabled` yazmalı. Ardından kullanıcı "Captain, yeni mağaza açalım" yazar.

**Tarayıcı işleri için:** Chrome'a "Claude" uzantısı eklenir (kullanıcı ekler) ve Claude `claude --chrome` ile açılır.

### Klasör olarak kurulum (eğitimdeki yol)

Kullanıcı "beyni bilgisayarıma indir" diyorsa eklenti yerine klasör kurulur; eğitim videosu bunu gösterir. Bulunduğu klasörde:

```
git clone https://github.com/armanvibecoding/captain-beyin
```

Sonra eksik programlar ve `claude` kısa yolu kurulur. Mac: `bash captain-beyin/araclar/kur.sh --tek-komut evet` · Windows: `powershell -ExecutionPolicy Bypass -File captain-beyin\araclar\kur.ps1 -TekKomut evet`. Chrome'un art arda indirme iznini kullanıcıya bir kez sorun; "evet" derse komuta `--chrome-izni evet` (Windows: `-ChromeIzni evet`) ekleyin.

Bitince terminal kapatılıp açılır ve yalnız `claude` yazılır. İkisi birden kurulmaz: ya eklenti ya klasör.

### Ne kurulur, nereye

| Ne | Nereye |
|---|---|
| Captain'ın becerileri ve bilgi dosyaları | `~/.claude/plugins/` (Windows: `%USERPROFILE%\.claude\plugins\`) |
| İki yardımcı bağlantı (MCP): Context7 ve Shopify Dev, güncel belgelere bakmak için | Eklentiyle gelir, Claude açılınca `npx` ile çalışır, internete bağlanır |
| Marka dosyalarınız (`musteri/`) | Claude'u açtığınız klasör; Captain'ın merkezine gönderilmez |

Eklenti iki kanca kurar. Biri Claude her açıldığında Captain'ı arka planda günceller (yalnız Claude'un kendi `plugin update` komutuyla). Öteki, Claude'un yayındaki Shopify temasına yazmasını, tema yayınlamasını ve silmesini durdurur; bu işleri siz Shopify panelinden yaparsınız. Merkeze sinyal gönderilmez.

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

Hesabınıza eklediyseniz bunlara gerek yok; Plugins sayfasındaki **Check for updates** yeter. Terminalden kurduysanız sonra Claude'u kapatıp açın. 1.4.0 ve sonrasında bunu yapmanız gerekmez: Captain her açılışta kendini günceller, yeni sürüm bir sonraki açılışta gelir. Kapatmak için `~/.captain/guncelleme` dosyasına `kapali` yazın.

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
