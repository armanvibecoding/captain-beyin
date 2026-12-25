---
name: feedback_video_genel_kurallari
description: Video üretiminde bağlayıcı 3 kural (kurucu 2026-11-30): ~60 sn akış, Instagram/TikTok yazı güvenli alanı, ses netliği; dizi için "amaç/premise" şartı
metadata:
  type: feedback
---

Kurucu ilk dizi bölümlerini (TR Son Ferman 166 sn, ABD The Badge 171 sn) izledi: "çok uzun, ortalama 1 dk, hiç akmıyor"; yazı sol alta konmuş (platform arayüzü örter); sesin arkasında gürültü, hiçbir şey anlaşılmıyor; dizim_house'un bir AMACI var ("Aşk-ı Memnu 20 yıl sonra" gibi sevilen dünyanın devamı), bizimkinin yok.
> Süre (~60 sn) dizi ve hikâye bölümleri içindir. Ürün reklamında 10-20 sn: `zevk/video/KURAL.md`.

**Why:** önceki 160-180 sn ölçümü referanstan geliyordu ama kurucu son sözüyle ~60 sn istiyor; son talimat önceki ölçümden önce gelir. Anlatımı atempo 0,8 ile yavaşlatmak ve numpy ambiyans/drone yatağı sesi anlaşılmaz kıldı.
**How to apply:** (1) bölüm ~60 sn (50-75), sahne içi hareket, "ama/bu yüzden" ilerleyişi; (2) tüm yazı y 270-1250 px, x 65-920 px (üst %14/alt %35/sağ ~160 px arayüz); alt köşe yok; (3) atempo<0,9 yok, yapay gürültü yatağı yok, müzik/efekt konuşmanın ≥18 dB altında; (4) dizi yapmadan önce sevilen dünya + amaç + 10 bölüm haritası (is/dizi-amac/). Zenit plugin'ine yalnız yazı güvenli alanı kuralı girdi (playbooks/README.md); dizi (60 sn, amaç) ve ses kuralları Zenit'e değil dizi/Noctis işine ait (kurucu: dizi ile Zenit'in alakası yok). İlgili: [[feedback_urun_videosu_kalite]].
