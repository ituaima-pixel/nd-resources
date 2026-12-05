"""Adds the family guide for parents whose child already has a private, insurance-funded or Right to Choose
diagnosis and who are wondering whether to get a second (NHS) assessment, for example for an EHCP.
Group "assessment", placed after private-autism-assessment. Rerunning replaces the guide.
The example in the guide is a composite. It must never contain details from a real family.
Run: python3 scripts/guides/already_diagnosed.py"""
import json
G = "site/guides.json"; P = "site/products.json"
guides = json.load(open(G)); products = json.load(open(P))

def fig(name, alt, cap):
    return f'<figure class="illus"><img src="/images/illustrations/{name}.svg" alt="{alt}" width="480" height="300" loading="lazy"><figcaption>{cap}</figcaption></figure>'

sections = [
 {"id": "example", "heading": "A situation many parents describe", "html":
  "<div class=\"notice\" style=\"display:grid;gap:.6rem\"><p><strong>A composite example.</strong> This is not one real family. It brings together worries that many parents share with clinicians.</p>"
  "<p>A parent waited years on an NHS list. In the meantime, their child was assessed through a private provider and diagnosed as autistic, and also with ADHD. School life is still hard: the child holds it together all day, then falls apart at home. The parent asked the council for an EHC needs assessment and was refused. Then a letter arrives: the NHS assessment is finally ready. It is through Right to Choose, with an independent company that also does private assessments.</p>"
  "<p>Several people have told the parent that an NHS diagnosis “carries more weight”. They are worried that if they turn the NHS assessment down, their child will lose out on help.</p></div>"
  "<p>If this sounds like you, you are not doing anything wrong by asking the question. This guide explains why a second assessment is usually not needed, when it can help, and what tends to make the real difference for school support.</p>"},
 {"id": "is-it-less-valid", "heading": "Is a private diagnosis “less valid” than an NHS one?", "html":
  "<p>No, not if the assessment was done well. Autism and ADHD are diagnosed against the same criteria (DSM-5 or ICD-11), using the same kind of assessment, whoever pays for it.</p><ul>"
  "<li><strong>Many NHS-funded assessments are done by independent providers.</strong> Through NHS Right to Choose, and through contracts with local NHS services, the NHS pays independent organisations to carry out assessments. The same clinicians often do NHS-funded and privately funded work.</li>"
  "<li><strong>A Right to Choose diagnosis is an NHS diagnosis.</strong> NHS bodies say it should be treated the same as any other NHS diagnosis.</li>"
  "<li><strong>The “NHS assessment” you are offered may be with a private company.</strong> Many families who are offered an NHS assessment have been referred through Right to Choose. That assessment is NHS-funded, but it is carried out by an independent company, often one that also does private and insurance-funded assessments, with the same clinicians, the same methods and the same reports. Ask who will carry it out. It may even be the company that already diagnosed your child.</li>"
  "<li><strong>A privately funded or insurance-funded diagnosis</strong> is valid if registered professionals carried it out in line with NICE guidance. Health insurance assessments often start with a GP referral, and the report usually goes back to the GP.</li></ul>"
  + fig("one-report-many-uses", "A diagnostic report sits in the middle, with arrows to four places it can be used: the GP adds it to the medical record, the school uses its advice, the council looks at the needs it describes, and other NHS services may review it first. A note says quality and needs matter, not who paid.", "What matters is how well the assessment was done, and the needs it describes.") +
  "<p>What NHS services do check is <strong>quality</strong>. Our guide to <a href=\"/families/private-autism-assessment/\">private autism assessments</a> lists what a NICE-standard report includes. If your report has those parts, it is very unlikely that a second assessment would add anything.</p>"},
 {"id": "ehcp", "heading": "Does a child need an NHS diagnosis for an EHCP?", "html":
  "<p><strong>No. A child does not need any diagnosis for an EHCP, NHS or private.</strong> The council must carry out an EHC needs assessment if a child <em>has or may have</em> special educational needs and <em>may need</em> support through a plan. The test is about needs.</p><ul>"
  "<li>NHS guidance for schools and councils says they <strong>cannot lawfully reject a report just because it was obtained privately</strong>, and that support should be based on need, not on where a diagnosis came from.</li>"
  "<li>When a council refuses an assessment or a plan, the reason is usually about evidence of need or the support the school can already give, not about the diagnosis.</li>"
  "<li>Children who mask at school are often refused because staff do not see their difficulties. More detailed evidence of their needs, from home and from professionals, usually helps more than another diagnosis.</li></ul>"
  "<p>Our <a href=\"/families/ehcp-and-send-changes/\">EHCP guide</a> explains how to ask for an assessment, the 20-week timeline, and what to do if the council says no.</p>"},
 {"id": "why-not", "heading": "Why a second assessment is usually not the answer", "html":
  "<ul class=\"checklist\">"
  "<li><span><strong>It may not be offered.</strong> Some NHS services will not assess a child who already has a diagnosis, or will not accept referrals made only for an EHCP. Others will only review the existing report.</span></li>"
  "<li><span><strong>It may be the same kind of assessment again.</strong> If the NHS offer is through Right to Choose, it is likely to be done by an independent company working in the same way as the private one. The only difference is who pays.</span></li>"
  "<li><span><strong>It will not change the council's decision on its own.</strong> Councils fund support based on needs. Two diagnoses describe the same child with the same needs.</span></li>"
  "<li><span><strong>The result could differ.</strong> A second team might reach a different view, or be less sure, especially if the child masks or has learnt the tasks. You would then have two reports that disagree, which can make things harder, not easier.</span></li>"
  "<li><span><strong>Repeating tests can make them less reliable.</strong> Some observation and questionnaire tools are designed to be used once. Doing them again soon after can give less accurate results.</span></li>"
  "<li><span><strong>It is another long process for your child.</strong> Assessments can be tiring and worrying for children, especially if they already feel different or anxious.</span></li>"
  "<li><span><strong>It uses an NHS place someone else is waiting for.</strong> Many parents say they do not want to take a place they do not need, and a clinician can help you decide.</span></li></ul>"},
 {"id": "when-it-helps", "heading": "When a second look can make sense", "html":
  "<p>There are good reasons to ask for a review or a new assessment. They are about the quality of the report or new questions, not about who paid.</p>"
  + fig("second-assessment-check", "Three questions in a row. One: does the report meet NICE standards, with a team, history, school information and observation? Two: is the diagnosis on the GP record? Three: is support the real problem, since help is based on needs, not diagnosis? If yes, use the report you have and focus on your child's needs. If the report falls short, ask for a review or an NHS assessment.", "Three questions to ask before you go through another assessment.") +
  "<ul><li><strong>The report falls short of NICE standards</strong>, for example one clinician only, no developmental history, or no information from school.</li>"
  "<li><strong>The diagnosis was made a long time ago</strong>, for example in early childhood, and there are new questions now.</li>"
  "<li><strong>There are new or different worries</strong>, such as a possible learning disability, a language disorder, tics, anxiety, OCD or something else that was not looked at.</li>"
  "<li><strong>An NHS service asks to review the report</strong> before it offers treatment or support, such as ADHD medicine or a specialist clinic.</li></ul>"
  "<p class=\"notice\">If one of these applies, ask first for a <strong>review</strong> of the existing report (sometimes called <em>ratification</em>). It is shorter than a full assessment. Be aware that a review can confirm the diagnosis, ask for more information, or occasionally disagree with it.</p>"},
 {"id": "make-it-count", "heading": "How to make your existing diagnosis count", "html":
  "<ol class=\"steps\">"
  "<li><span><strong>Get the full report</strong>, not just a summary letter. Keep several copies, paper and digital.</span></li>"
  "<li><span><strong>Check it is on your child's GP record.</strong> Ask the practice to confirm that the diagnosis has been received and recorded. You can ask for a copy of the summary record, which shows coded diagnoses.</span></li>"
  "<li><span><strong>If anyone questions the report, ask the provider for a short letter</strong> confirming the clinicians' professions and registration, and that the assessment followed NICE guidance.</span></li>"
  "<li><span><strong>Share the report with the school SENCO</strong> and ask how its recommendations will be used in your child's SEN support plan.</span></li>"
  "<li><span><strong>Make needs the centre of your EHCP request.</strong> Pick out what the report says your child finds hard and what help it recommends. Add examples from home, such as after-school exhaustion or shutdowns, and any advice from an educational psychologist, speech and language therapist or occupational therapist.</span></li>"
  "<li><span><strong>Keep a simple diary</strong> for a few weeks: what happened before and after school, sleep, refusals, and what helped. This is strong evidence for children who mask.</span></li></ol>"},
 {"id": "questioned", "heading": "If the council or school questions a private diagnosis", "html":
  "<p>Ask them to put their reasons in writing. Then you can reply with something like this. Keep a copy.</p>"
  "<div class=\"notice\" style=\"display:grid;gap:.6rem\"><p>Dear [name],</p><p>Thank you for your letter about [child's name]. You said that [their private diagnosis / report] [is not enough / needs to be confirmed by the NHS].</p>"
  "<p>The test for an EHC needs assessment under section 36 of the Children and Families Act 2014 is whether [child's name] has or may have special educational needs and may need provision through an EHC plan. A diagnosis is not required, and a report should not be set aside just because it was privately funded.</p>"
  "<p>The report was written by [professions] registered with [GMC / HCPC], and it follows NICE guidance. It describes [two or three key needs] and recommends [key support]. Please tell me which needs you think are not shown by the evidence, so that I can respond.</p>"
  "<p>Yours sincerely,<br>[Your name]</p></div>"
  "<ul><li><strong>Free advice:</strong> IPSEA and your local SENDIASS service give free, independent advice on EHCPs, and can help with letters, mediation and appeals.</li>"
  "<li><strong>Appeals:</strong> if the council refuses to assess or to issue a plan, you can appeal to the SEND Tribunal. You must think about mediation first, but you do not have to agree to it.</li>"
  "<li><strong>Complaints:</strong> if the council does not follow the process or the timelines, you can complain to the council and then to the Local Government and Social Care Ombudsman.</li></ul>"},
 {"id": "talk-it-through", "heading": "Talk it through with the clinician", "html":
  "<p>If an NHS assessment is offered and you already have a diagnosis, tell the service. That is the right thing to do, and it does not put your child's support at risk. Ask them:</p><ul>"
  "<li>Would your service accept the existing report, or review it?</li>"
  "<li>Is there anything a new assessment would add for my child?</li>"
  "<li>If I do not go ahead, can you write to confirm that you have seen the diagnosis and are not reassessing?</li></ul>"
  "<p>A short confirmation letter like this, together with the report, is often more useful to a school or council than a second diagnosis.</p>"},
 {"id": "look-after-yourself", "heading": "Looking after yourself", "html":
  "<p>Many parents spend years filling in forms, chasing waiting lists and gathering evidence. It is exhausting, and it is natural to want to try anything that might help. You are allowed to ask questions, change your mind and get advice.</p>"
  "<p>Our free <a href=\"/community/\">community forum</a> has a parents' area where you can talk to others who have been through EHCP requests and appeals. Our guides on <a href=\"/families/masking-or-social-skills/\">masking</a> and <a href=\"/families/school-distress/\">school distress</a> may help you describe what your child is going through.</p>"},
]

guide = {
 "id": "already-diagnosed-privately",
 "parent": "families",
 "group": "assessment",
 "label": "Guide for individuals and families",
 "title": "Already diagnosed privately? Do you need an NHS assessment too?",
 "metaTitle": "Private autism or ADHD diagnosis: do I need an NHS one too? | ND Resources",
 "description": "A plain-language UK guide for parents whose child already has a private, insurance-funded or Right to Choose autism or ADHD diagnosis: whether an NHS diagnosis carries more weight, whether you need one for an EHCP, when a second assessment makes sense, and how to make your report count.",
 "lede": "Your child already has an autism or ADHD diagnosis from a private or Right to Choose provider, and now an NHS assessment is offered, or someone has told you an NHS diagnosis carries more weight. This guide helps you decide whether a second assessment would really help, and what usually makes the difference for school support.",
 "checked": "5 December 2026",
 "checkedNote": "Based on the Children and Families Act 2014, the SEND code of practice, NICE guidance, and published NHS and council policies on private and Right to Choose diagnoses, summarised in plain language. Policies differ between areas, and in Scotland, Wales and Northern Ireland. The example is a composite and does not describe a real family. We do not recommend individual assessors or clinics. Not legal or medical advice.",
 "go": "Read the guide",
 "summary": [
  "A private or Right to Choose diagnosis made in line with NICE guidance is not “less valid”. Many NHS-funded assessments, including all Right to Choose ones, are done by independent companies that also do private work.",
  "A child does not need any diagnosis, NHS or private, for an EHC needs assessment or plan. The legal test is about needs.",
  "A second assessment rarely changes a council's decision, may not be offered, and could leave you with two reports that disagree.",
  "It can make sense if the report falls short of NICE standards, is old, or there are new worries. Ask for a review first.",
  "Check the diagnosis is on the GP record, share the report with school, and build your EHCP request around your child's needs."
 ],
 "books": [],
 "booksHeading": "Books for parents after a diagnosis",
 "booksIntro": "Books from the shop that many parents find helpful. Open a book to see details and buy it on Amazon UK.",
 "carousel": True,
 "bookGroups": [
  {"heading": "Understanding your child", "note": "For parents after an autism or ADHD diagnosis.",
   "ids": ["uniquely-human", "your-child-is-not-broken", "autism-and-asperger-syndrome-the-facts", "explaining-audhd"]}
 ],
 "sections": sections,
 "sources": [
  {"title": "Children and Families Act 2014, Part 3 (section 36: EHC needs assessments)", "url": "https://www.legislation.gov.uk/ukpga/2014/6/part/3"},
  {"title": "Department for Education and Department of Health (2015). SEND code of practice: 0 to 25 years", "url": "https://www.gov.uk/government/publications/send-code-of-practice-0-to-25"},
  {"title": "IPSEA. Requesting an EHC needs assessment", "url": "https://www.ipsea.org.uk/requesting-an-ehc-needs-assessment"},
  {"title": "NICE (2011, updated 2017). Autism spectrum disorder in under 19s: recognition, referral and diagnosis (CG128)", "url": "https://www.nice.org.uk/guidance/cg128"},
  {"title": "NHS Lancashire and South Cumbria ICB. Right to Choose and private autism and ADHD assessments (for 5 to 18 year olds)", "url": "https://www.lancashireandsouthcumbria.icb.nhs.uk/our-work/special-educational-needs-and-disabilities-send/neurodevelopmental-pathway/right-choose-and-private-autism-and-adhd-assessments"},
  {"title": "Cambridgeshire and Peterborough NHS Foundation Trust. Private neurodevelopmental diagnoses and Right to Choose", "url": "https://www.cpft.nhs.uk/younited-private-neuro-information"},
  {"title": "Somerset Council (updated September 2026). Position statement on private autism and ADHD assessments", "url": "https://www.somerset.gov.uk/children-families-and-education/the-local-offer/education/autism-and-adhd-pathway/position-statement-on-private-autism-and-adhd-assessments"},
  {"title": "GOV.UK. Appeal to the SEND tribunal", "url": "https://www.gov.uk/complain-to-the-send-tribunal"}
 ],
 "related": ["private-autism-assessment", "ehcp-and-send-changes", "right-to-choose", "masking-or-social-skills"],
 "faq": [
  {"q": "Does an NHS autism diagnosis carry more weight than a private one?",
   "a": "Not if the private assessment followed NICE guidance and was done by registered professionals. A Right to Choose diagnosis is an NHS diagnosis. NHS services may review a private report, but they check its quality, not who paid."},
  {"q": "Does my child need an NHS diagnosis to get an EHCP?",
   "a": "No. A child does not need any diagnosis for an EHC needs assessment or plan. The council must assess if the child has or may have special educational needs and may need a plan."},
  {"q": "Should I accept an NHS assessment if my child is already diagnosed?",
   "a": "Tell the service about the existing diagnosis and ask whether they would accept or review the report. A second full assessment is usually only useful if the report falls short of NICE standards, is old, or there are new concerns."},
  {"q": "What if the council says a private diagnosis is not enough?",
   "a": "Ask for their reasons in writing. Remind them that the legal test is about needs, not diagnosis, and ask which needs they think are not shown. Free advice is available from IPSEA and your local SENDIASS."}
 ]
}

guides = [g for g in guides if g["id"] != guide["id"]]
idx = next(i for i, g in enumerate(guides) if g["id"] == "private-autism-assessment")
guides.insert(idx + 1, guide)

# Link from the private assessment guide
p = guides[idx]
for s in p["sections"]:
    if s["id"] == "nhs-list" and "already-diagnosed-privately" not in s["html"]:
        s["html"] += "<p>Already have a private diagnosis and been offered an NHS assessment too? See <a href=\"/families/already-diagnosed-privately/\">do you need an NHS assessment too?</a></p>"
if "already-diagnosed-privately" not in p["related"]:
    p["related"] = ["already-diagnosed-privately"] + p["related"][:3]

pid = {x["id"] for x in products}
missing = [i for gr in guide["bookGroups"] for i in gr["ids"] if i not in pid]
assert not missing, missing
json.dump(guides, open(G, "w"), indent=2, ensure_ascii=False); open(G, "a").write("\n")
print("ok", len(guides))
