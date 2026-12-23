---
name: tema-guncelle
description: Danışmanın mağazasındaki Master Tema'ya merkezin yayınladığı güncellemeleri (bilgi/30-web/tema-guncellemeleri.md) uygular. "Tema güncellemesi", "duyurudaki tema değişikliği", "temayı yeni sürüme getir" denince ya da nabızda tema güncellemesi duyurusu gelince kullan.
---

<!-- beyin-koku -->
> **Beyin kökü:** `${CLAUDE_PLUGIN_ROOT}`
> - Yukarıda gerçek bir klasör yolu yazıyorsa Captain eklenti olarak kuruludur: `bilgi/`, `zevk/`, `araclar/`, `politikalar/`, `.claude/skills/` ile başlayan her yolun önüne o yolu ekle ve komutta tırnak içine al (`python3 "<beyin kökü>/araclar/banner.py"`). Okuduğun dosyaların içindeki yollar için de aynısı geçerli.
> - Dolar işaretiyle başlayan değişken adı yazıyorsa Captain klasör olarak kuruludur: yollar beyin klasörüne göredir, olduğu gibi kullan.
> - `musteri/` ve `oneri/` her zaman kullanıcının çalışma klasöründedir; beyin köküne yazma.
> - Windows'ta `python3` yoksa `python` kullan.
> - Eklenti kurulumunda önce `captain` becerisini oku (oturumda bir kez): değişmez kurallar oradadır.
<!-- /beyin-koku -->

# Tema güncelleme

Hedef: danışmanın temasını yeni zip yüklemeden en son sürümle aynı hale getirmek; canlı temaya dokunmadan.

1. Mağazayı doğrula (ad + adres danışmana göster). `musteri/<marka>/DURUM.md` içindeki `tema-surumu:` satırını oku; yoksa v3.2 say.
2. `bilgi/30-web/tema-guncellemeleri.md` dosyasında o sürümden yeni olan bölümleri eskiden yeniye sırala.
3. Canlı temanın kopyasını al: Shopify'da Online Mağaza > Temalar > canlı tema ⋯ > Çoğalt (ya da zaten yayınlanmamış Master Tema kopyası varsa onu kullan). Kopyayı indir: `shopify theme pull --theme <kopya-id> --path tema-guncelleme/<marka> --store <mağaza>.myshopify.com`.
4. Adımları dosyalarda uygula. Bir adımın dosyası/satırı yoksa atla ve "zaten yok" diye not düş; tahminle başka dosya değiştirme.
5. Önce danışmana silinecek dosyaları listele, onay al. Sonra yükle: `shopify theme push --theme <kopya-id> --path tema-guncelleme/<marka> --store <mağaza>.myshopify.com` (tüm tema çekildiği için yalnız yerelde sildiğin dosyalar silinir). Şablonda hâlâ kullanılan blok dosyası silinemez: önce şablonu düzelt. Push "successfully" demeden adım bitmez.
6. Kontrol: kopyanın önizleme adresinde ürün sayfasını 390px ve 1440px aç; sayaç/stok/ziyaretçi/örnek yorum yok, üstü çizili fiyat ve paket seçici görünüyor. Ekran görüntüsünü danışmana göster.
7. `DURUM.md` içinde `tema-surumu: <yeni sürüm>` yaz. Yayınla düğmesine danışman basar.
