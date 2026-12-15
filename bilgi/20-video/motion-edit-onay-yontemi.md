# Edit/motion işinde onay yöntemi

- Edit işi (zoom, altyazı, grafik, kurgu stili) Sonnet'e bırakılmaz; önce üst model araştırma + teşhis, stili ana ajan seçer, uygulama üst modelle.
- Motion-graphics işinde önce kurucuya beğendiği 1 referans video seçtirilir; ilk 5 sn'lik örnekle onay alınır, tam render sonra.
- PIL/ffmpeg ile üretilmiş kinetik yazı kalitesi kurucu çıtasının altında kaldı (3 deneme reddedildi); hareketli yazı için HyperFrames/registry bileşenleri kullan.
- ffmpeg zoompan titreme yapabilir; zoom öncesi alt-piksel doğruluğunu ölç.
- Zaten tasarlanmış ekran kaydına üst katman eklemek ucuz durur; kurucu ilk 3 sn 'olay ne' diye anlayamıyorsa ağır kusur sayılır.

Kaynak: ~/.claude/projects/-Users-armanmac/memory/feedback_edit_isi_sonnete_verme.md ; ~/.claude/projects/-Users-armanmac/memory/feedback_motion_grafik_olcek_derinlik.md
