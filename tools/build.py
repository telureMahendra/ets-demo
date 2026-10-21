#!/usr/bin/env python3
"""Generates the static pages of the Empire SoftTech website.

Run from the repository root:  python tools/build.py

Why a script: every page shares one header and footer, and the project cards
come from data/projects.json. The output is plain .html files at the same
paths as before (index.html, about.html, ...), so URLs never change and the
site still deploys as static files on GitHub Pages. Edit this file or
data/projects.json, then re-run it.
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://empiresofttech.in"
EMAIL = "contact@empiresofttech.in"
PHONE_DISPLAY = "+91 94219 24511"
PHONE_TEL = "+919421924511"
LINKEDIN = "https://www.linkedin.com/company/empiresofttech/"
INSTAGRAM = "https://www.instagram.com/empire.softtech/"
SNAKE_PRIVACY = "games/snake/privacy.html"

NAV = [
    ("service.html", "Solutions"),
    ("project.html", "Selected Work"),
    ("about.html", "About"),
    ("careers.html", "Careers"),
]

e = html.escape


def head(title, desc, path, abs_assets=False, noindex=False, extra=""):
    p = "/" if abs_assets else ""
    canonical = SITE + "/" + path if path else SITE + "/"
    robots = "noindex, follow" if noindex else "index, follow"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<meta name="author" content="Empire SoftTech">
<meta name="theme-color" content="#0a0a0f">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Empire SoftTech">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/img/logo-black-crop.png">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<link rel="icon" href="{p}img/logoEblack.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}img/logoEblack.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Nunito:wght@600;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}css/site.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(current, abs_assets=False):
    p = "/" if abs_assets else ""
    links = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == current else ""
        links.append(f'<a href="{p}{href}"{cur}>{label}</a>')
    cur = ' aria-current="page"' if current == "contact.html" else ""
    links.append(f'<a href="{p}contact.html"{cur} class="btn btn-yellow">Discuss Your Project</a>')
    return f"""<header class="site-header">
<div class="wrap">
<a class="brand" href="{p or './'}"{' aria-current="page"' if current == 'index.html' else ''}><img src="{p}img/logo-mark.svg" alt="" width="32" height="34"><span class="brand-text"><strong>Empire</strong><span>SoftTech</span></span></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav class="nav" id="site-nav" aria-label="Main">
{chr(10).join(links)}
</nav>
</div>
</header>
<main id="main">
"""


def footer(abs_assets=False, script=True):
    p = "/" if abs_assets else ""
    s = f'<script src="{p}js/site.js"></script>\n' if script else ""
    return f"""</main>
<footer class="site-footer">
<div class="wrap">
<div class="footer-grid">
<div>
<a class="brand" href="{p or './'}"><img src="{p}img/logo-mark.svg" alt="" width="32" height="34"><span class="brand-text"><strong>Empire</strong><span>SoftTech</span></span></a>
<p style="margin-top:16px;max-width:34ch">Software engineering and digital solutions for modern businesses.</p>
<p class="small">Kannad, Maharashtra, India</p>
</div>
<div>
<h2>Explore</h2>
<ul>
<li><a href="{p}service.html">Solutions</a></li>
<li><a href="{p}project.html">Selected Work</a></li>
<li><a href="{p}about.html">About</a></li>
<li><a href="{p}careers.html">Careers</a></li>
<li><a href="{p}contact.html">Contact</a></li>
</ul>
</div>
<div>
<h2>Technology</h2>
<ul>
<li>Java &amp; Spring Boot</li>
<li>Laravel</li>
<li>Angular</li>
<li>Flutter</li>
<li>AWS &amp; CI/CD</li>
</ul>
</div>
<div>
<h2>Contact</h2>
<ul>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
<li><a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn</a></li>
<li><a href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer">Instagram</a></li>
</ul>
</div>
</div>
<div class="footer-bottom">
<span>&copy; Empire SoftTech. All rights reserved.</span>
<span><a href="{p}privacy.html">Privacy Policy</a> &nbsp;&middot;&nbsp; <a href="{p}terms.html">Terms</a> &nbsp;&middot;&nbsp; <a href="{p}{SNAKE_PRIVACY}">Snake II Classic Privacy</a></span>
</div>
</div>
</footer>
{s}</body>
</html>
"""


def page_hero(eyebrow, h1, lead):
    return f"""<section class="page-hero on-dark">
<div class="wrap">
<span class="eyebrow">{e(eyebrow)}</span>
<h1>{h1}</h1>
<p>{e(lead)}</p>
</div>
</section>
"""


CTA_BAND = """<section class="cta-band" aria-labelledby="cta-title">
<div class="wrap">
<div>
<h2 id="cta-title">Tell us what you need to build</h2>
<p>Share a few details about your project and we will reply by email.</p>
</div>
<a class="btn btn-yellow" href="contact.html">Discuss Your Project</a>
</div>
</section>
"""

ICON = {
    "enterprise": '<path d="M3 21h18M5 21V7l7-4 7 4v14M9 21v-6h6v6M9 10h.01M15 10h.01"/>',
    "web": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
    "mobile": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    "api": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
    "automation": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
    "cloud": '<path d="M7 18a4 4 0 010-8 5 5 0 019.6-1A4.5 4.5 0 0117 18H7z"/>',
}

SOLUTIONS = [
    ("enterprise", "Enterprise &amp; Business Software",
     "Custom applications built around how your business actually works: workflows, approvals, records and reporting.",
     ["Business and internal systems", "Billing and inventory", "Role-based access and reporting"],
     ["Java", "Spring Boot", "Laravel", "MySQL"]),
    ("web", "Web Applications",
     "Portals, dashboards, admin panels and customer-facing platforms that are fast, accessible and easy to maintain.",
     ["Admin and management portals", "Customer and partner portals", "Dashboards and reports"],
     ["Angular", "Laravel", "Spring Boot"]),
    ("mobile", "Mobile Applications",
     "Android and cross-platform applications for customers, employees and field operations, backed by your own APIs.",
     ["Consumer and business apps", "Play Store publishing", "Offline-friendly flows where needed"],
     ["Flutter", "Android"]),
    ("api", "Backend &amp; API Engineering",
     "Well-structured REST APIs and backend services that your web and mobile apps, and other systems, can rely on.",
     ["REST API design and development", "Third-party integrations", "Authentication and data modelling"],
     ["Java", "Spring Boot", "Hibernate", "PostgreSQL", "MySQL"]),
    ("automation", "Business Automation",
     "Replace spreadsheets and manual follow-ups with software for billing, inventory, notifications and reporting.",
     ["Workflow automation", "Notifications and reminders", "Operational reporting"],
     ["Spring Boot", "Laravel", "MySQL"]),
    ("cloud", "Cloud &amp; Infrastructure",
     "Deploying and running what we build: cloud hosting, CI/CD pipelines and ongoing application operations.",
     ["AWS deployment", "CI/CD pipelines", "Monitoring and maintenance"],
     ["AWS", "CI/CD", "Docker"]),
]

PROCESS = [
    ("01", "Discover", "Understand the business problem, users and requirements."),
    ("02", "Design", "Define the UX, architecture and technical approach."),
    ("03", "Build", "Develop the solution in reviewable, testable increments."),
    ("04", "Test", "Check functionality, quality and reliability before release."),
    ("05", "Deploy", "Release and configure the application in your environment."),
    ("06", "Support", "Maintain, improve and scale it after go-live."),
]

TECH = [
    ("Backend", ["Java", "Spring Boot", "Hibernate", "Laravel", "REST APIs"]),
    ("Frontend", ["Angular", "TypeScript", "JavaScript"]),
    ("Mobile", ["Flutter", "Android"]),
    ("Data", ["MySQL", "PostgreSQL"]),
    ("Cloud &amp; DevOps", ["AWS", "Docker", "CI/CD"]),
]


def tech_section(dark=False):
    cols = ""
    for name, items in TECH:
        tags = "".join(f'<span class="tag">{i}</span>' for i in items)
        cols += f'<div><h3>{name}</h3><div class="tag-row">{tags}</div></div>\n'
    return f"""<section class="section alt" aria-labelledby="tech-title">
<div class="wrap">
<div class="section-head"><span class="eyebrow">Technology</span><h2 id="tech-title">The stack we build with</h2><p>Mature, widely supported technologies chosen to fit the problem rather than the trend.</p></div>
<div class="tech-grid">
{cols}</div>
</div>
</section>
"""


def process_section(dark=True):
    items = "".join(
        f'<li><span class="n">{n}</span><h3>{t}</h3><p>{d}</p></li>\n' for n, t, d in PROCESS
    )
    cls = "section dark on-dark" if dark else "section"
    return f"""<section class="{cls}" aria-labelledby="process-title">
<div class="wrap">
<div class="section-head"><span class="eyebrow">How we work</span><h2 id="process-title">From first conversation to long-term support</h2><p>A clear, repeatable process so you know what happens at every stage.</p></div>
<ol class="steps">
{items}</ol>
</div>
</section>
"""


def load_projects():
    data = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))
    return [p for p in data if p.get("visibility") != "confidential"]


def project_cards(projects, limit=None):
    out = ""
    for p in projects[:limit]:
        plats = " &middot; ".join(e(x) for x in p["platforms"])
        out += f"""<article class="card project-card">
<div class="project-thumb" aria-hidden="true"><img class="mark" src="img/logo-mark.svg" alt=""><span class="thumb-label">{e(p['category'])}</span></div>
<div class="project-body">
<p class="meta">{e(p['industry'])} &middot; {plats}</p>
<h3>{e(p['title'])}</h3>
<p>{e(p['shortDescription'])}</p>
<a class="link-arrow" href="project.html?id={e(p['slug'])}">View project<span class="sr-only"> {e(p['title'])}</span></a>
</div>
</article>
"""
    return out


# --------------------------------------------------------------- pages

def build_index(projects):
    org = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "Empire SoftTech",
        "url": SITE + "/",
        "logo": SITE + "/img/logo-black-crop.png",
        "email": EMAIL,
        "telephone": PHONE_TEL,
        "address": {"@type": "PostalAddress", "addressLocality": "Kannad", "addressRegion": "Maharashtra", "addressCountry": "IN"},
        "sameAs": [LINKEDIN, INSTAGRAM],
    }
    ld = '<script type="application/ld+json">' + json.dumps(org) + "</script>\n"
    caps = ""
    for key, title, desc, _, _ in SOLUTIONS:
        caps += f"""<div class="card"><div class="icon-chip"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[key]}</svg></div><h3>{title}</h3><p>{desc.split('.')[0]}.</p></div>
"""
    why = [
        ("Engineering first", "We build maintainable software with clear structure, so it is still easy to change a year from now."),
        ("Built around the business", "We start from the problem and the people using the system, then choose the technology."),
        ("End-to-end delivery", "Requirements, architecture, development, deployment and support from one team."),
        ("Support after launch", "We stay involved after go-live to fix, improve and extend what we have built."),
    ]
    why_html = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>\n' for t, d in why)
    body = head(
        "Empire SoftTech | Software Engineering for Growing Businesses",
        "Empire SoftTech designs, builds, deploys and supports web, mobile and backend software for growing businesses. Based in Kannad, Maharashtra, India.",
        "", extra=ld) + header("index.html") + f"""<section class="hero on-dark">
<div class="wrap">
<span class="eyebrow">Software engineering company &middot; Maharashtra, India</span>
<h1>Software that runs your business, <em>built end to end.</em></h1>
<p class="lead">Empire SoftTech designs, builds, deploys and supports web, mobile and backend systems for growing businesses, from first requirements to long-term maintenance.</p>
<div class="cta-row">
<a class="btn btn-yellow" href="contact.html">Discuss Your Project</a>
<a class="btn btn-secondary" href="project.html">Explore Our Work</a>
</div>
</div>
</section>

<section class="section" aria-labelledby="cap-title">
<div class="wrap">
<div class="section-head"><span class="eyebrow">What we build</span><h2 id="cap-title">Software across the full stack</h2><p>Six areas where we design and deliver production software.</p></div>
<div class="grid cols-3">
{caps}</div>
<p style="margin-top:28px"><a class="link-arrow" href="service.html">See all solutions</a></p>
</div>
</section>

<section class="section alt" aria-labelledby="work-title">
<div class="wrap">
<div class="section-head"><span class="eyebrow">Selected work</span><h2 id="work-title">Software we have built and shipped</h2><p>Live products from our own portfolio.</p></div>
<div class="grid cols-2">
{project_cards(projects, 4)}</div>
<p style="margin-top:28px"><a class="link-arrow" href="project.html">View all projects</a></p>
</div>
</section>

""" + process_section(True) + tech_section() + f"""<section class="section" aria-labelledby="why-title">
<div class="wrap">
<div class="section-head"><span class="eyebrow">Why Empire SoftTech</span><h2 id="why-title">How we approach your project</h2></div>
<div class="grid cols-2">
{why_html}</div>
</div>
</section>

""" + CTA_BAND + footer()
    return body


def build_service():
    cards = ""
    for key, title, desc, bullets, tech in SOLUTIONS:
        lis = "".join(f"<li>{b}</li>" for b in bullets)
        tags = "".join(f'<span class="tag blue">{t}</span>' for t in tech)
        cards += f"""<section class="card" aria-labelledby="s-{key}">
<div class="icon-chip"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[key]}</svg></div>
<h2 id="s-{key}" style="font-size:1.4rem">{title}</h2>
<p>{desc}</p>
<ul class="check-list" style="margin-top:14px">{lis}</ul>
<div class="tag-row">{tags}</div>
</section>
"""
    return head(
        "Solutions | Empire SoftTech",
        "Custom enterprise software, web and mobile applications, backend and API engineering, business automation and cloud deployment from Empire SoftTech.",
        "service.html") + header("service.html") + page_hero(
        "Solutions", "Engineering across web, mobile and backend",
        "We take a business requirement through design, development, deployment and support.") + f"""<section class="section">
<div class="wrap">
<div class="grid cols-2">
{cards}</div>
<p class="muted" style="margin-top:28px">Also part of our delivery: UI/UX design for the applications we build, and maintenance and support after launch.</p>
</div>
</section>
""" + process_section(True) + tech_section() + CTA_BAND + footer()


def build_project(projects):
    return head(
        "Selected Work | Empire SoftTech",
        "Selected software products built by Empire SoftTech, including NextCV and Healthie4U.",
        "project.html") + header("project.html") + page_hero(
        "Selected Work", "Software we have built and shipped",
        "A selection of live products from our portfolio.") + f"""<section class="section">
<div class="wrap">
<div id="project-detail" class="prose" hidden></div>
<div id="project-list">
<div class="grid cols-2">
{project_cards(projects)}</div>
<p class="muted" style="margin-top:28px">Other client work is under NDA or awaiting client approval, so it is not listed here. Ask us about relevant experience for your industry.</p>
</div>
</div>
</section>
""" + CTA_BAND + footer()


def build_about():
    return head(
        "About Empire SoftTech | Software Engineering Company, Maharashtra",
        "Empire SoftTech is a software engineering company in Kannad, Maharashtra, building web, mobile and backend systems for businesses.",
        "about.html") + header("about.html") + page_hero(
        "About", "A software engineering team that works like your technology partner",
        "We build web, mobile and backend software for businesses, and we stay with it after it goes live.") + f"""<section class="section">
<div class="wrap split">
<div>
<h2>Who we are</h2>
<p>Empire SoftTech is a software engineering company based in Kannad, Maharashtra. We design, build, deploy and support business applications: web platforms, mobile apps, backend services and the automation behind them.</p>
<p>We have shipped products of our own, including NextCV, an Android resume builder, and Healthie4U, a healthcare management platform, and we apply the same engineering approach to client projects.</p>
</div>
<div>
<h2>What we do</h2>
<ul class="check-list">
<li>Custom business and enterprise software</li>
<li>Web applications and admin portals</li>
<li>Android and Flutter mobile applications</li>
<li>Backend and API engineering</li>
<li>Business automation: billing, inventory, workflows</li>
<li>Cloud deployment, CI/CD and support</li>
</ul>
</div>
</div>
</section>

<section class="section alt" aria-labelledby="phil">
<div class="wrap">
<div class="section-head"><span class="eyebrow">Engineering approach</span><h2 id="phil">What we care about</h2></div>
<div class="grid cols-3">
<div class="card"><h3>Maintainable code</h3><p>Clear structure and conventions, so software can be understood and extended by the next developer.</p></div>
<div class="card"><h3>Appropriate technology</h3><p>Java and Spring Boot, Laravel, Angular, Flutter and AWS, chosen for the problem, not the trend.</p></div>
<div class="card"><h3>Honest communication</h3><p>Plain updates, realistic estimates, and early warning when something changes.</p></div>
</div>
</div>
</section>

<section class="section" aria-labelledby="mv">
<div class="wrap split">
<div><h2 id="mv">Mission</h2><p>To build dependable software that makes day-to-day business operations simpler and more efficient for the people who run them.</p></div>
<div><h2>Vision</h2><p>To be the engineering partner growing businesses in India turn to when they need software built properly and supported for the long term.</p></div>
</div>
</section>
""" + process_section(True) + tech_section() + CTA_BAND + footer()


def build_careers():
    return head(
        "Careers | Empire SoftTech",
        "Work with Empire SoftTech on web, mobile and backend software. Internship applications and how to get in touch about roles.",
        "careers.html") + header("careers.html") + page_hero(
        "Careers", "Build software with us",
        "We are a small engineering team that values clear thinking, careful code and steady learning.") + f"""<section class="section">
<div class="wrap split">
<div>
<h2>Internships</h2>
<p>We take on interns to work on real web and mobile projects alongside our engineers.</p>
<p><a class="btn btn-primary" href="openings/internships/apply.html">Apply for an internship</a></p>
<h2 style="margin-top:2.2rem">Other roles</h2>
<p>We do not have other openings listed right now. If you would like to work with us, send your CV and a short note on what you build to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>
<div>
<h2>Where you would work</h2>
<div class="tag-row" style="margin-bottom:24px"><span class="tag">Java &amp; Spring Boot</span><span class="tag">Laravel</span><span class="tag">Angular</span><span class="tag">Flutter</span><span class="tag">AWS</span><span class="tag">CI/CD</span></div>
<h2>How we work</h2>
<ul class="check-list">
<li>Real projects with real users</li>
<li>Code reviews and clear conventions</li>
<li>Time to learn the full delivery cycle: requirements to deployment</li>
</ul>
<h2 style="margin-top:2.2rem">How to apply</h2>
<ol>
<li>Use the internship form, or email us your CV.</li>
<li>Include links to your work, such as GitHub or published apps.</li>
<li>We will reply by email if there is a fit.</li>
</ol>
</div>
</div>
</section>
""" + footer()


def build_contact():
    needs = ["Enterprise / Business Software", "Web Application", "Mobile Application", "Backend / API",
             "Business Automation", "Cloud / Infrastructure", "UI/UX", "Maintenance & Support", "Other"]
    opts = "".join(f'<option>{e(n)}</option>' for n in needs)
    budgets = ["Not sure yet", "Under ₹1 lakh", "₹1 to 5 lakh", "₹5 to 15 lakh", "Above ₹15 lakh"]
    times = ["Flexible", "Within 1 month", "1 to 3 months", "3 to 6 months", "6+ months"]
    bo = "".join(f"<option>{e(b)}</option>" for b in budgets)
    to = "".join(f"<option>{e(t)}</option>" for t in times)
    return head(
        "Contact | Discuss Your Project | Empire SoftTech",
        "Tell Empire SoftTech about your software project. Contact us by form, email or phone. Based in Kannad, Maharashtra, India.",
        "contact.html") + header("contact.html") + page_hero(
        "Contact", "Discuss your project",
        "Tell us what you are looking to build. A few details are enough to get started.") + f"""<section class="section">
<div class="wrap split" style="grid-template-columns:1.4fr 1fr">
<div>
<form class="form" id="enquiry-form">
<div class="row">
<div class="field"><label for="f-name">Name <span class="req" aria-hidden="true">*</span></label><input id="f-name" name="name" type="text" required autocomplete="name"></div>
<div class="field"><label for="f-company">Company</label><input id="f-company" name="company" type="text" autocomplete="organization"></div>
</div>
<div class="row">
<div class="field"><label for="f-email">Business email <span class="req" aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
<div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
</div>
<div class="field"><label for="f-need">What are you looking for? <span class="req" aria-hidden="true">*</span></label><select id="f-need" name="need" required><option value="">Select one</option>{opts}</select></div>
<div class="field"><label for="f-msg">Project description <span class="req" aria-hidden="true">*</span></label><textarea id="f-msg" name="message" required minlength="20"></textarea><p class="hint">What problem are you solving, and who will use the software?</p></div>
<div class="row">
<div class="field"><label for="f-budget">Estimated budget</label><select id="f-budget" name="budget"><option value="">Prefer not to say</option>{bo}</select></div>
<div class="field"><label for="f-time">Expected timeline</label><select id="f-time" name="timeline"><option value="">Prefer not to say</option>{to}</select></div>
</div>
<div class="hp" aria-hidden="true"><label>Leave this empty <input name="website" type="text" tabindex="-1" autocomplete="off"></label></div>
<div id="form-status" class="form-status" role="status" aria-live="polite"></div>
<div><button class="btn btn-primary" type="submit">Submit Enquiry</button></div>
<p class="small muted">By submitting, you agree to us using these details to reply to you. See our <a href="privacy.html">Privacy Policy</a>. This form needs JavaScript; otherwise email us directly.</p>
</form>
</div>
<aside aria-label="Contact details">
<ul class="contact-list">
<li><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><strong>Phone</strong><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
<li><strong>Location</strong>Kannad, Maharashtra, India</li>
<li><strong>Social</strong><a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn</a> &middot; <a href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer">Instagram</a></li>
</ul>
<p class="muted">We read every enquiry and reply by email.</p>
</aside>
</div>
</section>
""" + footer()


def build_404():
    return head("Page not found | Empire SoftTech", "The page you are looking for could not be found.", "404.html",
                abs_assets=True, noindex=True) + header("", abs_assets=True) + """<section class="section">
<div class="wrap" style="max-width:640px;text-align:center">
<span class="eyebrow">Error 404</span>
<h1>We could not find that page</h1>
<p class="muted">The link may be outdated or mistyped. Try one of these instead.</p>
<div class="cta-row" style="justify-content:center">
<a class="btn btn-primary" href="/">Go to the homepage</a>
<a class="btn btn-secondary" href="/project.html">Selected Work</a>
<a class="btn btn-secondary" href="/contact.html">Contact us</a>
</div>
</div>
</section>
""" + footer(abs_assets=True)


def legal(title, desc, path, h1, intro, sections):
    body = "".join(f"<h2>{t}</h2>{c}" for t, c in sections)
    return head(title, desc, path) + header("") + page_hero("Legal", h1, intro) + f"""<section class="section">
<div class="wrap"><div class="prose">
<p class="muted">Effective date: 4 October 2026</p>
{body}
</div></div>
</section>
""" + footer()


def build_privacy():
    S = [
        ("Who we are", f"<p>This website is operated by Empire SoftTech, Kannad, Maharashtra, India. Contact: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</p>"),
        ("What we collect", "<p>We only collect personal information that you choose to send us, mainly through the enquiry form on the Contact page:</p><ul><li>Name, business email address, and optionally company and phone number</li><li>Your project description, and optionally budget and timeline</li></ul><p>This website does not use advertising or analytics cookies and does not require an account.</p>"),
        ("How we use it", "<p>We use your details only to respond to your enquiry and to discuss a possible project. We do not sell your information.</p>"),
        ("Service providers", "<p>Enquiry form submissions are sent to a server operated on our behalf, which forwards them to us by email. Pages load fonts from Google Fonts, so your browser requests them from Google, which may receive your IP address. Our individual mobile apps have their own privacy policies; see, for example, the <a href=\"games/snake/privacy.html\">Snake II Classic Privacy Policy</a>.</p>"),
        ("Retention", "<p>We keep enquiry emails for as long as needed to respond to you and to keep a record of business communication, and then delete them. You can ask us to delete your enquiry at any time.</p>"),
        ("Your rights", f"<p>You may ask us to access, correct or delete the personal information we hold about you, or to withdraw your consent, by emailing <a href=\"mailto:{EMAIL}\">{EMAIL}</a>. Rights available to you depend on the law that applies to you, including India's Digital Personal Data Protection Act, 2023.</p>"),
        ("Security", "<p>We take reasonable measures to protect the information you send us. No method of transmission or storage is completely secure, so we cannot guarantee absolute security.</p>"),
        ("Children", "<p>This website is intended for businesses and is not directed at children.</p>"),
        ("Changes", "<p>We may update this policy from time to time. The effective date above shows when it was last changed.</p>"),
    ]
    return legal("Privacy Policy | Empire SoftTech", "How Empire SoftTech handles information submitted through this website.",
                 "privacy.html", "Privacy Policy", "How we handle information submitted through this website.", S)


def build_terms():
    S = [
        ("Use of this website", "<p>This website provides information about Empire SoftTech and its services. By using it you agree to these terms. If you do not agree, please do not use the website.</p>"),
        ("Information is general", "<p>We try to keep the content accurate, but it is provided for general information and is not an offer or contract. Any engagement with us is governed by a separate written agreement or proposal.</p>"),
        ("Intellectual property", "<p>The Empire SoftTech name, logo and the content of this website belong to Empire SoftTech unless stated otherwise. Product names such as NextCV and Healthie4U belong to their respective owners.</p>"),
        ("Third-party links", "<p>This website links to third-party websites. We are not responsible for their content or practices.</p>"),
        ("Liability", "<p>To the extent permitted by law, Empire SoftTech is not liable for losses arising from your use of this website.</p>"),
        ("Governing law", "<p>These terms are governed by the laws of India. Courts in Maharashtra have jurisdiction, subject to applicable law.</p>"),
        ("Contact", f"<p>Questions about these terms: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</p>"),
    ]
    return legal("Terms of Use | Empire SoftTech", "Terms of use for the Empire SoftTech website.",
                 "terms.html", "Terms of Use", "The terms that apply when you use this website.", S)


def main():
    projects = load_projects()
    pages = {
        "index.html": build_index(projects),
        "service.html": build_service(),
        "project.html": build_project(projects),
        "about.html": build_about(),
        "careers.html": build_careers(),
        "contact.html": build_contact(),
        "404.html": build_404(),
        "privacy.html": build_privacy(),
        "terms.html": build_terms(),
    }
    for name, content in pages.items():
        (ROOT / name).write_text(content, encoding="utf-8", newline="\n")
        print("wrote", name)


if __name__ == "__main__":
    main()
