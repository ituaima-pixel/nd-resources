"""Adds the family guide on autistic girls and women (new /families/ heading "Autism", group "autism"),
its new books, and links from related guides. Rerunning replaces the guide and the books.
Run: python3 scripts/guides/girls_women.py scripts/guides/girls-women-animation.html"""
import json, re, sys
G = "site/guides.json"; P = "site/products.json"
guides = json.load(open(G)); products = json.load(open(P))
ANIM = open(sys.argv[1]).read().strip()

def fig(name, alt, cap):
    return f'<figure class="illus"><img src="/images/illustrations/{name}.svg" alt="{alt}" width="480" height="300" loading="lazy"><figcaption>{cap}</figcaption></figure>'

VID_LINES = [l["text"] for sc in json.load(open("scripts/girls-women-video/script.json")) for l in sc["lines"]]
VIDEO = ('<div class="comm-video"><div class="vid-wrap"><video controls preload="metadata" playsinline poster="/media/autistic-girls-and-women-poster.jpg" width="1280" height="720" aria-describedby="gw-vid-desc">'
  '<source src="/media/autistic-girls-and-women.mp4" type="video/mp4"><track kind="captions" src="/media/autistic-girls-and-women.en.vtt" srclang="en-GB" label="English" default></video>'
  '<p id="gw-vid-desc" class="sr-only">Simple drawings of a girl at school, at home and growing up, with a calm British voiceover and subtitles.</p>'
  '<div class="vid-tools"><button type="button" data-vid="play">Play</button><button type="button" data-vid="restart">Start again</button><button type="button" data-vid="cc" aria-pressed="true">Subtitles on</button></div></div>'
  '<details class="transcript"><summary>Read the transcript</summary><ol>' + "".join(f"<li>{x}</li>" for x in VID_LINES) + '</ol></details></div>')

sections = [
 {"id": "intro", "heading": "Autistic girls and women", "html":
  "<p>There has been increasing recognition of autistic girls over the last decade, debunking the myth that there are more autistic boys than girls. Here is a collection of resources that specifically address the needs of autistic girls and women.</p>"
  "<p>On this page you will find a short narrated video, an explanation of why girls are so often missed, how autism can look different in girls and women, what changes through puberty, adulthood and menopause, and books, organisations and next steps chosen for girls, women, parents and professionals.</p>"
  "<p class=\"muted\">We say girls and women because that is how most research is written. Much of this page also applies to non-binary and gender-diverse autistic people, who are more likely to be autistic than the general population.</p>"},
 {"id": "video", "heading": "Watch: autistic girls and women, often missed (about 1¼ minutes)", "html":
  "<p>A calm, short film with a British voiceover. Subtitles are on. Nothing flashes, and you can pause or start again at any time.</p>" + VIDEO},
 {"id": "missed", "heading": "Why were so many girls missed?", "html":
  "<p>For decades, autism was described mainly from studies of boys, so the checklists, questionnaires and the picture in most people's heads were based on how autism often looks in boys. Girls who did not fit that picture were often not referred at all.</p>"
  "<p>The numbers are changing quickly:</p><ul>"
  "<li>A large review of studies by <strong>Loomes, Hull and Mandy (2017)</strong> found that when researchers actively looked for autism in whole populations, the ratio was about <strong>3 boys to 1 girl</strong>, not the 4 or more to 1 that was usually quoted. They concluded that girls are more likely to be overlooked.</li>"
  "<li>A UK study of GP records by <strong>Russell and colleagues (2022)</strong> found autism diagnoses rose by 787% between 1998 and 2018, with the biggest rises in girls and adults.</li>"
  "<li>A 2023 study of English GP records by <strong>O'Nions and colleagues</strong> estimated that the real number of autistic people in England may be about twice as high as the number diagnosed, with most of the undiagnosed people being adults.</li></ul>"
  "<p>Diagnosed numbers still show more boys than girls. What research shows is that a large part of that gap comes from girls being <strong>missed or diagnosed late</strong>, and the true gap is much smaller than people believed. Some researchers think it may be close to even. That question is not settled yet.</p>"
  + fig("girls-women-missed", "Two rows of simple figures. The top row shows boys, all coloured in as diagnosed. The bottom row shows girls: a few are highlighted as diagnosed, and many more are drawn in faint dotted outline with the label missed or diagnosed late.", "Many autistic girls are there, but not yet seen.") +
  "<h3>Common reasons girls are overlooked</h3><ul>"
  "<li><strong>Masking (camouflaging).</strong> Many girls watch and copy others, rehearse conversations and hide their differences to fit in. See our guide to <a href=\"/families/masking-or-social-skills/\">masking or learning social skills</a>.</li>"
  "<li><strong>Quiet distress.</strong> Girls are more likely to turn distress inwards, as anxiety, low mood or not eating, rather than in ways that disrupt a classroom.</li>"
  "<li><strong>Interests that seem typical.</strong> A passion for animals, books, a band or a TV series may not be noticed, even when it is intense.</li>"
  "<li><strong>Social motivation.</strong> Many autistic girls want friends and may have one close friend, so the old idea of an autistic child who prefers to be alone does not fit.</li>"
  "<li><strong>Expectations.</strong> Teachers, doctors and families may simply not think of autism when they see a girl.</li></ul>"},
 {"id": "looks", "heading": "How autism can look in girls", "html":
  "<p>Autism is the same condition whatever your gender. But researchers describe a <strong>female autism presentation</strong> that is easier to miss. Not every girl fits it, and some boys do too. These are patterns to notice, not a checklist.</p>"
  "<div class=\"table-wrap\" tabindex=\"0\" role=\"region\" aria-label=\"How autism is often described compared with how it can look in girls\"><table class=\"fit\"><thead><tr><th scope=\"col\"></th><th scope=\"col\">The picture many people expect</th><th scope=\"col\">How it can look in girls</th></tr></thead><tbody>"
  "<tr><th scope=\"row\">Friendships</th><td>Plays alone, shows little interest in others</td><td>Wants friends, often has one intense friendship, finds groups and changing friendships confusing</td></tr>"
  "<tr><th scope=\"row\">Social behaviour</th><td>Social differences are easy to see</td><td>Watches and copies others, uses rehearsed scripts, seems shy or very polite</td></tr>"
  "<tr><th scope=\"row\">Interests</th><td>Unusual topics such as trains or timetables</td><td>Topics that seem ordinary, such as animals, books, a celebrity or fantasy worlds, but very intense</td></tr>"
  "<tr><th scope=\"row\">Distress</th><td>Outbursts that others can see</td><td>Holds it in at school, then meltdowns or shutdowns at home, or quiet withdrawal</td></tr>"
  "<tr><th scope=\"row\">Imagination</th><td>Little pretend play</td><td>Rich pretend play, often acting out stories or scenes in a set way</td></tr>"
  "<tr><th scope=\"row\">At school</th><td>Seen as disruptive</td><td>Seen as quiet, well behaved and doing fine, sometimes a perfectionist</td></tr></tbody></table></div>"
  "<h3>Animation: on the playground</h3>"
  "<p>In a 2017 playground study, <strong>Michelle Dean and colleagues</strong> found that autistic boys often played alone, where adults could see it. Autistic girls tended to stay close to groups and move in and out of them, so they looked included even when they were not really part of the game. This animation shows that difference.</p>" + ANIM +
  "<h3>Signs parents often notice</h3><ul class=\"checklist\">"
  "<li><span>School says she is fine, but she is exhausted, upset or explosive at home.</span></li>"
  "<li><span>She copies a friend's style, voice or interests very closely, and is lost when that friend moves on.</span></li>"
  "<li><span>Strong reactions to noise, clothes, labels, smells or food textures.</span></li>"
  "<li><span>She replays conversations, worries a lot about getting things wrong, or needs to know exactly what will happen.</span></li>"
  "<li><span>Friendship problems that keep happening, or being left out without understanding why.</span></li>"
  "<li><span>Anxiety, not wanting to go to school, or not eating, that does not fully make sense on its own.</span></li></ul>"},
 {"id": "school-home", "heading": "Holding it together at school, letting it out at home", "html":
  "<p>Many parents of autistic girls hear the same words from school: <em>\"She's absolutely fine here.\"</em> Then she comes home and falls apart. This is not bad behaviour, and it is not bad parenting. It is often the cost of masking all day, released in the place where she feels safest.</p>"
  + fig("girls-women-two-places", "On the left, at school, a girl sits upright and smiles with a full rucksack, while her energy battery slowly drains. On the right, at home, the same girl is curled under a blanket with an empty battery and a parent sitting nearby.", "The girl who seems fine at school may have nothing left by home time.") +
  "<ul><li><strong>Share what you see.</strong> Keep short notes or a diary of after-school collapses, and share them with school and with any assessor.</li>"
  "<li><strong>Plan recovery time.</strong> A quiet, low-demand hour after school can help. Our <a href=\"/families/meltdowns-and-neurodivergence/\">meltdowns guide</a> and <a href=\"/families/meltdown-warning-signs/\">warning signs guide</a> have more ideas.</li>"
  "<li><strong>Ask school to look again.</strong> Ask the SENCo about quiet spaces, a trusted adult, help at unstructured times such as break and lunch, and support with group work.</li></ul>"},
 {"id": "misdiagnosis", "heading": "Missed, or mistaken for something else", "html":
  "<p>Many autistic girls and women are first given other explanations. Some of these may be true as well, since anxiety and depression are common alongside autism. The problem is when autism underneath is never considered.</p><ul>"
  "<li><strong>Anxiety and depression.</strong> Very common in autistic girls and women, often linked with masking, social exhaustion and sensory overload.</li>"
  "<li><strong>Eating difficulties.</strong> A review by <strong>Westwood and Tchanturia (2017)</strong> found that around 1 in 5 people with anorexia showed high levels of autistic traits. Sensory food differences and ARFID are also common. If your daughter has an eating disorder, it is worth asking whether autism has been considered. <a href=\"https://www.beateatingdisorders.org.uk/\">Beat</a> is the UK eating disorder charity.</li>"
  "<li><strong>Personality disorder.</strong> Some women are diagnosed with emotionally unstable (borderline) personality disorder before autism is recognised. The two can look alike on the surface, so a careful history matters.</li>"
  "<li><strong>Shyness or selective mutism.</strong> A girl who goes quiet in some places may be overwhelmed rather than shy.</li>"
  "<li><strong>School avoidance.</strong> Distress about school is sometimes the first sign that a girl has been struggling for years.</li></ul>"
  "<p>Many autistic girls also have ADHD, which can also be missed. Our <a href=\"/families/inattentive-adhd/\">inattentive ADHD guide</a> explains how ADHD often looks in girls.</p>"},
 {"id": "kids", "heading": "For girls: is my brain wired differently?", "html":
  "<div class=\"kid-zone\"><p class=\"kid-intro\">This part is for you. You can read it on your own, or with a grown-up.</p>"
  "<p>Some girls feel different from other people, but can't quite say why. Maybe you have to work hard to understand friendships. Maybe noise, labels in clothes or busy places feel too much. Maybe you love one thing so much that you could talk about it all day.</p>"
  "<p>Some of those girls are <strong>autistic</strong>. Being autistic means your brain notices, feels and thinks about the world in its own way. It is not something wrong with you, and you are not the only one. Lots of autistic girls grow up to be scientists, writers, artists, vets, teachers and anything else they choose.</p>"
  "<h3>Things that might help</h3><ul>"
  "<li>You don't have to copy everyone to be liked. The right friends like the real you.</li>"
  "<li>It is okay to need quiet time after school. That is your battery recharging.</li>"
  "<li>Tell a grown-up you trust if school, friendships or your body feel too much.</li>"
  "<li>Read stories about autistic girls, like the books below. Many girls say it feels like someone finally gets it.</li>"
  "<li>If you feel sad or worried a lot, you can talk to <strong>Childline free on 0800 1111</strong>.</li></ul></div>"},
 {"id": "life", "heading": "Puberty, periods, relationships and menopause", "html":
  "<p>Hormone changes and life stages can affect autistic girls and women in particular ways. Not much research has been done, but what there is matches what many women describe.</p>"
  + fig("girls-women-life-stages", "A path with four stops. Childhood: a girl with a book. Puberty and periods: a calendar and a calm kit bag. Adulthood: work, relationships and sometimes parenthood. Menopause: an older woman with a cup of tea. Each stop has a short note about sensory and emotional changes.", "Each life stage can bring new sensory and emotional challenges, and new chances to get the right support.") +
  "<h3>Puberty and periods</h3><ul>"
  "<li>In a UK study by <strong>Robyn Steward and colleagues (2018)</strong>, autistic people said periods made sensory sensitivities, emotions and meltdowns harder to manage.</li>"
  "<li>Prepare early, with clear, step-by-step information and pictures. Practise with pads or period pants before the first period.</li>"
  "<li>Think about sensory comfort: soft period pants, unscented products and a small kit for school.</li>"
  "<li>Track how the cycle affects mood, energy and overload. If symptoms are severe, ask the GP about premenstrual dysphoric disorder (PMDD).</li></ul>"
  "<h3>Friendships, relationships and staying safe</h3>"
  "<p>Some studies suggest autistic girls and women are more likely to experience bullying, coercive relationships and sexual violence. A 2022 study by <strong>Cazalis and colleagues</strong> reported very high rates among autistic women. Clear, direct teaching helps:</p><ul>"
  "<li>Talk openly about consent, body autonomy and what healthy friendships and relationships look like.</li>"
  "<li>Practise saying no, and make it clear that \"no\" is always allowed, even with people you like.</li>"
  "<li>Explain unwritten rules plainly, including online. Many autistic girls take people at their word.</li></ul>"
  "<h3>Adulthood, motherhood and menopause</h3><ul>"
  "<li><strong>Late diagnosis.</strong> Many women are diagnosed in their 30s, 40s or later, often after their child is diagnosed, or after burnout. It can bring relief, grief and a new understanding of the past.</li>"
  "<li><strong>Work.</strong> Under the Equality Act 2010, employers must make reasonable adjustments, such as a quieter workspace, written instructions or flexible breaks.</li>"
  "<li><strong>Parenthood.</strong> Pregnancy, birth and early parenting can be a sensory and social challenge. You can ask your midwife or health visitor for adjustments, such as written information or a quiet room.</li>"
  "<li><strong>Menopause.</strong> In a 2020 study, <strong>Rachel Moseley and colleagues</strong> found autistic women described menopause making sensory sensitivities, meltdowns and exhaustion worse, and felt there was little information. Talk to your GP and tell them you are autistic.</li></ul>"},
 {"id": "assessment", "heading": "Getting an assessment in the UK", "html":
  "<p>If you think your daughter, or you, may be autistic, start with your GP, or for children the school SENCo or health visitor. In England, you may be able to use <strong>Right to Choose</strong> to pick an NHS-funded provider. Our guides to <a href=\"/families/waiting-for-an-assessment/\">waiting for an assessment</a> and <a href=\"/families/private-autism-assessment/\">private autism assessments</a> explain the routes.</p><ol class=\"steps\">"
  "<li><span>Write down examples from home, school and childhood, especially what happens after school or after social events.</span></li>"
  "<li><span>Say clearly that you think she may be masking, and that school may not see her difficulties.</span></li>"
  "<li><span>Mention anxiety, eating difficulties, sensory differences and friendship problems, even if they already have another label.</span></li>"
  "<li><span>Ask whether the service has experience of assessing girls and women.</span></li>"
  "<li><span>Ask for support while you wait. You do not need a diagnosis to get help at school.</span></li></ol>"
  "<p>Clinicians can find more in our guide to <a href=\"/professionals/screening-tools/\">autism and ADHD screening tools</a>, which covers why women who mask may score low on questionnaires.</p>"},
 {"id": "support", "heading": "UK organisations for autistic girls and women", "html":
  "<ul><li><a href=\"https://www.autism.org.uk/advice-and-guidance/topics/identity/autistic-women-and-girls\">National Autistic Society: autistic women and girls</a>. Information and stories.</li>"
  "<li><a href=\"https://autisticgirlsnetwork.org/\">Autistic Girls Network</a>. A UK charity for autistic girls and their families, with school resources.</li>"
  "<li><a href=\"https://www.autismcentral.org.uk/guidance/diagnosis-women-and-girls\">Autism Central: diagnosis for women and girls</a>. NHS England-funded guidance for families and carers.</li>"
  "<li><a href=\"https://www.beateatingdisorders.org.uk/\">Beat</a>. Support for eating disorders.</li>"
  "<li>Our free <a href=\"/community/\">community forum</a>, with a space for late diagnosis and a separate area for parents and carers.</li></ul>"
  "<p class=\"notice\">If you or someone else is in danger right now, call 999. For urgent medical advice call NHS 111. Anyone can call Samaritans free on 116 123, any time. You can text SHOUT to 85258. Children and young people can talk to Childline free on 0800 1111.</p>"},
]

guide = {
 "id": "autistic-girls-and-women",
 "parent": "families",
 "group": "autism",
 "label": "Guide for individuals and families",
 "title": "Autistic girls and women: resources and support",
 "metaTitle": "Autistic girls and women: signs, support and books | ND Resources",
 "description": "A UK guide and collection of resources on autistic girls and women: why girls are missed, how autism can look different, masking, puberty, periods and menopause, getting an assessment, and books for girls, women, parents and professionals. With a narrated video.",
 "lede": "There has been increasing recognition of autistic girls over the last decade, debunking the myth that there are more autistic boys than girls. Here is a collection of resources that specifically address the needs of autistic girls and women.",
 "checked": "1 December 2026",
 "checkedNote": "Based on published research on autism in girls and women and UK guidance, summarised in plain language. Not medical advice.",
 "go": "Read the guide",
 "summary": [
  "Autistic girls and women have been missed for decades, because autism was mostly described from studies of boys.",
  "When researchers look for autism across whole populations, the gap between boys and girls is much smaller than diagnosis numbers suggest.",
  "Many autistic girls mask: they watch, copy and hold it together at school, then let it out at home.",
  "Autism in girls is often mistaken for anxiety, shyness, eating difficulties or a personality disorder.",
  "Puberty, periods, pregnancy and menopause can bring extra sensory and emotional challenges.",
  "Books, UK organisations and assessment tips for girls, women, parents and professionals are below."
 ],
 "books": [],
 "booksHeading": "Books for and about autistic girls and women",
 "booksIntro": "Our collection of books that speak to autistic girls and women, from children's stories to memoirs and professional guides. Open a book to see details and buy it on Amazon UK.",
 "carousel": True,
 "bookGroups": [
  {"heading": "For girls: stories and guides", "note": "Novels and guides with autistic girls at the centre, for ages 9 and up.",
   "ids": ["a-kind-of-spark", "can-you-see-me", "a-different-sort-of-normal", "m-is-for-autism", "the-spectrum-girls-survival-guide", "the-autism-friendly-guide-to-periods"]},
  {"heading": "For women: memoirs and understanding yourself", "note": "Written by autistic women, many diagnosed as adults.",
   "ids": ["camouflage-hidden-lives-of-autistic-women", "strong-female-character", "odd-girl-out", "girl-unmasked", "spectrum-women", "unmasking-autism", "taking-off-the-mask"]},
  {"heading": "For parents and carers", "note": "Understanding and supporting an autistic daughter.",
   "ids": ["sincerely-your-autistic-child", "women-and-girls-on-the-autism-spectrum", "understanding-girls-with-adhd"]},
  {"heading": "For professionals", "note": "Research, education and mental health for clinicians and teachers.",
   "ids": ["girls-and-autism", "women-and-girls-on-the-autism-spectrum", "a-guide-to-mental-health-issues-in-girls-and-young-women-on-", "understanding-adhd-in-girls-and-women"]}
 ],
 "productGroups": [],
 "shopLink": {"url": "/shop/adults/", "label": "See all books for adults"},
 "sections": sections,
 "sources": [
  {"title": "Loomes, Hull and Mandy (2017). What is the male-to-female ratio in autism spectrum disorder? A systematic review and meta-analysis. Journal of the American Academy of Child and Adolescent Psychiatry, 56(6), 466–474", "url": "https://doi.org/10.1016/j.jaac.2017.03.013"},
  {"title": "Russell et al. (2022). Time trends in autism diagnosis over 20 years: a UK population-based cohort study. Journal of Child Psychology and Psychiatry, 63(6), 674–682", "url": "https://doi.org/10.1111/jcpp.13505"},
  {"title": "O'Nions et al. (2023). Autism in England: assessing underdiagnosis in a population-based cohort study of prospectively collected primary care data. The Lancet Regional Health – Europe, 29, 100626", "url": "https://doi.org/10.1016/j.lanepe.2023.100626"},
  {"title": "Dean, Harwood and Kasari (2017). The art of camouflage: gender differences in the social behaviors of girls and boys with autism spectrum disorder. Autism, 21(6), 678–689", "url": "https://doi.org/10.1177/1362361316671845"},
  {"title": "Hull, Petrides and Mandy (2020). The female autism phenotype and camouflaging: a narrative review. Review Journal of Autism and Developmental Disorders, 7, 306–317", "url": "https://doi.org/10.1007/s40489-020-00197-9"},
  {"title": "Bargiela, Steward and Mandy (2016). The experiences of late-diagnosed women with autism spectrum conditions: an investigation of the female autism phenotype. Journal of Autism and Developmental Disorders, 46, 3281–3294", "url": "https://doi.org/10.1007/s10803-016-2872-8"},
  {"title": "Leedham et al. (2020). ‘I was exhausted trying to figure it out’: the experiences of females receiving an autism diagnosis in middle to late adulthood. Autism, 24(1), 135–146", "url": "https://doi.org/10.1177/1362361319853442"},
  {"title": "Westwood and Tchanturia (2017). Autism spectrum disorder in anorexia nervosa: an updated literature review. Current Psychiatry Reports, 19, 41", "url": "https://doi.org/10.1007/s11920-017-0791-9"},
  {"title": "Steward et al. (2018). ‘Life is much more difficult to manage during periods’: autistic experiences of menstruation. Journal of Autism and Developmental Disorders, 48, 4287–4292", "url": "https://doi.org/10.1007/s10803-018-3664-0"},
  {"title": "Moseley, Druce and Turner-Cobb (2020). ‘When my autism broke’: a qualitative study spotlighting autistic voices on menopause. Autism, 24(6), 1423–1437", "url": "https://doi.org/10.1177/1362361319901184"},
  {"title": "Cazalis et al. (2022). Evidence that nine autistic women out of ten have been victims of sexual violence. Frontiers in Behavioral Neuroscience, 16, 852203", "url": "https://doi.org/10.3389/fnbeh.2022.852203"},
  {"title": "Warrier et al. (2020). Elevated rates of autism, other neurodevelopmental and psychiatric diagnoses, and autistic traits in transgender and gender-diverse individuals. Nature Communications, 11, 3959", "url": "https://doi.org/10.1038/s41467-020-17794-1"},
  {"title": "National Autistic Society. Autistic women and girls", "url": "https://www.autism.org.uk/advice-and-guidance/topics/identity/autistic-women-and-girls"},
  {"title": "GOV.UK. Reasonable adjustments for disabled workers", "url": "https://www.gov.uk/reasonable-adjustments-for-disabled-workers"}
 ],
 "related": ["masking-or-social-skills", "waiting-for-an-assessment", "meltdowns-and-neurodivergence", "inattentive-adhd"],
 "faq": [
  {"q": "Are there really fewer autistic girls than boys?",
   "a": "More boys are diagnosed, but research shows many autistic girls are missed or diagnosed late. When researchers look across whole populations, the gap is much smaller than diagnosis numbers suggest, and some think it may be close to even."},
  {"q": "Why is autism missed in girls?",
   "a": "Autism was mostly described from studies of boys. Many girls mask their differences, turn distress inwards as anxiety or low mood, and have interests that seem typical, so teachers and doctors may not think of autism."},
  {"q": "What are the signs of autism in girls?",
   "a": "Common signs include copying others to fit in, one intense friendship, finding groups confusing, sensory sensitivities, intense interests, holding it together at school and falling apart at home, and anxiety or eating difficulties."},
  {"q": "Can autism be diagnosed in adult women?",
   "a": "Yes. Many women are diagnosed in their 30s, 40s or later. Speak to your GP about an adult autism assessment, and mention masking and your childhood history."},
  {"q": "Does menopause affect autistic women differently?",
   "a": "Autistic women in research describe menopause making sensory sensitivities, meltdowns and exhaustion worse. Tell your GP you are autistic so they can adjust how they support you."}
 ]
}

def isbn10(i13):
    core = i13[3:12]; s = sum((10 - k) * int(c) for k, c in enumerate(core)); c = (11 - s % 11) % 11
    return core + ("X" if c == 10 else str(c))

def book(id, title, subtitle, author, publisher, edition, aud, best, colour, summary, isbn):
    return {"id": id, "kind": "book", "title": title, "subtitle": subtitle, "author": author, "publisher": publisher, "edition": edition,
            "type": "Book", "format": "Printed book, sold by Amazon UK", "audience": aud, "topic": "Autism in girls and women", "bestFor": best,
            "tags": ["Autism", "Women and girls"], "coverColor": colour, "summary": summary, "isbn": isbn,
            "buy": [{"retailer": "amazon", "url": f"https://www.amazon.co.uk/dp/{isbn10(isbn)}?tag=ndresources-21"}],
            "previews": [], "coverUrls": [f"https://images.thenile.io/r1000/{isbn}.jpg"]}

new_books = [
 book("a-kind-of-spark", "A Kind of Spark", "", "Elle McNicoll", "Knights Of", "2020", ["children", "parents"], "Children aged 9 to 12", "teal", "Award-winning novel by an autistic author about Addie, an autistic girl in a Scottish village who campaigns for a memorial to the local women once accused of witchcraft.", "9781913311056"),
 book("can-you-see-me", "Can You See Me?", "", "Libby Scott, Rebecca Westcott", "Scholastic", "2019", ["children", "parents"], "Children aged 9 to 12", "mustard", "Novel about Tally, an autistic girl starting secondary school and trying to fit in, with real diary entries by autistic co-author Libby Scott.", "9781407195674"),
 book("a-different-sort-of-normal", "A Different Sort of Normal", "", "Abigail Balfe", "Puffin", "2021", ["children", "parents"], "Children aged 9 and up", "ochre", "Illustrated, funny and honest memoir of growing up as an undiagnosed autistic girl.", "9780241508794"),
 book("m-is-for-autism", "M is for Autism", "", "The Students of Limpsfield Grange School, Vicky Martin", "Jessica Kingsley Publishers", "2015", ["children", "parents"], "Girls aged 11 and up", "brown", "Novel written by autistic girls at a UK school about M, a teenage girl who feels different and gets a late diagnosis.", "9781849056847"),
 book("the-spectrum-girls-survival-guide", "The Spectrum Girl's Survival Guide", "How to Grow Up Awesome and Autistic", "Siena Castellon", "Jessica Kingsley Publishers", "2020", ["children", "parents"], "Teenage girls aged 12 and up", "teal", "Practical, upbeat guide by a young autistic campaigner on school, friendships, bullying, periods, social media and being yourself.", "9781787751835"),
 book("the-autism-friendly-guide-to-periods", "The Autism-Friendly Guide to Periods", "", "Robyn Steward", "Jessica Kingsley Publishers", "2019", ["children", "parents"], "Girls aged 9 and up and their parents", "mustard", "Clear, step-by-step guide to periods with photos and sensory tips, written by an autistic author.", "9781785923241"),
 book("camouflage-hidden-lives-of-autistic-women", "Camouflage", "The Hidden Lives of Autistic Women", "Sarah Bargiela, illustrated by Sophie Standing", "Jessica Kingsley Publishers", "2019", ["adults"], "Women wondering if they are autistic", "ochre", "Short illustrated book showing how autistic women camouflage and why they are missed, based on the author's UK research.", "9781785925665"),
 book("spectrum-women", "Spectrum Women", "Walking to the Beat of Autism", "Barb Cook, Michelle Garnett (eds)", "Jessica Kingsley Publishers", "2018", ["adults"], "Autistic women and girls' families", "teal", "Autistic women share their experience and advice on identity, relationships, motherhood, health and work.", "9781785924347"),
 book("odd-girl-out", "Odd Girl Out", "An Autistic Woman in a Neurotypical World", "Laura James", "Bluebird", "2017", ["adults"], "Women diagnosed as adults", "brown", "UK journalist's memoir of being diagnosed autistic in her mid-forties, and rethinking her life, work and family.", "9781509843824"),
 book("strong-female-character", "Strong Female Character", "", "Fern Brady", "Brazen", "2023", ["adults"], "Adults", "mustard", "Bestselling memoir by the Scottish comedian about growing up undiagnosed, being misunderstood, and being diagnosed autistic at 30.", "9781914240478"),
 book("sincerely-your-autistic-child", "Sincerely, Your Autistic Child", "What People on the Autism Spectrum Wish Their Parents Knew About Growing Up, Acceptance, and Identity", "Autistic Women and Nonbinary Network (eds Emily Paige Ballou, Sharon daVanport, Morénike Giwa Onaiwu)", "Beacon Press", "2021", ["parents"], "Parents of autistic daughters", "ochre", "Autistic women and non-binary writers tell parents what helped and what hurt as they grew up.", "9780807025680"),
 book("girls-and-autism", "Girls and Autism", "Educational, Family and Personal Perspectives", "Barry Carpenter, Francesca Happé, Jo Egerton (eds)", "Routledge", "2019", ["professionals", "parents"], "Teachers, SENCos and clinicians", "brown", "UK experts, parents and autistic girls on recognition, education, mental health and support.", "9780815377269"),
]

def curly(h):
    def fix(t):
        t = re.sub(r'"([^"]*)"', "“\\1”", t)
        return t.replace("'", "’")
    return re.sub(r">([^<]*)<", lambda m: ">" + fix(m.group(1)) + "<", h)
for s in sections:  # curly quotes in prose only; the animation and video markup are kept as they are
    h = s["html"].replace(ANIM, "@@ANIM@@").replace(VIDEO, "@@VIDEO@@")
    s["html"] = curly(h).replace("@@ANIM@@", ANIM).replace("@@VIDEO@@", VIDEO)

for b in new_books:
    products = [p for p in products if p["id"] != b["id"]] + [b]
guides = [g for g in guides if g["id"] != guide["id"]]
idx = next(i for i, g in enumerate(guides) if g["id"] == "adhd-and-sleep")
guides.insert(idx + 1, guide)

# Links from related guides
by = {g["id"]: g for g in guides}
LINK = '<a href="/families/autistic-girls-and-women/">autistic girls and women</a>'
for gid, sec, old, new in [
  ("masking-or-social-skills", "cat-q", "especially in girls and women.", f"especially in girls and women. See our guide to {LINK}."),
  ("screening-tools", "women", "Offer support after diagnosis. The women in the study described needing time and help to adjust.</li></ul>",
   f"Offer support after diagnosis. The women in the study described needing time and help to adjust.</li></ul><p>Families and women themselves can read our plain-language guide to {LINK}, with books and UK organisations.</p>"),
]:
    for s in by[gid]["sections"]:
        if s["id"] == sec and "autistic-girls-and-women" not in s["html"]:
            assert old in s["html"], (gid, old)
            s["html"] = s["html"].replace(old, new, 1)
r = by["masking-or-social-skills"]["related"]
if "autistic-girls-and-women" not in r:
    by["masking-or-social-skills"]["related"] = ["autistic-girls-and-women"] + r[:3]

pid = {p["id"] for p in products}
missing = [i for gr in guide["bookGroups"] for i in gr["ids"] if i not in pid]
assert not missing, missing
json.dump(guides, open(G, "w"), indent=2, ensure_ascii=False); open(G, "a").write("\n")
json.dump(products, open(P, "w"), indent=2, ensure_ascii=False); open(P, "a").write("\n")
print("ok", len(guides), len(products))
