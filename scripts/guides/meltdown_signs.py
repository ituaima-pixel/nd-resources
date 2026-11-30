"""Adds the family guide on warning signs before a meltdown in children
(group "emotions", placed after meltdowns-and-neurodivergence). Rerunning replaces the guide.
Run: python3 scripts/guides/meltdown_signs.py"""
import json, re
G = "site/guides.json"; P = "site/products.json"
guides = json.load(open(G)); products = json.load(open(P))
GID = "meltdown-warning-signs"

def fig(name, alt, cap):
    return f'<figure class="illus"><img src="/images/illustrations/{name}.svg" alt="{alt}" width="480" height="300" loading="lazy"><figcaption>{cap}</figcaption></figure>'

def table(label, head, rows, cls="fit"):
    h = "".join(f'<th scope="col">{c}</th>' for c in head)
    b = "".join("<tr><th scope=\"row\">" + r[0] + "</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div class="table-wrap" tabindex="0" role="region" aria-label="{label}"><table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def checks(items):
    return '<ul class="checklist">' + "".join(f"<li><span>{i}</span></li>" for i in items) + "</ul>"

sections = [
 {"id": "why", "heading": "Why the warning signs matter", "html":
  "<p>Most meltdowns do not come out of nowhere. Stress builds up first, and a child's body and behaviour usually start to change before the meltdown itself. The National Autistic Society says many autistic people \"show signs of distress prior to a meltdown\", sometimes called the <strong>rumble stage</strong>.</p>"
  "<p>Schools and NHS teams often describe distress as a cycle: calm, a trigger, rising agitation, the peak, then calming down and recovery. This idea comes from Geoff Colvin's work on the escalation cycle, which many UK schools use. The message is the same in all of them: <strong>the earlier you notice, the easier it is to help</strong>.</p>"
  + fig("meltdown-signs-volume", "Four steps rise from left to right: calm, early signs, rumble and meltdown. A banner over early signs and rumble says this is the best time to help.", "Signs usually start small. Helping at the early signs or rumble stage takes far less than helping at the peak.") +
  "<p>Once a child is in a full meltdown, the thinking part of their brain is offline and the job is mostly to keep everyone safe. In the early stages they can still hear you, take a break, or accept a snack or a hug. That is why learning <em>your</em> child's signs is one of the most useful things you can do.</p>"
  "<p>This guide is about the warning signs. For what meltdowns are, their causes, and what helps during and after, see our main guide to <a href=\"/families/meltdowns-and-neurodivergence/\">meltdowns in autism, ADHD and neurodivergence</a>.</p>"},

 {"id": "common", "heading": "Common early warning signs", "html":
  "<p>Every child is different, and most children have a few signs that show up again and again. These are some of the most common ones parents, teachers and autistic young people describe.</p>"
  + fig("meltdown-signs-body-clues", "A drawing of a child with labels for early warning signs: head, face, hands, feet, voice, eyes, tummy and body.", "Many warning signs show up in the body first.") +
  "<div class=\"compare\">"
  "<div><h3>In the body</h3>" + checks(["a red, hot or very pale face", "sweating, or hands that feel cold", "a tummy ache, feeling sick, or suddenly needing the toilet", "a headache, or holding their head", "tense shoulders, clenched fists or jaw", "breathing faster, or holding their breath", "biting nails, picking skin or chewing clothes"]) + "</div>"
  "<div><h3>Voice and words</h3>" + checks(["talking louder and faster, or going very quiet", "answers getting shorter, or no answer at all", "asking the same question again and again", "scripting or repeating lines more than usual", "losing words they usually use", "saying \"I don't care\", \"I hate this\" or \"go away\"", "asking to leave, or asking \"when are we going?\""]) + "</div>"
  "<div><h3>Movement and stimming</h3>" + checks(["more stimming: flapping, rocking, spinning, humming", "or stimming suddenly <strong>stopping</strong>", "pacing, bouncing, kicking chairs or fidgeting", "crashing into things or seeking rough play", "covering ears or eyes, pulling a hood up", "hiding under a table, behind a sofa or in a den", "edging towards the door, or running off"]) + "</div>"
  "<div><h3>Behaviour and mood</h3>" + checks(["snapping, arguing or saying no to everything", "becoming bossy or very rigid about rules and routines", "getting silly, giggly or over-excited", "clinging to you, or pushing you away", "refusing food, or only wanting one safe food", "dropping a favourite game or toy", "tearful over small things"]) + "</div>"
  "</div>"
  "<p>No single sign means a meltdown is coming. A child who paces may just be thinking. What matters is <strong>a change from how your child usually is</strong>, and signs that tend to come together before hard moments.</p>"},

 {"id": "timing", "heading": "Days, hours and minutes before", "html":
  "<p>Some signs show up just before a meltdown. Others show up much earlier, as the stress bucket slowly fills. Noticing the slower signs gives you the most time to help.</p>"
  + table("Warning signs by how long before a meltdown", ["", "What you might notice", "What it can tell you"], [
    ["Days before", "Worse sleep, eating less, more tired, more rigid, more tics or stims, more rows over small things, not wanting to go to school or clubs", "The bucket is already filling. Lighten the week: fewer plans, more rest, extra warning about changes."],
    ["Hours before", "Shorter fuse, avoiding things, extra clingy, more questions about what is happening next, wanting their room or screens, more sensory seeking or avoiding", "Today is a high-risk day. Cut demands, protect food and rest, and plan an easy evening."],
    ["Minutes before", "Pacing, covering ears, voice changing, trying to escape, refusing, hitting out at objects, \"I can't\", tears", "The rumble stage. Stop talking, lower noise and light, offer the way out and stay calm."],
  ]) +
  "<p>Many parents say the clearest signs come <strong>after school</strong>. A child who holds it together all day (often called masking) may come home already full. Watch the first hour at home closely, and keep it quiet and low-demand. Our guide to <a href=\"/families/masking-or-social-skills/\">masking or learning social skills</a> explains why.</p>"},

 {"id": "quiet", "heading": "Quiet signs that are easy to miss", "html":
  "<p>Not every child gets louder. Some go quieter, and their distress is easy to miss or even praise as \"good behaviour\". Watch for:</p>"
  + checks(["Going very still, quiet or \"too good\", doing what they are told without the usual chat", "Saying \"I'm fine\" in a flat voice, or smiling while looking frozen", "Stimming stopping, when it usually helps them", "Staring into space, not answering their name, or looking spaced out", "Slowing right down, or seeming unable to start anything", "Withdrawing to their room, under a blanket, or into a book or game for hours", "Losing speech, or only nodding and pointing"]) +
  "<p>These can be signs of a coming <strong>shutdown</strong>, which is the quiet version of a meltdown. Shutdowns come from the same overload and need the same care: less input, no pressure to talk, and time. Girls, and children who have learned to mask, are especially likely to show these quiet signs at school.</p>"},

 {"id": "differences", "heading": "How signs can differ", "html":
  "<h3>Autism</h3><p>Warning signs often involve more repetitive behaviour or a stronger need for sameness: more stimming, repeating questions or scripts, lining things up, getting upset if anything is moved, or covering ears as sensory input feels painful. Some children lose speech as stress rises.</p>"
  "<h3>ADHD</h3><p>Emotions in ADHD can rise very fast, so the warning window may be seconds rather than minutes. A 2014 review by Philip Shaw and colleagues found emotional dysregulation in about 25% to 45% of children with ADHD. Early signs can look like getting more restless, impulsive, loud or silly, saying they are bored, or reacting strongly to feeling criticised or left out. Being pulled away from something they are hyperfocused on, like a game, is a very common flashpoint.</p>"
  "<h3>PDA (demand avoidance)</h3><p>For children with a PDA profile, rising anxiety often shows first as <strong>avoiding demands</strong>. The PDA Society describes strategies such as distracting you, making excuses, negotiating, withdrawing into fantasy or role play, saying their body can't do it (\"my legs don't work\"), or trying to take control of everyone around them. These are signs of anxiety, not naughtiness. Lowering demands at this stage often prevents the meltdown.</p>"
  "<h3>Children who speak few or no words</h3><p>Signs may be more physical: more vocal sounds, biting their hand, head-banging, pushing people away, dropping to the floor, or changes in sleep and eating. A sudden change in behaviour can also be a sign of <strong>pain or illness</strong>, such as constipation, toothache, an ear infection, reflux or period pain, so it is worth checking with your GP or dentist. The free <a href=\"https://www.stoswaldsuk.org/how-we-help/we-educate/education/resources/distress-and-discomfort-assessment-tool-disdat/\" target=\"_blank\" rel=\"noopener\">Distress and Discomfort Assessment Tool (DisDAT)</a> was made for exactly this: recording how a person looks when content and when distressed.</p>"
  "<h3>By age</h3>"
  + table("Warning signs at different ages", ["", "Signs you might see"], [
    ["Toddlers and pre-school", "More crying and clinging, dropping to the floor, more mouthing or chewing, more spinning or crashing, refusing food, losing words they usually use"],
    ["Primary school", "Tummy aches before school, silliness, arguing about rules, needing to control games, hiding under tables, repeating questions, \"I'm bored\""],
    ["Teenagers", "Going to their room, headphones on, one-word answers, sarcasm or irritability, more screen time, skipping meals, sleep changes, \"leave me alone\""],
  ])},

 {"id": "misread", "heading": "Signs that get mistaken for bad behaviour", "html":
  "<p>Many warning signs look like rudeness or defiance from the outside. If adults respond with consequences, the stress goes up and a meltdown becomes more likely. It helps to ask \"what is my child's behaviour telling me?\"</p>"
  + table("Behaviour that can be a warning sign, and what may be going on", ["What it can look like", "What may be going on"], [
    ["Refusing, arguing, \"No!\"", "Too many demands, or feeling out of control"],
    ["Ignoring you", "Words are hard to process when stressed"],
    ["Laughing or being silly", "Nervous energy or overload, especially with ADHD"],
    ["Running off", "Escaping noise, crowds or a demand"],
    ["Rude words or swearing", "Can't find the words for big feelings"],
    ["Being bossy about rules", "Needing things to feel predictable and safe"],
    ["\"I'm fine\" and very quiet", "Masking, or heading towards a shutdown"],
    ["Clingy or whiny", "Needs your help to calm down"],
  ]) +
  "<p>This does not mean anything goes. It means the first step is lowering the stress, and the talk about what happened comes later, when everyone is calm.</p>"},

 {"id": "find", "heading": "How to work out your child's own signs", "html":
  "<p>Your child's signs are personal, and they change as children grow. These steps help you build a clear picture.</p><ol class=\"steps\">"
  "<li><span><strong>Think back.</strong> Pick the last two or three meltdowns. What did you notice an hour before? Ten minutes before? What was the day like?</span></li>"
  "<li><span><strong>Watch for two weeks.</strong> Use our free <a href=\"/downloads/warning-signs-watch-sheet.pdf\" download>warning signs watch sheet</a> to tick the signs you see and note what happened next. Patterns usually show up quickly.</span></li>"
  "<li><span><strong>Ask other people.</strong> Teachers, grandparents, childminders and brothers or sisters may notice different signs, especially if your child masks.</span></li>"
  "<li><span><strong>Ask your child, when calm.</strong> Many children can't describe feelings, but they can point to where their body feels funny, pick a picture or colour, or draw it. Our <a href=\"/downloads/body-detective.pdf\" download>body detective sheet</a> is made for this.</span></li>"
  "<li><span><strong>Give the stages names.</strong> Use colours, numbers or your child's own words, like green, amber and red, or a 1 to 5 scale. Tools such as <em>The Incredible 5-Point Scale</em> and <em>The Zones of Regulation</em> are popular for this.</span></li>"
  "<li><span><strong>Agree a signal.</strong> A word, card or hand sign that means \"I'm getting full\" and always gets a break, no questions asked.</span></li>"
  "<li><span><strong>Write it down and share it.</strong> One page with your child's signs and what helps, for home, school and clubs. Our <a href=\"/downloads/early-warning-signs.pdf\" download>early warning signs</a> and <a href=\"/downloads/calm-plan.pdf\" download>calm plan</a> sheets work well for this.</span></li>"
  "<li><span><strong>Look again every few months.</strong> Signs change with age, puberty, new schools and new medication.</span></li></ol>"},

 {"id": "respond", "heading": "What to do when you spot the signs", "html":
  "<p>The aim at this stage is to <strong>empty the bucket a little</strong>, not to fix everything or get to the bottom of it. Try one or two of these, calmly:</p>"
  + table("What to try when you see early warning signs", ["Try", "For example"], [
    ["Pause the demand", "\"Let's leave that for now.\" Homework, getting dressed or tidying can wait."],
    ["Use fewer words", "Short, slow and quiet. Swap questions for statements."],
    ["Lower the input", "Ear defenders, dim the lights, turn off the TV, move away from the crowd."],
    ["Offer the way out", "The agreed break card, the den, a walk outside, the car."],
    ["Check the basics", "A snack, a drink, the toilet, taking off a scratchy jumper."],
    ["Move the body", "A walk, the trampoline, carrying the shopping, jumping, a tight hug if they like it."],
    ["Offer two calm choices", "\"Headphones or the den?\" Choices give back a sense of control."],
    ["Turn to an interest", "A favourite video, toy, fact or game can help a brain reset."],
    ["Stay close and calm", "\"I can see it's a lot. I'm here.\" Your calm helps their body calm."],
  ]) +
  "<h3>Try to avoid</h3>" + checks(["Asking \"what's wrong?\" over and over. Many children can't answer when stressed.", "Counting to three, threats or warnings about consequences", "Long explanations or reasoning", "Insisting they finish the task first", "Bargaining with big rewards, which can add pressure", "Lots of people watching or joining in"]) +
  "<p>Sometimes a meltdown happens anyway, even when you did everything right. That is not a failure. For what helps during and after, see the <a href=\"/families/meltdowns-and-neurodivergence/#during\">during a meltdown</a> section of our main guide.</p>"},

 {"id": "no-signs", "heading": "When there seem to be no warning signs", "html":
  "<p>Some parents say their child goes from fine to meltdown in a second. Often there were signs, but they were very small, very fast, or hidden. Common reasons:</p><ul>"
  "<li><strong>Hard-to-read body signals.</strong> Some children find it hard to notice hunger, tiredness, pain or rising stress in their own bodies (this is called <strong>interoception</strong>), or to name feelings (<strong>alexithymia</strong>). A 2019 review by Emma Kinnaird and colleagues found about half of autistic people in the studies had high levels of alexithymia, compared with about 1 in 20 people without autism. If a child can't feel stress building, they can't ask for help early. Our guide to <a href=\"/families/movement-and-body-senses/\">movement and body senses</a> has ideas for building body awareness.</li>"
  "<li><strong>Masking.</strong> The signs were held in all day, and the meltdown came out where the child felt safe.</li>"
  "<li><strong>A full bucket.</strong> The signs were earlier in the day or week, such as poor sleep or a hard morning, so the final trigger was tiny.</li>"
  "<li><strong>ADHD speed.</strong> Feelings can go from 0 to 10 very fast.</li>"
  "<li><strong>Pain or illness.</strong> Especially in children who speak few words.</li></ul>"
  "<p>Keeping a <a href=\"/downloads/meltdown-triggers-diary.pdf\" download>meltdown diary</a> for a few weeks often uncovers early signs nobody had spotted.</p>"},

 {"id": "kids", "heading": "For children: be a body detective", "html":
  "<div class=\"kid-zone\"><p class=\"kid-intro\">This part is for you. You can read it on your own, or with a grown-up.</p>"
  "<p>Sometimes feelings get so big that they come out as a meltdown. That is not your fault, and you are not in trouble. But your body usually gives you <strong>clues</strong> before the feelings get too big. If you learn your clues, you can get help sooner.</p>"
  + fig("meltdown-signs-detective", "A magnifying glass looks at a tummy with a knot in it. Clue cards say: My body: hot face, tight tummy, fast heart. My thoughts: too much, I want to go. What I do: flap or fidget more, hide, get shouty.", "Detectives look for clues. You can look for clues in your own body.") +
  "<h3>Look for your clues</h3><ul>"
  "<li><strong>Body clues:</strong> Does your face get hot? Does your tummy feel tight? Does your heart beat fast? Do your hands want to squeeze?</li>"
  "<li><strong>Thinking clues:</strong> Do you think \"this is too much\" or \"I want to go home\"? Do noises suddenly feel too loud?</li>"
  "<li><strong>Doing clues:</strong> Do you flap, fidget or bounce more? Do you want to hide, or shout, or run?</li></ul>"
  "<h3>When you spot a clue</h3><ul>"
  "<li>Use your <strong>break card</strong> or secret signal.</li>"
  "<li>Go to your <strong>calm place</strong>, or put your headphones on.</li>"
  "<li>Squeeze a fidget, jump, push against a wall, or have a drink.</li>"
  "<li>Tell a grown-up: <em>\"I'm getting full.\"</em> You don't have to explain why.</li></ul>"
  "<p>Print the <a href=\"/downloads/body-detective.pdf\" download>body detective sheet</a> and fill it in with a grown-up you trust. Everyone's clues are different, and yours are worth knowing.</p></div>"},

 {"id": "school", "heading": "Sharing the signs with school", "html":
  "<p>School staff can only help early if they know what to look for. Children often show different signs at school, or hide them, so share what you know and ask what they see.</p><ul>"
  "<li><strong>Give school a one-page profile</strong> of your child's warning signs and what helps. Some schools call this a pupil passport.</li>"
  "<li><strong>Ask for an agreed exit card</strong> and a quiet place your child can go without asking twice.</li>"
  "<li><strong>Ask for a quick daily note</strong> on how full the day was, so you can plan a gentle evening after a hard day.</li>"
  "<li><strong>Ask about warnings before changes</strong>, like a supply teacher, a fire drill or a trip.</li>"
  "<li>In England, the <strong>SENCo</strong> can add these to your child's SEN support plan, or an EHCP if they have one.</li></ul>"
  "<p>If school says your child is \"fine\" but home is hard, share what you see at home. It is a very common pattern, and it still needs support.</p>"},

 {"id": "downloads", "heading": "Free downloads", "html":
  "<p>Original worksheets to print and fill in. Free, no sign-up.</p><ul>"
  "<li><a href=\"/downloads/warning-signs-watch-sheet.pdf\" download><strong>Warning signs watch sheet</strong></a> (PDF): for parents and carers. Tick the signs you notice over two weeks and spot your child's patterns.</li>"
  "<li><a href=\"/downloads/body-detective.pdf\" download><strong>Body detective</strong></a> (PDF): for children to fill in with a grown-up. Draw your body clues and make your own 1 to 5 feelings scale.</li>"
  "<li><a href=\"/downloads/meltdown-warning-signs-pack.pdf\" download><strong>Both sheets in one pack</strong></a> (PDF).</li>"
  "<li>More sheets on our <a href=\"/families/meltdowns-and-neurodivergence/#downloads\">meltdowns guide</a>: diary, early warning signs, calm plan and stress bucket.</li></ul>"
  "<h3>Free guides from trusted organisations</h3><ul>"
  "<li><a href=\"https://www.autism.org.uk/advice-and-guidance/behaviour/meltdowns/all-audiences\" target=\"_blank\" rel=\"noopener\">Meltdowns: a guide for all audiences</a> (National Autistic Society)</li>"
  "<li><a href=\"https://www.leicspart.nhs.uk/autism-space/health-and-lifestyle/meltdowns-and-shutdowns/\" target=\"_blank\" rel=\"noopener\">What are autistic meltdowns and shutdowns?</a> (Leicestershire Partnership NHS Trust, Autism Space)</li>"
  "<li><a href=\"https://www.cambspborochildrenshealth.nhs.uk/services/cambridgeshire-community-paediatrics/after-assessment-of-autism/common-issues/behaviour/understanding-phases/\" target=\"_blank\" rel=\"noopener\">Understanding the phases of distressed behaviour</a> (Cambridgeshire and Peterborough NHS children's health)</li>"
  "<li><a href=\"https://www.pdasociety.org.uk/what-is-pda/about-demand-avoidance/\" target=\"_blank\" rel=\"noopener\">About demand avoidance</a> (PDA Society)</li>"
  "<li><a href=\"https://www.stoswaldsuk.org/how-we-help/we-educate/education/resources/distress-and-discomfort-assessment-tool-disdat/\" target=\"_blank\" rel=\"noopener\">Distress and Discomfort Assessment Tool (DisDAT)</a> (St Oswald's Hospice), for people who communicate without words</li></ul>"},

 {"id": "help", "heading": "When to get more help", "html":
  "<p>Talk to your GP, health visitor, school SENCo or your child's care team if meltdowns are becoming more frequent or intense, if your child or others are getting hurt, if you notice a sudden change in behaviour that might be pain or illness, or if your child seems low, anxious or is refusing school. An occupational therapist can help with sensory needs and body awareness.</p>"
  "<p class=\"notice\">If anyone is in danger right now, call 999. For urgent medical advice call NHS 111. Children and young people can talk to Childline free on 0800 1111.</p>"},
]

guide = {
 "id": GID,
 "parent": "families",
 "group": "emotions",
 "label": "Guide for parents and carers",
 "title": "Warning signs before a meltdown in children",
 "metaTitle": "Meltdown warning signs in children: what to look for | ND Resources",
 "description": "A plain-language UK guide to the early warning signs before a meltdown in autistic, ADHD and PDA children: body, voice and behaviour signs, quiet signs of shutdown, signs that look like bad behaviour, how to find your child's own signs, and what to do. Free printable worksheets.",
 "lede": "Most meltdowns have a build-up. If you can spot your child's early warning signs, you can often help before things boil over. This guide explains what to look for, how signs differ, and what to do when you see them, with free sheets to print.",
 "checked": "30 November 2026",
 "checkedNote": "Based on UK guidance and published research, summarised in plain language. Not medical advice.",
 "go": "Read the guide and get the worksheets",
 "download": {"url": "/downloads/meltdown-warning-signs-pack.pdf", "label": "Download the free worksheets (PDF)", "note": "2 printable sheets. Free, no sign-up"},
 "summary": [
  "Most meltdowns have a build-up, often called the rumble stage. Spotting it early makes it much easier to help.",
  "Signs show up in the body, voice, movement and behaviour. What matters is a change from how your child usually is.",
  "Some signs are quiet: going still, \"I'm fine\", or stimming stopping. These can mean a shutdown is coming.",
  "Many warning signs look like defiance. Lowering stress first works better than consequences.",
  "Watch, ask others, ask your child when calm, give the stages names, and share the signs with school."
 ],
 "books": [],
 "booksHeading": "Books that can help",
 "booksIntro": "Books from the shop on spotting stress early, body signals and big feelings. Open a book to see details and buy it on Amazon UK.",
 "carousel": True,
 "bookGroups": [
  {"heading": "Seeing the build-up", "note": "For parents and carers: reading behaviour as stress, and helping early.",
   "ids": ["no-more-meltdowns", "managing-meltdowns", "beyond-behaviors", "the-explosive-child", "raising-kids-with-big-baffling-behaviors", "brain-body-parenting", "your-child-is-not-broken", "help-your-child-deal-with-stress-and-thrive", "the-whole-brain-child"]},
  {"heading": "Body signals and feelings scales", "note": "Interoception, the 5-point scale and the Zones of Regulation for naming the stages.",
   "ids": ["the-incredible-5-point-scale", "the-zones-of-regulation", "interoception-how-i-feel", "listening-to-my-body", "interoception-and-regulation", "exploring-feelings"]},
  {"heading": "Books for children", "note": "Stories and workbooks about big, angry and worried feelings.",
   "ids": ["a-volcano-in-my-tummy", "the-red-beast", "starving-the-anger-gremlin", "when-my-worries-get-too-big", "why-does-izzy-cover-her-ears", "can-i-tell-you-about-pda"]},
  {"heading": "PDA and demand avoidance", "note": "When avoiding demands is the first warning sign.",
   "ids": ["low-demand-parenting", "cant-not-wont", "declarative-language-handbook", "the-family-experience-of-pda"]}
 ],
 "productGroups": [
  {"heading": "Naming the stages", "note": "Colour scales and feelings tools to help children show you how full they are, before they have the words.",
   "ids": ["colour-coded-emotional-regulation-keychain-4-mood-discs", "feelings-wheel-10-6-inch-large", "learning-resources-big-feelings-pineapple", "emotions-face-feelings-fan-flash-cards"]},
  {"heading": "A quick way to calm early", "note": "Things to reach for at the first signs: less noise, a den, something to squeeze or watch.",
   "ids": ["alpine-muffy-kids-ear-defenders-25-db-ages-up-to-16", "loop-engage-kids-2-ear-plugs-6-12-yrs", "pop-up-mini-sensory-tent-blackout", "learning-resources-cool-down-cubes-sensory-fidget-set", "the-twiddlers-liquid-motion-timers-5-pack"]}
 ],
 "shopLink": {"url": "/shop/parents/", "label": "See all books for parents and carers"},
 "sections": sections,
 "sources": [
  {"title": "National Autistic Society. Meltdowns: a guide for all audiences", "url": "https://www.autism.org.uk/advice-and-guidance/behaviour/meltdowns/all-audiences"},
  {"title": "Leicestershire Partnership NHS Trust, Autism Space. What are autistic meltdowns and shutdowns?", "url": "https://www.leicspart.nhs.uk/autism-space/health-and-lifestyle/meltdowns-and-shutdowns/"},
  {"title": "Cambridgeshire and Peterborough NHS children's health. Understanding phases", "url": "https://www.cambspborochildrenshealth.nhs.uk/services/cambridgeshire-community-paediatrics/after-assessment-of-autism/common-issues/behaviour/understanding-phases/"},
  {"title": "Staffordshire County Council graduated response toolkit. Appropriate responses to the seven phases of the escalation cycle", "url": "https://www.staffordshire.gov.uk/Education/Access-to-learning/Graduated-response-toolkit/School-toolkit/Appropriate-responses-to-the-seven-phases-of-the-escalation-cycle.aspx"},
  {"title": "Colvin and Scott (2015). Managing the cycle of acting-out behavior in the classroom (2nd edition). Corwin", "url": "https://www.sagepub.com/books/Book243522"},
  {"title": "Phung, Penner, Pirlot and Welch (2021). What I wish you knew: insights on burnout, inertia, meltdown, and shutdown from autistic youth. Frontiers in Psychology, 12, 741421", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8595127/"},
  {"title": "Shaw, Stringaris, Nigg and Leibenluft (2014). Emotion dysregulation in attention deficit hyperactivity disorder. American Journal of Psychiatry, 171(3), 276–293", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC4282137/"},
  {"title": "Kinnaird, Stewart and Tchanturia (2019). Investigating alexithymia in autism: a systematic review and meta-analysis. European Psychiatry, 55, 80–89", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6331035/"},
  {"title": "Regnard et al. (2007). Understanding distress in people with severe communication difficulties: developing and assessing the Disability Distress Assessment Tool (DisDAT). Journal of Intellectual Disability Research, 51(4), 277–292", "url": "https://durham-repository.worktribe.com/output/1291907"},
  {"title": "PDA Society. About demand avoidance", "url": "https://www.pdasociety.org.uk/what-is-pda/about-demand-avoidance/"}
 ],
 "related": ["meltdowns-and-neurodivergence", "emotions-autism-adhd", "masking-or-social-skills", "movement-and-body-senses"],
 "faq": [
  {"q": "What are the warning signs of a meltdown in a child?",
   "a": "Common signs include more stimming or fidgeting, pacing, covering ears, a louder or much quieter voice, repeating questions, refusing or snapping, a red face, tummy ache, and trying to leave. Every child is different, so it helps to watch for a change from how your child usually is."},
  {"q": "What is the rumble stage?",
   "a": "The rumble stage is the build-up before a meltdown, when stress is rising but the child can still be helped to calm. It is the best time to pause demands, lower noise and offer a break."},
  {"q": "Why does my child go from calm to meltdown with no warning?",
   "a": "Often the signs were small, fast or hidden. Children who find it hard to notice body signals, who mask at school, who have ADHD, or who are in pain may seem to have no warning. A diary over a few weeks often shows earlier signs."},
  {"q": "Can a child have a shutdown instead of a meltdown?",
   "a": "Yes. A shutdown is the quiet version: the child goes still, silent or switched off. Warning signs include going very quiet, saying they are fine in a flat voice, and stimming stopping."},
  {"q": "Should I tell school about my child's warning signs?",
   "a": "Yes. A one-page profile of the signs and what helps, an agreed exit card and a quiet place let staff help early. In England, the SENCo can add these to your child's support plan."}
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
idx = next(i for i, g in enumerate(guides) if g["id"] == "meltdowns-and-neurodivergence")
guides.insert(idx + 1, guide)

# Link from the main meltdowns guide
by = {g["id"]: g for g in guides}
md = by["meltdowns-and-neurodivergence"]
link = f"<p>For much more on this, including quiet signs, how signs differ in ADHD and PDA, and what to do when you see them, read our guide to <a href=\"/families/{GID}/\">warning signs before a meltdown in children</a>.</p>"
for s in md["sections"]:
    if s["id"] == "signs" and GID not in s["html"]:
        s["html"] += link
if GID not in md["related"]:
    md["related"] = [GID] + md["related"][:3]

pid = {p["id"] for p in products}
missing = [i for gr in guide["bookGroups"] + guide["productGroups"] for i in gr["ids"] if i not in pid]
assert not missing, missing
json.dump(guides, open(G, "w"), indent=2, ensure_ascii=False); open(G, "a").write("\n")
print("ok", len(guides))
