"""Downloads product photo candidates listed in scripts/photo_fetch.json ([id, url, referer])
into photo-candidates/<id>.<ext> so they can be checked before use. Run by find-covers.yml on a branch."""
import json, os, urllib.request
os.makedirs("photo-candidates", exist_ok=True)
for pid, url, ref in json.load(open("scripts/photo_fetch.json")):
    try:
        if url.startswith("page:"):  # a product page: use its og:image
            import re, html as H
            page = urllib.request.urlopen(urllib.request.Request(url[5:], headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "replace")
            m = re.search(r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)', page) or re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image', page)
            if not m:
                raise ValueError("no og:image")
            ref, url = url[5:], H.unescape(m.group(1))
            if url.startswith("//"): url = "https:" + url
            print("  og:image", url)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Referer": ref})
        data = urllib.request.urlopen(req, timeout=30).read()
        ext = "png" if data[:8] == b"\x89PNG\r\n\x1a\n" else "webp" if data[8:12] == b"WEBP" else "avif" if b"ftypavif" in data[:32] else "jpg"
        open(f"photo-candidates/{pid}.{ext}", "wb").write(data)
        print("OK", pid, len(data), ext)
    except Exception as e:
        print("FAILED", pid, e)
