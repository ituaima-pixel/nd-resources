"""Adds the fourth and last batch of guides from the most-searched topics list (3 Dec 2026):
work and Access to Work, toilet training, telling a child about their diagnosis, ARFID,
driving, teenagers, and three professional guides (ADHD shared care, SEND classroom
support, neurodiversity-affirming language) in a NEW /professionals/ group "practice".
Rerunning replaces them.
Illustrations: python3 scripts/guides/batch4_svgs.py
Run: python3 scripts/guides/batch4.py"""
import json, re
G = "site/guides.json"; P = "site/products.json"
guides = json.load(open(G)); products = json.load(open(P))

def fig(name, alt, cap):
    return f'<figure class="illus"><img src="/images/illustrations/{name}.svg" alt="{alt}" width="480" height="300" loading="lazy"><figcaption>{cap}</figcaption></figure>'

CHECKED = "3 December 2026"
FAM = "Guide for individuals and families"
PRO = "Guide for professionals"

# ---------------------------------------------------------------- WORK
work_sections = [
 {"id": "rights", "heading": "Your rights at work", "html":
  """<p>Autism, ADHD, dyslexia, dyspraxia and other neurodivergent conditions can count as a <strong>disability</strong> under the <strong>Equality Act 2010</strong> if they have a substantial, long-term effect on everyday life. Many neurodivergent people meet this definition, even if they don't think of themselves as disabled. You don't need a formal diagnosis for the law to apply, although one can make things easier.</p>
  <p>If the Act applies, your employer must not treat you unfairly because of your condition, and must make <strong>reasonable adjustments</strong> so you are not at a disadvantage. In Northern Ireland, similar rights come from the Disability Discrimination Act.</p>"""},
 {"id": "adjustments", "heading": "Reasonable adjustments that often help", "html":
  fig("work-adjustments", "Four groups of adjustments. Environment: quiet desk, headphones, home working. Communication: written instructions, agendas before meetings. Time: flexible hours, regular breaks, extra time. Tasks: clear priorities, checklists, regular check-ins.", "Small changes often make the biggest difference.") +
  """<ul><li><strong>Environment</strong>: a quieter desk away from walkways, noise-cancelling headphones, softer lighting, or working from home some days.</li>
  <li><strong>Communication</strong>: instructions in writing, agendas sent before meetings, clear and direct feedback, and fewer unplanned phone calls.</li>
  <li><strong>Time</strong>: flexible start times, regular short breaks, and extra time for some tasks.</li>
  <li><strong>Tasks</strong>: clear priorities, checklists, task-management apps, and regular short check-ins with your manager.</li>
  <li><strong>Interviews</strong>: questions in advance, a skills test instead of a panel interview, or a chance to see the room first.</li></ul>
  <p>Our guides to <a href="/families/executive-functioning-adhd/">executive functioning</a> and <a href="/families/autistic-and-adhd-burnout/">burnout</a> have more ideas.</p>"""},
 {"id": "telling", "heading": "Should I tell my employer?", "html":
  """<p>It's your choice. You don't have to tell an employer about a diagnosis, before or after you are offered a job. But your employer only has to make adjustments if they know, or could reasonably be expected to know, that you are disabled.</p>
  <p>Some people tell their manager, some tell HR or occupational health only, and some ask for specific adjustments without naming their diagnosis. It can help to focus on <strong>what you need</strong> rather than the label: &quot;I work best with written instructions&quot; is easy for a manager to act on.</p>"""},
 {"id": "atw", "heading": "Access to Work", "html":
  fig("work-access-to-work-steps", "Four steps: apply online, a phone or video assessment, an award letter, then claim costs back. Access to Work can pay for a job coach, equipment, a support worker or travel.", "Access to Work pays for support your employer would not normally provide.") +
  """<p><strong>Access to Work</strong> is a government grant that pays for practical support at work. It is not a benefit and does not affect other benefits. It can pay for things like a <strong>job coach</strong>, a support worker, specialist software or equipment, help with travel, and support at job interviews. There is also help for people whose mental health is affecting their work.</p>
  <ul><li><strong>Who can apply</strong>: people aged 16 or over who live and work in England, Scotland or Wales, with a disability or health condition that affects their work. You need to be in paid work, about to start a job, or have a job interview. Self-employed people can apply too.</li>
  <li><strong>How much</strong>: up to <strong>£69,260 a year</strong> (for awards from April 2026). This limit has not gone up since April 2024.</li>
  <li><strong>Waiting times</strong> are long. In 2025 and 2026, many people waited months for a decision, and self-employed people often waited longer. Apply as early as you can, ideally as soon as you accept a job.</li>
  <li><strong>Northern Ireland</strong> has its own Access to Work scheme, run through nidirect.</li></ul>
  <p>The government has said it wants to reform Access to Work, so check GOV.UK for the latest rules.</p>"""},
 {"id": "problems", "heading": "If things go wrong", "html":
  """<ul><li>Put your request for adjustments <strong>in writing</strong> and keep copies.</li>
  <li>Ask for an <strong>occupational health</strong> referral if your employer has a service.</li>
  <li><strong>Acas</strong> gives free, confidential advice on rights at work, on 0300 123 1100.</li>
  <li>If you are a union member, contact your union rep.</li>
  <li>For discrimination claims, there are strict time limits (usually 3 months less one day), so get advice early.</li></ul>
  <p>If work stress is affecting your health, talk to your GP. Our guide on <a href="/families/benefits-dla-pip-carers/">benefits</a> explains PIP, which you can get while working.</p>"""},
]
work = {
 "id": "work-and-access-to-work", "parent": "families", "group": "adults", "label": FAM,
 "title": "Work, reasonable adjustments and Access to Work",
 "metaTitle": "Autism, ADHD and work: reasonable adjustments and Access to Work | ND Resources",
 "description": "A UK guide for neurodivergent adults at work: your rights under the Equality Act, reasonable adjustments that help with autism, ADHD and dyslexia, whether to tell your employer, and how Access to Work grants work in 2026.",
 "lede": "Work can be a great fit for neurodivergent people when the setting is right. This guide explains your rights, the adjustments that often help, whether to tell your employer, and how to get an Access to Work grant.",
 "checked": CHECKED,
 "checkedNote": "Based on the Equality Act 2010, GOV.UK guidance on reasonable adjustments and the Access to Work factsheet (2026/27 grant limit), summarised in plain language. Not legal advice.",
 "go": "Read the guide",
 "summary": [
  "Autism, ADHD, dyslexia and dyspraxia can count as a disability under the Equality Act 2010, even without a formal diagnosis.",
  "Employers must make reasonable adjustments, such as a quieter desk, written instructions or flexible hours.",
  "You don't have to tell your employer, but they only have to make adjustments if they know.",
  "Access to Work can pay for a job coach, equipment, a support worker or travel, up to £69,260 a year.",
  "Waits for Access to Work are long, so apply as soon as you accept a job. Acas gives free advice."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books for neurodivergent adults at work",
 "booksIntro": "Books from the shop on organisation, focus and looking after yourself. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "ADHD at work", "note": "Getting organised and staying on track.", "ids": ["smart-but-scattered-guide-to-success", "order-from-chaos", "taking-charge-of-adult-adhd", "how-to-adhd"]},
  {"heading": "Autism at work", "note": "Sensory needs and looking after yourself.", "ids": ["looking-after-your-autistic-self", "too-loud-too-bright-too-fast-too-tight", "unmasking-autism", "spectrum-women"]}
 ],
 "productGroups": [
  {"heading": "For a calmer, more focused workspace", "note": "Blocking noise and keeping your body busy while you concentrate.", "ids": ["loop-switch-2-adjustable-ear-plugs", "soundcore-anker-space-one-noise-cancelling-headphones", "bontec-standing-desk-converter-80cm", "agm-mini-under-desk-pedal-exerciser", "fidgi-pen-the-original-fidget-pen"]}
 ],
 "shopLink": {"url": "/shop/focus-work/", "label": "See all focus and work products"},
 "sections": work_sections,
 "sources": [
  {"title": "GOV.UK. Access to Work factsheet for customers", "url": "https://www.gov.uk/government/publications/access-to-work-factsheet/access-to-work-factsheet-for-customers"},
  {"title": "GOV.UK. Access to Work: get support if you have a disability or health condition", "url": "https://www.gov.uk/access-to-work"},
  {"title": "GOV.UK. Reasonable adjustments for disabled workers", "url": "https://www.gov.uk/reasonable-adjustments-for-disabled-workers"},
  {"title": "Acas. Neurodiversity at work", "url": "https://www.acas.org.uk/neurodiversity-at-work"},
  {"title": "National Audit Office (2026). The Access to Work scheme", "url": "https://www.nao.org.uk/reports/the-access-to-work-scheme/"}
 ],
 "related": ["autistic-and-adhd-burnout", "adult-autism-adhd-signs", "executive-functioning-adhd", "benefits-dla-pip-carers"],
 "faq": [
  {"q": "Is ADHD or autism a disability at work?", "a": "It can be. Under the Equality Act 2010, a condition counts as a disability if it has a substantial, long-term effect on everyday life. Many autistic people and people with ADHD meet this definition."},
  {"q": "Do I have to tell my employer I have ADHD or autism?", "a": "No. It's your choice. But your employer only has to make reasonable adjustments if they know, or should reasonably know, about your condition."},
  {"q": "What can Access to Work pay for?", "a": "Practical support such as a job coach, a support worker, equipment or software, travel to work and help at job interviews, up to £69,260 a year."},
  {"q": "How long does Access to Work take?", "a": "Waits have been long, often several months, and longer for self-employed people. Apply as soon as you accept a job."}
 ]
}

# ---------------------------------------------------------------- TOILET
toilet_sections = [
 {"id": "why", "heading": "Why toilet training can take longer", "html":
  """<p>Many autistic children and children with ADHD learn to use the toilet later than other children. This is common and is not a sign that you are doing anything wrong. Reasons can include:</p>
  <ul><li><strong>Interoception</strong>: not noticing the body signals that say &quot;I need a wee&quot; until it is too late. Our guide on <a href="/families/movement-and-body-senses/">body senses</a> explains more.</li>
  <li><strong>Sensory differences</strong>: the noise of a flush or hand dryer, a cold seat, or the smell of the toilet can be too much.</li>
  <li><strong>Change and routine</strong>: moving from nappies to the toilet is a big change.</li>
  <li><strong>Attention</strong>: children with ADHD may be too busy playing to stop and go.</li>
  <li><strong>Constipation</strong>, which is very common in autistic children and makes accidents and soiling more likely.</li></ul>"""
  + fig("toilet-bathroom-comfort", "A bathroom made more comfortable: a footstool so knees are raised, a smaller seat, ear defenders for a loud flush, a picture sequence on the wall, and a favourite toy for sitting time.", "Small changes can make the bathroom feel safer.")},
 {"id": "ready", "heading": "Signs your child may be ready", "html":
  """<ul class="checklist"><li><span>Staying dry for an hour or two at a time.</span></li>
  <li><span>Showing they know they are weeing or pooing, for example by going quiet, hiding or pulling at their nappy.</span></li>
  <li><span>Being able to sit on a potty or toilet for a minute or two.</span></li>
  <li><span>Being able to follow a simple instruction or picture.</span></li></ul>
  <p>Your child does not need to talk to be ready. Many children learn with pictures, signs or a sound. ERIC suggests not waiting too long: you can start getting your child used to the bathroom early, and keeping a simple wee and poo chart for a few days helps you spot patterns.</p>"""},
 {"id": "steps", "heading": "Step by step", "html":
  fig("toilet-steps", "A picture sequence: pants down, sit, wee or poo, wipe, flush, pants up, wash hands. Tips: use the same words, start with a few sits a day, and praise sitting, not just success.", "A visual sequence helps many children learn each step.") +
  """<ol><li><strong>Get the body ready</strong>: plenty of drinks and fibre, and ask your GP or health visitor to check for constipation first.</li>
  <li><strong>Make the bathroom comfortable</strong>: a step for their feet, a smaller seat, and a fan or ear defenders if the flush is too loud.</li>
  <li><strong>Use a visual sequence</strong> of each step, and a short social story about using the toilet.</li>
  <li><strong>Build sitting into the routine</strong>: after meals, after waking and before bath time, for a few minutes with a favourite toy or song.</li>
  <li><strong>Praise sitting and trying</strong>, not just success. Keep it calm and low pressure.</li>
  <li><strong>Move to pants in the day</strong> when they are having some success. Night-time dryness often comes much later.</li></ol>
  <p>A <strong>vibrating reminder watch</strong> can help older children who don't notice body signals.</p>"""},
 {"id": "accidents", "heading": "Accidents and setbacks", "html":
  """<p>Accidents are part of learning. Clean up calmly without telling off, as shame can make children hold on, which leads to constipation. Setbacks are common after illness, a new baby, starting school or other changes.</p>
  <p>Our guide to <a href="/families/movement-and-body-senses/">body senses</a> has ideas for building body awareness, and our guide to <a href="/families/pda-explained/">PDA</a> has tips if demands make things harder.</p>"""},
 {"id": "help", "heading": "Getting help", "html":
  """<ul><li>Talk to your <strong>health visitor, school nurse or GP</strong>, especially if your child is soiling, often constipated or in pain.</li>
  <li>Ask about your local <strong>NHS children's continence service</strong>. Some areas provide free nappies or pull-ups for older children with additional needs.</li>
  <li><strong>ERIC</strong>, the children's bowel and bladder charity, has a free helpline and guides for autistic children.</li>
  <li>If your child has an EHCP, toileting support can be written into it.</li></ul>"""},
]
toilet = {
 "id": "toilet-training-autism-adhd", "parent": "families", "group": "everyday-life", "label": FAM,
 "title": "Toilet training autistic children and children with ADHD",
 "metaTitle": "Toilet training an autistic child or child with ADHD: a UK guide | ND Resources",
 "description": "A practical guide to toilet training autistic children and children with ADHD: why it can take longer, signs of readiness, step-by-step tips with visual supports, constipation, accidents and where to get NHS help.",
 "lede": "Toilet training often takes longer for autistic children and children with ADHD, and that's OK. This guide explains why, how to tell when your child might be ready, and calm, practical steps that help.",
 "checked": CHECKED,
 "checkedNote": "Based on guidance from ERIC (the children's bowel and bladder charity) and NHS advice on toilet training and constipation, summarised in plain language. Not medical advice.",
 "go": "Read the guide",
 "summary": [
  "Many neurodivergent children learn to use the toilet later. It's common and not your fault.",
  "Body signals, sensory differences, change and constipation can all make it harder.",
  "Get constipation checked first, then use visual steps, a routine of regular sits and lots of praise.",
  "Clean up accidents calmly. Shame can lead to holding on and constipation.",
  "Your health visitor, GP, local continence service and ERIC's helpline can all help."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books to help with body signals",
 "booksIntro": "Books from the shop on noticing what your body is telling you. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "For children", "note": "Picture books about body signals.", "ids": ["listening-to-my-body", "interoception-how-i-feel"]},
  {"heading": "For parents", "note": "Understanding body awareness and sensory needs.", "ids": ["interoception-and-regulation", "raising-a-sensory-smart-child", "the-out-of-sync-child"]}
 ],
 "productGroups": [
  {"heading": "Reminders", "note": "A silent vibrating watch for children who don't notice the signal in time.", "ids": ["e-vibra-potty-training-reminder-watch"]}
 ],
 "sections": toilet_sections,
 "sources": [
  {"title": "ERIC. Toileting support for autistic children", "url": "https://eric.org.uk/children-with-additional-needs/toileting-support-for-autistic-children/"},
  {"title": "ERIC. Potty training children with additional needs", "url": "https://eric.org.uk/potty-training/children-additional-needs/"},
  {"title": "NHS. How to potty train", "url": "https://www.nhs.uk/baby/babys-development/potty-training-and-bedwetting/how-to-potty-train/"},
  {"title": "NHS. Constipation in children", "url": "https://www.nhs.uk/conditions/constipation/"}
 ],
 "related": ["movement-and-body-senses", "early-signs-of-autism", "five-senses-autism-adhd", "pda-explained"],
 "faq": [
  {"q": "When should an autistic child be toilet trained?", "a": "There is no set age. Many autistic children learn later than others. Look for signs of readiness, such as staying dry for an hour or two, rather than an age."},
  {"q": "Why won't my autistic child poo on the toilet?", "a": "Common reasons include constipation, fear of the flush or the feeling of sitting, and not noticing body signals. Ask your GP to check for constipation first."},
  {"q": "Can I get free nappies for an older child?", "a": "In many areas, the NHS children's continence service provides products for children with additional needs over a certain age. Ask your health visitor, school nurse or GP."}
 ]
}

# ---------------------------------------------------------------- TELLING
tell_sections = [
 {"id": "why", "heading": "Why telling your child matters", "html":
  """<p>Many parents worry that telling their child they are autistic or have ADHD will upset them or make them feel different. But children usually know they are different already. Without an explanation, they may decide that they are naughty, stupid or broken.</p>
  <p>Autistic adults often say that learning about their diagnosis helped them make sense of themselves, and many wish they had been told earlier. Hearing about it in a positive, honest way can help your child build a strong sense of who they are.</p>"""},
 {"id": "when", "heading": "When to tell them", "html":
  fig("diagnosis-by-age", "Three ages. Young children: short, simple words, such as your brain works in its own way. Primary age: strengths and challenges, and books. Teenagers: the full name, details and other autistic people's stories.", "Start simple and add more as your child grows.") +
  """<p>There is no perfect age. Many families start talking about it early, in simple words, and add more over time, so it is never one big reveal. Good times are when your child is calm and you have time, not straight after a hard day.</p>
  <p>If your child asks questions like &quot;why am I different?&quot;, that is often a sign they are ready.</p>"""},
 {"id": "how", "heading": "How to talk about it", "html":
  fig("diagnosis-talk-steps", "Five tips: pick a calm time, start with strengths, be honest about challenges, use positive words, and keep talking.", "It's a conversation that grows over time, not one big talk.") +
  """<ul><li><strong>Start with strengths</strong>: what they are good at and love.</li>
  <li><strong>Be honest about challenges</strong>, and explain that their brain works differently, not wrongly.</li>
  <li><strong>Use the real words</strong>, such as autistic or ADHD, so they can find out more and meet others like them.</li>
  <li><strong>Keep it short</strong> and let them ask questions. It's OK to say &quot;I don't know, let's find out together&quot;.</li>
  <li><strong>Share role models</strong>: autistic people and people with ADHD in books, TV, sport and your own family.</li>
  <li><strong>Keep talking</strong>, little and often, as they grow.</li></ul>"""},
 {"id": "reactions", "heading": "If they react strongly", "html":
  """<p>Some children are relieved, some are not interested, and some are upset or angry. All of these are normal. Give them time, and don't push. Some children need to hear it several times before it makes sense.</p>
  <p>If your child is very upset or says things like &quot;I hate my brain&quot;, keep reassuring them, and talk to their school, GP or the team that diagnosed them for support.</p>"""},
 {"id": "others", "heading": "Telling other people", "html":
  """<p>Talk with your child about who they want to tell, and how. Older children and teenagers should be part of the decision about telling school friends, teachers or family. Our guide on <a href="/families/masking-or-social-skills/">masking</a> explains why feeling accepted matters so much.</p>"""},
]
tell = {
 "id": "telling-your-child-about-diagnosis", "parent": "families", "group": "assessment", "label": FAM,
 "title": "Telling your child about their autism or ADHD diagnosis",
 "metaTitle": "How to tell your child they are autistic or have ADHD | ND Resources",
 "description": "A gentle guide for parents on telling a child about their autism or ADHD diagnosis: why it helps, when to start, what to say at different ages, how to handle strong reactions, and books that explain autism and ADHD to children.",
 "lede": "Telling your child about their diagnosis can feel daunting. Done kindly and honestly, it can help them understand themselves and feel proud of who they are. This guide explains when to start and what to say.",
 "checked": CHECKED,
 "checkedNote": "Based on guidance from the National Autistic Society and NHS post-diagnosis services, and on what autistic adults say about learning their diagnosis, summarised in plain language.",
 "go": "Read the guide",
 "summary": [
  "Children usually know they are different. A positive explanation stops them deciding they are naughty or broken.",
  "There is no perfect age. Start simply and add more over time.",
  "Start with strengths, be honest about challenges and use the real words, such as autistic or ADHD.",
  "All reactions are normal. Give them time and keep talking.",
  "Let older children decide who else they want to tell."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books that explain autism and ADHD to children",
 "booksIntro": "Books from the shop to read with your child. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "Explaining ADHD", "note": "Picture books and guides for children with ADHD.", "ids": ["my-amazing-adhd-brain", "all-dogs-have-adhd", "can-i-tell-you-about-adhd", "the-survival-guide-for-kids-with-adhd"]},
  {"heading": "Explaining autism", "note": "Stories and guides for autistic children and teens.", "ids": ["a-kind-of-spark", "can-you-see-me", "m-is-for-autism", "the-spectrum-girls-survival-guide", "a-different-sort-of-normal"]},
  {"heading": "For parents", "note": "Seeing the world through your child's eyes.", "ids": ["sincerely-your-autistic-child", "uniquely-human", "what-your-adhd-child-wishes-you-knew"]}
 ],
 "sections": tell_sections,
 "sources": [
  {"title": "National Autistic Society. Talking about and disclosing your autism diagnosis: parents and carers", "url": "https://autism.org.uk/advice-and-guidance/Topics/diagnosis/disclosing-your-autism/parents-and-carers"},
  {"title": "Royal Borough of Greenwich. Talking to your child about their autism diagnosis", "url": "https://www.royalgreenwich.gov.uk/send/parent-carer/disabilities-and-needs/autism/talking-about-diagnosis"},
  {"title": "East London NHS Foundation Trust. After diagnosis leaflet", "url": "https://www.elft.nhs.uk/sites/default/files/2022-11/after_diagnosis_leaflet.pdf"}
 ],
 "related": ["early-signs-of-autism", "masking-or-social-skills", "audhd-autism-and-adhd", "autistic-girls-and-women"],
 "faq": [
  {"q": "Should I tell my child they are autistic?", "a": "Most autistic adults and professionals say yes. Children usually know they are different, and a positive explanation helps them understand themselves."},
  {"q": "What age should I tell my child about their diagnosis?", "a": "There is no set age. Many families start early with simple words and add more detail as their child grows."},
  {"q": "What do I say to explain ADHD to a child?", "a": "Keep it simple and positive: their brain works in its own way, which brings strengths and some things that are harder. Picture books can help."}
 ]
}

# ---------------------------------------------------------------- ARFID
arfid_sections = [
 {"id": "what", "heading": "What is ARFID?", "html":
  """<p><strong>Avoidant restrictive food intake disorder (ARFID)</strong> is an eating disorder where someone avoids or restricts food so much that it affects their health, growth, energy or daily life. Unlike anorexia, it is <strong>not about body image or weight</strong>.</p>
  <p>ARFID has been a formal diagnosis since 2013. It can affect children, teenagers and adults, and is much more common in autistic people and people with ADHD.</p>"""},
 {"id": "picky", "heading": "Picky eating or ARFID?", "html":
  fig("arfid-vs-picky", "Picky eating: eats at least 20 or so foods, slowly tries new ones, growing well. ARFID: a very small list of safe foods, strong fear or distress with new foods, health, growth or daily life affected.", "ARFID is much more than fussy eating.") +
  """<p>Lots of children are fussy eaters. With ARFID, the restriction is more extreme and lasts longer. Signs can include:</p>
  <ul><li>A very short list of &quot;safe&quot; foods, often of one colour, texture or brand.</li>
  <li>Strong distress, gagging or panic when faced with new or non-preferred foods.</li>
  <li>Weight loss, not growing as expected, or needing supplements.</li>
  <li>Avoiding parties, school trips or eating with others because of food.</li></ul>"""},
 {"id": "types", "heading": "Three common reasons behind ARFID", "html":
  """<ul><li><strong>Sensory</strong>: the taste, texture, smell or look of food is overwhelming. This is very common in autistic people.</li>
  <li><strong>Fear</strong>: worry about choking, being sick or pain, often after a bad experience.</li>
  <li><strong>Low interest</strong>: little appetite or interest in food, or forgetting to eat. This can be more common with ADHD, and some ADHD medicines reduce appetite.</li></ul>
  <p>Many people have more than one. Our guide on the <a href="/families/five-senses-autism-adhd/">five senses</a> explains sensory differences with food.</p>"""},
 {"id": "home", "heading": "What helps at home", "html":
  fig("arfid-food-ladder", "A food ladder from bottom to top: be near the food, look at it, touch it, smell it, lick or taste it, eat a small bite. Safe foods always on the plate, no pressure.", "Small, low-pressure steps help, one rung at a time.") +
  """<ul><li><strong>Always include a safe food</strong> at meals, so your child is never left hungry.</li>
  <li><strong>Remove pressure</strong>: no bribes, threats or &quot;just one bite&quot;. Pressure usually makes anxiety worse.</li>
  <li><strong>Small steps</strong>: being near a new food, then touching or smelling it, all count as progress.</li>
  <li><strong>Make small changes to safe foods</strong>, such as a different shape or brand, when your child feels ready.</li>
  <li><strong>Keep mealtimes calm</strong> and predictable.</li></ul>"""},
 {"id": "help", "heading": "Getting help", "html":
  """<p>Talk to your GP if your child (or you) is losing weight, not growing, very tired, or if food is affecting daily life. Ask for <strong>height and weight checks</strong> and blood tests if needed. Your GP can refer to a dietitian, paediatrician or eating disorder service. Support for ARFID varies a lot across the UK, so you may need to ask more than once.</p>
  <p><strong>Beat</strong>, the UK's eating disorder charity, has information on ARFID and a free helpline. Get urgent help if someone is fainting, very weak or not drinking.</p>"""},
]
arfid = {
 "id": "arfid", "parent": "families", "group": "everyday-life", "label": FAM,
 "title": "ARFID: extreme picky eating, autism and ADHD",
 "metaTitle": "ARFID, autism and ADHD: signs, picky eating and help | ND Resources",
 "description": "A plain-language UK guide to ARFID (avoidant restrictive food intake disorder): how it differs from picky eating, why it is common in autism and ADHD, what helps at home and how to get help from your GP and Beat.",
 "lede": "Some children and adults eat only a handful of foods, and trying anything new feels impossible. When this affects health or daily life, it may be ARFID. This guide explains the signs and what helps.",
 "checked": CHECKED,
 "checkedNote": "Based on information from Beat and published research on ARFID, autism and ADHD, summarised in plain language. Not medical advice.",
 "go": "Read the guide",
 "summary": [
  "ARFID is an eating disorder where food is restricted so much that health, growth or daily life is affected.",
  "It is not about body image. Common reasons are sensory differences, fear of choking or being sick, and low interest in food.",
  "It is more common in autistic people and people with ADHD.",
  "At home, always include a safe food, remove pressure and take small steps.",
  "See your GP about weight, growth or energy worries. Beat has a free helpline."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books about extreme picky eating",
 "booksIntro": "Books from the shop on avoidant eating and sensory needs. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "Avoidant eating", "note": "Practical guides for parents and professionals.", "ids": ["helping-your-child-with-extreme-picky-eating", "food-refusal-and-avoidant-eating-in-children"]},
  {"heading": "Sensory needs", "note": "Understanding taste, texture and smell differences.", "ids": ["raising-a-sensory-smart-child", "the-out-of-sync-child", "sensory-life-on-the-spectrum"]}
 ],
 "sections": arfid_sections,
 "sources": [
  {"title": "Beat. ARFID", "url": "https://beateatingdisorders.org.uk/types/arfid"},
  {"title": "NHS. Overview: eating disorders", "url": "https://www.nhs.uk/mental-health/feelings-symptoms-behaviours/behaviours/eating-disorders/overview/"},
  {"title": "Royal College of Psychiatrists. Eating disorders", "url": "https://www.rcpsych.ac.uk/mental-health/mental-illnesses-and-mental-health-problems/eating-disorders"}
 ],
 "related": ["five-senses-autism-adhd", "adhd-medication-uk", "toilet-training-autism-adhd", "christmas-and-holidays"],
 "faq": [
  {"q": "What is the difference between picky eating and ARFID?", "a": "Picky eating is common and usually improves. ARFID is more extreme: a very small range of foods, strong distress with new foods, and effects on health, growth or daily life."},
  {"q": "Is ARFID linked to autism?", "a": "Yes. ARFID is much more common in autistic people, often because of sensory differences with taste, texture and smell."},
  {"q": "Where can I get help for ARFID?", "a": "Start with your GP, who can check weight and growth and refer to a dietitian, paediatrician or eating disorder service. Beat has information and a helpline."}
 ]
}

# ---------------------------------------------------------------- DRIVING
drive_sections = [
 {"id": "can", "heading": "Can I drive if I am autistic or have ADHD?", "html":
  """<p>Yes. Lots of autistic people and people with ADHD drive safely. Having a diagnosis does <strong>not</strong> stop you getting a licence. Some people find learning takes longer, and there are things that can make it easier.</p>"""},
 {"id": "dvla", "heading": "Do I need to tell the DVLA?", "html":
  fig("driving-dvla-decision", "A decision chart. Does your autism, ADHD or ADHD medicine affect your ability to drive safely? No: you do not need to tell DVLA. Yes or not sure: talk to your doctor, and tell DVLA online or using form A1, or A1V for bus or lorry.", "You only need to tell DVLA if it affects your driving.") +
  """<p>For a car or motorbike licence, you only need to tell the DVLA if your autism, ADHD or ADHD medicine <strong>affects your ability to drive safely</strong>. Many people never need to tell them. If you are not sure, ask your doctor.</p>
  <ul><li>You can tell the DVLA online, or use <strong>form A1</strong> (cars and motorbikes) or <strong>form A1V</strong> (buses, coaches and lorries).</li>
  <li>If you are learning and have not passed your test, you usually only need to tell them if your doctor says your condition affects your driving.</li>
  <li>You can be fined up to <strong>£1,000</strong> if you don't tell the DVLA about a condition that affects your driving, and you may be prosecuted if you have an accident.</li>
  <li>Also check what your <strong>insurer</strong> needs to know. If you have told the DVLA, tell your insurer too.</li></ul>"""},
 {"id": "meds", "heading": "Driving on ADHD medicine", "html":
  """<p>Some ADHD medicines, such as dexamfetamine and lisdexamfetamine, are covered by <strong>drug-driving law</strong>. It is legal to drive if you take them as prescribed and they don't affect your driving. Ask your doctor or pharmacist whether it is safe for you to drive. Many people find their medicine <strong>helps</strong> them concentrate when driving. Don't drive if you feel drowsy, dizzy or unwell, especially when starting or changing a dose.</p>
  <p>Our guide to <a href="/families/adhd-medication-uk/">ADHD medication in the UK</a> has more on medicines.</p>"""},
 {"id": "learn", "heading": "Tips for learning to drive", "html":
  fig("driving-learning-tips", "Tips: find an instructor who understands neurodivergence, learn routes in advance, practise in quiet times first, take breaks, and ask for adjustments on the theory test.", "The right instructor and pace make a big difference.") +
  """<ul><li><strong>Find an instructor</strong> who has taught neurodivergent learners. Ask about this before you book.</li>
  <li>Ask for <strong>clear, specific instructions</strong>, such as &quot;turn left at the next road&quot; rather than &quot;take the next left&quot;.</li>
  <li><strong>Practise in quiet times and places</strong> before busier roads.</li>
  <li><strong>Learn routes in advance</strong> using maps or street view.</li>
  <li>Take <strong>shorter, more frequent lessons</strong> if concentration or tiredness is an issue.</li>
  <li>You can ask for <strong>adjustments</strong> on the theory test, such as extra time or a separate room, when you book.</li></ul>"""},
 {"id": "age", "heading": "Learning at 16", "html":
  """<p>Most people can start driving a car at 17. You can apply for a provisional licence at 16 if you get, or have applied for, the <strong>enhanced rate of the mobility part of PIP</strong>. Our guide on <a href="/families/benefits-dla-pip-carers/">benefits</a> explains PIP and the Motability scheme.</p>"""},
]
drive = {
 "id": "driving-autism-adhd", "parent": "families", "group": "adults", "label": FAM,
 "title": "Driving with autism or ADHD: DVLA rules and learning tips",
 "metaTitle": "Autism, ADHD and driving: do you need to tell the DVLA? | ND Resources",
 "description": "A UK guide to driving with autism or ADHD: when you need to tell the DVLA, forms A1 and A1V, driving on ADHD medicine and drug-driving law, tips for learning to drive and learning at 16 with PIP.",
 "lede": "Being autistic or having ADHD doesn't stop you driving. This guide explains when you need to tell the DVLA, what the law says about ADHD medicine, and tips that make learning to drive easier.",
 "checked": CHECKED,
 "checkedNote": "Based on GOV.UK guidance on autism, ADHD and driving, drug-driving law and provisional licences, summarised in plain language. Not legal advice.",
 "go": "Read the guide",
 "summary": [
  "A diagnosis of autism or ADHD does not stop you driving.",
  "You only need to tell the DVLA if your condition or medicine affects your ability to drive safely.",
  "Not telling them when you should can mean a fine of up to £1,000.",
  "It's legal to drive on prescribed ADHD medicine if it doesn't affect your driving.",
  "An instructor who understands neurodivergence, quiet practice and clear instructions all help."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books for neurodivergent adults",
 "booksIntro": "Books from the shop on focus, organisation and sensory needs. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "ADHD", "note": "Focus and organisation.", "ids": ["taking-charge-of-adult-adhd", "your-brains-not-broken", "adhd-an-a-z", "faster-than-normal"]},
  {"heading": "Autism and sensory needs", "note": "Managing busy, noisy places.", "ids": ["too-loud-too-bright-too-fast-too-tight", "looking-after-your-autistic-self", "sensory-life-on-the-spectrum"]}
 ],
 "sections": drive_sections,
 "sources": [
  {"title": "GOV.UK. Autism and driving", "url": "https://www.gov.uk/autism-and-driving"},
  {"title": "GOV.UK. ADHD and driving", "url": "https://www.gov.uk/adhd-and-driving"},
  {"title": "GOV.UK. Drugs and driving: medicine and driving", "url": "https://www.gov.uk/drug-driving-law/medicine-and-driving"},
  {"title": "GOV.UK. Vehicles you can drive", "url": "https://www.gov.uk/vehicles-can-drive"},
  {"title": "GOV.UK. Apply for your first provisional driving licence", "url": "https://www.gov.uk/apply-first-provisional-driving-licence"}
 ],
 "related": ["adhd-medication-uk", "adult-autism-adhd-signs", "benefits-dla-pip-carers", "work-and-access-to-work"],
 "faq": [
  {"q": "Do I have to tell the DVLA I am autistic?", "a": "Only if your autism affects your ability to drive safely. Many autistic drivers never need to tell them. Ask your doctor if you are not sure."},
  {"q": "Do I have to tell the DVLA I have ADHD?", "a": "Only if your ADHD or ADHD medicine affects your ability to drive safely. You can be fined up to £1,000 if you should have told them and didn't."},
  {"q": "Can I drive on ADHD medication?", "a": "Yes, if you take it as prescribed and it doesn't affect your driving. Ask your doctor if you are not sure."},
  {"q": "Can I learn to drive at 16 with autism or ADHD?", "a": "You can apply for a provisional car licence at 16 if you get, or have applied for, the enhanced rate of the PIP mobility part."}
 ]
}

# ---------------------------------------------------------------- TEENS
teen_sections = [
 {"id": "changes", "heading": "What changes in the teenage years", "html":
  fig("teens-changes", "Five areas of change: body and puberty, friendships, school pressure, sleep shifting later, and mental health. Neurodivergent teens often feel these more strongly.", "Lots of changes arrive at once in the teenage years.") +
  """<p>The teenage years bring big changes for everyone. For autistic teens and teens with ADHD, these can feel even bigger:</p>
  <ul><li><strong>Puberty</strong>: body changes, periods and new sensations can be hard to cope with, especially with sensory differences.</li>
  <li><strong>Friendships</strong> get more complex, and many teens <a href="/families/masking-or-social-skills/">mask</a> to fit in, which is exhausting.</li>
  <li><strong>Secondary school</strong> brings more teachers, more noise and more homework, which can lead to <a href="/families/school-distress/">school distress</a>.</li>
  <li><strong>Sleep</strong>: body clocks shift later in the teens, and this is often stronger with ADHD.</li>
  <li><strong>Mental health</strong>: anxiety, low mood and eating difficulties are more common.</li></ul>"""},
 {"id": "independence", "heading": "Building independence", "html":
  """<p>Many neurodivergent teens need support with independence for longer than their friends. That's OK. Build skills step by step: cooking a simple meal, using buses, managing money with a prepaid card, booking their own appointments. Our guide to <a href="/families/executive-functioning-adhd/">executive functioning</a> has practical ideas.</p>"""},
 {"id": "talking", "heading": "Staying connected", "html":
  """<ul><li><strong>Talk side by side</strong>, such as in the car or on a walk, rather than face to face.</li>
  <li><strong>Respect their interests</strong>. Special interests and gaming are often where teens relax and connect.</li>
  <li><strong>Pick your battles</strong> and give choices where you can.</li>
  <li><strong>Talk openly about online safety</strong>, relationships and consent, in clear and direct words.</li>
  <li>Let them know about their diagnosis if they don't already. Our guide on <a href="/families/telling-your-child-about-diagnosis/">telling your child</a> can help.</li></ul>"""},
 {"id": "transition", "heading": "Planning for adulthood", "html":
  fig("teens-transition-timeline", "A timeline. Age 13 to 14: start planning for adult life and services. Year 9: preparing for adulthood reviews if your teen has an EHCP. 16: can claim PIP instead of DLA. 18: move from children's to adult health services. Up to 25: an EHCP can continue in education.", "Planning early makes the move to adult life smoother.") +
  """<ul><li><strong>Health services</strong>: children's services such as CAMHS usually end at 18. NICE says planning for the move to adult services should start by age 13 or 14. ADHD medicine is a common gap, so ask early who will prescribe after 18.</li>
  <li><strong>EHCPs</strong> include &quot;preparing for adulthood&quot; from Year 9, and can continue up to age 25 in education or training.</li>
  <li><strong>Benefits</strong>: DLA usually stops at 16, and young people are invited to claim PIP. See our <a href="/families/benefits-dla-pip-carers/">benefits guide</a>.</li>
  <li><strong>Decisions</strong>: from 16, young people make more of their own decisions about health and education.</li></ul>"""},
 {"id": "worry", "heading": "When to worry", "html":
  """<p>Get help from your GP or school if your teen is withdrawing, not sleeping, not eating, refusing school, or talking about self-harm or not wanting to be alive.</p>
  <p class="notice">If someone is in immediate danger, call <strong>999</strong>. For urgent mental health help, call <strong>NHS 111</strong> and choose the mental health option. Young people can text <strong>SHOUT</strong> to <strong>85258</strong>, or call <strong>Childline</strong> free on <strong>0800 1111</strong>.</p>"""},
]
teens = {
 "id": "teenagers-autism-adhd", "parent": "families", "group": "everyday-life", "label": FAM,
 "title": "Autistic teenagers and teens with ADHD: a guide for parents",
 "metaTitle": "Autistic teens and teens with ADHD: puberty, independence and adulthood | ND Resources",
 "description": "A UK guide for parents of autistic teenagers and teens with ADHD: puberty, friendships, school and sleep, building independence, staying connected, and planning the move to adult services, EHCPs and PIP.",
 "lede": "The teenage years bring big changes, and neurodivergent teens often feel them more strongly. This guide covers the main challenges, how to stay connected, and how to plan for adult life.",
 "checked": CHECKED,
 "checkedNote": "Based on NICE guidance on transition to adult services (NG43), the SEND Code of Practice and published research on neurodivergent adolescents, summarised in plain language.",
 "go": "Read the guide",
 "summary": [
  "Puberty, friendships, secondary school and sleep changes can all feel bigger for neurodivergent teens.",
  "Anxiety, low mood and masking are common, so keep an eye on mental health.",
  "Build independence step by step. Many teens need support for longer, and that's OK.",
  "Start planning for adult services by 13 or 14. Ask early who will prescribe ADHD medicine after 18.",
  "EHCPs can continue to 25 in education, and DLA moves to PIP at 16."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books for teens and their parents",
 "booksIntro": "Books from the shop for neurodivergent teenagers and the adults who support them. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "For teens", "note": "Workbooks and guides written for teenagers.", "ids": ["the-adhd-workbook-for-teens", "the-adhd-workbook-for-teen-girls", "executive-functioning-workbook-for-teens", "the-spectrum-girls-survival-guide", "goodnight-mind-for-teens", "the-autism-friendly-guide-to-periods"]},
  {"heading": "For parents", "note": "Supporting teenagers.", "ids": ["smart-but-scattered-teens", "helping-autistic-teens-to-manage-their-anxiety", "raising-human-beings"]}
 ],
 "productGroups": [
  {"heading": "Periods", "note": "Comfortable period pants for teens.", "ids": ["wuka-teen-stretch-period-pants-midi-brief-heavy-flow", "modibodi-teen-period-pants-hipster-bikini-heavy-flow", "thinx-teens-period-underwear-3-pack"]}
 ],
 "sections": teen_sections,
 "sources": [
  {"title": "NICE (2016). Transition from children's to adults' services for young people using health or social care services (NG43)", "url": "https://www.nice.org.uk/guidance/ng43"},
  {"title": "Department for Education. SEND code of practice: 0 to 25 years", "url": "https://www.gov.uk/government/publications/send-code-of-practice-0-to-25"},
  {"title": "GOV.UK. PIP: young people who get DLA", "url": "https://www.gov.uk/pip/dla-transfer"}
 ],
 "related": ["school-distress", "masking-or-social-skills", "adhd-and-sleep", "ehcp-and-send-changes"],
 "faq": [
  {"q": "When should transition to adult services start?", "a": "NICE says planning should start by age 13 or 14, and earlier is better. Ask early who will prescribe ADHD medicine after 18."},
  {"q": "Does an EHCP stop at 16 or 18?", "a": "No. An EHCP can continue up to age 25 if the young person stays in education or training and still needs it."},
  {"q": "What happens to DLA at 16?", "a": "DLA for children usually stops at 16, and young people are invited to claim PIP instead."}
 ]
}

# ================================================================ PROFESSIONALS
ids_all = [p["id"] for p in products]
def full(prefix):
    m = [i for i in ids_all if i.startswith(prefix)]
    assert len(m) == 1, (prefix, m); return m[0]

# ---------------------------------------------------------------- SHARED CARE
sc_sections = [
 {"id": "what", "heading": "What shared care is", "html":
  """<p>A <strong>shared care agreement</strong> (SCA) lets a specialist service hand over routine prescribing and monitoring of a medicine to the patient's GP, while the specialist keeps overall responsibility for the condition. In ADHD, it usually covers stimulants (methylphenidate, lisdexamfetamine, dexamfetamine) and non-stimulants such as atomoxetine and guanfacine.</p>
  <p>Shared care is a <strong>voluntary arrangement</strong>, not part of the core GP contract. The GMC has said GPs cannot be compelled to enter one, and the BMA describes it as work that can be declined, including for reasons of capacity. Ministers confirmed in 2025 that practices may decline on clinical or capacity grounds.</p>"""},
 {"id": "who", "heading": "Who does what", "html":
  fig("shared-care-flow", "A flow from left to right. Specialist: assessment, diagnosis, starts medicine and adjusts dose until stable. Shared care request sent to GP. GP: repeat prescriptions and routine monitoring. Specialist: annual review and advice. If the GP declines, the specialist keeps prescribing.", "The patient should never be left without a prescriber.") +
  """<table><thead><tr><th>Role</th><th>Usual responsibilities</th></tr></thead><tbody>
  <tr><td>Specialist</td><td>Assessment and diagnosis; baseline checks; starting the medicine and titrating to a stable dose; writing to the GP with the request, dose, monitoring plan and when to refer back; annual review; advice line.</td></tr>
  <tr><td>GP</td><td>Agreeing (or declining) in writing within the time the local agreement sets; continuing prescriptions at the stable dose; routine monitoring; referring back if problems arise.</td></tr>
  <tr><td>Patient</td><td>Attending monitoring and reviews; taking the medicine as prescribed; reporting side effects; knowing who to contact.</td></tr></tbody></table>
  <p>Local templates vary by ICB, so always use the local SCA where one exists.</p>"""},
 {"id": "monitoring", "heading": "Monitoring in line with NICE", "html":
  fig("shared-care-monitoring", "Monitoring checks for ADHD medicine: blood pressure and pulse, weight and appetite, height in children, sleep, mood and side effects, and whether the medicine is still needed. Recorded at each dose change and at least every 6 months.", "Routine checks the GP usually takes on under shared care.") +
  """<p>NICE guideline NG87 recommends:</p>
  <ul><li><strong>Heart rate and blood pressure</strong> before and after each dose change and every 6 months, compared with centile charts in children.</li>
  <li><strong>Weight</strong> (and height in children) regularly, including every 6 months, with action if appetite or growth is affected.</li>
  <li>Asking about <strong>sleep, mood, tics and other side effects</strong>.</li>
  <li>A review at least <strong>once a year</strong> by a healthcare professional with training and expertise in ADHD, to check whether medicine is still needed.</li></ul>
  <p>Stimulants are Schedule 2 controlled drugs (atomoxetine and guanfacine are not), so usual controlled drug prescribing rules apply, normally with a maximum of 30 days' supply per prescription.</p>"""},
 {"id": "private", "heading": "Private diagnoses and Right to Choose", "html":
  """<p>Many shared care requests now come from private providers or NHS-funded Right to Choose providers. GPs may ask for evidence that the assessment followed NICE guidance, and some ICBs have local policies on accepting requests from private services. Right to Choose providers working under an NHS contract should follow the same SCA process as local NHS services.</p>
  <p>Before a patient starts treatment, providers should explain clearly that the GP may decline, and what will happen if they do. If a GP declines, the specialist keeps responsibility for prescribing. Patients of private services may then face ongoing private prescription costs.</p>
  <p>Our family guide on <a href="/families/right-to-choose/">Right to Choose</a> explains the patient side.</p>"""},
 {"id": "policy", "heading": "Where policy is heading", "html":
  """<p>The independent <strong>ADHD Taskforce</strong> published its final report on <strong>6 November 2025</strong>. It recommended treating ADHD more like other long-term conditions, with much more ongoing care in primary care, support and funding for GP practices to take on parts of ADHD care, and better training for primary care staff. NHS England said it would review the recommendations with government. As of December 2026, shared care remains voluntary for GPs.</p>"""},
 {"id": "tips", "heading": "Practical tips for a good request", "html":
  """<ul class="checklist"><li><span>Send the request only once the dose is stable, with the diagnosis, medicine, dose, formulation and brand.</span></li>
  <li><span>Include baseline and latest observations, and the monitoring schedule.</span></li>
  <li><span>Say exactly when and how to refer back, and give a named contact.</span></li>
  <li><span>Note any supply issues and acceptable alternative brands.</span></li>
  <li><span>Agree the plan with the patient and copy them in.</span></li></ul>"""},
]
sc = {
 "id": "adhd-shared-care", "parent": "professionals", "group": "practice", "label": PRO,
 "title": "ADHD medication shared care agreements",
 "metaTitle": "ADHD shared care agreements: a UK guide for clinicians | ND Resources",
 "description": "A UK guide for prescribers, GPs and ADHD services on shared care agreements for ADHD medication: who does what, NICE NG87 monitoring, private and Right to Choose diagnoses, GPs declining shared care, and the 2025 ADHD Taskforce.",
 "lede": "How shared care for ADHD medicine works in the UK: the roles of specialists and GPs, the monitoring NICE recommends, what happens when a GP declines, and where policy is heading.",
 "checked": CHECKED,
 "checkedNote": "Based on NICE NG87, BMA and GMC positions on shared care, ministerial statements (2025) and the ADHD Taskforce final report (November 2025). Local ICB agreements vary. Not a substitute for local policy.",
 "go": "Read the guide",
 "summary": [
  "A shared care agreement hands routine prescribing and monitoring to the GP once the dose is stable.",
  "Shared care is voluntary. GPs can decline, and then the specialist keeps prescribing.",
  "NICE NG87 monitoring: pulse and blood pressure, weight and height, side effects, and an annual specialist review.",
  "Requests from private and Right to Choose providers are common. Explain the risk of refusal before treatment starts.",
  "The ADHD Taskforce (November 2025) recommended moving more ADHD care into primary care."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Recommended books",
 "booksIntro": "Prescribing references from the shop. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "Prescribing references", "note": "For checking doses, interactions and monitoring.", "ids": ["british-national-formulary-bnf-92", "bnf-for-children-bnfc-2026-2027", "the-maudsley-prescribing-guidelines-in-psychiatry", "prescriber-s-guide-children-and-adolescents"]},
  {"heading": "ADHD", "note": "Clinical texts on ADHD across the lifespan.", "ids": ["adult-adhd", "treating-adhd-in-children-and-adolescents", "oxford-textbook-of-attention-deficit-hyperactivi" ]}
 ],
 "sections": sc_sections,
 "sources": [
  {"title": "NICE (2018, updated 2019). Attention deficit hyperactivity disorder: diagnosis and management (NG87)", "url": "https://www.nice.org.uk/guidance/ng87"},
  {"title": "NHS England. Plain English summary of the ADHD Taskforce report", "url": "https://www.england.nhs.uk/long-read/plain-english-summary-of-the-adhd-taskforce-report/"},
  {"title": "NHS England (2025). NHS England responds to ADHD Taskforce final report", "url": "https://www.england.nhs.uk/2025/11/nhs-england-responds-to-adhd-taskforce-final-report/"},
  {"title": "Pulse. Care minister defends GP practices' right to decline ADHD shared care arrangements", "url": "https://www.pulsetoday.co.uk/news/clinical-areas/neurology/care-minister-defends-gp-practices-right-to-decline-adhd-shared-care-arrangements/"}
 ],
 "related": ["non-medical-prescriber", "adhd-assessors", "screening-tools", "anxiety-and-neurodivergence"],
}

# ---------------------------------------------------------------- CLASSROOM
cl_sections = [
 {"id": "law", "heading": "The law now, and what's changing", "html":
  """<p>The <strong>Children and Families Act 2014</strong> and the <strong>SEND Code of Practice (2015)</strong> remain the legal framework in England. Schools must use their <strong>best endeavours</strong> to meet pupils' special educational needs, and have a duty under the <strong>Equality Act 2010</strong> to make reasonable adjustments for disabled pupils, with or without a diagnosis.</p>
  <p>The schools white paper <strong>Every child achieving and thriving</strong> (February 2026) proposes major changes, to be made law through the Education for All Bill. These include a legal duty on every school to keep a digital <strong>Individual Support Plan</strong> for each child with SEND, <strong>inclusion bases</strong> in secondary schools, an <strong>Experts at Hand</strong> offer of specialists such as educational psychologists and therapists, and a requirement for all teachers to be trained in SEND. No changes to the support in existing EHCPs will start before September 2030. Our family guide on <a href="/families/ehcp-and-send-changes/">EHCPs and the SEND changes</a> has more detail.</p>"""},
 {"id": "graduated", "heading": "The graduated approach", "html":
  fig("classroom-graduated-approach", "A cycle of four steps: assess, plan, do, review, with the pupil and family at the centre. Each cycle adds more detail and support if progress is limited.", "SEN support works in cycles of assess, plan, do, review.") +
  """<ul><li><strong>Assess</strong>: draw on teacher observation, progress data, the pupil's own views and parents' knowledge. Look for patterns: when, where and with whom things go well or badly.</li>
  <li><strong>Plan</strong>: agree a small number of clear outcomes, the adjustments and interventions, who does what and a review date. Share it with all staff who teach the pupil.</li>
  <li><strong>Do</strong>: the class or subject teacher stays responsible for the pupil's progress, even when support staff or interventions are involved.</li>
  <li><strong>Review</strong>: at least termly, with the pupil and family. If progress is limited after several cycles, involve outside specialists or consider an EHC needs assessment.</li></ul>"""},
 {"id": "quality", "heading": "High-quality teaching first", "html":
  """<p>The Education Endowment Foundation's guidance on SEND in mainstream schools finds that strong teaching for all pupils helps pupils with SEND most. Its &quot;five-a-day&quot; approaches are:</p>
  <ol><li><strong>Explicit instruction</strong>: clear explanations, modelling and worked examples.</li>
  <li><strong>Cognitive and metacognitive strategies</strong>: teaching pupils how to plan, monitor and review their learning.</li>
  <li><strong>Scaffolding</strong>: temporary supports such as writing frames, checklists and visual prompts, removed as confidence grows.</li>
  <li><strong>Flexible grouping</strong>, rather than fixed ability groups.</li>
  <li><strong>Using technology</strong>, such as text-to-speech or visualisers.</li></ol>"""},
 {"id": "adjust", "heading": "Everyday adjustments that help", "html":
  fig("classroom-adjustments", "Four columns of classroom adjustments. Autism: visual timetable, warnings before changes, a quiet space. ADHD: movement breaks, short chunks of work, fidget tools. Dyslexia: coloured overlays if helpful, audio books, extra time. Dyspraxia: laptop for writing, pencil grips, extra time in PE.", "Low-cost changes make the classroom work for more pupils.") +
  """<table><thead><tr><th>Need</th><th>Ideas</th></tr></thead><tbody>
  <tr><td>Autism</td><td>Visual timetable; warning before changes; clear, literal instructions; a quiet space and a time-out card; flexible uniform for sensory needs; adapting group work.</td></tr>
  <tr><td>ADHD</td><td>Movement breaks and jobs; work in short chunks with checklists; seating away from distractions; fidget tools; praise that is specific and frequent.</td></tr>
  <tr><td>Dyslexia</td><td>Handouts in advance; audio and text-to-speech; not asking pupils to read aloud without warning; marking for content over spelling; extra time.</td></tr>
  <tr><td>Dyspraxia (DCD)</td><td>Laptop or scribe for longer writing; pencil grips and sloping boards; extra time to change for PE; breaking down multi-step tasks.</td></tr></tbody></table>
  <p>Many pupils have more than one need. Ask the pupil what helps: they are often the best expert. See also our family guides on <a href="/families/dyslexia/">dyslexia</a>, <a href="/families/dyspraxia-dcd/">dyspraxia</a> and <a href="/families/school-distress/">school distress</a>.</p>"""},
 {"id": "behaviour", "heading": "Behaviour and distress", "html":
  """<p>Behaviour is communication. Sanctions that work for most pupils, such as detentions or isolation, often make things worse for neurodivergent pupils whose behaviour comes from anxiety, sensory overload or demand avoidance. Reasonable adjustments apply to behaviour policies too. Look at what happened before an incident, and plan to reduce triggers. Our guides on <a href="/families/meltdown-warning-signs/">meltdown warning signs</a> and <a href="/families/pda-explained/">PDA</a> may help staff.</p>"""},
 {"id": "families", "heading": "Working with families", "html":
  """<p>Many parents of neurodivergent children describe a child who copes at school but falls apart at home. This is often <strong>masking</strong>, not a sign that school is fine. Take these reports seriously, share what you see, and agree one point of contact. Our family guide on <a href="/families/masking-or-social-skills/">masking</a> explains more.</p>"""},
]
cl = {
 "id": "send-classroom-support", "parent": "professionals", "group": "practice", "label": PRO,
 "title": "Supporting neurodivergent pupils in the classroom: a guide for SENCOs and teachers",
 "metaTitle": "Supporting autistic pupils and pupils with ADHD in class: SENCO guide | ND Resources",
 "description": "A UK guide for SENCOs and teachers on supporting autistic pupils and pupils with ADHD, dyslexia and dyspraxia: the law and 2026 white paper changes, the graduated approach, high-quality teaching, classroom adjustments, behaviour and working with families.",
 "lede": "Practical, evidence-based support for neurodivergent pupils in mainstream classrooms: the legal duties, the graduated approach, high-quality teaching, everyday adjustments and what the 2026 SEND reforms mean.",
 "checked": CHECKED,
 "checkedNote": "Based on the SEND Code of Practice (2015), the Equality Act 2010, Education Endowment Foundation guidance and the 2026 schools white paper. The law in Scotland, Wales and Northern Ireland differs.",
 "go": "Read the guide",
 "summary": [
  "The SEND Code of Practice (2015) is still the law in England. Reasonable adjustments apply with or without a diagnosis.",
  "Use the graduated approach: assess, plan, do, review, with the pupil and family.",
  "High-quality teaching (explicit instruction, scaffolding, metacognition) helps pupils with SEND most.",
  "Small adjustments, like visual timetables, movement breaks and laptops for writing, make a big difference.",
  "The 2026 white paper proposes Individual Support Plans, inclusion bases and Experts at Hand. EHCP support is unchanged before September 2030."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Recommended books",
 "booksIntro": "Books from the shop for teachers and SENCOs. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "ADHD and executive function in school", "note": "Practical classroom strategies.", "ids": ["managing-adhd-in-school", "how-to-teach-and-manage-children-with-adhd", "executive-function-skills-in-the-classroom", "executive-function-in-the-classroom"]},
  {"heading": "Autism, PDA and regulation", "note": "Understanding behaviour and building calm.", "ids": ["lost-at-school", "collaborative-approaches-to-learning-for-pupils-", "the-zones-of-regulation", "the-incredible-5-point-scale", "sensory-circuits"]}
 ],
 "productGroups": [
  {"heading": "Classroom tools", "note": "Fidgets, wobble seating and desk bands for pupils who need to move.", "ids": ["fidget-toys-pack-50-pcs-clinic-classroom", "kore-kids-adjustable-wobble-stool-ages-6-to-11", "bouncy-bands-for-desks", "core-balance-wobble-cushion"]}
 ],
 "sections": cl_sections,
 "sources": [
  {"title": "Department for Education. SEND code of practice: 0 to 25 years", "url": "https://www.gov.uk/government/publications/send-code-of-practice-0-to-25"},
  {"title": "Department for Education (2026). Every child achieving and thriving (schools white paper)", "url": "https://www.gov.uk/government/publications/every-child-achieving-and-thriving"},
  {"title": "Department for Education Education Hub (2026). Schools white paper: what parents need to know about changes to the SEND system", "url": "https://educationhub.blog.gov.uk/2026/02/schools-white-paper-what-parents-need-to-know-about-changes-to-the-send-system/"},
  {"title": "Education Endowment Foundation. Special educational needs in mainstream schools", "url": "https://educationendowmentfoundation.org.uk/education-evidence/guidance-reports/send"}
 ],
 "related": ["neurodiversity-affirming-language", "anxiety-and-neurodivergence", "screening-tools", "child-assessment"],
}

# ---------------------------------------------------------------- LANGUAGE
lang_sections = [
 {"id": "why", "heading": "Why language matters", "html":
  """<p>The words professionals use shape how neurodivergent people see themselves, and how others treat them. Reports, letters and conversations that describe only deficits can leave people feeling broken. Language that is accurate and respectful builds trust, and makes it more likely that people will engage with support.</p>
  <p>Neurodiversity-affirming practice means seeing neurological differences as part of natural human variation. It does not mean denying difficulties or disability. It means describing them honestly, alongside strengths, and focusing on what support helps.</p>"""},
 {"id": "identity", "heading": "Identity-first or person-first?", "html":
  """<p>A large UK survey (Kenny and colleagues, 2016) found that <strong>&quot;autistic person&quot;</strong> was the term most preferred by autistic adults, while many professionals preferred &quot;person with autism&quot;. Later research across four English-speaking countries found similar preferences. Many autistic people see autism as part of who they are, not something separate.</p>
  <p>Preferences differ, and they differ more in ADHD, where both &quot;ADHDer&quot; and &quot;person with ADHD&quot; are common. The simplest rule is to <strong>ask the person</strong>, and use their words.</p>"""},
 {"id": "swaps", "heading": "Common swaps", "html":
  fig("language-swaps", "Swaps. Instead of suffers from autism, say is autistic. Instead of high or low functioning, describe specific support needs. Instead of challenging behaviour, say distressed behaviour or describe what happened. Instead of special interests as obsessions, say passions or focused interests. Instead of normal, say non-autistic or neurotypical.", "Small changes in wording make a big difference.") +
  """<table><thead><tr><th>Instead of</th><th>Try</th></tr></thead><tbody>
  <tr><td>Suffers from autism / ADHD</td><td>Is autistic / has ADHD</td></tr>
  <tr><td>High or low functioning; mild or severe</td><td>Describe specific strengths and support needs, which can vary by setting and day</td></tr>
  <tr><td>Challenging behaviour; non-compliant</td><td>Distressed behaviour; describe what happened and what came before</td></tr>
  <tr><td>Obsessions</td><td>Focused or special interests; passions</td></tr>
  <tr><td>Normal; healthy controls</td><td>Non-autistic; neurotypical; comparison group</td></tr>
  <tr><td>Lacks empathy; poor social skills</td><td>Communicates differently; describe what is hard and with whom</td></tr>
  <tr><td>At risk of autism</td><td>Likely to be autistic; possible autism</td></tr></tbody></table>"""},
 {"id": "reports", "heading": "Writing reports and letters", "html":
  fig("language-principles", "Four principles for reports: describe, don't judge; strengths alongside needs; the person's own voice; and use the words they choose. Diagnostic terms are still used where needed for access to support.", "Accurate and respectful can go together.") +
  """<ul><li><strong>Diagnostic terms</strong> such as &quot;autism spectrum disorder&quot; or &quot;ADHD, combined presentation&quot; are still needed where reports are used for access to services, benefits or EHCPs. Use them precisely, then describe the person in everyday language.</li>
  <li><strong>Describe, don't judge</strong>: &quot;covers ears and leaves the room when the bell rings&quot; is more useful than &quot;has sensory issues&quot;.</li>
  <li>Include <strong>strengths and interests</strong> as well as needs.</li>
  <li>Include the <strong>person's own words</strong> about their experience where possible.</li>
  <li>Write as if the person will read it, because they often will.</li></ul>
  <p>Our <a href="/families/double-empathy-problem/">double empathy guide</a> explains why social difficulties are two-way, which can help when writing about communication.</p>"""},
 {"id": "practice", "heading": "Beyond words", "html":
  """<p>Affirming language matters most when practice matches it: adapting the environment, offering written information, allowing stimming, not asking people to mask, and asking what helps. Our family guides on <a href="/families/stimming/">stimming</a> and <a href="/families/masking-or-social-skills/">masking</a> explain why these matter.</p>"""},
]
lang = {
 "id": "neurodiversity-affirming-language", "parent": "professionals", "group": "practice", "label": PRO,
 "title": "Neurodiversity-affirming language for professionals",
 "metaTitle": "Neurodiversity-affirming language: a guide for professionals | ND Resources",
 "description": "A guide for clinicians, teachers and support staff on neurodiversity-affirming language: identity-first versus person-first language, common swaps, functioning labels, writing respectful reports and letters, and what the research says.",
 "lede": "How to talk and write about autism, ADHD and other neurodivergence in a way that is accurate, respectful and useful, including identity-first language, common swaps and writing reports.",
 "checked": CHECKED,
 "checkedNote": "Based on published research on language preferences of autistic people (including Kenny et al. 2016, Bottema-Beutel et al. 2021 and Keating et al. 2023) and guidance from the National Autistic Society.",
 "go": "Read the guide",
 "summary": [
  "Most autistic adults in UK research prefer identity-first language, such as autistic person.",
  "Preferences vary, especially in ADHD, so ask the person and use their words.",
  "Replace functioning labels with specific strengths and support needs.",
  "In reports, use diagnostic terms precisely, then describe the person in everyday language, with strengths and their own voice.",
  "Affirming language works best when practice matches it."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Recommended books",
 "booksIntro": "Books from the shop on neurodiversity-affirming practice. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "Affirming practice", "note": "For clinicians, therapists and educators.", "ids": ["neurodiversity-affirming-psychotherapy", "neurodiversity-affirming-practice-for-speech-and", "the-neurodiversity-reader", "autism-identity-and-me"]},
  {"heading": "Understanding autistic experience", "note": "Seeing behaviour as communication.", "ids": ["uniquely-human", "beyond-behaviors", "a-mismatch-of-salience", "sincerely-your-autistic-child"]}
 ],
 "sections": lang_sections,
 "sources": [
  {"title": "Kenny L, et al. (2016). Which terms should be used to describe autism? Perspectives from the UK autism community. Autism 20(4)", "url": "https://doi.org/10.1177/1362361315588200"},
  {"title": "Bottema-Beutel K, et al. (2021). Avoiding ableist language: suggestions for autism researchers. Autism in Adulthood 3(1)", "url": "https://doi.org/10.1089/aut.2020.0014"},
  {"title": "Keating CT, et al. (2023). Autism-related language preferences of English-speaking individuals across four countries. Autism in Adulthood 5(2)", "url": "https://doi.org/10.1089/aut.2021.0021"},
  {"title": "National Autistic Society. How to talk and write about autism", "url": "https://www.autism.org.uk/contact-us/media-enquiries/how-to-talk-and-write-about-autism"}
 ],
 "related": ["send-classroom-support", "autism-assessors", "screening-tools", "anxiety-and-neurodivergence"],
}

# ================================================================ WRITE
def curly(h):
    def fix(t):
        t = re.sub(r'"([^"]*)"', "“\\1”", t)
        return t.replace("'", "’")
    return re.sub(r">([^<]*)<", lambda m: ">" + fix(m.group(1)) + "<", h)

NEW = [work, toilet, tell, arfid, drive, teens, sc, cl, lang]
for g in NEW:
    for s in g["sections"]:
        s["html"] = curly(re.sub(r"\n\s*", "", s["html"]).replace("&quot;", '"'))
    for gr in g.get("bookGroups", []):
        gr["ids"] = [i if i in ids_all else full(i) for i in gr["ids"]]
ids = {g["id"] for g in NEW}
guides = [g for g in guides if g["id"] not in ids]
def insert_after(anchor, g):
    i = max(i for i, x in enumerate(guides) if x["id"] == anchor)
    guides.insert(i + 1, g)
insert_after("autistic-and-adhd-burnout", work); insert_after("work-and-access-to-work", drive)
insert_after("christmas-and-holidays", toilet); insert_after("toilet-training-autism-adhd", arfid); insert_after("arfid", teens)
insert_after("right-to-choose", tell)
last_pro = max(i for i, x in enumerate(guides) if x.get("parent") == "professionals")
for g in [lang, cl, sc]:
    guides.insert(last_pro + 1, g)

by = {g["id"]: g for g in guides}
def relate(gid, new):
    r = by[gid].setdefault("related", [])
    if new not in r: by[gid]["related"] = [new] + r[:3]
relate("autistic-and-adhd-burnout", "work-and-access-to-work")
relate("early-signs-of-autism", "telling-your-child-about-diagnosis")
relate("five-senses-autism-adhd", "arfid")
relate("school-distress", "teenagers-autism-adhd")
relate("adhd-medication-uk", "driving-autism-adhd")
relate("non-medical-prescriber", "adhd-shared-care")
relate("right-to-choose", "telling-your-child-about-diagnosis")

pid = set(ids_all)
missing = [i for g in NEW for gr in g.get("bookGroups", []) + g.get("productGroups", []) for i in gr["ids"] if i not in pid]
assert not missing, missing
for g in NEW:
    for r in g["related"]: assert r in by, (g["id"], r)
json.dump(guides, open(G, "w"), indent=2, ensure_ascii=False); open(G, "a").write("\n")
print("ok", len(guides))
