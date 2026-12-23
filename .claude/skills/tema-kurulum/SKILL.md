---
name: tema-kurulum
description: Master Tema'yı danışmanın Shopify mağazasına yayınlanmamış kopya olarak kurar, nişin preset'ini seçer, pazara göre (TR / Global) ve ödeme logolarına göre ayarlar, ürün sayfasını CRO'ya göre doldurur, iletişim bilgisini ve politika şablonlarını yerleştirir. Tema, mağaza kurulumu, ürün sayfası, site tasarımı istendiğinde ya da mağaza açılışının 7. adımında kullan.
---

<!-- beyin-koku -->
> **Beyin kökü:** `${CLAUDE_PLUGIN_ROOT}`
> - Yukarıda gerçek bir klasör yolu yazıyorsa Captain eklenti olarak kuruludur: `bilgi/`, `zevk/`, `araclar/`, `politikalar/`, `.claude/skills/` ile başlayan her yolun önüne o yolu ekle ve komutta tırnak içine al (`python3 "<beyin kökü>/araclar/banner.py"`). Okuduğun dosyaların içindeki yollar için de aynısı geçerli.
> - Dolar işaretiyle başlayan değişken adı yazıyorsa Captain klasör olarak kuruludur: yollar beyin klasörüne göredir, olduğu gibi kullan.
> - `musteri/` ve `oneri/` her zaman kullanıcının çalışma klasöründedir; beyin köküne yazma.
> - Windows'ta `python3` yoksa `python` kullan.
> - Eklenti kurulumunda önce `captain` becerisini oku (oturumda bir kez): değişmez kurallar oradadır.
<!-- /beyin-koku -->

# Tema kurulumu

Hedef: ziyaretçiyi alıcıya çeviren ürün sayfası. Tasarım yönü `zevk/site/KURAL.md` ve `bilgi/30-web/` altındadır; en son reddedilen mağaza: `bilgi/30-web/magaza-hatalari-doodvia-2026-12-22.md` (başlamadan oku). Sayfayı doldururken `bilgi/30-web/magaza-ikna-kurallari.md` uygulanır.

1. Mağaza: önce hangi mağazaya bağlı olduğunu doğrula (mağaza adı + adresini danışmana göster, "bu mu?" de). Yanlış mağazaya asla yazma.
2. Tema dosyası: danışmanın çalışma klasöründe `master-tema` klasörü ya da `master-tema*.zip` (bu klasörün bir üstünde, `~/magazam` ve İndirilenler'de ara; zip ise aç). Bulamazsan danışmana "Eğitim panelinde Kaynaklar'dan tema dosyasını indir" de. Master Tema'yı YAYINLANMAMIŞ tema olarak yükle (Shopify MCP; olmazsa Chrome ile Online Mağaza > Temalar > Tema ekle). Canlı temaya dokunma.
3. Niş preset'i (Shopify'da "tema stili"): tema düzenleyicide Tema ayarları içindeki tema stili seçicisinden nişe uyanı seç; orada yoksa Temalar sayfasında kopyanın ⋯ menüsüne bak. MCP ile kuruyorsan `settings_data.json` içinde `current` değerini preset adı yap. Niş, görsellerle aynıdır (`musteri/<marka>/DURUM.md`).
   | Niş | Preset |
   |---|---|
   | mutfak | `Nis Mutfak` |
   | pet | `Nis Pet` |
   | guzellik | `Nis Guzellik` |
   | spor | `Nis Spor` |
   | bebek | `Nis Bebek` |
   | arac | `Nis Arac` |
   | gadget | preset yok: `Yon 4 Premium Minimal` seç, renkleri `zevk/urun-foto/KURAL.md` gadget satırına çek |
   Listede aradığın ad yoksa (eski tema sürümü) "Bu preset temada yok, doğrulayamadım" yaz, `Default` ile devam et, nişin renk ve fontlarını `zevk/banner/KURAL.md` tablosundan elle gir. Logo rengi preset'le çakışıyorsa yalnız vurgu rengini logoya çek.
3b. Mağaza dili: `shopLocales` ile birincil dili oku. TR satışında birincil dil Türkçe değilse düğme ve alt bilgi İngilizce kalır ("Add to cart"). API birincil dili değiştirmez: Chrome ile Ayarlar > Diller'i aç, Türkçe'yi ekle ve varsayılan yap; sonra sayfada "Sepete ekle" yazdığını gör.
4. Pazar modu (Tema ayarları > Master Tema > Pazar modu): TR → `Türkiye` (TL, Türkçe metin, taksit satırı); ABD/AB → `Global (AB + ABD)` (USD/EUR, İngilizce, ücretsiz kargo eşiği).
5. Ödeme logoları (aynı grupta "Ödeme altyapısı (logo)"). Altyapı bağlanana kadar logo ve taksit yazısı taslakta kalabilir, yayından önce bağlı olduğu doğrulanır:
   - TR varsayılan `PayTR`. Danışman iyzico kullanıyorsa `iyzico`. Hangisi olduğunu bilmiyorsan PayTR bırak ve DURUM.md'ye "ödeme altyapısı soruldu" yaz; mağazanın Ayarlar > Ödemeler sayfasında hangisi kuruluysa o seçilir.
   - Yurt dışı: `Shopify ödeme yöntemleri` (Shopify'da açık olan kart/cüzdan ikonları basılır).
   - "Taksit yazısı" TR'de `12 taksit`; altyapıda taksit kapalıysa boşalt.
6. Kapıda ödeme: varsayılan KAPALI ("Kapıda ödeme notunu göster" işaretsiz). Yalnız danışman kapıda ödeme yöntemini Shopify'da açtığını söylerse işaretle; o zaman ücret ve not alanlarını doldur, "Kapıda ödeme ile al" düğmesi ve güven satırındaki kapıda ödeme ifadesi açılır. Kapalıyken sayfada kapıda ödeme sözü geçmez.
7. Ürün sayfası: bölüm sırası ve satın alma kutusu `zevk/site/KURAL.md`'deki gibidir; nişin imza bölümünü aç (mutfak tezgâh hotspot, pet ırk → beden, guzellik gün gün önce/sonra, spor kas haritası, bebek yaş çizelgesi, arac "Aracım uyumlu mu?", gadget patlatılmış görünüm). Görseller: `musteri/<marka>/gorsel/` (foto-1 galeri başı). Beş fotoğrafın beşi de ürün galerisine girer; kullanım kareleri ve en az 2 banner ana sayfada ayrı bölümlerde görünür. Üretilip kullanılmayan görsel kalırsa nedenini yaz. Banner başlıkları ve renkler DURUM.md'den. Yer tutuculara yazılacak tüm metni önce `magaza-metni` skill'iyle yaz; şablondaki kısa yer tutucu kısa metin demek değildir.
8. Font kontrolü: başlıkta "Işık Ğ ş İ" yazan bir metni önizlemede aç; Türkçe harf bozuksa "font Türkçe harfte bozuk" yaz ve gövde fontunu başlıkta da kullan.
9. İletişim bilgisi: yalnız temanın iletişim alanına ve `politikalar/<pazar>/` şablonlarının yer tutucularına.
10. Menü ve fiyat (kendin yap, danışmana bırakma): Gezinme'de ana menü = Ürün adı · Nasıl kullanılır · Sıkça sorulanlar · Sipariş takibi · İletişim; footer = Yardım + Kurumsal iki ayrı menü ("Katalog", "Ana sayfa", "Arama" yok). Para birimi biçimi `{{amount_no_decimals_with_comma_separator}} TL`. Ayrıntı ve nedenleri: `bilgi/30-web/magaza-hatalari-nefuly-2026-12-20.md`.
Mağaza şifreli ise (Online Mağaza > Tercihler > Şifre koruması): bu, hesap şifresi değil vitrin şifresidir. Danışmana bir kez "Online Mağaza > Tercihler'deki vitrin şifresini buraya yapıştır" de, `magaza-denetim.py --sifre` ile kullan; Chrome'a kendisinin girmesini bekleyip döngüye girme.
11. Sayfa iskeleti: temanın hazır bölüm sırasını bırakma. `bilgi/30-web/magaza-hatalari-doodvia-2026-12-22.md` sonundaki tablodan ürüne uyanı seç, bölümleri ona göre sırala, kullanılmayanı sil. Ana sayfa ile ürün sayfasında aynı bölüm olmaz. Mağaza adını marka yap (Ayarlar > Genel). Ana sayfa yalnız başlık ve düğmeyle bırakılmaz: ürün fotoğrafı, ne işe yaradığı, nasıl kullanıldığı, sorular ve kargo/iade bilgisi olur.
12. Kontrol: Taslak temayı ölç: `python3 araclar/magaza-denetim.py <adres> --sifre <vitrin şifresi> --tema <taslak tema no>` (`--tema` verilmezse yayındaki temayı ölçer, sonucu taslak için geçersizdir). Taslak ürün vitrinde açılmaz; mağaza hâlâ şifreliyse danışmana sorup ürünü Aktif yap. "DENETLENEMEDİ" geçti demek değildir: nedeni yaz, tema düzenleyicide (`admin.shopify.com/store/<mağaza>/themes/<no>/editor?previewPath=/products/<ürün>`) telefon ve masaüstü görünümüyle elle bak. Taslak ürünün "Önizle" düğmesi yayındaki temayı açar, danışmana düzenleyici adresini ver. Denetim çalışınca: çıkış kodu 0 olmadan danışmana önizleme verme. KALDI satırını "önemsiz" diye geçme: düzelt; ölçüm yanlışsa `oneri/`ye yaz ve danışmana söyle. Sonra siteyi kurmamış ayrı bir alt ajana yalnız ekran görüntülerini ver: "Bu markayı tanımıyorsun, almaktan seni ne vazgeçirir?" En ağır 5 maddeyi düzeltmeden bitti deme. Sonra mobil (390px) ve masaüstü (1440px) ekran görüntüsü al; ödeme logoları doğru altyapıyı gösteriyor, kapıda ödeme ayara uygun; `bilgi/30-web/magaza-hatalari-nefuly-2026-12-20.md` sonundaki 6 maddelik kontrol geçti (menü, tek fiyat biçimi, ilk ekranda fotoğraf + kesik çizgi/taşma yok, galeri panosu). Danışmana önizleme adresini ver. Yayına alma danışmanın kararıdır.

## Ölçülmüş tuzaklar (2026-12-15, Tavo testi)
- Yükleme yolu: Shopify CLI `shopify theme push --unpublished --theme "<ad>" --path theme --store <mağaza>.myshopify.com`. İlk seferde danışman tarayıcıda girişi onaylar; CLI hatalı dosyayı adıyla söyler. Zip yüklemesi yalnız "Liquid can't be parsed" der, dosya adı vermez; `theme check` bu hataları YAKALAMAZ.
- Shopify'ın reddettikleri: aynı dosyada iki kez `content_for 'blocks'`; range ayarında 101'den fazla adım; şablondaki değerin adıma uymaması (ör. adım 5 iken 33); preset değerinin şema sınırını aşması (köşe yarıçapı > 16). Push "successfully" demeden kurulum bitmiş sayılmaz.
- Görünüm: `current` siyah-beyaz Horizon varsayılanıysa önizleme "bizim tema"ya benzemez; nişin preset'ini `current`a uygula.
- İçerik: şablonlardaki `[...]` yer tutucuları ürünün gerçek metniyle doldur (sıralı değiştirme), ürün kartına ürün handle'ını, `mt-image` bloklarına `shopify://shop_images/<dosya>` yaz. Yer tutucu kalan sayfa danışmana gösterilmez.
- Görseli admin'e yükleme: dosya seçici Chrome aracıyla tutmazsa görseli temanın `assets/` klasörüne push et, `https://<mağaza>.myshopify.com/cdn/shop/t/<n>/assets/<dosya>` adresini ürün medyasında "URL'den ekle" ile çek.
- Para birimi mağaza ayarıdır (TRY/USD); danışmana söyle, kendin değiştirme.
- Ürün sayfasında fiyatın altındaki çerçeveli `step_box` grubu, paket (mt-bundles) ve hediye (mt-gift-unlock) ayarlanmamışsa boş kutu olarak görünür. Paket/hediye yoksa bloğu `product.json`'dan hem `block_order`'dan hem `blocks`'tan sil (yalnız sıradan silmek push hatası verir).

## Şablon gibi görünsün diye (2026-12-15, Tavo karşılaştırması)
- Paket seçici ancak üründe "Paket" seçeneği varsa çıkar: admin'de ürüne seçenek ekle (1 Mat / 2 Mat / 3 Mat + Spatula gibi), her varyantın fiyatını ve stoğunu gir. Seçenek yoksa paket kutusu boş kalır.
- Üstü çizili fiyat ürünün "Karşılaştırma fiyatı"ndan gelir; ürüne mutlaka yaz.
- Logo: logoyu temanın `assets/` klasörüne push et, ürün medyasında "URL'den ekle" ile Files'a al (ürüne eklemeden İptal), sonra `settings_data.json` → `current.logo = shopify://shop_images/<dosya>`. Başlıkta mağaza adı yazıyorsa logo eksik demektir.
- Karşılaştırma tablosundaki marka adı varsayılan olarak mağaza adıdır: `mt-compare` bölümünde `brand_name`'i marka yap.
- "Bunlar da ilginizi çekebilir" mağazadaki başka ürünleri gösterir; tek ürünlü mağazada `product-recommendations` bölümünü kapat.
- Menü ve footer'ı 10. adımdaki gibi kendin kur; varsayılan Home/Catalog/Contact menüsü bırakılmaz.
- Bitirmeden önce önizlemeyi `prototip` şablonuyla yan yana kaydırarak karşılaştır: başlık/logo, fiyat + indirim, paket, sepet, teslimat, güven kartı, galeri küçük resimleri, alt bölümler.
