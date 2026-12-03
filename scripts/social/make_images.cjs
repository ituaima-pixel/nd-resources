#!/usr/bin/env node
// Social post pictures for new guides and news posts: 1080x1350 (Instagram and Facebook feed, 4:5)
// and 1080x1080 (square), in the site's colours, with the page's first illustration.
//   node scripts/social/make_images.cjs <out-dir> <id> [<id> ...]
// <id> is a guide id (from site/guides.json) or news/<id> (from site/news.json).
// Needs Playwright (in Claude's cloud sessions: require('playwright') works as is).
// The captions are written by the daily digest task; see scripts/social/README.md.

const fs = require("fs");
const path = require("path");
const SRC = path.join(__dirname, "..", "..", "site");
const guides = JSON.parse(fs.readFileSync(path.join(SRC, "guides.json"), "utf8"));
const news = JSON.parse(fs.readFileSync(path.join(SRC, "news.json"), "utf8"));
const NEWS_CATS = { stories: "Inspiring stories", nhs: "NHS and health", policy: "Policy", research: "Research", education: "School and SEND", work: "Work", community: "Community" };
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const font = (f) => "data:font/woff2;base64," + fs.readFileSync(path.join(SRC, "fonts", f)).toString("base64");

function info(id) {
  if (id.startsWith("news/")) {
    const n = news.find((x) => x.id === id.slice(5));
    if (!n) throw new Error("No news post " + id);
    return { title: n.title, label: "News: " + (NEWS_CATS[n.category] || "UK"), art: n.image || (n.category === "stories" ? "community-gathering" : "home-signpost"), url: `neurodivergentresources.co.uk/news/${n.id}/` };
  }
  const g = guides.find((x) => x.id === id);
  if (!g) throw new Error("No guide " + id);
  const art = ((g.sections || []).map((x) => x.html).join(" ").match(/\/images\/illustrations\/([a-z0-9-]+)\.svg/) || [])[1] || "home-signpost";
  return { title: g.title, label: g.parent === "professionals" ? "Guide for professionals" : "Free guide", art, url: `neurodivergentresources.co.uk/${g.parent}/${g.hub ? g.hub + "/" : ""}${g.id}/` };
}

function card(x, w, h) {
  const artFile = path.join(SRC, "images", "illustrations", x.art + ".svg");
  const art = fs.existsSync(artFile) ? fs.readFileSync(artFile, "utf8") : "";
  const mark = fs.readFileSync(path.join(SRC, "favicon.svg"), "utf8");
  const big = h > w;
  return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face { font-family: Lexend; font-weight: 400 600; src: url(${font("lexend.woff2")}) format("woff2"); }
@font-face { font-family: Atkinson; font-weight: 400; src: url(${font("atkinson-hyperlegible-400.woff2")}) format("woff2"); }
html, body { margin: 0; width: ${w}px; height: ${h}px; overflow: hidden; }
body { background: #f5f4ef; color: #1f2b33; font-family: Atkinson, Verdana, sans-serif; display: flex; flex-direction: column; }
.art { background: #dcebe9; flex: 1 1 auto; display: flex; align-items: center; justify-content: center; padding: 40px; min-height: 0; }
.art svg { width: 100%; height: 100%; max-height: ${big ? 640 : 470}px; }
.text { padding: ${big ? "56px 72px 60px" : "40px 64px 44px"}; border-top: 16px solid #2c6a66; }
.label { font: 600 28px Lexend, sans-serif; color: #2c6a66; text-transform: uppercase; letter-spacing: .06em; }
h1 { font: 600 ${x.title.length > 70 ? (big ? 52 : 44) : big ? 62 : 52}px/1.15 Lexend, sans-serif; margin: 18px 0 ${big ? 40 : 26}px; }
.brand { display: flex; align-items: center; gap: 16px; font: 600 32px Lexend, sans-serif; }
.brand svg { width: 54px; height: 54px; }
.brand span { color: #55626a; font: 400 26px Atkinson, sans-serif; margin-left: 6px; }
</style></head><body>${art ? `<div class="art">${art}</div>` : ""}<div class="text"><div class="label">${esc(x.label)}</div><h1>${esc(x.title)}</h1>
<div class="brand">${mark}ND Resources<span>Link in bio</span></div></div></body></html>`;
}

(async () => {
  const [out, ...ids] = process.argv.slice(2);
  if (!out || !ids.length) { console.error("Usage: make_images.cjs <out-dir> <id> [<id> ...]"); process.exit(1); }
  fs.mkdirSync(out, { recursive: true });
  const { chromium } = require("playwright");
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const id of ids) {
    const x = info(id);
    const slug = id.replace(/[^a-z0-9]+/gi, "-");
    for (const [w, h, name] of [[1080, 1350, "portrait"], [1080, 1080, "square"]]) {
      await page.setViewportSize({ width: w, height: h });
      await page.setContent(card(x, w, h), { waitUntil: "load" });
      await page.evaluate(() => document.fonts.ready);
      const f = path.join(out, `${slug}-${name}.png`);
      await page.screenshot({ path: f });
      console.log(f);
    }
  }
  await browser.close();
})();
