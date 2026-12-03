# News: how posts are found, drafted and approved

The site has a News section at `/news/` (listing) and `/news/<id>/` (one page per post).
Posts live in `site/news.json`. Only posts with `"status": "published"` are built and shown;
anything else (for example `"draft"`) is left out of the website and out of the public `news.json`.

## 1. Finding stories (automatic)

`.github/workflows/news-watch.yml` runs every 3 hours. It runs `scripts/news/watch.cjs`, which reads
UK feeds (GOV.UK searches, NHS England, BBC News, The Guardian, ADHD UK, and Google News UK searches that
pick up NICE, charities, dyslexia, dyspraxia, Tourette and inspiring stories), keeps stories about all
neurodivergence, SEND and related medication, and saves them to `news/inbox.json`
on the **news-inbox** branch. It never writes posts.

Read the inbox from any session with:

```
gh api repos/ituaima-pixel/nd-resources/contents/news/inbox.json?ref=news-inbox --jq .content | base64 -d
```

Each item has `title`, `link`, `source`, `published`, `summary`, `score` (higher = more likely useful)
and `alsoIn` (other feeds that carried the same story).

## 2. Drafting posts (scheduled Claude task, a few times a day)

The News section covers **all neurodivergence**, not only autism and ADHD: dyslexia, dyspraxia (DCD),
dyscalculia, dysgraphia, Tourette syndrome and tics, developmental language disorder (DLD), and related
conditions. Aim for a good mix across conditions over time.

Two kinds of post (Elina, 1 Dec 2026):

1. **Inspiring stories** (category `stories`): neurodivergent people, including people diagnosed later in
   life, doing great things or sharing their experience: achievements in sport, arts, science, business or
   community; people who founded something helpful; schools or employers doing neuro-inclusion well.
   Choose stories that are hopeful and respectful, about the person in their own words where possible,
   never "despite their condition" framing, never pity or "cure" stories, and only stories the person chose
   to share publicly (for example their own interview, or a reputable outlet with their consent).
   Use the original interview or article as the source. Prefer UK stories, but a major international one is fine.
2. **News that matters** to UK neurodivergent people, families or professionals: NHS services, waiting lists
   and assessments, Right to Choose, medication supply, NICE guidance, government policy and reviews, SEND
   and EHCPs, benefits and work, and significant UK-relevant research.

Try to include at least one inspiring story most days when a good one exists. Skip opinion pieces, gossip,
single local stories with no wider lesson, and anything already covered in `site/news.json`.
Usually 0 to 3 posts a run is right; no post is better than a thin one.

Rules for every post:

- **Go to the original source** (GOV.UK, NHS England, NICE, the charity, the journal), not only the
  newspaper. Every number, date and quote must be checked against a source that is linked at the end.
- **Our own words.** Summarise; never copy paragraphs. Short quotes (a few words, in quotation marks) only.
- **Plain UK English**, short sentences, no em dashes, calm tone, no sensational headlines.
  Neuro-affirming language (for example "autistic people"; avoid "suffers from").
- Say clearly what is **proposed** versus what has **actually changed**, and say "Nothing changes for you yet" when that is true.
- News posts include "What it means for you" (families, and professionals where relevant) and "What happens next".
- Inspiring stories use sections like "Who they are", "What they did", "In their words" (short quote only) and
  "Why it matters", with a calm, warm tone. Name the person only as the original story does.
- Never name individual clinicians, assessors or DPPs. No medical advice.
- Link to our own guides in `related` (ids from `site/guides.json`) where they genuinely help.

Post format in `site/news.json` (newest can go anywhere; the site sorts by date):

```json
{
  "id": "short-url-slug",
  "status": "draft",
  "date": "YYYY-MM-DD",            // the day the post goes live (set when publishing)
  "updated": "YYYY-MM-DD",         // optional, when a post is updated later
  "category": "stories",           // stories | nhs | policy | research | education | work | community
  "audience": ["families", "professionals"],
  "title": "Plain headline, under about 70 characters",
  "metaTitle": "optional shorter title for Google",
  "summary": "One or two sentences, under 160 characters (used on cards and in Google)",
  "lede": "A short opening paragraph",
  "points": ["At a glance bullet", "..."],
  "sections": [ { "id": "what-happened", "heading": "What happened", "html": "<p>...</p>" } ],
  "sources": [ { "title": "Publisher. Title", "url": "https://..." } ],
  "related": ["guide-id"]
}
```

## 3. Approval (one daily digest, "approve all")

Since 3 Dec 2026 Elina gets **one digest a day** instead of a message per run:

- The 8:35 AM and 1:35 PM runs draft quietly: they add posts to the one open news pull request
  on the news thread's branch, and do not message her.
- The 6:35 PM run drafts too, then posts the digest: every post waiting in the open news pull request
  (numbered, headline, one line on why it matters, phone screenshot), the social post drafts for anything
  that went live since the last digest (see `scripts/social/README.md`), and a short list of any other
  open pull requests waiting for her.
- Elina replies **"approve all"** (merge every waiting post), **"approve 1 and 3"**, or **"approve all except 2"**.
  Before merging, posts she left out are moved off the branch (kept for the next digest unless she says drop them).
- If nothing is waiting and nothing went live, the 6:35 PM run sends nothing.

Drafts are committed with `"status": "published"` on the thread branch, in a pull request. Nothing
reaches the live site until she approves and the pull request is merged (the merge deploys automatically).
Build and check locally with `node scripts/build_pages.cjs` before updating the pull request.
