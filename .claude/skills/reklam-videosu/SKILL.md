---
name: reklam-videosu
description: Ürün için AI reklam videosu üretir; konu, metin, ses ve yazı stili danışman onayından geçmeden kredi harcamaz. Reklam videosu, ürün videosu, Reels/TikTok videosu istendiğinde ya da mağaza açılışının 7. adımında kullan.
---

# Reklam videosu

Hedef: izleyenin ilk saniyede durduğu, gerçek bir ev anı gibi görünen, AI olduğu belli olmayan, ürünü satın aldıran 3 video. Kurucu son reddi (2026-12-19): konuşmasız + yalnız stok müzik + siyah kutu/sarı kelime yazı = "AI slop". Bu akış o hataları kapıyla önler.
Bağlayıcı kurallar: `zevk/video/KURAL.md`. Kancalar: `bilgi/10-kancalar/` (önce `_top10.md`, klişeler `_kliseler.md`).

## Kapılar — sırayla, atlamadan

| # | Adım | Çıktı | Kapı |
|---|---|---|---|
| 1 | Bak | Ürünün nişinde en çok izlenen 5 video (TikTok/Reels/Meta Reklam Kütüphanesi): her biri için kanca, ilk söz, dönüş tek satır → `video/referans.md` | 5 gerçek bağlantı var. |
| 2 | 5 konu öner | Her konu: açılış karesi (yazısız da durduran görüntü) · ilk söz · dönüş · kapanış. Konular o pazarda herkesin yaşadığı ev anından gelir. | Danışman 3'ünü seçti. |
| 3 | Metin | Seçilen 3 konu için saniye saniye tablo: görüntü · söylenen söz = ekran yazısı. Türkiye'de "sokakta böyle konuşulur mu?" sınavı; çeviri kokan espri, kalıp cümle yok. | Danışman metni onayladı. |
| 4 | Ses örneği | Konuşan her karakter için 2 ses örneği (aynı cümle). TTS gibi duyulan ses elenir. | Danışman sesi seçti. |
| 5 | Yazı örneği | Kanca yazısı için 3 stil, ilk karenin üstünde tek kare. Siyah kutu + sarı kelime şablonu önerilmez. Altyazı stili A. | Danışman stili seçti (ya da "sen seç" dedi). |
| 6 | Klip | Google Flow, tek kare = tek klip; ürün kartındaki fotoğraf her klipte başlangıç/referans. Kredi tavanını `DURUM.md`'ye yaz, bakiyeyi önce/sonra ölç. Yüz tutarsızsa el/omuz arkası kadraj. | Her klip 4 kare/sn panoda: ürün aynı, yazı/logo yok, el bozuk değil, sıçrama yok. |
| 7 | Kurgu | `araclar/kreatif/kurgu.py` (HyperFrames): konuşma zamanı whisper ile; konuşmanın altında müzik yok; ortam/efekt sesi var; kapanış ≤ %20, fiyat görünür. | Ses -15 LUFS, tepe ≤ -1 dBFS; 0,6 sn'den uzun sessizlik yok. |
| 8 | Kontrol | Gemini (Neon) videoyu dinler: döküm, doğallık, AI belli mi, nerede sıkılır. Bulgu ölçümle çapraz doğrulanır, düzeltilir, tekrar dinletilir. | Danışmana video + tek kare panel gider. |

## Asla
- Onaylanmamış konu/metin/ses için kredi harcama.
- Konuşmasız, yalnız müzikli video teslim etme; müziği danışman onayı olmadan seçme.
- Gemini puanını kalite kanıtı sayma; danışmanın gözü son karardır.
- Bir videonun klibini ya da sahnesini başka videoda yeniden kullanma.

## Bilmiyorsan
Ürünün gerçek bir özelliğini (süre, ölçü, ısı) doğrulayamıyorsan metne koyma; "doğrulanamadı" yaz, danışmana sor.
