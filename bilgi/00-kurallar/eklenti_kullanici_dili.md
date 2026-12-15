---
name: feedback-eklenti-kullanici-dili
description: viral-urun-ekibi kullanıcıya etiket (SAT/KALDI) değil açıklama yazar; her ürün için neden güçlü + Google'da daha önce viral mı zorunlu
metadata:
  type: feedback
---
Kurucu 2026-11-26: ürün avında "SAT" gibi etiketle konuşmak hoşuna gitmedi; ton düzelsin, ürünün neden güçlü olduğu kısaca açıklansın ve ürünün daha önce viral olup olmadığına Google'dan KESİN bakılsın.

**Why:** danışan etiketi değil gerekçeyi görmek istiyor; viral olmuş ürün zaten yanmış demek, Google bakmadan "öne çıktı" demek güvenilmez.
**How to apply:** kanıt dosyasında `Neden güçlü:` + `Google viral: yok|aile|var` satırları zorunlu (`ortak/kanit_kart.py`); biri yoksa ürün kullanıcıya gitmez, `var` = elenir, ELE ise `Neden elendi:`. Tüm becerilerde dil `ortak/kullanici-dili.md`, taslak kontrolü `ortak/mesaj_kontrol.py`. Bkz. [[project_viral_urun_ekibi_paketi]], [[feedback_eklenti_ajan_kurulu_kopya]].
