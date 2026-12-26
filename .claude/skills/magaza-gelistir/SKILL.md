---
name: magaza-gelistir
description: Kurulu mağazayı müşterinin gözünden gezip satış kaybettiren yerleri bulur ve taslak temada düzeltir. "Mağazamı geliştir", "siteyi düzelt", "müşteri gibi bak", "neden satmıyor", "daha iyi yap" denince kullan.
---

<!-- beyin-koku -->
> **Beyin kökü:** `${CLAUDE_PLUGIN_ROOT}`
> - Yukarıda gerçek bir klasör yolu yazıyorsa Captain eklenti olarak kuruludur: `bilgi/`, `zevk/`, `araclar/`, `politikalar/`, `.claude/skills/` ile başlayan her yolun önüne o yolu ekle ve komutta tırnak içine al (`python3 "<beyin kökü>/araclar/banner.py"`). Okuduğun dosyaların içindeki yollar için de aynısı geçerli.
> - Dolar işaretiyle başlayan değişken adı yazıyorsa Captain klasör olarak kuruludur: yollar beyin klasörüne göredir, olduğu gibi kullan.
> - `musteri/` ve `oneri/` her zaman kullanıcının çalışma klasöründedir; beyin köküne yazma.
> - Windows'ta `python3` yoksa `python` kullan.
> - Eklenti kurulumunda önce `captain` becerisini oku (oturumda bir kez): değişmez kurallar oradadır.
<!-- /beyin-koku -->

# Mağazayı geliştir

Hedef: tanımadığı bir siteye reklamdan gelen kişi, telefonda birkaç saniyede ne satıldığını anlasın, güvensin, düğmeyi bulsun.
Bölüm formülü (şüphe → kanıt → düğme): `bilgi/05-formuller/sayfa-foto-metin.md`. Reklam sonucu varsa kırılan halkayı `bilgi/05-formuller/reklam-hesap-mesaj.md` ile bul.

1. Bağlı mağazayı doğrula, yayınlanmamış kopyada çalış. Değişmeden önce ana sayfa ve ürün sayfasının 390 px görüntüsünü al (`musteri/<marka>/gelistir/once/`).
2. Sayfayı müşteri gibi baştan sona gez, ödeme sayfasına kadar git, ödeme yapma. Her ekranda sor: Bu ne? Benim hangi derdimi çözüyor? Neden buradan alayım? Beğenmezsem ne olacak, ne zaman gelir? Şimdi neye basacağım?
   `musteri/<marka>/yon.md` yoksa ya da mağaza hazır kılıkla kurulmuşsa önce `zevk/YON.md` ile yönü yaz; sorun yöndeyse tek tek düzeltme mağazayı kurtarmaz, sayfayı yeni yöne göre kur.
3. Takıldığın yerleri yaz, satış kaybettirme sırasına koy, ilk 5'ini seç. Danışman belirli bir yer söylediyse o başta gelir. Dayanak: `bilgi/30-web/magaza-ikna-kurallari.md` (önce bunu oku), `bilgi/30-web/danisman-kontrol-listesi.md`, `zevk/site/KURAL.md`.
   Boş duran mağaza hatadır, hatasız görünse bile: ana sayfada 6'dan az dolu bölüm ya da 5'ten az fotoğraf varsa ilk düzeltilecek budur ve 5 sınırına sayılmaz. `musteri/<marka>/gorsel/` içinde hazır olup sitede kullanılmayan her fotoğraf ve banner'a yer bul.
4. Düzelt. Metin `magaza-metni`, fotoğraf `urun-gorselleri` becerisiyle. Üründe ya da mağazada olmayan özellik, yorum, stok, süre yazma; bilmiyorsan sor.
5. Aynı ekranların yeni görüntüsünü al (`sonra/`), `magaza-denetim.py` çıkış 0 olsun, sonra `zevk/YON.md` 6. maddedeki kör kapıyı uygula.
6. Danışmana önce/sonra yan yana + 5 satır: ne değişti, neden. Önizleme adresini ver; yayına danışman alır.

İyi ve kötü ilk ekran örnekleri: `bilgi/60-urun-avi/milyonluk-markalardan-dersler-2026-12-23.md` (Mağaza bölümü). Başlamadan önce oku; oradaki ALMA maddelerinden biri mağazada varsa ilk 5'e al.
