# AI görsel/klip üretimi (Flow/Veo) ölçülmüş kurallar

- Her klip tek eylem, ~4 sn (bir Flow klibi ≈ 4,03 sn); video süresi = klip aralıklarının toplamı. Senaryo klip başına daha uzun süre varsayamaz; süre kredisiz katmanla (kurgu, grafik) uzatılır.
- Başlangıç karesi mekanizmayı belirler, prompt değil: ürünün/elin konumu ilk karede olması gerektiği yerde değilse prompt düzeltmesi yetmez, kareyi yeniden üret.
- Basışsız/olaysız klibin AUDIO satırına olay sesi yazma; ses satırı olay ekletir (kimse basmadan mama döküldü).
- Ürünün çıkış noktası her videoda net görünsün; en az bir kez 1-1,5 sn yakın plan.
- Şeffaf haznelerde 'yarı dolu' diye açık tarif et; boş çizilirse çıkış mantıksız görünür.
- İlk karede sonraki olayın izini bırakma; kare ile klip çelişmesin.
- Hayvan/kişi kadraja giriyorsa gövdesi kadrajda olmasın (imkansız anatomi).
- Ekranlı üründe ekran içeriği karenin İÇİNDE üretilir, klipte sabit tutulur, değişim kesimde gösterilir; sonradan düz daire bindirme sahte durur (elips taşması, yansıma yok).
- Tekrar eden karakter için önceki karenin görselini ek olarak ver ('Image 3 = the SAME animal'); gece kamerası karesi referanssa 'normal renkte göster' yaz.
- Kamera dili: iPhone, doğal gürültü, her şey netlikte; AVOID: bokeh, sığ alan, sinematik/stüdyo ışığı, anamorfik parlama, CGI görünümü. Ana öğe ortadaki %70'te; üst üçte bir yazıya, alt %20 ve sağ %15 boş.
- El sahnesi: tek basit tutuş, el büyük, temas ilk karede; ilk karede el bozuksa animasyona geçme; ≤3 özne.
- Klip başına en fazla 3 deneme, her denemede tek değişken; ~4 sohbet düzenlemesinden sonra sıfırdan kur.
- Görsel düzenleme ürün yazısını bozabilir: her düzenlemeden sonra yazıyı kırpıp yakından oku. Logo/başka marka taşıyan referans görselini modele yükleme (sızar).
- AI'ı gerçekte çekilemeyecek eylem için kullan (hayvan/bebek eylemi, yabancı tepkisi, gece kamerası); ürün kendini anlatıyorsa sade, gerçek görünümlü POV, kesmesiz.
- Mekanizmayı üretimden önce doğrula: satıcı videosu AI olabilir ve ürün kareden kareye değişir; 30 video doğrulanmamış mekanizmayla üretilip çöpe gitti. Mekanizma kartı yaz (ne basılır, ürün nereden çıkar).

Kaynak: ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/bilgi/dersler.md (C bölümü 28-42, 4, 70) ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/kurallar.md (URE-01)
