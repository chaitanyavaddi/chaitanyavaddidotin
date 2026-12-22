#!/usr/bin/env python3
"""Static builder for /work/, all 12 /work/<slug>/ case studies, and /hire-freelance-ai-developer-india/."""

import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_blog as blog  # noqa: E402

ROOT = blog.ROOT
SITE_URL = blog.SITE_URL
WORK_OUT = ROOT / "work"
HIRE_OUT = ROOT / "hire-freelance-ai-developer-india"
CSS_VERSION = "20261222b"
CAL_URL = "https://cal.com/chaitanyavaddi/project-enquiry"
MILLER_VIDEO_URL = "https://pz-miller.b-cdn.net/miller-commercial.mp4"
GALLERY_MANIFEST = Path("/workspace/cg19/gallery-manifest.json")
GALLERY_DIR = ROOT / "assets" / "work" / "gallery"

PROJECTS = [
    {
        "num": "01",
        "slug": "medha-lms",
        "ai_terms": ['LLM Integration', 'GPT-4o mini', 'AI Learning Tools'],
        "name": "Medha LMS",
        "client": "Medha EduTech & Digital Medha",
        "year": "2026",
        "region": "Hyderabad, India",
        "categories": ["ai", "saas"],
        "tags": ["AI LMS", "DJANGO", "HTMX", "NDA"],
        "metric": "3-4 CR INR TURNOVER",
        "external_url": "",
        "external_label": "Hosted internally (Signed NDA)",
        "public_note": "Public client sites: medhaedutech.com and digitalmedha.in",
        "image": "/assets/work/01-medha-lms.png",
        "image_alt": "Medha LMS Coding Labs IDE displayed on a studio monitor",
        "one_liner": "AI-powered trainer portal, student portal, and learning tools serving thousands of users with fully digitalized operations.",
        "intro": "Built the complete AI-powered trainer portal, student portal, and internal operations suite for Medha EduTech and Digital Medha, digitalizing day-to-day institute workflows for thousands of learners.",
        "challenges": "Training operations, trainer workflows, and student learning tools were fragmented across manual spreadsheets and disconnected software, slowing down batch execution as enrollment scaled.",
        "strategy": "Architected a unified, server-rendered Django and HTMX platform with embedded AI trainer and student tools, role-based portals, and fast page transitions designed to run reliably at scale.",
        "stack_text": "Python, Django, HTMX, PostgreSQL, AI Tools. Hosted internally under a signed NDA.",
        "stack_pills": ["Python", "Django", "HTMX", "PostgreSQL", "AI Tools"],
        "impact": "Serves thousands of active users and digitalized core operations for a training group generating 3 to 4 Cr INR in annual turnover.",
        "schema_type": "CreativeWork",
    },
    {
        "num": "02",
        "slug": "certa-ai-agents",
        "ai_terms": ['AI Agents', 'Multi-Agent Orchestration', 'LLM Orchestration', 'AWS Bedrock', 'Slack Agents'],
        "name": "Certa AI On-Call & Agent Platform",
        "client": "Certa (certa.ai)",
        "year": "2025-2026",
        "region": "Enterprise SaaS (US / Global)",
        "categories": ["ai"],
        "tags": ["AI AGENTS", "AWS BEDROCK", "SLACK"],
        "metric": "10S OF HRS SAVED / WK",
        "external_url": "https://certa.ai",
        "external_label": "certa.ai ->",
        "image": "/assets/work/02-certa-ai-agents.png",
        "image_alt": "Certa enterprise platform displayed on a dark studio monitor",
        "one_liner": "On-call issue reduction agents, Slack-based multi-agent orchestration on AWS Bedrock, and a tunnel runner for internal engineering teams.",
        "intro": "Built production AI agents for Certa to reduce on-call engineering load, orchestrate multi-agent workflows directly from Slack on AWS Bedrock, and run internal engineering tasks via a dedicated tunnel runner.",
        "challenges": "On-call engineers lost hours every week triaging repetitive alerts, checking logs across environments, and coordinating routine internal engineering tasks manually.",
        "strategy": "Designed a Slack-native multi-agent orchestration layer powered by AWS Bedrock, paired with a secure tunnel runner so internal teams could dispatch specialist agents without leaving Slack.",
        "stack_text": "Python, AWS Bedrock, Slack API, Multi-Agent Orchestration, Tunnel Runner.",
        "stack_pills": ["Python", "AWS Bedrock", "Slack API", "Multi-Agent Orchestration", "Tunnel Runner"],
        "impact": "Saves tens of engineering hours every week and multiplies internal engineering capacity without adding headcount.",
        "schema_type": "CreativeWork",
    },
    {
        "num": "03",
        "slug": "tunnilo",
        "ai_terms": ['AI Agents', 'Multi-Agent Orchestration', 'CrewAI', 'Tool Calling', 'MCP Integrations', 'Knowledge Retrieval', 'Human-in-the-Loop', 'Structured Workflows'],
        "name": "Tunnilo",
        "client": "Open-Source Product",
        "year": "2026",
        "region": "Global",
        "categories": ["ai", "saas"],
        "tags": ["MULTI-AGENT", "CREWAI", "HUMAN-IN-LOOP"],
        "metric": "1,500+ INTEGRATIONS",
        "external_url": "https://github.com/chaitanyavaddi/tunnilo",
        "external_label": "github.com/chaitanyavaddi/tunnilo ->",
        "image": "/assets/work/03-tunnilo.png",
        "image_alt": "Tunnilo open-source multi-agent repository on a MacBook",
        "one_liner": "Multi-tenant Slack agentic platform where teams own their agents, orgs own governance, and sensitive actions wait for human approval.",
        "intro": "Tunnilo is an open-source multi-tenant agentic platform where work arrives in Slack, specialist CrewAI agents pick it up, and sensitive external actions pause for explicit human approval.",
        "challenges": "Most agent prototypes fail in production because they lack multi-tenant isolation, approval gates for sensitive write actions, and reliable background execution with audit logs.",
        "strategy": "Built a clean Django and CrewAI control plane with async django-q2 workers, Composio integration for 1,500+ tools, per-organization governance, and immutable execution history.",
        "stack_text": "Python 3.12, Django, CrewAI, django-q2, Composio, Slack, Tailwind CSS.",
        "stack_pills": ["Python 3.12", "Django", "CrewAI", "django-q2", "Composio", "Slack", "Tailwind CSS"],
        "impact": "Publicly verifiable architecture (docs/architecture.md) demonstrating production multi-tenant agent governance, tool calling, and human-in-the-loop approvals.",
        "schema_type": "SoftwareSourceCode",
    },
    {
        "num": "04",
        "slug": "miller",
        "ai_terms": ['Voice AI', 'Speech-to-Text', 'LLM Integration', 'Structured Outputs', 'LLM Cost Optimization'],
        "name": "Miller",
        "client": "Live SaaS Product",
        "year": "2026",
        "region": "Global",
        "categories": ["ai", "saas"],
        "tags": ["VOICE AI", "LLM COST CONTROL", "DJANGO 6"],
        "metric": "PER-USER AI BUDGETS",
        "external_url": "https://miller.so",
        "external_label": "miller.so ->",
        "image": "/assets/work/04-miller.png",
        "image_alt": "Miller voice AI workspace on a dark studio display",
        "video": MILLER_VIDEO_URL,
        "one_liner": "Quiet daily todo and calendar workspace with Groq Whisper voice AI, OpenRouter structured decisioning, and per-user LLM spend budgets.",
        "intro": "Miller is a calm daily todo and calendar workspace built to capture voice notes fast via Groq Whisper and turn unstructured thoughts into scheduled actions using OpenRouter.",
        "challenges": "Consumer AI apps often suffer from bloated UIs and unpredictable LLM API bills when power users run heavy voice and structured extraction workflows.",
        "strategy": "Engineered a fast Django 6 and HTMX 4 interface backed by async django-q2 workers and built-in per-user AI spend budgets to keep inference costs predictable.",
        "stack_text": "Python 3.12, Django 6, HTMX 4, PostgreSQL, django-q2, Groq Whisper, OpenRouter.",
        "stack_pills": ["Python 3.12", "Django 6", "HTMX 4", "PostgreSQL", "django-q2", "Groq Whisper", "OpenRouter"],
        "impact": "Live production SaaS demonstrating real-time voice transcription, structured LLM decisioning, and deterministic per-user cost guardrails.",
        "schema_type": "CreativeWork",
    },
    {
        "num": "05",
        "slug": "align-technology-emit",
        "name": "Align Technology: EMIT",
        "client": "Align Technology (aligntech.com)",
        "year": "2024",
        "region": "Enterprise Global (US HQ)",
        "categories": ["qa"],
        "tags": ["PYTHON", "BROWSER + API QA", "ENTERPRISE"],
        "metric": "40%+ BUGS PREVENTED",
        "external_url": "https://aligntech.com",
        "external_label": "aligntech.com ->",
        "image": "/assets/work/05-align-technology-emit.png",
        "image_alt": "Align Technology desktop platform on a MacBook",
        "one_liner": "Python-based browser and API test automation framework (EMIT) that stopped at least 40% of bugs from leaking into production.",
        "intro": "Built EMIT for Align Technology, a unified Python browser and API test automation framework designed to catch regressions before enterprise releases reached production.",
        "challenges": "Manual release verification across complex clinical web portals and backend APIs allowed regressions to slip into production cycles.",
        "strategy": "Designed a modular Python framework combining browser end-to-end checks with API contract verification directly inside CI/CD release gates.",
        "stack_text": "Python, Browser Automation, API Testing, CI/CD.",
        "stack_pills": ["Python", "Browser Automation", "API Testing", "CI/CD"],
        "impact": "Prevented at least 40% of bugs from leaking into production across enterprise releases.",
        "schema_type": "CreativeWork",
    },
    {
        "num": "06",
        "slug": "nescent-seafood",
        "name": "Nescent Seafood",
        "client": "Nescent Seafood (New Jersey, USA)",
        "year": "2026",
        "region": "New Jersey, USA",
        "categories": ["saas"],
        "tags": ["FULL-STACK", "DJANGO", "SMS OTP"],
        "metric": "LIVE NJ STOREFRONT",
        "external_url": "",
        "external_label": "Live NJ Operations",
        "image": "/assets/work/06-nescent-seafood.png",
        "image_alt": "Nescent Seafood pre-order storefront displayed on a MacBook",
        "one_liner": "Full-stack seafood pre-order storefront, phone OTP checkout, live inventory verification, and staff shipment operations for New Jersey customers.",
        "intro": "Built a three-role commerce and logistics web application for Nescent Seafood in New Jersey covering customer pre-orders, store admin shipment ops, and delivery partner routes.",
        "challenges": "Taking seafood orders over phone calls and text messages caused manual stock errors, missed pickup windows, and slow delivery coordination.",
        "strategy": "Shipped a mobile-first Django and HTMX storefront with standardized 500 g packs, live stock verification in the cart, passwordless SMS OTP sign-in, and dedicated admin and driver views.",
        "stack_text": "Python, Django, HTMX, PostgreSQL, SMS OTP.",
        "stack_pills": ["Python", "Django", "HTMX", "PostgreSQL", "SMS OTP"],
        "impact": "Replaced manual phone-and-message ordering with a live storefront and three-role operations workflow serving New Jersey customers.",
        "schema_type": "CreativeWork",
    },
    {
        "num": "07",
        "slug": "hymnote",
        "name": "Hymnote",
        "client": "Solo SaaS Product",
        "year": "2025-2026",
        "region": "Global",
        "categories": ["saas"],
        "tags": ["MULTI-TENANT", "DJANGO", "CUSTOM DOMAINS"],
        "metric": "LIVE GLOBAL SAAS",
        "external_url": "https://hymnote.com",
        "external_label": "hymnote.com ->",
        "image": "/assets/work/07-hymnote.png",
        "image_alt": "Hymnote multi-tenant publishing platform displayed on an iPhone",
        "one_liner": "Free Christian blogging platform with custom domain routing per writer, Discover feed, and automated SEO sitemaps.",
        "intro": "Hymnote is a multi-tenant publishing platform built for writers to publish devotionals, testimonies, and reflections on their own custom domains with zero setup friction.",
        "challenges": "Non-technical writers struggled with hosting, SSL certificates, and search indexing when trying to run an independent blog.",
        "strategy": "Built multi-tenant custom domain routing, automated XML sitemaps, and a curated Discover feed on Django, HTMX, PostgreSQL, Dokploy, and Cloudflare.",
        "stack_text": "Python, Django, HTMX, PostgreSQL, Dokploy, Cloudflare.",
        "stack_pills": ["Python", "Django", "HTMX", "PostgreSQL", "Dokploy", "Cloudflare"],
        "impact": "Live global SaaS running fast, clean publishing workspaces with automated SEO and custom domains out of the box.",
        "schema_type": "CreativeWork",
    },
    {
        "num": "08",
        "slug": "ultimate-fencing-academy",
        "name": "Ultimate Fencing Academy",
        "client": "Ultimate Fencing Academy (Dayton, NJ)",
        "year": "2025-2026",
        "region": "New Jersey, USA",
        "categories": ["saas"],
        "tags": ["CONVERSION SITE", "LOCAL SEO", "CLOUDFLARE"],
        "metric": "TRIAL CLASS BOOKINGS",
        "external_url": "https://ultimatefencingacademy.com",
        "external_label": "ultimatefencingacademy.com ->",
        "image": "/assets/work/08-ultimate-fencing-academy.png",
        "image_alt": "Ultimate Fencing Academy website on a MacBook",
        "one_liner": "Fast, mobile-first website for an Olympic-trained fencing academy in Middlesex County, New Jersey, turning parent searches into booked trials.",
        "intro": "Designed and deployed a conversion-focused marketing and trial-booking site for Ultimate Fencing Academy in Dayton, New Jersey.",
        "challenges": "Parents searching on mobile needed immediate clarity on age programs, schedules, coaching credentials, and a friction-free way to book a free trial class.",
        "strategy": "Built a high-speed, mobile-first site deployed on Cloudflare Pages with clear local SEO structure and prominent trial booking calls to action.",
        "stack_text": "HTML/CSS, Cloudflare Pages, Local SEO, Mobile-First Performance.",
        "stack_pills": ["HTML/CSS", "Cloudflare Pages", "Local SEO", "Mobile-First Performance"],
        "impact": "Live local acquisition engine turning Middlesex County parent searches directly into booked trial classes.",
        "schema_type": "CreativeWork",
    },
    {
        "num": "09",
        "slug": "rocketlane",
        "name": "Rocketlane",
        "client": "Rocketlane (rocketlane.com)",
        "year": "2022",
        "region": "B2B SaaS (US / India)",
        "categories": ["qa"],
        "tags": ["QA AUTOMATION", "FRAMEWORK DESIGN", "SAAS"],
        "metric": "~30% OF SUITE BUILT",
        "external_url": "https://rocketlane.com",
        "external_label": "rocketlane.com ->",
        "image": "/assets/work/09-rocketlane.png",
        "image_alt": "Rocketlane customer onboarding platform on a studio display",
        "one_liner": "Contributed to test automation framework architecture and core suite implementation, delivering roughly 30% of the overall automation.",
        "intro": "Contributed to Rocketlane's test automation framework design and core regression suite for their customer onboarding B2B SaaS platform.",
        "challenges": "Rapidly shipping features across customer portals, project templates, and billing workflows required reliable automated regression coverage without flaky runs.",
        "strategy": "Helped architect modular page objects, reusable API test fixtures, and isolated workspace test data for parallel CI execution.",
        "stack_text": "Test Automation, Framework Architecture, API & UI QA, CI/CD.",
        "stack_pills": ["Test Automation", "Framework Architecture", "API & UI QA", "CI/CD"],
        "impact": "Authored and delivered roughly 30% of the overall automation suite supporting confident SaaS releases.",
        "schema_type": "CreativeWork",
    },
    {
        "num": "10",
        "slug": "telenet-belgium",
        "name": "Telenet Belgium",
        "client": "Telenet (telenet.be)",
        "year": "2020",
        "region": "Belgium (Europe)",
        "categories": ["qa"],
        "tags": ["TELECOM QA", "NETCRACKER", "PEGA"],
        "metric": "OSS PARTNER QA",
        "external_url": "https://www.telenet.be",
        "external_label": "telenet.be ->",
        "image": "/assets/work/10-telenet-belgium.png",
        "image_alt": "Telenet Belgium web platform on a dark studio display",
        "one_liner": "Automated QA workflows validating telecom OSS partner integrations across Netcracker, Pega, and enterprise partner systems.",
        "intro": "Contributed to automating Telenet Belgium's QA process testing complex telecom OSS partner integrations across Netcracker and Pega.",
        "challenges": "Validating subscriber provisioning and case handoffs across multiple enterprise telecom vendors manually was slow and error-prone.",
        "strategy": "Built automated integration test workflows covering order handshakes, catalog syncs, and partner SLA flows across Netcracker and Pega interfaces.",
        "stack_text": "QA Automation, Telecom OSS Integrations, Netcracker, Pega.",
        "stack_pills": ["QA Automation", "Telecom OSS Integrations", "Netcracker", "Pega"],
        "impact": "Accelerated integration verification across Telenet's European telecom partner ecosystem.",
        "schema_type": "CreativeWork",
    },
    {
        "num": "11",
        "slug": "scopy",
        "name": "Scopy",
        "client": "Healthcare SaaS (scopy.in)",
        "year": "2024-2025",
        "region": "India",
        "categories": ["saas"],
        "tags": ["FASTAPI", "POSTGRESQL", "HEALTHCARE ERP"],
        "metric": "ACTIVE CLINIC ERP",
        "external_url": "https://scopy.in",
        "external_label": "scopy.in ->",
        "image": "/assets/work/11-scopy.png",
        "image_alt": "Scopy healthcare ERP app displayed on an iPhone",
        "one_liner": "Doctor ERP and online/in-clinic consultation platform running in active medical clinics.",
        "intro": "Built Scopy, a Doctor ERP and online plus in-clinic consultation platform engineered on FastAPI and PostgreSQL.",
        "challenges": "Clinics needed one reliable platform to manage doctor availability, patient bookings, and both online and in-person consultations without slow legacy software.",
        "strategy": "Designed a clean FastAPI backend with PostgreSQL relational modeling for appointments, doctor profiles, and clinical workflows.",
        "stack_text": "Python, FastAPI, PostgreSQL.",
        "stack_pills": ["Python", "FastAPI", "PostgreSQL"],
        "impact": "Running in active medical clinics handling live doctor bookings and patient consultations.",
        "schema_type": "CreativeWork",
    },
    {
        "num": "12",
        "slug": "fasterry",
        "name": "Fasterry",
        "client": "Open-Source Python Tooling",
        "year": "2024-2025",
        "region": "Global",
        "categories": ["saas"],
        "tags": ["FASTAPI", "OPEN SOURCE", "DOCKER"],
        "metric": "PRODUCTION STARTER",
        "external_url": "https://github.com/chaitanyavaddi/fasterry",
        "external_label": "github.com/chaitanyavaddi/fasterry ->",
        "image": "/assets/work/12-fasterry.png",
        "image_alt": "Fasterry open-source FastAPI starter repository on a MacBook",
        "one_liner": "Open-source FastAPI boilerplate with authentication, admin interface, and Docker setup for teams staying in Python.",
        "intro": "Fasterry is an open-source FastAPI starter template built for teams that want clean layered architecture, authentication, an admin interface, and Docker ready from day one.",
        "challenges": "Engineering teams starting new FastAPI services repeatedly lose weeks wiring auth, admin panels, database migrations, and container builds from scratch.",
        "strategy": "Packaged a clean, opinionated Python project structure with ready-to-run auth guards, admin UI, service layers, and Docker Compose orchestration.",
        "stack_text": "Python, FastAPI, Docker, Authentication & Admin.",
        "stack_pills": ["Python", "FastAPI", "Docker", "Authentication & Admin"],
        "impact": "Publicly available open-source boilerplate helping Python teams launch structured FastAPI backends faster.",
        "schema_type": "SoftwareSourceCode",
    },
]

HIRE_FAQS = [
    (
        "How much does it cost to hire you for a fixed-price AI project?",
        "Focused AI workflow sprints and single-agent automations start at $2,000 fixed price and ship in 1 to 2 weeks. Larger custom AI applications and multi-agent platforms are quoted at a fixed price after a free 20-minute scoping call, typically delivered in 4 to 6 weeks with milestone-based payments.",
    ),
    (
        "Do I own the code and IP from day one?",
        "Yes. Every line of code is committed directly into your GitHub repository from the first week. You own 100% of the source code, prompts, workflows, and cloud accounts with zero lock-in.",
    ),
    (
        "How do you handle time zones for US and UK clients?",
        "I am based in Hyderabad, India (UTC+5:30) and keep daily overlap hours for US Eastern mornings and European afternoons. You also get weekly live staging demos and concise async updates in Slack so nothing ever blocks.",
    ),
    (
        "How do you make sure AI agents are reliable in production?",
        "I build production guardrails into every agent: human-in-the-loop approval gates for sensitive write actions, structured tool-call schemas and structured outputs, automatic retries and fallbacks, full execution audit logs, automated test suites, LLM evals and regression checks on prompts and agent behavior, and per-user LLM spend budgets so API bills never spike unexpectedly.",
    ),
    (
        "Can you work under an NDA?",
        "Yes. I regularly work under signed NDAs for US, European, and Indian clients, including internal enterprise engineering tools and private client portals.",
    ),
    (
        "How do we get started?",
        "Book a free 20-minute build plan call at https://cal.com/chaitanyavaddi/project-enquiry or email hellochaitanyavaddi@gmail.com with a short note on what you want to build. You will receive a clear written scope, timeline, and fixed-price quote within 24 hours.",
    ),
    (
        "Can you build a RAG knowledge assistant on our company documents?",
        "Yes. I build production RAG (retrieval-augmented generation) assistants that ingest your PDFs, docs, and knowledge bases, split them into chunks, and retrieve the right passages with hybrid keyword and vector search on vector databases such as pgvector, Pinecone, or Qdrant. Answers are grounded in your sources with citations, which reduces hallucinations, and access rules keep each user or organization limited to the documents they are allowed to see.",
    ),
    (
        "Do you build AI agents with tool calling and MCP integrations?",
        "Yes. I build AI agents and multi-agent workflows that use tool calling and function calling to act across Slack, email, CRMs, ERPs, and internal APIs, including MCP (Model Context Protocol) servers and tool integrations. Sensitive actions pause for human-in-the-loop approval, and every run is logged for audit.",
    ),
    (
        "Which LLMs and AI models do you work with?",
        "I integrate OpenAI models (GPT-4o, GPT-4o mini, and the o-series), Anthropic Claude, and Google Gemini, often routed through OpenRouter or AWS Bedrock so you can switch models without a rewrite. I pick the model per task, then use evals, structured outputs, and token cost optimization to keep quality high and costs predictable.",
    ),
]


def ld_script(obj):
    raw = json.dumps(obj, indent=2, ensure_ascii=False).replace("<" + "/", "<" + "\\/")
    return '  <script type="application/ld+json">\n' + raw + '\n  </script>'


def breadcrumb_ld(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": url}
            for i, (name, url) in enumerate(items)
        ],
    }


def header_html(active=""):
    def cls(key):
        return ' class="active"' if active == key else ""

    return f"""<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="/">
      <img class="brand-avatar" src="/assets/img/avatar-96.webp" alt="" width="30" height="30">
      <span>Chaitanya Vaddi</span>
    </a>
    <nav class="nav-links" aria-label="Primary">
      <a href="/work/"{cls("work")}>Work</a>
      <a href="/services"{cls("services")}>Services</a>
      <a href="/industries/"{cls("industries")}>Industries</a>
      <a href="/about"{cls("about")}>About</a>
      <a href="/blog/"{cls("blog")}>Blog</a>
      <a href="/contact"{cls("contact")}>Contact</a>
    </nav>
    <div class="header-actions">
      <a class="header-email" href="mailto:hellochaitanyavaddi@gmail.com">Email</a>
      <a class="btn btn-primary" href="{CAL_URL}" target="_blank" rel="noopener">Get a build plan</a>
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
    <a class="btn btn-primary" href="{CAL_URL}" target="_blank" rel="noopener" style="width:100%;text-align:center;">Get a build plan</a>
  </div>
</header>"""


def load_galleries():
    """Map slug -> gallery items with site-relative paths, dimensions, captions, and alt text."""
    if not GALLERY_MANIFEST.exists():
        return {}
    manifest = json.loads(GALLERY_MANIFEST.read_text(encoding="utf-8"))
    out = {}
    for slug, entry in manifest.items():
        items = []
        for g in entry.get("gallery", []):
            name = Path(g["file"]).name
            local = GALLERY_DIR / slug / name
            if not local.exists():
                raise SystemExit(f"Missing gallery image: {local}")
            caption = g.get("caption", "").replace("\u2014", ", ").replace("\u2013", "-")
            alt = g.get("alt", "").replace("\u2014", ", ").replace("\u2013", "-")
            w, h = image_size(local)
            items.append({"src": f"/assets/work/gallery/{slug}/{name}", "caption": caption, "alt": alt, "w": w, "h": h})
        out[slug] = items
    return out


def image_size(path):
    """Read PNG width/height from the IHDR chunk so the builder needs no image library."""
    data = path.read_bytes()[:24]
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return 1600, 1000
    return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")


GALLERIES = {}


def work_webp(png_path):
    """Return WebP path for a work mockup or gallery PNG if the .webp file exists on disk."""
    if png_path.endswith(".png"):
        cand = png_path[:-4] + ".webp"
        if (ROOT / cand.lstrip("/")).exists():
            return cand
    return png_path


def work_srcset(png_path):
    """Return srcset + sizes attributes for a 1600w work card mockup."""
    w = work_webp(png_path)
    if png_path.endswith(".png"):
        w800 = png_path[:-4] + "-800.webp"
        if (ROOT / w800.lstrip("/")).exists():
            return f' srcset="{w800} 800w, {w} 1600w" sizes="(max-width: 640px) calc(100vw - 48px), (max-width: 1024px) calc(50vw - 40px), 560px"'
    return ""


def render_gallery(p):
    items = GALLERIES.get(p["slug"]) or []
    if not items:
        return ""
    figs = []
    for it in items:
        figs.append(f"""          <figure class="case-gallery-item">
            <button class="case-gallery-btn" type="button" data-zoom-src="{html.escape(work_webp(it['src']))}" data-zoom-alt="{html.escape(it['alt'])}" aria-label="Enlarge: {html.escape(it['caption'])}">
              <img src="{html.escape(work_webp(it['src']))}" alt="{html.escape(it['alt'])}" width="{it['w']}" height="{it['h']}" loading="lazy" decoding="async">
            </button>
            <figcaption>{html.escape(it['caption'])}</figcaption>
          </figure>""")
    return f"""        <section class="case-gallery" aria-label="{html.escape(p['name'])} screenshots">
          <div class="case-gallery-head">
            <h3>Screenshots</h3>
            <span class="case-gallery-hint">Click to enlarge</span>
          </div>
          <div class="case-gallery-grid">
{chr(10).join(figs)}
          </div>
        </section>"""


LIGHTBOX_HTML = """<div class="lightbox" data-lightbox role="dialog" aria-modal="true" aria-label="Screenshot preview">
  <button class="lightbox-close" type="button" data-lightbox-close>Close</button>
  <img data-lightbox-img src="" alt="Screenshot preview">
</div>"""


def render_head(title, desc, canonical, og_image, ld_blocks):
    ld_html = "\n".join(ld_script(b) for b in ld_blocks)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{html.escape(canonical)}">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
  <link rel="icon" type="image/png" sizes="64x64" href="/assets/img/favicon-64.png">
  <link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{html.escape(canonical)}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:image" content="{html.escape(og_image)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(desc)}">
  <meta name="twitter:image" content="{html.escape(og_image)}">
  <link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/jetbrains-mono-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/style.css?v={CSS_VERSION}">
{blog.GA4_SNIPPET}
{ld_html}
</head>"""


def render_work_index():
    canonical = f"{SITE_URL}/work/"
    og_image = f"{SITE_URL}/assets/work/01-medha-lms.png"
    title = "Best of 50+ Projects | AI Agents, Full-Stack SaaS & QA | Chaitanya Vaddi"
    desc = "12 featured case studies from 50+ shipped projects: AI engineering work such as AI agents, multi-agent platforms, voice AI, and LLM-powered products, plus full-stack SaaS on Django and FastAPI, and enterprise QA frameworks."

    item_list = []
    for i, p in enumerate(PROJECTS, start=1):
        entry = {
            "@type": "ListItem",
            "position": i,
            "url": f"{SITE_URL}/work/{p['slug']}/",
            "item": {
                "@type": p["schema_type"],
                "name": p["name"],
                "description": p["one_liner"],
                "url": f"{SITE_URL}/work/{p['slug']}/",
                "image": f"{SITE_URL}{p['image']}",
                "author": {"@type": "Person", "name": "Chaitanya Vaddi", "url": f"{SITE_URL}/"},
            },
        }
        item_list.append(entry)

    ld_blocks = [
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": "Best of 50+ Projects",
            "description": desc,
            "url": canonical,
            "author": {"@type": "Person", "name": "Chaitanya Vaddi", "url": f"{SITE_URL}/"},
            "mainEntity": {
                "@type": "ItemList",
                "numberOfItems": len(PROJECTS),
                "itemListElement": item_list,
            },
        },
        breadcrumb_ld([("Home", f"{SITE_URL}/"), ("Work", canonical)]),
    ]

    cards = []
    for p in PROJECTS:
        slug_url = f"/work/{p['slug']}/"
        tags_html = "".join(f"<span>[{html.escape(t)}]</span>" for t in p["tags"])
        cats = " ".join(p["categories"])
        if p.get("video"):
            media_html = f"""<video preload="none" class="work-card-video" autoplay muted loop playsinline poster="{html.escape(work_webp(p['image']))}" width="1600" height="1067" aria-label="{html.escape(p['image_alt'])}">
              <source data-src="{html.escape(p['video'])}" type="video/mp4">
            </video>
            <img class="work-video-fallback" src="{html.escape(work_webp(p['image']))}" alt="{html.escape(p['image_alt'])}" width="1600" height="1067" loading="lazy" decoding="async"{work_srcset(p['image'])}>"""
        else:
            loading = "eager" if p["num"] in ("01", "02") else "lazy"
            media_html = f'<img src="{html.escape(work_webp(p["image"]))}" alt="{html.escape(p["image_alt"])}" width="1600" height="1067" loading="{loading}" decoding="async"{work_srcset(p["image"])}>'

        cards.append(f"""      <article class="work-card" data-categories="{html.escape(cats)}">
        <a class="work-card-media-link" href="{slug_url}" aria-label="Read {html.escape(p['name'])} case study">
          {media_html}
        </a>
        <div class="work-card-meta">
          <h2 class="work-card-title"><a href="{slug_url}">{html.escape(p['name'])}</a><span class="work-card-year">{html.escape(p['year'])}</span></h2>
          <div class="work-card-tags">
            {tags_html}
            <span class="work-metric">{html.escape(p['metric'])}</span>
          </div>
        </div>
        <p class="work-card-summary">{html.escape(p['one_liner'])}</p>
        <a class="work-card-link" href="{slug_url}">Read case study &rarr;</a>
      </article>""")

    filter_js = """<script>
(function () {
  var buttons = document.querySelectorAll("[data-work-filter]");
  var cards = document.querySelectorAll(".work-card");
  if (!buttons.length || !cards.length) return;
  buttons.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var cat = btn.getAttribute("data-work-filter");
      buttons.forEach(function (b) {
        var active = b === btn;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-pressed", active ? "true" : "false");
      });
      cards.forEach(function (card) {
        var cats = (card.getAttribute("data-categories") || "").split(" ");
        var show = cat === "all" || cats.indexOf(cat) !== -1;
        card.classList.toggle("is-hidden", !show);
      });
    });
  });
})();
</script>"""

    return f"""{render_head(title, desc, canonical, og_image, ld_blocks)}
<body class="page-glow">
{header_html("work")}
<main>
  <section class="work-hero">
    <div class="work-wrap">
      <div class="work-hero-top">
        <span class="work-hero-kicker">Selected Case Studies / 2020 to 2026</span>
        <a class="work-call-pill" href="{CAL_URL}" target="_blank" rel="noopener">
          <span class="work-green-dot" aria-hidden="true"></span>
          <span>BOOK A CALL &rarr;</span>
        </a>
      </div>
      <h1>Best of 50+ Projects</h1>
      <div class="work-hero-bottom">
        <p class="work-hero-lead">Real AI engineering work: AI agents, multi-agent platforms, voice AI, and LLM-powered products, plus full-stack web apps and enterprise QA frameworks shipped for US, European, and Indian teams.</p>
        <div class="work-filter-bar" role="group" aria-label="Filter projects by category">
          <button class="work-filter-btn is-active" type="button" data-work-filter="all" aria-pressed="true">All (12)</button>
          <button class="work-filter-btn" type="button" data-work-filter="ai" aria-pressed="false">AI Agents &amp; Systems</button>
          <button class="work-filter-btn" type="button" data-work-filter="saas" aria-pressed="false">Full-Stack SaaS</button>
          <button class="work-filter-btn" type="button" data-work-filter="qa" aria-pressed="false">Enterprise QA</button>
        </div>
      </div>
    </div>
  </section>

  <section class="work-grid-section">
    <div class="work-wrap">
      <div class="work-grid">
{chr(10).join(cards)}
      </div>

      <div class="work-bottom-cta">
        <div>
          <h2>Need an AI system or custom app shipped in weeks?</h2>
          <p>Work directly with one senior engineer. Fixed-scope AI workflow sprints start at $2,000 with full GitHub repository and IP ownership from day one.</p>
        </div>
        <div class="work-bottom-cta-actions">
          <a class="btn btn-primary btn-lg" href="{CAL_URL}" target="_blank" rel="noopener">Book a 20-minute build call</a>
          <a class="btn btn-secondary btn-lg" href="/hire-freelance-ai-developer-india/">Fixed-price AI hiring guide</a>
        </div>
      </div>
    </div>
  </section>
</main>
{blog.FOOTER_HTML}
<script src="/assets/js/main.js?v=20261221a" defer></script>
{filter_js}
</body>
</html>
"""


def render_case_study(idx, p):
    canonical = f"{SITE_URL}/work/{p['slug']}/"
    og_image = f"{SITE_URL}{p['image']}"
    title = f"{p['name']} Case Study ({p['year']}) | Chaitanya Vaddi"
    desc = p["one_liner"]

    creative_ld = {
        "@context": "https://schema.org",
        "@type": p["schema_type"],
        "name": p["name"],
        "description": p["one_liner"],
        "url": canonical,
        "image": og_image,
        "dateCreated": p["year"],
        "author": {"@type": "Person", "@id": f"{SITE_URL}/#person", "name": "Chaitanya Vaddi", "url": f"{SITE_URL}/"},
        "keywords": ", ".join(p["stack_pills"] + p.get("ai_terms", [])),
    }
    if p.get("ai_terms"):
        creative_ld["about"] = [{"@type": "Thing", "name": t} for t in p["ai_terms"]]
    if p["external_url"]:
        creative_ld["sameAs"] = p["external_url"]
        if p["schema_type"] == "SoftwareSourceCode":
            creative_ld["codeRepository"] = p["external_url"]
            creative_ld["programmingLanguage"] = "Python"

    ld_blocks = [
        creative_ld,
        breadcrumb_ld([
            ("Home", f"{SITE_URL}/"),
            ("Work", f"{SITE_URL}/work/"),
            (p["name"], canonical),
        ]),
    ]

    if p["external_url"]:
        ext_badge = f'<a class="case-ext-badge" href="{html.escape(p["external_url"])}" target="_blank" rel="noopener">{html.escape(p["external_label"])}</a>'
    else:
        ext_badge = f'<span class="case-ext-badge">{html.escape(p["external_label"])}</span>'

    tags_html = "".join(f"<span>[{html.escape(t)}]</span>" for t in p["tags"])
    ai_terms_html = ""
    if p.get("ai_terms"):
        ai_pills = "".join(f'<span class="pill">{html.escape(t)}</span>' for t in p["ai_terms"])
        ai_terms_html = (
            '        <div class="case-ai-terms">\n'
            '          <span class="hairline-tag">AI engineering</span>\n'
            f'          <div class="pill-list">{ai_pills}</div>\n'
            "        </div>"
        )
    pills_html = "".join(f'<span class="case-stack-pill">{html.escape(s)}</span>' for s in p["stack_pills"])

    if p.get("video"):
        primary_canvas = f"""        <div class="case-canvas-card">
          <video preload="none" class="case-hero-video" autoplay muted loop playsinline controls poster="{html.escape(work_webp(p['image']))}" width="1600" height="1067" aria-label="{html.escape(p['name'])} official product video">
            <source data-src="{html.escape(p['video'])}" type="video/mp4">
          </video>
          <img class="work-video-fallback" src="{html.escape(work_webp(p['image']))}" alt="{html.escape(p['image_alt'])}" width="1600" height="1067"{work_srcset(p['image'])}>
        </div>
        <div class="case-canvas-card">
          <img src="{html.escape(work_webp(p['image']))}" alt="{html.escape(p['image_alt'])}" width="1600" height="1067" loading="lazy" decoding="async"{work_srcset(p['image'])}>
        </div>"""
    else:
        primary_canvas = f"""        <div class="case-canvas-card">
          <img src="{html.escape(work_webp(p['image']))}" alt="{html.escape(p['image_alt'])}" width="1600" height="1067" loading="eager" fetchpriority="high" decoding="async"{work_srcset(p['image'])}>
        </div>"""

    # Two adjacent projects + hire guide
    prev_p = PROJECTS[(idx - 1) % len(PROJECTS)]
    next_p = PROJECTS[(idx + 1) % len(PROJECTS)]
    public_note_html = (
        f'<div class="case-spec-item"><span>Reference</span><strong>{html.escape(p["public_note"])}</strong></div>'
        if p.get("public_note")
        else ""
    )

    return f"""{render_head(title, desc, canonical, og_image, ld_blocks)}
<body class="page-glow">
{header_html("work")}
<main class="case-shell">
  <div class="case-split">
    <aside class="case-sidebar">
      <a class="case-back" href="/work/">&larr; All Work</a>
      <h1>{html.escape(p['name'])}</h1>
      <p class="case-meta-line">{html.escape(p['client'])} / {html.escape(p['year'])} / {html.escape(p['region'])}</p>
      {ext_badge}
      <div class="case-tags">
        {tags_html}
        <span class="work-metric">{html.escape(p['metric'])}</span>
      </div>

      <div class="case-narrative">
        <div class="case-section">
          <h2>01 / Introduction</h2>
          <p>{html.escape(p['intro'])}</p>
        </div>
        <div class="case-section">
          <h2>02 / Challenges</h2>
          <p>{html.escape(p['challenges'])}</p>
        </div>
        <div class="case-section">
          <h2>03 / Strategy</h2>
          <p>{html.escape(p['strategy'])}</p>
        </div>
        <div class="case-section">
          <h2>04 / Architecture &amp; Stack</h2>
          <p>{html.escape(p['stack_text'])}</p>
        </div>
        <div class="case-section">
          <h2>05 / Impact</h2>
          <p>{html.escape(p['impact'])}</p>
        </div>
      </div>

      <div class="case-sticky-cta">
        <p>Need something like this? Book a 20-minute build call.</p>
        <a href="{CAL_URL}" target="_blank" rel="noopener">Book a 20-minute build call &rarr;</a>
      </div>
    </aside>

    <div class="case-canvases">
{primary_canvas}
{render_gallery(p)}
      <div class="case-spec-card">
        <h3>System Overview &amp; Delivery</h3>
        <div class="case-spec-grid">
          <div class="case-spec-item">
            <span>Client</span>
            <strong>{html.escape(p['client'])}</strong>
          </div>
          <div class="case-spec-item">
            <span>Outcome</span>
            <strong class="work-metric">{html.escape(p['metric'])}</strong>
          </div>
          <div class="case-spec-item">
            <span>Region</span>
            <strong>{html.escape(p['region'])}</strong>
          </div>
          <div class="case-spec-item">
            <span>Timeline / Year</span>
            <strong>{html.escape(p['year'])}</strong>
          </div>
          {public_note_html}
        </div>
        <div class="case-stack-pills">
          {pills_html}
        </div>
{ai_terms_html}
      </div>
    </div>
  </div>

  <section class="case-related" aria-label="Related case studies">
    <div class="case-related-head">
      <h2>More Shipped Work</h2>
      <a href="/work/">View all 12 case studies &rarr;</a>
    </div>
    <div class="case-related-grid">
      <a class="case-related-card" href="/work/{prev_p['slug']}/">
        <span>{html.escape(prev_p['metric'])}</span>
        <strong>{html.escape(prev_p['name'])}</strong>
        <p>{html.escape(prev_p['one_liner'])}</p>
      </a>
      <a class="case-related-card" href="/work/{next_p['slug']}/">
        <span>{html.escape(next_p['metric'])}</span>
        <strong>{html.escape(next_p['name'])}</strong>
        <p>{html.escape(next_p['one_liner'])}</p>
      </a>
      <a class="case-related-card" href="/hire-freelance-ai-developer-india/">
        <span>STARTING AT $2,000</span>
        <strong>Hire a Freelance AI Developer in India</strong>
        <p>Fixed-price AI workflow sprints and custom AI application builds with 100% repo and IP ownership from day one.</p>
      </a>
    </div>
  </section>
</main>
{blog.FOOTER_HTML}
{LIGHTBOX_HTML}
<script src="/assets/js/main.js?v=20261221a" defer></script>
</body>
</html>
"""


def render_hire_page():
    src_path = Path("/workspace/cg18/deliverables/hire-freelance-ai-developer-india.md")
    raw = src_path.read_text(encoding="utf-8")
    meta, body = blog.parse_frontmatter(raw)

    # Strip the trailing "## Required JSON-LD Schema Block" implementation note from rendered HTML
    cut_marker = "## Required JSON-LD Schema Block"
    if cut_marker in body:
        body = body.split(cut_marker)[0].rstrip()
        if body.endswith("---"):
            body = body[:-3].rstrip()

    # Strip leading H1 since hero renders H1
    lines = body.splitlines()
    if lines and lines[0].startswith("# "):
        body = "\n".join(lines[1:]).lstrip()

    canonical = meta.get("canonical") or f"{SITE_URL}/hire-freelance-ai-developer-india/"
    title = meta.get("title") or "Hire a Freelance AI Developer in India for Fixed-Price AI Projects"
    desc = meta.get("meta_description") or ""
    og_image = f"{SITE_URL}/assets/work/02-certa-ai-agents.png"
    body_html = blog.markdown_to_html(body)

    service_ld = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": "Freelance AI Engineer: RAG, AI Agents, MCP, and LLM Integration",
        "serviceType": ["AI Engineering", "RAG Development", "AI Agent Development", "MCP Development", "LLM Integration", "Voice AI Development", "AI Automation", "Full-Stack AI Application Development"],
        "knowsAbout": ["RAG (Retrieval-Augmented Generation)", "Vector Databases", "AI Agents", "Multi-Agent Orchestration", "MCP (Model Context Protocol)", "Tool Calling", "LLM Evals", "Voice AI"],
        "description": desc,
        "url": canonical,
        "provider": {
            "@type": "Person",
            "@id": f"{SITE_URL}/#person",
            "name": "Chaitanya Vaddi",
            "url": f"{SITE_URL}/",
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Hyderabad",
                "addressRegion": "Telangana",
                "addressCountry": "IN",
            },
        },
        "areaServed": [
            "United States",
            "United Kingdom",
            "Canada",
            "European Union",
            "Worldwide",
        ],
        "offers": {
            "@type": "Offer",
            "priceSpecification": {
                "@type": "PriceSpecification",
                "minPrice": "2000",
                "priceCurrency": "USD",
            },
            "priceCurrency": "USD",
            "description": "Fixed-price AI engineering sprints (RAG assistants, AI agents, MCP and tool-calling integrations, voice AI, workflow automation) starting at $2,000, and scoped custom AI application builds with full GitHub repository and IP ownership from day one.",
            "url": CAL_URL,
        },
    }

    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in HIRE_FAQS
        ],
    }

    ld_blocks = [
        service_ld,
        faq_ld,
        breadcrumb_ld([
            ("Home", f"{SITE_URL}/"),
            ("Hire Freelance AI Developer India", canonical),
        ]),
    ]

    return f"""{render_head(title, desc, canonical, og_image, ld_blocks)}
<body class="page-glow">
{header_html("services")}
<main>
  <section class="subpage-hero">
    <div class="container">
      <nav class="industry-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">Hire Freelance AI Developer India</span></nav>
      <span class="section-eyebrow">Freelance AI Engineer · Fixed-Price AI Development · Hyderabad, India (UTC+5:30)</span>
      <h1>Hire a Freelance AI Engineer in India for RAG, AI Agents, and Fixed-Price AI Projects</h1>
      <p>{html.escape(desc)}</p>
      <div class="hero-cta-row" style="margin-top:20px;">
        <a class="btn btn-primary btn-lg" href="{CAL_URL}" target="_blank" rel="noopener">Book a free 20-minute build call</a>
        <a class="btn btn-secondary btn-lg" href="/work/">See 12 featured case studies &rarr;</a>
      </div>
    </div>
  </section>
  <section class="section section-tight">
    <div class="container">
      <article class="prose">
        {body_html}
      </article>
      <div class="cta-box" style="margin-top:56px;">
        <div>
          <h2>Leave with a written scope and fixed-price quote in 24 hours.</h2>
          <p>Book a free 20-minute build plan call or email your project brief. You own the GitHub repository, prompts, cloud infrastructure, and IP from day one.</p>
        </div>
        <div class="cta-actions">
          <a class="btn btn-primary btn-lg" href="{CAL_URL}" target="_blank" rel="noopener">Book a free 20-minute build call</a>
          <a class="btn btn-secondary btn-lg" href="mailto:hellochaitanyavaddi@gmail.com">Email project brief</a>
        </div>
      </div>
    </div>
  </section>
</main>
{blog.FOOTER_HTML}
<script src="/assets/js/main.js?v=20261221a" defer></script>
</body>
</html>
"""


def main():
    global GALLERIES
    GALLERIES = load_galleries()
    WORK_OUT.mkdir(parents=True, exist_ok=True)
    (WORK_OUT / "index.html").write_text(render_work_index(), encoding="utf-8")

    for i, p in enumerate(PROJECTS):
        out = WORK_OUT / p["slug"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(render_case_study(i, p), encoding="utf-8")

    HIRE_OUT.mkdir(parents=True, exist_ok=True)
    (HIRE_OUT / "index.html").write_text(render_hire_page(), encoding="utf-8")

    # Rebuild blog posts for sitemap writer
    posts = []
    for md_path in sorted(blog.CONTENT_DIR.glob("*.md")):
        meta, _ = blog.parse_frontmatter(md_path.read_text(encoding="utf-8"))
        if meta.get("draft") is True:
            continue
        meta["slug"] = meta.get("slug") or md_path.stem
        posts.append(meta)
    posts.sort(key=lambda p: str(p.get("published_at") or ""), reverse=True)
    blog.write_sitemap(posts)
    print(f"Built /work/ (index + {len(PROJECTS)} case studies), /hire-freelance-ai-developer-india/, and updated sitemap.xml")


if __name__ == "__main__":
    main()
