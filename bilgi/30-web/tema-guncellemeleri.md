# Master Tema güncellemeleri

Danışmana yeni tema dosyası gönderilmez. Merkez her değişikliği buraya yazar; danışmanın Claude'u `tema-guncelle` skill'iyle mağazadaki temaya uygular. En üstteki en yenidir. Uygulanan sürüm `musteri/<marka>/DURUM.md` içinde `tema-surumu:` satırında tutulur.

## v3.6 · Kesik çizgili çerçeve varsayılanları düz ince çizgiye çevrildi
Neden: Nefuly mağazası kötü bulundu; kök neden temanın kesik çizgi (6px dashed) varsayılanıydı, beyin de olduğu gibi kullanıyordu (`bilgi/30-web/magaza-hatalari-nefuly-2026-12-20.md`). Yeni varsayılan: 1px düz çizgi, hafif ton (`color-mix(in srgb, currentColor 15%, transparent)`).
Değişen dosyalar (master-tema `theme/` altında): `blocks/mt-column.liquid`, `blocks/mt-product-card.liquid`, `blocks/mt-note.liquid`, `blocks/mt-delivery-estimate.liquid`, `templates/index.json`, `templates/product.json`, `templates/product.yon-1..4.json` (yon-5 etkilenmedi), `listings/tr|global/templates/index.json` ve `product.json`. `snippets/swatch-styles.liquid` (tükenmiş varyant) kesik çizgisi bilerek KALDI.
Elle uygulama (danışman mağazasında `tema-guncelle` skill'i ile):
1. Mağazadaki `blocks/mt-column.liquid` ve `blocks/mt-product-card.liquid`'de `"default": "dashed"` → `"solid"`; `border_width` varsayılanı → `1`; CSS'te `var(--mt-pc-bs, dashed)` → `solid`, `var(--mt-pc-bw, 6px)` → `1px`, kenar rengi fallback'i `currentColor` → `color-mix(in srgb, currentColor 15%, transparent)` (mt-column'da `--mt-card-bc` fallback'i de aynı).
2. `blocks/mt-note.liquid` ve `blocks/mt-delivery-estimate.liquid` içinde `1px dashed` → `1px solid`.
3. `templates/*.json` içinde `"border_style": "dashed"` olan her ayarı `"solid"` yap, yanındaki `"border_width"` değerini `1` yap (hem `blocks` ayarlarında).
4. Kontrol: `python3 araclar/magaza-denetim.py <adres>` → "Kesik çizgi" maddesi GEÇTİ. Yeni zip: `~/Desktop/master-tema-v3.6.zip` (depoda commit "v3.6").

## v3.5 · Kampanya bandı, kutu satırı, marka hikâyesi + 4 söz
Neden: sayaç/stok/yorum gidince satın alma kutusu ve sayfa boş kaldı; yerine "neden bu ürün, neden bu marka" sorusunu cevaplayan gerçek bilgi.
1. İki yeni dosyayı beyinden temaya kopyala (içeriğini değiştirmeden): `bilgi/30-web/tema-dosyalari/v3.5/mt-note.liquid` → temada `blocks/mt-note.liquid`; `bilgi/30-web/tema-dosyalari/v3.5/mt-story.liquid` → temada `sections/mt-story.liquid`. Önce bu ikisini yükle (`--only blocks/mt-note.liquid --only sections/mt-story.liquid`); şablonlar bunlar yokken yüklenemez.
2. `templates/product.json` (ve `product.*.json` varsa hepsi) → `main` > `product-details`:
   - `blocks` içine `"campaign": {"type": "mt-note", "settings": {"style": "band", "icon": "gift", "text": "<strong>Kış kampanyası:</strong> 2 ve üzeri pakette ücretsiz kargo + hediye kullanım kartı"}}` ekle; `block_order`'da `price`'tan hemen sonra `"campaign"`.
   - `blocks` içine `"box_note": {"type": "mt-note", "settings": {"style": "line", "icon": "box", "text": "<strong>Kutuda:</strong> <ürün adı>, <kutudaki diğer parçalar>"}}` ekle; `block_order`'da `buy_buttons`'tan hemen önce `"box_note"`.
   - Kampanya metni danışmanın gerçek teklifidir (paket, kargo eşiği, hediye); teklif yoksa `campaign` bloğunu ekleme. Kutu satırı tedarikçi sayfasındaki gerçek içeriktir.
3. Aynı şablonun `sections` kısmına `"story": {"type": "mt-story", "settings": {...}, "blocks": {p1..p4: {"type": "promise", ...}}, "block_order": ["p1","p2","p3","p4"]}` ekle; `order` listesinde `faq`'tan hemen önce `"story"`. Ayarlar: `eyebrow` "Neden ürettik", `heading` "Bir dertten <em>doğduk</em>", `text` markanın 2-3 cümlelik gerçek hikâyesi (`musteri/<marka>/DURUM.md`'den; yoksa danışmana sor), `image` bir kullanım fotoğrafı (`shopify://shop_images/<dosya>`), `button_link` "/pages/about".
4. Sözler (`promise`, ikon: package_check, truck, return, chat, shield, leaf, heart, award): yalnız danışmanın gerçekten yaptığını yaz. Varsayılan dördü: önce biz kullandık · aynı gün kargo · 30 gün iade · WhatsApp'ta gerçek insan. Danışman aynı gün kargo yapmıyorsa onu değiştir; doğru değilse söz koyma.
5. Kontrol: ürün sayfasında fiyatın altında kesik çizgili kampanya bandı, sepete ekle düğmesinin üstünde "Kutuda:" satırı, SSS'den hemen önce görselli hikâye bölümü görünmeli. Yer tutucu (`[...]`) kalmamalı.

## v3.4 · Sayaç, stok, canlı ziyaretçi ve örnek yorum kaldırıldı
Neden: kurucu kararı; bunlar güven kaybettiriyor. Yerlerini gerçek bilgi dolduruyor.
1. `templates/product.json` ve `templates/product.*.json` (yon-1..5 dahil) içinde şu tipteki blokları sil: `mt-countdown`, `mt-stock-bar`, `mt-live-viewers`, `mt-mini-review`. Hem `blocks` içinden hem `block_order` listesinden sil (yalnız birinden silersen yükleme hata verir).
2. `blocks/` klasöründeki `mt-countdown.liquid`, `mt-stock-bar.liquid`, `mt-live-viewers.liquid`, `mt-mini-review.liquid` dosyalarını sil (şablondan çıktıktan SONRA; önce silersen yükleme reddeder).
3. Satın alma kutusu sırası şu olmalı: puan (yalnız gerçek yorum uygulaması varsa) → başlık → fiyat → varyant/paket seçici → sepete ekle → ödeme logoları → teslimat tahmini (`mt-delivery-estimate`) → iade garantisi kartı (`mt-guarantee-card`) → bilgi akordeonu. Eksik olanı ekle.
4. Görsellerde puan, "2.140 değerlendirme", müşteri yorumu yazan kare varsa danışmana göster, ürün medyasından kaldırmayı öner (silmeden önce onay al).

## v3.3 · Ürün sayfası şablondaki gibi
1. Üstü çizili fiyat görünmüyorsa: `snippets/mt-price-reference.liquid` içinde `if mt_ok and settings.market_mode == 'tr'` satırını `if false` yap; en düşük fiyat verisi yoksa `assign mt_ok = false` yerine `assign mt_lowest = 999999999`; `elsif mt_kind == 'lowest' or mt_basis == 'single'` satırını `else` yap. Sonuç: üstü çizili fiyat ürünün "karşılaştırma fiyatı"ndan gelir.
2. `blocks/mt-bundles.liquid` içinde `if settings.market_mode == 'tr' and mt_comparison == 'strikethrough'` → `if false and mt_comparison == 'strikethrough'`.
3. Fiyatın altında boş kutu/uyarı notu varsa: `snippets/mt-price-reference-note.liquid` içinde `{%- unless output == 'label' -%}` → `{%- unless true -%}`.
4. Galeri: `templates/product.json` → `_product-media-gallery` ayarları: `media_presentation: carousel`, `media_columns: one`, `slideshow_controls_style: thumbnails`, `thumbnail_position: bottom`, `thumbnail_width: 64`, `aspect_ratio: "1"`, `media_fit: cover`.
5. Paket seçici (`mt-bundles`) yalnız üründe "Paket" adlı seçenek ve varyantlar (1 Adet / 2 Adet / 3 Adet + hediye) varsa çalışır; yoksa danışmana varyant açmayı öner. Paket kutusu boşsa bloğu `blocks` ve `block_order`'dan birlikte sil.
6. Her varyanta "karşılaştırma fiyatı" girilmezse üstü çizili fiyat ve tasarruf satırı görünmez.
