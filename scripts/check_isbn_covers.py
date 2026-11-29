"""Try known cover sources for a list of ISBNs (scripts/cover_check.json) and save every hit
to cover-candidates/ so a person can check them before books go into the shop."""
import json, os, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (nd-resources cover check)"}
OUT = "cover-candidates"; os.makedirs(OUT, exist_ok=True)
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
            d = r.read()
        if len(d) > 3000 and (d[:2] == b"\xff\xd8" or d[:4] == b"\x89PNG" or d[8:12] == b"WEBP"):
            return d
    except Exception as e:
        print("   ", u[:70], e)
report = []
for b in json.load(open("scripts/cover_check.json")):
    i = b["isbn"]; hits = []
    srcs = [("nile", f"https://images.thenile.io/r1000/{i}.jpg"),
            ("ol", f"https://covers.openlibrary.org/b/isbn/{i}-L.jpg?default=false"),
            ("bookshop", f"https://images-us.bookshop.org/ingram/{i}.jpg")]
    try:
        items = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://www.googleapis.com/books/v1/volumes?q=isbn:{i}", headers=UA), timeout=30).read()).get("items", [])
        for it in items[:1]:
            t = it.get("volumeInfo", {}).get("imageLinks", {}).get("thumbnail")
            if t: srcs.append(("gb", t.replace("http://", "https://").replace("&edge=curl", "")))
    except Exception as e:
        print("   GB", e)
    for name, u in srcs:
        d = get(u)
        if d:
            open(f"{OUT}/{b['id']}__{name}.jpg", "wb").write(d); hits.append({"src": name, "url": u, "bytes": len(d)})
    print(b["id"], [h["src"] for h in hits])
    report.append({**b, "hits": hits})
json.dump(report, open(f"{OUT}/report.json", "w"), indent=1)
