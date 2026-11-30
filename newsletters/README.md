# Newsletter issues

Two issues a month (1st and 15th). Each issue is one file, `YYYY-MM-DD.json`, with two editions:
`family` (Brevo list "ND Resources newsletter: Families and everyday life") and `pro` ("... Professionals").

- Push an issue file to any branch except `main`: the Newsletter workflow creates or updates the Brevo
  campaign drafts and emails a test copy to hello@ (forwarded to Elina). Nothing goes to subscribers.
- Send only after Elina approves: Actions > Newsletter > Run workflow, action `send`, issue date,
  optional `send_at` (ISO time). Or `node scripts/newsletter/newsletter.cjs send <date> [when]`.
- Preview locally: `node scripts/newsletter/newsletter.cjs preview newsletters/<date>.json out/`.

Item text may use `<strong>`, `<em>` and `[link text](/path/)`. Images: guide share cards at
`/images/share/<section>-<id>.jpg`. Never name individual clinicians or assessors in an issue.
