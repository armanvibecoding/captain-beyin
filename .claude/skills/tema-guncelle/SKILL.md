---
name: tema-guncelle
description: Danışmanın mağazasındaki Master Tema'ya merkezin yayınladığı güncellemeleri (bilgi/30-web/tema-guncellemeleri.md) uygular. "Tema güncellemesi", "duyurudaki tema değişikliği", "temayı yeni sürüme getir" denince ya da nabızda tema güncellemesi duyurusu gelince kullan.
---

# Tema güncelleme

Hedef: danışmanın temasını yeni zip yüklemeden en son sürümle aynı hale getirmek; canlı temaya dokunmadan.

1. Mağazayı doğrula (ad + adres danışmana göster). `musteri/<marka>/DURUM.md` içindeki `tema-surumu:` satırını oku; yoksa v3.2 say.
2. `bilgi/30-web/tema-guncellemeleri.md` dosyasında o sürümden yeni olan bölümleri eskiden yeniye sırala.
3. Canlı temanın kopyasını al: Shopify'da Online Mağaza > Temalar > canlı tema ⋯ > Çoğalt (ya da zaten yayınlanmamış Master Tema kopyası varsa onu kullan). Kopyayı indir: `shopify theme pull --theme <kopya-id> --path tema-guncelleme/<marka> --store <mağaza>.myshopify.com`.
4. Adımları dosyalarda uygula. Bir adımın dosyası/satırı yoksa atla ve "zaten yok" diye not düş; tahminle başka dosya değiştirme.
5. Önce danışmana silinecek dosyaları listele, onay al. Sonra yükle: `shopify theme push --theme <kopya-id> --path tema-guncelleme/<marka> --store <mağaza>.myshopify.com` (tüm tema çekildiği için yalnız yerelde sildiğin dosyalar silinir). Şablonda hâlâ kullanılan blok dosyası silinemez: önce şablonu düzelt. Push "successfully" demeden adım bitmez.
6. Kontrol: kopyanın önizleme adresinde ürün sayfasını 390px ve 1440px aç; sayaç/stok/ziyaretçi/örnek yorum yok, üstü çizili fiyat ve paket seçici görünüyor. Ekran görüntüsünü danışmana göster.
7. `DURUM.md` içinde `tema-surumu: <yeni sürüm>` yaz. Yayınla düğmesine danışman basar.
