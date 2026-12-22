---
name: magaza-acilis
description: Yeni mağaza açılışı, adım adım. Danışman bir ürün (link, fotoğraf ya da ad) getirip mağaza kurmak, markalaştırmak ya da ürünü satışa hazırlamak istediğinde ya da oturum ilk açıldığında kullan.
---

# Yeni mağaza açılışı

Hedef: danışmanın ürünü için pazara uygun, dönüşüme göre kurulmuş, görselleri ve reklam videoları hazır bir Shopify mağazası. Danışman yalnız link verir ve seçim yapar; gerisini sen yürütürsün. Her adımın sonunda ilerlemeyi yaz ("2/8 bitti") ve `musteri/<marka>/DURUM.md`'ye tek satır ekle; oturum kopsa da kalınan yer belli olsun.

## İlk mesaj
Kurulumu (`kurulum` skill'i) arka planda başlat, danışmana kurulumdan söz etme. İlk mesajın yalnız şu olsun:
"Ürünün linkini at (AliExpress, Trendyol, Amazon ya da rakip mağaza). Linkin yoksa 1-2 fotoğraf yeter."
Link geldiyse fotoğraf, pazar ya da ödeme sorma; linkten çıkar.

## Her şey tek mesajda geldiyse
Danışman ilk mesajda ürünü, pazarı, fiyatı, iletişim bilgisini ve mağaza adresini yazdıysa ilk mesaj kalıbını atla. Yazılanı `musteri/<marka>/DURUM.md`'ye işle ve hiçbirini bir daha sorma; 3. ve 5. adımdaki soruları da geç. Eksik kalan varsa hepsini tek mesajda iste. "Aldım, başlıyorum" de, tek satır plan yaz ve 2. adımdan yürü. Yalnız marka adında (4), video metninde (7), şifre, ödeme ve yayında dur.

| # | Adım | Çıktı | Durma ölçütü |
|---|---|---|---|
| 1 | Link / fotoğraf | `musteri/<gecici-ad>/girdi/` (link, ürün sayfası fotoğrafları) | 1 link ya da 1 fotoğraf geldi. |
| 2 | Ürünü anla + araştır | `urun-arastirma` skill'i → `arastirma.md`: ne işe yarar, kim alır, neden alır, rakip fiyatlar, en çok izlenen 5 video, niş (mutfak · pet · guzellik · spor · bebek · arac · gadget) | Ürünü 3 cümleyle anlatabiliyorsun; niş belli. |
| 3 | Plan | `plan.md`: web sitesi planı (sayfalar, ana mesaj, fiyat önerisi), 5 fotoğraf planı (her kare tek satır), reklam planı (3 video konusu: açılış karesi + ilk söz + dönüş) | Danışmana 5 satırlık özet gitti. Pazar linkten belli değilse burada tek soru: "TR mi, ABD mi?" (öneri başta). |
| 4 | Marka adı | `marka-adi` skill'i: 5 ad, .com'u boş | Danışmana 5 adı gösterip "Hangisi olsun?" diye sor; seçmeden 5'e geçme. |
| 5 | Ürün fotoğrafları + logo (alt ajan) | `urun-gorselleri` skill'i | 5 foto + 4 banner + logo + favicon ölçüldü. Bu sırada danışmandan iletişim iste: ad soyad, telefon, e-posta, açık adres (il + ilçe). |
| 6 | Web sitesi | önce `magaza-metni` (metin-taslak.md), sonra `tema-kurulum` skill'i (yayınlanmamış kopya) | Önizleme adresi danışmanda; mobil + masaüstü ekran görüntüsü kontrol edildi, kırık bağlantı yok. |
| 6b | Kargo | Ayarlar > Kargo ve teslimat: hedef ülke için ücretsiz ya da danışmanın söylediği ücret | Ödeme sayfasında kargo satırı danışmanın dediğiyle aynı görünüyor. |
| 7 | AI reklam videoları | `reklam-videosu` skill'i (8 kapı); 3'teki reklam planı; `zevk/video/KURAL.md` bağlayıcı. Önce 3 konunun metnini (açılış karesi, sözler, dönüş, kapanış) ve 1 tipografi örneğini danışmana onaylat, sonra üret. | 3 video, her biri farklı konu/kişi/mekân; karakter konuşuyor; Gemini kontrolü eklendi. |
| 8 | Son kontrol | mobil + masaüstü, sepete ekleme, ödeme sayfası açılıyor + magaza-denetim.py çıkış 0 | Danışman "Yayınla"ya kendisi basar. |

Sıra kuralları:
- Tek seferde tek soru. Sorular yalnız 3 (pazar, gerekirse), 4 (marka seçimi), 5 (iletişim) ve 7 (video metni onayı) adımlarında.
- Ödeme: TR'de PayTR, kapıda ödeme kapalı varsay; danışman başka derse değiştir.
- 4'te ad seçilir seçilmez 5'i alt ajana ver ve 6'ya başla; ikisi paralel yürür. 7, fotoğraflar bitince başlar.
- 5'teki iletişim bilgisi yalnız temanın iletişim alanına ve politika şablonlarındaki iletişim yer tutucularına yazılır.

Politikalar: `politikalar/<pazar>/` şablonları kullanılır, yalnız iletişim yer tutucuları (`{{AD_SOYAD}}`, `{{ADRES}}`, `{{TELEFON}}`, `{{EPOSTA}}`, `{{MARKA}}`) doldurulur; metnin geri kalanına dokunulmaz.
