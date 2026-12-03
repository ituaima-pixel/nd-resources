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
// News posts (site/news.json). Only "published" posts get a page; drafts wait for approval. Newest first.
// Self-reflection quizzes (site/quizzes.json): a hub at /quizzes/ and one page per quiz at /quizzes/<id>/
const quizzes = fs.existsSync(path.join(SRC, "quizzes.json")) ? readJson("quizzes.json") : [];
const news = (fs.existsSync(path.join(SRC, "news.json")) ? readJson("news.json") : []).filter((n) => n.status === "published").sort((a, b) => (a.date < b.date ? 1 : a.date > b.date ? -1 : 0));
const NEWS_CATS = { stories: "Inspiring stories", nhs: "NHS and assessments", policy: "Government and policy", research: "Research", education: "Education and SEND", work: "Work and benefits", community: "Community and events" };
const dirData = fs.existsSync(path.join(SRC, "clinicians.json")) ? readJson("clinicians.json") : { listings: [] };
// Listings the website publishes itself (approved clinicians and their edits). The deploy downloads the live copy
// to scripts/.live-listings.json so each listing gets its own ready-made page. It is never uploaded back.
const LIVE_FILE = path.join(__dirname, ".live-listings.json");
let liveListings = [];
try { liveListings = JSON.parse(fs.readFileSync(LIVE_FILE, "utf8")).listings || []; } catch (e) { /* none yet, or the download failed */ }
const liveIds = new Set(liveListings.map((l) => l.id));
const listings = (dirData.listings || []).filter((l) => (!l.sample || dirData.showSamples) && !liveIds.has(l.id)).concat(liveListings);
// Training courses catalogue (site/courses.json, made by scripts/courses/build.cjs)
const cpd = fs.existsSync(path.join(SRC, "courses.json")) ? readJson("courses.json") : { courses: [], bundles: [] };
const template = fs.readFileSync(path.join(SRC, "index.html"), "utf8");
// The directory's lists (professions, conditions, services, regions...) live in index.html as "var DIR = {...};".
// Save them as directory-taxonomy.json so the server scripts (apply.php, account.php) use exactly the same lists.
const DIR_TAXONOMY = (() => {
  const m = template.match(/var DIR = (\{[\s\S]*?\n  \});/);
  if (!m) throw new Error("Could not find the directory lists (var DIR) in index.html");
  return require("vm").runInNewContext("(" + m[1] + ")");
})();

const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const clip = (s, n = 158) => { s = String(s || "").replace(/\s+/g, " ").trim(); if (s.length <= n) return s; const cut = s.slice(0, n - 1); return cut.slice(0, cut.lastIndexOf(" ")).replace(/[,.;:]$/, "") + "…"; };
const AUD = { parents: "parents and carers", adults: "autistic and ADHD adults", children: "children", professionals: "professionals", prescribing: "prescribers", ocd: "people affected by OCD", tics: "people with tics and Tourette syndrome", pda: "PDA families and adults", families: "individuals and families", sensory: "sensory and calm tools", "executive-function": "executive function aids", "emotions-communication": "emotions and communication aids", sleep: "sleep and comfort", "focus-work": "focus and work", clothing: "clothing and dressing", "periods-menopause": "periods and menopause", "calm-corner": "calm-down corner", "professional-tools": "professionals" };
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
  return options.find((t) => t.length <= 60) || options.reduce((a, b) => (b.length < a.length ? b : a));
}
const books = products.filter((p) => p.kind === "book");
const items = products.filter((p) => p.kind === "product"); // non-book Amazon products (sensory tools, timers...)
const shopItems = books.concat(items);
const pUrl = (p) => `/${p.kind === "product" ? "products" : "books"}/${encodeURIComponent(p.id)}/`;
const ORG = { "@type": "Organization", "@id": ORIGIN + "/#org", name: SITE_NAME, legalName: "One Medic Ltd", url: ORIGIN + "/", logo: ORIGIN + "/icon-512.png", email: "hello@neurodivergentresources.co.uk", areaServed: "GB", sameAs: ["https://forum.neurodivergentresources.co.uk/"], brand: [{ "@type": "Brand", name: "I Am Autistic", url: "https://www.iamautistic.co.uk/", description: "Self-paced online autism courses for autistic adults, children and teens, and for parents and carers." }] };

// Shop categories, each with its own page at /shop/<id>/ (the ids match the shop filters and "audience" in products.json)
const SHOP_CATS = [
  { id: "parents", name: "Books for parents and carers", title: "Autism and ADHD books for parents and carers | ND Resources", description: "{n} recommended books for parents and carers of autistic and ADHD children: understanding your child, school, anxiety, PDA and everyday life. UK links." },
  { id: "adults", name: "Books for autistic and ADHD adults", title: "Books for autistic and ADHD adults | ND Resources", description: "{n} recommended books for autistic and ADHD adults, including AuDHD, late diagnosis, women and girls, and lived experience. Plain-language summaries." },
  { id: "children", name: "Books for neurodivergent children", title: "Books for autistic and ADHD children | ND Resources", description: "{n} recommended books written for autistic and ADHD children and teens, including feelings, anxiety, OCD and tics. Plain-language summaries for parents." },
  { id: "professionals", name: "Autism and ADHD books for professionals", title: "Autism and ADHD books for professionals | ND Resources", description: "{n} recommended books for clinicians, teachers, SENCOs and therapists on autism and ADHD assessment, diagnosis, therapy, education and neuro-affirming practice." },
  { id: "prescribing", name: "Books on prescribing medication", title: "Non-medical prescribing books | ND Resources", description: "{n} recommended books for non-medical prescribers (V300) and clinicians: pharmacology, formularies, consultation skills and mental health and ADHD prescribing." },
  { id: "ocd", name: "OCD books", title: "Best OCD books for adults, children, parents and clinicians", description: "{n} recommended books on OCD: self-help and memoirs, books for children and teens, guides for parents, clinician manuals, and OCD with autism." },
  { id: "tics", name: "Tics and Tourette syndrome books", title: "Tics and Tourette syndrome books | ND Resources", description: "{n} recommended books on tics and Tourette syndrome: books for children and teens, guides for parents, therapy manuals and lived experience, including with autism and ADHD." },
  { id: "pda", name: "PDA and demand avoidance books", title: "PDA books for parents, schools and adults | ND Resources", description: "{n} recommended books on PDA (pathological demand avoidance): low-demand parenting, guides for schools, books for children and PDAers' own experiences." },
  { id: "sensory", name: "Sensory and calm tools", title: "Sensory tools for autism and ADHD | ND Resources", description: "{n} well-reviewed sensory and calm tools for autistic and ADHD children and adults: ear defenders, Loop ear plugs, weighted items, chews, fidgets, calm spaces, balance boards, crash pads and body-signal reminders." },
  { id: "executive-function", name: "Executive function aids", title: "ADHD visual timers and planners | ND Resources", description: "{n} executive function aids for ADHD: Time Timer and other visual timers, routine charts, planners, item trackers and pill organisers. UK links." },
  { id: "emotions-communication", name: "Emotions and communication aids", title: "Feelings cards and visual schedules | ND Resources", description: "{n} emotions and communication aids for autistic and ADHD children and adults: feelings cards and toys, feelings wheels, visual timetables and conversation cards." },
  { id: "sleep", name: "Sleep and comfort products", title: "Sleep aids for autism and ADHD | ND Resources", description: "{n} sleep and comfort products: wake-up lights, sleep trainer clocks, white noise, blackout sleep masks, ear plugs, weighted blankets and seamless socks." },
  { id: "focus-work", name: "Focus and work aids", title: "ADHD focus aids for work and study | ND Resources", description: "{n} focus and work aids for ADHD and autistic adults and students: noise-cancelling headphones, ear plugs, wobble cushions, ball chairs and under-desk pedals." },
  { id: "clothing", name: "Clothing and dressing", title: "Sensory-friendly clothing for autism and ADHD | ND Resources", description: "{n} sensory-friendly clothing picks for autistic and ADHD children and adults: seamless underwear, compression vests, soft school uniform, no-tie laces and wire-free bras. UK links." },
  { id: "periods-menopause", name: "Periods and menopause", title: "Period pants and menopause comfort for autistic girls and women | ND Resources", description: "{n} products for autistic and ADHD girls and women: teen and adult period pants, a heat pad for period pain, and cooling for menopause hot flushes. UK links." },
  { id: "calm-corner", name: "Calm-down corner", title: "Calm-down corner ideas for autistic and ADHD children | ND Resources", description: "{n} things to make a calm-down corner at home or school: bean bag, sensory tent, bubble lamp, fibre optic and lava lamps, star projector, liquid timers and feelings posters." },
  { id: "professional-tools", name: "Tools for professionals", title: "Therapy cards and clinic tools | ND Resources", description: "{n} tools for clinicians, therapists and teachers: Blob cards, strengths cards, feelings wheels, fidget kits and feelings play sets." },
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
    url: "/families/", title: "Autism and ADHD help for you and your family | ND Resources",
    description: "Free, trusted UK links for autistic and ADHD people and their families: after a diagnosis, waiting for an assessment, school support and where to get help now.",
    ld: [crumbs([["Home", "/"], ["For you and your family", "/families/"]])],
  },
  {
    url: "/professionals/", title: "Autism and ADHD help for UK professionals | ND Resources",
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
  (() => {
    const cat = fs.existsSync(path.join(SRC, "packs.json")) ? readJson("packs.json") : { packs: [] };
    return {
      url: "/printables/", title: "Printable autism and ADHD worksheet packs | ND Resources",
      description: "Original printable packs for UK families, adults and clinicians: assessment preparation, school and SEND, an adult everyday life planner and an assessment toolkit. Instant PDF download.",
      ld: [crumbs([["Home", "/"], ["Shop", "/shop/"], ["Printables", "/printables/"]]), { "@context": "https://schema.org", "@type": "ItemList", name: "Printable packs from ND Resources", itemListElement: cat.packs.map((p, i) => ({ "@type": "ListItem", position: i + 1, item: { "@type": "Product", name: p.title, description: p.blurb, url: `${ORIGIN}/printables/#${p.id}`, image: `${ORIGIN}/images/packs/${p.bundle ? p.bundle[0] : p.id}-1.jpg`, brand: { "@type": "Brand", name: SITE_NAME }, offers: { "@type": "Offer", price: (p.price / 100).toFixed(2), priceCurrency: "GBP", availability: p.payLink ? "https://schema.org/InStock" : "https://schema.org/PreOrder", url: `${ORIGIN}/printables/#${p.id}` } } })) }],
    };
  })(),
  {
    url: "/members/", title: "ND Resources Members: templates, Q&A and members' lounge",
    description: "Join ND Resources Members for printable autism and ADHD templates (school, EHCP, assessments, benefits), a monthly live Q&A and a private forum lounge. From £3.99 a month.",
    ld: [crumbs([["Home", "/"], ["Members", "/members/"]])],
  },
  {
    url: "/members/terms/", title: "Membership terms | ND Resources",
    description: "The terms for ND Resources Members: what is included, paying, cancelling, your 14-day right to cancel, using the templates and Q&As.",
    ld: [crumbs([["Home", "/"], ["Members", "/members/"], ["Membership terms", "/members/terms/"]])],
  },
  {
    url: "/newsletter/", title: "Free autism and ADHD newsletter | ND Resources",
    description: "Sign up to the free ND Resources newsletter: new autism and ADHD guides, free worksheets, recommended books and community news, about once a month. Families or professionals.",
    ld: [crumbs([["Home", "/"], ["Newsletter", "/newsletter/"]])],
  },
  ...(quizzes.length ? [{
    url: "/quizzes/", title: "Could it be ADHD or autism? Free self-reflection quizzes (UK)", lastmod: "2026-12-03",
    description: "Free, private self-reflection quizzes for adults and parents: could I have ADHD, could I be autistic, could my child be autistic or have ADHD, and am I in burnout. Not a diagnosis.",
    shareArt: "quiz-adhd-adults", shareLabel: "Self-reflection quizzes",
    ld: [crumbs([["Home", "/"], ["For you and your family", "/families/"], ["Quizzes", "/quizzes/"]]), { "@context": "https://schema.org", "@type": "ItemList", name: "ND Resources self-reflection quizzes", itemListElement: quizzes.map((q, i) => ({ "@type": "ListItem", position: i + 1, url: `${ORIGIN}/quizzes/${q.id}/`, name: q.title })) }],
  }] : []),
  ...quizzes.map((q) => {
    const url = `/quizzes/${encodeURIComponent(q.id)}/`;
    const lastmod = isoDate(q.checked || "3 December 2026");
    const webPage = { "@context": "https://schema.org", "@type": "WebPage", name: q.title, description: q.description, url: ORIGIN + url, inLanguage: "en-GB", dateModified: lastmod, isPartOf: { "@id": ORIGIN + "/#site" }, publisher: { "@id": ORIGIN + "/#org" }, about: q.who === "child" ? "Parents and carers reflecting on their child" : "Adults reflecting on their own experiences", citation: (q.sources || []).map((x) => x.url) };
    const faqLd = { "@context": "https://schema.org", "@type": "FAQPage", mainEntity: (q.faq || []).map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })) };
    return { url, lastmod, quiz: q, title: fitTitle([q.metaTitle, `${q.cardTitle} Free quiz | ${SITE_NAME}`]), description: clip(q.description), shareArt: q.art, shareLabel: q.label, shareHeading: q.cardTitle, ld: [webPage, crumbs([["Home", "/"], ["Quizzes", "/quizzes/"], [q.cardTitle, url]]), faqLd] };
  }),
  {
    url: "/privacy/", title: "Privacy and cookies | ND Resources",
    description: "How ND Resources looks after your information: no accounts, no tracking cookies, comfort settings kept on your device, and your rights under UK GDPR.",
    ld: [crumbs([["Home", "/"], ["Privacy and cookies", "/privacy/"]])],
  },
  {
    url: "/404/", file: "404.html", title: "Page not found | ND Resources", noindex: true, notFound: true,
    description: "Sorry, we can't find that page. Search ND Resources or start from the home page.",
    ld: [],
  },
  ...(cpd.courses.length ? [{
    url: "/training/", title: "Training courses for autism and ADHD assessors and prescribers | ND Resources",
    description: clip(`Self-paced Training courses for UK clinicians: autism assessment, adult ADHD assessment, differential diagnosis, report writing and ADHD prescribing for non-medical prescribers. Certificate of participation and reflective log. From £${Math.min(...cpd.courses.map((c) => c.price))}.`),
    ld: [crumbs([["Home", "/"], ["For professionals", "/professionals/"], ["Training courses", "/training/"]]), { "@context": "https://schema.org", "@type": "ItemList", name: "ND Resources training courses", itemListElement: cpd.courses.map((c, i) => ({ "@type": "ListItem", position: i + 1, url: `${ORIGIN}/training/${c.id}/`, name: c.title })) }],
  }, {
    url: "/training/terms/", title: "Training course terms | ND Resources",
    description: "The terms for buying and using ND Resources training courses: access, refunds, certificates and how we look after your information.",
    ld: [crumbs([["Home", "/"], ["For professionals", "/professionals/"], ["Training courses", "/training/"], ["Course terms", "/training/terms/"]])],
  }] : []),
  ...cpd.courses.map((c) => {
    const url = `/training/${c.id}/`;
    const course = { "@context": "https://schema.org", "@type": "Course", name: c.title, description: c.short, url: ORIGIN + url, inLanguage: "en-GB", provider: { "@id": ORIGIN + "/#org" }, educationalCredentialAwarded: "Certificate of participation",
      offers: { "@type": "Offer", price: String(c.price), priceCurrency: "GBP", category: "Paid", url: ORIGIN + url },
      hasCourseInstance: { "@type": "CourseInstance", courseMode: "Online", courseWorkload: `PT${Math.floor(c.hours)}H${Math.round((c.hours % 1) * 60) ? Math.round((c.hours % 1) * 60) + "M" : ""}` } };
    return { url, share: true, title: fitTitle([`${c.title}: training course | ${SITE_NAME}`, `${c.title} | ${SITE_NAME}`, c.title]), description: clip(c.description || c.short), ld: [course, crumbs([["Home", "/"], ["For professionals", "/professionals/"], ["Training courses", "/training/"], [c.title, url]])] };
  }),
  {
    url: "/find-a-clinician/", title: "Find an autism or ADHD clinician in the UK | ND Resources",
    description: "Find UK autism and ADHD assessors, psychiatrists, psychologists, nurse prescribers, OTs, speech and language therapists, therapists and tutors. Every clinician's registration is checked.",
    ld: [crumbs([["Home", "/"], ["Find a clinician", "/find-a-clinician/"]])],
  },
  {
    url: "/find-a-clinician/list-your-practice/", title: "List your practice: clinician directory | ND Resources",
    description: "List your autism or ADHD practice on ND Resources. Free Basic listings, Standard from £15 a month and Featured from £35 a month. Open to every discipline; registration checked.",
    ld: [crumbs([["Home", "/"], ["Find a clinician", "/find-a-clinician/"], ["List your practice", "/find-a-clinician/list-your-practice/"]])],
  },
  {
    url: "/find-a-clinician/terms/", title: "Directory terms for clinicians | ND Resources",
    description: "The terms for clinicians listed in the ND Resources Find a clinician directory: checks, labels, payment, cancellation and removal.",
    ld: [crumbs([["Home", "/"], ["Find a clinician", "/find-a-clinician/"], ["Directory terms", "/find-a-clinician/terms/"]])],
  },
  ...listings.map((l) => {
    const url = `/find-a-clinician/${encodeURIComponent(l.id)}/`;
    const where = (l.locations || []).map((x) => x.town).concat(l.online ? ["online"] : []).join(", ");
    return {
      url, noindex: !!l.sample, title: fitTitle([`${l.name}, ${l.title} | ${SITE_NAME}`, `${l.name} | ${SITE_NAME}`]),
      description: clip(`${l.name}, ${l.title}${where ? " (" + where + ")" : ""}. ${l.register.body} registration checked ${l.checked}. Listing in the ND Resources Find a clinician directory.`),
      ld: [crumbs([["Home", "/"], ["Find a clinician", "/find-a-clinician/"], [l.name, url]])],
    };
  }),
  {
    url: "/news/", title: "Neurodiversity news and inspiring stories (UK) | ND Resources", lastmod: news[0] && news[0].date,
    description: "Inspiring stories and UK news on autism, ADHD, dyslexia, dyspraxia, Tourette syndrome and all neurodivergence, explained in plain language.",
    ld: [crumbs([["Home", "/"], ["News", "/news/"]]), { "@context": "https://schema.org", "@type": "ItemList", name: "ND Resources news", itemListElement: news.map((n, i) => ({ "@type": "ListItem", position: i + 1, url: `${ORIGIN}/news/${encodeURIComponent(n.id)}/`, name: n.title })) }],
  },
  ...news.map((n) => {
    const url = `/news/${encodeURIComponent(n.id)}/`;
    const lastmod = n.updated || n.date;
    const article = { "@context": "https://schema.org", "@type": "NewsArticle", headline: n.title, description: n.summary, url: ORIGIN + url, mainEntityOfPage: ORIGIN + url, inLanguage: "en-GB", datePublished: n.date, dateModified: lastmod, articleSection: NEWS_CATS[n.category] || "News", author: { "@type": "Organization", name: "ND Resources team", url: ORIGIN + "/about/#how-we-check" }, publisher: { "@id": ORIGIN + "/#org" }, isPartOf: { "@id": ORIGIN + "/#site" }, citation: (n.sources || []).map((x) => x.url), image: ORIGIN + `/images/share/${("news/" + n.id).replace(/[^a-z0-9]+/gi, "-")}.jpg` };
    return { url, lastmod, news: n, type: "article", title: fitTitle([`${n.metaTitle || n.title} | ${SITE_NAME}`, n.metaTitle || n.title]), description: clip(n.summary), ld: [article, crumbs([["Home", "/"], ["News", "/news/"], [n.title, url]])] };
  }),
  {
    url: "/about/", title: "About ND Resources: who we are and how to contact us",
    description: "ND Resources is run by One Medic Ltd in the UK. Who we are, how we write our guides, how the site is paid for, and how to contact us.",
    ld: [crumbs([["Home", "/"], ["About", "/about/"]]), { "@context": "https://schema.org", "@graph": [ORG, { "@type": "AboutPage", "@id": ORIGIN + "/about/#page", url: ORIGIN + "/about/", name: "About ND Resources", inLanguage: "en-GB", about: { "@id": ORIGIN + "/#org" }, publisher: { "@id": ORIGIN + "/#org" } }] }],
  },
  ...guides.map((g) => {
    const hub = g.hub ? guides.find((x) => x.id === g.hub && x.parent === g.parent) : null;
    const url = `/${g.parent}/${hub ? encodeURIComponent(hub.id) + "/" : ""}${encodeURIComponent(g.id)}/`;
    const parentName = g.parent === "professionals" ? "For professionals" : "For you and your family";
    const article = { "@context": "https://schema.org", "@type": "Article", headline: g.title, description: g.description, url: ORIGIN + url, inLanguage: "en-GB", publisher: { "@id": ORIGIN + "/#org" }, isPartOf: { "@id": ORIGIN + "/#site" }, citation: (g.sources || []).map((s) => s.url), dateModified: isoDate(g.checked), author: { "@type": "Organization", name: "ND Resources team", url: ORIGIN + "/about/#how-we-check" }, image: g.image ? ORIGIN + g.image : undefined };
    const faqLd = (g.faq || []).length ? [{ "@context": "https://schema.org", "@type": "FAQPage", mainEntity: g.faq.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })) }] : [];
    return { url, lastmod: isoDate(g.checked), share: true, title: g.metaTitle ? fitTitle([`${g.metaTitle} | ${SITE_NAME}`, g.metaTitle.replace(/ \| ND Resources$/, "")]) : `${g.title} | ${SITE_NAME}`, description: clip(g.description), ld: [article, crumbs([["Home", "/"], [parentName, `/${g.parent}/`], ...(hub ? [[hub.title, `/${g.parent}/${hub.id}/`]] : []), [g.title, url]]), ...faqLd] };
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
    const title = fitTitle([p.seoTitle || "", `${p.title}${by} | ${SITE_NAME}`, author1 ? `${p.title} by ${author1} | ${SITE_NAME}` : "", `${p.title} | ${SITE_NAME}`, p.title]);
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
    const bcat = SHOP_CATS.find((c) => (p.audience || []).includes(c.id));
    return { url, title, description, image, type: "book", ld: [book, crumbs([["Home", "/"], ["Shop", "/shop/"], ...(bcat ? [[bcat.name, `/shop/${bcat.id}/`]] : []), [p.title, url]])] };
  }),
];

// Sharing pictures (1200x630) for pages without a cover: what Facebook, WhatsApp and LinkedIn show when a link is shared
const slugOf = (u) => (u === "/" ? "home" : u.replace(/^\/|\/$/g, "").replace(/[^a-z0-9]+/gi, "-"));
for (const pg of pages) {
  if (pg.image || pg.noindex) continue;
  const g = guides.find((x) => pg.url.endsWith(`/${encodeURIComponent(x.id)}/`) && pg.url.startsWith(`/${x.parent}/`));
  const firstArt = g ? ((g.sections || []).map((x) => x.html).join(" ").match(/\/images\/illustrations\/([a-z0-9-]+)\.svg/) || [])[1] : null;
  pg.shareImage = `/images/share/${slugOf(pg.url)}.jpg`;
  pg.shareHeading = pg.shareHeading ? pg.shareHeading : g ? g.title : pg.news ? pg.news.title : pg.title.replace(/ \| ND Resources$/, "");
  pg.shareLabel = pg.shareLabel ? pg.shareLabel : g ? g.label : pg.news ? "News: " + (NEWS_CATS[pg.news.category] || "UK") : pg.url === "/news/" ? "News" : pg.url === "/" ? "Autism, ADHD and neurodivergence" : pg.url.startsWith("/shop/") ? "Recommended books and products" : pg.url.startsWith("/find-a-clinician") ? "Clinician directory" : "ND Resources";
  pg.shareArt = pg.shareArt || firstArt || (pg.news ? pg.news.image || null : pg.url === "/" ? "home-signpost" : pg.url.startsWith("/community") ? "community-gathering" : pg.url.startsWith("/find-a-clinician") ? "clinic" : null);
  pg.shareAlt = `${pg.shareHeading}, from ND Resources`;
  if (!pg.shareArt && pg.url.startsWith("/shop/")) {
    const cid = pg.url.split("/")[2];
    pg.shareCovers = shopItems.filter((p) => (!cid || (p.audience || []).includes(cid)) && fs.existsSync(path.join(SRC, "images", p.id + ".jpg"))).slice(0, 4).map((p) => p.id);
  }
}
function shareCard(pg) {
  const font = (f) => "data:font/woff2;base64," + fs.readFileSync(path.join(SRC, "fonts", f)).toString("base64");
  const art = pg.shareArt && fs.existsSync(path.join(SRC, "images", "illustrations", pg.shareArt + ".svg")) ? fs.readFileSync(path.join(SRC, "images", "illustrations", pg.shareArt + ".svg"), "utf8") : "";
  const mark = fs.readFileSync(path.join(SRC, "favicon.svg"), "utf8");
  const covers = (pg.shareCovers || []).map((id) => `<img src="data:image/jpeg;base64,${fs.readFileSync(path.join(SRC, "images", id + ".jpg")).toString("base64")}">`).join("");
  return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face { font-family: Lexend; font-weight: 400 600; src: url(${font("lexend.woff2")}) format("woff2"); }
@font-face { font-family: Atkinson; font-weight: 400; src: url(${font("atkinson-hyperlegible-400.woff2")}) format("woff2"); }
html, body { margin: 0; width: 1200px; height: 630px; overflow: hidden; }
body { background: #f5f4ef; color: #1f2b33; font-family: Atkinson, Verdana, sans-serif; display: grid; grid-template-columns: ${art || covers ? "1fr 440px" : "1fr"}; }
.covers { background: #dcebe9; display: grid; grid-template-columns: 1fr 1fr; gap: 22px; padding: 40px; align-content: center; }
.covers img { width: 100%; height: 250px; object-fit: contain; background: #fff; border-radius: 6px; box-shadow: 0 6px 18px rgba(0,0,0,.15); }
.text { padding: 64px 56px 56px 72px; display: flex; flex-direction: column; border-left: 18px solid #2c6a66; }
.label { font: 600 26px Lexend, sans-serif; color: #2c6a66; text-transform: uppercase; letter-spacing: .06em; }
h1 { font: 600 ${pg.shareHeading.length > 60 ? 50 : 60}px/1.15 Lexend, sans-serif; margin: 22px 0 0; }
.brand { margin-top: auto; white-space: nowrap; display: flex; align-items: center; gap: 16px; font: 600 30px Lexend, sans-serif; }
.brand svg { width: 52px; height: 52px; }
.brand span { color: #55626a; font: 400 24px Atkinson, sans-serif; margin-left: 8px; }
.art { background: #dcebe9; display: flex; align-items: center; justify-content: center; padding: 30px; }
.art svg { width: 100%; height: auto; max-height: 560px; }
</style></head><body><div class="text"><div class="label">${esc(pg.shareLabel)}</div><h1>${esc(pg.shareHeading)}</h1>
<div class="brand">${mark}ND Resources<span>neurodivergentresources.co.uk</span></div></div>${art ? `<div class="art">${art}</div>` : covers ? `<div class="covers">${covers}</div>` : ""}</body></html>`;
}

function headTags(pg) {
  const canonical = ORIGIN + pg.url;
  const img = pg.image || (pg.shareImage ? ORIGIN + pg.shareImage : null);
  return [
    pg.noindex ? `<meta name="robots" content="noindex, follow">` : "",
    pg.notFound ? "" : `<link rel="canonical" href="${esc(canonical)}">`,
    `<meta property="og:site_name" content="${SITE_NAME}">`,
    `<meta property="og:locale" content="en_GB">`,
    `<meta property="og:type" content="${pg.type === "book" ? "book" : pg.type === "article" ? "article" : "website"}">`,
    pg.news ? `<meta property="article:published_time" content="${esc(pg.news.date)}">\n<meta property="article:section" content="${esc(NEWS_CATS[pg.news.category] || "News")}">` : "",
    pg.url.startsWith("/news/") ? `<link rel="alternate" type="application/rss+xml" title="ND Resources news" href="${ORIGIN}/news/feed.xml">` : "",
    `<meta property="og:title" content="${esc(pg.title)}">`,
    `<meta property="og:description" content="${esc(pg.description)}">`,
    pg.notFound ? "" : `<meta property="og:url" content="${esc(canonical)}">`,
    img ? `<meta property="og:image" content="${esc(img)}">` : "",
    pg.shareImage && !pg.image ? `<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="${esc(pg.shareAlt || pg.title)}">` : "",
    `<meta name="twitter:card" content="${pg.shareImage && !pg.image ? "summary_large_image" : "summary"}">`,
    ...pg.ld.map(jsonLd),
  ].filter(Boolean).join("\n");
}

function finish(html, pg) {
  html = html.replace(/<title>[\s\S]*?<\/title>/, `<title>${esc(pg.title)}</title>`);
  html = html.replace(/<meta name="description"[^>]*>/, `<meta name="description" content="${esc(pg.description)}">`);
  html = html.replace(/<\/head>/, headTags(pg) + "\n</head>");
  html = html.replace(/ data-rendered="1"/, "");
  if (pg.notFound) html = html.replace(/<html([^>]*)>/, '<html$1 data-not-found="">');
  return "<!doctype html>\n" + html.replace(/^<!doctype html>\s*/i, "");
}

function copyDir(from, to) {
  fs.mkdirSync(to, { recursive: true });
  for (const e of fs.readdirSync(from, { withFileTypes: true })) {
    const a = path.join(from, e.name), b = path.join(to, e.name);
    if (e.isDirectory()) copyDir(a, b); else fs.copyFileSync(a, b);
  }
}

const TYPES = { ".woff2": "font/woff2", ".html": "text/html", ".json": "application/json", ".jpg": "image/jpeg", ".png": "image/png", ".svg": "image/svg+xml", ".css": "text/css", ".js": "text/javascript" };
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
  // Drafts stay private: the public news.json only holds published posts
  fs.writeFileSync(path.join(OUT, "news.json"), JSON.stringify(news));
  fs.writeFileSync(path.join(OUT, "directory-taxonomy.json"), JSON.stringify(DIR_TAXONOMY));
  // Only while drawing the pages: the server's own directory-listings.json must never be overwritten by a deploy
  const liveOut = path.join(OUT, "directory-listings.json");
  fs.writeFileSync(liveOut, JSON.stringify({ listings: liveListings }));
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
  // Sharing pictures
  fs.mkdirSync(path.join(OUT, "images", "share"), { recursive: true });
  const sp = await ctx.newPage();
  await sp.setViewportSize({ width: 1200, height: 630 });
  for (const pg of pages.filter((x) => x.shareImage)) {
    await sp.setContent(shareCard(pg), { waitUntil: "load" });
    await sp.evaluate(() => document.fonts.ready);
    await sp.screenshot({ path: path.join(OUT, pg.shareImage), type: "jpeg", quality: 86 });
  }
  await browser.close();
  server.close();
  fs.rmSync(liveOut, { force: true });
  if (errors.length) throw new Error("Script errors while building pages:\n" + errors.join("\n"));

  for (const [pg, html] of out) {
    if (pg.file) { fs.writeFileSync(path.join(OUT, pg.file), html); continue; }
    const dir = path.join(OUT, decodeURIComponent(pg.url));
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, "index.html"), html);
  }

  // Last-changed dates: a guide's "last checked" date; the home page and section pages take their newest guide's date
  const latest = (list) => list.map((g) => isoDate(g.checked)).filter(Boolean).sort().pop();
  const lastmodOf = (pg) => pg.lastmod || (pg.url === "/" ? [latest(guides), news[0] && news[0].date].filter(Boolean).sort().pop() : pg.url === "/families/" ? latest(guides.filter((g) => g.parent === "families")) : pg.url === "/professionals/" ? latest(guides.filter((g) => g.parent === "professionals")) : undefined);
  fs.writeFileSync(path.join(OUT, "sitemap.xml"),
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    pages.filter((pg) => !pg.noindex).map((pg) => `  <url><loc>${esc(ORIGIN + pg.url)}</loc>${lastmodOf(pg) ? `<lastmod>${lastmodOf(pg)}</lastmod>` : ""}</url>`).join("\n") + "\n</urlset>\n");
  // News feed (RSS) for feed readers and the newsletter
  const rfc822 = (d) => new Date(d + "T08:00:00Z").toUTCString();
  fs.mkdirSync(path.join(OUT, "news"), { recursive: true });
  fs.writeFileSync(path.join(OUT, "news", "feed.xml"),
    '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n' +
    `  <title>ND Resources news</title>\n  <link>${ORIGIN}/news/</link>\n  <atom:link href="${ORIGIN}/news/feed.xml" rel="self" type="application/rss+xml"/>\n  <description>Inspiring stories and UK news about all kinds of neurodivergence, explained in plain language.</description>\n  <language>en-gb</language>\n` +
    (news[0] ? `  <lastBuildDate>${rfc822(news[0].updated || news[0].date)}</lastBuildDate>\n` : "") +
    news.slice(0, 30).map((n) => `  <item>\n    <title>${esc(n.title)}</title>\n    <link>${ORIGIN}/news/${encodeURIComponent(n.id)}/</link>\n    <guid isPermaLink="true">${ORIGIN}/news/${encodeURIComponent(n.id)}/</guid>\n    <pubDate>${rfc822(n.date)}</pubDate>\n    <category>${esc(NEWS_CATS[n.category] || "News")}</category>\n    <description>${esc(n.summary)}</description>\n  </item>`).join("\n") +
    "\n</channel>\n</rss>\n");
  fs.writeFileSync(path.join(OUT, "robots.txt"),
    "User-agent: *\nAllow: /\nDisallow: /old-wordpress/\n\nSitemap: " + ORIGIN + "/sitemap.xml\n");

  console.log(`Built ${out.length} pages, sitemap.xml and robots.txt in public/`);
})().catch((e) => { console.error(e); process.exit(1); });
