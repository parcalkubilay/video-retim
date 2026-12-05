#!/usr/bin/env python3
"""
Arşiv ve stok kaynaklarında görsel/video arar, lisansı sınıflandırır, önizleme kolajı yapar, indirir.

  python3 arsiv_ara.py ara "<sorgu>" --proje <dir> [--tur foto|video] [--kaynak wikimedia,loc,nasa,archive,pexels,pixabay] [--adet 6]
      -> <proje>/adaylar/<etiket>.json + <proje>/adaylar/<etiket>_kolaj.jpg (numaralı önizleme)
  python3 arsiv_ara.py indir <etiket> <no> --proje <dir> --ad <dosya_adi>
      -> <proje>/medya/<dosya_adi>.<uzantı> + <proje>/kaynakca.json kaydı

Lisans durumları: uygun · uygun-atif · dikkat (BY-SA: türev eser aynı lisansla paylaşılmalı) · kontrol (belirsiz) · red (NC/ND)
'red' adaylar listeye hiç alınmaz. 'kontrol' ve 'dikkat' adaylar kullanıcıya sorulmadan kullanılmaz.
Ağ: bulut ortamında bu sitelerin 'İzin verilen alan adları' listesinde olması gerekir (references/kurulum.md).
Pexels: anahtar ortamın 'Ağ gizli anahtarları' bölümünde api.pexels.com için Authorization başlığıyla tanımlanır
        ya da PEXELS_API_KEY ortam değişkeni. Pixabay: PIXABAY_API_KEY ortam değişkeni.
"""
import argparse, io, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

UA = {"User-Agent": "video-uretim/1.0 (YouTube belgesel arastirmasi; Claude)"}
TIMEOUT = 40


def get(url, headers=None, raw=False, deneme=5):
    pass
    for i in range(deneme):
        req = urllib.request.Request(url, headers={**UA, **(headers or {})})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                data = r.read()
            return data if raw else json.loads(data.decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or i == deneme - 1:
                raise
            bekle = int(e.headers.get("Retry-After") or 0) or 10 * (i + 1)
            print(f"  {urllib.parse.urlparse(url).netloc}: {e.code}, {bekle} sn bekleniyor...", file=sys.stderr)
            time.sleep(min(bekle + 2, 60))


def strip_html(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()


def lisans_durumu(text):
    t = (text or "").lower()
    if re.search(r"\bnc\b|non-?commercial|noncommercial|-nc", t): return "red"
    if re.search(r"\bnd\b|no-?deriv|noderiv|-nd", t): return "red"
    if re.search(r"by-sa|sharealike|share-alike|share alike", t): return "dikkat"
    if re.search(r"public domain|\bpd\b|pd-|cc0|cc-zero|publicdomain|no known (copyright )?restrictions|not copyrighted", t): return "uygun"
    if re.search(r"cc[- ]by|creative commons attribution|attribution", t): return "uygun-atif"
    if re.search(r"pexels license|pixabay (content )?license|nasa", t): return "uygun"
    return "kontrol"


# ---------------- kaynaklar ----------------
def wikimedia(q, tur, n):
    ft = "filetype:video" if tur == "video" else "filetype:bitmap"
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search", "gsrsearch": f"{q} {ft}",
        "gsrnamespace": 6, "gsrlimit": n * 2, "prop": "imageinfo",
        "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 480})
    d = get(url)
    out = []
    for pg in (d.get("query", {}).get("pages", {}) or {}).values():
        ii = (pg.get("imageinfo") or [{}])[0]
        md = ii.get("extmetadata", {})
        lic = (md.get("LicenseShortName", {}) or {}).get("value", "")
        out.append({"kaynak": "wikimedia", "baslik": pg.get("title", "").replace("File:", ""),
                    "kucuk": ii.get("thumburl") or ii.get("url"), "tam": ii.get("url"),
                    "kaynak_sayfa": ii.get("descriptionurl"), "lisans": lic,
                    "yazar": strip_html((md.get("Artist", {}) or {}).get("value", ""))[:120],
                    "tarih": strip_html((md.get("DateTimeOriginal", {}) or {}).get("value", ""))[:40],
                    "boyut": f"{ii.get('width')}x{ii.get('height')}", "tur": tur})
    return out


def loc(q, tur, n):
    if tur == "video":
        return []
    d = get("https://www.loc.gov/photos/?" + urllib.parse.urlencode({"q": q, "fo": "json", "c": n * 2}))
    out = []
    for r in d.get("results", []):
        imgs = r.get("image_url") or []
        if not imgs:
            continue
        rights = " ".join(r.get("rights", []) if isinstance(r.get("rights"), list) else [str(r.get("rights", ""))])
        out.append({"kaynak": "loc", "baslik": r.get("title", "")[:150], "kucuk": imgs[0].split("#")[0],
                    "tam": imgs[-1].split("#")[0], "kaynak_sayfa": r.get("url") or r.get("id"),
                    "lisans": rights or "LOC: haklar sayfada kontrol edilmeli", "yazar": ", ".join(r.get("contributor", []) or [])[:120],
                    "tarih": r.get("date", ""), "boyut": "", "tur": "foto"})
    return out


def nasa(q, tur, n):
    d = get("https://images-api.nasa.gov/search?" + urllib.parse.urlencode({"q": q, "media_type": "video" if tur == "video" else "image"}))
    out = []
    for it in d.get("collection", {}).get("items", [])[: n * 2]:
        dt = (it.get("data") or [{}])[0]
        links = it.get("links") or [{}]
        out.append({"kaynak": "nasa", "baslik": dt.get("title", "")[:150], "kucuk": links[0].get("href"),
                    "tam": f"nasa:{dt.get('nasa_id')}", "kaynak_sayfa": f"https://images.nasa.gov/details/{dt.get('nasa_id')}",
                    "lisans": "NASA (genellikle telifsiz; logo ve kişiler için ayrı kurallar)", "yazar": dt.get("center", ""),
                    "tarih": dt.get("date_created", "")[:10], "boyut": "", "tur": tur})
    return out


def archive(q, tur, n):
    mt = "movies" if tur == "video" else "image"
    d = get("https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
        [("q", f"({q}) AND mediatype:({mt})"), ("fl[]", "identifier"), ("fl[]", "title"), ("fl[]", "licenseurl"),
         ("fl[]", "creator"), ("fl[]", "year"), ("rows", n * 2), ("output", "json")]))
    out = []
    for doc in d.get("response", {}).get("docs", []):
        ident = doc.get("identifier")
        lic = doc.get("licenseurl") or "Internet Archive: lisans belirtilmemiş"
        out.append({"kaynak": "archive", "baslik": str(doc.get("title", ""))[:150],
                    "kucuk": f"https://archive.org/services/img/{ident}", "tam": f"archive:{ident}",
                    "kaynak_sayfa": f"https://archive.org/details/{ident}", "lisans": lic,
                    "yazar": str(doc.get("creator", ""))[:120], "tarih": str(doc.get("year", "")), "boyut": "", "tur": tur})
    return out


def pexels(q, tur, n):
    key = os.environ.get("PEXELS_API_KEY")
    hdr = {"Authorization": key} if key else {}
    if tur == "video":
        d = get("https://api.pexels.com/videos/search?" + urllib.parse.urlencode({"query": q, "per_page": n * 2}), hdr)
        items = []
        for v in d.get("videos", []):
            files = sorted([f for f in v.get("video_files", []) if (f.get("width") or 0) >= 1280], key=lambda f: f.get("width") or 0)
            if not files:
                continue
            items.append({"kaynak": "pexels", "baslik": v.get("url", "").rstrip("/").split("/")[-1][:150], "kucuk": v.get("image"),
                          "tam": files[0]["link"], "kaynak_sayfa": v.get("url"), "lisans": "Pexels License",
                          "yazar": (v.get("user") or {}).get("name", ""), "tarih": "", "boyut": f"{files[0].get('width')}x{files[0].get('height')}",
                          "sure": v.get("duration"), "tur": "video"})
        return items
    d = get("https://api.pexels.com/v1/search?" + urllib.parse.urlencode({"query": q, "per_page": n * 2}), hdr)
    return [{"kaynak": "pexels", "baslik": ph.get("alt", "")[:150], "kucuk": ph["src"]["medium"], "tam": ph["src"]["large2x"],
             "kaynak_sayfa": ph.get("url"), "lisans": "Pexels License", "yazar": ph.get("photographer", ""), "tarih": "",
             "boyut": f"{ph.get('width')}x{ph.get('height')}", "tur": "foto"} for ph in d.get("photos", [])]


def pixabay(q, tur, n):
    key = os.environ.get("PIXABAY_API_KEY")
    if not key:
        raise RuntimeError("PIXABAY_API_KEY tanımlı değil")
    base = "https://pixabay.com/api/videos/" if tur == "video" else "https://pixabay.com/api/"
    d = get(base + "?" + urllib.parse.urlencode({"key": key, "q": q, "per_page": max(3, n * 2), "safesearch": "true"}))
    out = []
    for h in d.get("hits", []):
        if tur == "video":
            v = (h.get("videos") or {}).get("large") or (h.get("videos") or {}).get("medium") or {}
            out.append({"kaynak": "pixabay", "baslik": h.get("tags", "")[:150], "kucuk": v.get("thumbnail"), "tam": v.get("url"),
                        "kaynak_sayfa": h.get("pageURL"), "lisans": "Pixabay Content License", "yazar": h.get("user", ""),
                        "tarih": "", "boyut": f"{v.get('width')}x{v.get('height')}", "sure": h.get("duration"), "tur": "video"})
        else:
            out.append({"kaynak": "pixabay", "baslik": h.get("tags", "")[:150], "kucuk": h.get("webformatURL"), "tam": h.get("largeImageURL"),
                        "kaynak_sayfa": h.get("pageURL"), "lisans": "Pixabay Content License", "yazar": h.get("user", ""),
                        "tarih": "", "boyut": f"{h.get('imageWidth')}x{h.get('imageHeight')}", "tur": "foto"})
    return out


KAYNAKLAR = {"wikimedia": wikimedia, "loc": loc, "nasa": nasa, "archive": archive, "pexels": pexels, "pixabay": pixabay}


def kolaj(adaylar, hedef):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("Pillow yok (pip install pillow); kolaj atlandı.", file=sys.stderr)
        return None
    tw, th, cols = 400, 260, 4
    rows = (len(adaylar) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 30)), (17, 17, 17))
    d = ImageDraw.Draw(sheet)
    for i, a in enumerate(adaylar):
        x, y = (i % cols) * tw, (i // cols) * (th + 30)
        try:
            im = Image.open(io.BytesIO(get(a["kucuk"], raw=True))).convert("RGB")
            im.thumbnail((tw - 8, th - 8))
            sheet.paste(im, (x + (tw - im.width) // 2, y + 30 + (th - im.height) // 2))
        except Exception as e:
            d.text((x + 10, y + 120), f"önizleme yok: {str(e)[:40]}", fill=(200, 80, 80))
        renk = {"uygun": (120, 200, 120), "uygun-atif": (120, 200, 120), "dikkat": (232, 163, 61), "kontrol": (232, 163, 61)}.get(a["durum"], (200, 80, 80))
        d.text((x + 8, y + 8), f"#{i}  {a['kaynak']}  {a['durum']}", fill=renk)
    sheet.save(hedef, quality=85)
    return hedef


def etiketle(q):
    s = re.sub(r"[^a-z0-9]+", "-", q.lower().translate(str.maketrans("çğıöşü", "cgiosu"))).strip("-")
    return s[:50] or "arama"


def cmd_ara(a):
    adaylar, hatalar = [], []
    for k in a.kaynak.split(","):
        try:
            for x in KAYNAKLAR[k.strip()](a.sorgu, a.tur, a.adet)[: a.adet]:
                x["durum"] = lisans_durumu(x["lisans"] + (" " + x["kaynak"] if x["kaynak"] in ("pexels", "pixabay", "nasa") else ""))
                if x["durum"] != "red":
                    adaylar.append(x)
        except Exception as e:
            hatalar.append(f"{k}: {e}")
    d = os.path.join(a.proje, "adaylar")
    os.makedirs(d, exist_ok=True)
    et = etiketle(a.sorgu) + ("-video" if a.tur == "video" else "")
    json.dump({"sorgu": a.sorgu, "tur": a.tur, "adaylar": adaylar, "hatalar": hatalar}, open(os.path.join(d, et + ".json"), "w"), ensure_ascii=False, indent=1)
    k = kolaj(adaylar, os.path.join(d, et + "_kolaj.jpg")) if adaylar else None
    for i, x in enumerate(adaylar):
        print(f"#{i:<2} [{x['durum']:<10}] {x['kaynak']:<9} {x['baslik'][:70]} · {x['lisans'][:40]} · {x.get('boyut','')}")
    if hatalar:
        print("HATALAR:", *hatalar, sep="\n  ")
    print(f"\netiket: {et}\nkolaj: {k}")


def tam_url(x):
    t = x["tam"]
    if t.startswith("nasa:"):
        hrefs = get(f"https://images-api.nasa.gov/asset/{t[5:]}")["collection"]["items"]
        hrefs = [h["href"] for h in hrefs]
        want = ("~orig.mp4", "~large.mp4", "~medium.mp4") if x["tur"] == "video" else ("~orig.jpg", "~large.jpg", "~orig.png")
        for w in want:
            for h in hrefs:
                if h.endswith(w):
                    return h.replace("http://", "https://")
        return hrefs[0]
    if t.startswith("archive:"):
        ident = t[8:]
        files = get(f"https://archive.org/metadata/{ident}").get("files", [])
        if x["tur"] == "video":
            mp4 = [f for f in files if f.get("name", "").lower().endswith(".mp4")]
            mp4.sort(key=lambda f: int(f.get("size", 0) or 0))
            mid = [f for f in mp4 if 5e6 < int(f.get("size", 0) or 0) < 4e8] or mp4
            if not mid:
                raise RuntimeError("mp4 dosyası yok")
            f = mid[len(mid) // 2]
        else:
            imgs = [f for f in files if f.get("name", "").lower().endswith((".jpg", ".jpeg", ".png"))]
            if not imgs:
                raise RuntimeError("görsel dosyası yok")
            f = max(imgs, key=lambda f: int(f.get("size", 0) or 0))
        return f"https://archive.org/download/{ident}/{urllib.parse.quote(f['name'])}"
    if x["kaynak"] == "wikimedia":
        t = t.split("?")[0]  # utm_* parametreleri dosya adını bozmasın
    if x["kaynak"] == "wikimedia" and x["tur"] == "foto" and "/commons/" in t and "/thumb/" not in t:
        # Orijinaller hız sınırına takılıyor; Wikimedia standart küçük boyutları (thumb.wikimedia.org) serbest.
        try:
            w = int(str(x.get("boyut", "0x0")).split("x")[0])
        except ValueError:
            w = 0
        hedef_w = 3840 if w >= 3840 else 1920
        if w > hedef_w or (w > 1920):
            rest = t.split("/commons/", 1)[1]
            ad = rest.rsplit("/", 1)[-1]
            uz = ".jpg" if ad.lower().endswith((".tif", ".tiff")) else ""
            return f"https://thumb.wikimedia.org/wikipedia/commons/thumb/{rest}/{hedef_w}px-{ad}{uz}"
    return t


def wikimedia_video_adaylari(url):
    # Orijinal video dosyaları sık sık 429 alıyor; Wikimedia'nın hazır kopyaları (transcoded) daha erişilebilir.
    u = url.split("?")[0]
    if "/commons/" not in u or "/transcoded/" in u:
        return [u]
    rest = u.split("/commons/", 1)[1]
    ad = rest.rsplit("/", 1)[-1]
    base = f"https://upload.wikimedia.org/wikipedia/commons/transcoded/{rest}/{ad}"
    return [base + ".1080p.vp9.webm", base + ".720p.vp9.webm", base + ".480p.vp9.webm", u]


def cmd_indir(a):
    d = json.load(open(os.path.join(a.proje, "adaylar", a.etiket + ".json")))
    x = d["adaylar"][a.no]
    if x["durum"] in ("kontrol", "dikkat") and not a.onayli:
        sys.exit(f"Lisans durumu '{x['durum']}': {x['lisans']} — kullanıcı onayı olmadan indirilmez (--onayli).")
    url = tam_url(x)
    if x["kaynak"] == "wikimedia" and x["tur"] == "video":
        for aday in wikimedia_video_adaylari(url):
            try:
                req = urllib.request.Request(aday, headers=UA, method="HEAD")
                urllib.request.urlopen(req, timeout=TIMEOUT).close()
                url = aday
                break
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    continue
                url = aday  # 429 vb.: aşağıdaki indirme döngüsü bekleyip yeniden dener
                break
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower().replace(".jpeg", ".jpg") or (".mp4" if x["tur"] == "video" else ".jpg")
    md = os.path.join(a.proje, "medya")
    os.makedirs(md, exist_ok=True)
    hedef = os.path.join(md, a.ad + ext)
    pass
    for i in range(6):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=300) as r, open(hedef, "wb") as f:
                while True:
                    b = r.read(1 << 20)
                    if not b:
                        break
                    f.write(b)
            break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or i == 5:
                raise
            bekle = int(e.headers.get("Retry-After") or 0) or 15 * (i + 1)
            print(f"  indirme {e.code}, {bekle} sn bekleniyor...", file=sys.stderr)
            time.sleep(min(bekle + 2, 90))
    if x["tur"] == "foto":  # çok büyük görselleri 2400 px'e küçült
        try:
            from PIL import Image
            im = Image.open(hedef)
            if max(im.size) > 2400:
                im.thumbnail((2400, 2400)); im.convert("RGB").save(hedef, quality=92)
        except Exception:
            pass
    kf = os.path.join(a.proje, "kaynakca.json")
    kay = json.load(open(kf)) if os.path.exists(kf) else []
    kay.append({"dosya": os.path.relpath(hedef, a.proje), **{k: x.get(k) for k in ("baslik", "yazar", "lisans", "durum", "kaynak", "kaynak_sayfa", "tarih")}})
    json.dump(kay, open(kf, "w"), ensure_ascii=False, indent=1)
    print(f"indirildi: {hedef} ({os.path.getsize(hedef)//1024} KB) · {x['lisans']}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    s1 = sp.add_parser("ara"); s1.add_argument("sorgu"); s1.add_argument("--proje", required=True)
    s1.add_argument("--tur", default="foto", choices=["foto", "video"]); s1.add_argument("--kaynak", default="wikimedia,loc,nasa,archive")
    s1.add_argument("--adet", type=int, default=6)
    s2 = sp.add_parser("indir"); s2.add_argument("etiket"); s2.add_argument("no", type=int); s2.add_argument("--proje", required=True)
    s2.add_argument("--ad", required=True); s2.add_argument("--onayli", action="store_true")
    a = ap.parse_args()
    cmd_ara(a) if a.cmd == "ara" else cmd_indir(a)
