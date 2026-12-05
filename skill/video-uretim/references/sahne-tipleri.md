# sahneler.json

```json
{ "cikti_adi": "video.mp4", "sahneler": [ { "tip": "...", "dur": 3, ... } ] }
```

Dosya yolları proje klasörüne göre göreli yazılır (`medya/foto1.jpg`). Renkler ve yazı tipi kanal profilinden (`kanal.json` → `tema`) gelir; sahnelerde renk kodu yazma, gerekirse `var(--acc)` gibi değişkenleri kullan.

## Ortak alanlar (her sahne)

- `tip`, `dur` (saniye)
- `gecis`: `yok` (sert kesme, varsayılan), `flas` (beyaz parlama), `punch` (büyükten oturan yakınlaşma), `kaydir` (hızlı yana kayma). Video sahnelerinde yalnızca `flas`. Geçişi anlam değişiminde kullan; her sahneye koyma.
- `giris_karartma` / `son_karartma`: siyahtan açılış / siyaha kapanış (yalnızca video başı ve sonu için).
- `ekler`: zamanlı beliren öğeler (piksel koordinatı, 1920×1080):
  - `{"t":1.2,"tip":"ikon","ikon":"soru","x":960,"y":300,"boyut":140}`
  - `{"t":1.5,"tip":"etiket","metin":"Kısa bilgi","ikon":"unlem","x":1200,"y":800,"boyut":60}`
  - `{"t":2,"tip":"ok","x":600,"y":500,"x2":900,"y2":560}`: çizilerek uzayan ok
  - `{"t":2,"tip":"daire","x":1100,"y":540,"r":120}`: elle çizilmiş gibi daire
  - `{"t":1,"tip":"sayi","x":200,"y":700,"bas":0,"son":1500,"birim":"","sure":1.5}`
  - Hepsine `bitis` (kaybolma anı) eklenebilir. Efekt sesi istenirse `"ses": true` (pop) ya da `"ses": "hit"`. Varsayılan: sessiz.
- İkonlar: damla, dag, cetvel, soru, dallar, bayrak, kupa, uydu, dalga, buyutec, unlem, pin, takvim, film, ok, kitap, yildiz, carpi, tik. Kanala yeni ikon gerekirse `motor/index.html` → `ICON` nesnesine 100×100 SVG yolu olarak eklenir.

## Temel sahne tipleri

| tip | Ne yapar | Alanlar |
|---|---|---|
| `kinetik` | Kelime grupları sırayla ekrana çarpar (büyükten oturma + hafif sarsıntı). Anlatımın vurgulu cümleleri için. | `vuruslar` [{`t`, `metin`, `vurgu`[], `boyut`, `zemin`: `koyu`/`acik` (vurgu rengi zemin), `ikon`, `alt`, `ses`}], `arkaplan` |
| `foto` | Tam ekran görsel, yavaş kamera hareketi, alt etiket | `gorsel`, `yon`, `etiket` {`ust`, `alt`}, `kaynak` |
| `video` | Video kesiti; üstüne etiket/ekler bindirilebilir | `dosya`, `bas`, `etiket`, `kaynak`, `ekler`, `yakinlik` (ör. 1.1, köşe logolarını kırpar), `hiz`, `parlaklik`, `doygunluk`, `kontrast`, `max_klip` |
| `panel` | Solda görsel kartı, sağda sayaç ya da metin | `gorsel`, `gorsel_alt`, `yon`, `kicker`, `sayi` {`bas`,`son`,`birim`} ya da `metin` (+`vurgu`), `alt`, `kaynak` |
| `baslik` | Bulanık görsel üstünde büyük yazı | `kicker`, `satirlar`[], `vurgu`[], `alt`, `arkaplan` |
| `ikonlar` | 3–4 kart, ikonlar yaylanarak belirir | `baslik`, `vurgu`, `maddeler` [{`ikon`, `baslik`, `aciklama`}], `aralik`, `efekt` |
| `liste` | Maddeler sırayla açılır | `baslik`, `maddeler` [{`baslik`, `aciklama`}] |
| `veri` | Sayaçlı çubuk grafik | `kicker`, `baslik`, `satirlar` [{`ad`,`deger`,`birim`}], `kazanan`, `kaynak` |
| `kesinti` | Ters köşe / dikkat kartı | `kicker`, `metin` |

`yon`: `zoom-in` (varsayılan), `zoom-out`, `pan-sol`, `pan-sag`.

Bu tipler yapı taşıdır, şablon değildir. Kanalın tarzına uymayanı kullanma; kanal profilindeki `yasaklar` ve Teknik Bankası önceliklidir.

## Yeni (kanala özel) tip eklemek

Konsepte özel görselleştirmeler (harita üstünde rota, zaman çizelgesi, karşılaştırma yarışı, soy ağacı vb.) kanal kurulurken kullanıcıyla birlikte tasarlanır:

1. `motor/index.html` içinde `Object.assign(TYPES, {...})` bloğuna `build(s)` (öğeleri kur, referansları döndür), `render(r,t,s)` (t anındaki hâli çiz; yalnızca t'ye bağlı, deterministik) ve isteğe bağlı `olaylar(s)` (efekt anları) ekle.
2. Gerekiyorsa `render.js` → `resolveMedia` içinde Node tarafı hazırlık yap (dış veri, geometri).
3. Tipin adını ve alanlarını kanal profilindeki `kanala_ozel_sahneler` listesine ve bu dosyaya yaz.
4. Önizlemeyle test et, kullanıcıya örnek kare göster, onay al.
