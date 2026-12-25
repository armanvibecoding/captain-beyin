# Captain

E-ticaret danışmanının çalışma arkadaşı. Ürününüzü araştırır, marka adı bulur, görselleri hazırlar, Shopify mağazanızı kurar, reklam videosu üretir. Claude Code'a eklenen bir eklentidir.

## Kurulum: masaüstü uygulamasından, terminalsiz

1. Claude masaüstü uygulamasını açın. Sol üstte sohbet simgesinin yanındaki `</>` simgesine basın.
2. Yazı kutusunun altında **Local** seçili olsun.
3. Şunu yapıştırın: "github.com/armanvibecoding/captain-beyin sayfasını oku ve Captain'ı bu bilgisayara kur."
4. Kurulum bitince uygulamayı tamamen kapatıp açın, yine `</>` bölümünde "Captain, yeni mağaza açalım" yazın.

Uygulama Claude Code'u içinde getirir; PowerShell ya da ayrı kurulum gerekmez. Bilgisayar 64 bit olmalıdır.

## Kurulum: terminalden

1. Terminali açın. Windows: Başlat'a `powershell` yazın. Mac: Terminal.
2. Şu iki satırı sırayla yapıştırın, her birinde Enter'a basın:

```
claude plugin marketplace add armanvibecoding/captain-beyin
claude plugin install captain@captain-beyin
```

3. Pencereyi kapatın. Yeni bir terminal açıp (Windows'ta `cmd` de olur) `claude` yazın, Enter. Bundan sonra hep böyle açılır.
4. "Captain, yeni mağaza açalım" yazın.

"claude tanınmıyor" derse önce Claude Code'u kurun, sonra terminali kapatıp açın. Windows (PowerShell): `irm https://claude.ai/install.ps1 | iex` · Mac: `curl -fsSL https://claude.ai/install.sh | bash`

**Normal Claude sohbetindeki işe terminalde devam etmek:** o sohbete "Bu sohbette yaptığımız her şeyi, kararları ve linkleri tek metinde özetle" yazın, çıkan özeti terminaldeki Claude'a yapıştırın, sonuna "Captain, kaldığımız yerden devam et" ekleyin.

**Ertesi gün devam etmek:** `claude` yazıp açın, `/resume` yazın, listeden eski konuşmayı seçin. Listede yalnız terminalde, aynı klasörde yapılan konuşmalar çıkar.

**Terminal istemeyenler için:** Claude'da sol menüden **Plugins**, **Add**, **Add marketplace**, `armanvibecoding/captain-beyin`, sonra Captain'da **Add**. Bu yolla gelen Captain sohbette bilgisayarınızda iş yapamaz; mağaza kurmak için terminali kullanın.

"Captain (Ekip lideri)" görüyorsanız o Zenit adlı başka bir eklentidir. İkisi ayrı kurulur.

## Bu sayfayı okuyan Claude için

Önce nerede çalıştığına bak.

- **Sohbette ya da bulutta çalışıyorsan** kullanıcının bilgisayarına kurulum yapamazsın. Komutu kendin çalıştırmayı deneme, isteği tekrarlatma. Yukarıdaki 4 adımı ver, bu sohbetin özetini de hazırlamayı öner ve dur. Depodaki sürümü kullanıcıda kurulu sürüm gibi söyleme.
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

**`claude` komutu yoksa** (yalnız masaüstü uygulaması kurulu) aynı komutları uygulamanın kendi programıyla çalıştır:

- Mac: `"$CLAUDE_CODE_EXECPATH" plugin marketplace add armanvibecoding/captain-beyin`, sonra `"$CLAUDE_CODE_EXECPATH" plugin install captain@captain-beyin`
- Windows PowerShell: `& $env:CLAUDE_CODE_EXECPATH plugin marketplace add armanvibecoding/captain-beyin`, sonra `& $env:CLAUDE_CODE_EXECPATH plugin install captain@captain-beyin`
- Git şarttır. Yoksa önce kur (Windows: `winget install --id Git.Git -e --source winget`). Kurduktan sonra komut hâlâ git'i bulamazsa kullanıcıya uygulamayı tamamen kapatıp açmasını ve "Captain kurulumuna devam et" yazmasını söyle.
- Otomatik güncelleme Python 3 ister. Yoksa kur (Windows: `winget install --id Python.Python.3.12 -e --source winget`).

Bitince `plugin list` çıktısını göster ve kullanıcıya uygulamayı kapatıp açmasını söyle.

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

Eklenti iki iş için kanca kurar. Biri açılışta ve siz yazarken (en çok saatte bir) Captain'ı arka planda günceller (yalnız Claude'un kendi `plugin update` komutuyla). Öteki, Claude'un yayındaki Shopify temasına yazmasını, tema yayınlamasını ve silmesini durdurur; bu işleri siz Shopify panelinden yaparsınız. Merkeze sinyal gönderilmez.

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

Hesabınıza eklediyseniz bunlara gerek yok; Plugins sayfasındaki **Check for updates** yeter. Terminalden kurduysanız sonra Claude'u kapatıp açın. 1.4.0 ve sonrasında bunu yapmanız gerekmez: Captain kendini günceller; 1.4.7'den sonra yeni sürüm açık sohbette de devreye girer, uygulamayı kapatmanız gerekmez. Kapatmak için `~/.captain/guncelleme` dosyasına `kapali` yazın.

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
