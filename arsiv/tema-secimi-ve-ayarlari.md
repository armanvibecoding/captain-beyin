# Hazır tema ile çalışma biçimi (renk rolleri, niş, ticari varsayılanlar)

- Hazır temada sayfa düzeni ve bölüm sırası sabit; değişen yalnız 5 renk rolü + başlık fontu + gövde fontu. Anahtar/ayar adı/handle yalnız teknik ek tablosundan alınır, tahmin edilmez.
- Renk rolleri: arka plan açık ton; metin koyu; ana = butonlar/koyu yüzey; ikincil = AÇIK yüzey (kart, şerit, sepet çekmecesi): metin/ikincil >=7:1 ve arka plan/ikincil <=1,3:1; vurgu = rozet/etiket.
- Kontrast: metin/zemin >=4,5:1; ana renk üstü buton yazısı >=4,5:1; ikon/kenar >=3:1.
- Niş (güzellik, pet, ev, moda, sağlık, elektronik, bebek) ürün sayfasının bölüm setini belirler; seç ve tek satır gerekçe yaz.
- Sabit ticari varsayılanlar: maliyet sorulmaz, fiyat rakip araştırmasına göre; stok takibi yok (stok sayacı yok); her ürüne 1/2/3'lü adet indirimi (otomatik indirim gerçekten uygulanır); varyant yalnız gerçek seçenek (beden/renk); ürün doğrudan aktif ve yayında.
- Pazar modu: Türkiye -> TRY/Türkçe tema modu; başka pazar -> global mod (denenmediyse o pazarda QA'da bütün sayfaları ayrıca kontrol et).
- Ürün başına görsel yazısına lojistik/kampanya/fiyat/kargo/garanti bilgisi basılmaz; bunlar sitede canlı metindir.
- Başlık testi: başlık başka bir ürüne de yazılabiliyorsa boştur, yeniden yaz; soyut sıfat yığını ('üstün kalite', 'kusursuz tasarım') yasak.

Kaynak: ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/skills/builder/metinler/references/01-kurallar.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/shopper/ses.md
