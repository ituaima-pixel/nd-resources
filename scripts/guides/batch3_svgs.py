"""Illustrations for the third batch of guides (3 Dec 2026): RSD, stimming,
dyslexia, dyspraxia (DCD) and Right to Choose. Run: python3 scripts/guides/batch3_svgs.py"""
import sys; sys.path.insert(0, "scripts/guides")
from top5_svgs import svg, head, txt, card, arrow, TEAL, INK, PAPER, AMBER, BROWN, SAND, MINT, RUST, GREY, SAGE, STONE

def tiles(items, cols, y0, w, h, gap=12, fills=(MINT, PAPER, SAND)):
    out = ""
    for i, (t, lines) in enumerate(items):
        x = 24 + (i % cols) * (w + gap); y = y0 + (i // cols) * (h + gap)
        out += card(x, y, w, h, fills[i % len(fills)], TEAL) + txt(x + w / 2, y + 26, [t], 13, TEAL, "middle", True) + txt(x + w / 2, y + 48, lines, 11, INK, "middle")
    return out

# 21 RSD size
b = head("Rejection sensitivity: a small event, a huge feeling")
b += card(24, 56, 200, 70, PAPER, INK) + txt(124, 80, ["What happened"], 12.5, TEAL, "middle", True) + txt(124, 102, ["A friend replies “ok.”"], 12, INK, "middle")
b += card(256, 56, 200, 70, PAPER, RUST) + txt(356, 80, ["What it feels like"], 12.5, RUST, "middle", True) + txt(356, 102, ["“They hate me. I’ve ruined it.”"], 11.5, INK, "middle")
b += f'<rect x="84" y="226" width="80" height="24" rx="4" fill="{SAGE}"/>' + txt(124, 270, ["Size of the event"], 12, INK, "middle", True)
b += f'<rect x="316" y="140" width="80" height="110" rx="4" fill="{RUST}"/>' + txt(356, 270, ["Size of the feeling"], 12, INK, "middle", True)
b += f'<path d="M24 250H456" stroke="{INK}" stroke-width="1.5"/>'
b += txt(240, 290, ["The pain is real, even when the rejection wasn’t meant."], 11.5, GREY, "middle")
svg("rsd-event-feeling", "Rejection sensitivity: a small event, a huge feeling", "What happened: a friend replies ok. What it feels like: they hate me, I have ruined it. A small bar shows the size of the event and a tall bar shows the size of the feeling. The pain is real, even when the rejection was not meant.", STONE, b)

# 22 RSD in the moment
b = head("When the feeling hits")
st = [("Name it", ["“This is my", "rejection", "sensitivity.”"]), ("Pause", ["Wait before you", "reply, quit or", "send anything"]), ("Check facts", ["What else", "could it", "mean?"]), ("Reach out", ["Talk to someone", "who gets it"])]
for i, (t, lines) in enumerate(st):
    x = 24 + i * 110
    b += card(x, 60, 100, 150, [MINT, PAPER, SAND, MINT][i], TEAL) + f'<circle cx="{x+50}" cy="86" r="14" fill="{TEAL}"/>' + txt(x + 50, 91, [str(i + 1)], 13, PAPER, "middle", True)
    b += txt(x + 50, 124, [t], 13, TEAL, "middle", True) + txt(x + 50, 148, lines, 11, INK, "middle")
    if i < 3: b += arrow(x + 101, 135, x + 109, 135, TEAL)
b += card(24, 226, 432, 54, PAPER, AMBER) + txt(36, 248, ["Later, when calm: notice your triggers, and tell people close to you", "what helps, such as clear and kind words, not silence."], 11.5)
svg("rsd-in-the-moment", "What to do when rejection sensitivity hits", "Four steps. 1 Name it: this is my rejection sensitivity. 2 Pause: wait before you reply, quit or send anything. 3 Check facts: what else could it mean? 4 Reach out: talk to someone who gets it. Later, when calm: notice your triggers and tell people close to you what helps, such as clear and kind words rather than silence.", SAND, b)

# 23 stimming types
b = head("Many ways to stim")
b += tiles([("Movement", ["rocking, flapping,", "spinning, pacing"]), ("Sound", ["humming, clicking,", "repeating words"]), ("Touch", ["rubbing fabric,", "fiddling, tapping"]), ("Sight", ["watching lights,", "spinning things"]), ("Mouth", ["chewing, sucking,", "biting"]), ("Smell", ["sniffing objects", "or people"])], 3, 54, 136, 100)
b += txt(240, 290, ["Everyone stims sometimes: tapping a pen, jiggling a leg, twirling hair."], 11.5, GREY, "middle")
svg("stimming-types", "Many ways to stim", "Six tiles. Movement: rocking, flapping, spinning, pacing. Sound: humming, clicking, repeating words. Touch: rubbing fabric, fiddling, tapping. Sight: watching lights or spinning things. Mouth: chewing, sucking, biting. Smell: sniffing objects or people. Everyone stims sometimes, such as tapping a pen, jiggling a leg or twirling hair.", STONE, b)

# 24 stimming why
b = head("Why people stim")
why = [("To calm down", "when anxious or stressed"), ("To focus", "and keep the body busy"), ("To show joy", "happy flapping or bouncing"), ("To block out", "noise, light or crowds")]
for i, (a, c) in enumerate(why):
    y = 54 + i * 44
    b += card(24, y, 270, 38, PAPER, TEAL, 8) + txt(36, y + 24, [a], 12.5, TEAL, bold=True) + txt(140, y + 24, [c], 11.5)
b += card(306, 54, 150, 170, SAND, RUST) + txt(318, 78, ["Get advice if a", "stim causes harm:"], 12, RUST, bold=True) + txt(318, 120, ["head banging,", "biting skin,", "picking until it", "bleeds. Swap in", "a safer stim."], 11.5)
b += card(24, 240, 432, 42, MINT, TEAL) + txt(240, 266, ["Safe stims are healthy. Stopping them often makes stress worse."], 12, INK, "middle", True)
svg("stimming-why", "Why people stim", "Four reasons. To calm down when anxious or overwhelmed. To focus and keep the body busy. To show joy, such as happy flapping or bouncing. To block out noise, light or crowds. Get advice if a stim causes harm, such as head banging, biting skin or picking until it bleeds, and swap in a safer stim. Safe stims are healthy, and stopping them often makes stress worse.", SAND, b)

# 25 dyslexia across ages
b = head("Signs of dyslexia at different ages")
ages = [("Early years", ["Rhymes and", "letter sounds", "are hard"]), ("Primary", ["Slow reading,", "spells words", "different ways"]), ("Secondary", ["Avoids reading", "aloud, slow", "writing"]), ("Adults", ["Reading takes", "longer, forms", "feel stressful"])]
for i, (t, lines) in enumerate(ages):
    x = 24 + i * 110
    b += f'<rect x="{x}" y="{240 - i*30}" width="100" height="{30 + i*30}" rx="6" fill="{[MINT, "#9fc3c0", SAGE, TEAL][i]}"/>'
    b += card(x, 60, 100, 96, PAPER, TEAL) + txt(x + 50, 84, [t], 12.5, TEAL, "middle", True) + txt(x + 50, 108, lines, 10.5, INK, "middle")
b += txt(240, 290, ["Dyslexia is not about intelligence. It is about how words are processed."], 11.5, GREY, "middle")
svg("dyslexia-ages", "Signs of dyslexia at different ages", "Four ages. Early years: trouble with rhymes and learning letter names and sounds. Primary: slow, effortful reading and spelling the same word different ways. Secondary: avoids reading aloud, slow writing, notes hard to organise. Adults: reading takes longer, forms and spelling feel stressful. Dyslexia is not about intelligence; it is about how words are processed.", STONE, b)

# 26 dyslexia support
b = head("Help that makes a difference")
b += tiles([("Structured phonics", ["Small steps, lots", "of practice"]), ("Assistive tech", ["Text-to-speech,", "speech-to-text"]), ("Exam arrangements", ["Extra time, a reader", "or a computer"]), ("Teaching style", ["Handouts, less copying,", "marking ideas first"]), ("University", ["Disabled Students'", "Allowance"]), ("Work", ["Access to Work,", "adjustments"])], 3, 54, 136, 100)
b += txt(240, 290, ["Schools should support children with literacy difficulties, with or without a diagnosis."], 11, GREY, "middle")
svg("dyslexia-support", "Help for dyslexia that makes a difference", "Six tiles. Structured phonics in small steps with lots of practice. Assistive technology such as text-to-speech and speech-to-text. Exam arrangements such as extra time, a reader or a computer. Teaching style: handouts, less copying, marking ideas first. University: Disabled Students' Allowance. Work: Access to Work and adjustments. Schools should support children with literacy difficulties with or without a diagnosis.", SAND, b)

# 27 DCD signs
b = head("Dyspraxia (DCD): everyday signs")
b += tiles([("Dressing", ["buttons, zips", "and laces"]), ("Handwriting", ["slow, messy,", "tiring"]), ("Sport and play", ["catching, riding", "a bike, hopping"]), ("Bumps and spills", ["knocking things", "over, tripping"]), ("Organisation", ["planning, keeping", "track of things"]), ("Tiredness", ["more effort for", "everyday tasks"])], 3, 54, 136, 100)
b += txt(240, 290, ["Signs show over time and get in the way of daily life and learning."], 11.5, GREY, "middle")
svg("dcd-signs", "Everyday signs of dyspraxia (DCD)", "Six tiles. Dressing: buttons, zips and laces. Handwriting: slow, messy and tiring. Sport and play: catching, riding a bike, hopping. Bumps and spills: knocking things over, tripping. Organisation: planning and keeping track of things. Tiredness: more effort for everyday tasks. Signs show over time and get in the way of daily life and learning.", STONE, b)

# 28 DCD help
b = head("What helps with dyspraxia")
rows = [("At home", "Velcro shoes, elastic laces, practise skills in small steps", TEAL), ("At school", "Pencil grips, a laptop, extra time, adapted PE", SAGE), ("Therapy", "Occupational therapy or physiotherapy, focused on real goals", AMBER), ("Adults", "Driving lessons with patience, Access to Work, reminders", BROWN)]
for i, (t, d, col) in enumerate(rows):
    y = 54 + i * 56
    b += card(24, y, 432, 48, PAPER, col) + f'<rect x="24" y="{y}" width="100" height="48" rx="10" fill="{col}"/>' + txt(74, y + 29, [t], 12.5, PAPER if col != AMBER else INK, "middle", True) + txt(136, y + 29, [d], 11.5)
b += txt(240, 290, ["Learning a task step by step, in real life, works better than general exercises."], 11, GREY, "middle")
svg("dcd-help", "What helps with dyspraxia", "Four rows. At home: velcro shoes, elastic laces, practise skills in small steps. At school: pencil grips, a laptop, extra time, a wobble cushion, adapted PE. Therapy: occupational therapy or physiotherapy focused on real goals. Adults: patient driving lessons, Access to Work and reminders. Learning a task step by step in real life works better than general exercises.", SAND, b)

# 29 RTC steps
b = head("Using Right to Choose, step by step")
st = [("Check", ["You live in", "England"]), ("Choose", ["An NHS-funded", "provider"]), ("Ask GP", ["For a referral", "to that provider"]), ("Approval", ["Provider and", "ICB check it"]), ("Assessment", ["Often by", "video call"])]
for i, (t, lines) in enumerate(st):
    x = 24 + i * 88
    b += f'<circle cx="{x+40}" cy="80" r="18" fill="{TEAL}"/>' + txt(x + 40, 86, [str(i + 1)], 15, PAPER, "middle", True)
    b += card(x, 108, 80, 92, PAPER, TEAL) + txt(x + 40, 132, [t], 12, TEAL, "middle", True) + txt(x + 40, 154, lines, 10.5, INK, "middle")
    if i < 4: b += f'<path d="M{x+60} 80H{x+108}" stroke="{TEAL}" stroke-width="2"/>'
b += card(24, 218, 432, 64, SAND, AMBER) + txt(36, 240, ["Since 2025, many areas set yearly limits with providers,"], 12, INK, bold=True) + txt(36, 260, ["so waits change. Ask the provider for its current wait first."], 12)
svg("rtc-steps", "Using Right to Choose step by step", "Five steps. 1 Check you live in England. 2 Choose a provider with an NHS contract. 3 Ask your GP for a referral to that provider. 4 The provider and your ICB check it. 5 Assessment, often by video call. Since 2025 many areas set yearly limits with providers, so waits change; ask the provider for its current wait first.", STONE, b)

# 30 RTC questions
b = head("Questions to ask a provider first")
qs = ["What is your wait right now, for my area?", "Do you see children, adults or both?", "Do you offer medication and titration?", "Will you ask my GP for shared care?", "Video, phone or in person?", "What do you need from my GP?"]
for i, q in enumerate(qs):
    y = 54 + i * 38
    b += card(24, y, 432, 32, PAPER if i % 2 else MINT, "#d6d3c7", 6) + txt(44, y + 21, ["?"], 14, TEAL, "middle", True) + txt(62, y + 21, [q], 12)
svg("rtc-questions", "Questions to ask a Right to Choose provider", "Six questions. What is your wait right now for my area? Do you see children, adults or both? Do you offer medication and titration? Will you ask my GP for shared care? Video, phone or in person? What do you need from my GP?", SAND, b)
print("ok")
