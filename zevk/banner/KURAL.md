# banner — kural

Bu klasördeki `iyi/` örneklere benzet, `kotu/` örneklerden uzak dur. Her görselin yanında aynı adla `.md`: tek satır neden.

## Değişmez
- Arka plan yazısız üretilir (ChatGPT tipografisi beğenilmedi); başlığı `araclar/banner.py` basar, font = `yon.md`'deki başlık fontu.
- 16:9, en az 1600×900 (ChatGPT çıktısı 1672×941). Metin tarafı (sol ya da sağ üçte bir) sade: düz duvar, açık zemin, bulanık arka plan. Ürün ve ana nesne öbür üçte ikide.
- Set: 4 banner. TR pazarı varsa `banner-tr-1.png` (metin sol), `banner-tr-2.png` (metin sağ); ABD/AB varsa `banner-us-1.png`, `banner-us-2.png`. Tek pazarda 4'ü de o pazarın dilinde.
- Sahne ürünün işini gösterir; perde fotoğrafa yumuşak geçer.

## Başlık kuralı
- Başlık en fazla 6 kelime, en fazla 2 satır; tek vaat, nokta ile biter. Alt satır en fazla 10 kelime, somut fayda (nasıl/ne kadar sürede). Düğme 1-2 kelime.
- TR: konuşma dili, sonuç odaklı, "sen" hitabı. Örnek: "Banyo artık kavga değil, keyif." / alt: "Vantuzla duvara yapışır, yalayarak sakinleşir." / düğme: "Hemen al" ya da "Hemen keşfet".
- ABD: kısa, ritimli, ikinci tekil; çeviri değil, ayrı yazılır. Örnek: "Bath time, minus the drama." / düğme: "Shop now". `--dil en` ver.
- Yasak: ürün adını başlık yapmak, "En iyi / Kaliteli / Premium" gibi boş sıfat, ünlem, iki vaat aynı başlıkta.

## Komut
Font ve renkler `musteri/<marka>/yon.md`'den gelir, temanınkiyle aynıdır:
`python3 araclar/banner.py ARKA.png CIKTI.png --baslik "…" --alt "…" --dugme "…" --taraf sol --font "<başlık fontu>" --agirlik 600 --govde "<gövde fontu>" --renk "<yazı>" --vurgu "<düğme>" --perde 0.6 --perde-renk "<zemin>"`
Koyu düğmede açık yazı için `--dugme-yazi`. Metin karışık zemine düşüyorsa perdeyi 0.85'e çık.

## Kontrol (her banner)
1. Araç hata verdiyse (font yok, internet yok) çıktı yoktur; mesajı oku, düzelt. Font hatasında `--agirlik` değerini değiştir.
2. Çıktıyı aç ve oku: harf kesik değil, Türkçe harfler (ı, İ, ğ, ş) doğru, başlık ürünün/hayvanın yüzüne binmiyor.
3. Başlık zeminden net ayrılıyor; ayrılmıyorsa `--perde` 0.85, hâlâ olmuyorsa `--taraf` değiştir ya da arka planı yeniden üret.
