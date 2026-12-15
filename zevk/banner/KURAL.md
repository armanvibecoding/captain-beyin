# banner — kural

Bu klasördeki `iyi/` örneklere benzet, `kotu/` örneklerden uzak dur. Her görselin yanında aynı adla `.md`: tek satır neden.

## Değişmez
- Arka plan yazısız üretilir (ChatGPT tipografisi beğenilmedi); başlığı `araclar/banner.py` basar, font = temanın preset başlık fontu.
- 16:9, en az 1600×900 (ChatGPT çıktısı 1672×941). Metin tarafı (sol ya da sağ üçte bir) sade: düz duvar, açık zemin, bulanık arka plan. Ürün ve ana nesne öbür üçte ikide.
- Set: 4 banner. TR pazarı varsa `banner-tr-1.png` (metin sol), `banner-tr-2.png` (metin sağ); ABD/AB varsa `banner-us-1.png`, `banner-us-2.png`. Tek pazarda 4'ü de o pazarın dilinde.
- İyi örnek: metin sol, kalın başlık 2 satır, tek satır fayda, yuvarlak vurgu düğmesi, sıcak ev sahnesi; perde fotoğrafa yumuşak geçiyor.

## Başlık kuralı
- Başlık en fazla 6 kelime, en fazla 2 satır; tek vaat, nokta ile biter. Alt satır en fazla 10 kelime, somut fayda (nasıl/ne kadar sürede). Düğme 1-2 kelime.
- TR: konuşma dili, sonuç odaklı, "sen" hitabı. Örnek: "Banyo artık kavga değil, keyif." / alt: "Vantuzla duvara yapışır, yalayarak sakinleşir." / düğme: "Hemen al" ya da "Hemen keşfet".
- ABD: kısa, ritimli, ikinci tekil; çeviri değil, ayrı yazılır. Örnek: "Bath time, minus the drama." / düğme: "Shop now". `--dil en` ver.
- Yasak: ürün adını başlık yapmak, "En iyi / Kaliteli / Premium" gibi boş sıfat, ünlem, iki vaat aynı başlıkta.

## Niş başına hazır komut
Ortak kısım: `python3 araclar/banner.py ARKA.png CIKTI.png --baslik "…" --alt "…" --dugme "…" --taraf sol` ve aşağıdaki satır. Perde değeri açık, sade zeminde verilen; metin karışık zemine düşüyorsa 0.85'e çık.

| Niş | Eklenecek ayar |
|---|---|
| mutfak | `--font "Fraunces" --agirlik 600 --govde "Manrope" --renk "#2A211B" --vurgu "#1F3D2B" --perde 0.6 --perde-renk "#FBF6EE"` |
| pet | `--font "Bricolage Grotesque" --agirlik 700 --govde "Nunito" --renk "#1F1A3D" --vurgu "#1F1A3D" --dugme-yazi "#FFE45C" --perde 0.6 --perde-renk "#FFFBF2"` |
| guzellik | `--font "Instrument Serif" --agirlik 400 --govde "Instrument Sans" --renk "#2B1418" --vurgu "#6E1E2E" --perde 0.65 --perde-renk "#FBF5F2"` |
| spor | `--font "Barlow Condensed" --agirlik 700 --buyuk-harf --govde "Archivo" --renk "#F2F4F5" --vurgu "#C6FF3D" --dugme-yazi "#0E1113" --perde 0.85 --perde-renk "#0E1113"` |
| bebek | `--font "Young Serif" --agirlik 400 --govde "Nunito Sans" --renk "#23304A" --vurgu "#23304A" --perde 0.6 --perde-renk "#FFFBF7"` |
| arac | `--font "Unbounded" --agirlik 600 --govde "IBM Plex Sans" --renk "#0F172A" --vurgu "#C2410C" --perde 0.7 --perde-renk "#F4F5F7"` (gece kokpit fotoğrafında: `--renk "#F4F5F7" --perde-renk "#0F172A" --perde 0.85`) |
| gadget | `--font "Space Grotesk" --agirlik 600 --govde "Space Grotesk" --renk "#111111" --vurgu "#111111" --perde 0.6 --perde-renk "#F5F5F2"` (siyah fonda: `--renk "#F5F5F2" --vurgu "#2F5BFF" --perde-renk "#0B0B0C" --perde 0.85`) |

Marka logosunun rengi preset'ten farklıysa yalnız `--vurgu` marka rengine çekilir; başlık rengi okunurluk için preset'te kalır.

## Kontrol (her banner)
1. Araç hata verdiyse (font yok, internet yok) çıktı yoktur; mesajı oku, düzelt. Font hatasında `--agirlik` değerini değiştir.
2. Çıktıyı aç ve oku: harf kesik değil, Türkçe harfler (ı, İ, ğ, ş) doğru, başlık ürünün/hayvanın yüzüne binmiyor.
3. Başlık zeminden net ayrılıyor; ayrılmıyorsa `--perde` 0.85, hâlâ olmuyorsa `--taraf` değiştir ya da arka planı yeniden üret.
