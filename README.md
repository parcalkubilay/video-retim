# Video Üretim

Nişten bağımsız YouTube video üretim hattı: kanal profili (tema, ses, tempo) + ElevenLabs seslendirme ve görsel üretimi + kamu malı arşiv görüntüleri + kodla çizilen hareketli grafikler → 1080p MP4. Claude Code bulut oturumunda çalışır.

## İçerik

- `skill/video-uretim/`: skill'in güncel sürümü (motor, arşiv arama betiği, belgeler, şablonlar).
- `kanallar/<kanal>/kanal.json`: kanalın kimliği (renkler, yazı tipi, ses, tempo, efekt seviyesi, kanala özel sahneler).
- `kanallar/<kanal>/projeler/<video>/`: her videonun `sahneler.json`, kaynakça ve medyası. Yalnızca onaylanan videolar kaydedilir; MP4'ler depoya girmez.

## Hızlı başlangıç

```bash
cp skill/video-uretim/ornek/kanal.json kanallar/<kanal>/kanal.json
```

```bash
node skill/video-uretim/motor/render.js render kanallar/<kanal>/projeler/<video>
```

Ayrıntılar: `skill/video-uretim/SKILL.md`.
