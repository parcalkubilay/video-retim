# Son Işık: Google Flow görsel istemleri

Bu dosya, "Son Işık" videosundaki beş sahnenin görsellerini Google Flow ile üretmek için hazırlandı.
Görseller üretildikten sonra bu klasöre (`kanallar/test-hikaye/projeler/son-isik/medya/`) aşağıdaki
dosya adlarıyla konur ve aynı dala gönderilir. Videoya yerleştirme ve render ayrıca yapılır.

## Kurallar

- **Oran:** Tüm görseller **yatay 16:9**, en az **1920×1080** (mümkünse daha büyük). Dikey görsel üretme.
- **Nesrin karakteri:** Nesrin'in göründüğü her sahnede **`i3.png` karakter referansı olarak verilir**.
  Yüzü, yaşı, saçı ve kıyafeti tüm sahnelerde aynı kalır: 70 yaşlarında, gri saçları ensede topuz,
  derin çizgili yüz, küçük küpeler, koyu zeytin yeşili yün palto, bordo örgü şal.
- **Stil referansı:** Fırtına sahnelerinde `i4.png` ortam ve renk referansıdır (aynı kayalık kıyı,
  aynı fener, aynı koyu turkuaz-siyah fırtına tonu).
- **Ortak görünüm:** Sinematik, gerçekçi film fotoğrafı; gece sahnelerinde koyu turkuaz-mavi tonlar
  ve sıcak kehribar alev ışığı; hafif film greni. Bir videodaki tüm görseller birbirine benzemeli.
- **Görselde yazı yok:** Mektuplardaki el yazısı bulanık ve okunmaz olmalı. Filigran, logo, altyazı yok.
  Ekrandaki tüm yazılar videoda motor tarafından eklenir.
- **Kontrol:** Her üretimi aç ve bak: Nesrin referansa benziyor mu, bozuk el/yüz, okunur yazı var mı?
  Aynı istemi kredi harcayarak tekrar tekrar çalıştırma; gerekiyorsa istemi düzeltip bir kez yeniden üret.
- **Videoda değişmeyecekler:** Seslendirme, müzik, efekt sesleri, ekrandaki yazı kartları ve zamanlamalar
  aynen kalır. Yalnızca bu beş sahnedeki kodla çizilmiş görüntü (mektup çizimi, ışık çizimi) bu görsellerle
  değiştirilir. **Ekran sarsıntısı / titreme kullanılmaz.**
- **Kaynakça:** Kullanılan her görsel `kaynakca.json`'a "kendi üretimimiz (Google Flow)" olarak, istem
  ve model adıyla eklenir.

## Referans dosyaları

| Dosya | Ne için |
|---|---|
| `i3.png` | Nesrin karakter referansı (yüz, saç, kıyafet) ve fener odası iç mekânı |
| `i4.png` | Fırtınadaki fener ve kayalık kıyı: ortam ve renk referansı |

## Sahneler

### 1. Fırtınada kayalara giden balıkçı teknesi → `s4-tekne.png`

- Oran: yatay 16:9 · Referans: `i4.png` (ortam/renk) · Nesrin görünmez
- Videoda: "Uzakta, karanlığın içinde, bir balıkçı teknesi kayalara doğru geliyordu." (yaklaşık 23,4–29,6 sn)

```
Using the attached reference: it provides the stormy coastline, the dark jagged rocks, the teal-black
storm palette, rain and the cinematic photographic look. Create a new cinematic widescreen 16:9
photograph of the same stormy sea at night: a small old wooden fishing boat with a single weak lantern
on its mast is pitching on huge waves, heading straight toward the jagged black rocks in the foreground.
The lighthouse on the cliff in the distance is DARK, its light extinguished. Heavy rain streaks,
wind-blown spray, the boat small in the frame left of center, rocks dominating the lower right.
Dramatic, dangerous, lonely mood; deep teal and black tones with the boat lantern as the only warm
amber point. Realistic film photography, subtle grain, no people visible, no text, no watermark.
Do not change the 16:9 aspect ratio.
```

### 2. Nesrin'in rüzgârdan koruduğu kandil → `s5-kandil.png`

- Oran: yatay 16:9 · Referans: `i3.png` (Nesrin)
- Videoda: "Yaktı. / Söndü. / Bir daha yaktı… / Yine söndü." (yaklaşık 29,6–35,8 sn)

```
Using the attached reference: it provides the exact character Nesrin — an elderly woman around 70 with
grey hair pulled back in a low bun, deeply lined face, small earrings, dark olive-green wool coat and a
burgundy knitted shawl — and the lighthouse lantern room with its brass oil lamp and Fresnel lens. Keep
her face, hair, age and clothing exactly the same. Create a new cinematic widescreen 16:9 photograph at
night during a violent storm: the lantern room glass is broken, wind and rain blow in, her shawl and
loose grey strands whip in the wind. Nesrin leans over the small brass oil lamp and shields its tiny
flickering flame with both cupped hands and her body, face lit warmly from below by the flame, eyes
determined and worried. Medium close shot, she is on the right third of the frame, dark stormy sea
visible through the broken windows on the left. Teal-blue night palette with warm amber flame light,
realistic film photography, subtle grain, no text. Do not change the 16:9 aspect ratio.
```

### 3. Açık sandıkta mektuplar → `s6-sandik.png`

- Oran: yatay 16:9 · Referans: `i3.png` (Nesrin)
- Videoda: "Sandıkta… Denizde kaybettiği kocasının, ona yazdığı mektuplar..." (yaklaşık 35,8–41,9 sn)

```
Using the attached reference: it provides the exact character Nesrin — an elderly woman around 70 with
grey hair pulled back in a low bun, deeply lined face, small earrings, dark olive-green wool coat and a
burgundy knitted shawl — plus the stone-walled lighthouse interior and the warm lamplight look. Keep her
face, hair, age and clothing exactly the same. Create a new cinematic widescreen 16:9 photograph: inside
the lighthouse at night, Nesrin kneels beside an old open wooden sea chest. The chest is full of hundreds
of old yellowed letters in envelopes, tied in bundles with faded ribbon. She holds one unfolded letter in
her hands, looking at it with quiet grief. A small oil lamp on the floor gives warm amber light; cold blue
storm light comes through a window behind her. Composition: chest and letters in the left half of the
frame in sharp focus, Nesrin on the right half. The handwriting on the letters is blurred and illegible,
no readable text. Realistic film photography, subtle grain, no watermark. Do not change the 16:9 aspect
ratio.
```

### 4. Ateşe verilen mektuplar ve denize uzanan ışık → `s7-ates.png`

- Oran: yatay 16:9 · Referans: `i3.png` (Nesrin)
- Videoda: "Bir an durdu. Sonra onları, teker teker ateşe verdi." ve "Alev büyüdü. Işık denize uzandı...
  ve tekne, SON anda dümen kırdı!" (yaklaşık 41,9–53,6 sn; aynı görsel iki farklı kadrajla kullanılabilir)

```
Using the attached reference: it provides the exact character Nesrin — an elderly woman around 70 with
grey hair pulled back in a low bun, deeply lined face, small earrings, dark olive-green wool coat and a
burgundy knitted shawl — and the lighthouse lantern room with brass fittings and the Fresnel lens. Keep
her face, hair, age and clothing exactly the same. Create a new cinematic widescreen 16:9 photograph at
night in a storm: in the lantern room, Nesrin feeds old letters one by one into a large bright fire
burning in a brass fire basin where the lamp stands; the burning letters curl and glow, embers and sparks
fly upward. The fire is so bright that a strong golden beam of light shines out through the lens and the
broken glass, stretching far across the dark stormy sea outside, on the left side of the frame. Nesrin is
on the right, seen in three-quarter profile, her face lit gold by the flames, a letter in her hand.
Teal-black night sea and sky, intense warm orange-gold fire light, realistic film photography, subtle
grain, no readable text, no watermark. Do not change the 16:9 aspect ratio.
```

### 5. Sabah limanında yarısı yanmış mektubu tutan genç balıkçı → `s9-liman.png`

- Oran: yatay 16:9 · Referans: `i3.png` (Nesrin)
- Videoda: "Sabah limanda, genç bir balıkçı onu bekliyordu. Elinde, rüzgârın kıyıya taşıdığı, yarısı yanmış
  tek bir mektup vardı." (yaklaşık 53,6–63,6 sn)

```
Using the attached reference: it provides the exact character Nesrin — an elderly woman around 70 with
grey hair pulled back in a low bun, deeply lined face, small earrings, dark olive-green wool coat and a
burgundy knitted shawl — and the Aegean rocky coastal setting and cinematic photographic look. Keep her
face, hair, age and clothing exactly the same. Create a new cinematic widescreen 16:9 photograph: early
calm morning after the storm at a small stone fishing harbor, soft golden sunrise light, calm water, a
wet old wooden fishing boat moored behind. A young fisherman in his twenties, with dark curly hair,
stubble, a worn navy knit sweater and rubber boots, stands on the pier holding out a single old letter
whose lower half is burnt, charred and blackened at the edges. Nesrin stands facing him on the right,
seen slightly from behind in three-quarter view, looking at the letter. The half-burnt letter is the
visual focus near the center, its handwriting blurred and illegible. Gentle hopeful mood, warm sunrise
tones with soft teal shadows, realistic film photography, subtle grain, no readable text, no watermark.
Do not change the 16:9 aspect ratio.
```

## Teslim

Beş dosya (`s4-tekne.png`, `s5-kandil.png`, `s6-sandik.png`, `s7-ates.png`, `s9-liman.png`) bu klasöre
konup aynı dala gönderildiğinde, videoya yerleştirilir ve yeniden render edilir.
