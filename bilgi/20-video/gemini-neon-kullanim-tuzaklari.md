# Gemini (Neon) ile ses/kurgu kontrolü pratik dersleri

- Soru şablonu her sohbette aynı olsun: döküm, doğallık, kesinti/ağız-ses, hook, ses dengesi, yazı/tipografi, kapanış (1-10); 8'in altına gerekçe + saniye.
- Bir sohbete birden çok video yüklenebilir (5-7); toplam Gemini sohbeti sayısı sınırlanır (<=8).
- Gemini bulgusu gözlemdir: kritik bulguyu kare (zaman damgası) ve ses enerjisi ölçümüyle çapraz doğrula. Örnekler doğrulananlar: fiyat altyazısı CTA bandının arkasında kalması, 'İK' kelimesinin 'İki' diye telaffuz edilmesi (whisper da aynı duydu), son hecenin kesik bitmesi.
- Yanlış model kapı sayılmaz: Chrome'daki hesapta Neon kilitliydi; 'Otomatik' model 7 dosyaya '6 kaynak' dedi, 'sekizin altı' isteğini yanlış okudu ve puanlar farklı ölçekte çıktı. Neon yoksa kapı kapatılmaz; masaüstü uygulama gerekir.
- Aynı yapıdaki videolara farklı modeller farklı puan verir (konuşmasız ürün planı 6-8 vs Neon 8-9): puan modelden bağımsız karşılaştırılmaz.
- Düzeltme -> aynı video yeniden Gemini kontrolü; en çok 2 tur, geçmiyorsa en iyi sürüm + kurucuya not.
- Sık çıkan tipografi hataları: CTA bandı altyazıyı/ürün etiketini örtmesi (altyazı y'sini yukarı al, bant yalnız kart başında girsin), aynı kelimenin iki katmanda aynı anda görünmesi, pop kart solarken koyu arka planda okunmayan ara kare (çıkış 0,08 sn).
- Tek tip dış ses (aynı TTS) seri boyunca 'hafif sentetik' diye puan kırar; CTA'da farklı/gerçek ses düşün.

Kaynak: ~/Documents/dermana-kreatif-alper/seri30/NEON-30.md ; ~/.claude/projects/-Users-armanmac/memory/feedback_ses_kontrol_gemini.md
