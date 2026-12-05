# Kanal profili (kanal.json)

Her kanalın kimliği tek dosyada durur: `kanallar/<kanal>/kanal.json`. Projeler `kanallar/<kanal>/projeler/<video>/` altında olur; motor `kanal.json`'u proje klasöründen yukarı doğru arayıp bulur. Şablon: `ornek/kanal.json`.

## Kanal kurulumu (bir kez, kullanıcıyla birlikte)

Aşağıdakileri **kullanıcıya sor**, tahmin etme. Eksik kalan alanları açıkça belirt:

| Alan | Ne | Kim karar verir |
|---|---|---|
| `ad`, `nis`, `hedef_kitle`, `dil` | Kanalın kimliği | Kullanıcı |
| `anlatim_tonu`, `video_suresi` | Anlatım dili ve ortalama süre | Kullanıcı (Claude önerebilir) |
| `tema` | Zemin, metin, vurgu, ikincil, kart, çizgi renkleri; `font`; `grain` (film dokusu 0–0.15); `fontlar`: kanal klasöründeki yazı tipi dosyaları `[{"ad":"Caveat","dosya":"fontlar/caveat.woff2","agirlik":400,"aralik":"U+0100-024F"}]` (el yazısı vb.; npm `@fontsource/<ad>` paketinden alınabilir, Türkçe için latin + latin-ext) | Kullanıcı onaylar; Claude 2–3 örnek kare gösterebilir |
| `ses` | ElevenLabs `voice_id`, `model_id`, telaffuz notları | **Kullanıcı seçer ve sabitler** |
| `tempo` | Arka plan görüntüsünün ekranda kalma aralığı, yazının en kısa süresi | Kullanıcı (varsayılan 4–8 sn / 2 sn) |
| `efekt_sesi` | `kapali` / `az` / `orta` | Kullanıcı (varsayılan `az`) |
| `gorsel_kaynak.uretim_stili` | Üretilen görsellerin ortak stil tarifi | Birlikte; örnek görselle onaylanır |
| `altyazi`, `intro_outro` | Ekrana gömülü altyazı, açılış/kapanış | Kullanıcı |
| `kanala_ozel_sahneler` | Bu nişe özel sahne tipleri (harita, zaman çizelgesi vb.) | Birlikte tasarlanır, motora eklenir |
| `yasaklar` | Bu kanalda kullanılmayacak teknik, renk, ifade | Kullanıcı |

## Kurulum sırası

1. Soruları tek mesajda sor, cevapları `kanal.json`'a yaz.
2. Temayla 2–3 önizleme karesi çıkar (`ornek/demo` kopyası + yeni `kanal.json`), kullanıcıya göster.
3. Sesi kısa bir örnek cümleyle test et (tek üretim), kullanıcı onaylasın.
4. Kanala özel sahne tipleri gerekiyorsa tasarla, örnek kareyle onay al.
5. Onaydan sonra `kanal.json` depoya kaydedilir. Sonraki videolarda bu alanlar sorulmaz, değiştirilmez.
