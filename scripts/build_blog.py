#!/usr/bin/env python3
"""Static editorial blog & sitemap builder for chaitanyavaddi.com."""

import datetime
import html
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content" / "blog"
BLOG_OUT = ROOT / "blog"
SITE_URL = "https://chaitanyavaddi.com"
TODAY = datetime.date.today().isoformat()
CSS_VERSION = "20261222b"
AUTHOR_SAME_AS = [
    "https://github.com/chaitanyavaddi",
    "https://www.linkedin.com/in/vaddichaitanya/",
]


def format_human_date(iso_str):
    """Format YYYY-MM-DD as Month D, YYYY (e.g. December 20, 2026)."""
    try:
        d = datetime.date.fromisoformat(str(iso_str).strip()[:10])
        return f"{d.strftime('%B')} {d.day}, {d.year}"
    except Exception:
        return str(iso_str)


def resolve_media_webp(src):
    """Return (webp_src, srcset, sizes, width, height) for a site-relative image if a WebP exists on disk."""
    if not src.startswith("/"):
        return src, "", "", None, None
    base_no_ext, ext = os.path.splitext(src)
    webp_rel = base_no_ext + ".webp" if ext.lower() in (".png", ".jpg", ".jpeg") else src
    disk_webp = ROOT / webp_rel.lstrip("/")
    disk_orig = ROOT / src.lstrip("/")
    chosen_rel = webp_rel if disk_webp.exists() else src
    chosen_disk = disk_webp if disk_webp.exists() else disk_orig
    w = h = None
    try:
        from PIL import Image
        if chosen_disk.exists():
            with Image.open(chosen_disk) as im:
                w, h = im.size
    except Exception:
        pass
    # Check responsive variants (-800.webp, -1200.webp)
    srcset_parts = []
    for vw in (800, 1200):
        var_rel = f"{base_no_ext}-{vw}.webp"
        if (ROOT / var_rel.lstrip("/")).exists():
            srcset_parts.append(f"{var_rel} {vw}w")
    if srcset_parts and w:
        srcset_parts.append(f"{chosen_rel} {w}w")
        return chosen_rel, ", ".join(srcset_parts), "(max-width: 820px) calc(100vw - 48px), 740px", w, h
    return chosen_rel, "", "", w, h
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
      <img class="brand-avatar" src="/assets/img/avatar-96.webp" alt="" width="30" height="30">
      <span>Chaitanya Vaddi</span>
    </a>
    <nav class="nav-links" aria-label="Primary">
      <a href="/work/">Work</a>
      <a href="/services">Services</a>
      <a href="/industries/">Industries</a>
      <a href="/about">About</a>
      <a href="/blog/" class="active">Blog</a>
      <a href="/contact">Contact</a>
    </nav>
    <div class="header-actions">
      <a class="header-email" href="mailto:hellochaitanyavaddi@gmail.com">Email</a>
      <a class="btn btn-primary" href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener">Get a build plan</a>
      <a class="btn btn-primary header-book-call" href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener">Book call</a>
      <button class="mobile-menu-btn" type="button" data-menu-btn aria-label="Toggle menu" aria-expanded="false">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/></svg>
      </button>
    </div>
  </div>
  <div class="mobile-drawer" data-mobile-drawer>
    <a href="/work/">Work</a>
    <a href="/services">Services</a>
    <a href="/industries/">Industries</a>
    <a href="/about">About</a>
    <a href="/blog/">Blog</a>
    <a href="/contact">Contact</a>
    <a class="btn btn-primary" href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener" style="width:100%;text-align:center;">Get a build plan</a>
  </div>
</header>"""

FOOTER_HTML = """<footer class="site-footer">
  <div class="container">
    <div class="footer-inner">
      <div class="footer-brand">
        <a class="brand" href="/">
          <img class="brand-avatar" src="/assets/img/avatar-96.webp" alt="" width="30" height="30">
          <span>Chaitanya Vaddi</span>
        </a>
        <p>AI engineer and full-stack builder based in Hyderabad, India, building RAG assistants, AI agents, MCP integrations, and voice AI for businesses. Working directly with founders and teams across the United States, United Kingdom, Canada, and Western Europe.</p>
      </div>
      <div class="footer-cols">
        <div class="footer-col">
          <p class="footer-col-title">Site</p>
          <a href="/work/">Work</a>
          <a href="/services">Services</a>
          <a href="/hire-freelance-ai-developer-india/">Hire AI Developer</a>
          <a href="/industries/">Industries</a>
          <a href="/about">About</a>
          <a href="/blog/">Blog</a>
          <a href="/contact">Contact</a>
        </div>
        <div class="footer-col">
          <p class="footer-col-title">Connect</p>
          <a href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener">Get a build plan</a>
          <a href="mailto:hellochaitanyavaddi@gmail.com">hellochaitanyavaddi@gmail.com</a>
          <a href="https://github.com/chaitanyavaddi" target="_blank" rel="noopener">GitHub</a>
          <a href="https://www.linkedin.com/in/vaddichaitanya/" target="_blank" rel="noopener">LinkedIn</a>
        </div>
        <div class="footer-col">
          <p class="footer-col-title">Policies</p>
          <a href="/privacy">Privacy</a>
          <a href="/terms">Terms</a>
          <a href="/refunds">Refunds</a>
          <a href="/delivery">Delivery</a>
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

def split_table_cells(row):
    row = row.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|") and not row.endswith("\\|"):
        row = row[:-1]
    cells, buf, k = [], "", 0
    while k < len(row):
        ch = row[k]
        if ch == "\\" and k + 1 < len(row) and row[k + 1] == "|":
            buf += "|"; k += 2; continue
        if ch == "|":
            cells.append(buf.strip()); buf = ""
        else:
            buf += ch
        k += 1
    cells.append(buf.strip())
    return cells


def is_table_row(s):
    return s.startswith("|") and s.count("|") >= 2


def is_table_separator(s):
    if not is_table_row(s):
        return False
    cells = split_table_cells(s)
    return bool(cells) and all(re.fullmatch(r":?-{1,}:?", c) for c in cells)


def is_horizontal_rule(s):
    return bool(re.fullmatch(r"(-\s*){3,}|(\*\s*){3,}|(_\s*){3,}", s))


def render_table(rows, sep):
    """Render a GFM pipe table as semantic HTML inside a horizontally scrollable wrapper."""
    aligns = []
    for c in split_table_cells(sep):
        if c.startswith(":") and c.endswith(":"):
            aligns.append("center")
        elif c.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("")

    def cell(tag, text, idx):
        style = f' style="text-align:{aligns[idx]}"' if idx < len(aligns) and aligns[idx] else ""
        scope = ' scope="col"' if tag == "th" else ""
        return f"<{tag}{scope}{style}>{render_inline(text)}</{tag}>"

    header = split_table_cells(rows[0])
    out = ['<div class="table-wrap" tabindex="0" role="region" aria-label="Table"><table>', "<thead><tr>"]
    out += [cell("th", c, n) for n, c in enumerate(header)]
    out.append("</tr></thead>")
    if rows[1:]:
        out.append("<tbody>")
        for r in rows[1:]:
            cells = split_table_cells(r)
            cells += [""] * max(0, len(header) - len(cells))
            out.append("<tr>" + "".join(cell("td", c, n) for n, c in enumerate(cells)) + "</tr>")
        out.append("</tbody>")
    out.append("</table></div>")
    return "\n".join(out)


def strip_markdown(text):
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(BT + r"([^" + BT + r"]+)" + BT, r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    return html.unescape(re.sub(r"\s+", " ", text)).strip()


def extract_faq(md):
    """Collect (question, answer) pairs from a '## ... FAQ / Frequently Asked Questions' section.

    Questions are ### headings; the answer is the text up to the next ### or ## heading,
    with Markdown and HTML stripped so it is safe for FAQPage JSON-LD.
    """
    faqs, in_faq, question, answer = [], False, None, []
    in_code = False
    fence = BT * 3

    def flush():
        if question is not None:
            text = strip_markdown(" ".join(answer))
            if text:
                faqs.append((strip_markdown(question), text))

    for line in md.splitlines():
        s = line.strip()
        if s.startswith(fence):
            in_code = not in_code
            continue
        if in_code:
            continue
        m2 = re.match(r"^##\s+(.*)$", s)
        if m2:
            flush(); question, answer = None, []
            in_faq = bool(re.search(r"faq|frequently asked questions", m2.group(1), re.I))
            continue
        if not in_faq:
            continue
        m3 = re.match(r"^###\s+(.*)$", s)
        if m3:
            flush(); question, answer = m3.group(1), []
            continue
        if question is not None and s and not is_horizontal_rule(s):
            answer.append(re.sub(r"^([-*]|\d+\.)\s+", "", s))
    flush()
    return faqs


def render_video(src, poster, title):
    """Render a {{video: <src> | <poster> | <title>}} directive as a native video player with a caption."""
    src_attr = html.escape(src, quote=True)
    poster_webp, _, _, _, _ = resolve_media_webp(poster)
    poster_attr = html.escape(poster_webp, quote=True)
    title_attr = html.escape(title, quote=True)
    return (
        f'<figure class="video-embed"><video controls preload="none" playsinline poster="{poster_attr}" '
        f'aria-label="{title_attr}" width="1280" height="720"><source src="{src_attr}" type="video/mp4"></video>'
        f'<figcaption class="video-caption">{html.escape(title)}</figcaption></figure>'
    )

def render_walkthrough(src, title):
    """Render a {{walkthrough: <src> | <title>}} directive as a responsive iframe embed with a caption bar."""
    src_attr = html.escape(src, quote=True)
    title_attr = html.escape(title, quote=True)
    return (
        f'<figure class="walkthrough-embed">'
        f'<iframe src="{src_attr}" title="{title_attr}" loading="lazy" '
        f'style="width:100%;height:560px;border:0;border-radius:14px;display:block;background:#fbfaf6;"></iframe>'
        f'<figcaption class="walkthrough-caption"><span>{html.escape(title)}</span>'
        f'<a href="{src_attr}" target="_blank" rel="noopener">Open full screen</a></figcaption>'
        f'</figure>'
    )


def markdown_to_html(md, hero_eager=False):
    lines = md.splitlines()
    out = []
    in_code = False
    code_buf = []
    in_ul = False
    in_ol = False
    first_img_seen = False
    fence = BT * 3
    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul: out.append("</ul>"); in_ul = False
        if in_ol: out.append("</ol>"); in_ol = False
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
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
        if is_table_row(stripped) and i < len(lines) and is_table_separator(lines[i].strip()):
            close_lists()
            table_lines = [stripped]
            sep = lines[i].strip()
            i += 1
            while i < len(lines) and is_table_row(lines[i].strip()):
                table_lines.append(lines[i].strip())
                i += 1
            out.append(render_table(table_lines, sep))
            continue
        if is_horizontal_rule(stripped):
            close_lists()
            out.append("<hr>")
            continue
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if m_img:
            close_lists()
            raw_src = m_img.group(2)
            webp_src, srcset, sizes, iw, ih = resolve_media_webp(raw_src)
            src = html.escape(webp_src, quote=True)
            alt = html.escape(m_img.group(1), quote=True)
            attrs = [f'src="{src}"', f'alt="{alt}"']
            if srcset:
                attrs.append(f'srcset="{html.escape(srcset, quote=True)}"')
                attrs.append(f'sizes="{html.escape(sizes, quote=True)}"')
            if iw and ih:
                attrs.append(f'width="{iw}" height="{ih}"')
            if hero_eager and not first_img_seen:
                first_img_seen = True
                attrs.append('fetchpriority="high" decoding="async"')
            else:
                first_img_seen = True
                attrs.append('loading="lazy" decoding="async"')
            out.append(f'<figure class="post-figure"><img {" ".join(attrs)}></figure>')
            continue
        m_wt = re.match(r"^\{\{\s*walkthrough:\s*([^|}]+?)\s*\|\s*(.+?)\s*\}\}$", stripped)
        if m_wt:
            close_lists()
            out.append(render_walkthrough(m_wt.group(1), m_wt.group(2)))
            continue
        m_vid = re.match(r"^\{\{\s*video:\s*([^|}]+?)\s*\|\s*([^|}]+?)\s*\|\s*(.+?)\s*\}\}$", stripped)
        if m_vid:
            close_lists()
            out.append(render_video(m_vid.group(1), m_vid.group(2), m_vid.group(3)))
            continue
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
        "@type": "BlogPosting",
        "headline": title,
        "description": meta_desc,
        "image": og_image,
        "datePublished": pub,
        "dateModified": upd,
        "author": {
            "@type": "Person",
            "name": author,
            "jobTitle": "AI Engineer & Full-Stack Builder",
            "url": f"{SITE_URL}/about",
            "sameAs": AUTHOR_SAME_AS,
        },
        "publisher": {
            "@type": "Person",
            "name": "Chaitanya Vaddi",
            "url": f"{SITE_URL}/about",
            "sameAs": AUTHOR_SAME_AS,
        },
        "mainEntityOfPage": canonical,
    }, indent=2)
    bc_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{SITE_URL}/blog/"},
            {"@type": "ListItem", "position": 3, "name": title, "item": canonical},
        ],
    }, indent=2)
    hero_preload = ""
    thumb_rel = thumbnail_src(post)
    if thumb_rel:
        wsrc, wsrcset, wsizes, _, _ = resolve_media_webp(thumb_rel)
        if wsrcset:
            hero_preload = f'  <link rel="preload" as="image" type="image/webp" href="{html.escape(wsrc, quote=True)}" imagesrcset="{html.escape(wsrcset, quote=True)}" imagesizes="{html.escape(wsizes, quote=True)}" fetchpriority="high">\n'
        else:
            hero_preload = f'  <link rel="preload" as="image" type="image/webp" href="{html.escape(wsrc, quote=True)}" fetchpriority="high">\n'
    pub_human = format_human_date(pub)
    upd_human = format_human_date(upd)
    faq_script = ""
    faqs = post.get("faqs") or []
    if faqs:
        faq_ld = json.dumps({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faqs
            ],
        }, indent=2, ensure_ascii=False).replace("<" + "/", "<" + "\\/")
        faq_script = f'  <script type="application/ld+json">\n{faq_ld}\n  </script>\n'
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
  <link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/jetbrains-mono-latin.woff2" as="font" type="font/woff2" crossorigin>
{hero_preload}  <link rel="stylesheet" href="/assets/css/style.css?v={CSS_VERSION}">
{GA4_SNIPPET}
  <script type="application/ld+json">
{json_ld}
  </script>
  <script type="application/ld+json">
{bc_ld}
  </script>
{faq_script}</head>
<body class="page-glow">
{HEADER_HTML}
<main>
  <section class="subpage-hero">
    <div class="container">
      <nav class="industry-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <a href="/blog/">Blog</a> <span>/</span> <span aria-current="page">{html.escape(category)}</span></nav>
      <span class="section-eyebrow">{html.escape(category)}</span>
      <h1>{html.escape(title)}</h1>
      <p>{html.escape(meta_desc)}</p>
      <div class="subpage-hero-cta"><a class="btn btn-primary" href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener">Book your free 20-minute call</a></div>
      <div class="post-byline">
        <img class="brand-avatar" src="/assets/img/avatar-96.webp" alt="" width="30" height="30">
        <span>By <a href="/about">{html.escape(author)}</a></span>
        <span aria-hidden="true">/</span>
        <span>Published <time datetime="{html.escape(pub)}">{html.escape(pub_human)}</time></span>
        <span aria-hidden="true">/</span>
        <span>Updated <time datetime="{html.escape(upd)}">{html.escape(upd_human)}</time></span>
      </div>
      <div class="pill-list" style="margin-top:16px;">{tags_html}</div>
    </div>
  </section>
  <section class="section section-tight">
    <div class="container">
      <article class="prose">
        {post["body_html"]}
      </article>
      <aside class="author-bio-box" aria-label="About the author">
        <img class="author-bio-avatar" src="/assets/img/avatar-96.webp" alt="" width="56" height="56" loading="lazy" decoding="async">
        <div>
          <p class="author-bio-name">Written by <a href="/about">{html.escape(author)}</a></p>
          <p class="author-bio-desc">Senior AI engineer and full-stack builder based in Hyderabad, India, working directly with founders and operations leads across the US, UK, Canada, and Europe to ship production RAG systems, AI agents, and custom Python/Django software.</p>
          <div class="author-bio-links">
            <a href="/about">About Chaitanya</a>
            <a href="https://github.com/chaitanyavaddi" target="_blank" rel="noopener">GitHub</a>
            <a href="https://www.linkedin.com/in/vaddichaitanya/" target="_blank" rel="noopener">LinkedIn</a>
          </div>
        </div>
      </aside>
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
<script src="/assets/js/main.js?v=20261221a" defer></script>
</body>
</html>"""

def thumbnail_src(post):
    """Return a site-relative thumbnail path from the image or og_image frontmatter, if any."""
    src = str(post.get("image") or post.get("og_image") or "").strip()
    if src.startswith(SITE_URL + "/"):
        src = src[len(SITE_URL):]
    return src


def render_blog_index(posts):
    if posts:
        cards = []
        for idx_p, p in enumerate(posts):
            thumb = thumbnail_src(p)
            thumb_html = ""
            if thumb:
                wthumb, _, _, _, _ = resolve_media_webp(thumb)
                l_attr = 'fetchpriority="high"' if idx_p == 0 else 'loading="lazy"'
                thumb_html = (f'<span class="blog-card-thumb"><img src="{html.escape(wthumb, quote=True)}" '
                              f'alt="{html.escape(p["title"], quote=True)}" width="1200" height="630" {l_attr} decoding="async"></span>')
            cards.append(f"""<a class="blog-card" href="/blog/{html.escape(p['slug'])}/">
          {thumb_html}
          <span class="blog-card-body">
          <span class="section-eyebrow" style="margin-bottom:0;">{html.escape(p.get('category') or 'Engineering')} · {html.escape(format_human_date(p.get('published_at') or TODAY))}</span>
          <h2 style="margin:0;font-size:21px;font-weight:600;letter-spacing:-0.02em;">{html.escape(p['title'])}</h2>
          <p style="margin:0;font-size:14.5px;color:var(--ink-secondary);">{html.escape(p.get('meta_description') or '')}</p>
          <span class="service-link">Read article &rarr;</span>
          </span>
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
  <meta property="og:image" content="{SITE_URL}/assets/blog/ai-consulting-services-for-small-business/hero-ai-consulting-services.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="Blog | Chaitanya Vaddi">
  <meta name="twitter:description" content="Practical engineering guides on shipping Python, Django, FastAPI, HTMX, and AI systems.">
  <meta name="twitter:image" content="{SITE_URL}/assets/blog/ai-consulting-services-for-small-business/hero-ai-consulting-services.png">
  <link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/jetbrains-mono-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/style.css?v={CSS_VERSION}">
{GA4_SNIPPET}
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Blog",
    "name": "Chaitanya Vaddi Engineering & AI Blog",
    "url": "{SITE_URL}/blog/",
    "description": "Practical guides on AI agent development, custom AI development, AI automation, and full-stack web apps with Python, Django, FastAPI, HTMX, and Cloudflare.",
    "author": {{
      "@type": "Person",
      "name": "Chaitanya Vaddi",
      "url": "{SITE_URL}/about",
      "sameAs": [
        "https://github.com/chaitanyavaddi",
        "https://www.linkedin.com/in/vaddichaitanya/"
      ]
    }}
  }}
  </script>
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      {{"@type": "ListItem", "position": 1, "name": "Home", "item": "{SITE_URL}/"}},
      {{"@type": "ListItem", "position": 2, "name": "Blog", "item": "{SITE_URL}/blog/"}}
    ]
  }}
  </script>
</head>
<body class="page-glow">
{HEADER_HTML}
<main>
  <section class="subpage-hero">
    <div class="container">
      <nav class="industry-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">Blog</span></nav>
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
<script src="/assets/js/main.js?v=20261221a" defer></script>
</body>
</html>"""

def industry_sitemap_entries():
    """Return (loc, lastmod) for /industries/ and each vertical.

    Both build_blog.py and build_industries.py call write_sitemap, so reading the
    industry content here keeps either build from dropping the other's URLs.
    """
    content = ROOT / "content" / "industries"
    if not content.exists():
        return []
    hub, verticals = [], []
    for md_path in sorted(content.glob("*.md")):
        meta, _ = parse_frontmatter(md_path.read_text(encoding="utf-8"))
        if meta.get("draft") is True:
            continue
        slug = meta.get("slug") or md_path.stem
        lastmod = str(meta.get("last_updated") or TODAY)
        if md_path.stem == "index" or slug == "industries":
            hub.append((f"{SITE_URL}/industries/", lastmod))
        else:
            verticals.append((f"{SITE_URL}/industries/{slug}/", lastmod))
    return hub + verticals


WORK_SLUGS = [
    "medha-lms",
    "certa-ai-agents",
    "tunnilo",
    "miller",
    "align-technology-emit",
    "nescent-seafood",
    "hymnote",
    "ultimate-fencing-academy",
    "rocketlane",
    "telenet-belgium",
    "scopy",
    "fasterry",
]


def write_sitemap(posts):
    static_urls = [
        (f"{SITE_URL}/", TODAY, "1.0"),
        (f"{SITE_URL}/work/", TODAY, "0.9"),
        (f"{SITE_URL}/hire-freelance-ai-developer-india/", TODAY, "0.9"),
        (f"{SITE_URL}/services", TODAY, "0.9"),
        (f"{SITE_URL}/about", TODAY, "0.8"),
        (f"{SITE_URL}/blog/", TODAY, "0.8"),
        (f"{SITE_URL}/contact", TODAY, "0.8"),
        (f"{SITE_URL}/privacy", TODAY, "0.3"),
        (f"{SITE_URL}/terms", TODAY, "0.3"),
        (f"{SITE_URL}/refunds", TODAY, "0.3"),
        (f"{SITE_URL}/delivery", TODAY, "0.3"),
    ]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod, prio in static_urls:
        lines.append(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod><priority>{prio}</priority></url>")
    for slug in WORK_SLUGS:
        lines.append(f"  <url><loc>{SITE_URL}/work/{slug}/</loc><lastmod>{TODAY}</lastmod><priority>0.8</priority></url>")
    for loc, lastmod in industry_sitemap_entries():
        lines.append(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod><priority>0.8</priority></url>")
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
        post["body_html"] = markdown_to_html(body, hero_eager=True)
        post["faqs"] = extract_faq(body)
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
