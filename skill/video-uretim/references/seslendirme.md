# Seslendirme (ElevenLabs)

Ses kanal profilinden gelir (`kanal.json` → `ses.voice_id`, `ses.model_id`). Kullanıcı sesi kanal kurulurken seçer; video sırasında değiştirme. Profilde ses yoksa üretime başlamadan kullanıcıya sor (`creative_list_voices` ile birkaç aday sunulabilir). voice_id asla ezberden yazılmaz.

## Akış

1. **Metni hazırla:** Kısa cümleler, rakamlar okunacağı gibi ("1.500" → "bin beş yüz" gerekirse). Telaffuz notlarını (`ses.not`) uygula. Uzun metni bölümlere ayır (bölüm başına ~1–2 dk); bir bölüm hatalıysa yalnızca o yeniden üretilir.
2. **Üret:** `creative_generate_speech` (voice_id + model_id). Bir projenin tüm üretimleri için önce `creative_create_flow`, sonra aynı `flow_id`. Çağrı hemen döner; `creative_get_flow_run_status` ile bitene kadar bekle.
3. **İndir:** Ses dosyasını `<proje>/ses/` altına kaydet; bölümler varsa FFmpeg ile birleştir → `seslendirme.mp3`.
4. **Kelime zamanları:** `creative_transcribe_audio` (sesi önce flow'a koy: `connect_from`). Çıkan kelime zamanlarını `ses/zamanlar.json` olarak sakla.
5. **Sahneleri oturt:** Her sahnenin başı bir cümle ya da vurgu kelimesinin başına denk gelsin; `kinetik` vuruşlarının `t` değerleri kelimenin söylendiği an. Sahne süreleri toplamı ses süresine eşit (sonda 0,5–1 sn pay).

## Kurallar

- **Kredi:** Her üretim kredi harcar. Başarısız ya da beklenen sonuç gelmediyse aynı çağrıyı **tekrar etme**; önce durumu kontrol et, gerekirse kullanıcıya sor. `generations_count` varsayılanda kalsın.
- Ses düzeyi: render karıştırması seslendirmeyi öne alır; efektler ve (varsa) müzik altında kalır.
- Claude sesi duyamaz: telaffuz ve vurguyu kullanıcı dinleyip onaylar. Sorunlu kelime bildirilirse yalnız o bölüm yeniden üretilir.
