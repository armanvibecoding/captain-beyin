# Shopify kargo ücreti: Pazarlar'dan değiştirilir

Shopify kargoyu 1 Ekim 2026'dan itibaren kademeli olarak Pazarlar'a taşıyor (shopify.dev, 2026-07 sürüm notları). Taşınmış mağazada `deliveryProfileUpdate` hata vermez ama hiçbir şey değiştirmez, `deliveryProfiles` da eski veriyi gösterir. Ölçüldü (22 Aralık 2026, deneme mağazası): profil 0 TL derken panel 116 TL gösterdi; `marketUpdate` ile gerçekten değişti.

1. Oku: `markets(first:10){nodes{id name delivery{shipping{isEnabled optionDefinitions(first:10){nodes{... on DeliveryFlatRateOptionDefinition{id name isActive rateGroups(first:5){nodes{id rate{price{amount currencyCode}}}}}}}}}}}`
2. Yaz: `marketUpdate(id: PAZAR, input:{delivery:{shipping:{optionDefinitionsToUpdate:[{flatRate:{id: SECENEK, rateGroupsToUpdate:[{id: GRUP, rate:{price:{amount:"0", currencyCode: TRY}}}]}}]}}})`
3. 1. sorguyu yeniden çalıştır; yeni fiyatı buradan doğrula.
4. `delivery.shipping` boşsa mağaza taşınmamıştır ya da ayarı üst pazardan alıyordur: Chrome ile Ayarlar > Kargo ve teslimat sayfasını aç, hangi yerde düzenlendiğine bak.
5. İzin yoksa (`write_markets`) aynı işi Chrome ile Pazarlar > ülke > Kargo'dan yap.

Yeni mağazada varsayılan ücretsiz değildir (ölçülen: Standart 116 TL, Hızlı 299 TL). Sayfada "ücretsiz kargo" yazmadan önce bunu düzelt. Hızlı seçeneğin kalıp kalmayacağını danışmana sor.
- Kargo formundaki **Müşteriye bildir** düğmesi yeni mağazada kapalı gelir: ilk siparişte aç, yoksa müşteriye takip linki gitmez.
