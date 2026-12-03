// Creates (or updates) the Stripe products, prices and payment links for the training courses and bundles
// (prices in courses/*.cjs and courses/index.cjs), and saves the links in courses/paylinks.json.
// Safe to run again: it reuses what already exists. A price change makes a new price and link and switches the old link off.
// The site adds ?client_reference_id=cpd-<id> to each link; stripe-webhook.php then gives the buyer access and emails a log-in link.
//
// Needs STRIPE_SECRET_KEY (restricted key: write access to Products, Prices and Payment Links). Run by the deploy.
const fs = require("fs");
const path = require("path");

const KEY = process.env.STRIPE_SECRET_KEY;
if (!KEY) { console.log("STRIPE_SECRET_KEY is not set: course buttons stay 'Coming soon'."); process.exit(0); }
const ROOT = path.join(__dirname, "../..");
const FILE = path.join(ROOT, "courses/paylinks.json");
const SITE = "https://www.neurodivergentresources.co.uk";
const index = require(path.join(ROOT, "courses/index.cjs"));
const items = index.order.map((id) => { const c = require(path.join(ROOT, "courses", id + ".cjs")); return { id, title: c.title, price: c.price, blurb: c.short }; })
  .concat(index.bundles.map((b) => ({ id: b.id, title: b.title, price: b.price, blurb: `${b.courses.length} training courses, 12 months' access to each.` })));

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
  const mode = KEY.startsWith("sk_test") || KEY.startsWith("rk_test") ? "test" : "live";
  console.log(`Stripe ${mode} mode`);
  const products = await listAll("products?active=true");
  const links = await listAll("payment_links?active=true");
  const out = { mode, links: {} };
  for (const it of items) {
    let prod = products.find((p) => p.metadata && p.metadata.nd_course === it.id);
    const name = "ND Resources training: " + it.title;
    if (!prod) {
      prod = await stripe("POST", "products", { name, description: it.blurb, metadata: { nd_course: it.id }, url: SITE + "/training/" });
      console.log("made product", prod.id, it.id);
    } else if (prod.name !== name || prod.description !== it.blurb) {
      prod = await stripe("POST", "products/" + prod.id, { name, description: it.blurb });
    }
    const pence = Math.round(it.price * 100);
    const prices = await listAll(`prices?product=${prod.id}&active=true`);
    let price = prices.find((p) => p.unit_amount === pence && p.currency === "gbp" && !p.recurring);
    if (!price) {
      price = await stripe("POST", "prices", { product: prod.id, currency: "gbp", unit_amount: pence, tax_behavior: "inclusive", metadata: { nd_course: it.id } });
      console.log("made price", price.id, it.id, it.price);
    }
    const mine = links.filter((l) => l.metadata && l.metadata.nd_course === it.id);
    let link = mine.find((l) => l.metadata.nd_price === price.id);
    if (!link) {
      link = await stripe("POST", "payment_links", {
        line_items: { 0: { price: price.id, quantity: 1 } },
        metadata: { nd_course: it.id, nd_price: price.id },
        after_completion: { type: "redirect", redirect: { url: SITE + "/learn.php?paid=1" } },
        // UK law: for digital content to start straight away, the buyer must ask for it and accept losing the 14-day
        // cancellation right. Our course terms still offer a refund within 14 days if the quiz hasn't been taken.
        custom_fields: { 0: { key: "startnow", label: { type: "custom", custom: "Start the course straight away" }, type: "dropdown", dropdown: { options: { 0: { label: "Yes, give me access now", value: "yes" } } }, optional: false } },
        custom_text: { submit: { message: "You get access straight away and we email you a log-in link. Refund within 14 days if you haven't taken the quiz. Terms: " + SITE + "/training/terms/" } },
        billing_address_collection: "auto",
        invoice_creation: { enabled: true },
      });
      console.log("made payment link", link.url, it.id);
      for (const old of mine) { await stripe("POST", "payment_links/" + old.id, { active: false }); console.log("switched off old link", old.url); }
    }
    out.links[it.id] = link.url;
  }
  fs.writeFileSync(FILE, JSON.stringify(out, null, 2) + "\n");
  console.log("courses/paylinks.json updated:", Object.keys(out.links).length, "links");
})().catch((e) => { console.error(e.message); process.exit(1); });
