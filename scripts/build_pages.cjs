// Builds the website that gets uploaded, in public/.
//
// The site is still one page (site/index.html) that draws itself from products.json,
// resources.json and site.json. This script opens that page in a headless browser for
// every address (home, /shop/, /families/, /professionals/, /about/, guides such as
// /professionals/<guide-id>/ from guides.json, and /books/<id>/),
// saves the finished page as its own HTML file, and adds the details search engines
// read: a unique title and description, a canonical link, social sharing tags and
// schema.org data. It also writes sitemap.xml and robots.txt.
//
// Adding a book only needs a new entry in site/products.json; its page appears on the next deploy.
//
// Run: node scripts/build_pages.cjs   (needs playwright or playwright-core and a Chrome/Chromium)

const fs = require("fs");
const path = require("path");
const http = require("http");

const ROOT = path.resolve(__dirname, "..");
const SRC = path.join(ROOT, "site");
const OUT = path.join(ROOT, "public");
const ORIGIN = "https://www.neurodivergentresources.co.uk";
const SITE_NAME = "ND Resources";

let chromium;
try { ({ chromium } = require("playwright-core")); } catch (e) { ({ chromium } = require("playwright")); }

const readJson = (f) => JSON.parse(fs.readFileSync(path.join(SRC, f), "utf8"));
const products = readJson("products.json");
const guides = fs.existsSync(path.join(SRC, "guides.json")) ? readJson("guides.json") : [];
const template = fs.readFileSync(path.join(SRC, "index.html"), "utf8");

const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const clip = (s, n = 158) => { s = String(s || "").replace(/\s+/g, " ").trim(); if (s.length <= n) return s; const cut = s.slice(0, n - 1); return cut.slice(0, cut.lastIndexOf(" ")).replace(/[,.;:]$/, "") + "…"; };
const AUD = { parents: "parents and carers", adults: "autistic and ADHD adults", children: "children", professionals: "professionals", prescribing: "prescribers", ocd: "people affected by OCD", tics: "people with tics and Tourette syndrome", pda: "PDA families and adults", families: "individuals and families", sensory: "sensory and calm tools", "executive-function": "executive function aids", "emotions-communication": "emotions and communication aids", sleep: "sleep and comfort", "focus-work": "focus and work", "professional-tools": "professionals" };
const jsonLd = (o) => '<script type="application/ld+json">' + JSON.stringify(o).replace(/</g, "\\u003c") + "</script>";
const crumbs = (items) => ({ "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: items.map(([name, url], i) => ({ "@type": "ListItem", position: i + 1, name, item: ORIGIN + url })) });
function authors(a) {
  return String(a || "").split(/\s*(?:,|;|&|\band\b)\s*/).map((x) => x.trim()).filter((x) => x && !/^(et al\.?|ed\.?|eds\.?)$/i.test(x)).map((name) => ({ "@type": "Person", name }));
}

// "27 November 2026" -> "2026-11-27" (the date a guide was last checked)
function isoDate(d) { const t = Date.parse(d + " UTC"); return isNaN(t) ? undefined : new Date(t).toISOString().slice(0, 10); }
// Google shows about 60 characters of a title: use the first version that fits, else the shortest
function fitTitle(options) {
  options = options.filter(Boolean).map((t) => t.replace(/ \| ND Resources \| ND Resources$/, " | ND Resources"));
  return options.find((t) => t.length <= 65) || options.reduce((a, b) => (b.length < a.length ? b : a));
}
const books = products.filter((p) => p.kind === "book");
const items = products.filter((p) => p.kind === "product"); // non-book Amazon products (sensory tools, timers...)
const shopItems = books.concat(items);
const pUrl = (p) => `/${p.kind === "product" ? "products" : "books"}/${encodeURIComponent(p.id)}/`;
const ORG = { "@type": "Organization", "@id": ORIGIN + "/#org", name: SITE_NAME, legalName: "One Medic Ltd", url: ORIGIN + "/", logo: ORIGIN + "/icon-512.png", email: "hello@neurodivergentresources.co.uk", areaServed: "GB", sameAs: ["https://forum.neurodivergentresources.co.uk/"] };

// Shop categories, each with its own page at /shop/<id>/ (the ids match the shop filters and "audience" in products.json)
const SHOP_CATS = [
  { id: "parents", name: "Books for parents and carers", title: "Autism and ADHD books for parents and carers | ND Resources", description: "{n} recommended books for parents and carers of autistic and ADHD children: understanding your child, school, anxiety, PDA and everyday life. UK links." },
  { id: "adults", name: "Books for autistic and ADHD adults", title: "Books for autistic and ADHD adults | ND Resources", description: "{n} recommended books for autistic and ADHD adults, including AuDHD, late diagnosis, women and girls, and lived experience. Plain-language summaries." },
  { id: "children", name: "Books for neurodivergent children", title: "Books for autistic and ADHD children | ND Resources", description: "{n} recommended books written for autistic and ADHD children and teens, including feelings, anxiety, OCD and tics. Plain-language summaries for parents." },
  { id: "professionals", name: "Autism and ADHD books for professionals", title: "Autism and ADHD books for professionals | ND Resources", description: "{n} recommended books for clinicians, teachers, SENCOs and therapists on autism and ADHD assessment, diagnosis, therapy, education and neuro-affirming practice." },
  { id: "prescribing", name: "Books on prescribing medication", title: "Non-medical prescribing and ADHD medication books | ND Resources", description: "{n} recommended books for non-medical prescribers (V300) and clinicians: pharmacology, formularies, consultation skills and mental health and ADHD prescribing." },
  { id: "ocd", name: "OCD books", title: "Best OCD books for adults, children, parents and clinicians", description: "{n} recommended books on OCD: self-help and memoirs, books for children and teens, guides for parents, clinician manuals, and OCD with autism." },
  { id: "tics", name: "Tics and Tourette syndrome books", title: "Tics and Tourette syndrome books | ND Resources", description: "{n} recommended books on tics and Tourette syndrome: books for children and teens, guides for parents, therapy manuals and lived experience, including with autism and ADHD." },
  { id: "pda", name: "PDA and demand avoidance books", title: "PDA books: pathological demand avoidance for parents, schools and adults | ND Resources", description: "{n} recommended books on PDA (pathological demand avoidance): low-demand parenting, guides for schools, books for children and PDAers' own experiences." },
  { id: "sensory", name: "Sensory and calm tools", title: "Sensory tools for autism and ADHD: ear defenders, chews, fidgets | ND Resources", description: "{n} well-reviewed sensory and calm tools for autistic and ADHD children and adults: ear defenders, Loop ear plugs, weighted items, chews, fidgets, calm spaces, balance boards, crash pads and body-signal reminders." },
  { id: "executive-function", name: "Executive function aids", title: "ADHD executive function aids: visual timers and planners | ND Resources", description: "{n} executive function aids for ADHD: Time Timer and other visual timers, routine charts, planners, item trackers and pill organisers. UK links." },
  { id: "emotions-communication", name: "Emotions and communication aids", title: "Feelings cards, emotion wheels and visual schedules | ND Resources", description: "{n} emotions and communication aids for autistic and ADHD children and adults: feelings cards and toys, feelings wheels, visual timetables and conversation cards." },
  { id: "sleep", name: "Sleep and comfort products", title: "Sleep aids for autistic and ADHD children and adults | ND Resources", description: "{n} sleep and comfort products: wake-up lights, sleep trainer clocks, white noise, blackout sleep masks, ear plugs, weighted blankets and seamless socks." },
  { id: "focus-work", name: "Focus and work aids", title: "ADHD focus aids: noise cancelling and movement at work | ND Resources", description: "{n} focus and work aids for ADHD and autistic adults and students: noise-cancelling headphones, ear plugs, wobble cushions, ball chairs and under-desk pedals." },
  { id: "professional-tools", name: "Tools for professionals", title: "Therapy cards and clinic kit for autism and ADHD | ND Resources", description: "{n} tools for clinicians, therapists and teachers: Blob cards, strengths cards, feelings wheels, fidget kits and feelings play sets." },
];

// Every page: address, title, description, extra schema.org data
const pages = [
  {
    url: "/", title: "ND Resources: autism and ADHD books and resources (UK)",
    description: "Clear, calm resources and recommended books about autism and ADHD for neurodivergent people, families and professionals in the UK.",
    ld: [{ "@context": "https://schema.org", "@graph": [ORG, { "@type": "WebSite", "@id": ORIGIN + "/#site", name: SITE_NAME, url: ORIGIN + "/", inLanguage: "en-GB", publisher: { "@id": ORIGIN + "/#org" }, potentialAction: { "@type": "SearchAction", target: { "@type": "EntryPoint", urlTemplate: ORIGIN + "/search/?q={search_term_string}" }, "query-input": "required name=search_term_string" } }] }],
  },
  {
    url: "/shop/", title: "Autism and ADHD books, sensory tools and aids | ND Resources",
    description: `${books.length} recommended books and ${items.length} everyday products for autism, ADHD, OCD and Tourette syndrome: sensory tools, visual timers, feelings cards and more.`,
    ld: [crumbs([["Home", "/"], ["Shop", "/shop/"]]), { "@context": "https://schema.org", "@type": "ItemList", name: "Shop categories: books and products for autism and ADHD", itemListElement: SHOP_CATS.filter((c) => shopItems.some((p) => (p.audience || []).includes(c.id))).map((c, i) => ({ "@type": "ListItem", position: i + 1, url: `${ORIGIN}/shop/${c.id}/`, name: c.name })) }],
  },
  ...SHOP_CATS.filter((c) => shopItems.some((p) => (p.audience || []).includes(c.id))).map((c) => {
    const list = shopItems.filter((p) => (p.audience || []).includes(c.id));
    const url = `/shop/${c.id}/`;
    return {
      url, title: c.title, description: clip(c.description.replace("{n}", list.length)),
      ld: [crumbs([["Home", "/"], ["Shop", "/shop/"], [c.name, url]]), { "@context": "https://schema.org", "@type": "ItemList", name: c.name, itemListElement: list.map((p, i) => ({ "@type": "ListItem", position: i + 1, url: ORIGIN + pUrl(p), name: p.title })) }],
    };
  }),
  {
    url: "/families/", title: "Autism and ADHD help for individuals and families | ND Resources",
    description: "Free, trusted UK links for autistic and ADHD people and their families: after a diagnosis, waiting for an assessment, school support and where to get help now.",
    ld: [crumbs([["Home", "/"], ["For you and your family", "/families/"]])],
  },
  {
    url: "/professionals/", title: "Autism and ADHD resources for UK professionals | ND Resources",
    description: "UK-focused guidance, neuro-affirming practice principles and recommended books for teachers, SENCOs, clinicians, therapists and support workers.",
    ld: [crumbs([["Home", "/"], ["For professionals", "/professionals/"]])],
  },
  {
    url: "/search/", title: "Search | ND Resources", noindex: true,
    description: "Search every guide, recommended book and free link on ND Resources.",
    ld: [crumbs([["Home", "/"], ["Search", "/search/"]])],
  },
  {
    url: "/community/", title: "Neurodivergent community forum | ND Resources",
    description: "A free, private, moderated forum for autistic, ADHD and neurodivergent adults in the UK, with a separate space for parents and carers. No proof of diagnosis needed.",
    ld: [crumbs([["Home", "/"], ["Community", "/community/"]]), { "@context": "https://schema.org", "@type": "VideoObject", name: "How to use the ND Resources community forum", description: "A calm short video guide to joining and using the ND Resources community forum: signing up with a nickname, approval, categories, posting, private messages, reporting a worry, urgent help and privacy. British English voiceover with subtitles.", thumbnailUrl: ORIGIN + "/media/forum-how-to-poster.jpg", uploadDate: "2026-11-29", duration: "PT1M36S", contentUrl: ORIGIN + "/media/forum-how-to.mp4", inLanguage: "en-GB", publisher: { "@type": "Organization", name: SITE_NAME, url: ORIGIN + "/" } }],
  },
  {
    url: "/community/privacy/", title: "Forum privacy notice | ND Resources",
    description: "How the ND Resources community forum collects, uses and protects your information under UK GDPR, and how to use your rights.",
    ld: [crumbs([["Home", "/"], ["Community", "/community/"], ["Privacy notice", "/community/privacy/"]])],
  },
  {
    url: "/about/", title: "About ND Resources: who we are and how to contact us",
    description: "ND Resources is run by One Medic Ltd in the UK. Who we are, how we write our guides, how the site is paid for, and how to contact us.",
    ld: [crumbs([["Home", "/"], ["About", "/about/"]]), { "@context": "https://schema.org", "@graph": [ORG, { "@type": "AboutPage", "@id": ORIGIN + "/about/#page", url: ORIGIN + "/about/", name: "About ND Resources", inLanguage: "en-GB", about: { "@id": ORIGIN + "/#org" }, publisher: { "@id": ORIGIN + "/#org" } }] }],
  },
  ...guides.map((g) => {
    const hub = g.hub ? guides.find((x) => x.id === g.hub && x.parent === g.parent) : null;
    const url = `/${g.parent}/${hub ? encodeURIComponent(hub.id) + "/" : ""}${encodeURIComponent(g.id)}/`;
    const parentName = g.parent === "professionals" ? "For professionals" : "For you and your family";
    const article = { "@context": "https://schema.org", "@type": "Article", headline: g.title, description: g.description, url: ORIGIN + url, inLanguage: "en-GB", publisher: { "@id": ORIGIN + "/#org" }, isPartOf: { "@id": ORIGIN + "/#site" }, citation: (g.sources || []).map((s) => s.url), dateModified: isoDate(g.checked), author: { "@id": ORIGIN + "/#org" }, image: g.image ? ORIGIN + g.image : undefined };
    return { url, title: g.metaTitle ? fitTitle([`${g.metaTitle} | ${SITE_NAME}`, g.metaTitle.replace(/ \| ND Resources$/, "")]) : `${g.title} | ${SITE_NAME}`, description: clip(g.description), ld: [article, crumbs([["Home", "/"], [parentName, `/${g.parent}/`], ...(hub ? [[hub.title, `/${g.parent}/${hub.id}/`]] : []), [g.title, url]])] };
  }),
  ...items.map((p) => {
    const url = pUrl(p);
    const cat = SHOP_CATS.find((c) => (p.audience || []).includes(c.id));
    const title = fitTitle([`${p.title} | ${cat ? cat.name : "Shop"} | ${SITE_NAME}`, `${p.title} | ${SITE_NAME}`, p.title]);
    let description = (p.summary || p.title).replace(/\s*$/, "");
    description = clip(description + (/[.!?]$/.test(description) ? "" : ".") + ` Recommended for ${p.bestFor ? p.bestFor.toLowerCase() : "autistic and ADHD people"}${cat ? " in our " + cat.name.toLowerCase() : ""}. Buy on Amazon UK.`);
    const image = p.photo && fs.existsSync(path.join(SRC, "images", p.id + ".jpg")) ? `${ORIGIN}/images/${p.id}.jpg` : null;
    const thing = { "@context": "https://schema.org", "@type": "CreativeWork", name: p.title, url: ORIGIN + url, description: p.summary || undefined, genre: p.topic || undefined, image: image || undefined, inLanguage: "en-GB" };
    return { url, title, description, image, ld: [thing, crumbs([["Home", "/"], ["Shop", "/shop/"], ...(cat ? [[cat.name, `/shop/${cat.id}/`]] : []), [p.title, url]])] };
  }),
  ...products.filter((p) => p.kind !== "product").map((p) => {
    const url = `/books/${encodeURIComponent(p.id)}/`;
    const by = p.author ? ` by ${p.author}` : "";
    const author1 = p.author ? String(p.author).split(/\s*(?:,|;|&|\band\b)\s*/)[0].replace(/\s*\(eds?\.?\)$/i, "") : "";
    const title = fitTitle([`${p.title}${by} | ${SITE_NAME}`, author1 ? `${p.title} by ${author1} | ${SITE_NAME}` : "", `${p.title} | ${SITE_NAME}`, p.title]);
    const forWho = (p.audience || []).map((a) => AUD[a] || a);
    let description = p.summary || `${p.title}${by}${p.subtitle ? ": " + p.subtitle : ""}.`;
    if (description.length < 110) description = description.replace(/\s*$/, "") + (/[.!?]$/.test(description.trim()) ? "" : ".") + (by && !description.includes(author1) ? ` A book${by}` : " A book") + (forWho.length ? ` recommended for ${forWho.join(", ")}.` : ".");
    description = clip(description);
    const image = p.kind === "book" && fs.existsSync(path.join(SRC, "images", p.id + ".jpg")) ? `${ORIGIN}/images/${p.id}.jpg` : null;
    const book = {
      "@context": "https://schema.org", "@type": p.kind === "book" ? "Book" : "CreativeWork",
      name: p.title, url: ORIGIN + url, description: p.summary || undefined,
      alternativeHeadline: p.subtitle || undefined,
      author: authors(p.author).length ? authors(p.author) : undefined,
      publisher: p.publisher ? { "@type": "Organization", name: p.publisher } : undefined,
      isbn: p.isbn || undefined, numberOfPages: Number(p.pages) || undefined, bookEdition: p.edition || undefined,
      genre: p.topic || undefined, keywords: (p.tags || []).join(", ") || undefined,
      audience: forWho.length ? { "@type": "Audience", audienceType: forWho.join(", ") } : undefined,
      image: image || undefined, inLanguage: "en",
    };
    return { url, title, description, image, type: "book", ld: [book, crumbs([["Home", "/"], ["Shop", "/shop/"], [p.title, url]])] };
  }),
];

function headTags(pg) {
  const canonical = ORIGIN + pg.url;
  return [
    pg.noindex ? `<meta name="robots" content="noindex, follow">` : "",
    `<link rel="canonical" href="${esc(canonical)}">`,
    `<meta property="og:site_name" content="${SITE_NAME}">`,
    `<meta property="og:locale" content="en_GB">`,
    `<meta property="og:type" content="${pg.type === "book" ? "book" : "website"}">`,
    `<meta property="og:title" content="${esc(pg.title)}">`,
    `<meta property="og:description" content="${esc(pg.description)}">`,
    `<meta property="og:url" content="${esc(canonical)}">`,
    pg.image ? `<meta property="og:image" content="${esc(pg.image)}">` : "",
    `<meta name="twitter:card" content="${pg.image ? "summary" : "summary"}">`,
    ...pg.ld.map(jsonLd),
  ].filter(Boolean).join("\n");
}

function finish(html, pg) {
  html = html.replace(/<title>[\s\S]*?<\/title>/, `<title>${esc(pg.title)}</title>`);
  html = html.replace(/<meta name="description"[^>]*>/, `<meta name="description" content="${esc(pg.description)}">`);
  html = html.replace(/<\/head>/, headTags(pg) + "\n</head>");
  html = html.replace(/ data-rendered="1"/, "");
  return "<!doctype html>\n" + html.replace(/^<!doctype html>\s*/i, "");
}

function copyDir(from, to) {
  fs.mkdirSync(to, { recursive: true });
  for (const e of fs.readdirSync(from, { withFileTypes: true })) {
    const a = path.join(from, e.name), b = path.join(to, e.name);
    if (e.isDirectory()) copyDir(a, b); else fs.copyFileSync(a, b);
  }
}

const TYPES = { ".html": "text/html", ".json": "application/json", ".jpg": "image/jpeg", ".png": "image/png", ".svg": "image/svg+xml", ".css": "text/css", ".js": "text/javascript" };
function serve() {
  const server = http.createServer((req, res) => {
    const p = decodeURIComponent(new URL(req.url, "http://x").pathname);
    const file = path.join(SRC, p);
    if (file.startsWith(SRC) && fs.existsSync(file) && fs.statSync(file).isFile() && !p.endsWith(".html")) {
      res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
      return fs.createReadStream(file).pipe(res);
    }
    res.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
    res.end(template); // every address gets the same page; its script picks the view from the address
  });
  return new Promise((r) => server.listen(0, "127.0.0.1", () => r(server)));
}

(async () => {
  fs.rmSync(OUT, { recursive: true, force: true });
  copyDir(SRC, OUT);
  const server = await serve();
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {});
  const ctx = await browser.newContext();
  // Outside requests (fonts) are not needed to draw the page
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, (r) => r.abort());
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  const out = [];
  for (const pg of pages) {
    await page.goto(base + pg.url, { waitUntil: "domcontentloaded" });
    await page.waitForSelector("html[data-rendered]", { timeout: 15000 });
    const html = await page.evaluate(() => {
      const view = document.getElementById("view"), h1 = view.querySelector("h1");
      if (!h1 || /not found/i.test(h1.textContent)) return null;
      view.setAttribute("data-prerendered", "1");
      return document.documentElement.outerHTML;
    });
    if (!html) throw new Error("Page did not render: " + pg.url);
    out.push([pg, finish(html, pg)]);
  }
  await browser.close();
  server.close();
  if (errors.length) throw new Error("Script errors while building pages:\n" + errors.join("\n"));

  for (const [pg, html] of out) {
    const dir = path.join(OUT, decodeURIComponent(pg.url));
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, "index.html"), html);
  }

  fs.writeFileSync(path.join(OUT, "sitemap.xml"),
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    pages.filter((pg) => !pg.noindex).map((pg) => `  <url><loc>${esc(ORIGIN + pg.url)}</loc></url>`).join("\n") + "\n</urlset>\n");
  fs.writeFileSync(path.join(OUT, "robots.txt"),
    "User-agent: *\nAllow: /\nDisallow: /old-wordpress/\n\nSitemap: " + ORIGIN + "/sitemap.xml\n");

  console.log(`Built ${out.length} pages, sitemap.xml and robots.txt in public/`);
})().catch((e) => { console.error(e); process.exit(1); });
