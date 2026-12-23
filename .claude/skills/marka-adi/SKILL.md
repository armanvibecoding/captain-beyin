---
name: marka-adi
description: Ürünle ilgisi olmak zorunda olmayan, kısa, akılda kalan 5 marka adı üretir ve .com alan adının gerçekten boş olduğunu doğrular. Marka adı, isim, domain istendiğinde ya da mağaza açılışının 2. adımında kullan.
---

<!-- beyin-koku -->
> **Beyin kökü:** `${CLAUDE_PLUGIN_ROOT}`
> - Yukarıda gerçek bir klasör yolu yazıyorsa Captain eklenti olarak kuruludur: `bilgi/`, `zevk/`, `araclar/`, `politikalar/`, `.claude/skills/` ile başlayan her yolun önüne o yolu ekle ve komutta tırnak içine al (`python3 "<beyin kökü>/araclar/banner.py"`). Okuduğun dosyaların içindeki yollar için de aynısı geçerli.
> - Dolar işaretiyle başlayan değişken adı yazıyorsa Captain klasör olarak kuruludur: yollar beyin klasörüne göredir, olduğu gibi kullan.
> - `musteri/` ve `oneri/` her zaman kullanıcının çalışma klasöründedir; beyin köküne yazma.
> - Windows'ta `python3` yoksa `python` kullan.
> - Eklenti kurulumunda önce `captain` becerisini oku (oturumda bir kez): değişmez kurallar oradadır.
<!-- /beyin-koku -->

# Marka adı

Hedef: Google, Amazon, Lidora gibi; 2-3 hece, iki pazarda da kolay okunan, ürünü tarif etmek zorunda olmayan 5 ad, hepsinin .com'u boş.

1. 20 aday üret (Namelix tarzı: uydurma kelime, yumuşak harf geçişleri, Türkçe ve İngilizcede kötü anlamı olmayan).
2. Her aday için .com kontrolü — tahmin değil, ölçüm:
   `curl -s -o /dev/null -w "%{http_code}" https://rdap.verisign.com/com/v1/domain/AD.com`
   404 = boş, 200 = alınmış. DNS'in olmaması boş demek değildir.
3. Boş olanlardan en iyi 5'i: ad · neden (3-5 kelime) · `AD.com ✓`.
4. Danışman seçince `musteri/<marka>/` klasör adını marka adıyla değiştir.

Alan adını satın alma; danışmana hangi siteden alacağını söyle.
