# Mağaza hızı ve tipografi sistemi (görsel = site)

- Hız hedefi (mobil laboratuvar; en hızlı %20 medyanı): toplam <=1,0 MB, JS <=0,42-0,45 MB, görsel <=0,23-0,25 MB, farklı alan adı <=10, LCP <=3,3 sn; en yavaş %20: 2,6 MB, 18 alan adı, LCP >=10 sn.
- LCP'yi en çok toplam bayt belirler (Spearman 0,71), sonra uzun görev ve JS; sunucu yanıtı (TTFB) ilişkisiz (0,09): tema değil yüklenen şey belirler. Her yeni uygulama bütçeden düşer.
- En ucuz kazançlar: LCP görselinde `loading=lazy` olmasın, `fetchpriority=high` olsun (ölçülen sette %16 hâlâ lazy, yalnız %56 high); hero görseli image_url ile boyutlu + srcset, doğal genişlik gösterim genişliğinin 2,5 katını geçmesin.
- Core Web Vitals: LCP <=2,5 sn, CLS <=0,1, INP <=200 ms; yeni mağazada alan verisi yoktur, PageSpeed laboratuvar sonucunu 'laboratuvar' diye yaz.
- Tek yazı sistemi: galeri görselinin başlık ailesi = sitenin başlık fontu (aynı ad, aynı ağırlık sınıfı). Varsayılan font yok: aile `zevk/YON.md` 4. maddeye göre markanın sesinden seçilir, Shopify font kütüphanesinde olmalı ve Türkçe harfleri kapsamalı.
- Yüklenen font ailesi <=2 (başlık + gövde); sınır performanstan gelir. Başlık BÜYÜK HARF yalnız başlık/kısa etikette; Türkçe büyük harfte sayfada `lang=tr` yoksa i->I olur, kontrol et.
- Ölçek referansı (392 site): başlık 1440 px'te medyan 40 px, ağırlık medyanı 400, aile sayısı medyan 2, başlık ve gövde aynı aile %55; en sık başlık aileleri Poppins ve Montserrat.
- Uyum kapısı: ürün sayfası ilk ekranında galeri görseli ile H1 yan yana iki ayrı aile görünüyorsa hata; düzeltme siteyi değiştirmek (görseli yeniden üretmek pahalı).
- Erişilebilirlik: metin/zemin >=4,5:1, büyük başlık >=3:1, dokunma hedefi >=24x24 px; görseldeki bilgi sayfada metin olarak da (banner yazısı H1/alt metinde).
- Ölçümde 390 px, 1,6 Mbps/150 ms, CPU 4x, önbellek kapalı profili, 3 koşu medyan; yayın öncesi ve sonrası iki kez.

Kaynak: ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/probe/hiz.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/architect/tipografi.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/skills/builder/shopify-kurulum/references/site-denetimi.md
