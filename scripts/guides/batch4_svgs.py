"""Illustrations for the fourth batch of guides (3 Dec 2026): work, toilet training,
telling a child about diagnosis, ARFID, driving, teens, ADHD shared care, SEND classroom
support and affirming language. Run: python3 scripts/guides/batch4_svgs.py"""
import sys; sys.path.insert(0, "scripts/guides")
from top5_svgs import svg, head, txt, card, arrow, person, TEAL, INK, PAPER, AMBER, BROWN, SAND, MINT, RUST, GREY, SAGE, STONE

def tiles(items, cols, y0, w, h, gap=12, fills=(MINT, PAPER, SAND)):
    out = ""
    for i, (t, lines) in enumerate(items):
        x = 24 + (i % cols) * (w + gap); y = y0 + (i // cols) * (h + gap)
        out += card(x, y, w, h, fills[i % len(fills)], TEAL) + txt(x + w / 2, y + 26, [t], 13, TEAL, "middle", True) + txt(x + w / 2, y + 48, lines, 11, INK, "middle")
    return out

def steps(items, y=60, h=150, fills=(MINT, PAPER, SAND, MINT, PAPER)):
    n = len(items); gap = 10; w = (432 - gap * (n - 1)) / n; out = ""
    for i, (t, lines) in enumerate(items):
        x = 24 + i * (w + gap)
        out += card(x, y, w, h, fills[i % len(fills)], TEAL) + f'<circle cx="{x+w/2:.0f}" cy="{y+26}" r="14" fill="{TEAL}"/>' + txt(x + w / 2, y + 31, [str(i + 1)], 13, PAPER, "middle", True)
        out += txt(x + w / 2, y + 64, [t], 12 if w < 90 else 12.5, TEAL, "middle", True) + txt(x + w / 2, y + 88, lines, 10.5, INK, "middle")
        if i < n - 1: out += arrow(x + w + 1, y + h / 2, x + w + gap - 1, y + h / 2, TEAL)
    return out

def rows(items, y0=54, h=48, gap=8, lw=110):
    out = ""
    for i, (t, d, col) in enumerate(items):
        y = y0 + i * (h + gap)
        out += card(24, y, 432, h, PAPER, col) + f'<rect x="24" y="{y}" width="{lw}" height="{h}" rx="10" fill="{col}"/>'
        out += txt(24 + lw / 2, y + h / 2 + 4, [t], 12, PAPER if col not in (AMBER, SAND, MINT) else INK, "middle", True)
        out += txt(24 + lw + 12, y + h / 2 + 4 - (len(d) - 1) * 7, d, 11.5)
    return out

# 31 work adjustments
b = head("Reasonable adjustments that often help")
b += tiles([("Environment", ["Quiet desk, headphones,", "some home working"]), ("Communication", ["Written instructions,", "agendas in advance"]), ("Time", ["Flexible hours,", "regular short breaks"]), ("Tasks", ["Clear priorities,", "checklists, check-ins"])], 2, 54, 210, 92)
b += txt(240, 284, ["Ask for what you need. You don’t have to name your diagnosis."], 11.5, GREY, "middle")
svg("work-adjustments", "Reasonable adjustments that often help at work", "Four groups of adjustments. Environment: a quiet desk, headphones, some home working. Communication: written instructions and agendas in advance. Time: flexible hours and regular short breaks. Tasks: clear priorities, checklists and check-ins. Ask for what you need; you don't have to name your diagnosis.", STONE, b)

# 32 access to work steps
b = head("Access to Work, step by step")
b += steps([("Apply", ["Online or by", "phone, once you", "have a job offer"]), ("Assessment", ["A call about", "what gets in", "the way at work"]), ("Award", ["A letter says", "what support", "is paid for"]), ("Claim", ["Send claims to", "get costs", "paid back"])], h=140)
b += card(24, 216, 432, 64, SAND, AMBER) + txt(36, 238, ["Can pay for: a job coach, support worker, equipment,"], 12, INK, bold=True) + txt(36, 258, ["software or travel. Up to £69,260 a year. Apply early."], 12)
svg("work-access-to-work-steps", "Access to Work step by step", "Four steps. 1 Apply online or by phone once you have a job offer. 2 Assessment: a call about what gets in the way at work. 3 Award: a letter says what support is paid for. 4 Claim: send claims to get costs paid back. It can pay for a job coach, support worker, equipment, software or travel, up to 69,260 pounds a year. Apply early.", SAND, b)

# 33 toilet steps
b = head("Using the toilet: a picture sequence")
seq = ["Pants down", "Sit", "Wee or poo", "Wipe", "Flush", "Pants up", "Wash hands"]
for i, t in enumerate(seq):
    x = 24 + (i % 4) * 110; y = 54 if i < 4 else 140
    b += card(x, y, 100, 72, [MINT, PAPER, SAND][i % 3], TEAL) + f'<circle cx="{x+20}" cy="{y+20}" r="11" fill="{TEAL}"/>' + txt(x + 20, y + 24, [str(i + 1)], 11, PAPER, "middle", True) + txt(x + 50, y + 54, [t], 12, INK, "middle", True)
b += card(354, 140, 102, 72, PAPER, AMBER) + txt(405, 166, ["Well done!"], 12.5, RUST, "middle", True) + txt(405, 188, ["praise trying"], 11, INK, "middle")
b += card(24, 226, 432, 56, MINT, TEAL) + txt(36, 248, ["Use the same words every time. Start with a few short sits"], 11.5) + txt(36, 266, ["a day, after meals. Praise sitting, not just success."], 11.5)
svg("toilet-steps", "Using the toilet: a picture sequence", "Seven picture steps: pants down, sit, wee or poo, wipe, flush, pants up, wash hands, then well done. Use the same words every time, start with a few short sits a day after meals, and praise sitting, not just success.", STONE, b)

# 34 bathroom comfort
b = head("Making the bathroom feel safer")
b += f'<rect x="60" y="150" width="90" height="16" rx="6" fill="{GREY}"/><path d="M66 166h78l-10 60h-58z" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/><rect x="80" y="140" width="50" height="12" rx="5" fill="{AMBER}"/>'
b += f'<rect x="58" y="232" width="94" height="22" rx="4" fill="{SAGE}"/>' + f'<rect x="150" y="80" width="54" height="64" rx="4" fill="{PAPER}" stroke="{TEAL}" stroke-width="1.5"/>'
for k in range(3): b += f'<rect x="158" y="{88+k*18}" width="38" height="12" rx="2" fill="{MINT}"/>'
items = [("Footstool", "knees up, feet supported", SAGE), ("Smaller seat", "feels safer, no slipping", AMBER), ("Picture sequence", "on the wall at eye level", TEAL), ("Ear defenders", "if the flush is too loud", BROWN), ("Favourite toy", "or song for sitting time", RUST)]
for i, (t, d, c) in enumerate(items):
    y = 56 + i * 44
    b += f'<circle cx="236" cy="{y+14}" r="7" fill="{c}"/>' + txt(250, y + 12, [t], 12.5, INK, bold=True) + txt(250, y + 28, [d], 11, GREY)
svg("toilet-bathroom-comfort", "Making the bathroom feel safer", "A toilet with a smaller seat and a footstool, and a picture sequence on the wall. Five ideas: a footstool so knees are up and feet supported; a smaller seat so it feels safer; a picture sequence on the wall at eye level; ear defenders if the flush is too loud; a favourite toy or song for sitting time.", SAND, b)

# 35 diagnosis by age
b = head("Talking about diagnosis at different ages")
ages = [("Young children", ["Short and simple:", "“Your brain works", "in its own way.”"]), ("Primary age", ["Strengths and", "challenges, picture", "books, the real word"]), ("Teenagers", ["More detail, other", "people’s stories,", "who to tell"])]
for i, (t, lines) in enumerate(ages):
    x = 24 + i * 148
    b += f'<rect x="{x}" y="{240 - i*28}" width="136" height="{30 + i*28}" rx="6" fill="{[MINT, SAGE, TEAL][i]}"/>'
    b += card(x, 56, 136, 110, PAPER, TEAL) + txt(x + 68, 82, [t], 13, TEAL, "middle", True) + txt(x + 68, 106, lines, 11, INK, "middle")
b += txt(240, 290, ["Start simple and add more as your child grows."], 11.5, INK, "middle")
svg("diagnosis-by-age", "Talking about diagnosis at different ages", "Three ages, with steps growing taller. Young children: short and simple, your brain works in its own way. Primary age: strengths and challenges, picture books and the real word. Teenagers: more detail, other people's stories and who to tell. Start simple and add more as your child grows.", STONE, b)

# 36 diagnosis talk tips
b = head("Five tips for the conversation")
b += steps([("Calm time", ["When you both", "have time"]), ("Strengths", ["Start with", "what they", "love"]), ("Be honest", ["Different,", "not wrong"]), ("Real words", ["Autistic,", "ADHD"]), ("Keep talking", ["Little and", "often"])], h=130)
b += card(24, 208, 432, 72, MINT, TEAL) + txt(240, 236, ["“Your brain works in its own way. That’s why some things"], 12, INK, "middle") + txt(240, 256, ["are easy for you and some are harder. It has a name.”"], 12, INK, "middle")
svg("diagnosis-talk-steps", "Five tips for telling your child about their diagnosis", "Five tips. 1 Calm time, when you both have time. 2 Strengths: start with what they love. 3 Be honest: different, not wrong. 4 Real words, such as autistic or ADHD. 5 Keep talking, little and often. Example words: your brain works in its own way; that's why some things are easy for you and some are harder; it has a name.", SAND, b)

# 37 ARFID vs picky
b = head("Picky eating or ARFID?")
b += card(24, 54, 206, 186, PAPER, SAGE) + f'<rect x="24" y="54" width="206" height="34" rx="10" fill="{SAGE}"/>' + txt(127, 76, ["Picky eating"], 13, PAPER, "middle", True)
b += txt(38, 112, ["• Eats a range of foods,", "  even if not many veg", "• Slowly tries new foods", "• Growing and has energy", "• Usually improves with", "  time"], 11.5, lh=19)
b += card(250, 54, 206, 186, PAPER, RUST) + f'<rect x="250" y="54" width="206" height="34" rx="10" fill="{RUST}"/>' + txt(353, 76, ["ARFID"], 13, PAPER, "middle", True)
b += txt(264, 112, ["• A very small list of", "  safe foods", "• Panic or gagging with", "  new foods", "• Health, growth or daily", "  life affected"], 11.5, lh=19)
b += txt(240, 274, ["ARFID is not about body image or weight."], 12, INK, "middle", True)
svg("arfid-vs-picky", "Picky eating or ARFID?", "Two columns. Picky eating: eats a range of foods even if not many vegetables, slowly tries new foods, growing and has energy, usually improves with time. ARFID: a very small list of safe foods, panic or gagging with new foods, health, growth or daily life affected. ARFID is not about body image or weight.", STONE, b)

# 38 food ladder
b = head("A food ladder: one small step at a time")
rungs = ["Be near the food", "Look at it", "Touch it", "Smell it", "Lick or taste it", "Eat a small bite"]
for i, t in enumerate(rungs):
    y = 264 - i * 36
    b += card(40, y - 22, 200, 30, [MINT, PAPER][i % 2], TEAL, 6) + txt(140, y - 2, [t], 12, INK, "middle", True)
b += f'<path d="M30 268V52M250 268V52" stroke="{BROWN}" stroke-width="5"/>'
b += card(276, 60, 180, 190, SAND, AMBER) + txt(288, 84, ["Remember"], 13, RUST, bold=True) + txt(288, 110, ["• Always add a safe food", "• No pressure or bribes", "• Every rung counts", "• Go back down if", "  it gets too much", "• Stay calm and", "  predictable"], 11.5, lh=19)
svg("arfid-food-ladder", "A food ladder: one small step at a time", "A ladder from bottom to top: be near the food, look at it, touch it, smell it, lick or taste it, eat a small bite. Remember: always add a safe food, no pressure or bribes, every rung counts, go back down if it gets too much, stay calm and predictable.", SAND, b)

# 39 DVLA decision
b = head("Do I need to tell the DVLA?")
b += card(90, 50, 300, 62, MINT, TEAL) + txt(240, 74, ["Does your autism, ADHD or ADHD medicine"], 12, INK, "middle", True) + txt(240, 94, ["affect your ability to drive safely?"], 12, INK, "middle", True)
b += arrow(170, 112, 110, 150, TEAL) + arrow(310, 112, 370, 150, RUST)
b += txt(124, 134, ["No"], 12, TEAL, "end", True) + txt(356, 134, ["Yes or not sure"], 12, RUST, "start", True)
b += card(24, 152, 190, 92, PAPER, TEAL) + txt(119, 182, ["You don’t need", "to tell DVLA."], 12.5, INK, "middle", True) + txt(119, 226, ["Many drivers never do."], 11, GREY, "middle")
b += card(236, 152, 220, 92, PAPER, RUST) + txt(346, 176, ["Talk to your doctor."], 12, INK, "middle", True) + txt(346, 198, ["Tell DVLA online or with", "form A1 (A1V for bus/lorry)."], 11, INK, "middle")
b += txt(240, 276, ["Not telling DVLA when you should: fine up to £1,000."], 11.5, GREY, "middle")
svg("driving-dvla-decision", "Do I need to tell the DVLA?", "A decision chart. Does your autism, ADHD or ADHD medicine affect your ability to drive safely? No: you don't need to tell DVLA; many drivers never do. Yes or not sure: talk to your doctor, and tell DVLA online or with form A1, or A1V for a bus or lorry. Not telling DVLA when you should can mean a fine of up to 1,000 pounds.", STONE, b)

# 40 learning tips
b = head("Tips for learning to drive")
b += tiles([("Instructor", ["who understands", "neurodivergence"]), ("Clear words", ["“Turn left at", "the next road”"]), ("Quiet first", ["Empty car parks,", "quiet times"]), ("Know routes", ["Look at maps", "in advance"]), ("Shorter lessons", ["More often, with", "breaks"]), ("Theory test", ["Ask for extra", "time when booking"])], 3, 54, 136, 100)
b += txt(240, 290, ["Learning may take longer, and that’s fine."], 11.5, GREY, "middle")
svg("driving-learning-tips", "Tips for learning to drive", "Six tiles. An instructor who understands neurodivergence. Clear words, such as turn left at the next road. Quiet first: empty car parks and quiet times. Know routes: look at maps in advance. Shorter lessons, more often, with breaks. Theory test: ask for extra time when booking. Learning may take longer, and that's fine.", SAND, b)

# 41 teens changes
b = head("Lots of changes at once in the teenage years")
b += person(240, 190, 1.4)
ch = [("Puberty", 100, 72), ("Friendships", 380, 72), ("School pressure", 100, 160), ("Sleep shifts later", 380, 160), ("Mental health", 240, 260)]
for t, x, y in ch:
    w = 130
    b += card(x - w / 2, y - 20, w, 34, [MINT, SAND, PAPER, MINT, SAND][ch.index((t, x, y))], TEAL, 17) + txt(x, y + 2, [t], 12, INK, "middle", True)
b += f'<path d="M166 72L215 118M314 72L265 118M166 160L208 160M314 160L272 160M240 205V236" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="4 4"/>'
svg("teens-changes", "Lots of changes at once in the teenage years", "A teenager in the middle, surrounded by five changes: puberty, friendships, school pressure, sleep shifting later, and mental health. Neurodivergent teens often feel these more strongly.", STONE, b)

# 42 transition timeline
b = head("Planning for adult life: a timeline")
pts = [("13 to 14", ["Start planning", "adult services"]), ("Year 9", ["EHCP: preparing", "for adulthood"]), ("16", ["DLA moves", "to PIP"]), ("18", ["Adult health", "services"]), ("Up to 25", ["EHCP can", "continue"])]
b += f'<path d="M64 110H416" stroke="{INK}" stroke-width="3"/>'
for i, (a, lines) in enumerate(pts):
    x = 64 + i * 88
    b += f'<circle cx="{x}" cy="110" r="12" fill="{[TEAL, SAGE, AMBER, RUST, TEAL][i]}" stroke="{INK}" stroke-width="1.5"/>' + txt(x, 84, [a], 12.5, INK, "middle", True)
    b += card(x - 40, 134, 80, 56, PAPER, TEAL) + txt(x, 156, lines, 10, INK, "middle")
b += card(24, 212, 432, 66, SAND, AMBER) + txt(36, 236, ["Ask early who will prescribe ADHD medicine after 18."], 12, INK, bold=True) + txt(36, 258, ["Gaps between children’s and adult services are common."], 11.5)
svg("teens-transition-timeline", "Planning for adult life: a timeline", "A timeline. Age 13 to 14: start planning for adult services. Year 9: EHCP preparing for adulthood reviews. 16: DLA moves to PIP. 18: move to adult health services. Up to 25: an EHCP can continue in education. Ask early who will prescribe ADHD medicine after 18, as gaps between children's and adult services are common.", SAND, b)

# 43 shared care flow
b = head("How ADHD shared care works")
b += card(24, 56, 132, 128, MINT, TEAL) + txt(90, 80, ["Specialist"], 13, TEAL, "middle", True) + txt(90, 104, ["Diagnosis", "Starts medicine", "Adjusts dose", "until stable"], 11, INK, "middle")
b += arrow(158, 120, 190, 120, TEAL) + card(192, 92, 96, 56, PAPER, AMBER) + txt(240, 116, ["Shared care", "request"], 11.5, INK, "middle", True)
b += arrow(290, 120, 322, 120, TEAL)
b += card(324, 56, 132, 128, SAND, TEAL) + txt(390, 80, ["GP"], 13, TEAL, "middle", True) + txt(390, 104, ["Repeat", "prescriptions", "Routine", "monitoring"], 11, INK, "middle")
b += f'<path d="M390 186V196H90V186" stroke="{TEAL}" stroke-width="2" fill="none" stroke-dasharray="5 4"/>' + txt(240, 213, ["Annual specialist review and advice"], 11, TEAL, "middle", True)
b += card(24, 224, 432, 56, PAPER, RUST) + txt(36, 246, ["If the GP declines, the specialist keeps prescribing."], 12, RUST, bold=True) + txt(36, 266, ["The patient should never be left without a prescriber."], 11.5)
svg("shared-care-flow", "How ADHD shared care works", "A flow. Specialist: diagnosis, starts medicine and adjusts the dose until stable. A shared care request goes to the GP. GP: repeat prescriptions and routine monitoring. The specialist provides an annual review and advice. If the GP declines, the specialist keeps prescribing; the patient should never be left without a prescriber.", STONE, b)

# 44 shared care monitoring
b = head("Routine monitoring for ADHD medicine")
b += tiles([("Heart", ["Pulse and blood", "pressure"]), ("Growth", ["Weight, and height", "in children"]), ("Appetite", ["Eating, weight", "loss"]), ("Sleep", ["Getting to sleep,", "waking"]), ("Mood and tics", ["Anxiety, low mood,", "new tics"]), ("Still needed?", ["Reviewed at least", "once a year"])], 3, 54, 136, 100)
b += txt(240, 290, ["At each dose change and at least every 6 months (NICE NG87)."], 11.5, GREY, "middle")
svg("shared-care-monitoring", "Routine monitoring for ADHD medicine", "Six checks. Heart: pulse and blood pressure. Growth: weight, and height in children. Appetite: eating and weight loss. Sleep. Mood and tics: anxiety, low mood, new tics. Still needed: reviewed at least once a year. Checks happen at each dose change and at least every 6 months, in line with NICE NG87.", SAND, b)

# 45 graduated approach
b = head("The graduated approach")
import math
cx, cy, r = 240, 160, 84
labels = [("Assess", -90), ("Plan", 0), ("Do", 90), ("Review", 180)]
cols = [TEAL, AMBER, SAGE, BROWN]
for i, (t, ang) in enumerate(labels):
    a = math.radians(ang); x = cx + r * math.cos(a); y = cy + r * math.sin(a)
    a2 = math.radians(ang + 70); x2 = cx + r * math.cos(a2); y2 = cy + r * math.sin(a2)
    b += f'<path d="M{cx + r*math.cos(math.radians(ang+20)):.1f} {cy + r*math.sin(math.radians(ang+20)):.1f}A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}" stroke="{GREY}" stroke-width="2.5" fill="none"/>'
    b += card(x - 46, y - 18, 92, 36, cols[i], cols[i], 18) + txt(x, y + 5, [t], 13, PAPER, "middle", True)
b += f'<circle cx="{cx}" cy="{cy}" r="44" fill="{MINT}" stroke="{TEAL}" stroke-width="1.5"/>' + txt(cx, cy - 4, ["Pupil and", "family"], 12, INK, "middle", True)
b += txt(24, 290, ["Review at least termly."], 11, GREY) + txt(456, 290, ["More support if progress is limited."], 11, GREY, "end")
svg("classroom-graduated-approach", "The graduated approach: assess, plan, do, review", "A cycle of four steps around the pupil and family: assess, plan, do, review. Review at least termly, and add more support if progress is limited.", STONE, b)

# 46 classroom adjustments
b = head("Everyday classroom adjustments")
colsx = [("Autism", ["Visual timetable", "Warn of changes", "Quiet space", "Literal instructions"], TEAL), ("ADHD", ["Movement breaks", "Short chunks", "Fidget tools", "Specific praise"], AMBER), ("Dyslexia", ["Handouts early", "Text-to-speech", "No forced reading", "Marking ideas"], SAGE), ("Dyspraxia", ["Laptop for writing", "Pencil grips", "Extra time in PE", "Step-by-step tasks"], BROWN)]
for i, (t, items, c) in enumerate(colsx):
    x = 24 + i * 110
    b += card(x, 54, 100, 212, PAPER, c) + f'<rect x="{x}" y="54" width="100" height="34" rx="10" fill="{c}"/>' + txt(x + 50, 76, [t], 12.5, PAPER if c != AMBER else INK, "middle", True)
    b += txt(x + 50, 112, items, 10.5, INK, "middle", lh=36)
b += txt(240, 290, ["Ask the pupil what helps. They are often the best expert."], 11.5, GREY, "middle")
svg("classroom-adjustments", "Everyday classroom adjustments", "Four columns. Autism: visual timetable, warn of changes, quiet space, literal instructions. ADHD: movement breaks, short chunks of work, fidget tools, specific praise. Dyslexia: handouts early, text-to-speech, no forced reading aloud, marking ideas first. Dyspraxia: laptop for writing, pencil grips, extra time in PE, step-by-step tasks. Ask the pupil what helps; they are often the best expert.", SAND, b)

# 47 language swaps
b = head("Small swaps in wording")
sw = [("Suffers from autism", "Is autistic"), ("High or low functioning", "Specific support needs"), ("Challenging behaviour", "Distressed behaviour"), ("Obsessions", "Passions, focused interests"), ("Normal", "Non-autistic, neurotypical")]
b += txt(110, 62, ["Instead of"], 12, RUST, "middle", True) + txt(352, 62, ["Try"], 12, TEAL, "middle", True)
for i, (a, c) in enumerate(sw):
    y = 72 + i * 40
    b += card(24, y, 178, 34, PAPER, RUST, 8) + txt(113, y + 22, [a], 11.5, INK, "middle") + arrow(206, y + 17, 244, y + 17, GREY)
    b += card(248, y, 208, 34, MINT, TEAL, 8) + txt(352, y + 22, [c], 11.5, INK, "middle", True)
b += txt(240, 292, ["Preferences vary. Ask the person and use their words."], 11.5, GREY, "middle")
svg("language-swaps", "Small swaps in wording", "Instead of suffers from autism, try is autistic. Instead of high or low functioning, try specific support needs. Instead of challenging behaviour, try distressed behaviour. Instead of obsessions, try passions or focused interests. Instead of normal, try non-autistic or neurotypical. Preferences vary, so ask the person and use their words.", STONE, b)

# 48 report principles
b = head("Writing respectful reports")
b += tiles([("Describe", ["what you saw,", "not a judgement"]), ("Strengths", ["alongside", "needs"]), ("Their voice", ["the person’s", "own words"]), ("Their words", ["the terms", "they choose"])], 2, 54, 210, 78)
b += card(24, 238, 432, 42, PAPER, AMBER) + txt(240, 264, ["Use diagnostic terms where needed for access to support."], 11.5, INK, "middle")
svg("language-principles", "Writing respectful reports", "Four principles. Describe what you saw, not a judgement. Strengths alongside needs. Their voice: the person's own words. Their words: the terms they choose. Use diagnostic terms where needed for access to support.", SAND, b)

if __name__ == "__main__":
    print("ok")
