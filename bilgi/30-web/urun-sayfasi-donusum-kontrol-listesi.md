# Ürün sayfası dönüşüm kontrol listesi (343 sayfa ölçümüne dayalı)

- Galeri: ilk görsel yazısız ve ürün baskın; masaüstünde küçük resim şeridi görünür (10'dan az görselde hepsi), mobilde kaydırma çalışır, yakınlaştırma çalışır.
- Ölçek kartı: alıcıların ~%42'si boyutu görselden anlamaya çalışır; galeride ürün boyutunu gösteren insansız ölçü/ölçek karesi bulunsun.
- Satın alma kutusu: mobilde (390x844) fiyat ve sepete ekle ilk ekranda ya da yapışkan çubukta; galeri ekranın <=%60'ı. Mobilde sepete ekle ilk ekranda olan ürün sayfası ölçülen sette yalnız %18, yapışkan buton %51.
- Toplam maliyet: kargo ücreti/eşiği ve iade koşulu sepete ekle'nin hemen altında tek satır (sepet terkinin 1. nedeni ek maliyet, %40).
- Bilgi blokları dikey açılır bölüm; yatay sekme yok. En sık akordeon başlıkları: description, details, how to use, ingredients, what's included, shipping & returns.
- Sık görülen oranlar (yaygınlık ≠ etki): başlık yanında yıldız/yorum %43, paket/adet indirimi %30, ücretsiz kargo/iade satırı %27, garanti/deneme %25, üstü çizili fiyat %16, teslimat tahmini %7, yorum uygulaması %55 (Yotpo/Okendo/Judge.me).
- Ana sayfa: mobilde otomatik dönen slider yok, hero tek CTA; mor hızlı ödeme düğmesi ana CTA ile çatışıyorsa uyar.
- Yorum toplanınca ilk 5 yorumun satın almaya etkisi büyüktür; yorum toplama formu açık olsun.
- Güven: ödeme yöntemleri görünür, iade sayfası 1 tıkta.
- Ürün başlığı: ürün adı + ayırt edici özellik + varyant (BÜYÜK HARF değil); galerideki her görselin alt metni dolu.
- Tema paneli ayarı ile frontend uyuşmazlığı sık görülür: 'ayarı değiştirdim görünmüyor' için settings.* ile section.settings.* kapsamını ve CSS değişkeni yayılımını kontrol et.

Kaynak: ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/shopper/donusum.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/skills/builder/shopify-kurulum/references/site-denetimi.md
