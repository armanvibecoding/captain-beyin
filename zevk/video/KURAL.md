# video — kural

Ayrıntı `bilgi/kurucu-dersleri/` içinde (urun_videosu_kalite, video_genel_kurallari, video_izleyici_kurali, altyazi_stili_a, motion_grafik_olcek_derinlik).

- Kanca ilk karede ve şaşırtır; ~60 sn akış; yazı güvenli alanda.
- Altyazı stili A: yeşil kutu vurgu, kelime kelime.
- Motion grafik büyük ve derin (3B kahraman grafik, takeover karartma); küçük süs "fark yok" demektir.
- AI olduğu belli olmamalı; önce 5 viral örnek izlenir.
- Kurgu hattı (`araclar/kreatif/kurgu.py`): Flow klipleri → konuşma zamanları whisper ile ölçülür → HyperFrames'te kanca kutusu ilk karede, altyazı A stili (kelime kelime, gruplar üst üste binmez), sonda fiyat + "Hemen al" kartı. Render sonrası kare kare kontrol; ses `zevk/ses/KURAL.md` ölçümlerinden geçmeden teslim yok.
- Ses seviyesi: teslimden önce `ffmpeg -af ebur128` ile ölç; tüm videolar -15 LUFS civarı, tepe ≤ -1 dBFS. Müzikli animasyon genelde -21'de kalır → `loudnorm=I=-15:TP=-1.5`. 0,6 sn'den uzun sessizlik (`silencedetect`) olmaz.
- Klipte yüz değişiyorsa (farklı kişi) yakın çekime kırp, yüz kadraj dışında kalsın; yeniden üretimden önce bu denenir.
- (2026-12-18) Seride her video ayrı konu + kişi + mekân + klip seti; aynı klipleri farklı kanca yazısıyla yeniden dizmek = tekrar, red. Videolar arası ortak klip 0.
- (2026-12-18) Ürün kimliği sabit: üretimden önce ürün kartı (renk, şekil, adet, gerçek değer), her karede aynı referans foto; 4 kare/sn panoda ürün şekli/rengi/adedi değişen klip atılır. Örnek: `kotu/2026-12-18-pati-*.jpg`.
- (2026-12-18) Ekranlı/düğmeli üründe dokunuşun sonucu (sayı/ışık değişimi) görünür; yazıdaki her söz görüntüde karşılık bulur; kapanış ≤ %20 süre; yazı yüzü ve ürünü örtmez. Ayrıntı `bilgi/20-video/danisman-videolari-2026-12-18.md`.
- (2026-12-18) Kanca = yazı + hareketli görüntü; açılış karesi sebebin kendisi (kombiyi kısan el, boyna değen soğuk el), görüntü yazısız da durdurmalı. Kanca soru açarsa video cevaplar; kalıp cümle ("Yetişkin parasıyla…", "1'den 10'a…") tek başına yetmez. Çözüm (ürün) çözüm anından önce görünmez. Sorun → gösterim → sonuç; görünmeyen fayda (ısı) yüz/tepkiyle gösterilir. Trend şarkı serbest (bilinçli tercih); kesim ve yazı vurgusu vuruşa oturur. Klon karakter = red.
- (2026-12-18 kurucu) Konuşmanın üstüne müzik konmaz, sözler duyulmalı; müzik son konuşmadan sonra girer. Bir videonun sahnesi (ör. "kutudan çıkardım + tek tuş") başka videoya kopyalanmaz; çözüm sahnesi kendi karakteri, elleri ve mekânıyla. Yazı ile ses aynı sözü söyler.
- (2026-12-19 kurucu, red) Konuşmasız + yalnız stok müzikli video teslim edilmez; karakter Türk ağzıyla konuşur, ortam/efekt sesi olur. Müzik kurucu onayı olmadan seçilmez. Siyah yuvarlak kutu + beyaz kalın + tek sarı kelime şablonu "AI slop" sayılır; kanca tipografisi önce 3 örnekle onaylatılır. Konu önce 5 öneriyle (açılış karesi, ilk söz, dönüş, kapanış) onaylatılır. Örnek: `kotu/2026-12-19-terlik-sablon-yazi-muzik-*.jpg`.
- (2026-12-19 kurucu, red) Viadora animasyonları: Gemini 8/10 verse de "aşırı AI slop, sesler acayip kötü, şaka/jargon Türklere uymuyor". TTS sesi ve çeviri kokan espri red; Gemini puanı kalite kanıtı değil. Senaryo cümlesi sokakta söylenir mi diye sınanır.
- (2026-12-20 kurucu, sert red: "animasyonlar berbat ötesi") Eğitim Video 1 v5: three.js ilkel 3B — düz renkli plastik levhalar (yeşil/mavi/kırmızı/turuncu), gri boşluk zemin, emoji ikonlar, kadraj dışına taşan kartlar, düşük kontrastlı yazılı kartlar. 'Büyük 3B nesne' kuralı ucuz ilkel geometriyle karşılanınca çocuk oyuncağı görünümü çıkıyor. Örnek: `kotu/2026-12-20-egitim-3b-plastik-levha-*.jpg`. Yeni yön önce 10 sn örnekle seçilir.
- (2026-12-20 kurucu, seçim) Eğitim videosu yönü: 'ciddi' gerçek ekran + sade büyük tipografi (koyu derin zemin, tek vurgu rengi) BEĞENİLDİ; 2D sevimli illüstrasyon (yumurta karakter) seçilmedi. Ama istenen: çok daha iyi animasyon, empati (gerçek insan anları), daha çok ekranda tutma (2–3 sn'de görsel değişim, büyük gerçek ekranlar, yalnız yazı ≤2 sn).
