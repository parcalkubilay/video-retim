---
name: video-uretim
description: Senaryodan gerçek arşiv görselleri, seslendirme ve kendi montaj şablonlarımızla MP4 video üretir (Chromium + FFmpeg, bulutta). Video üret, montajla, render et denince kullan.
---

# Video Üretim

Bir senaryoyu veya konuyu, kanalın kendi montaj diliyle (teknik bankasındaki şablonlar) **gerçek arşiv malzemesi + kodla çizilen grafikler** kullanarak 1080p MP4'e çevirir. Her şey bulut oturumunda olur; kullanıcının bilgisayarına hiçbir şey indirilmez. Bitmiş video kullanıcıya dosya olarak gönderilir.

Motor: grafik sahneler `motor/index.html` içinde Chromium'da kare kare çizilir, FFmpeg ile sahne başına MP4 yapılır, sonra birleştirilip ses eklenir. HeyGen, Remotion gibi dış araçlara bağımlılık yoktur.

## Başlamadan önce: eksik kontrolü (her zaman ilk adım)

Kullanıcı eksikleri baştan bilmek istiyor. İşe başlamadan şunları kontrol et ve eksik olanları **tek mesajda** bildir:

1. **Ağ:** `python3 scripts/arsiv_ara.py ara test --proje /tmp/t --adet 1` çalıştır. Hata veren kaynaklar engellidir → `references/kurulum.md`'deki alan adı listesinin ortamın "İzin verilen alan adları" bölümüne eklenmesini iste. (Chat'teki kod ortamı bu ayarı kullanmaz; üretim Claude Code bulut oturumunda yapılmalı.)
2. **Araçlar:** `ffmpeg -version`, `node -e "require('playwright')"`, `python3 -c "import PIL"`. Eksikse `pip install --break-system-packages pillow` / `npm i -g playwright` dene. Harita sahneleri için bir kez `cd motor && npm install` (d3-geo, topojson-client, world-atlas).
3. **Seslendirme:** Bağlı bir ses (TTS) bağlayıcısı var mı? Yoksa video seslendirmesiz olur (yalnızca kodla üretilen geçiş/pop efektleri ve varsa müzik); bunu söyle.
4. **Görsel üretimi (Flow):** Flow bağlayıcısı oturumda görünüyor mu? (ToolSearch ile ara.) Yoksa yalnızca arşiv + kodla çizilen grafiklerle devam edileceğini söyle.
5. **Teknik Bankası:** Claude Docs'taki "Teknik Bankası" dokümanını oku (https://claude.ai/artifact/RcBrdbvkQgR87GhAk6YMSD). Yasaklar'daki teknikleri kullanma.

## İş akışı

1. **Proje klasörü:** GitHub deposu bağlıysa `<depo>/projeler/<kisa-ad>/`, değilse geçici bir klasör oluştur. İçinde: `sahneler.json`, `medya/`, isteğe bağlı `ses.mp3` (seslendirme) ve `muzik.mp3`.
2. **Senaryo → sahne listesi:** Kullanıcı **seri, akıcı anlatım** istiyor: sahneler 2–4 sn (bilgi sahneleri en fazla 6–7 sn), her sahnede en az bir hareketli öğe. Tipleri `references/sahne-tipleri.md`'den seç; `kinetik`, `harita`, `yaris`, `ikonlar` ve `ekler` (beliren ikon/ok/daire/etiket) + `gecis` (flas/punch/kaydir) temel araçlardır. Uzun Ken Burns fotoğraf sahnelerinden kaçın. Her 10 sn'de en az bir gerçek görüntü (tercihen kısa video klip).
   - Seslendirme varsa sahne süreleri seslendirmenin zamanlamasına göre ayarlanır (cümle başları sahne başı olur).
3. **Medya bul:** Her görsel ihtiyacı için `scripts/arsiv_ara.py ara "<İngilizce sorgu>" --proje <dir> [--tur video]`. Ardından **kolaj görselini mutlaka aç ve bak** (Read). Doğru kişi, yer, dönem mi? Kalitesi yeterli mi? Yanlış eşleşme belgeselde ciddi hatadır.
   - Seçimi `arsiv_ara.py indir <etiket> <no> --proje <dir> --ad <isim>` ile indir. Lisansı `kontrol` veya `dikkat` olanları kullanıcıya sormadan indirme.
   - Wikimedia sık sık 429 verir: betik bekleyip yeniden dener, fotoğrafları 1920/3840 px küçük boyuttan, videoları hazır kopyalardan (transcoded) indirir. Elle döngüyle zorlama.
   - Arşivde karşılığı olmayan sahneler için Flow ile görsel/kısa video üretilebilir. Tarihî bir şeyi canlandıran her yapay zekâ görselinin ekranında "Canlandırma" etiketi olmalı (`ekler` ile etiket); gerçek fotoğraf gibi sunulmaz. Kaynakçaya "Yapay zekâ ile üretildi (Flow)" diye girer. Gerçek arşiv malzemesi her zaman önceliklidir.
4. **Önizleme:** Her sahnenin en kalabalık anından kare al: `node motor/render.js onizleme <dir> <no> <sn> <sn>` (video sahnelerinde üst katmanla birlikte). Karelere bak; taşan yazı, okunmayan metin, yanlış görsel varsa düzelt. Tam render'dan önce bu adım atlanmaz.
5. **Render:** `node motor/render.js render <dir>`. Uzun videolarda (5 dk+) arka planda çalıştır. Hız: 1 dk video ≈ 3 dk render. Tek sahne düzeltmesi: `render <dir> <no>`, yalnızca o sahne yeniden üretilir.
6. **Kontrol:** Bitmiş videodan 9–16 kare kolajı çıkar ve bak (ffmpeg `select` + `tile`). Ses seviyesini `volumedetect` ile kontrol et.
7. **Teslim:** Videoyu SendUserFile ile gönder (kullanıcıya kartı tıklayarak açacağını söyle). `cikti/aciklama-kaynakca.txt` içeriğini YouTube açıklaması için ver. Proje dosyalarını (sahneler.json, kaynakca.json, medya/) GitHub deposuna kaydet; bitmiş MP4'ler depoya girmez (.gitignore).

## Kurallar

- **Lisans:** Ticari kanal için yalnızca kamu malı, CC0, CC BY, Pexels ve Pixabay lisansları. NC ve ND otomatik elenir. BY-SA kullanıcı onayı olmadan kullanılmaz. Her kullanılan dosya kaynakçaya girer.
- **Content ID:** Kamu malı arşiv videoları bile hak talebi alabilir; kullanıcıya bunu hatırlat.
- **Ses:** Claude sesi duyamaz. Seviyeyi ölç, ama ses kalitesinin son kontrolünü kullanıcıya bırak ve bunu söyle.
- **Renk ve font:** Varsayılan palet koyu lacivert-siyah zemin + kehribar vurgu (#E8A33D), font Inter. Kanal brief'i başka bir palet söylüyorsa `motor/index.html` içindeki `:root` değişkenlerini değiştir.
- **Kopyalama yok:** Başka kanalların logo, karakter veya birebir şablonları kullanılmaz.

## Dosyalar

- `motor/index.html`: sahne tipleri (baslik, kesinti, veri, liste, panel, foto, kinetik, harita, yaris, ikonlar) + ekler katmanı + geçişler + efektler (grain, vinyet, Ken Burns)
- `motor/render.js`: önizleme, render, harita geometrisi (Natural Earth), video kesme + saydam üst katman, ses efekti sentezi, ses karıştırma (müzik seslendirmenin altında otomatik kısılır), kaynakça
- `scripts/arsiv_ara.py`: Wikimedia, LOC, NASA, Internet Archive, Pexels, Pixabay araması + lisans filtresi + indirme
- `references/sahne-tipleri.md`: sahneler.json alanları
- `references/kurulum.md`: ağ izinleri ve anahtarlar
- `ornek/demo/`: tüm tipleri içeren, yer tutucu medyalı deneme projesi (`node motor/render.js render ornek/demo`)
