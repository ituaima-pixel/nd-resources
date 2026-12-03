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
  fs.writeFileSync(path.join(PRIVATE, id + ".json"), JSON.stringify(c));
  const total = c.lessons.reduce((n, l) => n + words(l.body), 0);
  console.log(`${id}: ${c.lessons.length} lessons, ${total} words, ${c.quiz.length} quiz questions`);
  return {
    id: c.id, title: c.title, short: c.short, audience: c.audience, for: c.for, hours: c.hours, price: c.price, image: c.image,
    outcomes: c.outcomes, description: c.description, checked: c.checked, sources: c.sources || [],
    lessons: c.lessons.map((l, i) => ({ title: l.title, minutes: l.minutes, summary: l.summary, ...(i === 0 ? { body: l.body } : {}) })),
    payLink: (index.payLinks || {})[c.id] || "",
  };
});
const bundles = (index.bundles || []).filter((b) => b.courses.every((id) => order.includes(id))).map((b) => ({ ...b, payLink: (index.payLinks || {})[b.id] || "" }));
if (problems.length) { console.error(problems.join("\n")); process.exit(1); }
fs.writeFileSync(path.join(ROOT, "site/courses.json"), JSON.stringify({ intro: index.intro, faq: index.faq, courses, bundles }, null, 1) + "\n");
console.log(`Wrote site/courses.json (${courses.length} courses, ${bundles.length} bundles) and .course-content/`);
