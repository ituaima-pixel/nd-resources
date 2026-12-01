"""Adds the family guide on menopause, autism and ADHD (group "everyday-life",
placed after executive-functioning-adhd). Rerunning replaces the guide.
Run: python3 scripts/guides/menopause.py"""
import json, re
G = "site/guides.json"; P = "site/products.json"
guides = json.load(open(G)); products = json.load(open(P))
GID = "menopause-and-neurodivergence"

def fig(name, alt, cap):
    return f'<figure class="illus"><img src="/images/illustrations/{name}.svg" alt="{alt}" width="480" height="300" loading="lazy"><figcaption>{cap}</figcaption></figure>'

sections = [
 {"id": "what", "heading": "What are perimenopause and menopause?", "html":
  "<p><strong>Menopause</strong> is when periods stop for good because the ovaries make much less oestrogen and progesterone. You have reached menopause once you have gone 12 months without a period. In the UK this usually happens between 45 and 55.</p>"
  "<p><strong>Perimenopause</strong> is the time before that, when hormone levels rise and fall unevenly. It can last several years, and it is often when symptoms are hardest. Common symptoms include:</p><ul>"
  "<li>hot flushes and night sweats</li><li>periods that change, come closer together or skip</li><li>poor sleep</li><li>low mood, anxiety and irritability</li>"
  "<li>brain fog, forgetting words and losing track</li><li>joint and muscle aches, headaches</li><li>vaginal dryness and needing to wee more often</li></ul>"
  "<p>The NHS and NICE say that if you are <strong>45 or over</strong> and have typical symptoms, your GP can usually diagnose perimenopause or menopause from your symptoms alone, without a blood test. If you are younger, your GP may suggest tests.</p>"
  "<p>This guide uses the word women, but it is for everyone who goes through menopause, including trans men and non-binary people.</p>"},
 {"id": "overlap", "heading": "Why it can feel harder if you are autistic or have ADHD", "html":
  "<p>Many menopause symptoms land on top of things autistic and ADHD people already manage every day. Brain fog meets an ADHD brain that already struggles with memory. Poor sleep meets sensory sensitivity. Mood swings meet big feelings that were already hard to regulate.</p>"
  + fig("menopause-overlap", "Two overlapping circles. The left circle is menopause: hot flushes, irregular periods, joint aches. The right circle is autism and ADHD: sensory differences, focus and memory, big feelings. Where they overlap: brain fog, poor sleep, sensory overload, mood and anxiety, tiredness.", "Many menopause symptoms overlap with everyday autistic and ADHD challenges, so the two can add up.") +
  "<p>Coping strategies that have worked for years can suddenly stop working. Many women describe it as feeling like they are losing the ability to hold everything together, or to keep masking. That is not a personal failing. It is a big change in your body meeting a brain that was already working hard.</p>"},
 {"id": "autism", "heading": "What research says about autism and menopause", "html":
  "<p>Research is still small, but it keeps finding the same things.</p><ul>"
  "<li>In a UK study called <em>\"When my autism broke\"</em>, <strong>Rachel Moseley and colleagues (2020)</strong> spoke with autistic women about menopause. They described sensory sensitivities, meltdowns and exhaustion getting worse, masking becoming harder, and having very little information to go on.</li>"
  "<li>In a second study with 17 autistic people <strong>(Moseley and colleagues, 2021)</strong>, some described a marked drop in daily functioning, mental health and social life during menopause. Many had low confidence that health professionals understood autism.</li>"
  "<li>A Dutch study by <strong>Anne Groenman and colleagues (2022)</strong> found autistic women aged 40 and over reported more menopausal complaints than non-autistic women, and these were linked to depression.</li>"
  "<li>A UK study by <strong>Piper and Charlton (2025)</strong> compared autistic and non-autistic people's experiences. Many menopause experiences were shared, but autistic participants described health professionals not adapting to autistic differences.</li></ul>"
  "<p>Some women only find out they are autistic around menopause, when coping strategies give way. If this sounds familiar, our guide on <a href=\"/families/autistic-girls-and-women/\">autistic girls and women</a> explains why so many are diagnosed late.</p>"},
 {"id": "adhd", "heading": "What research says about ADHD and menopause", "html":
  "<p>Research on ADHD and menopause has grown quickly in the last few years.</p><ul>"
  "<li>A large study from Iceland <strong>(Smári and colleagues, 2025)</strong> compared 535 women with ADHD and almost 4,900 without. Women with ADHD reported much stronger perimenopause symptoms: <strong>54% had severe symptoms, compared with 30%</strong>. The gap was biggest in women in their late 30s, and the authors suggest perimenopause may start earlier for women with ADHD.</li>"
  "<li>An Irish study of over 600 women <strong>(Boyd and colleagues, 2026)</strong> found women with ADHD reported more severe menopause symptoms, and more depression and anxiety, than women without ADHD. They were also much more likely to be using HRT (49% compared with 17%).</li>"
  "<li>A 2025 review by <strong>Sandra Kooij and colleagues</strong> found that hormone changes across life, including menopause, tend to make ADHD symptoms and mood worse.</li></ul>"
  "<h3>Why might this happen?</h3><p>Oestrogen affects dopamine, one of the brain chemicals linked to attention, motivation and mood, and the one most ADHD medicines act on. When oestrogen falls, researchers think dopamine signalling may fall too. This is a likely explanation, but it is still being studied.</p>"
  "<h3>ADHD medicine and menopause</h3><p>Some women feel their ADHD medicine works less well during perimenopause. There is no specific UK guidance on this yet. Do not change your dose on your own. Tell your ADHD prescriber or GP what you have noticed, ideally with a few weeks of notes, so you can decide together whether anything should change.</p>"},
 {"id": "tips", "heading": "Everyday things that can help", "html":
  "<p>These ideas come from what autistic and ADHD women say helps, and from standard NHS menopause advice. Pick what fits you.</p>"
  "<h3>Keeping cool</h3><ul><li>Layers you can take off quickly, in soft fabrics with no scratchy labels.</li><li>A small fan in your bag, and a cooling pad on your pillow.</li><li>Cut back on known triggers, such as alcohol, caffeine and spicy food, if you notice they bring on flushes.</li></ul>"
  "<h3>Sleep</h3><ul><li>Keep the bedroom cool, dark and quiet. Eye masks, ear plugs or white noise can block out what wakes you.</li><li>Keep the same wake-up time each day. A wake-up light can help on dark mornings.</li><li>If you wake hot, have a fresh layer and a glass of water ready.</li></ul>"
  "<h3>Sensory overload</h3><ul><li>Expect your sensory limits to change, sometimes from week to week. Plan more quiet time than you used to.</li><li>Many women find clothes, smells and noise harder to bear. Switch to softer, unscented options where you can.</li><li>A heat pad can ease aching joints and cramps, and is calming for many people.</li></ul>"
  "<h3>Brain fog and memory</h3><ul><li>Move reminders out of your head: alarms, a clock that shows the day, a pill organiser, and trackers on keys.</li><li>Write things down as soon as you think of them.</li><li>Do the hardest thinking at the time of day you feel clearest.</li></ul>"
  "<h3>Mood and energy</h3><ul><li>Regular movement, daylight and eating regularly all help mood and sleep.</li><li>Lower the bar on busy weeks and say no to extra things. This is a time to protect your energy, not to push through.</li><li>Talk to people who understand. Our <a href=\"/community/\">community forum</a> has spaces for adults to share what works.</li></ul>"},
 {"id": "gp", "heading": "Talking to your GP", "html":
  "<p>Many autistic and ADHD women find appointments hard: short slots, busy waiting rooms, and being asked to describe vague feelings on the spot. Some planning makes a big difference.</p>"
  + fig("menopause-gp-visit", "A symptom diary with coloured dots for hot flushes, overload and bad sleep, next to a checklist: track symptoms for 2 to 3 months, say I'm autistic or I have ADHD, ask for adjustments like a longer or first-of-the-day appointment, bring your questions written down, ask about HRT, CBT and how your ADHD medicine is working.", "A few notes and a written list make the appointment much easier.") +
  "<ul class=\"checklist\">"
  "<li><span><strong>Keep a symptom diary</strong> for 2 to 3 months. Note your periods, sleep, flushes, mood, overload and brain fog. Patterns are easier to see on paper.</span></li>"
  "<li><span><strong>Tell them you are autistic or have ADHD</strong>, or that you think you might be. It changes how symptoms should be read.</span></li>"
  "<li><span><strong>Ask for reasonable adjustments</strong>, such as a double appointment, the first slot of the day, waiting somewhere quieter, or answers in writing. The NHS must make reasonable adjustments for disabled people under the Equality Act 2010.</span></li>"
  "<li><span><strong>Write your questions down</strong> and hand them over if speaking is hard. You can bring someone with you.</span></li>"
  "<li><span><strong>Ask about treatment options</strong>. NICE guidance says HRT is the main treatment for menopause symptoms for most people, and cognitive behavioural therapy (CBT) can also help with some symptoms, including low mood, anxiety and sleep problems. Your GP can talk through what suits you.</span></li>"
  "<li><span><strong>Mention any ADHD medicine</strong> and whether it seems to be working differently.</span></li></ul>"
  "<p>If you feel your symptoms are not being taken seriously, you can ask to see another GP, or ask to be referred to a specialist menopause clinic.</p>"},
 {"id": "work", "heading": "Menopause at work", "html":
  "<p>Under the Equality Act 2010, autism and ADHD are often counted as disabilities, and employers must make reasonable adjustments. Severe menopause symptoms can also count. Adjustments people find useful include:</p><ul>"
  "<li>a desk near a window or fan, or control over the temperature</li><li>flexible start times after bad nights</li><li>working from home some days, or a quiet space to work</li>"
  "<li>written instructions and reminders</li><li>a relaxed uniform policy, or breathable fabrics</li><li>regular short breaks</li></ul>"
  "<p>Writing your requests down before a meeting helps. Access to Work, a government scheme, can also pay for some support at work.</p>"},
 {"id": "help", "heading": "When to get help quickly", "html":
  "<p class=\"notice\">Menopause can bring very low mood. If you are thinking about ending your life, or feel you cannot keep yourself safe, call <strong>999</strong> or go to A&amp;E. For urgent help that is not an emergency, call <strong>NHS 111</strong> and choose the mental health option. You can talk to <strong>Samaritans</strong> any time, free, on <strong>116 123</strong>.</p>"
  "<p>See a GP soon if you have bleeding after your periods have stopped for a year, very heavy bleeding, or bleeding after sex.</p>"},
 {"id": "more", "heading": "Where to find out more", "html":
  "<ul>"
  "<li><a href=\"https://www.nhs.uk/conditions/menopause/\" rel=\"noopener\">NHS: Menopause</a>: symptoms, treatments and when to see a GP.</li>"
  "<li><a href=\"https://www.autism.org.uk/advice-and-guidance/topics/physical-health/menopause\" rel=\"noopener\">National Autistic Society</a>: information on autism and physical health, including menopause.</li>"
  "<li><a href=\"https://adhduk.co.uk/\" rel=\"noopener\">ADHD UK</a>: information and support for adults with ADHD.</li>"
  "<li><a href=\"https://www.womens-health-concern.org/\" rel=\"noopener\">Women's Health Concern</a>: patient factsheets from the British Menopause Society.</li>"
  "<li><a href=\"https://www.gov.uk/access-to-work\" rel=\"noopener\">Access to Work</a>: help with costs of support at work.</li></ul>"
  "<p>Our guides on <a href=\"/families/autistic-girls-and-women/\">autistic girls and women</a>, <a href=\"/families/adhd-and-sleep/\">ADHD and sleep</a> and <a href=\"/families/executive-functioning-adhd/\">executive functioning</a> have more ideas.</p>"},
]

guide = {
 "id": GID,
 "parent": "families",
 "group": "everyday-life",
 "label": "Guide for individuals and families",
 "title": "Menopause, autism and ADHD",
 "metaTitle": "Menopause and perimenopause with autism or ADHD | ND Resources",
 "description": "A plain-language UK guide to perimenopause and menopause for autistic women and women with ADHD: why symptoms can feel stronger, what the research says, everyday tips for sleep, heat, sensory overload and brain fog, and how to get the most from your GP.",
 "lede": "Perimenopause and menopause can hit autistic women and women with ADHD especially hard. Brain fog, poor sleep and sensory overload land on top of things you already manage every day. This guide explains why, what the research says, and what can help.",
 "checked": "1 December 2026",
 "checkedNote": "Based on NHS and NICE guidance and published research on menopause in autism and ADHD, summarised in plain language. Not medical advice: talk to your GP or prescriber about your own care.",
 "go": "Read the guide",
 "summary": [
  "Perimenopause can last several years and is often when symptoms are hardest. If you are 45 or over, your GP can usually diagnose it from symptoms alone.",
  "Brain fog, poor sleep, mood changes and sensory overload overlap with autistic and ADHD traits, so the two can add up.",
  "Studies find autistic women and women with ADHD report stronger menopause symptoms. Perimenopause may start earlier with ADHD.",
  "Oestrogen affects dopamine, which may explain why ADHD symptoms can get worse. Talk to your prescriber if your medicine seems to work less well.",
  "A symptom diary, a written list of questions and asking for reasonable adjustments help you get more from GP appointments."
 ],
 "books": [],
 "booksHeading": "Books for autistic women and women with ADHD",
 "booksIntro": "Books from the shop about living as an autistic woman or a woman with ADHD, through every stage of life. Open a book to see details and buy it on Amazon UK.",
 "carousel": True,
 "bookGroups": [
  {"heading": "Women with ADHD", "note": "Guides that cover hormones, midlife and the changes that come with them.",
   "ids": ["a-radical-guide-for-women-with-adhd", "adhd-girls-to-women", "understanding-adhd-in-girls-and-women", "women-with-attention-deficit-disorder", "the-queen-of-distraction"]},
  {"heading": "Autistic women", "note": "Lived experience and research on autistic women, including later life.",
   "ids": ["spectrum-women", "camouflage-hidden-lives-of-autistic-women", "women-and-girls-on-the-autism-spectrum", "unmasking-autism", "explaining-audhd"]}
 ],
 "productGroups": [
  {"heading": "Keeping cool", "note": "For hot flushes and night sweats, at home and out and about.",
   "ids": ["silentnight-restore-cooling-pillow-pad", "jisulife-life9-portable-handheld-fan"]},
  {"heading": "Better sleep", "note": "Blocking out light and noise, and waking more gently on dark mornings.",
   "ids": ["myhalos-blackout-sleep-mask", "gravity-weighted-sleep-mask", "loop-quiet-2-ear-plugs-sleep", "musicozy-sleep-headphones-headband-bluetooth", "marpac-dohm-classic-white-noise-machine", "lumie-bodyclock-spark-100-wake-up-light"]},
  {"heading": "Comfort when sensory limits change", "note": "Soft, wire-free bras, a heat pad for aches, gentle ear plugs for busy places and unscented laundry liquid.",
   "ids": ["prettywell-seamless-wireless-comfort-bras-3-pack", "beurer-hk-comfort-heat-pad", "loop-switch-2-adjustable-ear-plugs", "ecover-zero-non-bio-laundry-liquid"]},
  {"heading": "Help with brain fog", "note": "Moving reminders out of your head: a day-and-date clock, a pill organiser and trackers for keys.",
   "ids": ["tsitsc-7-inch-digital-day-and-date-clock-with-12-reminders", "jfa-weekly-pill-organiser-7-day-am-pm", "tile-essentials-bluetooth-trackers-keys-wallet"]}
 ],
 "shopLink": {"url": "/shop/periods-menopause/", "label": "See all periods and menopause products"},
 "sections": sections,
 "sources": [
  {"title": "NHS. Menopause", "url": "https://www.nhs.uk/conditions/menopause/"},
  {"title": "NICE (2015, updated 2024). Menopause: identification and management (NG23)", "url": "https://www.nice.org.uk/guidance/ng23"},
  {"title": "NICE quality standard QS143, statement 1: Diagnosing perimenopause and menopause", "url": "https://www.nice.org.uk/guidance/qs143/chapter/Quality-statement-1-Diagnosing-perimenopause-and-menopause"},
  {"title": "Moseley, Druce and Turner-Cobb (2020). ‘When my autism broke’: a qualitative study spotlighting autistic voices on menopause. Autism, 24(6), 1423–1437", "url": "https://doi.org/10.1177/1362361319901184"},
  {"title": "Moseley, Druce and Turner-Cobb (2021). Autism research is ‘all about the blokes and the kids’: autistic women breaking the silence on menopause. British Journal of Health Psychology, 26(3), 709–726", "url": "https://doi.org/10.1111/bjhp.12477"},
  {"title": "Groenman et al. (2022). Menstruation and menopause in autistic adults: periods of importance? Autism, 26(6), 1563–1572", "url": "https://doi.org/10.1177/13623613211059721"},
  {"title": "Piper and Charlton (2025). Common and unique menopause experiences among autistic and non-autistic people: a qualitative study. Journal of Health Psychology", "url": "https://doi.org/10.1177/13591053251316500"},
  {"title": "Smári et al. (2025). Perimenopausal symptoms in women with and without ADHD: a population-based cohort study. European Psychiatry, 68(1), e133", "url": "https://doi.org/10.1192/j.eurpsy.2025.10101"},
  {"title": "Boyd et al. (2026). ADHD and the female reproductive stages: menstruation, perinatal and menopause. Archives of Women’s Mental Health, 29, 89", "url": "https://doi.org/10.1007/s00737-026-01718-x"},
  {"title": "Kooij et al. (2025). Research advances and future directions in female ADHD: the lifelong interplay of hormonal fluctuations with mood, cognition, and disease. Frontiers in Global Women’s Health, 6", "url": "https://doi.org/10.3389/fgwh.2025.1613628"},
  {"title": "National Autistic Society. Menstruation and menopause in autistic people", "url": "https://www.autism.org.uk/learn/knowledge-hub/professional-practice/menopause-menstruation"},
  {"title": "GOV.UK. Reasonable adjustments for disabled workers", "url": "https://www.gov.uk/reasonable-adjustments-for-disabled-workers"}
 ],
 "related": ["autistic-girls-and-women", "adhd-and-sleep", "executive-functioning-adhd", "masking-or-social-skills"],
 "faq": [
  {"q": "Does menopause make autism or ADHD worse?",
   "a": "It does not change whether you are autistic or have ADHD, but many people find their traits harder to manage. Studies find autistic women and women with ADHD report stronger menopause symptoms, such as brain fog, poor sleep, low mood and sensory overload."},
  {"q": "Can perimenopause start earlier with ADHD?",
   "a": "A large 2025 study from Iceland found women with ADHD had more perimenopause symptoms from their late 30s, and the authors suggest perimenopause may start earlier. More research is needed to be sure."},
  {"q": "Will HRT help my ADHD symptoms?",
   "a": "HRT treats menopause symptoms, and some women say it also helps their focus and mood. It is not an ADHD treatment, and research on this is still limited. Talk to your GP about whether HRT suits you."},
  {"q": "My ADHD medicine has stopped working as well. What should I do?",
   "a": "Do not change the dose yourself. Keep notes for a few weeks and talk to your ADHD prescriber or GP, and mention that you may be in perimenopause."},
  {"q": "Do I need a blood test to diagnose perimenopause?",
   "a": "Usually not if you are 45 or over. NICE says GPs can diagnose perimenopause and menopause from symptoms alone at that age. If you are younger, your GP may suggest tests."},
  {"q": "Could I be autistic or have ADHD if I only noticed problems at menopause?",
   "a": "Yes. Many women are diagnosed in midlife, when coping strategies stop working. If you recognise lifelong patterns, you can ask your GP about an assessment."}
 ]
}

def curly(h):
    def fix(t):
        t = re.sub(r'"([^"]*)"', "“\\1”", t)
        return t.replace("'", "’")
    return re.sub(r">([^<]*)<", lambda m: ">" + fix(m.group(1)) + "<", h)
for s in sections:
    s["html"] = curly(s["html"])

guides = [g for g in guides if g["id"] != GID]
idx = next(i for i, g in enumerate(guides) if g["id"] == "executive-functioning-adhd")
guides.insert(idx + 1, guide)

by = {g["id"]: g for g in guides}
gw = by["autistic-girls-and-women"]
for s in gw["sections"]:
    if s["id"] == "life" and GID not in s["html"]:
        s["html"] = s["html"].replace("Talk to your GP and tell them you are autistic.</li>",
            f"Talk to your GP and tell them you are autistic. Our guide to <a href=\"/families/{GID}/\">menopause, autism and ADHD</a> has more.</li>", 1)
        assert GID in s["html"]
for gid in ("autistic-girls-and-women", "adhd-and-sleep"):
    r = by[gid]["related"]
    if GID not in r:
        by[gid]["related"] = [GID] + r[:3]

pid = {p["id"] for p in products}
missing = [i for gr in guide["bookGroups"] + guide["productGroups"] for i in gr["ids"] if i not in pid]
assert not missing, missing
json.dump(guides, open(G, "w"), indent=2, ensure_ascii=False); open(G, "a").write("\n")
print("ok", len(guides))
