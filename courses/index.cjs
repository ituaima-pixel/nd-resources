// Training courses: order on the site, bundles, Stripe payment links and the questions on /training/.
// Payment links: made automatically by scripts/stripe/courses.cjs (run in every deploy when the STRIPE_SECRET_KEY
// secret is set) and saved in courses/paylinks.json. A link pasted below wins over that file.
// The site adds ?client_reference_id=cpd-<id> to each link so the Stripe webhook knows what was bought.
// No link and the button says "Coming soon".
const fs = require("fs"), path = require("path");
const made = fs.existsSync(path.join(__dirname, "paylinks.json")) ? JSON.parse(fs.readFileSync(path.join(__dirname, "paylinks.json"), "utf8")).links || {} : {};
module.exports = {
  order: [
    "autism-assessment-in-practice",
    "adult-adhd-assessment",
    "differential-diagnosis-autism-adhd",
    "autistic-women-and-girls-assessment",
    "writing-assessment-reports",
    "adhd-prescribing-for-nmps",
  ],
  bundles: [
    { id: "assessor-bundle", title: "Assessor bundle: all five assessment courses", price: 169, hours: 9.5, courses: ["autism-assessment-in-practice", "adult-adhd-assessment", "differential-diagnosis-autism-adhd", "autistic-women-and-girls-assessment", "writing-assessment-reports"], note: "Save £56" },
    { id: "all-courses", title: "All six training courses", price: 199, hours: 12, courses: ["autism-assessment-in-practice", "adult-adhd-assessment", "differential-diagnosis-autism-adhd", "autistic-women-and-girls-assessment", "writing-assessment-reports", "adhd-prescribing-for-nmps"], note: "Save £85" },
  ],
  // Time-limited offer shown on /training/ and course pages between starts and ends (UK dates, inclusive).
  // The code is a Stripe promotion code (15% off course products only); the course payment links allow promotion codes.
  offer: { code: "NEWYEAR15", percent: 15, starts: "2026-12-26", ends: "2027-01-31", heading: "New Year offer: 15% off every training course and bundle", text: "Start the year with your CPD done. Enter the code at checkout. Ends 31 January 2027." },
  // Team discount for services buying for 3 or more people: enquiry form on /training/#teams posts to site/team.php.
  // Elina sends a Stripe invoice and gives each learner access at /learn.php?grant=1.
  teams: { tiers: [{ from: 3, to: 9, percent: 15 }, { from: 10, to: 0, percent: 20 }] },
  payLinks: Object.assign({}, made, {
    // "autism-assessment-in-practice": "https://buy.stripe.com/...",
  }),
  intro: "Short, self-paced online courses for UK clinicians who assess for autism and ADHD or prescribe ADHD medication. Written to NICE guidance, with real-world case examples, reflective activities and a quiz. Pass the quiz to download a certificate of participation and a reflective log you can use for revalidation.",
  faq: [
    { q: "Who are the courses for?", a: "Registered UK health and care professionals who assess for autism or ADHD, or who prescribe or monitor ADHD medication: nurses, psychologists, doctors, speech and language therapists, occupational therapists, pharmacists and others working towards these roles. They are not a qualification to assess or prescribe. Always work within your own competence, your professional code and your employer's policies." },
    { q: "How do the courses work?", a: "Each course has four or five lessons that you read online at your own pace, on a computer, tablet or phone. Each lesson has case examples, guidance to read and a short reflection that you write in the course. Autism assessment in practice also has a short narrated video with subtitles, quick questions, flip cards and a sorting task in every lesson, and the other courses are getting these soon. At the end there is a 10-question quiz. You need 80% to pass, and you can try as many times as you like." },
    { q: "What do I get when I finish?", a: "A PDF certificate of participation with your name, the course, the learning time and a certificate number that anyone can check on our website, plus a reflective log containing your own reflections from each lesson." },
    { q: "Are the courses CPD accredited?", a: "No. The courses are not CPD accredited, and you receive a certificate of participation, not an accredited CPD certificate. UK regulators (NMC, HCPC, GPhC and GMC) do not require learning to be accredited to count towards your CPD: what matters is that it is relevant to your practice and that you reflect on it. You can record the learning time and use your reflective log as evidence. For NMC revalidation, self-paced online learning usually counts as individual learning rather than participatory learning." },
    { q: "How is the learning time worked out?", a: "The learning time on each course includes reading the lessons, reading the linked guidance sections, the case activities, writing your reflections and the quiz. Most people take about that long. Record the time you actually spend." },
    { q: "Do the courses train me to use ADOS-2, ADI-R or other tools?", a: "No. Those tools are copyrighted and their training is only available from authorised trainers. The courses explain where each tool fits, what it can and can't tell you, and how to bring the results together. They never reproduce test materials." },
    { q: "How long do I have access?", a: "12 months from when you buy. Log in any time with your email address. We email you a log-in link, so there is no password to remember." },
    { q: "Can I get a refund?", a: "Yes, within 14 days of buying, as long as you have not taken the quiz. Email hello@neurodivergentresources.co.uk." },
    { q: "Can I buy for my team?", a: "Yes. Services buying for 3 to 9 people get 15% off, and 10 or more get 20% off. Use the team form on this page (or email hello@neurodivergentresources.co.uk) with how many people and which courses. We send one invoice, which you can pay by card or bank transfer, and set up access for each person." },
  ],
};
