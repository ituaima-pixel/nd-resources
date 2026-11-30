"""Adds the family guide on masking versus learning social skills in autism and ADHD
(group "emotions", placed after double-empathy-problem). Rerunning replaces the guide.
Run: python3 scripts/guides/masking.py"""
import json
G = "site/guides.json"; P = "site/products.json"
guides = json.load(open(G)); products = json.load(open(P))

def fig(name, alt, cap):
    return f'<figure class="illus"><img src="/images/illustrations/{name}.svg" alt="{alt}" width="480" height="300" loading="lazy"><figcaption>{cap}</figcaption></figure>'

sections = [
 {"id": "what", "heading": "What is masking?", "html":
  "<p><strong>Masking</strong> (researchers often call it <strong>camouflaging</strong>) means hiding or holding in the things that make you autistic or ADHD, so that you seem to fit in. Many people do it without noticing, and many started as young children.</p>"
  "<p>When Laura Hull and colleagues interviewed autistic adults in 2017, and then built a questionnaire about it (the CAT-Q), they found masking usually has three parts:</p><ul>"
  "<li><strong>Hiding</strong>: holding in stims, interests, reactions or distress. For example, sitting on your hands, or saying you are fine when the noise is painful.</li>"
  "<li><strong>Compensating</strong>: using effortful work-arounds to cover differences. For example, forcing eye contact, rehearsing conversations, or copying how other people talk and laugh.</li>"
  "<li><strong>Blending in</strong>: acting a part so nobody notices you are different. Some people describe playing a character all day.</li></ul>"
  "<p>Masking is not only an autism thing. In a 2026 study of 202 adults with ADHD in Canada, <strong>91.6% said they masked</strong> their ADHD traits at work, in public or in relationships. Common ADHD masking includes covering up forgetting with excuses, over-preparing to hide disorganisation, staying silent so you do not interrupt, and working late into the night so nobody sees you struggled.</p>"},
 {"id": "difference", "heading": "Everyone adapts. So where is the line?", "html":
  "<p>All people change how they act in different places. You probably speak differently to your boss than to your best friend. Researchers point out that this kind of adjusting is a normal part of being social. Learning that people say hello, take turns in conversation, or say thank you for a present is useful, and it is not the same as masking.</p>"
  "<p>The difference is <strong>not the behaviour itself</strong>. The same thing, like looking at someone's face, can be a skill for one person and a painful mask for another. What matters is <em>why</em> you do it, <em>what it costs</em>, and <em>whether you can stop</em>.</p>"
  + fig("masking-adapting-scale", "A line runs from adapting by choice to masking at a cost. On the left, a relaxed person carries a small toolbox of social skills. On the right, a tired person holds a smiling mask in front of their face. In the middle are four questions: Did I choose it? What does it cost me? Can I stop when I feel safe? Do I still feel like me?", "Four questions help you work out where something sits.") +
  "<div class=\"table-wrap\" tabindex=\"0\" role=\"region\" aria-label=\"Social adapting compared with masking\"><table class=\"fit\"><thead><tr><th scope=\"col\"></th><th scope=\"col\">Learning a social skill</th><th scope=\"col\">Masking that costs too much</th></tr></thead><tbody>"
  "<tr><th scope=\"row\">Why you do it</th><td>To connect with people or reach a goal you care about</td><td>To avoid being judged, told off, bullied or left out</td></tr>"
  "<tr><th scope=\"row\">Choice</th><td>You choose when to use it, and can drop it with safe people</td><td>It feels automatic, or like you have no choice</td></tr>"
  "<tr><th scope=\"row\">Understanding</th><td>You know the reason behind the social rule</td><td>You copy what others do without knowing why</td></tr>"
  "<tr><th scope=\"row\">What you hide</th><td>Nothing important about you</td><td>Your needs, your pain, sensory overload, or stims that help you stay calm</td></tr>"
  "<tr><th scope=\"row\">Cost</th><td>Some effort, and you recover quickly</td><td>Exhaustion, meltdowns or shutdowns afterwards, needing days to recover</td></tr>"
  "<tr><th scope=\"row\">Sense of self</th><td>You still feel like you</td><td>You are not sure who the real you is any more</td></tr></tbody></table></div>"},
 {"id": "examples", "heading": "Examples side by side", "html":
  "<div class=\"compare\"><div><h3>Usually reasonable adapting</h3><ul class=\"checklist\">"
  "<li><span>Saying hello and goodbye, even if it feels pointless, because you know it helps people feel welcome.</span></li>"
  "<li><span>Learning to take turns in a conversation, and asking a question back.</span></li>"
  "<li><span>Choosing to use a small-talk script at a job interview, then dropping it at home.</span></li>"
  "<li><span>Swapping a loud stim for a quieter one during an exam, while still stimming.</span></li>"
  "<li><span>Using an agreed phrase to leave a busy room: <em>\"I need a five-minute break.\"</em></span></li>"
  "<li><span>With ADHD, setting reminders and alarms so you do not miss things you care about.</span></li>"
  "<li><span>Telling people what helps you: <em>\"I listen better when I don't look at your face.\"</em></span></li></ul></div>"
  "<div><h3>Often masking at a cost</h3><ul class=\"checklist\">"
  "<li><span>Forcing eye contact that feels painful, so you cannot follow what is being said.</span></li>"
  "<li><span>Stopping all stims, even the ones that keep you calm.</span></li>"
  "<li><span>Hiding pain, sensory overload or confusion, and saying you are fine.</span></li>"
  "<li><span>Copying a friend's voice, clothes or personality so you seem \"normal\".</span></li>"
  "<li><span>Rehearsing every conversation for hours, before and after.</span></li>"
  "<li><span>With ADHD, staying up all night to hide that you are behind, or laughing off forgetting so nobody sees how hard it is.</span></li>"
  "<li><span>Never mentioning your interests because you were told they are \"weird\".</span></li></ul></div></div>"
  "<p>A simple test: <strong>does this help me take part, or does it stop people from seeing that I need help?</strong> Skills that help you take part are worth learning. Masking that hides your needs tends to leave you without support.</p>"},
 {"id": "why", "heading": "Why people mask", "html":
  "<p>People rarely mask because they want to deceive anyone. In research, autistic adults give reasons such as wanting friends, wanting to get or keep a job, and wanting to stay safe from bullying, teasing or being treated differently. Researchers Amy Pearson and Kieran Rose describe this as an <em>illusion of choice</em>: on paper you can choose not to mask, but if being yourself leads to rejection, it does not feel like a real choice.</p>"
  "<p>This links to the <a href=\"/families/double-empathy-problem/\">double empathy problem</a>. When other people misread autistic or ADHD ways of communicating, the pressure to fit in usually falls on the neurodivergent person alone. A big part of reducing masking is making places more accepting, not just asking people to be braver.</p>"
  "<p class=\"notice\">Sometimes masking keeps people safe, for example with the police, in a new job or with people who have been unkind. That is a real and sensible reason. The aim is not to never adapt. It is to have enough places and people where you do not have to.</p>"},
 {"id": "harm", "heading": "When masking harms mental health", "html":
  "<p>Masking can help in the short term. People in studies say it helped them get through school, make friends or get a job. But research keeps finding a cost when it goes on for a long time, everywhere, without a break:</p><ul>"
  "<li><strong>Exhaustion.</strong> Adults in Hull's study described masking as draining, and many needed time alone to recover. In the 2026 ADHD study, people linked masking with exhaustion, anxiety, low mood and low self-esteem, and some needed days to recover.</li>"
  "<li><strong>Autistic burnout.</strong> In a 2020 study, Dora Raymaker and colleagues described autistic burnout as long-lasting exhaustion, loss of skills and lower tolerance to stimulation, caused by years of stress including masking.</li>"
  "<li><strong>Anxiety and depression.</strong> Studies have linked more camouflaging with more anxiety, depression and stress. Masking in many different settings seems to be harder than masking in just one.</li>"
  "<li><strong>Suicidal thoughts.</strong> UK studies led by Sarah Cassidy have found that camouflaging is linked with a higher risk of suicidal thoughts and behaviours in autistic adults, alongside unmet support needs. These studies show a link, not that masking alone causes it.</li>"
  "<li><strong>Losing your sense of self.</strong> Many people say they no longer know who they really are underneath.</li>"
  "<li><strong>Late diagnosis and missed support.</strong> When someone masks well, others say \"but you seem fine\". Women and girls in particular describe years of being missed. In Leedham's 2020 study, women diagnosed in mid to late adulthood said they had been exhausted from trying to work out social rules all their lives.</li></ul>"
  + fig("masking-energy-day", "Two rows of batteries show energy through a day: morning, school or work, after school, and evening. Masking all day: the battery drops while holding it in, then almost empties with a collapse after school, and is still drained in the evening. Adapting with breaks and recovery: the battery drops more slowly, then recharges with quiet time.", "Masking all day drains the battery. Breaks, stimming and quiet time help it recharge.") +
  "<h3>Signs masking may be costing too much</h3><ul class=\"checklist\">"
  "<li><span>Being completely worn out after school, work or seeing people, even when it went well.</span></li>"
  "<li><span>Holding it together all day, then a meltdown, shutdown or tears at home.</span></li>"
  "<li><span>Needing a whole day or more to recover after social plans.</span></li>"
  "<li><span>Other people saying you seem fine while you feel you are falling apart.</span></li>"
  "<li><span>Not knowing what you like, or who you are, when nobody is watching.</span></li>"
  "<li><span>Trouble sleeping, going over conversations again and again.</span></li>"
  "<li><span>Feeling low, anxious, or that you would rather not be here.</span></li></ul>"
  "<p>On the other side, research by Eilidh Cage and colleagues found that autistic adults who felt <strong>accepted by others, and accepted themselves</strong>, had fewer signs of depression. Acceptance seems to protect mental health.</p>"},
 {"id": "kids", "heading": "For children and teens: fitting in without wearing yourself out", "html":
  "<div class=\"kid-zone\"><p class=\"kid-intro\">This part is for you. You can read it on your own, or with a grown-up.</p>"
  "<h3>What is masking?</h3><p>Masking is when you hide the real you so that you fit in. Maybe you stop yourself flapping or fidgeting. Maybe you laugh at jokes you don't get, or copy what other people do. Maybe you say \"I'm fine\" when the classroom is too loud.</p>"
  + fig("masking-tools-or-costume", "On the left, a smiling child carries a small backpack, with labels above: Hello, Taking turns, and Break card. On the right, a tired child holds up a huge heavy box labelled Pretending all day.", "Social tools are like things in your bag: you pick when to use them. Pretending all day is heavy.") +
  "<h3>Tools or a costume?</h3><p>Some things help you get along with people, like saying hello, taking turns, or asking for a break. These are <strong>tools</strong>. You can keep them in your bag and use them when you want.</p>"
  "<p>Pretending to be someone else all day is different. It is like wearing a heavy costume you can't take off. It can make you very, very tired, and sometimes you might explode or shut down when you get home. That is not your fault.</p>"
  "<h3>Things you can try</h3><ul>"
  "<li>Find a <strong>quiet stim</strong> you can do anywhere, like squeezing a fidget in your pocket.</li>"
  "<li>Ask a grown-up you trust for a <strong>break card</strong> or a safe place to go.</li>"
  "<li>Tell people what helps: <em>\"I listen better when I look away.\"</em></li>"
  "<li>Have <strong>no-mask time</strong> every day, at home or with friends who get you.</li>"
  "<li>If you feel tired, sad or worried a lot, tell someone. You can also call <strong>Childline free on 0800 1111</strong>.</li></ul>"
  "<p><strong>You do not have to be the same as everyone else to be liked.</strong> The right people will like the real you.</p></div>"},
 {"id": "parents", "heading": "For parents: teaching social skills without teaching masking", "html":
  "<p>Wanting your child to have friends and cope at school is natural, and some social teaching really helps. The goal is to give your child <strong>tools and understanding</strong>, not to train them to look less autistic or less ADHD.</p><ul>"
  "<li><strong>Explain the why.</strong> \"People say thank you so the other person knows you noticed their kindness\" is more useful than \"Say thank you\".</li>"
  "<li><strong>Offer options, not one right way.</strong> Your child can greet someone by waving, saying hi, or a quick smile.</li>"
  "<li><strong>Don't force eye contact.</strong> Many autistic children listen better without it. Teach them to explain this instead.</li>"
  "<li><strong>Protect stims that help.</strong> If a stim is unsafe or very disruptive, look for a swap that still meets the need, rather than stopping it.</li>"
  "<li><strong>Build in recovery time.</strong> A quiet, low-demand hour after school can prevent the after-school collapse described in our <a href=\"/families/meltdowns-and-neurodivergence/\">meltdowns guide</a>.</li>"
  "<li><strong>Notice what school does not see.</strong> If school says \"they're fine\" but home is hard, share what you see. Masking is a common reason.</li>"
  "<li><strong>Teach self-advocacy.</strong> Short phrases like \"Can you write that down?\" or \"I need a break\" are some of the most useful social skills there are.</li>"
  "<li><strong>Find their people.</strong> Time with other neurodivergent children, or with others who share their interests, lets them be themselves.</li>"
  "<li><strong>Work on both sides.</strong> Help teachers, relatives and other children understand your child too.</li></ul>"
  "<h3>Questions to ask about a social skills group</h3><ol class=\"steps\">"
  "<li><span>What is the goal: helping my child understand and connect, or making them look less autistic?</span></li>"
  "<li><span>Will they be taught to force eye contact or stop stimming?</span></li>"
  "<li><span>Do they explain the reasons behind social rules, and offer choices?</span></li>"
  "<li><span>Is it run by people who understand neurodiversity, and are autistic or ADHD voices involved?</span></li>"
  "<li><span>How will you know if my child is finding it stressful?</span></li></ol>"},
 {"id": "adults", "heading": "For adults: unmasking at your own pace", "html":
  "<p>Many adults only notice how much they mask after a diagnosis, or after burnout. Unmasking does not mean dropping every social skill overnight. It means slowly choosing where masking is worth it, and where it is not.</p><ul>"
  "<li><strong>Notice your masks.</strong> For a week, jot down when you feel you are performing and how tired you feel afterwards.</li>"
  "<li><strong>Start with safe people.</strong> Try stimming, saying no or info-dumping about an interest with someone you trust.</li>"
  "<li><strong>Keep the tools you like.</strong> If a script or routine helps you, keep it. It is a tool, not a mask.</li>"
  "<li><strong>Plan recovery.</strong> After a day you had to mask, plan rest, quiet or a favourite activity.</li>"
  "<li><strong>Ask for adjustments.</strong> Under the Equality Act 2010, employers must make reasonable adjustments for disabled workers, which can include autistic and ADHD people. Quieter workspaces, written instructions and flexible breaks all reduce the need to mask.</li>"
  "<li><strong>Find community.</strong> Spending time with other neurodivergent people is one of the most common ways people find it easier to be themselves. Our free <a href=\"/community/\">community forum</a> is one place to start.</li></ul>"
  "<p>Unmasking can bring up grief or anger about the past, and a period of feeling unsure who you are. That is common. A therapist who works in a neurodiversity-affirming way can help.</p>"},
 {"id": "cat-q", "heading": "Can masking be measured?", "html":
  "<p>The <strong>Camouflaging Autistic Traits Questionnaire (CAT-Q)</strong> is a 25-question tool used in research and some assessments. It asks about hiding, compensating and blending in. It can help you reflect, but it does not diagnose autism or ADHD, and a low score does not mean you are not autistic. Professionals can find more in our guide to <a href=\"/professionals/screening-tools/\">screening tools</a>.</p>"
  "<p>Masking is one reason autism and ADHD are missed, especially in girls and women. If you think you or your child might be autistic or have ADHD, see our guide to <a href=\"/families/waiting-for-an-assessment/\">getting an assessment</a>, and mention masking to the assessor.</p>"},
 {"id": "help", "heading": "When to get more help", "html":
  "<p>Talk to your GP, school SENCo or care team if masking is leading to exhaustion, burnout, not wanting to go to school or work, or low mood or anxiety that does not lift.</p>"
  "<p class=\"notice\">If you or someone else is in danger right now, call 999. For urgent medical advice call NHS 111. Anyone can call Samaritans free on 116 123, any time. You can text SHOUT to 85258. Children and young people can talk to Childline free on 0800 1111.</p>"},
]

guide = {
 "id": "masking-or-social-skills",
 "parent": "families",
 "group": "emotions",
 "label": "Guide for individuals and families",
 "title": "Masking or learning social skills? Knowing the difference",
 "metaTitle": "Masking vs social skills in autism and ADHD | ND Resources",
 "description": "A plain-language UK guide to masking (camouflaging) in autism and ADHD: how it differs from learning social skills, why people mask, the research on mental health and burnout, and how to adapt without wearing yourself out. With a section for children and teens.",
 "lede": "Everyone adapts to fit in a little. But for many autistic and ADHD people, fitting in turns into hiding who they are all day, and that can harm mental health. This guide helps you tell the difference between useful social skills and masking that costs too much.",
 "checked": "30 November 2026",
 "checkedNote": "Based on published research on masking and camouflaging in autism and ADHD, summarised in plain language. Not medical advice.",
 "go": "Read the guide",
 "summary": [
  "Masking (camouflaging) means hiding or holding in autistic or ADHD traits to fit in. It is very common in both autism and ADHD.",
  "Learning social skills is not the same as masking. The difference is whether you choose it, understand it, can stop when you feel safe, and still feel like yourself.",
  "Masking all the time, everywhere, is linked with exhaustion, burnout, anxiety, depression and a higher risk of suicidal thoughts.",
  "Acceptance from others, and self-acceptance, seem to protect mental health.",
  "The aim is not to never adapt. It is to keep the tools that help, and have places where you do not need to mask."
 ],
 "books": [],
 "booksHeading": "Books about masking and being yourself",
 "booksIntro": "Books from the shop on masking, identity and understanding neurodivergent people. Open a book to see details and buy it on Amazon UK.",
 "carousel": True,
 "bookGroups": [
  {"heading": "Unmasking: for adults", "note": "Lived experience and practical help with masking and burnout.",
   "ids": ["unmasking-autism", "taking-off-the-mask", "girl-unmasked", "explaining-audhd", "a-radical-guide-for-women-with-adhd", "adhd-girls-to-women"]},
  {"heading": "For parents and carers", "note": "Understanding your child and supporting them to be themselves.",
   "ids": ["uniquely-human", "declarative-language-handbook", "connecting-and-communicating-with-your-autistic-child", "understanding-girls-with-adhd"]},
  {"heading": "For children and teens", "note": "Books about identity and understanding your own brain.",
   "ids": ["autism-identity-and-me", "my-amazing-adhd-brain", "the-adhd-workbook-for-teen-girls", "can-i-tell-you-about-adhd"]}
 ],
 "productGroups": [
  {"heading": "Stims you don't need to hide", "note": "Quiet fidgets and chews that fit in a pocket, and discreet ear plugs, so needs can be met without drawing attention.",
   "ids": ["tangle-jr-fidget", "galaxy-fidget-cube", "ark-krypto-bite-chew-necklace", "loop-engage-2-ear-plugs"]}
 ],
 "shopLink": {"url": "/shop/adults/", "label": "See all books for adults"},
 "sections": sections,
 "sources": [
  {"title": "Hull et al. (2017). “Putting on my best normal”: social camouflaging in adults with autism spectrum conditions. Journal of Autism and Developmental Disorders, 47(8), 2519–2534", "url": "https://doi.org/10.1007/s10803-017-3166-5"},
  {"title": "Hull et al. (2019). Development and validation of the Camouflaging Autistic Traits Questionnaire (CAT-Q). Journal of Autism and Developmental Disorders, 49(3), 819–833", "url": "https://doi.org/10.1007/s10803-018-3792-6"},
  {"title": "Cassidy, Bradley, Shaw and Baron-Cohen (2018). Risk markers for suicidality in autistic adults. Molecular Autism, 9, 42", "url": "https://doi.org/10.1186/s13229-018-0226-4"},
  {"title": "Cassidy et al. (2020). Is camouflaging autistic traits associated with suicidal thoughts and behaviours? Journal of Autism and Developmental Disorders, 50, 3638–3648", "url": "https://doi.org/10.1007/s10803-019-04323-3"},
  {"title": "Cage and Troxell-Whitman (2019). Understanding the reasons, contexts and costs of camouflaging for autistic adults. Journal of Autism and Developmental Disorders, 49, 1899–1911", "url": "https://doi.org/10.1007/s10803-018-03878-x"},
  {"title": "Cage, Di Monaco and Newell (2018). Experiences of autism acceptance and mental health in autistic adults. Journal of Autism and Developmental Disorders, 48, 473–484", "url": "https://doi.org/10.1007/s10803-017-3342-7"},
  {"title": "Leedham et al. (2020). ‘I was exhausted trying to figure it out’: the experiences of females receiving an autism diagnosis in middle to late adulthood. Autism, 24(1), 135–146", "url": "https://doi.org/10.1177/1362361319853442"},
  {"title": "Raymaker et al. (2020). Defining autistic burnout. Autism in Adulthood, 2(2), 132–143", "url": "https://doi.org/10.1089/aut.2019.0079"},
  {"title": "Pearson and Rose (2021). A conceptual analysis of autistic masking: understanding the narrative of stigma and the illusion of choice. Autism in Adulthood, 3(1), 52–60", "url": "https://doi.org/10.1089/aut.2020.0043"},
  {"title": "Miller, Rees and Pearson (2021). “Masking is life”: experiences of masking in autistic and nonautistic adults. Autism in Adulthood, 3(4), 330–338", "url": "https://doi.org/10.1089/aut.2020.0083"},
  {"title": "Livingston, Shah and Happé (2019). Compensatory strategies below the behavioural surface in autism: a qualitative study. The Lancet Psychiatry, 6(9), 766–777", "url": "https://doi.org/10.1016/S2215-0366(19)30224-X"},
  {"title": "Ai, Cunningham and Lai (2022). Reconsidering autistic ‘camouflaging’ as transactional impression management. Trends in Cognitive Sciences, 26(8), 631–645", "url": "https://doi.org/10.1016/j.tics.2022.05.002"},
  {"title": "Mylett and Iarocci (2026). “I wish I could just be myself”: experiences of social camouflaging in adults with ADHD. Research in Neurodiversity", "url": "https://doi.org/10.1016/j.rin.2026.100018"},
  {"title": "GOV.UK. Reasonable adjustments for disabled workers", "url": "https://www.gov.uk/reasonable-adjustments-for-disabled-workers"}
 ],
 "related": ["double-empathy-problem", "meltdowns-and-neurodivergence", "emotions-autism-adhd", "waiting-for-an-assessment"],
 "faq": [
  {"q": "What is the difference between masking and social skills?",
   "a": "A social skill is something you understand, choose to use, and can drop with safe people, like saying hello or taking turns. Masking is hiding who you are or what you need to avoid judgement, often without feeling you have a choice, and it usually leaves you exhausted."},
  {"q": "Is masking always bad?",
   "a": "No. Most people adapt a little, and sometimes masking keeps people safe. The problems come when masking happens all day, everywhere, with no chance to recover, and hides needs that then go unmet."},
  {"q": "Do people with ADHD mask?",
   "a": "Yes. In a 2026 study of 202 adults with ADHD, 91.6% said they masked their ADHD traits, and many linked it with exhaustion, anxiety and low mood."},
  {"q": "Can masking cause autistic burnout?",
   "a": "Research describes autistic burnout as long-lasting exhaustion and loss of skills caused by years of stress, and masking is one of the most common causes people describe."},
  {"q": "Should I teach my autistic child social skills?",
   "a": "Teaching the reasons behind social rules, giving choices and teaching your child to explain their needs can really help. Avoid training that aims to make your child look less autistic, such as forcing eye contact or stopping helpful stims."}
 ]
}

import re
def curly(h):
    def fix(t):
        t = re.sub(r'"([^"]*)"', "\u201c\\1\u201d", t)
        return t.replace("'", "\u2019")
    return re.sub(r">([^<]*)<", lambda m: ">" + fix(m.group(1)) + "<", h)
for s in sections:
    s["html"] = curly(s["html"])

guides = [g for g in guides if g["id"] != guide["id"]]
idx = next(i for i, g in enumerate(guides) if g["id"] == "double-empathy-problem")
guides.insert(idx + 1, guide)

# Link from related guides
by = {g["id"]: g for g in guides}
de = by["double-empathy-problem"]
for s in de["sections"]:
    if s["id"] == "tips" and "masking-or-social-skills" not in s["html"]:
        s["html"] = s["html"].replace("Aim for being understood, not for hiding.",
            "Aim for being understood, not for hiding. Our guide to <a href=\"/families/masking-or-social-skills/\">masking or learning social skills</a> explains the difference.")
md = by["meltdowns-and-neurodivergence"]
for s in md["sections"]:
    if s["id"] == "causes" and "masking-or-social-skills" not in s["html"]:
        s["html"] = s["html"].replace("where the child feels safe enough to let go.</p>",
            "where the child feels safe enough to let go. See our guide to <a href=\"/families/masking-or-social-skills/\">masking or learning social skills</a>.</p>", 1)
for gid in ("double-empathy-problem", "meltdowns-and-neurodivergence"):
    r = by[gid]["related"]
    if "masking-or-social-skills" not in r:
        by[gid]["related"] = ["masking-or-social-skills"] + r[:3]

pid = {p["id"] for p in products}
missing = [i for gr in guide["bookGroups"] + guide["productGroups"] for i in gr["ids"] if i not in pid]
assert not missing, missing
json.dump(guides, open(G, "w"), indent=2, ensure_ascii=False); open(G, "a").write("\n")
print("ok", len(guides))
