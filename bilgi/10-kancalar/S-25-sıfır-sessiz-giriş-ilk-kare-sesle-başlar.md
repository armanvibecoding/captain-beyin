# S-25 · Sıfır sessiz giriş (ilk kare sesle başlar)


tür: ses · kanıt: A


## mekanizma
Ses-açık platformda ilk 0,5 sn sessiz/düşük kalırsa 'boş video' algısı ve çıkış; sesi açan izleyici daha çok tıklar.

## ilk_3sn
0,00 sn: ses (replik, ortam, olay) zaten çalıyor — fade-in, logo, boş kare yok.

## Kanıt
- Pauwels vd. (Amazon Ads, hakemli): video reklamın sesini açan tüketiciler sessiz izleyenlerden 3,1 kat daha fazla tıkladı. (https://cdn.amazon.science/d1/66/f222c8524c4d87fc1b0b342345b7/sponsored-brands-video-rings-up-clicks-and-sales-in-the-short-and-long-run.pdf)
- Meta: Instagram'da günlük Reels'in %80+'ı sesli izleniyor; sesiz tasarım kuralı Reels için geçerli değil (Meta yaratıcı stratejisti). (https://ppc.land/meta-and-toluna-study-finds-emojis-lift-reels-purchase-intent-2-5x/)
- TikTok: kullanıcıların %88'i sesi deneyim için vazgeçilmez buluyor (Nielsen 2020). (https://ads.tiktok.com/business/en-US/blog/evolution-of-sound-volume-1)
- TikTok resmi: ana önermeyi ilk 3 sn'de ver; en yüksek CTR'li videoların %63'ü ana mesaj/ürünü ilk 3 sn'de gösteriyor (auction rehberi). (https://ads.tiktok.com/help/article/creative-best-practices)
- Gözlem: sessiz boşluklar doğal çıkış noktası. (https://www.pocketgamer.biz/why-louder-ads-dont-always-win-on-tiktok-6154878/)

## uygun_nis
Hepsi (kural kartı).

## uygun_degil
—

## tr_sablon
(kural) İlk hece 0,0-0,2 sn arasında başlar.

## uretim_tarifi
Kapı: ffmpeg -i out.mp4 -t 0.5 -af ebur128 -f null - ; ilk 0,5 sn momentary (M) ≥ -20 LUFS ve entegre -14 ±1. Veo klibinin ilk 0,3 sn'si sessizse o kısmı kırp (karakter konuşmaya başlamadan önceki boşluk).

## birlesim
Tüm kancalar
