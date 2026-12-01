"""Temporary: checks each Amazon UK link in scripts/amazon_check.json ([id, kind, url]) is a live listing
that can be bought (so it can earn commission). Writes cover-candidates/amazon-report.json."""
import json, os, re, time, urllib.request, random
os.makedirs("cover-candidates", exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
rep = []
for pid, kind, url in json.load(open("scripts/amazon_check.json")):
    r = {"id": pid, "kind": kind, "url": url}
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-GB,en;q=0.9", "Accept": "text/html"})
            resp = urllib.request.urlopen(req, timeout=30)
            html = resp.read().decode("utf-8", "replace")
            r["final"] = resp.geturl()
            if "captcha" in html.lower() and "productTitle" not in html:
                r["status"] = "captcha"; time.sleep(5 + random.random() * 5); continue
            t = re.search(r'id="productTitle"[^>]*>\s*([^<]+)', html)
            r["title"] = t.group(1).strip()[:150] if t else ""
            r["unavailable"] = bool(re.search(r"Currently unavailable|We don't know when or if this item will be back in stock", html))
            r["has_buy"] = ('id="add-to-cart-button"' in html) or ('id="buy-now-button"' in html) or ("See All Buying Options" in html)
            r["page_not_found"] = "Sorry! We couldn't find that page" in html or "Page Not Found" in html
            r["search_results"] = len(re.findall(r'data-component-type="s-search-result"', html)) if "/s?" in url else None
            r["status"] = "ok"
            break
        except Exception as e:
            r["status"] = "error: %s" % e
            if "404" in str(e): r["page_not_found"] = True; break
            time.sleep(3)
    rep.append(r); print(pid, r.get("status"), r.get("unavailable"), r.get("has_buy"), r.get("page_not_found"))
    time.sleep(1.5 + random.random() * 1.5)
json.dump(rep, open("cover-candidates/amazon-report.json", "w"), indent=1)
