// Interactive activities per lesson (quick questions, flip cards, sort task). Merged by scripts/courses/build.cjs.
module.exports = [
 {
  "video": 1,
  "checks": [
   {
    "q": "Where should the summary go in a report?",
    "options": [
     "At the end, after the evidence",
     "First, on one page",
     "In an appendix"
    ],
    "answer": 1,
    "why": "Many readers read nothing else, so put the outcome and main reasons first."
   },
   {
    "q": "What does the GP most need from the report?",
    "options": [
     "Every questionnaire score",
     "The outcome, code, co-occurring conditions and any treatment plan",
     "A detailed family history"
    ],
    "answer": 1,
    "why": "The GP needs to code the diagnosis and know about health and treatment."
   },
   {
    "q": "Which phrase is best avoided?",
    "options": [
     "“You told us that…”",
     "“Poor historian”",
     "“We found that you are autistic”"
    ],
    "answer": 1,
    "why": "Phrases like “poor historian”, “denied” and “presented as” feel judging and add nothing."
   }
  ],
  "flip": [
   {
    "front": "Written for",
    "back": "The person first. They will live with the report for the rest of their life."
   },
   {
    "front": "Summary",
    "back": "One page: outcome, system and code, main reasons in plain language, top recommendations."
   },
   {
    "front": "Employer",
    "back": "Practical workplace adjustments, shared only with the person's consent."
   },
   {
    "front": "Easy-read",
    "back": "A short letter or easy-read summary helps people who find long documents hard."
   }
  ],
  "sort": {
   "prompt": "Plain language or jargon? Tap a card, then choose.",
   "bins": [
    "Plain and clear",
    "Jargon to avoid"
   ],
   "items": [
    {
     "text": "“We found that you are autistic.”",
     "bin": 0,
     "why": "A direct, clear answer to the person."
    },
    {
     "text": "“Presented as anxious”",
     "bin": 1,
     "why": "Describe what you saw or what they said instead."
    },
    {
     "text": "“Your memory for detail is a real strength.”",
     "bin": 0,
     "why": "Specific and written to the person."
    },
    {
     "text": "“Denied low mood”",
     "bin": 1,
     "why": "“Said they did not feel low” is neutral."
    },
    {
     "text": "“Findings are consistent with ASD (F84.0)”",
     "bin": 1,
     "why": "Fine for the coding section, but not as the summary for the person."
    },
    {
     "text": "“Here is what might help at work.”",
     "bin": 0,
     "why": "Clear and practical."
    }
   ]
  }
 },
 {
  "video": 2,
  "checks": [
   {
    "q": "What makes evidence for a criterion convincing?",
    "options": [
     "A tick against the criterion",
     "Examples from early life and now, across settings and sources",
     "One strong observation"
    ],
    "answer": 1,
    "why": "Show differences were present early, are present now, and happen across settings."
   },
   {
    "q": "Which belongs in the report?",
    "options": [
     "Copied test items",
     "A summary of results in words, with tools named",
     "The full record form"
    ],
    "answer": 1,
    "why": "Never include items or protocols; follow publishers' rules on scores."
   },
   {
    "q": "When the answer is “not autistic”, you should…",
    "options": [
     "Keep it short and discharge",
     "Explain kindly why, say what does explain the difficulties, and still recommend support",
     "Avoid giving recommendations"
    ],
    "answer": 1,
    "why": "These reports are often the hardest and most important to get right."
   }
  ],
  "flip": [
   {
    "front": "Four sources",
    "back": "Parent account, school report, observation and the person's own account."
   },
   {
    "front": "Limitations",
    "back": "No early informant, interpreter used, online assessment, person unwell on the day."
   },
   {
    "front": "Uncertain outcome",
    "back": "Say what is uncertain, what would help, who does what next, and what support shouldn't wait."
   },
   {
    "front": "Contradictions",
    "back": "Check sections agree, for example “no concerns at school” versus school reports of isolation."
   }
  ],
  "sort": {
   "prompt": "Good practice or a pitfall? Tap a card, then choose.",
   "bins": [
    "Good practice",
    "Pitfall"
   ],
   "items": [
    {
     "text": "Naming the tools and how they were used",
     "bin": 0,
     "why": "Lets others judge the evidence."
    },
    {
     "text": "Cut-and-paste text from another report",
     "bin": 1,
     "why": "It leads to errors and doesn't describe this person."
    },
    {
     "text": "Noting there was no early informant",
     "bin": 0,
     "why": "Honest limitations make a report more trustworthy."
    },
    {
     "text": "A conclusion with no supporting evidence",
     "bin": 1,
     "why": "Every conclusion needs evidence, and every piece of evidence a conclusion."
    },
    {
     "text": "Referring on for a co-occurring condition",
     "bin": 0,
     "why": "Name what should be assessed and give a route."
    },
    {
     "text": "Copying questionnaire items into the report",
     "bin": 1,
     "why": "This breaks test security and copyright."
    }
   ]
  }
 },
 {
  "video": 3,
  "checks": [
   {
    "q": "What's the best way to choose between “autistic person” and “person with autism”?",
    "options": [
     "Always use person-first",
     "Ask the person and use their choice throughout",
     "Use both, alternately"
    ],
    "answer": 1,
    "why": "Preferences vary; “autistic person” is a reasonable default if you can't ask."
   },
   {
    "q": "A better phrase than “obsessions” is…",
    "options": [
     "Fixations",
     "Intense or focused interests",
     "Perseverations"
    ],
    "answer": 1,
    "why": "Describe the interest neutrally and say how it helps or affects the person."
   },
   {
    "q": "Why describe strengths specifically?",
    "options": [
     "To soften the diagnosis",
     "Because support works best when it builds on them",
     "Because the criteria require it"
    ],
    "answer": 1,
    "why": "Strengths are clinically useful, not just kind."
   }
  ],
  "flip": [
   {
    "front": "Kenny et al 2016",
    "back": "UK survey: “autistic” was the term most preferred by autistic adults."
   },
   {
    "front": "Functioning labels",
    "back": "Replace with specific strengths and support needs in different situations."
   },
   {
    "front": "Distressed behaviour",
    "back": "Describe what happens and why, instead of “challenging behaviour”."
   },
   {
    "front": "Children",
    "back": "The child may read the report one day. Consider a child-friendly summary."
   }
  ],
  "sort": {
   "prompt": "Affirming or deficit-based? Tap a card, then choose.",
   "bins": [
    "Affirming",
    "Deficit-based"
   ],
   "items": [
    {
     "text": "“Suffers from autism”",
     "bin": 1,
     "why": "“Is autistic” is neutral."
    },
    {
     "text": "“Finds unexpected changes very hard”",
     "bin": 0,
     "why": "Describes the experience."
    },
    {
     "text": "“Low-functioning”",
     "bin": 1,
     "why": "Describe specific needs instead."
    },
    {
     "text": "“The noise in the hall is painful for him”",
     "bin": 0,
     "why": "Explains the need through his experience."
    },
    {
     "text": "“Refused to take part”",
     "bin": 1,
     "why": "“Did not take part” or say why."
    },
    {
     "text": "“Knows a great deal about trains”",
     "bin": 0,
     "why": "A strength, stated specifically."
    }
   ]
  }
 },
 {
  "video": 4,
  "checks": [
   {
    "q": "Which recommendation is most useful?",
    "options": [
     "“Would benefit from support”",
     "“Give Leo a written timetable each morning and tell him about changes the day before”",
     "“Needs understanding”"
    ],
    "answer": 1,
    "why": "Say what, who, when and where."
   },
   {
    "q": "For EHCP evidence, which wording tends to hold up?",
    "options": [
     "“Would benefit from”",
     "“Needs”, where the evidence supports it",
     "“May wish to consider”"
    ],
    "answer": 1,
    "why": "“Would benefit from” tends to get lost in plans."
   },
   {
    "q": "Who decides who sees an adult's report?",
    "options": [
     "The assessor",
     "The person, apart from legal duties such as safeguarding",
     "The GP"
    ],
    "answer": 1,
    "why": "Agree recipients; consider a separate summary for school or work."
   }
  ],
  "flip": [
   {
    "front": "Prioritise",
    "back": "A short list of the most important changes is more likely to happen than 40 bullet points."
   },
   {
    "front": "Work",
    "back": "Write adjustments that can support reasonable adjustments and Access to Work."
   },
   {
    "front": "ICO",
    "back": "Private practitioners are data controllers and should be registered with the ICO."
   },
   {
    "front": "Secure sending",
    "back": "Use secure email or a patient portal, not unprotected attachments."
   }
  ],
  "sort": {
   "prompt": "Lily, 9: specific recommendation or too vague? Tap a card, then choose.",
   "bins": [
    "Specific",
    "Too vague"
   ],
   "items": [
    {
     "text": "A quiet, low-stimulation space available at all times",
     "bin": 0,
     "why": "Clear provision, linked to her sensory needs."
    },
    {
     "text": "Would benefit from sensory support",
     "bin": 1,
     "why": "Doesn't say what, who or when."
    },
    {
     "text": "Warn her of timetable changes the day before, in writing",
     "bin": 0,
     "why": "Linked to her difficulty with unpredictability."
    },
    {
     "text": "Staff should be aware of her needs",
     "bin": 1,
     "why": "Too general to act on or check."
    },
    {
     "text": "A named adult to check in with at the start and end of each day",
     "bin": 0,
     "why": "Specific, and helps with masking all day."
    },
    {
     "text": "Needs a supportive environment",
     "bin": 1,
     "why": "Describe what would make it supportive."
    }
   ]
  }
 }
];
