// Interactive activities per lesson (quick questions, flip cards, sort task). Merged by scripts/courses/build.cjs.
module.exports = [
 {
  "video": 1,
  "checks": [
   {
    "q": "When studies actively look for autism in the population, what is the male to female ratio closer to?",
    "options": [
     "10 to 1",
     "4 to 1",
     "3 to 1"
    ],
    "answer": 2,
    "why": "Loomes, Hull and Mandy (2017) found a ratio closer to 3 to 1, lower than the 4 to 1 seen in clinics."
   },
   {
    "q": "Are the diagnostic criteria different for women?",
    "options": [
     "Yes, there are female criteria",
     "No, the criteria are the same for everyone",
     "Only in ICD-11"
    ],
    "answer": 1,
    "why": "What differs is how differences show, are hidden and are interpreted."
   },
   {
    "q": "Why might a girl's intense interest be missed?",
    "options": [
     "Girls don't have intense interests",
     "The topic, like horses or books, doesn't look unusual",
     "Interests aren't part of the criteria"
    ],
    "answer": 1,
    "why": "The intensity and quality can be autistic even when the topic seems typical."
   }
  ],
  "flip": [
   {
    "front": "Loomes et al 2017",
    "back": "Meta-analysis suggesting a true male to female ratio closer to 3 to 1."
   },
   {
    "front": "Internalised",
    "back": "Difficulties shown as anxiety, low mood or withdrawal rather than disruptive behaviour."
   },
   {
    "front": "Overshadowing",
    "back": "Anxiety, depression or eating disorders diagnosed instead of, rather than as well as, autism."
   },
   {
    "front": "Not just women",
    "back": "These patterns are also seen in many boys and men, and in non-binary and trans people."
   }
  ],
  "sort": {
   "prompt": "Chloe, 12: a possible sign of autism, or reassuring? Tap a card, then choose.",
   "bins": [
    "Possible sign",
    "Not a concern on its own"
   ],
   "items": [
    {
     "text": "Copies one friend closely",
     "bin": 0,
     "why": "Following a more confident friend is a common pattern."
    },
    {
     "text": "Knows everything about horses",
     "bin": 0,
     "why": "An intense interest, autistic in quality even if the topic is common."
    },
    {
     "text": "Stomach aches every school morning",
     "bin": 0,
     "why": "Can be a sign of school distress and anxiety."
    },
    {
     "text": "'A lovely quiet girl, no concerns'",
     "bin": 1,
     "why": "Doesn't rule anything in or out: quiet girls are often missed."
    },
    {
     "text": "Hours alone in her room after school",
     "bin": 0,
     "why": "Recovery after masking all day."
    },
    {
     "text": "Good marks in Year 6 SATs",
     "bin": 1,
     "why": "Academic ability says little about autism."
    }
   ]
  }
 },
 {
  "video": 2,
  "checks": [
   {
    "q": "Scripting conversations is which type of camouflaging?",
    "options": [
     "Masking",
     "Compensation",
     "Assimilation"
    ],
    "answer": 1,
    "why": "Compensation is using learned strategies to make up for social differences."
   },
   {
    "q": "Where does camouflaging often work best?",
    "options": [
     "A busy classroom",
     "A short one-to-one appointment with a warm clinician",
     "At home"
    ],
    "answer": 1,
    "why": "Structured, predictable settings make camouflaging easier, so observation can miss autism."
   },
   {
    "q": "What is the CAT-Q?",
    "options": [
     "A diagnostic tool",
     "A questionnaire that measures camouflaging",
     "An observation schedule"
    ],
    "answer": 1,
    "why": "The Camouflaging Autistic Traits Questionnaire measures camouflaging but doesn't diagnose."
   }
  ],
  "flip": [
   {
    "front": "Masking",
    "back": "Hiding autistic traits, such as suppressing stims or forcing eye contact."
   },
   {
    "front": "Compensation",
    "back": "Learned strategies, like scripts or studying TV to learn social rules."
   },
   {
    "front": "Assimilation",
    "back": "Blending in: following a group, taking on a friend's personality, performing a character."
   },
   {
    "front": "Burnout",
    "back": "Exhaustion and loss of skills after long periods of masking and overload."
   }
  ],
  "sort": {
   "prompt": "Masking, compensation, or assimilation? Sort into two groups. Tap a card, then choose.",
   "bins": [
    "Masking (hiding traits)",
    "Compensating or blending in"
   ],
   "items": [
    {
     "text": "Sitting on her hands to stop flapping",
     "bin": 0,
     "why": "Suppressing a stim is masking."
    },
    {
     "text": "Keeps notes on colleagues' pets and children",
     "bin": 1,
     "why": "A learned strategy: compensation."
    },
    {
     "text": "Forcing eye contact even though it hurts",
     "bin": 0,
     "why": "Hiding a difference is masking."
    },
    {
     "text": "Learned small talk from YouTube",
     "bin": 1,
     "why": "Compensation."
    },
    {
     "text": "Takes on the personality of whoever she's with",
     "bin": 1,
     "why": "Assimilation: blending in."
    },
    {
     "text": "Hides how much she loves her special interest",
     "bin": 0,
     "why": "Hiding an interest is masking."
    }
   ]
  }
 },
 {
  "video": 3,
  "checks": [
   {
    "q": "When are many autistic girls first noticed?",
    "options": [
     "At nursery",
     "In secondary school, as social demands rise",
     "Never"
    ],
    "answer": 1,
    "why": "Friendships become more complex and unspoken, and difficulties surface as anxiety or school distress."
   },
   {
    "q": "Why might perimenopause lead a woman to seek assessment?",
    "options": [
     "It causes autism",
     "Hormonal change can make traits harder to manage as coping runs out",
     "It's a routine check"
    ],
    "answer": 1,
    "why": "Many women seek assessment for the first time at this stage."
   },
   {
    "q": "Restrictive eating in an autistic teenager is always about body image.",
    "options": [
     "True",
     "False: it may be sensory, routine or predictability",
     "Only in boys"
    ],
    "answer": 1,
    "why": "Ask about early feeding and sensory differences. ARFID is also common."
   }
  ],
  "flip": [
   {
    "front": "Directing play",
    "back": "Organising and directing games rather than sharing them is a common pattern in autistic girls."
   },
   {
    "front": "Perinatal",
    "back": "Pregnancy and early parenthood bring sensory overload and new social demands. Services should be alert."
   },
   {
    "front": "Work struggles",
    "back": "Often from social and sensory demands rather than the work itself."
   },
   {
    "front": "A child's diagnosis",
    "back": "A common route to diagnosis for mothers: 'that's just like me'."
   }
  ],
  "sort": {
   "prompt": "Which life stage is each sign most typical of? Tap a card, then choose.",
   "bins": [
    "Childhood or adolescence",
    "Adulthood"
   ],
   "items": [
    {
     "text": "Follows one confident friend everywhere",
     "bin": 0,
     "why": "Common in childhood."
    },
    {
     "text": "Recognises herself in her child's diagnosis",
     "bin": 1,
     "why": "A common route to diagnosis in adulthood."
    },
    {
     "text": "School distress and stomach aches",
     "bin": 0,
     "why": "Often seen in adolescence."
    },
    {
     "text": "Coping strategies run out at perimenopause",
     "bin": 1,
     "why": "Midlife."
    },
    {
     "text": "Friendship breakdowns and online bullying",
     "bin": 0,
     "why": "Common in secondary school."
    },
    {
     "text": "Several earlier diagnoses that didn't help",
     "bin": 1,
     "why": "A common adult history."
    }
   ]
  }
 },
 {
  "video": 4,
  "checks": [
   {
    "q": "Which question best explores camouflaging?",
    "options": [
     "Do you make eye contact?",
     "How do you feel after a day at work, and what do you need to recover?",
     "Do you have friends?"
    ],
    "answer": 1,
    "why": "Ask about effort and cost, not just behaviour."
   },
   {
    "q": "Does adapting the assessment lower the threshold for diagnosis?",
    "options": [
     "Yes",
     "No: the criteria stay the same",
     "Only for women"
    ],
    "answer": 1,
    "why": "Adjustments help you gather evidence. The criteria don't change."
   },
   {
    "q": "Fatima's ADOS-2 is below the cut-off. What does that mean?",
    "options": [
     "She isn't autistic",
     "It's one piece of evidence to weigh with the history",
     "Repeat it"
    ],
    "answer": 1,
    "why": "Below-threshold scores don't rule autism out, especially when camouflaging is likely."
   }
  ],
  "flip": [
   {
    "front": "Too perfect",
    "back": "Well-rehearsed social responses can be a subtle sign of camouflaging."
   },
   {
    "front": "Unstructured parts",
    "back": "Watch how she manages the less predictable parts of an observation."
   },
   {
    "front": "Relief and grief",
    "back": "Common feelings after a late diagnosis. Give time for both."
   },
   {
    "front": "Autistic-led support",
    "back": "Signpost to support and community run by autistic people."
   }
  ],
  "sort": {
   "prompt": "A helpful adjustment, or a risk of missing autism? Tap a card, then choose.",
   "bins": [
    "Helpful",
    "Risk of missing autism"
   ],
   "items": [
    {
     "text": "Asking how she learned social skills",
     "bin": 0,
     "why": "Reveals compensation strategies."
    },
    {
     "text": "Basing the outcome on the ADOS-2 score",
     "bin": 1,
     "why": "Below-threshold scores don't rule autism out."
    },
    {
     "text": "Observing across two sessions",
     "bin": 0,
     "why": "Camouflaging is harder to keep up over time."
    },
    {
     "text": "Asking parents only 'was she a happy child?'",
     "bin": 1,
     "why": "Ask specific questions about play, change and sensory issues."
    },
    {
     "text": "Asking a partner about the effort behind daily life",
     "bin": 0,
     "why": "Partners often see the cost."
    },
    {
     "text": "Ruling out autism because of a low AQ score",
     "bin": 1,
     "why": "Some women score low because they answer as they behave in public."
    }
   ]
  }
 }
];
