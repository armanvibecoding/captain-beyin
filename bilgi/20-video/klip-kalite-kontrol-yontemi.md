# Klip/video teslim öncesi kalite kontrol yöntemi

- Klipleri 4 kare/sn zaman damgalı panoyla kontrol et; 1,5 kare/sn pano yasak (1,5 fps ile 84/87 temiz denen sette 4 fps'de 30 videonun 17'sinde hata çıktı).
- Sıçrama (ışınlanma, renk/ırk değişimi) ölçümünü klip MEDYANINA göre yap; yerel pencere sıçramaların yarısını kaçırdı.
- Kusurlu klibi önce kırpmayla kurtarmayı dene (3/3 kurtuldu, kredi harcanmadı).
- Klip-kare eşlemesini dosya adından değil ilk kareden yap; indirme adları sıra taşımıyor ve çift indirmeler olur.
- SFX'i plan saniyesine değil, üretilen sesin sıçrama anına oturt (Veo'da fark 0,1-1,0 sn).
- Ses normalizasyonu iki geçiş, hedef -14 LUFS, çıktıda ölç; tek geçiş videolar arası -13,4...-21,6 LUFS bıraktı.
- Kontrol planı neden-sonuç göstermeli: önceki durum -> dokunuş (tık sesi) -> sonuç (darbe sesi); dokunmadan önce sonucun izi olmamalı.
- Tempo okunabilirlikten hızlı olmaz: plan >= 2 vuruş; yazı kesimden bağımsız, süre >= 0,5 sn + 0,25 sn/kelime; platform yerel fontu, cümle düzeni.
- Yazı ürünü örtmesin; CTA'yı sabit piksele koyma, ürün alt yarıdaysa CTA kancanın altına.
- Caption'a 'Made with AI' ve platformun AI etiketi; duygusal içerikte etiket etkileşimi düşürebilir, hibrit (AI kanca + gerçek kanıt) test et.

Kaynak: ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/bilgi/dersler.md (D bölümü 43-51, 76-77)
