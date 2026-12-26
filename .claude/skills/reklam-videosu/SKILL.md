---
name: reklam-videosu
description: Ürün için AI reklam videosu üretir; konu, metin, ses ve yazı stili danışman onayından geçmeden kredi harcamaz. Reklam videosu, ürün videosu, Reels/TikTok videosu istendiğinde ya da mağaza açılışının 7. adımında kullan.
---

<!-- beyin-koku -->
> **Beyin kökü:** `${CLAUDE_PLUGIN_ROOT}`
> - Yukarıda gerçek bir klasör yolu yazıyorsa Captain eklenti olarak kuruludur: `bilgi/`, `zevk/`, `araclar/`, `politikalar/`, `.claude/skills/` ile başlayan her yolun önüne o yolu ekle ve komutta tırnak içine al (`python3 "<beyin kökü>/araclar/banner.py"`). Okuduğun dosyaların içindeki yollar için de aynısı geçerli.
> - Dolar işaretiyle başlayan değişken adı yazıyorsa Captain klasör olarak kuruludur: yollar beyin klasörüne göredir, olduğu gibi kullan.
> - `musteri/` ve `oneri/` her zaman kullanıcının çalışma klasöründedir; beyin köküne yazma.
> - Windows'ta `python3` yoksa `python` kullan.
> - Eklenti kurulumunda önce `captain` becerisini oku (oturumda bir kez): değişmez kurallar oradadır.
<!-- /beyin-koku -->

# Reklam videosu

Hedef: izleyenin ilk saniyede durduğu, gerçek bir ev anı gibi görünen, AI olduğu belli olmayan, ürünü satın aldıran 3 video. Kurucu son reddi (2026-12-19): konuşmasız + yalnız stok müzik + siyah kutu/sarı kelime yazı = "AI slop". Bu akış o hataları kapıyla önler.
Fikirden önce formül: `bilgi/05-formuller/video.md` (motor × yazı × kişi, saniye haritaları). Danışman organik/Reels için kısa seri isterse plan `"tur": "organik"` olur: tek çekim ve sözsüz olabilir, hareketin kendi sesi şarttır; ses ve altyazı adımları (4, 5) atlanır.
Bağlayıcı kurallar: `zevk/video/KURAL.md` (süre, dört soru); kalıplar: `zevk/video/iyi/ORNEKLER.md`. Kancalar: `bilgi/10-kancalar/` (önce `_top10.md`, klişeler `_kliseler.md`).

## Kapılar — sırayla, atlamadan

| # | Adım | Çıktı | Kapı |
|---|---|---|---|
| 1 | Bak | Ürünün nişinde en çok izlenen 5 video (TikTok/Reels/Meta Reklam Kütüphanesi): her biri için kanca, ilk söz, dönüş tek satır → `video/referans.md` | 5 gerçek bağlantı var. |
| 2 | 5 konu öner | Her konu bir formül harfi (A-H) ve motorla başlar, en az 3 farklı motor. Her konu: açılış karesi (yazısız da durduran görüntü) · ilk söz · dönüş · kapanış. Konular o pazarda herkesin yaşadığı ev anından gelir. | Danışman 3'ünü seçti. |
| 3 | Metin | Seçilen 3 konu için saniye saniye tablo: görüntü · söylenen söz = ekran yazısı. Türkiye'de "sokakta böyle konuşulur mu?" sınavı; çeviri kokan espri, kalıp cümle yok. Her video için `video/<ad>.plan.json` doldurulur (boş örnek: `python3 araclar/video-kontrol/plan_kontrol.py --ornek`). **Kanıt sahnesi** ürünün yaptığı işin sonucudur: kameraysa çektiği görüntü, temizleyiciyse temizlenen yer. Kör izleyiciye soruyu betik kendisi sorar; cevabı sen yazma. | `plan_kontrol.py` çıkış 0 **ve** danışman metni onayladı. KALDI olan planla kredi harcanmaz; fikir değişir, betik gevşetilmez. |
| 4 | Ses örneği | Konuşan her karakter için 2 ses örneği (aynı cümle). TTS gibi duyulan ses elenir. | Danışman sesi seçti. |
| 5 | Yazı örneği | Kanca yazısı için 3 stil, ilk karenin üstünde tek kare. Siyah kutu + sarı kelime şablonu önerilmez. Altyazı stili A. | Danışman stili seçti (ya da "sen seç" dedi). |
| 6 | Klip | Google Flow, tek kare = tek klip; ürün fotoğrafı her klipte **referans** olarak yüklenir; başlangıç karesi yalnız sahne o fotoğrafın çekildiği yerse (mutfak fotoğrafıyla başlayan kamp klibi mutfakta açılıyor, kanca kaçıyor). 3 sn klip = 9 kredi; ücretsiz günde 50, AI Plus ayda 200, AI Pro 1.000 (23 Aralık 2026 ölçümü). Kredi biterse yenilenme saatini `DURUM.md`'ye yaz, dur. Kredi tavanını `DURUM.md`'ye yaz, bakiyeyi önce/sonra ölç. Yüz tutarsızsa el/omuz arkası kadraj. | Her klip 4 kare/sn panoda: ürün aynı, yazı/logo yok, el bozuk değil, sıçrama yok. |
| 7 | Kurgu | HyperFrames (örnek kalıp `araclar/kreatif/kurgu.py`, başka ürüne ait; tablolarını kopyalama): konuşma zamanı whisper ile; kesim kelime bitişinden ≥120 ms sonra; konuşmanın altında müzik yok, müzik son sözden sonra; ortam/efekt sesi var; kapanış ≤ %20, fiyat YOK. | Aşağıdaki YAPMA listesi. |
| 8 | Kontrol | Planı videonun yanına `<video adı>.plan.json` olarak koy, `python3 araclar/video-kontrol/teslim_kontrol.py <video>` koş (çıkış 0 olmalı). Sonra kör izleyiciyi bitmiş videonun kareleriyle bir kez daha sor; anlamıyorsa kurgu değişir. Ardından Gemini (Neon): döküm, doğallık, AI belli mi, nerede sıkılır. Bulgu ölçümle çapraz doğrulanır, düzeltilir, ikisi de tekrar koşulur. | Betik GEÇTİ + Gemini temiz → danışmana video + tek kare panel gider. KALDI varsa gönderilmez. |

## YAPMA (2026-12-20 kurucu reddi, 3 terlik videosu; örnek `zevk/video/kotu/ornek-2026-12-20/`)
Her madde ölçülür; [ETİKET] = `teslim_kontrol.py` kapısı, (göz) = 4 kare/sn panoda elle.
1. Fiyat yazma, söyleme: ekranda/altyazıda/kapanışta para birimi + rakam (TL, lira, dolar, euro) ve "% indirim" yok. [FIYAT]
2. Sözü kesme: her klip kesiminden önceki 120 ms sessiz olur (< -30 dBFS). Flow klibini kısaltırken kesim = whisper kelime bitişi + ≥120 ms. [KESIM]
3. Videoyu sözün ya da gülüşün ortasında bitirme: son 300 ms < -30 dBFS; son sözden sonra ≥1 sn kapanış (müzik/efekt). [SON]
4. 0,6 sn'den uzun sessizlik bırakma: eylem anı (terliği giyme, düğmeye basma) efekt ya da ortam sesiyle dolar. [SESSIZ]
5. Kesimde ses deliği bırakma: altta kesintisiz oda tonu; kesim iki yanında ortam sesi farkı < 12 dB, dijital sessizlik yok. [DELIK/ORTAM]
6. Söylenmeyen yazı koyma: kanca başlığı hariç ekrandaki her satır o an söylenir; CTA da karakterin ağzından. Yazı repliği kısaltmaz/uzatmaz ("Anne… terlik!" yazıp yalnız "Anne!" dedirtme). [SOZ]
7. Güvenli alan dışına yazı koyma: tüm yazı y 270–1250, x 65–920 (1080×1920); kanca dahil. [ALAN]
8. Ses seviyesi: -15 ±1,5 LUFS, tepe ≤ -1 dBTP. [SEVIYE]
9. Çarpıcı anı gömme: ürünün en güçlü görüntüsü (parlama, ısınma, sonuç) 0–1,5 sn içinde; ilk kare ayakta duran/oturan insanlar + yerde duran ürün = KALDI. (göz, 0–3 sn panosu)
10. Ürün yakın planı olmadan teslim etme: her videoda ürün ≥1,5 sn yakın plan (kadrajın ≥%30'u); tek sabit geniş kadraj yok. (göz)
11. Gerekçesiz sıçrama yapma: kesim öncesi/sonrası karede kişinin yeri, saçı, kıyafeti, ürünü kimin giydiği aynı; değişiyorsa geçiş görünür. (göz, kesim kareleri yan yana)
12. Altyazı stili A dışına çıkma: beyaz serif + kırmızı kelime değil; Montserrat 900, 2-3 kelimelik grup aynı yerde durur, söylenen kelime yeşil kutuda; tek başına "E" gibi parça ve sahneden sahneye zıplayan yazı yok. (göz)
13. Seri içinde aynı kapanışı, aynı repliği ("Ohh…") ve aynı CTA kartını kullanma. (göz, 3 videonun son karesi yan yana)
14. Müziksiz kapanış teslim etme; müzik (danışman onaylı) son sözden sonra girer, konuşmanın altında olmaz. [MUZIK uyarısı]

## Asla
- Onaylanmamış konu/metin/ses için kredi harcama.
- Yalnız müzikli video teslim etme (sözsüz organik videoda hareketin kendi sesi duyulur); müziği danışman onayı olmadan seçme.
- Gemini puanını kalite kanıtı sayma; danışmanın gözü son karardır.
- Bir videonun klibini ya da sahnesini başka videoda yeniden kullanma.

## Bilmiyorsan
Ürünün gerçek bir özelliğini (süre, ölçü, ısı) doğrulayamıyorsan metne koyma; "doğrulanamadı" yaz, danışmana sor.

Süre, kanca ve paylaşım ölçümleri: `bilgi/60-urun-avi/milyonluk-markalardan-dersler-2026-12-23.md` (Video bölümü). Fikir seçmeden önce oradaki üç soruyu sor.
