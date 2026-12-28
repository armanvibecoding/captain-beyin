# ChatGPT ile görsel üretim hattı ve kabul kontrolü

- Üç ortak blok (ÜRÜN KİLİDİ, SİSTEM, YASAKLAR) bir kez doldurulur ve her isteme karakter karakter aynen girer; görsele özel yalnız DÜZEN + METİNLER + ÇIKTI.
- Düzen ürün tipinden gelir: ince-uzun dike yakın ve boyu tuvalin %80'i; kompakt sert üç çeyrek açı ve yüksekliği %60-70; şişe-tüp dik, etiket kameraya; yassı kuşbakışı; yumuşak/kumaş katlı ya da serili kuşbakışı; set kümeli ve parçalar değmeden; hacimli üç çeyrek.
- Ürün yazısı/birim kilidi: sayı ve birimler METİNLER'deki gibi; büyük harf dönüşümü birime uygulanmaz ('dB' 'DB' olmaz); istemde birimi tırnakla ver + 'birim harfleri aynen'.
- Pazar birimi: ABD/İngiltere'de ölçü satırı metrik + imperial ('120 MM · 4.7 IN').
- Üretim: her görsel ayrı sohbet, aralarda >=4 sn, aynı anda en çok 4 (ChatGPT'de 2-3 sekmeden fazla paralel yapılırsa ~60 görselden sonra hız sınırı). Sıra: logo -> G1 -> onay -> G0 -> G2-G8 -> bannerlar.
- İndirme: üretim bitmeden indirirsen önceki kare iner, yüklediğin eki indirme riski var; görsel sayısının arttığını ve dosya boyutu/benzerliğini doğrula; sıra garanti değil, her görseli açıp başlığına göre istemle eşleştir.
- Ret durumunda istemi 'geçirmek' için ürünü başka şey gibi anlatma, parça parça tarif etme, hile deneme; en çok 3 dürüst deneme, sonra ürünsüz boş kart istemi + gerçek fotoğrafı sonradan yerleştir.
- Görsel hiçbir yolla büyütülmez (AI büyütücü, Lanczos, tuvali büyütme): ayrıntı gelmez, yazı bozulur. Boyut yalnız küçültülür; küçük kalan kaynak yeniden üretilir ya da çekilir. `on-test/foto.py --bitti` büyütülmüş dosyayı yakalar.
- Kabul kapıları: K1 ürün sadakati, K2 yazım (OCR + gözle, Türkçe harf için Tesseract `tur`), K3 teknik tuval (köşe HEX, kenar payı, oran 1:1/1920x800/1080x1350), K4 yasak/uydurma öğe; tek kırmızı = kapı kapalı.
- Otomatik düzeltilebilen: zemini hedef HEX'e boya, kenar payını ayarla (ürün kenardaysa yeniden üret); set tutarlılığı tek temas sayfasında (başlık ailesi, zemin, ürün, vurgu, anlatı) 0-10 puanlanır.
- Mobil okunurluk: 390 px ve 96 px küçültmede en küçük yazı okunuyor mu, ürün seçiliyor mu bak. Kör pano: bizim görsel + 3 referans, adsız ve rastgele sırada, eşleme dosyası eleştirmene verilmez.
- Boş kart + gerçek fotoğraf yolu: kesim kenarında hale/zemin artığı, ışık-gölge-renk uyumu, kaynakta olmayan renk varyantı (boyanmış varyant) hata sayılır.

Kaynak: ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/forge/istem.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/forge/uretim.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/sentinel/seri.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/sentinel/yazim.md
