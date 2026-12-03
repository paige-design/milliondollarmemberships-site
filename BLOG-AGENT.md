# Weekly podcast to blog routine

Goal: every new Million Dollar Memberships Podcast episode becomes a blog post at milliondollarmemberships.com/blog.

1. Read the podcast feed with WebFetch: https://feed.podbean.com/MillionDollarMembership/feed.xml
   Get the newest episodes: title, publish date, episode page link, mp3 enclosure URL, show notes.
2. For each episode from the last 14 days, make a slug from the title (lowercase, hyphens, drop the episode number). Skip it if `blog/<slug>/` already exists, or if any existing post links to the same episode_url (grep the blog folder).
3. Skip episodes that are only an announcement or promo (for example "My membership is OPEN"). Teaching episodes, Q&As and client breakdowns all get posts.
4. Read the episode page with WebFetch for the fullest show notes. Write the post ONLY from what the episode covers plus Paige's stated frameworks and benchmarks below. Never invent client names, numbers, stories or claims the episode doesn't make. If the notes tease something without giving it (for example "who I hired first"), say it's covered in the episode instead of making it up.
5. Write in Paige's voice (see CLAUDE.md): open with the reader's problem in plain words, short lines, h2 sections, one `<div class="quote">` with the key idea, one `<div class="box">` checklist or "try this", end with a short punchy line. 600 to 1,000 words. No em dashes. No links to old dated workshops; the template already adds the Club and masterclass buttons.
6. Save a JSON file (fields in `blog/new_post.py`) and run `python3 blog/new_post.py that.json`.
7. Commit ("Blog: <title>") and push to `main`. Netlify publishes in about a minute. Check https://milliondollarmemberships.com/blog/<slug>/ loads.
8. Send Paige a short note: the post title and link. If there was no new episode, say so in one line.

## Paige's frameworks and benchmarks (safe to use)
- Three leaks: memberships stall on visibility, sales or retention. Find the leak before fixing anything.
- Monthly churn: 7 to 10% normal, over 10% a problem, under 3% elite (MDMC aims for 3%).
- Engagement: 10 to 20% of members posting is typical, 25 to 30%+ world class. Live call attendance averages 10 to 25%.
- Sales events: 20 to 30% show-up rate; 12 to 20% of live attendees joining is healthy, 20%+ strong.
- Open and close (doors open, then close) beats always-open for most founders.
- Never give lifetime discounts on the monthly price; annual pricing and short-term offers are fine.
- Members who don't engage in their first two weeks are the most likely to cancel; the first 30 days decide retention.
- Member-to-member connection scales better than the founder trying to talk to everyone.
- The 5 pillars: Membership Foundations, Massive Visibility, Consistent Sales, Insanely Sticky Community, Building a World.
