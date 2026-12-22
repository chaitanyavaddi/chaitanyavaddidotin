#!/usr/bin/env python3
"""Static builder for the /industries/ hub and vertical landing pages on chaitanyavaddi.com.

Reuses the Markdown renderer, header/footer, GA4 snippet, and sitemap writer from
build_blog.py so blog and industry pages stay visually and structurally in sync.
The industry frontmatter nests maps (service_schema) and lists of maps (faqs), which
the blog's flat parser cannot read, so this script carries a small YAML subset parser
instead of depending on PyYAML.
"""

import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_blog as blog  # noqa: E402

ROOT = blog.ROOT
SITE_URL = blog.SITE_URL
CONTENT_DIR = ROOT / "content" / "industries"
OUT_DIR = ROOT / "industries"
CSS_VERSION = "20261222a"


def _scalar(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] == '"':
        return v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(v) >= 2 and v[0] == v[-1] == "'":
        return v[1:-1].replace("''", "'")
    if v.lower() in ("true", "false"):
        return v.lower() == "true"
    if v in ("null", "~"):
        return None
    if v.startswith("[") and v.endswith("]"):
        return [_scalar(x) for x in v[1:-1].split(",") if x.strip()]
    return v


def _split_kv(s):
    """Split 'key: value' on the first colon that is followed by a space or ends the line."""
    m = re.match(r"^(\"[^\"]+\"|'[^']+'|[^:]+?):(?:\s+(.*))?$", s)
    if not m:
        return None
    return m.group(1).strip().strip('"').strip("'"), (m.group(2) or "").strip()


def parse_yaml_subset(text):
    """Parse nested maps, lists of scalars, and lists of flat maps (indentation based)."""
    lines = []
    for raw in text.splitlines():
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        lines.append((len(raw) - len(raw.lstrip(" ")), raw.strip()))

    def parse_block(i, indent):
        if lines[i][1].startswith("-"):
            return parse_list(i, indent)
        return parse_map(i, indent)

    def is_item(s):
        return s == "-" or s.startswith("- ")

    def parse_list(i, indent):
        items = []
        while i < len(lines) and lines[i][0] == indent and is_item(lines[i][1]):
            rest = lines[i][1][1:].strip()
            kv = _split_kv(rest) if rest and not rest.startswith(('"', "'")) else None
            if not kv:
                items.append(_scalar(rest))
                i += 1
                continue
            item = {}
            key, val = kv
            i += 1
            if val == "":
                if i < len(lines) and lines[i][0] > indent:
                    item[key], i = parse_block(i, lines[i][0])
                else:
                    item[key] = None
            else:
                item[key] = _scalar(val)
            while i < len(lines) and lines[i][0] > indent and not is_item(lines[i][1]):
                sub, i = parse_map(i, lines[i][0])
                item.update(sub)
            items.append(item)
        return items, i

    def parse_map(i, indent):
        out = {}
        while i < len(lines) and lines[i][0] == indent and not is_item(lines[i][1]):
            kv = _split_kv(lines[i][1])
            if not kv:
                raise ValueError(f"Cannot parse frontmatter line: {lines[i][1]!r}")
            key, val = kv
            i += 1
            if val == "":
                if i < len(lines) and (lines[i][0] > indent or (lines[i][0] == indent and is_item(lines[i][1]))):
                    out[key], i = parse_block(i, lines[i][0])
                else:
                    out[key] = None
            else:
                out[key] = _scalar(val)
        return out, i

    if not lines:
        return {}
    result, _ = parse_block(0, lines[0][0])
    return result or {}


def split_frontmatter(text):
    if not text.startswith("---"):
        return {}, text
    # Only the closing fence ends the frontmatter; later '---' lines in the body are horizontal rules.
    m = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
    if not m:
        return {}, text
    return parse_yaml_subset(m.group(1)), text[m.end():].lstrip("\n")


def absolute(url):
    url = str(url or "").strip()
    if url.startswith("/"):
        return SITE_URL + url
    return url


def site_relative(url):
    url = str(url or "").strip()
    return url[len(SITE_URL):] if url.startswith(SITE_URL + "/") else url


def industry_header(active):
    """Shared header with the Industries link marked active on industry pages."""
    header = blog.HEADER_HTML.replace('<a href="/blog/" class="active">Blog</a>', '<a href="/blog/">Blog</a>')
    if active:
        header = header.replace('<a href="/industries/">Industries</a>', '<a href="/industries/" class="active">Industries</a>', 1)
    return header


def ld_script(data):
    text = json.dumps(data, indent=2, ensure_ascii=False).replace("</", "<\\/")
    return f'  <script type="application/ld+json">\n{text}\n  </script>\n'


def service_ld(meta, canonical, image):
    svc = meta.get("service_schema") or {}
    data = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": svc.get("name") or meta.get("title"),
        "serviceType": svc.get("service_type") or "",
        "description": svc.get("description") or meta.get("meta_description") or "",
        "url": canonical,
        "image": image,
        "provider": {"@type": "Person", "name": "Chaitanya Vaddi", "url": f"{SITE_URL}/"},
    }
    if svc.get("area_served"):
        data["areaServed"] = list(svc["area_served"])
    if svc.get("starting_price"):
        data["offers"] = {
            "@type": "Offer",
            "priceCurrency": svc.get("currency") or "USD",
            "price": str(svc["starting_price"]),
            "priceSpecification": {
                "@type": "PriceSpecification",
                "minPrice": str(svc["starting_price"]),
                "priceCurrency": svc.get("currency") or "USD",
            },
            "url": canonical,
        }
    return data


def faq_ld(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
            for f in faqs
        ],
    }


def breadcrumb_ld(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": n + 1, "name": name, "item": url}
            for n, (name, url) in enumerate(items)
        ],
    }


def head_html(title, desc, canonical, image, og_type, ld_blocks):
    e = lambda s: html.escape(str(s), quote=True)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{e(canonical)}">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
  <link rel="icon" type="image/png" sizes="64x64" href="/assets/img/favicon-64.png">
  <link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
  <meta property="og:type" content="{og_type}">
  <meta property="og:url" content="{e(canonical)}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="{e(image)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(desc)}">
  <meta name="twitter:image" content="{e(image)}">
  <link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/jetbrains-mono-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/style.css?v={CSS_VERSION}">
{blog.GA4_SNIPPET}
{''.join(ld_script(b) for b in ld_blocks)}</head>
<body class="page-glow">
"""


FOOT_HTML = f"""{blog.FOOTER_HTML}
<script src="/assets/js/main.js?v=20261221a" defer></script>
</body>
</html>
"""

CTA_HTML = """      <div class="cta-box" style="margin-top:56px;">
        <div>
          <h2>Want to put AI to work in your business without wasting months?</h2>
          <p>Business owners and operations leads often lose months of team hours to manual work, or pay $15k/month agencies for tools nobody ends up using. Book a free 20-minute build plan call and leave with a clear 30-day roadmap for putting practical AI to work in your business, because choosing the right first workflow to automate saves weeks of rework. Replies within 24 hours.</p>
        </div>
        <div class="cta-actions">
          <a class="btn btn-primary btn-lg" href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener">Book your free 20-minute build plan call</a>
          <a class="btn btn-secondary btn-lg" href="mailto:hellochaitanyavaddi@gmail.com">Email your project brief</a>
        </div>
      </div>"""


def strip_leading_h1(body):
    """The page hero already shows the title, so drop a duplicate leading '# ' heading from the body."""
    lines = body.splitlines()
    for n, line in enumerate(lines):
        if not line.strip():
            continue
        if line.startswith("# "):
            del lines[n]
        break
    return "\n".join(lines)


def render_cards(verticals):
    cards = []
    for v in verticals:
        thumb = site_relative(v.get("hero_image") or v.get("og_image") or "")
        if thumb.endswith(".png") and (ROOT / (thumb[:-4] + ".webp").lstrip("/")).exists():
            thumb = thumb[:-4] + ".webp"
        thumb_html = ""
        if thumb:
            thumb_html = (f'<span class="blog-card-thumb"><img src="{html.escape(thumb, quote=True)}" '
                          f'alt="{html.escape(v["title"], quote=True)} workflow diagram" width="1200" height="630" loading="lazy" decoding="async"></span>')
        stack = ", ".join(v.get("software_stack") or [])
        cards.append(f"""<a class="blog-card industry-card" href="/industries/{html.escape(v['slug'])}/">
          {thumb_html}
          <span class="blog-card-body">
          <span class="section-eyebrow" style="margin-bottom:0;">{html.escape(v.get('industry_name') or v['slug'])}</span>
          <h2 style="margin:0;font-size:21px;font-weight:600;letter-spacing:-0.02em;">{html.escape(v['title'])}</h2>
          <p style="margin:0;font-size:14.5px;color:var(--ink-secondary);">{html.escape(v.get('meta_description') or '')}</p>
          {f'<span class="industry-stack">Works with {html.escape(stack)}</span>' if stack else ''}
          <span class="service-link">See the {html.escape(v.get('industry_name') or '')} playbook &rarr;</span>
          </span>
        </a>""")
    return '<div class="blog-grid industry-grid">\n' + "\n".join(cards) + "\n</div>"


def insert_cards(body_html, cards_html):
    """Place the vertical cards right after the intro paragraph of the 'Live Industry Playbooks' section."""
    m = re.search(r"<h2>[^<]*Industry Playbooks[^<]*</h2>\s*(?:<p>.*?</p>)?", body_html, re.S)
    if not m:
        return cards_html + "\n" + body_html
    return body_html[:m.end()] + "\n" + cards_html + body_html[m.end():]


def related_html(meta, verticals_by_url, hub=False):
    links = []
    for url in meta.get("related_industries") or []:
        v = verticals_by_url.get(url)
        label = v.get("industry_name") if v else url.strip("/").split("/")[-1].replace("-", " ").title()
        links.append(f'<a class="pill" href="{html.escape(url, quote=True)}">{html.escape(label)}</a>')
    if not hub:
        links.insert(0, '<a class="pill" href="/industries/">All industries</a>')
    if meta.get("related_blog_url"):
        links.append(f'<a class="pill" href="{html.escape(meta["related_blog_url"], quote=True)}">Small business AI consulting guide</a>')
    if not links:
        return ""
    return ('<nav class="industry-related" aria-label="Related pages"><span class="section-eyebrow">Related</span>'
            f'<div class="pill-list">{ "".join(links) }</div></nav>')


def render_page(meta, body_html, *, canonical, image, ld_blocks, eyebrow, breadcrumb_html, extra_after=""):
    title = meta["title"]
    desc = meta.get("meta_description") or ""
    pills = "".join(f'<span class="pill">{html.escape(str(s))}</span>' for s in (meta.get("software_stack") or []))
    return (
        head_html(title, desc, canonical, image, "website", ld_blocks)
        + industry_header(True)
        + f"""<main>
  <section class="subpage-hero">
    <div class="container">
      {breadcrumb_html}
      <span class="section-eyebrow">{html.escape(eyebrow)}</span>
      <h1>{html.escape(title)}</h1>
      <p>{html.escape(desc)}</p>
      <div class="subpage-hero-cta"><a class="btn btn-primary" href="https://cal.com/chaitanyavaddi/project-enquiry" target="_blank" rel="noopener">Book your free 20-minute call</a></div>
      <div class="pill-list" style="margin-top:16px;">{pills}</div>
    </div>
  </section>
  <section class="section section-tight">
    <div class="container">
      <article class="prose">
        {body_html}
      </article>
      {extra_after}
{CTA_HTML}
    </div>
  </section>
</main>
"""
        + FOOT_HTML
    )


def load_pages():
    hub, verticals = None, []
    for md_path in sorted(CONTENT_DIR.glob("*.md")):
        meta, body = split_frontmatter(md_path.read_text(encoding="utf-8"))
        if meta.get("draft") is True:
            continue
        meta["slug"] = meta.get("slug") or md_path.stem
        meta["title"] = meta.get("title") or meta["slug"].replace("-", " ").title()
        meta["_body"] = body
        meta["_stem"] = md_path.stem
        if md_path.stem == "index":
            hub = meta
        else:
            verticals.append(meta)
    order = {u: n for n, u in enumerate((hub or {}).get("related_industries") or [])}
    verticals.sort(key=lambda v: (order.get(f"/industries/{v['slug']}/", 99), v["slug"]))
    return hub, verticals


def build_blog_posts_for_sitemap():
    posts = []
    for md_path in sorted(blog.CONTENT_DIR.glob("*.md")):
        meta, _ = blog.parse_frontmatter(md_path.read_text(encoding="utf-8"))
        if meta.get("draft") is True:
            continue
        meta["slug"] = meta.get("slug") or md_path.stem
        posts.append(meta)
    posts.sort(key=lambda p: str(p.get("published_at") or ""), reverse=True)
    return posts


def main():
    hub, verticals = load_pages()
    by_url = {f"/industries/{v['slug']}/": v for v in verticals}

    for v in verticals:
        slug = v["slug"]
        canonical = f"{SITE_URL}/industries/{slug}/"
        image = absolute(v.get("og_image") or v.get("hero_image") or f"/assets/industries/{slug}-ai-workflow.png")
        body_html = blog.markdown_to_html(strip_leading_h1(v["_body"]))
        ld = [service_ld(v, canonical, image)]
        if v.get("faqs"):
            ld.append(faq_ld(v["faqs"]))
        ld.append(breadcrumb_ld([("Home", f"{SITE_URL}/"), ("Industries", f"{SITE_URL}/industries/"),
                                 (v.get("industry_name") or v["title"], canonical)]))
        crumb = ('<nav class="industry-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> '
                 '<a href="/industries/">Industries</a> <span>/</span> '
                 f'<span aria-current="page">{html.escape(v.get("industry_name") or v["title"])}</span></nav>')
        page = render_page(v, body_html, canonical=canonical, image=image, ld_blocks=ld,
                           eyebrow=f"{v.get('industry_name') or 'Industry'} · Updated {v.get('last_updated') or blog.TODAY}",
                           breadcrumb_html=crumb, extra_after=related_html(v, by_url))
        out = OUT_DIR / slug
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(page, encoding="utf-8")

    if hub:
        canonical = f"{SITE_URL}/industries/"
        image = absolute(hub.get("og_image") or hub.get("hero_image") or "/assets/img/avatar.webp")
        body_html = blog.markdown_to_html(strip_leading_h1(hub["_body"]))
        body_html = insert_cards(body_html, render_cards(verticals))
        ld = [{
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": hub["title"],
            "description": hub.get("meta_description") or "",
            "url": canonical,
            "mainEntity": {
                "@type": "ItemList",
                "itemListElement": [
                    {"@type": "ListItem", "position": n + 1, "name": v["title"], "url": f"{SITE_URL}/industries/{v['slug']}/"}
                    for n, v in enumerate(verticals)
                ],
            },
        }, service_ld(hub, canonical, image)]
        if hub.get("faqs"):
            ld.append(faq_ld(hub["faqs"]))
        ld.append(breadcrumb_ld([("Home", f"{SITE_URL}/"), ("Industries", canonical)]))
        crumb = ('<nav class="industry-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> '
                 '<span aria-current="page">Industries</span></nav>')
        page = render_page(hub, body_html, canonical=canonical, image=image, ld_blocks=ld,
                           eyebrow=f"Industries · Updated {hub.get('last_updated') or blog.TODAY}",
                           breadcrumb_html=crumb, extra_after=related_html(hub, by_url, hub=True))
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        (OUT_DIR / "index.html").write_text(page, encoding="utf-8")

    blog.write_sitemap(build_blog_posts_for_sitemap())
    print(f"Built /industries/ ({'hub + ' if hub else ''}{len(verticals)} vertical pages) and updated sitemap.xml")


if __name__ == "__main__":
    main()
