"""Build AppDev.in: every HTML page, data seeds, search index, sitemap, robots, ads.txt, manifest and icons.
Run:  python3 scripts/build.py      (standard library; Pillow optional for PNG icons)
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import E, SITE, NAME, UPDATED, UPDATED_HUMAN, CONTACT_BAR_URL, faq, inline_cta, side_cta, toc, ld  # noqa: E402
from content_guides import GUIDES  # noqa: E402
import pages_tools  # noqa: E402
import pages_site  # noqa: E402

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6620975821265271" crossorigin="anonymous"></script>'
PUB = "pub-6620975821265271"

LOGO = ('<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="1" y="1" width="38" height="38" rx="10" fill="#0f1419"/>'
        '<rect x="12" y="6" width="16" height="28" rx="4" fill="none" stroke="#e8501a" stroke-width="2.4"/>'
        '<path d="M17.6 16.4 14.6 20l3 3.6M22.4 16.4l3 3.6-3 3.6" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="20" cy="30.2" r="1.3" fill="#e8501a"/></svg>')
SVG_SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
SVG_MOON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
SVG_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
SVG_X = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6l12 12M18 6 6 18"/></svg>'


def nav(root, cur):
    tools = "".join(f'<a href="{root}tools/{s}.html"><span class="ic {c}" aria-hidden="true">{i}</span><span>{E(n)}<small>{E(d)}</small></span></a>'
                    for s, n, i, c, d, _ in pages_tools.TOOLS)
    guides = "".join(f'<a href="{root}guides/{g["slug"]}.html"><span class="ic" aria-hidden="true">§</span><span>{E(g["h1"].split(":")[0])}<small>{E(g["cat"])} · {g["minutes"]} min</small></span></a>'
                     for g in GUIDES[:8]) + f'<a href="{root}guides/index.html"><span class="ic g" aria-hidden="true">→</span><span>All guides<small>{len(GUIDES)} in-depth guides</small></span></a>'
    community = "".join(f'<a href="{root}{p}"><span class="ic {c}" aria-hidden="true">{i}</span><span>{E(n)}<small>{E(d)}</small></span></a>' for p, n, i, c, d in [
        ("contests.html", "Contests", "🏆", "", "Monthly build challenges & prizes"), ("careers.html", "Careers & talent pool", "✦", "v", "Open roles, join the pool"),
        ("partners.html", "Partner network", "🤝", "g", "For agencies & freelancers"), ("support.html", "Support us", "♥", "", "Fund tools, guides & prizes"),
        ("advertise.html", "Advertise & sponsor", "📣", "b", "Reach builders & founders"), ("glossary.html", "Glossary", "Aa", "a", "80 terms explained")])
    def a(href, label, key):
        return f'<a href="{root}{href}"{" aria-current=page" if cur == key else ""}>{label}</a>'
    return f"""<nav class="nav" id="nav" aria-label="Main">
<button class="icon-btn close-nav" type="button" aria-label="Close menu">{SVG_X}</button>
<div class="dd"><button type="button" aria-expanded="false">Tools ▾</button><div class="dd-panel">{tools}</div></div>
<div class="dd"><button type="button" aria-expanded="false">Guides ▾</button><div class="dd-panel">{guides}</div></div>
{a("learn.html", "Learn", "Learn")}{a("news.html", "News", "News")}{a("videos.html", "Videos", "Videos")}{a("releases.html", "Releases", "Releases")}
<div class="dd"><button type="button" aria-expanded="false">Community ▾</button><div class="dd-panel">{community}</div></div>
<a class="btn sm" href="{root}get-quote.html" style="margin-left:6px;color:var(--primary-ink)">Get free quotes</a>
</nav>"""


def footer(root):
    col = lambda title, links: f"<div><h4>{title}</h4><ul>" + "".join(f'<li><a href="{root}{h}">{E(t)}</a></li>' for h, t in links) + "</ul></div>"
    nl = f"""<form class="nl" data-form="newsletter" data-subject="Newsletter signup" data-done="nl-done" aria-label="Newsletter signup">
<label for="nl-email" class="sr">Email address</label><input id="nl-email" name="email" type="email" required placeholder="you@company.com" autocomplete="email">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true"><input type="hidden" name="source_page">
<button class="btn sm" type="submit">Subscribe</button></form><p class="form-status small" role="status" aria-live="polite"></p>
<template id="nl-done"><b>Subscribed ✓</b> <span class="small">Watch your inbox for the next issue.</span></template>"""
    return f"""<footer class="ftr"><div class="wrap"><div class="ftr-grid">
<div><a class="brand" href="{root}index.html">{LOGO}<span>AppDev<b>.in</b></span></a>
<p class="muted small" style="margin-top:12px">Plan, price, build and launch better apps. Free tools, independent guides and matched development partners — from India, for the world.</p>
<b class="small">Monthly builder newsletter</b>{nl}</div>
{col("Tools", [("tools/app-cost-calculator.html", "App Cost Calculator"), ("tools/tech-stack-picker.html", "Tech Stack Picker"), ("tools/app-icon-generator.html", "Icon Generator"), ("tools/aso-optimizer.html", "ASO Optimizer"), ("tools/launch-checklist.html", "Launch Checklist"), ("tools/index.html", "All tools →")])}
{col("Learn", [("guides/index.html", "Guides"), ("learn.html", "Roadmaps"), ("news.html", "News"), ("videos.html", "Videos"), ("releases.html", "Release tracker"), ("glossary.html", "Glossary")])}
{col("Community", [("get-quote.html", "Get free quotes"), ("partners.html", "Partner network"), ("contests.html", "Contests"), ("careers.html", "Careers"), ("support.html", "Support us"), ("advertise.html", "Advertise")])}
{col("Company", [("about.html", "About"), ("contact.html", "Contact"), ("editorial-policy.html", "Editorial policy"), ("privacy.html", "Privacy"), ("terms.html", "Terms"), ("disclaimer.html", "Disclaimer"), ("trademark.html", "Trademark & copyright")])}
</div><div class="legal"><span>© <span data-year>2026</span> AppDev.in · Independent platform for app builders. All rights reserved.</span>
<span>“App dev” is used descriptively (application development). AppDev.in is not affiliated with Apple, Google, Meta, JetBrains or any company using a similar name. Android, Google Play, Apple, iOS, App Store and other marks belong to their owners. <a href="{root}trademark.html">Trademark & copyright notice</a>.</span></div></div></footer>"""


def layout(p):
    path = p["path"]
    root = "/" if p.get("kind") == "error" else "../" * path.count("/")
    canonical = SITE + "/" + ("" if path == "index.html" else path)
    title, desc = p["title"], p["desc"]
    ads = p.get("ads", True)
    scripts = [f'<script src="{root}assets/js/site.js" defer></script>']
    body = p["body"]
    if p.get("form") or 'data-form="' in body:
        pass
    scripts.append(f'<script src="{root}assets/js/forms.js" defer></script>')  # footer newsletter is on every page
    if p.get("kind") in ("tool", "home"):
        scripts.append(f'<script src="{root}assets/js/tools.js" defer></script>')
    schema = [{"@context": "https://schema.org", "@type": "Organization", "name": NAME, "url": SITE, "logo": SITE + "/assets/img/icon-512.png"}]
    if path == "index.html":
        schema.append({"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE + "/",
                       "potentialAction": {"@type": "SearchAction", "target": SITE + "/?q={search_term_string}", "query-input": "required name=search_term_string"}})
    else:
        schema.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p.get("cat", ""), "item": canonical}]})
    schema += [s for s in p.get("schema", []) if s]
    robots = '<meta name="robots" content="noindex">' if p.get("noindex") else '<meta name="robots" content="index,follow,max-image-preview:large">'
    og_type = "article" if p.get("kind") == "guide" else "website"
    html = f"""<!DOCTYPE html>
<html lang="en-IN" data-root="{root}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{robots}
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{SITE}/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{SITE}/assets/img/og.png">
<meta name="theme-color" content="#0f1419">
<meta name="google-adsense-account" content="ca-{PUB}">
<link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml"><link rel="icon" href="{root}assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png"><link rel="manifest" href="{root}manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap">
<link rel="stylesheet" href="{root}assets/css/site.css">
<script>try{{var t=localStorage.getItem("ad_theme");t=t?JSON.parse(t):(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light");document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
{ADS if ads else ""}
{"".join(ld(s) for s in schema)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><a href="{CONTACT_BAR_URL}" target="_blank" rel="noopener"><span class="pill">Open</span><span>Contact, if you are interested in this Development/<wbr>Support/<wbr>Sponsorship/<wbr>Advertisement/<wbr>Partnership</span><span aria-hidden="true">→</span></a></div>
<header class="hdr"><div class="wrap">
<a class="brand" href="{root}index.html" aria-label="AppDev.in home">{LOGO}<span>AppDev<b>.in</b></span></a>
{nav(root, p.get("cat"))}
<div class="hdr-actions"><button class="icon-btn" type="button" data-search aria-label="Search (Ctrl+K)">{SVG_SEARCH}</button>
<button class="icon-btn" type="button" id="theme-btn" aria-label="Toggle dark mode">{SVG_MOON}</button>
<button class="icon-btn menu-btn" type="button" id="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="nav">{SVG_MENU}</button></div>
</div></header>
<main id="main">
{body}
</main>
{footer(root)}
<dialog class="search-dlg" id="search-dlg" aria-label="Search AppDev.in"><input id="search-q" type="search" placeholder="Search tools, guides and pages…" autocomplete="off" aria-label="Search"><ul class="search-res" id="search-res"></ul></dialog>
<div class="consent" id="consent" hidden role="dialog" aria-label="Cookie choices"><p>We use cookies for essential features and, with your consent, for personalised Google ads that keep AppDev.in free. See our <a href="{root}privacy.html">privacy policy</a>.</p>
<div class="btn-row"><button class="btn sm" type="button" data-consent="all">Accept all</button><button class="btn sm ghost" type="button" data-consent="essential">Essential only</button></div></div>
{"" if p.get("kind") in ("lead", "error") else f'<a class="btn fab" href="{root}get-quote.html?from=fab">Free app quote →</a>'}
{"".join(scripts)}
</body>
</html>
"""
    html = html.replace("{ROOT}", root).replace("{UPDATED}", UPDATED_HUMAN)
    return html


def guide_page(g):
    root_token = "{ROOT}"
    fhtml, fschema = faq(g["faq"])
    sections = ""
    for sid, h, content in g["sections"]:
        content = content.replace("{CTA}", inline_cta(root=root_token))
        sections += f'<h2 id="{sid}">{E(h)}</h2>{content}'
    keys = "".join(f"<li>{E(k)}</li>" for k in g["keys"])
    tools = "".join(f'<li><a href="{root_token}{h}">{E(n)}</a></li>' for h, n in g["tools"])
    others = [o for o in GUIDES if o["slug"] != g["slug"] and (o["cat"] == g["cat"])][:2] + [o for o in GUIDES if o["slug"] != g["slug"] and o["cat"] != g["cat"]][:2]
    rel = "".join(f'<a class="card link" href="{root_token}guides/{o["slug"]}.html"><span class="tag o">{E(o["cat"])}</span><h3 style="margin-top:10px;font-size:1.05rem">{E(o["h1"])}</h3><span class="more">{o["minutes"]} min →</span></a>' for o in others[:3])
    body = f"""<header class="page-hd"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{root_token}index.html">Home</a><span>/</span><a href="{root_token}guides/index.html">Guides</a><span>/</span><span>{E(g["cat"])}</span></nav>
<span class="eyebrow">{E(g["cat"])}</span><h1>{E(g["h1"])}</h1><p class="lede">{E(g["desc"])}</p>
<div class="meta-row"><span>By the AppDev.in editorial team</span><span>Updated {UPDATED_HUMAN}</span><span>{g["minutes"]} min read</span><a href="{root_token}editorial-policy.html">How we write</a></div>
</div></header>
<div class="wrap article-grid"><article class="prose">
<div class="keybox"><h2>Key takeaways</h2><ul>{keys}</ul></div>
{sections}
{fhtml}
<p class="small muted" style="margin-top:2em">This guide is general information, not professional advice. Store rules, fees and prices change — confirm current terms with official sources. See our <a href="{root_token}disclaimer.html">disclaimer</a>.</p>
</article>
<aside><div class="aside-stick">{toc([(s[0], s[1]) for s in g["sections"]] + [("frequently-asked-questions", "FAQ")])}
{side_cta(root_token)}
<div class="toc"><b>Free tools for this</b><ol>{tools}</ol></div></div></aside></div>
<section class="section tight"><div class="wrap"><h2>Keep reading</h2><div class="grid g3">{rel}</div></div></section>"""
    article = {"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["desc"], "dateModified": UPDATED, "datePublished": "2026-11-30",
               "author": {"@type": "Organization", "name": NAME}, "publisher": {"@type": "Organization", "name": NAME, "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/icon-512.png"}},
               "mainEntityOfPage": f"{SITE}/guides/{g['slug']}.html"}
    return dict(path=f"guides/{g['slug']}.html", title=g["title"] + " | AppDev.in", desc=g["desc"], body=body, schema=[article, fschema],
                kind="guide", cat="Guides", kw=" ".join(g["keys"])[:300], featured=g["slug"] in ("app-development-cost", "hire-app-developer", "flutter-vs-react-native"))


TIPS = [
    ("Write a one-page brief before you ask anyone for a quote — it doubles the quality of the answers.", "guides/hire-app-developer.html", "Hiring checklist"),
    ("Test on a ₹8,000 Android phone. That's what much of India actually uses.", "tools/launch-checklist.html", "Launch checklist"),
    ("Budget 15–25% of your build cost every year for maintenance.", "guides/app-development-cost.html", "Cost guide"),
    ("Your first two screenshots are your real store listing. Lead with the benefit, not the login screen.", "guides/app-store-optimization.html", "ASO guide"),
    ("On iOS, don't put spaces after commas in the keyword field — that's wasted characters.", "tools/aso-optimizer.html", "ASO optimizer"),
    ("Put your app in a store account your company owns, never your developer's.", "guides/publish-app-google-play.html", "Publishing on Play"),
    ("Add crash reporting and analytics in the first sprint, not the last.", "guides/mvp-guide.html", "MVP guide"),
    ("If users can create an account, both stores expect them to be able to delete it too.", "guides/app-security-checklist.html", "Security checklist"),
    ("Store tokens in the Keychain or Keystore — never in plain shared preferences.", "guides/app-security-checklist.html", "Security checklist"),
    ("Recruit closed testers early: new Google Play personal accounts need a closed test before production.", "guides/publish-app-google-play.html", "Publishing on Play"),
    ("Annual subscription plans usually retain better than monthly ones.", "guides/app-monetization.html", "Monetization guide"),
    ("Interview ten target users before writing a single line of code.", "guides/validate-app-idea.html", "Validate your idea"),
    ("Read 1–3 star reviews of competing apps — they're a free list of unmet needs.", "guides/validate-app-idea.html", "Validate your idea"),
    ("Cross-platform frameworks usually save 25–40% compared with two native apps.", "guides/native-vs-cross-platform.html", "Native vs cross-platform"),
    ("Ask every vendor for an hours-by-feature breakdown — it's the only fair way to compare quotes.", "tools/app-cost-calculator.html", "Cost calculator"),
    ("Pay against milestones you can see working, not against calendar dates.", "guides/hire-app-developer.html", "Hiring checklist"),
    ("A PWA can be live today and updated in seconds — no store review needed.", "guides/progressive-web-apps.html", "PWA guide"),
    ("Use a staged rollout (10% → 50% → 100%) for every production release.", "guides/publish-app-google-play.html", "Publishing on Play"),
    ("Keep icons free of text — it's unreadable at 40 pixels.", "tools/app-icon-generator.html", "Icon generator"),
    ("Ask for app reviews after a success moment, using the official in-app review APIs.", "guides/app-store-optimization.html", "ASO guide"),
    ("Hard-coded API keys in an app binary can be extracted. Keep secrets on the server.", "guides/app-security-checklist.html", "Security checklist"),
    ("Freeze scope for each sprint. Mid-sprint changes are the most expensive hours in any project.", "guides/app-development-cost.html", "Cost guide"),
    ("Your MVP needs one success metric, written down before the build starts.", "guides/mvp-guide.html", "MVP guide"),
    ("Support at least two Indian languages and you can reach far more first-time smartphone users.", "contests.html", "This month's challenge"),
    ("Choose Flutter or React Native based on your team's skills, not on benchmark headlines.", "guides/flutter-vs-react-native.html", "Flutter vs React Native"),
    ("A privacy policy URL is required by both stores for most apps. Draft one in minutes.", "tools/privacy-policy-generator.html", "Privacy policy generator"),
    ("Freelancers: you have about 1,200 billable hours a year, not 2,080. Price accordingly.", "tools/freelancer-rate-calculator.html", "Rate calculator"),
    ("Name your app something people can spell after hearing it once.", "tools/app-name-generator.html", "Name generator"),
    ("Check framework release notes monthly — store SDK deadlines arrive every year.", "releases.html", "Release tracker"),
    ("Use TestFlight before App Store submission; external beta review is usually quick.", "guides/publish-app-app-store.html", "Publishing on the App Store"),
]


def write(rel, content, binary=False):
    full = os.path.join(ROOT_DIR, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "wb" if binary else "w", **({} if binary else {"encoding": "utf-8"})) as f:
        f.write(content)


def icons():
    svg = LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')
    write("assets/img/favicon.svg", svg)
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow not installed; skipping PNG icons")
        return

    def mark(size, pad=0.0):
        s = 4 * size
        im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        u = s / 40.0
        o = pad * s
        sc = (s - 2 * o) / s

        def P(x, y):
            return (o + x * u * sc, o + y * u * sc)
        d.rounded_rectangle([P(1, 1), P(39, 39)], radius=10 * u * sc, fill=(15, 20, 25, 255))
        d.rounded_rectangle([P(12, 6), P(28, 34)], radius=4 * u * sc, outline=(232, 80, 26, 255), width=max(1, int(2.4 * u * sc)))
        w = max(1, int(2.2 * u * sc))
        d.line([P(17.6, 16.4), P(14.6, 20), P(17.6, 23.6)], fill=(255, 255, 255, 255), width=w, joint="curve")
        d.line([P(22.4, 16.4), P(25.4, 20), P(22.4, 23.6)], fill=(255, 255, 255, 255), width=w, joint="curve")
        c = P(20, 30.2)
        r = 1.3 * u * sc
        d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=(232, 80, 26, 255))
        return im.resize((size, size), Image.LANCZOS)
    os.makedirs(os.path.join(ROOT_DIR, "assets/img"), exist_ok=True)
    for n, sz in (("favicon-32.png", 32), ("icon-192.png", 192), ("icon-512.png", 512)):
        mark(sz).save(os.path.join(ROOT_DIR, "assets/img", n))
    bg = Image.new("RGBA", (180, 180), (15, 20, 25, 255))
    bg.alpha_composite(mark(180))
    bg.convert("RGB").save(os.path.join(ROOT_DIR, "assets/img/apple-touch-icon.png"))
    mk = Image.new("RGBA", (512, 512), (15, 20, 25, 255))
    mk.alpha_composite(mark(512, pad=0.12))
    mk.save(os.path.join(ROOT_DIR, "assets/img/maskable-512.png"))
    # Open Graph image 1200x630
    og = Image.new("RGB", (1200, 630), (246, 245, 240))
    d = ImageDraw.Draw(og)
    for x in range(0, 1200, 28):
        d.line([(x, 0), (x, 630)], fill=(234, 232, 225))
    for y in range(0, 630, 28):
        d.line([(0, y), (1200, y)], fill=(234, 232, 225))
    og.paste(mark(170), (80, 80), mark(170))

    def font(sz, bold=True):
        for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                  "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
            if os.path.exists(f):
                return ImageFont.truetype(f, sz)
        return ImageFont.load_default()
    d.text((80, 300), "AppDev.in", font=font(92), fill=(15, 20, 25))
    d.text((80, 418), "Plan, price, build & launch your app.", font=font(44, False), fill=(42, 50, 60))
    d.text((80, 492), "Free tools · Guides · Matched app teams", font=font(34, False), fill=(232, 80, 26))
    og.save(os.path.join(ROOT_DIR, "assets/img/og.png"), optimize=True)


def main():
    all_pages = []
    for g in GUIDES:
        all_pages.append(guide_page(g))
    all_pages += pages_tools.pages()
    all_pages += pages_site.pages()

    paths = set()
    for p in all_pages:
        assert p["path"] not in paths, p["path"]
        paths.add(p["path"])
        write(p["path"], layout(p))

    # Search index
    idx = [{"t": re.sub(r"\s*\|\s*AppDev\.in.*$", "", p["title"]).replace("AppDev.in — ", ""), "d": p["desc"][:150], "u": p["path"], "c": p.get("cat", ""),
            "k": p.get("kw", ""), "f": 1 if p.get("featured") else 0} for p in all_pages if not p.get("noindex")]
    write("data/search-index.json", json.dumps(idx, ensure_ascii=False, separators=(",", ":")))
    write("data/tips.json", json.dumps([{"tip": t, "u": u, "l": l} for t, u, l in TIPS], ensure_ascii=False, indent=1))
    for name, empty in (("news.json", {"updated": None, "items": []}), ("videos.json", {"updated": None, "ids": {}, "videos": []}), ("releases.json", {"updated": None, "releases": []})):
        if not os.path.exists(os.path.join(ROOT_DIR, "data", name)):
            write("data/" + name, json.dumps(empty))

    # Sitemap (refresh.py bumps lastmod for live pages)
    prio = {"index.html": "1.0", "get-quote.html": "0.9"}
    urls = "".join(f"<url><loc>{SITE}/{'' if p['path'] == 'index.html' else p['path']}</loc><lastmod>{UPDATED}</lastmod><priority>{prio.get(p['path'], '0.8' if p.get('kind') in ('tool', 'guide', 'hub') else '0.5')}</priority></url>\n"
                   for p in sorted(all_pages, key=lambda x: (x["path"] != "index.html", x["path"])) if not p.get("noindex"))
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nUser-agent: Mediapartners-Google\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write("ads.txt", f"google.com, {PUB}, DIRECT, f08c47fec0942fa0\n")
    write("CNAME", "appdev.in\n")
    write(".nojekyll", "")
    write("manifest.webmanifest", json.dumps({"name": "AppDev.in — Plan, price, build & launch apps", "short_name": "AppDev.in", "start_url": "/", "display": "standalone",
                                              "background_color": "#f6f5f0", "theme_color": "#0f1419", "description": "Free app development tools, guides and matched development teams.",
                                              "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                                                        {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"},
                                                        {"src": "/assets/img/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, indent=1))
    icons()
    print(f"built {len(all_pages)} pages")


if __name__ == "__main__":
    main()
