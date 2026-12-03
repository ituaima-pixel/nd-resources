// Interactive parts of "Autism assessment in practice", one entry per lesson (same order as the lessons).
//   video:  module video number (media files come from courses/media/<course>/module-<n>.*)
//   checks: one-tap knowledge checks shown after the video [{ q, options, answer (0-based), why }]
//   flip:   flip cards [{ front, back }]
//   sort:   tap-to-sort task { prompt, bins: [label, label], items: [{ text, bin (0 or 1), why }] }
// None of this counts towards the quiz: it is practice, and answers are shown straight away.
module.exports = [
  {
    video: 1,
    checks: [
      { q: "Which NICE guideline covers autism diagnosis in a 17-year-old?", options: ["CG128", "CG142", "Neither: they fall between the two"], answer: 0,
        why: "CG128 covers children and young people under 19. CG142 is for adults aged 18 and over who are being assessed in adult services, so local pathways decide where 18-year-olds go." },
      { q: "Under DSM-5-TR, how many of the three social communication areas must be met?", options: ["Any one", "Any two", "All three"], answer: 2,
        why: "Criterion A needs persistent differences in all three areas, plus at least two of the four areas in criterion B." },
      { q: "A woman makes good eye contact in clinic. What does that tell you?", options: ["She can't meet criterion A2", "Very little on its own: ask about effort, learning and cost", "She is probably not autistic"], answer: 1,
        why: "Many autistic people learn eye contact deliberately. The criteria describe a pattern, so ask how it feels, when it was learned and what it costs." }
    ],
    flip: [
      { front: "CG128", back: "NICE guideline for children and young people under 19: a multidisciplinary autism team, and an assessment that starts within 3 months of referral." },
      { front: "CG142", back: "NICE guideline for adults: assessment by a trained, competent professional, with a team for complex cases." },
      { front: "QS51", back: "NICE quality standard for autism. Commissioners measure services against its statements, such as the 3-month wait." },
      { front: "Criterion B", back: "At least two of four: repetitive movements or speech, sameness and routines, intense interests, sensory differences." }
    ],
    sort: {
      prompt: "Does NICE expect each of these in a diagnostic assessment? Tap a card, then choose.",
      bins: ["Expected by NICE", "Not required"],
      items: [
        { text: "A developmental history", bin: 0, why: "Central to every assessment, ideally from someone who knew the person as a child." },
        { text: "A questionnaire score above a cut-off", bin: 1, why: "Questionnaires can help plan, but no score is needed to diagnose, and none can rule autism in or out." },
        { text: "Information from other settings", bin: 0, why: "NICE expects evidence from more than one setting, such as school or work." },
        { text: "A brain scan or genetic test for every child", bin: 1, why: "NICE does not advise routine tests. They are for specific clinical reasons, such as dysmorphic features." },
        { text: "Checking for co-occurring conditions", bin: 0, why: "ADHD, anxiety, sleep problems and epilepsy are more common in autistic people and should be looked for." },
        { text: "A profile of strengths and needs", bin: 0, why: "An assessment should end with a profile that guides support, not just a yes or no." }
      ]
    }
  },
  {
    video: 2,
    checks: [
      { q: "An adult has no living parent or early informant. What should you do?", options: ["Decline the assessment", "Assess, use other sources and note the limitation", "Diagnose only from the observation"], answer: 1,
        why: "NICE does not say you can't diagnose without an early informant. Use school reports, photos, family stories and the person's own memories, and weigh the evidence with that in mind." },
      { q: "A woman scores low on the AQ. What does that mean?", options: ["Autism is ruled out", "Nothing certain: low scores are common in people who mask", "She should be discharged"], answer: 1,
        why: "Questionnaires are screening and planning tools. Low scores are common in people who mask or who lack insight into how they differ, so look at the individual answers." },
      { q: "Why offer adjustments such as breaks and stimming?", options: ["They make autism easier to spot", "A less overwhelmed person can show you more of who they really are", "They are only for children"], answer: 1,
        why: "Adjustments don't hide autism. An assessment should not be a test of how well someone copes with a clinic." }
    ],
    flip: [
      { front: "Why now?", back: "Always ask what has prompted the referral at this point. It shapes your questions and the differential." },
      { front: "School report", back: "Ask for specific examples of playtimes, friendships and transitions, not just ticked boxes." },
      { front: "RAADS-R", back: "An adult self-report questionnaire. Useful for planning, but high scores are also common in anxiety and trauma." },
      { front: "Written questions", back: "Some people process better in writing. Offering them is a reasonable adjustment, and often gives richer answers." }
    ],
    sort: {
      prompt: "Before the appointment: helpful practice, or a risk? Tap a card, then choose.",
      bins: ["Helpful", "A risk"],
      items: [
        { text: "Sending photos of the room and the people they'll meet", bin: 0, why: "Reduces uncertainty and anxiety, so you see more of the real person." },
        { text: "Turning down a referral because the AQ score is low", bin: 1, why: "A low score does not rule autism out, especially in people who mask." },
        { text: "Asking school for examples, not yes or no answers", bin: 0, why: "Examples tell you far more than ticked boxes, and show where the picture differs from home." },
        { text: "Accepting 'no concerns at school' as proof of no difficulties", bin: 1, why: "Many children hold it together at school and fall apart at home. Ask about both." },
        { text: "Recording who is worried, and about what", bin: 0, why: "This frames the referral question and the differential diagnosis." },
        { text: "Not allowing a familiar person in the room", bin: 1, why: "Support from a familiar person is a reasonable adjustment for many people." }
      ]
    }
  },
  {
    video: 3,
    checks: [
      { q: "An ADOS-2 score is just below the cut-off. What follows?", options: ["Autism is ruled out", "Weigh it with the history and other settings", "Repeat the ADOS-2 until it is above the cut-off"], answer: 1,
        why: "No single tool makes or excludes a diagnosis. A calm, structured session can hide differences that are clear in everyday life." },
      { q: "Which question is most useful in a developmental history?", options: ["Did he have social difficulties?", "What happened at birthday parties?", "Was she a normal toddler?"], answer: 1,
        why: "Ask for specific examples, not general impressions. Concrete memories are more reliable and easier to weigh against the criteria." },
      { q: "Which of these is a sign of masking to ask about?", options: ["Exhaustion and long recovery after social contact", "Enjoying one close friendship", "Preferring dogs to cats"], answer: 0,
        why: "The cost of masking often shows as exhaustion, shutdowns at home and needing to recover alone." }
    ],
    flip: [
      { front: "ADI-R, 3di, DISCO", back: "Structured developmental interviews. They need training and time, and give consistency in complex cases." },
      { front: "ADOS-2", back: "The most widely used standardised observation. It needs specific training, and a score below the cut-off doesn't rule autism out." },
      { front: "Masking", back: "Hiding or compensating for autistic differences, often at a high cost. Also called camouflaging." },
      { front: "Age 4 to 5", back: "A useful anchor for the early history: parents often remember this age well." }
    ],
    sort: {
      prompt: "Leah, 15: sort each piece of evidence by where it came from. Tap a card, then choose.",
      bins: ["Observation in clinic", "History and other settings"],
      items: [
        { text: "Good eye contact during the session", bin: 0, why: "Seen in clinic, in a calm one-to-one setting with a predictable adult." },
        { text: "A meltdown every Sunday night", bin: 1, why: "From the family history: a pattern linked to the week ahead." },
        { text: "Told a funny, well-structured story", bin: 0, why: "Seen in clinic. Ask whether the story was rehearsed or a favourite topic." },
        { text: "Hours alone in her room after school", bin: 1, why: "From home: a common sign of recovery after masking all day." },
        { text: "Rigid routines that cause distress if changed", bin: 1, why: "From the history: relevant to criterion B2, sameness and routines." },
        { text: "ADOS-2 score just below the cut-off", bin: 0, why: "One piece of evidence. It should be weighed with the rest, not used to decide." }
      ]
    }
  },
  {
    video: 4,
    checks: [
      { q: "A child has ADHD and meets the autism criteria. What is the outcome?", options: ["ADHD only, because it explains the picture", "Both can be diagnosed", "Wait until the ADHD is treated"], answer: 1,
        why: "Since DSM-5, autism and ADHD can be diagnosed together. ADHD is one of the most common co-occurring conditions." },
      { q: "The evidence is mixed and you can't decide. What's the honest outcome?", options: ["Not autistic, to be safe", "Autistic, to open doors to support", "Uncertain, with a clear plan and support for needs found"], answer: 2,
        why: "Uncertain is a real outcome. It should come with a plan, such as more information or a second opinion, not a long wait with nothing." },
      { q: "'She has friends and a job, so she can't be autistic.' Which pitfall is this?", options: ["Over-weighting a score", "Ruling out autism because of life achievements", "Diagnosing from one strong trait"], answer: 1,
        why: "Many autistic people have friends, partners and careers. Ask about the quality of relationships and the effort behind them." }
    ],
    flip: [
      { front: "Differential diagnosis", back: "Could something else explain the whole picture better? For example, language disorder, trauma or social anxiety." },
      { front: "Co-occurring condition", back: "Something present as well as autism, such as ADHD, anxiety, sleep problems or epilepsy." },
      { front: "Evidence grid", back: "Criteria down the side, sources across the top. It makes your reasoning visible and shows where evidence is thin." },
      { front: "Confirmation bias", back: "Deciding early, then only looking for evidence that agrees. Write down what would change your mind." }
    ],
    sort: {
      prompt: "Instead of autism, or as well as autism? Sort by how each is usually thought about. Tap a card, then choose.",
      bins: ["Mainly a differential", "Often co-occurs"],
      items: [
        { text: "Developmental language disorder", bin: 0, why: "Can look like social communication difficulty, but without the wider pattern. It can also co-occur." },
        { text: "ADHD", bin: 1, why: "One of the most common co-occurring conditions. Both can be diagnosed together." },
        { text: "Developmental trauma", bin: 0, why: "Can affect relationships and regulation in ways that look like autism. Careful history is key." },
        { text: "Epilepsy", bin: 1, why: "More common in autistic people, especially with intellectual disability." },
        { text: "Social anxiety", bin: 0, why: "Avoidance driven by fear of judgement, rather than different social understanding. Anxiety also often co-occurs." },
        { text: "Sleep difficulties", bin: 1, why: "Very common in autistic children and adults, and worth asking about every time." }
      ]
    }
  },
  {
    video: 5,
    checks: [
      { q: "When should you say the outcome in a feedback meeting?", options: ["At the end, after the evidence", "Early and clearly", "Only in the written report"], answer: 1,
        why: "People can't listen to an explanation while they are waiting for the answer. Say it early, then explain why." },
      { q: "What should a good report include?", options: ["The outcome only", "Evidence against each criterion, strengths, needs and recommendations", "The full ADOS-2 protocol"], answer: 1,
        why: "A good report shows how you reached the outcome and gives specific, practical recommendations. Never copy test materials into a report." },
      { q: "Who should know about the diagnosis, with consent?", options: ["Nobody", "The GP, and other relevant professionals such as school", "Only the person"], answer: 1,
        why: "NICE expects the report to be shared with the GP and, with consent, with others who can support the person." }
    ],
    flip: [
      { front: "Identity-first language", back: "'Autistic person'. Many autistic adults prefer it. Ask the person what they prefer." },
      { front: "Not autistic outcome", back: "Explain what you did find, why their concerns are real, and where to get help." },
      { front: "Post-diagnostic support", back: "A follow-up call, trusted support, adjustments at school or work, and a GP who knows." },
      { front: "Audit", back: "Check a sample of your reports against NICE each year, and act on what you find." }
    ],
    sort: {
      prompt: "In a report: helpful or unhelpful? Tap a card, then choose.",
      bins: ["Helpful", "Unhelpful"],
      items: [
        { text: "'Give Sam a 5-minute warning before transitions'", bin: 0, why: "Specific and practical, so school can act on it straight away." },
        { text: "'Needs support with social skills'", bin: 1, why: "Too vague. Say what support, where, and why." },
        { text: "Examples from the person's own life for each criterion", bin: 0, why: "Makes the reasoning clear and helps the person recognise themselves." },
        { text: "Only listing difficulties", bin: 1, why: "A report should describe strengths and interests too." },
        { text: "The diagnostic code (DSM-5-TR or ICD-11)", bin: 0, why: "Needed by the GP and other services." },
        { text: "Copied test items and scoring forms", bin: 1, why: "Test materials are copyrighted and protected. Summarise findings instead." }
      ]
    }
  }
];
