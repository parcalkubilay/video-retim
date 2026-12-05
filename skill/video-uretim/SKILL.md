---
name: video-uretim
description: Bir kanalın kendi profiline (niş, renk teması, ses, tempo) göre senaryodan 1080p MP4 video üretir; arşiv görüntüleri, ElevenLabs ile üretilen görsel/video/seslendirme ve kodla çizilen hareketli grafikler kullanır (Chromium + FFmpeg, bulutta). Video üret, montajla, render et, seslendir denince kullan.
---

# Video Üretim

Bir senaryoyu, **o kanalın profiline göre** hareketli, seri kurgulu bir 1080p MP4'e çevirir. Skill hiçbir nişe, konuya ya da görsel stile bağlı değildir: renk, yazı tipi, ses, tempo, efekt seviyesi ve kanala özel sahne tipleri **kanal profilinden** gelir (`references/kanal-profili.md`). Her şey bulut oturumunda olur; bitmiş video kullanıcıya dosya olarak gönderilir.

Motor: grafik sahneler `motor/index.html` içinde Chromium'da kare kare çizilir, FFmpeg ile birleştirilir, seslendirme ve efektler karıştırılır.

## 1. Başlamadan önce: sor ve kontrol et

**Eksik ya da belirsiz bilgiyle üretime başlama.** Önce aşağıdakileri kontrol et; eksik olan her şeyi **tek mesajda**, net sorular hâlinde kullanıcıya sor ve cevabı bekle (AskUserQuestion uygunsa onu kullan):

1. **Kanal profili** var mı? (`kanallar/<kanal>/kanal.json`) Yoksa ya da alanları boşsa: niş, hedef kitle, anlatım tonu, renk teması, yazı tipi, ses (voice_id), video süresi, efekt seviyesi. Kullanıcı ses ve temayı kanal kurulurken kendisi bildirir; bunları tahmin etme.
2. **Bu video için:** konu, senaryo (hazır mı, yazılacak mı?), hedef süre, olmazsa olmaz sahneler, kaçınılacak şeyler.
3. **Teknik kontrol** (sormadan yap, sadece eksikleri bildir):
   - Ağ: `python3 scripts/arsiv_ara.py ara test --proje <geçici> --adet 1`. Hata veren kaynak varsa `references/kurulum.md`'deki alan adlarını iste.
   - Araçlar: `ffmpeg -version`, `node -e "require('playwright')"`, `python3 -c "import PIL"`.
   - ElevenLabs bağlayıcısı (seslendirme + görsel/video üretimi) oturumda mı? ToolSearch ile `elevenlabs` ara. Yoksa söyle.
4. **Teknik Bankası:** https://claude.ai/artifact/RcBrdbvkQgR87GhAk6YMSD dokümanını oku. "Yasaklar"daki teknikleri kullanma, "Kullanılacaklar"daki kanal kararlarına uy.

## 2. Kurgu prensipleri

- **Sakin ama canlı tempo:** Arka plandaki görüntü (video ya da fotoğraf) **4–8 sn** ekranda kalır; kanal profilindeki `tempo` esastır. Canlılık hızlı kesmeden değil, **görüntünün üstünde sırayla beliren yazı ve kartlardan** gelir (bir öğe aynı anda değil, cümle ilerledikçe gelir). Saniyede bir kesme yapılmaz.
- **Yazı görüntüyle birlikte:** Yazı varsayılan olarak oynayan bir görüntünün üstünde ya da yanında, **bir kabın içinde** durur: cam kart, alt bant, yan panel (görüntü bir yanda çerçevede, yazı diğer yanda), kaydırmalı kart dizisi, madde kartı, konuşma balonu. Okunurluk için görüntünün bir kısmı karartılır ya da arka plan yumuşakça bulanıklaşır; görüntü oynamaya devam eder.
- **Okundukça yanan yazı:** Seslendirmede okunan kelime soluktan parlağa geçer ve hafifçe büyür; vurgulu kelime vurgu rengine döner. Zamanlar seslendirmenin kelime zamanlarından alınır.
- **Üç yazı türü:** (1) bilgi yazısı: kap içinde, okundukça yanar; (2) sahnenin parçası yazı: mektup, tabela, ekran gibi görüntünün içinde (`mektup` sahnesi); (3) vurgu yazısı: önemli anda `giris:"pop"` ile %70→%110→%100 büyüyerek gelir. Sarsıntı hiçbirinde yok.
- **Tek başına yazı nadirdir:** Düz zeminde tek başına yazı yalnızca bir soru ya da videonun en önemli vurgusu için kullanılır (video başına birkaç kez).
- **Sarsıntı ve titreme yok:** Ekran sarsıntısı, titreyen ya da sallanan yazı, çarparak gelen yazı kullanılmaz; motor bunları desteklemez. Girişler yumuşak: belirme, hafif kayma, hafif büyüme.
- **Görüntü anlatılanı göstersin:** Her cümle için "izleyici şu an ne görmeli?" sorusunu sor. Yazı söyleneni kelimesi kelimesine tekrar etmek zorunda değil; anahtar bilgiyi (sayı, isim, yer, sonuç) taşır.
- **Okunabilirlik:** Ekranda bir anda tek fikir. Yazı en az 2 sn ekranda. Vurgu rengi yalnızca önemli kelimede.
- **Kanala özel sahneler:** Konsepte özel görselleştirmeler (harita, zaman çizelgesi, karşılaştırma vb.) kanal kurulurken birlikte tasarlanır ve motora o kanal için eklenir (`references/sahne-tipleri.md` → "Yeni tip eklemek").

## 3. Ses

- **Seslendirme:** Kanal profilindeki ElevenLabs sesiyle (`references/seslendirme.md`). Ses seçimini kullanıcı kanal kurulurken yapar; değiştirme.
- **Zamanlama:** Seslendirme önce üretilir, kelime zamanları çıkarılır, sahneler buna göre kesilir. Kelime vuruşları söylendiği anda ekrana gelir.
- **Ses tasarımı (hikâye/sinematik kanallar):** Katmanlı kurulur: ortam sesi (rüzgâr, dalga, liman) sahne boyunca alçak seviyede; görünen eyleme denk gelen efekt (kibrit, cam kırılması, kâğıt, ateş); geçişte whoosh, gerilimde riser, doruk anında impact. Efektler ElevenLabs ile üretilir, `ses_katmani` ile tam saniyesine konur, sonra seviyelenir (seslendirmenin altında kalır).
- **Efektler yerinde ve az:** Efekt yalnızca anlamlı anlarda çalar: bölüm geçişi, ters köşe, önemli bir rakam. Her geçişte, her ikonda efekt yok. Motor efektleri otomatik seyreltir (en az 2,5 sn aralık) ve normalden kısık karıştırır; seslendirme varken daha da kısar. Seviye kanal profilinde: `kapali` / `az` (varsayılan) / `orta`.
- Claude sesi duyamaz: seviyeyi ölç (`volumedetect`), son dinlemeyi kullanıcıya bırak ve bunu söyle.

## 4. Görsel malzeme

Öncelik sırası (kanal profili aksini söylemiyorsa):
1. **Kendi üretimimiz:** ElevenLabs ile görsel ya da kısa video (`references/gorsel-uretim.md`). Telif ve hak talebi riski en düşük malzeme budur. Stil, kanal profilindeki `uretim_stili`ne uyar; bir videodaki üretimler birbirine benzemeli.
2. **Kamu malı / CC0 arşiv:** `scripts/arsiv_ara.py`.
3. **CC BY:** Yalnızca gerekirse, atıfla.

Arşivden her seçimde **kolajı aç ve bak** (Read): doğru kişi, yer, dönem mi? Yanlış eşleşme belgeselde ciddi hatadır.

## 5. Lisans ve hak talebi (Content ID)

`references/lisans.md`'yi uygula. Özetle:
- Mümkün olduğunca lisanslı ve hak talebi riski taşıyan malzeme **kullanılmaz**.
- Kullanılması gerekirse riski düşük tutacak şekilde: tek klip en fazla 6 sn (motor uyarır), toplamda az, orijinal sesi kapalı, üstünde dönüştürücü grafik ya da anlatım var.
- Müzik, haber yayını, film ve TV kesitleri, başka YouTube videoları kullanılmaz.
- NC ve ND otomatik elenir. BY-SA ve lisansı belirsiz dosyalar kullanıcı onayı olmadan kullanılmaz.
- Her kullanılan dosya kaynakçaya girer. Teslimde hak talebi riskini kısaca hatırlat.

## 6. İş akışı

1. **Bilgi topla** (Bölüm 1). Eksik varsa sor, bekle.
2. **Senaryo → seslendirme → sahne planı.** Senaryo onaylıysa seslendir, kelime zamanlarını çıkar, sahneleri cümlelere oturt. `sahneler.json` yaz (`references/sahne-tipleri.md`).
3. **Malzeme:** Üret ya da arşivden bul. Her görsele bak.
4. **Önizleme:** Her sahnenin en kalabalık anından kare al: `node motor/render.js onizleme <dir> <no> <sn>...`. Taşan yazı, çakışan etiket, yanlış görsel varsa düzelt. Bu adım atlanmaz.
5. **Render:** `node motor/render.js render <dir>`. Uzun videoları arka planda çalıştır. Tek sahne düzeltmesi: `render <dir> <no>`.
6. **Kontrol:** Bitmiş videodan 16–25 karelik kolaj çıkar ve bak. Ses seviyesini ölç.
7. **Teslim:** Videoyu SendUserFile ile gönder (kartı tıklayarak açacağını söyle). `cikti/aciklama-kaynakca.txt` içeriğini YouTube açıklaması için ver.
8. **Kayıt:** Kullanıcı videoyu **onayladıktan sonra** proje dosyalarını (sahneler.json, kaynakca.json, medya/, seslendirme metni) GitHub deposuna kaydet. Onaydan önce kaydetme. Bitmiş MP4 depoya girmez.

## Dosyalar

- `motor/index.html`: temel sahne tipleri, yazı kapları (kart, alt bant, kaydırmalı kartlar, maddeler, balon, perde; okundukça yanan yazı), ekler (ikon/etiket/ok/daire/sayı), geçişler, kanal teması
- `motor/render.js`: önizleme, render, video kesme + üst katman, kanal profili okuma, seyrek/kısık efekt sentezi, ses karıştırma, kaynakça
- `scripts/arsiv_ara.py`: Wikimedia, LOC, NASA, Internet Archive, Pexels, Pixabay araması + lisans filtresi + indirme (Wikimedia hız sınırına dayanıklı)
- `references/kanal-profili.md`: kanal profili alanları ve kanal kurulumu
- `references/sahne-tipleri.md`: sahneler.json alanları, ekler, geçişler, yeni tip ekleme
- `references/seslendirme.md`: ElevenLabs ile seslendirme ve zamanlama
- `references/gorsel-uretim.md`: ElevenLabs ile görsel/video üretimi
- `references/lisans.md`: lisans ve hak talebi kuralları
- `references/kurulum.md`: ağ izinleri ve anahtarlar
- `ornek/kanal.json`: boş kanal profili şablonu
- `ornek/demo/`: yer tutucu medyalı, konudan bağımsız deneme projesi
