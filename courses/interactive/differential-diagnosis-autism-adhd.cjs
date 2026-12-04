// Interactive activities per lesson (quick questions, flip cards, sort task). Merged by scripts/courses/build.cjs.
module.exports = [
 {
  "video": 1,
  "checks": [
   {
    "q": "What does the 'as well as' question ask?",
    "options": [
     "Could another condition explain everything better?",
     "What other conditions are present alongside?",
     "Is the person masking?"
    ],
    "answer": 1,
    "why": "'Instead of' is about misdiagnosis; 'as well as' is about co-occurring conditions."
   },
   {
    "q": "Someone has a confirmed anxiety disorder. Does that rule out autism?",
    "options": [
     "Yes",
     "No: co-occurrence is the rule",
     "Only in adults"
    ],
    "answer": 1,
    "why": "Most autistic people have at least one other condition, often anxiety."
   },
   {
    "q": "'That's just his ADHD.' What is this an example of?",
    "options": [
     "Diagnostic overshadowing",
     "Masking",
     "Pervasiveness"
    ],
    "answer": 0,
    "why": "One known condition is used to explain everything, and other needs are missed."
   }
  ],
  "flip": [
   {
    "front": "Timeline",
    "back": "Neurodevelopmental conditions start early and are trait-like. Many mental health conditions come and go."
   },
   {
    "front": "Function",
    "back": "Why the person does it. The same behaviour can have very different reasons."
   },
   {
    "front": "Response to change",
    "back": "Did things improve with a new school, stable care, treatment, or stopping a substance?"
   },
   {
    "front": "Overshadowing",
    "back": "Putting everything down to one known condition, and missing something treatable."
   }
  ],
  "sort": {
   "prompt": "Which of the five steps does each question belong to? Tap a card, then choose.",
   "bins": [
    "Timeline or pervasiveness",
    "Function, quality or change"
   ],
   "items": [
    {
     "text": "When did the difficulties first start?",
     "bin": 0,
     "why": "Timeline."
    },
    {
     "text": "Does this happen at home and at school?",
     "bin": 0,
     "why": "Pervasiveness."
    },
    {
     "text": "Why does she leave the busy room?",
     "bin": 1,
     "why": "Function: the reason behind the behaviour."
    },
    {
     "text": "What exactly does he talk about, and how?",
     "bin": 1,
     "why": "Quality of difference."
    },
    {
     "text": "Did CBT for anxiety change anything?",
     "bin": 1,
     "why": "Response to change."
    },
    {
     "text": "Was it there before secondary school?",
     "bin": 0,
     "why": "Timeline."
    }
   ]
  }
 },
 {
  "video": 2,
  "checks": [
   {
    "q": "Can autism and ADHD be diagnosed together?",
    "options": [
     "No",
     "Yes, since DSM-5 (2013)",
     "Only with a specialist team"
    ],
    "answer": 1,
    "why": "DSM-5 removed the rule that autism excluded ADHD."
   },
   {
    "q": "A child interrupts and talks over others but knows the social rules. Which fits better?",
    "options": [
     "More typical of autism",
     "More typical of ADHD",
     "Neither"
    ],
    "answer": 1,
    "why": "In ADHD, people understand the rules but struggle to apply them in the moment."
   },
   {
    "q": "Why might autistic traits become clearer after starting ADHD medication?",
    "options": [
     "Medication causes autism",
     "Hyperactivity no longer hides them",
     "They don't"
    ],
    "answer": 1,
    "why": "Obvious hyperactivity can hide autism; treatment can reveal it."
   }
  ],
  "flip": [
   {
    "front": "AuDHD",
    "back": "A common term for being both autistic and ADHD."
   },
   {
    "front": "Tug of war",
    "back": "Wanting routine but craving novelty; needing quiet but seeking stimulation."
   },
   {
    "front": "Interests",
    "back": "Autism: intense and long-lasting. ADHD: intense but often short-lived."
   },
   {
    "front": "Routines",
    "back": "Autism: sameness is comforting. ADHD: seeks novelty, though routines can help."
   }
  ],
  "sort": {
   "prompt": "More typical of autism, or of ADHD? Tap a card, then choose.",
   "bins": [
    "More typical of autism",
    "More typical of ADHD"
   ],
   "items": [
    {
     "text": "Literal understanding of what people say",
     "bin": 0,
     "why": "Literal language is more typical of autism."
    },
    {
     "text": "Forgets what was just said mid-conversation",
     "bin": 1,
     "why": "Attention drifting is more typical of ADHD."
    },
    {
     "text": "Distressed when the timetable changes",
     "bin": 0,
     "why": "A preference for sameness."
    },
    {
     "text": "A new hobby every few weeks",
     "bin": 1,
     "why": "Novelty-seeking, short-lived interests."
    },
    {
     "text": "Prefers one close friend to a group",
     "bin": 0,
     "why": "Often prefers fewer, deeper connections."
    },
    {
     "text": "Blurts out answers before the question ends",
     "bin": 1,
     "why": "Impulsivity."
    }
   ]
  }
 },
 {
  "video": 3,
  "checks": [
   {
    "q": "What is the Coventry Grid?",
    "options": [
     "A scoring tool that gives a diagnosis",
     "A free tool to organise thinking about autism and attachment",
     "A questionnaire for parents"
    ],
    "answer": 1,
    "why": "It sets out differences between autism and attachment difficulties. It isn't a scoring tool."
   },
   {
    "q": "Which is more suggestive of attachment difficulties?",
    "options": [
     "Core differences persist with good care",
     "Difficulties ease with stable, attuned care",
     "Interest in train timetables"
    ],
    "answer": 1,
    "why": "Attachment-related difficulties often reduce over time with stable care."
   },
   {
    "q": "How common is reactive attachment disorder?",
    "options": [
     "Common in adopted children",
     "Rare",
     "As common as autism"
    ],
    "answer": 1,
    "why": "RAD is rare; be cautious about the diagnosis."
   }
  ],
  "flip": [
   {
    "front": "Coventry Grid",
    "back": "Moran (2010). Sets out differences between autism and attachment difficulties. Free and widely used."
   },
   {
    "front": "NICE NG26",
    "back": "NICE guideline on children's attachment."
   },
   {
    "front": "FASD",
    "back": "Foetal alcohol spectrum disorder. Under-recognised in the UK, especially in care-experienced children."
   },
   {
    "front": "How much of each?",
    "back": "A child can be autistic and have experienced trauma. The question isn't always 'which?'."
   }
  ],
  "sort": {
   "prompt": "Jayden, 7: more suggestive of autism, or of attachment difficulties? Tap a card, then choose.",
   "bins": [
    "More like autism",
    "More like attachment"
   ],
   "items": [
    {
     "text": "Hugs strangers",
     "bin": 1,
     "why": "Indiscriminate friendliness is more suggestive of attachment difficulties."
    },
    {
     "text": "Loves sharing his Lego with his mum",
     "bin": 1,
     "why": "Interests linked to a relationship and shared enjoyment."
    },
    {
     "text": "Relationships much better after two years of stable care",
     "bin": 1,
     "why": "Improvement with stable care points towards attachment."
    },
    {
     "text": "Lines up toys and is distressed if moved, even with mum",
     "bin": 0,
     "why": "Distress about change in itself, regardless of who is there."
    },
    {
     "text": "Little interest in what other children think",
     "bin": 0,
     "why": "More suggestive of autism."
    },
    {
     "text": "Deep interest in bus timetables, enjoyed alone",
     "bin": 0,
     "why": "Interest in systems, for its own sake."
    }
   ]
  }
 },
 {
  "video": 4,
  "checks": [
   {
    "q": "A child is chatty at home but silent at school. What fits best?",
    "options": [
     "Autism",
     "Selective mutism",
     "DLD"
    ],
    "answer": 1,
    "why": "Rich, reciprocal communication at home with silence elsewhere suggests selective mutism, though autism can co-occur."
   },
   {
    "q": "Which feature points to OCD rather than an autistic routine?",
    "options": [
     "It's enjoyable",
     "It's driven by fear of something bad happening",
     "It's been there since toddlerhood"
    ],
    "answer": 1,
    "why": "OCD rituals are unwanted and aim to prevent a feared outcome."
   },
   {
    "q": "How should social communication be judged in someone with an intellectual disability?",
    "options": [
     "Against their age",
     "Against their developmental level",
     "It can't be judged"
    ],
    "answer": 1,
    "why": "Autism is diagnosed when differences are greater than expected for overall development."
   }
  ],
  "flip": [
   {
    "front": "DLD",
    "back": "Developmental language disorder. Around 2 in every 30 children. Always get an SLT assessment."
   },
   {
    "front": "Selective mutism",
    "back": "An anxiety condition: speaks freely in some settings but not others."
   },
   {
    "front": "Insight in OCD",
    "back": "Often seen as excessive, though not always, especially in children."
   },
   {
    "front": "Social anxiety",
    "back": "Understands social rules and fears judgement. Fluent with familiar people."
   }
  ],
  "sort": {
   "prompt": "OCD, or autistic routine? Tap a card, then choose.",
   "bins": [
    "More like OCD",
    "More like autistic routine"
   ],
   "items": [
    {
     "text": "'I have to, or something bad will happen'",
     "bin": 0,
     "why": "Driven by a feared outcome."
    },
    {
     "text": "Same route to school, calm and content",
     "bin": 1,
     "why": "Comforting and predictable."
    },
    {
     "text": "Started suddenly at 13",
     "bin": 0,
     "why": "A clear onset is more typical of OCD."
    },
    {
     "text": "Collecting facts about trains for fun",
     "bin": 1,
     "why": "An enjoyable interest."
    },
    {
     "text": "Hates the rituals and wishes they'd stop",
     "bin": 0,
     "why": "Unwanted, ego-dystonic."
    },
    {
     "text": "Distressed only when the routine is interrupted",
     "bin": 1,
     "why": "Typical of autistic routines."
    }
   ]
  }
 },
 {
  "video": 5,
  "checks": [
   {
    "q": "Which clue points towards autism rather than EUPD?",
    "options": [
     "Fear of abandonment",
     "Lifelong social communication differences from childhood",
     "Self-harm"
    ],
    "answer": 1,
    "why": "Autistic differences start before adolescence; self-harm can occur in both."
   },
   {
    "q": "An autistic man talks constantly about one topic. Is it a delusion?",
    "options": [
     "Yes",
     "Check whether the belief is fixed and false, and when it started",
     "Only if he's over 30"
    ],
    "answer": 1,
    "why": "Intense interests can be mistaken for delusions."
   },
   {
    "q": "You think a previous diagnosis doesn't fit. What should you do?",
    "options": [
     "Remove it from the record",
     "Explain kindly and recommend a review by the team responsible",
     "Say the previous clinician was wrong"
    ],
    "answer": 1,
    "why": "Respect the person's understanding of themselves, and avoid blaming colleagues."
   }
  ],
  "flip": [
   {
    "front": "Leedham et al 2020",
    "back": "Study of women diagnosed autistic in mid to late adulthood, many with earlier diagnoses that didn't fit."
   },
   {
    "front": "Negative symptoms",
    "back": "Withdrawal, flat affect, reduced speech. In psychosis, usually a change from before."
   },
   {
    "front": "ARFID",
    "back": "Avoidant restrictive food intake disorder. Common in autistic people."
   },
   {
    "front": "Hearing and vision",
    "back": "Always consider sensory loss, at any age."
   }
  ],
  "sort": {
   "prompt": "Hannah, 31: more suggestive of autism, or of EUPD alone? Tap a card, then choose.",
   "bins": [
    "Points to autism",
    "Could be EUPD alone"
   ],
   "items": [
    {
     "text": "Always lined things up as a child",
     "bin": 0,
     "why": "Early repetitive behaviour, from childhood."
    },
    {
     "text": "'Studies people' to learn how to behave",
     "bin": 0,
     "why": "Masking and learned social rules."
    },
    {
     "text": "Supermarkets too overwhelming",
     "bin": 0,
     "why": "Sensory overload."
    },
    {
     "text": "Intense fear of being abandoned",
     "bin": 1,
     "why": "More typical of EUPD."
    },
    {
     "text": "Self-harm in her late teens",
     "bin": 1,
     "why": "Can occur in both, so it doesn't decide on its own."
    },
    {
     "text": "No lasting close friendships, ever",
     "bin": 0,
     "why": "Lifelong social communication differences."
    }
   ]
  }
 }
];
