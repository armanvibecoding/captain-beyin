# Meta Reklam Kütüphanesi ile ürün/mağaza avı (girişsiz)

- URL kalıbı: `facebook.com/ads/library/?active_status=active&country=<TR|US>&q="<ifade>"&search_type=keyword_exact_phrase&media_type=video&sort_data[mode]=total_impressions&sort_data[direction]=desc`; yalnız macOS Chrome, hesap gerekmez, salt-okuma.
- Genç mağaza bulmada 'En yeniler' sıralaması (`sort_data[mode]=relevancy_monthly_grouped`) toplam gösterimden ~4x verimli.
- Mağaza ölçeği: `q=<alan adı>&search_type=keyword_unordered&media_type=all` -> '~N sonuç' = aktif reklam sayısı (jenerik kelimeli adlarda şişer).
- Toplama: kart kökünden 'Kütüphane Kodu', tarih ('tarihinde yayınlanmaya'), 'N reklam bu kreatifi' (= kopya sayısı) ve çıkış linki okunur; kaydırma 4-7 sn aralıklı async döngü; sekme arka plandaysa zamanlayıcı yavaşlar.
- Çıktı aktarımı: javascript_tool çıktısı ~1.000 karakterde kesilir ve 45 sn'de zaman aşar -> veriyi localStorage'a yaz, aynı origin'de 2. sekmede body'yi `<pre>` ile değiştirip `get_page_text` ile oku (50 bin karaktere kadar).
- Sessiz sınırlama: ~4 saat tarama + ardışık ~45 arama sonrası her arama 'eşleşen reklam yok' döner, hata yok. Kural: günde <=30 sorgu, aralar >=15 sn, uzun kaydırma oturumu <=1 saat; önce dolu kontrol sorgusu; 0 kart -> kontrol tekrar, o da boşsa o gün Meta'ya dokunma ('doğrulanamadı'). Atlatma/gizli sekme yok.
- Mağaza yaşı: `/products.json?limit=250` herhangi bir Shopify sekmesinden CORS ile çalışır (script/curl 429); en eski created_at ≈ katalog yaşı. Mağaza yaşı ≠ ürün yaşı. Ürün değişimi sinyali: eski domain yeni markaya yönlendiriyor, şifre sayfası = kapanmış.
- Shopify'ı link yolundan (`/products/`, `myshopify`) kendin ayır; eklentinin 'Only Shopify' filtresi Shopier/WhatsApp/linksiz reklamları elemedi.
- TrendTrack: Chrome eklentisi (filtre/katman) kullanılır; web uygulaması ve ücretli kısımlar kullanılmaz (kurucu kararı).
- Etiketler yalnız betikten: OLCEKLENIYOR/TEST/ESKI-KAZANAN eşikleri deneme; OLCEKLENIYOR vekil sinyaldir, satış kanıtı değil. Bant: hedef pazarda 1-10 reklamveren + artış = erken dalga; çok satıcı ve maliyete yakın fiyat = doymuş.
- TR'de iki dropship modeli: markalı Shopify (tek ürün, ™) ve ürün başına alt alan adlı tek sayfa (ağ yapıları).
- Trendyol/AliExpress/Meta yalnız gerçek tarayıcıdan, yavaş tempoyla; düz istek 403/CAPTCHA alır; CAPTCHA çözülmez, dur ve 'doğrulanamadı' yaz.

Kaynak: ~/.claude/projects/-Users-armanmac/memory/reference_viral_urun_lab_yontemleri.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/skills/spy/SKILL.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/bilgi/dersler.md (52-53)
