"""Adds five guides chosen from the most-searched topics list (3 Dec 2026):
EHCPs and the SEND changes, school distress (new /families/ group "school"),
adult signs and diagnosis (new group "adults"), ADHD medicine (group "adhd")
and PDA (group "autism"). Rerunning replaces them.
Illustrations: python3 scripts/guides/top5_svgs.py
Run: python3 scripts/guides/top5.py"""
import json, re
G = "site/guides.json"; P = "site/products.json"
guides = json.load(open(G)); products = json.load(open(P))

def fig(name, alt, cap):
    return f'<figure class="illus"><img src="/images/illustrations/{name}.svg" alt="{alt}" width="480" height="300" loading="lazy"><figcaption>{cap}</figcaption></figure>'

CHECKED = "3 December 2026"
CRISIS = ("<p class=\"notice\">If you or your child are in crisis or at risk of harm, call <strong>999</strong> or go to A&amp;E. "
          "For urgent mental health help that is not an emergency, call <strong>NHS 111</strong> and choose the mental health option. "
          "<strong>Samaritans</strong> are free to call any time on <strong>116 123</strong>, and young people can text <strong>SHOUT</strong> to <strong>85258</strong>.</p>")

# ---------------------------------------------------------------- 1. EHCP
ehcp_sections = [
 {"id": "what", "heading": "What is an EHCP?", "html":
  "<p>An <strong>Education, Health and Care plan (EHCP)</strong> is a legal document from your local council. It sets out a child or young person's special educational needs, the help they must get, and the school or college they will go to. It covers ages 0 to 25.</p>"
  "<p>Most children with special educational needs (SEN) get help through <strong>SEN support</strong> in their school, without an EHCP. An EHCP is for children who need more help than a school can normally give from its own resources.</p>"
  "<p>The big difference is that the help in an EHCP is a <strong>legal duty</strong>. The council must make sure it happens, and you can appeal to a tribunal if you disagree with what is in the plan.</p>"
  "<p>This guide covers <strong>England</strong>. Scotland uses Co-ordinated Support Plans, Wales uses Individual Development Plans and Northern Ireland uses Statements of SEN, each with their own rules.</p>"},
 {"id": "who", "heading": "Does my child need a diagnosis to get one?", "html":
  "<p><strong>No.</strong> The law does not require a diagnosis of autism, ADHD or anything else. What matters is your child's needs.</p>"
  "<p>The legal test for an assessment is simple: the council must assess if your child <strong>has or may have</strong> special educational needs, and <strong>may need</strong> help through an EHCP. This is a low bar on purpose. Councils sometimes say a child must be far behind in their learning, or that the school must first spend a set amount of money. These are not in the law.</p>"
  "<p>Children often need an EHCP for needs that do not show in test results, such as anxiety, sensory overload, meltdowns, social communication or not being able to attend school.</p>"},
 {"id": "how", "heading": "How to ask for an EHC needs assessment", "html":
  "<p>You can ask the council yourself. You do not need the school's permission or support, although it helps if they agree. Young people aged 16 to 25 can ask for themselves.</p>"
  "<ul class=\"checklist\">"
  "<li><span><strong>Write to the council's SEND team</strong> by email, and keep a copy. Say: &quot;I am asking for an Education, Health and Care needs assessment for my child under section 36 of the Children and Families Act 2014.&quot;</span></li>"
  "<li><span><strong>Explain why</strong>: what your child finds hard, what the school has tried, and why it is not enough.</span></li>"
  "<li><span><strong>Attach evidence</strong> if you have it: school reports, any reports from doctors, speech and language therapists, occupational therapists or educational psychologists, and your own notes.</span></li>"
  "<li><span><strong>Note the date.</strong> The legal deadlines start from the day the council gets your request.</span></li></ul>"
  "<p>Your local <strong>SENDIASS</strong> (SEND Information, Advice and Support Service) can help you write it for free. Charities such as <strong>IPSEA</strong> have model letters.</p>"},
 {"id": "timeline", "heading": "The 20-week timeline", "html":
  fig("ehcp-timeline", "A timeline. Week 0: ask the council for an assessment. Week 6: the council decides whether to assess. Week 16: draft plan, with 15 days to reply. Week 20: final plan issued. Below: if the council says no or you disagree with the plan, get mediation advice, then appeal to the SEND Tribunal within 2 months of the decision.", "The legal deadlines from asking for an assessment to getting a final plan.") +
  "<ul>"
  "<li><strong>Within 6 weeks</strong>, the council must tell you whether it will assess.</li>"
  "<li>During the assessment, it must get advice from you, your child, the school, health services, social care and an <strong>educational psychologist</strong>.</li>"
  "<li><strong>Within 16 weeks</strong>, it must tell you whether it will issue a plan. If it will, you get a <strong>draft plan</strong> and have <strong>15 days</strong> to comment and to say which school you want.</li>"
  "<li><strong>Within 20 weeks</strong> of your request, the council must issue the final plan.</li></ul>"
  "<p>Many councils miss these deadlines. Keep a record of dates, and if the council is late, you can complain to the council and then to the Local Government and Social Care Ombudsman.</p>"},
 {"id": "plan", "heading": "What a good plan looks like", "html":
  fig("ehcp-sections", "An EHC plan with sections A, your child's views; B, needs; E, outcomes; F, provision; I, school; K, reports. Sections B, F and I are highlighted. B: every need listed, including sensory, social and emotional. F: help must be specific, saying who, what and how often. I: names the school.", "Sections B, F and I are the ones to check most carefully.") +
  "<p>An EHCP has sections A to K. Three matter most:</p>"
  "<ul><li><strong>Section B (needs)</strong> should describe all of your child's needs, not just learning. That includes communication, sensory, emotional, social and physical needs.</li>"
  "<li><strong>Section F (provision)</strong> is the help your child must get. The SEND Code of Practice says it should be <strong>detailed and specific</strong>, and normally say how much help and how often. &quot;Access to speech and language therapy&quot; is too vague. &quot;A 30-minute session with a speech and language therapist every week&quot; is clear.</li>"
  "<li><strong>Section I (placement)</strong> names the school or college. You have the right to ask for a particular school, including a special school, and the council must agree unless there is a lawful reason not to.</li></ul>"
  "<p>Read the draft line by line and compare it with the reports. If a professional recommended something, it should normally be in the plan. The plan must be reviewed at least <strong>once a year</strong> at an annual review.</p>"},
 {"id": "refused", "heading": "If the council says no", "html":
  "<p>Councils refuse many requests, and many of those decisions are changed on appeal. You can appeal to the <strong>First-tier Tribunal (SEND)</strong> if the council refuses to assess, refuses to issue a plan, or if you disagree with what is in the plan or the school it names.</p>"
  "<ol><li><strong>Contact a mediation adviser</strong>. The council's decision letter tells you how. You do not have to take part in mediation, but you need a <strong>mediation certificate</strong> before you can appeal, unless your appeal is only about the school named.</li>"
  "<li><strong>Appeal within 2 months</strong> of the council's decision letter, or within 1 month of getting your mediation certificate, whichever is later.</li>"
  "<li><strong>Get free help.</strong> IPSEA, SENDIASS and SOS!SEN can explain your options and help you prepare. You do not need a solicitor.</li></ol>"
  "<p>Government figures show that most tribunal appeals that reach a decision go at least partly in the family's favour.</p>"},
 {"id": "changes", "heading": "The 2026 SEND changes: what they mean for you", "html":
  "<p>In February 2026, the government published a Schools White Paper and a consultation called <em>SEND reform: putting children and young people first</em>. The consultation closed on 18 May 2026. Many parents are worried, so here is what we know.</p>"
  "<h3>What has not changed</h3><ul>"
  "<li><strong>The law is the same today.</strong> You can still ask for an assessment, get an EHCP and appeal to the tribunal under the current rules.</li>"
  "<li>The government says existing EHCPs will keep their current legal protections until <strong>at least September 2030</strong>.</li>"
  "<li>The Equality Act 2010 still requires schools to make reasonable adjustments for disabled children, with or without a diagnosis.</li></ul>"
  "<h3>What is being proposed</h3><ul>"
  "<li><strong>Individual Support Plans</strong>: a plan in every school, nursery and college for every child with SEND, setting out their needs and day-to-day support.</li>"
  "<li>New levels of support in mainstream schools, called Targeted, Targeted Plus and Specialist, with more specialist input from an &quot;Experts at Hand&quot; service.</li>"
  "<li>EHCPs would continue for children with the most complex needs, based on new national Specialist Provision Packages.</li>"
  "<li>New laws are expected to start from <strong>September 2029</strong>, with existing EHCPs moving to the new system only at key stages, such as the move to secondary school, from 2030.</li></ul>"
  "<h3>What is still unclear</h3><p>Charities including Contact and IPSEA have raised concerns about how many children will keep an EHCP, whether parents will still be able to name a school, and whether tribunal powers will change. The government says families will still be able to use mediation and appeal to the tribunal. The details depend on a new law that Parliament has not yet passed.</p>"
  "<p class=\"notice\"><strong>Our advice:</strong> do not wait. If your child needs an EHCP now, ask for an assessment now, under the rules that apply today. We will update this section as the new law progresses.</p>"},
 {"id": "help", "heading": "Free help and advice", "html":
  "<ul>"
  "<li><a href=\"https://www.ipsea.org.uk/\" rel=\"noopener\">IPSEA</a>: free legal advice on SEN law, model letters and an advice line.</li>"
  "<li><a href=\"https://councilfordisabledchildren.org.uk/about-us-0/networks/information-advice-and-support-services-network/find-your-local-ias-service\" rel=\"noopener\">Find your local SENDIASS</a>: free, impartial help in every council area.</li>"
  "<li><a href=\"https://contact.org.uk/\" rel=\"noopener\">Contact</a>: helpline and guides for families with disabled children, including updates on the SEND changes.</li>"
  "<li><a href=\"https://www.sossen.org.uk/\" rel=\"noopener\">SOS!SEN</a>: helpline and tribunal support.</li>"
  "<li><a href=\"https://www.gov.uk/children-with-special-educational-needs\" rel=\"noopener\">GOV.UK: children with special educational needs</a>.</li></ul>"
  "<p>If your child is struggling to get to school, see our guide to <a href=\"/families/school-distress/\">school distress and school avoidance</a>. You can also search our <a href=\"/find-a-clinician/\">clinician directory</a> for professionals who write reports or support EHCP applications.</p>"},
]
ehcp = {
 "id": "ehcp-and-send-changes", "parent": "families", "group": "school",
 "label": "Guide for parents and carers",
 "title": "EHCPs explained: how to ask, what to do if you are refused, and the 2026 SEND changes",
 "metaTitle": "EHCP guide for parents and the 2026 SEND changes | ND Resources",
 "description": "A plain-English guide for parents in England: what an Education, Health and Care plan is, how to ask for an assessment without a diagnosis, the 20-week timeline, what a good plan says, how to appeal, and what the 2026 SEND reforms mean.",
 "lede": "An EHCP can make the difference between a child just getting by and a child getting the help they need. This guide explains how to ask for one, what the timeline is, what to do if you are refused, and what the 2026 SEND changes really mean.",
 "checked": CHECKED,
 "checkedNote": "Based on the Children and Families Act 2014, the SEND Code of Practice and the government's 2026 SEND reform papers. This is general information, not legal advice. For your own case, contact IPSEA or your local SENDIASS.",
 "go": "Read the guide",
 "summary": [
  "An EHCP is a legal plan from your council. The help in it must be provided, and you can appeal if you disagree.",
  "Your child does not need a diagnosis. The council must assess if your child has or may have SEN and may need an EHCP.",
  "You can ask yourself, in writing. The whole process should take no more than 20 weeks.",
  "If the council says no, get a mediation certificate and appeal within 2 months. Most appeals that reach a decision go at least partly in the family's favour.",
  "The law has not changed yet. Existing EHCPs keep their protections until at least September 2030, so do not wait to apply."
 ],
 "booksHeading": "Books for supporting your child at school",
 "booksIntro": "Books from the shop that help parents and schools work together. Open a book to see details and buy it on Amazon UK.",
 "books": [], "carousel": True,
 "bookGroups": [
  {"heading": "Working with school", "note": "Practical books on what helps autistic and ADHD children learn.",
   "ids": ["lost-at-school", "managing-adhd-in-school", "how-to-teach-and-manage-children-with-adhd", "autism-in-the-early-years", "collaborative-approaches-to-learning-for-pupils-with-pda"]}
 ],
 "sections": ehcp_sections,
 "sources": [
  {"title": "Children and Families Act 2014, Part 3", "url": "https://www.legislation.gov.uk/ukpga/2014/6/part/3"},
  {"title": "Department for Education and Department of Health (2015). SEND code of practice: 0 to 25 years", "url": "https://www.gov.uk/government/publications/send-code-of-practice-0-to-25"},
  {"title": "Department for Education (2026). SEND reform: putting children and young people first (consultation)", "url": "https://www.gov.uk/government/consultations/send-reform-putting-children-and-young-people-first"},
  {"title": "Department for Education. Information sheet for parents of children and young people with EHCPs (2026)", "url": "https://assets.publishing.service.gov.uk/media/699c0c649f2f510ba1d0ba2f/Information_Sheet_for_parents_of_SEND_CYP_with_EHCPs.pdf"},
  {"title": "DfE Education Hub. Schools white paper: what parents need to know about changes to the SEND system", "url": "https://educationhub.blog.gov.uk/2026/02/schools-white-paper-what-parents-need-to-know-about-changes-to-the-send-system/"},
  {"title": "Contact (2026). Brief overview of the Schools White Paper in England", "url": "https://contact.org.uk/about-contact/news-and-views/brief-overview-of-the-schools-white-paper-in-england/"},
  {"title": "Department for Education. Education, health and care plans statistics", "url": "https://explore-education-statistics.service.gov.uk/find-statistics/education-health-and-care-plans"},
  {"title": "GOV.UK. Appeal to the SEND tribunal", "url": "https://www.gov.uk/complain-to-the-send-tribunal"},
  {"title": "IPSEA. Requesting an EHC needs assessment", "url": "https://www.ipsea.org.uk/requesting-an-ehc-needs-assessment"}
 ],
 "related": ["school-distress", "waiting-for-an-assessment", "pda-explained", "private-autism-assessment"],
 "faq": [
  {"q": "Can I apply for an EHCP without the school's support?", "a": "Yes. Parents can ask the council directly, in writing. Young people aged 16 to 25 can ask for themselves."},
  {"q": "Does my child need a diagnosis for an EHCP?", "a": "No. The council must assess if your child has or may have special educational needs and may need help through an EHCP. A diagnosis is not required."},
  {"q": "How long does an EHCP take?", "a": "The legal limit is 20 weeks from your request to the final plan. The council must decide whether to assess within 6 weeks."},
  {"q": "What can I do if the council refuses to assess?", "a": "You can appeal to the First-tier Tribunal (SEND). You first need a mediation certificate, then appeal within 2 months of the decision, or 1 month after the certificate if that is later."},
  {"q": "Are EHCPs being scrapped?", "a": "No. Under the 2026 proposals EHCPs continue for children with the most complex needs, and existing plans keep their current protections until at least September 2030. The law has not yet changed."},
  {"q": "Can I choose my child's school in an EHCP?", "a": "Under current law you can ask for a particular school, including a special school, and the council must agree unless there is a lawful reason not to."}
 ]
}

# ---------------------------------------------------------------- 2. School distress
sd_sections = [
 {"id": "what", "heading": "What is school distress?", "html":
  "<p>Some children become so anxious or overwhelmed that they cannot get to school, or cannot stay once they are there. You may hear this called <strong>emotionally based school avoidance (EBSA)</strong>, <strong>school distress</strong> or <strong>school can't</strong>. The older term &quot;school refusal&quot; is used less now, because most of these children are not refusing. They want to go but cannot manage it.</p>"
  "<p>It is very common among autistic children, children with ADHD and children with a PDA profile. In a 2025 Newcastle University study of around 1,100 families, almost <strong>4 in 5 parents</strong> said school staff had doubted what they were describing. One in two parents developed a mental health problem of their own.</p>"
  "<p>If this is happening in your family, it is not your fault, and it is not your child being naughty.</p>"},
 {"id": "signs", "heading": "Signs to look out for", "html":
  "<ul><li>Stomach aches, headaches or feeling sick on school mornings, which ease at weekends and in the holidays.</li>"
  "<li>Trouble sleeping on Sunday nights or before school days.</li>"
  "<li>Meltdowns or shutdowns before school, or straight after it.</li>"
  "<li>Being fine at school, according to staff, but falling apart at home. This is often called <strong>masking</strong> or restraint collapse.</li>"
  "<li>Asking again and again about the school day, or refusing to talk about school at all.</li>"
  "<li>Arriving late, leaving early, or spending long periods in the toilets or the medical room.</li></ul>"
  "<p>Our guides on <a href=\"/families/meltdown-warning-signs/\">meltdown warning signs</a> and <a href=\"/families/masking-or-social-skills/\">masking</a> can help you read what is going on.</p>"},
 {"id": "why", "heading": "Why school becomes too much", "html":
  fig("school-distress-cup", "A cup filled with layers: unmet learning needs, friendships, demands and rules, changes and transitions, and noise, lights and crowds, spilling over the top. Notes: holds it together at school, then overflows at home. Can't, not won't. Help means making the cup bigger and taking things out, not pushing harder.", "Lots of small pressures add up until a child can't cope.") +
  "<p>There is rarely one reason. More often, many pressures build up over time:</p>"
  "<ul><li><strong>Sensory overload</strong>: noisy classrooms, corridors, bells, lights, smells in the canteen.</li>"
  "<li><strong>Demands and rules</strong>: strict behaviour systems, uniform, being told what to do all day.</li>"
  "<li><strong>Change</strong>: supply teachers, new timetables, moving to secondary school.</li>"
  "<li><strong>Social pressure</strong>: friendship problems, bullying, not fitting in.</li>"
  "<li><strong>Learning needs that are not met</strong>, such as undiagnosed dyslexia, slow processing or ADHD.</li>"
  "<li><strong>Anxiety</strong> about something specific, such as a teacher, a lesson or toilets.</li></ul>"},
 {"id": "home", "heading": "What you can do at home", "html":
  "<ul class=\"checklist\">"
  "<li><span><strong>Believe your child.</strong> Tell them you can see it is hard and you will work it out together.</span></li>"
  "<li><span><strong>Lower the pressure.</strong> Forcing or dragging a child into school usually makes things worse over time. Calm, low-demand mornings help more.</span></li>"
  "<li><span><strong>Find out what is hard.</strong> Some children can draw it, rate parts of the day from 1 to 5, or write it down more easily than they can talk about it.</span></li>"
  "<li><span><strong>Keep a log</strong>: days missed, what happened before and after, and signs of distress. You will need this for school and for any EHCP request.</span></li>"
  "<li><span><strong>Protect rest and recovery.</strong> A child in burnout needs time to recover before they can return.</span></li>"
  "<li><span><strong>Look after yourself.</strong> Parent groups such as Not Fine in School and Square Peg understand what you are going through.</span></li></ul>"},
 {"id": "school", "heading": "Working with your child's school", "html":
  fig("school-distress-steps", "Five rising steps: keep a log; meet school and ask the SENCO for a support plan; involve the health team such as the GP, CAMHS or your autism or ADHD team; ask for an EHCP if support at school is not enough; if your child is out of school, the council has a Section 19 duty.", "A step-by-step route to getting the right support.") +
  "<p>Ask for a meeting with the <strong>SENCO</strong> and your child's teacher or head of year. Things that often help include:</p>"
  "<ul><li>a named, trusted adult to meet your child at the gate</li><li>a quiet place to go, and a card to leave class without having to explain</li>"
  "<li>arriving before or after the rush, and leaving lessons a few minutes early</li><li>uniform adjustments, ear defenders, and fewer surprises, with changes explained ahead</li>"
  "<li>help for any learning needs, and less homework while things settle</li>"
  "<li>a <strong>short-term part-time timetable</strong>, agreed with you, with a plan to build back up. Government guidance says these should be temporary, not a long-term answer.</li></ul>"
  "<p>Ask for the plan in writing and agree a date to review it. If school support is not enough, ask the council for an <a href=\"/families/ehcp-and-send-changes/\">EHC needs assessment</a>.</p>"},
 {"id": "fines", "heading": "Fines, absence and your rights", "html":
  "<p>Many parents worry about being fined. Here is what the rules say in England.</p>"
  "<ul><li>Schools can <strong>authorise absence</strong> when a child is too unwell to attend, and this includes mental health. Ask your GP or health team for a letter if you can.</li>"
  "<li>School attendance fines are <strong>£80</strong>, rising to <strong>£160</strong> if not paid within 21 days. Councils decide when to issue them.</li>"
  "<li>Department for Education guidance says that for children with SEND or mental health needs, schools and councils should <strong>work with families and put support in place first</strong>, rather than going straight to fines.</li>"
  "<li>If your child will miss <strong>15 school days or more</strong> because of health needs, including mental health, the council has a duty under <strong>section 19 of the Education Act 1996</strong> to arrange suitable education, which might be tuition at home or online.</li></ul>"
  "<p>Be careful if you are encouraged to take your child off the school roll to home educate. You can choose home education, but it means the school and council no longer have to provide education. Get advice from SENDIASS or IPSEA first.</p>"},
 {"id": "help", "heading": "Getting more help", "html":
  CRISIS +
  "<ul><li>Talk to your <strong>GP</strong> about anxiety, low mood or sleep problems. They can refer to CAMHS or other local services.</li>"
  "<li><a href=\"https://notfineinschool.co.uk/\" rel=\"noopener\">Not Fine in School</a>: parent-led information and support groups.</li>"
  "<li><a href=\"https://www.teamsquarepeg.org/\" rel=\"noopener\">Square Peg</a>: resources and campaigning on school attendance difficulties.</li>"
  "<li><a href=\"https://www.youngminds.org.uk/parent/\" rel=\"noopener\">YoungMinds parents helpline</a>: advice on children's mental health.</li>"
  "<li><a href=\"https://www.ipsea.org.uk/\" rel=\"noopener\">IPSEA</a> and your local SENDIASS: free advice on your child's right to education.</li></ul>"},
]
sd = {
 "id": "school-distress", "parent": "families", "group": "school",
 "label": "Guide for parents and carers",
 "title": "School distress and school avoidance: when your child can't go to school",
 "metaTitle": "School avoidance (EBSA) in autism and ADHD: a UK parent guide | ND Resources",
 "description": "A UK guide for parents of autistic and ADHD children who can't get to school: signs of school distress (EBSA), why it happens, what helps at home and at school, attendance fines, section 19 and where to get support.",
 "lede": "When a child can't face school, every morning can feel like a battle. School distress is common in autistic children, children with ADHD and children with a PDA profile. This guide explains why it happens, what helps, and what your rights are.",
 "checked": CHECKED,
 "checkedNote": "Based on Department for Education attendance guidance, the Education Act 1996 and published research on school distress, summarised in plain language. Not legal or medical advice.",
 "go": "Read the guide",
 "summary": [
  "School distress (also called EBSA or school can't) means a child is too anxious or overwhelmed to attend. Most want to go but can't manage it.",
  "Sensory overload, demands, change, social pressure and unmet learning needs often build up together.",
  "Forcing attendance usually makes things worse. Lower the pressure, listen, and keep a log.",
  "Ask school for a written support plan. If that is not enough, ask the council for an EHC needs assessment.",
  "For SEND and mental health needs, schools should put support in place before fines. If your child will miss 15 days or more, the council has a section 19 duty."
 ],
 "booksHeading": "Books about school distress and demand avoidance",
 "booksIntro": "Books from the shop written for parents of children who struggle with school. Open a book to see details and buy it on Amazon UK.",
 "books": [], "carousel": True,
 "bookGroups": [
  {"heading": "For parents", "note": "Understanding why school has become too much, and what helps.",
   "ids": ["cant-not-wont", "low-demand-parenting", "the-family-experience-of-pda", "managing-meltdowns"]},
  {"heading": "To share with school", "note": "Books for teachers and SENCOs.",
   "ids": ["lost-at-school", "collaborative-approaches-to-learning-for-pupils-with-pda", "managing-adhd-in-school"]}
 ],
 "productGroups": [
  {"heading": "Making school days easier", "note": "Ear defenders and plugs for noisy classrooms, soft uniform, fidgets and a visual schedule.",
   "ids": ["alpine-muffy-kids-ear-defenders-25-db-ages-up-to-16", "loop-engage-kids-2-ear-plugs-6-12-yrs", "spectra-seamless-sensory-school-shirt", "spectra-fully-elasticated-school-trousers", "tangle-jr-fidget", "first-then-now-next-later-visual-schedule"]}
 ],
 "sections": sd_sections,
 "sources": [
  {"title": "Newcastle University (2025). Parents of children experiencing school distress (press release, Frontiers in Psychiatry study)", "url": "https://www.ncl.ac.uk/press/articles/archive/2025/04/schooldistressresearch/"},
  {"title": "Department for Education (2024). Working together to improve school attendance", "url": "https://www.gov.uk/government/publications/working-together-to-improve-school-attendance"},
  {"title": "Department for Education (2023). Arranging education for children who cannot attend school because of health needs", "url": "https://www.gov.uk/government/publications/education-for-children-with-health-needs-who-cannot-attend-school"},
  {"title": "Department for Education (2023). Summary of responsibilities where a mental health issue is affecting attendance", "url": "https://www.gov.uk/government/publications/mental-health-issues-affecting-a-pupils-attendance-guidance-for-schools"},
  {"title": "GOV.UK. School attendance and absence: legal action to enforce school attendance", "url": "https://www.gov.uk/school-attendance-absence/legal-action-to-enforce-school-attendance"},
  {"title": "DfE Education Hub (2024). Fines for parents for taking children out of school: what you need to know", "url": "https://educationhub.blog.gov.uk/2024/08/fines-for-parents-for-taking-children-out-of-school-what-you-need-to-know/"},
  {"title": "Education Act 1996, section 19", "url": "https://www.legislation.gov.uk/ukpga/1996/56/section/19"}
 ],
 "related": ["ehcp-and-send-changes", "pda-explained", "meltdown-warning-signs", "anxiety-and-neurodivergence"],
 "faq": [
  {"q": "What is EBSA?", "a": "EBSA stands for emotionally based school avoidance. It describes children who find it very hard to attend school because of anxiety or other emotional distress. Many families prefer the terms school distress or school can't."},
  {"q": "Will I be fined if my autistic child can't go to school?", "a": "Schools can authorise absence when a child is too unwell to attend, including for mental health. For children with SEND, guidance says support should come before fines. Keep a log and ask your GP or health team for evidence."},
  {"q": "Should I force my child to go to school?", "a": "Forcing a distressed child into school usually makes things worse over time. Work with the school on adjustments and a gradual plan instead."},
  {"q": "What is a section 19 duty?", "a": "Section 19 of the Education Act 1996 means the council must arrange suitable education for a child who cannot attend school because of illness or other reasons. Government guidance says councils should act when a child will miss 15 days or more because of health needs."},
  {"q": "Can a part-time timetable help?", "a": "A short-term reduced timetable, agreed with you and reviewed regularly, can help a child return. Guidance says it should not be a long-term arrangement."}
 ]
}

# ---------------------------------------------------------------- 3. Adults
ad_sections = [
 {"id": "why-now", "heading": "Why so many adults are asking now", "html":
  "<p>More adults than ever are wondering whether they are autistic or have ADHD. In the UK, searches for ADHD were three and a half times higher in 2023 than in 2019. Many people recognise themselves when their child is diagnosed, when a friend talks about their own diagnosis, or after reading about it online.</p>"
  "<p>Earlier generations, especially girls and women, were often missed. Many adults have spent years being called shy, lazy, dreamy, &quot;too much&quot; or anxious, without anyone explaining why.</p>"
  + fig("adult-lifelong-patterns", "A line through life. Childhood: called dreamy, shy or too much. Teens: copying others, exhausted. Adult life: coping hard, masking at work. Breaking point: burnout, a new baby or menopause. Then diagnosis.", "Autism and ADHD are lifelong. The signs are usually there in childhood, even if nobody noticed them.")},
 {"id": "autism", "heading": "Common signs of autism in adults", "html":
  "<ul><li>Finding social situations confusing or exhausting, even if you have learned to cope with them.</li>"
  "<li>Copying other people to fit in, and needing a long time alone to recover afterwards.</li>"
  "<li>Taking things literally, or finding it hard to know what others are thinking or feeling.</li>"
  "<li>Strong preferences for routine, and feeling very unsettled by unexpected changes.</li>"
  "<li>Deep, focused interests that you could talk about or study for hours.</li>"
  "<li>Being very sensitive to noise, light, smells, textures or crowds, or sometimes noticing them less than others.</li>"
  "<li>Meltdowns or shutdowns when overwhelmed, and periods of <strong>burnout</strong>.</li></ul>"
  "<p>Autistic women and girls often present differently. Our guide on <a href=\"/families/autistic-girls-and-women/\">autistic girls and women</a> explains more.</p>"},
 {"id": "adhd", "heading": "Common signs of ADHD in adults", "html":
  "<ul><li>Losing focus easily, unless something really interests you, when you may hyperfocus for hours.</li>"
  "<li>Forgetting appointments, losing things, and finding it hard to start, organise or finish tasks.</li>"
  "<li>Running late, underestimating how long things take, or <strong>time blindness</strong>.</li>"
  "<li>Feeling restless inside, fidgeting, talking a lot or interrupting.</li>"
  "<li>Acting on impulse, for example with spending, food or decisions.</li>"
  "<li>Strong emotions that come on fast, and feeling very hurt by criticism.</li></ul>"
  "<p>Our guides to <a href=\"/families/inattentive-adhd/\">inattentive</a>, <a href=\"/families/hyperactive-impulsive-adhd/\">hyperactive-impulsive</a> and <a href=\"/families/combined-adhd/\">combined ADHD</a> go into each type, and our <a href=\"/families/executive-functioning-adhd/\">executive functioning guide</a> has practical tips.</p>"},
 {"id": "both", "heading": "Could it be both?", "html":
  "<p>Yes. Autism and ADHD often go together, and some people call this <strong>AuDHD</strong>. NICE guidance says clinicians assessing for one should think about the other. People with both often describe a tug of war: wanting routine but getting bored by it, or wanting to be social but finding it draining.</p>"
  "<p>Anxiety, depression, OCD and tics are also common alongside autism and ADHD, and can be the reason people first see a doctor. See our guides on <a href=\"/professionals/anxiety-and-neurodivergence/\">anxiety</a> and <a href=\"/professionals/ocd-and-neurodivergence/\">OCD</a>.</p>"},
 {"id": "tests", "heading": "A word about online tests", "html":
  "<p>Short questionnaires such as the <strong>AQ-10</strong> (for autism) and the <strong>ASRS</strong> (for ADHD) are used by GPs and clinics as a first check. They can help you decide whether to ask for an assessment, but they cannot diagnose you. Many online quizzes are not real screening tools at all.</p>"
  "<p>Our <a href=\"/professionals/screening-tools/\">screening tools guide</a> lists the tools clinicians use, with links to official versions.</p>"},
 {"id": "routes", "heading": "How to get an adult assessment in the UK", "html":
  fig("adult-diagnosis-routes", "Start by seeing your GP with notes and a questionnaire. Three routes follow: the NHS adult service, free but with long waits in many areas; Right to Choose, free and NHS-funded with another provider in England; or private, which you pay for, where prices vary so check it follows NICE guidance.", "The three main routes. Right to Choose only applies in England.") +
  "<ul class=\"checklist\">"
  "<li><span><strong>Book a GP appointment</strong>, and ask for a longer one if you can. Bring a short written list of examples from childhood and adult life, and how they affect you now.</span></li>"
  "<li><span><strong>Ask to be referred</strong> to the adult autism or ADHD service. Your GP may ask you to fill in a questionnaire first.</span></li>"
  "<li><span><strong>In England, ask about Right to Choose.</strong> You can choose another NHS-funded provider, which may be quicker. Since 2025 many areas have set yearly limits with providers, so waits vary. Ask the provider for its current wait before you choose.</span></li>"
  "<li><span><strong>If you go private</strong>, check the clinician follows NICE guidance and is registered with a professional body. Read our guide on whether the NHS will <a href=\"/families/private-autism-assessment/\">accept a private diagnosis</a> first, especially if you want ADHD medicine later.</span></li></ul>"
  "<p>Waiting can take a long time. Our guide on <a href=\"/families/waiting-for-an-assessment/\">what you can do while you wait</a> has ideas, and our <a href=\"/find-a-clinician/\">clinician directory</a> lists assessors.</p>"},
 {"id": "prepare", "heading": "Preparing for the assessment", "html":
  "<ul><li>Clinicians usually want to know about your <strong>childhood</strong>. If you can, ask a parent, older relative or someone who knew you as a child to help. School reports can be useful.</li>"
  "<li>Write down examples rather than general statements. &quot;I lost three jobs because I kept missing deadlines&quot; tells more than &quot;I am disorganised&quot;.</li>"
  "<li>Say if you mask, and how much effort everyday life takes. Clinicians may not see it in a short appointment.</li>"
  "<li>Ask for reasonable adjustments for the appointment, such as a quiet room, breaks or questions in writing.</li></ul>"},
 {"id": "after", "heading": "After a diagnosis, or if you decide not to get one", "html":
  "<p>People describe a diagnosis as a relief, a shock, or both. It can take time to look back on your life with new understanding. Many people find it helps to talk to others who have been through it, for example on our <a href=\"/community/\">community forum</a>.</p>"
  "<ul><li><strong>At work</strong>: autism and ADHD are often counted as disabilities under the Equality Act 2010, so your employer must make reasonable adjustments. <a href=\"https://www.gov.uk/access-to-work\" rel=\"noopener\">Access to Work</a> can pay for support.</li>"
  "<li><strong>At university or college</strong>: you may be able to get Disabled Students' Allowance and exam adjustments.</li>"
  "<li><strong>Treatment</strong>: there is no medicine for autism itself, but ADHD medicine can help many adults. See our guide to <a href=\"/families/adhd-medication-uk/\">ADHD medication in the UK</a>.</li></ul>"
  "<p>Some people decide not to seek a formal diagnosis, or cannot get one. Learning about autism and ADHD and using the strategies that help is still worthwhile, and you are welcome in our community either way.</p>"},
]
ad = {
 "id": "adult-autism-adhd-signs", "parent": "families", "group": "adults",
 "label": "Guide for adults",
 "title": "Am I autistic or ADHD? Signs in adults and getting diagnosed later in life",
 "metaTitle": "Signs of autism and ADHD in adults, and how to get diagnosed in the UK | ND Resources",
 "description": "A UK guide for adults who think they might be autistic or have ADHD: common signs, why so many people are missed, AuDHD, online tests, NHS, Right to Choose and private routes, preparing for an assessment and life after diagnosis.",
 "lede": "Many adults only start to wonder about autism or ADHD in their 30s, 40s or later. This guide explains the common signs, why they are often missed, and how to get assessed in the UK.",
 "checked": CHECKED,
 "checkedNote": "Based on NICE guidance on autism in adults (CG142) and ADHD (NG87), and NHS information, summarised in plain language. This guide cannot diagnose you. Talk to your GP about your own situation.",
 "go": "Read the guide",
 "summary": [
  "Autism and ADHD are lifelong, but many adults, especially women, were missed as children.",
  "Signs include finding social life draining, sensory sensitivity and needing routine (autism), and focus, memory, time and restlessness problems (ADHD). Many people have both.",
  "Online quizzes cannot diagnose you. Tools like the AQ-10 and ASRS are only a first check.",
  "Start with your GP. In England you can ask about Right to Choose. If you go private, check the NHS will accept the diagnosis first.",
  "After diagnosis you have rights to reasonable adjustments at work and in education."
 ],
 "booksHeading": "Books for adults finding out about themselves",
 "booksIntro": "Books from the shop written by and for adults with autism or ADHD. Open a book to see details and buy it on Amazon UK.",
 "books": [], "carousel": True,
 "bookGroups": [
  {"heading": "Autistic adults", "note": "Understanding yourself, masking and late diagnosis.",
   "ids": ["unmasking-autism", "taking-off-the-mask", "looking-after-your-autistic-self", "spectrum-women", "strong-female-character"]},
  {"heading": "Adults with ADHD", "note": "Clear, practical books about adult ADHD.",
   "ids": ["how-to-adhd", "taking-charge-of-adult-adhd", "adhd-2-0", "your-brains-not-broken", "faster-than-normal"]},
  {"heading": "Both", "note": "For people who are autistic and have ADHD.",
   "ids": ["explaining-audhd"]}
 ],
 "sections": ad_sections,
 "sources": [
  {"title": "NICE (2012, updated 2021). Autism spectrum disorder in adults: diagnosis and management (CG142)", "url": "https://www.nice.org.uk/guidance/cg142"},
  {"title": "NICE (2018, updated 2019). Attention deficit hyperactivity disorder: diagnosis and management (NG87)", "url": "https://www.nice.org.uk/guidance/ng87"},
  {"title": "NHS. Signs of autism in adults", "url": "https://www.nhs.uk/conditions/autism/signs/adults/"},
  {"title": "NHS. ADHD in adults", "url": "https://www.nhs.uk/conditions/adhd-adults/"},
  {"title": "YouGov (2024). Global search volume for ADHD online skyrockets since 2019", "url": "https://yougov.com/articles/49076-global-search-volume-for-adhd-skyrockets-since-2019"},
  {"title": "ADHD UK. NHS Right to Choose changes", "url": "https://adhduk.co.uk/nhs-right-to-choose-changes/"},
  {"title": "GOV.UK. Access to Work", "url": "https://www.gov.uk/access-to-work"}
 ],
 "related": ["private-autism-assessment", "waiting-for-an-assessment", "autistic-girls-and-women", "adhd-medication-uk"],
 "faq": [
  {"q": "Can you be diagnosed with autism or ADHD as an adult?", "a": "Yes. NICE guidance covers adults, and many people are diagnosed in their 30s, 40s or later. Ask your GP for a referral."},
  {"q": "Are online autism and ADHD tests accurate?", "a": "No online test can diagnose you. Questionnaires like the AQ-10 and ASRS are used as a first check to decide whether a full assessment is needed."},
  {"q": "What is AuDHD?", "a": "AuDHD is an informal name for being both autistic and having ADHD. The two often occur together, and NICE says clinicians should consider both."},
  {"q": "Can I use Right to Choose as an adult?", "a": "In England, yes. Ask your GP to refer you to an NHS-funded provider of your choice. Waits vary because many areas set yearly limits with providers. It does not apply in Scotland, Wales or Northern Ireland."},
  {"q": "Is it worth getting diagnosed as an adult?", "a": "Many adults say a diagnosis helps them understand themselves and get support, adjustments at work, or ADHD treatment. It is a personal choice."}
 ]
}

# ---------------------------------------------------------------- 4. ADHD medicine
med_sections = [
 {"id": "why", "heading": "Why medicine is offered", "html":
  "<p>ADHD medicine does not cure ADHD, but it helps many children and adults focus, control impulses and manage their day. It works best alongside other support, such as changes at home, school or work.</p>"
  "<p>In a 2025 Healthwatch England survey, 44% of people with an ADHD diagnosis said medicine made their traits easier to manage. Whether to try it is a personal decision, and you can stop or change your mind.</p>"
  "<p>NICE guidance says medicine is not usually offered to children under 5 without a second opinion from a specialist. For children aged 5 and over, families are usually offered information and support first.</p>"},
 {"id": "types", "heading": "The main ADHD medicines in the UK", "html":
  fig("adhd-medicines-types", "Two groups. Stimulants: methylphenidate, the first choice for most children; lisdexamfetamine, offered to adults first or to children if needed; dexamfetamine. They work within an hour or so. Non-stimulants: atomoxetine and guanfacine, which build up more slowly.", "Stimulants are tried first for most people. Non-stimulants are an option if stimulants do not suit.") +
  "<h3>Stimulants</h3><ul>"
  "<li><strong>Methylphenidate</strong> (brands include Concerta XL, Medikinet, Equasym XL, Xaggitin XL and Delmosart). For children and teenagers it is usually the first medicine offered. It comes as short-acting tablets or long-acting versions that last most of the day.</li>"
  "<li><strong>Lisdexamfetamine</strong> (Elvanse). For adults, NICE says it or methylphenidate can be offered first. Children may be offered it if methylphenidate has not helped enough after a 6-week trial.</li>"
  "<li><strong>Dexamfetamine</strong>. Sometimes used if lisdexamfetamine helps but its long effect is a problem.</li></ul>"
  "<p>Long-acting methylphenidate brands release the medicine in different ways, so the NHS advises prescribing them <strong>by brand</strong>. Do not swap brands without talking to your prescriber.</p>"
  "<h3>Non-stimulants</h3><ul>"
  "<li><strong>Atomoxetine</strong>. Taken every day, and can take several weeks to work fully.</li>"
  "<li><strong>Guanfacine</strong> (Intuniv). Taken once a day. Licensed for children and young people, and sometimes used for adults by specialists.</li></ul>"
  "<p>Non-stimulants are usually offered if stimulants have not worked or cause side effects that are hard to live with.</p>"},
 {"id": "titration", "heading": "Starting medicine: titration", "html":
  fig("adhd-titration-steps", "A staircase with four steps: start on a low dose; check-ins on sleep, appetite, mood, pulse and blood pressure; the dose goes up step by step; a settled dose is found. Then, under shared care, your GP may take over prescribing.", "Finding the right dose usually takes weeks to months.") +
  "<p>Before starting, the specialist checks your <strong>heart rate, blood pressure, height and weight</strong>, and asks about any heart problems in you or your family.</p>"
  "<p>You then start on a low dose, which is slowly increased until you get the most benefit with the fewest side effects. This is called <strong>titration</strong>. There are regular check-ins, often weekly or every few weeks, by phone, video or in person.</p>"
  "<p>Many people wait a long time to start titration after diagnosis. Healthwatch England found waits of 6 to 10 months at some services in 2025. Ask your service how long it is likely to be, and what support there is in the meantime.</p>"},
 {"id": "side-effects", "heading": "Common side effects and what helps", "html":
  "<table><thead><tr><th>Side effect</th><th>Things that often help</th></tr></thead><tbody>"
  "<tr><td>Less hungry, especially at lunch</td><td>A big breakfast before the medicine kicks in, snacks, and a larger evening meal. Children's height and weight are checked every 6 months.</td></tr>"
  "<tr><td>Trouble getting to sleep</td><td>Taking the dose early in the day. Talk to your prescriber about timing or a shorter-acting version. See our <a href=\"/families/adhd-and-sleep/\">ADHD and sleep guide</a>.</td></tr>"
  "<tr><td>Headaches or stomach aches</td><td>Often settle in the first few weeks. Take with food and drink plenty of water.</td></tr>"
  "<tr><td>Feeling irritable, flat or tearful as it wears off</td><td>Tell your prescriber. A change of dose, timing or medicine can help.</td></tr>"
  "<tr><td>Faster heartbeat or higher blood pressure</td><td>Checked at every review. Tell your prescriber about palpitations or chest pain straight away.</td></tr></tbody></table>"
  "<p>Never stop or change a dose without talking to your prescriber, unless they have told you it is safe to. Report any worrying side effects to your prescriber or GP. You can also report them through the MHRA Yellow Card scheme.</p>"},
 {"id": "shared-care", "heading": "Shared care: when your GP takes over", "html":
  "<p>Once your dose is stable, the specialist may ask your GP to take over prescribing under a <strong>shared care agreement</strong>. The specialist stays involved and reviews you, usually at least once a year.</p>"
  "<p>GPs do not have to agree to shared care. This is more likely to be a problem after a private diagnosis. Our guide on <a href=\"/families/private-autism-assessment/\">private assessments and the NHS</a> explains how to check before you pay.</p>"},
 {"id": "supply", "heading": "If your pharmacy can't get your medicine", "html":
  "<p>From 2023, the UK had serious shortages of some ADHD medicines. Supply has improved since 2024, but some brands and strengths are still sometimes hard to get.</p>"
  "<ul class=\"checklist\">"
  "<li><span><strong>Order early.</strong> Ask for your next prescription about a week before you run out.</span></li>"
  "<li><span><strong>Ask the pharmacy</strong> when they expect stock, and whether another nearby pharmacy has it.</span></li>"
  "<li><span><strong>Contact your prescriber</strong> if you cannot get it. They can check national supply information and may switch you to a different strength, brand or medicine.</span></li>"
  "<li><span><strong>Do not</strong> swap brands of long-acting methylphenidate yourself, or take more short-acting tablets to make up the dose, unless your prescriber tells you to.</span></li></ul>"},
 {"id": "rules", "heading": "Prescriptions, driving and travel", "html":
  "<ul><li><strong>Controlled drugs</strong>: methylphenidate, lisdexamfetamine and dexamfetamine are controlled drugs. Prescriptions are valid for 28 days and are usually for up to 30 days' supply at a time. Atomoxetine and guanfacine are not controlled.</li>"
  "<li><strong>Driving</strong>: you must tell the DVLA if your ADHD affects your ability to drive safely. It is an offence to drive while impaired by any medicine. Some ADHD medicines, such as lisdexamfetamine and dexamfetamine, are covered by drug-driving laws, but you have a legal defence if you take them as prescribed and are not impaired. Carry your prescription or a letter.</li>"
  "<li><strong>Travel abroad</strong>: carry your medicine in its original packaging with a letter from your prescriber. If you are taking more than 3 months' supply of a controlled drug, you need a personal licence from the Home Office. Check the rules of the country you are visiting, as some ban certain ADHD medicines.</li>"
  "<li><strong>School</strong>: if your child needs a dose at school, the school should have a plan to store and give it safely.</li></ul>"},
 {"id": "help", "heading": "Where to find out more", "html":
  "<ul><li><a href=\"https://www.nhs.uk/conditions/attention-deficit-hyperactivity-disorder-adhd/treatment/\" rel=\"noopener\">NHS: ADHD treatment</a>.</li>"
  "<li><a href=\"https://www.medicinesforchildren.org.uk/\" rel=\"noopener\">Medicines for Children</a>: leaflets for parents on each ADHD medicine.</li>"
  "<li><a href=\"https://www.gov.uk/adhd-and-driving\" rel=\"noopener\">GOV.UK: ADHD and driving</a>.</li>"
  "<li><a href=\"https://www.gov.uk/guidance/controlled-drugs-personal-licences\" rel=\"noopener\">GOV.UK: travelling with controlled drugs</a>.</li>"
  "<li><a href=\"https://yellowcard.mhra.gov.uk/\" rel=\"noopener\">MHRA Yellow Card</a>: report side effects.</li>"
  "<li><a href=\"https://adhduk.co.uk/\" rel=\"noopener\">ADHD UK</a>: information and campaigns, including on supply.</li></ul>"
  "<p>Professionals can find prescribing texts in our <a href=\"/shop/prescribing/\">prescribing books</a> section.</p>"},
]
med = {
 "id": "adhd-medication-uk", "parent": "families", "group": "adhd",
 "label": "Guide for individuals and families",
 "title": "ADHD medication in the UK: types, side effects, titration and shared care",
 "metaTitle": "ADHD medication in the UK: a plain-English guide | ND Resources",
 "description": "A plain-English UK guide to ADHD medicine for families and adults: methylphenidate, lisdexamfetamine, atomoxetine and guanfacine, titration, side effects, shared care with your GP, what to do in a shortage, driving and travel.",
 "lede": "Starting ADHD medicine raises lots of questions. Which one? How long until it works? What if the pharmacy has none? This guide explains the medicines used in the UK and what to expect, in plain English.",
 "checked": CHECKED,
 "checkedNote": "Based on NICE guideline NG87, NHS information and Specialist Pharmacy Service supply updates, summarised in plain language. Not medical advice. Always follow your prescriber's instructions.",
 "go": "Read the guide",
 "summary": [
  "Stimulants (methylphenidate, lisdexamfetamine, dexamfetamine) are usually tried first. Non-stimulants (atomoxetine, guanfacine) are an option if they do not suit.",
  "Titration means starting low and increasing step by step, with checks on heart rate, blood pressure, sleep and appetite.",
  "Reduced appetite and trouble sleeping are the most common side effects, and often get easier with changes to timing or dose.",
  "Once stable, your GP may take over prescribing under shared care. GPs do not have to agree.",
  "If your pharmacy can't get your medicine, order early and contact your prescriber. Do not swap brands yourself."
 ],
 "booksHeading": "Books about living well with ADHD",
 "booksIntro": "Books from the shop on ADHD for families and adults. Open a book to see details and buy it on Amazon UK.",
 "books": [], "carousel": True,
 "bookGroups": [
  {"heading": "For parents", "note": "Understanding ADHD treatment and support for your child.",
   "ids": ["adhd-what-every-parent-needs-to-know", "parenting-children-with-adhd", "superparenting-for-add", "my-amazing-adhd-brain"]},
  {"heading": "For adults", "note": "Living with adult ADHD, with or without medicine.",
   "ids": ["adhd-2-0", "taking-charge-of-adult-adhd", "how-to-adhd", "driven-to-distraction"]}
 ],
 "productGroups": [
  {"heading": "Remembering your medicine", "note": "A weekly pill organiser and a vibrating reminder watch.",
   "ids": ["jfa-weekly-pill-organiser-7-day-am-pm", "tabtime-vibrating-reminder-watch"]}
 ],
 "sections": med_sections,
 "sources": [
  {"title": "NICE (2018, updated 2019). Attention deficit hyperactivity disorder: diagnosis and management (NG87)", "url": "https://www.nice.org.uk/guidance/ng87"},
  {"title": "NHS. ADHD: treatment", "url": "https://www.nhs.uk/conditions/attention-deficit-hyperactivity-disorder-adhd/treatment/"},
  {"title": "Specialist Pharmacy Service. Prescribing available medicines to treat ADHD", "url": "https://www.sps.nhs.uk/articles/prescribing-available-medicines-to-treat-adhd/"},
  {"title": "Healthwatch England (2025). The hidden wait to be prescribed ADHD medication", "url": "https://www.healthwatch.co.uk/blog/2025-08-27/hidden-wait-be-prescribed-adhd-medication"},
  {"title": "MHRA (2012). Methylphenidate modified-release: prescribe by brand", "url": "https://www.gov.uk/drug-safety-update"},
  {"title": "GOV.UK. ADHD and driving", "url": "https://www.gov.uk/adhd-and-driving"},
  {"title": "GOV.UK. Drugs and driving: the law", "url": "https://www.gov.uk/drug-driving-law"},
  {"title": "GOV.UK. Controlled drugs: personal licences", "url": "https://www.gov.uk/guidance/controlled-drugs-personal-licences"}
 ],
 "related": ["adhd-and-sleep", "combined-adhd", "adult-autism-adhd-signs", "private-autism-assessment"],
 "faq": [
  {"q": "What is the first ADHD medicine usually offered in the UK?", "a": "For children and teenagers, usually methylphenidate. For adults, NICE says lisdexamfetamine or methylphenidate can be offered first."},
  {"q": "How long does ADHD medicine take to work?", "a": "Stimulants start working within an hour or so of a dose. Finding the right dose through titration usually takes weeks to months. Atomoxetine can take several weeks to work fully."},
  {"q": "What is ADHD titration?", "a": "Titration is starting on a low dose and slowly increasing it, with regular check-ins, until you find the dose that helps most with the fewest side effects."},
  {"q": "Can my GP prescribe ADHD medication?", "a": "Usually only after a specialist has started it and your dose is stable, under a shared care agreement. GPs can decline shared care, which happens more often after a private diagnosis."},
  {"q": "Is there still an ADHD medicine shortage in the UK?", "a": "Supply has improved since 2024, but some brands and strengths are still sometimes hard to get. Order early and contact your prescriber if your pharmacy cannot supply it."},
  {"q": "Can I drive on ADHD medication?", "a": "Yes, if you take it as prescribed and it does not impair your driving. You must tell the DVLA if your ADHD affects your ability to drive safely."}
 ]
}

# ---------------------------------------------------------------- 5. PDA
pda_sections = [
 {"id": "what", "heading": "What is PDA?", "html":
  "<p><strong>PDA</strong> stands for <strong>pathological demand avoidance</strong>. It describes autistic people who avoid everyday demands to an extreme degree, because those demands cause intense anxiety. Many autistic people and families now prefer the phrase <strong>persistent drive for autonomy</strong>, which describes the need for control without calling it pathological.</p>"
  "<p>The term was first used by the UK psychologist <strong>Elizabeth Newson</strong> in the 1980s. The PDA Society describes it as a <strong>profile of autism</strong>. Almost everyone avoids demands sometimes. In PDA, the avoidance is much stronger, affects even things the person wants to do, and is driven by anxiety and a need to feel in control.</p>"},
 {"id": "diagnosis", "heading": "Is PDA a diagnosis?", "html":
  "<p>PDA is not listed as a separate diagnosis in the main diagnostic manuals (DSM-5 and ICD-11), and NICE guidance does not mention it. Some UK clinicians will write <strong>&quot;autism with a PDA profile&quot;</strong> or <strong>&quot;demand-avoidant profile&quot;</strong> in a report. Others prefer not to use the term.</p>"
  "<p>Researchers disagree about it. Some see PDA as a distinct profile. Others argue that demand avoidance is a set of behaviours driven by anxiety and intolerance of uncertainty that can be seen in autism and other conditions. What most agree on is that the behaviour is real, and that standard approaches such as rewards, sanctions and firm boundaries often do not work for these children.</p>"
  "<p>What matters most for getting support at school is a clear description of your child's needs. Our guide to <a href=\"/families/ehcp-and-send-changes/\">EHCPs</a> explains why a diagnosis is not needed for help.</p>"},
 {"id": "signs", "heading": "Common features", "html":
  "<p>The PDA Society describes these features:</p><ul>"
  "<li><strong>Resisting and avoiding ordinary demands</strong>, such as getting dressed, eating or going out, even when the person wants to do them.</li>"
  "<li><strong>Using social strategies to avoid</strong>: distracting, making excuses, negotiating, withdrawing into fantasy, or physically avoiding.</li>"
  "<li><strong>Appearing sociable on the surface</strong>, but finding it hard to understand social boundaries or hierarchy, such as treating adults as equals.</li>"
  "<li><strong>Sudden changes of mood</strong>, often when they feel a loss of control.</li>"
  "<li><strong>Being comfortable in role play and pretend</strong>, sometimes to a great degree.</li>"
  "<li><strong>Intense focus</strong>, often on other people, real or fictional.</li></ul>"
  + fig("pda-demands-anxiety", "A demand such as time for school leads to anxiety shooting up, which leads to avoidance: distracting, excuses, negotiating, role play or meltdown. Even things they want to do can feel like a demand. What helps: lower the pressure, offer choices, use indirect wording, build trust and keep calm.", "Demands trigger a jump in anxiety. Avoidance is a way to feel safe again.")},
 {"id": "help", "heading": "What helps", "html":
  "<p>The PDA Society suggests the <strong>PANDA</strong> approach:</p><ul>"
  "<li><strong>P</strong>ick your battles: decide what really matters, and let the rest go for now.</li>"
  "<li><strong>A</strong>nxiety management: reduce uncertainty, notice early signs of stress, and keep calm yourself.</li>"
  "<li><strong>N</strong>egotiation and collaboration: share control and solve problems together.</li>"
  "<li><strong>D</strong>isguise and manage demands: present requests indirectly and keep the total number of demands down.</li>"
  "<li><strong>A</strong>daptation: be flexible, and have a plan B and plan C.</li></ul>"
  "<p>Many families use a <strong>low-demand</strong> approach for a while, cutting back everyday demands so their child's anxiety can settle. This is not giving up on expectations. It is reducing pressure so your child can cope, then building up again slowly.</p>"
  "<p>Rewards, reward charts and consequences often backfire, because they add more pressure. Praise can feel like a demand too, so some children respond better to quiet, indirect encouragement.</p>"},
 {"id": "language", "heading": "Gentler ways to say things", "html":
  fig("pda-declarative-language", "Three pairs of speech bubbles. Direct demands: put your shoes on now; brush your teeth; tidy your room. Gentler versions: I wonder where our shoes are hiding; the toothbrushes are waiting by the sink; I could use a hand with these Lego, any ideas?", "Declarative language shares information instead of giving an order.") +
  "<p><strong>Declarative language</strong> means making comments rather than giving instructions or asking direct questions. It leaves room for your child to decide what to do. Other ideas that help:</p><ul>"
  "<li>Offer choices: &quot;Do you want to wear the blue or the green jumper?&quot;</li>"
  "<li>Wonder aloud: &quot;I wonder if we could get there before the rain.&quot;</li>"
  "<li>Use humour, play and characters. A toy might ask for help instead of you.</li>"
  "<li>Write it down or use a visual, so the demand comes from the plan rather than from you.</li>"
  "<li>Give time. Walk away and let your child come to it.</li></ul>"},
 {"id": "school", "heading": "PDA and school", "html":
  "<p>Many children with a PDA profile find school extremely hard, and some stop being able to attend. Things that can help include a trusted key adult, flexible approaches to work, choice wherever possible, reduced demands during difficult times, and teaching based on interests. Strict behaviour policies often make things worse.</p>"
  "<p>See our guides on <a href=\"/families/school-distress/\">school distress</a> and <a href=\"/families/ehcp-and-send-changes/\">EHCPs</a> for how to get the right support.</p>"},
 {"id": "parents", "heading": "Looking after yourself", "html":
  "<p>Parenting a child with a PDA profile can be exhausting, and other people may blame your parenting. PDA is not caused by parenting. The strategies that work can look unusual to people who don't understand, and that is OK.</p>"
  "<p>Talk to other parents who get it. The PDA Society runs support and training, and our <a href=\"/community/\">community forum</a> has a parents' area.</p>"
  + CRISIS},
 {"id": "more", "heading": "Where to find out more", "html":
  "<ul><li><a href=\"https://www.pdasociety.org.uk/\" rel=\"noopener\">PDA Society</a>: information, training and support for families, adults and professionals.</li>"
  "<li><a href=\"https://www.autism.org.uk/advice-and-guidance/topics/diagnosis/pda\" rel=\"noopener\">National Autistic Society: demand avoidance</a>.</li></ul>"
  "<p>Our shop has a <a href=\"/shop/pda/\">PDA books section</a>, including books written by PDA adults. Our guide on <a href=\"/families/meltdowns-and-neurodivergence/\">meltdowns</a> may also help.</p>"},
]
pda = {
 "id": "pda-explained", "parent": "families", "group": "autism",
 "label": "Guide for individuals and families",
 "title": "PDA explained: pathological demand avoidance, or persistent drive for autonomy",
 "metaTitle": "PDA (pathological demand avoidance) explained for parents | ND Resources",
 "description": "A plain-language UK guide to PDA, a profile of autism: what demand avoidance looks like, whether it is a diagnosis, why rewards often backfire, the PANDA approach, declarative language, school and support.",
 "lede": "Some autistic children and adults find everyday demands so stressful that they avoid them at almost any cost, even things they want to do. This is often called PDA. This guide explains what it is, the debate about it, and what helps.",
 "checked": CHECKED,
 "checkedNote": "Based on PDA Society guidance and published research on demand avoidance, summarised in plain language. Not medical advice.",
 "go": "Read the guide",
 "summary": [
  "PDA describes autistic people who avoid everyday demands to an extreme degree because of anxiety and a need for control.",
  "It is not a separate diagnosis in DSM-5, ICD-11 or NICE guidance, but some UK reports describe autism with a PDA profile.",
  "Rewards, sanctions and firm boundaries often backfire. Lowering pressure, sharing control and flexibility help more.",
  "The PANDA approach: pick battles, manage anxiety, negotiate, disguise demands, adapt.",
  "Declarative language, choices, humour and visuals can make requests feel less like demands."
 ],
 "booksHeading": "Books about PDA",
 "booksIntro": "Books from our PDA section, including books by PDA adults. Open a book to see details and buy it on Amazon UK.",
 "books": [], "carousel": True,
 "bookGroups": [
  {"heading": "For parents", "note": "Understanding PDA and changing how you approach demands.",
   "ids": ["low-demand-parenting", "the-family-experience-of-pda", "understanding-pathological-demand-avoidance-syndrome-in-chil", "declarative-language-handbook", "cant-not-wont"]},
  {"heading": "By PDA people", "note": "Lived experience from PDA children and adults.",
   "ids": ["pda-by-pdaers", "the-pda-paradox", "can-i-tell-you-about-pda"]},
  {"heading": "For school", "note": "For teachers and SENCOs.",
   "ids": ["collaborative-approaches-to-learning-for-pupils-with-pda"]}
 ],
 "shopLink": {"url": "/shop/pda/", "label": "See all PDA books"},
 "sections": pda_sections,
 "sources": [
  {"title": "PDA Society. What is PDA? and the PANDA approach", "url": "https://www.pdasociety.org.uk/"},
  {"title": "Newson, Le Maréchal and David (2003). Pathological demand avoidance syndrome: a necessary distinction within the pervasive developmental disorders. Archives of Disease in Childhood, 88(7), 595–600", "url": "https://doi.org/10.1136/adc.88.7.595"},
  {"title": "O'Nions et al. (2014). Development of the Extreme Demand Avoidance Questionnaire (EDA-Q). Journal of Child Psychology and Psychiatry, 55(7), 758–768", "url": "https://doi.org/10.1111/jcpp.12149"},
  {"title": "Green et al. (2018). Pathological demand avoidance: symptoms but not a syndrome. The Lancet Child and Adolescent Health, 2(6), 455–464", "url": "https://doi.org/10.1016/S2352-4642(18)30044-0"},
  {"title": "Stuart et al. (2020). Intolerance of uncertainty and anxiety as explanatory frameworks for extreme demand avoidance in children and adolescents. Child and Adolescent Mental Health, 25(2), 59–67", "url": "https://doi.org/10.1111/camh.12336"},
  {"title": "National Autistic Society. Demand avoidance", "url": "https://www.autism.org.uk/advice-and-guidance/topics/diagnosis/pda"}
 ],
 "related": ["school-distress", "meltdowns-and-neurodivergence", "anxiety-and-neurodivergence", "ehcp-and-send-changes"],
 "faq": [
  {"q": "What does PDA stand for?", "a": "PDA stands for pathological demand avoidance. Many people now prefer persistent drive for autonomy, which describes the strong need for control behind it."},
  {"q": "Is PDA a recognised diagnosis in the UK?", "a": "It is not a separate diagnosis in DSM-5, ICD-11 or NICE guidance. Some UK clinicians describe autism with a PDA or demand-avoidant profile in their reports."},
  {"q": "Is PDA caused by bad parenting?", "a": "No. PDA is not caused by parenting. Approaches that work for PDA can look unusual to others, but they are based on reducing anxiety."},
  {"q": "Do reward charts work for PDA?", "a": "Often not. Rewards and consequences add pressure, which can increase anxiety and avoidance. Choice, collaboration and fewer demands tend to work better."},
  {"q": "What is declarative language?", "a": "Declarative language means making comments rather than giving instructions, such as saying I wonder where our shoes are rather than put your shoes on. It leaves the child room to decide."}
 ]
}

def curly(h):
    def fix(t):
        t = re.sub(r'"([^"]*)"', "“\\1”", t)
        return t.replace("'", "’")
    return re.sub(r">([^<]*)<", lambda m: ">" + fix(m.group(1)) + "<", h)

NEW = [ehcp, sd, ad, med, pda]
for g in NEW:
    for s in g["sections"]:
        s["html"] = curly(s["html"].replace("&quot;", '"'))

ids = {g["id"] for g in NEW}
guides = [g for g in guides if g["id"] not in ids]
def insert_after(anchor, g):
    i = max(i for i, x in enumerate(guides) if x["id"] == anchor)
    guides.insert(i + 1, g)
insert_after("private-autism-assessment", ehcp); insert_after("ehcp-and-send-changes", sd)
insert_after("school-distress", ad)
insert_after("adhd-and-sleep", med)
insert_after("autistic-girls-and-women", pda)

by = {g["id"]: g for g in guides}
def relate(gid, new):
    r = by[gid]["related"]
    if new not in r: by[gid]["related"] = [new] + r[:3]
relate("waiting-for-an-assessment", "ehcp-and-send-changes")
relate("meltdowns-and-neurodivergence", "pda-explained")
relate("private-autism-assessment", "adult-autism-adhd-signs")
relate("combined-adhd", "adhd-medication-uk")
relate("autistic-girls-and-women", "adult-autism-adhd-signs")

pid = {p["id"] for p in products}
missing = [i for g in NEW for gr in g.get("bookGroups", []) + g.get("productGroups", []) for i in gr["ids"] if i not in pid]
assert not missing, missing
for g in NEW:
    for r in g["related"]: assert r in by, r
json.dump(guides, open(G, "w"), indent=2, ensure_ascii=False); open(G, "a").write("\n")
print("ok", len(guides))
