# Video ses kapısı (sıfır tolerans) yöntemi

- Konuşan ağız görünürken ses kısma/duck/mute YASAK; replik atılacaksa görüntüyle birlikte kesilir. Derleme betiği cfg'de duck bulursa çıkış 'YASAK' versin.
- Ölçüm 1: `silencedetect` (-38 dB, d>=0,35) kanca başından kapanışa 0 delik; bilerek konan sessizlik `SESSIZ-IZIN <id> <sn>` satırıyla QC'ye yazılır (<=0,5 sn).
- Ölçüm 1b: konuşma segmentinde kaynak seviyesine göre kısma (örn. -15 -> -22 dBFS) taranır.
- Ölçüm 2: whisper dökümü senaryo metnine >=%95 kelime uyumu; yanlış telaffuz ('krema') = KALDI. Whisper uzun dosyada cümle atlayabilir: iki bölümleme kullan (kart öncesi/sonrası 2 pencere + kesimlerde >=6 sn parçalar), senaryo kelimesi birinde eşleşirse duyulmuş sayılır; YASAK kelime iki dökümde de aranır.
- Ölçüm 3: whisper kelime zamanlarını kareyle eşle: konuştuğu görülüp sesin gelmediği/kesildiği/üst üste bindiği an var mı?
- Kapıyı önce bilinen kötü dosyayla kır: eski hatalı video KALDI vermeli, düzeltilmiş sürüm GEÇTİ. Kırma testi tutmayan kapı geçerli değildir.
- Kesik hece/ses sonu için klibin ses enerjisini ölç (kelimenin bittiği an) ve kesimi o ana taşı; bir sonraki kelimenin başladığı yere girmemeye dikkat.
- Konuşmanın altında müzik YOK (2026-12-18 kurucu, eski 'ducking' kuralını ezer); müzik son sözden sonra girer. Her videoda >=5 efekt sesi (görünür her eyleme).
- Kesim noktası sözden ≥120 ms sonra; son 300 ms sessiz; ölçen betik: `araclar/video-kontrol/teslim_kontrol.py`.

Kaynak: ~/Documents/dermana-kreatif-alper/seri30/SPEC-30.md ; ~/Documents/dermana-kreatif-alper/seri30/QC-30.md
