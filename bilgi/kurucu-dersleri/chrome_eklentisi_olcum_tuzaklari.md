# Chrome eklentisiyle ölçerken yanlış teşhise yol açan tuzaklar (izole dünya, gizli sekme/boş tablo, reklam engelleyici yem testi, mobil viewport iframe yöntemi, Windows Chrome yanlış makine)

İki ayrı oturumda toplam dört kez, ölçüm aracı bozukken "ürün bozuk"
teşhisi kondu. Dördü de aynı sınıf: **enjekte edilen ölçüm, ölçtüğü şeyi
değiştiriyor.**

1. **`window.scrollTo` scroll olayı GÖNDERMİYOR.** Sayfa kayıyor,
   `getBoundingClientRect` doğru okuyor, ama sayfanın kendi `scroll`
   dinleyicisi ve muhtemelen `IntersectionObserver` tetiklenmiyor.
   → Gerçek kaydırma için `computer` aracının `scroll` eylemini kullan.

2. **`display: block !important` enjeksiyonu `display: grid`/`flex`
   tabanlı teknikleri öldürür.** `grid-template-rows: 0fr→1fr` ve
   `max-height` geçişleri "çalışmıyor" göründü; sebep enjeksiyondu.
   → Gizlemeyi geri almak için id seçicisi kullan
   (`#panel{display:block}`), `display` değerini ezme.

3. **`IntersectionObserver` geri çağrıları `javascript_tool` içinde hiç
   tetiklenmiyor** — `document.body` için bile. IO tabanlı bir çözümü
   bu araçla doğrulayamazsın.

4. **`javascript_tool` İZOLE DÜNYADA çalışıyor (2026-09-10, fotoheic).**
   DOM ortak ama JavaScript bağlamı ayrı. Somut bedeli: Stripe gömülü
   ödeme formunu `javascript_tool` içinden mount etmek çerçeveyi HER
   ZAMAN 0 piksel çiziyor — çalışan sayfalarda bile. Beş ölçüm boyunca
   "CSP mi, başlık mı, origin mi, doküman mı" diye arandı; hiçbiri
   değildi. Aynı kod sayfa bağlamından koşturulunca 620 piksel.
   `window.__x = ...` yazıp sonra `javascript_tool` ile okumak da
   çalışmaz: yazan ve okuyan farklı dünyalar.
   → Yalnız mount değil, **TIKLAMA da öyle**: aynı oturumda ikinci kez
     düştüm. `javascript_tool` içinden `button.click()` ile başlatılan
     ödeme akışı canlıda 40 saniye sonra bile 0 piksel verdi; aynı
     tıklama sayfa bağlamındaki bir `<script>`ten yapılınca **2,0
     saniyede** 620 piksel. Yani akışı BAŞLATAN kod da sayfa bağlamında
     olmalı, sadece ölçen kod değil.
   → Sayfa bağlamı gerektiren her ölçümde nonce'lu bir `<script>`
     elemanı enjekte et; hem AKIŞI ORADAN BAŞLAT hem sonucu **DOM'a**
     yaz (`textContent`, `data-*`); DOM ortak olduğu için okunabiliyor.
   → `typeof window.Stripe` gibi okumalar araçtan doğru cevap verebilir;
     bu yanıltıcı, "demek ki aynı dünya" diye düşünme.
   → Nonce'u `script.nonce` ÖZELLİĞİNDEN al; `getAttribute('nonce')`
     tarayıcıda boş döner.

**Kural:** bir davranışı "bozuk" ilan etmeden önce ölçüm aracının o
davranışı etkileyip etkilemediğini sor. Aynı ölçümü ARACI DEĞİŞTİREREK
tekrarla — çıplak bir sayfada çalışıp uygulamada çalışmıyorsa, önce
farkın ölçümde olup olmadığını ele.


5. **ARKA PLANDAKİ PENCERE: Google Ads içeriği hiç çizmiyor
   (2026-09-17, fotoheic).** Chrome penceresi öndeyken kurulan kampanya
   sihirbazı, pencere arkaya düşünce çalışmayı bıraktı. Ölçülen belirti:
   `document.visibilityState === 'hidden'` iken sayfa metni 1264
   karakterden 528'e düşüyor, kampanya tablosu hiç render edilmiyor,
   "Turn off ad blockers" penceresi çıkıyor ve tıklanacak öğeler DOM'da
   YOK — yani tıklamalar sessizce boşa gidiyor. Teşhis "reklam
   engelleyici" ya da "eklenti bozuk" sanılıp turlar harcandı.
   → İş yapmadan önce `document.visibilityState` oku; `hidden` ise
     ölçüm de tıklama da geçersizdir, founder'dan pencereyi öne
     almasını iste.
   → `mcp__computer-use__open_application` bunu ÇÖZMÜYOR: arka plan
     modunda uygulamayı öne getirmiyor, `visibilityState` `hidden`
     kalıyor. Ölçüldü.
   → Sekmenin seçili olması da yetmiyor; asıl koşul PENCERENİN önde
     olması. `tabs_context_mcp`'nin `selectedTabId`'si seçili sekmeyi
     söyler, pencerenin önde olduğunu söylemez.

6. **GİZLİ BELGEDE CSS ANİMASYONLARI `from` KARESİNDE DONAR
   (2026-09-18, ekip).** `visibilityState === 'hidden'`
   olan bir belgede `animation-fill-mode: both` ile giren öğeler
   `currentTime: 0`'da, yani `translate3d(26px,0,0)` / `translateY(12px)`
   başlangıç karesinde takılı kalıyor. Ölçüm buna bakıp "4px dikey
   taşma", "26px yatay taşma", "eleman yok" diye rapor ediyor —
   üçü de sahteydi. `getAnimations()[0].playState === 'running'` +
   `currentTime === 0` bu durumun imzasıdır.
   → Yerleşim ölçmeden önce belgeye `*{animation:none !important}`
     enjekte et; ölçüm ancak o zaman yerleşimi ölçer, giriş karesini
     değil.
   → Aynı sebeple ekran görüntüsünde "sahne bomboş" görünebilir;
     DOM'dan `opacity`/`getBoundingClientRect` oku, gözle karar verme.

7. **`naturalWidth` YOĞUNLUĞA BÖLÜNMÜŞ GELİR (2026-10-08, dermanatr).**
   `srcset` w-tanımlıysa ve `sizes` yoksa (=100vw), tarayıcı seçilen
   1200w dosyanın `naturalWidth`'ini 1200 değil **viewport genişliği**
   (390/412) olarak raporluyor. "Bulanık görsel, 390px yüklenmiş" diye
   sahte bulgu üretti. → Gerçek çözünürlük için `currentSrc`'yi oku ya
   da dosyayı indirip piksel say; `naturalWidth`'e tek başına güvenme.

## 8. Google Ads boş tablo = GİZLİ SEKME; "ad blocker" diyaloğu sebep DEĞİL (2026-09-19/20, eski reference_google_ads_reklam_engelleyici)
Google Ads arayüzünde tablo satırları hiç boyanmıyorsa — `ess-cell` sayısı 0,
`ess-table` 15px'e çökmüş, `ess-table-canvas` tamamen boş, ama sayfalama satırı
("1 - 22 / 22") DOĞRU rakamı veriyor — sebep neredeyse her zaman sekmenin
**gizli** olmasıdır:

```js
JSON.stringify({ vis: document.visibilityState, focus: document.hasFocus(),
  cells: document.querySelectorAll('ess-cell').length })
// {"vis":"hidden","focus":false,"cells":0}
```

Sanal (virtualized) tablo gizli sekmede sıfır satır çiziyor. Veri geliyor,
gövde çizilmiyor.

**İşe YARAMAYANLAR (hepsi denendi, 2026-09-20):**
- `visibilityState`/`hidden` özelliklerini `defineProperty` ile ezmek, ardından
  `visibilitychange`/`focus`/`resize`/`scroll` göndermek → `cells: 0` kaldı.
  Özellik yalanlansa da tarayıcı gizli sekmeyi BOYAMIYOR; sorun JS değil paint.
- `open_application` ile Chrome'u açmak → pencereyi öne ALMIYOR, `vis` hâlâ
  `hidden`. Ayrıca computer-use tarayıcıları `read` katmanında verir: tıklama
  ve yazma engelli, yani pencereyi ben öne alamam.

**Tek çözüm founder'da:** o sekmeyi taşıyan Chrome penceresi öne alınacak ve
sekme aktif olacak; okuma bitene kadar görünür kalacak.

## "Turn off ad blockers" diyaloğu SEBEP DEĞİL

Google Ads bu diyaloğu DOM'da her zaman taşıyor ve çoğu zaman görünmez
durumda. 2026-09-20'de onu sebep sanıp founder'a reklam engelleyiciyi
kapattırdım — **boşunaydı**, tablo yine boştu.

İki hata vardı:

1. **Etkin opacity okunmadı.** Diyaloğun kendi düğümü `opacity: 1` görünüyor
   ama KAPSAYICISI `opacity: 0`. Bir düğümün görünürlüğüne karar verirken ata
   zincirine bak; `getComputedStyle(node).opacity` tek başına yanıltır.
2. **İddia sınanmadan bildirildi.** Engelleyicinin gerçekten aktif olup
   olmadığını ölçen iki ucuz test var:

```js
// AĞ filtresi: yem scriptleri yükleniyor mu?
['https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js',
 'https://static.doubleclick.net/instream/ad_status.js'].forEach(u => {
  const s = document.createElement('script');
  s.src = u; s.onload = () => console.log('YUKLENDI', u);
  s.onerror = () => console.log('ENGELLENDI', u); document.head.appendChild(s);
});

// KOZMETİK filtre: yem sınıflı div gizleniyor mu?
const d = document.createElement('div');
d.className = 'adsbox'; d.style.cssText = 'position:absolute;left:-9999px;height:250px';
document.body.appendChild(d);
getComputedStyle(d).display === 'none' || d.offsetHeight === 0; // true = engelleyici var
```

İkisi de temiz çıktıysa engelleyici yok — başka yere bak.

**Ders:** bir belirtinin yanında duran suçlu görünümlü şeyi sebep ilan etme.
Önce o şeyin gerçekten aktif olduğunu ölç; sonra kaldırınca belirtinin
geçtiğini ölç. İkisi de yapılmadan founder'a iş yaptırmak, onun zamanını
benim tahminime harcamaktır.

## 9. Gerçek mobil viewport ölçümü (eski reference_gercek_mobil_viewport_olcumu)
`mcp__claude-in-chrome__resize_window` "başarılı" dönüp `innerWidth`'i
hiç değiştirmeyebiliyor (pencere maximize/sabit pane). `html { zoom }`
de media query'leri etkilemiyor. Yani mobil layout gözle "dar görünüyor"
diye doğrulanamaz.

**Çalışan yöntem:** iframe'in viewport'u kendi genişliğidir, media
query'ler ona göre çalışır. Üretimde `frame-ancestors 'none'` varsa
ona DOKUNMA; yerel sunucunun önüne scratchpad'de küçük bir Node vekil
koy (`content-security-policy` + `x-frame-options` başlıklarını düşür),
harness sayfası aynı origin'den `<iframe width="390">` versin.
Görsel büyütme için iframe'e `transform: scale(z)` uygula — mantıksal
genişlik 390 kalır.

**Eklenti port allowlist'i var:** yeni bir porta navigate reddedilebilir.
Daha önce kullanılan portu vekile ver, Next'i başka porta al.

**Ölçüm gözden iyi:** iframe içinde `scrollWidth > clientWidth` (yatay
taşma), `getBoundingClientRect().height < 44` (parmak hedefi),
`getComputedStyle().fontSize < 14` (okunabilirlik). Sabit alt öğelerin
çakışmasını, `bottom: var(--x)` kullanan geçici bir sonda div ekleyip
dikdörtgenlerini karşılaştırarak kanıtla.

## 10. Tarayıcı tuhaf davranıyorsa önce HANGİ MAKİNEDE olduğuna bak — Windows Chrome'u kullanma (founder 2026-09-20; CLAUDE.md §9'da kuralın kendisi var, eski feedback_windows_chrome_kullanma tanı notu)
**Founder talimatı (2026-09-20): "bundan sonra Windows'taki Chrome'da açma asla."**

Bu hesaba **iki Chrome eklentisi bağlı** ve varsayılan olarak seçilen YANLIŞ olanı:

```
list_connected_browsers →
  Browser 1  osPlatform: Windows  isLocal: false  inUse: TRUE   ← founder burada çalışıyor
  Browser 2  osPlatform: macOS    isLocal: true                 ← doğru olan
```

**Why:** Windows tarayıcısı founder'ın aktif kullandığı makine. Orada sekme açmak
onun ekranını ele geçiriyor ve işini bölüyor.

**How to apply:** Tarayıcı işine başlamadan ÖNCE `list_connected_browsers` çağır;
`osPlatform: "macOS"` / `isLocal: true` olanı `select_browser` ile seç. Seçim
oturum boyunca kalıyor. Birden fazla macOS tarayıcısı varsa founder'a sor.

## Bu, günlerce teşhis edemediğim bir arızanın da sebebiymiş

Aynı oturumda şunları yaşadım ve hepsini yanlış teşhis ettim:
- Sekme grubu çağrılar ARASINDA ölüyordu ("No tab group exists").
- Açtığım sekmeler kayboluyordu.
- `document.visibilityState` sürekli `hidden`, `hasFocus()` hep `false` —
  Google Ads'in sanal tablosu bu yüzden sıfır satır çiziyordu.

Sebep "arka plan penceresi" ya da "reklam engelleyici" değildi: **başka bir
bilgisayardaki tarayıcıyı sürüyordum** ve founder o sırada onu kullanıyordu.
Founder'a boş yere reklam engelleyicisini kapattırdım.

**Ders:** tarayıcı tuhaf davranıyorsa (sekme kayboluyor, sayfa hiç boyanmıyor,
odak hiç gelmiyor) önce HANGİ MAKİNEDE olduğunu sor. `isLocal: false` tek
başına yeterli uyarı; "yerel değil" demek "başkasının ekranı" demek olabilir.
