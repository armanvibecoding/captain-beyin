# Beyinle kurulan ikinci reddedilen mağaza (Doodvia, 3D kalem, İngiltere, 2026-12-22)

Kurucu: "Her şeyinde bin tane hata var, logosu dahil. Neden hep aynı template? Yazılar ikna edici, güven verici mi?"
Ölçüm: 390 ve 1440 px görüntü + `magaza-denetim.py` (13 kontrolün 7'si kaldı).

## Neden oldu
1. Kuralların bir kısmı Nefuly'den beri yazılıydı (tek sütunlu karşılaştırma, kayan şerit, tekrar eden fotoğraf, arama ikonu) ama denetim betiği bakmıyordu, atlandı. Artık betik bakıyor.
2. Betik açıklama uzunluğunu yanlış ölçüyordu (124 kelimeye 11 dedi); haksız "KALDI" veren kapı ciddiye alınmaz. Düzeltildi.
3. Shopify betiği "429" ile geri çeviriyordu, denetim hiç bitmeyebiliyordu. Artık bu durumda sayfayı Chrome ile okur.
4. Ana sayfa ve ürün sayfası temanın hazır bölüm sırasıyla bırakıldı; preset yalnız renk ve font değiştirir, sayfa hep aynı görünür.

## Hata → kural
| Hata | Kural |
|---|---|
| Sekmede ve altta "My Store 2" | Mağaza adı kurulumun ilk işinde marka adı yapılır. |
| Logo JPEG, beyaz kutu içinde, 87 px, okunmuyor | Logo saydam PNG ya da SVG, telefonda en az 110 px geniş. Zeminin üstünde ekran görüntüsüyle bakılır. |
| Üç ayrı düğme rengi: ürün sayfasında lacivert + sarı yazı, ana sayfada siyah; mavi zeminde kahverengi tik | Tek ana renk, tek düğme rengi, tek yazı rengi. Preset'ten kalan renk bırakılmaz; tik ve ikonlar da aynı palette. |
| Karşılaştırmada yalnız Doodvia sütunu | İki sütun: biz ve sıradan seçenek. Dolduracak gerçek fark yoksa bölüm silinir. |
| "Kutuda ne var" başlığının altında karşılaştırma tablosu | Başlık bölümün içeriğini söyler. Kutu içeriği gerçek kutu fotoğrafı + adetle listelenir. |
| Aynı fotoğraf hem galeride hem adımlarda; "Load" adımında filament takma değil beyaz zeminli ürün | Her adımın fotoğrafı o adımı gösterir ve sayfada bir kez geçer. |
| Ara banner'da fotoğrafın kenarı kesik, yanına boş masa yapıştırılmış | Banner tek parça üretilir; dikiş görünen görsel atılır. |
| "Screens off" yanında su damlası ikonu | İkon anlatılanla ilgili olur, yoksa ikon konmaz. |
| Ana sayfa ve ürün sayfasında aynı bölümler birebir | Ana sayfa merak ettirir, ürün sayfası karar verdirir. Aynı bölüm iki sayfada tekrar etmez. |
| İngiltere mağazasının iletişim sayfasında "Künye", "Gönder" | Mağaza tek dildedir; iletişim formu ve varsayılan `/pages/contact` dahil. |
| Yazı ürünü sayıyor, ebeveynin sorusu cevapsız: kaç yaş için, uç ne kadar ısınır, filament biter mi, yenisi nereden | Alıcının ilk 5 sorusu yazılır, cevabı ilk iki ekranda verilir. Bilinmeyen cevap tedarikçiye sorulur, uydurulmaz. |
| "Our promise: simple, honest" gibi her markaya uyan cümle | Marka adını değiştirince bozulmayan cümle silinir. |
| "Vergi çıkabilir" ile "ödemede gösterilir" yan yana | Vergi, kargo ve iade yolu ödeme ekranında denenir, yalnız doğrulanan yazılır. |

## Sayfa iskeleti: ürüne göre seç, her mağazada aynısını kullanma
(Hipotez: henüz satışla ölçülmedi. Seçimi ve nedenini `musteri/<marka>/DURUM.md`'ye yaz.)
| Alıcı neye ikna olur? | Ürün sayfası sırası (satın alma kutusundan sonra) |
|---|---|
| Sonucu görünce (hobi, oyuncak, mutfak aleti) | yapılanlar galerisi/video → 3 adım → kutuda ne var → alıcının soruları |
| Derdini tanıyınca (ağrı, temizlik, bebek) | sorun anı → nasıl çözüyor → karşılaştırma → sorular |
| Teknik uyumla (araç, elektronik) | uyum kontrolü → ölçü/özellik → kurulum → karşılaştırma → sorular |
| Birine verecekse (hediye) | açılış anı → kime uygun → kutu → teslim tarihi → sorular |
Ana sayfa bunun kısaltması değildir: tek büyük görsel, tek söz, en güçlü kanıt, ürüne geçiş.
