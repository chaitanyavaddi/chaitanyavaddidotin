#!/usr/bin/env python3
"""Static editorial blog & sitemap builder for chaitanyavaddi.com."""

import datetime
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content" / "blog"
BLOG_OUT = ROOT / "blog"
SITE_URL = "https://chaitanyavaddi.com"
TODAY = datetime.date.today().isoformat()
BT = chr(96)

GA4_SNIPPET = """  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-C2661CSNGT"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-C2661CSNGT');
  </script>"""

HEADER_HTML = """<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="/">
      <img class="brand-avatar" src="/assets/img/avatar.webp" alt="Chaitanya Vaddi" width="30" height="30">
      <span>Chaitanya Vaddi</span>
    </a>
    <nav class="nav-links" aria-label="Primary">
      <a href="/#projects">Projects</a>
      <a href="/#offers">Ways to work</a>
      <a href="/services.html">Services</a>
      <a href="/about.html">About</a>
      <a href="/blog/" class="active">Blog</a>
      <a href="/contact.html">Contact</a>
    </nav>
    <div class="header-actions">
      <a class="header-email" href="mailto:hellochaitanyavaddi@gmail.com">Email</a>
      <a class="btn btn-primary" href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener">Get a build plan</a>
      <button class="mobile-menu-btn" type="button" data-menu-btn aria-label="Toggle menu" aria-expanded="false">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/></svg>
      </button>
    </div>
  </div>
  <div class="mobile-drawer" data-mobile-drawer>
    <a href="/#projects">Projects</a>
    <a href="/#offers">Ways to work</a>
    <a href="/services.html">Services</a>
    <a href="/about.html">About</a>
    <a href="/blog/">Blog</a>
    <a href="/contact.html">Contact</a>
    <a class="btn btn-primary" href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener" style="width:100%;text-align:center;">Get a build plan</a>
  </div>
</header>"""

FOOTER_HTML = """<footer class="site-footer">
  <div class="container">
    <div class="footer-inner">
      <div class="footer-brand">
        <a class="brand" href="/">
          <img class="brand-avatar" src="/assets/img/avatar.webp" alt="Chaitanya Vaddi" width="30" height="30">
          <span>Chaitanya Vaddi</span>
        </a>
        <p>Senior Python, Django, FastAPI, and AI Systems Engineer based in Hyderabad, India. Working directly with founders and teams across the United States, United Kingdom, Canada, and Western Europe.</p>
      </div>
      <div class="footer-cols">
        <div class="footer-col">
          <h4>Site</h4>
          <a href="/#projects">Shipped Projects</a>
          <a href="/services.html">Services</a>
          <a href="/about.html">About</a>
          <a href="/blog/">Blog</a>
          <a href="/contact.html">Contact</a>
        </div>
        <div class="footer-col">
          <h4>Connect</h4>
          <a href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener">Get a build plan</a>
          <a href="mailto:hellochaitanyavaddi@gmail.com">hellochaitanyavaddi@gmail.com</a>
          <a href="https://github.com/chaitanyavaddi" target="_blank" rel="noopener">GitHub</a>
          <a href="https://www.linkedin.com/in/vaddichaitanya/" target="_blank" rel="noopener">LinkedIn</a>
        </div>
        <div class="footer-col">
          <h4>Policies</h4>
          <a href="/privacy.html">Privacy</a>
          <a href="/terms.html">Terms</a>
          <a href="/refunds.html">Refunds</a>
          <a href="/delivery.html">Delivery</a>
          <a href="/llms.txt">llms.txt</a>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <span>Chaitanya Vaddi. Based in Hyderabad, India (UTC+5:30) with US Eastern and European overlap hours.</span>
      <span>Soli Deo Gloria.</span>
    </div>
  </div>
</footer>"""

def parse_frontmatter(text):
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    raw_yaml, body = parts[1], parts[2].lstrip("\n")
    meta = {}
    current_list_key = None
    for line in raw_yaml.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if re.match(r"^\s+-\s+", line) and current_list_key:
            val = re.sub(r"^\s+-\s+", "", line).strip().strip('"').strip("'")
            meta[current_list_key].append(val)
            continue
        current_list_key = None
        if ":" in line:
            k, v = line.split(":", 1)
            k, v = k.strip(), v.strip()
            if v == "":
                meta[k] = []
                current_list_key = k
            elif v.lower() in ("true", "false"):
                meta[k] = v.lower() == "true"
            elif v.startswith("[") and v.endswith("]"):
                meta[k] = [x.strip().strip('"').strip("'") for x in v[1:-1].split(",") if x.strip()]
            else:
                meta[k] = v.strip('"').strip("'")
    return meta, body

def render_inline(s):
    s = html.escape(s)
    s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1" loading="lazy">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" style="text-decoration:underline;text-underline-offset:3px;">\1</a>', s)
    s = re.sub(BT + r"([^" + BT + r"]+)" + BT, r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s

def markdown_to_html(md):
    lines = md.splitlines()
    out = []
    in_code = False
    code_buf = []
    in_ul = False
    in_ol = False
    fence = BT * 3
    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul: out.append("</ul>"); in_ul = False
        if in_ol: out.append("</ol>"); in_ol = False
    for line in lines:
        if line.strip().startswith(fence):
            close_lists()
            if not in_code:
                in_code = True; code_buf = []
            else:
                out.append("<pre><code>" + html.escape("\n".join(code_buf)) + "</code></pre>")
                in_code = False
            continue
        if in_code:
            code_buf.append(line); continue
        stripped = line.strip()
        if not stripped:
            close_lists(); continue
        m_h = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m_h:
            close_lists()
            lvl = len(m_h.group(1))
            out.append(f"<h{lvl}>{render_inline(m_h.group(2))}</h{lvl}>")
            continue
        if stripped.startswith("> "):
            close_lists()
            out.append(f"<blockquote style='border-left:3px solid var(--accent);padding-left:16px;margin:20px 0;color:var(--ink-secondary);'>{render_inline(stripped[2:])}</blockquote>")
            continue
        m_ul = re.match(r"^[-*]\s+(.*)$", stripped)
        if m_ul:
            if in_ol: out.append("</ol>"); in_ol = False
            if not in_ul: out.append("<ul>"); in_ul = True
            out.append(f"<li>{render_inline(m_ul.group(1))}</li>")
            continue
        m_ol = re.match(r"^\d+\.\s+(.*)$", stripped)
        if m_ol:
            if in_ul: out.append("</ul>"); in_ul = False
            if not in_ol: out.append("<ol>"); in_ol = True
            out.append(f"<li>{render_inline(m_ol.group(1))}</li>")
            continue
        close_lists()
        out.append(f"<p>{render_inline(stripped)}</p>")
    close_lists()
    return "\n".join(out)

def render_post_page(post):
    slug = post["slug"]
    title = post["title"]
    seo_title = post.get("seo_title") or f"{title} | Chaitanya Vaddi"
    meta_desc = post.get("meta_description") or ""
    author = post.get("author_name") or "Chaitanya Vaddi"
    pub = str(post.get("published_at") or TODAY)
    upd = str(post.get("updated_at") or pub)
    canonical = post.get("canonical_url") or f"{SITE_URL}/blog/{slug}/"
    og_image = post.get("og_image") or f"{SITE_URL}/assets/diagrams/fullstack-ai-architecture.png"
    category = post.get("category") or "Engineering"
    tags = post.get("tags") or []
    json_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": title,
        "description": meta_desc,
        "image": og_image,
        "datePublished": pub,
        "dateModified": upd,
        "author": {"@type": "Person", "name": author, "url": f"{SITE_URL}/"},
        "publisher": {"@type": "Person", "name": "Chaitanya Vaddi", "url": f"{SITE_URL}/"},
        "mainEntityOfPage": canonical,
    }, indent=2)
    tags_html = "".join(f'<span class="pill">{html.escape(str(t))}</span>' for t in tags)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(seo_title)}</title>
  <meta name="description" content="{html.escape(meta_desc)}">
  <link rel="canonical" href="{html.escape(canonical)}">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
  <link rel="icon" type="image/png" sizes="64x64" href="/assets/img/favicon-64.png">
  <link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{html.escape(canonical)}">
  <meta property="og:title" content="{html.escape(seo_title)}">
  <meta property="og:description" content="{html.escape(meta_desc)}">
  <meta property="og:image" content="{html.escape(og_image)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(seo_title)}">
  <meta name="twitter:description" content="{html.escape(meta_desc)}">
  <meta name="twitter:image" content="{html.escape(og_image)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/css/style.css?v=20261220d">
{GA4_SNIPPET}
  <script type="application/ld+json">
{json_ld}
  </script>
</head>
<body class="page-glow">
{HEADER_HTML}
<main>
  <section class="subpage-hero">
    <div class="container">
      <span class="section-eyebrow">{html.escape(category)} · {html.escape(pub)}</span>
      <h1>{html.escape(title)}</h1>
      <p>{html.escape(meta_desc)}</p>
      <div class="pill-list" style="margin-top:16px;">{tags_html}</div>
    </div>
  </section>
  <section class="section section-tight">
    <div class="container">
      <article class="prose">
        {post["body_html"]}
      </article>
      <div class="cta-box" style="margin-top:56px;">
        <div>
          <h2>Want to put AI to work in your business without wasting months?</h2>
          <p>Business owners and operations leads often lose months of team hours to manual work, or pay $15k/month agencies for tools nobody ends up using. Book a free 20-minute build plan call and leave with a clear 30-day roadmap for putting practical AI to work in your business, because choosing the right first workflow to automate saves weeks of rework. Replies within 24 hours.</p>
        </div>
        <div class="cta-actions">
          <a class="btn btn-primary btn-lg" href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener">Book your free 20-minute build plan call</a>
          <a class="btn btn-secondary btn-lg" href="mailto:hellochaitanyavaddi@gmail.com">Email your project brief</a>
        </div>
      </div>
    </div>
  </section>
</main>
{FOOTER_HTML}
<script src="/assets/js/main.js?v=20261220d" defer></script>
</body>
</html>"""

def render_blog_index(posts):
    if posts:
        cards = []
        for p in posts:
            cards.append(f"""<a class="blog-card" href="/blog/{html.escape(p['slug'])}/">
          <span class="section-eyebrow" style="margin-bottom:0;">{html.escape(p.get('category') or 'Engineering')} · {html.escape(str(p.get('published_at') or TODAY))}</span>
          <h2 style="margin:0;font-size:21px;font-weight:600;letter-spacing:-0.02em;">{html.escape(p['title'])}</h2>
          <p style="margin:0;font-size:14.5px;color:var(--ink-secondary);">{html.escape(p.get('meta_description') or '')}</p>
          <span class="service-link">Read article &rarr;</span>
        </a>""")
        body_section = f'<div class="blog-grid">{"".join(cards)}</div>'
    else:
        body_section = """<div class="empty-state">
        <span class="section-eyebrow">Editorial Guides</span>
        <h2>Engineering notes and practical guides are on the way.</h2>
        <p>I publish grounded, hands-on guides on shipping production Python, Django, FastAPI, HTMX, and AI agent systems for US, UK, and European founders. No fluff, no filler.</p>
        <div style="display:flex;justify-content:center;gap:12px;flex-wrap:wrap;">
          <a class="btn btn-primary" href="/#projects">Watch live project demos</a>
          <a class="btn btn-secondary" href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener">Get a build plan</a>
        </div>
      </div>"""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Blog | AI Agent Development &amp; Full-Stack Engineering Notes | Chaitanya Vaddi</title>
  <meta name="description" content="Practical guides on AI agent development, custom AI development, AI automation, and full-stack web apps with Python, Django, FastAPI, HTMX, and Cloudflare.">
  <link rel="canonical" href="{SITE_URL}/blog/">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
  <link rel="icon" type="image/png" sizes="64x64" href="/assets/img/favicon-64.png">
  <link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{SITE_URL}/blog/">
  <meta property="og:title" content="Blog | Chaitanya Vaddi">
  <meta property="og:description" content="Practical engineering guides on shipping Python, Django, FastAPI, HTMX, and AI systems.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/css/style.css?v=20261220d">
{GA4_SNIPPET}
</head>
<body class="page-glow">
{HEADER_HTML}
<main>
  <section class="subpage-hero">
    <div class="container">
      <span class="section-eyebrow">Blog</span>
      <h1>Field notes from shipping production software.</h1>
      <p>Architecture breakdowns, cost-effective infrastructure patterns, and honest lessons from building web apps and AI systems for founders.</p>
    </div>
  </section>
  <section class="section section-tight">
    <div class="container">
      {body_section}
    </div>
  </section>
</main>
{FOOTER_HTML}
<script src="/assets/js/main.js?v=20261220d" defer></script>
</body>
</html>"""

def write_sitemap(posts):
    static_urls = [
        (f"{SITE_URL}/", TODAY, "1.0"),
        (f"{SITE_URL}/services.html", TODAY, "0.9"),
        (f"{SITE_URL}/about.html", TODAY, "0.8"),
        (f"{SITE_URL}/blog/", TODAY, "0.8"),
        (f"{SITE_URL}/contact.html", TODAY, "0.8"),
        (f"{SITE_URL}/privacy.html", TODAY, "0.3"),
        (f"{SITE_URL}/terms.html", TODAY, "0.3"),
        (f"{SITE_URL}/refunds.html", TODAY, "0.3"),
        (f"{SITE_URL}/delivery.html", TODAY, "0.3"),
    ]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod, prio in static_urls:
        lines.append(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod><priority>{prio}</priority></url>")
    for p in posts:
        loc = f"{SITE_URL}/blog/{p['slug']}/"
        lastmod = str(p.get("updated_at") or p.get("published_at") or TODAY)
        lines.append(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod><priority>0.7</priority></url>")
    lines.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")

def main():
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    BLOG_OUT.mkdir(parents=True, exist_ok=True)
    posts = []
    for md_path in sorted(CONTENT_DIR.glob("*.md")):
        raw = md_path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw)
        if meta.get("draft") is True:
            continue
        slug = meta.get("slug") or md_path.stem
        post = dict(meta)
        post["slug"] = slug
        post["title"] = meta.get("title") or slug.replace("-", " ").title()
        post["body_html"] = markdown_to_html(body)
        posts.append(post)
    posts.sort(key=lambda p: str(p.get("published_at") or ""), reverse=True)
    for p in posts:
        p_dir = BLOG_OUT / p["slug"]
        p_dir.mkdir(parents=True, exist_ok=True)
        (p_dir / "index.html").write_text(render_post_page(p), encoding="utf-8")
    (BLOG_OUT / "index.html").write_text(render_blog_index(posts), encoding="utf-8")
    write_sitemap(posts)
    print(f"Built /blog/ ({len(posts)} published posts) and updated sitemap.xml")

if __name__ == "__main__":
    main()
