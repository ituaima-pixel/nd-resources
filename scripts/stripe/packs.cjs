// Creates (or updates) the Stripe products, prices and payment links for the paid printable packs in site/packs.json,
// and writes each payment link back into packs.json ("payLink"). Safe to run again: it reuses what already exists.
// A price change in packs.json makes a new price and a new payment link, and switches the old link off.
//
// Needs STRIPE_SECRET_KEY: a restricted key with write access to Products, Prices and Payment Links only.
// Run by the "Stripe printable packs" workflow (Actions tab), never automatically.
const fs = require("fs");
const path = require("path");

const KEY = process.env.STRIPE_SECRET_KEY;
if (!KEY) { console.error("STRIPE_SECRET_KEY is not set (add it as a GitHub secret)."); process.exit(1); }
const FILE = path.join(__dirname, "../../site/packs.json");
const SITE = "https://www.neurodivergentresources.co.uk";
const data = JSON.parse(fs.readFileSync(FILE, "utf8"));

function form(obj, prefix, out = []) {
  for (const [k, v] of Object.entries(obj)) {
    const key = prefix ? `${prefix}[${k}]` : k;
    if (v && typeof v === "object") form(v, key, out);
    else if (v !== undefined) out.push(encodeURIComponent(key) + "=" + encodeURIComponent(String(v)));
  }
  return out;
}
async function stripe(method, url, body) {
  const r = await fetch("https://api.stripe.com/v1/" + url, {
    method, headers: { Authorization: "Bearer " + KEY, "Content-Type": "application/x-www-form-urlencoded", "Stripe-Version": "2024-06-20" },
    body: body ? form(body).join("&") : undefined,
  });
  const j = await r.json();
  if (!r.ok) throw new Error(`${method} ${url}: ${r.status} ${j.error && j.error.message}`);
  return j;
}
async function listAll(url) {
  let out = [], after = "";
  for (;;) {
    const j = await stripe("GET", url + (url.includes("?") ? "&" : "?") + "limit=100" + (after ? "&starting_after=" + after : ""));
    out = out.concat(j.data);
    if (!j.has_more) return out;
    after = j.data[j.data.length - 1].id;
  }
}

(async () => {
  const mode = KEY.startsWith("sk_test") || KEY.startsWith("rk_test") ? "TEST" : "LIVE";
  console.log(`Stripe ${mode} mode`);
  const products = await listAll("products?active=true");
  const links = await listAll("payment_links?active=true");
  for (const pack of data.packs) {
    if (!pack.price) continue;
    let prod = products.find((p) => p.metadata && p.metadata.nd_pack === pack.id);
    const name = "ND Resources printable: " + pack.title;
    if (!prod) {
      prod = await stripe("POST", "products", { name, description: pack.blurb, metadata: { nd_pack: pack.id }, url: SITE + "/printables/" });
      console.log("made product", prod.id, pack.id);
    } else if (prod.name !== name || prod.description !== pack.blurb) {
      prod = await stripe("POST", "products/" + prod.id, { name, description: pack.blurb });
    }
    const prices = await listAll(`prices?product=${prod.id}&active=true`);
    let price = prices.find((p) => p.unit_amount === pack.price && p.currency === "gbp" && !p.recurring);
    if (!price) {
      price = await stripe("POST", "prices", { product: prod.id, currency: "gbp", unit_amount: pack.price, tax_behavior: "inclusive", metadata: { nd_pack: pack.id } });
      console.log("made price", price.id, pack.id, pack.price);
    }
    const mine = links.filter((l) => l.metadata && l.metadata.nd_pack === pack.id);
    let link = mine.find((l) => l.metadata.nd_price === price.id);
    if (!link) {
      link = await stripe("POST", "payment_links", {
        line_items: { 0: { price: price.id, quantity: 1 } },
        metadata: { nd_pack: pack.id, nd_price: price.id },
        after_completion: { type: "redirect", redirect: { url: SITE + "/download.php?session={CHECKOUT_SESSION_ID}" } },
        // UK law: for digital content to start straight away, the buyer must ask for it and accept losing the 14-day cancellation right
        custom_fields: { 0: { key: "instantdownload", label: { type: "custom", custom: "Instant download: I waive the 14-day cancel right" }, type: "dropdown", dropdown: { options: { 0: { label: "Yes, start my download now", value: "yes" } } }, optional: false } },
        custom_text: { submit: { message: "Your PDF download starts as soon as you pay, and we email you the link. Because this is digital content, the 14-day right to cancel ends once the download starts. Terms: " + SITE + "/printables/#terms" } },
        billing_address_collection: "auto",
      });
      console.log("made payment link", link.url, pack.id);
      for (const old of mine) { await stripe("POST", "payment_links/" + old.id, { active: false }); console.log("switched off old link", old.url); }
    }
    pack.payLink = link.url;
    pack.stripeMode = mode.toLowerCase();
  }
  fs.writeFileSync(FILE, JSON.stringify(data, null, 2) + "\n");
  console.log("packs.json updated");
})().catch((e) => { console.error(e.message); process.exit(1); });
