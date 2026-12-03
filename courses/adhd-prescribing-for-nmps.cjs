// CPD course 6. Lessons are HTML. Boxes: "box case", "box key", "box warn".
// Clinical content: check against NICE NG87, the BNF and SmPCs at each yearly review.
module.exports = {
  id: "adhd-prescribing-for-nmps",
  title: "ADHD prescribing for non-medical prescribers: titration, monitoring and shared care",
  short: "Safe ADHD prescribing for nurse, pharmacist and other independent prescribers: the legal framework, choosing medicines, titration, physical health monitoring, controlled drugs and shared care.",
  description: "A self-paced training course for UK non-medical prescribers on ADHD medication: legal and professional framework, NICE NG87 medicine choices, baseline checks, titration, monitoring, controlled drugs, special situations and shared care. 2.5 hours of learning with a certificate of participation.",
  audience: "prescribers",
  for: "Nurse, pharmacist and other independent prescribers who prescribe or monitor ADHD medication, or are preparing to (for example after completing a V300 or equivalent)",
  hours: 2.5,
  price: 59,
  image: "/images/illustrations/cpd-adhd-prescribing.svg",
  checked: "December 2026",
  outcomes: [
    "Explain the legal and professional framework for non-medical prescribing of ADHD medicines, including controlled drugs",
    "Choose medicines in line with NICE NG87 for children, young people and adults",
    "Carry out and record baseline checks, and know when to seek cardiology advice",
    "Plan safe titration and ongoing monitoring of growth, weight, blood pressure, heart rate and side effects",
    "Manage special situations, controlled drug prescribing, driving advice and shared care safely",
  ],
  sources: [
    { title: "NICE NG87: ADHD diagnosis and management (sections 1.5 to 1.8)", url: "https://www.nice.org.uk/guidance/ng87" },
    { title: "Royal Pharmaceutical Society: A Competency Framework for all Prescribers", url: "https://www.rpharms.com/resources/frameworks/prescribing-competency-framework/competency-framework" },
    { title: "BNF: Attention deficit hyperactivity disorder (treatment summary)", url: "https://bnf.nice.org.uk/treatment-summaries/attention-deficit-hyperactivity-disorder/" },
    { title: "NHS England: Responsibility for prescribing between primary and secondary/tertiary care (shared care)", url: "https://www.england.nhs.uk/publication/responsibility-for-prescribing-between-primary-and-secondary-tertiary-care/" },
    { title: "GOV.UK: Drugs and driving: the law", url: "https://www.gov.uk/drug-driving-law" },
  ],
  lessons: [
    {
      title: "The legal and professional framework",
      minutes: 30,
      summary: "Who can prescribe ADHD medicines, controlled drugs law, scope of competence, off-label use and remote prescribing.",
      body: `
<p>Many ADHD services, NHS and independent, now rely on non-medical prescribers (NMPs) to titrate and monitor medication. This is a high-responsibility area: the medicines are effective but include Schedule 2 controlled drugs, need careful physical health monitoring, and are prescribed to people with high rates of co-occurring conditions.</p>

<h2>Who can prescribe ADHD medicines?</h2>
<ul>
<li><strong>Nurse and pharmacist independent prescribers</strong> can prescribe any medicine for any condition within their competence, including Schedule 2 to 5 controlled drugs. (The exception is diamorphine, dipipanone and cocaine for treating addiction, which is not relevant here.) This means they can legally prescribe methylphenidate, lisdexamfetamine and dexamfetamine.</li>
<li><strong>Other independent prescribers</strong>, such as physiotherapists, podiatrists and paramedics, can only prescribe controlled drugs from a specific, limited list, which does not include ADHD stimulants. Check current legislation for your profession.</li>
<li><strong>Supplementary prescribers</strong> can prescribe controlled drugs within an agreed clinical management plan with an independent (medical) prescriber.</li>
</ul>
<div class="box warn"><h3>Legal is not the same as competent</h3><p>Being legally able to prescribe is the starting point. You must also be competent for the specific medicines, population (children, adults, people with complex needs) and setting, and your employer must authorise this area of practice. Your scope should be written down, for example in your prescribing registration with your organisation.</p></div>

<h2>The Competency Framework for all Prescribers</h2>
<p>The Royal Pharmaceutical Society's <em>Competency Framework for all Prescribers</em> (updated 2021) is adopted by the NMC, HCPC and GPhC. It describes ten competencies in two domains: the consultation (assess, identify options, reach a shared decision, prescribe, provide information, monitor and review) and prescribing governance (prescribe safely, prescribe professionally, improve prescribing practice, prescribe as part of a team). Use it to map your development in ADHD prescribing.</p>

<h2>Building competence in ADHD prescribing</h2>
<ul>
<li>Knowledge of ADHD and its common co-occurring conditions</li>
<li>Knowledge of each medicine: pharmacology, licensing, dosing, interactions, side effects and formulations</li>
<li>Supervised practice: titrating under a named supervisor, with case review</li>
<li>Clear escalation routes to a consultant or senior prescriber</li>
<li>Regular audit of your prescribing</li>
</ul>
<p>Our guide <a href="/professionals/non-medical-prescriber/">Becoming a non-medical prescriber in the UK</a> covers the V300 and routes into this work.</p>

<h2>Licensing and off-label prescribing</h2>
<p>Licences differ by medicine, brand and age group. Some products are licensed for children and young people but not for starting in adults, and guanfacine is licensed for children and young people but not for adults. NMPs can prescribe off-label when it is in the patient's best interest and supported by evidence or guidance, but you take on extra responsibility: you must be satisfied it is the best option, explain this to the patient and document it. Many organisations need senior agreement for off-label ADHD prescribing.</p>

<h2>Remote prescribing</h2>
<p>Much ADHD care is delivered remotely. The UK healthcare regulators' joint <em>High level principles for good practice in remote consultations and prescribing</em> apply. Take particular care with controlled drugs: confirm identity, have access to the patient's records, make sure physical health checks (blood pressure, heart rate, weight) are reliable, and know how you will act on abnormal results.</p>

<div class="box case"><h3>Case example: Kemi</h3><p>Kemi is a mental health nurse who has just qualified as an independent prescriber. Her new employer, an online ADHD service, asks her to start titrating adults on lisdexamfetamine next week. She has never prescribed a controlled drug.</p><p><strong>Think:</strong> what does Kemi need in place before she starts? Who should she talk to?</p></div>

<div class="box"><h3>Guided reading (about 15 minutes)</h3><ul><li>The RPS <a href="https://www.rpharms.com/resources/frameworks/prescribing-competency-framework/competency-framework" target="_blank" rel="noopener">Competency Framework for all Prescribers</a>, the summary of the ten competencies.</li></ul></div>`,
      reflect: "Map your current ADHD prescribing practice (or planned practice) against the ten competencies. Which one do you feel least confident about, and what will you do to develop it?",
    },
    {
      title: "Choosing a medicine: NICE NG87",
      minutes: 30,
      summary: "Medicine choices for children, young people and adults; formulations; and the place of non-drug treatment.",
      body: `
<p>NICE NG87 sets out the order in which ADHD medicines should usually be considered. Medication is one part of a treatment plan that should also include information, support and environmental changes.</p>

<h2>Before medicine</h2>
<ul>
<li><strong>Children under 5:</strong> NICE recommends parent training programmes first. Do not offer medication to under-5s without a second specialist opinion from an ADHD service with expertise in that age group.</li>
<li><strong>Children 5 and over and young people:</strong> give information and support, and environmental modifications. Offer medication if ADHD symptoms are still causing significant impairment in at least one domain after these have been put in place and reviewed.</li>
<li><strong>Adults:</strong> offer medication if ADHD symptoms are still causing significant impairment in at least one domain after environmental modifications have been put in place and reviewed. Non-drug treatment (such as structured support or CBT-based approaches) can be offered too.</li>
</ul>

<h2>Order of medicines in NG87</h2>
<table><thead><tr><th></th><th>Children 5+ and young people</th><th>Adults</th></tr></thead><tbody>
<tr><td>First line</td><td>Methylphenidate (short or long acting)</td><td>Lisdexamfetamine or methylphenidate</td></tr>
<tr><td>If not enough benefit after a 6-week trial at an adequate dose</td><td>Switch to lisdexamfetamine</td><td>Switch to the other first-line medicine</td></tr>
<tr><td>If lisdexamfetamine helps but its longer effect is not tolerated</td><td>Consider dexamfetamine</td><td>Not a routine step for adults in NG87; may be used on specialist advice (check the current recommendations)</td></tr>
<tr><td>If stimulants are not tolerated or don't help</td><td>Atomoxetine or guanfacine</td><td>Atomoxetine</td></tr>
</tbody></table>
<p>Medicines outside this list (such as clonidine, bupropion or modafinil) should only be used on the advice of a tertiary ADHD service. Always check the current NICE recommendations and BNF, as the guideline is kept under review.</p>

<h2>Stimulants and non-stimulants</h2>
<ul>
<li><strong>Stimulants</strong> (methylphenidate, lisdexamfetamine, dexamfetamine) work quickly, so a dose change can be judged within days. They are Schedule 2 controlled drugs.</li>
<li><strong>Atomoxetine</strong> is a non-stimulant (a noradrenaline reuptake inhibitor). It takes several weeks to reach full effect. It is not a controlled drug.</li>
<li><strong>Guanfacine</strong> is a non-stimulant (an alpha-2A agonist). It must be stopped gradually because of the risk of rebound high blood pressure. It is not a controlled drug.</li>
</ul>

<h2>Formulations matter</h2>
<p>Modified-release methylphenidate products have different release profiles (the proportion released immediately and later). They are <strong>not interchangeable</strong>, so prescribe by brand and avoid switching without review. Consider:</p>
<ul>
<li>how long cover is needed (school day, evening homework, work, driving)</li>
<li>whether the person can swallow tablets or capsules (some capsules can be opened and sprinkled on food; check the product information)</li>
<li>misuse and diversion risk (lisdexamfetamine is a prodrug, which may lower misuse potential)</li>
<li>supply: check current availability, as there have been national shortages</li>
</ul>

<h2>Shared decision-making</h2>
<p>Talk through benefits, side effects, how long each medicine takes to work, the need for monitoring, and what happens if it doesn't work. Many people have strong views about medication, shaped by family, social media or past experiences. Our family guide <a href="/families/adhd-medication-uk/">ADHD medication in the UK</a> is a plain-language resource you can share.</p>

<div class="box case"><h3>Case example: Ruby, 9</h3><p>Ruby has combined ADHD. School has put adjustments in place and her parents have completed a parenting course, but she is still struggling a lot in class and her self-esteem is falling. She finds it hard to swallow tablets. Her parents are worried medication will "change her personality".</p><p><strong>Think:</strong> what would NICE suggest first? Which formulation issues matter? How would you address her parents' worry?</p></div>

<div class="box"><h3>Guided reading (about 15 minutes)</h3><ul><li>NICE NG87 section 1.7 "Medication" on the <a href="https://www.nice.org.uk/guidance/ng87/chapter/Recommendations" target="_blank" rel="noopener">NICE website</a>.</li><li>The BNF <a href="https://bnf.nice.org.uk/treatment-summaries/attention-deficit-hyperactivity-disorder/" target="_blank" rel="noopener">ADHD treatment summary</a>.</li></ul></div>`,
      reflect: "Think about the last time you (or a colleague) chose an ADHD medicine and formulation. What did you weigh up? Would anything in this lesson have changed the choice or the conversation?",
    },
    {
      title: "Baseline checks and titration",
      minutes: 30,
      summary: "What to check before starting, when to get cardiology advice, and how to titrate safely.",
      body: `
<p>Careful baseline checks make treatment safer and give you something to compare with later. Careful titration finds the dose that gives the most benefit with the fewest side effects.</p>

<h2>Baseline before starting medication</h2>
<p>NICE NG87 recommends that, before starting medication, you:</p>
<ul>
<li>confirm the person meets the criteria for ADHD and that medication is needed</li>
<li>assess mental health and social circumstances, including co-occurring conditions (such as anxiety, tics, psychosis, bipolar disorder, eating disorders and substance use)</li>
<li>ask about personal and family cardiovascular history, including fainting or breathlessness on exercise, palpitations and sudden death in young relatives</li>
<li>take a full list of current medicines, including over-the-counter and recreational drugs</li>
<li>record height and weight (on a growth chart for children and young people)</li>
<li>record baseline heart rate and blood pressure (using centiles for children and young people), using a cuff of the right size</li>
<li>carry out a cardiovascular examination</li>
<li>assess the risk of misuse and diversion</li>
</ul>
<div class="box key"><h3>ECG and cardiology advice</h3><p>NICE advises against routine ECGs and blood tests before starting ADHD medication unless there is a clinical indication. Consider an ECG, for example, if the person has a history of serious cardiac disease, a family history of sudden death in young people, or abnormal findings on cardiac examination, or is taking another medicine that increases cardiac risk.</p>
<p>Get a cardiology opinion before starting if there is, for example: known congenital heart disease or previous heart surgery; sudden death of a first-degree relative under 40 suggesting heart disease; breathlessness on exertion compared with peers; fainting on exertion or in response to fright or noise; palpitations that are rapid, regular and start and stop suddenly; chest pain suggesting a cardiac cause; signs of heart failure; a heart murmur; or (in adults) blood pressure in the hypertensive range.</p></div>
<p>This list is a summary. Read the full recommendation in NG87 and follow your local protocol.</p>

<h2>Titration</h2>
<ul>
<li><strong>Start low and go slow:</strong> use the starting doses in the BNF and product information.</li>
<li><strong>Weekly contact:</strong> NICE recommends weekly contact during titration. This can be by phone or video, but you need reliable readings of heart rate and blood pressure.</li>
<li><strong>Measure benefit and side effects</strong> at each step, using the same rating scales as at baseline and asking about specific goals ("Can you finish your homework?", "How is driving?").</li>
<li><strong>Increase in steps</strong> until symptoms are well controlled, side effects become a problem, or the maximum licensed dose is reached.</li>
<li><strong>Stimulants:</strong> each dose can be judged within days to a week. <strong>Atomoxetine:</strong> allow several weeks for full effect. <strong>Guanfacine:</strong> increase weekly as per the product information, watching blood pressure, heart rate and sedation.</li>
<li><strong>Decide on the optimal dose</strong> with the person, and record why.</li>
</ul>

<h2>Common side effects to ask about</h2>
<table><thead><tr><th>Medicine</th><th>Common side effects</th></tr></thead><tbody>
<tr><td>Stimulants</td><td>Reduced appetite and weight loss, difficulty sleeping, headache, stomach ache, raised heart rate and blood pressure, anxiety or irritability, "rebound" as the dose wears off; tics may appear or worsen</td></tr>
<tr><td>Atomoxetine</td><td>Nausea, reduced appetite, tiredness, raised heart rate and blood pressure, sexual dysfunction in adults; rare liver injury; monitor for suicidal thoughts</td></tr>
<tr><td>Guanfacine</td><td>Sleepiness, tiredness, low blood pressure and heart rate, dizziness, weight gain; rebound high blood pressure if stopped suddenly</td></tr>
</tbody></table>

<div class="box case"><h3>Case example: Dan, 34</h3><p>Dan is in week 3 of lisdexamfetamine titration. His focus at work is "transformed", but he is sleeping five hours a night, has lost 3 kg and his resting heart rate is 104 (baseline 76). His blood pressure is 138/88 (baseline 124/80).</p><p><strong>Think:</strong> what would you do next? What would you ask about caffeine, timing and other factors?</p></div>

<div class="box"><h3>Guided reading (about 15 minutes)</h3><ul><li>NICE NG87 section 1.5 "Baseline assessment" and the titration recommendations, on the <a href="https://www.nice.org.uk/guidance/ng87/chapter/Recommendations" target="_blank" rel="noopener">NICE website</a>.</li></ul></div>`,
      reflect: "Review the baseline checklist you use (or your service uses) against this lesson. Is anything missing, such as misuse and diversion risk or cuff size? What will you change?",
    },
    {
      title: "Ongoing monitoring and special situations",
      minutes: 30,
      summary: "Growth, weight, heart rate and blood pressure monitoring; annual review; tics, psychosis, substance use, pregnancy and driving.",
      body: `
<p>Once a person is on a stable dose, monitoring keeps treatment safe and makes sure it is still helping.</p>

<h2>Routine monitoring (NICE NG87)</h2>
<table><thead><tr><th>What</th><th>Children and young people</th><th>Adults</th></tr></thead><tbody>
<tr><td>Height</td><td>Every 6 months, on a growth chart</td><td>Not needed</td></tr>
<tr><td>Weight</td><td>Age 10 and under: every 3 months. Over 10: at 3 and 6 months after starting, then every 6 months</td><td>Every 6 months</td></tr>
<tr><td>Heart rate and blood pressure</td><td>Before and after every dose change, and every 6 months (compare with centiles)</td><td>Before and after every dose change, and every 6 months</td></tr>
<tr><td>Effectiveness and side effects</td><td colspan="2">At each review, using the same measures as at baseline</td></tr>
<tr><td>Review by an ADHD specialist</td><td colspan="2">At least once a year, to decide if medication is still needed and still the best choice</td></tr>
</tbody></table>

<h2>When readings are abnormal</h2>
<ul>
<li><strong>Weight and growth:</strong> if weight loss or poor growth is a concern, look at timing of doses, calorie-dense food when appetite is better (for example breakfast before the dose and a later evening meal), and consider a dose reduction or a planned break. Refer if growth is significantly affected.</li>
<li><strong>Heart rate and blood pressure:</strong> NICE advises that if a person has a sustained resting tachycardia (over 120 beats per minute), arrhythmia, or a systolic blood pressure above the 95th centile (or a clinically significant increase) on two occasions, you should reduce the dose and refer to a paediatric hypertension specialist or adult physician. In adults, follow the same principle using adult blood pressure thresholds.</li>
<li><strong>New palpitations, chest pain or fainting:</strong> stop and seek urgent medical review.</li>
</ul>

<h2>Special situations</h2>
<ul>
<li><strong>Tics:</strong> stimulants can make tics worse in some people, but many people with tics tolerate them well. Review whether tics are related to medication and whether the benefit outweighs the impact. See our guide <a href="/professionals/tics-and-neurodivergence/">Tics and neurodivergence</a>.</li>
<li><strong>Psychosis or mania:</strong> stop the medication and arrange an urgent psychiatric assessment if psychotic or manic symptoms develop. Use particular caution with stimulants in people with bipolar disorder.</li>
<li><strong>Seizures:</strong> if seizures develop or get worse, stop the medicine and review.</li>
<li><strong>Substance use:</strong> ADHD greatly increases the risk of substance use. It is not an automatic reason to withhold treatment, but needs a careful plan, possibly with addiction services, and choice of medicines with lower misuse potential.</li>
<li><strong>Anxiety:</strong> often improves when ADHD is treated, but can worsen on stimulants. Review timing and dose, or consider a non-stimulant.</li>
<li><strong>Pregnancy and breastfeeding:</strong> discuss contraception and plans for pregnancy. Decisions about continuing medication in pregnancy should be individual and informed by specialist advice (for example UK Teratology Information Service resources).</li>
<li><strong>Interactions:</strong> stimulants must not be used with, or within 14 days of, MAOIs. Atomoxetine levels rise with strong CYP2D6 inhibitors such as fluoxetine and paroxetine. Guanfacine is affected by CYP3A4 inhibitors and inducers. Always check the BNF.</li>
</ul>

<h2>Driving</h2>
<p>Amphetamine is one of the drugs specified in the drug-driving law (section 5A of the Road Traffic Act 1988). People taking lisdexamfetamine or dexamfetamine as prescribed have a <strong>medical defence</strong> as long as they follow advice and are not impaired. Advise them to carry evidence of their prescription. Everyone with ADHD should be told to inform the DVLA if their condition or medication affects their ability to drive safely. See our guide <a href="/families/driving-autism-adhd/">Driving with autism or ADHD</a>.</p>

<div class="box case"><h3>Case example: Ethan, 14</h3><p>Ethan has been on methylphenidate for a year. At review, his weight has fallen from the 50th to the 25th centile and his height from the 50th to the 40th centile. He says the medicine "really helps" at school. He eats almost nothing at lunch.</p><p><strong>Think:</strong> what would you discuss with Ethan and his parents? What changes could help, and when would you refer?</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>NICE NG87 section 1.8 "Maintenance and monitoring" on the <a href="https://www.nice.org.uk/guidance/ng87/chapter/Recommendations" target="_blank" rel="noopener">NICE website</a>.</li><li>GOV.UK <a href="https://www.gov.uk/drug-driving-law" target="_blank" rel="noopener">Drugs and driving: the law</a>.</li></ul></div>`,
      reflect: "How does your service make sure monitoring actually happens, especially for people seen remotely or prescribed by a GP under shared care? Where could a check be missed, and how would you know?",
    },
    {
      title: "Controlled drugs, shared care and safe systems",
      minutes: 30,
      summary: "Writing CD prescriptions, quantities, misuse and diversion, shared care agreements, Right to Choose and audit.",
      body: `
<p>This lesson brings together the systems that keep ADHD prescribing safe over time.</p>

<h2>Prescribing Schedule 2 controlled drugs</h2>
<ul>
<li>Methylphenidate, lisdexamfetamine and dexamfetamine are <strong>Schedule 2</strong> controlled drugs. Atomoxetine and guanfacine are not controlled drugs.</li>
<li>A Schedule 2 prescription must include the patient's name and address, the medicine's form and strength, the dose, and the total quantity (or number of dose units) <strong>in both words and figures</strong>, and be signed and dated by the prescriber. Electronic prescriptions must meet the same requirements.</li>
<li>Prescriptions are valid for <strong>28 days</strong> from the date on the prescription.</li>
<li>Good practice (and Department of Health guidance) is to prescribe <strong>no more than 30 days' supply</strong> at a time, unless there is a clear clinical reason, which you should document.</li>
<li>Schedule 2 controlled drugs cannot be prescribed on repeatable prescriptions (repeat dispensing).</li>
</ul>

<h2>Misuse and diversion</h2>
<ul>
<li>Assess risk at baseline and review it. Ask about others in the household, previous substance use, and safe storage, especially with children and teenagers.</li>
<li>Watch for early requests, "lost" prescriptions, requests for specific brands or immediate-release products only, and escalating doses without clear benefit.</li>
<li>Consider medicines with lower misuse potential where risk is higher.</li>
<li>Know how to report concerns to your organisation's Controlled Drugs Accountable Officer.</li>
</ul>

<h2>Shared care</h2>
<p>Under shared care, the specialist (which may be you) starts and stabilises treatment, and then the GP takes over prescribing and routine monitoring, with specialist support and annual review. NHS England guidance on responsibility for prescribing makes clear that:</p>
<ul>
<li>a GP should only take on prescribing they are competent and willing to manage, and can decline, but must say why</li>
<li>the specialist keeps responsibility until the agreement is accepted</li>
<li>the agreement should be clear about who does what: monitoring, reviews, dose changes, and what to do if problems arise</li>
</ul>
<p>To make shared care more likely to be accepted, send a clear assessment report, the baseline and titration records, the stable dose, the monitoring plan, and contact details for advice. Our guide <a href="/professionals/adhd-shared-care/">ADHD medication shared care agreements</a> covers what GPs look for, including for patients assessed through Right to Choose or privately.</p>
<div class="box warn"><h3>When shared care is declined</h3><p>Patients can be left without medication if a GP declines shared care and the specialist service does not continue prescribing. Plan for this before you start medication: tell patients what will happen if shared care is not accepted, and do not start a medicine you cannot safely continue.</p></div>

<h2>Safe systems</h2>
<ul>
<li><strong>Documentation:</strong> baseline, every titration step (dose, benefits, side effects, heart rate, blood pressure, weight), the reason for the final dose, and the monitoring plan.</li>
<li><strong>Recall systems:</strong> so 6-monthly monitoring and annual reviews are not missed.</li>
<li><strong>Clear escalation</strong> to a senior prescriber or psychiatrist.</li>
<li><strong>Audit:</strong> for example, the proportion of patients with blood pressure recorded at each dose change, or the time from referral to annual review.</li>
<li><strong>Supervision</strong> and peer review of your prescribing decisions, especially complex cases.</li>
</ul>

<div class="box case"><h3>Case example: Lucy, 27</h3><p>Lucy was assessed and titrated by a Right to Choose provider. Her GP declines shared care because "we don't have capacity to monitor ADHD medication". Lucy has three weeks of medication left and her provider says it only offers titration.</p><p><strong>Think:</strong> what should have happened before Lucy started medication? What can be done now, and by whom?</p></div>

<div class="box"><h3>Guided reading (about 15 minutes)</h3><ul><li>NHS England, <a href="https://www.england.nhs.uk/publication/responsibility-for-prescribing-between-primary-and-secondary-tertiary-care/" target="_blank" rel="noopener">Responsibility for prescribing between primary and secondary/tertiary care</a>.</li><li>Our guide <a href="/professionals/adhd-shared-care/">ADHD medication shared care agreements</a>.</li></ul></div>`,
      reflect: "Choose one part of your ADHD prescribing system (documentation, recall, shared care, escalation or audit). What is one change you could make in the next month to make it safer?",
    },
  ],
  quiz: [
    { q: "Can a nurse independent prescriber legally prescribe methylphenidate for ADHD?", options: ["No, only doctors can", "Yes, nurse and pharmacist independent prescribers can prescribe Schedule 2 controlled drugs within their competence", "Only under a patient group direction", "Only for adults"], answer: 1, why: "Nurse and pharmacist independent prescribers can prescribe Schedule 2 to 5 controlled drugs within their competence (except diamorphine, dipipanone and cocaine for addiction)." },
    { q: "According to NICE NG87, what is first-line medication for children aged 5 and over?", options: ["Atomoxetine", "Guanfacine", "Methylphenidate", "Clonidine"], answer: 2, why: "Methylphenidate (short or long acting) is first line for children aged 5 and over and young people." },
    { q: "What is first-line medication for adults in NICE NG87?", options: ["Lisdexamfetamine or methylphenidate", "Atomoxetine only", "Guanfacine", "Modafinil"], answer: 0, why: "NG87 recommends lisdexamfetamine or methylphenidate as first line for adults." },
    { q: "Why should modified-release methylphenidate be prescribed by brand?", options: ["Because brands are cheaper", "Because their release profiles differ, so they are not interchangeable", "Because it is a legal requirement for all medicines", "Because generic names are not allowed"], answer: 1, why: "Different products release different proportions immediately and later, so switching can change the effect." },
    { q: "Is an ECG routinely needed before starting stimulants?", options: ["Yes, always", "No, only when there is a clinical indication, such as serious cardiac history, family history of sudden death in young people or abnormal examination findings", "Only for adults", "Only for children"], answer: 1, why: "NICE advises against routine ECGs; consider one when there is a clinical indication." },
    { q: "How often should NICE suggest contact during titration?", options: ["Weekly", "Monthly", "Every 3 months", "Only at the end"], answer: 0, why: "NICE recommends weekly contact during titration, which can be by phone or video if reliable measurements are available." },
    { q: "How often should heart rate and blood pressure be checked once a person is stable?", options: ["Never", "Every 6 months, and before and after every dose change", "Every 2 years", "Only if symptoms occur"], answer: 1, why: "NICE recommends checking before and after every dose change and every 6 months." },
    { q: "What must be written in both words and figures on a Schedule 2 controlled drug prescription?", options: ["The patient's age", "The total quantity (or number of dose units)", "The prescriber's registration number", "The pharmacy's address"], answer: 1, why: "The total quantity must be written in both words and figures." },
    { q: "Which medicine needs to be stopped gradually because of the risk of rebound high blood pressure?", options: ["Methylphenidate", "Lisdexamfetamine", "Guanfacine", "Atomoxetine"], answer: 2, why: "Guanfacine should be tapered when stopped, because stopping suddenly can cause rebound hypertension." },
    { q: "A GP declines shared care. Who keeps responsibility for prescribing?", options: ["Nobody", "The patient", "The specialist service, until shared care is agreed", "The pharmacist"], answer: 2, why: "The specialist keeps responsibility until a shared care agreement is accepted. Plan for this before starting medication." },
  ],
};
