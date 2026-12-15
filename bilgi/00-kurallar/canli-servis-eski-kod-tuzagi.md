# Deploy sonrası canlı servis eski kodla kalabilir

- Health 200 tamamlanma kanıtı değildir: aynı repoyu birden çok uzun yaşayan servis (ör. API + MCP/worker) import edebilir; yalnız birini yeniden başlatmak diğerini eski kodla bırakır.
- Doğrulama sırası: (1) aynı kodu yükleyen TÜM servisleri say, (2) hepsini yeniden başlat, (3) restart zamanını değişen dosyaların mtime'ı ile karşılaştır, (4) kanıtı DAVRANIŞTAN al: değişen alanı canlı uçtan geri oku.
- Yerel hâli: `next start`/dev sunucusu eski süreç portu tutuyorsa curl 200 döner ama yeni derleme ekranda yoktur; süreç adı `next-server` olabilir, `pkill -f 'next start'` eşleşmez. Çözüm `kill -9 $(lsof -ti tcp:<port>)`, sonra yeniden başlat.
- Deploy kanıtı = 'hedef davranış canlı uçta okundu'; test + diff + rollback planı + health + hedef davranış kanıtı sırası.

Kaynak: ~/.claude/projects/-Users-armanmac/memory/feedback_canli_mcp_ayri_servis.md ; ~/.claude/projects/-Users-armanmac/memory/reference_bu_makine_bellek_ve_harness_kapilari.md
