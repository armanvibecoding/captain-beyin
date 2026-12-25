# Mağazanın yönü: tasarımdan, fotoğraftan ve metinden önce

Hazır niş paleti, hazır font ve hazır bölüm sırası yok. Bir mutfak ürünü otomatik olarak krem, limon ve keten demek değildir; o reçete aynı mağazayı tekrar tekrar üretti.
Çıktı `musteri/<marka>/yon.md`, en fazla 1 sayfa. Fotoğraf, banner, logo, tema ve metin yalnız bu dosyadan beslenir.

## 1. Şüphe
Alıcı kim, ürünü nerede kullanıyor, bugün onun yerine ne yapıyor? Almasını durduran 3 şüpheyi önem sırasıyla yaz. Kaynak rakip yorumları, video yorumları ve ürün sayfası soruları; bulamadığını "tahmin" diye işaretle.

## 2. Kanıt
Her şüphenin yanına onu gözle gideren tek görüntüyü ya da tek rakamı yaz.
Örnek (ısıtmalı yemek kabı): "Gerçekten ısıtıyor mu?" → açık kapta buhar ve ekranda derece; "Ne kadar sürer?" → dakika.
- Rakam ürünün belgesinden ya da tedarikçiden gelir. Yoksa `eksik: <soru>` yaz, danışmandan iste, sayfaya uydurma.
- Yapay görüntü bir özelliği kanıtlamaz, yalnız anlatır. Gerçek video ya da fotoğraf varsa o kullanılır.
- 1. şüphenin kanıtı ilk ekrandadır. Başlık ürünün ne yaptığını tek okumada söyler; güzel ama ne satıldığını anlatmayan söz olmaz.
- Fiyatı savun: alıcının gerçekten arasında kaldığı seçenekle kıyasla (ısıtmalı kapta sıradan kap değil, fişli ucuz model). Kolay rakip seçmek ikna etmez.
- Kanıt karesi telefonda ekran genişliğinde görünür; küçük resme sıkışan kare kanıt değildir.

## 3. Örneklere bak
`zevk/site/iyi/ORNEKLER.md` içinden 2 site seç, ayrıca aynı ürünü satan en güçlü 2 rakibi bul. `python3 araclar/ornek-cek.py <adres> …` ile görüntülerini al, AÇ ve bak. Her biri için: AL (hangi karar, neden işe yarıyor) ve ALMA. Görünüşü değil, kararı al.

## 4. Görünüş
- Renk: ürünün kendi renginden ve kullanıldığı yerden çıkar; 4-5 hex ve her birinin nereden geldiği. İlk ekranın zemini bir karardır: açık gri, kırık beyaz ve krem, karar verilmeyince gelen zemindir. Seçersen bu ürünün fotoğrafının neden onu istediğini yaz; yazamıyorsan rengi üründen al ya da fotoğrafı tam ekran kullan.
- Font: temadaki listeden, markanın sesine göre 1-2 aile. Türkçe satışta ı, İ, ğ, ş sınanır.
- Fotoğraf dünyası: tek yer, tek ışık; alıcının ürünü gerçekten kullandığı yer.
- Akılda kalan TEK şey: sayfayı kapatan kişi neyi hatırlayacak?
- Bölümler: ana sayfa ve ürün sayfası için iki ayrı liste; her satır "bölüm → giderdiği şüphe → kanıtı" (sayılar `zevk/site/KURAL.md`). Şüphe gidermeyen bölüm yazılmaz.
- Kalıp iskelete düşme: "üç adım + karşılaştırma tablosu + kutu içeriği + iki sütun soru" dizisi her mağazada aynı çıkıyor. Bir sayfada en çok ikisi bulunur; ana sayfadan çıkanı ürün sayfasına yığma. En az bir bölümün biçimi yalnız bu ürüne ait olsun (ör. günün saatleri, gerçek boyda ölçü, tek ekranı kaplayan kanıt).
- Satın alma düğmesi ilk ekranda, sayfanın ortasında ve sonunda bulunur. Sondaki düğme "sorular + genel çağrı bandı" değil, açılıştaki fikrin sonucunu gösteren bu ürüne ait bir sahnedir.

## 5. İki sınama
1. Marka adını sil, aynı nişten başka bir ürün koy. Yön hâlâ uyuyorsa geneldir: 4'ü yeniden yaz. Bunu `araclar/on-test/tasarim.py` ayrı bir Claude'a sorarak ölçer.
2. `musteri/*/yon.md` ve `zevk/site/kotu/` ile karşılaştır. Zemin, font ve sahne üçlüsü aynıysa değiştir. Krem zemin + serif başlık + kiremit/koyu yeşil, yapay zekânın kendiliğinden kaydığı kılıktır; danışman istemediyse seçme.

## 6. Kör kapı (yayın önizlemesinden önce)
Kendi işini kendin yargılama. `musteri/<marka>/ekran/` içine telefon görünümünde 4 görüntü koy: bizim ana sayfa ve ürün sayfası, en güçlü rakibin ana sayfası ve ürün sayfası. Rakibin açılır penceresini kapat, sonra çek. `python3 araclar/on-test/tasarim.py musteri/<marka>/tasarim.plan.json --bitti` ikisini hangisinin bizim olduğunu söylemeden ayrı bir Claude'a gösterir.
- Rakip seçilirse yazdığı 3 nedeni düzelt, görüntüleri yeniden al, bir kez daha koş. İkinci turda da olmadıysa sonucu olduğu gibi danışmana göster.
- `magaza-denetim.py` yalnız hatayı yakalar. "Denetim geçti" iyi site demek değildir.
