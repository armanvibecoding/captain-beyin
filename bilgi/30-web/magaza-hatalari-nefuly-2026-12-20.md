# Beyinle kurulan mağazada kurucunun reddettikleri (Nefuly, 2026-12-20)

Kurucu: "Alt menü ve normal menüde sorun var, anasayfa ve ürün sayfası kötü, fotoğraflar kötü."
Ölçüm: telefon (390 px) ve masaüstü (1440 px) ekran görüntüleri ile header/footer link listesi.

## Bulunan hatalar → bundan sonra kural

| Hata | Kural |
|---|---|
| Üst menü Shopify'ın varsayılanı: Ana sayfa · Katalog · İletişim. Tek ürünlü mağazada "Katalog" boş bir liste gibi duruyor, ürünün kendisine giden link yok. | Gezinme menüsünü kendin kur (Shopify Admin > Online Mağaza > Gezinme, ya da GraphQL `menuUpdate`). Ana menü: **Ürün adı** (ürün sayfasına) · **Nasıl kullanılır** · **Sıkça sorulanlar** · **Sipariş takibi** · **İletişim**. "Katalog" ve "Ana sayfa" tek ürünlü mağazada kullanılmaz. |
| Alt menü (footer) üst menünün kopyası + "Arama"; yasal linkler aynı listede karışık. "Çerez Tercihleri" gizlilik politikasına gidiyor. | Footer iki ayrı menü: **Yardım** (Sipariş takibi, Kargo ve teslimat, İade ve cayma, İletişim) ve **Kurumsal** (Mesafeli satış, Ön bilgilendirme, Gizlilik/KVKK). Aynı adrese giden iki ayrı ad olmaz. Arama tek ürünlü mağazada yok. |
| Fiyat iki ayrı biçimde: düğmede "1.449 TL", kart ve ürün sayfasında "1,449.00TL" (ABD biçimi, boşluksuz). | Ayarlar > Mağaza ayrıntıları > Para birimi biçimi: `{{amount_no_decimals_with_comma_separator}} TL` (çıktı: 1.449 TL). Kurulumun sonunda sayfadaki tüm fiyatları tek biçimde gör. |
| Anasayfa hero'su: başlık, 2 fayda, düğme ve kargo satırı fotoğraftan önce sıkışmış. Fotoğraf ikinci ekranda kalıyor. | Mobilde ilk ekran: **fotoğraf/video önce**, üstünde ya da hemen altında tek başlık + tek düğme. Fayda maddeleri ilk ekrana sığdırılmaz. |
| Güven ızgarası 3 öğe 2 sütunda: üçüncü kutu tek başına alt satıra düşüyor. | Mobilde güven öğeleri 2'li ya da 4'lü olur. 3 öğe varsa yatay tek satır (ikon + iki kelime) kullan. |
| Kesik çizgili (dashed) çerçeveler: paket kartı, "Nasıl kullanılır" kartları, kargo kutusu. Ucuz şablon görüntüsü. | Kesik çizgili çerçeve kullanılmaz. Kart ayrımı boşluk, ince düz çizgi ya da hafif zemin rengiyle yapılır. |
| Ürün kartında açıklama kesik ve boşluksuz ("aç.3 kademe"). | Ürün kartına açıklama yazma ya da tek, kısa satır yaz. Kesilen metin gösterilmez. |
| "Neden biz?" tablosunda rakip sütunu yok, yalnız Nefuly sütunu var ve sağa taşıyor. | Karşılaştırma tablosu iki sütunlu olur: **Biz** ve **Sıradan/elle pompalı**. Her satırda ikisi de doldurulur. Mobilde 390 px'te taşmaz. |
| Ürün sayfası: SSS hem açıklamanın içinde hem akordiyonda. Açıklama varsayılan açık ve çok uzun. | SSS tek yerde, sayfa altındaki SSS bölümünde. Açıklama akordiyonu kapalı başlar; satın alma kutusundan sonra en fazla 3 akordiyon. |
| Galeri ilk görsel beyaz zeminli düz ürün fotoğrafı, küçük ve boş. Yaşam fotoğrafları AI plastikliğinde, kare dışı oranlar. | Galeri 1. kare: ürün **kullanılırken** ya da sonucu gösteren gerçekçi kare (`zevk/urun-foto/KURAL.md`). Beyaz zeminli kare 2. ya da 3. sırada. 5 kare aynı mekân/ışık. Fotoğrafı yayımlamadan önce 5'ini yan yana pano yapıp bak: el/parmak, yazı, ekran simgesi bozuk olan kare atılır ve yeniden üretilir. |

## Yazılar (kurucu: "aşırı basit, çok kısa, empati yok")
Nefuly metinleri kısa slogan ve özellik listesiydi ("Tek elle, birkaç saniyede", "3 kademe emiş"). Alıcı kendini görmedi.
Kural: her bölüm metni önce alıcının yaşadığı anı anlatır, sonra ürünün onu nasıl çözdüğünü, en son özelliği.
- Hero: tek başlık + 1-2 cümlelik alt metin, alıcının gerçek anı ("Gece 3'te bebeğin burnu tıkalı, uyuyamıyor, sen de uyuyamıyorsun.").
- Her fayda: başlık (sonuç) + 2-3 cümle (o anın hissi → ürünün yaptığı → neden önemli). Tek kelimelik ya da 3-4 kelimelik madde yetmez.
- Ürün açıklaması: 3 paragraf (sorun anı · çözüm · kullanım/güven) + madde listesi. Toplam 120-200 kelime.
- "Neden biz": alıcının eski yöntemle yaşadığı zahmet + bizimle farkı, satır başına bir cümle.
- SSS: alıcının gerçek kaygısı (bebeğe zarar verir mi, ses yapar mı, temizliği zor mu) sıcak ve net cevapla.
- Dil: "sen" diye, sakin, anlayışlı; abartı ve ünlem yok. Yazdıktan sonra kendine sor: alıcı "bu benim" der mi?

## Kurulum bitmeden zorunlu kontrol (tema-kurulum 10. adımına eklendi)
1. Header ve footer linklerini listele: hiçbiri "Katalog"/"Ana sayfa"/"Arama" değil, aynı adrese giden iki ad yok.
2. Sayfadaki her fiyat aynı biçimde (1.449 TL).
3. 390 px ekran görüntüsünde: ilk ekranda fotoğraf görünüyor, taşan öğe yok, kesik çizgili çerçeve yok, yalnız kalan ızgara öğesi yok.
4. Galeri panosu bakıldı, bozuk kare yok.
5. Metinler yukarıdaki 'Yazılar' kuralına uyuyor: her fayda 2-3 cümle, açıklama 120-200 kelime, empatiyle açılıyor.
6. Tam sayfa kaydırma görüntüsü (390 px, her ekran) bakıldı: boş blok, arka plansız sticky, tekrar eden fotoğraf, taşan kayan şerit yok; fiyatın yanında kazanç, pakette tasarruf, teslim tarihi var.

## 2. tur (danışman düzeltti → kurucu: "kötü değil ama iyi de değil")
Düzelenler: ilk ekranda fotoğraf, empatili hero ve fayda metinleri, tek fiyat biçimi, 4'lü güven ızgarası, kapalı açıklama akordiyonu, "Diğerleri" sütunlu karşılaştırma.

| Kalan hata | Kural |
|---|---|
| Ürün sayfasında ~400 px boş gri blok (görseli seçilmemiş görsel bölümü). | Görseli boş kalan bölüm silinir ya da gizlenir. |
| Yapışkan "Sepete ekle" çubuğu arka plansız, alttaki metinle üst üste biniyor. | Yapışkan çubuğun düz arka planı ve üst gölgesi olur; kaydırarak test edilir. |
| Kayan duyuru şeridinde duraklat düğmesi yazının üstüne biniyor, yazı kesik. | Tek mesaj varsa kayan şerit yerine sabit tek satır. |
| "Nasıl kullanılır" 3 dev kart; hero fotoğrafı 2. adımda tekrar ediyor. | Aynı fotoğraf sayfada iki kez kullanılmaz; adımlar mobilde küçük görsel + metin satırı ya da yatay kaydırma. |
| Karşılaştırmada vurgulu sütun tablonun altına taşıyor, rakip etiketi tablonun dışında asılı. | Rakip sütun başlığı tablonun içinde; vurgulu sütun tablo yüksekliğini aşmaz. |
| Üstü çizili fiyat/kazanç yok, 2'li sette tasarruf yazmıyor. | Ürüne karşılaştırma fiyatı yazılır ("₺X kazancın var"); pakette tasarruf rozeti olur. |
| Teslim tarihi yok; tek ürünlü mağazada arama ve hesap ikonları duruyor. | Satın alma kutusunda teslim tarihi bloğu açılır; header'da yalnız menü, logo, sepet. |
