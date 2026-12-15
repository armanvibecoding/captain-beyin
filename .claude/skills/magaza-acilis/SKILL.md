---
name: magaza-acilis
description: Yeni mağaza açılışı, adım adım. Danışman bir ürün (fotoğraf, link ya da ad) getirip mağaza kurmak, markalaştırmak ya da ürünü satışa hazırlamak istediğinde kullan.
---

# Yeni mağaza açılışı

Hedef: danışmanın ürünü için pazara uygun, dönüşüme göre kurulmuş, görselleri hazır bir Shopify mağazası. Her adımın sonunda ilerlemeyi yaz ("2/8 bitti") ve `musteri/<marka>/DURUM.md`'ye tek satır ekle; oturum kopsa da kalınan yer belli olsun.

| # | Adım | Girdi | Çıktı | Durma ölçütü |
|---|---|---|---|---|
| 1 | Ürün fotoğrafı | danışman | `musteri/<gecici-ad>/girdi/` | En az 1 fotoğraf. 3+ öner ama zorlama. |
| 2 | Pazar | danışman | TR / ABD / AB (birden fazla olabilir) | Cevap gelmeden 4. adıma geçme. |
| 3 | Ödeme | danışman | TR'de ödeme altyapısı (PayTR / iyzico) ve kapıda ödeme açık mı | Cevap yoksa PayTR + kapıda ödeme kapalı varsay. İletişim bilgisini burada İSTEME. |
| 4 | Ürün araştırması + niş | 1-2 | `urun-arastirma` skill'i; niş (mutfak · pet · guzellik · spor · bebek · arac · gadget) `arastirma.md` ve DURUM.md'ye yazılır | Danışmana 5 satırlık özet gitti, niş belli. |
| 5 | Marka adı | 4 | `marka-adi` skill'i: 5 ad, .com'u boş | Danışman birini seçti. |
| 6 | Görseller (alt ajan, arka planda) + iletişim | 1, 4, 5 | `urun-gorselleri` skill'i; görseller üretilirken danışmandan iletişim iste: ad soyad, telefon, e-posta, açık adres (il + ilçe) | 5 foto + 4 banner + logo + favicon ölçüldü; iletişimde eksik alan yok (doğruluğunu sorgulama). |
| 7 | Tema ve sayfalar | 2, 3, 4, 5, 6 | `tema-kurulum` skill'i | Yayınlanmamış kopyada önizleme adresi danışmanda. |
| 8 | Son kontrol | hepsi | mobil + masaüstü ekran görüntüsü, kırık bağlantı yok | Danışman "Yayınla"ya kendisi basar. |

Sıra kuralları:
- 1-3'ü tek mesajda iste, tek tek değil: "Bana şunlar lazım: …".
- 5 seçilir seçilmez 6'yı alt ajana ver ve 7'ye başla; ikisi paralel yürür.
- 6'daki iletişim bilgisi yalnız temanın iletişim alanına ve politika şablonlarındaki iletişim yer tutucularına yazılır.

Politikalar: `politikalar/<pazar>/` şablonları kullanılır, yalnız iletişim yer tutucuları (`{{AD_SOYAD}}`, `{{ADRES}}`, `{{TELEFON}}`, `{{EPOSTA}}`, `{{MARKA}}`) doldurulur; metnin geri kalanına dokunulmaz.
