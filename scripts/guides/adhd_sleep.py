"""Adds the ADHD and sleep guide (group "adhd") and its new sleep books.
Run: python3 scripts/guides/adhd_sleep.py scripts/guides/adhd-sleep-animation.html"""
import json, sys
ANIM = open(sys.argv[1]).read()
G = "site/guides.json"; P = "site/products.json"
guides = json.load(open(G)); products = json.load(open(P))

def fig(name, alt, cap):
    return f'<figure class="illus"><img src="/images/illustrations/{name}.svg" alt="{alt}" width="400" height="240" loading="lazy"><figcaption>{cap}</figcaption></figure>'

sections = [
 {"id": "why-it-matters", "heading": "ADHD and sleep: why it matters", "html":
  "<p>Sleep problems are one of the most common difficulties that come with ADHD, in children and in adults. Research finds that children with ADHD are more likely than other children to resist bedtime, take a long time to fall asleep, wake in the night, struggle to wake up in the morning and feel sleepy in the day. Many adults with ADHD say they have had trouble switching off at night for as long as they can remember.</p>"
  "<p>Sleep and ADHD affect each other in a loop. ADHD can make it hard to get to sleep, and a short night makes attention, memory, patience, mood and impulse control worse the next day. That can look like the ADHD getting worse. Better sleep will not cure ADHD, but it can make every other kind of support work better.</p>"
  "<p>This guide focuses on the reasons that come from ADHD itself. It also lists other common causes that are worth checking for, and the solutions that can help, including medication.</p>"},
 {"id": "body-clock", "heading": "Why ADHD makes sleep hard", "html":
  fig("adhd-sleep-body-clock", "A timeline from 8pm to 10am. A typical body clock sleeps from about 10pm to 6:30am. In many people with ADHD sleep comes later, from about half past midnight, and the body wants to wake at about 8:30am, so a 7am alarm cuts sleep short.", "In many people with ADHD the body clock runs late, but school and work still start early.") +
  "<h3>1. A body clock that runs late</h3><p>Everyone has a body clock (circadian rhythm) that tells the body when to feel sleepy. Part of this signal is the hormone <strong>melatonin</strong>, which the brain releases when it gets dark. Studies have found that in many children and adults with ADHD who struggle to fall asleep, melatonin is released later in the evening than usual. Their body is simply not ready for sleep at a typical bedtime.</p><p>School and work still start early, so the alarm cuts sleep short. Then lie-ins at weekends push the clock even later. Some people have a more extreme version, called <strong>delayed sleep phase</strong>, where they cannot fall asleep until the early hours.</p>"
  "<h3>2. A mind that will not switch off</h3><p>When the busy day stops and the lights go out, many people with ADHD find their thoughts get louder: ideas, plans, songs, worries and replaying the day. Lying in the dark with nothing to focus on can make a racing mind race even more.</p>"
  "<h3>3. A restless body</h3><p>Fidgeting, kicking legs, tossing and turning and needing to get up again are common, especially in children with hyperactive or combined ADHD.</p>"
  "<h3>4. Finding it hard to stop and go to bed</h3><p>ADHD affects the brain's ability to notice time passing and to stop doing something interesting. A game, a video, a project or scrolling can hold attention for hours (hyperfocus), and bedtime slips later and later. Some adults stay up late because the evening is the only time that feels like their own.</p>"
  "<h3>5. ADHD medicine</h3><p>ADHD medicine can affect sleep in both directions. A stimulant taken too late in the day, or a long-acting one that lasts into the evening, can make it harder to fall asleep. For other people, the problem is <em>rebound</em>: as the medicine wears off in the evening, restlessness and big feelings return just when it is time to settle. And some people sleep <em>better</em> on medication, because their mind is calmer. This is why NICE advises that sleep is monitored, for example with a sleep diary, and medicine adjusted if needed. Never change ADHD medicine yourself. Talk to the prescriber.</p>"},
 {"id": "animation", "heading": "Animation: going to work after a sleepless night", "html":
  "<p>This short animation follows Tom, an adult with ADHD, through a night with almost no sleep and the day that follows. It shows how a late body clock and a racing mind can lead to a hard day at work.</p>" + ANIM},
 {"id": "other-causes", "heading": "Other causes to check for", "html":
  fig("adhd-sleep-why", "A man lies awake in bed with a busy thought cloud. One box lists reasons from ADHD itself: racing thoughts, a body clock that runs late, a restless body, and finding it hard to stop and go to bed. A second box lists other causes to check: ADHD medicine timing, restless legs or low iron, snoring or sleep apnoea, anxiety or low mood, autism, and caffeine or late screens.", "Sleep problems in ADHD usually come from ADHD itself, but it is worth checking for other causes too.") +
  "<p>ADHD is often not the only reason for poor sleep. Some of these conditions are more common in people with ADHD, and some can even cause ADHD-like problems in the day. A GP or ADHD team can check for them:</p><ul>"
  "<li><strong>Restless legs syndrome</strong>: an uncomfortable urge to move the legs in the evening or at night, eased by moving. It is more common in ADHD, and can be linked to low iron levels. A simple blood test can check iron stores (ferritin).</li>"
  "<li><strong>Snoring and sleep apnoea</strong>: loud snoring, pauses in breathing, gasping or very restless sleep. In children it is often caused by large tonsils or adenoids. Poor-quality sleep from apnoea can cause tiredness, poor attention and irritability that look a lot like ADHD, so it is important to ask about.</li>"
  "<li><strong>Anxiety and low mood</strong>: worry at bedtime, or waking early and not getting back to sleep.</li>"
  "<li><strong>Autism</strong>: sleep problems are very common in autism too. Sensory needs, such as noise, light or the feel of bedding, may play a part. See our <a href=\"/families/five-senses-autism-adhd/\">five senses guide</a>.</li>"
  "<li><strong>Caffeine and energy drinks</strong>, especially in the afternoon, and <strong>alcohol</strong>, which breaks up sleep later in the night.</li>"
  "<li><strong>Screens and late light</strong>: bright screens and exciting content late in the evening can delay sleep further.</li>"
  "<li><strong>Other medicines</strong> and health conditions, shift work, a new baby, or hormonal changes such as the menopause.</li></ul>"},
 {"id": "kids", "heading": "For children and teens: landing your brain for sleep", "html":
  "<div class=\"kid-zone\"><p class=\"kid-intro\">This part is for you. You can read it on your own, or with a grown-up.</p><h3>Why can't I fall asleep?</h3><p>Some brains are like a plane that is still flying fast at bedtime. Your body might be tired, but your thoughts keep zooming about. This is really common if you have ADHD. It is not your fault and you are not doing anything wrong.</p><p>Planes cannot stop in the sky. They need to come down slowly, step by step, before they land. Your brain is the same. It needs time to slow down before sleep.</p><h3>Things you can try</h3><ul><li><strong>Same time every day.</strong> Going to bed and getting up at the same times, even at weekends, helps your body clock learn when to feel sleepy.</li><li><strong>Get outside in the morning.</strong> Daylight in the morning tells your body clock it is daytime, which helps you feel sleepy earlier at night.</li><li><strong>Run around in the day</strong>, but keep the last hour before bed calm.</li><li><strong>Screens off</strong> about an hour before bed. Put them outside your bedroom if you can.</li><li><strong>Empty your head.</strong> Tell a grown-up about anything on your mind, or draw or write it down, before you go to bed.</li><li><strong>Something calm to listen to</strong>, like an audiobook or quiet music, can give a busy mind something gentle to follow.</li><li><strong>Tell someone</strong> if you are lying awake a lot, or if your legs feel funny and want to move. A doctor can help.</li></ul></div>" +
  fig("adhd-sleep-landing", "A small plane flies down from a busy, sunny sky towards a runway at night with a moon. Along its path are four stops: screens off, bath and teeth, story or audiobook, and lights low. The runway says sleep.", "Landing the plane: a calm, step-by-step bedtime helps a busy brain come in to land.")},
 {"id": "children", "heading": "Helping your child sleep", "html":
  "<p>For children with ADHD, NICE and NHS services recommend trying changes to routines and the bedroom first. These are sometimes called <em>sleep hygiene</em>, but for ADHD they work best when they are made visual, predictable and kind:</p><ul>"
  "<li><strong>Keep a sleep diary for two weeks</strong>: bedtimes, when they fall asleep, night waking, wake-up time, medicine times and daytime naps. It helps you spot patterns, and your GP or ADHD team will find it very useful.</li>"
  "<li><strong>Fix the wake-up time first</strong>, every day of the week. A steady wake-up time anchors the body clock better than an early bedtime alone.</li>"
  "<li><strong>Morning light and daytime activity.</strong> Breakfast by a window, walking to school and outdoor play all help.</li>"
  "<li><strong>A short, picture-based bedtime routine</strong> that is the same every night: for example bath, pyjamas, teeth, story, lights out. A routine chart helps.</li>"
  "<li><strong>Calm the last hour.</strong> Dim the lights, turn off screens, and avoid rough play and exciting games.</li>"
  "<li><strong>Do not make bedtime too early.</strong> If your child is lying awake for an hour every night, a slightly later bedtime that matches when they really fall asleep can reduce battles. Then bring it earlier slowly, by 15 minutes at a time.</li>"
  "<li><strong>A bedroom for sleeping</strong>: cool, dark and quiet, with screens and exciting toys out of sight. Blackout blinds, a night light that is not too bright, or white noise can help.</li>"
  "<li><strong>Worry time earlier in the evening</strong>, not in bed, for children who bring worries to bedtime.</li>"
  "<li><strong>Stay calm and boring</strong> if they get up. Walk them back to bed quietly with few words.</li>"
  "<li><strong>No caffeine</strong>: check for cola, energy drinks, tea and chocolate later in the day.</li></ul>"
  "<p>Some children find a weighted blanket comforting. Research on weighted blankets for children is still limited and mixed, so see it as something to try rather than a treatment. Follow the maker's age and weight advice, and never use one for babies or very young children.</p><p>Many NHS ADHD and community paediatric services run sleep workshops or have sleep practitioners. Ask your child's team.</p>"},
 {"id": "adults", "heading": "Better sleep for adults with ADHD", "html":
  "<ul>"
  "<li><strong>Same wake-up time every day</strong>, including weekends. This is the single most powerful way to steady a late body clock.</li>"
  "<li><strong>Get daylight soon after waking</strong>, ideally outdoors for 20 to 30 minutes. On dark winter mornings a wake-up light or light box may help. In a small study of adults with ADHD, morning bright light therapy moved the body clock earlier.</li>"
  "<li><strong>Set a bedtime alarm</strong>, not just a morning one. ADHD makes it hard to notice time passing, so an alarm an hour before bed can be your cue to start winding down.</li>"
  "<li><strong>Charge your phone outside the bedroom</strong>, and use an old-fashioned alarm clock.</li>"
  "<li><strong>Do a brain dump</strong>: write tomorrow's to-do list and any worries on paper before bed, so your mind does not have to hold them.</li>"
  "<li><strong>Give a busy mind something gentle to follow</strong>: an audiobook, podcast or sleep story at low volume with a timer.</li>"
  "<li><strong>Cut caffeine after midday</strong>, and go easy on alcohol, which breaks up sleep later in the night.</li>"
  "<li><strong>Do not lie awake for long.</strong> If you are still awake after about 20 minutes, get up, do something calm in dim light, and go back to bed when you feel sleepy.</li>"
  "<li><strong>Move your body in the day</strong>: regular exercise helps sleep, but not too close to bedtime.</li>"
  "<li><strong>Never drive when you feel sleepy.</strong> Pull over somewhere safe and rest.</li></ul>"
  "<h3>Therapy for insomnia (CBT-I)</h3><p>If sleep problems happen at least three nights a week for three months or more, this is called chronic insomnia. The main recommended treatment for adults is <strong>cognitive behavioural therapy for insomnia (CBT-I)</strong>. It is a short, practical course that resets sleep habits and calms the worries that keep you awake. NICE recommends a digital CBT-I programme called Sleepio, which some areas of the NHS offer free. Ask your GP what is available near you.</p>"},
 {"id": "medication", "heading": "Medication for sleep problems in ADHD", "html":
  fig("adhd-sleep-toolkit", "Four step cards. Step 1, set the body clock: the same wake-up time every day and morning daylight. Step 2, wind down: dim lights, screens away and write down thoughts. Step 3, sleep therapy: CBT for insomnia, which NICE recommends for adults. Step 4, talk to your prescriber: medicine timing, and melatonin.", "Routines and therapy come first. Medication can help too, but should be guided by the prescriber.") +
  "<p class=\"notice\">This section explains the options so you can have an informed conversation. It is not medical advice. Always talk to your GP, ADHD specialist or prescriber before starting, stopping or changing any medicine, including melatonin.</p>"
  "<h3>Step 1: review the ADHD medicine</h3><p>If sleep got worse after ADHD medicine started or changed, the prescriber may suggest:</p><ul><li>taking the medicine earlier in the morning;</li><li>changing the dose, or switching to a shorter-acting form for later in the day;</li><li>for evening rebound, a change in how the day's doses are spread out;</li><li>switching to a different medicine. Of the non-stimulants, <strong>guanfacine</strong> often causes drowsiness and is sometimes taken in the evening for that reason. <strong>Atomoxetine</strong> can cause sleepiness in some people and trouble sleeping in others.</li></ul><p>The sleep diary is very useful here. Write down the times medicine is taken alongside sleep times.</p>"
  "<h3>Melatonin</h3><p>Melatonin is a copy of the body's own sleep hormone. In the UK it is a <strong>prescription-only medicine</strong>. It is not sold over the counter in UK shops or pharmacies.</p><ul>"
  "<li><strong>Children and teenagers with ADHD</strong>: melatonin is often prescribed when sleep routines alone have not worked, usually started by a paediatrician, psychiatrist or ADHD specialist. One brand (Adaflex) is licensed in the UK for sleep problems in children and teenagers aged 6 to 17 with ADHD when sleep routines have not been enough. Other brands are often used \"off-label\", which is common and safe in children's medicine when guided by a specialist. In trials, melatonin helped children with ADHD fall asleep earlier, on average by around half an hour.</li>"
  "<li><strong>Adults</strong>: melatonin is licensed for short-term use for insomnia in adults aged 55 and over (Circadin). For younger adults with ADHD it is sometimes prescribed off-label, especially when the body clock runs late.</li>"
  "<li><strong>Timing matters.</strong> Depending on the problem, the prescriber may advise taking it shortly before bed to help with falling asleep, or a few hours earlier at a low dose to shift a late body clock. Follow their instructions.</li>"
  "<li><strong>Buying online</strong>: melatonin sold online or abroad as a food supplement is not regulated as a medicine, and tests of such products have found the real amount can be very different from the label. Ask your prescriber instead.</li>"
  "<li>Melatonin works best <strong>together with</strong> a good routine, not instead of one. Specialists usually review it regularly and may suggest breaks to check it is still needed.</li></ul>"
  "<h3>Other sleep medicines</h3><ul><li><strong>Sedating antihistamines</strong>, including some over-the-counter sleep aids, are not recommended for ongoing ADHD sleep problems. They can cause grogginess the next day, which makes attention worse, and some children become more restless instead of sleepy. Ask a pharmacist or doctor before giving one to a child.</li><li><strong>Sleeping tablets</strong> such as zopiclone are only for short-term use in adults, because the body gets used to them and they can be habit-forming.</li><li>Specialists sometimes use <strong>other medicines</strong> for sleep in children with ADHD, such as clonidine. These are specialist decisions with regular monitoring.</li><li>If <strong>restless legs</strong> or low iron is found, treating it, for example with iron supplements prescribed by the doctor, can improve sleep.</li></ul>"},
 {"id": "myths", "heading": "Common myths", "html":
  "<div class=\"table-wrap\"><table><thead><tr><th scope=\"col\">Myth</th><th scope=\"col\">What is actually going on</th></tr></thead><tbody>"
  "<tr><td>\"They would sleep if they just went to bed earlier.\"</td><td>When the body clock runs late, an earlier bedtime often means more time lying awake. Fixing the wake-up time and getting morning light helps more.</td></tr>"
  "<tr><td>\"Melatonin is just a natural supplement.\"</td><td>It is a hormone, and in the UK it is a prescription medicine. The dose and timing matter.</td></tr>"
  "<tr><td>\"ADHD medicine always ruins sleep.\"</td><td>Some people sleep worse, some sleep better. Timing and dose can often be adjusted with the prescriber.</td></tr>"
  "<tr><td>\"A lie-in at the weekend helps catch up.\"</td><td>Long lie-ins push the body clock later, which makes Sunday night and Monday morning even harder.</td></tr>"
  "<tr><td>\"Being tired in the day is just part of ADHD.\"</td><td>It might be poor sleep, sleep apnoea, low iron or low mood. It is worth checking with a doctor.</td></tr>"
  "</tbody></table></div>"},
 {"id": "help", "heading": "When to get more help", "html":
  "<p>Speak to your GP or ADHD team if:</p><ul><li>sleep problems carry on for more than a few weeks despite good routines;</li><li>there is loud snoring, pauses in breathing or gasping in sleep;</li><li>there are uncomfortable feelings in the legs and an urge to move them at night;</li><li>you or your child are very sleepy in the day, or fall asleep at school or work;</li><li>sleep changed after ADHD medicine started or changed;</li><li>poor sleep comes with low mood, anxiety or feeling hopeless.</li></ul><p>If you have fallen asleep or nearly fallen asleep while driving, stop driving and speak to your doctor. Some sleep conditions must be reported to the DVLA.</p>"
  "<p class=\"notice\">If you or someone you care for is thinking about suicide or self-harm, get help now. Call 999 or go to A&amp;E in an emergency. You can call NHS 111, contact Samaritans any time on 116 123, text SHOUT to 85258, or (for under-19s) call Childline on 0800 1111.</p>"
  "<p>More about ADHD: <a href=\"/families/inattentive-adhd/\">inattentive ADHD</a>, <a href=\"/families/combined-adhd/\">combined ADHD</a>, <a href=\"/families/hyperactive-impulsive-adhd/\">hyperactive-impulsive ADHD</a> and <a href=\"/families/executive-functioning-adhd/\">executive functioning</a>.</p>"},
]

guide = {
 "id": "adhd-and-sleep",
 "parent": "families",
 "group": "adhd",
 "label": "Guide for individuals and families",
 "title": "ADHD and sleep: a guide for children, teens and adults",
 "metaTitle": "ADHD and sleep problems in children and adults: causes, routines and medication (UK) | ND Resources",
 "description": "A plain-language UK guide to ADHD and sleep: why ADHD makes sleep hard (late body clock, racing mind, restlessness, medicine timing), other causes to check for, what helps children and adults, CBT-I, and medication options including melatonin.",
 "lede": "Tired but wide awake? Sleep problems are very common with ADHD. This guide explains why the ADHD brain struggles to switch off, what else to check for, and what helps, from routines and morning light to medication.",
 "checked": "29 November 2026",
 "checkedNote": "Based on NICE guideline NG87, NHS medicines information, UK medicine licences and published research, summarised in plain language. Not medical advice.",
 "go": "Read the guide",
 "summary": [
  "Sleep problems are very common in ADHD. A late body clock, a racing mind, a restless body and finding it hard to stop all play a part.",
  "ADHD medicine can make sleep worse or better. Timing and dose can be reviewed with the prescriber.",
  "Check for other causes too: restless legs and low iron, snoring or sleep apnoea, anxiety, autism, caffeine and screens.",
  "A fixed wake-up time, morning light and a calm, visual bedtime routine come first. CBT-I helps adults. Melatonin is a UK prescription medicine that can help when routines are not enough."
 ],
 "books": [],
 "booksHeading": "Books that can help",
 "booksIntro": "Books from the shop about sleep and ADHD for children, teens, parents and adults. Open a book to see details and buy it on Amazon UK.",
 "carousel": True,
 "bookGroups": [
  {"heading": "For children and teens", "note": "Practical, friendly guides to calming a busy mind at night.", "ids": ["what-to-do-when-you-dread-your-bed", "goodnight-mind-for-teens", "my-amazing-adhd-brain", "the-survival-guide-for-kids-with-adhd"]},
  {"heading": "For parents and carers", "note": "Sleep plans and ADHD parenting.", "ids": ["sleep-better-durand", "taking-charge-of-adhd", "parenting-children-with-adhd", "adhd-what-every-parent-needs-to-know"]},
  {"heading": "For adults", "note": "Quieting the mind at night, and understanding sleep.", "ids": ["goodnight-mind", "quiet-your-mind-and-get-to-sleep", "taking-charge-of-adult-adhd", "how-to-adhd", "adhd-2-0"]}
 ],
 "shopLink": {"url": "/shop/sleep/", "label": "See all sleep and comfort products"},
 "sections": sections,
 "sources": [
  {"title": "NICE (2018, updated 2019). Attention deficit hyperactivity disorder: diagnosis and management (NG87)", "url": "https://www.nice.org.uk/guidance/ng87"},
  {"title": "NHS. About melatonin", "url": "https://www.nhs.uk/medicines/melatonin/about-melatonin/"},
  {"title": "NHS. How and when to take melatonin", "url": "https://www.nhs.uk/medicines/melatonin/how-and-when-to-take-melatonin/"},
  {"title": "Electronic Medicines Compendium. Adaflex (melatonin) tablets: summary of product characteristics", "url": "https://www.medicines.org.uk/emc/product/13629/smpc"},
  {"title": "Cortese and colleagues (2009). Sleep in children with ADHD: meta-analysis of subjective and objective studies. JAACAP", "url": "https://pubmed.ncbi.nlm.nih.gov/19625983/"},
  {"title": "Van Veen and colleagues (2010). Delayed circadian rhythm in adults with ADHD and chronic sleep-onset insomnia. Biological Psychiatry", "url": "https://pubmed.ncbi.nlm.nih.gov/20163790/"},
  {"title": "Review (2013). Circadian rhythm and sleep in adults with ADHD", "url": "https://pubmed.ncbi.nlm.nih.gov/24117273/"},
  {"title": "Fargason and colleagues (2017). Correcting delayed circadian phase with bright light therapy predicts improvement in ADHD symptoms: a pilot study", "url": "https://pubmed.ncbi.nlm.nih.gov/28327443/"},
  {"title": "Weiss and colleagues (2006). Sleep hygiene and melatonin treatment for children and adolescents with ADHD and initial insomnia", "url": "https://pubmed.ncbi.nlm.nih.gov/16670647/"},
  {"title": "Hoebert and colleagues (2009). Long-term follow-up of melatonin treatment in children with ADHD and chronic sleep onset insomnia", "url": "https://pubmed.ncbi.nlm.nih.gov/19486273/"},
  {"title": "Ekholm and colleagues (2020). A randomized controlled study of weighted chain blankets for insomnia in psychiatric disorders", "url": "https://pubmed.ncbi.nlm.nih.gov/32536366/"},
  {"title": "NICE (2022). Sleepio to treat insomnia and insomnia symptoms (MTG70)", "url": "https://www.nice.org.uk/guidance/mtg70"}
 ],
 "productsHeading": "Products that can help",
 "productsIntro": "Sleep and wind-down tools many families and adults with ADHD use. Talk to your GP or ADHD team if sleep problems carry on.",
 "productGroups": [
  {"heading": "Morning light and wake-up clocks", "note": "Help steady a late body clock, and show children when it is time to get up.", "ids": ["lumie-bodyclock-spark-100-wake-up-light", "philips-smartsleep-wake-up-light", "hatch-restore-3-sunrise-alarm-and-sound-machine", "tommee-tippee-groclock-sleep-trainer"]},
  {"heading": "Wind down", "note": "Routines you can see, and soft evening light.", "ids": ["2-in-1-morning-bedtime-routine-chart", "auxmir-dimmable-touch-bedside-lamp"]},
  {"heading": "Dark and quiet", "note": "Block out light and noise.", "ids": ["myhalos-blackout-sleep-mask", "manta-sleep-mask", "marpac-dohm-classic-white-noise-machine", "loop-quiet-2-ear-plugs-sleep"]},
  {"heading": "Calming weight", "note": "Some people find gentle pressure comforting. Follow age and weight advice.", "ids": ["brentfords-weighted-blanket-adult-6kg", "silentnight-kids-weighted-blanket-3kg", "sleepymoon-weighted-shoulder-wrap-1-35kg"]}
 ]
}

def isbn10(i13):
    core = i13[3:12]; s = sum((10 - k) * int(c) for k, c in enumerate(core)); c = (11 - s % 11) % 11
    return core + ("X" if c == 10 else str(c))

def book(id, title, subtitle, author, publisher, edition, aud, topic, best, colour, summary, isbn):
    return {"id": id, "kind": "book", "title": title, "subtitle": subtitle, "author": author, "publisher": publisher, "edition": edition,
            "type": "Book", "format": "Printed book, sold by Amazon UK", "audience": aud, "topic": topic, "bestFor": best,
            "tags": ["ADHD", "Sleep"], "coverColor": colour, "summary": summary, "isbn": isbn,
            "buy": [{"retailer": "amazon", "url": f"https://www.amazon.co.uk/dp/{isbn10(isbn)}?tag=ndresources-21"}],
            "previews": [], "coverUrls": [f"https://images.thenile.io/r1000/{isbn}.jpg"]}

new_books = [
 book("what-to-do-when-you-dread-your-bed", "What to Do When You Dread Your Bed", "A Kid's Guide to Overcoming Problems with Sleep", "Dawn Huebner", "Magination Press", "2008", ["children", "parents"], "ADHD and sleep: children", "Children aged 6 to 12, read with a grown-up", "teal", "A CBT-based workbook that helps children understand sleep and learn skills to settle a busy or worried mind at bedtime.", "9781433803185"),
 book("goodnight-mind-for-teens", "Goodnight Mind for Teens", "Skills to Help You Quiet Noisy Thoughts and Get the Sleep You Need", "Colleen E. Carney", "New Harbinger", "2020", ["children", "parents"], "ADHD and sleep: teenagers", "Teenagers", "brown", "A practical CBT-I guide for teenagers on calming a racing mind, shifting a late body clock and getting enough sleep.", "9781684034383"),
 book("goodnight-mind", "Goodnight Mind", "Turn Off Your Noisy Thoughts and Get a Good Night's Sleep", "Colleen E. Carney, Rachel Manber", "New Harbinger", "2013", ["adults"], "ADHD and sleep: adults", "Adults with a busy mind at night", "teal", "A short, practical guide from sleep psychologists to quieting a busy mind at bedtime, based on CBT for insomnia.", "9781608826186"),
 book("quiet-your-mind-and-get-to-sleep", "Quiet Your Mind and Get to Sleep", "Solutions to Insomnia for Those with Depression, Anxiety or Chronic Pain", "Colleen E. Carney, Rachel Manber", "New Harbinger", "2009", ["adults"], "ADHD and sleep: adults", "Adults with insomnia and anxiety or low mood", "mustard", "A CBT-I workbook for people whose sleep problems come with anxiety, low mood or pain.", "9781572246270"),
 book("sleep-better-durand", "Sleep Better!", "A Guide to Improving Sleep for Children with Special Needs (revised edition)", "V. Mark Durand", "Paul H. Brookes", "2014", ["parents", "professionals"], "ADHD and sleep: parents", "Parents of neurodivergent children", "brown", "Step-by-step sleep plans for parents of children with ADHD, autism and other additional needs, covering bedtime battles, night waking and early rising.", "9781598572940"),
]

for b in new_books:
    products = [p for p in products if p["id"] != b["id"]] + [b]
guides = [g for g in guides if g["id"] != guide["id"]]
# ADHD guides in order: inattentive, combined, hyperactive-impulsive, then sleep
idx = max(i for i, g in enumerate(guides) if g.get("group") == "adhd")
guides.insert(idx + 1, guide)
pid = {p["id"] for p in products}
missing = [i for gr in guide["bookGroups"] + guide["productGroups"] for i in gr["ids"] if i not in pid]
assert not missing, missing
json.dump(guides, open(G, "w"), indent=2, ensure_ascii=False); open(G, "a").write("\n")
json.dump(products, open(P, "w"), indent=2, ensure_ascii=False); open(P, "a").write("\n")
print("ok", len(guides), len(products))
