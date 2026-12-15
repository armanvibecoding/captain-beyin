# Master Tema güncellemeleri

Danışmana yeni tema dosyası gönderilmez. Merkez her değişikliği buraya yazar; danışmanın Claude'u `tema-guncelle` skill'iyle mağazadaki temaya uygular. En üstteki en yenidir. Uygulanan sürüm `musteri/<marka>/DURUM.md` içinde `tema-surumu:` satırında tutulur.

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
