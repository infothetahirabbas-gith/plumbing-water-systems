#!/usr/bin/env python3
"""Static generator for Plumbing & Water Systems.

Generates plain HTML/CSS/JS for Vercel hosting. Content lives in data.py.
Next.js, a CMS, GA4 and Search Console are pending owner credentials and are
intentionally not faked here. See README.md and docs/PRD.md.
"""
import html, json, os, re, shutil
from data import IMAGES, PAGES
from articles_20270101 import ARTICLES as ARTICLES_20270101
from articles_20270102 import ARTICLES as NEW_ARTICLES
for _a in NEW_ARTICLES + ARTICLES_20270101:
    PAGES.append(dict(path=f"guides/articles/{_a['slug']}", title=_a['title'], cat=_a['cat'],
                      img=_a['img'], intro=_a['intro'], signs=[], options=[], faqs=_a['faqs'],
                      kind="article", desc=_a['meta'], rich=_a))

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://plumbing-water-systems.vercel.app"
BRAND = "Plumbing & Water Systems"
TAGLINE = "Practical plumbing solutions and trusted homeowner guidance."

BY_PATH = {p["path"]: p for p in PAGES}

def esc(s): return html.escape(s, quote=True)

def img_url(key, w=1200):
    pid, _ = IMAGES[key]
    return f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w={w}"

def img_tag(key, w=900, cls="", eager=False, ratio="4/3"):
    pid, alt = IMAGES[key]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="{img_url(key, w)}" alt="{esc(alt)}" width="1200" height="900" '
            f'style="aspect-ratio:{ratio}" {load} decoding="async">')

def first_sentence(text, limit=150):
    s = text.split(". ")[0].strip()
    if not s.endswith("."): s += "."
    return s if len(s) <= limit else s[:limit - 1].rsplit(" ", 1)[0] + "."

# ---------------- Navigation structure (PRD section 4) ----------------
MEGA_SERVICES = [
    ("Pipe Services", ["services/pipe-repair", "services/pipe-replacement", "services/burst-pipe-repair",
                       "services/leaking-pipe-repair", "services/frozen-pipe-solutions", "services/water-line-installation"]),
    ("Water Heaters", ["services/water-heater-installation", "services/water-heater-repair", "services/water-heater-replacement",
                       "services/tank-water-heaters", "services/tankless-water-heaters", "services/water-heater-maintenance"]),
    ("Emergency Plumbing", ["services/emergency-plumbing", "services/leak-detection", "services/burst-pipe-emergencies",
                            "services/overflowing-toilets", "services/water-supply-problems", "services/plumbing-troubleshooting"]),
    ("Fixtures & Installation", ["services/faucet-installation", "services/sink-installation", "services/toilet-installation",
                                 "services/shower-installation", "services/bathtub-plumbing", "services/kitchen-plumbing"]),
]
DROPDOWNS = {
    "Water Systems": ("water-systems", ["water-systems/water-heaters", "water-systems/water-filtration",
        "water-systems/water-pressure-solutions", "water-systems/water-supply-systems", "water-systems/hot-water-systems",
        "water-systems/water-line-maintenance", "water-systems/water-system-troubleshooting"]),
    "Drainage & Sewer": ("drainage-sewer", ["drainage-sewer/drain-cleaning", "drainage-sewer/clogged-drain-repair",
        "drainage-sewer/sewer-line-repair", "drainage-sewer/sewer-line-replacement", "drainage-sewer/sewer-inspection",
        "drainage-sewer/drain-pipe-installation", "drainage-sewer/stormwater-drainage", "drainage-sewer/main-water-line-services"]),
    "Projects": ("projects", ["projects/residential-plumbing", "projects/commercial-plumbing", "projects/pipe-repair-projects",
        "projects/water-heater-installations", "projects/drainage-projects", "projects/bathroom-plumbing", "projects/kitchen-plumbing"]),
    "Guides & Resources": ("guides", ["guides/plumbing-maintenance-guides", "guides/cost", "guides/water-heater-guides",
        "guides/pipe-repair-guides", "guides/drainage-guides", "guides/emergency-plumbing-guides", "faqs", "guides/latest-articles"]),
}
GUIDE_HUB_TITLES = {"guides/cost": "Plumbing Cost Guides", "faqs": "Plumbing FAQs", "guides/latest-articles": "Latest Articles"}

def nav_title(path):
    if path in BY_PATH: return BY_PATH[path]["title"]
    return GUIDE_HUB_TITLES[path]

def nav_desc(path):
    if path in BY_PATH: return first_sentence(BY_PATH[path]["intro"], 110)
    return {"guides/cost": "What drives plumbing costs, explained without fabricated prices.",
            "faqs": "Straight answers to the plumbing questions homeowners ask most.",
            "guides/latest-articles": "Recent plumbing guides and homeowner articles."}[path]

def nav_img(path):
    if path in BY_PATH: return BY_PATH[path]["img"]
    return {"guides/cost": "wrench_closeup", "faqs": "plumber_ready", "guides/latest-articles": "faucet_droplets"}[path]

LOGO_SVG = """<svg class="logo-mark" viewBox="0 0 48 48" role="img" aria-label="Plumbing and Water Systems logo"><path d="M24 4c7 9.5 13 16.6 13 24a13 13 0 1 1-26 0c0-7.4 6-14.5 13-24z" fill="#247F91"/><path d="M15 29.5c3-2.4 6-2.4 9 0s6 2.4 9 0" fill="none" stroke="#E5A45B" stroke-width="3" stroke-linecap="round"/><circle cx="24" cy="21" r="3.2" fill="#fff"/></svg>"""

def header(active=""):
    def act(key): return ' class="active" aria-current="page"' if active == key else ""
    mega_cols = ""
    for col_title, paths in MEGA_SERVICES:
        items = "".join(
            f'<li><a href="/{p}/"><span class="mega-thumb">{img_tag(BY_PATH[p]["img"], 240, ratio="1/1")}</span>'
            f'<span><strong>{esc(BY_PATH[p]["title"])}</strong><small>{esc(first_sentence(BY_PATH[p]["intro"], 86))}</small></span></a></li>'
            for p in paths)
        mega_cols += f'<div class="mega-col"><h3>{esc(col_title)}</h3><ul>{items}</ul></div>'
    def dropdown(label, hub, paths):
        items = "".join(
            f'<li><a href="/{p}/"><span class="mega-thumb">{img_tag(nav_img(p), 240, ratio="1/1")}</span>'
            f'<span><strong>{esc(nav_title(p))}</strong><small>{esc(nav_desc(p))}</small></span></a></li>' for p in paths)
        return (f'<li class="has-drop"><button class="nav-link" aria-expanded="false" aria-haspopup="true">{esc(label)}'
                f'<span class="chev" aria-hidden="true"></span></button>'
                f'<div class="dropdown"><ul>{items}</ul><a class="drop-all" href="/{hub}/">Explore all {esc(label)} <span aria-hidden="true">&rarr;</span></a></div></li>')
    nav = f'<li><a class="nav-link" href="/"{act("home")}>Home</a></li>'
    nav += (f'<li class="has-drop has-mega"><button class="nav-link" aria-expanded="false" aria-haspopup="true">Plumbing Services'
            f'<span class="chev" aria-hidden="true"></span></button><div class="dropdown mega"><div class="mega-grid">{mega_cols}</div>'
            f'<div class="mega-foot"><a href="/services/">Explore All Plumbing Services <span aria-hidden="true">&rarr;</span></a>'
            f'<a href="/get-a-quote/">Request Plumbing Assistance <span aria-hidden="true">&rarr;</span></a></div></div></li>')
    for label in ["Water Systems", "Drainage & Sewer", "Projects", "Guides & Resources"]:
        hub, paths = DROPDOWNS[label]
        nav += dropdown(label, hub, paths)
    nav += f'<li><a class="nav-link" href="/about/"{act("about")}>About</a></li>'

    def mobile_group(label, hub, paths):
        items = "".join(f'<li><a href="/{p}/">{esc(nav_title(p))}</a></li>' for p in paths)
        return (f'<div class="m-group"><button class="m-toggle" aria-expanded="false">{esc(label)}<span class="chev" aria-hidden="true"></span></button>'
                f'<div class="m-panel"><ul><li><a href="/{hub}/"><strong>Explore all {esc(label)}</strong></a></li>{items}</ul></div></div>')
    mobile = '<a class="m-link" href="/">Home</a>'
    svc_paths = [p for _, ps in MEGA_SERVICES for p in ps]
    mobile += mobile_group("Plumbing Services", "services", svc_paths)
    for label in ["Water Systems", "Drainage & Sewer", "Projects", "Guides & Resources"]:
        hub, paths = DROPDOWNS[label]
        mobile += mobile_group(label, hub, paths)
    mobile += '<a class="m-link" href="/about/">About</a><a class="m-link" href="/contact/">Contact</a>'
    mobile += '<a class="btn btn-accent m-cta" href="/get-a-quote/">Get a Plumbing Quote</a>'

    return f"""<div class="utility-bar"><div class="wrap utility-in">
<span>{TAGLINE}</span><span class="utility-note">Information and guidance resource. Verified contact details will appear here once confirmed.</span>
</div></div>
<header class="site-header" id="siteHeader"><div class="wrap header-in">
<a class="brand" href="/" aria-label="{BRAND} home">{LOGO_SVG}<span class="brand-text">Plumbing <em>&amp;</em> Water Systems</span></a>
<nav class="main-nav" aria-label="Main navigation"><ul>{nav}</ul></nav>
<div class="header-actions">
<a class="icon-btn" href="/search/" aria-label="Search the site"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16.5 16.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></a>
<a class="btn btn-accent header-cta" href="/get-a-quote/">Get a Plumbing Quote</a>
<button class="icon-btn burger" id="burger" aria-expanded="false" aria-controls="mobileNav" aria-label="Open menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
</div></div></header>
<div class="mobile-nav" id="mobileNav" aria-hidden="true"><div class="mobile-head"><span class="brand-text">Menu</span>
<button class="icon-btn" id="mobileClose" aria-label="Close menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button></div>
<nav aria-label="Mobile navigation">{mobile}</nav></div>
<div class="scrim" id="scrim" hidden></div>"""

def footer():
    svc = [("Pipe Repair", "services/pipe-repair"), ("Water Heaters", "water-systems/water-heaters"),
           ("Emergency Plumbing", "services/emergency-plumbing"), ("Sewer Lines", "drainage-sewer/sewer-line-repair"),
           ("Drain Cleaning", "drainage-sewer/drain-cleaning"), ("Leak Detection", "services/leak-detection"),
           ("Fixture Installation", "services/faucet-installation")]
    res = [("Plumbing Guides", "guides"), ("Water Heater Guides", "guides/water-heater-guides"),
           ("Maintenance Tips", "guides/plumbing-maintenance-guides"), ("Cost Guides", "guides/cost"),
           ("Water Damage Prevention", "guides/water-damage-prevention"), ("Plumbing FAQs", "faqs"),
           ("Latest Articles", "guides/latest-articles")]
    comp = [("About Us", "about"), ("Contact Us", "contact"), ("Privacy Policy", "privacy-policy"),
            ("Terms & Conditions", "terms-and-conditions"), ("Cookie Policy", "cookie-policy"),
            ("Editorial Policy", "editorial-policy")]
    def col(title, links):
        items = "".join(f'<li><a href="/{p}/">{esc(t)}</a></li>' for t, p in links)
        return f'<div class="foot-col"><h3>{title}</h3><ul>{items}</ul></div>'
    return f"""<footer class="site-footer"><div class="wrap foot-grid">
<div class="foot-col foot-brand"><a class="brand brand-light" href="/">{LOGO_SVG}<span class="brand-text">Plumbing <em>&amp;</em> Water Systems</span></a>
<p>{TAGLINE} Explore plumbing services, water heater systems, drainage guidance and practical resources for your home.</p>
<p class="foot-note">Working brand name pending final brand and domain confirmation. Verified phone and email will be published here once confirmed; no contact details are shown until then.</p>
<div class="socials" aria-label="Social media (profiles pending confirmation)">
<span class="social-off" title="Social profiles pending confirmation">Social profiles pending confirmation</span></div></div>
{col("Services", svc)}{col("Resources", res)}{col("Company", comp)}
</div><div class="wrap foot-bottom"><span>&copy; 2027 {BRAND}. All rights reserved.</span>
<nav aria-label="Footer"><a href="/sitemap/">Sitemap</a><a href="/privacy-policy/">Privacy</a>
<a href="/terms-and-conditions/">Terms</a><a href="/cookie-policy/">Cookie Preferences</a></nav></div></footer>
<button class="back-top" id="backTop" aria-label="Back to top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>"""

def shell(title, desc, path, body, active="", schema=None, og_img="hero_bath", noindex=False):
    canon = BASE + ("/" if path == "" else f"/{path}/")
    schemas = [
        {"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": BASE + "/",
         "logo": BASE + "/favicon.svg", "description": TAGLINE},
        {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": BASE + "/",
         "potentialAction": {"@type": "SearchAction", "target": BASE + "/search/?q={query}", "query-input": "required name=query"}},
    ]
    if schema: schemas += schema
    schema_html = "".join(f'<script type="application/ld+json">{json.dumps(s)}</script>' for s in schemas)
    robots = '<meta name="robots" content="noindex,follow">' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{robots}
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{img_url(og_img, 1200)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#173D50">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.pexels.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">{schema_html}</head>
<body>{header(active)}<main>{body}</main>{footer()}
<script src="/assets/app.js" defer></script></body></html>"""

def breadcrumbs(trail):
    items = "".join(f'<li><a href="{href}">{esc(label)}</a></li>' for label, href in trail[:-1])
    items += f'<li aria-current="page">{esc(trail[-1][0])}</li>'
    schema = {"@context": "https://schema.org", "@type": "BreadcrumbList",
              "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": label,
                                   "item": BASE + href} for i, (label, href) in enumerate(trail)]}
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li>{items}</ol></nav>', schema

def card(path, cta="Explore Service", cat_label=None):
    p = BY_PATH[path]
    media = (f'<img src="/assets/thumbs/{p["rich"]["slug"]}.svg" alt="{esc(p["rich"]["alt"])}" width="1200" height="900" style="aspect-ratio:4/3" loading="lazy" decoding="async">'
             if p.get("rich") else img_tag(p["img"], 800))
    return (f'<article class="card reveal"><a class="card-media" href="/{path}/">{media}</a>'
            f'<div class="card-body"><span class="card-cat">{esc(cat_label or p["cat"])}</span>'
            f'<h3><a href="/{path}/">{esc(p["title"])}</a></h3><p>{esc(first_sentence(p["intro"], 130))}</p>'
            f'<a class="card-link" href="/{path}/">{cta} <span aria-hidden="true">&rarr;</span></a></div></article>')

def section_head(eyebrow, title, desc=""):
    d = f"<p>{esc(desc)}</p>" if desc else ""
    return f'<div class="sec-head reveal"><span class="eyebrow">{esc(eyebrow)}</span><h2>{esc(title)}</h2>{d}</div>'

HUB_OF = {}
for _label, (_hub, _paths) in DROPDOWNS.items():
    for _p in _paths: HUB_OF[_p] = (_label, _hub)
for _col, _paths in MEGA_SERVICES:
    for _p in _paths: HUB_OF[_p] = ("Plumbing Services", "services")

PROCESS = {
    "service": [("Assess and explain", "A professional inspects the system, confirms the cause and explains options before work begins."),
                ("Agree the scope", "Materials, access, shut-off periods and making-good are agreed in writing."),
                ("Carry out the work", "The repair or installation is completed with isolation, protection and tidy working."),
                ("Test and hand over", "Joints, flow, drainage and controls are tested, and isolation points are shown to you.")],
    "guide": [("Understand the system", "Identify the components involved and how they interact before changing anything."),
              ("Check the simple causes", "Valves, filters, aerators and visible joints explain many symptoms."),
              ("Decide the route", "Weigh DIY scope honestly against professional work, especially where safety is involved."),
              ("Verify the result", "Test under normal use and record what was done for future reference.")],
    "article": [("Observe the pattern", "Note when the symptom happens, which fixtures are affected and what changed recently."),
                ("Run simple checks", "Meter, valve and aerator checks separate supply problems from fixture problems."),
                ("Act on the cause", "Fix the underlying defect rather than repeatedly treating the symptom."),
                ("Monitor afterwards", "Watch for recurrence, which signals a deeper structural cause.")],
    "project": [("Survey and design", "Existing services are recorded and the new layout is planned around drainage and access."),
                ("First fix", "Pipework is installed, pressure tested and photographed before surfaces close."),
                ("Second fix", "Fixtures are fitted, sealed and connected after tiling and decoration."),
                ("Test and document", "Full functional testing, valve labelling and a handover walkthrough.")],
}

def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")

def render_table(t):
    head = "".join(f'<th scope="col">{esc(h)}</th>' for h in t["headers"])
    rows = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in t["rows"])
    return (f'<div class="table-wrap"><table><caption>{esc(t["caption"])}</caption>'
            f'<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')

def rich_article_page(p):
    a = p["rich"]; path, title = p["path"], p["title"]
    crumbs, crumb_schema = breadcrumbs([("Latest Articles", "/guides/latest-articles/"), (title, f"/{path}/")])
    toc_items = "".join(f'<li><a href="#{slugify(s["h"])}">{esc(s["h"])}</a></li>' for s in a["sections"])
    toc_items += '<li><a href="#worked-example">Worked example</a></li><li><a href="#sources-checked">Sources checked</a></li><li><a href="#faqs">Frequently asked questions</a></li>'
    secs = ""
    for s in a["sections"]:
        secs += f'<h2 id="{slugify(s["h"])}">{esc(s["h"])}</h2>'
        secs += "".join(f"<p>{esc(x)}</p>" for x in s["paras"])
        if s["bullets"]:
            secs += '<ul class="check-list">' + "".join(f"<li>{esc(b)}</li>" for b in s["bullets"]) + "</ul>"
        if s["table"]:
            secs += render_table(s["table"])
    faqs = faq_accordion(a["faqs"])
    links = "".join(f'<li><a href="/{u}/">{esc(t)}</a></li>' for u, t in a["links"])
    sources = "".join(f'<li><a href="{esc(u)}" rel="noopener">{esc(n)}</a></li>' for n, u in a["sources"])
    related = [q["path"] for q in PAGES if q.get("rich") and q["path"] != path][:4]
    related_cards = "".join(card(r, "Read More") for r in related)
    schema = [crumb_schema,
        {"@context": "https://schema.org", "@type": "Article", "headline": title,
         "description": a["meta"], "image": f"{BASE}/assets/thumbs/{a['slug']}.svg",
         "datePublished": a.get("date","2027-01-01"), "dateModified": a.get("date","2027-01-01"),
         "author": {"@type": "Organization", "name": BRAND},
         "publisher": {"@type": "Organization", "name": BRAND},
         "mainEntityOfPage": f"{BASE}/{path}/"},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in a["faqs"]]}]
    body = f"""<section class="page-hero"><div class="wrap">{crumbs}
<span class="eyebrow">{esc(p["cat"])}</span><h1>{esc(title)}</h1><p class="lead">{esc(a["intro"])}</p>
<p class="card-meta">By {BRAND} editorial team &middot; Published {esc(a.get("date_label","1 January 2027"))} &middot; United States locality, metric conversions shown</p>
<div class="hero-ctas"><a class="btn btn-accent" href="/get-a-quote/">Prepare a Plumbing Enquiry</a>
<a class="btn btn-ghost" href="/guides/latest-articles/">Back to Latest Articles</a></div></div></section>
<section class="section"><div class="wrap split">
<div class="prose reveal">
<div class="quick-answer"><h2>Quick answer</h2><p>{esc(a["quick"])}</p></div>
<figure class="article-thumb"><img src="/assets/thumbs/{a['slug']}.svg" alt="{esc(a["alt"])}" width="1200" height="900" fetchpriority="high" decoding="async">
<figcaption>{esc(a["alt"])}. Original illustration for this article.</figcaption></figure>
<h2>At a glance</h2>{render_table(a["glance"])}
<details class="toc"><summary>Table of Contents <span class="toc-arrow" aria-hidden="true">+</span></summary>
<nav aria-label="Table of contents"><ul>{toc_items}</ul></nav></details>
{secs}
<h2 id="worked-example">Worked example</h2><div class="worked"><p>{esc(a["example"])}</p></div>
<h2>Safety and professional limits</h2>
<p>Isolate water and, where relevant, power before opening any plumbing system. Gas, electrical, sewage and concealed pipework belong with qualified professionals. Emergency content on this site is first-step information only and does not claim availability. Cost content explains drivers only and publishes no prices.</p>
<h2 id="sources-checked">Sources checked</h2>
<p>Checked against the sources below on {esc(a.get("date_label","1 January 2027"))}. Figures in this article are attributed in the text to their source.</p>
<ul class="source-list">{sources}</ul>
<h2>Related reading</h2><ul class="source-list">{links}</ul>
</div>
<aside class="side reveal"><figure class="side-img">{img_tag(p["img"], 1000, eager=True)}<figcaption>{esc(IMAGES[p["img"]][1])}. Illustrative photo: Pexels.</figcaption></figure>
<div class="side-box"><h3>Planning this work?</h3><p>Describe the job and prepare an enquiry summary you can share with a qualified local plumber. The form prepares a copyable summary only.</p>
<a class="btn btn-primary" href="/get-a-quote/">Get a Plumbing Quote</a>
<a class="side-link" href="/search/">Search services and guides</a></div></aside>
</div></section>
<section class="section section-alt"><div class="wrap narrow">{section_head("Questions", "Frequently asked questions")}
<div class="faq-list" id="faqs">{faqs}</div></div></section>
<section class="section"><div class="wrap">{section_head("Keep exploring", "More new plumbing guides")}
<div class="grid grid-4">{related_cards}</div></div></section>"""
    return shell(a["seo"], a["meta"], path, body, schema=schema, og_img=p["img"])


def detail_page(p):
    if p.get("rich"):
        return rich_article_page(p)
    path, title = p["path"], p["title"]
    hub_label, hub = HUB_OF.get(path, ("Guides & Resources", "guides"))
    if path.startswith("guides/cost/"): hub_label, hub = "Plumbing Cost Guides", "guides/cost"
    if path.startswith("guides/articles/"): hub_label, hub = "Latest Articles", "guides/latest-articles"
    crumbs, crumb_schema = breadcrumbs([(hub_label, f"/{hub}/"), (title, f"/{path}/")])
    signs = "".join(f"<li>{esc(s)}</li>" for s in p["signs"])
    options = "".join(f'<div class="option reveal"><h3>{esc(n)}</h3><p>{esc(d)}</p></div>' for n, d in p["options"])
    process = "".join(f'<li><strong>{esc(n)}.</strong> {esc(d)}</li>' for n, d in PROCESS[p["kind"]])
    faqs = "".join(f'<div class="faq-item"><h3><button class="faq-q" aria-expanded="false">{esc(q)}'
                   f'<span class="faq-icon" aria-hidden="true">+</span></button></h3>'
                   f'<div class="faq-a" hidden><p>{esc(a)}</p></div></div>' for q, a in p["faqs"])
    related = [q["path"] for q in PAGES if q["cat"] == p["cat"] and q["path"] != path][:4]
    if len(related) < 4:
        related += [q["path"] for q in PAGES if q["path"] not in related and q["path"] != path][:4 - len(related)]
    related_cards = "".join(card(r, "Explore") for r in related)
    schema = [crumb_schema]
    if p["kind"] in ("article", "guide"):
        schema.append({"@context": "https://schema.org", "@type": "Article", "headline": title,
                       "description": first_sentence(p["intro"], 160), "image": img_url(p["img"], 1200),
                       "author": {"@type": "Organization", "name": BRAND},
                       "publisher": {"@type": "Organization", "name": BRAND},
                       "mainEntityOfPage": f"{BASE}/{path}/"})
    body = f"""<section class="page-hero"><div class="wrap">{crumbs}
<span class="eyebrow">{esc(p["cat"])}</span><h1>{esc(title)}</h1><p class="lead">{esc(p["intro"])}</p>
<div class="hero-ctas"><a class="btn btn-accent" href="/get-a-quote/">Request a Plumbing Quote</a>
<a class="btn btn-ghost" href="/{hub}/">Back to {esc(hub_label)}</a></div></div></section>
<section class="section"><div class="wrap split">
<div class="prose reveal"><h2>Warning signs and when this applies</h2>
<p>Recognising the pattern early usually means a smaller, cheaper and less disruptive fix. The following signs suggest {esc(title.lower())} deserves attention:</p>
<ul class="check-list">{signs}</ul>
<h2>Options and considerations</h2><div class="options">{options}</div>
<h2>What a professional visit usually involves</h2><ol class="steps">{process}</ol>
<h2>Safety notes</h2>
<p>Isolate water and, where relevant, power before opening any part of a plumbing system. Never work on gas components, sealed heating systems or electrical connections unless you are qualified and permitted to do so in your region. If water is uncontrolled, sewage is backing up, or a leak threatens electrics, treat the situation as urgent and contact a qualified professional. This page is general information, not a substitute for advice on your specific property.</p>
<h2>When to call a professional</h2>
<p>Call a qualified plumber when the cause is hidden behind walls or floors, when the same fault keeps returning, when safety components such as relief valves are involved, or when local rules require certified work. A clear description of symptoms, timing and what you have already checked helps the professional diagnose faster and quote more accurately.</p>
</div>
<aside class="side reveal"><figure class="side-img">{img_tag(p["img"], 1000, eager=True)}<figcaption>{esc(IMAGES[p["img"]][1])}. Photo: Pexels.</figcaption></figure>
<div class="side-box"><h3>Planning this work?</h3><p>Describe the job and prepare an enquiry summary you can share with a qualified local plumber.</p>
<a class="btn btn-primary" href="/get-a-quote/">Get a Plumbing Quote</a>
<a class="side-link" href="/search/">Search services and guides</a></div></aside>
</div></section>
<section class="section section-alt"><div class="wrap">{section_head("Questions", title + ": common questions")}
<div class="faq-list">{faqs}</div></div></section>
<section class="section"><div class="wrap">{section_head("Keep exploring", "Related services and guides")}
<div class="grid grid-4">{related_cards}</div></div></section>"""
    return shell(f"{title} | {BRAND}", first_sentence(p["intro"], 158), path, body, schema=schema, og_img=p["img"])

def hub_page(path, title, eyebrow, intro, imgkey, paths, cta="Explore", extra=""):
    crumbs, crumb_schema = breadcrumbs([(title, f"/{path}/")])
    cards = "".join(card(p, cta) for p in paths)
    body = f"""<section class="page-hero"><div class="wrap">{crumbs}<span class="eyebrow">{esc(eyebrow)}</span>
<h1>{esc(title)}</h1><p class="lead">{esc(intro)}</p></div></section>
<section class="section"><div class="wrap"><div class="grid grid-4">{cards}</div>{extra}</div></section>"""
    return shell(f"{title} | {BRAND}", first_sentence(intro, 158), path, body, schema=[crumb_schema], og_img=imgkey)

HOME_FAQS = [
    ("What are the common signs of a leaking pipe?", "Damp patches, staining, musty smells, a drop in pressure, the sound of running water when outlets are closed, and a water meter that moves with everything turned off. Any one of these deserves investigation."),
    ("When should a water heater be replaced?", "When the tank leaks from its body, corrosion is advanced, repairs repeat in a short period, or capacity no longer meets household demand. Age alone is a weaker signal than condition."),
    ("What causes low water pressure?", "Supply limits, partly closed valves, scaled pipework, blocked aerators or filters, and undersized incoming pipework are the usual causes. Checking whether one fixture or the whole home is affected narrows it down quickly."),
    ("How can I prevent clogged drains?", "Use drain covers, keep cooking fat out of sinks, avoid flushing wipes, and clear hair from bathroom wastes regularly. Recurring clogs in the same drain suggest a structural cause worth inspecting."),
    ("What is the difference between tank and tankless water heaters?", "Tank systems store heated water ready for peak demand, with some standby heat loss. Tankless systems heat water on demand with no storage, sized by flow rate. Demand, space, energy supply and total cost decide which suits a home."),
    ("What causes sewer line problems?", "Root invasion, displaced or cracked joints, ground movement, grease build-up and age-related material failure. A camera inspection shows which of these is present before repair is quoted."),
    ("When should I contact an emergency plumber?", "When water is uncontrolled, sewage is backing up, or a leak threatens electrics or the structure. Isolate the water first if it is safe to do so. This site is an information resource and does not claim emergency availability."),
    ("How can I detect hidden water leaks?", "Start with the meter test: close all outlets, note the reading, wait, and check again. Isolation valves narrow the section, and acoustic or thermal detection pinpoints the leak before surfaces are opened."),
    ("What causes water heater leaks?", "Failed fittings, valves and relief discharge are repairable; a leak from the tank body usually means the lining has corroded through and replacement is needed."),
    ("How often should plumbing systems be inspected?", "A homeowner visual check each season, water heater servicing about once a year, and professional inspection when symptoms appear or before buying a property are sensible intervals."),
]

def faq_accordion(faqs):
    return "".join(f'<div class="faq-item"><h3><button class="faq-q" aria-expanded="false">{esc(q)}'
                   f'<span class="faq-icon" aria-hidden="true">+</span></button></h3>'
                   f'<div class="faq-a" hidden><p>{esc(a)}</p></div></div>' for q, a in faqs)

GALLERY = [
    ("pipe-repair", "Pipe Repair", "install_steel_pipes", "Illustrative example: steel pipe installation work."),
    ("pipe-repair", "Pipe Repair", "copper_pipe_bend", "Illustrative example: bending copper pipe to shape."),
    ("water-heater", "Water Heater Installation", "laundry_heater", "Illustrative example: water heater in a laundry room."),
    ("water-heater", "Water Heater Installation", "boiler_hands", "Illustrative example: boiler maintenance and adjustment."),
    ("kitchen", "Kitchen Plumbing", "kitchen_sink_marble_black", "Illustrative example: kitchen sink with marble backsplash."),
    ("kitchen", "Kitchen Plumbing", "faucet_running", "Illustrative example: chrome kitchen faucet in use."),
    ("bathroom", "Bathroom Plumbing", "bath_glass_shower", "Illustrative example: glass shower with sleek fixtures."),
    ("bathroom", "Bathroom Plumbing", "bath_wood_marble", "Illustrative example: basin and bathtub with marble accents."),
    ("sewer-drainage", "Sewer & Drainage", "pipe_network_valves", "Illustrative example: pipe network with valves."),
    ("sewer-drainage", "Sewer & Drainage", "sink_drain_chrome", "Illustrative example: chrome sink drain detail."),
    ("water-supply", "Water Supply Systems", "water_meters", "Illustrative example: water meters connected by pipes."),
    ("water-supply", "Water Supply Systems", "manifold_gauges", "Illustrative example: manifold with pressure gauges."),
]
GALLERY_CATS = [("all", "All"), ("pipe-repair", "Pipe Repair"), ("water-heater", "Water Heater Installation"),
                ("kitchen", "Kitchen Plumbing"), ("bathroom", "Bathroom Plumbing"),
                ("sewer-drainage", "Sewer & Drainage"), ("water-supply", "Water Supply Systems")]

def link_list(items):
    return '<ul class="feature-links">' + "".join(
        f'<li><a href="/{p}/">{esc(t)} <span aria-hidden="true">&rarr;</span></a></li>' for t, p in items) + "</ul>"

def homepage():
    benefits = [
        ("Plumbing Solutions", "Clear explanations of repair, replacement and installation options for every part of the home."),
        ("Water System Guidance", "Heaters, pressure, filtration and supply systems explained in plain language."),
        ("Drainage & Sewer Resources", "From slow drains to sewer inspection, understand causes before paying for fixes."),
        ("Home Maintenance Knowledge", "Seasonal checks and habits that prevent leaks, clogs and water damage."),
    ]
    benefit_html = "".join(
        f'<div class="benefit reveal"><span class="benefit-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3c3.5 4.7 6.5 8.2 6.5 11.5a6.5 6.5 0 1 1-13 0C5.5 11.2 8.5 7.7 12 3z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8.5 14.5c1.2-1 2.3-1 3.5 0s2.3 1 3.5 0" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
        for t, d in benefits)
    services8 = ["services/pipe-repair", "services/water-heater-installation", "services/emergency-plumbing",
                 "drainage-sewer/sewer-line-repair", "drainage-sewer/drain-cleaning", "services/leak-detection",
                 "services/faucet-installation", "drainage-sewer/main-water-line-services"]
    service_titles = {"drainage-sewer/sewer-line-repair": "Sewer Line Services", "services/faucet-installation": "Faucet & Fixture Installation",
                      "drainage-sewer/main-water-line-services": "Water Line Repair"}
    svc_cards = ""
    for p in services8:
        pg = BY_PATH[p]
        svc_cards += (f'<article class="card reveal"><a class="card-media" href="/{p}/">{img_tag(pg["img"], 800)}</a>'
                      f'<div class="card-body"><span class="card-cat">{esc(pg["cat"])}</span>'
                      f'<h3><a href="/{p}/">{esc(service_titles.get(p, pg["title"]))}</a></h3>'
                      f'<p>{esc(first_sentence(pg["intro"], 120))}</p>'
                      f'<a class="card-link" href="/{p}/">Explore Service <span aria-hidden="true">&rarr;</span></a></div></article>')
    sewer4 = "".join(card(p, "Explore") for p in ["drainage-sewer/drain-cleaning", "drainage-sewer/clogged-drain-repair",
                                                   "drainage-sewer/sewer-line-repair", "drainage-sewer/sewer-inspection"])
    # rename clogged/inspection cards in copy via cat labels is fine as titles exist
    emergency3 = [
        ("Burst Pipes", "A split pipe can release a large volume of water quickly. Isolate the supply, protect electrics and read the first steps.", "services/burst-pipe-emergencies"),
        ("Major Water Leaks", "Failed hoses and joints flood quietly. Learn how to stop the water and limit damage in the first minutes.", "services/leak-detection"),
        ("Overflowing Drains", "Back-ups and overflows point to blockages beyond one fixture. Understand causes and safe first actions.", "services/overflowing-toilets"),
    ]
    emerg_html = "".join(f'<article class="dark-card reveal"><h3>{esc(t)}</h3><p>{esc(d)}</p>'
                         f'<a class="card-link light" href="/{p}/">Read the guide <span aria-hidden="true">&rarr;</span></a></article>'
                         for t, d, p in emergency3)
    damage4 = [
        ("Preventing Pipe Leaks", "Hoses, connectors, pressure control and insulation: the maintenance that stops leaks starting.", "guides/water-damage-prevention"),
        ("Identifying Hidden Water Leaks", "Meter tests, moisture signs and detection methods that find leaks before damage spreads.", "guides/articles/signs-of-a-hidden-water-leak"),
        ("Understanding Water Damage", "How prolonged moisture affects timber, plaster and flooring, and why drying matters.", "guides/water-damage-prevention"),
        ("Plumbing Maintenance Checklist", "Seasonal checks for valves, heaters, traps and visible pipework in one routine.", "guides/plumbing-maintenance-checklist"),
    ]
    damage_html = "".join(f'<article class="card reveal"><div class="card-body"><span class="card-cat">Prevention</span>'
                          f'<h3><a href="/{p}/">{esc(t)}</a></h3><p>{esc(d)}</p>'
                          f'<a class="card-link" href="/{p}/">Explore <span aria-hidden="true">&rarr;</span></a></div></article>'
                          for t, d, p in damage4)
    fixtures = [
        ("Modern Faucets", "faucet_black", "Choosing and fitting faucets that suit pressure, sink and daily use.", "services/faucet-installation"),
        ("Kitchen Sinks", "kitchen_sink_white", "Sink styles, wastes and traps that stay watertight under daily load.", "services/sink-installation"),
        ("Bathroom Sinks", "bath_pendant_sink", "Basins, wastes and supply connections for a leak-free bathroom.", "services/sink-installation"),
        ("Modern Toilets", "toilet_small", "Flush systems, soil connections and water-saving choices explained.", "services/toilet-installation"),
        ("Showers", "shower_glass", "Valves, trays, drainage and waterproofing for reliable showers.", "services/shower-installation"),
        ("Bathtubs", "bath_tub", "Fillers, wastes, support and sealing for freestanding and inset baths.", "services/bathtub-plumbing"),
    ]
    fixture_html = "".join(f'<article class="card reveal"><a class="card-media" href="/{p}/">{img_tag(k, 800)}</a>'
                           f'<div class="card-body"><h3><a href="/{p}/">{esc(t)}</a></h3><p>{esc(d)}</p>'
                           f'<a class="card-link" href="/{p}/">Explore Guide <span aria-hidden="true">&rarr;</span></a></div></article>'
                           for t, k, d, p in fixtures)
    cost4 = "".join(card(p, "Read Guide", "Cost Guide") for p in
                    ["guides/cost/pipe-repair-cost", "guides/cost/water-heater-installation-cost",
                     "guides/cost/drain-cleaning-cost", "guides/cost/sewer-line-repair-cost"])
    gallery_filters = "".join(f'<button class="filter-btn{" active" if i == 0 else ""}" data-filter="{c}" aria-pressed="{"true" if i == 0 else "false"}">{esc(t)}</button>'
                              for i, (c, t) in enumerate(GALLERY_CATS))
    gallery_items = ""
    for cat, label, key, desc in GALLERY:
        gallery_items += (f'<figure class="gallery-item reveal" data-cat="{cat}">'
                          f'<button class="gallery-open" data-full="{img_url(key, 1600)}" data-caption="{esc(desc)}" aria-label="View larger image: {esc(label)}">'
                          f'{img_tag(key, 800)}</button><figcaption><span class="card-cat">{esc(label)}</span>'
                          f'<p>{esc(desc)}</p><span class="gallery-view">View Project</span></figcaption></figure>')
    tips = [
        ("Check for Visible Leaks", "Look under sinks, around toilets and at the heater base each month. Small moisture found early prevents expensive damage.", "guides/plumbing-maintenance-checklist"),
        ("Maintain Your Drains", "Drain covers, no cooking fat in sinks and regular hair clearing keep wastewater flowing without harsh chemicals.", "drainage-sewer/drain-cleaning"),
        ("Understand Water Pressure", "Too low starves showers; too high stresses hoses and valves. A simple gauge reading tells you where you stand.", "water-systems/water-pressure-solutions"),
        ("Monitor Your Water Heater", "Listen for rumbling, watch for moisture at the base and keep flushing and safety checks on schedule.", "services/water-heater-maintenance"),
    ]
    tips_html = "".join(f'<article class="card reveal"><div class="card-body"><span class="card-cat">Maintenance</span>'
                        f'<h3><a href="/{p}/">{esc(t)}</a></h3><p>{esc(d)}</p>'
                        f'<a class="card-link" href="/{p}/">Read the guide <span aria-hidden="true">&rarr;</span></a></div></article>'
                        for t, d, p in tips)
    articles6 = [f"guides/articles/{a['slug']}" for a in NEW_ARTICLES[:6]]
    article_html = ""
    for p in articles6:
        pg = BY_PATH[p]
        _media = (f'<img src="/assets/thumbs/{pg["rich"]["slug"]}.svg" alt="{esc(pg["rich"]["alt"])}" width="1200" height="900" style="aspect-ratio:4/3" loading="lazy" decoding="async">' if pg.get("rich") else img_tag(pg["img"], 800))
        article_html += (f'<article class="card reveal"><a class="card-media" href="/{p}/">{_media}</a>'
                         f'<div class="card-body"><span class="card-cat">{esc(pg["cat"])}</span>'
                         f'<h3><a href="/{p}/">{esc(pg["title"])}</a></h3><p>{esc(first_sentence(pg["intro"], 120))}</p>'
                         f'<p class="card-meta">By {BRAND} editorial team &middot; {esc(pg["rich"].get("date_label","1 January 2027"))}</p>'
                         f'<a class="card-link" href="/{p}/">Read More <span aria-hidden="true">&rarr;</span></a></div></article>')
    why = [
        ("Recognize Plumbing Problems", "Spot warning signs early, when fixes are smaller, cheaper and less disruptive."),
        ("Understand Repair Options", "Compare repair, replacement and upgrade routes with honest pros and cons."),
        ("Maintain Water Systems", "Routine checks that extend the life of pipes, heaters and fixtures."),
        ("Know When to Call Professionals", "Clear guidance on safety limits: gas, electrics, sewage and hidden pipework."),
    ]
    why_html = "".join(f'<div class="benefit reveal"><span class="benefit-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8.5 12.5l2.5 2.5 4.5-5.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
                       for t, d in why)

    body = f"""
<section class="hero"><div class="hero-media">{img_tag("hero_bath", 1800, eager=True, ratio="16/9")}</div>
<div class="hero-overlay"></div><div class="wrap hero-in">
<span class="eyebrow eyebrow-light">Plumbing, water systems and drainage guidance</span>
<h1>Reliable Plumbing Solutions for Your Home</h1>
<p>Explore plumbing services, pipe repair solutions, water heater systems, drainage guidance and practical resources to keep your home's water systems working properly.</p>
<div class="hero-ctas"><a class="btn btn-accent btn-lg" href="/services/">Explore Plumbing Services</a>
<a class="btn btn-outline-light btn-lg" href="/get-a-quote/">Request a Plumbing Quote</a></div>
<p class="hero-note">{TAGLINE}</p></div></section>

<section class="section benefits"><div class="wrap"><div class="grid grid-4">{benefit_html}</div></div></section>

<section class="section"><div class="wrap">
{section_head("Plumbing Services", "Complete Plumbing Solutions for Every Home", "From leaking pipes to water heater installations, explore plumbing services and discover solutions for common household water system problems.")}
<div class="grid grid-4">{svc_cards}</div>
<div class="center-cta"><a class="btn btn-primary" href="/services/">Explore All Plumbing Services</a></div>
</div></section>

<section class="section section-alt"><div class="wrap split">
<figure class="split-img reveal">{img_tag("pipe_repair_wrench", 1200)}<figcaption>Plumber repairing a pipe with a wrench. Photo: Pexels.</figcaption></figure>
<div class="reveal"><span class="eyebrow">Pipe Repair &amp; Leak Detection</span>
<h2>Find Plumbing Problems Before They Become Bigger Issues</h2>
<p>Leaking pipes, damaged connections and unusual water pressure can indicate plumbing problems. Learn about common warning signs, repair options and when professional plumbing assistance may be necessary.</p>
{link_list([("Common Causes of Pipe Leaks", "services/leaking-pipe-repair"), ("Signs of Pipe Damage", "guides/pipe-repair-guides"), ("Burst Pipe Prevention", "services/frozen-pipe-solutions"), ("Pipe Repair vs Replacement", "services/pipe-replacement")])}
<a class="btn btn-primary" href="/services/pipe-repair/">Explore Pipe Repair Solutions</a></div>
</div></section>

<section class="section"><div class="wrap split split-rev">
<div class="reveal"><span class="eyebrow">Water Heater Systems</span>
<h2>Discover Better Hot Water Solutions for Your Home</h2>
<p>Explore different water heater systems, installation considerations, maintenance requirements and common water heating problems.</p>
{link_list([("Water Heater Installation", "services/water-heater-installation"), ("Water Heater Repair", "services/water-heater-repair"), ("Tank vs Tankless Water Heaters", "water-systems/tank-vs-tankless-water-heaters"), ("Water Heater Maintenance", "services/water-heater-maintenance"), ("Common Water Heater Problems", "guides/water-heater-guides")])}
<a class="btn btn-primary" href="/water-systems/water-heaters/">Explore Water Heater Solutions</a></div>
<figure class="split-img reveal">{img_tag("laundry_heater", 1200)}<figcaption>Water heater installed in a laundry room. Photo: Pexels.</figcaption></figure>
</div></section>

<section class="section section-alt"><div class="wrap">
{section_head("Sewer & Drainage", "Keep Your Drainage & Sewer Systems Flowing", "Understand drainage problems, clogged pipes, sewer line issues and maintenance options that can help maintain your property's plumbing infrastructure.")}
<div class="grid grid-4">{sewer4}</div>
<div class="center-cta"><a class="btn btn-primary" href="/drainage-sewer/">Explore Drainage &amp; Sewer Services</a></div>
</div></section>

<section class="section section-dark"><div class="wrap">
{section_head("Emergency Plumbing", "Plumbing Problems Need Attention. Know What to Do.", "Unexpected leaks, burst pipes and overflowing fixtures can require prompt attention. Understand the first steps to take and when to contact a qualified plumbing professional.")}
<div class="grid grid-3">{emerg_html}</div>
<div class="safety-box reveal"><h3>Practical safety guidance</h3><ul>
<li>Shut off the relevant water supply when it is safe to do so.</li>
<li>Avoid contact with electrical equipment exposed to water; switch off affected circuits from a dry location.</li>
<li>Contact qualified professionals for urgent repairs, especially where sewage or electrics are involved.</li></ul>
<p class="dark-note">This website is an information resource and does not claim emergency service availability. Verified emergency contact details will be published here only if the business genuinely provides them.</p>
<a class="btn btn-accent" href="/guides/emergency-plumbing-guides/">Explore Emergency Plumbing Guides</a></div>
</div></section>

<section class="section"><div class="wrap">
{section_head("Water Damage Prevention", "Protect Your Home From Plumbing-Related Water Damage", "Learn how plumbing leaks, pipe failures and drainage problems can affect your property and discover practical ways to identify potential warning signs. Plumbing repair stops the source; specialist restoration dries and rebuilds. They are different services, and serious incidents may need both.")}
<div class="grid grid-4">{damage_html}</div>
<div class="center-cta"><a class="btn btn-primary" href="/guides/water-damage-prevention/">Explore Water Damage Prevention</a></div>
</div></section>

<section class="section section-alt"><div class="wrap">
{section_head("Fixtures & Installation", "Upgrade Your Home With Modern Plumbing Fixtures")}
<div class="grid grid-3">{fixture_html}</div>
</div></section>

<section class="section"><div class="wrap">
{section_head("Cost & Planning Guides", "Understand Plumbing Costs Before Starting Your Project", "Honest cost guidance explains the factors instead of inventing prices: type of plumbing issue, material requirements, accessibility, labor, installation complexity and location. No fabricated prices or averages are published on this site.")}
<div class="grid grid-4">{cost4}</div>
</div></section>

<section class="section section-alt"><div class="wrap">
{section_head("Project Gallery", "Explore Professional Plumbing Installations", "Illustrative examples of plumbing work and finished installations. Images are labelled as illustrative and are not presented as completed projects by this brand.")}
<div class="gallery-filters" role="group" aria-label="Filter gallery by category">{gallery_filters}</div>
<div class="gallery-grid">{gallery_items}</div>
<div class="center-cta"><a class="btn btn-primary" href="/projects/">Explore Project Categories</a></div>
</div></section>

<section class="section"><div class="wrap">
{section_head("Maintenance Tips", "Simple Plumbing Knowledge for Better Home Maintenance", "Practical, low-risk checks and habits. Potentially hazardous work involving gas, electrics or concealed pipework belongs with qualified professionals.")}
<div class="grid grid-4">{tips_html}</div>
</div></section>

<section class="section section-alt"><div class="wrap">
{section_head("Latest Articles", "Explore Our Latest Plumbing Guides")}
<div class="grid grid-3">{article_html}</div>
<div class="center-cta"><a class="btn btn-primary" href="/guides/latest-articles/">View All Articles</a></div>
</div></section>

<section class="section"><div class="wrap">
{section_head("Why It Matters", "Make Smarter Decisions About Your Home's Plumbing")}
<div class="grid grid-4">{why_html}</div>
</div></section>

<section class="section section-alt"><div class="wrap narrow">
{section_head("FAQs", "Frequently Asked Plumbing Questions")}
<div class="faq-list">{faq_accordion(HOME_FAQS)}</div>
<div class="center-cta"><a class="btn btn-ghost" href="/faqs/">View All Plumbing FAQs</a></div>
</div></section>

<section class="final-cta"><div class="hero-media">{img_tag("bath_window", 1800, ratio="16/9")}</div><div class="hero-overlay"></div>
<div class="wrap final-in reveal"><h2>Take the Right Step Toward Better Plumbing</h2>
<p>Explore plumbing solutions, understand your options and find the information you need to improve your home's water systems.</p>
<div class="hero-ctas"><a class="btn btn-accent btn-lg" href="/services/">Explore Plumbing Services</a>
<a class="btn btn-outline-light btn-lg" href="/contact/">Contact Us</a></div></div></section>

<section class="section newsletter"><div class="wrap narrow reveal">
{section_head("Newsletter", "Get Helpful Plumbing Tips & Home Maintenance Guides", "Receive practical plumbing advice, water system information and helpful homeowner resources.")}
<form id="newsletterForm" novalidate>
<label class="sr-only" for="newsletterEmail">Email address</label>
<div class="newsletter-row"><input type="email" id="newsletterEmail" name="email" placeholder="Your email address" autocomplete="email" required>
<button class="btn btn-primary" type="submit">Subscribe</button></div>
<p class="field-error" id="newsletterError" role="alert" hidden></p>
<p class="form-note">By subscribing you consent to receive plumbing tips by email. See our <a href="/privacy-policy/">privacy policy</a>. Note: the sending backend is not connected yet, so addresses are not stored at this time.</p>
<p class="form-success" id="newsletterSuccess" role="status" hidden></p>
</form></div></section>
<dialog class="lightbox" id="lightbox" aria-label="Image viewer">
<button class="lightbox-close" id="lightboxClose" aria-label="Close image viewer">&times;</button>
<img id="lightboxImg" alt=""><p id="lightboxCaption"></p></dialog>"""
    return shell("Plumbing Services, Pipe Repair & Water Heater Guides | " + BRAND,
                 "Explore pipe repair, water heater installation, sewer lines, emergency plumbing and drainage solutions. Discover practical plumbing guides for your home.",
                 "", body, active="home")

def simple_page(path, title, eyebrow, intro, sections, imgkey="hero_bath", active=""):
    crumbs, crumb_schema = breadcrumbs([(title, f"/{path}/")])
    secs = "".join(f'<h2>{esc(h)}</h2>' + "".join(f"<p>{p}</p>" for p in paras) for h, paras in sections)
    body = f"""<section class="page-hero"><div class="wrap">{crumbs}<span class="eyebrow">{esc(eyebrow)}</span>
<h1>{esc(title)}</h1><p class="lead">{esc(intro)}</p></div></section>
<section class="section"><div class="wrap split"><div class="prose reveal">{secs}</div>
<aside class="side reveal"><figure class="side-img">{img_tag(imgkey, 1000, eager=True)}<figcaption>{esc(IMAGES[imgkey][1])}. Photo: Pexels.</figcaption></figure>
<div class="side-box"><h3>Explore plumbing services</h3><p>Browse services, water systems, drainage and guides.</p>
<a class="btn btn-primary" href="/services/">Explore Services</a><a class="side-link" href="/get-a-quote/">Get a Plumbing Quote</a></div></aside>
</div></section>"""
    return shell(f"{title} | {BRAND}", first_sentence(intro, 158), path, body, active=active,
                 schema=[crumb_schema], og_img=imgkey)

def quote_page():
    crumbs, crumb_schema = breadcrumbs([("Get a Plumbing Quote", "/get-a-quote/")])
    opts = "".join(f'<option value="{esc(p["title"])}">{esc(p["title"])}</option>'
                   for p in PAGES if p["kind"] == "service")
    body = f"""<section class="page-hero"><div class="wrap">{crumbs}<span class="eyebrow">Quote Request</span>
<h1>Get a Plumbing Quote</h1><p class="lead">Describe the work and prepare a clear enquiry summary. Online sending is not connected yet, so nothing is submitted or stored: the form validates your details and prepares a summary you can share with a qualified local plumber.</p></div></section>
<section class="section"><div class="wrap split"><div class="reveal">
<form id="quoteForm" novalidate>
<div class="form-grid">
<div class="field"><label for="qName">Full name *</label><input id="qName" name="name" autocomplete="name" required>
<p class="field-error" data-error-for="qName" role="alert" hidden></p></div>
<div class="field"><label for="qContact">Email or phone *</label><input id="qContact" name="contact" autocomplete="email" required>
<p class="field-error" data-error-for="qContact" role="alert" hidden></p></div>
<div class="field"><label for="qService">Service needed *</label>
<select id="qService" name="service" required><option value="">Select a service</option>{opts}<option value="Other plumbing work">Other plumbing work</option></select>
<p class="field-error" data-error-for="qService" role="alert" hidden></p></div>
<div class="field"><label for="qProperty">Property type *</label>
<select id="qProperty" name="property" required><option value="">Select property type</option>
<option>House</option><option>Apartment or flat</option><option>Commercial premises</option><option>Other</option></select>
<p class="field-error" data-error-for="qProperty" role="alert" hidden></p></div>
<div class="field field-wide"><label for="qDesc">Describe the problem or project *</label>
<textarea id="qDesc" name="description" rows="5" required placeholder="What is happening, where, and since when? Include fixture, room and any shut-off steps already taken."></textarea>
<p class="field-error" data-error-for="qDesc" role="alert" hidden></p></div>
<div class="field"><label for="qTiming">Preferred timing</label>
<select id="qTiming" name="timing"><option>As soon as possible</option><option>Within a week</option>
<option>Within a month</option><option>Planning ahead, no rush</option></select></div>
</div>
<p class="form-note">Privacy: your details stay in your browser. Nothing is sent or stored until a form backend is connected and this notice is updated. See our <a href="/privacy-policy/">privacy policy</a>.</p>
<button class="btn btn-accent btn-lg" type="submit">Prepare My Enquiry</button>
<div class="form-success" id="quoteSummary" role="status" hidden></div>
</form></div>
<aside class="side reveal"><figure class="side-img">{img_tag("plumber_wrench", 1000, eager=True)}<figcaption>{esc(IMAGES["plumber_wrench"][1])}. Photo: Pexels.</figcaption></figure>
<div class="side-box"><h3>Before you enquire</h3><p>Note the fixture, room, when the problem started and whether water is isolated. Photos of the affected area help a plumber quote accurately.</p>
<a class="side-link" href="/guides/emergency-plumbing-guides/">Emergency first steps</a>
<a class="side-link" href="/guides/cost/">Understand cost factors</a></div></aside>
</div></section>"""
    return shell(f"Get a Plumbing Quote | {BRAND}",
                 "Prepare a plumbing quote enquiry: describe the service, property and problem, with clear validation and an honest summary.",
                 "get-a-quote", body, schema=[crumb_schema], og_img="plumber_wrench")

def contact_page():
    crumbs, crumb_schema = breadcrumbs([("Contact Us", "/contact/")])
    body = f"""<section class="page-hero"><div class="wrap">{crumbs}<span class="eyebrow">Contact</span>
<h1>Contact Us</h1><p class="lead">Verified phone and email details will be published here once confirmed. Until then, use the quote form to prepare an enquiry summary, or browse services and guides for guidance.</p></div></section>
<section class="section"><div class="wrap split"><div class="prose reveal">
<h2>How to reach us</h2>
<p>We do not publish contact details that have not been verified, and we do not claim emergency availability that has not been confirmed. When verified phone, email and service information are available, this page and the site header and footer will carry them.</p>
<h2>Prepare an enquiry</h2>
<p>The <a href="/get-a-quote/">quote form</a> validates your details and prepares a summary in your browser. Online sending is not connected yet, so nothing is submitted or stored at this time.</p>
<h2>Find guidance fast</h2>
<p>Use <a href="/search/">site search</a> for services, guides and FAQs, or start with <a href="/guides/emergency-plumbing-guides/">emergency first steps</a> if water is escaping now.</p>
</div><aside class="side reveal"><figure class="side-img">{img_tag("bath_sink_tap", 1000, eager=True)}<figcaption>{esc(IMAGES["bath_sink_tap"][1])}. Photo: Pexels.</figcaption></figure>
<div class="side-box"><h3>Get a plumbing quote</h3><p>Describe the work and prepare a clear enquiry summary.</p>
<a class="btn btn-primary" href="/get-a-quote/">Get a Plumbing Quote</a></div></aside></div></section>"""
    return shell(f"Contact Us | {BRAND}", "Contact information status and how to prepare a plumbing enquiry.",
                 "contact", body, schema=[crumb_schema], og_img="bath_sink_tap")

def search_page():
    crumbs, crumb_schema = breadcrumbs([("Search", "/search/")])
    body = f"""<section class="page-hero"><div class="wrap">{crumbs}<span class="eyebrow">Search</span>
<h1>Search Plumbing Services &amp; Guides</h1><p class="lead">Search plumbing services, pipe repair, water heaters, sewer lines, drainage, maintenance guides, articles and FAQs.</p></div></section>
<section class="section"><div class="wrap narrow">
<form id="searchForm" role="search">
<label class="sr-only" for="searchInput">Search the site</label>
<div class="newsletter-row"><input type="search" id="searchInput" placeholder="Try: burst pipe, tankless, drain cleaning" autocomplete="off">
<button class="btn btn-primary" type="submit">Search</button>
<button class="btn btn-ghost" type="button" id="searchClear">Clear</button></div>
<div class="search-suggest" id="searchSuggest" aria-label="Search suggestions"></div>
</form>
<p class="search-status" id="searchStatus" role="status"></p>
<div class="search-results" id="searchResults"></div>
</div></section>"""
    return shell(f"Search | {BRAND}", "Search plumbing services, water heaters, drainage, guides, articles and FAQs.",
                 "search", body, schema=[crumb_schema], noindex=True)

def faqs_page():
    crumbs, crumb_schema = breadcrumbs([("Plumbing FAQs", "/faqs/")])
    faq_schema = {"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q,
                                  "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HOME_FAQS]}
    body = f"""<section class="page-hero"><div class="wrap">{crumbs}<span class="eyebrow">Guides &amp; Resources</span>
<h1>Frequently Asked Plumbing Questions</h1><p class="lead">Straight answers to the plumbing questions homeowners ask most, from leaking pipes and water heaters to drains, sewer lines and hidden leaks.</p></div></section>
<section class="section"><div class="wrap narrow"><div class="faq-list">{faq_accordion(HOME_FAQS)}</div>
<div class="center-cta"><a class="btn btn-primary" href="/guides/">Explore All Guides</a>
<a class="btn btn-ghost" href="/get-a-quote/">Get a Plumbing Quote</a></div></div></section>"""
    return shell(f"Plumbing FAQs | {BRAND}", "Answers to common plumbing questions: leaks, water heaters, pressure, drains, sewer lines and inspections.",
                 "faqs", body, schema=[crumb_schema, faq_schema])

def not_found():
    body = f"""<section class="page-hero"><div class="wrap"><span class="eyebrow">404</span>
<h1>Page Not Found</h1><p class="lead">The page you are looking for does not exist or may have moved. Try search, or explore plumbing services and guides.</p>
<div class="hero-ctas"><a class="btn btn-accent" href="/search/">Search the Site</a>
<a class="btn btn-ghost" href="/">Back to Home</a></div></div></section>"""
    return shell(f"Page Not Found | {BRAND}", "The requested page could not be found.", "404", body, noindex=True)

def build_all():
    pages = {}   # path -> html ("" = home)
    pages[""] = homepage()
    for p in PAGES:
        pages[p["path"]] = detail_page(p)
    svc = [p for _, ps in MEGA_SERVICES for p in ps]
    pages["services"] = hub_page("services", "Plumbing Services", "Services",
        "Complete plumbing solutions for every home: pipe services, water heaters, emergency guidance and fixture installation, explained clearly before you commit to work.",
        "pipe_repair_wrench", svc, "Explore Service")
    hub, paths = DROPDOWNS["Water Systems"]
    pages[hub] = hub_page(hub, "Water Systems", "Water Systems",
        "Water heaters, filtration, pressure, supply and hot water systems: how they work, how they fail and how to maintain them.",
        "laundry_heater", paths + ["water-systems/tank-vs-tankless-water-heaters"])
    hub, paths = DROPDOWNS["Drainage & Sewer"]
    pages[hub] = hub_page(hub, "Drainage & Sewer", "Drainage & Sewer",
        "Drain cleaning, clogged drain repair, sewer line services, inspection and stormwater drainage, with causes explained before costs are discussed.",
        "sink_drain_chrome", paths)
    hub, paths = DROPDOWNS["Projects"]
    pages[hub] = hub_page(hub, "Plumbing Projects", "Projects",
        "Typical scopes for residential, commercial, pipe repair, water heater, drainage, bathroom and kitchen plumbing projects. Gallery images are illustrative examples, not claimed completions.",
        "bath_glass_shower", paths, "View Project Category")
    guide_paths = ["guides/plumbing-maintenance-guides", "guides/water-heater-guides", "guides/pipe-repair-guides",
                   "guides/drainage-guides", "guides/emergency-plumbing-guides", "guides/water-damage-prevention",
                   "guides/plumbing-maintenance-checklist", "water-systems/tank-vs-tankless-water-heaters"]
    pages["guides"] = hub_page("guides", "Guides & Resources", "Guides & Resources",
        "Plumbing maintenance, water heater, pipe repair, drainage and emergency guides, plus cost guides, FAQs and the latest articles.",
        "wrench_closeup", guide_paths, "Read Guide",
        extra='<div class="center-cta"><a class="btn btn-primary" href="/guides/cost/">Plumbing Cost Guides</a> '
              '<a class="btn btn-ghost" href="/faqs/">Plumbing FAQs</a> '
              '<a class="btn btn-ghost" href="/guides/latest-articles/">Latest Articles</a></div>')
    cost_paths = [p["path"] for p in PAGES if p["path"].startswith("guides/cost/")]
    pages["guides/cost"] = hub_page("guides/cost", "Plumbing Cost Guides", "Cost Guides",
        "Understand plumbing costs before starting your project. These guides explain cost factors honestly and publish no fabricated prices or averages.",
        "wrench_closeup", cost_paths, "Read Guide")
    article_paths = [p["path"] for p in reversed(PAGES) if p["path"].startswith("guides/articles/")]
    pages["guides/latest-articles"] = hub_page("guides/latest-articles", "Latest Articles", "Latest Articles",
        "Recent plumbing guides for homeowners: hidden leaks, water heaters, pressure problems, burst pipes, clogged drains and sewer lines.",
        "faucet_droplets", article_paths, "Read More")
    pages["faqs"] = faqs_page()
    pages["get-a-quote"] = quote_page()
    pages["contact"] = contact_page()
    pages["search"] = search_page()
    pages["about"] = simple_page("about", "About Us", "About",
        "Plumbing & Water Systems is a working brand for a premium plumbing information and services resource, pending final brand and domain confirmation.",
        [("What this site is", ["This platform combines plumbing service discovery with practical homeowner education: pipe repair, water heaters, sewer and drainage guidance, emergency first steps, maintenance knowledge and honest cost-factor guides.",
                                "Content is written to help homeowners recognise problems, understand options and brief qualified professionals accurately. No prices, reviews, ratings, licences, warranties or service locations are published unless verified."]),
         ("What this site is not", ["This site does not claim emergency availability, and it does not publish contact details that have not been verified. Plumbing information here is general guidance, not a substitute for advice on your specific property or for work that local rules reserve to qualified professionals."]),
         ("Editorial standards", ["Guides explain causes, options and safety limits in plain language. Where costs are discussed, factors are explained instead of invented figures. See our <a href=\"/editorial-policy/\">editorial policy</a> for detail."])],
        "bath_wood_marble", active="about")
    pages["privacy-policy"] = simple_page("privacy-policy", "Privacy Policy", "Legal",
        "How this website handles personal information, in plain language.",
        [("Information we collect", ["At present this website does not store form submissions: the quote and newsletter forms validate in your browser and prepare summaries locally, because the sending backend is not connected yet. No personal information is transmitted or stored by those forms.",
                                      "Standard web server logs may record technical data such as IP address, browser type and pages visited, as with most websites. Analytics tools such as GA4 are not connected yet; if they are added, this policy will be updated first."]),
         ("Cookies", ["This site currently sets no marketing or analytics cookies. See the <a href=\"/cookie-policy/\">cookie policy</a> for detail."]),
         ("Your rights", ["When contact details are published and data collection begins, this policy will explain how to access, correct or delete your information. Until then, no form data exists to access or delete."])],
        "bath_plant")
    pages["terms-and-conditions"] = simple_page("terms-and-conditions", "Terms & Conditions", "Legal",
        "The terms that govern use of this website and its plumbing information.",
        [("Information, not professional advice", ["Content on this site is general plumbing information. It is not a substitute for inspection or advice from a qualified professional for your specific property, and work reserved by local rules to qualified persons must be carried out by them."]),
         ("No service claims", ["This site does not claim emergency availability, response times, prices, warranties, licences or service areas. Any such information will be published only when verified."]),
         ("Liability", ["We work to keep guidance accurate and current, but plumbing systems vary and regulations differ by region. Decisions and work undertaken based on this information are your responsibility. Always isolate water and power safely and stop if a task exceeds your competence."])],
        "bath_white")
    pages["cookie-policy"] = simple_page("cookie-policy", "Cookie Policy", "Legal",
        "Which cookies this website uses, and your choices.",
        [("Current cookie use", ["This website currently sets no analytics, marketing or tracking cookies. Fonts and images are loaded from Google Fonts and Pexels image servers, which may receive standard technical request data.",
                                  "If analytics or other cookie-based tools are connected in future, this policy and a consent mechanism will be updated before they are enabled."]),
         ("Managing cookies", ["You can block or delete cookies in your browser settings at any time. Blocking cookies will not affect access to the guides and services information on this site."])],
        "bath_mosaic")
    pages["editorial-policy"] = simple_page("editorial-policy", "Editorial Policy", "Legal",
        "How plumbing content on this site is researched, written and kept honest.",
        [("Accuracy first", ["Guides describe how systems work, common failure causes and safe first steps. Safety limits are stated plainly: gas, electrical, sewage and concealed-pipe work belong with qualified professionals."]),
         ("No fabricated facts", ["We do not publish invented prices, averages, statistics, reviews, ratings, testimonials, licences or credentials. Cost guides explain the factors that drive real quotes instead of quoting universal figures."]),
         ("Illustrative imagery", ["Photography is licensed stock imagery from Pexels, chosen to match the topic. Gallery images are labelled as illustrative examples and are never presented as completed projects by this brand."]),
         ("Corrections", ["When guidance is found to be wrong or outdated, it is corrected. Brand, contact and service information is published only once verified."])],
        "bath_timber")
    # Sitemap page
    all_paths = sorted([p for p in pages if p not in ("search",)] + ["sitemap"])
    groups = {}
    for p in all_paths:
        top = p.split("/")[0] if p else "home"
        groups.setdefault(top, []).append(p)
    def sitemap_title(p):
        if p == "": return "Home"
        if p in BY_PATH: return BY_PATH[p]["title"]
        return p.replace("-", " ").replace("/", " / ").title()
    sitemap_body = ""
    for top in sorted(groups):
        items = "".join(f'<li><a href="/{p}/">{esc(sitemap_title(p))}</a></li>' if p else '<li><a href="/">Home</a></li>'
                        for p in groups[top])
        sitemap_body += f'<div class="sitemap-group"><h2>{esc(top.replace("-", " ").title())}</h2><ul>{items}</ul></div>'
    crumbs, crumb_schema = breadcrumbs([("Sitemap", "/sitemap/")])
    pages["sitemap"] = shell(f"Sitemap | {BRAND}", "Every page on Plumbing & Water Systems, grouped by section.", "sitemap",
        f'<section class="page-hero"><div class="wrap">{crumbs}<span class="eyebrow">Sitemap</span><h1>Sitemap</h1>'
        f'<p class="lead">Every page on this site, grouped by section.</p></div></section>'
        f'<section class="section"><div class="wrap sitemap-grid">{sitemap_body}</div></section>',
        schema=[crumb_schema])
    return pages

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="10" fill="#173D50"/><path d="M24 6c6.2 8.4 11.5 14.7 11.5 21.2a11.5 11.5 0 1 1-23 0C12.5 20.7 17.8 14.4 24 6z" fill="#247F91"/><path d="M16 29.5c2.7-2.1 5.3-2.1 8 0s5.3 2.1 8 0" fill="none" stroke="#E5A45B" stroke-width="3" stroke-linecap="round"/><circle cx="24" cy="21" r="3" fill="#fff"/></svg>
"""

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    pages = build_all()
    for path, doc in pages.items():
        write("index.html" if path == "" else f"{path}/index.html", doc)
    write("404.html", not_found())
    # Search index
    index = []
    for p in PAGES:
        index.append({"title": p["title"], "url": f"/{p['path']}/", "category": p["cat"],
                      "description": first_sentence(p["intro"], 160),
                      "keywords": " ".join(p["signs"][:3]) + " " + " ".join(n for n, _ in p["options"])})
    for q, a in HOME_FAQS:
        index.append({"title": q, "url": "/faqs/", "category": "Plumbing FAQs",
                      "description": first_sentence(a, 160), "keywords": q})
    for path, title, cat, desc in [
            ("services", "Plumbing Services", "Services", "All plumbing services: pipes, water heaters, emergency guidance and fixtures."),
            ("water-systems", "Water Systems", "Water Systems", "Heaters, filtration, pressure, supply and hot water systems."),
            ("drainage-sewer", "Drainage & Sewer", "Drainage & Sewer", "Drain cleaning, sewer lines, inspection and stormwater."),
            ("projects", "Plumbing Projects", "Projects", "Residential, commercial, bathroom, kitchen and drainage project scopes."),
            ("guides", "Guides & Resources", "Guides", "Maintenance, heater, pipe, drainage and emergency guides."),
            ("guides/cost", "Plumbing Cost Guides", "Cost Guides", "What drives plumbing costs, without fabricated prices."),
            ("guides/latest-articles", "Latest Articles", "Articles", "Recent plumbing guides for homeowners."),
            ("get-a-quote", "Get a Plumbing Quote", "Quote", "Prepare a plumbing enquiry summary."),
            ("about", "About Us", "Company", "About this plumbing information resource."),
            ("contact", "Contact Us", "Company", "Contact information status.")]:
        index.append({"title": title, "url": f"/{path}/", "category": cat, "description": desc, "keywords": title})
    write("assets/search-index.json", json.dumps(index, indent=1))
    # Sitemap and robots
    urls = [BASE + "/"] + [f"{BASE}/{p}/" for p in sorted(pages) if p and p != "search"]
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
               "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("sitemap.xml", sitemap)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    write("favicon.svg", FAVICON)
    write("manifest.webmanifest", json.dumps({
        "name": BRAND, "short_name": "Plumbing & Water", "start_url": "/", "display": "standalone",
        "background_color": "#F5F8F9", "theme_color": "#173D50",
        "icons": [{"src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml"}]}, indent=1))
    write("vercel.json", json.dumps({"cleanUrls": True, "trailingSlash": True}, indent=1) + "\n")
    kinds = {}
    for p in PAGES: kinds[p["kind"]] = kinds.get(p["kind"], 0) + 1
    print(f"pages={len(pages) + 1} (incl 404) detail={len(PAGES)} kinds={kinds} sitemap_urls={len(urls)} search_entries={len(index)}")

if __name__ == "__main__":
    main()
