---
name: shopify-tema-yukleme-kod-editoru
description: "Shopify'a tema yüklemede zip dosya seçici iframe'de; Chrome aracı ve bilgisayar kontrolü erişemez → kod editörüne pbcopy + cmd+v ile dosya dosya yaz"
metadata:
  node_type: memory
  type: reference
  originSessionId: 83e2d97b-3022-4c8d-adde-acdea5b663e4
  modified: 2026-11-27T13:15:02.542Z
---

Shopify admin "Upload zip" penceresi çapraz kaynaklı iframe içinde: `file_upload` iframe'i dosya girişi saymaz, bilgisayar kontrolünde Chrome yalnız "okuma" yetkisinde, Shopify CLI ve MCP girişi passkey ister. Bu yüzden zip'i kullanıcıya yükletmek ya da şu yol:

**Yol (2026-11-27, 77 dosya ile denendi, çalıştı):** `admin.shopify.com/store/<mağaza>/themes/<temaId>` açılır (VS Code tabanlı kod editörü). Dosya başına: Bash `pbcopy < dosya` → tarayıcı toplu eylemi: `cmd+p` yol yaz Enter → editöre tıkla → `cmd+a` → `cmd+v` → `cmd+s` (büyük dosyada kaydet öncesi ve sonrası bekle).
- Yeni dosya: gezginde klasör satırına tıkla, başlıktaki "New File" simgesi (≈182,57), ad yaz Enter, yapıştır, kaydet. "Save As" penceresi yeni yolu kabul etmez.
- Sıra: önce yeni bölüm dosyaları, sonra bunlara başvuran şablonlar.
- Aynı mesajda Bash(pbcopy) ve tarayıcı çağrısı SIRAYLA çalışır; 5 dosyaya kadar zincirlenebilir. `wait` en çok 10 sn; bunu aşan eylem grubu yarıda kesilir ve iki yapıştırma üst üste binip yanlış içerik kaydeder (product.json bu yüzden bozuldu). Her dosyadan sonra durum çubuğundaki `Ln` = `wc -l`+1 ile doğrula.
- "Close Saved Editors" komutu (cmd+shift+p) kaydedilmemiş (● işaretli) dosyaları ortaya çıkarır: Shopify preset'te `{{ settings.color_palette.colorN }}` dinamik kaynağını kaydetmede reddeder (şablon JSON'unda geçer).
- Büyük yapıştırmada sekme "Aw, Snap" çökebilir; sayfayı yenile, kaydedilmemişi tekrarla.
- theme-check: `shopify theme check` bu makinede çöküyor; `@shopify/theme-check-node` API'siyle (`themeCheckRun`) çalıştır; `MatchingTranslations` gürültüdür.

Bkz. [[feedback_pc_kontrolu_ile_yap_rahatsiz_etme]].
