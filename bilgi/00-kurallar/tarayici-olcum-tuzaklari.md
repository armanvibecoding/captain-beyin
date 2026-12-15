# Chrome eklentisi / tarayıcı otomasyonu ölçüm tuzakları

- Enjekte edilen ölçüm ölçtüğü şeyi değiştirir: bir davranışı 'bozuk' ilan etmeden önce aynı ölçümü ARACI DEĞİŞTİREREK tekrarla.
- `window.scrollTo` sayfanın kendi scroll olayını/IntersectionObserver'ı tetiklemez; gerçek kaydırma için tarayıcı aracının `scroll` eylemini kullan.
- `javascript_tool` izole dünyada çalışır: DOM ortak, JS bağlamı ayrı. Bir `window.__x` yazıp sonra aynı araçla okuyamazsın; Stripe gibi gömülü formları oradan mount etmek/tıklatmak 0 piksel verebilir.
- Sayfa bağlamı gerektiren ölçümde nonce'lu `<script>` elemanı enjekte et (nonce `script.nonce` özelliğinden alınır, `getAttribute('nonce')` boş döner); akışı ORADAN başlat, sonucu DOM'a (`textContent`/`data-*`) yaz ve araçla oku.
- `display:block !important` enjeksiyonu grid/flex tabanlı teknikleri öldürür; gizlemeyi geri alırken id seçicisi kullan, display değerini ezme.
- Arka plandaki Chrome penceresi bazı panelleri (ör. Google Ads) hiç çizmez; sekmeyi öne almak için pencerede ilgili sekmeyi etkin yap ve pencereyi öne getir, yalnız `activate` yetmez (visibilityState hidden kalır).
- Eklenti her yeni sekme grubunu arka planda yeni pencerede açabilir: açık grubu kapatma, kullanıcıdan pencereyi öne almasını iste.
- Tarayıcı ~10 indirmeden sonra o siteden otomatik indirmeyi sessizce engelleyebilir; indirmeyi bir sonraki adıma geçmeden diskte (ls -lt) ölç, sitenin 'indirildi' bildirimi kanıt değildir.
- Yerel dosya seçici penceresi eklentiye görünmez; çözüm: sayfa bağlamına `HTMLInputElement.prototype.click` kancası koyup file input'u DOM'da görünür bırakmak ve `file_upload` (≤10 MB; ffmpeg ile 720p'ye sıkıştır).

Kaynak: ~/.claude/projects/-Users-armanmac/memory/reference_chrome_eklentisi_olcum_tuzaklari.md ; ~/.claude/projects/-Users-armanmac/memory/project_dermana.md (tarayıcı ipuçları) ; ~/.claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/ortak/bilgi/dersler.md (madde 54-57)
