// CPD course 2. Lessons are HTML. Boxes: "box case", "box key", "box warn".
module.exports = {
  id: "adult-adhd-assessment",
  title: "Adult ADHD assessment: history, rating scales and pitfalls",
  short: "How to assess ADHD in adults well: what NICE NG87 expects, taking a lifetime history, using rating scales properly and avoiding the common mistakes.",
  description: "A self-paced training course for UK clinicians on assessing ADHD in adults to NICE NG87: lifetime history, collateral information, rating scales, impairment and pitfalls. 2 hours of learning with a certificate of participation.",
  audience: "assessors",
  for: "Clinicians who assess, or are training to assess, adults for ADHD, in NHS, Right to Choose or private services",
  hours: 2,
  price: 49,
  image: "/images/illustrations/cpd-adult-adhd.svg",
  checked: "December 2026",
  outcomes: [
    "Describe what NICE NG87 and DSM-5-TR or ICD-11 require for an adult ADHD diagnosis",
    "Take a structured lifetime history that shows onset, pervasiveness and impairment",
    "Use rating scales and semi-structured interviews (such as DIVA-5 and ACE+) appropriately, knowing their limits",
    "Recognise conditions that mimic or co-occur with ADHD in adults",
    "Avoid common pitfalls, including over- and under-diagnosis and poor-quality rapid assessments",
  ],
  sources: [
    { title: "NICE NG87: Attention deficit hyperactivity disorder: diagnosis and management", url: "https://www.nice.org.uk/guidance/ng87" },
    { title: "UK Adult ADHD Network (UKAAN): ACE+ and resources", url: "https://www.ukaan.org/" },
    { title: "DIVA Foundation: DIVA-5 diagnostic interview", url: "https://www.divacenter.eu/" },
    { title: "NHS England: ADHD programme and taskforce", url: "https://www.england.nhs.uk/mental-health/adhd/" },
  ],
  lessons: [
    {
      title: "Adult ADHD in the UK: the framework",
      minutes: 25,
      summary: "NICE NG87, diagnostic criteria for adults, who can diagnose, and why demand has grown so fast.",
      body: `
<p>Adult ADHD was barely recognised in UK services 20 years ago. It is now one of the most requested assessments in mental health, with long NHS waits, a fast-growing private and Right to Choose sector, and public debate about over- and under-diagnosis. In this setting, careful, defensible assessments matter more than ever.</p>

<h2>What NICE NG87 says</h2>
<p>NICE NG87 (2018, updated 2019) covers children, young people and adults. For diagnosis, it says:</p>
<ul>
<li>ADHD should only be diagnosed by a <strong>specialist psychiatrist, paediatrician or other appropriately qualified healthcare professional</strong> with training and expertise in ADHD diagnosis.</li>
<li>Diagnosis should be based on a <strong>full clinical and psychosocial assessment</strong>, including discussion of behaviour and symptoms in different settings of everyday life, a <strong>full developmental and psychiatric history</strong>, observer reports and assessment of mental state.</li>
<li>Diagnosis should <strong>not</strong> be made solely on the basis of rating scales or observational data, although these are valuable additions.</li>
<li>Symptoms should meet DSM-5 or ICD criteria, cause <strong>at least moderate</strong> psychological, social, educational or occupational impairment, and be <strong>pervasive</strong>, occurring in two or more important settings.</li>
</ul>
<p>NICE also recognises groups who are often missed, including women and girls, people with learning disabilities, people in prison or with a history of offending, and people with mood or anxiety disorders, substance misuse or a close relative with ADHD.</p>

<h2>The diagnostic criteria for adults</h2>
<p>DSM-5-TR lists nine inattentive symptoms and nine hyperactive-impulsive symptoms. For people aged 17 and over, it needs:</p>
<ul>
<li><strong>five or more</strong> symptoms in either domain (or both), present for at least six months, to a degree that is inconsistent with developmental level</li>
<li><strong>several symptoms present before age 12</strong></li>
<li>several symptoms present in <strong>two or more settings</strong>, such as home, work, study or relationships</li>
<li>clear evidence that symptoms <strong>interfere with or reduce the quality of</strong> social, academic or occupational functioning</li>
<li>symptoms are <strong>not better explained</strong> by another mental disorder</li>
</ul>
<p>ICD-11 (6A05) describes the same condition, with presentations that are predominantly inattentive, predominantly hyperactive-impulsive, or combined. It does not use exact symptom counts, which gives more room for clinical judgement and makes a careful explanation of your reasoning even more important.</p>
<div class="box key"><h3>Four questions every assessment must answer</h3><ol>
<li><strong>Symptoms:</strong> are there enough ADHD symptoms now?</li>
<li><strong>Onset:</strong> were several present in childhood (before 12)?</li>
<li><strong>Pervasiveness and impairment:</strong> do they cause real difficulties in more than one area of life?</li>
<li><strong>Explanation:</strong> is ADHD the best explanation, or is something else (or something as well) going on?</li>
</ol></div>

<h2>Why has demand grown?</h2>
<p>Several things have happened at once: better awareness of ADHD in adults and in women, social media, earlier diagnosis of children and their parents recognising themselves, NHS Right to Choose in England, and the high cost of untreated ADHD becoming clearer. NHS England set up an ADHD taskforce, which published its final report in 2025, calling for better data, a needs-led approach and more consistent services.</p>
<p>High demand creates pressure to assess faster. Shorter assessments are not always worse, but they must still answer the four questions above. Our guide <a href="/families/right-to-choose/">NHS Right to Choose for ADHD and autism</a> explains how patients reach many services.</p>

<div class="box case"><h3>Case example: Tom, 29</h3><p>Tom completes an online questionnaire, has a 45-minute video call and is diagnosed with combined ADHD. The report lists his current symptoms but says nothing about childhood, has no information from anyone else, and does not mention his daily cannabis use. His GP declines shared care.</p><p><strong>Think:</strong> which of the four questions has the assessment not answered? Why might the GP be reluctant to take on prescribing?</p></div>

<div class="box"><h3>Guided reading (about 15 minutes)</h3><ul><li>NICE NG87 section 1.3 "Diagnosis" on the <a href="https://www.nice.org.uk/guidance/ng87/chapter/Recommendations" target="_blank" rel="noopener">NICE website</a>.</li><li>Our professional guide <a href="/professionals/adhd-assessors/">Becoming an ADHD assessor in the UK</a>.</li></ul></div>`,
      reflect: "Think about the adult ADHD assessments you do or see. Which of the four questions (symptoms, onset, pervasiveness and impairment, explanation) is most often answered weakly? Why do you think that is?",
    },
    {
      title: "The lifetime history",
      minutes: 30,
      summary: "Taking a history that shows childhood onset and current impairment, and getting good collateral information.",
      body: `
<p>The clinical interview is the heart of an adult ADHD assessment. Your aim is to build a picture of the person across their whole life, with concrete examples, and to understand the impact on their functioning now.</p>

<h2>Structure the interview</h2>
<p>Most experienced assessors use a structured or semi-structured format, so every symptom is asked about in childhood and adulthood. Two widely used, freely available options are:</p>
<ul>
<li><strong>DIVA-5</strong>, the Diagnostic Interview for ADHD in Adults, based on DSM-5 criteria, with examples for each symptom in childhood and adulthood. It is available from the DIVA Foundation in many languages, including a version for use with people with intellectual disability (DIVA-5-ID).</li>
<li><strong>ACE+</strong>, the Adult ADHD Clinical Evaluation from the UK Adult ADHD Network (UKAAN), which also prompts for co-occurring conditions and differential diagnoses.</li>
</ul>
<p>Download them from their official sources and follow their licence terms. Use them as frameworks for a conversation, not as forms to read out.</p>

<h2>Ask for examples, not labels</h2>
<p>Many adults arrive having read about ADHD and describe themselves in the language of the criteria: "I'm easily distracted", "I hyperfocus", "I have RSD". That is useful, but you need examples that show frequency, severity and impact:</p>
<ul>
<li>"Tell me about the last time you missed a deadline. What happened?"</li>
<li>"How do you manage bills and post? What happens when a letter arrives?"</li>
<li>"How many jobs have you had? Why did each one end?"</li>
<li>"What did your school reports say? Did teachers ever comment on your concentration, or how you behaved?"</li>
<li>"What do you do to cope? What happens when those strategies are not available?"</li>
</ul>
<p>Compensation strategies are important evidence. Many adults, particularly those who are highly able, have built elaborate systems (alarms, lists, working late, relying on a partner) that hide their difficulties at a high cost.</p>

<h2>Childhood onset</h2>
<p>You need evidence that several symptoms were present before age 12. Adults' memories of childhood are imperfect, so look for:</p>
<ul>
<li><strong>School reports</strong>, which are often revealing ("could do better if he concentrated", "chatty", "daydreams", "disorganised").</li>
<li><strong>A parent, older sibling or other relative</strong> who knew them as a child, by interview or questionnaire.</li>
<li>Specific memories: being moved to the front of class, detentions, lost belongings, injuries, school moves.</li>
</ul>
<p>Symptoms may have been <em>present</em> in childhood but only became <em>impairing</em> later, when structure fell away (leaving home, university, a first job, having children). DSM-5-TR recognises this. What you are looking for is evidence that the underlying pattern started early, not that the person was struggling at school.</p>

<h2>Current impairment</h2>
<p>Ask about each area of life: work or study, home and money, relationships and parenting, driving and safety, physical and mental health. Rating tools such as the Weiss Functional Impairment Rating Scale can help structure this. Impairment is what turns traits into a diagnosis: many people have some ADHD-like traits without them affecting their lives enough to meet criteria.</p>

<h2>Collateral information now</h2>
<p>Someone who knows the person well now, such as a partner, close friend or parent, can describe what they see in everyday life. Some people underestimate their symptoms; others, especially those who are anxious or low in mood, rate themselves more severely. With consent, a short conversation or questionnaire with an informant is one of the most useful parts of the assessment.</p>

<div class="box warn"><h3>When there is no informant</h3><p>A missing informant does not rule out a diagnosis. Note it, rely more on school reports, records and detailed examples, and be cautious about the strength of your conclusions.</p></div>

<div class="box case"><h3>Case example: Aisha, 38</h3><p>Aisha is a senior solicitor. She says she has "always been disorganised" but has never missed a deadline. With more questions, you learn she works until 2am most nights to catch up, has a cleaner and an assistant who keep her life running, and her school reports said she was "bright but scatty" and "must stop talking in class".</p><p><strong>Think:</strong> how would you describe her impairment? What else would you want to know?</p></div>

<div class="box"><h3>Guided reading (about 15 minutes)</h3><ul><li>Look at the structure of DIVA-5 or ACE+ from their official sites: the <a href="https://www.divacenter.eu/" target="_blank" rel="noopener">DIVA Foundation</a> or <a href="https://www.ukaan.org/" target="_blank" rel="noopener">UKAAN</a>.</li></ul></div>`,
      reflect: "How do you currently gather evidence of childhood onset when there are no school reports and no parent available? Write down two questions you will add to your interview after this lesson.",
    },
    {
      title: "Rating scales: useful, but not the answer",
      minutes: 20,
      summary: "Self-report and observer scales, what they measure, how to interpret them, and symptom validity.",
      body: `
<p>Rating scales are quick, cheap and familiar to patients. They are also easily over-relied upon. NICE is clear that they are a useful addition to a clinical assessment, not a substitute for one.</p>

<h2>Common scales</h2>
<table><thead><tr><th>Scale</th><th>What it is</th><th>Notes</th></tr></thead><tbody>
<tr><td>ASRS v1.1 (Adult ADHD Self-Report Scale)</td><td>18-item self-report based on DSM criteria, with a 6-item screen</td><td>Developed with the World Health Organization; useful for screening</td></tr>
<tr><td>CAARS-2 (Conners' Adult ADHD Rating Scales)</td><td>Self-report and observer versions, with norms</td><td>Commercial: must be bought from the publisher</td></tr>
<tr><td>BAARS-IV (Barkley Adult ADHD Rating Scale)</td><td>Current and childhood symptoms, self and other</td><td>Commercial</td></tr>
<tr><td>WFIRS (Weiss Functional Impairment Rating Scale)</td><td>Impairment across domains</td><td>Helps describe impact, not symptoms</td></tr>
<tr><td>WURS (Wender Utah Rating Scale)</td><td>Retrospective childhood symptoms</td><td>Prone to recall bias</td></tr>
</tbody></table>
<p>Always use the official version and follow its licence. Never photocopy or reproduce commercial scales.</p>

<h2>Interpreting scores</h2>
<ul>
<li><strong>High self-report scores are not specific to ADHD.</strong> People with anxiety, depression, trauma, sleep problems, autism and personality difficulties often score highly.</li>
<li><strong>Low scores do not rule ADHD out.</strong> Some people under-report, especially when they have lived with symptoms all their life and think they are normal, or when they have strong compensation strategies.</li>
<li><strong>Look at item-level answers.</strong> Which items are endorsed is often more informative than the total.</li>
<li><strong>Compare self and informant ratings.</strong> Large gaps are worth exploring, not dismissing.</li>
</ul>

<h2>Objective tests</h2>
<p>Computerised continuous performance tests, such as the QbTest, measure attention, impulsivity and activity. They can add information and help some services with consistency, but they do not diagnose ADHD on their own. NICE diagnostics guidance DG60 (digital technologies for assessing ADHD) looked at QbTest in children and young people, and is clear that it supports, and does not replace, clinical assessment. There is less evidence for adults.</p>

<h2>Symptom validity</h2>
<p>Most people who seek an ADHD assessment are honest about their difficulties. However, some may exaggerate symptoms, for example to obtain stimulant medication, extra time in exams, or because they are convinced they have ADHD. Research suggests that self-report scales are easy to "fake good" or "fake bad".</p>
<div class="box key"><h3>Good practice on validity</h3><ul>
<li>Look for consistency between history, examples, informant reports and records.</li>
<li>Be curious about very high scores on every item, symptoms that sound copied from a checklist, and requests for a specific medicine.</li>
<li>Some services use embedded validity scales (in some commercial scales) or separate symptom validity tests. These need training to interpret.</li>
<li>Never accuse. Explain that you need examples to make a safe decision, and document your reasoning.</li>
</ul></div>

<div class="box case"><h3>Case example: Jordan, 22</h3><p>Jordan scores 70 out of 72 on the ASRS. Their partner rates them in the mild range. Jordan is in the final year of a degree, sleeps four hours a night during exams, and drinks heavily at weekends. They ask specifically for lisdexamfetamine.</p><p><strong>Think:</strong> how would you approach the gap between the two ratings? What other explanations would you explore, and how would you talk to Jordan about them?</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>Our guide <a href="/professionals/screening-tools/">Screening tools for autism and ADHD</a>, the ADHD table.</li><li>NICE diagnostics guidance DG60 (digital technologies for assessing ADHD) on the <a href="https://www.nice.org.uk/guidance/dg60" target="_blank" rel="noopener">NICE website</a>.</li></ul></div>`,
      reflect: "When did a rating scale last change your mind about a diagnosis? Looking back, was it the scale itself, or the conversation it led to? How will you use scales differently after this lesson?",
    },
    {
      title: "What else could it be? Mimics and co-occurring conditions",
      minutes: 25,
      summary: "Anxiety, depression, bipolar disorder, trauma, personality difficulties, substance use, sleep, autism and physical causes.",
      body: `
<p>In adults, ADHD rarely comes alone. Studies suggest that most adults with ADHD have at least one other condition. At the same time, many conditions can produce poor concentration, restlessness and impulsivity. Your job is to separate the two questions: is this ADHD, and what else is here?</p>

<h2>The key test: lifelong and trait-like</h2>
<p>ADHD is a neurodevelopmental condition. Its symptoms are present from childhood and are relatively stable across time, although they change in how they look. Most mimics are <strong>episodic</strong> (they come and go) or have a <strong>clear start</strong> later in life.</p>
<table><thead><tr><th>Condition</th><th>How it can look like ADHD</th><th>Clues that point elsewhere</th></tr></thead><tbody>
<tr><td>Anxiety</td><td>Poor concentration, restlessness, sleep problems</td><td>Worry is the driver; symptoms ease when anxiety is low</td></tr>
<tr><td>Depression</td><td>Poor concentration, low motivation, disorganisation</td><td>Episodes with a clear start; low mood and loss of interest; ADHD-like symptoms resolve between episodes</td></tr>
<tr><td>Bipolar disorder</td><td>Distractibility, talkativeness, impulsivity, reduced sleep in hypomania</td><td>Distinct episodes; reduced need for sleep without tiredness; grandiosity; family history</td></tr>
<tr><td>Trauma and PTSD</td><td>Hypervigilance, poor concentration, irritability, dissociation (can look like inattention)</td><td>Symptoms began after trauma; intrusive memories, avoidance</td></tr>
<tr><td>Emotionally unstable personality disorder</td><td>Impulsivity, emotional dysregulation, unstable relationships</td><td>Fear of abandonment, self-harm, identity disturbance; can co-occur with ADHD</td></tr>
<tr><td>Substance use</td><td>Inattention, restlessness, impulsivity</td><td>Symptoms track use and withdrawal; note ADHD greatly increases the risk of substance use</td></tr>
<tr><td>Sleep disorders</td><td>Poor concentration, irritability</td><td>Snoring, sleep apnoea, shift work, insomnia; daytime sleepiness</td></tr>
<tr><td>Physical causes</td><td>Fatigue and poor concentration</td><td>Thyroid disease, anaemia, perimenopause, head injury, medicines</td></tr>
</tbody></table>

<h2>Co-occurring conditions to check for</h2>
<ul>
<li><strong>Autism:</strong> DSM-5 allows both diagnoses together. Around half of autistic people may have ADHD traits, and many adults have both (often called AuDHD). Ask about social communication, routines and sensory differences. See our guide <a href="/families/audhd-autism-and-adhd/">AuDHD</a>.</li>
<li><strong>Dyslexia, dyspraxia and dyscalculia</strong>, which often explain specific difficulties with reading, writing, coordination or numbers.</li>
<li><strong>Anxiety and depression</strong>, often secondary to years of struggling without explanation.</li>
<li><strong>Substance use</strong>, including nicotine and caffeine.</li>
<li><strong>Sleep problems</strong>, which are very common in ADHD. See our guide <a href="/families/adhd-and-sleep/">ADHD and sleep</a>.</li>
<li><strong>Tics</strong>, eating disorders and emotional dysregulation.</li>
</ul>

<h2>When the picture is complicated</h2>
<p>You may not be able to answer every question in one assessment. It is reasonable to:</p>
<ul>
<li>treat an acute mood episode or manage substance use first, then reassess ADHD symptoms once the person is more stable</li>
<li>diagnose ADHD and another condition together, if both are clearly present</li>
<li>ask for a second opinion, or discuss with a colleague, when you are unsure</li>
</ul>

<div class="box case"><h3>Case example: Rachel, 45</h3><p>Rachel says her concentration has "fallen apart" over the last two years. She is forgetting words, losing her keys, and making mistakes at work for the first time. Her school reports were excellent. Her periods have become irregular and she wakes at 3am most nights.</p><p><strong>Think:</strong> what might be going on? Does a lifelong pattern need to be explored before ruling ADHD in or out? Our family guide <a href="/families/menopause-and-neurodivergence/">Menopause, autism and ADHD</a> may help.</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>NICE NG87 recommendations on people with ADHD and co-existing conditions, on the <a href="https://www.nice.org.uk/guidance/ng87/chapter/Recommendations" target="_blank" rel="noopener">NICE website</a>.</li></ul></div>`,
      reflect: "Which mimic or co-occurring condition do you find hardest to separate from ADHD? What would make your assessment of it more confident?",
    },
    {
      title: "Reaching an outcome and the common pitfalls",
      minutes: 20,
      summary: "Deciding, explaining the outcome, what makes a report safe, and the pitfalls that lead to wrong diagnoses.",
      body: `
<p>Once you have the history, collateral information, scales and a view on other conditions, you need to decide and explain your decision clearly. Your report may be read by GPs deciding on shared care, by employers, by DVLA, and by future clinicians.</p>

<h2>Making the decision</h2>
<p>Go back to the four questions: symptoms, onset, pervasiveness and impairment, and explanation. For each, write down the strongest evidence and any gaps. If all four are clearly answered, you can be confident. If one is weak, say so and say how you weighed it.</p>

<h2>Explaining the outcome</h2>
<ul>
<li><strong>ADHD diagnosed:</strong> explain the presentation (inattentive, hyperactive-impulsive or combined), the impact, and what it means. Talk about strengths, and about treatment options, including non-medical support. Our guides on <a href="/families/inattentive-adhd/">inattentive ADHD</a> and <a href="/families/adhd-medication-uk/">ADHD medication</a> may help patients.</li>
<li><strong>ADHD not diagnosed:</strong> say what you found and what you think explains it, with practical next steps. People often feel disappointed or disbelieved, so be clear that their difficulties are real.</li>
<li><strong>Uncertain:</strong> say what further information would help (school reports, an informant, treatment of another condition first) and plan a review.</li>
</ul>

<h2>Pitfalls that lead to wrong diagnoses</h2>
<div class="box warn"><h3>Under-diagnosis</h3><ul>
<li>"You did well at school, so you can't have ADHD." High ability can mask ADHD for years.</li>
<li>"You can concentrate on video games, so you can't have ADHD." Hyperfocus on interesting tasks is typical of ADHD.</li>
<li>Assuming women with ADHD will look like hyperactive boys.</li>
<li>Putting everything down to anxiety or depression without asking about childhood.</li>
</ul></div>
<div class="box warn"><h3>Over-diagnosis</h3><ul>
<li>Diagnosing on current symptoms only, without childhood onset.</li>
<li>Relying on self-report scales and questionnaires alone.</li>
<li>Not considering mood, trauma, substance use or sleep as explanations.</li>
<li>Rushed assessments with no collateral information, to meet volume targets.</li>
</ul></div>

<h2>A report that others can rely on</h2>
<p>To make your report useful to the GP (especially for shared care) and safe for the patient, include:</p>
<ul>
<li>the sources of information you used, including informants and records</li>
<li>evidence for each criterion, with examples, in childhood and now</li>
<li>impairment in each area of life</li>
<li>differential diagnoses you considered and why you ruled them in or out</li>
<li>co-occurring conditions, physical health and baseline information relevant to treatment (such as cardiovascular history, blood pressure, weight and substance use)</li>
<li>a clear treatment plan and who is responsible for what</li>
</ul>
<p>The courses <em>Writing clear, neurodiversity-affirming assessment reports</em> and <em>ADHD prescribing for non-medical prescribers</em> go further.</p>

<div class="box case"><h3>Case example: Mark, 52</h3><p>Mark's grandson was recently diagnosed with ADHD. Mark recognises himself. He has had 14 jobs, two divorces and several driving convictions. His elderly mother remembers him as "a whirlwind" who was often sent out of class. He drinks four pints most evenings "to switch off".</p><p><strong>Think:</strong> how would you weigh the alcohol use? What would your outcome and plan be?</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>Our guide <a href="/professionals/adhd-shared-care/">ADHD medication shared care agreements</a>, which explains what GPs look for in a specialist report.</li></ul></div>`,
      reflect: "Look at one of your recent adult ADHD reports (or a report you have seen). Does it clearly answer all four questions? Which pitfall from this lesson might apply, and what would you change?",
    },
  ],
  quiz: [
    { q: "According to NICE NG87, who should diagnose ADHD?", options: ["Any GP", "A specialist psychiatrist, paediatrician or other appropriately qualified healthcare professional with training and expertise in ADHD", "Anyone who has completed an online rating scale", "Only a neurologist"], answer: 1, why: "NG87 says diagnosis should only be made by a specialist psychiatrist, paediatrician or other appropriately qualified professional with training and expertise in diagnosing ADHD." },
    { q: "For an adult (17 and over), how many symptoms in a domain does DSM-5-TR require?", options: ["Three", "Five", "Six", "Nine"], answer: 1, why: "Adults need five or more symptoms in either domain. Children under 17 need six." },
    { q: "By what age should several symptoms have been present?", options: ["5", "7", "12", "18"], answer: 2, why: "DSM-5-TR needs several symptoms to have been present before age 12." },
    { q: "Can ADHD be diagnosed from a rating scale alone?", options: ["Yes, if the score is very high", "Yes, for adults only", "No, NICE says rating scales are valuable additions but not a basis for diagnosis on their own", "Yes, if two scales agree"], answer: 2, why: "NG87 is clear that diagnosis should not be made solely on rating scales or observational data." },
    { q: "Which feature most helps separate ADHD from depression?", options: ["Poor concentration", "A lifelong, trait-like pattern from childhood rather than episodes with a clear start", "Feeling tired", "Being forgetful"], answer: 1, why: "ADHD is lifelong and trait-like. Depression usually comes in episodes, and ADHD-like symptoms ease between them." },
    { q: "A person can concentrate for hours on video games. What does this tell you?", options: ["They can't have ADHD", "Hyperfocus on highly interesting tasks is common in ADHD and does not rule it out", "They must be autistic", "They have a gaming disorder"], answer: 1, why: "Many people with ADHD can focus intensely on things they find highly interesting. Difficulty is with tasks that are less rewarding." },
    { q: "Which is a freely available semi-structured interview for adult ADHD?", options: ["DIVA-5", "CAARS-2", "ADOS-2", "BAARS-IV"], answer: 0, why: "DIVA-5 is available free from the DIVA Foundation. CAARS-2 and BAARS-IV are commercial rating scales. ADOS-2 is an autism observation." },
    { q: "A patient's self-report is very high but their partner's ratings are mild. What is the best approach?", options: ["Ignore the partner", "Ignore the patient", "Explore the gap with examples, consider other explanations, and document your reasoning", "Refuse to assess"], answer: 2, why: "Large gaps are worth exploring. They may reflect anxiety, low mood, a partner who does not see the struggle, or exaggeration." },
    { q: "Symptoms were present in childhood but only became impairing at university. Does this rule out ADHD?", options: ["Yes, impairment must be in childhood", "No, DSM-5-TR recognises that symptoms may become impairing when demands increase or structure falls away", "Only if the person is under 25", "Only for the inattentive presentation"], answer: 1, why: "Several symptoms need to be present before 12, but the impact may only become clear later when life demands change." },
    { q: "What does the QbTest (continuous performance test) do?", options: ["Diagnoses ADHD on its own", "Adds objective information alongside a full clinical assessment", "Replaces the developmental history", "Tests for autism"], answer: 1, why: "Objective tests can add information, but they do not diagnose ADHD on their own. NICE DG60 is clear that it supports, and does not replace, clinical assessment." },
  ],
};
