"""Draws the 10 illustrations for the five guides added 3 Dec 2026
(EHCP, school distress, adult diagnosis, ADHD medicine, PDA).
Run: python3 scripts/guides/top5_svgs.py"""
import html
OUT = "site/images/illustrations/"
TEAL, INK, PAPER, AMBER, BROWN, SAND, MINT, RUST, GREY, SAGE, STONE = "#2c6a66", "#1f2b33", "#fffefa", "#c7923a", "#6b4a36", "#f3e6c9", "#dcebe9", "#b5523b", "#55626a", "#6fa39e", "#eae8df"
F = "Atkinson Hyperlegible, Verdana, sans-serif"; H = "Lexend, sans-serif"
e = lambda s: html.escape(s, quote=False)

def svg(name, title, desc, bg, body):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" role="img" aria-labelledby="t d"><title id="t">{e(title)}</title><desc id="d">{e(desc)}</desc>\n'
         f'<rect width="480" height="300" rx="24" fill="{bg}"/>\n{body}\n</svg>\n')
    open(OUT + name + ".svg", "w").write(s)

def head(t, x=24, y=34): return f'<text x="{x}" y="{y}" font-family="{H}" font-size="15" font-weight="600" fill="{TEAL}">{e(t)}</text>'
def txt(x, y, lines, size=12, fill=INK, anchor="start", bold=False, lh=None):
    lh = lh or size * 1.3; w = ' font-weight="bold"' if bold else ''
    return "".join(f'<text x="{x}" y="{y + i*lh:.1f}" font-family="{F}" font-size="{size}"{w} fill="{fill}" text-anchor="{anchor}">{e(l)}</text>' for i, l in enumerate(lines))
def card(x, y, w, h, fill=PAPER, stroke=INK, rx=10): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
def arrow(x1, y1, x2, y2, c=INK):
    import math
    a = math.atan2(y2-y1, x2-x1); hx, hy = x2 - 8*math.cos(a), y2 - 8*math.sin(a)
    p1 = (hx + 5*math.sin(a), hy - 5*math.cos(a)); p2 = (hx - 5*math.sin(a), hy + 5*math.cos(a))
    return f'<path d="M{x1} {y1}L{hx:.1f} {hy:.1f}" stroke="{c}" stroke-width="2" fill="none"/><path d="M{x2} {y2}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}Z" fill="{c}"/>'
def person(x, y, s=1, shirt=TEAL, skin="#c99a72", hair=BROWN):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-34" r="11" fill="{skin}"/><path d="M-11 -36a11 11 0 0 1 22 0c-4-5-14-6-22 0z" fill="{hair}"/>'
            f'<path d="M-15 0v-14a15 15 0 0 1 30 0v14z" fill="{shirt}"/></g>')

# 1 EHCP timeline
b = head("The EHCP timeline in England")
steps = [("Week 0", ["Ask council for", "an assessment"], TEAL), ("Week 6", ["Council says", "if it will assess"], AMBER), ("Week 16", ["Draft plan: 15", "days to reply"], SAGE), ("Week 20", ["Final plan", "issued"], TEAL)]
b += f'<path d="M84 96H396" stroke="{INK}" stroke-width="3"/>'
for i, (wk, lines, c) in enumerate(steps):
    x = 84 + i * 104
    b += f'<circle cx="{x:.0f}" cy="96" r="13" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
    b += txt(x, 68, [wk], 13, INK, "middle", True)
    b += card(x - 51, 120, 102, 52) + txt(x, 141, lines, 11.5, INK, "middle")
b += card(24, 196, 432, 84, MINT, TEAL)
b += txt(40, 220, ["If the council says no, or you disagree with the plan:"], 13, INK, bold=True)
b += txt(40, 242, ["1. Get mediation advice (you get a certificate)", "2. Appeal to the SEND Tribunal within 2 months of the decision"], 12)
svg("ehcp-timeline", "The EHCP timeline in England", "A timeline. Week 0: ask the council for an assessment. Week 6: the council decides whether to assess. Week 16: draft plan, with 15 days to reply. Week 20: final plan issued. Below: if the council says no or you disagree with the plan, get mediation advice, then appeal to the SEND Tribunal within 2 months of the decision.", STONE, b)

# 2 EHCP sections
b = head("The parts of a plan that matter most")
b += card(28, 52, 170, 228) + f'<rect x="28" y="52" width="170" height="34" rx="10" fill="{TEAL}"/><rect x="28" y="74" width="170" height="12" fill="{TEAL}"/>'
b += txt(113, 74, ["EHC plan"], 14, PAPER, "middle", True)
rows = [("A", "Your child's views"), ("B", "Needs"), ("E", "Outcomes"), ("F", "Provision"), ("I", "School"), ("K", "Reports")]
for i, (l, t) in enumerate(rows):
    y = 100 + i * 29; hi = l in "BFI"
    b += f'<rect x="40" y="{y}" width="146" height="23" rx="5" fill="{SAND if hi else PAPER}" stroke="{AMBER if hi else "#d6d3c7"}" stroke-width="1.5"/>'
    b += txt(50, y + 16, [l], 12, TEAL, bold=True) + txt(68, y + 16, [t], 12)
notes = [("Section B", ["Every need listed, including", "sensory, social and emotional"], 104), ("Section F", ["Help must be specific: who,", "what and how often"], 168), ("Section I", ["Names the school. You can", "ask for a particular school"], 232)]
for t, lines, y in notes:
    b += card(232, y - 26, 224, 60, PAPER, AMBER) + txt(244, y - 7, [t], 12.5, TEAL, bold=True) + txt(244, y + 10, lines, 11.5)
    b += f'<path d="M198 {y}H232" stroke="{AMBER}" stroke-width="2" stroke-dasharray="4 3"/>'
b += txt(232, 290, ["“Access to speech therapy” is too vague.", ""], 11, GREY)
svg("ehcp-sections", "The parts of an EHC plan that matter most", "An EHC plan with sections A, your child's views; B, needs; E, outcomes; F, provision; I, school; K, reports. Sections B, F and I are highlighted. B: every need listed, including sensory, social and emotional. F: help must be specific, saying who, what and how often. I: names the school, and you can ask for a particular school. Note: access to speech therapy is too vague.", SAND, b)

# 3 school distress cup
b = head("Why school can become too much")
b += f'<path d="M150 70h150l-16 200h-118z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
levels = [("Unmet learning needs", "#9fc3c0"), ("Friendships", SAGE), ("Demands and rules", AMBER), ("Changes and transitions", "#e3b04b"), ("Noise, lights, crowds", RUST)]
for i, (t, c) in enumerate(levels):
    y0 = 270 - (i + 1) * 36; y1 = y0 + 36
    xl0 = 166 - (270 - y1) * 16 / 200 * 0; xl = 150 + (y0 - 70) * 16 / 200; xr = 300 - (y0 - 70) * 16 / 200
    xl1 = 150 + (y1 - 70) * 16 / 200; xr1 = 300 - (y1 - 70) * 16 / 200
    b += f'<path d="M{xl:.1f} {y0}H{xr:.1f}L{xr1:.1f} {y1}H{xl1:.1f}z" fill="{c}" opacity=".9"/>'
    b += txt(225, y0 + 22, [t], 11.5, INK, "middle", True)
b += f'<path d="M150 70q-6 -18 4 -26M300 70q8 -16 -2 -28" stroke="{RUST}" stroke-width="3" fill="none" stroke-linecap="round"/>'
b += card(318, 64, 142, 92, MINT, TEAL) + txt(330, 86, ["Holds it together", "at school, then", "overflows at home", "or at the door"], 12)
b += card(318, 172, 142, 92, PAPER, AMBER) + txt(330, 194, ["Help = make the", "cup bigger and", "take things out,", "not push harder"], 12)
b += card(20, 64, 112, 120, PAPER, INK) + txt(30, 86, ["Can't, not", "won't. Most", "children want", "to go but", "can't manage it"], 12)
svg("school-distress-cup", "Why school can become too much", "A cup filled with layers: unmet learning needs, friendships and social rules, demands and rules, changes and transitions, and noise, lights and crowds, spilling over the top. Notes: the child holds it together at school, then overflows at home or at the school door. Can't, not won't: most children want to go but can't manage it. Help means making the cup bigger and taking things out, not pushing harder.", STONE, b)

# 4 school distress steps
b = head("Getting help when your child can't attend")
st = [("Keep a log", ["Days missed", "and what", "happened"]), ("Meet school", ["Ask the SENCO", "for a support", "plan"]), ("Health team", ["GP, CAMHS or", "your autism or", "ADHD team"]), ("Ask for EHCP", ["If support at", "school is not", "enough"]), ("Out of school", ["Council has a", "Section 19", "duty"])]
for i, (t, lines) in enumerate(st):
    x = 26 + i * 88; y = 252 - i * 18
    b += f'<rect x="{x}" y="{y}" width="82" height="{270 - y}" rx="8" fill="{[MINT, "#9fc3c0", SAGE, TEAL, BROWN][i]}"/>'
    b += card(x, y - 108, 82, 96, PAPER, INK, 8) + txt(x + 41, y - 86, [t], 11, TEAL, "middle", True) + txt(x + 41, y - 64, lines, 10.5, INK, "middle")
svg("school-distress-steps", "Getting help when your child can't attend school", "Five rising steps. Keep a log of days missed, what happened and signs of distress. Meet school: the SENCO and class teacher, and ask for a support plan. Get health input from the GP, CAMHS or your autism or ADHD team. Ask for an EHCP if support at school is not enough. If your child is out of school, ask the council about its Section 19 duty.", SAND, b)

# 5 adult lifelong patterns
b = head("The patterns were there all along")
b += f'<path d="M36 170C120 150 200 190 280 160S390 120 444 150" stroke="{TEAL}" stroke-width="4" fill="none" stroke-linecap="round"/>'
pts = [(60, 166, "Childhood", ["“Dreamy”, “shy”,", "“too much”"]), (160, 168, "Teens", ["Copying others,", "exhausted"]), (262, 166, "Adult life", ["Coping hard,", "masking at work"]), (372, 136, "Breaking point", ["Burnout, a baby,", "menopause"])]
for x, y, t, lines in pts:
    b += f'<circle cx="{x}" cy="{y}" r="9" fill="{AMBER}" stroke="{INK}" stroke-width="1.5"/>'
    b += txt(x, y + 30, [t], 12, INK, "middle", True) + txt(x, y + 47, lines, 11, GREY, "middle")
b += f'<g transform="translate(430 96)"><circle r="26" fill="{TEAL}"/><path d="M-12 0l8 8 16-16" stroke="{PAPER}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
b += txt(430, 60, ["Diagnosis"], 12, TEAL, "middle", True)
b += card(24, 52, 300, 58, PAPER, AMBER) + txt(36, 74, ["Many adults recognise themselves when", "their child, or a friend, is diagnosed."], 12)
svg("adult-lifelong-patterns", "Autism and ADHD patterns across a lifetime", "A winding line through life. Childhood: called dreamy, shy or too much. Teens: copying others, exhausted. Adult life: coping hard, masking at work. Breaking point: burnout, a new baby or menopause. Then diagnosis. Note: many adults recognise themselves when their child or a friend is diagnosed.", STONE, b)

# 6 adult diagnosis routes
b = head("Routes to an adult diagnosis in England")
b += card(24, 120, 112, 70, TEAL, TEAL) + txt(80, 145, ["See your GP", "with notes and", "a questionnaire"], 11.5, PAPER, "middle", True)
rts = [("NHS adult service", ["Free. Waits are often", "years in many areas"], 50), ("Right to Choose", ["Free, NHS-funded, with", "another provider (England)"], 124), ("Private", ["You pay. Prices vary, so check", "it follows NICE guidance"], 198)]
for t, lines, y in rts:
    b += arrow(136, 155, 196, y + 31, INK) + card(198, y, 258, 62) + txt(212, y + 21, [t], 13, TEAL, bold=True) + txt(212, y + 38, lines, 11.5)
b += txt(24, 214, ["Scotland, Wales and", "Northern Ireland: ask", "your GP about local", "routes"], 11, GREY)
svg("adult-diagnosis-routes", "Routes to an adult autism or ADHD diagnosis in England", "Start by seeing your GP with notes and a questionnaire. Three routes follow: the NHS adult service, which is free but waits are often years in many areas; Right to Choose, which is free and NHS-funded with another provider, in England; or private, which you pay for; prices vary, so check it follows NICE guidance. In Scotland, Wales and Northern Ireland, ask your GP about local routes.", SAND, b)

# 7 ADHD medicines
b = head("The main ADHD medicines used in the UK")
b += card(24, 52, 210, 228, PAPER, TEAL) + f'<rect x="24" y="52" width="210" height="38" rx="10" fill="{TEAL}"/><rect x="24" y="78" width="210" height="12" fill="{TEAL}"/>'
b += txt(129, 76, ["Stimulants"], 14, PAPER, "middle", True)
b += txt(38, 114, ["Methylphenidate"], 13, INK, bold=True) + txt(38, 131, ["First choice for most children.", "Short or long-acting."], 11, GREY)
b += txt(38, 166, ["Lisdexamfetamine"], 13, INK, bold=True) + txt(38, 183, ["Offered to adults first,", "or children if needed."], 11, GREY)
b += txt(38, 218, ["Dexamfetamine"], 13, INK, bold=True) + txt(38, 235, ["Sometimes used if", "others suit less well."], 11, GREY)
b += txt(38, 268, ["Work within an hour or so"], 11, TEAL, bold=True)
b += card(246, 52, 210, 228, PAPER, AMBER) + f'<rect x="246" y="52" width="210" height="38" rx="10" fill="{AMBER}"/><rect x="246" y="78" width="210" height="12" fill="{AMBER}"/>'
b += txt(351, 76, ["Non-stimulants"], 14, INK, "middle", True)
b += txt(260, 114, ["Atomoxetine"], 13, INK, bold=True) + txt(260, 131, ["A daily capsule. Can take", "several weeks to work."], 11, GREY)
b += txt(260, 166, ["Guanfacine"], 13, INK, bold=True) + txt(260, 183, ["Once a day. Often used", "when stimulants do not suit."], 11, GREY)
b += f'<g transform="translate(320 222)"><rect x="-26" y="-10" width="52" height="20" rx="10" fill="{MINT}" stroke="{INK}" stroke-width="1.5"/><path d="M0 -10v20" stroke="{INK}" stroke-width="1.5"/><rect x="-26" y="-10" width="26" height="20" rx="10" fill="{AMBER}"/></g>'
b += f'<g transform="translate(384 222)"><circle r="12" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/><path d="M-8 0h16" stroke="{INK}" stroke-width="1.5"/></g>'
b += txt(260, 268, ["Build up more slowly"], 11, BROWN, bold=True)
svg("adhd-medicines-types", "The main ADHD medicines used in the UK", "Two groups. Stimulants: methylphenidate, the first choice for most children, short or long-acting; lisdexamfetamine, offered to adults first or to children if needed; dexamfetamine, sometimes used if others suit less well. Stimulants work within an hour or so. Non-stimulants: atomoxetine, a daily capsule that can take several weeks to work; guanfacine, once a day, often used when stimulants do not suit. Non-stimulants build up more slowly.", STONE, b)

# 8 titration staircase
b = head("Finding the right dose (titration)")
for i in range(4):
    x = 40 + i * 96; y = 236 - i * 42
    b += f'<rect x="{x}" y="{y}" width="96" height="{270 - y}" fill="{[MINT, "#9fc3c0", SAGE, TEAL][i]}" stroke="{INK}" stroke-width="1"/>'
lab = [(88, 196, ["Start on", "a low dose"]), (184, 140, ["Check-ins: sleep,", "appetite, mood,", "pulse, BP"]), (280, 104, ["Dose goes", "up step", "by step"]), (376, 80, ["Settled dose", "found"])]
for (x, y, lines) in lab:
    b += txt(x, y, lines, 11.5, INK, "middle", x == 376)
b += card(40, 52, 190, 50, PAPER, AMBER) + txt(52, 72, ["Then: shared care, so", "your GP may prescribe"], 11.5)
b += txt(40, 290, ["Usually weeks to months. Tell your team about any side effects."], 11, GREY)
svg("adhd-titration-steps", "Finding the right ADHD medicine dose", "A staircase with four steps. Start on a low dose. Regular check-ins on sleep, appetite, mood, pulse and blood pressure. The dose goes up step by step. A settled dose is found. Then, under shared care, your GP may take over prescribing. Usually weeks to months; tell your team about any side effects.", SAND, b)

# 9 PDA anxiety
b = head("Why everyday demands can feel like a threat")
b += card(24, 60, 120, 64, PAPER, INK) + txt(84, 84, ["A demand", "“Time for school”"], 12, INK, "middle", True)
b += arrow(146, 92, 186, 92)
b += f'<g transform="translate(232 92)"><circle r="38" fill="{RUST}" opacity=".85"/></g>' + txt(232, 88, ["Anxiety", "shoots up"], 12, PAPER, "middle", True)
b += arrow(272, 92, 312, 92)
b += card(314, 52, 142, 140, PAPER, RUST) + txt(326, 74, ["Avoidance:"], 12.5, RUST, bold=True) + txt(326, 94, ["• distracting", "• excuses", "• negotiating", "• role play", "• meltdown"], 12, INK, lh=17)
b += card(24, 208, 432, 74, MINT, TEAL) + txt(40, 232, ["What helps: lower the pressure, not the expectations of a good life."], 12.5, INK, bold=True)
b += txt(40, 254, ["Offer choices, use indirect wording, build trust and keep calm."], 12)
b += card(24, 138, 270, 54, PAPER, AMBER) + txt(36, 160, ["Even things they want to do,", "like a treat, can feel like a demand."], 11.5)
svg("pda-demands-anxiety", "Why everyday demands can feel like a threat in PDA", "A demand such as time for school leads to anxiety shooting up, which leads to avoidance: distracting, excuses, negotiating, role play or meltdown. Even things they want to do, like a treat, can feel like a demand. What helps: lower the pressure, not the expectations of a good life. Offer choices, use indirect wording, build trust and keep calm.", STONE, b)

# 10 PDA declarative
b = head("Direct demands and gentler ways to say it")
b += txt(130, 66, ["Can raise anxiety"], 12.5, RUST, "middle", True) + txt(352, 66, ["Often lands more gently"], 12.5, TEAL, "middle", True)
pairs = [("Put your shoes on now.", ["I wonder where our", "shoes are hiding."]), ("Brush your teeth.", ["The toothbrushes are", "waiting by the sink."]), ("Tidy your room!", ["I could use a hand with", "these Lego. Any ideas?"])]
for i, (d, g) in enumerate(pairs):
    y = 82 + i * 68
    b += f'<path d="M30 {y}h200a8 8 0 0 1 8 8v36a8 8 0 0 1-8 8h-170l-12 10v-10h-18a8 8 0 0 1-8-8v-36a8 8 0 0 1 8-8z" fill="{PAPER}" stroke="{RUST}" stroke-width="1.5"/>' + txt(130, y + 30, [d], 12, INK, "middle")
    b += f'<path d="M260 {y}h192a8 8 0 0 1 8 8v36a8 8 0 0 1-8 8h-18v10l-12-10h-162a8 8 0 0 1-8-8v-36a8 8 0 0 1 8-8z" fill="{MINT}" stroke="{TEAL}" stroke-width="1.5"/>' + txt(356, y + 23, g, 12, INK, "middle")
svg("pda-declarative-language", "Direct demands and gentler declarative language", "Three pairs of speech bubbles. Direct demands that can raise anxiety: put your shoes on now; brush your teeth; tidy your room. Gentler versions that often land better: I wonder where our shoes are hiding; the toothbrushes are waiting by the sink; I could use a hand with these Lego, any ideas?", SAND, b)
if __name__ == "__main__": print("ok")
