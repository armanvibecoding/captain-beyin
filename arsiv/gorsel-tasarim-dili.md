# Ürün görseli tasarım dili (renk, kenar payı, tipografi)

- İnsansız, grafik, ürün odaklı galeri; kaliteyi görsel model getirir, kod yalnız ölçer, kırpar, zemini boyar, tek bozuk harfi düzeltir (kodla çizilmiş galeri reddedildi).
- Referans ilkedir, kopya değil: ürün fotoğrafından yalnız ürün kimliği alınır (dizilim/açı/gölge yönü kopyalanmaz); stil çapasından yalnız tipografi sistemi, renk rolleri, boşluk ritmi alınır.
- Her görsel ayrı mesaj/sohbet (tek prompt = tek görsel; çoklu istekte kolaj, yanlış oran ve ürün kayması ölçüldü); turda tek değişken.
- Renk: tek zemin HEX (galeri + bannerlar aynı), açık/pastel ürün açık pastel zemine konmaz (luminans >=1,5:1), tek vurgu rengi görsel başına tam 1 öğe, degrade/vinyet yok, en fazla 4 sistem rengi.
- Zemin hilesi: görsel zemini = konacağı yüzeyin zemini (aynı HEX); köşe rengi hedef HEX'ten +-3 RGB; ürün hiçbir kenara değmez, her kenarda >=%6 boş zemin; yazı/kart/ikon da %6'dan yakın durmaz.
- Tipografi: dar (condensed) grotesk BÜYÜK HARF SemiBold, satır aralığı 0,95, 2-4 kısa satır; başlık <=5 kelime, harf yüksekliği G1/banner'da tuvalin %9-11'i, bilgi karelerinde %6-8; görsel toplamı <=40 kelime; sol hizalı; Türkçe harfler birebir (İ/ı/ş/ğ).
- Ölçek ve oran: görsel model px değil oran tutar; yüzdelerle tarif et ('ürün tuvalin %60-70'i').
- Bileşenler: G2'de çizgi ikon yerine ürünün gerçek makro fotoğrafı; kart gölgesiz; ölçü çizgisi iki ucu dik, ok yok, değer Türkçe virgülle ('7,5 cm'); tablo tik/'—' (kırmızı ✕ yok).
- AI süsü yasak: taş/kaide/mermer/ahşap masa/kuru çiçek/bokeh/ışık hüzmesi/yansıma havuzu; 3D, emoji, ok/dalga/ışıma çizgisi, hap içine alınmış etiket; başlık altı kısa renkli süs çizgisi de süstür.
- Kategori klişesinden kaç: rakiplerin görsel dilini haritala; krem zemin + serif + terrakota + her başlıkta italik kelime AI varsayılanıdır, kullanılacaksa adlı referansla gerekçelendirilir.
- Ölçülmüş dil durumu: insansız düz zeminli gerçekçi ürün kartı dili okunan 172 markanın yalnız 4'ünde ağırlıklı (~%2); kare türleri: insanlı %39, düz zeminde ürün %28, yazılı grafik kart %27, dekorlu sahne %7. Bunu 'farklılaşma' diye yaz, kanıtlanmış başarı kalıbı değil.

Kaynak: ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/skills/builder/gorseller/references/tasarim-dili.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/tasarim-ethos.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/atlas/stil.md
