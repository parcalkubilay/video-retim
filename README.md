# Video Üretim

YouTube belgesel kanalı için video üretim hattı: gerçek arşiv görüntüleri + kodla çizilen hareketli grafikler → 1080p MP4. Claude Code bulut oturumunda çalışır.

## İçerik

- `skill/video-uretim/` — `video-uretim` skill'inin güncel sürümü (motor, arşiv arama betiği, sahne tipleri belgesi).
- `projeler/<ad>/` — her videonun `sahneler.json` dosyası, kaynakçası ve kullanılan medya. Bitmiş MP4'ler depoya girmez.

## Hızlı başlangıç

```bash
cd skill/video-uretim/motor && npm install
```

```bash
node skill/video-uretim/motor/render.js render projeler/en-uzun-nehir
```

Sahne tipleri ve alanlar: `skill/video-uretim/references/sahne-tipleri.md`.

## Projeler

| Proje | Süre | Not |
|---|---|---|
| `en-uzun-nehir` | 75 sn | Nil mi Amazon mu? Test videosu (v2: hızlı kurgu, harita, yarış, ikonlar). `sahneler_v1.json` ilk, durağan sürüm. |
