"""Illustrations for the second batch of guides (3 Dec 2026): Christmas, AuDHD,
burnout, benefits and early signs in toddlers. Run: python3 scripts/guides/batch2_svgs.py"""
import sys; sys.path.insert(0, "scripts/guides")
from top5_svgs import svg, head, txt, card, arrow, TEAL, INK, PAPER, AMBER, BROWN, SAND, MINT, RUST, GREY, SAGE, STONE

# 11 Christmas day plan
b = head("A Christmas Day plan, in pictures")
slots = [("9:00", "Stockings", "One present at a time", TEAL), ("10:30", "Quiet time", "Own room, no visitors", SAGE), ("1:00", "Lunch", "Safe foods are fine", AMBER), ("3:00", "Walk outside", "Fresh air, move", "#9fc3c0"), ("5:00", "Film", "Pyjamas welcome", BROWN)]
for i, (t, a, c, col) in enumerate(slots):
    y = 52 + i * 46
    b += card(24, y, 290, 40, PAPER, INK, 8) + f'<rect x="24" y="{y}" width="60" height="40" rx="8" fill="{col}"/>'
    b += txt(54, y + 25, [t], 12, PAPER if col != "#9fc3c0" else INK, "middle", True) + txt(96, y + 18, [a], 12.5, INK, bold=True) + txt(96, y + 33, [c], 11, GREY)
b += card(330, 52, 126, 132, MINT, TEAL) + txt(342, 74, ["Quiet room", "open all day:"], 12, TEAL, bold=True) + txt(342, 112, ["ear defenders,", "blanket, tablet,", "no questions", "asked"], 11.5)
b += f'<g transform="translate(393 236)"><path d="M0 -40l26 44h-14l18 30h-60l18-30h-14z" fill="{TEAL}"/><rect x="-6" y="34" width="12" height="12" fill="{BROWN}"/><circle cx="0" cy="-42" r="5" fill="{AMBER}"/></g>'
svg("christmas-day-plan", "A Christmas Day plan in pictures", "A visual timetable. 9:00 stockings, one present at a time. 10:30 quiet time in your own room with no visitors. 1:00 lunch, safe foods are fine. 3:00 walk outside. 5:00 film, pyjamas welcome. A note: a quiet room is open all day with ear defenders, a blanket and a tablet, no questions asked. A small Christmas tree.", SAND, b)

# 12 holiday battery
b = head("Energy across the holidays")
days = [("23 Dec", 80, "School ends"), ("24 Dec", 60, "Visitors"), ("25 Dec", 25, "Big day"), ("26 Dec", 50, "Rest day"), ("27 Dec", 30, "Family visit"), ("28 Dec", 65, "Quiet day")]
for i, (d, lvl, note) in enumerate(days):
    x = 30 + i * 72
    b += f'<rect x="{x}" y="70" width="48" height="150" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/><rect x="{x+16}" y="62" width="16" height="8" rx="2" fill="{INK}"/>'
    col = TEAL if lvl >= 50 else (AMBER if lvl >= 30 else RUST)
    h = 142 * lvl / 100
    b += f'<rect x="{x+4}" y="{216 - h:.0f}" width="40" height="{h:.0f}" rx="5" fill="{col}"/>'
    b += txt(x + 24, 240, [d], 12, INK, "middle", True) + txt(x + 24, 256, [note], 10.5, GREY, "middle")
b += txt(24, 284, ["Plan a quiet day after every busy one, so the battery can recharge."], 12, TEAL, bold=True)
svg("christmas-energy-battery", "Energy across the holidays", "Six batteries for 23 to 28 December. School ends: high. Visitors: lower. The big day: very low. Rest day: recharged to half. Family visit: low again. Quiet day: back up. Plan a quiet day after every busy one, so the battery can recharge.", STONE, b)

# 13 AuDHD tug of war
b = head("AuDHD: a tug of war inside")
b += f'<path d="M60 150H420" stroke="{BROWN}" stroke-width="6" stroke-linecap="round"/><rect x="232" y="138" width="16" height="24" fill="{RUST}"/>'
b += card(24, 60, 190, 64, PAPER, TEAL) + txt(36, 82, ["Autistic side wants:"], 12.5, TEAL, bold=True) + txt(36, 100, ["routine, sameness, quiet,", "deep focus on one thing"], 11.5)
b += card(266, 60, 190, 64, PAPER, AMBER) + txt(278, 82, ["ADHD side wants:"], 12.5, BROWN, bold=True) + txt(278, 100, ["novelty, change, buzz,", "lots of things at once"], 11.5)
b += f'<circle cx="60" cy="150" r="14" fill="{TEAL}"/><circle cx="420" cy="150" r="14" fill="{AMBER}"/>'
ex = [("Wants a plan", "but gets bored by it"), ("Needs quiet", "but craves stimulation"), ("Wants friends", "but finds people draining")]
for i, (a, c) in enumerate(ex):
    y = 186 + i * 32
    b += card(24, y, 432, 26, MINT if i % 2 == 0 else PAPER, "#d6d3c7", 6) + txt(150, y + 17, [a], 12, TEAL, "middle", True) + txt(330, y + 17, [c], 12, BROWN, "middle")
svg("audhd-tug-of-war", "AuDHD: a tug of war inside", "A rope pulled two ways. The autistic side wants routine, sameness, quiet and deep focus on one thing. The ADHD side wants novelty, change, buzz and lots of things at once. Examples: wants a plan but gets bored by it; needs quiet but craves stimulation; wants friends but finds people draining.", SAND, b)

# 14 AuDHD overlap
b = head("What autism and ADHD share, and where they differ")
b += f'<circle cx="170" cy="168" r="110" fill="{TEAL}" opacity=".18" stroke="{TEAL}" stroke-width="2"/><circle cx="310" cy="168" r="110" fill="{AMBER}" opacity=".22" stroke="{AMBER}" stroke-width="2"/>'
b += txt(110, 92, ["Autism"], 14, TEAL, "middle", True) + txt(370, 92, ["ADHD"], 14, BROWN, "middle", True)
b += txt(105, 140, ["Social", "communication", "differences", "", "Need for", "sameness"], 11.5, INK, "middle")
b += txt(375, 140, ["Impulsivity", "", "Restlessness", "", "Seeking", "novelty"], 11.5, INK, "middle")
b += txt(240, 118, ["Sensory", "differences", "Executive", "function", "Big emotions", "Sleep problems", "Masking"], 11.5, INK, "middle", True, 17)
svg("audhd-overlap", "What autism and ADHD share and where they differ", "Two overlapping circles. Autism: social communication differences and a need for sameness. ADHD: impulsivity, restlessness and seeking novelty. Shared in the middle: sensory differences, executive function difficulties, big emotions, sleep problems and masking.", STONE, b)

# 15 burnout energy
b = head("How burnout builds")
b += f'<path d="M40 250H450M40 250V60" stroke="{INK}" stroke-width="1.5"/>'
b += f'<path d="M40 90C110 92 150 110 200 130S300 190 340 220 420 240 450 244" stroke="{RUST}" stroke-width="4" fill="none" stroke-linecap="round"/>'
b += f'<path d="M40 110H450" stroke="{TEAL}" stroke-width="2" stroke-dasharray="6 5"/>' + txt(446, 126, ["Energy you need each day"], 11, TEAL, "end", True)
pts = [(120, 100, 132, 82, ["Masking, pushing through"], "start"), (230, 150, 218, 168, ["Tired all the time,", "more meltdowns"], "end"), (330, 212, 318, 222, ["Skills slip: talking,", "self-care, memory"], "end")]
for x, y, tx, ty, lines, an in pts:
    b += f'<circle cx="{x}" cy="{y}" r="6" fill="{AMBER}" stroke="{INK}" stroke-width="1.5"/>' + txt(tx, ty, lines, 11, INK, an)
b += txt(440, 232, ["Burnout"], 13, RUST, "end", True)
b += txt(40, 272, ["Months"], 11, GREY) + txt(48, 66, ["Energy"], 11, GREY)
b += txt(40, 290, ["Demands keep going while energy drains, often over months."], 11.5, GREY)
svg("burnout-energy", "How autistic and ADHD burnout builds", "A line chart of energy falling over months below the dashed line of energy you need each day. First: masking and pushing through. Then: tired all the time, more meltdowns. Then: skills slip, such as talking, self-care and memory. Finally: burnout. Demands keep going while energy drains, often over months.", SAND, b)

# 16 burnout recovery
b = head("What helps recovery")
tiles = [("Rest", ["Real rest, not", "just sleep"]), ("Fewer demands", ["Cut back work,", "plans and chores"]), ("Sensory break", ["Quiet, dim,", "comfortable"]), ("Unmask", ["Time with people", "you can be yourself with"]), ("Interests", ["Do what", "recharges you"]), ("Support", ["GP, employer,", "people who get it"])]
for i, (t, lines) in enumerate(tiles):
    x = 24 + (i % 3) * 148; y = 56 + (i // 3) * 112
    b += card(x, y, 136, 100, [MINT, PAPER, SAND][i % 3], TEAL) + txt(x + 68, y + 30, [t], 13, TEAL, "middle", True) + txt(x + 68, y + 54, lines, 11, INK, "middle")
b += txt(240, 290, ["Recovery often takes months. Go slowly when you feel better."], 11.5, GREY, "middle")
svg("burnout-recovery", "What helps recovery from burnout", "Six tiles. Rest: real rest, not just sleep. Fewer demands: cut back work, plans and chores. Sensory break: quiet, dim and comfortable. Unmask: time with people you can be yourself with. Interests: do what recharges you. Support: your GP, employer and people who get it. Recovery often takes months; go slowly when you feel better.", STONE, b)

# 17 benefits map
b = head("Which benefits might help?")
rows = [("Child under 16", "Disability Living Allowance (DLA)", "Scotland: Child Disability Payment", TEAL), ("Age 16 to State Pension age", "Personal Independence Payment (PIP)", "Scotland: Adult Disability Payment", SAGE), ("Parent or carer", "Carer's Allowance", "35+ hours of care a week", AMBER)]
for i, (who, what, note, col) in enumerate(rows):
    y = 52 + i * 62
    b += card(24, y, 432, 54, PAPER, col) + f'<rect x="24" y="{y}" width="130" height="54" rx="10" fill="{col}"/>'
    b += txt(89, y + 32, [who] if len(who) < 18 else ["Age 16 to", "pension age"], 11.5, PAPER if col != AMBER else INK, "middle", True)
    b += txt(166, y + 23, [what], 12.5, INK, bold=True) + txt(166, y + 41, [note], 11, GREY)
b += card(24, 244, 432, 40, MINT, TEAL) + txt(36, 268, ["Can also unlock: Blue Badge, carer element of Universal Credit, council tax help"], 11.5)
svg("benefits-map", "Which disability benefits might help", "Three rows. Child under 16: Disability Living Allowance; in Scotland, Child Disability Payment. Age 16 to State Pension age: Personal Independence Payment; in Scotland, Adult Disability Payment. Parent or carer: Carer's Allowance, for 35 or more hours of care a week. These can also unlock a Blue Badge, the carer element of Universal Credit and council tax help.", SAND, b)

# 18 benefits form tip
b = head("Describe the worst days, in detail")
b += card(24, 56, 432, 74, PAPER, RUST) + txt(36, 78, ["Too vague"], 12.5, RUST, bold=True) + txt(36, 98, ["“She can get dressed but needs a bit of help.”"], 12.5)
b += card(24, 144, 432, 124, MINT, TEAL) + txt(36, 166, ["Much clearer"], 12.5, TEAL, bold=True)
b += txt(36, 188, ["“Getting dressed takes 40 minutes. I have to prompt every step", "and help with buttons and socks. Labels and seams cause", "meltdowns about 4 mornings a week, lasting 20 to 30 minutes.", "This is far more help than other 7-year-olds need.”"], 12)
svg("benefits-form-tip", "How to describe needs on a benefit form", "Two examples. Too vague: she can get dressed but needs a bit of help. Much clearer: getting dressed takes 40 minutes; I have to prompt every step and help with buttons and socks; labels and seams cause meltdowns about 4 mornings a week, lasting 20 to 30 minutes; this is far more help than other 7-year-olds need.", STONE, b)

# 19 toddler signs
b = head("Possible early signs of autism in young children")
sg = [("Name", ["Often doesn't", "respond to name"]), ("Pointing", ["Rarely points or", "shows you things"]), ("Play", ["Lines up toys,", "plays the same way"]), ("Change", ["Very upset by", "small changes"]), ("Senses", ["Strong reactions to", "sounds, food, touch"]), ("Talking", ["Late to talk, or", "repeats phrases"])]
for i, (t, lines) in enumerate(sg):
    x = 24 + (i % 3) * 148; y = 52 + (i // 3) * 100
    b += card(x, y, 136, 88, PAPER, TEAL) + f'<circle cx="{x+24}" cy="{y+26}" r="12" fill="{[TEAL, AMBER, SAGE][i % 3]}"/>' + txt(x + 44, y + 31, [t], 13, TEAL, bold=True) + txt(x + 12, y + 58, lines, 11, INK)
b += card(24, 256, 432, 32, SAND, AMBER, 8) + txt(240, 277, ["Every child is different. One sign alone doesn't mean autism."], 12, INK, "middle", True)
svg("toddler-early-signs", "Possible early signs of autism in young children", "Six cards. Often doesn't respond to their name. Rarely points or shows you things. Lines up toys or plays the same way. Very upset by small changes. Strong reactions to sounds, food or touch. Late to talk, or repeats phrases. Every child is different, and one sign alone doesn't mean autism.", STONE, b)

# 20 toddler next steps
b = head("If you're worried: what happens next")
st = [("Notes and videos", ["Write down what you", "see; film short clips"]), ("Health visitor or GP", ["Share your notes and", "ask about a referral"]), ("Child development team", ["Paediatrician, speech", "therapist and others"]), ("Assessment", ["May take months.", "Help can start sooner"])]
for i, (t, lines) in enumerate(st):
    y = 52 + i * 56
    b += f'<circle cx="44" cy="{y+22}" r="16" fill="{TEAL}"/>' + txt(44, y + 27, [str(i + 1)], 14, PAPER, "middle", True)
    b += card(72, y, 250, 46) + txt(84, y + 19, [t], 12.5, TEAL, bold=True) + txt(84, y + 36, [" ".join(lines)], 11)
    if i < 3: b += f'<path d="M44 {y+38}v18" stroke="{TEAL}" stroke-width="2"/>'
b += card(336, 52, 120, 210, SAND, RUST) + txt(348, 76, ["See a GP soon", "if your child:"], 12, RUST, bold=True) + txt(348, 118, ["stops using", "words they had,", "or loses other", "skills they", "had learned"], 11.5)
svg("toddler-next-steps", "If you are worried about autism in a young child: next steps", "Four steps. 1: notes and videos; write down what you see and film short clips. 2: health visitor or GP; share your notes and ask about a referral. 3: child development team, such as a paediatrician and speech therapist. 4: assessment, which may take months, though help can start sooner. See a GP soon if your child stops using words they had or loses other skills they had learned.", SAND, b)
print("ok")
