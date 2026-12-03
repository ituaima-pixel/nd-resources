// CPD course 1. Lessons are HTML. Boxes: <div class="box case"> (case example), "box key" (key points), "box warn" (watch out).
module.exports = {
  id: "autism-assessment-in-practice",
  title: "Autism assessment in practice: from referral to report",
  short: "How a good UK autism assessment runs, for children and adults: what NICE expects, gathering evidence, observation, deciding and giving feedback.",
  description: "A self-paced training course for UK clinicians on running a NICE-aligned autism diagnostic assessment for children and adults, from referral to feedback and report. 2.5 hours of learning with a certificate of participation.",
  audience: "assessors",
  for: "Clinicians who assess, or are training to assess, autistic children, young people or adults",
  hours: 2.5,
  price: 49,
  image: "/images/illustrations/cpd-autism-assessment.svg",
  checked: "December 2026",
  outcomes: [
    "Explain what NICE guidance (CG128 and CG142) expects from an autism diagnostic assessment for children and for adults",
    "Plan the information you need before an appointment and make reasonable adjustments for the person being assessed",
    "Gather and weigh developmental history, observation and information from other settings against DSM-5-TR or ICD-11",
    "Reach and explain a clear outcome, including when the answer is uncertain",
    "Describe what good feedback and post-diagnostic support look like",
  ],
  sources: [
    { title: "NICE CG128: Autism spectrum disorder in under 19s: recognition, referral and diagnosis", url: "https://www.nice.org.uk/guidance/cg128" },
    { title: "NICE CG142: Autism spectrum disorder in adults: diagnosis and management", url: "https://www.nice.org.uk/guidance/cg142" },
    { title: "NICE QS51: Autism quality standard", url: "https://www.nice.org.uk/guidance/qs51" },
    { title: "WHO ICD-11 for Mortality and Morbidity Statistics (6A02 Autism spectrum disorder)", url: "https://icd.who.int/browse/en" },
  ],
  lessons: [
    {
      title: "What a good autism assessment is for",
      minutes: 30,
      summary: "The UK framework: NICE guidance, diagnostic criteria, who can assess and what an assessment must include.",
      body: `
<p>An autism assessment answers one question, "is this person autistic?", but a good one does much more. It explains the person to themselves and to the people around them, it names their strengths as well as their difficulties, and it opens the door to the right support. A poor assessment can do lasting harm in either direction: a missed diagnosis leaves someone without an explanation for years, and an unsafe one can follow them through school, work and healthcare.</p>
<p>This lesson sets out the framework that every UK autism assessment sits within.</p>

<h2>The NICE guidelines</h2>
<p>Two NICE clinical guidelines cover diagnosis:</p>
<ul>
<li><strong>CG128</strong>, for children and young people under 19. It describes a multidisciplinary <em>autism team</em>, a local pathway with a single point of referral, and an assessment that starts within three months of referral.</li>
<li><strong>CG142</strong>, for adults. It expects assessment by a professional (or team) who is trained and competent in autism diagnosis, and it allows a single experienced clinician to assess when that is appropriate, working within a team for more complex cases.</li>
</ul>
<p>NICE also publishes a quality standard (QS51) that turns the guidelines into measurable statements, such as waiting no longer than three months between referral and first appointment. Few services meet that today, but it is the standard commissioners measure against.</p>
<div class="box key"><h3>What NICE asks an assessment to include</h3>
<p>Across both guidelines, a diagnostic assessment should cover:</p>
<ul>
<li>the concerns of the person, and of their family or carers</li>
<li>a developmental history, focused on the features in DSM or ICD criteria, gathered from someone who knew the person as a child where possible</li>
<li>direct assessment of the person's social communication and interaction, and of repetitive or restricted behaviours and sensory differences</li>
<li>information from other settings: school, college, work or other professionals</li>
<li>medical, mental health and family history, and a physical examination where relevant (for children)</li>
<li>a consideration of differential diagnoses and a systematic check for co-occurring conditions</li>
<li>a profile of the person's strengths, skills and needs, not just a yes or no</li>
</ul></div>

<h2>The diagnostic criteria</h2>
<p>UK services use either DSM-5-TR (American Psychiatric Association, 2022) or ICD-11 (World Health Organization, code 6A02). They describe the same condition in slightly different words. In summary, both need:</p>
<ol>
<li><strong>Persistent differences in social communication and social interaction</strong> across contexts. DSM-5-TR asks for evidence in all three areas: social-emotional reciprocity, non-verbal communication used in social interaction, and developing, keeping and understanding relationships.</li>
<li><strong>Restricted, repetitive patterns of behaviour, interests or activities.</strong> DSM-5-TR asks for at least two of four: repetitive movements, speech or use of objects; insistence on sameness and routines; highly focused or intense interests; and sensory differences (over- or under-responsiveness, or unusual sensory interests).</li>
<li><strong>Onset in early development</strong>, although differences may not show fully until social demands outgrow a person's capacity, or may be hidden by learned strategies (masking).</li>
<li><strong>Clinically significant impact</strong> on everyday life.</li>
<li><strong>Not better explained</strong> by intellectual disability or another condition, although autism and intellectual disability often occur together.</li>
</ol>
<p>ICD-11 adds specifiers for intellectual development and functional language, which are useful in reports. Both systems describe the current presentation and the history: you are looking for a lifelong pattern, not a snapshot.</p>
<div class="box warn"><h3>Criteria are not a tick list</h3><p>Criteria describe a pattern. Meeting the wording of each item with weak or one-off examples is not the same as recognising a consistent, pervasive developmental profile. Equally, a person who has learned to make eye contact or hold a conversation may still meet criterion A once you understand the effort and the cost.</p></div>

<h2>Who can assess?</h2>
<p>There is no single UK licence to diagnose autism. What matters is <strong>training, experience and working within your competence</strong>, plus the structure of the service. In practice, children are usually assessed by teams that include a paediatrician or psychiatrist, a speech and language therapist and a psychologist. Adults are often assessed by a psychiatrist, clinical psychologist, or specialist nurse or allied health professional who has completed recognised training and works under clinical governance.</p>
<p>Your regulator's code applies to diagnostic work like any other. You should be able to show how you became competent (training, supervised assessments, joint assessments), how you keep up to date, and how you get supervision for complex cases. Our <a href="/professionals/autism-assessors/">guide to becoming an autism assessor</a> covers the training routes.</p>

<div class="box case"><h3>Case example: Sam, 34</h3><p>Sam's GP refers them after Sam reads about autism online and recognises themselves. A single-clinician service books a 90-minute video appointment with no other information gathered. The clinician finds Sam articulate and makes good eye contact, and concludes "not autistic". Sam's mother, who could have described Sam's early childhood, was never contacted.</p><p><strong>Think:</strong> which elements of the NICE assessment are missing? What would you have gathered before reaching an outcome?</p></div>

<div class="box"><h3>Guided reading (about 15 minutes)</h3><ul>
<li>NICE CG142, section 1.2 "Identification and assessment": <a href="https://www.nice.org.uk/guidance/cg142/chapter/Recommendations" target="_blank" rel="noopener">read it on the NICE website</a>.</li>
<li>NICE CG128, the recommendations on "Autism diagnostic assessment for children and young people": <a href="https://www.nice.org.uk/guidance/cg128/chapter/Recommendations" target="_blank" rel="noopener">read it on the NICE website</a>.</li>
</ul></div>`,
      reflect: "Compare your service's (or a service you know) current assessment with the NICE list above. Which element is strongest, and which is most often missed or rushed? What is one change that would close that gap?",
    },
    {
      title: "Before the appointment",
      minutes: 30,
      summary: "Referral information, questionnaires, consent, and making the assessment itself accessible.",
      body: `
<p>Much of the quality of an assessment is decided before you meet the person. A clear picture of the referral question, good information from other settings and an accessible appointment save time and reduce the risk of a wrong outcome.</p>

<h2>Understand the referral question</h2>
<p>Ask why the referral has come now. "School has concerns about social skills", "I think I might be autistic", "possible autism, ?ADHD, ?trauma" and "needs a diagnosis for an EHCP" are very different questions. Record who is worried, about what, and what they hope the assessment will change. This is the first step in thinking about differential diagnosis, which we cover in the differential diagnosis course.</p>

<h2>Gather information from other settings</h2>
<p>NICE expects evidence from more than one setting. Before the appointment, ask for:</p>
<ul>
<li><strong>For children:</strong> a school or nursery report from someone who knows the child well (ideally with specific examples of playtimes, transitions, friendships and learning), any EHCP or SEN support plan, and reports from speech and language therapy, educational psychology or CAMHS.</li>
<li><strong>For adults:</strong> school reports if they still exist (they often say a lot: "quiet", "in her own world", "needs to try harder to mix"), previous mental health records, and someone who knew them as a child, usually a parent, sibling or older relative, for the developmental history.</li>
</ul>
<p>When no early informant is available, NICE does not say you cannot diagnose. Note it, use other sources (school reports, photos, the person's own memories and family stories), and weigh the evidence with that limitation in mind.</p>

<h2>Questionnaires: helpful, not diagnostic</h2>
<p>Many services send questionnaires in advance. Common examples include the AQ and AQ-10 (Autism Spectrum Quotient), the RAADS-R, the SRS-2 (Social Responsiveness Scale), the SCQ (Social Communication Questionnaire) and the CAT-Q for camouflaging. Some are free for clinical use and some are sold by publishers, so check the licence and never copy commercial forms.</p>
<div class="box key"><h3>Use questionnaires well</h3><ul>
<li>A score is not a diagnosis. Questionnaires help you plan what to ask, not decide the outcome.</li>
<li>High scores are common in anxiety, depression and trauma. Low scores are common in people who mask, who lack insight into how others see them, or who answer literally.</li>
<li>NICE CG142 suggests the AQ-10 as a quick screen in adults without a moderate or severe learning disability. It is a screen for referral, not part of diagnosis.</li>
<li>Look at the individual answers. They are often more useful than the total.</li>
</ul></div>

<h2>Consent, capacity and who is in the room</h2>
<p>Explain clearly what the assessment involves, who you will contact and what will happen with the report. Get consent to contact school, employers or relatives. For young people aged 16 and over, and for adults, assume capacity unless there is reason not to, and think about how the person wants family involved. Some adults do not want their parents contacted, and you need to respect that while explaining how it may limit the developmental history.</p>

<h2>Make the assessment accessible</h2>
<p>An assessment should not be a test of how well someone copes with a clinic. Offer adjustments before they are asked for:</p>
<ul>
<li>a clear description of the day: who they will meet, where, for how long, and photos of the building or room if possible</li>
<li>a choice of in-person or video for parts of the assessment where that is clinically appropriate</li>
<li>a quiet waiting area, dimmable lighting, breaks, and permission to stim, move or use fidget tools</li>
<li>written questions in advance for people who process better in writing, and the option to write answers</li>
<li>a familiar person present, and an interpreter or communication support if needed</li>
</ul>
<p>These adjustments do not "hide" autism. A person who is less overwhelmed can show you more of how they really communicate and can describe their experience more accurately.</p>

<div class="box case"><h3>Case example: Maya, 9</h3><p>Maya's school report says she is "doing fine, no concerns". Her parents describe daily meltdowns after school, rigid routines at home and a single close friendship that recently ended. The school form only asked yes or no questions.</p><p><strong>Think:</strong> what would you ask school instead? Which specific situations (unstructured times, transitions, group work, the end of the day) might show what Maya is managing?</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>Our guide <a href="/professionals/screening-tools/">Screening tools for autism and ADHD</a>, which lists the common tools, their age ranges and where the official versions are.</li><li>NICE CG142 recommendation on the AQ-10 (section 1.2) on the <a href="https://www.nice.org.uk/guidance/cg142/chapter/Recommendations" target="_blank" rel="noopener">NICE website</a>.</li></ul></div>`,
      reflect: "Think of the last assessment you were involved in. What information arrived late or not at all, and how did that affect the appointment? What would you change in your pre-assessment letter or forms?",
    },
    {
      title: "Gathering the evidence: history and observation",
      minutes: 35,
      summary: "Developmental history, direct observation (including ADOS-2 and online observation), information from other settings and masking.",
      body: `
<p>A diagnosis rests on three types of evidence: what people who know the person describe (history), what you see (observation), and what happens in other settings (collateral information). Each has blind spots. Your job is to bring them together into one consistent picture.</p>

<h2>The developmental history</h2>
<p>The developmental history is the backbone of most assessments. It can be gathered in a structured way, using a recognised interview such as the ADI-R, the 3di or the DISCO, or in a semi-structured clinical interview organised around the diagnostic criteria. Structured interviews give consistency and are valued in research and complex cases. They need specific training and can take several hours. Many experienced services use a semi-structured approach that still covers every criterion systematically.</p>
<p>Whatever format you use, aim for <strong>specific examples</strong>, not general impressions:</p>
<ul>
<li>"How did she let you know she wanted something before she could talk?"</li>
<li>"What did he do with toy cars? Can you remember a particular game?"</li>
<li>"What happened at birthday parties?"</li>
<li>"What happened when a routine changed, such as a different route to school?"</li>
<li>"Who were her friends at primary school? What did they do together?"</li>
</ul>
<p>Ask about the early years (around 4 to 5 years old is a useful anchor that parents often remember well), the school years and now. Ask about strengths and interests too: they are part of the profile and often of the diagnostic picture.</p>

<h2>Direct observation</h2>
<p>Observation lets you see social communication for yourself. The ADOS-2 is the most widely used standardised observation. It gives a structured set of social "presses" and a consistent way of coding what you see, across five modules for different ages and language levels. Training is only available from authorised trainers, and test materials must never be copied.</p>
<p>Other approaches include structured clinical observation designed by the service, observation in school or nursery, and video-based or online observations. Online observations became common during and after the pandemic. They have real advantages (the person is at home and often more relaxed) and real limits (less of the body is visible, and some presses cannot be delivered). Our guide <a href="/professionals/child-assessment/ados-2-and-online-observations/">ADOS-2 vs online observations</a> covers this in more depth.</p>
<div class="box warn"><h3>Observation can miss autism</h3><p>A short, one-to-one session with a warm, predictable adult is close to the ideal social setting for many autistic people, especially those who have learned to mask. A score below an ADOS-2 cut-off does not rule autism out. NICE is clear that no single tool should be used on its own to make or exclude a diagnosis.</p></div>

<h2>Information from other settings</h2>
<p>School reports, workplace accounts and other professionals' observations show whether differences are pervasive. The most useful information describes unstructured situations: playtime and lunch, group work, changes of plan, and what happens at the end of the day. For adults, ask about work: relationships with colleagues, meetings, open-plan offices, changes in management, and how the person recovers after work.</p>

<h2>Masking and camouflaging</h2>
<p>Many autistic people, particularly (but not only) girls, women and people who were diagnosed late, learn to hide or compensate for differences: copying others, rehearsing conversations, forcing eye contact, suppressing stims and preparing scripts. This can make history and observation look "typical" while costing the person a great deal of energy. Signs worth asking about include exhaustion after social contact, needing long recovery time, meltdowns or shutdowns at home but not in public, and a sense of "performing". The course <em>Assessing autistic women and girls</em> covers this in depth.</p>

<h2>For children: health checks</h2>
<p>NICE CG128 asks for a medical history and a physical examination, including looking for skin signs of neurocutaneous conditions (such as neurofibromatosis or tuberous sclerosis), signs of injury that could suggest self-harm or maltreatment, and congenital anomalies or dysmorphic features. It advises <strong>not</strong> to carry out medical investigations routinely, but to consider genetic tests where there are dysmorphic features, congenital anomalies or intellectual disability, and an EEG if epilepsy is suspected. Make sure hearing and vision have been checked where there is any doubt.</p>

<div class="box case"><h3>Case example: Leah, 15</h3><p>Leah's ADOS-2 total is just below the cut-off. In the session she made good eye contact and told a funny story. Her mother describes her as a "different child at home": rigid routines, hours spent alone after school, and a meltdown every Sunday night. Her Year 6 teacher wrote that she "watches the other girls closely before joining in".</p><p><strong>Think:</strong> how much weight do you give the observation? What else would help you decide?</p></div>

<div class="box"><h3>Guided reading (about 15 minutes)</h3><ul><li>Our guide <a href="/professionals/child-assessment/ados-2-and-online-observations/">ADOS-2 vs online observations</a>.</li><li>NICE CG128 recommendations on the components of the assessment and on medical investigations, on the <a href="https://www.nice.org.uk/guidance/cg128/chapter/Recommendations" target="_blank" rel="noopener">NICE website</a>.</li></ul></div>`,
      reflect: "Think of a time when history, observation and school or work information did not agree. How did you (or your team) weigh them? Looking back, would you weigh them differently now?",
    },
    {
      title: "Bringing it together and deciding",
      minutes: 30,
      summary: "Weighing the evidence against criteria, formulation, co-occurring conditions, uncertainty and second opinions.",
      body: `
<p>By now you may have several hours of history, an observation, questionnaires and reports from other settings. Deciding means weighing all of it against the criteria, considering what else could explain the picture, and being honest about uncertainty.</p>

<h2>Map the evidence to the criteria</h2>
<p>A simple grid helps. For each criterion, write the strongest examples from each source: history, observation, collateral information and the person's own account. This makes your reasoning visible to colleagues and later to the reader of your report. It also shows quickly where evidence is thin.</p>
<table><thead><tr><th>Area</th><th>History</th><th>Observation</th><th>Other settings</th><th>Own account</th></tr></thead>
<tbody><tr><td>A1 Social-emotional reciprocity</td><td>Example</td><td>Example</td><td>Example</td><td>Example</td></tr>
<tr><td>A2 Non-verbal communication</td><td></td><td></td><td></td><td></td></tr>
<tr><td>A3 Relationships</td><td></td><td></td><td></td><td></td></tr>
<tr><td>B1 to B4 Repetitive behaviours, routines, interests, sensory</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Onset and impact</td><td></td><td></td><td></td><td></td></tr></tbody></table>
<p>Look for a pattern that is <strong>consistent over time and across settings</strong>, even when it looks different at different ages. Look for the effort and cost behind "typical" behaviour.</p>

<h2>Consider other explanations</h2>
<p>NICE asks you to consider differential diagnoses and to check systematically for co-occurring conditions. These are two different questions:</p>
<ul>
<li><strong>Differential diagnosis:</strong> could something else explain the whole picture better? Examples include language disorder, intellectual disability, attachment difficulties or developmental trauma, social anxiety, selective mutism and, in adults, some personality or psychotic disorders.</li>
<li><strong>Co-occurring conditions:</strong> what else is present as well? ADHD, anxiety, depression, sleep problems, epilepsy, eating difficulties (including ARFID), dyspraxia, tics and learning disability are all more common in autistic people.</li>
</ul>
<p>An autism diagnosis does not end the thinking. Missing a co-occurring ADHD or anxiety disorder can leave the person without help they need. The differential diagnosis course goes through the common overlaps in detail.</p>

<h2>Reaching an outcome</h2>
<p>There are three honest outcomes:</p>
<ol>
<li><strong>Autistic:</strong> the criteria are met and the picture is not better explained by something else.</li>
<li><strong>Not autistic:</strong> the criteria are not met, or the picture is better explained by something else. Say what you think is going on, and what help would fit.</li>
<li><strong>Uncertain:</strong> the evidence is mixed. NICE advises that uncertainty should not mean a long wait with nothing happening. Options include gathering specific further information (a school observation, a further history with another relative), a planned review, or a second opinion, while offering support for the needs you have found.</li>
</ol>
<div class="box key"><h3>Consensus and second opinions</h3><p>In team assessments, agree the outcome together after looking at all the evidence. In single-clinician practice, use peer review for complex or uncertain cases, and have a clear route to a second opinion. NICE CG128 specifically lists situations where a second opinion may be needed, including disagreement within the team or with the family, and complex differentials.</p></div>

<h2>Common pitfalls</h2>
<ul>
<li>Deciding early, then looking only for confirming evidence.</li>
<li>Over-weighting a single observation, a questionnaire score or a "good" eye contact.</li>
<li>Ruling out autism because the person has friends, a job, a partner or children.</li>
<li>Diagnosing autism because of a single strong trait, such as a special interest or sensory sensitivity, without the wider pattern.</li>
<li>Assuming autism explains everything, and missing co-occurring conditions.</li>
</ul>

<div class="box case"><h3>Case example: Daniel, 7</h3><p>Daniel has a history of language delay, few friends and very intense interest in trains. At school he is described as "on the edge" at playtime. In observation, he struggled to follow complex instructions but showed clear shared enjoyment, good use of gesture and pointing, and a flexible play sequence.</p><p><strong>Think:</strong> what might explain this picture other than autism? What assessment would help? What support would you recommend whatever the outcome?</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>NICE CG128 recommendations on "Making a diagnosis" and "Second opinion" on the <a href="https://www.nice.org.uk/guidance/cg128/chapter/Recommendations" target="_blank" rel="noopener">NICE website</a>.</li><li>Our guide <a href="/professionals/screening-tools/">Screening tools</a>, the section on the Coventry Grid (autism and attachment difficulties).</li></ul></div>`,
      reflect: "Which pitfall in the list above do you think you (or your service) are most at risk of? What would help you notice it in the moment, for example a checklist, peer review or a pause before deciding?",
    },
    {
      title: "Feedback, report and what comes next",
      minutes: 30,
      summary: "Sharing the outcome well, the written report, post-diagnostic support, NHS acceptance and keeping your practice safe.",
      body: `
<p>How a person hears their outcome stays with them for years. Many autistic adults describe their diagnosis as one of the most important moments of their lives. Families remember whether they were given hope and practical next steps, or a label and a leaflet.</p>

<h2>Giving feedback</h2>
<ul>
<li><strong>Prepare the person.</strong> Tell them in advance when and how they will hear the outcome, and who can be with them.</li>
<li><strong>Say the outcome clearly and early.</strong> People can't listen to an explanation while they are waiting for the answer.</li>
<li><strong>Explain why</strong>, using examples from their own history and the assessment, not just criteria.</li>
<li><strong>Talk about strengths</strong> and what the diagnosis means and does not mean. Use language the person prefers. Many autistic adults prefer identity-first language ("autistic person"). Ask.</li>
<li><strong>Give time for questions</strong>, and give them in writing too.</li>
<li><strong>For "not autistic" outcomes</strong>, explain what you did find, why their concerns are real, and where to get help. Many people have waited years and feel dismissed.</li>
</ul>
<p>For children, think about how and when they will be told. Our family guide <a href="/families/telling-your-child-about-diagnosis/">Telling your child about their diagnosis</a> may help parents.</p>

<h2>The written report</h2>
<p>NICE asks that the person (and, with consent, their family) receives a written report that explains the outcome and the evidence, and that the report is shared with the GP and, with consent, with other relevant professionals such as school. A good report:</p>
<ul>
<li>states the outcome and the diagnostic system used (DSM-5-TR or ICD-11 code)</li>
<li>describes the assessment: who was involved, sources of information and tools used</li>
<li>sets out the evidence against each criterion</li>
<li>describes the person's profile: strengths, needs, sensory profile, communication preferences</li>
<li>names co-occurring conditions found, or that should be assessed</li>
<li>gives specific, practical recommendations for home, school or work</li>
</ul>
<p>The course <em>Writing clear, neurodiversity-affirming assessment reports</em> covers this in detail, including writing for EHCPs and Access to Work.</p>
<div class="box warn"><h3>Private assessments and the NHS</h3><p>GPs and NHS services are more likely to accept a private diagnosis when the report shows a NICE-aligned assessment by a qualified clinician: a developmental history, information from more than one setting, a clear explanation of the evidence against criteria, and consideration of differentials. Our family guide <a href="/families/private-autism-assessment/">Private autism assessments</a> explains what families are told to look for.</p></div>

<h2>Post-diagnostic support</h2>
<p>NICE expects follow-up after a diagnosis, such as a meeting a few weeks later to answer new questions, information about local support, and referral for co-occurring needs. Even small services can offer:</p>
<ul>
<li>a written list of trusted local and national support (for example the National Autistic Society, local autism hubs and parent support groups)</li>
<li>a follow-up call or appointment</li>
<li>information on reasonable adjustments at school and work, and on benefits where relevant</li>
<li>a reminder that autistic people have higher rates of physical and mental health problems, and that the GP should know about the diagnosis</li>
</ul>

<h2>Keeping your practice safe</h2>
<ul>
<li><strong>Supervision:</strong> regular, with someone experienced in autism diagnosis, and more often when you are new to it.</li>
<li><strong>Audit:</strong> check a sample of your reports against NICE, and track outcomes, waiting times, complaints and second-opinion requests.</li>
<li><strong>Records:</strong> keep your evidence grid and notes. People may ask for a review, or the assessment may be questioned years later.</li>
<li><strong>Keeping up to date:</strong> research on autism in adults, women and minority ethnic groups is moving fast.</li>
</ul>

<div class="box case"><h3>Case example: Priya, 41</h3><p>Priya is diagnosed as autistic. In feedback she cries and says "I wish I'd known 30 years ago". She asks whether she should tell her employer, and whether her teenage son might be autistic too.</p><p><strong>Think:</strong> how would you respond in the session? What would you put in the report and follow-up to help her with both questions?</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>NICE quality standard QS51, statements on diagnosis and post-diagnostic discussion, on the <a href="https://www.nice.org.uk/guidance/qs51" target="_blank" rel="noopener">NICE website</a>.</li><li>Our guide <a href="/professionals/neurodiversity-affirming-language/">Neurodiversity-affirming language for professionals</a>.</li></ul></div>`,
      reflect: "Write down how you currently open a feedback session. After this course, what would you change about the first five minutes, and about what the person takes away in writing?",
    },
  ],
  quiz: [
    { q: "Which NICE guideline covers autism diagnosis in adults?", options: ["CG128", "CG142", "NG87", "QS39"], answer: 1, why: "CG142 covers adults. CG128 covers children and young people under 19, and NG87 covers ADHD." },
    { q: "Under DSM-5-TR, how many of the three social communication and interaction areas (criterion A) need to be met?", options: ["One", "Two", "All three", "Any number, if B is met"], answer: 2, why: "DSM-5-TR needs persistent differences in all three areas of criterion A, plus at least two of the four areas of criterion B." },
    { q: "A child scores just below the ADOS-2 cut-off, but history and school information strongly suggest autism. What is the best approach?", options: ["Autism is ruled out by the ADOS-2", "Repeat the ADOS-2 until the score is over the cut-off", "Weigh the ADOS-2 alongside all the other evidence; it does not rule autism out on its own", "Diagnose based on the history alone without considering the observation"], answer: 2, why: "No single tool should make or exclude a diagnosis. Observation can miss autism, particularly in people who mask." },
    { q: "What does NICE CG128 advise about medical investigations in an autism assessment for a child?", options: ["Do genetic tests and an EEG for every child", "Do not do them routinely; consider them when there are specific indications", "Never do them", "Only do brain scans"], answer: 1, why: "NICE advises against routine investigations, but to consider genetic tests where there are dysmorphic features, congenital anomalies or intellectual disability, and an EEG if epilepsy is suspected." },
    { q: "An adult has no parent or relative who can give an early developmental history. What should you do?", options: ["Decline to assess", "Note the limitation and use other sources, such as school reports and the person's own memories", "Diagnose without considering childhood", "Only use a questionnaire"], answer: 1, why: "A missing early informant is a limitation to note and work around, not a reason to refuse an assessment." },
    { q: "What is the AQ-10 recommended for in NICE CG142?", options: ["Making the diagnosis", "A quick screen to help decide on referral in adults without moderate or severe learning disability", "Assessing children under 5", "Measuring the severity of autism"], answer: 1, why: "NICE suggests the AQ-10 as a screen for referral. It is not a diagnostic tool." },
    { q: "Which of these is a sign of masking worth asking about?", options: ["Long recovery time and exhaustion after social contact", "Having one close friend", "Liking a popular TV programme", "Being good at maths"], answer: 0, why: "Exhaustion and needing recovery time after social contact often show the effort behind \"typical\" social behaviour." },
    { q: "What is the difference between differential diagnosis and co-occurring conditions?", options: ["There is no difference", "Differential diagnosis asks what else could explain the picture; co-occurring conditions are other conditions present as well", "Co-occurring conditions are only checked in children", "Differential diagnosis is only needed when autism is ruled out"], answer: 1, why: "NICE asks for both: consider other explanations for the whole picture, and check systematically for other conditions that are present as well as autism." },
    { q: "The evidence is mixed and you are uncertain. What does good practice suggest?", options: ["Discharge with no outcome", "Diagnose autism to be safe", "Gather specific further information, consider a second opinion or planned review, and support the needs you found meanwhile", "Tell the person to come back in five years"], answer: 2, why: "Uncertainty should lead to a clear plan, not a long wait with nothing happening." },
    { q: "Which of these makes a private assessment report more likely to be accepted by the NHS?", options: ["A short letter with the outcome only", "A NICE-aligned assessment with a developmental history, information from more than one setting and the evidence set out against criteria", "A high questionnaire score", "A report written in the past tense"], answer: 1, why: "GPs and NHS services look for evidence that the assessment followed NICE and set out how criteria were met." },
  ],
};
