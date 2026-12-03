// Interactive activities per lesson (quick questions, flip cards, sort task). Merged by scripts/courses/build.cjs.
module.exports = [
 {
  "video": 1,
  "checks": [
   {
    "q": "Can a nurse independent prescriber legally prescribe lisdexamfetamine?",
    "options": [
     "No, only doctors can",
     "Yes, within their competence",
     "Only on a repeat prescription"
    ],
    "answer": 1,
    "why": "Nurse and pharmacist IPs can prescribe Schedule 2 to 5 controlled drugs within their competence."
   },
   {
    "q": "Which of these cannot prescribe ADHD stimulants as an independent prescriber?",
    "options": [
     "A pharmacist IP",
     "A paramedic IP",
     "A nurse IP"
    ],
    "answer": 1,
    "why": "Paramedics, physiotherapists and podiatrists have a limited CD list that excludes ADHD stimulants."
   },
   {
    "q": "Off-label prescribing by an NMP is…",
    "options": [
     "Never allowed",
     "Allowed when in the patient's best interest, explained and documented",
     "Allowed without telling the patient"
    ],
    "answer": 1,
    "why": "You take on extra responsibility; many organisations need senior agreement too."
   }
  ],
  "flip": [
   {
    "front": "RPS framework",
    "back": "Ten competencies in two domains: the consultation, and prescribing governance."
   },
   {
    "front": "Scope",
    "back": "Written down and authorised by your employer, for the medicines, population and setting."
   },
   {
    "front": "Guanfacine",
    "back": "Licensed for children and young people, not for adults."
   },
   {
    "front": "Remote prescribing",
    "back": "Confirm identity, access records, get reliable HR, BP and weight, and know how you'll act on results."
   }
  ],
  "sort": {
   "prompt": "Kemi: in place before she starts, or can wait? Tap a card, then choose.",
   "bins": [
    "Needed first",
    "Not enough on its own"
   ],
   "items": [
    {
     "text": "A named supervisor for titration",
     "bin": 0,
     "why": "Supervised practice builds competence safely."
    },
    {
     "text": "Her new prescriber qualification",
     "bin": 1,
     "why": "Legal is not the same as competent."
    },
    {
     "text": "Written scope authorised by her employer",
     "bin": 0,
     "why": "Her organisation must authorise this area of practice."
    },
    {
     "text": "A clear route to escalate to a consultant",
     "bin": 0,
     "why": "She needs senior support for complex cases."
    },
    {
     "text": "A busy caseload to learn quickly",
     "bin": 1,
     "why": "Volume doesn't replace knowledge and supervision."
    },
    {
     "text": "A plan for reliable remote BP and heart rate",
     "bin": 0,
     "why": "Essential for controlled drugs prescribed online."
    }
   ]
  }
 },
 {
  "video": 2,
  "checks": [
   {
    "q": "What is first-line medication for a child aged 5+ in NG87?",
    "options": [
     "Lisdexamfetamine",
     "Methylphenidate",
     "Atomoxetine"
    ],
    "answer": 1,
    "why": "Switch to lisdexamfetamine after a 6-week trial at an adequate dose without enough benefit."
   },
   {
    "q": "What should come before medication for a child under 5?",
    "options": [
     "Atomoxetine",
     "A parent training programme",
     "A low dose of methylphenidate"
    ],
    "answer": 1,
    "why": "No medication for under-5s without a second specialist opinion."
   },
   {
    "q": "Why prescribe modified-release methylphenidate by brand?",
    "options": [
     "It's cheaper",
     "Release profiles differ, so products aren't interchangeable",
     "It's a legal requirement for all medicines"
    ],
    "answer": 1,
    "why": "Avoid switching brands without review."
   }
  ],
  "flip": [
   {
    "front": "Atomoxetine",
    "back": "Non-stimulant; takes several weeks for full effect; not a controlled drug."
   },
   {
    "front": "Guanfacine",
    "back": "Alpha-2A agonist; stop gradually because of rebound high blood pressure."
   },
   {
    "front": "Lisdexamfetamine",
    "back": "A prodrug, which may lower misuse potential."
   },
   {
    "front": "Tertiary advice",
    "back": "Needed for medicines outside the NG87 list, such as clonidine or modafinil."
   }
  ],
  "sort": {
   "prompt": "Stimulant or non-stimulant? Tap a card, then choose.",
   "bins": [
    "Stimulant",
    "Non-stimulant"
   ],
   "items": [
    {
     "text": "Methylphenidate",
     "bin": 0,
     "why": "Schedule 2 controlled drug."
    },
    {
     "text": "Atomoxetine",
     "bin": 1,
     "why": "Noradrenaline reuptake inhibitor."
    },
    {
     "text": "Lisdexamfetamine",
     "bin": 0,
     "why": "Schedule 2 controlled drug."
    },
    {
     "text": "Guanfacine",
     "bin": 1,
     "why": "Alpha-2A agonist."
    },
    {
     "text": "Dexamfetamine",
     "bin": 0,
     "why": "Schedule 2 controlled drug."
    },
    {
     "text": "Works within days, so doses can be judged quickly",
     "bin": 0,
     "why": "Stimulant effects are fast."
    }
   ]
  }
 },
 {
  "video": 3,
  "checks": [
   {
    "q": "Does NICE recommend a routine ECG before starting ADHD medicine?",
    "options": [
     "Yes, for everyone",
     "No, only if there's a clinical indication",
     "Only for adults"
    ],
    "answer": 1,
    "why": "Consider an ECG or cardiology advice when there are red flags."
   },
   {
    "q": "How often should you be in contact during titration?",
    "options": [
     "Monthly",
     "Weekly",
     "Every 3 months"
    ],
    "answer": 1,
    "why": "Weekly contact, with reliable heart rate and BP readings."
   },
   {
    "q": "Which needs a cardiology opinion before starting?",
    "options": [
     "Mild anxiety",
     "Fainting on exertion",
     "Reduced appetite"
    ],
    "answer": 1,
    "why": "Fainting on exertion or in response to fright or noise is a red flag."
   }
  ],
  "flip": [
   {
    "front": "Start low, go slow",
    "back": "Use BNF and product information starting doses."
   },
   {
    "front": "Stop increasing when…",
    "back": "Symptoms are controlled, side effects are a problem, or the maximum licensed dose is reached."
   },
   {
    "front": "Stimulant side effects",
    "back": "Reduced appetite, poor sleep, headache, raised HR and BP, anxiety, rebound, tics."
   },
   {
    "front": "Atomoxetine",
    "back": "Monitor for suicidal thoughts; rare liver injury."
   }
  ],
  "sort": {
   "prompt": "Dan, 34: a concern to act on, or reassuring? Tap a card, then choose.",
   "bins": [
    "Act on it",
    "Reassuring"
   ],
   "items": [
    {
     "text": "Resting heart rate 104, up from 76",
     "bin": 0,
     "why": "A clear rise; check caffeine and repeat, consider the dose."
    },
    {
     "text": "Focus at work “transformed”",
     "bin": 1,
     "why": "Good benefit, which is why it's worth finding a tolerable dose."
    },
    {
     "text": "Sleeping five hours a night",
     "bin": 0,
     "why": "Ask about dose timing and caffeine."
    },
    {
     "text": "Lost 3 kg in three weeks",
     "bin": 0,
     "why": "Review appetite and eating around doses."
    },
    {
     "text": "Using the same rating scale as baseline",
     "bin": 1,
     "why": "Good practice for judging benefit."
    },
    {
     "text": "BP 138/88, up from 124/80",
     "bin": 0,
     "why": "Recheck reliably and consider the dose."
    }
   ]
  }
 },
 {
  "video": 4,
  "checks": [
   {
    "q": "How often should an adult's heart rate and BP be checked on a stable dose?",
    "options": [
     "Every month",
     "Every 6 months, and around every dose change",
     "Once a year only"
    ],
    "answer": 1,
    "why": "Plus a specialist review at least once a year."
   },
   {
    "q": "New psychotic symptoms develop on a stimulant. What do you do?",
    "options": [
     "Reduce the dose and wait",
     "Stop and arrange an urgent psychiatric assessment",
     "Add an antipsychotic"
    ],
    "answer": 1,
    "why": "Stop the medicine and arrange urgent review."
   },
   {
    "q": "A person takes lisdexamfetamine as prescribed and is not impaired. Can they drive?",
    "options": [
     "Never",
     "Yes, there is a medical defence; carry evidence of the prescription",
     "Only with DVLA permission each time"
    ],
    "answer": 1,
    "why": "Tell the DVLA if their condition or medicine affects their driving."
   }
  ],
  "flip": [
   {
    "front": "Height (children)",
    "back": "Every 6 months on a growth chart."
   },
   {
    "front": "Weight, age 10 and under",
    "back": "Every 3 months."
   },
   {
    "front": "MAOIs",
    "back": "No stimulants with, or within 14 days of, MAOIs."
   },
   {
    "front": "Atomoxetine interactions",
    "back": "Levels rise with strong CYP2D6 inhibitors such as fluoxetine and paroxetine."
   }
  ],
  "sort": {
   "prompt": "Ethan, 14: something to try first, or a reason to refer? Tap a card, then choose.",
   "bins": [
    "Try first",
    "Reason to refer"
   ],
   "items": [
    {
     "text": "Breakfast before the morning dose",
     "bin": 0,
     "why": "Eat when appetite is better."
    },
    {
     "text": "A calorie-dense later evening meal",
     "bin": 0,
     "why": "Helps when appetite returns."
    },
    {
     "text": "Growth significantly affected despite changes",
     "bin": 1,
     "why": "Refer if growth is significantly affected."
    },
    {
     "text": "Review dose timing",
     "bin": 0,
     "why": "A simple first step."
    },
    {
     "text": "Discuss a dose reduction or planned break",
     "bin": 0,
     "why": "Weigh this with Ethan, given the benefit at school."
    },
    {
     "text": "Sustained resting heart rate over 120",
     "bin": 1,
     "why": "Reduce the dose and refer."
    }
   ]
  }
 },
 {
  "video": 5,
  "checks": [
   {
    "q": "How long is a Schedule 2 prescription valid?",
    "options": [
     "7 days",
     "28 days",
     "6 months"
    ],
    "answer": 1,
    "why": "28 days from the date on the prescription."
   },
   {
    "q": "How must the total quantity be written?",
    "options": [
     "In figures only",
     "In words and figures",
     "In words only"
    ],
    "answer": 1,
    "why": "Both words and figures, for the total quantity or dose units."
   },
   {
    "q": "Who is responsible for prescribing before a GP accepts shared care?",
    "options": [
     "The GP",
     "The specialist",
     "The pharmacist"
    ],
    "answer": 1,
    "why": "The specialist keeps responsibility until the agreement is accepted."
   }
  ],
  "flip": [
   {
    "front": "30 days",
    "back": "Good practice maximum supply, unless there's a clear documented reason."
   },
   {
    "front": "Repeat dispensing",
    "back": "Not allowed for Schedule 2 controlled drugs."
   },
   {
    "front": "CD Accountable Officer",
    "back": "Who you report misuse or diversion concerns to in your organisation."
   },
   {
    "front": "Plan ahead",
    "back": "Never start a medicine you can't safely continue if shared care is declined."
   }
  ],
  "sort": {
   "prompt": "Safe system or a red flag? Tap a card, then choose.",
   "bins": [
    "Safe system",
    "Red flag"
   ],
   "items": [
    {
     "text": "A recall system for 6-monthly checks",
     "bin": 0,
     "why": "So monitoring isn't missed."
    },
    {
     "text": "Repeated “lost” prescriptions",
     "bin": 1,
     "why": "A possible sign of misuse or diversion."
    },
    {
     "text": "Auditing BP recorded at every dose change",
     "bin": 0,
     "why": "A useful prescribing audit."
    },
    {
     "text": "Requests for immediate-release products only",
     "bin": 1,
     "why": "Watch for patterns that suggest misuse."
    },
    {
     "text": "Telling patients what happens if shared care is declined",
     "bin": 0,
     "why": "Plan before starting."
    },
    {
     "text": "Rising doses without clear benefit",
     "bin": 1,
     "why": "Review the reason and the plan."
    }
   ]
  }
 }
];
