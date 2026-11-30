"""Tool pages for AppDev.in."""
from common import E, faq, inline_cta

R = "{ROOT}"

TOOLS = [
    # slug, name, icon, colour class, short, category
    ("app-cost-calculator", "App Cost Calculator", "₹", "", "Estimate budget, hours, team and timeline from your feature list.", "Plan"),
    ("tech-stack-picker", "Tech Stack Picker", "🧭", "b", "Six questions to the right stack: native, Flutter, React Native, PWA, KMP or no-code.", "Plan"),
    ("app-icon-generator", "App Icon Generator", "◆", "v", "One image in, every iOS, Android and PWA icon size out — as PNGs or a ZIP.", "Build"),
    ("store-screenshot-checker", "Screenshot & Asset Checker", "▣", "g", "Validate screenshots and graphics against App Store and Google Play rules.", "Launch"),
    ("privacy-policy-generator", "Privacy Policy Generator", "§", "a", "Draft a clear privacy policy for your app from the data and SDKs you use.", "Launch"),
    ("launch-checklist", "App Launch Checklist", "✓", "g", "75 pre-launch checks across product, QA, stores, legal and marketing — progress saved.", "Launch"),
    ("aso-optimizer", "ASO Text Optimizer", "⌕", "b", "Write store titles and descriptions within limits, with keyword density and warnings.", "Grow"),
    ("app-revenue-estimator", "App Revenue Estimator", "↗", "", "Model ads, subscriptions and in-app purchases after store fees.", "Grow"),
    ("app-name-generator", "App Name Generator", "✦", "v", "Brandable app names with Indian and global styles, plus quick availability checks.", "Plan"),
    ("freelancer-rate-calculator", "Freelancer Rate Calculator", "⏱", "a", "Turn your income goal into an hourly rate, day rate and project quote.", "Earn"),
]


def tool_meta(slug):
    return [t for t in TOOLS if t[0] == slug][0]


def seg(name, opts, default):
    return f'<div class="seg" data-seg="{name}" role="group">' + "".join(
        f'<button type="button" data-v="{v}" aria-pressed="{"true" if v == default else "false"}">{E(l)}</button>' for v, l in opts) + "</div>"


def related(slugs):
    cards = []
    for s in slugs:
        t = tool_meta(s)
        cards.append(f'<a class="card link" href="{R}tools/{t[0]}.html"><span class="ic {t[3]}" aria-hidden="true">{t[2]}</span><h3>{E(t[1])}</h3><p class="small muted">{E(t[4])}</p><span class="more">Open tool →</span></a>')
    return f'<section class="section tight"><div class="wrap"><h2>Related tools</h2><div class="grid g3">{"".join(cards)}</div></div></section>'


def page(slug, title, desc, h1, lede, tool_html, about_html, faqs, rel, guides=()):
    t = tool_meta(slug)
    fhtml, fschema = faq(faqs)
    glinks = "".join(f'<li><a href="{R}guides/{g}.html">{E(n)}</a></li>' for g, n in guides)
    body = f"""
<header class="page-hd"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{R}index.html">Home</a><span>/</span><a href="{R}tools/index.html">Tools</a><span>/</span><span>{E(t[1])}</span></nav>
<span class="eyebrow">Free tool · {E(t[5])}</span><h1>{E(h1)}</h1><p class="lede">{lede}</p>
<div class="meta-row"><span>🔒 Runs in your browser — nothing you enter is uploaded</span><span>Updated {{UPDATED}}</span></div>
</div></header>
<section class="section tight"><div class="wrap">{tool_html}</div></section>
<section class="section tight"><div class="wrap article-grid" style="padding-top:0">
<div class="prose">{about_html}{inline_cta(root=R)}{fhtml}</div>
<aside><div class="aside-stick">{'<div class="toc"><b>Related guides</b><ol>' + glinks + '</ol></div>' if glinks else ''}
<div class="cta-box"><span class="eyebrow" style="color:#ffb08f">Next step</span><h3>Turn this into a real plan</h3><p>Send your idea to vetted app teams and compare proposals — free.</p><a class="btn" href="{R}get-quote.html?from={slug}">Get matched →</a></div></div></aside>
</div></section>
{related(rel)}"""
    return dict(path=f"tools/{slug}.html", title=title, desc=desc, body=body, schema=[fschema, {
        "@context": "https://schema.org", "@type": "WebApplication", "name": t[1], "applicationCategory": "DeveloperApplication",
        "operatingSystem": "Any (web browser)", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "description": desc}],
        kind="tool", cat="Tools", crumb="Tools", kw=t[4], featured=slug in ("app-cost-calculator", "tech-stack-picker", "app-icon-generator"))


def pages():
    out = []

    # 1. Cost calculator ----------------------------------------------------------
    tool = f"""<div class="tool" data-tool="cost"><div class="tool-grid">
<div class="tool-in">
<div class="field"><span class="lbl">Platform</span>{seg("platform", [("android", "Android"), ("ios", "iOS"), ("cross", "Cross-platform"), ("both", "iOS + Android native"), ("pwa", "Web / PWA")], "cross")}</div>
<div class="field"><span class="lbl">Overall complexity</span>{seg("complexity", [("simple", "Simple"), ("medium", "Medium"), ("complex", "Complex")], "medium")}
<span class="hint">Simple ≈ 5–8 screens · Medium ≈ 15–30 screens with integrations · Complex ≈ multi-role, real-time, large scale</span></div>
<div class="field"><span class="lbl">Design depth</span>{seg("design", [("template", "Template / UI kit"), ("custom", "Custom design"), ("premium", "Premium + motion")], "custom")}</div>
<div class="field"><span class="lbl">Features you need at launch</span><div id="feat-list" class="feat-list"></div></div>
<div class="row2"><div class="field"><label for="region">Who builds it</label><select id="region">
<option value="in-free">India · freelancer (~$14/h)</option><option value="in-agency" selected>India · agency (~$22/h)</option><option value="ee">Eastern Europe (~$45/h)</option><option value="uk">UK / Western Europe (~$85/h)</option><option value="us">USA / Canada (~$120/h)</option></select></div>
<div class="field"><label for="fx">₹ per US$ (editable)</label><input id="fx" type="number" value="88" min="50" max="150" step="0.5"></div></div>
</div>
<div class="tool-out" aria-live="polite">
<div style="display:flex;justify-content:space-between;align-items:center;gap:10px"><span class="eyebrow" style="margin:0">Estimated budget</span>{seg("cur", [("inr", "₹ INR"), ("usd", "$ USD")], "inr")}</div>
<div class="big" id="c-range">—</div>
<div class="kv"><span>Effort</span><b id="c-hours"></b><span>Timeline</span><b id="c-weeks"></b><span>Team size</span><b id="c-team"></b><span>Blended rate</span><b id="c-rate"></b><span>Maintenance</span><b id="c-maint"></b></div>
<div class="bars" id="c-bars"></div>
<a class="btn lg" id="c-cta" href="{R}get-quote.html" style="width:100%">Get 3 real quotes for this scope →</a>
<p class="small muted" style="margin-top:10px">Estimates include discovery, design, development, QA and release with a 20% project-management and testing allowance. Real quotes vary with detail and vendor.</p>
</div></div></div>"""
    about = f"""<h2 id="how">How the estimate works</h2>
<p>The calculator starts from a baseline effort for the complexity you choose (about 160, 360 or 750 hours for one platform), adds hours for each feature, then applies multipliers for platform (cross-platform ≈ 1.25×, two native apps ≈ 1.8×) and design depth. A 20% allowance covers project management, QA coordination and release. The total is shown as a range (−15% to +20%) because early scope always moves.</p>
<p>Hours are multiplied by a blended hourly rate for the team type you select. Indian agencies commonly bill US$20–50 per hour and freelancers US$10–30, so the same scope can cost several times more in North America.</p>
<h2 id="read">How to read your result</h2>
<ul><li><strong>Low end</strong> — a lean team, clear scope and few changes.</li><li><strong>High end</strong> — more polish, more testing, more change requests.</li><li><strong>Maintenance</strong> — 15–25% of build cost per year for OS updates, fixes and small improvements.</li></ul>
<p>For a deeper explanation of every cost driver, read <a href="{R}guides/app-development-cost.html">How much does it cost to build an app?</a></p>"""
    out.append(page("app-cost-calculator", "App Development Cost Calculator (India & Global) — Free Estimate | AppDev.in",
                    "Free app cost calculator: estimate your app's budget in ₹ or $, hours, team size and timeline by platform, features, design and team location.",
                    "App development cost calculator", "Pick your platform, features and team. Get an instant budget range in rupees or dollars, with hours, timeline and team size — then turn it into real quotes.",
                    tool, about, [
                        ("How accurate is this calculator?", "It gives a planning range based on typical effort. A detailed brief and vendor discovery will narrow it. Use it to sanity-check quotes and set a budget."),
                        ("Why is cross-platform cheaper than two native apps?", "One shared codebase covers Android and iOS, so most logic and UI is written once. Platform-specific work still adds about 25%."),
                        ("Does the estimate include backend costs?", "Yes, development hours include a typical backend and admin integration. Monthly hosting and API costs are separate."),
                        ("Can I share the estimate with developers?", "Yes — the “Get 3 real quotes” button carries your scope into our brief form so matched teams start from the same assumptions."),
                    ], ["tech-stack-picker", "app-revenue-estimator", "launch-checklist"],
                    [("app-development-cost", "App development cost guide"), ("hire-app-developer", "How to hire an app developer"), ("mvp-guide", "Build an MVP in 8–12 weeks")]))

    # 2. Stack picker -------------------------------------------------------------
    qs = [
        ("Where must the app run at launch?", [("Android only", "native:2,kmp:1,flutter:1"), ("iOS only", "native:2,flutter:1"), ("Android + iOS", "flutter:3,rn:3,kmp:2,capacitor:1"), ("Mobile + web", "flutter:1,rn:1,pwa:3,capacitor:2")]),
        ("What skills does your team already have?", [("JavaScript / React", "rn:3,capacitor:2,pwa:2"), ("Kotlin / Java", "native:2,kmp:3"), ("Swift", "native:3"), ("None yet / new team", "flutter:3,nocode:1"), ("No developers", "nocode:4,pwa:1")]),
        ("How demanding is performance?", [("Games, AR, heavy graphics", "native:3,flutter:1"), ("Standard business app", "flutter:2,rn:2,kmp:1,capacitor:1,nocode:1"), ("Mostly content & forms", "pwa:3,capacitor:2,nocode:2")]),
        ("How deep is device access?", [("Bluetooth, background, widgets", "native:3,kmp:2,flutter:1,rn:1"), ("Camera, push, location", "flutter:2,rn:2,capacitor:2,kmp:1"), ("Minimal", "pwa:2,nocode:2")]),
        ("What are budget and timeline like?", [("Tight — launch in weeks", "nocode:3,flutter:2,rn:2,pwa:2"), ("Moderate — a few months", "flutter:2,rn:2,kmp:1"), ("Long-term product investment", "native:3,kmp:2")]),
        ("How will people get the app?", [("App stores", "native:1,flutter:1,rn:1,kmp:1,capacitor:1"), ("A link / browser install", "pwa:3"), ("Internal company use", "pwa:1,nocode:1,capacitor:1")]),
    ]
    qhtml = "".join(f'<fieldset data-q style="border:0;padding:0;margin:0 0 18px"><legend class="lbl" style="margin-bottom:8px">{i + 1}. {E(q)}</legend><div class="btn-row">' +
                    "".join(f'<button type="button" class="btn sm ghost" aria-pressed="false" data-pts="{p}">{E(l)}</button>' for l, p in opts) + "</div></fieldset>" for i, (q, opts) in enumerate(qs))
    tool = f"""<style>[data-q] .btn[aria-pressed="true"]{{background:var(--ink);color:var(--paper);border-color:var(--ink)}}</style>
<div class="tool" data-tool="stack"><div class="tool-grid"><div class="tool-in">{qhtml}</div><div class="tool-out" id="s-out" aria-live="polite"></div></div></div>"""
    about = f"""<h2>How the picker scores stacks</h2>
<p>Each answer adds weighted points to the approaches that suit it — for example "Android + iOS" favours Flutter and React Native, while "Bluetooth, background, widgets" favours native and Kotlin Multiplatform. The result ranks seven approaches by relative fit. It is a starting point for a conversation with your developers, not a verdict.</p>
<h2>The seven approaches</h2>
<ul><li><strong>Native</strong> — Swift/SwiftUI and Kotlin/Jetpack Compose.</li><li><strong>Flutter</strong> — Dart, one codebase, own rendering.</li><li><strong>React Native + Expo</strong> — JavaScript/TypeScript with native components.</li><li><strong>Kotlin Multiplatform</strong> — shared logic, native UI.</li><li><strong>Progressive Web App</strong> — installable web app.</li><li><strong>Ionic / Capacitor</strong> — web app in a native shell.</li><li><strong>No-code / AI builders</strong> — visual or prompt-based app creation.</li></ul>
<p>Compare them in depth in <a href="{R}guides/native-vs-cross-platform.html">Native vs cross-platform vs PWA vs no-code</a>.</p>"""
    out.append(page("tech-stack-picker", "Tech Stack Picker: Native, Flutter, React Native, PWA or No-Code? | AppDev.in",
                    "Answer six questions and get a ranked recommendation for your app's technology: native, Flutter, React Native, Kotlin Multiplatform, PWA, Capacitor or no-code.",
                    "Which tech stack should your app use?", "Six quick questions about platforms, skills, performance and timeline. Get a ranked recommendation with reasons.",
                    tool, about, [("Is the top result always right?", "No tool replaces judgement. Use the ranking to shortlist two options, then prototype the riskiest screen."),
                                  ("Can I change stacks later?", "Yes, but it is usually a rewrite of the UI layer at minimum. Choosing carefully up front saves money.")],
                    ["app-cost-calculator", "app-icon-generator", "launch-checklist"],
                    [("native-vs-cross-platform", "Native vs cross-platform"), ("flutter-vs-react-native", "Flutter vs React Native"), ("progressive-web-apps", "PWA guide")]))

    # 3. Icon generator -----------------------------------------------------------
    tool = f"""<div class="tool" data-tool="icons"><div class="tool-grid"><div class="tool-in">
<div class="dropzone" id="ic-drop" role="button" tabindex="0" aria-label="Choose or drop your icon image"><b>Drop your 1024×1024 icon here</b><br><span class="small muted">or click to choose · PNG, JPG, WebP or SVG</span></div>
<input type="file" id="ic-file" accept="image/*" hidden>
<p class="small" id="ic-msg" aria-live="polite" style="margin-top:10px"></p>
<div class="row2"><div class="field"><label for="ic-bg">Background colour</label><input type="color" id="ic-bg" value="#ffffff" style="height:46px;padding:4px"></div>
<div class="field"><label for="ic-pad">Padding: inner margin (%)</label><input type="range" id="ic-pad" min="0" max="25" value="0"></div></div>
<div class="field"><span class="lbl">Platforms</span><div class="btn-row">
<label class="check"><input type="checkbox" data-plat value="ios" checked> iOS (10 sizes)</label>
<label class="check"><input type="checkbox" data-plat value="android" checked> Android (7)</label>
<label class="check"><input type="checkbox" data-plat value="web" checked> PWA / web (6)</label></div></div>
<label class="check"><input type="checkbox" id="ic-fill"> Fill transparent areas on Android and web too (iOS and maskable icons are always filled)</label>
</div><div class="tool-out">
<div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap"><b id="ic-count">Upload an image to begin</b><button class="btn" type="button" id="ic-zip" disabled>Download all as ZIP</button></div>
<div class="thumbs" id="ic-thumbs"></div></div></div></div>"""
    about = f"""<h2>What you get</h2>
<p>Every icon is rendered in your browser with high-quality scaling. The ZIP is organised into <code>ios/</code>, <code>android/</code> (with <code>mipmap-*</code> density folders and an adaptive-icon foreground) and <code>web/</code> (manifest icons, a maskable icon, Apple touch icon and favicons), plus a ready-to-paste manifest snippet.</p>
<h2>Icon design rules worth knowing</h2>
<ul><li><strong>iOS icons must be opaque</strong> — transparent pixels are filled with your background colour automatically.</li>
<li><strong>Android adaptive icons</strong> crop to different shapes per device; keep the important part inside the central 66%.</li>
<li><strong>Maskable PWA icons</strong> need a safe zone; the generator adds at least 10% padding.</li>
<li>Avoid text in icons — it becomes unreadable at 40 px and under.</li></ul>"""
    out.append(page("app-icon-generator", "App Icon Generator: All iOS, Android & PWA Sizes (Free ZIP) | AppDev.in",
                    "Free app icon generator. Upload one image and download every iOS, Android (mipmap + adaptive) and PWA icon size as PNG files or a single ZIP — processed privately in your browser.",
                    "App icon generator for iOS, Android and PWA", "Upload one square image. Get 23 correctly sized icons for the App Store, Google Play, Android launchers and progressive web apps — in one ZIP.",
                    tool, about, [("Is my image uploaded anywhere?", "No. Resizing and ZIP creation happen entirely in your browser."),
                                  ("What source size should I use?", "A 1024×1024 PNG gives the sharpest results at every size."),
                                  ("Does Xcode still need all sizes?", "Recent Xcode versions can generate sizes from a single 1024 px icon, but explicit sizes remain useful for older projects and other tooling.")],
                    ["store-screenshot-checker", "aso-optimizer", "launch-checklist"],
                    [("publish-app-google-play", "Publish on Google Play"), ("publish-app-app-store", "Publish on the App Store"), ("progressive-web-apps", "PWA guide")]))

    # 4. Screenshot checker -------------------------------------------------------
    tool = f"""<div class="tool" data-tool="shots"><div class="tool-grid"><div class="tool-in">
<div class="field"><span class="lbl">Check against</span>{seg("store", [("all", "Both stores"), ("ios", "App Store"), ("play", "Google Play")], "all")}</div>
<div class="dropzone" id="sh-drop" role="button" tabindex="0" aria-label="Choose or drop screenshots"><b>Drop screenshots or graphics here</b><br><span class="small muted">Select several at once · nothing is uploaded</span></div>
<input type="file" id="sh-file" accept="image/*" multiple hidden>
<h3 style="margin-top:22px">Quick reference</h3>
<div class="table-scroll"><table class="rel-table"><thead><tr><th>Asset</th><th>Size</th></tr></thead><tbody>
<tr><td>App Store — 6.9" iPhone</td><td>1320×2868 or 1290×2796 px</td></tr><tr><td>App Store — 6.5" iPhone</td><td>1284×2778 or 1242×2688 px</td></tr>
<tr><td>App Store — 13" iPad</td><td>2064×2752 or 2048×2732 px</td></tr><tr><td>Google Play screenshots</td><td>320–3,840 px per side, max 2:1</td></tr>
<tr><td>Google Play feature graphic</td><td>1024×500 px</td></tr><tr><td>Google Play icon</td><td>512×512 px PNG</td></tr></tbody></table></div>
</div><div class="tool-out"><b>Results</b><ul class="res-list" id="sh-out" aria-live="polite" style="margin-top:12px"><li><span class="muted small">Add images to see pass/fail checks.</span></li></ul></div></div></div>"""
    about = f"""<h2>What the checker validates</h2>
<p>For the App Store, it matches your image against the common accepted iPhone and iPad screenshot resolutions in portrait or landscape. For Google Play, it checks the minimum and maximum side length and the 2:1 aspect-ratio limit, flags images under the 1080 px recommendation, and recognises the 1024×500 feature graphic and 512×512 icon.</p>
<div class="note">Store requirements evolve with new devices. Always confirm in App Store Connect and Play Console before submission — this tool catches the common mistakes early.</div>
<h2>Screenshot tips that lift conversion</h2>
<ul><li>Lead with the single biggest benefit, not the login screen.</li><li>Keep captions short and legible at thumbnail size.</li><li>Show real content in the device frame, localised for key markets.</li></ul>"""
    out.append(page("store-screenshot-checker", "App Store & Google Play Screenshot Size Checker | AppDev.in",
                    "Check app screenshots, feature graphics and icons against App Store and Google Play size rules instantly — free, private, in your browser.",
                    "App store screenshot & asset checker", "Drop your screenshots and graphics. See instantly whether each one meets App Store and Google Play size rules.",
                    tool, about, [("Which iPhone size is required?", "Apple asks for screenshots for the largest supported iPhone display and scales them for smaller devices. Check App Store Connect for the current required set."),
                                  ("Can I use the same screenshots on both stores?", "Often yes for phones, as long as each store's size and ratio rules are met.")],
                    ["app-icon-generator", "aso-optimizer", "launch-checklist"],
                    [("publish-app-app-store", "Publish on the App Store"), ("publish-app-google-play", "Publish on Google Play"), ("app-store-optimization", "ASO guide")]))

    # 5. Privacy policy -----------------------------------------------------------
    data_opts = [("identity", "Name, email or phone"), ("contact", "Support messages"), ("location_precise", "Precise location"), ("location_approx", "Approximate location"),
                 ("media", "Photos, videos, files"), ("camera", "Camera"), ("mic", "Microphone"), ("contacts", "Contacts"), ("device", "Device info & IDs"),
                 ("usage", "Usage analytics"), ("crash", "Crash logs"), ("payments", "Purchase history"), ("health", "Health / fitness")]
    sdk_opts = [("admob", "Google AdMob"), ("fa", "Firebase Analytics"), ("crashlytics", "Crashlytics"), ("gsi", "Google Sign-In"), ("apple", "Sign in with Apple"),
                ("meta", "Meta SDK"), ("revenuecat", "RevenueCat"), ("stripe", "Stripe"), ("razorpay", "Razorpay"), ("onesignal", "OneSignal"), ("sentry", "Sentry"), ("mixpanel", "Mixpanel")]
    tool = f"""<div class="tool" data-tool="privacy"><div class="tool-grid"><div class="tool-in">
<div class="row2"><div class="field"><label for="pp-app">App name</label><input id="pp-app" type="text" placeholder="e.g. TiffinGo"></div>
<div class="field"><label for="pp-dev">Developer / company</label><input id="pp-dev" type="text" placeholder="e.g. Sharma Labs Pvt Ltd"></div></div>
<div class="row2"><div class="field"><label for="pp-email">Your privacy contact email</label><input id="pp-email" type="email" placeholder="privacy@yourapp.com"></div>
<div class="field"><label for="pp-country">Based in</label><input id="pp-country" type="text" value="India"></div></div>
<div class="row2"><div class="field"><label for="pp-date">Effective date</label><input id="pp-date" type="date"></div>
<div class="field"><label for="pp-delete">Account deletion URL (optional)</label><input id="pp-delete" type="url" placeholder="https://…"></div></div>
<div class="field"><span class="lbl">Data your app collects</span><div class="feat-list">{"".join(f'<label class="check"><input type="checkbox" data-pp-data value="{v}"{" checked" if v in ("identity", "device", "crash") else ""}> {E(l)}</label>' for v, l in data_opts)}</div></div>
<div class="field"><span class="lbl">Third-party services</span><div class="feat-list">{"".join(f'<label class="check"><input type="checkbox" data-pp-sdk value="{v}"{" checked" if v in ("fa", "crashlytics") else ""}> {E(l)}</label>' for v, l in sdk_opts)}</div></div>
<label class="check"><input type="checkbox" id="pp-kids"> My app's audience includes children</label>
</div><div class="tool-out"><div class="btn-row" style="margin-bottom:12px"><button class="btn sm" type="button" data-copy="#pp-out">Copy text</button><button class="btn sm ghost" type="button" id="pp-txt">Download .txt</button><button class="btn sm ghost" type="button" id="pp-html">Download .html</button></div>
<div class="out-text" id="pp-out" aria-live="polite"></div></div></div></div>"""
    about = f"""<h2>How to use your draft</h2>
<ol><li>Select every data type your app <em>and its SDKs</em> collect — store reviewers compare this with your declarations.</li><li>Download the HTML, host it on your website, and paste the URL into App Store Connect and Play Console.</li><li>Keep it in sync with your Data safety form (Google Play) and App Privacy details (Apple).</li><li>Review it whenever you add an SDK or feature.</li></ol>
<div class="warn"><strong>Important:</strong> this generator produces a plain-language starting draft, not legal advice. Laws such as India's Digital Personal Data Protection Act, 2023, the GDPR and sector rules may require more. Have a qualified lawyer review it for regulated or high-risk apps.</div>"""
    out.append(page("privacy-policy-generator", "Free App Privacy Policy Generator (Android & iOS) | AppDev.in",
                    "Generate a clear privacy policy draft for your Android or iOS app based on the data you collect and the SDKs you use. Copy or download as text or HTML.",
                    "App privacy policy generator", "Tick the data and SDKs your app uses. Get a clear, structured privacy policy draft you can copy or download.",
                    tool, about, [("Do I need a privacy policy for my app?", "Both stores require a privacy policy link for most apps, and it is mandatory whenever you collect personal or sensitive data."),
                                  ("Is this legally sufficient?", "It is a starting draft. Your obligations depend on your data, users and jurisdictions — consult a lawyer for certainty.")],
                    ["launch-checklist", "store-screenshot-checker", "aso-optimizer"],
                    [("app-security-checklist", "App security checklist"), ("publish-app-google-play", "Publish on Google Play")]))

    # 6. Launch checklist ---------------------------------------------------------
    groups = {
        "Product & UX": ["Core user journey tested end to end by people outside the team", "Onboarding explains value in under 30 seconds", "Empty states, loading states and error states designed",
                         "Offline / poor-network behaviour defined", "Accessibility: labels, contrast, dynamic text sizes checked", "All placeholder text and test data removed",
                         "Deep links and notification taps open the right screen", "In-app feedback or support channel available", "Rating prompt triggered after a positive moment"],
        "Quality & performance": ["Tested on low-end Android devices and older iPhones", "Tested on smallest and largest screen sizes", "Cold start time measured and acceptable",
                                  "Crash reporting enabled and verified", "Analytics events firing and verified in dashboard", "Memory and battery use checked on long sessions",
                                  "App size optimised (assets compressed, unused code removed)", "Release build tested (not just debug)", "Regression pass after final fixes"],
        "Security & privacy": ["Secrets not hard-coded in the app", "Tokens stored in Keychain / Keystore", "All traffic over HTTPS", "Server validates every request",
                               "Permissions requested only when needed, with explanations", "Account deletion available in-app (if accounts exist)", "Privacy policy published and linked",
                               "Consent flows for analytics/ads where required", "Third-party SDK data use documented"],
        "Backend & operations": ["Production environment separate from staging", "Automated backups configured and restore tested", "Monitoring and alerts for errors and downtime",
                                 "Rate limiting on login, OTP and public APIs", "Load tested for launch-day traffic", "Admin panel access restricted", "Support and escalation contacts defined"],
        "Google Play": ["Developer account in your company's name", "Closed testing requirement completed (if applicable)", "App bundle signed with Play App Signing",
                        "Target API level meets current requirement", "Data safety form matches app behaviour", "Content rating questionnaire completed",
                        "Target audience & ads declarations completed", "Store listing: title, short and full description", "Icon 512 px, feature graphic 1024×500, phone screenshots",
                        "Test login provided for reviewers", "Staged rollout plan defined"],
        "Apple App Store": ["Apple Developer Program membership active", "Bundle ID, capabilities and signing configured", "TestFlight beta completed", "App Privacy details completed",
                            "Name, subtitle, keywords, description, promotional text ready", "Screenshots for required iPhone (and iPad) sizes", "Demo account and review notes added",
                            "Export compliance answered", "In-app purchases configured and submitted with the build"],
        "Legal & business": ["Terms of use published", "Company/GST/tax details set up for payouts", "Trademarks checked for app name", "IP ownership and source code access confirmed with your developers",
                             "Refund and cancellation policy (for paid features)", "Payment gateway live keys tested with real low-value transactions"],
        "Marketing & launch": ["Landing page with store badges and clear value proposition", "Launch announcement drafted for email and social", "Press/creator list prepared",
                               "ASO keywords researched and applied", "Screenshots localised for key markets", "Referral or invite mechanism ready (optional)",
                               "Support FAQ published", "Launch-day monitoring rota", "Post-launch feedback interviews scheduled", "First 30-day update plan written"],
    }
    total = sum(len(v) for v in groups.values())
    stages = ""
    for i, (g, items) in enumerate(groups.items()):
        cb = "".join(f'<label class="check"><input type="checkbox" value="l{i}-{j}"> <span>{E(it)}</span></label>' for j, it in enumerate(items))
        stages += f'<div class="rm-stage"><h3><span>{E(g)}</span><span class="n">{len(items)} checks</span></h3><div class="rm-items">{cb}</div></div>'
    tool = f"""<div class="card" style="margin-bottom:16px"><div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:center"><b data-rm-label>0 of {total} done</b>
<div class="btn-row no-print"><button class="btn sm ghost" type="button" data-print>Print</button><button class="btn sm ghost" type="button" data-reset-roadmap="launch">Reset</button></div></div>
<div class="progress" style="margin-top:10px"><i data-rm-progress></i></div></div><div class="rm" data-roadmap="launch">{stages}</div>"""
    about = f"""<h2>How to use the checklist</h2>
<p>Work through it in the two weeks before submission. Progress saves automatically on this device, so you can return any time. Print it for a team review, or share each section with the person responsible — product, QA, backend, legal and marketing.</p>
<p>The most commonly missed items are the account-deletion path, matching store privacy declarations to SDK behaviour, and testing on low-end Android hardware — the devices most of India actually uses.</p>"""
    out.append(page("launch-checklist", f"App Launch Checklist: {total} Pre-Launch Checks for Android & iOS | AppDev.in",
                    f"An interactive {total}-point app launch checklist covering product, QA, security, backend, Google Play, App Store, legal and marketing. Progress saves on your device.",
                    "The app launch checklist", f"{total} checks across product, quality, security, operations, both stores, legal and marketing. Tick as you go — progress is saved on your device.",
                    tool, about, [("When should I start the checklist?", "Two to three weeks before your planned submission, so there is time to fix what it uncovers."),
                                  ("Is my progress stored online?", "No — it is saved only in this browser on this device.")],
                    ["privacy-policy-generator", "store-screenshot-checker", "app-icon-generator"],
                    [("publish-app-google-play", "Publish on Google Play"), ("publish-app-app-store", "Publish on the App Store"), ("app-security-checklist", "Security checklist")]))

    # 7. ASO optimizer ------------------------------------------------------------
    tool = f"""<div class="tool" data-tool="aso"><div class="tool-grid"><div class="tool-in">
<div class="field"><span class="lbl">Store</span>{seg("plat", [("ios", "Apple App Store"), ("android", "Google Play")], "ios")}</div>
<div class="field"><div style="display:flex;justify-content:space-between"><label for="aso-title">App name / title</label><span class="counter" data-count-for="aso-title"></span></div><input id="aso-title" type="text" data-limit="30" placeholder="e.g. TiffinGo: Home Meals"></div>
<div class="field" data-plat-only="ios"><div style="display:flex;justify-content:space-between"><label for="aso-sub">Subtitle</label><span class="counter" data-count-for="aso-sub"></span></div><input id="aso-sub" type="text" data-limit="30" placeholder="Fresh tiffin delivered daily"></div>
<div class="field" data-plat-only="ios"><div style="display:flex;justify-content:space-between"><label for="aso-kw">Keyword field (comma-separated, no spaces)</label><span class="counter" data-count-for="aso-kw"></span></div><input id="aso-kw" type="text" data-limit="100" placeholder="lunch,dabba,thali,office,veg,subscription"></div>
<div class="field" data-plat-only="android" hidden><div style="display:flex;justify-content:space-between"><label for="aso-short">Short description</label><span class="counter" data-count-for="aso-short"></span></div><input id="aso-short" type="text" data-limit="80" placeholder="Home-cooked tiffin delivered to your office every day."></div>
<div class="field"><div style="display:flex;justify-content:space-between"><label for="aso-desc">Full description</label><span class="counter" data-count-for="aso-desc"></span></div><textarea id="aso-desc" data-limit="4000" rows="10" placeholder="Paste your store description…"></textarea></div>
</div><div class="tool-out">
<div class="card" style="margin-bottom:14px"><div style="display:flex;gap:12px;align-items:center"><span class="ic" style="margin:0;width:56px;height:56px;border-radius:14px" aria-hidden="true">◆</span><div><b id="aso-p-title"></b><br><span class="small muted" id="aso-p-sub"></span></div></div><p class="small" id="aso-p-desc" style="margin-top:10px"></p></div>
<b>Checks</b><ul class="res-list" id="aso-tips" style="margin:8px 0 16px"></ul><b>Keyword density</b><div id="aso-density" style="margin-top:8px"></div></div></div></div>"""
    about = f"""<h2>What this optimizer checks</h2>
<ul><li>Live character counts against each store's limits (App Store: name 30, subtitle 30, keywords 100, description 4,000; Google Play: title 30, short description 80, full description 4,000).</li>
<li>Wasted keyword characters: spaces after commas, duplicates, words already indexed in your name or subtitle, singular/plural pairs.</li>
<li>Policy risks: ranking claims ("#1", "best"), ALL-CAPS, promotional words and emoji in titles.</li>
<li>Keyword density in your description, with a warning when one term exceeds about 3–4%.</li></ul>
<p>Learn the strategy behind these checks in our <a href="{R}guides/app-store-optimization.html">ASO guide</a>.</p>"""
    out.append(page("aso-optimizer", "ASO Text Optimizer: App Store & Google Play Title, Keywords, Description | AppDev.in",
                    "Write App Store and Google Play titles, subtitles, keyword fields and descriptions within limits — with keyword density, duplicate detection and policy warnings.",
                    "ASO text optimizer", "Draft your store listing with live character limits, keyword density, duplicate detection and policy warnings — for both stores.",
                    tool, about, [("Does Google Play use a keyword field?", "No. Google Play indexes your title, short description and full description, so write natural, descriptive copy."),
                                  ("Does the App Store index my description?", "Apple's search relies on the name, subtitle and keyword field; the description mainly drives conversion.")],
                    ["app-name-generator", "store-screenshot-checker", "app-icon-generator"],
                    [("app-store-optimization", "ASO guide"), ("publish-app-app-store", "Publish on the App Store")]))

    # 8. Revenue estimator --------------------------------------------------------
    def num(id_, label, val, step="any", hint=""):
        return f'<div class="field"><label for="{id_}">{E(label)}</label><input id="{id_}" type="number" value="{val}" min="0" step="{step}">{f"<span class=hint>{E(hint)}</span>" if hint else ""}</div>'
    tool = f"""<div class="tool" data-tool="revenue"><div class="tool-grid"><div class="tool-in">
<h3>Audience</h3><div class="row2">{num("r-mau", "Monthly active users", 50000, 100)}{num("r-dau", "Daily / monthly active ratio (%)", 25, 1, "Typical 10–30%")}</div>
<h3>Advertising</h3><div class="row3">{num("r-sess", "Sessions per DAU per day", 2.5, 0.1)}{num("r-imp", "Ad impressions per session", 3, 0.5)}{num("r-ecpm", "Blended eCPM (US$)", 1.2, 0.1, "India ~0.3–2 · US ~5–20")}</div>
<h3>Subscriptions & purchases</h3><div class="row2">{num("r-sconv", "Subscriber conversion (% of MAU)", 2, 0.1)}{num("r-sprice", "Subscription price / month (US$)", 2.5, 0.1)}</div>
<div class="row2">{num("r-iconv", "IAP payer conversion (% of MAU)", 1, 0.1)}{num("r-arppu", "Avg. spend per payer / month (US$)", 3, 0.1)}</div>
<div class="row2"><div class="field"><span class="lbl">Store commission</span>{seg("fee", [("15", "15%"), ("30", "30%")], "15")}</div>{num("r-fx", "₹ per US$", 88, 0.5)}</div>
</div><div class="tool-out" aria-live="polite"><span class="eyebrow">Estimated net revenue</span><div class="big" id="r-total"></div><p class="small" id="r-year"></p><p class="small muted" id="r-arpu"></p>
<div class="bars" id="r-bars"></div><div class="kv" id="r-kv"></div></div></div></div>"""
    about = f"""<h2>How the model works</h2>
<p><strong>Ads</strong> = non-subscribed daily users × sessions × impressions × 30 days ÷ 1,000 × eCPM. Subscribers are assumed to see no ads. <strong>Subscriptions</strong> and <strong>in-app purchases</strong> are reduced by the store commission you choose (15% applies to many small developers and to subscriptions; 30% is the standard rate for other digital goods).</p>
<h2>Benchmarks to sanity-check inputs</h2>
<ul><li>eCPM varies hugely by country and format — rewarded video in high-income markets can earn 10–20× more than banners in price-sensitive markets.</li>
<li>Subscription apps often convert low single-digit percentages of users; hard paywalls convert more trials but reduce free-user growth.</li></ul>
<p>Read <a href="{R}guides/app-monetization.html">App monetization models explained</a> to choose the right mix.</p>"""
    out.append(page("app-revenue-estimator", "App Revenue Estimator: Ads, Subscriptions & In-App Purchases | AppDev.in",
                    "Estimate monthly and annual app revenue from ads, subscriptions and in-app purchases after store fees. Adjust users, eCPM, conversion and price.",
                    "App revenue estimator", "Model what your app could earn from ads, subscriptions and in-app purchases — net of store fees — in dollars and rupees.",
                    tool, about, [("What is eCPM?", "Effective cost per mille — the revenue you earn per 1,000 ad impressions, after the ad network's share."),
                                  ("Why are my ad earnings low?", "Ad revenue needs scale and engagement. Small audiences or price-sensitive markets usually earn more from subscriptions or B2B models.")],
                    ["app-cost-calculator", "freelancer-rate-calculator", "app-name-generator"],
                    [("app-monetization", "Monetization models"), ("validate-app-idea", "Validate your app idea")]))

    # 9. Name generator -----------------------------------------------------------
    tool = f"""<div class="tool" data-tool="names"><div class="tool-grid"><div class="tool-in">
<div class="row2"><div class="field"><label for="n-kw">Keyword (optional)</label><input id="n-kw" type="text" placeholder="e.g. tiffin, yoga, ledger"></div>
<div class="field"><label for="n-cat">Category</label><select id="n-cat"><option value="productivity">Productivity</option><option value="finance">Finance</option><option value="health">Health & fitness</option><option value="food">Food & delivery</option><option value="education">Education</option><option value="shopping">Shopping</option><option value="travel">Travel & mobility</option><option value="social">Social</option></select></div></div>
<div class="field"><span class="lbl">Style</span>{seg("style", [("mix", "Mix"), ("pre", "Prefix"), ("suf", "Suffix"), ("combo", "Compound"), ("desi", "Desi"), ("short", "Short & brandable")], "mix")}</div>
<button class="btn" type="button" id="n-go">Generate names</button>
<h3 style="margin-top:22px">Your shortlist</h3><div id="n-favs"></div>
</div><div class="tool-out"><ul class="res-list" id="n-out" aria-live="polite"></ul></div></div></div>"""
    about = f"""<h2>Choosing a name that works</h2>
<ul><li><strong>Short</strong> — under 12 characters fits under the icon on most home screens.</li><li><strong>Sayable</strong> — users should spell it after hearing it once (test it on WhatsApp voice notes).</li>
<li><strong>Distinct</strong> — check both stores and the web; avoid names close to existing brands or trademarks.</li><li><strong>Room for a descriptor</strong> — "Name: what it does" fits the 30-character title limit.</li></ul>
<p>The availability links open public store and web searches. Before committing, run a formal trademark search in the countries you will operate in.</p>"""
    out.append(page("app-name-generator", "App Name Generator: Brandable Names for Android & iOS Apps | AppDev.in",
                    "Generate short, brandable app names in Indian and global styles, check them against the stores and the web, and shortlist favourites.",
                    "App name generator", "Generate brandable app names — Indian or global style — and check store availability in one click.",
                    tool, about, [("Can I trademark a generated name?", "Possibly, if it is distinctive and not already in use for similar goods. Always run a professional trademark search."),
                                  ("How long should an app name be?", "The store title allows 30 characters, but a short brand plus a short descriptor performs best.")],
                    ["aso-optimizer", "app-icon-generator", "app-revenue-estimator"],
                    [("validate-app-idea", "Validate your app idea"), ("app-store-optimization", "ASO guide")]))

    # 10. Freelancer rate ---------------------------------------------------------
    tool = f"""<div class="tool" data-tool="rate"><div class="tool-grid"><div class="tool-in">
<div class="field"><span class="lbl">Currency</span>{seg("cur", [("inr", "₹ INR"), ("usd", "$ USD")], "inr")}</div>
<div class="row2">{num("rt-income", "Take-home income goal / year", 1500000, 10000)}{num("rt-exp", "Business expenses / year", 150000, 1000, "Laptop, software, internet, coworking")}</div>
<div class="row3">{num("rt-tax", "Tax rate (%)", 15, 1)}{num("rt-weeks", "Billable weeks / year", 44, 1)}{num("rt-hours", "Billable hours / week", 28, 1)}</div>
{num("rt-margin", "Profit / savings margin (%)", 15, 1)}
<h3>Project quote</h3><div class="row2">{num("rt-proj", "Estimated project hours", 240, 1)}{num("rt-buf", "Contingency (%)", 20, 1)}</div>
</div><div class="tool-out" aria-live="polite"><span class="eyebrow">Your minimum rate</span><div class="big" id="rt-hourly"></div><div class="kv" id="rt-kv"></div>
<div class="card"><span class="small muted">Project quote</span><div style="font-family:var(--display);font-size:1.8rem" id="rt-quote"></div><span class="small muted" id="rt-quote-note"></span></div>
<a class="btn green" style="width:100%;margin-top:14px" href="{R}partners.html">Join the AppDev.in developer network →</a></div></div></div>"""
    about = f"""<h2>Why freelancers under-charge</h2>
<p>Most freelancers divide their income goal by 2,080 (40 hours × 52 weeks). In reality, holidays, sick days, sales calls, admin and learning mean 25–30 billable hours a week across 40–46 weeks is typical. This calculator uses your real billable time, adds expenses and tax, and includes a margin for savings and slow months.</p>
<p>Quote projects with contingency: 15–25% is normal for well-defined scopes; more for unknown integrations. Compare with market rates in our <a href="{R}guides/app-development-cost.html">cost guide</a>.</p>"""
    out.append(page("freelancer-rate-calculator", "Freelance App Developer Rate Calculator (₹ & $) | AppDev.in",
                    "Calculate your freelance hourly rate, day rate, monthly retainer and project quote from your income goal, expenses, tax and real billable hours.",
                    "Freelancer rate calculator", "Turn your income goal into a sustainable hourly rate, day rate and project quote — in rupees or dollars.",
                    tool, about, [("What do Indian freelance app developers charge?", "Commonly US$10–30 per hour for domestic and international work, with senior specialists charging more."),
                                  ("Should I charge hourly or fixed price?", "Fixed price suits small, well-defined scopes; hourly or retainers suit evolving products.")],
                    ["app-cost-calculator", "app-revenue-estimator", "launch-checklist"],
                    [("hire-app-developer", "Hiring checklist"), ("app-development-cost", "App cost guide")]))

    # Tools index -----------------------------------------------------------------
    cards = "".join(f'<a class="card link" href="{R}tools/{s}.html"><span class="ic {c}" aria-hidden="true">{i}</span><span class="tag">{E(cat)}</span><h3 style="margin-top:10px">{E(n)}</h3><p class="small muted">{E(d)}</p><span class="more">Open tool →</span></a>' for s, n, i, c, d, cat in TOOLS)
    body = f"""<header class="page-hd"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{R}index.html">Home</a><span>/</span><span>Tools</span></nav>
<span class="eyebrow">Free · private · no sign-up</span><h1>Free app development tools</h1><p class="lede">Ten tools that take you from idea to launch: price it, pick the stack, design the icons, check the store assets, write the listing and model the revenue. Everything runs in your browser.</p></div></header>
<section class="section tight"><div class="wrap"><div class="grid g3">{cards}</div></div></section>
<section class="section tight"><div class="wrap">{inline_cta(root=R)}</div></section>"""
    out.append(dict(path="tools/index.html", title="Free App Development Tools: Cost Calculator, Icons, ASO & More | AppDev.in",
                    desc="Ten free, private app development tools: cost calculator, tech stack picker, icon generator, screenshot checker, privacy policy generator, launch checklist, ASO optimizer and more.",
                    body=body, kind="hub", cat="Tools", kw="tools calculator generator", featured=True))
    return out
