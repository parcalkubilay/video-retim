# Son Işık: seslendirme metni
Ses: Ladin Şahin (fX2E2RN5ErvSbyB10f04), model eleven_v4. Parçalar ses/p1–p8.mp3, kelime zamanları ses/kelimeler.json.
Videodaki başlangıç saniyeleri: p1 0.7 · p2 7.2 · p3 16.2 · p4 23.8 · p5 29.9 · p6 36.0 · p7 47.0 · p8 54.2 (ses.mp3 bu dizilimle birleştirildi).

1. O gece, Nesrin'in yakabileceği tek bir şey kalmıştı... kırk yıllık mektupları.
2. Kırk yıl boyunca, her akşam aynı feneri yaktı. Kayalığın ucunda... tek başına.
3. Bir kasım gecesi fırtına çıktı. Fenerin camı kırıldı... ve rüzgâr, alevi söndürdü.
4. Uzakta, karanlığın içinde, bir balıkçı teknesi kayalara doğru geliyordu.
5. Nesrin kandili yaktı. Söndü. Bir daha yaktı... yine söndü.
6. Sandığı açtı. Denizde kaybettiği kocasının, ona yazdığı mektuplar... Bir an durdu. Sonra onları, teker teker ateşe verdi.
7. Alev büyüdü. Işık denize uzandı... ve tekne, SON anda dümen kırdı!
8. Sabah limanda, genç bir balıkçı onu bekliyordu. Elinde, rüzgârın kıyıya taşıdığı, yarısı yanmış tek bir mektup vardı. Üzerinde tek bir cümle okunuyordu: Işığını... hiç söndürme.

## Durum (onay bekliyor)
- Görseller: yalnızca i2 (fener alacakaranlık), i3 (Nesrin, karakter referansı), i4 (fırtına) üretildi; ElevenLabs ücretsiz planın günlük görsel sınırı doldu.
- Eksik sahneler kodla çizildi (mektup sahnesi, ışık/huzme/yağmur/kıvılcım). Sonraki adım: tekne, kandil, sandık, yanan mektuplar, sabah limanı + balıkçı görsellerini üretip yerleştirmek.
- Sahne planı yap.py ile üretilir (python3 yap.py → sahneler.json). Render: node skill/video-uretim/motor/render.js render kanallar/test-hikaye/projeler/son-isik
- Müzik (muzik.mp3) ve efektler (sfx/) ElevenLabs ile üretildi; efektler loudnorm -20 LUFS'a getirildi.
