---
name: feedback-dermana-kreatif-klip
description: "2026-12-08 kurucu: Dermana kreatifleri foto slaytı değil Flow klibi; Muhteşem Yüzyıl fikri tekrar yapılmaz; referansı Gemini Neon ile ses+görüntü analiz et"
metadata:
  type: feedback
---
Kurucu 2026-12-08: "muhteşem yüzyıl için zaten bir şeyler yapmıştık, bunu yapma" · "bunu niye Google Flow'da yapmadın" · "ses efektleri çok garip" · "videolar fotoğraf şeklinde değil, hepsi klip".

**Why:** Alper'in referans reelleri gerçek hareketli klip + doğal ses; foto+Ken Burns+yapay SFX ucuz ve yabancı duruyor.
**How to apply:** Referans tarzında kreatif → önce referansları Gemini Neon'la ses/görüntü/çekim listesi düzeyinde analiz et, sonra Google Flow'da klip üret ([[feedback-kredi-onayi-tekrar-sorma]] tavanıyla). Yapay SFX yerine referanstaki ses dokusu. Daha önce yapılmış fikirleri (Muhteşem Yüzyıl parodisi) tekrar önerme.

- 2026-12-08 17:0x kurucu: A1/B1 "çok eksik, hook yok: ne görsel ne ses ne yazı hook'u". Teslim = BİTMİŞ video (3 adet), her birinde ilk 2 sn görsel+ses+yazı kancası, CTA, ürün kapanışı. Tek klip örnek göstermek yetmez.

- 2026-12-08 18:25 kurucu v1 bitmiş videoları reddetti: "tipografi çok kötü, hook hâlâ kötü, niye her şeyi ben anlatmak zorundayım". Ders: teslimden ÖNCE referansın ilk 4 sn'si ile yan yana kör jüri; tipografiyi referanstan kopyala (kutusuz ExtraBold beyaz+kontur, sarı vurgu, açık döngülü iki aşamalı hook). Spec: dermana-kreatif-alper/TIPO-HOOK-SPEC.md

- 2026-12-08 20:35 v3 "kasıyor, siyah bant, tipografi gereksiz büyük, kesilmiş" → kök neden (ölçüldü): Veo 24 fps → 30 fps zorlama (%18 kopya kare), 720p büyütme, bant eklenmesi, benim aşırı düzeltmem (hook %85 genişlik), jüri yalnız durağan kare gördü. KALICI: çıktı kaynak fps'inde (24), Flow 1080p indir, `dermana-kreatif-alper/qc_hareket.sh` (kopya ≤%1) geçmeden teslim yok, Gemini'ye görüntü akıcılığı da sorulur, bant/letterbox yasak, hook %55-70 genişlik. Ayrıntı: KOK-NEDEN-v3.md. Bir şikâyeti düzeltirken tersine aşırı gitme.
