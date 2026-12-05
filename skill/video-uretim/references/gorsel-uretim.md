# Görsel ve video üretimi (ElevenLabs)

Arşivde karşılığı olmayan ya da hak riski taşıyan her sahne için ilk tercih kendi üretimimizdir.

## Ne zaman

- Anlatılan şeyin gerçek görüntüsü yok ya da lisansı uygun değil.
- Soyut kavram, senaryo, "ya şöyle olsaydı" anları.
- Kanalın görsel kimliğini taşıyan tekrar eden öğeler (kapak tarzı görseller, bölüm açılışları).

## Nasıl

1. **Stil:** Her istemin başına kanal profilindeki `gorsel_kaynak.uretim_stili`ni ekle. Bir videodaki üretimler aynı ışık, renk ve çekim tarzında olmalı.
2. **Akış:** Proje için bir `creative_create_flow` aç; tüm görsel/video üretimlerini aynı `flow_id` ile yap. Bilmediğin modelde önce `creative_get_model_guide`.
3. **Görsel:** `creative_generate_image`, 16:9 (1920×1080 ya da üstü). Sonra hareket motordan gelir (`foto`/`panel` kamera hareketi, `ekler`).
4. **Video:** `creative_generate_video`, 3–6 sn kısa klipler. Uzun ya da çok sayıda video üretmeden önce kullanıcıya maliyeti söyle ve onay al (`estimate_only` ile tahmin alınabilir).
5. **Bak:** İndirdiğin her üretimi aç ve kontrol et: anlatılanı gösteriyor mu, bozuk el/yüz/yazı var mı? Görselde yazı üretme; yazılar motorda eklenir.
6. **Kayıt:** Dosyayı `medya/` altına kaydet; `kaynakca.json`'a iç kayıt olarak ekle (`"kaynak": "ElevenLabs üretimi"`, istem, model). Ekranda ayrıca etiket gerekmez.

## Kurallar

- Üretimi tekrar denemek için aynı çağrıyı yineleme (kredi harcar); sonucu kontrol et, gerekirse istemi değiştirip tek seferde yeniden üret.
- Gerçek kişilerin, markaların, logoların taklidini üretme. Tanınan bir kişinin sahte görüntüsü kullanılmaz.
- Tarihî ya da bilimsel bir olayı canlandırırken gerçeği çarpıtacak ayrıntı ekleme.
