# Kurulum (kullanıcı bir kez yapar)

## 1. Ağ izinleri
claude.ai/code → yeni oturum ekranında mesaj kutusunun altındaki ortam seçici → ortamın ayar simgesi → **Ağ erişimi** → **Sınırlı**, "Paket yöneticilerine izin ver" açık → **İzin verilen alan adları**:

```
*.wikimedia.org
archive.org
*.archive.org
www.loc.gov
tile.loc.gov
images-api.nasa.gov
images-assets.nasa.gov
api.pexels.com
images.pexels.com
videos.pexels.com
pixabay.com
cdn.pixabay.com
```

Not: Chat (claude.ai sohbet) içindeki kod ortamı bu ayarı kullanmaz. Üretim Claude Code bulut oturumunda yapılır.

## 2. Anahtarlar (isteğe bağlı)
- Pexels: ortamın **Ağ gizli anahtarları** bölümünde, `api.pexels.com` için, başlık adı `Authorization`, önek boş, değer = anahtar.
- Pixabay: anahtar URL'de gittiği için ortam değişkeni: `PIXABAY_API_KEY=...` (Ortam değişkenleri bölümü).
Wikimedia, LOC, NASA ve Internet Archive anahtarsız çalışır.

## 3. Kalıcılık
Bulut oturumunun çalışma klasörü geçicidir. Skill hesapta kalıcıdır; proje dosyaları için GitHub deposu önerilir.
