// Interactive activities per lesson (quick questions, flip cards, sort task). Merged by scripts/courses/build.cjs.
module.exports = [
 {
  "video": 1,
  "checks": [
   {
    "q": "Can ADHD be diagnosed from a rating scale alone, under NICE NG87?",
    "options": [
     "Yes, if the score is high enough",
     "No: scales add to a full clinical assessment",
     "Only in adults"
    ],
    "answer": 1,
    "why": "NICE says diagnosis should not be made solely on rating scales or observation, although these are valuable additions."
   },
   {
    "q": "Under DSM-5-TR, how many symptoms do adults need in a domain?",
    "options": [
     "Three or more",
     "Five or more",
     "Six or more"
    ],
    "answer": 1,
    "why": "People aged 17 and over need five or more in either domain (children need six)."
   },
   {
    "q": "Which of these is NOT one of the four questions?",
    "options": [
     "Onset before 12",
     "Impairment in more than one area",
     "A family history of ADHD"
    ],
    "answer": 2,
    "why": "A family history is useful context, but the four questions are symptoms, onset, pervasiveness and impairment, and explanation."
   }
  ],
  "flip": [
   {
    "front": "NICE NG87",
    "back": "The NICE guideline on ADHD diagnosis and management, covering children, young people and adults."
   },
   {
    "front": "Pervasive",
    "back": "Symptoms occur in two or more important settings, such as home, work, study or relationships."
   },
   {
    "front": "ICD-11 6A05",
    "back": "ADHD in ICD-11: the same condition, without exact symptom counts."
   },
   {
    "front": "Often missed",
    "back": "Women and girls, people with learning disabilities, people in prison, and people with mood disorders or substance misuse."
   }
  ],
  "sort": {
   "prompt": "Does this report answer the question? Tap a card, then choose.",
   "bins": [
    "Answers a key question",
    "Missing or not enough"
   ],
   "items": [
    {
     "text": "School reports describing a daydreaming, chatty pupil",
     "bin": 0,
     "why": "Evidence of childhood onset."
    },
    {
     "text": "An ASRS score of 60",
     "bin": 1,
     "why": "A scale on its own doesn't answer any of the four questions."
    },
    {
     "text": "Lost two jobs and fell behind with bills",
     "bin": 0,
     "why": "Impairment in more than one area of life."
    },
    {
     "text": "'Symptoms started last year after a new job'",
     "bin": 1,
     "why": "Recent onset points away from ADHD and needs exploring."
    },
    {
     "text": "Partner describes the same difficulties at home",
     "bin": 0,
     "why": "Collateral information on pervasiveness."
    },
    {
     "text": "No mention of daily cannabis use",
     "bin": 1,
     "why": "The explanation question isn't answered until substance use is considered."
    }
   ]
  }
 },
 {
  "video": 2,
  "checks": [
   {
    "q": "A patient says 'I hyperfocus'. What's the best next step?",
    "options": [
     "Record it as a symptom",
     "Ask for a recent, specific example",
     "Give a rating scale"
    ],
    "answer": 1,
    "why": "Ask for examples that show frequency, severity and impact, not labels."
   },
   {
    "q": "Symptoms only became impairing at university. Can it still be ADHD?",
    "options": [
     "No, impairment must start before 12",
     "Yes, if several symptoms were present before 12",
     "Only if school reports show failure"
    ],
    "answer": 1,
    "why": "DSM-5-TR needs several symptoms before 12, not impairment. Structure can hide difficulties until it falls away."
   },
   {
    "q": "There's no informant available. What do you do?",
    "options": [
     "Decline to diagnose",
     "Note it, use records and examples, and be cautious",
     "Diagnose from self-report alone"
    ],
    "answer": 1,
    "why": "A missing informant doesn't rule out a diagnosis, but it limits how strong your conclusion can be."
   }
  ],
  "flip": [
   {
    "front": "DIVA-5",
    "back": "Diagnostic Interview for ADHD in Adults, based on DSM-5, with childhood and adult examples for each symptom."
   },
   {
    "front": "ACE+",
    "back": "UKAAN's Adult ADHD Clinical Evaluation, which also prompts for co-occurring conditions."
   },
   {
    "front": "Compensation",
    "back": "Alarms, lists, working late or relying on others. It can hide difficulties at a high cost."
   },
   {
    "front": "WFIRS",
    "back": "Weiss Functional Impairment Rating Scale: helps structure questions about impact."
   }
  ],
  "sort": {
   "prompt": "Is this evidence of childhood onset, or of current impairment? Tap a card, then choose.",
   "bins": [
    "Childhood onset",
    "Current impairment"
   ],
   "items": [
    {
     "text": "'Must stop talking in class' on a Year 5 report",
     "bin": 0,
     "why": "A school report from before age 12."
    },
    {
     "text": "Works until 2am to keep up",
     "bin": 1,
     "why": "The cost of coping now."
    },
    {
     "text": "Mum remembers constant lost PE kits",
     "bin": 0,
     "why": "An informant's memory of childhood."
    },
    {
     "text": "Three speeding fines this year",
     "bin": 1,
     "why": "Driving and safety now."
    },
    {
     "text": "Moved to the front of the class to concentrate",
     "bin": 0,
     "why": "A specific childhood memory."
    },
    {
     "text": "Partner manages all the household bills",
     "bin": 1,
     "why": "Impact on home and money, hidden by support."
    }
   ]
  }
 },
 {
  "video": 3,
  "checks": [
   {
    "q": "Why can a high ASRS score be misleading?",
    "options": [
     "It's only for children",
     "High scores are common in anxiety, depression and trauma",
     "It always under-reports"
    ],
    "answer": 1,
    "why": "Self-report scales are not specific to ADHD."
   },
   {
    "q": "What does NICE DG60 say about the QbTest?",
    "options": [
     "It can diagnose ADHD",
     "It supports, not replaces, clinical assessment",
     "It's required in every assessment"
    ],
    "answer": 1,
    "why": "DG60 looked at QbTest in children and young people. It adds information but doesn't diagnose on its own."
   },
   {
    "q": "You suspect someone is exaggerating symptoms. What should you do?",
    "options": [
     "Tell them you don't believe them",
     "Ask for examples, check consistency, and document",
     "Refuse to assess"
    ],
    "answer": 1,
    "why": "Never accuse. Explain you need examples to make a safe decision."
   }
  ],
  "flip": [
   {
    "front": "ASRS v1.1",
    "back": "18-item self-report scale developed with the World Health Organization, with a 6-item screen."
   },
   {
    "front": "CAARS-2",
    "back": "Conners' Adult ADHD Rating Scales: self and observer versions with norms. Commercial."
   },
   {
    "front": "WURS",
    "back": "Wender Utah Rating Scale: looks back at childhood symptoms, and is prone to recall bias."
   },
   {
    "front": "Item level",
    "back": "Which items someone endorses often tells you more than the total score."
   }
  ],
  "sort": {
   "prompt": "Jordan, 22: worth exploring, or reassuring? Tap a card, then choose.",
   "bins": [
    "Worth exploring",
    "Fits ADHD"
   ],
   "items": [
    {
     "text": "Self-rating 70/72, partner rates mild",
     "bin": 0,
     "why": "A large gap between self and informant ratings needs exploring."
    },
    {
     "text": "Four hours' sleep a night in exams",
     "bin": 0,
     "why": "Sleep loss can cause poor concentration on its own."
    },
    {
     "text": "Heavy drinking at weekends",
     "bin": 0,
     "why": "Substance use can mimic or co-occur with ADHD."
    },
    {
     "text": "Asks for a specific stimulant by name",
     "bin": 0,
     "why": "Not proof of anything, but be curious and document."
    },
    {
     "text": "Primary school reports say 'easily distracted, fidgety'",
     "bin": 1,
     "why": "Evidence of childhood onset that supports ADHD."
    },
    {
     "text": "Gives detailed, varied everyday examples",
     "bin": 1,
     "why": "Specific examples support a genuine pattern."
    }
   ]
  }
 },
 {
  "video": 4,
  "checks": [
   {
    "q": "What's the key feature that separates ADHD from most mimics?",
    "options": [
     "Severity",
     "Lifelong, trait-like pattern from childhood",
     "Response to medication"
    ],
    "answer": 1,
    "why": "Most mimics are episodic or start later in life."
   },
   {
    "q": "Someone is in an acute depressive episode. What's reasonable?",
    "options": [
     "Diagnose ADHD now",
     "Treat the episode, then reassess ADHD symptoms",
     "Rule ADHD out permanently"
    ],
    "answer": 1,
    "why": "It's reasonable to stabilise mood first, then look again at the lifelong pattern."
   },
   {
    "q": "Can autism and ADHD be diagnosed together?",
    "options": [
     "No, one excludes the other",
     "Yes, since DSM-5",
     "Only in children"
    ],
    "answer": 1,
    "why": "DSM-5 allows both diagnoses together, and many adults have both."
   }
  ],
  "flip": [
   {
    "front": "Hypomania",
    "back": "Distinct episodes with reduced need for sleep without tiredness, and sometimes grandiosity."
   },
   {
    "front": "Trauma",
    "back": "Hypervigilance and dissociation can look like inattention. Ask when symptoms began."
   },
   {
    "front": "Perimenopause",
    "back": "Can bring new problems with memory and concentration in midlife, and can worsen existing ADHD."
   },
   {
    "front": "AuDHD",
    "back": "A common term for being both autistic and ADHD."
   }
  ],
  "sort": {
   "prompt": "Does this point towards ADHD, or towards something else? Tap a card, then choose.",
   "bins": [
    "Points to ADHD",
    "Points elsewhere"
   ],
   "items": [
    {
     "text": "Difficulties since primary school, in every setting",
     "bin": 0,
     "why": "Lifelong and pervasive: typical of ADHD."
    },
    {
     "text": "Concentration fine between low-mood episodes",
     "bin": 1,
     "why": "Episodic difficulties suggest depression."
    },
    {
     "text": "Started after a car crash, with nightmares",
     "bin": 1,
     "why": "Onset after trauma, with intrusive memories, suggests PTSD."
    },
    {
     "text": "Loud snoring and falls asleep in meetings",
     "bin": 1,
     "why": "Think about sleep apnoea."
    },
    {
     "text": "Lost belongings and late for things since childhood",
     "bin": 0,
     "why": "A stable, trait-like pattern."
    },
    {
     "text": "New forgetfulness at 47 with hot flushes",
     "bin": 1,
     "why": "Think about perimenopause, though check for a lifelong pattern too."
    }
   ]
  }
 },
 {
  "video": 5,
  "checks": [
   {
    "q": "'You did well at school, so you can't have ADHD.' Which pitfall is this?",
    "options": [
     "Over-diagnosis",
     "Under-diagnosis",
     "Neither"
    ],
    "answer": 1,
    "why": "High ability can mask ADHD for years."
   },
   {
    "q": "What does a GP most need in a report before agreeing shared care?",
    "options": [
     "The total ASRS score",
     "Evidence, differentials, baseline health and a clear plan",
     "The patient's preferred medicine"
    ],
    "answer": 1,
    "why": "Shared care needs a defensible diagnosis and baseline information relevant to treatment."
   },
   {
    "q": "ADHD isn't diagnosed. What should you tell the person?",
    "options": [
     "That nothing is wrong",
     "What you found, what may explain it, and next steps",
     "To come back in a year"
    ],
    "answer": 1,
    "why": "Their difficulties are real. Explain what you think is going on and where to get help."
   }
  ],
  "flip": [
   {
    "front": "Shared care",
    "back": "An agreement for the GP to continue prescribing that a specialist started. It relies on a clear specialist report."
   },
   {
    "front": "Presentation",
    "back": "Predominantly inattentive, predominantly hyperactive-impulsive, or combined."
   },
   {
    "front": "Hyperfocus",
    "back": "Intense focus on interesting tasks. Typical of ADHD, so it doesn't rule it out."
   },
   {
    "front": "Uncertain outcome",
    "back": "Say what would help, such as school reports or treating another condition first, and plan a review."
   }
  ],
  "sort": {
   "prompt": "Pitfall: risk of under-diagnosis, or over-diagnosis? Tap a card, then choose.",
   "bins": [
    "Under-diagnosis",
    "Over-diagnosis"
   ],
   "items": [
    {
     "text": "'You can play video games for hours'",
     "bin": 0,
     "why": "Hyperfocus on interesting tasks is typical of ADHD."
    },
    {
     "text": "Diagnosing on current symptoms only",
     "bin": 1,
     "why": "Childhood onset must be established."
    },
    {
     "text": "Expecting a woman to look like a hyperactive boy",
     "bin": 0,
     "why": "Many women have mainly inattentive symptoms."
    },
    {
     "text": "Relying on questionnaires alone",
     "bin": 1,
     "why": "Scales are not a diagnosis."
    },
    {
     "text": "Putting everything down to anxiety",
     "bin": 0,
     "why": "Ask about childhood before ruling ADHD out."
    },
    {
     "text": "Ignoring heavy daily drinking",
     "bin": 1,
     "why": "Substance use can explain or add to the picture."
    }
   ]
  }
 }
];
