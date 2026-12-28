# urun-foto — kural

Önce `musteri/<marka>/yon.md` (`zevk/YON.md` ile yazılır). Işık, yer, renk ve aksesuar oradan gelir; hazır niş tablosu yok.

## Değişmez
- Fotoğrafta yazı, harf, logo, filigran yok; ambalaj baskısız. İstisna: ürünün kendi ekranı ve kendi baskısı gerçekte nasılsa öyle görünür.
- Ürün referanstakinin kendisidir: şekil, renk, parça sayısı, desen, düğme yeri değişmez.
- Gerçek çekim gibi durur; stok fotoğraf ya da 3B görünüm yok.
- Yalnız kesik ellerden kurulan set ve tekrar eden poz reddedildi (2026-12-28): 8 karenin en az 3'ünde yüz görünür, aynı poz iki kez geçmez.
- Tek düzen (kurucu kararı): 5 kare tek mekân, tek ışık, aynı model. Tek mekân aynı kare demek değildir: kadraj, mesafe ve olan biten her karede değişir.
- Süs aksesuar yok. Karede duran her nesnenin orada olma nedeni alıcının hayatıdır; limon, keten ve ot dalı gibi "güzel dursun" nesneleri konmaz.

## 5 kare: her biri başka bir soruya cevap verir
| Dosya | Cevapladığı soru | Ölçüt |
|---|---|---|
| `foto-1-kanit.png` | İşe yarıyor mu? | yon.md'deki 1. şüphenin kanıtı, ürün çalışırken; yazısız anlaşılır. Galerinin ilk karesi (beyaz zemin ilk kare olamaz, kurucu kararı) |
| `foto-2-kullanim.png` | Benim hayatımda nerede? | gerçek kullanım yeri ve insan; ürün kadrajın en az %30'u |
| `foto-3-nasil.png` | Nasıl çalışıyor? | mekanizma ya da parça yakın plan: düğme, kapak, kablo girişi |
| `foto-4-olcek.png` | Ne kadar büyük, kutudan ne çıkıyor? | el ya da bilinen nesne + kutu içeriği |
| `foto-5-beyaz.png` | Tam olarak ne alıyorum? | düz beyaz zemin, ürün kadrajın %70-85'i; galeride sonda |

Önce `zevk/urun-foto/iyi/ORNEKLER.md` listesinden ürüne en yakın iki galeriyi çek ve bak. Ölçen kapı: `araclar/on-test/foto.py` (üretmeden önce plan, sonra `--bitti`).

## Kontrol (her kare)
1. Büyüt: el 5 parmak, yüz doğal, uydurma yazı yok, ürün referansla aynı.
2. 5 kareyi panoda yan yana koy: tek çekim gibi, ama beş ayrı bilgi.

## Fotoğraf üstüne yazı
Yazıyı yapay zekâya yazdırma; HTML ile bas. Fotoğrafın boş alanına gelir, altına beyaz ya da krem panel konmaz. Yazı bilgi verir (rakam, ölçü, adım).

## Araç notu
ChatGPT iç giyimi modelde reddediyor; terzi mankeni aynı odada kabul edildi (13/13).
