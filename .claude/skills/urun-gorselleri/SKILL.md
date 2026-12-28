---
name: urun-gorselleri
description: Chrome'da ChatGPT ile ürün fotoğrafı, banner arka planı, logo ve favicon üretir, indirir, ölçer; banner başlığını araclar/banner.py ile basar. Ürün fotoğrafı, görsel, banner, logo, favicon istendiğinde ya da mağaza açılışının 6. adımında (alt ajan olarak) kullan.
---

<!-- beyin-koku -->
> **Beyin kökü:** `${CLAUDE_PLUGIN_ROOT}`
> - Yukarıda gerçek bir klasör yolu yazıyorsa Captain eklenti olarak kuruludur: `bilgi/`, `zevk/`, `araclar/`, `politikalar/`, `.claude/skills/` ile başlayan her yolun önüne o yolu ekle ve komutta tırnak içine al (`python3 "<beyin kökü>/araclar/banner.py"`). Okuduğun dosyaların içindeki yollar için de aynısı geçerli.
> - Dolar işaretiyle başlayan değişken adı yazıyorsa Captain klasör olarak kuruludur: yollar beyin klasörüne göredir, olduğu gibi kullan.
> - `musteri/` ve `oneri/` her zaman kullanıcının çalışma klasöründedir; beyin köküne yazma.
> - Windows'ta `python3` yoksa `python` kullan.
> - Eklenti kurulumunda önce `captain` becerisini oku (oturumda bir kez): değişmez kurallar oradadır.
<!-- /beyin-koku -->

# Ürün görselleri

Hedef: mağazada kullanılacak, birbirine ve temaya uyan görsel seti; danışman hiçbir şey seçmeden biter.
Set: 5 ürün fotoğrafı (kare) · 4 banner (16:9) · logo · favicon · `pano.png`. Klasör: `musteri/<marka>/gorsel/`.
Bağlayıcı kurallar: `zevk/urun-foto/KURAL.md`, `zevk/banner/KURAL.md`, `zevk/logo/KURAL.md` (önce oku, `iyi/` ve `kotu/` örneklere bak).

## 0. Girdiler (eksikse kendin çıkar, sorma)
- Yön: `musteri/<marka>/yon.md`. Yoksa önce `zevk/YON.md` ile yaz; yönsüz fotoğraf üretme.
- Pazar (TR / ABD / AB), marka adı, referans ürün fotoğrafı (`musteri/<marka>/girdi/`).
- Referans fotoğraf yoksa ürün sayfasındaki en net fotoğrafı indir ve referans yap; o da yoksa "Referans yok, ürün şeklini doğrulayamadım" yaz ve danışmandan 1 fotoğraf iste.

## 0b. Fotoğraf ön testi (üretmeden önce)
`musteri/<marka>/foto.plan.json` yaz: 5 galeri + 3 sayfa karesi (boş örnek: `python3 araclar/on-test/foto.py --ornek`). `gorunen` alanına yalnız gözle görüleni yaz. Sonra `python3 araclar/on-test/foto.py musteri/<marka>/foto.plan.json`. Betik soruyu ürünü bilmeyen ayrı bir Claude'a kendisi sorar; ayrıca yüzü görünen en az 3 kare arar ve aynı pozun tekrarını sayar. Çıkış 0 olmadan görsel üretme; KALDI olan karenin fikrini değiştir, kelimesini değil. "KÖR SORU" basılırsa soruyu bir alt ajana aynen ver ve cevabını `--cevap` ile gir.

## 1. ChatGPT'yi aç
Chrome'da yeni sekmede `chatgpt.com`. Oturum kapalıysa danışmana: "ChatGPT'ye giriş yap, sonra 'tamam' yaz." Görsel seti için tek sohbet kullan (ürün tutarlılığı); referans fotoğrafı ilk mesajda yükle.

## 2. Ürün fotoğrafları (5 kare, sırası ve adları `zevk/urun-foto/KURAL.md`'de)
Önce `bilgi/40-foto/detayli-istem.md` oku. Mağaza için bir kez `sabit.json` doldur (şablon `araclar/istem-sablon.json`), her kare için küçük `degisken.json` yaz, `python3 araclar/istem.py sabit.json degisken.json` çıktısını yapıştır. Modelli/iç giyim karesi Gemini'de. Hızlı tek kare gerekiyorsa eski kalıp:
```
Photorealistic product photo of the exact product in the reference image: <malzeme, renk, şekil, boyut>. Keep its shape, color, parts and pattern identical.
Scene: <karenin sahnesi>. Light: <yon.md>. Surface: <yon.md>. What this frame proves: <karenin tek cümlelik cevabı, görünür eylemle>.
Camera: <kareye uygun açı ve mesafe>, 50mm, sharp focus on the product. Colors: <yon.md renkleri, kelimeyle>.
Square 1:1. No added text, no logo, no watermark, plain unprinted packaging. Keep the product's own display exactly as in the reference.
```
Kare 5 (`foto-5-beyaz.png`) sahnesi: "pure white seamless studio background, soft natural shadow, product centered filling 75% of the frame".

## 2b. Ürün sayfası kareleri (3 adet: `sayfa-1.png`, `sayfa-2.png`, `sayfa-3.png`)
Satın alma kutusunun altındaki bölümler içindir, galeriye girmez. Aynı yer, ışık ve ürün; 4:5 ya da 16:9. Konusu yon.md'deki ürün sayfası listesinden gelir: 1. şüphenin kanıt anı, alıcının gününde kullanım, elin ürünle yaptığı iş. Galerideki kareyi başka açıdan tekrarlama. Gerçek video varsa birinin yerine o konur.

## 3. Banner arka planları (4 adet)
Prompt kalıbı: kare 2'nin sahnesi + `16:9 wide. Keep the <left|right> third empty and calm (plain wall or soft blur) for text. No text, no letters, no logo.` Sahne ürünün kullanıldığı yer ve o pazarın gerçek hayatı; ışık ve renk yon.md'den. Taraflar: `-1` sol, `-2` sağ.
Arka plan inince başlığı bas: `zevk/banner/KURAL.md` içindeki komut + başlık kuralı. Çıktıyı aç, kontrol listesine göre oku.

## 4. Logo ve favicon
1. Marka adından 3 konsept fikri yaz (her biri: sembol fikri + "addan nasıl türedi" cümlesi + kelime markası tarifi), `zevk/logo/KURAL.md` yasak listesine ve yon.md'ye göre. Yasağa takılanı ChatGPT'ye hiç gönderme.
2. ChatGPT'ye tek mesajda 3 konsepti yan yana iste: `Flat vector logo, three concepts side by side on white, each: <tarif>. Max 2 colors: <hex>. No gradient, no 3D, no shadow, no mockup.` Kaydet: `logo-konseptleri.png`.
3. Kontrol listesinden geçen en iyiyi seç; tek başına, beyaz zeminde, büyük üret: `logo.png`. Koyu zemin sürümü: `logo-koyu.png`.
4. Favicon = logodaki sembolün kendisi, yazısız, kare, kenarda %10 boşluk: `favicon.png`. 32 px'e küçültüp bak; seçilmiyorsa sembolü kalınlaştırarak yeniden üret.

## 5. Her indirmeden sonra
Başlamadan önce bir kez: `bash araclar/indirme-izni.sh --kontrol` (Windows: `indirme-izni.ps1 -Kontrol`). "izin: yok" ise danışmana bir kez sor, evet derse betiği çalıştır ve Chrome'u yeniden aç; yoksa 2-3 görselden sonra Chrome indirmeleri sessizce engeller. İndirme düğmesine gerçek tıklamayla bas, JS ile tetikleme.
1. İndirilen dosyayı `~/Downloads` içinde en yeni dosya olarak bul, klasöre doğru adla taşı.
2. Ölç: `sips -g pixelWidth -g pixelHeight DOSYA` (Windows: PowerShell `Add-Type -AssemblyName System.Drawing; [System.Drawing.Image]::FromFile("DOSYA").Size`).
3. Dosyayı aç, ilgili KURAL.md kontrol listesine bak. Geçmeyeni aynı sohbette düzeltme notuyla yeniden üret ("The product color changed; keep it exactly as reference." gibi). En fazla 3 deneme.

## 6. Bitiş
8 kare inince `python3 araclar/on-test/foto.py musteri/<marka>/foto.plan.json --bitti`: boyut, büyütülmüş dosya, tekrar eden ya da kırpılıp çoğaltılmış kare, üründe değişen parça ve imkânsız ayrıntı ölçülür. Çıkış 0 olmadan mağazaya yükleme; kalan kareyi yeniden üret (kare başına en fazla 3 deneme, sonra "zayıf: <neden>" diye danışmana söyle). Danışmanın kendi çektiği kareye planda `"gercek": true` yaz.
Tüm görselleri tek panoda birleştir (`pano.png`: üstte 5 foto, altında 3 sayfa karesi, ortada 4 banner, altta logo + favicon), danışmana göster. Raporda her dosya: ad · çözünürlük · geçti / zayıf + neden. Banner başlıklarını ve marka renklerini `musteri/<marka>/DURUM.md`'ye yaz; tema bunları kullanır.
