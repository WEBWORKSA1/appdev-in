"""Hub, lead-generation, community and trust pages for AppDev.in."""
import json
from common import E, faq, inline_cta, choice_group, hp, consent_line, UPDATED_HUMAN
from content_guides import GUIDES
from pages_tools import TOOLS

R = "{ROOT}"


def hd(crumb, eyebrow, h1, lede, extra=""):
    return (f'<header class="page-hd"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{R}index.html">Home</a><span>/</span><span>{E(crumb)}</span></nav>'
            f'<span class="eyebrow">{E(eyebrow)}</span><h1>{h1}</h1><p class="lede">{lede}</p>{extra}</div></header>')


ICON_CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'


# ─── Lead form (used on get-quote and embedded compactly elsewhere) ────────────────
def lead_form(fid="brief"):
    goal = choice_group("goal", [("new-app", "🚀", "A new app", "From idea to launch"), ("mvp", "🧪", "An MVP / prototype", "Test the idea fast"),
                                 ("redesign", "🎨", "Redesign / rebuild", "Improve an existing app"), ("features", "➕", "Add features", "Extend a live app"),
                                 ("ai", "🤖", "Add AI to an app", "Chatbots, automation, LLMs"), ("maintenance", "🛠", "Maintenance & support", "Updates, fixes, scaling")], autonext=True)
    plats = choice_group("platforms", [("android", "🤖", "Android", None), ("ios", "", "iOS", None), ("cross-platform", "🔁", "Cross-platform", "Flutter / React Native"),
                                       ("web-app", "🌐", "Web app / PWA", None), ("admin-panel", "🗂", "Admin dashboard", None), ("not-sure", "🤔", "Not sure yet", "We'll advise")], multi=True)
    feats = choice_group("features", [("login", "🔐", "Login & profiles", None), ("payments", "💳", "Payments / UPI", None), ("subscriptions", "🔁", "Subscriptions", None),
                                      ("chat", "💬", "Chat / messaging", None), ("maps", "📍", "Maps & tracking", None), ("booking", "📅", "Booking", None),
                                      ("ecommerce", "🛒", "E-commerce", None), ("video", "🎥", "Video / streaming", None), ("ai", "🤖", "AI features", None),
                                      ("iot", "📡", "IoT / Bluetooth", None), ("multilang", "🗣", "Indian languages", None), ("other", "✳️", "Something else", None)], multi=True, required=False)
    budget = choice_group("budget", [("under-2L", "", "Under ₹2 lakh", "≈ under $2.5k"), ("2-5L", "", "₹2–5 lakh", "≈ $2.5k–6k"), ("5-15L", "", "₹5–15 lakh", "≈ $6k–17k"),
                                     ("15-40L", "", "₹15–40 lakh", "≈ $17k–45k"), ("40L-plus", "", "₹40 lakh+", "≈ $45k+"), ("not-sure", "", "Not sure yet", "Help me estimate")])
    timeline = choice_group("timeline", [("asap", "⚡", "ASAP", "Within 1 month"), ("1-3m", "🗓", "1–3 months", None), ("3-6m", "📆", "3–6 months", None), ("flexible", "🌿", "Flexible", None)])
    return f"""<form class="form" data-form="{fid}" data-subject="New app project brief" data-autosave="brief" data-done="brief-done" aria-label="App project brief">
<ol class="stepper" aria-hidden="true"><li>Goal</li><li>Platforms</li><li>Features</li><li>Budget</li><li>Contact</li></ol>
<p class="small muted" data-step-count style="margin:-12px 0 14px"></p>
<div class="step"><h3>What do you want to build?</h3>{goal}
<div class="field"><label for="b-idea">Describe your idea in a sentence or two</label><textarea id="b-idea" name="idea" rows="3" maxlength="1500" placeholder="e.g. An app for office workers in Pune to subscribe to home-cooked tiffins with daily delivery tracking."></textarea></div>
<div class="step-nav"><span></span><button class="btn" type="button" data-next>Continue →</button></div></div>
<div class="step" hidden><h3>Which platforms?</h3><p class="small muted">Choose all that apply.</p>{plats}
<div class="field"><label for="b-stack">Preferred technology (optional)</label><input id="b-stack" name="stack" type="text" placeholder="e.g. Flutter, React Native, native Kotlin/Swift — or leave blank"></div>
<div class="step-nav"><button class="btn ghost" type="button" data-back>← Back</button><button class="btn" type="button" data-next>Continue →</button></div></div>
<div class="step" hidden><h3>Key features</h3><p class="small muted">Optional — helps teams estimate accurately.</p>{feats}
<div class="field"><label for="b-ref">Apps you like, or a link to your mock-ups (optional)</label><input id="b-ref" name="references" type="text" placeholder="App names, Figma link, website…"></div>
<div class="step-nav"><button class="btn ghost" type="button" data-back>← Back</button><button class="btn" type="button" data-next>Continue →</button></div></div>
<div class="step" hidden><h3>Budget and timeline</h3><span class="lbl">Budget range</span>{budget}<span class="lbl">When do you want to launch?</span>{timeline}
<input type="hidden" name="calculator_estimate">
<div class="step-nav"><button class="btn ghost" type="button" data-back>← Back</button><button class="btn" type="button" data-next>Almost done →</button></div></div>
<div class="step" hidden><h3>Where should proposals go?</h3>
<div class="row2"><div class="field"><label for="b-name">Your name</label><input id="b-name" name="name" type="text" required autocomplete="name"></div>
<div class="field"><label for="b-email">Work email</label><input id="b-email" name="email" type="email" required autocomplete="email"></div></div>
<div class="row2"><div class="field"><label for="b-phone">Phone / WhatsApp</label><input id="b-phone" name="phone" type="tel" autocomplete="tel" placeholder="+91 …" pattern="[0-9+()\\-\\s]{{7,20}}"></div>
<div class="field"><label for="b-company">Company (optional)</label><input id="b-company" name="company" type="text" autocomplete="organization"></div></div>
<div class="row2"><div class="field"><label for="b-city">City & country</label><input id="b-city" name="location" type="text" placeholder="e.g. Bengaluru, India"></div>
<div class="field"><label for="b-pref">Preferred contact</label><select id="b-pref" name="preferred_contact"><option>Email</option><option>WhatsApp</option><option>Phone call</option></select></div></div>
<label class="check"><input type="checkbox" name="share_consent" value="yes" required> I agree that AppDev.in may share this brief with up to three suitable development partners so they can contact me.</label>
<label class="check"><input type="checkbox" name="newsletter" value="yes"> Send me the monthly AppDev.in builder newsletter.</label>
<input type="hidden" name="source_page">{hp()}
<div class="step-nav"><button class="btn ghost" type="button" data-back>← Back</button><button class="btn lg" type="submit">Get my free quotes →</button></div>
{consent_line()}</div>
<p class="form-status" role="status" aria-live="polite"></p></form>
<template id="brief-done"><h3>🎉 Brief received — thank you!</h3><p>Here's what happens next:</p><ol><li><strong>Within 1 business day:</strong> we review your brief and may ask one or two clarifying questions.</li><li><strong>Within 2–3 business days:</strong> up to three matched teams contact you with questions and proposals.</li><li><strong>You decide:</strong> compare proposals with our <a href="{R}guides/hire-app-developer.html">hiring checklist</a>. No obligation, ever.</li></ol><p><a class="btn" href="{R}tools/launch-checklist.html">While you wait: open the launch checklist →</a></p></template>"""


def simple_form(fid, subject, fields_html, button, done_title, done_text):
    return f"""<form class="form" data-form="{fid}" data-subject="{E(subject)}" data-done="{fid}-done">{fields_html}{hp()}<input type="hidden" name="source_page">
<button class="btn lg" type="submit">{E(button)}</button>{consent_line()}<p class="form-status" role="status" aria-live="polite"></p></form>
<template id="{fid}-done"><h3>{E(done_title)}</h3><p>{done_text}</p></template>"""


def f_text(name, label, req=True, typ="text", ph="", auto=""):
    i = f"f-{name}"
    return f'<div class="field"><label for="{i}">{E(label)}</label><input id="{i}" name="{name}" type="{typ}"{" required" if req else ""}{f" placeholder={chr(34)}{E(ph)}{chr(34)}" if ph else ""}{f" autocomplete={chr(34)}{auto}{chr(34)}" if auto else ""}></div>'


def f_area(name, label, req=True, ph=""):
    return f'<div class="field"><label for="f-{name}">{E(label)}</label><textarea id="f-{name}" name="{name}" rows="5"{" required" if req else ""} placeholder="{E(ph)}"></textarea></div>'


def f_select(name, label, opts):
    return f'<div class="field"><label for="f-{name}">{E(label)}</label><select id="f-{name}" name="{name}">' + "".join(f"<option>{E(o)}</option>" for o in opts) + "</select></div>"


def name_email():
    return f'<div class="row2">{f_text("name", "Your name", auto="name")}{f_text("email", "Email", typ="email", auto="email")}</div>'


# ─── Pages ─────────────────────────────────────────────────────────────────────
def pages():
    out = []
    gcards = lambda gs: "".join(
        f'<a class="card link" href="{R}guides/{g["slug"]}.html"><span class="tag o">{E(g["cat"])}</span><h3 style="margin-top:10px">{E(g["h1"])}</h3><p class="small muted">{E(g["desc"])}</p><span class="more">{g["minutes"]} min read →</span></a>' for g in gs)
    tcards = lambda ts: "".join(
        f'<a class="card link" href="{R}tools/{s}.html"><span class="ic {c}" aria-hidden="true">{i}</span><h3>{E(n)}</h3><p class="small muted">{E(d)}</p><span class="more">Open →</span></a>' for s, n, i, c, d, cat in ts)

    # HOME ------------------------------------------------------------------------
    home_faq, home_schema = faq([
        ("What is AppDev.in?", "AppDev.in is an independent platform for people who plan, build and launch apps. It offers free tools, practical guides, learning roadmaps, live developer news and a free matching service that connects app ideas with vetted development teams."),
        ("Is the quote matching service really free?", "Yes. Submitting a brief is free and carries no obligation. We review each brief and introduce up to three suitable teams; you decide whether to work with any of them."),
        ("Do you build apps yourselves?", "We focus on helping you plan and choose well. Delivery is done by independent partner teams, who are reviewed before joining the network."),
        ("I'm a developer or agency — can I join?", f'Yes. Apply through the <a href="{R}partners.html">partner network page</a>. We look for shipped work, references and clear communication.'),
    ])
    body = f"""
<section class="hero"><div class="wrap hero-grid">
<div><span class="eyebrow">Plan · Price · Build · Launch</span>
<h1>Build your app <em>the smart way</em> — from idea to app store.</h1>
<p class="lede">Free tools to price and plan your app, practical guides written for founders and developers, live updates from the mobile world — and a free service that matches your idea with vetted app teams.</p>
<div class="btn-row"><a class="btn lg" href="{R}get-quote.html?from=hero">Get free quotes →</a><a class="btn lg ghost" href="{R}tools/app-cost-calculator.html">Estimate my app cost</a></div>
<div class="trust"><span>{ICON_CHECK} Free & no obligation</span><span>{ICON_CHECK} Up to 3 matched teams</span><span>{ICON_CHECK} India-first, global-ready</span></div>
<div class="stat-row"><div class="stat"><b>10</b><span>free builder tools</span></div><div class="stat"><b>12</b><span>in-depth guides</span></div><div class="stat"><b>7</b><span>learning roadmaps</span></div><div class="stat"><b>4×</b><span>daily news refresh</span></div></div>
</div>
<div class="qe" data-tool="quick"><h2>What will my app cost?</h2><p class="small muted">A 10-second estimate. Use the <a href="{R}tools/app-cost-calculator.html">full calculator</a> for feature-level detail.</p>
<div class="field"><label for="q-platform">Platform</label><select id="q-platform"><option value="cross" selected>Android + iOS (cross-platform)</option><option value="android">Android only</option><option value="ios">iOS only</option><option value="both">Android + iOS (two native apps)</option><option value="pwa">Web app / PWA</option></select></div>
<div class="row2"><div class="field"><label for="q-complexity">Complexity</label><select id="q-complexity"><option value="simple">Simple</option><option value="medium" selected>Medium</option><option value="complex">Complex</option></select></div>
<div class="field"><label for="q-region">Team</label><select id="q-region"><option value="in-free">India freelancer</option><option value="in-agency" selected>India agency</option><option value="ee">Eastern Europe</option><option value="uk">UK / Europe</option><option value="us">USA / Canada</option></select></div></div>
<div class="out" aria-live="polite"><small>Estimated budget</small><b id="q-out">—</b><small id="q-usd"></small></div>
<a class="btn" id="q-cta" style="width:100%" href="{R}get-quote.html">Get real quotes for this →</a></div>
</div></section>

<section class="section tight"><div class="wrap"><div class="tip-day" data-tip><span class="ic g" aria-hidden="true">💡</span><div><span class="eyebrow" style="margin-bottom:.3rem">Builder tip of the day</span><p data-tip-text style="margin:0">Loading today's tip…</p><a data-tip-link hidden></a></div></div></div></section>

<section class="section"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Free tools</span><h2>Everything you need from idea to launch</h2></div><a class="btn ghost" href="{R}tools/index.html">All 10 tools →</a></div>
<div class="grid g3">{tcards(TOOLS[:6])}</div></div></section>

<section class="section alt"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">How matching works</span><h2>From idea to the right team in three steps</h2></div><p>No bidding wars, no spam. A short brief, a human review and a few well-matched introductions.</p></div>
<div class="grid g3">
<div class="card"><span class="ic" aria-hidden="true">1</span><h3>Share your brief</h3><p>Five short steps: goal, platforms, features, budget and timeline. Takes about two minutes and saves as you type.</p></div>
<div class="card"><span class="ic g" aria-hidden="true">2</span><h3>We review and match</h3><p>Every brief is read by a person. We match on platform, domain, budget and time zone — and ask questions if something's unclear.</p></div>
<div class="card"><span class="ic b" aria-hidden="true">3</span><h3>Compare proposals</h3><p>Up to three vetted teams contact you. Use our <a href="{R}guides/hire-app-developer.html">25-point checklist</a> to choose with confidence.</p></div>
</div><div class="btn-row" style="margin-top:26px"><a class="btn lg" href="{R}get-quote.html?from=how-it-works">Start my free brief →</a><a class="btn lg ghost" href="{R}partners.html">I'm a developer or agency</a></div></div></section>

<section class="section"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Guides</span><h2>Answers before you spend</h2></div><a class="btn ghost" href="{R}guides/index.html">All guides →</a></div>
<div class="grid g3">{gcards(GUIDES[:6])}</div></div></section>

<section class="section alt"><div class="wrap grid g2" style="align-items:start">
<div><div class="sec-head" style="margin-bottom:16px"><div><span class="eyebrow">Live</span><h2>Mobile dev news</h2></div><a href="{R}news.html">All news →</a></div><p class="small muted" data-news-updated></p><div class="feed" data-news="6"></div></div>
<div><div class="sec-head" style="margin-bottom:16px"><div><span class="eyebrow">Live</span><h2>Latest framework releases</h2></div><a href="{R}releases.html">Tracker →</a></div><p class="small muted" data-releases-updated></p><div data-releases="8"></div></div>
</div></section>

<section class="section"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Watch & learn</span><h2>Fresh videos from official and educator channels</h2></div><a class="btn ghost" href="{R}videos.html">Video library →</a></div>
<div class="videos" data-videos="6"></div></div></section>

<section class="section tight"><div class="wrap"><div class="band"><div><span class="eyebrow" style="color:#ffb08f">Monthly build challenge</span><h2>Ship something this month. Win prizes.</h2>
<p>Every month we run a themed build sprint for students, indie developers and teams. Submit a working app or prototype by <b data-deadline="0"></b> to compete for cash prizes, featured placement and partner perks.</p>
<div class="btn-row"><a class="btn" href="{R}contests.html">See this month's challenge →</a><a class="btn ghost" style="color:var(--paper);border-color:rgba(255,255,255,.35)" href="{R}advertise.html#sponsor">Sponsor a prize</a></div></div>
<div class="cd" data-countdown="month-end" aria-label="Time left in this month's challenge"></div></div></div></section>

<section class="section"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Learn</span><h2>Roadmaps for every path</h2></div><a class="btn ghost" href="{R}learn.html">Open roadmaps →</a></div>
<div class="grid g4">
<a class="card link" href="{R}learn.html#android"><span class="ic g" aria-hidden="true">🤖</span><h3>Android</h3><p class="small muted">Kotlin, Jetpack Compose, architecture, Play release.</p></a>
<a class="card link" href="{R}learn.html#ios"><span class="ic" aria-hidden="true"></span><h3>iOS</h3><p class="small muted">Swift, SwiftUI, data, App Store release.</p></a>
<a class="card link" href="{R}learn.html#flutter"><span class="ic b" aria-hidden="true">◈</span><h3>Flutter</h3><p class="small muted">Dart, widgets, state, packages, release.</p></a>
<a class="card link" href="{R}learn.html#react-native"><span class="ic v" aria-hidden="true">⚛</span><h3>React Native</h3><p class="small muted">TypeScript, Expo, navigation, native modules.</p></a>
</div></div></section>

<section class="section alt"><div class="wrap grid g2" style="align-items:center">
<div><span class="eyebrow">Community</span><h2>Built in the open, supported by builders</h2><p class="lede">AppDev.in is independent. Supporters, sponsors and partners keep the tools free, fund the monthly prizes and pay the writers and reviewers who keep every guide current.</p>
<div class="btn-row"><a class="btn" href="{R}support.html">Become a supporter</a><a class="btn ghost" href="{R}advertise.html">Advertise & sponsor</a><a class="btn ghost" href="{R}careers.html">Work with us</a></div></div>
<div class="grid g2">
<a class="card link" href="{R}support.html"><span class="ic" aria-hidden="true">♥</span><h3>Support</h3><p class="small muted">Fund free tools, prizes and student scholarships.</p></a>
<a class="card link" href="{R}advertise.html"><span class="ic b" aria-hidden="true">📣</span><h3>Advertise</h3><p class="small muted">Reach founders, product teams and developers.</p></a>
<a class="card link" href="{R}partners.html"><span class="ic g" aria-hidden="true">🤝</span><h3>Partner network</h3><p class="small muted">Agencies and freelancers: receive matched briefs.</p></a>
<a class="card link" href="{R}careers.html"><span class="ic v" aria-hidden="true">✦</span><h3>Careers & talent</h3><p class="small muted">Open roles and our developer talent pool.</p></a>
</div></div></section>

<section class="section"><div class="wrap read" style="margin:0 auto">{home_faq}</div></section>"""
    out.append(dict(path="index.html", title="AppDev.in — Plan, Price, Build & Launch Your App | Free Tools, Guides & Matched Quotes",
                    desc="Free app cost calculator, tech stack picker, icon generator and launch tools, expert guides on app development in India and worldwide, live mobile dev news — and free matched quotes from vetted app teams.",
                    body=body, schema=[home_schema], kind="home", cat="Home", kw="app development india cost quotes tools", featured=True))

    # GET QUOTE -------------------------------------------------------------------
    qfaq, qschema = faq([
        ("How much does this cost me?", "Nothing. The matching service is free for people with app projects. Partner teams support the platform through membership fees."),
        ("Will I get spammed?", "No. Your brief goes only to up to three suitable teams, and only with your consent. You can ask us to delete your details any time."),
        ("What if I only have an idea?", "That's fine — choose “Not sure yet” where needed. Many briefs start with a sentence and a budget range."),
        ("Do you work with clients outside India?", "Yes. We match projects from India and abroad with partners who suit your time zone, budget and domain."),
        ("Can I hire a single freelancer instead of an agency?", "Yes. Mention it in your idea description and we'll include experienced freelancers in your matches."),
    ])
    body = hd("Get free quotes", "Free · No obligation · 2-minute brief", "Get matched with the right app development team",
              "Tell us what you're building. We review every brief personally and connect you with up to three vetted teams that fit your platform, budget and timeline.") + f"""
<section class="section tight"><div class="wrap article-grid" style="padding-top:10px">
<div>{lead_form()}</div>
<aside><div class="aside-stick">
<div class="card"><h3>Why founders use AppDev.in</h3><ul class="small" style="padding-left:1.1em;margin:0"><li>Human-reviewed briefs — no auto-blast</li><li>Teams vetted on shipped apps and references</li><li>Comparable proposals from one brief</li><li>Indian rates, global quality standards</li><li>Your data shared only with your consent</li></ul></div>
<div class="card"><h3>Not ready yet?</h3><p class="small">Estimate first with the <a href="{R}tools/app-cost-calculator.html">App Cost Calculator</a> or choose a stack with the <a href="{R}tools/tech-stack-picker.html">Stack Picker</a>. Your draft brief is saved on this device.</p></div>
<div class="card"><h3>Are you a developer?</h3><p class="small">Join the <a href="{R}partners.html">partner network</a> to receive matched briefs.</p></div>
</div></aside></div></section>
<section class="section tight"><div class="wrap read" style="margin:0 auto">{qfaq}</div></section>"""
    out.append(dict(path="get-quote.html", title="Get Free App Development Quotes — Matched Teams in India & Worldwide | AppDev.in",
                    desc="Share your app idea in a 2-minute brief and get matched with up to three vetted app development teams. Free, no obligation, human-reviewed.",
                    body=body, schema=[qschema], kind="lead", cat="Get quotes", kw="hire app developer quote agency india", featured=True, form=True))

    # GUIDES INDEX ----------------------------------------------------------------
    cats = []
    for g in GUIDES:
        if g["cat"] not in cats:
            cats.append(g["cat"])
    body = hd("Guides", "Editorial · updated " + UPDATED_HUMAN, "App development guides",
              "Independent, practical guides for founders, product managers and developers — on cost, hiring, technology choices, launching and growing apps.") + \
        f'<section class="section tight"><div class="wrap"><div class="grid g3">{gcards(GUIDES)}</div>{inline_cta(root=R)}</div></section>'
    out.append(dict(path="guides/index.html", title="App Development Guides: Cost, Hiring, Flutter vs React Native, Launch & ASO | AppDev.in",
                    desc="Practical guides on app development cost in India, hiring developers, native vs cross-platform, publishing on Google Play and the App Store, monetization, ASO, security and MVPs.",
                    body=body, kind="hub", cat="Guides", kw="guides", featured=True))

    # LEARN -----------------------------------------------------------------------
    tracks = {
        "android": ("Android", "Kotlin + Jetpack Compose", [
            ("Foundations", ["Kotlin syntax, null safety, collections", "Coroutines & Flow basics", "Android Studio, Gradle, emulator", "Git & GitHub workflow"]),
            ("UI with Compose", ["Composables, state & recomposition", "Layouts, lists (LazyColumn), theming & Material 3", "Navigation", "Adaptive layouts for tablets & foldables"]),
            ("Architecture & data", ["ViewModel, UI state, unidirectional data flow", "Room database & DataStore", "Retrofit/Ktor networking & JSON", "Dependency injection (Hilt)", "WorkManager for background work"]),
            ("Quality", ["Unit tests & Compose UI tests", "Performance: baseline profiles, startup", "Accessibility", "Crash reporting & analytics"]),
            ("Ship it", ["App bundles & Play App Signing", "Closed testing & production release", "Data safety & policy compliance", "In-app updates & reviews"])]),
        "ios": ("iOS", "Swift + SwiftUI", [
            ("Foundations", ["Swift basics, optionals, structs vs classes", "Concurrency: async/await, actors", "Xcode, simulators, Instruments", "Git workflow"]),
            ("UI with SwiftUI", ["Views, modifiers, state & bindings", "Navigation stacks & lists", "Animations", "Human Interface Guidelines basics"]),
            ("Data & services", ["Codable & networking with URLSession", "SwiftData / Core Data", "Keychain & secure storage", "Push notifications"]),
            ("Quality", ["XCTest / Swift Testing", "Accessibility & Dynamic Type", "Performance profiling", "TestFlight betas"]),
            ("Ship it", ["Signing, capabilities, App Store Connect", "App Privacy details", "In-app purchases & StoreKit", "Review guidelines & submission"])]),
        "flutter": ("Flutter", "Dart, one codebase", [
            ("Foundations", ["Dart language & null safety", "Flutter SDK, hot reload, DevTools", "Widgets: stateless vs stateful", "Project structure & pubspec"]),
            ("UI", ["Layout widgets & responsive design", "Theming & Material/Cupertino", "Navigation & routing", "Animations"]),
            ("State & data", ["State management (Provider, Riverpod or Bloc)", "HTTP & JSON serialization", "Local storage", "Firebase or Supabase integration"]),
            ("Platform", ["Platform channels & plugins", "Push notifications", "Flavours & environments", "Web and desktop targets"]),
            ("Ship it", ["Testing: unit, widget, integration", "Build & sign Android/iOS", "CI/CD", "Store release"])]),
        "react-native": ("React Native", "TypeScript + Expo", [
            ("Foundations", ["Modern JavaScript & TypeScript", "React components, props, hooks", "Expo setup & dev builds", "Debugging tools"]),
            ("UI", ["Core components & styling", "Expo Router / React Navigation", "Lists & performance", "Gestures & animations"]),
            ("Data", ["Fetching, caching & state (React Query, Zustand)", "Secure storage & async storage", "Auth flows", "Backend services"]),
            ("Native", ["Expo modules & config plugins", "Native modules when needed", "Push notifications", "Over-the-air updates"]),
            ("Ship it", ["Testing (Jest, component tests)", "EAS Build & Submit", "Store compliance", "Monitoring & crash reporting"])]),
        "web-pwa": ("Web & PWA", "HTML, CSS, JS, service workers", [
            ("Foundations", ["Semantic HTML & accessibility", "Modern CSS: flexbox, grid, custom properties", "JavaScript & DOM", "Responsive design"]),
            ("App-like", ["Web app manifest & icons", "Service workers & caching strategies", "Offline UX", "Installability"]),
            ("Capabilities", ["Push notifications", "Background sync", "Web Share, files, camera", "Performance (Core Web Vitals)"]),
            ("Ship it", ["HTTPS hosting & CDNs", "SEO for web apps", "Analytics & consent", "Packaging for stores (TWA/Capacitor)"])]),
        "backend": ("Backend for apps", "APIs, data, auth, cloud", [
            ("Foundations", ["HTTP, REST and GraphQL basics", "SQL & data modelling", "Authentication: sessions, JWT, OAuth", "Environment & secrets management"]),
            ("Managed backends", ["Firebase (Auth, Firestore, Functions)", "Supabase (Postgres, Auth, Storage)", "Serverless functions", "File storage & CDNs"]),
            ("Production", ["Rate limiting & validation", "Background jobs & queues", "Monitoring, logging & alerts", "Backups & disaster recovery"]),
            ("Scale", ["Caching strategies", "Search", "Real-time (WebSockets)", "Cost control"])]),
        "nocode": ("No-code & AI builders", "Ship an MVP fast", [
            ("Plan", ["Define the core user journey", "Choose a builder by output (web, native, both)", "Data model on paper first", "Check export & pricing limits"]),
            ("Build", ["Screens from templates or prompts", "Database & relations", "Logic & workflows", "Integrations & payments"]),
            ("Launch", ["Test with real users", "Analytics", "Publish to web or stores", "Plan a code migration path if you scale"])]),
    }
    tabs = "".join(f'<button role="tab" id="t-{k}" aria-controls="p-{k}" data-hash="{k}" aria-selected="false">{E(v[0])}</button>' for k, v in tracks.items())
    panels = ""
    for k, (name, sub, stages) in tracks.items():
        n = sum(len(s[1]) for s in stages)
        st = "".join(f'<div class="rm-stage"><h3><span>{E(sn)}</span><span class="n">STAGE {i + 1:02d}</span></h3><div class="rm-items">' +
                     "".join(f'<label class="check"><input type="checkbox" value="{k}-{i}-{j}"> <span>{E(it)}</span></label>' for j, it in enumerate(items)) + "</div></div>"
                     for i, (sn, items) in enumerate(stages))
        panels += (f'<div role="tabpanel" id="p-{k}" aria-labelledby="t-{k}" hidden><div class="card" style="margin-bottom:14px"><div style="display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap">'
                   f'<div><h2 style="margin:0;font-size:1.5rem">{E(name)} roadmap</h2><span class="muted small">{E(sub)} · {n} topics</span></div><b class="small" data-rm-label></b></div>'
                   f'<div class="progress" style="margin-top:10px"><i data-rm-progress></i></div></div><div class="rm" data-roadmap="{k}">{st}</div>'
                   f'<p style="margin-top:16px"><a href="{R}videos.html">Watch related videos →</a></p></div>')
    body = hd("Learn", "Roadmaps · progress saved on your device", "Learning roadmaps for app developers",
              "Step-by-step paths for Android, iOS, Flutter, React Native, web/PWA, backend and no-code. Tick topics as you master them — your progress stays on this device.") + \
        f'<section class="section tight"><div class="wrap"><div data-tabs><div class="tabs" role="tablist" aria-label="Roadmaps">{tabs}</div>{panels}</div>' + \
        f'<div class="grid g3" style="margin-top:34px"><a class="card link" href="{R}contests.html"><span class="ic" aria-hidden="true">🏆</span><h3>Practise in a monthly challenge</h3><p class="small muted">Build something real with a deadline and prizes.</p></a>' + \
        f'<a class="card link" href="{R}careers.html#talent"><span class="ic g" aria-hidden="true">✦</span><h3>Join the talent pool</h3><p class="small muted">Get considered for paid projects.</p></a>' + \
        f'<a class="card link" href="{R}glossary.html"><span class="ic b" aria-hidden="true">Aa</span><h3>App dev glossary</h3><p class="small muted">80 terms explained in plain English.</p></a></div></div></section>'
    out.append(dict(path="learn.html", title="App Developer Roadmaps: Android, iOS, Flutter, React Native, PWA & Backend | AppDev.in",
                    desc="Interactive learning roadmaps for Android (Kotlin, Compose), iOS (Swift, SwiftUI), Flutter, React Native with Expo, web & PWA, backend and no-code — with saved progress.",
                    body=body, kind="hub", cat="Learn", kw="roadmap learn android ios flutter react native", featured=True))

    # NEWS / VIDEOS / RELEASES ----------------------------------------------------
    body = hd("News", "Auto-updated several times a day", "Mobile & app development news",
              'Headlines from official platform blogs and developer communities — Android, Apple, Flutter, Kotlin, Swift, React Native, Firebase and more. <span data-news-updated></span>') + \
        f'<section class="section tight"><div class="wrap"><div class="feed" data-news="0" data-filters></div><p class="small muted" style="margin-top:18px">Headlines and short excerpts link to the original publishers, who own their content. AppDev.in is not affiliated with these sources.</p>{inline_cta(root=R)}</div></section>'
    out.append(dict(path="news.html", title="Mobile App Development News — Android, iOS, Flutter, React Native | AppDev.in",
                    desc="Live mobile and app development news from official Android, Apple, Flutter, Kotlin, Swift, React Native and Firebase sources, refreshed automatically.",
                    body=body, kind="hub", cat="News", kw="news android ios flutter"))
    body = hd("Videos", "Auto-updated library", "App development video library",
              'The latest tutorials and talks from official platform channels and respected educators. Filter by topic; videos load only when you press play. <span data-videos-updated></span>') + \
        f'<section class="section tight"><div class="wrap"><div class="videos" data-videos="0" data-filters></div><p class="small muted" style="margin-top:18px">Videos are embedded with YouTube\'s privacy-enhanced player and remain the property of their creators.</p>{inline_cta(root=R)}</div></section>'
    out.append(dict(path="videos.html", title="App Development Video Tutorials: Android, iOS, Flutter, React Native | AppDev.in",
                    desc="A self-updating library of app development videos from official Android, Flutter, Firebase and educator channels. Filter by topic and watch with the privacy-enhanced player.",
                    body=body, kind="hub", cat="Videos", kw="videos tutorials youtube"))
    body = hd("Releases", "Tracked from official repositories", "Framework & SDK release tracker",
              'Latest versions of the frameworks and tools app teams rely on — Flutter, React Native, Expo, Kotlin, Capacitor, Ionic, Tauri and more. <span data-releases-updated></span>') + \
        f'<section class="section tight"><div class="wrap"><div data-releases="0"></div><div class="note">Why it matters: stores require apps to keep up with recent SDKs and API levels. Plan upgrades quarterly instead of in a rush before a store deadline.</div>{inline_cta(title="Need help upgrading an app?", text="Outdated SDKs block store updates. Get matched with a team that can upgrade and maintain your app.", root=R)}</div></section>'
    out.append(dict(path="releases.html", title="Mobile Framework Release Tracker: Flutter, React Native, Expo, Kotlin | AppDev.in",
                    desc="Track the latest releases of Flutter, React Native, Expo, Kotlin, Capacitor, Ionic, Tauri and other app development frameworks, updated automatically.",
                    body=body, kind="hub", cat="Releases", kw="release version flutter react native kotlin"))

    # GLOSSARY --------------------------------------------------------------------
    from glossary import TERMS
    letters = sorted({t[0][0].upper() for t in TERMS})
    az = "".join(f'<button type="button" aria-pressed="false">{l}</button>' for l in letters)
    dl = "".join(f'<div data-term="{E(t)}"><dt id="{E(t.lower().replace(" ", "-").replace("/", "-"))}">{E(t)}</dt><dd>{d}</dd></div>' for t, d in sorted(TERMS, key=lambda x: x[0].lower()))
    body = hd("Glossary", f"{len(TERMS)} terms", "App development glossary",
              "Plain-English definitions of the terms you'll meet when planning, building and launching an app.") + \
        f'<section class="section tight"><div class="wrap read"><div class="field"><label for="gl-q" class="sr">Search the glossary</label><input id="gl-q" type="text" placeholder="Search terms…"></div><div class="az" id="az">{az}</div><dl class="gl" id="gl">{dl}</dl>{inline_cta(root=R)}</div></section>'
    out.append(dict(path="glossary.html", title=f"App Development Glossary: {len(TERMS)} Terms Explained Simply | AppDev.in",
                    desc="Plain-English app development glossary: API, APK, AAB, ASO, CI/CD, cross-platform, eCPM, MVP, PWA, SDK, TestFlight and more.",
                    body=body, kind="hub", cat="Glossary", kw="glossary terms definitions"))

    # CONTESTS --------------------------------------------------------------------
    themes = [
        ("Ship-a-PWA Sprint", "Build an installable, offline-capable progressive web app that solves a real local problem — a neighbourhood service, a small shop, a school or a clinic.", "Student award", "best entry by a full-time student"),
        ("Bharat Languages UI Challenge", "Build an app flow that works beautifully in at least two Indian languages — the right fonts, input methods and voice where it helps.", "Accessibility award", "most inclusive design"),
        ("AI Helper in 30 Days", "Add a genuinely useful AI feature to a new or existing app: summarise, translate, recommend or automate — with privacy built in.", "Responsible AI award", "best privacy and safety design"),
        ("Small Business Super-App", "Build a tool a kirana store, salon, tutor or clinic would pay for: bookings, billing, reminders, catalogues or UPI collections.", "Real-user award", "most real users during the month"),
        ("Low-End Device Challenge", "Ship the fastest, lightest app you can — great on a budget Android phone with patchy 4G. Size, startup time and offline use are judged.", "Performance award", "smallest and fastest build"),
        ("Civic & Climate Build", "Build something that helps a community: water, waste, transport, safety, health access or local information.", "Impact award", "clearest measurable community benefit"),
    ]
    cblocks = ""
    for off, when in (("0", "This month"), ("1", "Next month")):
        cblocks += (f'<div class="card"><div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:start"><div><span class="tag o">{E(when)} · <span data-month-name="{off}"></span></span>'
                    f'<h2 style="margin-top:10px" data-contest-name="{off}">{E(themes[int(off)][0])}</h2></div><div class="cd" data-countdown="{"month-end" if off == "0" else "next-month-end"}"></div></div><p data-contest-brief="{off}">{E(themes[int(off)][1])}</p>'
                    f'<p class="small"><b>Deadline:</b> <span data-deadline="{off}"></span>, 23:59 IST</p><div class="table-scroll"><table class="rel-table"><thead><tr><th>Prize</th><th>Award</th></tr></thead><tbody>'
                    f'<tr><td><b>1st</b></td><td>₹25,000 + featured case study</td></tr><tr><td><b>2nd</b></td><td>₹10,000 + 1-year Builder supporter perks</td></tr><tr><td><b>3rd</b></td><td>₹5,000</td></tr>'
                    f'<tr><td><b data-contest-award="{off}">{E(themes[int(off)][2])}</b></td><td>₹5,000 for the <span data-contest-award-for="{off}">{E(themes[int(off)][3])}</span></td></tr></tbody></table></div></div>')
    cblocks_script = '<script type="application/json" id="contest-themes">' + json.dumps([list(t) for t in themes], ensure_ascii=False) + '</script>'
    entry = simple_form("contest", "Contest entry", name_email() +
                        f'<div class="row2">{f_select("contest", "Challenge", ["This month's challenge", "Next month's challenge"])}{f_select("entrant_type", "You are", ["Individual", "Team (2–4)", "Student", "Startup"])}</div>' +
                        f'<div class="row2">{f_text("project_name", "Project name")}{f_text("project_url", "Live demo, repo or video URL", typ="url", ph="https://")}</div>' +
                        f_area("description", "What does it do and who is it for? (max 300 words)") + f_text("college_or_company", "College or company (optional)", req=False) +
                        '<label class="check"><input type="checkbox" name="rules_ok" value="yes" required> I confirm this is original work by me/my team and I accept the contest rules.</label>',
                        "Submit my entry", "Entry received — good luck!", "We'll confirm eligibility by email within three business days. Winners are announced on this page in the first week of the following month.")
    rfaq, rschema = faq([
        ("Who can enter?", "Anyone aged 18 or over, individually or in teams of up to four. Students under 18 may enter with written consent from a parent or guardian."),
        ("Is there an entry fee?", "No. Entry is always free."),
        ("Who owns my project?", "You do. By entering you allow AppDev.in to showcase your project name, screenshots and description on our site and social channels."),
        ("How are prizes paid?", "Cash prizes are paid by bank transfer or UPI within 30 days of the announcement, subject to verification and applicable taxes. Prizes for entrants outside India are paid in an equivalent amount through an available method."),
    ], "Contest FAQ")
    body = hd("Contests", "Monthly build challenges", "Build challenges & prizes",
              "Every month: a theme, a deadline and prizes for the best working apps and prototypes. Free to enter, open to students, indie developers and teams.") + f"""
<section class="section tight"><div class="wrap grid g2" style="align-items:start">{cblocks}</div>{cblocks_script}</section>
<section class="section tight"><div class="wrap article-grid" style="padding-top:0"><div class="prose">
<h2 id="judging">How entries are judged</h2>
<div class="table-scroll"><table><thead><tr><th>Criterion</th><th>Weight</th><th>What judges look for</th></tr></thead><tbody>
<tr><td>Usefulness</td><td>30%</td><td>Solves a real problem for a clear audience</td></tr><tr><td>Execution</td><td>30%</td><td>Works reliably; quality code and UX</td></tr>
<tr><td>Design & accessibility</td><td>20%</td><td>Clear, inclusive, performs on low-end devices</td></tr><tr><td>Originality</td><td>20%</td><td>Fresh idea or a clever take on a known problem</td></tr></tbody></table></div>
<h2 id="rules">Key rules</h2><ul><li>Submit a working demo URL, public repository or a video of up to three minutes.</li><li>Work must be created during the contest month; existing projects may enter only with substantial new work, clearly described.</li>
<li>No plagiarism, malware, or content that infringes others' rights. Open-source components are welcome with proper licences.</li><li>Judges' decisions are final. AppDev.in may adjust or cancel a contest with notice on this page; entries already submitted will then be considered for the next round.</li></ul>
{rfaq}</div><aside><div class="aside-stick"><h2 style="font-size:1.3rem">Enter now</h2>{entry}
<div class="card" id="sponsor"><h3>Sponsor a challenge</h3><p class="small">Put your brand, API or tool in front of motivated builders. Title sponsorships include naming, judging seats and prize branding.</p><a class="btn sm" href="{R}advertise.html#sponsor">Sponsor a prize →</a></div></div></aside></div></section>"""
    out.append(dict(path="contests.html", title="App Development Contests & Monthly Build Challenges with Prizes | AppDev.in",
                    desc="Free monthly app development challenges for students, indie developers and teams. Build a working app or prototype and win cash prizes and featured placement.",
                    body=body, schema=[rschema], kind="community", cat="Contests", kw="contest hackathon challenge prize", form=True))

    # CAREERS ---------------------------------------------------------------------
    roles = [("Technical Writer — Mobile Development", "Remote · India · Part-time / freelance", "Write and update practical guides on Android, iOS, Flutter and React Native. You've shipped apps and can explain them simply."),
             ("Partner Success Manager", "Remote · India · Full-time", "Vet development partners, review project briefs and make great matches. Strong communication and some tech or agency background."),
             ("Community & Contests Lead", "Remote · India · Part-time", "Run monthly challenges, judging panels and the builder newsletter. Experience with college tech communities is a plus."),
             ("Partnerships & Sponsorship Executive", "Remote · India / global · Commission + base", "Bring sponsors, tool partners and advertisers on board. B2B sales experience in developer tools or SaaS preferred."),
             ("Frontend Engineer (Web Tools)", "Remote · Contract", "Build new browser-based tools with vanilla JavaScript, accessibility and performance at heart.")]
    rhtml = "".join(f'<div class="card"><h3>{E(t)}</h3><p class="small muted">{E(m)}</p><p>{E(d)}</p><a class="btn sm ghost" href="#apply" data-role="{E(t)}">Apply →</a></div>' for t, m, d in roles)
    apply = simple_form("careers", "Job application", name_email() +
                        f'<div class="row2">{f_select("role", "Role", [r[0] for r in roles] + ["Open application"])}{f_text("location", "City & country")}</div>' +
                        f'<div class="row2">{f_text("portfolio", "Portfolio, GitHub or LinkedIn URL", typ="url", ph="https://")}{f_select("availability", "Availability", ["Immediately", "Within 2 weeks", "Within 1 month", "Later"])}</div>' +
                        f_area("why", "Why you, in a few lines"), "Send application", "Application received — thank you!", "We read every application and reply within ten business days.")
    talent = simple_form("talent", "Talent pool sign-up", name_email() +
                         f'<div class="row2">{f_select("primary_skill", "Primary skill", ["Android (Kotlin)", "iOS (Swift)", "Flutter", "React Native", "Backend", "UI/UX design", "QA / testing", "DevOps", "Product management"])}{f_select("experience", "Experience", ["Student / fresher", "1–3 years", "3–6 years", "6–10 years", "10+ years"])}</div>' +
                         f'<div class="row2">{f_text("portfolio", "GitHub / portfolio / Play or App Store link", typ="url", ph="https://")}{f_select("work_type", "Looking for", ["Freelance projects", "Full-time role", "Internship", "Either"])}</div>' +
                         f_text("rate", "Expected rate or salary (optional)", req=False), "Join the talent pool", "You're in the talent pool!", "We'll reach out when a project or role matches your skills.")
    body = hd("Careers", "Hiring · talent pool", "Careers at AppDev.in & the builder talent pool",
              "Help founders build better apps. Join our remote team — or add yourself to the talent pool that partner teams hire from.") + f"""
<section class="section tight"><div class="wrap"><h2>Open roles</h2><div class="grid g3">{rhtml}</div></div></section>
<section class="section tight"><div class="wrap grid g2" style="align-items:start"><div id="apply"><h2>Apply</h2>{apply}</div><div id="talent"><h2>Join the talent pool</h2><p class="muted">Developers, designers and testers: get considered for freelance projects and roles at partner companies. Free, always.</p>{talent}</div></div></section>
<script>document.addEventListener("click",function(e){{var a=e.target.closest("[data-role]");if(!a)return;var s=document.getElementById("f-role");if(s)s.value=a.getAttribute("data-role");}});</script>"""
    out.append(dict(path="careers.html", title="Careers & Developer Talent Pool | AppDev.in",
                    desc="Remote roles at AppDev.in in writing, partner success, community and partnerships — plus a free talent pool for app developers, designers and testers.",
                    body=body, kind="community", cat="Careers", kw="jobs careers hiring talent", form=True))

    # SUPPORT ---------------------------------------------------------------------
    tiers = [("Supporter", "₹199", "$3", "/month", ["Supporter badge on contest entries", "Monthly builder newsletter", "Our thanks — publicly, if you like"], False),
             ("Builder", "₹999", "$12", "/month", ["Everything in Supporter", "Early access to new tools", "Quarterly community call", "Name in the supporters wall"], True),
             ("Patron", "₹4,999", "$60", "/month", ["Everything in Builder", "Fund one student mentorship slot each quarter", "Logo or name on the annual report"], False),
             ("Custom", "Any amount", "", " one-time", ["Fund a specific prize or scholarship", "Corporate CSR or matching gifts", "Invoices available on request"], False)]
    thtml = "".join(f'<div class="tier{" hot" if hot else ""}">{"<span class=\"tag o\">Most popular</span>" if hot else ""}<h3>{E(n)}</h3><div class="price">{E(p)}<small>{E(per)}</small></div>'
                    f'<span class="small muted">{("≈ " + E(u) + E(per)) if u else "&nbsp;"}</span><ul>{"".join(f"<li>{E(b)}</li>" for b in bl)}</ul><a class="btn{"" if hot else " ghost"}" href="#pledge" data-tier="{E(n)}">Choose {E(n)}</a></div>'
                    for n, p, u, per, bl, hot in tiers)
    alloc = [("Free tools & hosting", 25, ""), ("Writers & reviewers", 30, "b"), ("Contest prizes & scholarships", 25, "g"), ("Community, events & outreach", 15, "v"), ("Operations & admin", 5, "a")]
    ahtml = "".join(f'<div class="bar"><span>{E(a)}</span><i class="{c}" style="width:{v * 3}%"></i><em>{v}%</em></div>' for a, v, c in alloc)
    pledge = simple_form("pledge", "Support pledge", name_email() +
                         f'<div class="row2">{f_select("tier", "Support level", [t[0] for t in tiers])}{f_select("frequency", "Frequency", ["Monthly", "One-time", "Annual"])}</div>' +
                         f'<div class="row2">{f_text("amount", "Amount (₹ or $)", req=False, ph="e.g. ₹999")}{f_select("purpose", "Direct my support to", ["Where it's needed most", "Contest prizes", "Student scholarships", "Free tools", "Guides & writers"])}</div>' +
                         f'<div class="row2">{f_select("recognition", "Recognition", ["Show my name", "Show my company", "Keep me anonymous"])}{f_select("payment_pref", "Preferred payment", ["UPI", "Bank transfer", "Card / international", "Invoice (company)"])}</div>' +
                         f_area("message", "Message (optional)", req=False), "Pledge my support", "Thank you for backing independent builders! ♥",
                         "We'll email secure payment details for your chosen method within one business day. Nothing is charged until you confirm.")
    body = hd("Support", "Independent · reader-supported", "Support AppDev.in",
              "Keep the tools free, the guides independent and the monthly prizes funded. Every contribution — from ₹199 — goes into work you can see.") + f"""
<section class="section tight"><div class="wrap"><div class="tiers">{thtml}</div></div></section>
<section class="section tight"><div class="wrap grid g2" style="align-items:start">
<div><h2>Where your support goes</h2><p class="muted">Our planned allocation of supporter funds. We publish a short annual summary of income and spending.</p><div class="bars">{ahtml}</div>
<h3 style="margin-top:26px">Other ways to help</h3><ul><li><strong>Sponsor a student:</strong> fund mentorship and contest kits for a student builder.</li><li><strong>Fund a prize:</strong> name a contest award after your company or cause.</li><li><strong>Share a tool:</strong> recommending a tool to one friend genuinely helps.</li><li><strong>Contribute:</strong> suggest a guide topic or correction through our <a href="{R}contact.html">contact form</a>.</li></ul>
<p class="small muted">Contributions support an independent publication; they are not charitable donations and are not tax-deductible unless an invoice or receipt states otherwise.</p></div>
<div id="pledge"><h2>Make a pledge</h2>{pledge}</div></div></section>
<script>document.addEventListener("click",function(e){{var a=e.target.closest("[data-tier]");if(!a)return;var s=document.getElementById("f-tier");if(s)s.value=a.getAttribute("data-tier");}});</script>"""
    out.append(dict(path="support.html", title="Support AppDev.in — Fund Free Tools, Guides & Builder Prizes",
                    desc="Become a supporter of AppDev.in from ₹199/month. Your contribution funds free app development tools, independent guides, monthly contest prizes and student scholarships.",
                    body=body, kind="community", cat="Support", kw="support donate sponsor pledge", form=True))

    # ADVERTISE -------------------------------------------------------------------
    places = [("Tool sponsorship", "Your brand on one of our free tools for a month: logo, one line and link, clearly labelled as sponsor.", "from ₹40,000 / $500 per month"),
              ("Featured partner listing", "Highlighted placement on matching pages and the partner directory for development agencies.", "from ₹15,000 / $200 per month"),
              ("Newsletter sponsorship", "One sponsored slot in the monthly builder newsletter.", "from ₹20,000 / $250 per issue"),
              ("Sponsored guide", "A practical, editorially reviewed guide on a topic relevant to your product, labelled “Sponsored”.", "from ₹60,000 / $750 per guide"),
              ("Contest title sponsor", "Naming rights, prize branding, a judging seat and a recap feature for a monthly challenge.", "from ₹75,000 / $900 per contest"),
              ("Job & gig posts", "Promote roles or freelance gigs to our talent pool and readers.", "from ₹3,000 / $40 per post")]
    phtml = "".join(f'<div class="card"><h3>{E(n)}</h3><p class="small">{E(d)}</p><span class="tag g">{E(p)}</span></div>' for n, d, p in places)
    adform = simple_form("advertise", "Advertising / sponsorship enquiry", name_email() +
                         f'<div class="row2">{f_text("company", "Company")}{f_text("website", "Website", typ="url", ph="https://")}</div>' +
                         f'<div class="row2">{f_select("interest", "Interested in", [p[0] for p in places] + ["Partnership", "Something else"])}{f_select("budget", "Monthly budget", ["Under ₹25,000", "₹25,000–₹1 lakh", "₹1–5 lakh", "₹5 lakh+", "Let's discuss"])}</div>' +
                         f_area("goals", "Your goals and audience", req=False), "Send enquiry", "Enquiry received", "Our partnerships team will reply within two business days with availability and a media kit.")
    body = hd("Advertise", "Sponsorship · partnerships", "Advertise, sponsor & partner with AppDev.in",
              "Reach founders planning apps, product teams choosing technology, and developers shipping them — with placements that are useful, clearly labelled and brand-safe.") + f"""
<section class="section tight"><div class="wrap"><div class="grid g3">{phtml}</div><p class="small muted" style="margin-top:14px">Indicative starting rates; packages and multi-month discounts available. Google AdSense ads also appear on the site and are managed separately by Google.</p></div></section>
<section class="section tight" id="sponsor"><div class="wrap grid g2" style="align-items:start">
<div><h2>Our standards</h2><ul><li>Every paid placement is labelled “Sponsored” or “Partner”.</li><li>Sponsors never influence guide conclusions, tool results or partner matching.</li><li>We decline gambling, adult, crypto-speculation, predatory lending and misleading products.</li><li>Ads must comply with Google's publisher policies and Indian advertising standards.</li></ul>
<h3>Who reads AppDev.in</h3><ul><li>Founders and small-business owners planning an app</li><li>Product managers comparing technology and vendors</li><li>Indian and international developers, students and agencies</li></ul></div>
<div><h2>Start a conversation</h2>{adform}</div></div></section>"""
    out.append(dict(path="advertise.html", title="Advertise & Sponsor — Reach App Founders and Developers | AppDev.in",
                    desc="Sponsor free app development tools, newsletters, guides and monthly build challenges on AppDev.in. Brand-safe, clearly labelled placements for developer and founder audiences.",
                    body=body, kind="community", cat="Advertise", kw="advertise sponsor partnership media kit", form=True))

    # PARTNERS --------------------------------------------------------------------
    pform = simple_form("partner", "Partner network application", name_email() +
                        f'<div class="row2">{f_text("company", "Company or freelance brand")}{f_text("website", "Website / portfolio", typ="url", ph="https://")}</div>' +
                        f'<div class="row2">{f_select("partner_type", "You are", ["Agency (10+ people)", "Studio (2–9 people)", "Freelancer", "Product/design consultancy"])}{f_text("location", "City & country")}</div>' +
                        f'<div class="row2">{f_select("specialism", "Main specialism", ["Flutter", "React Native", "Native iOS & Android", "Kotlin Multiplatform", "Web/PWA", "AI features", "Backend & cloud", "UI/UX design", "QA"])}{f_select("min_project", "Minimum project size", ["Under ₹2 lakh", "₹2–5 lakh", "₹5–15 lakh", "₹15 lakh+"])}</div>' +
                        f'<div class="row2">{f_text("store_links", "Links to 3 live apps you built", ph="Play / App Store URLs")}{f_text("phone", "Phone / WhatsApp", typ="tel", auto="tel")}</div>' +
                        f_area("about", "Industries, team size, typical clients and references", req=False), "Apply to the network", "Application received",
                        "We review applications weekly. If you're a fit we'll schedule a 30-minute call and ask for two client references.")
    body = hd("Partner network", "For agencies & freelancers", "Join the AppDev.in partner network",
              "Receive human-reviewed app project briefs that match your skills, budget range and time zone. No bidding wars, no lead dumping.") + f"""
<section class="section tight"><div class="wrap grid g3">
<div class="card"><span class="ic" aria-hidden="true">🎯</span><h3>Matched, not blasted</h3><p class="small">Each brief goes to at most three partners selected for fit — platform, domain, budget and time zone.</p></div>
<div class="card"><span class="ic g" aria-hidden="true">🧾</span><h3>Better briefs</h3><p class="small">Clients define goal, platforms, features, budget and timeline before you talk — often with a calculator estimate attached.</p></div>
<div class="card"><span class="ic b" aria-hidden="true">⭐</span><h3>Reputation that compounds</h3><p class="small">Delivered projects become case studies and featured listings that bring more aligned work.</p></div>
</div></section>
<section class="section tight"><div class="wrap grid g2" style="align-items:start">
<div><h2>How partnership works</h2><ol class="steps-list"><li><strong>Apply</strong> with three live apps and two references.</li><li><strong>Vetting call</strong> — process, team, quality practices.</li><li><strong>Onboard</strong> to a transparent membership or per-introduction model agreed upfront.</li><li><strong>Receive briefs</strong> and respond within two business days.</li><li><strong>Deliver well</strong> — client feedback keeps you in the network.</li></ol>
<h3>Partner standards</h3><ul><li>Clients own their code, accounts and IP.</li><li>Milestone-based payments, written estimates, honest timelines.</li><li>Respond to every introduced brief, even to decline.</li></ul></div>
<div><h2>Apply</h2>{pform}</div></div></section>"""
    out.append(dict(path="partners.html", title="App Development Partner Network for Agencies & Freelancers | AppDev.in",
                    desc="App development agencies, studios and freelancers: join the AppDev.in partner network to receive human-reviewed, well-matched project briefs from India and abroad.",
                    body=body, kind="community", cat="Partners", kw="agency freelancer leads partner network", form=True))

    # CONTACT ---------------------------------------------------------------------
    cform = simple_form("contact", "Contact form", name_email() +
                        f'<div class="row2">{f_select("topic", "Topic", ["App project / quote", "Development partnership", "Support / donations", "Sponsorship / advertising", "Contest question", "Careers", "Correction or feedback", "Press", "Something else"])}{f_text("company", "Company (optional)", req=False)}</div>' +
                        f_area("message", "Message"), "Send message", "Message sent — thank you!", "We reply within one business day, usually sooner.")
    body = hd("Contact", "We reply within one business day", "Contact AppDev.in",
              "Questions, corrections, partnerships or press — send us a message and the right person will reply.") + f"""
<section class="section tight"><div class="wrap grid g2" style="align-items:start"><div>{cform}</div>
<div class="grid" style="gap:14px"><a class="card link" href="{R}get-quote.html"><h3>Have an app project?</h3><p class="small muted">The project brief gets you matched faster than a general message.</p><span class="more">Start a brief →</span></a>
<a class="card link" href="{R}partners.html"><h3>Development agency or freelancer?</h3><p class="small muted">Apply to the partner network.</p><span class="more">Apply →</span></a>
<a class="card link" href="{R}advertise.html"><h3>Sponsorship & advertising</h3><p class="small muted">Placements, rates and standards.</p><span class="more">View options →</span></a>
<div class="card"><h3>Business enquiries</h3><p class="small">For development, support, sponsorship, advertising or partnership enquiries about this website and domain, use the link in the bar at the top of every page.</p></div></div></div></section>"""
    out.append(dict(path="contact.html", title="Contact AppDev.in", desc="Contact AppDev.in about app projects, partnerships, sponsorship, advertising, contests, careers or corrections. We reply within one business day.",
                    body=body, kind="trust", cat="Contact", kw="contact email", form=True))

    # TRUST & LEGAL ---------------------------------------------------------------
    def legal(path, crumb, title, h1, desc, html_):
        out.append(dict(path=path, title=title, desc=desc, kind="trust", cat=crumb, kw=crumb.lower(),
                        body=hd(crumb, f"Last updated {UPDATED_HUMAN}", h1, desc) + f'<section class="section tight"><div class="wrap"><div class="prose">{html_}</div></div></section>'))

    legal("about.html", "About", "About AppDev.in — Independent Platform for App Builders", "About AppDev.in",
          "AppDev.in is an independent platform that helps people plan, price, build and launch apps — with free tools, practical guides and a free matching service.", f"""
<h2>Our mission</h2><p>Too many good app ideas die from bad decisions made early: the wrong budget, the wrong technology, the wrong partner. AppDev.in exists to make those decisions easier and better informed — for first-time founders, small businesses, product teams and developers alike.</p>
<h2>What we do</h2><ul><li><strong>Free tools</strong> that run privately in your browser — cost estimation, stack selection, icons, store assets, privacy policies, ASO and revenue modelling.</li>
<li><strong>Independent guides</strong> written and reviewed by people who build and ship apps, updated as platforms change.</li><li><strong>Live hubs</strong> for news, videos and framework releases, refreshed automatically several times a day.</li>
<li><strong>Matching</strong> — a free, human-reviewed service connecting app projects with vetted development partners.</li><li><strong>Community</strong> — monthly build challenges, a talent pool and learning roadmaps.</li></ul>
<h2>Independence</h2><p>AppDev.in is an independent organisation. We are not affiliated with Apple, Google, Meta, JetBrains, Microsoft or any framework or tool mentioned on the site, nor with any company using a similar name. See our <a href="{R}trademark.html">trademark & copyright notice</a>.</p>
<h2>How we make money</h2><p>Display advertising (Google AdSense), clearly labelled sponsorships, partner network memberships and voluntary supporter contributions. None of these influence guide conclusions, tool outputs or which partners we recommend. Read our <a href="{R}editorial-policy.html">editorial policy</a>.</p>
<h2>Get in touch</h2><p>Use the <a href="{R}contact.html">contact form</a>, or the business-enquiries link at the top of any page.</p>""")
    legal("editorial-policy.html", "Editorial policy", "Editorial Policy | AppDev.in", "Editorial policy",
          "How we research, write, review, update and correct the guides and tools on AppDev.in — and how we keep commercial relationships separate.", f"""
<h2>Standards</h2><ul><li>Guides are written for practical use: specific ranges, steps and trade-offs rather than vague advice.</li><li>Facts about platform rules, fees and requirements are checked against official documentation at the time of writing and dated.</li>
<li>Estimates are presented as ranges with their assumptions stated.</li><li>Where data comes from third-party research, we name the source.</li></ul>
<h2>Review and updates</h2><p>Each guide shows a last-updated date and is reviewed at least twice a year, and sooner when a platform changes a rule. Tool formulas are documented on each tool page.</p>
<h2>Independence from advertisers</h2><p>Advertisers, sponsors and partners have no say in our editorial content. Sponsored content is always labelled. We do not accept payment for favourable mentions or for ranking any partner higher in matches.</p>
<h2>Automated content</h2><p>News headlines, video listings and release data are gathered automatically from public sources, with links to the original publishers. We show only titles, dates and short excerpts, and remove items on request.</p>
<h2>Corrections</h2><p>Found an error? Tell us through the <a href="{R}contact.html">contact form</a> with the page and the correction. We fix confirmed errors promptly and note significant changes.</p>""")
    legal("privacy.html", "Privacy policy", "Privacy Policy | AppDev.in", "Privacy policy",
          "What information AppDev.in collects, how it is used, the cookies and advertising technologies on this site, and your choices.", f"""
<h2>Summary</h2><p>We collect what you choose to send us through forms, plus limited technical data needed to run and improve the site. We do not sell personal information. Tools run in your browser — what you type into them is not sent to us.</p>
<h2>Information you provide</h2><p>When you submit a form (project brief, contact, contest entry, application, pledge, partner or advertising enquiry, newsletter), we receive the details you enter. Form submissions are delivered to our inbox through a form-processing service (FormSubmit), which processes them on our behalf. We use this information to respond, to provide the service you requested and — for project briefs, only with your explicit consent — to share your brief with up to three development partners.</p>
<h2>Information stored on your device</h2><p>Some features save data in your browser's local storage, such as theme choice, roadmap progress, launch-checklist progress, draft briefs, shortlisted names and your cookie choice. This data stays on your device; you can clear it in your browser settings.</p>
<h2>Advertising and cookies</h2><p>We use Google AdSense to show ads. Third-party vendors, including Google, use cookies to serve ads based on a user's prior visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads based on visits to this site and/or other sites on the Internet.</p>
<p>You may opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads" rel="noopener" target="_blank">Google Ads Settings</a>, or opt out of some third-party vendors' use of cookies for personalised advertising at <a href="https://www.aboutads.info/choices/" rel="noopener" target="_blank">aboutads.info</a>. Learn more about <a href="https://policies.google.com/technologies/partner-sites" rel="noopener" target="_blank">how Google uses data from partner sites</a>. Where required, a consent message lets you choose before personalised ads are shown; choosing “Essential only” on our banner requests non-personalised ads.</p>
<h2>Embedded content</h2><p>Videos are embedded with YouTube's privacy-enhanced mode and load only when you press play. Fonts may be served by Google Fonts. These providers receive standard technical information such as your IP address.</p>
<h2>Retention</h2><p>We keep form submissions only as long as needed for the purpose and our legitimate records, typically up to 24 months, unless you ask us to delete them sooner.</p>
<h2>Your rights</h2><p>You can request access, correction or deletion of your personal data, or withdraw consent, through the <a href="{R}contact.html">contact form</a>. We honour rights under applicable laws including India's Digital Personal Data Protection Act, 2023 and, for users in the EU/UK, the GDPR.</p>
<h2>Children</h2><p>The site is intended for a general and professional audience. We do not knowingly collect personal data from children under 18 except contest entries submitted with parental consent.</p>
<h2>Changes</h2><p>We will post any changes on this page with a new date.</p>""")
    legal("terms.html", "Terms of use", "Terms of Use | AppDev.in", "Terms of use",
          "The terms that apply when you use AppDev.in, its tools, guides, matching service, contests and community features.", f"""
<h2>Using the site</h2><p>By using AppDev.in you agree to these terms. If you do not agree, please do not use the site.</p>
<h2>Information, not professional advice</h2><p>Guides, tools and estimates are general information to help you plan. They are not legal, financial, tax or engineering advice for your specific situation. Estimates are not quotes.</p>
<h2>Matching service</h2><p>We introduce projects to independent development partners. Any agreement you make is solely between you and that partner. We vet partners in good faith but do not guarantee their work, pricing or conduct, and we are not a party to your contract.</p>
<h2>Your submissions</h2><p>You confirm that information you submit is accurate and that you have the right to share it. Contest entries are additionally governed by the rules on the <a href="{R}contests.html">contests page</a>.</p>
<h2>Acceptable use</h2><p>Do not misuse forms, attempt to disrupt the site, scrape it at a harmful rate, or submit unlawful, infringing or misleading content.</p>
<h2>Intellectual property</h2><p>Original text, design and code on this site are owned by AppDev.in unless stated otherwise. Third-party names and marks belong to their owners — see the <a href="{R}trademark.html">trademark notice</a>. Output you create with our tools (icons, policy drafts, estimates) is yours to use.</p>
<h2>Liability</h2><p>The site is provided “as is”. To the extent permitted by law, AppDev.in is not liable for indirect or consequential losses arising from use of the site, tools or partner introductions.</p>
<h2>Governing law</h2><p>These terms are governed by the laws of India. Courts in India have jurisdiction, without prejudice to mandatory consumer rights where you live.</p>""")
    legal("disclaimer.html", "Disclaimer", "Disclaimer | AppDev.in", "Disclaimer",
          "Important limits on the estimates, guides, third-party content and partner introductions provided on AppDev.in.", f"""
<h2>Estimates</h2><p>Cost, timeline and revenue figures produced by our tools and guides are indicative ranges based on stated assumptions. Real projects vary with scope, quality expectations, vendor, location, exchange rates and change requests.</p>
<h2>Platform rules change</h2><p>App store fees, policies and technical requirements change frequently and vary by region. Always confirm the current rules in Google Play Console, App Store Connect and official documentation before acting.</p>
<h2>Third-party content</h2><p>News headlines, release information and videos are gathered from public sources and remain the property of their publishers. Their inclusion is not an endorsement, and we are not responsible for external sites.</p>
<h2>Partners</h2><p>Partner introductions are not endorsements of a specific outcome. Do your own due diligence using our <a href="{R}guides/hire-app-developer.html">hiring checklist</a>.</p>
<h2>Advertising</h2><p>Ads served by Google AdSense are selected by Google. Appearance of an ad does not imply endorsement by AppDev.in.</p>""")
    legal("trademark.html", "Trademark & copyright", "Trademark & Copyright Disclosure | AppDev.in", "Trademark & copyright disclosure",
          "How names, trademarks and copyrighted material are used on AppDev.in, and how to raise a concern.", f"""
<h2>Our name</h2><p>“AppDev.in” is the domain name of this independent website. The phrase “app dev” is used purely in its ordinary descriptive sense — <em>application development</em>. We claim no exclusive rights in the generic words “app” or “dev”, and AppDev.in is <strong>not affiliated with, endorsed by or sponsored by</strong> any company, product, service or trademark holder that uses “AppDev”, “App Dev” or a similar name or mark anywhere in the world. Any similarity is coincidental and arises only from common descriptive language.</p>
<h2>Third-party trademarks</h2><p>Android, Google Play, Firebase, Flutter, Jetpack Compose and YouTube are trademarks of Google LLC. Apple, iOS, iPadOS, iPhone, iPad, Swift, SwiftUI, Xcode, TestFlight and App Store are trademarks of Apple Inc. React and React Native are trademarks of Meta Platforms, Inc. Kotlin is a trademark of the Kotlin Foundation / JetBrains s.r.o. Other product and company names mentioned are trademarks of their respective owners. They are used here only nominatively — to identify the products being discussed — and their use does not imply any affiliation or endorsement.</p>
<h2>Copyright</h2><p>All original text, tools, code and design on AppDev.in are © {UPDATED_HUMAN[-4:]} AppDev.in, all rights reserved, unless otherwise noted. Short quotations of official requirements are used for commentary and education.</p>
<p>News items show only headlines, dates and short excerpts with links to the original publishers. Videos are embedded through YouTube's official player and remain the property of their creators. Data from third-party research is attributed to its source.</p>
<h2>Concerns and takedown requests</h2><p>If you believe content on this site infringes your trademark or copyright, please use the <a href="{R}contact.html">contact form</a> with the page URL, the material concerned and your rights. We review every request promptly and remove or correct material where appropriate.</p>""")

    # 404 -------------------------------------------------------------------------
    out.append(dict(path="404.html", title="Page not found | AppDev.in", desc="The page you were looking for could not be found.", kind="error", cat="404", noindex=True, ads=False,
                    body=f'<section class="section"><div class="wrap center"><span class="eyebrow">Error 404</span><h1>This screen isn\'t in the build.</h1><p class="lede" style="margin:0 auto 24px">The page may have moved. Try search, or start from one of these:</p><div class="btn-row" style="justify-content:center"><a class="btn" href="/">Home</a><a class="btn ghost" href="/tools/index.html">Free tools</a><a class="btn ghost" href="/guides/index.html">Guides</a><button class="btn ghost" type="button" data-search>Search ⌘K</button></div></div></section>'))
    return out
