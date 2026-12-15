# Test ve kapı (kontrol) tuzakları

- Elle yazılmış liste kapı değildir: kontrol edilecek sayfa/öğe listesini kapı KENDİ üretsin (klasörü tara) ve listenin boş kalmadığını ayrıca say (örn. en az 5 sayfa bulunmalı); tarama bozulursa liste boşalır ve test yine yeşil kalır.
- Varsayılan değer CANLI/DOĞRU davranış olsun, eski davranış açık istisna olsun; 'eski ama geçerli görünen' varsayılan her yeni sayfayı sessizce yanlış tarafa düşürür.
- Kırma testi: kapıyı gerçekten bozup kırmızı yandığını gör. Kırma tutmadıysa (kırma yanlış yapıldı ya da test zayıf) kapı ölçülmemiş sayılır; koruma yazmamaktan kötüdür çünkü 'var sanılır'.
- Kırma yaparken aranan kelimenin kırılmış metinde de geçmediğini kontrol et (örn. 'lityum yok' hâlâ 'lityum' içerir); regex ile boşaltmada ilk eşleşmenin çok satırlı dizinin parçası olmadığını doğrula.
- Test bugünkü davranışı değil hedefi kilitlemeli; 'şu an böyle' diye yazılan test yanlış davranışı da dondurur.
- Kapı/test eşiği iş geçsin diye gevşetilmez; eşik yanlışsa gerekçeyle ve tek yerde değiştirilir.
- Kontrol betiğini ölçerken hem kaçırdığı (yanlış negatif) hem uydurduğu (yanlış alarm) durumu say: ilk sürüm 'unimpressed' içindeki 'press'e takılıp hiçbir şey yakalamadı, ikincisi 7 yanlış alarm verdi.
- Önceki checkout'ta kalan untracked dosyayı git checkout geri almaz; geri dönüş planı 'dosyayı elle sakla' ile yazılır.

Kaynak: ~/.claude/projects/-Users-armanmac/memory/feedback_test_ve_kapi_tuzaklari.md ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/bilgi/dersler.md (madde 45)
