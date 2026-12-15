# Viral Ürün Lab'da ölçülerek çalıştığı görülen yöntemler — Meta Reklam Kütüphanesi toplama, Shopify mağaza yaşı/ürün okuma, TrendTrack tuzağı, iPhone Instagram araçları, winner ölçütü ve AI video bulguları (2026-11-07)

Proje: `~/Documents/insta-kesfet/` (project_insta_kesfet_urun_avi). Hepsi 2026-11-03…07 arası ölçüldü.

**Meta Reklam Kütüphanesi (yalnız macOS Chrome, hesap gerekmez, salt-okuma):**
- URL: `facebook.com/ads/library/?active_status=active&country=TR&q="<ifade>"&search_type=keyword_exact_phrase&media_type=video&sort_data[mode]=total_impressions&sort_data[direction]=desc` → en çok gösterilen önce.
- Toplama: sayfa içinde JS (`Kütüphane Kodu:` yaprak span → kart kökü; tarih yaprağı "tarihinde yayınlanmaya"; "N reklam bu kreatifi" = kopya sayısı; link `l.facebook.com/l.php?u=`). Kaydırma arka planda async döngü, 4–7 sn aralık (kaydırma tek başına sorun çıkarmadı; uzun oturum + ardışık arama sınırlamaya yol açtı, aşağıya bak). Sekme arka plandaysa zamanlayıcı yavaşlar (~30 sn/tur).
- javascript_tool çıktısı ~1.000 karakterde kesilir, 45 sn'de zaman aşar → veriyi `localStorage`'a yaz, aynı origin'de 2. sekmede body'yi `<pre>` ile değiştir ve `get_page_text` ile oku (50 bin karaktere kadar).
- TrendTrack eklentisi: "Only Shopify" filtresi Shopify olmayanları ELEMEDİ (Shopier, WhatsApp, linksiz). Shopify'ı link yolundan (`/products/`, `myshopify`) kendin ayır. TrendTrack uygulaması/ücretli özellikleri YASAK → feedback_trendtrack_kullanma.
- **Sessiz sınırlama (2026-11-07):** ~4 saat tarama + ardışık ~45 arama (6 sn arayla) sonrası her arama 'Hiçbir reklam eşleşmiyor' döndü, hata yok. Bilinen dolu sorguyla (kontrol) doğrula; boşsa ≥1 saat dur. Aramalar ≥15 sn arayla, oturumda ≤30.
- Kısıt 30+ dk sonra da sürdü ve TÜM aramaları kapsadı ('nike' bile boş). Reklam Kütüphanesi founder'ın Facebook hesabı açıkken kullanılıyor → kısıt hesaba bağlı olabilir; gizli sekme/atlatma YOK (bot-tespiti aşma). Kısıtta o gün Meta'ya dokunma. Uzun kaydırma oturumu ≤1 saat.
- Mağaza ölçeği: `q=<alan adı>&search_type=keyword_unordered&media_type=all` → '~N sonuç' = aktif reklam sayısı (jenerik kelimeli adlarda şişer).
- 'En yeniler' sıralaması (Meta'nın kendi Sırala menüsü; `sort_data[mode]=relevancy_monthly_grouped`) genç mağaza bulmada 'toplam gösterim'den ~4× verimli.
- TR'de iki dropship modeli: markalı Shopify (tek ürün, ™) ve ürün başına alt-alan-adlı tek sayfa (`urun.indirimbey.com`, Melih Market/Can Home ağları).

**Shopify okuma:**
- `/<shop>/products.json?limit=250` herhangi bir Shopify sekmesinden CORS ile diğer mağazalara da çalışır; script/curl 429 alır. `created_at` en eskisi ≈ mağaza (katalog) yaşı.
- Ürün değişimi sinyali: eski domain yeni markaya yönlendiriyor (cloudyride→starmist, splashbandit→kittycafeclub, ürün 1 gün önce eklenmiş); şifre sayfası = kapanmış.
- javascript_tool'da top-level `await` kullan; IIFE promise `{}` döner.

**iPhone Instagram:** araçlar `ekran/dokun/kay/ac/akis/begen/sonra/ara/bul/kontrol/kayit.py`; klavye TR/ABD yorumu kararsız (`klavye` dosyası), her aramadan sonra ekrandaki metni kontrol et; ızgara geri dönünce kayar → hücre açmadan önce yeniden ekran al. Ayrıntı: proje `ekip/DERSLER.md`.

**Winner/kreatif bulguları (kanıt: `firsat/winner-analizi.md`, `kreatif/ai-video-kiti/`):**
- Aynı jenerik ürün farklı marka adlarıyla tekrar milyon alıyor (cepli hoodie 6, hayvan bebek tulumu 5, tünel yatak 4).
- Milyonluk mağaza: son 3 ayda açılmış, 1–3 ürün, 30–70$ + %40 çizili + Kaching paket; 42/73'te yorum uygulaması yok.
- AI video: süre 8–15 sn (medyan 12); AI market sahnesi tek başına belirleyici değil, kanca belirleyici (aynı terlik 52B vs 20,9MN).
