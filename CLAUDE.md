# Bu depo için çalışma kuralları

- Video üretirken yüklü skill yerine bu depodaki `skill/video-uretim/` sürümünü kullan (daha yeni: kinetik, harita, yaris, ikonlar, ekler, geçişler, ses efektleri). Önce `skill/video-uretim/SKILL.md`'yi oku ve oradaki iş akışını izle.
- İlk iş: `cd skill/video-uretim/motor && npm install`.
- Kullanıcı Türkçe konuşur; yanıtlar Türkçe, kısa ve teknik olmayan dille.
- Kurgu tarzı: seri, akıcı, hareketli. Sahne 2–4 sn; uzun durağan fotoğraf sahnesi yok.
- Teknik Bankası (montaj kararları): https://claude.ai/artifact/RcBrdbvkQgR87GhAk6YMSD — Yasaklar'daki teknikler kullanılmaz.
- Görsel üretimi: Flow bağlayıcısı varsa arşivde karşılığı olmayan sahneler için kullanılabilir; tarihî canlandırmalarda ekranda "Canlandırma" etiketi zorunlu, kaynakçada belirtilir.
- Lisans: yalnızca kamu malı, CC0, CC BY (atıfla), Pexels, Pixabay. BY-SA ve lisansı belirsiz dosyalar kullanıcı onayı olmadan kullanılmaz.
- Her proje `projeler/<kisa-ad>/` altına; `sahneler.json`, `kaynakca.json`, `medya/` depoya girer. Bitmiş MP4 girmez.
- Videoyu kullanıcıya SendUserFile ile gönder; kartı tıklayarak açacağını belirt.
