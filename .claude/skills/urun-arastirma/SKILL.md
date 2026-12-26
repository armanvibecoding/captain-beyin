---
name: urun-arastirma
description: Ürünü pazarlarda arar, fotoğrafları görsel olarak karşılaştırır (aynı ürün mü), fiyat ve rakip çıkarır. Danışman bir ürünü araştırmak, "satılıyor mu", "nerede var", "tedarikçi" sorduğunda ya da mağaza açılışının 3. adımında kullan.
---

<!-- beyin-koku -->
> **Beyin kökü:** `${CLAUDE_PLUGIN_ROOT}`
> - Yukarıda gerçek bir klasör yolu yazıyorsa Captain eklenti olarak kuruludur: `bilgi/`, `zevk/`, `araclar/`, `politikalar/`, `.claude/skills/` ile başlayan her yolun önüne o yolu ekle ve komutta tırnak içine al (`python3 "<beyin kökü>/araclar/banner.py"`). Okuduğun dosyaların içindeki yollar için de aynısı geçerli.
> - Dolar işaretiyle başlayan değişken adı yazıyorsa Captain klasör olarak kuruludur: yollar beyin klasörüne göredir, olduğu gibi kullan.
> - `musteri/` ve `oneri/` her zaman kullanıcının çalışma klasöründedir; beyin köküne yazma.
> - Windows'ta `python3` yoksa `python` kullan.
> - Eklenti kurulumunda önce `captain` becerisini oku (oturumda bir kez): değişmez kurallar oradadır.
<!-- /beyin-koku -->

# Ürün araştırması

Hedef: danışman 30 saniyede "bu ürün nerede, kaça, kim satıyor, biz nasıl farklılaşırız" bilsin.
Karar formülü: `bilgi/05-formuller/urun-ve-teklif.md` (değişim × alıcı × pay × kanıt; sipariş başına kalan). Raporun sonuna dört çarpanı ve kalan tutarı yaz.

1. Arama: ürünü önce görselden tanımla (ne, malzeme, ayırt edici şekil), sonra TR ve EN anahtar kelimeleri çıkar.
2. Kaynaklar (Chrome araçlarıyla, sırayla): Trendyol, Hepsiburada, AliExpress, Alibaba, Amazon (.com.tr ve .com), Temu. Bir pazarda yoksa öbüründe ara; yokluk da bilgidir.
3. Görsel karşılaştırma: her adayın ürün fotoğrafını danışmanın fotoğrafıyla yan yana koy, sekmede gör. "Aynı ürün / benzer / farklı" de; aynı demek için şekil + detay eşleşmeli. Benzer ürün aynı ürün değildir.
4. Her eşleşme için: adres, fiyat, satış/yorum sayısı (görünüyorsa), satıcı. Görünmeyen sayıyı yazma.
5. Ürün ana sözünü tutuyor mu? Sözü tek cümle yaz, rakamını bul (süre, derece, pil, ölçü) ve kaba hesapla sına. Tutmuyorsa ya da rakam yoksa tedarikçi mesajını şimdi ver: en fazla 5 soru + düzenlenmemiş kullanım videosu. Bilinmeyen rakam sayfaya yazılmaz.
6. Kaydet: `musteri/<marka>/arastirma.md` (tam tablo, adresler, ürün sözü ve kanıtı).

Danışmana giden özet (en fazla 5 satır):
- Nerede var: "Trendyol ✓ (3 satıcı, 249-399 TL) · AliExpress ✓ ($3-5) · Amazon US ✓ ($19-24)"
- Tedarikçi: en iyi aday + birim fiyat
- Fiyat: maliyet × 2,5 = önerilen satış fiyatı, rakiplere göre yeri
- Fırsat: tek cümle (ör. "TR'de premium sunan yok")
- Risk: tek cümle, varsa; ürün sözünü tutmuyor olabilirse ilk bu yazılır
- Sonraki adım
