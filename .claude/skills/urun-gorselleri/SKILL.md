---
name: urun-gorselleri
description: Chrome'da ChatGPT ile ürün fotoğrafı, banner arka planı, logo ve favicon üretir, indirir, ölçer. Ürün fotoğrafı, görsel, banner, logo, favicon istendiğinde ya da mağaza açılışının 6. adımında (alt ajan olarak) kullan.
---

# Ürün görselleri

Hedef: mağazada kullanılacak, birbirine uyumlu, premium görünen görsel seti. Önce `zevk/urun-foto`, `zevk/banner`, `zevk/logo` klasörlerinin `KURAL.md`'sini ve `iyi/` örneklerini oku.

Set: 5 ürün fotoğrafı (kare) · 4 banner arka planı (16:9; 2 TR, 2 ABD) · logo · favicon. Klasör: `musteri/<marka>/gorsel/`.

Kurallar:
- Ürün fotoğraflarında HİÇBİR yazı, harf, logo, etiket, filigran olmaz. Prompta açıkça yaz: "no text, no letters, no logo, no watermark".
- Fotoğraf dağılımı: 1 saf beyaz zemin stüdyo · 2 gerçekçi kullanım anı · 1 makro detay · 1 ölçek/ambalaj.
- Banner'lar YAZISIZ arka plan olarak üretilir; bir yan üçte bir sade bırakılır (metin alanı). Yazı sonradan tema fontuyla eklenir — ChatGPT'ye yazı yazdırma.
- Logo: 3 konsept iste (düz vektör, sembol + kelime markası, beyaz zemin, en fazla 2 renk, gradyan/3B/gölge yok), en iyisini seç. Favicon = aynı sembol, yazısız, kare.
- Danışmanın gerçek ürün fotoğrafı varsa onu referans olarak yükle; ürünün şekli değişmesin.

Her indirmeden sonra:
1. Dosyayı aç, ölç (`sips -g pixelWidth -g pixelHeight` / Windows'ta PowerShell ile).
2. Gözle kontrol: yazı var mı, ürün şekli bozuk mu, el/parmak hatası var mı. Varsa aynı prompta düzeltme notuyla yeniden üret.
3. Anlamlı ad ver: `foto-1-beyaz.png`, `banner-tr-1.png`, `logo.png`, `favicon.png`.

Banner yazısı: arka planlar inince başlığı biz basarız:
`python3 araclar/banner.py ARKA.png banner-tr-1.png --baslik "Kısa vaat." --alt "Tek satır fayda." --dugme "Hemen al" --taraf sol --renk "#marka" --vurgu "#vurgu"`
Taraf = boş bırakılan üçte bir. Yazı fotoğrafın karışık bir yerine düşüyorsa `--perde 0.85` ile beyaz perdeyi güçlendir. Çıktıyı aç ve oku; harf kesik ya da okunaksızsa düzelt.

Bitince: tüm görselleri tek panoda birleştir (`pano.png`) ve danışmana göster.
