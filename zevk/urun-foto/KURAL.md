# urun-foto — kural

Bu klasördeki `iyi/` örneklere benzet, `kotu/` örneklerden uzak dur. Her görselin yanında aynı adla `.md`: tek satır neden.

## Değişmez
- Fotoğrafta hiçbir yazı, harf, rakam, logo, etiket, filigran yok; ambalaj da baskısız, düz (kurucu kararı).
- Ürün referanstaki ürünün kendisidir: şekil, renk, parça sayısı, desen, düğme/delik yeri değişmez. Benzer ürün kabul edilmez.
- Genel yön: aydınlık, gerçek ev ortamı, taze renkler; stok fotoğraf ya da 3B render görünümü yok. Kullanım karelerinde nişin renk dili (aşağıdaki tablo, temanın preset renkleriyle aynı) zeminde ve aksesuarda görünür.
- Aksesuar sayısı tablodaki sınırı geçmez; ürün her karede ilk bakılan şeydir.

## Tek düzen (kurucu kararı, bağlayıcı)
5 kare tek bir çekim seti gibi görünür: tek mekân, tek zemin rengi, aynı ışık yönü ve sıcaklığı, aynı model/hayvan, aynı renk dili. Farklı mekânlara dağılan set YASAK. Kare 2 üretildikten sonra 3, 4 ve 5 onu da referans alarak üretilir; 4 ve 5 aynı zemin renginde çekilir.

## Ürün sayfası görselleri (kurucu kararı, 2026-12-15)
- Yöntem: yazısız AI fotoğrafı + üstüne kendi tipografimiz (HTML → PNG). AI'a yazı yazdırılmaz.
- Fotoğrafın altına beyaz/krem panel koyup yazıyı oraya yazmak YASAK. Yazı fotoğrafın boş alanına (duvar, gökyüzü) ya da koyu geçişin üstüne gelir; tam kadraj.
- Yazı bilgi verir: rakam, ölçü, adım, karşılaştırma. Süs bilgi ("0 kavga" gibi) yazılmaz. Örnek set: `araclar/kreatif/gorsel.py` (foto üstüne tipografi, HTML → PNG); video kurgu: `araclar/kreatif/kurgu.py`. İkisi Tavo örneğidir: metin ve dosya yollarını ürüne göre değiştir.

## 5 karelik set (sıra sabit, dosya adı sabit)
| # | Dosya | Kare | Ölçüt |
|---|---|---|---|
| 1 | `foto-1-beyaz.png` | saf beyaz zemin stüdyo, cepheden ya da 3/4 | ürün ortada, kadrajın %70-85'i; yumuşak gölge; zemin düz beyaz |
| 2 | `foto-2-kullanim.png` | nişin ana kullanım sahnesi | ürün kullanılırken, kadrajın en az %30'u, net odak |
| 3 | `foto-3-kullanim-2.png` | sonuç anı | 2. kareyle AYNI mekân ve ışık; yalnız açı/yakınlık farklı; aynı ürün |
| 4 | `foto-4-makro.png` | makro detay | malzeme/doku/mekanizma; ürün kadrajı doldurur |
| 5 | `foto-5-olcek.png` | ölçek + ambalaj | el ya da bilinen nesneyle boyut; baskısız kutu |

## Niş başına yön (tema preset'iyle aynı niş seçilir)
| Niş | Işık | Zemin | Aksesuar (en fazla) | Açı | Renk dili |
|---|---|---|---|---|---|
| mutfak | sabah, yandan pencere ışığı, yumuşak gölge | açık traverten ya da keten örtülü ahşap tezgâh | yarım limon, zeytinyağı, keten bez, ot dalı (3) | 3/4 üstten 35°, bir kare tam üstten | krem `#FBF6EE`, kum, kiremit `#A04822`, koyu zeytin |
| pet | parlak gün ışığı ya da flaş, kısa gölge | düz renk kâğıt fon (lavanta, sarı, domates) ya da çimen | top, mama kabı, tasma (1) | hayvan göz hizasında, ürün kullanılırken | krem, lavanta `#ECE7FF`, lacivert, domates `#B8361A`, sarı |
| guzellik | büyük yumuşak stüdyo ışığı, cilt dokusu görünür | düz pudra/kum ya da açık mermer | damlalık şişe, beyaz havlu (1) | yüze yakın 3/4 portre; ürün tek başına cepheden | pudra `#FBF5F2`, gül, bordo `#6E1E2E` |
| spor | karanlık stüdyoda yan sert ışık (rim light) | koyu beton, kauçuk salon zemini | halter plakası, havlu, su şişesi (1) | alttan hafif yukarı; ürün kasa temas ederken yakın | grafit `#0E1113`, koyu gri, lime `#C6FF3D` vurgu |
| bebek | sabah ya da akşamüstü altın pencere ışığı, çok yumuşak | krem pamuk örtü, açık ahşap, pastel duvar | örgü battaniye, ahşap oyuncak (2) | göz hizası; ebeveyn eli + bebek eli + ürün | krem `#FFFBF7`, adaçayı `#E8F1EC`, şeftali, gece mavisi |
| arac | gece gösterge ışığı + ürünün kendi LED'i; gündüz karesi bulutlu ışık | gerçek kokpit (direksiyon, konsol) | telefon, kahve, anahtar (1) | yolcu koltuğundan 3/4; el ürünü takarken | açık gri, gece asfaltı `#0F172A`, sinyal turuncu |
| gadget | tek kutu ışık + arkadan kenar ışığı, keskin kenar | kırık beyaz ya da tam siyah sonsuz fon; masa (beton, ceviz) | telefon, anahtar, kulaklık (1, ölçek için) | cepheden ve 3/4; bir kare parçalar ayrık | kırık beyaz `#F5F5F2`, siyah, elektrik mavisi |

Niş yoksa ya da ürün iki nişe uyuyorsa: alıcının ürünü kullandığı yere bak (mutfakta → mutfak, hayvanda → pet). Karar veremezsen gadget yönünü kullan ve danışmana tek satırla söyle.

Ortak yasaklar: marka logolu kıyafet/araç/cihaz, plaka, okunur yazı, doktor önlüğü taklidi, plastik ambalaj, yılbaşı/sezon süsü.

## Kalite kontrol (her kare, ölçülür)
1. Çözünürlük: kare, en az 1200×1200 (`sips -g pixelWidth -g pixelHeight`; ChatGPT kare çıktısı 1254×1254).
2. Yazı: görseli büyütüp bak; tek harf, rakam ya da logo izi varsa kare yeniden.
3. Tutarlılık: 5 kareyi referans fotoğrafla yan yana panoya koy; renk, şekil, parça sayısı, desen hepsinde aynı. Farklı olan kare yeniden.
4. Anatomi: el 5 parmak, hayvan/bebek yüzü doğal; bozuksa yeniden.
5. Kare 1: zemin düz beyaz, köşelerde gölge/doku yok. Ölçebiliyorsan köşe pikseli 245 üstü; ölçemiyorsan "gözle kontrol, ölçemedim" yaz.
6. Set: 5 kare yan yana panoda tek çekim gibi durur (aynı mekân, zemin, ışık, renk); biri ayrı düşüyorsa yeniden.

Bir kare 3 denemede geçmezse en iyi deneme kalır, panoda "zayıf: <neden>" diye işaretlenir; danışmana söylenir.

- Kurucu (2026-12-20, Nefuly): galeri 'kötü' bulundu. İlk kare beyaz zeminli düz ürün olamaz; kullanım/sonuç karesi gelir. Yayından önce 5 kare yan yana panoya bakılır; bozuk el, ekran simgesi ya da yazı olan kare yeniden üretilir.
- (2026-12-20) ChatGPT iç giyimi modelde reddediyor; antika terzi mankeni (başsız, keten, ceviz ayak) aynı odada reddedilmeden geçti (13/13). Sabahlıklı modelde kabul. Mankenleri tek odada üret: referans kareyi yükle, yoksa oda tonu kayıyor.
