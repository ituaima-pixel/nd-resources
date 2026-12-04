// Training courses: turns the course files in courses/ into
//   site/courses.json      the public catalogue (titles, prices, outcomes, lesson titles, the free first lesson, payment links)
//   .course-content/*.json the full courses with every lesson and quiz. The deploy uploads these one folder ABOVE
//                          public_html (course-content/), so only learn.php can read them, for people who bought the course.
//
// Add a course: copy a file in courses/, change it, and add its id to "order" in courses/index.cjs.
// Run: node scripts/courses/build.cjs   (the deploy runs it too)
const fs = require("fs");
const path = require("path");
const ROOT = path.resolve(__dirname, "../..");
const index = require(path.join(ROOT, "courses/index.cjs"));
const PRIVATE = path.join(ROOT, ".course-content");
fs.mkdirSync(PRIVATE, { recursive: true });

const words = (html) => html.replace(/<[^>]+>/g, " ").split(/\s+/).filter(Boolean).length;
const problems = [];
const order = process.env.CPD_ONLY ? process.env.CPD_ONLY.split(",") : index.order;
const courses = order.map((id) => {
  const c = require(path.join(ROOT, "courses", id + ".cjs"));
  if (c.id !== id) problems.push(`${id}: id inside the file is "${c.id}"`);
  (c.quiz || []).forEach((q, i) => { if (!(q.answer >= 0 && q.answer < q.options.length)) problems.push(`${id}: quiz question ${i + 1} has no valid answer`); });
  if ((c.quiz || []).length < 10) problems.push(`${id}: quiz has ${(c.quiz || []).length} questions (needs 10)`);
  // Interactive version (optional): courses/interactive/<id>.cjs (videos, knowledge checks, flip cards, sorting tasks)
  // and courses/video/<id>.json (the narration, used for the transcript under each video)
  const iFile = path.join(ROOT, "courses/interactive", id + ".cjs"), vFile = path.join(ROOT, "courses/video", id + ".json");
  if (fs.existsSync(iFile)) {
    const acts = require(iFile), vid = fs.existsSync(vFile) ? JSON.parse(fs.readFileSync(vFile, "utf8")) : { modules: [] };
    if (acts.length !== c.lessons.length) problems.push(`${id}: interactive file has ${acts.length} entries for ${c.lessons.length} lessons`);
    acts.forEach((a, i) => {
      (a.checks || []).forEach((q, j) => { if (!(q.answer >= 0 && q.answer < q.options.length)) problems.push(`${id}: lesson ${i + 1} check ${j + 1} has no valid answer`); });
      ((a.sort || {}).items || []).forEach((x, j) => { if (!(x.bin === 0 || x.bin === 1)) problems.push(`${id}: lesson ${i + 1} sort item ${j + 1} needs bin 0 or 1`); });
      if (a.video) {
        const m = vid.modules.find((x) => x.module === a.video);
        if (!m) problems.push(`${id}: lesson ${i + 1} video ${a.video} has no script in courses/video`);
        else a.transcript = m.scenes.flatMap((sc) => sc.lines.map((l) => l.text));
        if (!fs.existsSync(path.join(ROOT, "courses/media", id, `module-${a.video}.mp4`))) problems.push(`${id}: courses/media/${id}/module-${a.video}.mp4 is missing`);
      }
      c.lessons[i].activities = a;
      // the videos go with the private lessons; the first lesson's video is also public (free preview)
      if (a.video) for (const ext of ["mp4", "vtt", "jpg"]) {
        const src = path.join(ROOT, "courses/media", id, `module-${a.video}.${ext}`);
        if (!fs.existsSync(src)) continue;
        fs.mkdirSync(path.join(PRIVATE, "media", id), { recursive: true });
        fs.copyFileSync(src, path.join(PRIVATE, "media", id, `module-${a.video}.${ext}`));
        if (i === 0) { fs.mkdirSync(path.join(ROOT, "site/media/training", id), { recursive: true }); fs.copyFileSync(src, path.join(ROOT, "site/media/training", id, `module-${a.video}.${ext}`)); }
      }
    });
  }
  fs.writeFileSync(path.join(PRIVATE, id + ".json"), JSON.stringify(c));
  const total = c.lessons.reduce((n, l) => n + words(l.body), 0);
  console.log(`${id}: ${c.lessons.length} lessons, ${total} words, ${c.quiz.length} quiz questions`);
  return {
    id: c.id, title: c.title, short: c.short, audience: c.audience, for: c.for, hours: c.hours, price: c.price, image: c.image,
    outcomes: c.outcomes, description: c.description, checked: c.checked, sources: c.sources || [],
    lessons: c.lessons.map((l, i) => ({ title: l.title, minutes: l.minutes, summary: l.summary, ...(i === 0 ? { body: l.body } : {}),
      ...(i === 0 && l.activities && l.activities.video ? { video: `/media/training/${c.id}/module-${l.activities.video}`, transcript: l.activities.transcript } : {}) })),
    interactive: c.lessons.some((l) => l.activities && l.activities.video),
    payLink: (index.payLinks || {})[c.id] || "",
  };
});
const bundles = (index.bundles || []).filter((b) => b.courses.every((id) => order.includes(id))).map((b) => ({ ...b, payLink: (index.payLinks || {})[b.id] || "" }));
if (problems.length) { console.error(problems.join("\n")); process.exit(1); }
fs.writeFileSync(path.join(ROOT, "site/courses.json"), JSON.stringify({ intro: index.intro, faq: index.faq, offer: index.offer || null, teams: index.teams || null, courses, bundles }, null, 1) + "\n");
console.log(`Wrote site/courses.json (${courses.length} courses, ${bundles.length} bundles) and .course-content/`);
