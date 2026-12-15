# DNS kaydı yokluğu "alan adı boşta" demek değildir; isim seçmeden önce adresi AÇ - rakip orada olabilir

**İki ayrı kontrol, ikisi de şart:**

1. **Alan adı boşta mı?** `dig +short A|NS <alan>` **registry sorgusu değildir.**
   Kayıt yokluğu yalnız "DNS'e bağlanmamış" demektir; alan adı alınmış ve park
   edilmiş olabilir. Kesin cevap registrar/WHOIS'tedir. Rapora yazarken
   "DNS kaydı yok, registrar'da teyit şart" de — "boşta" deme.

2. **Adreste ne var?** Seçtiğin ismi **aç ve oku.**

**Ölçülen olay (2026-09-12).** E-Rechnung dönüştürücü için `rechnungswandler.de`
seçildi. DNS'te kayıt vardı → açıldı → **birebir aynı ürün** çıktı: PDF→XRechnung/
ZUGFeRD dönüştürücü, günde 5 bedava, Pro 6,99 €/ay · 59 €/yıl, tek kişilik ekip.
Bu, isim sorunu değil **konumlandırma** sorunuydu: fiyat yarışına girilemeyeceği
anlaşıldı, ayrışma kapsama taşındı (stapel, kalıcı stammdaten, prüfprotokoll).

Bulgu inşa **sırasında** çıktı; önce çıksaydı kararlar baştan doğru kurulurdu.

**Sıra:** isim adayı → DNS → **sayfayı aç** → varsa fiyat/kapsamını not et →
sonra konumlandırma ve fiyat kararı. İlgili: `archive/global-generic/feedback_paket_adi_olcum_degildir.md`
