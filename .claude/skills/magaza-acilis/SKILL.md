---
name: magaza-acilis
description: Yeni mağaza açılışı, adım adım. Danışman bir ürün (link, fotoğraf ya da ad) getirip mağaza kurmak, markalaştırmak ya da ürünü satışa hazırlamak istediğinde ya da oturum ilk açıldığında kullan.
---

<!-- beyin-koku -->
> **Beyin kökü:** `${CLAUDE_PLUGIN_ROOT}`
> - Yukarıda gerçek bir klasör yolu yazıyorsa Captain eklenti olarak kuruludur: `bilgi/`, `zevk/`, `araclar/`, `politikalar/`, `.claude/skills/` ile başlayan her yolun önüne o yolu ekle ve komutta tırnak içine al (`python3 "<beyin kökü>/araclar/banner.py"`). Okuduğun dosyaların içindeki yollar için de aynısı geçerli.
> - Dolar işaretiyle başlayan değişken adı yazıyorsa Captain klasör olarak kuruludur: yollar beyin klasörüne göredir, olduğu gibi kullan.
> - `musteri/` ve `oneri/` her zaman kullanıcının çalışma klasöründedir; beyin köküne yazma.
> - Windows'ta `python3` yoksa `python` kullan.
> - Eklenti kurulumunda önce `captain` becerisini oku (oturumda bir kez): değişmez kurallar oradadır.
<!-- /beyin-koku -->

# Yeni mağaza açılışı

Hedef: danışmanın ürünü için pazara uygun, dönüşüme göre kurulmuş, görselleri ve reklam videoları hazır bir Shopify mağazası. Danışman yalnız link verir ve seçim yapar; gerisini sen yürütürsün. Her adımın sonunda ilerlemeyi yaz ("2/9 bitti") ve `musteri/<marka>/DURUM.md`'ye tek satır ekle; oturum kopsa da kalınan yer belli olsun.

## İlk mesaj
Kurulumu (`kurulum` skill'i) arka planda başlat ve bunu tek kısa cümleyle söyle ("Eksik programları arka planda kuruyorum"); mesajı kurulumla doldurma. Danışmandan yalnız üç şey gerekir: adı, hangi ülkede satacağı, ürünün linki ya da 1-2 fotoğrafı. Yazdığını bir daha sorma, eksik olanı tek cümlede iste. Linki Chrome araçlarıyla aç; Chrome bağlı değilse danışmana "Claude'u `claude --chrome` ile açıp yeniden dene ya da ürünün 1-2 fotoğrafını ekle" de. Fotoğraf geldiyse linki bekleme, marka adlarına geç. Yalnız fotoğraf geldiyse ve ürünün ne olduğundan emin değilsen 5 adı öner, aynı mesajda "Ürün … mi?" diye doğrulat. Kime satacağını, fiyatı, marka fikrini, telefonunu ilk mesajda isteme; kime satılacağını sen bulursun.

## Konuşma sırası (danışman yalnız bunları söyler)
1. "Merhaba, adım …, Türkiye'de bu ürünü satacağım" + link/fotoğraf → sen 5 marka adı önerirsin.
2. "Şu adı seçiyorum" → sen araştırır, maliyet ve fiyat önerisiyle dönersin.
3. "Maliyet doğru, şu fiyata satalım" → sen Shopify bağlantısını istersin.
4. Bağlantıyı onaylar → fotoğraf, tema, sayfalar, kargo sende. Danışman yayına alır.
Danışman bunların birkaçını tek mesajda verdiyse o soruları atla, sıradakinden yürü.

## Maliyet ve fiyat (3. adım)
- Maliyeti linkten oku: danışmanın seçeneği + kargo, danışmanın para birimi. Okuyamıyorsan uydurma: "Ürün sana kaça geliyor?" diye sor.
- Önerdiğin fiyat her zaman maliyet × 2,5'tir; ilk bunu söyle ve hesabı göster. Danışman sormadan bunu bil.
- Rakip fiyatı ikinci cümlede bilgi olarak ver; kendi başına daha düşük fiyat önerme. 2,5 kat rakiplerin belirgin üstündeyse bunu söyle ve farkı neyin taşıyacağını yaz (kutu içeriği, set, sunum). Kararı danışman verir.
- Tek mesaj, tek soru: "Maliyeti 1.000 TL görünüyor. 2,5 katı 2.500 TL. Benzerleri 2.200-2.900 TL. Maliyet doğru mu, 2.500 TL ile gidelim mi?" (rakamlar örnektir, kendi bulduğunu yaz)

## Shopify bağlantısı (4. adım)
- Neden: ürünü, sayfaları ve temayı danışman yerine sen koyacaksın.
- Önce danışmana aynen söyle: "Shopify panelini bağlayacağım. Açılan sayfada kendi mağazanı seçip onayla. Her mağaza için ayrı bağlantı yapılır."
- `claude mcp add --transport http shopify-<marka> https://setup.shopify.com/mcp` komutunu SEN çalıştır. `claude mcp login` Claude'un içinden çalışmaz (etkileşimli terminal ister), deneme.
- Sonra danışmana tek mesajda şu adımları ver: Claude'u kapat, `claude --continue` ile aç (tek komut kurulu değilse sonuna `--chrome` ekle) · `/mcp` yaz · `shopify-<marka>` satırını seç, Authenticate'e bas · açılan sayfada mağazanı seçip onayla (sayfa yaklaşık 5 dakikada kapanır) · dön, "devam" yaz.
- "connected" yazısı giriş yapıldığını göstermez; `Auth` satırına bak ya da mağaza adını oku. Okuyamıyorsan giriş tamamlanmamıştır.
- Her mağaza için ayrı bağlantı kurulur. Bir bağlantıyı başka mağazaya çevirme; ikinci mağazada yeni ad ver.
- Bağlanınca mağaza adını ve adresini oku, "Bu mağaza mı?" diye sor. Yanıt gelmeden yazma.
- Bağlantı kurulamazsa Shopify CLI (`shopify store auth`), o da olmazsa Chrome.

| # | Adım | Çıktı | Durma ölçütü |
|---|---|---|---|
| 1 | Link / fotoğraf | `musteri/<gecici-ad>/girdi/` (link, ürün sayfası fotoğrafları) | 1 link ya da 1 fotoğraf geldi. |
| 2 | Ürüne kısa bakış + marka adı | linkten ürünü tanı; `marka-adi` skill'i: 5 ad, .com'u boş | Danışmana 5 adı gösterip "Hangisi olsun?" diye sor; seçmeden 3'e geçme. |
| 3 | Araştırma + maliyet ve fiyat | `urun-arastirma` skill'i → `arastirma.md`: ne işe yarar, kim alır, neden alır, rakip fiyatlar, en çok izlenen 5 video, alıcının 3 şüphesi | Ürünü 3 cümleyle anlatabiliyorsun; ana sözü hesapla sınandı, eksik rakam varsa tedarikçi mesajı danışmanda; maliyet ve fiyat danışmanca onaylandı. |
| 4 | Yön + plan + Shopify bağlantısı | önce `yon.md` (`zevk/YON.md` 1-5), sonra `plan.md`: web sitesi planı (sayfalar, ana mesaj), 5 galeri + 3 ürün sayfası karesi planı (her kare tek satır), reklam planı (3 video konusu: açılış karesi + ilk söz + dönüş); `shopify-<marka>` bağlantısı | Danışmana 5 satırlık özet gitti; doğru mağaza doğrulandı. Pazar hâlâ belli değilse tek soru: "TR mi, ABD mi?" |
| 5 | Ürün fotoğrafları + logo (alt ajan) | `urun-gorselleri` skill'i | `on-test/foto.py` üretimden önce ve `--bitti` ile çıkış 0; 5 galeri + 3 sayfa karesi + 4 banner + logo + favicon hazır. Bu sırada danışmandan iletişim iste: ad soyad, telefon, e-posta, açık adres (il + ilçe). |
| 6 | Web sitesi | önce `on-test/tasarim.py` planı geçer, sonra `magaza-metni` (metin-taslak.md) ve `tema-kurulum` skill'i (yayınlanmamış kopya) | Danışmana tema önizleme adresi gitti (artifact değil: özel açılır, başkası göremez); mobil + masaüstü ekran görüntüsü kontrol edildi, kırık bağlantı yok. |
| 6b | Kargo | `bilgi/30-web/shopify-kargo-pazarlar.md`: Pazarlar üzerinden, ücretsiz ya da danışmanın söylediği ücret | Pazardan yeniden okunan fiyat danışmanın dediğiyle aynı. Eski kargo profilini okuyup "tamam" deme. |
| 7 | AI reklam videoları | `reklam-videosu` skill'i (8 kapı); 4'teki reklam planı; `zevk/video/KURAL.md` bağlayıcı. Önce 3 konunun metnini (açılış karesi, sözler, dönüş, kapanış) ve 1 tipografi örneğini danışmana onaylat, sonra üret. | 3 video, her biri farklı konu/kişi/mekân; karakter konuşuyor; Gemini kontrolü eklendi. |
| 8 | Son kontrol | bütün metinler (ürün açıklaması, sorular, politikalar dahil) baştan okunup yon.md ile karşılaştırıldı: yön değiştiyse eski alıcıya yazılmış cümle kalmadı; mobil + masaüstü, sepete ekleme, ödeme sayfası açılıyor + magaza-denetim.py çıkış 0 + `on-test/tasarim.py --bitti` çıkış 0 | Danışman "Yayınla"ya kendisi basar. Danışmana `bilgi/30-web/danisman-kontrol-listesi.md`'yi ver. |
| 9 | Yayın sonrası | canlı adres (`--tema` ve şifre olmadan) `magaza-denetim.py` ile yeniden ölçüldü | Mağaza şifresi kalktı, ürün Etkin ve Online Mağaza'da (değilse sormadan sen yap), ürün sayfası → sepet → ödeme sayfası açılıyor; ödeme sayfasında "This store can't accept payments" gibi bir uyarı yok ve kargo seçeneğinin adı ile ücreti ürün sayfasındaki teslim süresiyle aynı. Bunlar olmadan "mağaza açık" deme: tema yayında, ürün taslakta kalırsa vitrin güzel görünür ama kimse alamaz. |

Sıra kuralları:
- Tek seferde tek soru. Sorular yalnız 2 (marka seçimi), 3 (maliyet ve fiyat), 4 (bağlantı onayı; pazar gerekirse), 5 (iletişim) ve 7 (video metni onayı) adımlarında.
- Ödeme: TR'de PayTR, kapıda ödeme kapalı varsay; danışman başka derse değiştir.
- 4'te mağaza bağlanır bağlanmaz 5'i alt ajana ver ve 6'ya başla; ikisi paralel yürür. 7, fotoğraflar bitince başlar.
- 5'teki iletişim bilgisi yalnız temanın iletişim alanına ve politika şablonlarındaki iletişim yer tutucularına yazılır.

Politikalar: `politikalar/<pazar>/README.md` adımlarını izle; iade, kargo ve kullanım şartları boş kalmaz. İade kargosunu kimin ödediği 5. adımdaki iletişim sorusuyla birlikte sorulur.
