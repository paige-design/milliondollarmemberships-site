# milliondollarmemberships.com

Paige Vandy's Million Dollar Memberships Club (MDMC) website. Static HTML, hosted FREE on GitHub Pages (repo paige-design/milliondollarmemberships-site, branch main, root; `CNAME` file sets the domain). Every push to `main` publishes the live site automatically. Moved off Netlify on Dec 9, 2026 because Netlify's free plan only allows about 20 production deploys a month. Netlify is still connected only for free draft-branch previews. DNS lives in Squarespace (login: the account that owns milliondollarmemberships.com, not the onlinefitnesscoachsociety one): A @ 185.199.108.153, CNAME www paige-design.github.io. Never touch the MX or TXT records (Google Workspace email). GitHub Pages has no server redirects, so old URLs get small redirect pages (see blog/why-most-memberships-fail/ etc.). `_redirects` and `netlify.toml` are Netlify-only leftovers.

## What's here
- `index.html` → milliondollarmemberships.com (MDMC sales page). Config block `window.MDMC` at the top: `doorsClose` (UTC time when buttons switch to the waitlist), checkout URLs. To reopen doors, set `doorsClose` to the new close time.
- `waitlist-access/index.html` → /waitlist-access/ (noindex). Waitlist tripwire: 24 hours per person from first visit, Deadline Funnel campaign 280033 is the real lock. Buttons go to the [WAITLIST 24HR] offers (tag waitlist 24hr signup). How people get here: Kajabi waitlist form 2148892534 → thank-you landing page "MDMC WAITLIST CONFIRMATION" (Kajabi landing page 2152108285, slug time-ended-mdmc-waitlist-1) whose Custom Javascript redirects to /waitlist-access/. The sales page saves the sign-up email in localStorage (mdmc_wl_email) so /waitlist-access/ can send it through the Deadline Funnel link.
- `48hours/index.html` → /48hours/ (noindex). EXACT copy of index.html (same design and sections) with 48-hour wording in the top bar and hero pill. Set `doorsClose` (UTC) per masterclass; after it passes the page redirects to the main sales page (/), mid-visit too. Keep that redirect when rebuilding from index.html. If index.html changes, rebuild 48hours from it.
- `stickymasterclass/index.html` → free monthly Sticky Community masterclass. Each month change only `window.MC.startUTC` (11am Vancouver = 18:00 UTC year round. BC is on permanent Pacific time, UTC-7, since Mar 2026. Los Angeles still changes clocks, so it is 10am PST in winter and 11am PDT in summer. Update the LA/Chicago/New York/London labels in summer), `dateLabel`, and the Kajabi form number in the embed script.
- `pages/index.html` → /pages/ (noindex): Paige's "My Pages" dashboard with live previews, open and copy buttons, doors status. ALWAYS add any new page (or blog post) to the PAGES list in it. Also add a task for it in Paige's Asana project "My Website Pages" (gid 1221501313256115).
- `starter-kit/index.html` → /starter-kit/: Membership Starter Kit checkout + free Community Calendar (Google Sheet /copy link). Moved from Showit (paigevandy.com/starter-kit).
- `work-together/index.html` → /work-together/: link-in-bio page (Join the Club, private coaching Typeform, free 100 members guide, podcast). Its 100 members button goes to /100-members/.
- `100-members/index.html` → /100-members/: free Get Your Next 100 Members guide + workbook opt-in (moved from Showit paigevandy.com/100-members-guide). Kajabi opt-in form 2149646644 (embed script in the #get section). Mockup assets/g100-mockup.jpg is built from the guide PDF in the Claude Project.
- `vision-board/index.html` → /vision-board/: 2027 Vision Board Session (live Jan 1, 2027, 5pm Vancouver = 2027-01-02T00:00Z). $27 public, free for MDMC members. Set `window.VB.checkoutUrl` to the Kajabi $27 checkout. Photo assets/vision-lake.jpg is Paige's lake house photo (from Showit).
- `blog/` → milliondollarmemberships.com/blog. Posts are made with `python3 blog/new_post.py post.json` (see the script's docstring). Never hand-edit the POSTS START/END markers.
- `assets/` → photos, mockups, `blog.css`.
- `BLOG-AGENT.md` → the weekly podcast-to-blog routine. Blog posts are ALWAYS drafts on a `draft-<episode#>` branch (preview at https://draft-<n>--milliondollarmemberships.netlify.app) until Paige says "approve blog #<n>"; then merge into main.
- Sales pages (index, waitlist-access, 48hours) have NO nav menu links (no Blog, no Free masterclass). Paige never wants those on sales pages.
- Never write "Claim my spot" (or "claim your spot") on sales pages. Buttons say Join now / Join the Club.
- SEO: every page has a title, meta description, canonical, Open Graph tags and JSON-LD. `robots.txt` and `sitemap.xml` (rebuilt by new_post.py) are at the root.

## Brand rules (all copy)
- No em dashes or en dashes, ever.
- Short sentences, lots of line breaks, warm and direct, fifth-grade reading level. Pain before solution.
- Don't gender the founder reader ("her"); MDMC is for men and women, from just starting to 6 figures.
- Plain words in public copy (no internal jargon like "leaky bucket").
- Colours: #1C1C1B, #979086, #F5F5F2, #C5C4C0, #F1EBD0. No gold, yellow or green. Fonts: Anton, Cormorant Garamond italic, Figtree/Proxima Nova.
- Member names and faces are always blurred in community screenshots.
