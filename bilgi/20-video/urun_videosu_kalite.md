---
name: feedback-urun-videosu-kalite
description: Founder'ın ürün videosu kalite çizgisi — önce viral videoları izle, ürün gerçek dursun, kanca ilk karede, müziksiz teslim yok, AI klip QC (4 fps + sıçrama ölçümü), geri bildirim bir kez verilir → eklentiye kalıcı kural
metadata:
  type: feedback
---

## Ürün videosu kuralları (founder, 2026-11-15/16)
Ürün videosu (AI kare + Flow klip) üretirken:
1. Önce ürünün en çok izlenen 5 videosunu kendin izle (Chrome'da TikTok arama; izlenme kartta okunur; YouTube eklentiye kapalı).
2. Ürün ekranı/ışığı karenin içinde üretilir; sonradan düz bindirme "fake" bulundu. Araç/eşya gerçek ve tanınır (rozet, gerçekçi plaka).
3. Kanca = en güçlü an ilk karede (alev, değişim), sesli. Planlar 2/4 vuruş; flaş/zoom punch; büyük harfli, tek kelimesi renkli yazı.
4. Müziksiz teslim yok. Telifli şarkı YouTube'dan indirilmez (founder istese de) → açık lisanslı (Pixabay) ya da founder'ın dosyası. Egzoz/ana ses abartılı ama clipping yok.
5. Tempo/yazı (2026-11-15 ikinci geri bildirim: "geçişler çok hızlı, yazılar okunmuyor, fontu beğenmedim"): plan ≥ 2 vuruş (0,857 sn), 0,43 sn'lik montaj yok; yazı kesimden bağımsız zaman çizelgesinde, ≥ 0,5 sn + 0,25 sn/kelime, ≤ 5 kelime; font TikTok Sans Bold cümle düzeni (Montserrat büyük harf beğenilmedi).
6. Satış iskeleti (founder: "nöropazarlama işle"): örüntü kırma → merak → ödül (drop) → kişiselleştirme → kontrol (önceki hal → dokunuş → sonuç, tık/vuruş sesi) → kimlik+CTA, döngü. Telefon/uygulama planında sonuç dokunuştan önce görünmez ("telefon kısmı kötü" kök sebebi).
7. Seri için klip kütüphanesi: sahne başına ~8 klip, 30 video kütüphaneden kurgulanır.
8. Teslimden önce eleştiri ekibi (soğuk izleyici ajanı) videoyu puanlar.
9. (2026-11-16, 30 video serisi: 6 eleştiri turu, 27/30 geçti) Geçen kalıp: ürün ilk 0,9 sn'de, stok rozet tek planda ≤ 0,833 sn, drop'ta AYNI kadrajda stok→ikon, telefonda seçilen = sona kadar araçta görünen, yazı plakaya binmez, drop karışımda ≥ 6 dB (ses_tasarla drop kapısı). Kök darboğaz: araç başına 5 klip → aynı aracın 3. videosu kopya olur; seri planlarken araç başına ≥ 8 klip ya da araç başına ≤ 2 video. Flow'da tek kare = tek klip (çoklu istek yanlış kare seçer). Meme videoları (People who know, Is that a Supra, Duality) stok kurulum ister → "ürün ilk sn" kuralından muaf.

**Why:** 2026-11-15'te TESLIM-3 "ürün fake, animasyon kötü, müzik yok, ilgisiz" diye reddedildi. Founder "eleştiri ekibi kur, kendini eleştir, plugine ve memorye kalıcı aktar" dedi.
**How to apply:** viral-urun-ekibi eklentisi (commit 8e78b1e, 4e9b047 ve sonrası; referans/noropazarlama.md, dersler 69–78): `agents/video-elestirmen.md`, `video-kurgu/scripts/hizli_kurgu.py` + `ses_tasarla.py`, ai-video-kreatif "Viral referans" adımı, dersler 69–75. İlgili: [[project_insta_kesfet_urun_avi]], [[project_viral_urun_ekibi_paketi]], bu dosyanın aşağıdaki klip QC bölümü.

## AI video klip kontrolü (founder 2026-11-08/09: "kalıcı düzeltme lazım, bir daha yapma")
AI ile üretilen klipleri "temiz" ilan etmeden önce: (1) `kreatif/klip_qc.py` sıçrama ölçümü (klip medyanının ≥3× ve ≥5,5 kare farkı = ışınlanma/kesme/nesne kaybı), (2) **4 fps** zaman damgalı pano ile her kare gözle (yavaş morph ölçümle yakalanmıyor), (3) ürün mekaniği kontrolü (doğru parçaya mı basıyor, ürün kendi kendine çalışıyor mu).

**Why:** 2026-11-08 piyano serisi: 1,5 fps panoya bakıp "84/87 temiz" dedim; founder "detaylı izle" deyince 17/30 videoda hata çıktı (kapağa basınca mama, kendiliğinden mama, ışınlanma, hayvanın ırk değiştirmesi). Founder: "kalıcı düzeltme lazım bir daha yapma".

**How to apply:** Kök sebepler üç yerde: başlangıç karesi (pati kapağın üstünde havadaysa Veo kapağa indirir → basış karesinde pati zaten tuşta), prompt dili (belirsiz "from under the keys"; AUDIO satırı görüntüde olmayan olayı ekletir — "treat rolling", "page fluttering"), Veo'nun kendisi (kesme/morph → kırp ya da yeniden üret). Kuralı elle hatırlamaya bırakma: kilit metni betik eklesin, kapı kurguyu durdursun ([[feedback_test_ve_kapi_tuzaklari]]); kapının kendisini kırarak ölç ([[feedback_test_ve_kapi_tuzaklari]]) — ilk sürüm "unimpressed" kelimesindeki "press"e takıldı.

**Çıkış noktası (founder 2026-11-09):** AI üretim serbest; ama ürünün NEREDEN çıktığı net görünmeli. Piyanoda mama patinin altından çıkıyor gibiydi. Mekanizma kartı yaz; basışta pati çıkış açıklığından uzak tuşta; her videoda açıklığın yakın planı; kontrolde 'patiden çıkıyor gibi' = RED.

## Ekip kendini geliştirir (genel kural, founder 2026-11-17)
Kurucu aynı geri bildirimi ikinci kez yazmak zorunda kalmamalı. Her kurucu geri bildirimi ve her eleştirmen bulgusu viral-urun-ekibi eklentisinde kalıcı kurala (puan cetveli, kurgu kuralları, ajan dosyası, dersler) dönüştürülür; eleştirmen yalnız puan vermez, "şunu şöyle düzelt" reçetesi yazar ve reçete kurala işlenir.

**Why:** 2026-11-17'de H1 videosu "müzik kötü, yazılar kötü, fiyat ne alaka, ürünün ne olduğu hissedilmiyor" diye eleştirildi; kurucu "sen gelişmezsen sürekli uzun yazı yazmak zorunda kalırım" dedi.
**How to apply:** Video teslim etmeden önce bu kuralları eleştirmen kapısına koy; yeni geri bildirim geldiğinde aynı turda eklentiye kalıcı kural olarak işle. Noctis'e özgü kurallar → [[project_noctis]].
