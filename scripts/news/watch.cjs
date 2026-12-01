// News watcher: reads UK news feeds, keeps stories about all neurodivergence (autism, ADHD, dyslexia,
// dyspraxia, dyscalculia, Tourette syndrome, DLD and more), including inspiring stories about people,
// and saves them to news/inbox.json (on the news-inbox branch). It never writes or publishes posts:
// a scheduled Claude task reads the inbox, drafts posts in our own words, and Elina approves them first.
//
// Run: node scripts/news/watch.cjs <path to inbox.json>     (Node 20+, no packages needed)

const fs = require("fs");
const crypto = require("crypto");

const INBOX = process.argv[2] || "news/inbox.json";
const KEEP_DAYS = 14; // stories older than this drop out of the inbox
const gn = (q) => `https://news.google.com/rss/search?q=${encodeURIComponent(q + " when:2d")}&hl=en-GB&gl=GB&ceid=GB:en`;

// Trusted sources first. "all": true means every item is relevant; otherwise items must mention a keyword.
const FEEDS = [
  { source: "GOV.UK (autism)", url: "https://www.gov.uk/search/all.atom?keywords=autism&order=updated-newest", all: true },
  { source: "GOV.UK (ADHD)", url: "https://www.gov.uk/search/all.atom?keywords=ADHD&order=updated-newest", all: true },
  { source: "GOV.UK (SEND)", url: "https://www.gov.uk/search/all.atom?keywords=%22special+educational+needs%22&order=updated-newest", all: true },
  { source: "GOV.UK (neurodivergent)", url: "https://www.gov.uk/search/all.atom?keywords=neurodivergent&order=updated-newest", all: true },
  { source: "NHS England", url: "https://www.england.nhs.uk/feed/" },
  { source: "BBC News Health", url: "https://feeds.bbci.co.uk/news/health/rss.xml" },
  { source: "BBC News Education", url: "https://feeds.bbci.co.uk/news/education/rss.xml" },
  { source: "BBC News UK", url: "https://feeds.bbci.co.uk/news/uk/rss.xml" },
  { source: "The Guardian (society)", url: "https://www.theguardian.com/society/rss" },
  { source: "The Guardian (ADHD)", url: "https://www.theguardian.com/society/attention-deficit-hyperactivity-disorder/rss", all: true },
  { source: "The Guardian (education)", url: "https://www.theguardian.com/education/rss" },
  { source: "ADHD UK", url: "https://adhduk.co.uk/feed/", all: true },
  { source: "Google News UK: autism", url: gn("autism UK") },
  { source: "Google News UK: ADHD", url: gn("ADHD UK") },
  { source: "Google News UK: NHS assessments", url: gn("(autism OR ADHD) NHS assessment OR \"right to choose\" OR \"shared care\"") },
  { source: "Google News UK: NICE", url: gn("NICE (autism OR ADHD OR neurodevelopmental)") },
  { source: "Google News UK: charities", url: gn("\"National Autistic Society\" OR \"ADHD UK\" OR \"ADHD Foundation\" OR \"Autistica\"") },
  { source: "Google News UK: SEND", url: gn("SEND OR EHCP \"special educational needs\"") },
  { source: "Google News UK: dyslexia", url: gn("dyslexia OR dyslexic UK") },
  { source: "Google News UK: dyspraxia and DCD", url: gn("dyspraxia OR dyspraxic OR \"developmental coordination disorder\" OR dyscalculia OR \"developmental language disorder\"") },
  { source: "Google News UK: Tourette", url: gn("Tourette OR Tourettes UK") },
  { source: "Google News UK: neurodivergent", url: gn("neurodivergent OR neurodiversity UK") },
  { source: "Google News UK: inspiring stories", url: gn("(autistic OR ADHD OR dyslexic OR dyspraxic OR neurodivergent OR Tourette) (award OR wins OR celebrates OR inspiring OR record OR \"first\" OR launches OR founder)") },
  { source: "Google News UK: diagnosed", url: gn("\"diagnosed with\" (autism OR ADHD OR dyslexia OR dyspraxia OR Tourette) UK") },
];

const KEYWORDS = /\b(autis\w*|adhd|neurodiver\w*|neurodevelopment\w*|asperger\w*|tourette\w*|tics?\b|dyslexi\w*|dyspraxi\w*|dyscalculi\w*|dysgraphi\w*|developmental coordination disorder|developmental language disorder|learning disabilit\w*|special educational|ehcps?|education,? health and care plan|demand avoidance|right to choose|shared care|methylphenidate|lisdexamfetamine|elvanse|ritalin|atomoxetine|guanfacine|stimulant medication)/i;
// "SEND" (special educational needs and disabilities) only in capitals, so the verb "send" does not match
const SEND = /\bSEND\b/;
// Words that make a story more useful to our readers (shown first)
const PRIORITY = /\b(nhs|nice|assessment|waiting|diagnos\w*|government|minister|dhsc|department for education|review|guidance|funding|medication|shortage|right to choose|ehcp|send|benefit|pip|access to work|research|study|award\w*|wins?|won|celebrat\w*|inspir\w*|record|first|launch\w*|founde[dr]|success\w*|champion\w*|achiev\w*|paralympi\w*|campaign\w*)\b/gi;

const decode = (s) => String(s || "").replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, "$1").replace(/<[^>]+>/g, " ")
  .replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;|&apos;|&#x27;/g, "'").replace(/&#(\d+);/g, (m, n) => String.fromCharCode(n))
  .replace(/\s+/g, " ").trim();
const tag = (xml, t) => { const m = xml.match(new RegExp(`<${t}(?:\\s[^>]*)?>([\\s\\S]*?)</${t}>`, "i")); return m ? m[1] : ""; };
function parse(xml) {
  const blocks = xml.match(/<item[\s>][\s\S]*?<\/item>/gi) || xml.match(/<entry[\s>][\s\S]*?<\/entry>/gi) || [];
  return blocks.map((b) => {
    let link = decode(tag(b, "link"));
    if (!link) { const m = b.match(/<link[^>]*href="([^"]+)"/i); link = m ? m[1].replace(/&amp;/g, "&") : ""; }
    const when = decode(tag(b, "pubDate") || tag(b, "published") || tag(b, "updated") || tag(b, "dc:date"));
    const t = Date.parse(when);
    return { title: decode(tag(b, "title")), link, summary: decode(tag(b, "description") || tag(b, "summary") || tag(b, "content")).slice(0, 400), published: isNaN(t) ? null : new Date(t).toISOString(), outlet: decode(tag(b, "source")) || undefined };
  }).filter((x) => x.title && x.link);
}
const norm = (t) => t.toLowerCase().replace(/\s+-\s+[^-]+$/, "").replace(/[^a-z0-9]+/g, " ").trim();

(async () => {
  let inbox = { updated: null, items: [] };
  try { inbox = JSON.parse(fs.readFileSync(INBOX, "utf8")); } catch (e) { /* first run */ }
  const now = Date.now(), cutoff = now - KEEP_DAYS * 864e5;
  const seen = new Map(inbox.items.map((i) => [norm(i.title), i]));
  const links = new Set(inbox.items.map((i) => i.link));
  let added = 0; const report = [];
  for (const f of FEEDS) {
    try {
      const res = await fetch(f.url, { headers: { "User-Agent": "Mozilla/5.0 (compatible; NDResourcesNewsWatcher/1.0)" }, signal: AbortSignal.timeout(20000) });
      if (!res.ok) throw new Error("HTTP " + res.status);
      const items = parse(await res.text());
      let kept = 0;
      for (const it of items) {
        const text = it.title + " " + it.summary;
        if (!f.all && !KEYWORDS.test(text) && !SEND.test(text)) continue;
        if (it.published && Date.parse(it.published) < cutoff) continue;
        const key = norm(it.title);
        if (links.has(it.link)) continue;
        if (seen.has(key)) { const old = seen.get(key); if (!old.alsoIn.includes(f.source)) old.alsoIn.push(f.source); continue; }
        const item = { id: crypto.createHash("sha1").update(it.link).digest("hex").slice(0, 12), title: it.title, link: it.link, source: f.source, outlet: it.outlet, published: it.published, firstSeen: new Date(now).toISOString(), summary: it.summary, score: (text.match(PRIORITY) || []).length + (f.all ? 2 : 0), alsoIn: [], status: "new" };
        inbox.items.push(item); seen.set(key, item); links.add(it.link); added++; kept++;
      }
      report.push(`${f.source}: ${items.length} items, ${kept} new`);
    } catch (e) {
      report.push(`${f.source}: FAILED (${e.message})`);
    }
  }
  inbox.items = inbox.items.filter((i) => Date.parse(i.published || i.firstSeen) >= cutoff)
    .sort((a, b) => (b.published || b.firstSeen).localeCompare(a.published || a.firstSeen));
  inbox.updated = new Date(now).toISOString();
  inbox.lastRun = report;
  fs.mkdirSync(require("path").dirname(INBOX), { recursive: true });
  fs.writeFileSync(INBOX, JSON.stringify(inbox, null, 1) + "\n");
  console.log(report.join("\n"));
  console.log(`${added} new stories; ${inbox.items.length} in the inbox`);
})();
