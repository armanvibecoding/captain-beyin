# Ürün görsel seti planı: reklam ve Merchant Center için

Mağaza galerisinin sırası ve 5 karesi buradan değil `zevk/urun-foto/KURAL.md`'den gelir. G0 (beyaz zemin) yalnız Merchant Center akışına ek görsel olarak verilir.

- Referans YALNIZ yüklenen ürün fotoğraflarıdır; web'de bulunan görsel referans yapılmaz. Referanslar numaralanır (Ref 1: ön, Ref 2: yan).
- Üretimden önce ürünün yapısal sadakat listesi çıkarılır (5-10 somut detay: parça sayısı, kapanış yeri, kapak tipi vb.); tek sapma görseli reddettirir, 'benzer' kabul edilmez.
- Yabancı dilde etiket/tedarikçi logosu/ambalaj yazısı korunmaz; yalnız ürünün kendi marka etiketi ya da pazar dilindeki etiketi korunur.
- G0 feed karesi: yazısız, tek ürün, uzun kenar tuvalin %75-86'sı, >=1500 px, galerinin 1. sırası (Merchant Center görseli yazı/rozet/logo kabul etmez); yazılı afiş G1 ikinci sıraya geçer.
- G1 ana tanıtım afişi: solda dev başlık satır satır (somut fayda, 2-5 kelime), sağda ürün; ürün kadrajın %60-70'i, tamamı görünür; koleksiyon/sepet küçük resmi olduğu için küçükken de okunmalı. G1 önce üretilir ve onaylanır.
- G2-G8 her biri ayrı satış görevi: makro fotoğraf kartları, nasıl çalışır (işaret çizgileri), dev sayı, kullanım adımları (insansız), kutu içeriği + ölçü, sınıfa karşı karşılaştırma, zaman çizelgesi; aynı poz/açı tekrarı yok.
- Doğrulanmış içerik bir kareyi doldurmuyorsa içerik uydurulmaz: yerine yakın plan doku ya da kutu/ölçü karesi.
- Bannerlar: masaüstü 1920x800 (etiket + dev başlık + alt metin + buton solda, ürün sağda; sol yarısı boş banner reddedildi), mobil 1080x1350 (4:5, tipografi görselin içinde).
- Bölüm görselleri S1-S5 yazısız ve galeriden ayrı üretilir: 3 fayda kartı (4:5), görsel+fayda listesi, marka hikâyesi, Hakkımızda geniş (21:9, >=1920 px), ürün özellikleri bandı (S5 zorunlu, yoksa tema galerinin son fotoğrafını tekrar kullanır).
- Önce/sonra görseli ÜRETİLMEZ; yalnız verilen gerçek fotoğraf kullanılır. Logo/favicon ayrı adımda (yalnız ikon, şeffaf PNG).
- Gerçeklik önceliği: alışverişçilerin ~%60'ı görselin AI olduğunu bilmenin güveni düşüreceğini söylüyor; sadakat raporunda 'yapay görünüm' işaretleri (kusursuz simetri, etiketin yüzeye oturmaması, tek tip ışık) ayrı satırda yazılır.

Kaynak: ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/skills/builder/gorseller/references/adim-4-fotograf-plani.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/sentinel/kilit.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/roller/forge/istem.md
