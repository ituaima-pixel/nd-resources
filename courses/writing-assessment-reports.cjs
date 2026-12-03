// CPD course 5. Lessons are HTML. Boxes: "box case", "box key", "box warn".
module.exports = {
  id: "writing-assessment-reports",
  title: "Writing clear, neurodiversity-affirming assessment reports",
  short: "Write autism and ADHD reports that the person understands, the GP trusts and schools and employers can act on, in respectful, strengths-based language.",
  description: "A self-paced training course for UK clinicians on writing autism and ADHD assessment reports: structure, evidence, neurodiversity-affirming language, recommendations for school, work and GPs, and information governance. 1.5 hours of learning with a certificate of participation.",
  audience: "assessors",
  for: "Clinicians who write autism or ADHD assessment reports for children, young people or adults",
  hours: 1.5,
  price: 39,
  image: "/images/illustrations/cpd-report-writing.svg",
  checked: "December 2026",
  outcomes: [
    "Structure a report so that the outcome, evidence and recommendations are easy to find",
    "Set out the evidence against diagnostic criteria in a way other clinicians can rely on",
    "Use clear, respectful, neurodiversity-affirming language and describe strengths as well as needs",
    "Write specific, practical recommendations for home, school (including EHCPs), work and the GP",
    "Handle consent, sharing, test material and records safely",
  ],
  sources: [
    { title: "NICE CG128 and CG142: autism diagnosis (information after assessment)", url: "https://www.nice.org.uk/guidance/cg128" },
    { title: "SEND Code of Practice: 0 to 25 years", url: "https://www.gov.uk/government/publications/send-code-of-practice-0-to-25" },
    { title: "Kenny L and others (2016). Which terms should be used to describe autism? Perspectives from the UK autism community. Autism", url: "https://doi.org/10.1177/1362361315588200" },
    { title: "ICO: Guide to the UK GDPR", url: "https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/" },
  ],
  lessons: [
    {
      title: "Who reads your report, and what they need",
      minutes: 20,
      summary: "Readers, structure and a clear summary: writing for the person first.",
      body: `
<p>An assessment report has many readers: the person, their family, the GP, school or college, employers, future clinicians and sometimes tribunals, DVLA or the Department for Work and Pensions. Each needs something different. A good report works for all of them, but it is written for the person first.</p>

<h2>What each reader needs</h2>
<table><thead><tr><th>Reader</th><th>What they need most</th></tr></thead><tbody>
<tr><td>The person (and family)</td><td>A clear answer, an explanation they recognise, strengths, and what to do next</td></tr>
<tr><td>GP</td><td>The outcome and diagnostic code, how the assessment met NICE, co-occurring conditions, physical health points and any treatment plan</td></tr>
<tr><td>School or college</td><td>How the person learns and communicates, what helps, and specific adjustments</td></tr>
<tr><td>Employer or Access to Work</td><td>Practical adjustments, written for the workplace (with the person's consent)</td></tr>
<tr><td>Future clinicians</td><td>The evidence and reasoning, sources, tools used and differential diagnoses considered</td></tr>
</tbody></table>

<h2>A structure that works</h2>
<div class="box key"><h3>Suggested report structure</h3><ol>
<li><strong>Summary</strong> (one page): outcome, diagnostic system and code, the main reasons in plain language, top recommendations.</li>
<li><strong>Reason for referral</strong> and the questions the assessment set out to answer.</li>
<li><strong>Assessment process:</strong> who was involved, dates, sources of information, tools used, any limitations (for example no early informant).</li>
<li><strong>Background:</strong> developmental, educational or work, medical, mental health and family history. Keep it relevant.</li>
<li><strong>Findings against criteria</strong>, with examples from each source.</li>
<li><strong>Differential diagnosis and co-occurring conditions.</strong></li>
<li><strong>Profile:</strong> strengths, interests, communication preferences, sensory profile, needs.</li>
<li><strong>Outcome and formulation</strong>: what this means for this person.</li>
<li><strong>Recommendations</strong>, grouped by setting.</li>
<li><strong>Support and further information</strong>.</li>
</ol></div>
<p>Put the summary first. Many readers will read nothing else. A separate short letter or easy-read summary can help people who find long documents hard.</p>

<h2>Plain language</h2>
<ul>
<li>Use short sentences and everyday words. Explain technical terms the first time.</li>
<li>Write to the person, or about them in a way they would be comfortable reading.</li>
<li>Avoid jargon such as "presented as", "denied", "complained of", "poor historian".</li>
<li>Use headings and lists so people can find what they need.</li>
</ul>

<div class="box case"><h3>Case example: a summary rewritten</h3><p><strong>Before:</strong> "Following comprehensive multidisciplinary assessment utilising ADOS-2 Module 4 and ADI-R, findings are consistent with a diagnosis of ASD (F84.0) without accompanying intellectual or language impairment."</p><p><strong>After:</strong> "We found that you are autistic. This means your brain works in a different way, which affects how you communicate and connect with others, and how you experience the world through your senses. You told us about many strengths, including your memory for detail and your honesty. Below we explain how we reached this outcome and what might help."</p><p><strong>Think:</strong> what has changed, and what information still needs to appear elsewhere in the report?</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>Our family guide <a href="/families/private-autism-assessment/">Private autism assessments</a>, to see what families are told to look for in a report.</li></ul></div>`,
      reflect: "Read the summary of one of your recent reports (or an anonymised example) as if you were the person assessed. What would you understand, and what would worry or confuse you? Rewrite one sentence.",
    },
    {
      title: "Evidence that others can rely on",
      minutes: 25,
      summary: "Showing your reasoning against criteria, recording tools and limits, and writing about 'not autistic' and uncertain outcomes.",
      body: `
<p>Your report is the only record of the reasoning behind a diagnosis. GPs deciding on shared care, NHS services deciding whether to accept a private diagnosis, and future clinicians reviewing a diagnosis all depend on it.</p>

<h2>Set out the evidence against criteria</h2>
<p>For each criterion, give clear examples from more than one source where possible. Show that differences were present early, are present now, and happen across settings.</p>
<div class="box"><h3>Example: DSM-5-TR criterion A1 (social-emotional reciprocity)</h3><p>"As a young child, Sara rarely brought things to show her parents and did not join in with games at nursery unless an adult led them (mother's account; nursery report). At school she found back-and-forth conversation hard, often talking at length about her interest in insects (Year 4 report). In our assessment, she answered questions but rarely asked any, and found it hard to build on what the assessor said (observation). Sara described conversations as 'like a game where everyone else knows the rules' (own account)."</p></div>
<p>This kind of writing is longer than a tick box, but it is far more useful and more convincing.</p>

<h2>Record tools and limitations</h2>
<ul>
<li>Name the tools used and how (for example "ADOS-2 Module 4, administered in person by a trained clinician").</li>
<li>Summarise results in words. Follow the publisher's rules on sharing scores and never include test items or protocols.</li>
<li>Note limitations honestly: no early informant, an interpreter was used, the assessment was online, the person was unwell.</li>
</ul>

<h2>Differential diagnosis and co-occurring conditions</h2>
<p>Show that you considered other explanations and why you ruled them in or out. Name co-occurring conditions you found, and those you think should be assessed (with a referral route).</p>

<h2>When the answer is "not autistic" or "not ADHD"</h2>
<p>These reports are often harder to write and more important to get right. People have usually waited a long time and may feel dismissed.</p>
<ul>
<li>Explain clearly and kindly what you found and why the criteria were not met.</li>
<li>Describe what you think does explain their difficulties, if you can.</li>
<li>Validate that their difficulties are real, and give practical recommendations anyway.</li>
<li>Say what would lead to a reassessment, if anything.</li>
</ul>

<h2>When the answer is uncertain</h2>
<p>Explain what is uncertain and why, what further information would help, the plan (and who is responsible) and the support that should not wait for a diagnosis.</p>

<div class="box warn"><h3>Avoid</h3><ul><li>Copying large sections of questionnaires or test protocols into the report</li><li>Contradictions between sections (for example "no concerns at school" in one section and school reports describing isolation in another)</li><li>Conclusions with no supporting evidence, or evidence with no conclusion</li><li>Cut-and-paste text from other reports</li></ul></div>

<div class="box case"><h3>Case example: Ben, 16</h3><p>Ben's assessment found he does not meet criteria for autism, but he has significant social anxiety and a language disorder that was never identified. His parents were sure he is autistic.</p><p><strong>Think:</strong> write the first three sentences of Ben's summary. How will you make sure his parents feel heard?</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>Our guide <a href="/professionals/adhd-shared-care/">ADHD medication shared care agreements</a>, the section on what GPs need from specialist reports.</li></ul></div>`,
      reflect: "Choose one criterion and write the evidence for it from a recent assessment (anonymised), using the example above as a model. What did you notice about the evidence you had?",
    },
    {
      title: "Respectful, strengths-based language",
      minutes: 20,
      summary: "Identity-first and person-first language, deficit language, describing strengths, and writing about children.",
      body: `
<p>The words in a report shape how the person sees themselves and how others treat them. Many autistic adults describe reading their report as a painful list of everything that is "wrong" with them. You can be accurate and still be respectful.</p>

<h2>Identity-first or person-first?</h2>
<p>A UK survey by Kenny and colleagues (2016) found that "autistic" was the term most preferred by autistic adults, while many professionals preferred "person with autism". Preferences vary. The best approach is to <strong>ask the person</strong> and use their preference throughout the report. If you can't ask, "autistic person" is a reasonable default for autism. For ADHD, "person with ADHD" and "ADHDer" are both used.</p>

<h2>From deficits to differences</h2>
<table><thead><tr><th>Instead of</th><th>Consider</th></tr></thead><tbody>
<tr><td>Suffers from autism</td><td>Is autistic</td></tr>
<tr><td>Deficits in social communication</td><td>Differences in social communication; finds X difficult</td></tr>
<tr><td>Obsessions, fixations</td><td>Intense or focused interests</td></tr>
<tr><td>Challenging behaviour</td><td>Distressed behaviour; describe what happens and why</td></tr>
<tr><td>Low-functioning / high-functioning</td><td>Describe specific strengths and support needs</td></tr>
<tr><td>Refused, denied, failed to</td><td>Did not, said that, was not able to</td></tr>
<tr><td>Mild autism</td><td>Describe the level of support needed in different situations</td></tr>
</tbody></table>
<p>The criteria still use words such as "deficits". You can quote criteria accurately and then describe the person in respectful language. Our guide <a href="/professionals/neurodiversity-affirming-language/">Neurodiversity-affirming language for professionals</a> has a longer list.</p>

<h2>Describe strengths, specifically</h2>
<p>"She has many strengths" is not enough. Describe them: memory for detail, honesty, deep knowledge of an interest, creativity, loyalty, pattern recognition, energy, humour. Strengths are not just kind: they are clinically useful, because support often works best when it builds on them.</p>

<h2>Explain needs through the person's experience</h2>
<p>Describe what the person experiences and why, not only what others see. "Mia covers her ears and leaves the dining hall" becomes far more useful as "Mia finds the noise in the dining hall painful and overwhelming. She covers her ears and leaves to protect herself. A quieter place to eat would help."</p>

<h2>Writing about children</h2>
<ul>
<li>Remember the child may read the report one day.</li>
<li>Consider a short child-friendly summary or letter.</li>
<li>Be careful about how you write about parents and family difficulties: factual and kind.</li>
</ul>

<div class="box case"><h3>Case example: rewriting a sentence</h3><p>"Jake presents with severe deficits in social reciprocity and engages in repetitive, obsessive behaviours, including perseverative talk about trains. He has poor eye contact and frequent tantrums."</p><p><strong>Think:</strong> rewrite this so it is accurate, respectful and useful to Jake's school.</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>Our guide <a href="/professionals/neurodiversity-affirming-language/">Neurodiversity-affirming language for professionals</a>.</li><li>Kenny L and others (2016), on terms preferred by the UK autism community: <a href="https://doi.org/10.1177/1362361315588200" target="_blank" rel="noopener">read the abstract</a>.</li></ul></div>`,
      reflect: "Find three phrases you often use in reports that the person might find hurtful or unclear. What will you write instead?",
    },
    {
      title: "Recommendations and information governance",
      minutes: 25,
      summary: "Specific recommendations for home, school, EHCPs, work and the GP; consent, sharing, records and test security.",
      body: `
<p>Recommendations are often the part of the report that changes most for the person. Vague recommendations ("would benefit from support") are easy to write and easy to ignore.</p>

<h2>Make recommendations specific</h2>
<ul>
<li><strong>Link each recommendation to a need</strong> described in the report.</li>
<li><strong>Say what, who, when and where</strong>: "Give Leo a written timetable each morning, and tell him about any changes before they happen, ideally the day before."</li>
<li><strong>Prioritise</strong>: a short list of the most important changes is more likely to happen than 40 bullet points.</li>
<li><strong>Stay within your expertise</strong> and evidence. Recommend referrals where others have the expertise.</li>
</ul>

<h2>School and EHCPs</h2>
<p>In England, the SEND Code of Practice sets out how schools support children with special educational needs. If a child may need an Education, Health and Care plan, your report can be used as evidence. Helpful reports:</p>
<ul>
<li>describe the child's <strong>needs</strong> clearly (communication, social, sensory, emotional, learning)</li>
<li>recommend specific, quantified <strong>provision</strong> where you have the expertise (for example, "a quiet, low-stimulation space available at all times" or "speech and language therapy assessment")</li>
<li>avoid "would benefit from", which tends to get lost; use "needs" where the evidence supports it</li>
</ul>
<p>Our family guide <a href="/families/ehcp-and-send-changes/">EHCPs explained</a> shows parents how reports are used.</p>

<h2>Work and adults</h2>
<p>For adults, recommendations about work help with reasonable adjustments under the Equality Act 2010 and with Access to Work applications. Examples include written instructions, a quieter workspace or noise-cancelling headphones, flexible hours, clear feedback and fewer unplanned meetings. Write them so they can be shared with an employer if the person chooses. See our guide <a href="/families/work-and-access-to-work/">Work, reasonable adjustments and Access to Work</a>.</p>

<h2>For the GP</h2>
<ul>
<li>The diagnosis and code, so it can be added to the record</li>
<li>Co-occurring conditions and physical health considerations (for example epilepsy, sleep, eating, reasonable adjustments for appointments)</li>
<li>For ADHD: the treatment plan, baseline physical health information, and who is responsible for prescribing and monitoring</li>
</ul>

<h2>Information governance</h2>
<div class="box key"><h3>Keep it safe</h3><ul>
<li><strong>Consent and sharing:</strong> agree who receives the report. For adults, the person decides who sees it (apart from legal duties such as safeguarding). Consider a separate summary for school or work.</li>
<li><strong>Third-party information:</strong> be careful with sensitive information about family members, and think about whether it needs to be in the report.</li>
<li><strong>Accuracy:</strong> give people a chance to correct factual errors before the final version.</li>
<li><strong>Test security:</strong> don't include test items, protocols or record forms. Follow publishers' rules on releasing scores.</li>
<li><strong>Records:</strong> follow UK GDPR and your organisation's retention schedule. Private practitioners are data controllers and should be registered with the ICO.</li>
<li><strong>Secure sending:</strong> use secure email or a patient portal, not ordinary email attachments without protection.</li>
</ul></div>

<div class="box case"><h3>Case example: Lily, 9</h3><p>Lily is autistic and finds the noise and unpredictability of her classroom very hard. She masks all day and has meltdowns at home. Her parents plan to request an EHC needs assessment.</p><p><strong>Think:</strong> write three specific recommendations for Lily's school, linked to her needs.</p></div>

<div class="box"><h3>Guided reading (about 10 minutes)</h3><ul><li>SEND Code of Practice, chapter 9 on EHC needs assessments, on <a href="https://www.gov.uk/government/publications/send-code-of-practice-0-to-25" target="_blank" rel="noopener">GOV.UK</a>.</li><li>Our professional guide <a href="/professionals/send-classroom-support/">Supporting neurodivergent pupils in the classroom</a>.</li></ul></div>`,
      reflect: "Take the recommendations from a recent report (anonymised). Rewrite the two vaguest ones so they say what, who, when and where. What difference might that make?",
    },
  ],
  quiz: [
    { q: "Who should a report be written for first?", options: ["The GP", "The person who was assessed", "The commissioner", "The test publisher"], answer: 1, why: "A good report works for every reader, but is written for the person first." },
    { q: "What should the first page of a report usually contain?", options: ["Full background history", "A summary: outcome, diagnostic system and code, main reasons in plain language and top recommendations", "All the test scores", "The assessor's CV"], answer: 1, why: "Many readers only read the summary, so put the most important information first." },
    { q: "What makes evidence against criteria most convincing?", options: ["A tick box for each criterion", "Clear examples from more than one source, showing early onset, current presence and different settings", "A total questionnaire score", "Long quotes from the DSM"], answer: 1, why: "Specific examples from history, observation, other settings and the person's own account show your reasoning." },
    { q: "What did Kenny and colleagues (2016) find about terms preferred by autistic adults in the UK?", options: ["Most preferred 'person with autism'", "'Autistic' was the most preferred term", "No one had a preference", "Most preferred 'high-functioning'"], answer: 1, why: "'Autistic' was the most preferred term among autistic adults. The best approach is still to ask the person." },
    { q: "Which is a more respectful alternative to 'obsessions'?", options: ["Fixations", "Intense or focused interests", "Perseverations", "Compulsions"], answer: 1, why: "'Intense or focused interests' describes the same thing without pathologising it." },
    { q: "Which recommendation is most likely to be acted on?", options: ["Would benefit from support at school", "Needs a written timetable each morning, with changes explained the day before where possible", "Should be understood", "Requires a holistic approach"], answer: 1, why: "Specific recommendations that say what, who, when and where are much more likely to happen." },
    { q: "What should never be included in a report?", options: ["The diagnostic code", "Test items, protocols or record forms", "Strengths", "Recommendations for school"], answer: 1, why: "Test materials are copyrighted and their security matters. Summarise results in words and follow publishers' rules on scores." },
    { q: "How should a 'not autistic' report be written?", options: ["As briefly as possible", "Explaining clearly and kindly what was found, what may explain the difficulties, and practical recommendations", "Without any recommendations", "Telling the family they were wrong"], answer: 1, why: "People often feel dismissed. Validate their difficulties and give practical next steps." },
    { q: "For adults, who decides who receives the report (apart from legal duties such as safeguarding)?", options: ["The assessor", "The employer", "The person assessed", "The GP"], answer: 2, why: "Adults decide who sees their report. Consider separate summaries for school or work." },
    { q: "Why describe strengths specifically?", options: ["To make the report longer", "Because support often works best when it builds on strengths, and specific strengths are more meaningful", "Because the criteria require it", "To avoid making a diagnosis"], answer: 1, why: "Specific strengths are clinically useful and help the person recognise themselves in the report." },
  ],
};
