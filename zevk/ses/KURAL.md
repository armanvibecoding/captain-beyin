# ses — kural

Claude sesi duyamaz. Ses kontrolü ölçümle yapılır (her bilgisayarda çalışır): 1) whisper ile döküm al, senaryoyla kelime kelime karşılaştır (eksik/yanlış kelime, kesik hece); 2) `ffmpeg -af ebur128` ile seviye: -15 LUFS civarı, tepe ≤ -1 dBFS; 3) `silencedetect=n=-45dB:d=0.6` ile kesinti yok; 4) konuşma ile ağız hareketini kare kare eşle. Geçmeyeni düzelt, tekrar ölç.

- Müzik son sözden sonra girer, konuşmanın altında olmaz; SFX güçlü ve olaya oturur.
- Konuşma hızlandırması atempo 0,9'un altına inmez; yapay gürültü eklenmez.
- Türk izleyiciye doğal ağız: çeviri kokan cümle yok.
