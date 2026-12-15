# Shopify mağaza kurulum QA listesi

- Önizleme: `https://<mağaza>.myshopify.com/?preview_theme_id=<id>`; mobil (390) ve masaüstü (1440) kontrol.
- Mağaza ve ödeme sayfası dili doğru; kalmış İngilizce/yer tutucu/[DOĞRULA] işareti yok.
- Header menüsü 5 öğe, ana CTA ürün sayfasına; footer menü ve yasal bilgi linkleri açılıyor.
- Adet indirimi (1/2'li %10/3'lü %18 örneği) sepet toplamına gerçekten yansıyor; sepete ekle -> çekmece -> checkout tutarları tutarlı, kargo seçenekleri kargo sayfasıyla aynı.
- Galeri: G0 yazısız ilk, sonra G1-G8; hiçbir görselde ürün kenarda kesik değil; alt metinler dolu.
- Bölüm görseli kenarı bölüm zemin rengiyle birebir aynı olmalı (zemin hilesi); kutu kenarı görünmesin.
- Önizlemede Shopify'ın alt önizleme çubuğu (`#PBarNextFrameWrapper`) sabit alt öğelerin tıklamasını yutar; 'buton çalışmıyor' demeden önce gizle.
- Mobil QA'da pencere boyutlandırma çoğu zaman etkisizdir ve storefront iframe'e izin vermez: Playwright emülasyonu kullan.
- Tema dosyası yazımı yalnız yayında OLMAYAN temaya yapılır; yükleme sonrası `checksumMd5` ile yerel `md5 -q` karşılaştır. Canlı fiyat/tema yayını kurucuya bırakılır.
- Kapıda ödeme formu uygulaması (Releasit tipi): pixel olayı InitiateCheckout = form açılışı (QA turları da üretir); Purchase gerçek/test siparişle doğrulanır; doğrulamayı tarayıcıdan değil ads dataset istatistiğinden yap (kullanıcının engelleyicisi isteği gizleyebilir).
- Ürün kilidi: ürünün ölçü/malzeme bilgisi yalnız tedarikçi fotoğrafı ve tablosundan alınır; çelişki varsa ikisini yaz, hangisinin yayına gireceğini sor.

Kaynak: ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/skills/builder/shopify-kurulum/references/adim-8-qa.md ; ~/.claude/projects/-Users-armanmac/memory/project_dermana.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/sentinel/kilit.md
