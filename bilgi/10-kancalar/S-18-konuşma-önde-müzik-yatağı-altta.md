# S-18 · Konuşma önde, müzik yatağı altta


tür: ses · kanıt: A


## mekanizma
Anlaşılırlık: düşük sesli ya da rekabetçi seslerle boğulan konuşma dikkat kaybettirir.

## ilk_3sn
0,0 sn'den konuşma net ve öne; müzik yalnız duygu dokusu (konuşmanın 15-20 dB altında).

## Kanıt
- Veritonic x Realeyes: düşük sesli seslendirmeli reklamlar sürekli dikkatte ölçütün %10 altında; 3+ SFX + müzik gibi çok rekabetçi öğe %7 altında; en yüksek sesli seslendirme dikkat kalitesi %36 vs en düşük %27. (https://podnews.net/press-release/veritonic-audio-attention-report)
- Meta x Toluna: konuşma+müzik birlikte marka ilgisinde 2,0 kat (konuşma duyulur olduğu sürece). (https://ppc.land/meta-and-toluna-study-finds-emojis-lift-reels-purchase-intent-2-5x/)
- Texas A&M: arka plan müzikli reklam yalnız anlatıma göre daha yüksek duygusal uyarılma ve dikkat (beyin ölçümü). (https://stories.tamu.edu/?p=301024)

## uygun_nis
Tüm diyaloglu/dış sesli reklamlar (Dermana A/B kreatifleri).

## uygun_degil
Yalnız müzik formatı (S-17).

## tr_sablon
(kural kartı; şablon yok) Konuşma kanca cümlesi ilk 0,5 sn'de duyulur olmalı.

## uretim_tarifi
ffmpeg ducking: [music][voice]sidechaincompress=threshold=0.03:ratio=8:attack=5:release=300 ; müzik temel seviyesi konuşmadan -18 dB. Son: loudnorm=I=-14:TP=-1:LRA=11 (iki geçiş). Eklenmiş SFX ≤2/klip.

## birlesim
Tüm görsel/yazı kancalarıyla
