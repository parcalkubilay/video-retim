# Bu depo için çalışma kuralları

- Video üretirken yüklü skill yerine bu depodaki `skill/video-uretim/` sürümünü kullan. Önce `skill/video-uretim/SKILL.md`'yi oku ve oradaki iş akışını izle. Motor ek kurulum istemez.
- Kullanıcı Türkçe konuşur; yanıtlar Türkçe, kısa ve teknik olmayan dille.
- Skill nişten bağımsızdır. Renk, yazı tipi, ses, tempo, efekt seviyesi ve kanala özel sahneler `kanallar/<kanal>/kanal.json`'dan gelir. Kanal profili yoksa ya da eksikse, üretime başlamadan kullanıcıya sor.
- Netleşmemiş her konuda başlamadan önce kullanıcıya sor; eksik bilgiyi iste.
- Kurgu tarzı: akıcı ama yorucu değil. Arka plan görüntüsü 4–8 sn kalır; canlılık görüntünün üstünde sırayla beliren yazı kartlarından gelir. Yazılar oynayan görüntünün üstünde/yanında bir kabın içinde ve okundukça yanar; düz zeminde tek başına yazı yalnızca nadir sorular ve en önemli vurgular için. Ekran sarsıntısı/titreme kullanılmaz.
- Teknik Bankası (montaj kararları): https://claude.ai/artifact/RcBrdbvkQgR87GhAk6YMSD. Yasaklar'daki teknikler kullanılmaz.
- Ses: kanal profilindeki ElevenLabs sesi; kullanıcı kanal başında seçer, değiştirilmez. Efekt sesleri seyrek ve kısık.
- Görsel: önce ElevenLabs ile kendi üretimimiz, sonra kamu malı/CC0 arşiv, sonra CC BY. Üretilen görsellere etiket zorunlu değil; kaynakçada iç kayıt tutulur.
- Lisans: kamu malı, CC0, CC BY (atıfla), Pexels, Pixabay. BY-SA ve lisansı belirsiz dosyalar kullanıcı onayı olmadan kullanılmaz. Hak talebi (Content ID) riskli malzeme kullanılmaz; kaçınılmazsa klip başına en fazla 6 sn, sessiz, dönüştürücü.
- Yapı: `kanallar/<kanal>/kanal.json` ve `kanallar/<kanal>/projeler/<video>/` (`sahneler.json`, `kaynakca.json`, `medya/`, seslendirme metni). Bitmiş MP4 depoya girmez.
- Depoya kayıt yalnızca kullanıcı videoyu onayladıktan sonra yapılır.
- Videoyu kullanıcıya SendUserFile ile gönder; kartı tıklayarak açacağını belirt.
