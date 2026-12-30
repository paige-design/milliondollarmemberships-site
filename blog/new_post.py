#!/usr/bin/env python3
"""Add a blog post to milliondollarmemberships.com/blog.

Usage:  python3 blog/new_post.py path/to/post.json

post.json fields:
  slug          keyword-rich, lowercase, hyphens (e.g. "how-to-reduce-membership-churn")
  title         the post's H1. Lead with what people search for.
  seo_title     (optional) <title> tag, max ~60 characters. Defaults to the title.
  subtitle      one-line italic subtitle under the title
  excerpt       meta description, 140 to 160 characters, includes the main keyword
  date          YYYY-MM-DD (episode publish date)
  youtube_id    (preferred) YouTube video id. The post then embeds the YouTube episode instead of the audio player
  episode_url   Podbean episode page link (needed only without youtube_id; optional "listen" link with it)
  audio_url     episode mp3 link from the RSS enclosure (needed only without youtube_id)
  cover         image path inside the repo, e.g. "/assets/blog/81/cover.jpg" or "/assets/cafe.jpg"
  cover_alt     descriptive alt text for the cover (include the topic naturally)
  body_html     article body HTML (<p>, <h2>, <h3>, <ul>, <ol>, <strong>, <a>,
                <div class="quote">, <div class="box">, <figure><img alt=".."><figcaption>)
  faq           (optional) list of {"q": "...", "a": "..."}; shown at the end and added as FAQ rich results
  episode_number (optional) e.g. "81"

Writes blog/<slug>/index.html, adds a card to the top of blog/index.html,
and rebuilds sitemap.xml. Refuses to run if the slug already exists.
"""
import json, sys, os, html, datetime, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOG = os.path.join(ROOT, "blog")
SITE = "https://milliondollarmemberships.com"

def main(path):
    p = json.load(open(path))
    need = ["slug", "title", "subtitle", "excerpt", "date", "cover", "cover_alt", "body_html"]
    if not p.get("youtube_id"):
        need += ["episode_url", "audio_url"]
    missing = [k for k in need if not p.get(k)]
    if missing:
        sys.exit("Missing fields: " + ", ".join(missing))
    slug = p["slug"].strip().strip("/")
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        sys.exit("slug must be lowercase letters, numbers and hyphens")
    out_dir = os.path.join(BLOG, slug)
    if os.path.exists(out_dir):
        sys.exit("Post already exists: " + slug)
    if not os.path.isfile(os.path.join(ROOT, p["cover"].lstrip("/"))):
        sys.exit("Cover image not found in repo: " + p["cover"])
    faq = p.get("faq") or []
    alltext = json.dumps(p, ensure_ascii=False)
    if "—" in alltext or "–" in alltext:
        sys.exit("No em or en dashes allowed")
    for m in re.findall(r'<img[^>]*>', p["body_html"]):
        if 'alt="' not in m:
            sys.exit("Every <img> needs alt text: " + m)

    d = datetime.date.fromisoformat(p["date"])
    label = d.strftime("%B %-d, %Y")
    esc = lambda s: html.escape(s, quote=True)
    url = "%s/blog/%s/" % (SITE, slug)
    seo_title = p.get("seo_title") or p["title"]
    if len(seo_title) <= 45:
        seo_title += " | Million Dollar Memberships"

    graph = [{
        "@type": "BlogPosting", "headline": p["title"][:110], "description": p["excerpt"],
        "image": SITE + p["cover"], "datePublished": p["date"], "dateModified": p["date"],
        "mainEntityOfPage": url, "url": url, "inLanguage": "en",
        **({"keywords": ", ".join(p["keywords"]), "articleSection": "Online Membership Growth"} if p.get("keywords") else {}),
        "author": {"@type": "Person", "name": "Paige Vandy", "url": SITE + "/"},
        "publisher": {"@type": "Organization", "name": "Million Dollar Memberships Club", "url": SITE + "/",
                      "logo": {"@type": "ImageObject", "url": SITE + "/assets/paige-portrait.jpg"}},
        "associatedMedia": ({"@type": "VideoObject", "name": p["title"], "description": p["excerpt"],
                             "thumbnailUrl": "https://i.ytimg.com/vi/%s/maxresdefault.jpg" % p["youtube_id"],
                             "uploadDate": p["date"], "embedUrl": "https://www.youtube.com/embed/%s" % p["youtube_id"],
                             "contentUrl": "https://www.youtube.com/watch?v=%s" % p["youtube_id"]}
                            if p.get("youtube_id") else
                            {"@type": "AudioObject", "contentUrl": p["audio_url"], "name": p["title"]}),
    }, {
        "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]
    }]
    faq_html = ""
    if faq:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in faq]})
        faq_html = '<section class="faq"><h2>Questions people ask</h2>\n' + "".join(
            "<details><summary>%s</summary><p>%s</p></details>\n" % (esc(f["q"]), esc(f["a"])) for f in faq) + "</section>"
    jsonld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")

    cover_fig = '<figure class="cover"><img src="%s" alt="%s" width="1600" height="1000"></figure>' % (esc(p["cover"]), esc(p["cover_alt"]))
    if p.get("youtube_id"):
        yid = esc(p["youtube_id"])
        media_head = ""
        media_main = ('<figure class="video"><div class="vwrap"><iframe src="https://www.youtube-nocookie.com/embed/%s?rel=0" '
                      'title="%s" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" '
                      'allowfullscreen></iframe></div><figcaption>Watch the full episode%s</figcaption></figure>'
                      % (yid, esc(p["title"]), (' · <a href="%s" target="_blank" rel="noopener">or listen to the podcast</a>' % esc(p["episode_url"])) if p.get("episode_url") else ""))
    else:
        media_head = ('<div class="listen">\n    <audio controls preload="none" src="%s"></audio>\n'
                      '    <a href="%s" target="_blank" rel="noopener">Listen to the full episode →</a>\n  </div>' % (esc(p["audio_url"]), esc(p["episode_url"])))
        media_main = cover_fig
    page = open(os.path.join(BLOG, "_template.html")).read()
    for k, v in {
        "{{SEO_TITLE}}": esc(seo_title), "{{TITLE}}": esc(p["title"]), "{{SUBTITLE}}": esc(p["subtitle"]),
        "{{EXCERPT}}": esc(p["excerpt"]), "{{SLUG}}": slug, "{{DATE_LABEL}}": label,
        "{{MEDIA_HEAD}}": media_head, "{{MEDIA_MAIN}}": media_main,
        "{{COVER}}": esc(p["cover"]), "{{COVER_ALT}}": esc(p["cover_alt"]), "{{JSONLD}}": jsonld,
        "{{FAQ}}": faq_html,
        "{{TAG_META}}": "".join('<meta property="article:tag" content="%s">\n' % esc(k) for k in p.get("keywords", [])) + ('<meta property="article:published_time" content="%sT08:00:00-07:00">\n' % p["date"]) + '<meta property="article:author" content="Paige Vandy">', "{{BODY}}": p["body_html"],
    }.items():
        page = page.replace(k, v)
    os.makedirs(out_dir)
    open(os.path.join(out_dir, "index.html"), "w").write(page)

    idx_path = os.path.join(BLOG, "index.html")
    idx = open(idx_path).read()
    idx = idx.replace('class="pcard feature"', 'class="pcard"')
    card = ('<a class="pcard feature" href="/blog/%s/"><div class="thumb"><img src="%s" alt="%s" loading="lazy"></div>'
            '<div><span class="meta">%s · Podcast</span><h2>%s</h2><p>%s</p><span class="read">Read the post →</span></div></a>\n'
            % (slug, esc(p["cover"]), esc(p["cover_alt"]), label, esc(p["title"]), esc(p["excerpt"])))
    marker = "<!-- POSTS START (newest first. The first card gets class \"feature\") -->\n"
    if marker not in idx:
        sys.exit("POSTS START marker missing in blog/index.html")
    idx = idx.replace(marker, marker + card, 1)
    open(idx_path, "w").write(idx)

    urls = [SITE + "/", SITE + "/stickymasterclass/", SITE + "/starter-kit/", SITE + "/work-together/", SITE + "/100-members/", SITE + "/vision-board/", SITE + "/blog/"]
    for name in sorted(os.listdir(BLOG)):
        if os.path.isfile(os.path.join(BLOG, name, "index.html")):
            urls.append("%s/blog/%s/" % (SITE, name))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join("  <url><loc>%s</loc></url>\n" % u for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    print("Added /blog/%s/" % slug)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
