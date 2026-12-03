#!/usr/bin/env python3
"""Add a blog post to milliondollarmemberships.com/blog.

Usage:  python3 blog/new_post.py path/to/post.json

post.json fields (all strings):
  slug          url-safe, lowercase, hyphens (e.g. "why-most-memberships-fail")
  title         post title
  subtitle      one-line italic subtitle under the title
  excerpt       1-2 sentence summary for the blog card + search engines
  date          YYYY-MM-DD (episode publish date)
  episode_url   Podbean episode page link
  audio_url     episode mp3 link from the RSS enclosure
  body_html     the article body as HTML (<p>, <h2>, <h3>, <ul>, <ol>, <strong>,
                <div class="quote">, <div class="box">). No <html>/<body> tags.

Writes blog/<slug>/index.html, adds a card to the top of blog/index.html,
and updates sitemap.xml. Refuses to run if the slug already exists.
"""
import json, sys, os, html, datetime, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOG = os.path.join(ROOT, "blog")

def main(path):
    p = json.load(open(path))
    need = ["slug", "title", "subtitle", "excerpt", "date", "episode_url", "audio_url", "body_html"]
    missing = [k for k in need if not p.get(k)]
    if missing:
        sys.exit("Missing fields: " + ", ".join(missing))
    slug = p["slug"].strip().strip("/")
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        sys.exit("slug must be lowercase letters, numbers and hyphens")
    out_dir = os.path.join(BLOG, slug)
    if os.path.exists(out_dir):
        sys.exit("Post already exists: " + slug)
    for k in ["title", "subtitle", "excerpt", "body_html"]:
        if "—" in p[k] or "–" in p[k]:
            sys.exit("No em or en dashes allowed (field: %s)" % k)

    d = datetime.date.fromisoformat(p["date"])
    label = d.strftime("%B %-d, %Y")
    esc = lambda s: html.escape(s, quote=True)

    page = open(os.path.join(BLOG, "_template.html")).read()
    for k, v in {
        "{{TITLE}}": esc(p["title"]), "{{SUBTITLE}}": esc(p["subtitle"]),
        "{{EXCERPT}}": esc(p["excerpt"]), "{{SLUG}}": slug, "{{DATE_LABEL}}": label,
        "{{EPISODE_URL}}": esc(p["episode_url"]), "{{AUDIO_URL}}": esc(p["audio_url"]),
        "{{BODY}}": p["body_html"],
    }.items():
        page = page.replace(k, v)
    os.makedirs(out_dir)
    open(os.path.join(out_dir, "index.html"), "w").write(page)

    # blog index: new card goes first and becomes the feature card
    idx_path = os.path.join(BLOG, "index.html")
    idx = open(idx_path).read()
    idx = idx.replace('class="pcard feature"', 'class="pcard"')
    card = ('<a class="pcard feature" href="/blog/%s/"><span class="meta">%s · Podcast</span>'
            '<h2>%s</h2><p>%s</p><span class="read">Read the post →</span></a>\n'
            % (slug, label, esc(p["title"]), esc(p["excerpt"])))
    marker = "<!-- POSTS START (newest first. The first card gets class \"feature\") -->\n"
    if marker not in idx:
        sys.exit("POSTS START marker missing in blog/index.html")
    idx = idx.replace(marker, marker + card, 1)
    open(idx_path, "w").write(idx)

    # sitemap
    urls = ["https://milliondollarmemberships.com/", "https://milliondollarmemberships.com/stickymasterclass/",
            "https://milliondollarmemberships.com/blog/"]
    for name in sorted(os.listdir(BLOG)):
        if os.path.isfile(os.path.join(BLOG, name, "index.html")):
            urls.append("https://milliondollarmemberships.com/blog/%s/" % name)
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join("  <url><loc>%s</loc></url>\n" % u for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    print("Added /blog/%s/" % slug)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
