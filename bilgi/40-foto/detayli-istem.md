# Detaylı istem (JSON) — her görselde (kurucu kararı 2026-12-20)

Kaynak: kurucu örneği (Nano Banana + uzun JSON istem) + 45 kaynaklı araştırma. İlk ölçüm: Gemini'de iç giyimli modelli kare geçti, gerçekçilik yüksek (n=1).

## Neden işe yarıyor (kanıt düzeyi dürüstçe)
- JSON'un düz metinden "daha akıllı" olduğuna kanıt YOK; Google rehberi anlatı paragrafı öneriyor.
- Asıl kazanç VERİMLİLİK: sabit blok bir kez yazılır, her görselde aynen girer → set tek düzen kalır, 20 görsel = 1 sabit + 20 küçük değişken.
- Gerçekçiliği yapan şey ayrıntı: kamera/lens/flaş, ışık kaynağı, somut cilt dokusu, kumaş gerilmesi, net arka plan.

## Kurallar
1. Mağaza başına TEK `sabit.json` (marka paleti, model kimliği, mekân, ışık, kamera, kaçın listesi). Değiştirme; değişirse tüm set yeniden.
2. Görsel başına küçük `degisken.json` (ürün, referans etiketi, korunacaklar, poz, kadraj, oran).
3. Birleştir: `python3 araclar/istem.py sabit.json degisken.json` → yapıştırılacak metin (JSON + aynı içerikte düz paragraf). Elle uzun istem yazma.
4. Olumlu yaz: "no airbrushing" değil "visible pores, natural skin texture". Kaçın listesi en sonda, en fazla 5 madde.
5. Ürün sadakati: referans görseli rolüyle etiketle ("image 2: product front") + "keep exact color, pattern, strap placement" cümlesi. Çıktıyı %100 yakınlaştırıp referansla kıyasla (en iyi modeller bile ürünü sık bozar).
6. Aynı model yüzü: önce bir "yüz kartı" üret, sonraki tüm karelerde image 1 olarak ver.
7. Banner/kart: görselde yazı YOK; masaüstü 16:9 ve mobil 4:5 ayrı üretilir; kadrajda yazı için boş alan tarif edilir. Yazı HTML ile basılır.
8. Önce 1 test karesi → onay → toplu. Yeni mağazada bir kez JSON ve düz paragraf yan yana dene, iyi olanla devam.
9. Araç: iç giyim/mayo → Gemini (ChatGPT reddediyor). Ret olursa ret metnini kaydet, aynı istemi 2. kez deneme; sabahlık/kat ekleyerek bir kez dene.
10. Çözünürlük: indirince ölç. Gemini uygulaması planlı 2K, plansız 1K verir; 4K yalnız API (yaklaşık 0,11 $/görsel) ya da yükseltici. Site için 2K yeterli.
