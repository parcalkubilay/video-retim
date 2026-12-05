# sahneler.json

```json
{ "cikti_adi": "video.mp4", "sahneler": [ { "tip": "...", "dur": 3, ... } ] }
```

Dosya yolları proje klasörüne göre göreli yazılır (`medya/foto1.jpg`). Renkler ve yazı tipi kanal profilinden (`kanal.json` → `tema`) gelir; sahnelerde renk kodu yazma, gerekirse `var(--acc)` gibi değişkenleri kullan.

## Ortak alanlar (her sahne)

- `tip`, `dur` (saniye)
- `gecis`: `yok` (sert kesme, varsayılan), `flas` (beyaz parlama), `punch` (yakınlaşarak giriş), `kaydir` (yana kayma). Video sahnelerinde yalnızca `flas`. Geçişler nadiren, yalnızca bölüm değişiminde.
- `giris_karartma` / `son_karartma`: siyahtan açılış / siyaha kapanış (yalnızca video başı ve sonu için).
- `ekler`: zamanlı beliren öğeler (piksel koordinatı, 1920×1080):
  - `{"t":1.2,"tip":"ikon","ikon":"soru","x":960,"y":300,"boyut":140}`
  - `{"t":1.5,"tip":"etiket","metin":"Kısa bilgi","ikon":"unlem","x":1200,"y":800,"boyut":60}`
  - `{"t":2,"tip":"ok","x":600,"y":500,"x2":900,"y2":560}`: çizilerek uzayan ok
  - `{"t":2,"tip":"daire","x":1100,"y":540,"r":120}`: elle çizilmiş gibi daire
  - `{"t":1,"tip":"sayi","x":200,"y":700,"bas":0,"son":1500,"birim":"","sure":1.5}`
  - Hepsine `bitis` (kaybolma anı) eklenebilir. Efekt sesi istenirse `"ses": true` (pop) ya da `"ses": "hit"`. Varsayılan: sessiz.
- **Yazı kapları** (`ekler` içinde; yazının varsayılan yeri budur, hem `foto` hem `video` sahnelerinde çalışır):
  - `kart`: `{"t":0.1,"tip":"kart","konum":"sol-alt","stil":"cam","kicker":"Soru","baslik":"...","metin":"...","ikon":"soru","vurgu":["..."],"kelimeler":[0,0.7,1.2],"bitis":2.5}`
  - `altbant`: `{"t":2.7,"tip":"altbant","kicker":"Yıllarca","metin":"...","kelimeler":[...]}`. Soldan açılır.
  - `karusel`: kaydırmalı kart dizisi; etkin kart parlak, sıradaki kenarda soluk bekler, zamanı gelince yana kayar. `{"t":0.1,"tip":"karusel","y":560,"kart_genislik":640,"kartlar":[{"t":0.1,"kicker":"...","baslik":"...","metin":"..."},{"t":1.6,...}]}`
  - `maddeler`: başlıklı kart; maddeler sırayla etkinleşir (etkin maddenin numarası vurgu renginde). `{"t":0.2,"tip":"maddeler","konum":"sol","baslik":"...","maddeler":[{"metin":"...","t":0.8},{"metin":"...","t":2.1}],"gizli":false}`
  - `balon`: konuşma balonu, soru için. `{"t":0,"tip":"balon","konum":"sag-ust","metin":"Peki kim haklı?","ikon":"soru"}`
  - `perde`: okunurluk için karartma. `{"t":0,"tip":"perde","yon":"alt|sol|sag|tam","guc":0.55}`
  - `konum`: `sol-alt` (varsayılan), `sag-alt`, `orta-alt`, `sol`, `sag`, `sol-ust`, `sag-ust`, `orta` ya da `x`/`y`. `stil`: `cam` (yarı saydam koyu, varsayılan), `koyu`, `vurgu`, `acik`, `yalin` (kutusuz, bulanık arka plan üstünde büyük yazı için).
  - `giris`: `pop` → kap %70 → %110 → %100 ölçekle tek seferlik büyüyerek gelir (önemli an / vurgu için; sarsıntı yok). Verilmezse yumuşak kayma.
  - **Okuma efekti** (`okuma`): `buyur` (varsayılan: okunan kelime soluktan parlağa geçer ve hafifçe büyür), `yanar` (yalnızca parlar), `yok`. `kelimeler`: her kelimenin sahne başına göre saniyesi; seslendirmenin kelime zamanlarından alınır. Verilmezse kelimeler eşit aralıkla yanar (`okuma_bas`, `sure`).
- **Atmosfer katmanları** (`ekler` içinde, yazı kaplarından önce yaz; hepsi `t`, `bitis` alır):
  - `yagmur`: `{"tip":"yagmur","t":0,"yogunluk":300,"egim":0.22,"opaklik":0.3}`
  - `kivilcim`: yükselen kor/kıvılcım. `{"tip":"kivilcim","t":2,"x":1600,"y":800,"genislik":500,"adet":70,"yukseklik":600}`
  - `isik`: titreşen sıcak ışık (lamba, mum, tekne feneri). `{"tip":"isik","t":0,"x":1540,"y":260,"r":200,"guc":0.8,"titreme":0.15,"renk":"255,176,90","bagli":true,"yanik":[[0.7,4.2]],"yol":[[0,500,600],[6,980,700]]}`. `bagli`: görüntünün kamera hareketiyle birlikte kayar. `yanik`: yalnızca bu aralıklarda yanar. `yol`: [saniye, x, y] noktaları arasında hareket eder.
  - `golge`: ışığı söndürmek için yumuşak karartma lekesi; `yanik` aralıklarının dışında koyulaşır (görseldeki alevi "söndürmek" için).
  - `huzme`: fener huzmesi. `{"tip":"huzme","t":0,"x":1540,"y":260,"aci":180,"aci_hiz":-3,"uzunluk":1700,"acilim":6,"guc":0.5,"bagli":true,"buyu":{"t":1.6,"sure":1.5}}`
  - `simsek`: şimşek parlaması (ekran sallanmaz). `{"tip":"simsek","anlar":[0.05,3.3],"guc":0.8}`
- İkonlar: damla, dag, cetvel, soru, dallar, bayrak, kupa, uydu, dalga, buyutec, unlem, pin, takvim, film, ok, kitap, yildiz, carpi, tik. Kanala yeni ikon gerekirse `motor/index.html` → `ICON` nesnesine 100×100 SVG yolu olarak eklenir.

## Temel sahne tipleri

| tip | Ne yapar | Alanlar |
|---|---|---|
| `kinetik` | Düz zeminde tek başına yazı; kelime grupları sakince belirir. **Nadiren:** yalnızca soru ya da en önemli vurgu. | `vuruslar` [{`t`, `metin`, `vurgu`[], `boyut`, `zemin`: `koyu`/`acik` (vurgu rengi zemin), `ikon`, `alt`, `ses`}], `arkaplan` |
| `foto` | Tam ekran görsel, yavaş kamera hareketi, alt etiket | `gorsel`, `yon`, `etiket` {`ust`, `alt`}, `kaynak`, `yerlesim`, `bulanik`, `kadraj` {`x`,`y`,`s`}: aynı görselden yakın plan (yüzde odak + yakınlık), `filtre`: CSS filtresi (ör. gece/sabah tonu) |
| `mektup` | Kâğıt üstünde el yazısı (sahnenin parçası yazı); yanma efekti | `arkaplan` (bulanık görsel; yoksa masa zemini), `yon`, `kagitlar` [{`x`,`y`,`w`,`h`,`aci`,`boyut`,`satirlar` [metin ya da {`metin`,`t`,`sure` (yazılarak belirir), `okuma` [kelime saniyeleri] (okundukça koyulaşır), `vurgu`}], `imza`, `kurdele`, `giris`, `yanma` {`t`,`sure`,`x`,`y` (köşe %), `bas`,`son` (yanık oranı)}}] |
| `video` | Video kesiti; üstüne etiket/ekler bindirilebilir | `dosya`, `bas`, `etiket`, `kaynak`, `ekler`, `yakinlik` (ör. 1.1, köşe logolarını kırpar), `hiz`, `parlaklik`, `doygunluk`, `kontrast`, `yerlesim`, `bulanik`, `riskli`, `max_klip` |
| `panel` | Solda görsel kartı, sağda sayaç ya da metin | `gorsel`, `gorsel_alt`, `yon`, `kicker`, `sayi` {`bas`,`son`,`birim`} ya da `metin` (+`vurgu`), `alt`, `kaynak` |
| `baslik` | Bulanık görsel üstünde büyük yazı | `kicker`, `satirlar`[], `vurgu`[], `alt`, `arkaplan` |
| `ikonlar` | 3–4 kart, ikonlar hafifçe büyüyerek belirir | `baslik`, `vurgu`, `maddeler` [{`ikon`, `baslik`, `aciklama`}], `aralik`, `efekt` |
| `liste` | Maddeler sırayla açılır | `baslik`, `maddeler` [{`baslik`, `aciklama`}] |
| `veri` | Sayaçlı çubuk grafik | `kicker`, `baslik`, `satirlar` [{`ad`,`deger`,`birim`}], `kazanan`, `kaynak` |
| `kesinti` | Ters köşe / dikkat kartı | `kicker`, `metin` |

`yon`: `zoom-in` (varsayılan), `zoom-out`, `pan-sol`, `pan-sag`, `sabit`.

## Ses tasarımı katmanı (`ses_katmani`)

Gerçek efekt ve ortam sesi dosyaları (ElevenLabs ses efekti üretimi) videonun mutlak saniyesine yerleştirilir: `"ses_katmani": [{"dosya":"sfx/firtina.wav","t":15.9,"sure":20,"db":-10,"giris":0.3,"cikis":2.5}, ...]`. `bas`: dosya içi başlangıç. Dosyaları önce aynı yüksekliğe getir (`loudnorm=I=-20`), sonra `db` ile dengele: ortam -12…-14, vurgu (cam, boom) -6…-8, whoosh -14. Bu katman kullanılıyorsa kanal profilinde `efekt_sesi: "kapali"` yap (kodla sentezlenen efektler devre dışı kalır).

`yerlesim`: `yan-sag` / `yan-sol`: görüntü bir yanda yuvarlak köşeli çerçevede oynar, diğer yan (yaklaşık 600 px) yazı kabına kalır (yan panel).
`bulanik`: `{"t":1.2,"sure":0.7,"guc":20,"karart":0.25}`: arka plan o anda yumuşakça bulanıklaşıp kararır, video oynamaya devam eder; üstüne `stil:"yalin"` büyük kart konur.
`riskli`: hak talebi riski olan klip; `max_klip` (varsayılan 6 sn) aşılırsa motor uyarır.

Ekran sarsıntısı, titreme ve sallanan yazı motorda yoktur ve eklenmez.

Bu tipler yapı taşıdır, şablon değildir. Kanalın tarzına uymayanı kullanma; kanal profilindeki `yasaklar` ve Teknik Bankası önceliklidir.

## Yeni (kanala özel) tip eklemek

Konsepte özel görselleştirmeler (harita üstünde rota, zaman çizelgesi, karşılaştırma yarışı, soy ağacı vb.) kanal kurulurken kullanıcıyla birlikte tasarlanır:

1. `motor/index.html` içinde `Object.assign(TYPES, {...})` bloğuna `build(s)` (öğeleri kur, referansları döndür), `render(r,t,s)` (t anındaki hâli çiz; yalnızca t'ye bağlı, deterministik) ve isteğe bağlı `olaylar(s)` (efekt anları) ekle.
2. Gerekiyorsa `render.js` → `resolveMedia` içinde Node tarafı hazırlık yap (dış veri, geometri).
3. Tipin adını ve alanlarını kanal profilindeki `kanala_ozel_sahneler` listesine ve bu dosyaya yaz.
4. Önizlemeyle test et, kullanıcıya örnek kare göster, onay al.
