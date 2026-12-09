# milliondollarmemberships.com

Paige Vandy's Million Dollar Memberships Club (MDMC) website. Static HTML, hosted on Netlify (project "milliondollarmemberships"). Every push to `main` publishes the live site automatically. DNS lives in Squarespace.

## What's here
- `index.html` → milliondollarmemberships.com (MDMC sales page). Config block `window.MDMC` at the top: `doorsClose` (UTC time when buttons switch to the waitlist), checkout URLs. To reopen doors, set `doorsClose` to the new close time.
- `stickymasterclass/index.html` → free monthly Sticky Community masterclass. Each month change only `window.MC.startUTC` (11am Vancouver = 18:00 UTC year round. BC is on permanent Pacific time, UTC-7, since Mar 2026. Los Angeles still changes clocks, so it is 10am PST in winter and 11am PDT in summer. Update the LA/Chicago/New York/London labels in summer), `dateLabel`, and the Kajabi form number in the embed script.
- `blog/` → milliondollarmemberships.com/blog. Posts are made with `python3 blog/new_post.py post.json` (see the script's docstring). Never hand-edit the POSTS START/END markers.
- `assets/` → photos, mockups, `blog.css`.
- `BLOG-AGENT.md` → the weekly podcast-to-blog routine. Blog posts are ALWAYS drafts on a `draft-<episode#>` branch (preview at https://draft-<n>--milliondollarmemberships.netlify.app) until Paige says "approve blog #<n>"; then merge into main.
- SEO: every page has a title, meta description, canonical, Open Graph tags and JSON-LD. `robots.txt` and `sitemap.xml` (rebuilt by new_post.py) are at the root.

## Brand rules (all copy)
- No em dashes or en dashes, ever.
- Short sentences, lots of line breaks, warm and direct, fifth-grade reading level. Pain before solution.
- Don't gender the founder reader ("her"); MDMC is for men and women, from just starting to 6 figures.
- Plain words in public copy (no internal jargon like "leaky bucket").
- Colours: #1C1C1B, #979086, #F5F5F2, #C5C4C0, #F1EBD0. No gold, yellow or green. Fonts: Anton, Cormorant Garamond italic, Figtree/Proxima Nova.
- Member names and faces are always blurred in community screenshots.
