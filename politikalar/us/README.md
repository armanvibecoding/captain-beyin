# us politikaları

`refund-policy.html`, `shipping-policy.html`, `terms-of-service.html`. Gizlilik politikasını Shopify kendisi üretir; mağazada duruyorsa dokunma.

1. Yer tutucuları doldur: {{MARKA}} {{AD_SOYAD}} {{ADRES}} {{TELEFON}} {{EPOSTA}} {{IADE_GUN}} {{IADE_KARGO}} {{KARGO_UCRETI}} {{HAZIRLIK}} {{TESLIM_SURESI}}.
2. İade kargosunu kimin ödediğini danışmana sor; `{{IADE_KARGO}}` yerine onun cevabını tam cümle yaz. "Size yardımcı oluruz" gibi belirsiz cümle alıcıyı kaçırır. `{{IADE_GUN}}` en az 30 (ABD alışkanlığı).
3. Mağazaya yaz: Ayarlar > Politikalar (MCP ile `shopPolicyUpdate`; yetki yoksa Chrome). Danışman metni görmeden yazma.
4. `/policies/refund-policy`, `/policies/shipping-policy`, `/policies/terms-of-service` açılıyor mu bak. Ürün sayfasındaki ve sorulardaki süreler bu metinlerle aynı olsun.
