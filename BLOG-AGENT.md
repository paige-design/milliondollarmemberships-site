# Weekly podcast to blog routine (DRAFT FOR APPROVAL)

Goal: every new Million Dollar Memberships Podcast episode becomes an SEO-ready blog post DRAFT that Paige approves before it goes live at milliondollarmemberships.com/blog.

**Never push to `main`. Every post goes to its own draft branch and waits for Paige's approval.**

## 1. Find the new episode and its transcript
- Paige's episode folders live on her computer: Desktop → MDMC → MDM podcast. Each episode is labelled `#` plus the number (`#80`, `#81`...). She drops the transcript (and sometimes photos) in that episode's folder.
- Use the computer tools (device_list_dir / device_bash / device_stage_files) to list that folder and find the highest-numbered episode.
- Skip it if a post already exists for that episode number: grep `blog/posts/` for `"episode_number": "<n>"` AND for the episode's Podbean episode_url (older posts only have the URL), and check the remote for a branch named `draft-<n>` (`git ls-remote origin draft-<n>`).
- No transcript in the folder yet? Stop and tell Paige: "No transcript in #<n> yet, drop it in and tell me to run it."
- Skip promo-only episodes (doors open / announcement only). Tell Paige you skipped it and why.
- Also read the Podbean feed with WebFetch (https://feed.podbean.com/MillionDollarMembership/feed.xml) to get the matching episode's title, publish date, episode page link and mp3 enclosure URL. If it isn't published on Podbean yet, use the transcript for the content and leave the draft's audio/episode links as https://MillionDollarMembership.podbean.com until it is (say so in the note to Paige).

## 2. Write the post from the transcript
- Write ONLY from what Paige says in the transcript plus her frameworks below. Never invent stories, client names, numbers or claims. Real client wins she mentions may be used; anonymous clients stay anonymous.
- Voice (see CLAUDE.md): open with the reader's problem in plain words, short lines, lots of white space, warm and direct, no em or en dashes, no "who get it", no jargon like "leaky bucket" in public copy.
- 900 to 1,500 words. h2 sections, one `<div class="quote">` with the key idea in Paige's words, one `<div class="box">` checklist or "try this", end with a short punchy line.

## 3. SEO (every post)
- Pick ONE main keyword people actually Google (e.g. "membership churn rate", "how to grow a membership", "membership referral program"). Put it in: the slug, the title (near the start), `seo_title` (max ~60 characters), the excerpt (140 to 160 characters), the first paragraph, and at least one h2.
- Use question-style h2s where natural ("What is a good churn rate for a membership?").
- Add a `faq` list of 3 real questions people search, answered in 1 to 2 sentences each from the episode.
- Add 2 internal links: one to a related existing post in /blog/ and one to `/stickymasterclass` or `/` where it fits naturally.
- Every image gets descriptive alt text that includes the topic naturally.

## 4. Pictures
- Cover + 1 to 2 images inside the post.
- First choice: photos Paige put in that episode's folder. Copy them into the repo at `assets/blog/<n>/`, resized to 1600px wide JPG (quality ~82) with python PIL.
- Otherwise use the brand library in `assets/` (paige-bw, paige-portrait, cafe, cafe2, studio, group, muse, mock-home, mock-feed, mock-vault). Don't reuse the cover of either of the last two posts. Only use the mock-* images when the post is about what's inside a community.
- Never use stock photos (no Unsplash), never AI images of real people other than the approved library.

## 5. Build the draft
- Save the post JSON to `blog/posts/<n>.json` (fields in `blog/new_post.py`, include `"episode_number": "<n>"`) and run `python3 blog/new_post.py blog/posts/<n>.json`.
- `git checkout -b draft-<n>`, commit ("Draft blog: <title>"), push the branch: `git push -u origin draft-<n>`.
- Netlify builds a preview at `https://draft-<n>--milliondollarmemberships.netlify.app/blog/<slug>/` within a couple of minutes. Open it with WebFetch to make sure it loads.

## 6. Ask Paige to approve
Send Paige a short message (SendUserMessage) with: the title, the main keyword, the preview link, and: "Reply 'approve blog #<n>' in any chat in your CONTENT project (or tell me what to change)."

## Approving (any chat, when Paige says "approve blog #<n>")
Attach the repo, `git fetch origin draft-<n>`, merge it into `main` (fast-forward or merge commit), push `main`, delete the draft branch, then confirm the live link. For changes, edit the files on the draft branch, push, and send the same preview link again.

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
