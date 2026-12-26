---
name: magaza-metni
description: Mağazanın tüm satış metnini (anasayfa, ürün sayfası, fayda kartları, karşılaştırma, SSS, ürün açıklaması) empatiyle ve yeterli uzunlukta yazar. Tema şablonundaki yer tutucuları doldurmadan önce, "yazıları yaz/düzelt", "açıklama yaz" denince ya da mağaza açılışının 6. adımında kullan.
---

<!-- beyin-koku -->
> **Beyin kökü:** `${CLAUDE_PLUGIN_ROOT}`
> - Yukarıda gerçek bir klasör yolu yazıyorsa Captain eklenti olarak kuruludur: `bilgi/`, `zevk/`, `araclar/`, `politikalar/`, `.claude/skills/` ile başlayan her yolun önüne o yolu ekle ve komutta tırnak içine al (`python3 "<beyin kökü>/araclar/banner.py"`). Okuduğun dosyaların içindeki yollar için de aynısı geçerli.
> - Dolar işaretiyle başlayan değişken adı yazıyorsa Captain klasör olarak kuruludur: yollar beyin klasörüne göredir, olduğu gibi kullan.
> - `musteri/` ve `oneri/` her zaman kullanıcının çalışma klasöründedir; beyin köküne yazma.
> - Windows'ta `python3` yoksa `python` kullan.
> - Eklenti kurulumunda önce `captain` becerisini oku (oturumda bir kez): değişmez kurallar oradadır.
<!-- /beyin-koku -->

# Mağaza metni

Hedef: Okuyan kişi ilk iki cümlede "bu benim" desin, sonra neden bu ürünü alması gerektiğini anlasın. Şablondaki yer tutucunun kısa olması metnin kısa olacağı anlamına gelmez. Kısa slogan ve tek satırlık özellik listesi reddedildi (kurucu, Nefuly).
Her parçanın kalıbı: `bilgi/05-formuller/sayfa-foto-metin.md`.

## Önce: alıcının anı (yazmadan önce `musteri/<marka>/metin-taslak.md` dosyasına)
`arastirma.md`'deki yorum ve videolardan 3 gerçek an çıkar. Her an tek cümle olsun: kim, ne zaman, ne yaşıyor, ne hissediyor.
Örnek: "Gece 3'te bebeğin burnu tıkalı, emzik tutmuyor, ağlıyor; sen yorgunsun ve elle pompa işe yaramıyor."
Bu 3 an bütün metnin kaynağıdır. An bulamıyorsan ürün araştırması eksiktir, `urun-arastirma`'ya geri dön.

## Parçaların uzunluğu
Bu bir sayfa planı değildir. Hangi bölümün olacağı ve sırası `musteri/<marka>/yon.md`'den gelir; oradan seçilen parçayı bu uzunlukta yaz, tabloda var diye bölüm ekleme.
| Bölüm | Yapı | Uzunluk |
|---|---|---|
| Hero başlık | sonuç ya da rahatlama ("Tıkalı burun, sakin gece") | 3-6 kelime |
| Hero alt metin | an → çözüm | 1-2 cümle, 15-30 kelime |
| Fayda kartı (3-4 adet) | başlık = sonuç; gövde = o anın hissi → ürünün yaptığı → neden önemli | başlık 2-5 kelime, gövde 2-3 cümle (25-45 kelime) |
| Ürün açıklaması | 1. paragraf sorun anı · 2. paragraf çözüm ve nasıl · 3. paragraf güven (malzeme, temizlik, garanti) + 4-6 madde (madde = özellik + ne işe yarar) | 120-200 kelime |
| Nasıl kullanılır (yalnız kullanımı merak edilen üründe) | adım + o adımda ne hissedersin/neye dikkat | adım başına 1-2 cümle |
| Karşılaştırma (tablo, yan yana iki fotoğraf ya da tek cümle olabilir) | alıcının gerçekten arasında kaldığı seçenekle fark | 4-6 satır, satır başına kısa ifade |
| SSS (5-7) | alıcının gerçek kaygısı (zarar verir mi, ses yapar mı, temizliği, kargo, iade) | cevap 2-3 cümle, sıcak ve net |
| Son çağrı | ana an + davet | 1 cümle + düğme |

## Dil
- "Sen" diye hitap et. Sakin, anlayışlı ve deneyimli bir arkadaş gibi yaz. Ünlem ve abartı yok.
- Her cümle yalnız bu ürün için yazılabilsin. "Hayatınızı kolaylaştırır" gibi genel cümleleri sil.
- Doğrulanmamış sayı (satış adedi, puan, sertifika) yazma. `bilgi/30-web/metin-ses-denetimi.md` geçerli.
- Türkçe: İ/ı, ondalık virgül, "1.449 TL" biçimi.

## Kontrol (yazdıktan sonra)
1. Kelime say: açıklama 120-200, her fayda gövdesi en az 25 kelime. Az ise genişlet.
2. Her bölüm bir anla mı açılıyor? Açılmayan bölümü yeniden yaz.
3. Yüksek sesle oku: Bir anne/baba ya da hedef alıcı "bu benim" der mi? Demiyorsa an yanlıştır.
4. Metni temaya yerleştirdikten sonra `python3 araclar/magaza-denetim.py <adres>` metin uzunluğu maddesini geçmeli.

## İyi örnek (Nefuly, bebek burun aspiratörü)
- Hero: "Tıkalı burun, sakin gece." / "Bebeğin burnu tıkanınca ne o uyuyabiliyor ne sen. Nefuly birkaç saniyede nefesini açar, ikiniz de uykuya dönersiniz."
- Fayda: "Tek elle, karanlıkta bile" / "Bir kolunda bebek varken diğer elin yeter. Işığı açıp onu tamamen uyandırmana gerek kalmaz; hafif ışık haznede ne çektiğini gösterir, yumuşak müzik de bu sırada dikkatini dağıtır."
