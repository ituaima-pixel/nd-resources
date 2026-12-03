// CPD course 3. Lessons are HTML. Boxes: "box case", "box key", "box warn".
module.exports = {
  id: "differential-diagnosis-autism-adhd",
  title: "Differential diagnosis: autism, ADHD, trauma, anxiety, OCD and attachment",
  short: "Telling apart (and recognising together) autism, ADHD, developmental trauma, attachment difficulties, anxiety, OCD, language disorder and other conditions.",
  description: "A self-paced training course for UK clinicians on differential diagnosis and co-occurrence in autism and ADHD assessments: trauma, attachment, anxiety, OCD, language disorder, psychosis and personality. 2 hours of learning with a certificate of participation.",
  audience: "assessors",
  for: "Clinicians who assess children, young people or adults for autism or ADHD, or who work in CAMHS, adult mental health or community paediatrics",
  hours: 2,
  price: 49,
  image: "/images/illustrations/cpd-differential.svg",
  checked: "December 2026",
  outcomes: [
    "Use a structured approach to differential diagnosis that separates 'instead of' from 'as well as'",
    "Tell apart autism and ADHD, and recognise when both are present",
    "Distinguish autism from developmental trauma and attachment difficulties, using tools such as the Coventry Grid",
    "Recognise how anxiety, OCD, language disorder and intellectual disability overlap with autism and ADHD",
    "Know the adult differentials, including psychosis, personality disorders and bipolar disorder",
  ],
  sources: [
    { title: "NICE CG128: Autism in under 19s: recognition, referral and diagnosis (differential diagnosis)", url: "https://www.nice.org.uk/guidance/cg128" },
    { title: "NICE CG142: Autism in adults (assessment)", url: "https://www.nice.org.uk/guidance/cg142" },
    { title: "NICE NG87: ADHD diagnosis and management", url: "https://www.nice.org.uk/guidance/ng87" },
    { title: "NICE NG26: Children's attachment", url: "https://www.nice.org.uk/guidance/ng26" },
  ],
  lessons: [
    {
      title: "A way of thinking about differential diagnosis",
      minutes: 25,
      summary: "'Instead of' or 'as well as'? A structured approach, and why co-occurrence is the rule, not the exception.",
      body: `
<p>Neurodevelopmental conditions overlap with each other and with many mental health conditions. Difficulties with attention, social interaction, emotional regulation and sensory processing can each have several causes. A good assessor holds two questions in mind at once:</p>
<ol>
<li><strong>Instead of:</strong> could another condition explain the whole picture better?</li>
<li><strong>As well as:</strong> what other conditions are present alongside?</li>
</ol>
<p>Getting the first question wrong leads to misdiagnosis. Getting the second wrong leaves people without help for needs that are real.</p>

<h2>Co-occurrence is the rule</h2>
<p>Most autistic people and most people with ADHD have at least one other condition. Common examples include:</p>
<ul>
<li>autism with ADHD (often called AuDHD), anxiety, intellectual disability, language disorder, epilepsy, sleep problems, eating difficulties and dyspraxia</li>
<li>ADHD with anxiety, depression, dyslexia, dyspraxia, tics, sleep problems, substance use and emotional dysregulation</li>
</ul>
<p>So when you find another condition, do not assume it rules out autism or ADHD. And when you diagnose autism or ADHD, keep asking what else is there.</p>

<h2>A structured approach</h2>
<div class="box key"><h3>Five steps</h3><ol>
<li><strong>Timeline.</strong> When did each difficulty start? Neurodevelopmental conditions start early and are trait-like. Many mental health conditions are episodic or have a clear start.</li>
<li><strong>Pervasiveness.</strong> Does the difficulty happen in every setting, or only in some (for example only at home, or only with certain people)?</li>
<li><strong>Function.</strong> Why does the person do what they do? Avoiding a busy room because of sensory overload, because of fear of judgement, or because of trauma reminders looks the same from outside but means very different things.</li>
<li><strong>Quality of difference.</strong> Look closely at the detail: how the person communicates, the nature of their interests, the type of repetitive behaviour.</li>
<li><strong>Response to change.</strong> Did things improve with a new school, a stable placement, treatment for anxiety, or stopping a substance?</li>
</ol></div>

<h2>Avoid "diagnostic overshadowing"</h2>
<p>Diagnostic overshadowing happens when one known condition is used to explain everything. Examples include:</p>
<ul>
<li>"She's anxious because she's autistic", and missing a treatable anxiety disorder</li>
<li>"That's just his ADHD", and missing a language disorder or dyslexia</li>
<li>"It's because of her trauma", and missing autism in a care-experienced child</li>
<li>attributing a change in behaviour in someone with a learning disability to their disability, and missing pain or physical illness</li>
</ul>

<div class="box case"><h3>Case example: Ellie, 11</h3><p>Ellie has a diagnosis of generalised anxiety. She has very few friends, struggles at lunchtime, insists on the same food each day, and is distressed by noisy classrooms. CBT for anxiety has helped a little, but school describes her as "rigid and in her own world".</p><p><strong>Think:</strong> is anxiety the whole picture? Using the five steps, what would you want to know?</p></div>

<div class="box"><h3>Guided reading (about 15 minutes)</h3><ul><li>NICE CG128 table "Differential diagnosis for children and young people with suspected autism", on the <a href="https://www.nice.org.uk/guidance/cg128/chapter/Recommendations" target="_blank" rel="noopener">NICE website</a>.</li><li>Our guide <a href="/professionals/anxiety-and-neurodivergence/">Anxiety and neurodivergence</a>.</li></ul></div>`,
      reflect: "Think of a person whose diagnosis changed or was added to later. Which of the five steps would have picked it up sooner? What does that tell you about your own assessment habits?",
    },
    {
      title: "Autism, ADHD or both?",
      minutes: 25,
      summary: "Where autism and ADHD look alike, where they differ, and recognising AuDHD.",
      body: `
<p>Since DSM-5 (2013), autism and ADHD can be diagnosed together. Research suggests a large overlap: a substantial proportion of autistic people also meet criteria for ADHD, and many people with ADHD have autistic traits. Assessing only one, or assuming one explains the other, is a common reason for later re-referral.</p>

<h2>Where they look alike</h2>
<ul>
<li><strong>Social difficulties:</strong> both can struggle with friendships and conversations.</li>
<li><strong>Attention:</strong> both can seem not to listen or to be "in their own world".</li>
<li><strong>Emotional dysregulation:</strong> both can have meltdowns, outbursts or shutdowns.</li>
<li><strong>Sensory differences</strong> are common in both.</li>
<li><strong>Executive function difficulties</strong> (planning, organising, switching tasks) are common in both.</li>
</ul>

<h2>Where they differ: the "why" behind the behaviour</h2>
<table><thead><tr><th>Area</th><th>More typical of autism</th><th>More typical of ADHD</th></tr></thead><tbody>
<tr><td>Social interaction</td><td>Differences in understanding social rules and others' perspectives; may prefer fewer, deeper connections</td><td>Understands social rules but struggles to apply them in the moment: interrupting, talking over, losing track</td></tr>
<tr><td>Conversation</td><td>One-sided, focused on own interest, literal understanding</td><td>Jumps between topics, impulsive, may forget what was said</td></tr>
<tr><td>Attention</td><td>Attention captured by own focus; may tune out what is not of interest or is overwhelming</td><td>Attention drifts and is captured by anything new; difficulty sustaining it on uninteresting tasks</td></tr>
<tr><td>Routines and change</td><td>Prefers sameness; change causes distress</td><td>Seeks novelty; routines are hard to keep but may help</td></tr>
<tr><td>Interests</td><td>Intense, often long-lasting, may be unusual in focus or intensity</td><td>Intense but often short-lived; hops between interests</td></tr>
</tbody></table>
<p>These are tendencies, not rules. People with both often describe a "tug of war": wanting routine and craving novelty, needing quiet but seeking stimulation.</p>

<h2>Recognising both</h2>
<ul>
<li>Assess both conditions when either is suspected. Use history questions and tools for each.</li>
<li>Look for the pattern of each condition across the lifespan, not just the most obvious one.</li>
<li>Be aware that ADHD medication sometimes makes autistic traits clearer, and that autism can be missed in someone with very obvious hyperactivity.</li>
</ul>
<p>Our family guide <a href="/families/audhd-autism-and-adhd/">AuDHD: autism and ADHD together</a> explains this to patients and families.</p>

<div class="box case"><h3>Case example: Noah, 8</h3><p>Noah was diagnosed with ADHD at 6 and takes methylphenidate. His attention in class has improved, but his teacher now notices he plays alone, talks at length about planets, and becomes very distressed when the timetable changes.</p><p><strong>Think:</strong> what would you do next? How would you explain the possibility of a second diagnosis to his parents?</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>Our family guide <a href="/families/audhd-autism-and-adhd/">AuDHD</a> and our guide <a href="/families/executive-functioning-adhd/">Executive functioning in ADHD</a>.</li></ul></div>`,
      reflect: "In your service, are autism and ADHD assessed together or on separate pathways? What are the risks of separate pathways for people who have both, and what could reduce them?",
    },
    {
      title: "Developmental trauma and attachment",
      minutes: 30,
      summary: "Why autism and trauma can look alike, the Coventry Grid, care-experienced children and adopted children.",
      body: `
<p>Children who have experienced early neglect, abuse or disrupted care can show difficulties that look very like autism or ADHD: problems with relationships, emotional regulation, attention and sensory processing. At the same time, autistic children and children with ADHD can also experience trauma, and care-experienced and adopted children have higher rates of neurodevelopmental conditions than other children. This makes one of the most difficult differentials in practice.</p>

<h2>Why they look alike</h2>
<ul>
<li><strong>Relationships:</strong> both can show difficulty trusting others, unusual social approaches and few friends.</li>
<li><strong>Regulation:</strong> both can show big emotional reactions, meltdowns and shutdowns.</li>
<li><strong>Control:</strong> both can show a need to control situations, though for different reasons (predictability in autism; safety in trauma).</li>
<li><strong>Sensory differences and attention difficulties</strong> occur in both.</li>
</ul>

<h2>The Coventry Grid</h2>
<p>The Coventry Grid (Moran, 2010) is a clinical tool that sets out differences between autism and attachment difficulties in areas such as social interaction, communication, flexibility of thought, sensory differences and special interests. It is free and widely used in UK services. Examples of the kinds of differences it highlights include:</p>
<table><thead><tr><th>Area</th><th>More suggestive of autism</th><th>More suggestive of attachment difficulties</th></tr></thead><tbody>
<tr><td>Interests</td><td>Interests in facts, systems or objects, enjoyed for their own sake</td><td>Interests that are more about people or getting attention, and change with relationships</td></tr>
<tr><td>Social approach</td><td>May not seek others out or does so in unusual ways; little interest in what others think</td><td>Often seeks attention, may be indiscriminately friendly, very aware of adults' reactions</td></tr>
<tr><td>Routines and change</td><td>Distressed by change in routine itself</td><td>Distressed by changes in relationships or carers; routines linked to feeling safe</td></tr>
<tr><td>Response to good care</td><td>Core differences persist with stable, attuned care</td><td>Difficulties often reduce over time with stable, attuned care</td></tr>
</tbody></table>
<p>Use the official Coventry Grid. It is a way of organising your thinking, not a scoring tool. Our guide <a href="/professionals/screening-tools/">Screening tools</a> links to it.</p>

<h2>Practical approach</h2>
<ul>
<li><strong>Get the history.</strong> For care-experienced or adopted children, early history may be patchy. Use social care records, previous carers, health records and contact notes where possible.</li>
<li><strong>Look at response over time.</strong> Has the child had a period of stable, attuned care? What changed and what didn't?</li>
<li><strong>Observe in different relationships</strong>, including with a trusted carer and with an unfamiliar adult.</li>
<li><strong>Consider both.</strong> A child can be autistic and have experienced trauma. The question is not always "which?" but "how much of each?".</li>
<li><strong>Be cautious about attachment disorder diagnoses.</strong> Reactive attachment disorder is rare. NICE NG26 covers assessment and support for children with attachment difficulties.</li>
</ul>
<div class="box warn"><h3>Watch out for</h3><p>Autism being missed in looked-after children because "it's trauma", and autism being diagnosed too quickly in a child who has had little stable care. Both happen. Waiting for long periods without support is also harmful: offer help based on needs while the picture becomes clearer.</p></div>

<h2>Foetal alcohol spectrum disorder</h2>
<p>FASD is often under-recognised in the UK, particularly in care-experienced and adopted children. It can involve difficulties with attention, learning, memory, social understanding and regulation. NICE quality standard QS204 covers FASD. Ask about prenatal alcohol exposure where it may be relevant.</p>

<div class="box case"><h3>Case example: Jayden, 7</h3><p>Jayden was adopted at 3 after neglect. He has frequent meltdowns, approaches strangers to hug them, and is described as "controlling" with other children. He has an intense interest in Lego that he loves sharing with his adoptive mother. Over two years with his adoptive family, his speech and relationships have improved a lot.</p><p><strong>Think:</strong> what in this picture points towards attachment difficulties, and what might point towards autism? What more would you want to know?</p></div>

<div class="box"><h3>Guided reading (about 15 minutes)</h3><ul><li>NICE NG26 "Children's attachment" overview on the <a href="https://www.nice.org.uk/guidance/ng26" target="_blank" rel="noopener">NICE website</a>.</li><li>The Coventry Grid section in our guide <a href="/professionals/screening-tools/">Screening tools</a>.</li></ul></div>`,
      reflect: "How do you currently gather early history for care-experienced or adopted children? What would help you hold the uncertainty while still offering support?",
    },
    {
      title: "Anxiety, OCD, language and learning",
      minutes: 25,
      summary: "Social anxiety, selective mutism, OCD vs autistic routines, developmental language disorder and intellectual disability.",
      body: `
<p>This lesson covers conditions that often overlap with autism and ADHD in children and adults, where the detail of the presentation helps you decide.</p>

<h2>Social anxiety</h2>
<p>Both autistic people and people with social anxiety may avoid social situations. The difference is often in the <strong>why</strong> and in the <strong>skills</strong>:</p>
<ul>
<li>In social anxiety, the person usually understands social rules well and fears being judged. In familiar, safe company, their social communication is typically fluent and reciprocal.</li>
<li>In autism, differences in social communication are present even with familiar people, and from early childhood. Many autistic people also develop social anxiety, often after years of difficult social experiences.</li>
</ul>

<h2>Selective mutism</h2>
<p>Selective mutism is an anxiety condition where a child speaks freely in some settings (usually at home) but not in others. Autistic children can also have selective mutism. Ask how the child communicates when relaxed at home: if communication is rich and reciprocal there, selective mutism alone is more likely.</p>

<h2>OCD or autistic routines?</h2>
<table><thead><tr><th></th><th>Autistic routines and interests</th><th>OCD</th></tr></thead><tbody>
<tr><td>How it feels</td><td>Usually comforting or enjoyable; distress comes when it is interrupted</td><td>Unwanted, driven by intrusive thoughts and anxiety</td></tr>
<tr><td>Purpose</td><td>Predictability, pleasure, regulation</td><td>To prevent a feared outcome or reduce anxiety</td></tr>
<tr><td>Insight</td><td>Seen as part of who they are</td><td>Often recognised as excessive (though not always, especially in children)</td></tr>
<tr><td>Onset</td><td>From early childhood</td><td>Often a clear start, at any age</td></tr>
</tbody></table>
<p>OCD is more common in autistic people than in the general population, and the two can occur together. Our guide <a href="/professionals/ocd-and-neurodivergence/">OCD and neurodivergence</a> goes into detail.</p>

<h2>Developmental language disorder (DLD)</h2>
<p>DLD affects around 2 in every 30 children. Children with DLD can struggle with conversations, following instructions and making friends, which can look like autism or inattentive ADHD. Clues that point to DLD include:</p>
<ul>
<li>good use of gesture, facial expression and shared attention to make up for language difficulties</li>
<li>wanting to interact and sharing enjoyment, despite limited language</li>
<li>difficulties mainly when language demands are high</li>
</ul>
<p>A speech and language therapy assessment is essential where language is a concern. DLD and autism, and DLD and ADHD, can co-occur.</p>

<h2>Intellectual disability</h2>
<p>When a person has an intellectual disability, social communication and play should be judged against their developmental level, not their age. Autism is diagnosed when social communication differences are greater than would be expected for their overall development. Assessment may need adapted tools and observation over time. Hyperactivity and inattention also need to be judged against developmental level when assessing ADHD.</p>

<div class="box case"><h3>Case example: Zara, 14</h3><p>Zara washes her hands many times a day and becomes very distressed if she cannot. She says she has to do it "or something bad will happen to Mum". She has close friends, enjoys drama club and had typical early development.</p><p><strong>Think:</strong> which features point to OCD rather than autistic routines? What would change your view?</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>Our guide <a href="/professionals/ocd-and-neurodivergence/">OCD and neurodivergence</a>, the differential tables.</li></ul></div>`,
      reflect: "Which of these overlaps do you see most in your work? Write down one question you will now routinely ask to help tell them apart.",
    },
    {
      title: "Adult differentials: psychosis, personality, mood and more",
      minutes: 25,
      summary: "Schizophrenia spectrum, personality disorders, bipolar disorder and other conditions in adults, and late diagnosis.",
      body: `
<p>Many adults seeking autism or ADHD assessment already have other diagnoses, sometimes several. Some are correct and co-occurring; some may have been given instead of autism or ADHD. Approaching this respectfully matters: people may have built their understanding of themselves around a previous diagnosis.</p>

<h2>Emotionally unstable (borderline) personality disorder</h2>
<p>Autistic women in particular are sometimes diagnosed with EUPD before autism is recognised. Overlaps include emotional dysregulation, difficult relationships, self-harm and a fragile sense of identity. Clues that point towards autism include:</p>
<ul>
<li>lifelong social communication differences, present before adolescence</li>
<li>distress linked to sensory overload, change or misunderstanding, rather than fear of abandonment</li>
<li>a sense of identity confusion that comes from masking and "not fitting in", rather than a shifting sense of self</li>
</ul>
<p>The two can co-occur. ADHD and EUPD also overlap in impulsivity and emotional dysregulation. Research by Leedham and colleagues (2020) describes how late-diagnosed autistic women often had earlier mental health diagnoses that did not fit.</p>

<h2>Psychosis and the schizophrenia spectrum</h2>
<ul>
<li><strong>Negative symptoms</strong> of schizophrenia (social withdrawal, flat affect, reduced speech) can look like autism. In psychosis, these usually represent a change from earlier functioning.</li>
<li><strong>Literal or unusual thinking</strong> in autism can be mistaken for thought disorder, and autistic people's intense interests can be mistaken for delusions. Check whether beliefs are fixed and false, and whether they started at a particular time.</li>
<li>Schizoid and schizotypal personality traits overlap with autism. A developmental history is often the key difference.</li>
<li>Autistic people do have higher rates of psychosis than the general population, so both can be present.</li>
</ul>

<h2>Bipolar disorder</h2>
<p>For ADHD, the main mood differential is bipolar disorder. Bipolar disorder is episodic, with periods of elevated mood, reduced need for sleep and increased energy that are a clear change from the person's usual self. ADHD is continuous and trait-like. The two can co-occur, and stimulant treatment needs care in people with bipolar disorder.</p>

<h2>Other conditions</h2>
<ul>
<li><strong>Eating disorders:</strong> a significant minority of people with anorexia nervosa have high autistic traits, and ARFID is common in autistic people. See our guide <a href="/families/arfid/">ARFID</a>.</li>
<li><strong>Gender diversity:</strong> autism is more common in trans and gender-diverse people. Assess sensitively and do not assume either explains the other.</li>
<li><strong>Brain injury and neurological conditions</strong> can cause acquired attention and social difficulties. The history of onset is key.</li>
<li><strong>Hearing and vision loss</strong> should always be considered, at any age.</li>
</ul>

<div class="box key"><h3>Respecting previous diagnoses</h3><p>When you think a previous diagnosis does not fit, explain your reasoning clearly and kindly, to the person and in your report. Avoid language that blames previous clinicians. Recommend a review of the previous diagnosis by the team responsible, rather than simply removing it.</p></div>

<div class="box case"><h3>Case example: Hannah, 31</h3><p>Hannah was diagnosed with EUPD at 19 after self-harm and an overdose. She has never had a close friendship that lasted, describes "studying people" to learn how to behave, and finds supermarkets so overwhelming she shops online. Her mother says she "always lined things up and had to have the same cup".</p><p><strong>Think:</strong> how would you approach the assessment? How would you write about her previous diagnosis in your report?</p></div>

<div class="box"><h3>Guided reading (about 15 minutes)</h3><ul><li>Leedham A, Thompson AR, Smith R, Freeth M (2020). "I was exhausted trying to figure it out": the experiences of females receiving an autism diagnosis in middle to late adulthood. <em>Autism</em> 24(1). <a href="https://doi.org/10.1177/1362361319853442" target="_blank" rel="noopener">Read the abstract</a>.</li><li>Our family guide <a href="/families/adult-autism-adhd-signs/">Am I autistic or ADHD? Signs in adults</a>.</li></ul></div>`,
      reflect: "Think about an adult you have met with several previous diagnoses. How did you (or would you) explain a new or changed diagnosis to them in a way that respected their history?",
    },
  ],
  quiz: [
    { q: "What are the two questions to hold in mind in differential diagnosis?", options: ["Child or adult?", "'Instead of' (could something else explain it better?) and 'as well as' (what else is present?)", "NHS or private?", "Mild or severe?"], answer: 1, why: "Asking only one of these leads either to misdiagnosis or to missed co-occurring conditions." },
    { q: "Since which edition of DSM can autism and ADHD be diagnosed together?", options: ["DSM-III", "DSM-IV", "DSM-5 (2013)", "They still can't be"], answer: 2, why: "DSM-5 removed the rule that stopped autism and ADHD being diagnosed together." },
    { q: "Which pattern is more typical of ADHD than autism?", options: ["Distress at changes in routine", "Understanding social rules but struggling to apply them in the moment, such as interrupting", "Long-lasting, intense interest in one topic", "Very literal understanding of language"], answer: 1, why: "In ADHD, social knowledge is usually intact, but impulsivity and inattention get in the way of using it." },
    { q: "What is the Coventry Grid?", options: ["A scoring tool that diagnoses autism", "A clinical tool that sets out differences between autism and attachment difficulties", "A rating scale for ADHD", "A sensory checklist"], answer: 1, why: "The Coventry Grid helps organise thinking about autism and attachment difficulties. It is not a scoring or diagnostic tool." },
    { q: "In attachment difficulties, how do difficulties typically respond to stable, attuned care over time?", options: ["They often reduce", "They never change", "They always get worse", "They turn into autism"], answer: 0, why: "Difficulties linked to early adversity often reduce with stable, attuned care, while core autistic differences tend to persist." },
    { q: "Which feature points to OCD rather than autistic routines?", options: ["The routine is enjoyable and comforting", "It has been present since early childhood", "It is driven by intrusive thoughts and done to prevent a feared outcome", "The person sees it as part of who they are"], answer: 2, why: "OCD compulsions are usually unwanted and driven by intrusive thoughts and anxiety." },
    { q: "Which clue points to developmental language disorder rather than autism?", options: ["Good use of gesture and shared enjoyment despite limited language", "Very limited interest in others", "Repetitive play with objects", "Strong sensory sensitivities"], answer: 0, why: "Children with DLD often use gesture, facial expression and shared attention well to make up for their language difficulties." },
    { q: "What is diagnostic overshadowing?", options: ["Making two diagnoses at once", "Using one known condition to explain everything, and missing another", "A second opinion", "Diagnosing in a dark room"], answer: 1, why: "For example, assuming anxiety is 'just autism' and missing a treatable anxiety disorder." },
    { q: "In psychosis, negative symptoms such as social withdrawal usually:", options: ["Have been present since early childhood", "Represent a change from earlier functioning", "Are the same as autism", "Only happen in children"], answer: 1, why: "A developmental history showing a change from earlier functioning points towards psychosis rather than autism." },
    { q: "You believe a previous EUPD diagnosis does not fit. What is good practice?", options: ["Remove it from the record yourself", "Ignore it", "Explain your reasoning clearly and kindly, and recommend a review by the team responsible", "Tell the person the previous clinician was wrong"], answer: 2, why: "Respect the person's history, explain your reasoning, and recommend a review rather than simply removing a diagnosis." },
  ],
};
