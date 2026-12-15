---
name: feedback-ses-kontrol-gemini
description: Ses/video kontrolünde Claude dinleyemez; Mac'teki Gemini uygulamasına (Neon modeli) yükleyip dinlet, düzelt, tekrar kontrol ettir
metadata:
  type: feedback
---

Claude sesi dinleyemez. Her video/ses işinde teslimden önce dosyayı Mac'teki Gemini uygulamasına yükle (computer-use, Finder'dan sürükle-bırak; model seçici → "Neon"), şu soruları sor: kelimesi kelimesine döküm, ses doğallığı/robotik mi, hatalı/kesik hece, ilk 3 sn hook, ses-müzik-gürültü dengesi, 10 üzerinden puan + 3 düzeltme. Sonra düzelt ve düzeltilmiş sürümü tekrar Gemini'ye kontrol ettir.

**Why:** 2026-12-02 founder açık talimat: "Gemini ses dinleyebiliyor, ona söylersin." Ajanlar sesi hiç dinlemeden "ölçüm geçti" diyordu; Gemini ölçümün yakalamadığı hataları buldu (B1'de 13/30 yıl çelişkisi, B2 00:04 kesik hece, robotik Sümbül sesi, reklam spikeri tonu).
**How to apply:** Ses üreten alt ajan brifine "Gemini kontrolü" adımını yaz ya da ana ajan yapsın. Bulgu gözlemdir; kritik olanı ölçümle doğrula. Yalnız founder'ın kendi ürettiği, gizli veri içermeyen dosyalar yüklenir.
