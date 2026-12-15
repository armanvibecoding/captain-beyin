# dogallastirma

[
 {
  "adim": "Replik kısa, plan başına tek konuşmacı",
  "nasil": "Veo'da 8 sn klipte ≤12-14 kelime Türkçe; diyalog = her replik ayrı plan, kurguda birleştir. Uzun replik acele/robotik/kesik çıkar.",
  "kanit": [
   "https://magichour.ai/blog/how-to-prompt-for-speaking-in-veo-3",
   "https://deepmind.google/models/veo/prompt-guide/"
  ]
 },
 {
  "adim": "Teslimat notu yaz (ton, hız, ses düzeyi, duygu + küçük eylem)",
  "nasil": "'says with quiet pride while folding a towel', 'hesitant, short pauses'. Eylemsiz düz replik = düz okuma.",
  "kanit": [
   "https://magichour.ai/blog/how-to-prompt-for-speaking-in-veo-3",
   "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1"
  ]
 },
 {
  "adim": "Sesi ayrı satırda tanımla, efekt sayısını sınırla",
  "nasil": "'Audio:' / 'Ambience:' satırları; sessiz replik altında birden çok yüksek efekt isteme. Konuşmayı maskeleyen ses dikkat düşürür (Veritonic -%7).",
  "kanit": [
   "https://deepmind.google/models/veo/prompt-guide/",
   "https://podnews.net/press-release/veritonic-audio-attention-report"
  ]
 },
 {
  "adim": "Altyazıyı engelle",
  "nasil": "Prompt'a 'no subtitles, no captions, no on-screen text'; diyaloglu sahnelerin bir kısmında anlamsız altyazı çıkıyor (MIT TR), yine çıkarsa yeniden üret ya da kırp.",
  "kanit": [
   "https://www.technologyreview.com/2025/07/15/1120156/googles-generative-video-model-veo-3-has-a-subtitles-problem/amp/"
  ]
 },
 {
  "adim": "Kısa, düzensiz duraklamalar",
  "nasil": "Cümle içinde 150-500 ms 1-2 duraklama; eşit aralıklı duraklama/nefes yapay duyulur. Kusursuz akıcılık ikna etmiyor (Benki).",
  "kanit": [
   "https://news.umich.edu/persuasive-speech-the-way-we-um-talk-sways-our-listeners",
   "https://podcastle.ai/blog/how-to-tell-if-audio-is-ai-generated"
  ]
 },
 {
  "adim": "Ölçülü dolgu sesleri ('ee', 'hı', yarım gülüş)",
  "nasil": "Cümle başına en fazla 1; yalnız itiraf/samimi sahnede. Dolgu spontanlığı artırır ama anlaşılırlığı biraz düşürür; yanlış yerleşim doğallığı bozar.",
  "kanit": [
   "https://arxiv.org/html/2412.12710v1",
   "https://arxiv.org/pdf/2210.09815",
   "https://www.cstr.ed.ac.uk/downloads/publications/2016/Dall_Tomalin_Wester_SSW2016.pdf"
  ]
 },
 {
  "adim": "ElevenLabs v3/v4 etiketleri ve noktalama",
  "nasil": "v3/v4'te <break> yok: '…' ve tire ile duraklama; [sighs] [exhales] [whispers] [laughs] [curious] [excited] etiketleri; speed 0,7-1,2 (aşırı değer kaliteyi bozar); çok kuşak üret, en iyisini seç. Eski modellerde <break time='0.4s'/> (≤3 sn, fazla kullanım kararsızlık).",
  "kanit": [
   "https://elevenlabs.io/docs/best-practices/prompting/eleven-v3",
   "https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-can-i-add-pauses"
  ]
 },
 {
  "adim": "Örtüşme / söz kesme",
  "nasil": "ElevenLabs: Speaker 1/2 etiketleri, kesilen satır em-dash ile biter, '[interrupting]'. Kurguda ikinci ses 150-250 ms erken (bizim varsayım; whisper zamanlarıyla ayarla). Çift kanallı örtüşmeli TTS doğallıkta üstün bulundu.",
  "kanit": [
   "https://elevenlabs.io/docs/best-practices/prompting/eleven-v3",
   "https://arxiv.org/pdf/2609.07200"
  ]
 },
 {
  "adim": "Ortak oda tonu",
  "nasil": "TTS/ayrı kayıt sesi Veo sahnesine oturtulacaksa sahnenin kendi ortam sesini altına koy (-40…-60 dB aralığı kaynaklarda; kulakla). Sentetik beyaz gürültü değil gerçek ortam (proje kuralı: yapay gürültü yok). Dijital sıfır sessizlik bırakma.",
  "kanit": [
   "https://dev.to/ezinne_anne/why-your-ai-voiceovers-sounds-robotic-and-how-to-fix-them-4ga3",
   "https://www.lilachbullock.com/what-makes-ai-videos-sound-weird-how-to-fix-it/"
  ]
 },
 {
  "adim": "Tempo varyasyonu",
  "nasil": "Kanca hızlı (≈3,5-4 kelime/sn), açıklama yavaş (≈2,5-3), CTA orta. Kurguda atempo yalnız 0,9-1,1 arası; daha fazlası robotik.",
  "kanit": [
   "https://ads.tiktok.com/business/ja/blog/vidmobs-data-driven-insights-to-supercharge-ad-creative-on-tiktok",
   "https://news.umich.edu/persuasive-speech-the-way-we-um-talk-sways-our-listeners",
   "https://link.springer.com/article/10.1007/s10919-024-00477-6"
  ]
 },
 {
  "adim": "Gülümseyerek konuşma notu",
  "nasil": "'speaks while smiling' — gülümseme sesten duyulur, sıcaklık katar; içerik hüzünlüyse ekleme (uyumsuzluk anlamayı yavaşlatır).",
  "kanit": [
   "https://researchportal.port.ac.uk/en/publications/the-vocal-communication-of-different-kinds-of-smile/",
   "https://insula.sissa.it/sites/default/files/Quen%C3%A8_etal_2012.pdf"
  ]
 },
 {
  "adim": "Kritik satırlar için insan sesi",
  "nasil": "CTA ve marka adı mümkünse insan kaydı; insan sesi güvende %23 önde, 'AI ses' algısı güveni %27 düşürüyor (ikincil kaynak; WPP eşitlik buldu -> A/B).",
  "kanit": [
   "https://www.contentgrip.com/studio-resonate-ai-voice-study/",
   "https://www.wppmedia.com/news/ai-voices-audio-ads",
   "https://arno.uvt.nl/show.cgi?fid=183349"
  ]
 },
 {
  "adim": "Türkçe dudak senkronu yedeği",
  "nasil": "Veo Türkçe senkron/aksan bağımsız test yok; forumda İngilizce dışı aksan şikâyeti var. Senkron bozuksa omuz üstü/sırttan çekim + ayrı ses.",
  "kanit": [
   "https://discuss.ai.google.dev/t/lip-sync-in-google-flow/179960"
  ]
 },
 {
  "adim": "QC: döküm + seviye + kesinti ölçümü",
  "nasil": "Dökümü senaryo ile karşılaştır; ebur128 ile -15 LUFS / tepe ≤ -1 dBFS, silencedetect ile kesinti yok (zevk/ses/KURAL.md).",
  "kanit": [
   "https://magichour.ai/blog/how-to-prompt-for-speaking-in-veo-3"
  ]
 }
]