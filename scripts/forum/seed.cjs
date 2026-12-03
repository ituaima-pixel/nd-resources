// Posts the starter conversations and sets up "Ask a clinician" on the Discourse forum.
// Reads forum-seed/seed.json. Safe to re-run: topics are matched by external_id, and the
// group and category are only created when missing.
// Needs DISCOURSE_API_KEY (a Global key for the NDresources admin user).
const fs = require("fs");
const path = require("path");

const BASE = process.env.FORUM_URL || "https://forum.neurodivergentresources.co.uk";
const KEY = process.env.DISCOURSE_API_KEY;
const DRY = process.argv.includes("--dry-run");
const seed = JSON.parse(fs.readFileSync(path.join(__dirname, "../../forum-seed/seed.json"), "utf8"));

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function api(method, url, body) {
  for (let attempt = 0; attempt < 5; attempt++) {
    const res = await fetch(BASE + url, {
      method,
      redirect: "follow",
      headers: { "Api-Key": KEY, "Api-Username": seed.postAs, "Content-Type": "application/json", Accept: "application/json" },
      body: body ? JSON.stringify(body) : undefined,
    });
    if (res.status === 429) { await sleep(5000 * (attempt + 1)); continue; }
    const text = await res.text();
    let json = null;
    try { json = JSON.parse(text); } catch { /* not JSON */ }
    return { status: res.status, json, text };
  }
  throw new Error(`${method} ${url}: rate limited`);
}
function must(r, what) {
  if (r.status >= 200 && r.status < 300) return r.json;
  throw new Error(`${what} failed (${r.status}): ${r.text.slice(0, 400)}`);
}

async function main() {
  if (!seed.approved) { console.log("::notice::forum-seed/seed.json is not approved yet, so nothing was posted."); return; }
  if (!KEY) { console.log("::notice::DISCOURSE_API_KEY is not set, so nothing was posted to the forum."); return; }
  if (DRY) { console.log("Dry run: would post", seed.topics.length, "topics"); return; }

  // 1. Clinicians group (shows a "Clinician" title and flair)
  const g = seed.group;
  let grp = await api("GET", `/groups/${g.name}.json`);
  if (grp.status === 404) {
    must(await api("POST", "/admin/groups.json", { group: { ...g, visibility_level: 0, mentionable_level: 3, messageable_level: 3, members_visibility_level: 0, primary_group: true } }), "Create clinicians group");
    grp = await api("GET", `/groups/${g.name}.json`);
    console.log("Created group", g.name);
  }
  const groupId = must(grp, "Read clinicians group").group.id;
  if ((seed.groupMembers || []).length) {
    const r = await api("PUT", `/groups/${groupId}/members.json`, { usernames: seed.groupMembers.join(",") });
    if (r.status >= 300 && !/already/i.test(r.text)) throw new Error("Add clinicians: " + r.text.slice(0, 300));
  }

  // 2. Categories
  const cats = must(await api("GET", "/categories.json?include_subcategories=true"), "List categories").category_list.categories;
  const byName = new Map();
  const add = (c) => { byName.set(c.name.toLowerCase(), c); (c.subcategory_list || []).forEach(add); };
  cats.forEach(add);
  const c = seed.category;
  let askCat = byName.get(c.name.toLowerCase());
  let newCategory = false;
  if (!askCat) {
    const r = must(await api("POST", "/categories.json", {
      name: c.name, slug: c.slug, color: c.color, text_color: c.text_color,
      permissions: { everyone: 1 },
      custom_fields: { require_topic_approval: c.requireTopicApproval ? "true" : "false", enable_accepted_answers: "true" },
      category_setting_attributes: { require_topic_approval: !!c.requireTopicApproval },
    }), "Create Ask a clinician category");
    askCat = r.category;
    byName.set(c.name.toLowerCase(), askCat);
    newCategory = true;
    console.log("Created category", c.name, askCat.id);
  }

  // 3. Topics
  const urls = {};
  for (const t of seed.topics) {
    const cat = byName.get(t.category.toLowerCase());
    if (!cat) throw new Error(`No forum category called "${t.category}"`);
    const existing = await api("GET", `/t/external_id/${encodeURIComponent(t.externalId)}.json`);
    let topicId;
    if (existing.status === 200 && existing.json && existing.json.id) {
      topicId = existing.json.id;
      console.log("Already posted:", t.title);
    } else {
      const raw = t.raw.replace(/\{\{topic:([\w-]+)\}\}/g, (_, id) => urls[id] || "/");
      const r = must(await api("POST", "/posts.json", { title: t.title, raw, category: cat.id, external_id: t.externalId }), `Post "${t.title}"`);
      topicId = r.topic_id;
      console.log("Posted:", t.title, topicId);
      if (t.pin) {
        must(await api("PUT", `/t/${topicId}/status.json`, { status: t.pin === "global" ? "pinned_globally" : "pinned", enabled: "true", until: "2099-12-31" }), `Pin "${t.title}"`);
      }
      await sleep(1500);
    }
    urls[t.externalId] = `/t/${topicId}`;
  }

  // 4. Category description ("About the Ask a clinician category" topic)
  {
    const show = must(await api("GET", `/c/${askCat.id}/show.json`), "Read category").category;
    const m = String(show.topic_url || "").match(/\/(\d+)\/?$/);
    if (m) {
      const topic = must(await api("GET", `/t/${m[1]}.json`), "Read About topic");
      const postId = topic.post_stream.posts[0].id;
      const raw = c.about.replace(/\{\{topic:([\w-]+)\}\}/g, (_, id) => urls[id] || "/");
      const current = must(await api("GET", `/posts/${postId}.json`), "Read About post").raw;
      if (current.trim() !== raw.trim()) {
        must(await api("PUT", `/posts/${postId}.json`, { post: { raw, edit_reason: "Category description" } }), "Update category description");
        console.log("Updated category description");
      }
    } else {
      console.log("::warning::Could not find the About topic for Ask a clinician; set the description by hand.");
    }
  }
  console.log("Forum seed done.");
}
main().catch((e) => { console.error("::error::" + e.message); process.exit(1); });
