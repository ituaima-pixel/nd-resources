"""Adds the third batch of guides from the most-searched topics list (3 Dec 2026):
rejection sensitive dysphoria, stimming, dyslexia and dyspraxia (new /families/
group "learning") and Right to Choose. Rerunning replaces them.
Illustrations: python3 scripts/guides/batch3_svgs.py
Run: python3 scripts/guides/batch3.py"""
import json, re
G = "site/guides.json"; P = "site/products.json"
guides = json.load(open(G)); products = json.load(open(P))

def fig(name, alt, cap):
    return f'<figure class="illus"><img src="/images/illustrations/{name}.svg" alt="{alt}" width="480" height="300" loading="lazy"><figcaption>{cap}</figcaption></figure>'

CHECKED = "3 December 2026"
CRISIS = ("<p class=\"notice\">If you or someone you care for is in crisis or at risk of harm, call <strong>999</strong> or go to A&amp;E. "
          "For urgent mental health help that is not an emergency, call <strong>NHS 111</strong> and choose the mental health option. "
          "<strong>Samaritans</strong> are free to call any time on <strong>116 123</strong>, and young people can text <strong>SHOUT</strong> to <strong>85258</strong>.</p>")

# ---------------------------------------------------------------- RSD
rsd_sections = [
 {"id": "what", "heading": "What is rejection sensitive dysphoria?", "html":
  "<p><strong>Rejection sensitive dysphoria (RSD)</strong> describes very intense emotional pain in response to rejection, criticism or failure, real or imagined. Many people with ADHD say it is one of the hardest parts of their ADHD.</p>"
  "<p>RSD is <strong>not a medical diagnosis</strong>, and you won't find it in the diagnostic manuals. The term was popularised by the US psychiatrist William Dodson. Research on RSD itself is still limited. But researchers do agree that <strong>difficulty managing emotions</strong> is very common in ADHD, and studies have found people with ADHD are more sensitive to rejection on average.</p>"
  + fig("rsd-event-feeling", "What happened: a friend replies ok. What it feels like: they hate me, I have ruined it. A small bar for the size of the event and a tall bar for the size of the feeling.", "With rejection sensitivity, the feeling can be far bigger than the event.")},
 {"id": "signs", "heading": "What it can look like", "html":
  "<ul><li>Feeling crushed by a small comment, a short reply or a change of plans.</li>"
  "<li>Sudden tears or anger that seem out of proportion, then feeling embarrassed afterwards.</li>"
  "<li><strong>People-pleasing</strong>: working very hard to be liked and avoid any disapproval.</li>"
  "<li>Not trying new things, applying for jobs or making friends, in case of failure or rejection.</li>"
  "<li>Going over conversations again and again, looking for signs someone is upset.</li>"
  "<li>In children: falling apart after being told off, saying &quot;everyone hates me&quot;, or refusing to try schoolwork they might get wrong.</li></ul>"
  "<p>Autistic people often describe similar feelings too. Our guide on <a href=\"/families/emotions-autism-adhd/\">emotions in autism and ADHD</a> explains more about big feelings.</p>"},
 {"id": "moment", "heading": "What helps in the moment", "html":
  fig("rsd-in-the-moment", "Four steps: name it, pause, check the facts, reach out. Later, notice triggers and tell people close to you what helps.", "A few steps can stop the feeling taking over.") +
  "<ul class=\"checklist\">"
  "<li><span><strong>Name it.</strong> Saying &quot;this is my rejection sensitivity&quot; can create a little distance from the feeling.</span></li>"
  "<li><span><strong>Pause.</strong> Avoid replying, quitting or making big decisions while the feeling is at its peak. It usually passes faster than it feels like it will.</span></li>"
  "<li><span><strong>Check the facts.</strong> What else could the message or comment mean? What would you tell a friend?</span></li>"
  "<li><span><strong>Calm your body</strong>: move, breathe slowly, get some fresh air or a cold drink.</span></li>"
  "<li><span><strong>Reach out</strong> to someone who understands.</span></li></ul>"},
 {"id": "longer", "heading": "Longer-term help", "html":
  "<ul><li><strong>Tell people close to you</strong> what helps. Many people with RSD find silence or vague messages hardest, and clear, kind words easiest.</li>"
  "<li><strong>Therapy</strong>, such as cognitive behavioural therapy (CBT) or approaches that focus on self-compassion, can help with the thoughts that come with RSD. Ask for a therapist who understands ADHD.</li>"
  "<li><strong>ADHD treatment</strong>: some people find their emotions easier to manage once their ADHD is treated. Some clinicians report that certain medicines help with rejection sensitivity, but there is little research on this. Talk to your prescriber. Our guide to <a href=\"/families/adhd-medication-uk/\">ADHD medication</a> explains the options.</li>"
  "<li><strong>Look after the basics</strong>: sleep, food and rest all affect how big feelings get.</li></ul>"},
 {"id": "parents", "heading": "For parents", "html":
  "<p>Children with ADHD often hear far more criticism than other children. Over time, this can make them expect rejection.</p><ul>"
  "<li>Notice and name what goes well, often and specifically.</li>"
  "<li>Correct behaviour privately and calmly, and separate the behaviour from the child: &quot;That was not OK&quot; rather than &quot;You are naughty&quot;.</li>"
  "<li>Wait until they are calm before talking about what happened.</li>"
  "<li>Reassure them that mistakes are how everyone learns, and share your own.</li></ul>"
  "<p>Our guides on <a href=\"/families/combined-adhd/\">ADHD</a> and <a href=\"/families/meltdowns-and-neurodivergence/\">meltdowns</a> have more ideas.</p>"},
 {"id": "help", "heading": "When to get more help", "html":
  "<p>If rejection sensitivity is affecting your work, relationships or mood, talk to your GP or ADHD team. Low mood, anxiety and self-harm are more common in people with ADHD, so it's important to get support.</p>"
  + CRISIS},
]
rsd = {
 "id": "rejection-sensitive-dysphoria", "parent": "families", "group": "adhd",
 "label": "Guide for individuals and families",
 "title": "Rejection sensitive dysphoria (RSD) and ADHD",
 "metaTitle": "Rejection sensitive dysphoria (RSD) in ADHD explained | ND Resources",
 "description": "A plain-language guide to rejection sensitive dysphoria (RSD) in ADHD: what it is and isn't, what it looks like in adults and children, what helps in the moment and longer term, advice for parents and when to get help.",
 "lede": "A short reply, a frown or a bit of feedback, and suddenly the pain is overwhelming. Many people with ADHD know this feeling well. It's often called rejection sensitive dysphoria. This guide explains what it is and what helps.",
 "checked": CHECKED,
 "checkedNote": "Based on published research on emotion regulation and rejection sensitivity in ADHD, summarised in plain language. RSD is not a formal diagnosis. Not medical advice.",
 "go": "Read the guide",
 "summary": [
  "RSD describes very intense emotional pain in response to rejection or criticism, real or imagined. It is common in ADHD.",
  "It is not a formal diagnosis, and research is limited, but difficulty managing emotions is well recognised in ADHD.",
  "It can show as sudden tears or anger, people-pleasing, or avoiding new things in case of failure.",
  "In the moment: name it, pause, check the facts and reach out. Clear, kind words from others help.",
  "Therapy and ADHD treatment can help. Talk to your GP if it affects your mood or daily life."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books about ADHD and big feelings",
 "booksIntro": "Books from the shop on ADHD and emotions. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "For adults", "note": "Understanding ADHD emotions.", "ids": ["your-brains-not-broken", "how-to-adhd", "adhd-2-0", "a-radical-guide-for-women-with-adhd"]},
  {"heading": "For parents and children", "note": "Helping children with big feelings.", "ids": ["what-your-adhd-child-wishes-you-knew", "the-explosive-child", "the-red-beast", "starving-the-anger-gremlin"]}
 ],
 "sections": rsd_sections,
 "sources": [
  {"title": "Shaw et al. (2014). Emotion dysregulation in attention deficit hyperactivity disorder. American Journal of Psychiatry, 171(3), 276–293", "url": "https://doi.org/10.1176/appi.ajp.2013.13070966"},
  {"title": "Bondü and Esser (2015). Justice and rejection sensitivity in children and adolescents with ADHD symptoms. European Child and Adolescent Psychiatry, 24(2), 185–198", "url": "https://doi.org/10.1007/s00787-014-0560-9"},
  {"title": "NICE (2018, updated 2019). Attention deficit hyperactivity disorder: diagnosis and management (NG87)", "url": "https://www.nice.org.uk/guidance/ng87"},
  {"title": "NHS. ADHD in adults: symptoms", "url": "https://www.nhs.uk/conditions/adhd-adults/symptoms/"}
 ],
 "related": ["emotions-autism-adhd", "combined-adhd", "adhd-medication-uk", "anxiety-and-neurodivergence"],
 "faq": [
  {"q": "Is rejection sensitive dysphoria a real diagnosis?", "a": "No. RSD is not in the diagnostic manuals. It is a term used to describe intense pain in response to rejection, which many people with ADHD experience."},
  {"q": "Is RSD only in ADHD?", "a": "It is most often talked about in ADHD, but autistic people and others describe similar feelings."},
  {"q": "Can medication help RSD?", "a": "Some people find big feelings easier once their ADHD is treated, and some clinicians report certain medicines help, but there is little research. Talk to your prescriber."},
  {"q": "How can I help my child with rejection sensitivity?", "a": "Notice what goes well, correct behaviour calmly and privately, separate the behaviour from the child, and wait until they are calm before talking it through."}
 ]
}

# ---------------------------------------------------------------- Stimming
st_sections = [
 {"id": "what", "heading": "What is stimming?", "html":
  "<p><strong>Stimming</strong> is short for self-stimulatory behaviour. It means repeated movements, sounds or actions, such as rocking, flapping hands, humming or fiddling with something. Everyone stims sometimes: tapping a pen, jiggling a leg or twirling hair are all stims.</p>"
  "<p>Autistic people and people with ADHD often stim more, and in more noticeable ways. For many, stimming is an important way to cope with the world.</p>"
  + fig("stimming-types", "Six tiles: movement, sound, touch, sight, mouth and smell stims, with examples of each.", "Stims can involve any of the senses.")},
 {"id": "why", "heading": "Why people stim", "html":
  fig("stimming-why", "Four reasons: to calm down, to focus, to show joy, to block out overload. Get advice if a stim causes harm. Safe stims are healthy.", "Stimming has many purposes, and most stims are helpful.") +
  "<p>In a 2019 UK study, <strong>Steven Kapp and colleagues</strong> asked autistic adults about stimming. They described it as a way to calm down, manage overwhelming feelings and sensations, focus, and express emotions, including joy. Many said that being made to stop stimming as children was harmful.</p>"},
 {"id": "dont-stop", "heading": "Should I stop my child stimming?", "html":
  "<p>For most stims, <strong>no</strong>. Stopping a safe stim takes away a coping tool and can increase stress, anxiety and meltdowns. It can also teach a child that the way they are is wrong, which adds to <a href=\"/families/masking-or-social-skills/\">masking</a>.</p>"
  "<p>Instead, notice what the stim tells you. A sudden increase in stimming can be a sign that your child is overwhelmed, anxious or very excited. Our guide on <a href=\"/families/meltdown-warning-signs/\">meltdown warning signs</a> explains how stimming can change before a meltdown.</p>"},
 {"id": "harm", "heading": "When to get help", "html":
  "<p>Get advice from your GP, an occupational therapist or your child's autism team if a stim:</p><ul>"
  "<li>causes injury, such as head banging, biting, hitting or picking skin until it bleeds</li>"
  "<li>stops your child from taking part in things they want to do</li><li>is new and very intense, or comes with other changes such as pain or illness</li></ul>"
  "<p>The aim is not to stop stimming but to understand what need it meets and find a <strong>safer stim</strong> that meets the same need. For example, a chew necklace instead of biting hands, or heavy work and deep pressure instead of head banging. Pain, illness or sensory overload can be behind sudden harmful stims, so it's worth checking.</p>"},
 {"id": "school", "heading": "Stimming at school, work and in public", "html":
  "<ul><li>Ask the school to allow safe stims and fidgets in class, and movement breaks. It often helps focus.</li>"
  "<li>Quieter fidgets, such as a fidget in a pocket or a tangle, can help in places where your child or you feel self-conscious.</li>"
  "<li>At work, stimming tools are a reasonable adjustment under the Equality Act 2010.</li>"
  "<li>If people stare or comment, a short explanation can help: &quot;It helps him stay calm.&quot;</li></ul>"
  "<p>Our <a href=\"/families/movement-and-body-senses/\">movement senses</a> and <a href=\"/families/five-senses-autism-adhd/\">five senses</a> guides explain the sensory needs behind many stims.</p>"},
]
stim = {
 "id": "stimming", "parent": "families", "group": "sensory",
 "label": "Guide for individuals and families",
 "title": "Stimming: what it is, why it helps and when to get support",
 "metaTitle": "Stimming in autism and ADHD: why it helps and when to worry | ND Resources",
 "description": "A plain-language guide to stimming in autism and ADHD: types of stims, why people stim, why safe stims shouldn't be stopped, what to do about harmful stims, and stimming at school, work and in public.",
 "lede": "Rocking, flapping, humming, fidgeting: stimming is one of the most recognisable autistic traits, and common in ADHD too. This guide explains why people stim, why it helps, and what to do if a stim causes harm.",
 "checked": CHECKED,
 "checkedNote": "Based on research with autistic adults and UK charity guidance, summarised in plain language. Not medical advice.",
 "go": "Read the guide",
 "summary": [
  "Stimming means repeated movements, sounds or actions. Everyone stims sometimes, but autistic and ADHD people often stim more.",
  "People stim to calm down, focus, manage sensory overload and show feelings, including joy.",
  "Most stims are safe and helpful. Stopping them can increase stress and masking.",
  "If a stim causes injury, look for the need behind it and find a safer stim that meets it.",
  "Fidgets and movement breaks at school and work are reasonable adjustments."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books about sensory needs",
 "booksIntro": "Books from the shop on sensory needs, for parents and adults. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "Sensory needs", "note": "Understanding why bodies seek or avoid sensations.", "ids": ["the-out-of-sync-child", "raising-a-sensory-smart-child", "too-loud-too-bright-too-fast-too-tight", "sensory-life-on-the-spectrum", "uniquely-human"]}
 ],
 "productGroups": [
  {"heading": "Safe stim tools", "note": "Chews, fidgets and movement tools.",
   "ids": ["ark-krypto-bite-chew-necklace", "ark-textured-grabber-sensory-chew", "tangle-jr-fidget", "fidget-toys-set-18-pcs", "speks-supers-magnetic-fidget-balls-set-of-3", "fidgi-pen-the-original-fidget-pen", "core-balance-wobble-cushion", "bouncy-bands-for-desks"]}
 ],
 "shopLink": {"url": "/shop/sensory/", "label": "See all sensory products"},
 "sections": st_sections,
 "sources": [
  {"title": "Kapp et al. (2019). ‘People should be allowed to do what they like’: autistic adults’ views and experiences of stimming. Autism, 23(7), 1782–1792", "url": "https://doi.org/10.1177/1362361319829628"},
  {"title": "National Autistic Society. Stimming", "url": "https://www.autism.org.uk/advice-and-guidance/topics/behaviour/stimming/all-audiences"},
  {"title": "NHS. Signs of autism", "url": "https://www.nhs.uk/conditions/autism/signs/"}
 ],
 "related": ["five-senses-autism-adhd", "movement-and-body-senses", "meltdown-warning-signs", "masking-or-social-skills"],
 "faq": [
  {"q": "What is stimming?", "a": "Stimming means repeated movements, sounds or actions, such as rocking, hand flapping, humming or fidgeting. It helps people calm down, focus and manage sensory input."},
  {"q": "Is stimming a sign of autism?", "a": "Stimming is common in autism, but everyone stims sometimes, and people with ADHD often stim too. Stimming alone doesn't mean someone is autistic."},
  {"q": "Should I stop my child from stimming?", "a": "Not if the stim is safe. Stopping safe stims can increase stress. If a stim causes harm, look for a safer stim that meets the same need."},
  {"q": "Why has my child's stimming increased?", "a": "More stimming can be a sign of stress, overwhelm, illness or excitement. Look at what has changed recently."}
 ]
}

# ---------------------------------------------------------------- Dyslexia
dx_sections = [
 {"id": "what", "heading": "What is dyslexia?", "html":
  "<p><strong>Dyslexia</strong> is a common learning difference that mainly affects reading and spelling. It is about how the brain processes the sounds in words and links them to letters. It has nothing to do with intelligence. The NHS says up to <strong>1 in 10 people</strong> in the UK has some degree of dyslexia.</p>"
  "<p>Dyslexia is lifelong, runs in families, and ranges from mild to severe. People with dyslexia often also find working memory, processing speed and organisation harder. Many have real strengths too, such as creative thinking, problem-solving and seeing the bigger picture.</p>"
  "<p>Dyslexia often occurs alongside <a href=\"/families/combined-adhd/\">ADHD</a>, <a href=\"/families/dyspraxia-dcd/\">dyspraxia</a> and other neurodivergent conditions.</p>"},
 {"id": "signs", "heading": "Signs at different ages", "html":
  fig("dyslexia-ages", "Four ages. Early years: rhymes and letter sounds are hard. Primary: slow reading, spelling words different ways. Secondary: avoids reading aloud, slow writing. Adults: reading takes longer, forms feel stressful.", "Dyslexia can show differently as children grow.") +
  "<ul><li><strong>Early years</strong>: trouble learning nursery rhymes, letter names and sounds; mixing up the order of sounds in words.</li>"
  "<li><strong>Primary school</strong>: slow, effortful reading; guessing words; spelling the same word in different ways; reading well one day and not the next; tiredness after reading.</li>"
  "<li><strong>Secondary school</strong>: avoiding reading aloud; slow writing; difficulty taking notes or organising essays; a big gap between what they can say and what they can write.</li>"
  "<li><strong>Adults</strong>: reading takes longer; spelling, forms and long emails feel stressful; often having found ways to cope that hide the difficulty.</li></ul>"},
 {"id": "school", "heading": "Getting help at school", "html":
  "<p>Your child <strong>does not need a diagnosis</strong> to get help. Schools should identify and support children who are struggling with literacy as part of SEN support. Talk to the class teacher and the SENCO and ask:</p><ul>"
  "<li>What have you noticed, and how does my child compare with others?</li><li>What extra help, such as a structured phonics programme, will they get, how often, and who will deliver it?</li>"
  "<li>How will you check whether it is working?</li></ul>"
  "<p>If progress is very slow despite help, or your child has other needs, you can ask for an <a href=\"/families/ehcp-and-send-changes/\">EHC needs assessment</a>.</p>"
  + fig("dyslexia-support", "Six tiles: structured phonics, assistive tech, exam arrangements, teaching style, Disabled Students' Allowance at university and Access to Work.", "Support that helps at school, university and work.")},
 {"id": "assessment", "heading": "Getting a dyslexia assessment", "html":
  "<p>A full <strong>diagnostic assessment</strong> is usually done by a specialist teacher with an Assessment Practising Certificate (APC), or by an educational psychologist registered with the HCPC. It looks at reading, spelling, writing, phonological skills, memory and processing speed, and gives recommendations.</p>"
  "<p>Schools sometimes arrange this, but many families pay privately. Fees vary, so check what's included and the assessor's qualifications. A diagnostic assessment is especially useful for applying for exam arrangements, Disabled Students' Allowance at university or support at work.</p>"},
 {"id": "exams", "heading": "Exams, university and work", "html":
  "<ul><li><strong>Exams</strong>: for GCSEs and A levels, schools can apply for access arrangements such as 25% extra time, a reader, a scribe or a computer. The school's exams team handles this and needs evidence of your child's needs.</li>"
  "<li><strong>University</strong>: students with dyslexia can apply for <a href=\"https://www.gov.uk/disabled-students-allowance-dsa\" rel=\"noopener\">Disabled Students' Allowance</a>, which can pay for software, equipment and study skills support.</li>"
  "<li><strong>Work</strong>: dyslexia can count as a disability under the Equality Act 2010. Employers must make reasonable adjustments, and <a href=\"https://www.gov.uk/access-to-work\" rel=\"noopener\">Access to Work</a> can help pay for support.</li></ul>"},
 {"id": "home", "heading": "What helps at home", "html":
  "<ul><li>Read together for fun, and share the reading. Audiobooks count as reading.</li>"
  "<li>Use text-to-speech and speech-to-text tools on phones, tablets and computers.</li>"
  "<li>Praise effort and ideas, not just spelling.</li>"
  "<li>Find what your child is good at and make space for it.</li></ul>"
  "<p>Some people find coloured overlays or tinted paper make reading more comfortable. This is sometimes called visual stress, which is different from dyslexia. Overlays do not treat dyslexia itself.</p>"},
 {"id": "more", "heading": "Where to find out more", "html":
  "<ul><li><a href=\"https://www.nhs.uk/conditions/dyslexia/\" rel=\"noopener\">NHS: Dyslexia</a>.</li>"
  "<li><a href=\"https://www.bdadyslexia.org.uk/\" rel=\"noopener\">British Dyslexia Association</a>: helpline, information and finding an assessor.</li>"
  "<li><a href=\"https://www.jcq.org.uk/exams-office/access-arrangements-and-special-consideration/\" rel=\"noopener\">JCQ: access arrangements for exams</a>.</li></ul>"},
]
dx = {
 "id": "dyslexia", "parent": "families", "group": "learning",
 "label": "Guide for individuals and families",
 "title": "Dyslexia: signs, getting assessed in the UK and help at school",
 "metaTitle": "Dyslexia signs, assessment and school support in the UK | ND Resources",
 "description": "A plain-language UK guide to dyslexia for parents and adults: signs at every age, getting help at school without a diagnosis, diagnostic assessments, exam access arrangements, Disabled Students' Allowance, work and help at home.",
 "lede": "Dyslexia affects up to 1 in 10 people in the UK. It makes reading and spelling harder, but has nothing to do with intelligence. This guide explains the signs, how to get help at school, and what an assessment involves.",
 "checked": CHECKED,
 "checkedNote": "Based on NHS information, British Dyslexia Association guidance and JCQ rules, summarised in plain language.",
 "go": "Read the guide",
 "summary": [
  "Dyslexia mainly affects reading and spelling. It is lifelong, runs in families and is not linked to intelligence.",
  "Signs include trouble with rhymes and letter sounds, slow reading, inconsistent spelling and avoiding reading aloud.",
  "Your child doesn't need a diagnosis for help at school. Ask the SENCO what support they will get and how progress will be checked.",
  "A diagnostic assessment by a qualified specialist teacher or educational psychologist helps with exams, university and work.",
  "Access arrangements, Disabled Students' Allowance and Access to Work can all help."
 ],
 "books": [], "bookGroups": [],
 "productGroups": [
  {"heading": "Comfortable study", "note": "Movement and fidget tools that help some children focus during reading and homework.",
   "ids": ["core-balance-wobble-cushion", "fidgi-pen-the-original-fidget-pen", "time-timer-mod-home-edition-60-min"]}
 ],
 "sections": dx_sections,
 "sources": [
  {"title": "NHS. Dyslexia", "url": "https://www.nhs.uk/conditions/dyslexia/"},
  {"title": "British Dyslexia Association. About dyslexia", "url": "https://www.bdadyslexia.org.uk/dyslexia"},
  {"title": "Joint Council for Qualifications. Access arrangements and special consideration", "url": "https://www.jcq.org.uk/exams-office/access-arrangements-and-special-consideration/"},
  {"title": "GOV.UK. Disabled Students' Allowance", "url": "https://www.gov.uk/disabled-students-allowance-dsa"},
  {"title": "Department for Education and Department of Health (2015). SEND code of practice: 0 to 25 years", "url": "https://www.gov.uk/government/publications/send-code-of-practice-0-to-25"}
 ],
 "related": ["dyspraxia-dcd", "ehcp-and-send-changes", "executive-functioning-adhd", "school-distress"],
 "faq": [
  {"q": "What are the early signs of dyslexia?", "a": "Early signs include difficulty learning nursery rhymes, letter names and sounds, and later slow reading and spelling the same word in different ways."},
  {"q": "Does my child need a diagnosis to get dyslexia support at school?", "a": "No. Schools should support children who are struggling with reading and spelling, with or without a diagnosis."},
  {"q": "Who can diagnose dyslexia in the UK?", "a": "A specialist teacher with an Assessment Practising Certificate or an HCPC-registered educational psychologist can carry out a diagnostic assessment."},
  {"q": "Can adults be assessed for dyslexia?", "a": "Yes. Adults can have a diagnostic assessment, which can help with university support and reasonable adjustments at work."},
  {"q": "Do coloured overlays help dyslexia?", "a": "Some people find them make reading more comfortable, but they do not treat dyslexia itself."}
 ]
}

# ---------------------------------------------------------------- Dyspraxia
dcd_sections = [
 {"id": "what", "heading": "What is dyspraxia (DCD)?", "html":
  "<p><strong>Developmental coordination disorder (DCD)</strong>, often called <strong>dyspraxia</strong>, affects movement and coordination. Children with DCD find it harder to learn and carry out physical skills that others pick up more easily, such as dressing, writing, riding a bike or catching a ball.</p>"
  "<p>It is lifelong and is thought to affect around <strong>5 to 6% of children</strong>, with more boys diagnosed than girls. It has nothing to do with intelligence. DCD often occurs alongside <a href=\"/families/combined-adhd/\">ADHD</a>, <a href=\"/families/dyslexia/\">dyslexia</a>, autism and speech and language difficulties.</p>"},
 {"id": "signs", "heading": "Signs to look for", "html":
  fig("dcd-signs", "Six tiles: dressing, handwriting, sport and play, bumps and spills, organisation and tiredness.", "Everyday signs of dyspraxia.") +
  "<ul><li><strong>Young children</strong>: late sitting, crawling or walking; messy eating; trouble with stairs, jigsaws, scissors and drawing.</li>"
  "<li><strong>School age</strong>: slow, messy or painful handwriting; finding PE and playground games hard; trouble with buttons, laces and cutlery; bumping into things; being disorganised and losing things.</li>"
  "<li><strong>Teenagers and adults</strong>: difficulty learning to drive, typing, cooking, planning and organising; tiring easily.</li></ul>"
  "<p>Many people with DCD also have difficulties with planning, time and organisation. Our <a href=\"/families/executive-functioning-adhd/\">executive functioning guide</a> has ideas that help.</p>"},
 {"id": "diagnosis", "heading": "Getting a diagnosis", "html":
  "<p>Talk to your GP, health visitor or school SENCO. Your child may be referred to a <strong>paediatrician</strong>, often with an assessment by an <strong>occupational therapist</strong> or physiotherapist. They will check that the difficulties aren't caused by something else, such as a problem with muscles, nerves or eyesight.</p>"
  "<p>DCD is not usually diagnosed before the age of 5, because young children develop at very different rates. Adults can be assessed too, but adult services vary a lot by area.</p>"},
 {"id": "help", "heading": "What helps", "html":
  fig("dcd-help", "Four rows: at home, at school, therapy and adults, each with examples of support.", "Practical support at home, at school and at work.") +
  "<p>European guidelines recommend <strong>task-oriented approaches</strong>: practising the real skills a child wants or needs to do, broken down into small steps, rather than general exercises. Occupational therapists often use approaches like this.</p>"
  "<ul><li><strong>At home</strong>: velcro shoes or elastic laces, clothes without fiddly buttons, a set place for everything, and lots of patient practice.</li>"
  "<li><strong>At school</strong>: pencil grips and sloped writing boards, a laptop for longer writing, extra time, printed notes, a wobble cushion, and adapted PE.</li>"
  "<li><strong>Exams</strong>: access arrangements such as extra time or a computer.</li>"
  "<li><strong>At work</strong>: DCD can count as a disability under the Equality Act 2010. Adjustments and <a href=\"https://www.gov.uk/access-to-work\" rel=\"noopener\">Access to Work</a> can help.</li></ul>"
  "<p>If support at school isn't enough, you can ask for an <a href=\"/families/ehcp-and-send-changes/\">EHC needs assessment</a>.</p>"},
 {"id": "feelings", "heading": "Confidence and wellbeing", "html":
  "<p>Children with DCD often feel left out of sport and play, and may avoid activities they find hard. Adults often describe years of feeling clumsy or disorganised without knowing why. Building confidence matters as much as building skills:</p><ul>"
  "<li>Find activities your child enjoys and can succeed at, such as swimming, cycling or dance, at their own pace.</li>"
  "<li>Praise effort and progress.</li><li>Watch for anxiety and low mood, which are more common with DCD.</li></ul>"},
 {"id": "more", "heading": "Where to find out more", "html":
  "<ul><li><a href=\"https://www.nhs.uk/conditions/developmental-coordination-disorder-dyspraxia/\" rel=\"noopener\">NHS: Developmental coordination disorder (dyspraxia) in children</a>.</li>"
  "<li><a href=\"https://www.nhs.uk/conditions/developmental-coordination-disorder-dyspraxia-in-adults/\" rel=\"noopener\">NHS: Dyspraxia (DCD) in adults</a>.</li>"
  "<li><a href=\"https://www.rcot.co.uk/\" rel=\"noopener\">Royal College of Occupational Therapists</a>: information about occupational therapy.</li></ul>"
  "<p>Our <a href=\"/families/movement-and-body-senses/\">movement senses guide</a> explains balance and body awareness, which are often affected too.</p>"},
]
dcd = {
 "id": "dyspraxia-dcd", "parent": "families", "group": "learning",
 "label": "Guide for individuals and families",
 "title": "Dyspraxia (DCD): signs and support for children and adults",
 "metaTitle": "Dyspraxia (DCD) signs and support in the UK | ND Resources",
 "description": "A plain-language UK guide to dyspraxia, or developmental coordination disorder (DCD): signs at different ages, getting a diagnosis, what helps at home, at school and at work, and building confidence.",
 "lede": "Dyspraxia, or developmental coordination disorder (DCD), makes movement and coordination harder: dressing, handwriting, sport and organising. It often goes unnoticed. This guide explains the signs and what helps.",
 "checked": CHECKED,
 "checkedNote": "Based on NHS information and European Academy of Childhood Disability recommendations on DCD, summarised in plain language. Not medical advice.",
 "go": "Read the guide",
 "summary": [
  "DCD (dyspraxia) affects movement and coordination. It affects around 5 to 6% of children and is lifelong.",
  "Signs include difficulty with dressing, handwriting, sport, bumping into things and organisation.",
  "It often occurs with ADHD, dyslexia and autism.",
  "Diagnosis is usually by a paediatrician with an occupational therapist, and not usually before age 5.",
  "Practising real tasks in small steps, school adjustments and building confidence all help."
 ],
 "books": [], "bookGroups": [],
 "productGroups": [
  {"heading": "Movement and seating", "note": "Tools that help with balance, sitting still and coordination.",
   "ids": ["core-balance-wobble-cushion", "kore-kids-adjustable-wobble-stool-ages-6-to-11", "wooden-sensory-balance-board-kids", "national-geographic-stepping-stones"]}
 ],
 "sections": dcd_sections,
 "sources": [
  {"title": "NHS. Developmental coordination disorder (dyspraxia) in children", "url": "https://www.nhs.uk/conditions/developmental-coordination-disorder-dyspraxia/"},
  {"title": "Blank et al. (2019). International clinical practice recommendations on the definition, diagnosis, assessment, intervention, and psychosocial aspects of developmental coordination disorder. Developmental Medicine and Child Neurology, 61(3), 242–285", "url": "https://doi.org/10.1111/dmcn.14132"},
  {"title": "GOV.UK. Access to Work", "url": "https://www.gov.uk/access-to-work"}
 ],
 "related": ["dyslexia", "movement-and-body-senses", "executive-functioning-adhd", "ehcp-and-send-changes"],
 "faq": [
  {"q": "What is the difference between dyspraxia and DCD?", "a": "Developmental coordination disorder (DCD) is the medical term. Dyspraxia is the word many people in the UK use for the same thing."},
  {"q": "At what age can dyspraxia be diagnosed?", "a": "DCD is not usually diagnosed before the age of 5, because young children develop at different rates."},
  {"q": "Can adults have dyspraxia?", "a": "Yes. DCD is lifelong, and many adults are diagnosed later. It can affect driving, typing, cooking and organisation."},
  {"q": "Is dyspraxia linked to ADHD?", "a": "Yes. DCD often occurs alongside ADHD, as well as dyslexia and autism."}
 ]
}

# ---------------------------------------------------------------- Right to Choose
rtc_sections = [
 {"id": "what", "heading": "What is Right to Choose?", "html":
  "<p>In <strong>England</strong>, patients have a legal right to choose which provider they are referred to for their first appointment with a specialist, when the referral is for a non-urgent condition. This includes mental health services, such as ADHD and autism assessments. It is often called <strong>Right to Choose</strong>.</p>"
  "<p>It means you can ask your GP to refer you, or your child, to another provider that has an NHS contract, instead of waiting for your local service. Many of these providers assess by video call. The assessment is <strong>free</strong>, because the NHS pays.</p>"
  "<p>Right to Choose does not apply in Scotland, Wales or Northern Ireland.</p>"},
 {"id": "who", "heading": "Who can use it", "html":
  "<ul><li>You must be registered with a GP in England.</li>"
  "<li>Your GP must agree that a referral is clinically appropriate. This is not the same as agreeing you have the condition.</li>"
  "<li>The provider must have an NHS contract for that service with an NHS organisation in England.</li>"
  "<li>It covers your <strong>first</strong> referral for that condition. If you are already being seen by a service for it, you may not be able to switch.</li>"
  "<li>Some providers only see adults, and some only see certain ages, so check first.</li></ul>"},
 {"id": "steps", "heading": "Step by step", "html":
  fig("rtc-steps", "Five steps: check you live in England; choose an NHS-funded provider; ask your GP for a referral; the provider and your ICB check it; assessment, often by video call. Since 2025 many areas set yearly limits, so ask the provider for its current wait first.", "The usual Right to Choose route.") +
  "<ol><li><strong>Research providers.</strong> Look at their websites for current waiting times, which ages they see, and whether they offer medication after an ADHD diagnosis.</li>"
  "<li><strong>Get the provider's referral details</strong>. Many have a form your GP needs to complete.</li>"
  "<li><strong>Book a GP appointment</strong> and say: &quot;I would like to use my right to choose to be referred to [provider] for an ADHD (or autism) assessment.&quot; Bring the provider's details and a short list of how your difficulties affect you.</li>"
  "<li><strong>The GP sends the referral</strong>. The provider may need approval from your local integrated care board (ICB) before booking you in.</li>"
  "<li><strong>Keep in touch</strong>. Ask the provider to confirm they have received the referral, and note the date.</li></ol>"},
 {"id": "ask", "heading": "Questions to ask before you choose", "html":
  fig("rtc-questions", "Six questions: current wait for my area; children, adults or both; medication and titration; shared care with my GP; video, phone or in person; what they need from my GP.", "A few questions now can save months later.") +
  "<p>The answer about <strong>shared care</strong> matters a lot if you want ADHD medicine. Most providers start medicine and then ask your GP to take over prescribing. GPs can decline, so it's worth asking your practice about their approach too. Our <a href=\"/families/adhd-medication-uk/\">ADHD medication guide</a> explains shared care.</p>"},
 {"id": "changes", "heading": "Recent changes and waiting times", "html":
  "<p>Right to Choose has become very popular, and since 2025 many ICBs have set <strong>yearly limits</strong> on how many assessments they will pay each provider for. An ADHD UK survey of NHS areas in 2025 and 2026 found that many areas had caps or other restrictions. Some providers have paused new bookings or warned that waits will be longer.</p>"
  "<p>This means a provider's quoted wait may differ depending on where you live. Ask about your area specifically. Changing provider after you have been referred may not be quicker.</p>"},
 {"id": "problems", "heading": "If your GP says no", "html":
  "<ul><li>Ask your GP to explain the reason in writing.</li><li>You can ask to see a different GP at the practice.</li>"
  "<li>The NHS Constitution and NHS England guidance set out your right to choose. ADHD UK has template letters you can use.</li>"
  "<li>If you are still refused, you can complain to the practice and then to your ICB.</li></ul>"
  "<p>While you wait, our guide on <a href=\"/families/waiting-for-an-assessment/\">what you can do now</a> may help.</p>"},
]
rtc = {
 "id": "right-to-choose", "parent": "families", "group": "assessment",
 "label": "Guide for individuals and families",
 "title": "NHS Right to Choose for ADHD and autism: a step-by-step guide",
 "metaTitle": "Right to Choose for ADHD and autism assessments: step by step | ND Resources",
 "description": "A step-by-step guide to using NHS Right to Choose in England for ADHD and autism assessments: who can use it, how to ask your GP, questions to ask providers, shared care, recent waiting time limits, and what to do if your GP says no.",
 "lede": "In England, you can ask to be referred to another NHS-funded provider for an ADHD or autism assessment instead of waiting for your local service. This guide explains how Right to Choose works, step by step, and what has changed recently.",
 "checked": CHECKED,
 "checkedNote": "Based on the NHS Constitution, NHS England guidance on patient choice and published updates from ICBs, providers and ADHD UK, summarised in plain language. Waiting times and local rules change often.",
 "go": "Read the guide",
 "summary": [
  "In England, you have a legal right to choose an NHS-funded provider for your first specialist referral, including ADHD and autism assessments.",
  "Your GP must agree a referral is appropriate, and the provider must have an NHS contract.",
  "Check the provider's current wait for your area, which ages it sees and whether it offers medication and shared care.",
  "Since 2025, many areas limit how many assessments they fund each year, so waits vary.",
  "If your GP refuses, ask for the reason in writing, see another GP or complain to the practice and ICB."
 ],
 "books": [], "bookGroups": [],
 "sections": rtc_sections,
 "sources": [
  {"title": "NHS England. Choice in mental health care", "url": "https://www.england.nhs.uk/personalisedcare/choice/"},
  {"title": "Department of Health and Social Care. The NHS Constitution for England", "url": "https://www.gov.uk/government/publications/the-nhs-constitution-for-england"},
  {"title": "ADHD UK. NHS Right to Choose changes", "url": "https://adhduk.co.uk/nhs-right-to-choose-changes/"},
  {"title": "NHS Leicester, Leicestershire and Rutland ICB (2026). Update on autism and ADHD Right to Choose services", "url": "https://leicesterleicestershireandrutland.icb.nhs.uk/elementor-27068/"},
  {"title": "Psychiatry UK. Right to Choose service updates", "url": "https://psychiatry-uk.com/right-to-choose-service-updates/"}
 ],
 "related": ["waiting-for-an-assessment", "private-autism-assessment", "adult-autism-adhd-signs", "adhd-medication-uk"],
 "faq": [
  {"q": "What is Right to Choose for ADHD?", "a": "In England, you can ask your GP to refer you to an NHS-funded provider of your choice for an ADHD assessment, instead of your local service. The NHS pays."},
  {"q": "Does Right to Choose work for children?", "a": "Yes, if the provider sees children and has an NHS contract. Some providers only see adults, so check first."},
  {"q": "Can my GP refuse a Right to Choose referral?", "a": "Your GP must agree the referral is clinically appropriate. If you are refused, ask for the reason in writing, see another GP, or complain to the practice and your ICB."},
  {"q": "Why are Right to Choose waits getting longer?", "a": "Since 2025, many ICBs set yearly limits on how many assessments they fund with each provider, so waits depend on where you live."},
  {"q": "Does Right to Choose apply in Scotland or Wales?", "a": "No. It only applies in England."}
 ]
}

def curly(h):
    def fix(t):
        t = re.sub(r'"([^"]*)"', "“\\1”", t)
        return t.replace("'", "’")
    return re.sub(r">([^<]*)<", lambda m: ">" + fix(m.group(1)) + "<", h)

NEW = [rsd, stim, dx, dcd, rtc]
for g in NEW:
    for s in g["sections"]:
        s["html"] = curly(s["html"].replace("&quot;", '"'))
ids = {g["id"] for g in NEW}
guides = [g for g in guides if g["id"] not in ids]
def insert_after(anchor, g):
    i = max(i for i, x in enumerate(guides) if x["id"] == anchor)
    guides.insert(i + 1, g)
insert_after("adhd-medication-uk", rsd)
insert_after("five-senses-autism-adhd", stim)
insert_after("benefits-dla-pip-carers", dx); insert_after("dyslexia", dcd)
insert_after("waiting-for-an-assessment", rtc)

by = {g["id"]: g for g in guides}
def relate(gid, new):
    r = by[gid]["related"]
    if new not in r: by[gid]["related"] = [new] + r[:3]
relate("waiting-for-an-assessment", "right-to-choose")
relate("emotions-autism-adhd", "rejection-sensitive-dysphoria")
relate("five-senses-autism-adhd", "stimming")
relate("movement-and-body-senses", "dyspraxia-dcd")

pid = {p["id"] for p in products}
missing = [i for g in NEW for gr in g.get("bookGroups", []) + g.get("productGroups", []) for i in gr["ids"] if i not in pid]
assert not missing, missing
for g in NEW:
    for r in g["related"]: assert r in by, r
json.dump(guides, open(G, "w"), indent=2, ensure_ascii=False); open(G, "a").write("\n")
print("ok", len(guides))
