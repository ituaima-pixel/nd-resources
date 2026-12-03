# Social post drafts (Facebook and Instagram)

Every new guide and news post gets ready-made Facebook and Instagram drafts. Nothing is posted
automatically: Elina posts them herself (or approves them in the daily digest first).

Made by the daily digest run of the "ND Resources news drafts" scheduled task (6:35 PM UK), for every guide
or news post that went live on main since the last digest:

1. Pictures: `node scripts/social/make_images.cjs <out> <guide-id | news/<id>> ...` makes a 1080x1350
   (feed, 4:5) and a 1080x1080 (square) PNG per item.
2. Captions, written fresh each time, saved next to the pictures in `captions.md`:
   - **Facebook**: 2 to 4 short sentences on who it helps and what they'll learn, then the full link
     with `?utm_source=facebook` (so the weekly stats show visits from it). No hashtags or 2 at most.
   - **Instagram**: a hook line, 3 to 5 short lines or bullet points, "Link in bio", then 5 to 10 relevant
     hashtags (for example #ActuallyAutistic #ADHDUK #SEND #Neurodivergent). Links in Instagram captions
     don't work, so the link goes in the bio (use `?utm_source=instagram`).
   - Same rules as the site: plain UK English, calm, neuro-affirming, no em dashes, no medical advice,
     never name individual clinicians. For inspiring stories, name the person only as the original story does.
3. Saved to project files `marketing/social/YYYY-MM-DD/` and listed in the digest message.
