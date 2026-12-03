// Sets up the paid members' space on the Discourse forum: the "members" group (badge flair)
// and a private "Members' lounge" category only that group (and staff) can see, with a pinned welcome post.
// Safe to re-run: the group, category and welcome topic are only created when missing.
// Needs DISCOURSE_API_KEY (a Global key for the NDresources admin user). members.php adds and removes people.
const BASE = process.env.FORUM_URL || "https://forum.neurodivergentresources.co.uk";
const KEY = process.env.DISCOURSE_API_KEY;
const USER = "NDresources";
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function api(method, url, body) {
  for (let attempt = 0; attempt < 5; attempt++) {
    const res = await fetch(BASE + url, { method, headers: { "Api-Key": KEY, "Api-Username": USER, "Content-Type": "application/json", Accept: "application/json" }, body: body ? JSON.stringify(body) : undefined });
    if (res.status === 429) { await sleep(5000 * (attempt + 1)); continue; }
    const text = await res.text();
    let json = null; try { json = JSON.parse(text); } catch {}
    return { status: res.status, json, text };
  }
  throw new Error(`${method} ${url}: rate limited`);
}
const must = (r, what) => { if (r.status >= 200 && r.status < 300) return r.json; throw new Error(`${what} failed (${r.status}): ${r.text.slice(0, 400)}`); };

const WELCOME = `Welcome to the Members' lounge 💚

This is a private space for ND Resources Members. Only members and the moderators can see it, and nothing here appears on Google.

**What's here**
- **Q&A questions:** post your question for the next monthly live Q&A in the Q&A thread each month. You can ask anonymously by sending it to a moderator in a private message instead.
- **New templates:** we post here when a new pack is added to the [members' library](https://www.neurodivergentresources.co.uk/members.php).
- **Early looks:** new guides appear here before they go public, so you can tell us what's missing.
- **Chat:** anything you'd like to talk about with other members.

The same [community rules](/t/16) apply here. Q&As and posts share general information, not personal medical advice.

**If you need help right now:** call Samaritans free on 116 123, text SHOUT to 85258, or call 999 in an emergency.`;

(async () => {
  if (!KEY) { console.log("::notice::DISCOURSE_API_KEY is not set, so nothing was changed."); return; }
  let grp = await api("GET", "/groups/members.json");
  if (grp.status === 404) {
    must(await api("POST", "/admin/groups.json", { group: {
      name: "members", full_name: "ND Resources Members", title: "Member", flair_icon: "heart", flair_bg_color: "C7923A", flair_color: "FFFFFF",
      bio_raw: "People who support ND Resources with a membership. They can see the Members' lounge. Membership: https://www.neurodivergentresources.co.uk/members/",
      visibility_level: 0, members_visibility_level: 2, mentionable_level: 2, messageable_level: 2, primary_group: false,
    } }), "Create members group");
    grp = await api("GET", "/groups/members.json");
    console.log("Created group members");
  } else console.log("Group members already exists");
  must(grp, "Read members group");

  const cats = must(await api("GET", "/categories.json?include_subcategories=true"), "List categories").category_list.categories;
  let lounge = cats.find((c) => c.slug === "members-lounge");
  if (!lounge) {
    lounge = must(await api("POST", "/categories.json", {
      name: "Members' lounge", slug: "members-lounge", color: "C7923A", text_color: "FFFFFF",
      permissions: { members: 1, staff: 1 },
      description: "A private space for ND Resources Members: Q&A questions, new templates and early looks at guides.",
    }), "Create Members' lounge").category;
    console.log("Created category Members' lounge", lounge.id);
  } else console.log("Category Members' lounge already exists", lounge.id);

  const t = await api("GET", "/t/external_id/members-lounge-welcome.json");
  if (t.status === 404) {
    const post = must(await api("POST", "/posts.json", { title: "Welcome to the Members' lounge", raw: WELCOME, category: lounge.id, external_id: "members-lounge-welcome" }), "Post welcome");
    must(await api("PUT", `/t/${post.topic_id}/status.json`, { status: "pinned", enabled: "true" }), "Pin welcome");
    console.log("Posted and pinned welcome topic", post.topic_id);
  } else console.log("Welcome topic already exists");
})().catch((e) => { console.error(e.message); process.exit(1); });
