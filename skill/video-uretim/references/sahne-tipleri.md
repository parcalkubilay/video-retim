# sahneler.json

```json
{ "cikti_adi": "video.mp4", "sahneler": [ { "tip": "...", "dur": 5, ... } ] }
```

Her sahnede ortak alanlar: `tip`, `dur` (saniye), isteğe bağlı `giris_karartma: true` (siyahtan açılış), `son_karartma: true` (siyaha kapanış).
Dosya yolları proje klasörüne göre göreli yazılır (`medya/foto1.jpg`).

| tip | Teknik | Alanlar |
|---|---|---|
| `baslik` | T-03 büyük yazı kartı | `kicker`, `satirlar` [metin satırları], `vurgu` [kehribar renk alacak kelimeler], `alt` (kelime kelime yanan alt cümle), `arkaplan` (bulanık arka plan görseli) |
| `kesinti` | T-05 kesinti kartı | `kicker`, `metin` |
| `veri` | T-06 çubuk grafik + sayaç | `kicker`, `baslik`, `satirlar` [{`ad`,`deger`,`birim`}] (en fazla 4), `kazanan` (index, rozet ve renk alır), `kaynak` |
| `liste` | T-02 sırayla açılan maddeler | `baslik`, `maddeler` [{`baslik`,`aciklama`}] (en fazla 4); maddeler süreye eşit yayılır |
| `panel` | T-01 yan panel | `gorsel`, `gorsel_alt`, `yon`, `kicker`, ya `sayi` {`bas`,`son`,`birim`} ya `metin` (+`vurgu`), `alt`, `kaynak` |
| `foto` | Tam ekran fotoğraf, Ken Burns | `gorsel`, `yon`, `etiket` {`ust` (yer/tarih), `alt` (başlık)}, `kaynak` |
| `video` | Arşiv videosu kesiti | `dosya`, `bas` (kaynak videoda başlangıç sn), `parlaklik` (vars. -0.03), `doygunluk` (vars. 0.9) |

`yon`: `zoom-in` (varsayılan), `zoom-out`, `pan-sol`, `pan-sag`.

Süre önerileri: baslik 4–6 · kesinti 3–4 · veri 8–12 · liste 3 sn × madde + 2 · panel 6–10 · foto 4–8 · video 3–8.

Yeni tip eklemek: `motor/index.html` içindeki `TYPES` nesnesine `build(s)` ve `render(r,t,s)` ekle; `references` tablosunu güncelle. Teknik Bankası'na onaylanan her yeni teknik burada bir tip veya bir tipin seçeneği olmalı.

## Dinamik sahneler (v2)

| tip | Ne yapar | Alanlar |
|---|---|---|
| `kinetik` | Kelime grupları sert vuruşlarla ekrana çarpar (punch + sarsıntı + bulanıklıktan netleşme). Seri anlatımın omurgası. | `vuruslar` [{`t`, `metin`, `vurgu`[], `boyut`, `zemin`: `koyu`/`acik` (kehribar zemin), `ikon`, `alt`}], `arkaplan` |
| `harita` | Natural Earth kara verisi üstünde kamera hareketi; nehir/rota çizilerek akar, başında parlayan nokta ve km sayacı. | `kamera` [{`t`, `bbox`:[lon0,lat0,lon1,lat1]}], `nehirler` [{`ad`, `noktalar`[[lon,lat]], `bas`, `sure`, `km`, `sayac`, `sayac_dx/dy`, `sayac_bitis`, `renk`, `kalinlik`, `ad_nokta`, `ad_dx/dy`}], `isaretler` [{`t`, `lon`, `lat`, `metin`, `ikon`, `yon`: sag/sol, `dy`, `bitis`}], `kicker`, `baslik` |
| `yaris` | İki-dört şerit dalgalı çizgi olarak uzar, sayaç başta; kazanan kupa alır, rozet yazısı yaylanarak çıkar. | `kicker`, `baslik`, `satirlar` [{`ad`, `km`, `renk`, `ek_km`, `ek_t`, `ek_etiket`}], `kazanan`, `kazanan_t`, `rozet_metin`, `rozet_t`, `sure`, `kaynak` |
| `ikonlar` | Kartlar sırayla aşağıdan gelir, ikonlar yaylanarak (overshoot) belirir. | `baslik`, `vurgu`, `maddeler` [{`ikon`, `baslik`, `aciklama`}] (en fazla 4), `aralik` |

### Her sahnede kullanılabilen ortak alanlar
- `gecis`: `flas` (beyaz parlama), `punch` (büyükten oturan yakınlaşma), `kaydir` (hızlı yana kayma + bulanıklık), `yok`. Video sahnelerinde yalnızca `flas`.
- `ekler`: zamanlı beliren öğeler, piksel koordinatıyla:
  - `{"t":1.2,"tip":"ikon","ikon":"soru","x":960,"y":300,"boyut":140}`
  - `{"t":1.5,"tip":"etiket","metin":"6.992 km","ikon":"cetvel","x":1200,"y":800,"boyut":60}`
  - `{"t":2,"tip":"ok","x":600,"y":500,"x2":900,"y2":560}` (çizilerek uzayan ok)
  - `{"t":2,"tip":"daire","x":1100,"y":540,"r":120}` (elle çizilmiş gibi daire)
  - `{"t":1,"tip":"sayi","x":200,"y":700,"bas":0,"son":6650,"birim":"km","sure":1.5}`
  - Hepsine `bitis` (kaybolma anı) eklenebilir.
- İkonlar: damla, dag, cetvel, soru, dallar, bayrak, kupa, uydu, dalga, buyutec, unlem, pin, takvim, film, ok, kitap, yildiz, carpi, tik.

### Video sahnesi eklentileri
`etiket` {`ust`,`alt`}, `kaynak`, `ekler` → Chromium'da saydam katman olarak çizilip videonun üstüne bindirilir. `yakinlik` (ör. 1.1: köşe logolarını kırpar), `hiz` (ör. 1.5), `kontrast`. Video sahneleri artık sert kesmeyle başlar/biter; karartma yalnızca `giris_karartma` / `son_karartma` ile.

### Ses efektleri
Render, sahne olaylarından (vuruş, pop, çizgi, geçiş) kodla sentezlenen whoosh/pop/hit/tik efektleri üretir ve seslendirme/müzikle karıştırır (seslendirme varken efektler kısılır). Kapatmak için sahneler.json'a `"efekt_sesi": false`.

### Tempo kuralları (seri anlatım)
- Sahne süresi 2–4 sn; harita/yarış/ikon gibi bilgi sahneleri en fazla 6–7 sn.
- Her 10 sn'de en az bir gerçek görüntü (video tercihen), her sahnede en az bir hareketli öğe.
- Aynı tip art arda gelmez (kinetik hariç, en fazla 2).
