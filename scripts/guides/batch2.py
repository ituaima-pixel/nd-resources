"""Adds the second batch of guides from the most-searched topics list (3 Dec 2026):
Christmas and school holidays, AuDHD, burnout, benefits (new /families/ group
"money"), and early signs of autism in young children. Rerunning replaces them.
Illustrations: python3 scripts/guides/batch2_svgs.py
Run: python3 scripts/guides/batch2.py"""
import json, re
G = "site/guides.json"; P = "site/products.json"
guides = json.load(open(G)); products = json.load(open(P))

def fig(name, alt, cap):
    return f'<figure class="illus"><img src="/images/illustrations/{name}.svg" alt="{alt}" width="480" height="300" loading="lazy"><figcaption>{cap}</figcaption></figure>'

CHECKED = "3 December 2026"
CRISIS = ("<p class=\"notice\">If you or someone you care for is in crisis or at risk of harm, call <strong>999</strong> or go to A&amp;E. "
          "For urgent mental health help that is not an emergency, call <strong>NHS 111</strong> and choose the mental health option. "
          "<strong>Samaritans</strong> are free to call any time on <strong>116 123</strong>, and young people can text <strong>SHOUT</strong> to <strong>85258</strong>.</p>")

# ---------------------------------------------------------------- Christmas
xmas_sections = [
 {"id": "why", "heading": "Why the holidays can be hard", "html":
  "<p>Christmas and school holidays are meant to be fun, but for many autistic and ADHD children and adults they bring a lot at once:</p><ul>"
  "<li><strong>No routine</strong>: school, work and usual mealtimes and bedtimes disappear.</li>"
  "<li><strong>Sensory overload</strong>: flashing lights, music, crackers, crowded shops, new smells and scratchy party clothes.</li>"
  "<li><strong>People</strong>: visitors, relatives who don't understand, and pressure to be sociable, hug or say thank you in the right way.</li>"
  "<li><strong>Surprises</strong>: wrapped presents, unknown plans and changes at short notice.</li>"
  "<li><strong>Food</strong>: unfamiliar meals, and comments about what someone does or doesn't eat.</li></ul>"
  "<p>None of this means you can't have a lovely time. It just helps to plan for it.</p>"},
 {"id": "plan", "heading": "Plan ahead, together", "html":
  fig("christmas-day-plan", "A visual timetable for Christmas Day: stockings at 9, quiet time at 10:30, lunch at 1 with safe foods allowed, a walk at 3 and a film at 5. A quiet room is open all day with ear defenders, a blanket and a tablet.", "A simple visual plan for the day, with breaks built in.") +
  "<ul class=\"checklist\">"
  "<li><span><strong>Use a calendar or countdown</strong> that shows what is happening each day, including the boring days. Mark when school starts again.</span></li>"
  "<li><span><strong>Make a plan for the big days</strong>, with times, who is coming and how long they will stay. Pictures help younger children.</span></li>"
  "<li><span><strong>Build in breaks.</strong> Plan quiet time after each busy part of the day.</span></li>"
  "<li><span><strong>Keep some routines</strong>, such as wake-up time, bedtime and favourite meals, even when everything else changes.</span></li>"
  "<li><span><strong>Put up decorations gradually</strong>, and let your child help choose where things go. Avoid flashing lights if they bother anyone.</span></li></ul>"},
 {"id": "day", "heading": "On the day", "html":
  "<ul><li><strong>A quiet room</strong>: somewhere anyone can go, with no questions asked, with ear defenders, a blanket, a tablet or favourite things.</li>"
  "<li><strong>Presents</strong>: open a few at a time, over the day or even over several days. Some children prefer presents unwrapped, in see-through paper, or with a photo of what's inside. It's fine to ask for a list of what they'd like.</li>"
  "<li><strong>Food</strong>: let your child eat their safe foods. Christmas dinner doesn't have to be the same for everyone. Ask relatives not to comment.</li>"
  "<li><strong>Clothes</strong>: comfortable clothes or pyjamas are fine. Skip the scratchy party outfit and paper hats if they cause distress.</li>"
  "<li><strong>Noise</strong>: crackers, music and lots of voices can be too much. Ear defenders or loop-style ear plugs can help.</li>"
  "<li><strong>Thank yous and hugs</strong>: let your child say thank you in their own way, such as a wave, a drawing or a message later. Nobody should be made to hug.</li></ul>"},
 {"id": "visits", "heading": "Visiting family and having guests", "html":
  "<ul><li>Tell relatives ahead of time what helps, for example by message. Some families share a short note, such as &quot;Please don't ask Sam lots of questions. He'll come and chat when he's ready.&quot;</li>"
  "<li>Show photos of the house and the people before you visit.</li>"
  "<li>Agree a signal for &quot;I need a break&quot; and a plan to leave early if needed. Take your own car if you can.</li>"
  "<li>Pack a bag: snacks, ear defenders, a fidget, a tablet and charger, and a change of clothes.</li>"
  "<li>Ask if there's a quiet room you can use.</li></ul>"},
 {"id": "energy", "heading": "Watch the energy levels", "html":
  fig("christmas-energy-battery", "Six batteries from 23 to 28 December. Energy drops on busy days with visitors and the big day, and recharges on rest days.", "Busy days drain energy fast. Quiet days let it recover.") +
  "<p>Many families notice meltdowns or shutdowns a day or two after a big event, once the excitement is over. This is normal. Plan a quiet day after every busy one. Our guides on <a href=\"/families/meltdown-warning-signs/\">meltdown warning signs</a> and <a href=\"/families/meltdowns-and-neurodivergence/\">meltdowns</a> explain how to spot the build-up and help.</p>"},
 {"id": "adults", "heading": "If you are an autistic or ADHD adult", "html":
  "<p>The holidays can be hard for adults too: family gatherings, hosting, shopping, and remembering everything. It's OK to:</p><ul>"
  "<li>arrive later, leave earlier or skip events</li><li>take breaks outside or in another room</li><li>do your shopping online and early, with reminders on your phone</li>"
  "<li>keep a simple list of who you're buying for, with a budget</li><li>spend the day in a way that suits you</li></ul>"
  "<p>If the holidays bring up difficult feelings, our <a href=\"/community/\">community forum</a> is open over Christmas.</p>"},
 {"id": "after", "heading": "Back to school", "html":
  "<p>Going back after a long break is a big change. Count down the days, look at photos of school and the teacher, start moving bedtime back a few days before, and ask the school for a gentle start if your child finds returning hard. Our guide on <a href=\"/families/school-distress/\">school distress</a> has more.</p>"
  + CRISIS},
]
xmas = {
 "id": "christmas-and-holidays", "parent": "families", "group": "everyday-life",
 "label": "Guide for individuals and families",
 "title": "Christmas and school holidays with autism and ADHD",
 "metaTitle": "Autism and ADHD at Christmas: tips for a calmer holiday | ND Resources",
 "description": "Practical tips for a calmer Christmas and school holidays for autistic and ADHD children and adults: planning, visual timetables, quiet spaces, presents, food, visiting family, energy levels and going back to school.",
 "lede": "Christmas and school holidays bring lights, noise, visitors and no routine, all at once. For many autistic and ADHD people that is a lot. These ideas can help make the holidays calmer and more enjoyable for everyone.",
 "checked": CHECKED,
 "checkedNote": "Based on advice from autistic and ADHD people, families and UK charities, summarised in plain language.",
 "go": "Read the guide",
 "summary": [
  "Loss of routine, sensory overload, visitors, surprises and new foods all arrive together at Christmas.",
  "Use a calendar and a visual plan for big days, with quiet breaks built in.",
  "Set up a quiet room, open presents a few at a time, and let your child eat their safe foods.",
  "Tell relatives ahead what helps, and agree a signal and plan for leaving early.",
  "Plan a quiet day after every busy one. Meltdowns after big days are common."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books for calmer days",
 "booksIntro": "Books from the shop on sensory needs and big feelings. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "For parents", "note": "Understanding sensory needs and meltdowns.", "ids": ["the-out-of-sync-child", "raising-a-sensory-smart-child", "no-more-meltdowns", "the-explosive-child"]},
  {"heading": "For children", "note": "Picture books about sensory feelings and worries.", "ids": ["why-does-izzy-cover-her-ears", "sensitive-sam", "when-my-worries-get-too-big", "a-volcano-in-my-tummy"]}
 ],
 "productGroups": [
  {"heading": "Calm and quiet over the holidays", "note": "Ear defenders and ear plugs, a visual schedule and timer, fidgets and a cosy bean bag for a quiet corner.",
   "ids": ["alpine-muffy-kids-ear-defenders-25-db-ages-up-to-16", "loop-engage-2-ear-plugs", "first-then-now-next-later-visual-schedule", "time-timer-mod-home-edition-60-min", "tangle-jr-fidget", "rucomfy-kids-classic-cotton-bean-bag-65-x-85-cm"]}
 ],
 "sections": xmas_sections,
 "sources": [
  {"title": "NHS. Autism", "url": "https://www.nhs.uk/conditions/autism/"},
  {"title": "National Autistic Society", "url": "https://www.autism.org.uk/"},
  {"title": "ADHD Foundation", "url": "https://www.adhdfoundation.org.uk/"}
 ],
 "related": ["meltdown-warning-signs", "five-senses-autism-adhd", "school-distress", "emotions-autism-adhd"],
 "faq": [
  {"q": "How can I make Christmas easier for my autistic child?", "a": "Plan ahead with a calendar and a visual plan for the day, keep some routines, set up a quiet room, open presents a few at a time and let them eat their safe foods."},
  {"q": "Should presents be wrapped?", "a": "Some autistic children find wrapped presents exciting, and others find the surprise stressful. You can use see-through paper, leave presents unwrapped, or show a photo of what's inside."},
  {"q": "Why does my child have meltdowns after Christmas?", "a": "Busy days use up a lot of energy, and the build-up often shows a day or two later. Plan quiet days after busy ones."},
  {"q": "How do I explain my child's needs to relatives?", "a": "Send a short message before you visit saying what helps, such as giving them space, not asking lots of questions and not insisting on hugs."}
 ]
}

# ---------------------------------------------------------------- AuDHD
au_sections = [
 {"id": "what", "heading": "What does AuDHD mean?", "html":
  "<p><strong>AuDHD</strong> is an informal word for being both <strong>autistic</strong> and having <strong>ADHD</strong>. It isn't a separate diagnosis. A person with AuDHD has two diagnoses that interact with each other.</p>"
  "<p>Until 2013, the main diagnostic manual (DSM) did not allow both diagnoses to be given to the same person. That changed with DSM-5, and NICE guidance now says clinicians assessing for autism or ADHD should consider the other.</p>"
  "<p>Studies give different figures, but they agree that the overlap is large. A 2019 review of studies by <strong>Meng-Chuan Lai and colleagues</strong> estimated that around <strong>28%</strong> of autistic people also have ADHD. Other reviews suggest the figure could be much higher, especially in clinic samples.</p>"},
 {"id": "overlap", "heading": "Shared traits and differences", "html":
  fig("audhd-overlap", "Two overlapping circles. Autism: social communication differences and need for sameness. ADHD: impulsivity, restlessness and seeking novelty. Shared: sensory differences, executive function, big emotions, sleep problems and masking.", "Autism and ADHD share many traits, which is one reason one of them can be missed.") +
  "<p>Because so many traits overlap, people often get one diagnosis and the other is missed for years. For example, someone diagnosed with ADHD may later find that their need for routine and social exhaustion is autism. Someone diagnosed as autistic may find that their trouble starting tasks and restlessness is ADHD.</p>"},
 {"id": "tug", "heading": "The tug of war", "html":
  fig("audhd-tug-of-war", "A rope pulled two ways. The autistic side wants routine, sameness, quiet and deep focus. The ADHD side wants novelty, change, buzz and lots of things at once.", "Many AuDHD people describe two sets of needs pulling against each other.") +
  "<p>Many AuDHD people describe their needs pulling in opposite directions:</p><ul>"
  "<li>Wanting a clear routine, but finding it boring after a few days and dropping it.</li>"
  "<li>Needing quiet and calm, but also needing stimulation to focus.</li>"
  "<li>Wanting to plan everything, but struggling to actually get started.</li>"
  "<li>Wanting to be with friends, but finding people draining.</li></ul>"
  "<p>This can make it hard to find strategies that work. Advice written just for autism or just for ADHD may only fit half of you.</p>"},
 {"id": "children", "heading": "AuDHD in children", "html":
  "<p>An AuDHD child might be very chatty and sociable but struggle with the unwritten rules of friendship. They might crave movement and excitement but melt down when plans change. They might hyperfocus on a special interest for hours but be unable to start homework.</p>"
  "<p>If your child has one diagnosis and you see signs of the other, tell the team that assessed them, your GP or the school SENCO. Our guides on <a href=\"/families/combined-adhd/\">ADHD</a> and <a href=\"/families/early-signs-of-autism/\">early signs of autism</a> may help.</p>"},
 {"id": "help", "heading": "What helps", "html":
  "<ul class=\"checklist\">"
  "<li><span><strong>Routines with variety built in</strong>: a fixed structure for the day, with choice inside it, such as two or three ways to do the same job.</span></li>"
  "<li><span><strong>Planned stimulation</strong>: music, movement breaks, fidgets or body doubling (working alongside someone) to help start and finish tasks.</span></li>"
  "<li><span><strong>Planned recovery</strong>: quiet, low-sensory time after busy or social parts of the day.</span></li>"
  "<li><span><strong>Visual reminders and timers</strong> so tasks and time are outside your head.</span></li>"
  "<li><span><strong>Use interests</strong> as a way into learning and work.</span></li>"
  "<li><span><strong>Watch for burnout</strong>. AuDHD people often mask both conditions. See our <a href=\"/families/autistic-and-adhd-burnout/\">burnout guide</a>.</span></li></ul>"},
 {"id": "medicine", "heading": "Medicine and AuDHD", "html":
  "<p>ADHD medicine can be used by autistic people with ADHD, and many find it helpful. Some autistic people are more sensitive to side effects or changes, so prescribers often start with a low dose and increase slowly. Tell your prescriber about sensory issues, sleep and anxiety. Our guide to <a href=\"/families/adhd-medication-uk/\">ADHD medication in the UK</a> explains more.</p>"
  "<p>There is no medicine for autism itself.</p>"},
 {"id": "diagnosis", "heading": "Getting assessed for both", "html":
  "<p>If you already have one diagnosis, ask your GP to refer you for the other. Some services assess for both at once. In England, Right to Choose may be an option. Our guide for <a href=\"/families/adult-autism-adhd-signs/\">adults wondering about autism or ADHD</a> explains the routes.</p>"},
]
au = {
 "id": "audhd-autism-and-adhd", "parent": "families", "group": "autism",
 "label": "Guide for individuals and families",
 "title": "AuDHD: when someone is both autistic and has ADHD",
 "metaTitle": "AuDHD: autism and ADHD together explained | ND Resources",
 "description": "A plain-language guide to AuDHD, being autistic and having ADHD: how common it is, shared traits and differences, the tug of war between needs, signs in children, strategies that help, medicine and getting assessed for both in the UK.",
 "lede": "Many people are both autistic and have ADHD, sometimes called AuDHD. The two can pull in opposite directions, which makes life, and advice, confusing. This guide explains how they fit together and what helps.",
 "checked": CHECKED,
 "checkedNote": "Based on NICE guidance and published research on autism and ADHD together, summarised in plain language. Not medical advice.",
 "go": "Read the guide",
 "summary": [
  "AuDHD is an informal term for being both autistic and having ADHD. Both diagnoses have been allowed together since 2013.",
  "The overlap is large. One review estimated around 28% of autistic people also have ADHD, and others suggest more.",
  "Shared traits mean one diagnosis is often missed. Needs can pull in opposite directions, such as routine versus novelty.",
  "Routines with variety, planned stimulation and planned recovery often work better than advice for one condition alone.",
  "ADHD medicine can help autistic people with ADHD. Prescribers often start low and go slowly."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books about autism and ADHD together",
 "booksIntro": "Books from the shop on AuDHD, adult ADHD and autism. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "AuDHD and adults", "note": "Understanding yourself when you are both.", "ids": ["explaining-audhd", "unmasking-autism", "how-to-adhd", "adhd-2-0", "your-brains-not-broken"]},
  {"heading": "For parents", "note": "Supporting children whose needs pull both ways.", "ids": ["uniquely-human", "what-your-adhd-child-wishes-you-knew", "the-explosive-child"]}
 ],
 "productGroups": [
  {"heading": "Structure with stimulation", "note": "A planner, a visual timer, fidgets and ear plugs that let some sound through.",
   "ids": ["adhd-daily-planner-for-neurodivergent-adults", "time-timer-mod-60-min-office", "galaxy-fidget-cube", "loop-switch-2-adjustable-ear-plugs"]}
 ],
 "sections": au_sections,
 "sources": [
  {"title": "Lai et al. (2019). Prevalence of co-occurring mental health diagnoses in the autism population: a systematic review and meta-analysis. The Lancet Psychiatry, 6(10), 819–829", "url": "https://doi.org/10.1016/S2215-0366(19)30289-5"},
  {"title": "Hours, Recasens and Baleyte (2022). ASD and ADHD comorbidity: what are we talking about? Frontiers in Psychiatry, 13", "url": "https://doi.org/10.3389/fpsyt.2022.837424"},
  {"title": "NICE (2018, updated 2019). Attention deficit hyperactivity disorder: diagnosis and management (NG87)", "url": "https://www.nice.org.uk/guidance/ng87"},
  {"title": "Autistica. ADHD and autism", "url": "https://www.autistica.org.uk/what-is-autism/adhd-and-autism"}
 ],
 "related": ["adult-autism-adhd-signs", "combined-adhd", "autistic-and-adhd-burnout", "executive-functioning-adhd"],
 "faq": [
  {"q": "Is AuDHD a real diagnosis?", "a": "AuDHD is an informal term. A person is diagnosed with both autism and ADHD, which the diagnostic manuals have allowed since 2013."},
  {"q": "How common is it to have autism and ADHD?", "a": "Very common. A 2019 review estimated around 28% of autistic people have ADHD, and other studies suggest higher figures."},
  {"q": "Can autistic people take ADHD medication?", "a": "Yes. Many autistic people with ADHD benefit from ADHD medicine. Prescribers often start with a low dose because some autistic people are more sensitive to side effects."},
  {"q": "Why was one diagnosis missed?", "a": "Autism and ADHD share many traits, and one can hide the other. It is common to get one diagnosis first and the other years later."}
 ]
}

# ---------------------------------------------------------------- Burnout
bo_sections = [
 {"id": "what", "heading": "What is autistic burnout?", "html":
  "<p><strong>Autistic burnout</strong> is a state of deep exhaustion that many autistic people experience after long periods of stress, masking and coping with a world that isn't built for them. It is different from being tired after a busy week.</p>"
  "<p>In a 2020 study, <strong>Dora Raymaker and colleagues</strong> described it as long-term exhaustion, loss of skills and lower tolerance of things like noise and light, usually lasting <strong>three months or more</strong>. It is caused by life demands outweighing a person's resources, without enough support.</p>"
  "<p>ADHD burnout is talked about a lot too. There is much less research on it, but many people with ADHD describe a similar crash after long periods of pushing themselves to keep up.</p>"},
 {"id": "builds", "heading": "How it builds up", "html":
  fig("burnout-energy", "A line chart of energy falling over months below the energy needed each day. First masking and pushing through, then tired all the time with more meltdowns, then skills slipping, then burnout.", "Burnout usually builds slowly, as demands keep going while energy drains.") +
  "<p>Common causes include:</p><ul>"
  "<li><strong>Masking</strong>: hiding your autistic or ADHD traits to fit in, every day.</li>"
  "<li><strong>Big life changes</strong>: a new school or job, leaving home, a new baby, bereavement, menopause.</li>"
  "<li><strong>Sensory overload</strong> with no chance to recover.</li>"
  "<li><strong>Not having the right support</strong>, or not knowing you are autistic or have ADHD.</li></ul>"},
 {"id": "signs", "heading": "Signs of burnout", "html":
  "<ul><li>Exhaustion that rest and sleep don't fix.</li>"
  "<li>Losing skills you usually have: speaking, cooking, washing, keeping track of things.</li>"
  "<li>Much lower tolerance of noise, light, touch or people.</li>"
  "<li>More meltdowns or shutdowns.</li>"
  "<li>Pulling away from friends, work or school.</li>"
  "<li>Memory and thinking feeling foggy.</li></ul>"
  "<p>In children and teenagers, burnout often shows as not being able to go to school, losing interest in things, or regressing to younger behaviour. See our guide on <a href=\"/families/school-distress/\">school distress</a>.</p>"},
 {"id": "depression", "heading": "Burnout or depression?", "html":
  "<p>Burnout and depression can look similar and can happen together. Some autistic people describe burnout as feeling exhausted but still wanting to do the things they love, while depression takes away the enjoyment. This isn't a hard rule.</p>"
  "<p>If you feel low, hopeless or think about ending your life, please talk to your GP or contact the services below. Advice for depression to &quot;push yourself to do more&quot; can make burnout worse, so tell your GP you think burnout may be part of it.</p>"},
 {"id": "recovery", "heading": "What helps recovery", "html":
  fig("burnout-recovery", "Six tiles: rest, fewer demands, sensory break, unmask, interests and support.", "Recovery usually means reducing demands as well as resting.") +
  "<ul class=\"checklist\">"
  "<li><span><strong>Reduce demands</strong> as much as you can: work, social plans, chores. Say no to what can wait.</span></li>"
  "<li><span><strong>Rest properly</strong>, in a way that recharges you. For many people that means quiet, low-sensory time alone.</span></li>"
  "<li><span><strong>Cut sensory load</strong>: ear defenders, dim lights, soft clothes, fewer busy places.</span></li>"
  "<li><span><strong>Spend time unmasked</strong>, with people you can be yourself around.</span></li>"
  "<li><span><strong>Do things you love</strong>, especially special interests.</span></li>"
  "<li><span><strong>Go back slowly.</strong> Many people relapse by doing too much as soon as they feel a bit better.</span></li></ul>"},
 {"id": "work", "heading": "Work, study and getting support", "html":
  "<ul><li><strong>Your GP</strong> can give a fit note if you need time off, and help with sleep, anxiety or low mood.</li>"
  "<li><strong>At work</strong>, autism and ADHD are often counted as disabilities under the Equality Act 2010. You can ask for reasonable adjustments such as reduced hours, working from home, a quieter workspace or a phased return. <a href=\"https://www.gov.uk/access-to-work\" rel=\"noopener\">Access to Work</a> can help pay for support.</li>"
  "<li><strong>At college or university</strong>, ask the disability service about extensions, reduced study load or a break.</li>"
  "<li><strong>For children</strong>, ask the school for reduced demands and a gradual return plan.</li></ul>"
  "<p>Talking with others who have been through burnout helps many people. Our <a href=\"/community/\">community forum</a> has an adults' area.</p>"
  + CRISIS},
 {"id": "prevent", "heading": "Preventing it next time", "html":
  "<p>Once you've recovered, think about what led to burnout. Many people keep an <strong>energy diary</strong> to notice what drains and what restores them, plan recovery time after busy days, and reduce masking where it's safe. Learning about <a href=\"/families/masking-or-social-skills/\">masking</a> and your own <a href=\"/families/five-senses-autism-adhd/\">sensory needs</a> can help.</p>"},
]
bo = {
 "id": "autistic-and-adhd-burnout", "parent": "families", "group": "adults",
 "label": "Guide for individuals and families",
 "title": "Autistic burnout and ADHD burnout: signs, causes and recovery",
 "metaTitle": "Autistic burnout and ADHD burnout: signs and recovery | ND Resources",
 "description": "A plain-language UK guide to autistic burnout and ADHD burnout: what it is, how it builds, signs in adults and children, burnout versus depression, what helps recovery, and support at work, school and from your GP.",
 "lede": "Autistic burnout is more than being tired. It is deep exhaustion that can last months, with skills you usually have slipping away. Many people with ADHD describe something similar. This guide explains the signs and what helps.",
 "checked": CHECKED,
 "checkedNote": "Based on published research on autistic burnout and UK NHS and charity guidance, summarised in plain language. Not medical advice. Talk to your GP if you are struggling.",
 "go": "Read the guide",
 "summary": [
  "Autistic burnout is long-term exhaustion, loss of skills and lower tolerance of sensory input, usually lasting three months or more.",
  "It builds when demands, masking and sensory overload outweigh energy and support. ADHD burnout is less researched but often described.",
  "Signs include exhaustion that rest doesn't fix, losing everyday skills and more meltdowns or shutdowns.",
  "Burnout and depression can overlap. Talk to your GP, and say you think burnout is part of it.",
  "Recovery means reducing demands, real rest, less sensory load and going back slowly."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books about burnout, masking and self-care",
 "booksIntro": "Books from the shop on masking, sensory needs and looking after yourself. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "Understanding burnout and masking", "note": "Books by autistic and ADHD writers.", "ids": ["unmasking-autism", "taking-off-the-mask", "looking-after-your-autistic-self", "too-loud-too-bright-too-fast-too-tight", "your-brains-not-broken"]}
 ],
 "productGroups": [
  {"heading": "Rest and recovery", "note": "Reducing sensory load and resting properly.",
   "ids": ["brentfords-weighted-blanket-adult-6kg", "dr-meter-ear-defenders-for-adults-31-db", "loop-quiet-2-ear-plugs-sleep", "manta-sleep-mask"]}
 ],
 "sections": bo_sections,
 "sources": [
  {"title": "Raymaker et al. (2020). Having all of your internal resources exhausted beyond measure and being left with no clean-up crew: defining autistic burnout. Autism in Adulthood, 2(2), 132–143", "url": "https://doi.org/10.1089/aut.2019.0079"},
  {"title": "Mantzalas et al. (2022). What is autistic burnout? A thematic analysis of posts on two online platforms. Autism in Adulthood, 4(1), 52–65", "url": "https://doi.org/10.1089/aut.2021.0021"},
  {"title": "Leicestershire Partnership NHS Trust. Autistic fatigue and burnout", "url": "https://www.leicspart.nhs.uk/autism-space/emotional-wellbeing/autistic-fatigue-and-burnout/"},
  {"title": "GOV.UK. Reasonable adjustments for disabled workers", "url": "https://www.gov.uk/reasonable-adjustments-for-disabled-workers"},
  {"title": "GOV.UK. Access to Work", "url": "https://www.gov.uk/access-to-work"}
 ],
 "related": ["masking-or-social-skills", "audhd-autism-and-adhd", "adult-autism-adhd-signs", "anxiety-and-neurodivergence"],
 "faq": [
  {"q": "What is autistic burnout?", "a": "Autistic burnout is long-term exhaustion, loss of skills and reduced tolerance of sensory input, caused by demands outweighing a person's resources. It usually lasts three months or more."},
  {"q": "Is ADHD burnout real?", "a": "Many people with ADHD describe burnout after long periods of pushing themselves. There is much less research on ADHD burnout than on autistic burnout."},
  {"q": "How long does autistic burnout last?", "a": "It varies. Many people describe months, and sometimes longer. Reducing demands and going back slowly helps recovery."},
  {"q": "Is burnout the same as depression?", "a": "No, but they can look similar and happen together. If you feel low or hopeless, talk to your GP."},
  {"q": "Can children have autistic burnout?", "a": "Yes. In children it often shows as not managing school, losing skills or interests, and more meltdowns or shutdowns."}
 ]
}

# ---------------------------------------------------------------- Benefits
ben_sections = [
 {"id": "intro", "heading": "Benefits are based on needs, not diagnosis", "html":
  "<p>Many parents and adults don't realise they might be entitled to disability benefits because of autism or ADHD. These benefits are based on <strong>how much extra help or supervision someone needs</strong>, not on the diagnosis itself. You can claim while you are still waiting for an assessment.</p>"
  "<p>They are not means-tested, so they don't depend on your income or savings, and they don't affect whether you can work.</p>"
  + fig("benefits-map", "Three rows. Child under 16: Disability Living Allowance, or Child Disability Payment in Scotland. Age 16 to State Pension age: Personal Independence Payment, or Adult Disability Payment in Scotland. Parent or carer: Carer's Allowance for 35 or more hours of care a week. These can also unlock a Blue Badge, the carer element of Universal Credit and council tax help.", "The main benefits, by age. Scotland has its own versions.")},
 {"id": "dla", "heading": "Disability Living Allowance (DLA) for children", "html":
  "<p>DLA is for children under 16 in England, Wales and Northern Ireland who need <strong>a lot more care or supervision</strong> than other children of the same age, or who have difficulty getting around. It has two parts:</p>"
  "<table><thead><tr><th>DLA part and rate</th><th>Weekly amount from April 2026</th></tr></thead><tbody>"
  "<tr><td>Care, lowest rate</td><td>£30.30</td></tr><tr><td>Care, middle rate</td><td>£76.70</td></tr><tr><td>Care, highest rate</td><td>£114.60</td></tr>"
  "<tr><td>Mobility, lower rate</td><td>£30.30</td></tr><tr><td>Mobility, higher rate</td><td>£80.00</td></tr></tbody></table>"
  "<p>Care can include supervision to keep a child safe, help with dressing, washing, eating and toileting, managing meltdowns, and help at night. The mobility part can be paid from age 3 (higher rate) or age 5 (lower rate), for example for a child who needs guidance or supervision outdoors because they have no sense of danger.</p>"
  "<p>To claim, call the DLA helpline on <strong>0800 121 4600</strong> or download the form from GOV.UK. If you request a form by phone and send it back within 6 weeks, payment can be backdated to the day you called. In <strong>Scotland</strong>, claim <strong>Child Disability Payment</strong> from Social Security Scotland instead.</p>"},
 {"id": "form", "heading": "Filling in the form", "html":
  fig("benefits-form-tip", "Two examples. Too vague: she can get dressed but needs a bit of help. Much clearer: getting dressed takes 40 minutes, I prompt every step and help with buttons and socks, and labels cause meltdowns about 4 mornings a week lasting 20 to 30 minutes, which is far more help than other 7-year-olds need.", "Specific details about time, frequency and what you do make a big difference.") +
  "<ul class=\"checklist\">"
  "<li><span><strong>Describe a typical bad day</strong>, not your child's best day. It can feel uncomfortable, but it is what the decision maker needs to understand.</span></li>"
  "<li><span><strong>Be specific</strong>: how long things take, how often you help, and what happens if you don't.</span></li>"
  "<li><span><strong>Compare with other children</strong> of the same age.</span></li>"
  "<li><span><strong>Include night-time</strong>: waking, settling, safety.</span></li>"
  "<li><span><strong>Keep a diary</strong> for a week or two first. Send copies of reports, EHCPs or letters from school and health professionals.</span></li>"
  "<li><span><strong>Keep a copy</strong> of everything you send.</span></li></ul>"
  "<p>Contact and Cerebra publish free, detailed guides to filling in the DLA form.</p>"},
 {"id": "pip", "heading": "Personal Independence Payment (PIP) from age 16", "html":
  "<p>PIP replaces DLA from age 16. It is for people aged 16 to State Pension age who have difficulty with daily living or getting around because of a health condition or disability, expected to last at least 12 months. It is assessed with a points system, often including an assessment by phone, video or in person.</p>"
  "<table><thead><tr><th>Part</th><th>Standard rate</th><th>Enhanced rate</th></tr></thead><tbody>"
  "<tr><td>Daily living</td><td>£76.70 a week</td><td>£114.60 a week</td></tr><tr><td>Mobility</td><td>£30.30 a week</td><td>£80.00 a week</td></tr></tbody></table>"
  "<p>For autistic and ADHD people, points often come from needing prompting with daily tasks, managing money, engaging with other people, and planning and following journeys. Prompting and supervision count, not just physical help. In <strong>Scotland</strong>, claim <strong>Adult Disability Payment</strong> instead.</p>"
  "<p><strong>Changes to PIP:</strong> the independent Timms Review of PIP published its final report on 24 November 2026, with recommendations to the government. No changes to who can get PIP have been made yet. We will update this guide if that changes.</p>"},
 {"id": "carers", "heading": "Carer's Allowance and help for carers", "html":
  "<p>If you care for someone for <strong>at least 35 hours a week</strong> and they get the middle or highest rate of DLA care, or the daily living part of PIP, you may get <strong>Carer's Allowance</strong>: <strong>£86.45 a week</strong> from April 2026. You can work and still claim, as long as you earn no more than <strong>£204 a week</strong> after certain deductions. It can affect other benefits, so check first with a benefits calculator or adviser.</p>"
  "<p>If you get Universal Credit, you may get an extra carer element instead or as well.</p>"},
 {"id": "extras", "heading": "What else a disability benefit can unlock", "html":
  "<ul><li><strong>Blue Badge</strong>: in England, people with hidden disabilities such as autism can apply if they find journeys very hard, for example because of a risk of serious harm or very great distress. Apply through your council.</li>"
  "<li><strong>Free childcare for 2-year-olds</strong> in England if your child gets DLA, and extra early years funding for 3 and 4-year-olds.</li>"
  "<li><strong>Help with council tax</strong>, and extra amounts in means-tested benefits such as Universal Credit.</li>"
  "<li><strong>Family Fund</strong> grants for families on lower incomes raising a disabled child.</li>"
  "<li><strong>Disabled Persons Railcard</strong> for people who get certain rates of PIP or DLA.</li></ul>"},
 {"id": "refused", "heading": "If you are turned down", "html":
  "<p>Many decisions are changed on challenge. If you disagree:</p><ol>"
  "<li>Ask for a <strong>mandatory reconsideration</strong> within <strong>one month</strong> of the decision letter. Explain what was missed and send any new evidence.</li>"
  "<li>If the decision isn't changed, you can <strong>appeal to a tribunal</strong>. Government figures show that a large share of PIP and DLA appeals are decided in the claimant's favour.</li></ol>"
  "<p>Free help is available from Citizens Advice, Contact's helpline and local welfare rights services.</p>"},
 {"id": "more", "heading": "Where to get help", "html":
  "<ul><li><a href=\"https://www.gov.uk/disability-living-allowance-children\" rel=\"noopener\">GOV.UK: DLA for children</a> and <a href=\"https://www.gov.uk/pip\" rel=\"noopener\">PIP</a>.</li>"
  "<li><a href=\"https://contact.org.uk/dla-guide\" rel=\"noopener\">Contact: DLA guide</a> and <a href=\"https://contact.org.uk/pip-guide\" rel=\"noopener\">PIP guide</a>.</li>"
  "<li><a href=\"https://cerebra.org.uk/\" rel=\"noopener\">Cerebra</a>: guides to claiming DLA for children with brain conditions, including autism.</li>"
  "<li><a href=\"https://www.citizensadvice.org.uk/benefits/sick-or-disabled-people-and-carers/disability-living-allowance/help-with-your-dla-claim/help-with-dla-form/\" rel=\"noopener\">Citizens Advice: help with the DLA form</a>.</li>"
  "<li><a href=\"https://www.turn2us.org.uk/\" rel=\"noopener\">Turn2us</a>: free benefits calculator and grants search.</li>"
  "<li><a href=\"https://www.mygov.scot/child-disability-payment\" rel=\"noopener\">Scotland: Child Disability Payment</a>.</li></ul>"},
]
ben = {
 "id": "benefits-dla-pip-carers", "parent": "families", "group": "money",
 "label": "Guide for individuals and families",
 "title": "Benefits for autism and ADHD: DLA, PIP, Carer's Allowance and more",
 "metaTitle": "DLA, PIP and Carer's Allowance for autism and ADHD (2026/27) | ND Resources",
 "description": "A UK guide to disability benefits for autistic and ADHD children and adults: DLA for children, PIP from 16, Carer's Allowance, 2026/27 rates, tips for the form, Scotland's benefits, what else they unlock and how to challenge a decision.",
 "lede": "Many families and adults miss out on benefits they are entitled to. DLA, PIP and Carer's Allowance are based on how much help someone needs, not on a diagnosis. This guide explains who can claim, the current rates and how to fill in the forms.",
 "checked": CHECKED,
 "checkedNote": "Rates are for April 2026 to March 2027. Based on GOV.UK guidance and charity guides, summarised in plain language. Not financial or legal advice. Check your own situation with Citizens Advice or a benefits adviser.",
 "go": "Read the guide",
 "summary": [
  "DLA (children under 16) and PIP (16 to State Pension age) are based on needs, not diagnosis. You can claim while waiting for an assessment.",
  "From April 2026, DLA care is £30.30 to £114.60 a week and mobility £30.30 or £80.00. PIP has the same amounts.",
  "Describe a bad day in specific detail, and send reports and a diary.",
  "Carers of 35+ hours a week may get Carer's Allowance of £86.45 a week, if earnings are £204 a week or less.",
  "If refused, ask for a mandatory reconsideration within one month, then appeal. Scotland has its own benefits."
 ],
 "books": [], "bookGroups": [],
 "sections": ben_sections,
 "sources": [
  {"title": "GOV.UK. Disability Living Allowance (DLA) for children", "url": "https://www.gov.uk/disability-living-allowance-children"},
  {"title": "GOV.UK. Personal Independence Payment (PIP)", "url": "https://www.gov.uk/pip"},
  {"title": "GOV.UK. Carer's Allowance", "url": "https://www.gov.uk/carers-allowance"},
  {"title": "Turn2us (2026). Benefit rate increases this April 2026", "url": "https://www.turn2us.org.uk/about-us/news-and-media/latest-news/benefit-rate-increases-this-april-2026"},
  {"title": "Carers UK. Government confirms benefit increases for 2026/27", "url": "https://www.carersuk.org/press-releases/government-confirms-benefit-increases-for-2026-27-including-rise-in-carer-s-allowance-and-earnings-threshold"},
  {"title": "GOV.UK (2026). Final report of the Timms Review of Personal Independence Payment", "url": "https://www.gov.uk/government/publications/the-timms-review-final-report"},
  {"title": "Contact. DLA guide", "url": "https://contact.org.uk/dla-guide"},
  {"title": "GOV.UK. Apply for a Blue Badge", "url": "https://www.gov.uk/apply-blue-badge"}
 ],
 "related": ["ehcp-and-send-changes", "waiting-for-an-assessment", "adult-autism-adhd-signs", "early-signs-of-autism"],
 "faq": [
  {"q": "Can I get DLA for a child with autism or ADHD?", "a": "Yes, if your child needs a lot more care or supervision than other children their age, or has difficulty getting around. DLA is based on needs, not on the diagnosis."},
  {"q": "Do I need a diagnosis to claim DLA?", "a": "No. You can claim while waiting for an assessment. Evidence from school or health professionals helps."},
  {"q": "How much is DLA in 2026?", "a": "From April 2026 the care part is £30.30, £76.70 or £114.60 a week, and the mobility part is £30.30 or £80.00 a week."},
  {"q": "What happens to DLA at 16?", "a": "Young people move from DLA to PIP at 16. You will be contacted and asked to apply."},
  {"q": "Can I work and get Carer's Allowance?", "a": "Yes, if you earn no more than £204 a week after certain deductions (from April 2026) and care for at least 35 hours a week."},
  {"q": "Is PIP changing?", "a": "The Timms Review of PIP published its final report in November 2026 with recommendations to government. No changes to who can get PIP have been made yet."}
 ]
}

# ---------------------------------------------------------------- Early signs
es_sections = [
 {"id": "intro", "heading": "Noticing differences early", "html":
  "<p>Many parents notice something is different about their child before anyone else does. Signs of autism can often be seen from around 18 months to 3 years, although many children, especially girls, aren't recognised until much later.</p>"
  "<p>Every child develops at their own pace. Having one or two of these signs doesn't mean a child is autistic. But if you are worried, it's always OK to ask for advice. You know your child best.</p>"},
 {"id": "signs", "heading": "Possible signs in babies and toddlers", "html":
  fig("toddler-early-signs", "Six cards: often doesn't respond to name; rarely points or shows you things; lines up toys or plays the same way; very upset by small changes; strong reactions to sounds, food or touch; late to talk or repeats phrases.", "Some possible signs of autism in young children. One sign alone doesn't mean autism.") +
  "<p>The NHS lists signs such as:</p><h3>Social communication</h3><ul>"
  "<li>not responding to their name, even though hearing is fine</li><li>avoiding eye contact, or not smiling back when you smile</li>"
  "<li>rarely pointing to show you something interesting, or bringing things to show you</li><li>not talking as much as other children, or repeating the same words or phrases (echolalia)</li>"
  "<li>using your hand as a tool, for example taking you to the fridge instead of asking</li></ul>"
  "<h3>Play, routines and senses</h3><ul>"
  "<li>lining up toys or playing with them in the same way each time, such as spinning wheels</li><li>getting very upset by small changes, or needing things done the same way</li>"
  "<li>repetitive movements, such as flapping hands, rocking or spinning</li><li>being very upset by some sounds, tastes, smells or textures, or seeming not to notice pain or cold</li></ul>"
  "<p>Some autistic children are very sociable and chatty. Autism can look different in girls. See our guide on <a href=\"/families/autistic-girls-and-women/\">autistic girls and women</a>.</p>"},
 {"id": "loss", "heading": "If your child loses skills", "html":
  "<p class=\"notice\">If your child <strong>stops using words they used to say</strong>, or loses other social or play skills they had, see your GP soon. NICE guidance says loss of skills at any age should lead to a referral for assessment. It can have other causes, so it is important to get it checked.</p>"},
 {"id": "next", "heading": "What to do if you're worried", "html":
  fig("toddler-next-steps", "Four steps: notes and videos; health visitor or GP; child development team; assessment. See a GP soon if your child loses words or skills.", "The usual route to an autism assessment for a young child.") +
  "<ul class=\"checklist\">"
  "<li><span><strong>Write down what you notice</strong>, with examples and dates, and film short clips on your phone. Behaviour at home is often different from an appointment.</span></li>"
  "<li><span><strong>Talk to your health visitor or GP.</strong> Your child's 2 to 2½ year health visitor review is a good time to raise concerns, but you don't have to wait for it.</span></li>"
  "<li><span><strong>Ask about a hearing test</strong>. Hearing problems can look like not responding to their name.</span></li>"
  "<li><span><strong>Ask for a referral</strong> to the local child development team or autism assessment service. Nursery staff can also share what they see.</span></li></ul>"
  "<p>Professionals may use a questionnaire such as the <strong>M-CHAT-R/F</strong> for children aged 16 to 30 months. It's a screening tool, not a diagnosis.</p>"},
 {"id": "assessment", "heading": "The assessment", "html":
  "<p>An autism assessment for a young child is usually carried out by a team, which may include a paediatrician, a speech and language therapist and a psychologist. They talk to you about your child's development, watch your child play, and get information from nursery. NICE says assessment should start within 3 months of referral, but in practice waits are often much longer.</p>"
  "<p>Our guides on <a href=\"/families/waiting-for-an-assessment/\">what you can do while you wait</a> and <a href=\"/families/private-autism-assessment/\">private assessments</a> may help. Professionals can read about assessment methods in our <a href=\"/professionals/child-assessment/\">assessment tools</a> section.</p>"},
 {"id": "help-now", "heading": "Help you can get now, without a diagnosis", "html":
  "<ul><li><strong>Speech and language therapy</strong>: many areas let parents refer directly. Ask your health visitor.</li>"
  "<li><strong>Nursery support</strong>: early years settings must support children with special educational needs, with or without a diagnosis. You can ask the council for an <a href=\"/families/ehcp-and-send-changes/\">EHC needs assessment</a> for a child under 5.</li>"
  "<li><strong>Benefits</strong>: if your child needs much more care than other children their age, you may be able to claim DLA. See our <a href=\"/families/benefits-dla-pip-carers/\">benefits guide</a>.</li>"
  "<li><strong>Parent programmes</strong>: many areas run courses for parents of young children who may be autistic.</li></ul>"
  "<p>Simple things help at home too: follow your child's interests, use fewer words and lots of gestures, give time to respond, and use pictures to show what's happening next. Our <a href=\"/families/five-senses-autism-adhd/\">sensory guide</a> explains sensory differences.</p>"},
]
es = {
 "id": "early-signs-of-autism", "parent": "families", "group": "assessment",
 "label": "Guide for parents and carers",
 "title": "Early signs of autism in babies and toddlers",
 "metaTitle": "Early signs of autism in babies and toddlers (UK guide) | ND Resources",
 "description": "A gentle UK guide for parents: possible early signs of autism in babies and toddlers, what to do if your child loses skills, how to talk to your health visitor or GP, what an assessment involves, and help you can get before a diagnosis.",
 "lede": "Is my child autistic? It's one of the most common questions parents search for. This guide explains the possible early signs, what to do if you are worried, and the help you can get before any diagnosis.",
 "checked": CHECKED,
 "checkedNote": "Based on NHS information and NICE guideline CG128 on recognising and referring autism in children, summarised in plain language. This guide cannot diagnose your child. Talk to your health visitor or GP.",
 "go": "Read the guide",
 "summary": [
  "Signs of autism can often be seen from around 18 months to 3 years, but many children, especially girls, are recognised later.",
  "Possible signs include not responding to their name, little pointing or showing, lining up toys, being very upset by change and strong sensory reactions.",
  "If your child loses words or skills they had, see your GP soon.",
  "Write notes, film short clips and talk to your health visitor or GP about a referral.",
  "You can get speech and language help, nursery support and DLA without a diagnosis."
 ],
 "books": [], "carousel": True,
 "booksHeading": "Books for parents of young children",
 "booksIntro": "Books from the shop on early communication, play and sensory needs. Open a book to see details and buy it on Amazon UK.",
 "bookGroups": [
  {"heading": "Communication and play", "note": "Practical ways to connect with your young child.", "ids": ["more-than-words-hanen", "connecting-and-communicating-with-your-autistic-child", "early-start-denver-model", "uniquely-human"]},
  {"heading": "Sensory needs", "note": "Understanding strong reactions to sounds, food and touch.", "ids": ["the-out-of-sync-child", "raising-a-sensory-smart-child", "helping-your-child-with-extreme-picky-eating"]}
 ],
 "productGroups": [
  {"heading": "For little ones", "note": "Ear defenders for small ears, a visual schedule and a cosy weighted lap pad.",
   "ids": ["alpine-muffy-kids-ear-defenders-25-db-ages-up-to-16", "first-then-now-next-later-visual-schedule", "odoxia-weighted-lap-pad-animal-buddy"]}
 ],
 "sections": es_sections,
 "sources": [
  {"title": "NHS. Signs of autism in children", "url": "https://www.nhs.uk/conditions/autism/signs/children/"},
  {"title": "NICE (2011, updated 2017). Autism spectrum disorder in under 19s: recognition, referral and diagnosis (CG128)", "url": "https://www.nice.org.uk/guidance/cg128"},
  {"title": "Robins et al. (2014). Validation of the Modified Checklist for Autism in Toddlers, Revised with Follow-up (M-CHAT-R/F). Pediatrics, 133(1), 37–45", "url": "https://doi.org/10.1542/peds.2013-1813"},
  {"title": "GOV.UK. Free education and childcare for 2-year-olds", "url": "https://www.gov.uk/help-with-childcare-costs/free-childcare-2-year-olds"}
 ],
 "related": ["waiting-for-an-assessment", "private-autism-assessment", "autistic-girls-and-women", "five-senses-autism-adhd"],
 "faq": [
  {"q": "What are the first signs of autism in a toddler?", "a": "Common early signs include not responding to their name, rarely pointing or showing things, little eye contact, lining up toys, getting very upset by small changes and strong reactions to sounds, tastes or textures."},
  {"q": "At what age can autism be diagnosed?", "a": "Autism can sometimes be diagnosed from around 2 years old, but many children are diagnosed later, especially girls."},
  {"q": "My toddler has stopped talking. What should I do?", "a": "See your GP soon. Loss of words or skills at any age should be checked and referred for assessment."},
  {"q": "Who do I talk to if I think my child is autistic?", "a": "Your health visitor or GP. They can refer your child to the local child development or autism assessment team."},
  {"q": "Can my child get help before a diagnosis?", "a": "Yes. Speech and language therapy, nursery support, an EHC needs assessment and DLA do not require a diagnosis."}
 ]
}

def curly(h):
    def fix(t):
        t = re.sub(r'"([^"]*)"', "“\\1”", t)
        return t.replace("'", "’")
    return re.sub(r">([^<]*)<", lambda m: ">" + fix(m.group(1)) + "<", h)

NEW = [xmas, au, bo, ben, es]
for g in NEW:
    for s in g["sections"]:
        s["html"] = curly(s["html"].replace("&quot;", '"'))
ids = {g["id"] for g in NEW}
guides = [g for g in guides if g["id"] not in ids]
def insert_after(anchor, g):
    i = max(i for i, x in enumerate(guides) if x["id"] == anchor)
    guides.insert(i + 1, g)
def insert_before(anchor, g):
    i = min(i for i, x in enumerate(guides) if x["id"] == anchor)
    guides.insert(i, g)
insert_after("menopause-and-neurodivergence", xmas)
insert_after("pda-explained", au)
insert_after("adult-autism-adhd-signs", bo)
insert_after("autistic-and-adhd-burnout", ben)
insert_before("waiting-for-an-assessment", es)

by = {g["id"]: g for g in guides}
def relate(gid, new):
    r = by[gid]["related"]
    if new not in r: by[gid]["related"] = [new] + r[:3]
relate("waiting-for-an-assessment", "early-signs-of-autism")
relate("masking-or-social-skills", "autistic-and-adhd-burnout")
relate("adult-autism-adhd-signs", "audhd-autism-and-adhd")
relate("ehcp-and-send-changes", "benefits-dla-pip-carers")

pid = {p["id"] for p in products}
missing = [i for g in NEW for gr in g.get("bookGroups", []) + g.get("productGroups", []) for i in gr["ids"] if i not in pid]
assert not missing, missing
for g in NEW:
    for r in g["related"]: assert r in by, r
json.dump(guides, open(G, "w"), indent=2, ensure_ascii=False); open(G, "a").write("\n")
print("ok", len(guides))
