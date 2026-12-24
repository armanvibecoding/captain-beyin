# logo — kural

Bu klasördeki `iyi/` örneklere benzet, `kotu/` örneklerden uzak dur. Her görselin yanında aynı adla `.md`: tek satır neden.

Kötü bulunanlar (`kotu/`): gülen yüz dairesi, daire içinde dalga, pati, damla + yaprak. Ortak hata: nişin ilk akla gelen ikonu ya da her markada olan geometrik şekil; adla bağı yok, başka bir markaya yapıştırılsa fark edilmez.

## Yasak (konseptte biri varsa elenir)
- Nişin klişe ikonu: pati, kemik, yaprak, damla, dalga, kalp, gülen yüz, çatal-kaşık, şimşek, dumbbell, emzik, direksiyon, ampul, dişli, onay işareti.
- İçi düz dolu daire/kare içinde basit şekil; tek harfi bir şekle koyup sembol saymak (daire içinde "Z").
- Ürünün kendisinin çizimi (ürün değişir, marka kalır).
- Gradyan, 3B, gölge, parlama, ince çizgi detayı, 2'den fazla renk, hazır font görünümü (Arial/Montserrat düz yazımı).

## Zorunlu
- Sembol marka ADINDAN türer: adın bir harfinin özel kesimi, iki harfin birleşimi (monogram), ya da adın sesinden/anlamından gelen tek fikir. Konsept açıklamasında "addan nasıl türedi" tek cümle yazılır; yazılamıyorsa konsept elenir.
- Kelime markası özelleştirilmiş: en az bir harfte bilinçli değişiklik (kesik, bağlantı, açıklık, harf aralığı). Harfler temanın başlık fontuyla aynı karakterde .
- En fazla 2 renk; ana renk `musteri/<marka>/yon.md`'den. Beyaz ve koyu zeminde iki sürüm.
- 32 px'te tanınır; 16 px'te sembol hâlâ bir şekil olarak ayrılır.

## Kontrol listesi (seçilen konsept hepsinden geçer)
1. Yasak listedeki bir ikon yok.
2. "Addan nasıl türedi" cümlesi var.
3. Ad başka bir markanın adıyla değiştirilse logo bozulur (sembol bu ada özel).
4. 32 px ve 16 px küçültmede sembol seçiliyor (`sips -Z 32 logo.png --out k32.png` ile küçült, aç, bak).
5. Renk sayısı ≤ 2, gradyan/gölge yok, arka plan düz.
6. Türkçe ve İngilizce okunuşta kötü çağrışım yok.
7. Dosya saydam PNG ya da SVG (`file logo.png` "JPEG" diyorsa saydam değildir) ve sitenin kendi zemininde, telefonda en az 110 px genişlikte okunuyor (Doodvia reddi, 2026-12-22: beyaz kutulu, 87 px).
Hiçbir konsept geçmezse yeni tur; 3 turdan sonra en iyisini "zayıf: <neden>" notuyla danışmana göster.
