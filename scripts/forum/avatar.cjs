// Sets the NDresources forum profile picture from forum-seed/avatar-ndresources.jpg.
// Safe to re-run: Discourse reuses an identical upload.
const fs = require("fs");
const path = require("path");
const BASE = process.env.FORUM_URL || "https://forum.neurodivergentresources.co.uk";
const KEY = process.env.DISCOURSE_API_KEY;
const USER = "NDresources";
const FILE = path.join(__dirname, "../../forum-seed/avatar-ndresources.jpg");

async function main() {
  if (!KEY) { console.log("::notice::DISCOURSE_API_KEY is not set, so the profile picture was not changed."); return; }
  if (!fs.existsSync(FILE)) { console.log("No avatar file, skipping."); return; }
  const headers = { "Api-Key": KEY, "Api-Username": USER, Accept: "application/json" };
  const u = await fetch(`${BASE}/u/${USER}.json`, { headers });
  if (!u.ok) throw new Error(`Read user failed (${u.status})`);
  const userId = (await u.json()).user.id;
  const form = new FormData();
  form.append("type", "avatar");
  form.append("user_id", String(userId));
  form.append("synchronous", "true");
  form.append("file", new Blob([fs.readFileSync(FILE)], { type: "image/jpeg" }), "avatar-ndresources.jpg");
  const up = await fetch(`${BASE}/uploads.json`, { method: "POST", headers, body: form });
  const upText = await up.text();
  if (!up.ok) throw new Error(`Upload failed (${up.status}): ${upText.slice(0, 300)}`);
  const uploadId = JSON.parse(upText).id;
  const pick = await fetch(`${BASE}/u/${USER}/preferences/avatar/pick.json`, {
    method: "PUT",
    headers: { ...headers, "Content-Type": "application/json" },
    body: JSON.stringify({ upload_id: uploadId, type: "uploaded" }),
  });
  if (!pick.ok) throw new Error(`Pick avatar failed (${pick.status}): ${(await pick.text()).slice(0, 300)}`);
  console.log("Profile picture set for", USER, "upload", uploadId);
}
main().catch((e) => { console.error("::error::" + e.message); process.exit(1); });
