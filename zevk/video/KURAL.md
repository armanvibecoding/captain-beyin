# video — kural

Ürün reklamı içindir. Akış `reklam-videosu` becerisindedir; bu dosya neyin iyi sayıldığını söyler.
Önce `musteri/<marka>/yon.md` okunur: video da oradaki 1. şüpheyi yıkar.

## Üretmeden önce dört soru
Biri "hayır" ise fikir değişir, kredi harcanmaz.
1. İlk karede dert ya da ürünün yaptığı iş görünüyor mu? Yazıyı kapatınca da durduruyor mu?
2. Sesi kapatınca ne olduğu anlaşılıyor mu?
3. İzleyen bunu kime gönderir, neden? Kişi adı gibi somut cevap gerekir ("horlayan kocasına").
4. Bu fikir başka ürüne aynen uyar mı? Uyuyorsa ürüne ait değildir.

## Ölçüler
- Süre reklamda 10-20 sn, organikte 6-15 sn (`bilgi/05-formuller/video.md`). Milyonluk 115 videoda ortanca 12 sn, 30 sn'yi geçen yok (`bilgi/60-urun-avi/milyonluk-markalardan-dersler-2026-12-23.md`). Uzun süre yalnız dizi ya da hikâyede.
- Ürünün en güçlü görüntüsü ilk 1,5 saniyede. Kanca bir soru açtıysa video onu cevaplar.
- Ürünün yaptığı işin sonucu en az 2 sn ekranda, videonun ilk %60'ında başlar. Ürünü takan ya da tutan kişi sonuç değildir. Ölçen kapı: `araclar/video-kontrol/plan_kontrol.py`.
- Ürün en az 1,5 sn yakın planda; dokunuşun sonucu (sayı, ışık, şekil) görünür. Görünmeyen fayda (ısı, koku, rahatlık) yüzden ve tepkiden okunur.
- Yazı y 270-1250, x 65-920 (1080×1920); yüzü ve ürünü örtmez. Altyazı stili A: Montserrat 900, 2-3 kelimelik grup sabit yerde, söylenen kelime yeşil kutuda. Hareket kendini anlatıyorsa kanca yazısı konmaz.
- Ses `zevk/ses/KURAL.md`. Konuşmanın altında müzik yok.

## Değişmez
- Ürün her karede aynıdır: şekil, renk, adet. Değişen klip atılır.
- Gerçek telefon çekimi gibi durur. Yapay görüntü yalnız derdi abartmak ya da şaşırtmak için; ürün gerçek görünür.
- Sokakta söylenmeyecek cümle yazılmaz. Çeviri kokan espri, robot sesi, slogan yok.
- Fiyat ve indirim yazılmaz, söylenmez.
- Seride her videonun konusu, kişisi, yeri ve klipleri ayrıdır.
- Yalnız stok müzikli video teslim edilmez. Sözsüz video ancak organik planda ve hareketin kendi sesiyle olur.
- İki turda tutmayan görüntü dilinde rötuş yapılmaz; yeni bir referans videodan başlanır.

## İyi ve kötü
- İyi: `zevk/video/iyi/ORNEKLER.md`. Kötü: `zevk/video/kotu/`.
- Teslimden önce `araclar/video-kontrol/teslim_kontrol.py`, sonra 4 kare/sn pano. Yapay zekâ puanı kalite kanıtı değildir.
