"""Adds the family guide on private autism assessments and whether GPs, the NHS and schools accept them
(group "assessment", placed after waiting-for-an-assessment). Rerunning replaces the guide.
Run: python3 scripts/guides/private_assessment.py"""
import json
G = "site/guides.json"; P = "site/products.json"
guides = json.load(open(G)); products = json.load(open(P))

def fig(name, alt, cap):
    return f'<figure class="illus"><img src="/images/illustrations/{name}.svg" alt="{alt}" width="480" height="300" loading="lazy"><figcaption>{cap}</figcaption></figure>'

sections = [
 {"id": "routes", "heading": "Three ways to get an autism assessment", "html":
  "<p>If you think you or your child may be autistic, there are three main routes to an assessment in the UK. They can all lead to a diagnosis. They differ in who pays, how long you wait, and what happens afterwards.</p>"
  + fig("private-assessment-routes", "Three paths start from the same place. The first is the local NHS service: free, but often a long wait. The second is NHS Right to Choose, in England only: free and NHS-funded, often a shorter wait. The third is a private assessment: you pay, and it is usually quickest. All three lead to a report, which you then share with your GP, school or council.", "All three routes end in a report. What matters most is that the assessment is done well.") +
  "<div class=\"table-wrap\" tabindex=\"0\" role=\"region\" aria-label=\"Comparing assessment routes\"><table class=\"wide\"><thead><tr><th scope=\"col\"></th><th scope=\"col\">Local NHS service</th><th scope=\"col\">NHS Right to Choose (England)</th><th scope=\"col\">Private</th></tr></thead><tbody>"
  "<tr><th scope=\"row\">Who pays</th><td>The NHS</td><td>The NHS</td><td>You (or sometimes health insurance)</td></tr>"
  "<tr><th scope=\"row\">How to start</th><td>GP, school or health visitor referral</td><td>Ask your GP to refer you to a provider with an NHS contract</td><td>Contact the provider yourself. Most do not need a GP letter</td></tr>"
  "<tr><th scope=\"row\">Wait</th><td>Often more than a year</td><td>Varies. Often shorter, but some providers now have long lists too</td><td>Usually weeks to a few months</td></tr>"
  "<tr><th scope=\"row\">Counts as an NHS diagnosis?</th><td>Yes</td><td>Yes</td><td>It is a valid diagnosis, but NHS services may check the report before acting on it</td></tr>"
  "<tr><th scope=\"row\">Follow-up and support</th><td>Local post-diagnosis support, where it exists</td><td>Depends on the provider. Ask before you choose</td><td>Only what you pay for</td></tr></tbody></table></div>"
  "<p>If you live in England, check whether <strong>Right to Choose</strong> could work for you before you pay. It is free and the diagnosis is an NHS one. Our guide to <a href=\"/families/waiting-for-an-assessment/\">waiting for an assessment</a> explains how to ask your GP, and what you can do while you wait.</p>"},
 {"id": "is-it-valid", "heading": "Is a private diagnosis a real diagnosis?", "html":
  "<p>Yes. Autism is diagnosed in the same way whether the NHS pays or you do. A diagnosis made by qualified, registered professionals who follow NICE guidance is just as valid as an NHS one.</p>"
  "<p>The problem is that <strong>private assessments vary a lot in quality</strong>. Some are thorough team assessments. Others are short and done by one person, which does not meet NICE guidance. Because of this, there is no rule that says the NHS must accept every private report. Instead, NHS services and GPs usually look at the report and ask one question: <em>does it meet the same standards as an NHS assessment?</em></p>"
  "<p class=\"notice\">Several NHS services and councils publish the same position: they will not ignore a private diagnosis, but the report must meet NICE standards. If it does, it is usually accepted. If it does not, you may be offered an NHS assessment instead, with the usual wait.</p>"},
 {"id": "good-report", "heading": "What a good assessment includes", "html":
  "<p>NICE guidance sets out what an autism assessment should include. A good private provider will follow it and will be happy to tell you how. This is what NHS services look for when they read a private report:</p>"
  + fig("private-report-checklist", "A clipboard holds a report with six ticked items: done by a team of registered professionals; a full developmental history; observation, in person or online; information from school or others; other explanations considered; and a clear outcome with recommendations. A magnifying glass beside it is labelled GP and NHS service check.", "These are the things a GP or NHS service will look for in the report.") +
  "<div class=\"compare\"><div><h3>For children and young people</h3><ul class=\"checklist\">"
  "<li><span><strong>A team</strong>, not one person. NICE recommends a team with different professional backgrounds, for example a paediatrician or psychiatrist, a psychologist and a speech and language therapist. Many local policies ask for at least two clinicians.</span></li>"
  "<li><span>A detailed <strong>developmental history</strong>, usually with a parent, covering early childhood.</span></li>"
  "<li><span><strong>Information from nursery or school</strong>, such as a questionnaire or report from teachers.</span></li>"
  "<li><span><strong>Direct observation</strong> of the child, in person or through online observations.</span></li>"
  "<li><span>A check for <strong>other explanations</strong> and co-occurring conditions, such as ADHD, anxiety, hearing or language difficulties.</span></li>"
  "<li><span>A written report with the outcome, the reasons for it, and <strong>recommendations</strong> for home and school.</span></li></ul></div>"
  "<div><h3>For adults</h3><ul class=\"checklist\">"
  "<li><span>Carried out by professionals with training and experience in adult autism assessment, ideally as part of a team.</span></li>"
  "<li><span>Questions about your <strong>life now and your childhood</strong>. Where possible, someone who knew you as a child, such as a parent or sibling, is asked too.</span></li>"
  "<li><span>Direct observation or a structured conversation with you.</span></li>"
  "<li><span>A check for other explanations and co-occurring conditions, such as ADHD, anxiety, depression or trauma.</span></li>"
  "<li><span>A written report with the outcome, the reasons for it, and recommendations.</span></li></ul></div></div>"
  "<p>All clinicians should be on a professional register you can check online: the <strong>GMC</strong> for doctors, the <strong>HCPC</strong> for psychologists, speech and language therapists and occupational therapists, and the <strong>NMC</strong> for nurses. A questionnaire or online test on its own can never diagnose autism.</p>"},
 {"id": "gp", "heading": "Will my GP accept a private diagnosis?", "html":
  "<p>In most cases, when you send your GP a private report from registered professionals, the practice will add it to your medical record. Many GPs will record the diagnosis straight away. Some practices, or their local NHS service, will first check that the report meets NICE standards.</p>"
  "<p>What a GP <strong>does not have to do</strong> is take over care or prescribing that a private clinician recommends. NHS rules say NHS and private care must be kept separate, and that NHS money cannot be used to pay for part of a private care plan. You keep your full right to NHS care, but the NHS will not pay for the private part.</p>"
  "<h3>What this means in practice</h3><ul>"
  "<li><strong>The diagnosis</strong> can usually go on your NHS record, and the GP can refer you on for other NHS services in the normal way.</li>"
  "<li><strong>Private recommendations</strong>, such as a specific therapy or medicine, are not automatically provided by the NHS. Your GP may refer you to an NHS service to decide.</li>"
  "<li><strong>Your local area's rules matter.</strong> Each Integrated Care Board (ICB) sets its own policy. Some ask NHS teams to review private reports, and a few may offer an NHS re-assessment if the report falls short.</li></ul>"
  "<p>The best thing you can do is <strong>ask your GP before you book</strong>. See the template below.</p>"},
 {"id": "school-council", "heading": "Schools, councils and benefits", "html":
  "<p>Good news: most help at school and from the council does not depend on a diagnosis at all. Schools must support a child's needs, and you can ask the council for an EHC needs assessment without one. A private report can still be very useful evidence, especially its recommendations.</p><ul>"
  "<li><strong>Schools</strong> usually welcome a private report and can use its recommendations in your child's SEN support plan. Share a copy with the SENCO.</li>"
  "<li><strong>Councils</strong> look at the evidence of need for EHC needs assessments and plans. Some have published that they accept private reports that meet NICE standards.</li>"
  "<li><strong>Some NHS children's services</strong> will only offer autism-specific support, such as post-diagnosis groups, after they have reviewed a private report.</li>"
  "<li><strong>Benefits</strong> such as DLA and PIP are based on needs, not diagnosis. A detailed report can help show those needs.</li>"
  "<li><strong>At work or university</strong>, a private report is usually accepted as evidence for reasonable adjustments, Access to Work and Disabled Students' Allowance.</li></ul>"},
 {"id": "adhd-shared-care", "heading": "ADHD medicine and shared care", "html":
  "<p>Many autistic people also have ADHD, so families often ask about private ADHD assessments too. Here the biggest question is not the diagnosis but <strong>medicine</strong>.</p>"
  + fig("shared-care-bridge", "On the left, the ADHD specialist starts the medicine and finds the right dose. On the right, the GP takes over repeat prescriptions and routine checks. A bridge labelled shared care agreement joins them. A sign on the bridge says the GP can say yes or no. Underneath: if the GP says no, you keep getting prescriptions from the specialist, or ask for a referral to an NHS service.", "Shared care is an agreement. The GP can say yes or no.") +
  "<p>ADHD medicine is started by a specialist, who adjusts the dose until it is right (this is called <em>titration</em>). After that, the specialist may ask the GP to take over the repeat prescriptions under a <strong>shared care agreement</strong>, with the specialist still doing yearly reviews.</p><ul>"
  "<li><strong>Shared care is voluntary.</strong> GPs cannot be made to agree to it. The government confirmed in 2025 that practices may decline on clinical or capacity grounds, and the BMA calls it work that GPs can choose to do.</li>"
  "<li><strong>Many areas do not allow shared care with private providers.</strong> Some ICBs only support it when the specialist is NHS-commissioned, including Right to Choose providers.</li>"
  "<li><strong>If the GP says no</strong>, you can keep paying the private clinic for prescriptions and reviews, or ask for a referral to an NHS ADHD service. That usually means the normal NHS wait, and the NHS team may want to do its own assessment.</li>"
  "<li><strong>Right to Choose</strong> providers are NHS-funded, so shared care is more likely, but still not guaranteed. Check with your GP first.</li></ul>"
  "<p class=\"notice\">Before paying for a private ADHD assessment, ask your GP in writing whether they would consider shared care with that provider. If not, add up the cost of private prescriptions and reviews for at least a year.</p>"},
 {"id": "cost", "heading": "How much does a private autism assessment cost?", "html":
  "<p>Prices vary a lot depending on age, the size of the team and what is included. As a guide, in <strong>November 2026</strong>:</p><ul>"
  "<li>Published prices for private autism assessments start at around <strong>£1,500 to £1,700</strong> for adults.</li>"
  "<li>Team assessments for children, and assessments with extra parts such as speech and language or occupational therapy reports, often cost <strong>£2,000 to £3,800</strong> or more. The National Autistic Society's own diagnostic service lists fees of £2,290 to £3,800.</li>"
  "<li>A <strong>combined autism and ADHD</strong> assessment usually costs more. For ADHD, add the ongoing cost of titration, reviews and private prescriptions.</li></ul>"
  "<p>Ask what is included: the number of appointments, who is in the team, whether school information is collected, whether there is a feedback meeting, and whether follow-up is extra. A very cheap or very quick assessment may not meet NICE standards, and that could mean the NHS or council will not accept it.</p>"},
 {"id": "before-you-book", "heading": "Questions to ask before you book", "html":
  "<ol class=\"steps\">"
  "<li><span><strong>Does your assessment follow NICE guidance?</strong> Ask them to explain how.</span></li>"
  "<li><span><strong>Who will be involved</strong>, and what are their professions and registration numbers? Check them on the GMC, HCPC or NMC register.</span></li>"
  "<li><span><strong>What will you look at?</strong> Developmental history, observation (in person or online), and information from school or others.</span></li>"
  "<li><span><strong>Do local GPs, NHS services and councils usually accept your reports?</strong> A good provider will be honest about this.</span></li>"
  "<li><span><strong>What is the total cost</strong>, and what happens if the outcome is unclear or a second appointment is needed?</span></li>"
  "<li><span><strong>What support is there after the assessment?</strong> Is there a feedback meeting, a written report and follow-up?</span></li>"
  "<li><span><strong>Is the service registered with the CQC?</strong> In England, most providers that diagnose must be. You can search the CQC website.</span></li></ol>"
  "<p>You can search our <a href=\"/find-a-clinician/\">Find a clinician</a> directory for UK clinicians who offer assessments. We check each clinician's professional registration before they are listed, but a listing is not a recommendation, so still ask these questions.</p>"},
 {"id": "ask-your-gp", "heading": "Template: asking your GP before you book", "html":
  "<p>You can send something like this through your GP practice's online form or by letter. Keep a copy of the reply.</p>"
  "<div class=\"notice\" style=\"display:grid;gap:.6rem\"><p>Dear Dr [name],</p><p>I am thinking about arranging a private autism assessment for [me / my child, name and date of birth]. The provider says its assessments follow NICE guidance and are carried out by [a team of registered professionals].</p><p>Before I book, please could you tell me:</p><ul><li>whether the practice would add a diagnosis from this assessment to [my / my child's] medical record;</li><li>whether the local NHS service would need to review the report first;</li><li>[for ADHD only] whether the practice would consider a shared care agreement for medicine with this provider.</li></ul><p>I would also like to stay on the NHS waiting list until I know the private route meets our needs.</p><p>Thank you,<br>[Your name]</p></div>"},
 {"id": "nhs-list", "heading": "Should I stay on the NHS waiting list?", "html":
  "<p>Usually, yes, at least until you have the private report and know it has been accepted. You are allowed to use private care and still keep your NHS care.</p><ul>"
  "<li>Tell the NHS service if you get a private diagnosis. If they accept the report, they may close the referral, because you do not need a second assessment.</li>"
  "<li>If the private report does not meet NICE standards, keeping your place on the list means you do not have to start again.</li>"
  "<li>A private diagnosis does not move you up the NHS waiting list.</li></ul>"},
 {"id": "other-nations", "heading": "Scotland, Wales and Northern Ireland", "html":
  "<p>NHS Right to Choose only applies in England. In Scotland, Wales and Northern Ireland, health boards and trusts set their own policies on private diagnoses and shared care. The same principle applies everywhere: a report that meets NICE (or, in Scotland, SIGN 145) standards is the most likely to be accepted. Ask your GP or local service about their policy before you book.</p>"},
 {"id": "after", "heading": "After the assessment", "html":
  "<p>Whatever the outcome, ask for the full written report and keep several copies. Send one to your GP, and share it with school, college or work if you choose to. You do not have to tell anyone about a diagnosis if you do not want to.</p><p>A diagnosis can bring relief, questions and big feelings, for children and adults. Our guides on <a href=\"/families/emotions-autism-adhd/\">emotions</a>, <a href=\"/families/double-empathy-problem/\">the double empathy problem</a> and <a href=\"/families/five-senses-autism-adhd/\">the senses</a> are good next steps, and our free <a href=\"/community/\">community forum</a> is a place to talk to others who have been through it.</p>"},
]

guide = {
 "id": "private-autism-assessment",
 "parent": "families",
 "group": "assessment",
 "label": "Guide for individuals and families",
 "title": "Private autism assessments: will your GP and the NHS accept the diagnosis?",
 "metaTitle": "Private autism assessment UK: will my GP accept it? | ND Resources",
 "description": "A plain-language UK guide to private autism assessments: whether GPs, the NHS, schools and councils accept a private diagnosis, what a NICE-standard report includes, typical costs in 2026, ADHD shared care, and questions to ask before you book.",
 "lede": "With long NHS waits, many families and adults think about paying for a private autism assessment. A private diagnosis can be just as valid as an NHS one, but only if the assessment is done well. This guide explains what GPs, the NHS and schools look for, and what to check before you pay.",
 "checked": "30 November 2026",
 "checkedNote": "Based on NICE guidance, NHS and Department of Health rules on mixing NHS and private care, BMA guidance for GP practices, and published NHS and council policies, summarised in plain language. Policies differ between areas, and in Scotland, Wales and Northern Ireland. Costs are a guide from November 2026. We do not recommend individual assessors or clinics. Not legal or medical advice.",
 "go": "Read the guide",
 "summary": [
  "A private autism diagnosis is a real diagnosis, as long as qualified, registered professionals carried it out in line with NICE guidance.",
  "There is no rule that the NHS must accept every private report. GPs and NHS services usually check that it meets the same standards as an NHS assessment.",
  "Most GPs will add an accepted diagnosis to your record, but they do not have to provide treatment or prescriptions a private clinician recommends.",
  "For ADHD medicine, GPs can say no to shared care, and many areas only allow it with NHS-funded providers. Ask your GP before you pay.",
  "In England, check NHS Right to Choose first. It is free and the diagnosis is an NHS one."
 ],
 "books": [],
 "booksHeading": "Books for after an assessment",
 "booksIntro": "Books from the shop that many families and adults find helpful after a diagnosis. Open a book to see details and buy it on Amazon UK.",
 "carousel": True,
 "bookGroups": [
  {"heading": "For parents and carers", "note": "Understanding your child after an autism diagnosis.",
   "ids": ["uniquely-human", "your-child-is-not-broken", "autism-and-asperger-syndrome-the-facts", "the-autistic-brain"]},
  {"heading": "For adults", "note": "For adults who have just been diagnosed, or are thinking about an assessment.",
   "ids": ["unmasking-autism", "girl-unmasked", "explaining-audhd", "taking-charge-of-adult-adhd"]}
 ],
 "sections": sections,
 "sources": [
  {"title": "NICE (2011, updated 2017). Autism spectrum disorder in under 19s: recognition, referral and diagnosis (CG128)", "url": "https://www.nice.org.uk/guidance/cg128"},
  {"title": "NICE (2012, updated 2021). Autism spectrum disorder in adults: diagnosis and management (CG142)", "url": "https://www.nice.org.uk/guidance/cg142"},
  {"title": "NICE (2018, updated 2019). ADHD: diagnosis and management (NG87)", "url": "https://www.nice.org.uk/guidance/ng87"},
  {"title": "Department of Health (2009). Guidance on NHS patients who wish to pay for additional private care", "url": "https://www.gov.uk/government/publications/nhs-patients-who-wish-to-pay-for-additional-private-care"},
  {"title": "BMA (updated August 2023). General practice responsibility in responding to private healthcare", "url": "https://www.bma.org.uk/advice-and-support/gp-practices/safe-working-and-managing-workload/general-practice-responsibility-in-responding-to-private-healthcare"},
  {"title": "Pulse (September 2025). Care minister defends GP practices' right to decline ADHD shared care arrangements", "url": "https://www.pulsetoday.co.uk/news/clinical-areas/neurology/care-minister-defends-gp-practices-right-to-decline-adhd-shared-care-arrangements/"},
  {"title": "NHS Kent and Medway ICB. Mixing private and NHS treatment", "url": "https://kentandmedway.icb.nhs.uk/about-us/who-we-are/medicines-optimisation/mixing-private-and-nhs-treatment"},
  {"title": "Somerset Council (updated September 2026). Position statement on private autism and ADHD assessments", "url": "https://www.somerset.gov.uk/children-families-and-education/the-local-offer/education/autism-and-adhd-pathway/position-statement-on-private-autism-and-adhd-assessments"},
  {"title": "Oxford Health NHS Foundation Trust (Buckinghamshire CAMHS). Private providers", "url": "https://www.oxfordhealth.nhs.uk/camhs/bucks/neurodevelopment/private"},
  {"title": "National Autistic Society. Before applying for an assessment (diagnostic service fees)", "url": "https://www.autism.org.uk/what-we-do/diagnostic-service/before-applying-for-assessment"},
  {"title": "NHS. Your choices in the NHS", "url": "https://www.nhs.uk/using-the-nhs/about-the-nhs/your-choices-in-the-nhs/"}
 ],
 "related": ["waiting-for-an-assessment", "emotions-autism-adhd", "inattentive-adhd", "double-empathy-problem"],
 "faq": [
  {"q": "Will my GP accept a private autism diagnosis?",
   "a": "Usually, if the report comes from registered professionals and follows NICE guidance. The practice will often add it to your record. Some practices or local NHS services check the report first. Ask your GP before you book."},
  {"q": "Does the NHS have to accept a private diagnosis?",
   "a": "No. There is no rule that every private report must be accepted. NHS services usually accept reports that meet the same standards as an NHS assessment, and may offer an NHS assessment if a report falls short."},
  {"q": "Will my GP prescribe ADHD medicine after a private diagnosis?",
   "a": "Not always. Shared care is voluntary and GPs can decline it. Many areas only allow shared care with NHS-funded providers, including Right to Choose. If your GP says no, you may have to keep paying for private prescriptions."},
  {"q": "How much does a private autism assessment cost in the UK?",
   "a": "In November 2026, published prices start at around £1,500 to £1,700 for adults, and team assessments for children often cost £2,000 to £3,800 or more. Ask what is included."},
  {"q": "Should I come off the NHS waiting list if I go private?",
   "a": "Not until you have the private report and know it has been accepted. You can use private care and keep your NHS care. Tell the NHS service once you have a diagnosis."}
 ]
}

guides = [g for g in guides if g["id"] != guide["id"]]
idx = next(i for i, g in enumerate(guides) if g["id"] == "waiting-for-an-assessment")
guides.insert(idx + 1, guide)

# Link the waiting guide's short "private" section to this guide
w = guides[idx]
for s in w["sections"]:
    if s["id"] == "private" and "private-autism-assessment" not in s["html"]:
        s["html"] = s["html"].replace("<p>Do not take yourself",
            "<p>Our guide to <a href=\"/families/private-autism-assessment/\">private autism assessments</a> explains what GPs and the NHS look for, typical costs and questions to ask.</p><p>Do not take yourself")
if "private-autism-assessment" not in w["related"]:
    w["related"] = ["private-autism-assessment"] + w["related"][:3]

pid = {p["id"] for p in products}
missing = [i for gr in guide["bookGroups"] for i in gr["ids"] if i not in pid]
assert not missing, missing
json.dump(guides, open(G, "w"), indent=2, ensure_ascii=False); open(G, "a").write("\n")
print("ok", len(guides))
