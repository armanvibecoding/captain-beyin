# Keyword hacmi geo+dil belirtilmeden okunursa 50-100x şişer (teklif var hacim yoksa rakam başka hedeflemeden); talep testinin eşiği havuz×pay×TO'dan türetilir, ulaşılamaz eşik ölçümsüz kalır

Keyword verisi **her zaman açık geo + açık dil** ile ölçülür. Belirtilmezse
tüm dil bölgesinin toplamı okunur ve tek ülkelik plan çöker.

**Ölçülen olay (2026-09-12).** Bir tur raporu İspanya için şunları yazmıştı:
`software control parental` 1.000–10.000/ay, `control parental router`
1.000–10.000/ay, teklif $1,36–5,10. Google Ads API'den geo=ES + dil=1003
(İspanyolca) ile ölçünce: **20/ay, 20/ay** ve teklif alanı **null**. Sapma
50–100×. Aynı raporun jenerik kelimeleri (`control parental` 9.900/ay) doğruydu —
yani rapor tamamen yanlış değildi, **dar kelimelerde hedefleme kaymıştı**
(muhtemelen MX dahil tüm İspanyolca).

**İki kesin işaret:**
1. **Google teklif vermiyorsa (null) hacim çok incedir.** Raporunda o kelime için
   somut bir teklif bandı varsa, o rakam **başka bir hedeflemeden** gelmiştir.
2. Jenerik kelime tutup dar kelime tutmuyorsa, sorun veride değil **hedeflemededir**.

**Nasıl yapılır:** `mcp__google-ads__get_google_ads_keyword_ideas` ile
`country_codes` + `language` ver. Teklif hesap para biriminde döner (TRY) —
kuru al ve çevirdiğini söyle, yoksa "$" sanılır.

**Why:** Dar kelimelerdeki hacim, ürün kararının taşıyıcısıydı. Ölçmeden kabul
edilseydi, talebi olmayan bir dikeye 4–8 hafta inşa harcanacaktı.

**How to apply:** Başkasının (veya kendi önceki turunun) hacim tablosunu
kullanmadan önce **2–3 dar kelimeyi kendin ölç**. Tutmuyorsa tablonun tamamını
şüpheli say.

## Ulaşılamaz eşik ölçmez (2026-09-12, aynı iş: reklam talep testi kurma)

Bir talep testinin eşiği, o testin bütçesi ve envanteriyle **ulaşılabilir** olmalı. Değilse test geçmez de kalmaz — **hiç veri üretmez**, ve sonuç yanlış nedenle "kategori ölü" diye okunur.

**Ölçülen olay.** Önerilen test: 4 exact kelime, 150–200 $, eşik "≥15 e-posta ve tık→e-posta ≥%8". Kelimelerin İspanya'daki gerçek hacmi toplam ~50 arama/ay. %100 gösterim payı + %10 TO ≈ 5 tık/ay → 15 e-posta için ~190 tık → ~38 ay. $2 TBM ile aylık harcama ~10 $; bütçe hiç harcanmazdı. Kısıt para değil **envanterdi**.

**Eşiği şu zincirden türet ve rapora açıkça yaz:**
```
uygun arama havuzu × gösterim payı × TO = beklenen tık
beklenen tık × hedef dönüşüm = eşik
```

**Why:** Ulaşılamaz eşik negatif sonucu sahte-kesinleştirir ("denedik olmadı", oysa ölçüm hiç gerçekleşmedi). Kategoriyi yanlış nedenle kapatmak hiç test etmemekten pahalıdır.
**How to apply:** Reklam/talep testi önermeden önce havuz × pay × TO hesabını yap. Eşik beklenen tıkın üstündeyse kelime kümesini genişlet ya da eşiği indir — **sessizce koşma**.
