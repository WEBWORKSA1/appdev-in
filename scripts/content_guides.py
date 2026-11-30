"""Long-form guides for AppDev.in. Original editorial content. {ROOT} is replaced with the relative root at build time."""

R = "{ROOT}"


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-scroll"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


GUIDES = []


def guide(**k):
    GUIDES.append(k)


# 1 ─────────────────────────────────────────────────────────────────────────────
guide(
    slug="app-development-cost",
    cat="Cost & budgeting",
    title="How Much Does It Cost to Build an App in 2026? India & Global Price Guide",
    h1="How much does it cost to build an app in 2026?",
    desc="Realistic app development cost ranges in India and worldwide — by complexity, platform, features and team type — plus hidden costs, maintenance and a budgeting formula.",
    minutes=12,
    tools=[("tools/app-cost-calculator.html", "App Cost Calculator"), ("tools/app-revenue-estimator.html", "App Revenue Estimator")],
    keys=[
        "A simple app built in India typically costs ₹3–8 lakh; a mid-complexity app ₹8–25 lakh; a complex platform ₹25 lakh to ₹1 crore+.",
        "Cost = hours × hourly rate. Features, platforms and design depth drive the hours; team location drives the rate.",
        "Indian app developers usually bill US$12–50/hour, versus US$100–250 in North America.",
        "Budget 15–25% of the build cost every year for maintenance, OS updates and hosting.",
        "Cross-platform frameworks usually save 25–40% versus building two separate native apps.",
    ],
    sections=[
        ("short-answer", "The short answer", f"""
<p>There is no single price for "an app", in the same way there is no single price for "a house". What you can estimate with confidence is a <strong>range</strong>, and the range depends on four things you control: what the app must do (features), where it must run (platforms), how polished it must look (design depth) and who builds it (team type and location).</p>
{table(["App type", "Typical scope", "India (₹)", "Global (US$)", "Timeline"], [
    ["Simple", "5–8 screens, login, content, notifications, basic admin", "₹3–8 lakh", "$8k–$30k", "6–10 weeks"],
    ["Medium", "15–30 screens, payments, search, maps or chat, dashboard", "₹8–25 lakh", "$30k–$120k", "3–6 months"],
    ["Complex", "Marketplace, real-time features, AI, multiple user roles, integrations", "₹25 lakh–₹1 crore+", "$120k–$400k+", "6–12+ months"],
])}
<p>These bands assume a professional team that handles discovery, UX/UI design, development, testing and store release. Solo freelancers can come in lower; large consultancies and US-based studios come in higher. Use our <a href="{R}tools/app-cost-calculator.html">App Cost Calculator</a> to model your own feature list.</p>"""),
        ("formula", "The formula every estimate uses", f"""
<p>Every honest quote you receive is built on the same arithmetic:</p>
<p style="font-family:var(--mono);background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px">Cost = (discovery + design + development + QA + release hours) × blended hourly rate</p>
<p>When two quotes differ by 3×, it is almost always because the teams assumed different scope (hours), not because one is "cheating". Ask every vendor for an hour breakdown by feature — it is the only way to compare like with like.</p>
<h3>Typical hour budget for a medium app</h3>
{table(["Phase", "Share of hours", "What you get"], [
    ["Discovery & product planning", "8–12%", "User flows, feature priority, technical approach, estimate"],
    ["UX/UI design", "12–18%", "Wireframes, clickable prototype, visual design system"],
    ["Development (app + backend)", "45–55%", "Screens, APIs, database, integrations, admin panel"],
    ["Quality assurance", "15–20%", "Test plans, device testing, bug fixing, performance checks"],
    ["Release & project management", "8–10%", "Store listings, compliance forms, coordination, handover"],
])}"""),
        ("rates", "Hourly rates by region and team type", f"""
<p>Location changes the rate far more than it changes quality. India has one of the deepest pools of mobile engineers in the world, and the spread between a junior freelancer and an established agency is wide.</p>
{table(["Team", "Typical rate (US$/h)", "Best for"], [
    ["India — freelancer", "$10–$30", "Small, well-defined apps; budget MVPs; maintenance"],
    ["India — agency", "$20–$50", "End-to-end delivery with design, QA and project management"],
    ["Eastern Europe", "$35–$70", "Complex engineering with strong European overlap"],
    ["UK / Western Europe", "$70–$150", "Local presence, regulated industries"],
    ["USA / Canada", "$100–$250", "On-site collaboration, enterprise procurement"],
])}
<p>Public marketplace data points the same way: directory research such as GoodFirms puts Indian mobile developers at roughly US$12–50 per hour, and marketplace medians for Indian app developers sit around US$18–39 per hour. Senior specialists in AI, fintech security or AR charge more everywhere.</p>"""),
        ("features", "What individual features cost", f"""
<p>Features are where budgets quietly double. The table shows typical effort for one platform with a backend; multiply by roughly 1.2–1.3 for a cross-platform build or 1.8 for two native apps.</p>
{table(["Feature", "Typical effort", "Notes"], [
    ["Email/phone login + OTP", "30–50 h", "Add 20–30 h for Google/Apple sign-in"],
    ["Push notifications", "25–40 h", "Segmentation and scheduling add more"],
    ["Payments (UPI, cards, wallets)", "60–100 h", "Refunds, invoices and reconciliation are extra"],
    ["Subscriptions / in-app purchases", "50–90 h", "Store rules differ by platform"],
    ["In-app chat", "90–160 h", "Real-time infrastructure, moderation, media"],
    ["Maps & live tracking", "50–120 h", "Map API usage costs scale with users"],
    ["Admin panel", "100–200 h", "Often underestimated; plan it from day one"],
    ["AI assistant (LLM)", "80–200 h", "Plus per-request model costs"],
])}"""),
        ("hidden", "Hidden and recurring costs", f"""
<ul>
<li><strong>Store accounts:</strong> Apple Developer Program US$99 per year; Google Play a one-time US$25 registration.</li>
<li><strong>Store commission:</strong> typically 15–30% of digital sales made inside the app, depending on programme, product type and region.</li>
<li><strong>Cloud and APIs:</strong> hosting, database, file storage, SMS/OTP, maps, email and AI model calls. A small app may spend ₹2,000–₹20,000 a month; usage-heavy apps far more.</li>
<li><strong>Maintenance:</strong> 15–25% of the build cost every year for OS updates, security patches, library upgrades and small fixes.</li>
<li><strong>Marketing:</strong> an app nobody installs is a sunk cost. Many founders reserve as much for launch marketing as for the build.</li>
<li><strong>Compliance:</strong> privacy policy, data-safety declarations, account deletion flows and, in regulated sectors, audits.</li>
</ul>"""),
        ("save", "Seven ways to cut cost without cutting quality", f"""
<ol class="steps-list">
<li><strong>Ship an MVP first.</strong> Launch the smallest version that proves people want it. See our <a href="{R}guides/mvp-guide.html">MVP guide</a>.</li>
<li><strong>Go cross-platform when it fits.</strong> One Flutter or React Native codebase usually saves 25–40% versus two native apps.</li>
<li><strong>Use managed backends.</strong> Firebase, Supabase and similar platforms remove weeks of server work.</li>
<li><strong>Buy, don't build, commodity features.</strong> Payments, chat, video and auth have mature SDKs.</li>
<li><strong>Freeze scope per milestone.</strong> Change requests mid-sprint are the most expensive hours in any project.</li>
<li><strong>Invest in discovery.</strong> Two weeks of planning prevents months of rework.</li>
<li><strong>Choose the right team type.</strong> Our <a href="{R}guides/hire-app-developer.html">hiring checklist</a> helps you match vendor to project.</li>
</ol>"""),
        ("payment-models", "Fixed price vs time-and-materials", f"""
<p><strong>Fixed price</strong> works when scope is small and stable — you know exactly what you are getting and the vendor carries the overrun risk (and prices that risk in). <strong>Time-and-materials</strong> suits evolving products — you pay for hours actually worked, keep flexibility, and must manage scope actively. A <strong>dedicated team</strong> (monthly retainer) suits long-running products with a continuous roadmap. Many successful projects start fixed-price for discovery and MVP, then move to a monthly retainer.</p>
{"{CTA}"}"""),
    ],
    faq=[
        ("Can I build an app for ₹50,000?", "A basic informational app or a template-based app can be built for around that amount by a freelancer or with a no-code builder, but custom features such as payments, chat or admin panels will push the cost well beyond it."),
        ("Is it cheaper to build for Android or iOS first?", "Effort is similar. In India, Android reaches most users, so many founders launch Android first; for premium or Western audiences, iOS often monetises better. Cross-platform covers both from one codebase."),
        ("How long does it take to build an app?", "Simple apps take 6–10 weeks, medium apps 3–6 months, and complex platforms 6–12 months or more, including design, testing and store review."),
        ("Why do quotes for the same app vary so much?", "Vendors assume different scope, quality bars and risk buffers. Ask for an hour-by-feature breakdown and compare the assumptions, not just the total."),
        ("How much should I budget after launch?", "Plan 15–25% of the build cost per year for maintenance and updates, plus cloud, API and marketing costs that grow with your user base."),
    ],
)

# 2 ─────────────────────────────────────────────────────────────────────────────
guide(
    slug="hire-app-developer",
    cat="Hiring",
    title="How to Hire an App Developer or Agency: The 25-Point Checklist (2026)",
    h1="How to hire an app developer or agency: the 25-point checklist",
    desc="Freelancer, agency or in-house? A practical checklist to shortlist, interview, contract and manage an app development partner — with red flags and a brief template.",
    minutes=11,
    tools=[("tools/app-cost-calculator.html", "App Cost Calculator"), ("tools/tech-stack-picker.html", "Tech Stack Picker")],
    keys=[
        "Decide the team model first: freelancer, agency, dedicated team or in-house.",
        "Write a one-page brief before contacting anyone — it doubles the quality of the quotes you receive.",
        "Judge vendors on shipped apps you can download, not on slide decks.",
        "Own your code, accounts and keys from day one — put it in the contract.",
        "Pay against milestones you can see working, never large sums upfront.",
    ],
    sections=[
        ("models", "Freelancer, agency, dedicated team or in-house?", f"""
{table(["Model", "Strengths", "Watch-outs", "Fits"], [
    ["Freelancer", "Lowest cost, direct contact, flexible", "Single point of failure; design and QA may be thin", "Small apps, prototypes, maintenance"],
    ["Agency", "Full team: PM, design, dev, QA; process; continuity", "Higher rate; you may get junior staff", "End-to-end MVPs and v1 products"],
    ["Dedicated team", "Long-term capacity at offshore rates; you steer the roadmap", "Needs your product leadership", "Funded products with continuous roadmaps"],
    ["In-house", "Full control, deep product knowledge", "Slow and expensive to hire; management overhead", "Core products after product–market fit"],
])}
<p>Most non-technical founders get the best result from a small agency or a senior freelancer who brings a designer and tester, then transition to a dedicated or in-house team after traction.</p>"""),
        ("brief", "Write a one-page brief first", f"""
<p>The fastest way to get comparable, realistic quotes is a short brief that every vendor answers. Include:</p>
<ol>
<li>The problem and who has it (your target user in one sentence).</li>
<li>Platforms (Android, iOS, web) and any must-have devices or languages.</li>
<li>Your must-have features for launch — and a separate "later" list.</li>
<li>Apps you admire and why (flows, not just looks).</li>
<li>Budget range and target launch date.</li>
<li>Who will own the product decisions on your side.</li>
</ol>
<p>Our <a href="{R}get-quote.html">free brief builder</a> walks you through exactly these questions and lets us match you with suitable teams.</p>"""),
        ("checklist", "The 25-point vendor checklist", f"""
<h3>Track record</h3>
<ol>
<li>At least three live apps in the stores you can install and test today.</li>
<li>One project similar to yours in domain or complexity.</li>
<li>References you can call — ask what went wrong and how it was handled.</li>
<li>Store ratings and recent updates on their published apps.</li>
<li>Stable team; ask who exactly will work on your project.</li>
</ol>
<h3>Process</h3>
<ol start="6">
<li>A paid discovery or scoping phase before full commitment.</li>
<li>Wireframes or a clickable prototype before coding starts.</li>
<li>Sprints of one to two weeks with a demo at the end of each.</li>
<li>A shared task board you can see.</li>
<li>Written test plans and device coverage for QA.</li>
<li>Code review and version control (Git) as standard.</li>
<li>Documented handling of change requests and their pricing.</li>
</ol>
<h3>Technology</h3>
<ol start="13">
<li>A clear reason for the recommended stack — see our <a href="{R}tools/tech-stack-picker.html">stack picker</a> to sanity-check it.</li>
<li>Security practices: encryption, secrets management, OWASP MASVS awareness.</li>
<li>Analytics and crash reporting included from the first release.</li>
<li>Scalable, documented backend — not a black box only they understand.</li>
<li>Accessibility and performance targets written down.</li>
</ol>
<h3>Commercial & legal</h3>
<ol start="18">
<li>Full intellectual-property assignment to you on payment.</li>
<li>Source code in a repository you own, from day one.</li>
<li>Store developer accounts in your company's name.</li>
<li>Milestone-based payments linked to working software.</li>
<li>A warranty period (commonly 30–90 days) for bug fixes after launch.</li>
<li>NDA and data-protection terms where you share sensitive information.</li>
<li>Clear maintenance pricing after the warranty.</li>
<li>An exit clause and handover obligations.</li>
</ol>"""),
        ("red-flags", "Red flags", f"""
<ul>
<li>A fixed price quoted within an hour without questions.</li>
<li>Refusal to show live apps or let you speak with past clients.</li>
<li>Demands of 50% or more upfront before any design work.</li>
<li>Insistence on publishing under their own store account.</li>
<li>"We'll figure out the backend later."</li>
<li>No mention of testing, analytics or maintenance.</li>
</ul>
<div class="warn"><strong>Tip:</strong> the cheapest quote is often the most expensive project. Rewrites after a failed build typically cost more than doing it properly the first time.</div>"""),
        ("interview", "Ten interview questions that reveal quality", f"""
<ol>
<li>Walk me through a project that went off track. What did you change?</li>
<li>How would you split my feature list into an MVP and later releases?</li>
<li>Which stack would you use and what would make you choose differently?</li>
<li>How do you estimate, and what buffer do you include?</li>
<li>Who will be on my project and how much of their time?</li>
<li>How do you test on real devices, especially low-end Android phones?</li>
<li>What happens to my code and accounts if we stop working together?</li>
<li>How do you handle app store rejections?</li>
<li>What will this cost to run per month at 10,000 users?</li>
<li>What would you need from me each week to keep things moving?</li>
</ol>
{"{CTA}"}"""),
    ],
    faq=[
        ("Should I hire an Indian app development company?", "India offers a deep talent pool and competitive rates. Evaluate on shipped work, process, communication overlap and contract terms rather than location alone."),
        ("How many quotes should I get?", "Three to five well-matched quotes is usually enough. More than that tends to add noise rather than insight."),
        ("Who should own the source code?", "You should. Insist on a repository in your organisation's account and full IP assignment on payment, written into the contract."),
        ("Is a fixed-price contract safer?", "Only when scope is small and clear. For evolving products, time-and-materials with sprint demos and a budget cap often delivers better results."),
    ],
)

# 3 ─────────────────────────────────────────────────────────────────────────────
guide(
    slug="native-vs-cross-platform",
    cat="Technology",
    title="Native vs Cross-Platform vs PWA vs No-Code: Which App Approach Fits?",
    h1="Native vs cross-platform vs PWA vs no-code: which should you choose?",
    desc="A decision framework comparing native (Swift/Kotlin), cross-platform (Flutter, React Native, Kotlin Multiplatform), progressive web apps and no-code builders on cost, speed and capability.",
    minutes=10,
    tools=[("tools/tech-stack-picker.html", "Tech Stack Picker"), ("tools/app-cost-calculator.html", "App Cost Calculator")],
    keys=[
        "Native gives maximum performance and device access but means two codebases.",
        "Cross-platform (Flutter, React Native) serves most business apps with one codebase.",
        "Kotlin Multiplatform shares logic while keeping native UI.",
        "PWAs are fastest to ship and update, with lighter device access and no store gatekeeping.",
        "No-code is ideal for validating ideas quickly; plan an exit path for scale.",
    ],
    sections=[
        ("options", "The five approaches at a glance", f"""
{table(["Approach", "Languages", "Codebases", "Relative cost", "Best for"], [
    ["Native", "Swift/SwiftUI (iOS), Kotlin/Jetpack Compose (Android)", "2", "High", "Performance-critical, deep OS integration, platform-first experiences"],
    ["Cross-platform UI", "Dart (Flutter), JS/TS (React Native + Expo)", "1", "Medium", "Most consumer and business apps"],
    ["Shared logic", "Kotlin Multiplatform", "1 logic + 2 UIs", "Medium-high", "Android-first teams expanding to iOS with native UI"],
    ["Web-based", "PWA; Capacitor/Ionic wrappers", "1", "Low-medium", "Content, forms, internal tools, commerce catalogues"],
    ["No-code / AI builders", "Visual tools", "Platform-managed", "Lowest to start", "Prototypes, MVPs, internal workflows"],
])}"""),
        ("native", "When native is worth it", f"""
<p>Choose native when the app's value depends on the device: heavy graphics, AR, advanced camera pipelines, background processing, Bluetooth peripherals, widgets and watch apps, or when you need new OS features the day they launch. Native also suits teams who already have separate iOS and Android engineers. The trade-off is cost and coordination: two codebases, two release trains, and feature parity to manage.</p>"""),
        ("cross", "When cross-platform wins", f"""
<p>For the majority of apps — marketplaces, booking, fintech front-ends, education, social, delivery — a single cross-platform codebase delivers native-feeling performance at significantly lower cost. Flutter draws its own UI for pixel-consistent design across platforms; React Native renders real native components and reuses web and React skills, with Expo adding builds, over-the-air updates and tooling. See our detailed <a href="{R}guides/flutter-vs-react-native.html">Flutter vs React Native comparison</a>.</p>"""),
        ("pwa", "When a PWA is enough", f"""
<p>Progressive web apps install from the browser, work offline, can send notifications on supported platforms and update instantly without store review. They are excellent for content, catalogues, dashboards and forms — and their links are shareable and searchable. Limits remain on some device APIs and on iOS behaviour, so test your must-have features early. Read the <a href="{R}guides/progressive-web-apps.html">PWA guide</a>.</p>"""),
        ("nocode", "When no-code makes sense", f"""
<p>Visual and AI app builders can produce a working MVP in days. They shine for validating demand, internal tools and simple marketplaces. Check four things before committing: data export, code export, pricing at your expected user count, and how custom logic is added. Many successful products start no-code and rebuild once revenue justifies it.</p>"""),
        ("decide", "A five-question decision framework", f"""
<ol class="steps-list">
<li><strong>Which platforms at launch?</strong> One platform with deep features → native. Both platforms → cross-platform.</li>
<li><strong>What skills does your team have?</strong> JavaScript → React Native or Capacitor. Kotlin → native Android or KMP. New team → Flutter.</li>
<li><strong>How device-heavy is it?</strong> Bluetooth, AR, background work → native or KMP.</li>
<li><strong>How fast must you learn?</strong> Weeks → no-code or PWA. Months → cross-platform.</li>
<li><strong>How will people find it?</strong> Store search → store apps. Links and Google search → PWA first.</li>
</ol>
<p>Prefer a guided answer? Take the 6-question <a href="{R}tools/tech-stack-picker.html">Tech Stack Picker</a>.</p>
{"{CTA}"}"""),
    ],
    faq=[
        ("Is cross-platform slower than native?", "For typical business apps the difference is not noticeable to users. Performance gaps appear mainly in graphics-heavy, real-time or very device-intensive features."),
        ("Can I switch from no-code to custom code later?", "Yes, but it is usually a rebuild. Keep your data portable and treat the no-code version as a learning tool."),
        ("Do PWAs appear in app stores?", "PWAs install from the browser. They can be packaged for some stores with additional tooling, but their main strength is the web."),
    ],
)

# 4 ─────────────────────────────────────────────────────────────────────────────
guide(
    slug="flutter-vs-react-native",
    cat="Technology",
    title="Flutter vs React Native in 2026: An Honest, Practical Comparison",
    h1="Flutter vs React Native: an honest comparison",
    desc="Language, UI model, performance, tooling, talent pool and cost — a practical side-by-side to help you pick Flutter or React Native for your next app.",
    minutes=9,
    tools=[("tools/tech-stack-picker.html", "Tech Stack Picker")],
    keys=[
        "Both are production-proven and power apps used by millions.",
        "Flutter: Dart, its own rendering engine, highly consistent UI across platforms.",
        "React Native: JavaScript/TypeScript, native components, huge web talent pool, Expo tooling.",
        "Choose by team skills and product needs, not by benchmarks.",
    ],
    sections=[
        ("side-by-side", "Side by side", f"""
{table(["", "Flutter", "React Native"], [
    ["Language", "Dart", "JavaScript / TypeScript"],
    ["UI model", "Draws its own widgets with its rendering engine", "Renders platform-native components"],
    ["Platforms", "Android, iOS, web, Windows, macOS, Linux, embedded", "Android, iOS; web and desktop via community projects"],
    ["Tooling", "Hot reload, DevTools, DartPad", "Fast Refresh, Expo (builds, OTA updates, CI), large npm ecosystem"],
    ["Design consistency", "Pixel-identical across platforms by default", "Platform look-and-feel by default"],
    ["Talent pool", "Growing fast, especially in India", "Very large — any React web developer can contribute"],
    ["Code sharing with web", "Flutter web for app-like experiences", "Share logic and skills with React web apps"],
])}"""),
        ("choose-flutter", "Choose Flutter when…", f"""
<ul>
<li>You want a custom, branded UI that looks identical everywhere.</li>
<li>You plan to target mobile, desktop and embedded screens from one codebase.</li>
<li>You are assembling a new team and want one language from UI to logic.</li>
<li>Animation-rich interfaces matter to your brand.</li>
</ul>"""),
        ("choose-rn", "Choose React Native when…", f"""
<ul>
<li>Your team already writes React or TypeScript for the web.</li>
<li>You want native platform components and behaviours by default.</li>
<li>Over-the-air updates for JavaScript changes are valuable to you.</li>
<li>You want to share business logic and developers with a React web app.</li>
</ul>"""),
        ("cost", "Cost and hiring in India", f"""
<p>Rates for experienced Flutter and React Native developers in India are broadly similar. React Native benefits from India's very large JavaScript workforce — JavaScript remains the most-used language in Stack Overflow's 2025 developer survey — while Flutter has built a strong community through meetups and college programmes. For a medium-complexity app, expect comparable budgets; the bigger savings come from choosing either one instead of two native codebases.</p>"""),
        ("verdict", "The verdict", f"""
<p>Neither is "better" in general. If your team speaks JavaScript, React Native with Expo is the shortest path. If you are starting fresh or care most about a distinctive, consistent UI across many screens, Flutter is an excellent default. Prototype your riskiest screen in both for a few days if you are genuinely undecided — it is cheaper than a wrong bet.</p>
{"{CTA}"}"""),
    ],
    faq=[
        ("Which is faster, Flutter or React Native?", "Both are fast enough for most apps. Flutter controls every pixel; React Native's newer architecture reduced bridge overhead. Measure your specific screens rather than relying on generic benchmarks."),
        ("Is Dart hard to learn?", "Developers who know Java, Kotlin, C# or TypeScript usually become productive in Dart within a couple of weeks."),
        ("Can I use both in one company?", "Yes, but standardising on one reduces hiring, tooling and maintenance costs."),
    ],
)

# 5 ─────────────────────────────────────────────────────────────────────────────
guide(
    slug="publish-app-google-play",
    cat="Launch",
    title="How to Publish an App on Google Play: Step-by-Step (2026)",
    h1="How to publish an app on Google Play, step by step",
    desc="From creating a Play Console account to production release: testing tracks, store listing, data safety, content rating, target API level and common rejection reasons.",
    minutes=10,
    tools=[("tools/store-screenshot-checker.html", "Screenshot & Asset Checker"), ("tools/app-icon-generator.html", "App Icon Generator"), ("tools/aso-optimizer.html", "ASO Text Optimizer"), ("tools/privacy-policy-generator.html", "Privacy Policy Generator")],
    keys=[
        "Google Play charges a one-time US$25 registration fee.",
        "New personal developer accounts must complete a closed test with real testers before production access.",
        "Complete the Data safety form, content rating and target-audience sections honestly.",
        "Apps must target a recent Android API level to be published and updated.",
        "Upload an Android App Bundle (AAB), signed with Play App Signing.",
    ],
    sections=[
        ("account", "1. Create your developer account", f"""
<p>Sign up in Google Play Console, choose a <strong>personal</strong> or <strong>organisation</strong> account, pay the one-time US$25 fee and complete identity verification. Organisation accounts need a D-U-N-S number. Publish under your own company's account — never your developer's — so you keep control of the app.</p>"""),
        ("testing", "2. Run internal and closed testing", f"""
<p>Play offers internal, closed and open testing tracks. Newer personal accounts must run a <strong>closed test</strong> with a minimum number of opted-in testers for a continuous period (at the time of writing, 12 testers for 14 days) before applying for production access. Recruit testers early — friends, beta communities, or users from your waitlist — and collect real feedback, because Google reviews how the test was used.</p>"""),
        ("build", "3. Prepare your release build", f"""
<ul>
<li>Build an <strong>Android App Bundle (.aab)</strong>; Play generates optimised APKs per device.</li>
<li>Enrol in <strong>Play App Signing</strong> and keep your upload key safe.</li>
<li>Target the API level Google requires for new apps and updates (it advances every year, roughly within a year of each major Android release).</li>
<li>Remove debug logging, test endpoints and unused permissions.</li>
</ul>"""),
        ("listing", "4. Create the store listing", f"""
{table(["Asset", "Requirement"], [
    ["App name", "Up to 30 characters"],
    ["Short description", "Up to 80 characters"],
    ["Full description", "Up to 4,000 characters"],
    ["App icon", "512 × 512 px, 32-bit PNG"],
    ["Feature graphic", "1024 × 500 px"],
    ["Phone screenshots", "2–8; each side 320–3,840 px; longest side no more than twice the shortest"],
])}
<p>Check your images with the <a href="{R}tools/store-screenshot-checker.html">Screenshot & Asset Checker</a>, generate icons with the <a href="{R}tools/app-icon-generator.html">Icon Generator</a>, and write copy within limits using the <a href="{R}tools/aso-optimizer.html">ASO Optimizer</a>.</p>"""),
        ("policy", "5. Complete policy declarations", f"""
<ul>
<li><strong>Privacy policy URL</strong> — required for most apps; our <a href="{R}tools/privacy-policy-generator.html">generator</a> gives you a starting draft.</li>
<li><strong>Data safety form</strong> — declare what data you collect and share, including by SDKs.</li>
<li><strong>Content rating</strong> questionnaire (IARC).</li>
<li><strong>Target audience and content</strong> — extra rules apply if children are in your audience.</li>
<li><strong>Ads declaration</strong>, app access instructions (test login for reviewers) and, if accounts exist, an <strong>account deletion</strong> path.</li>
</ul>"""),
        ("release", "6. Release to production", f"""
<p>Create a production release, upload your bundle, write release notes, choose countries and roll out — ideally as a <strong>staged rollout</strong> (for example 10% → 50% → 100%) while you watch crash and ANR rates in Android vitals. Reviews often complete within days but can take longer for new accounts.</p>"""),
        ("rejections", "Common reasons apps are rejected", f"""
<ul>
<li>Data safety answers that don't match the app's actual behaviour or SDKs.</li>
<li>Missing or broken privacy policy link.</li>
<li>Sensitive permissions (SMS, call log, location in background) without an approved core use.</li>
<li>Impersonation, misleading claims or keyword stuffing in the listing.</li>
<li>Reviewers unable to log in because no test account was provided.</li>
</ul>
{"{CTA}"}"""),
    ],
    faq=[
        ("How long does Google Play review take?", "Often a few days, but new accounts and apps with sensitive permissions can take longer. Plan launch dates with a buffer."),
        ("Can my developer publish the app for me?", "They can help, but the app should live in your own Play Console account so you retain ownership."),
        ("Do I need a company to publish?", "No. Individuals can publish with a personal account, subject to verification and testing requirements."),
    ],
)

# 6 ─────────────────────────────────────────────────────────────────────────────
guide(
    slug="publish-app-app-store",
    cat="Launch",
    title="How to Publish an App on the Apple App Store: Step-by-Step (2026)",
    h1="How to publish an app on the App Store, step by step",
    desc="Apple Developer Program enrolment, certificates, App Store Connect, TestFlight, App Privacy details, review guidelines and how to avoid the most common rejections.",
    minutes=10,
    tools=[("tools/store-screenshot-checker.html", "Screenshot & Asset Checker"), ("tools/app-icon-generator.html", "App Icon Generator"), ("tools/aso-optimizer.html", "ASO Text Optimizer")],
    keys=[
        "The Apple Developer Program costs US$99 per year (fee waivers exist for eligible non-profits, education and government).",
        "Build with a current Xcode and SDK; Apple raises the minimum regularly.",
        "Use TestFlight for beta testing before submission.",
        "Fill in App Privacy details accurately, including third-party SDKs.",
        "Provide a demo account and clear review notes to avoid avoidable rejections.",
    ],
    sections=[
        ("enrol", "1. Enrol in the Apple Developer Program", f"""
<p>Enrol as an individual or organisation (organisations need a D-U-N-S number). Membership is US$99 a year and gives access to App Store Connect, TestFlight, beta OS releases and capabilities such as push notifications and Sign in with Apple. Keep the account in your company's name.</p>"""),
        ("setup", "2. Set up identifiers, signing and capabilities", f"""
<p>Create an App ID (bundle identifier), enable capabilities your app uses, and let Xcode manage signing automatically unless you have a reason not to. Create the app record in App Store Connect with its name, primary language, bundle ID and SKU.</p>"""),
        ("testflight", "3. Beta test with TestFlight", f"""
<p>Archive and upload a build from Xcode, then invite internal testers instantly or external testers after a short beta review. TestFlight builds expire after 90 days. Use the feedback and crash reports to fix issues before you submit for public release.</p>"""),
        ("metadata", "4. Prepare metadata and assets", f"""
{table(["Field", "Limit"], [
    ["App name", "30 characters"],
    ["Subtitle", "30 characters"],
    ["Keywords", "100 characters, comma-separated"],
    ["Promotional text", "170 characters (editable without a new build)"],
    ["Description", "4,000 characters"],
    ["Screenshots", "Required for the largest iPhone size; iPad sizes if you support iPad"],
])}
<p>Use the <a href="{R}tools/aso-optimizer.html">ASO Optimizer</a> to fit your copy and avoid wasted keyword characters, and the <a href="{R}tools/store-screenshot-checker.html">Screenshot Checker</a> to validate image sizes.</p>"""),
        ("privacy", "5. App Privacy and compliance", f"""
<ul>
<li>Complete the <strong>App Privacy</strong> questionnaire covering every data type collected by you and your SDKs.</li>
<li>Add a privacy policy URL.</li>
<li>Request tracking permission through App Tracking Transparency if you track users across apps or websites.</li>
<li>If users can create accounts, they must be able to <strong>delete their account</strong> from within the app.</li>
<li>If you offer third-party sign-in, review Apple's current rules on offering an equivalent privacy-focused login option.</li>
</ul>"""),
        ("review", "6. Submit for review", f"""
<p>Select the build, answer export-compliance questions, add a demo account and review notes explaining any non-obvious features, then submit. Many apps are reviewed within a day or two. If rejected, read the cited guideline carefully, reply in Resolution Center, fix and resubmit.</p>"""),
        ("rejections", "Most common rejection causes", f"""
<ul>
<li><strong>Crashes and bugs</strong> found during review.</li>
<li><strong>Incomplete information</strong> — no demo login, placeholder content, broken links.</li>
<li><strong>Minimum functionality</strong> — apps that are just a website wrapper with little native value.</li>
<li><strong>Payments</strong> — selling digital goods without the required in-app purchase mechanism where rules apply.</li>
<li><strong>Privacy mismatch</strong> — data collection not reflected in App Privacy details.</li>
</ul>
{"{CTA}"}"""),
    ],
    faq=[
        ("Do I need a Mac to publish an iOS app?", "Building and uploading native iOS apps requires Xcode on macOS, although cloud build services can do this for cross-platform projects."),
        ("How long does App Store review take?", "Many reviews complete within 24–48 hours, but complex apps or first submissions can take longer."),
        ("Can I update store text without a new build?", "Promotional text can be changed at any time; most other metadata changes ship with a new version."),
    ],
)

# 7 ─────────────────────────────────────────────────────────────────────────────
guide(
    slug="app-monetization",
    cat="Growth",
    title="App Monetization Models Explained: Ads, Subscriptions, IAP & More",
    h1="App monetization: which model fits your app?",
    desc="Compare ads, subscriptions, in-app purchases, freemium, paid apps, commissions and sponsorships — with benchmarks, store fees and how to combine models.",
    minutes=10,
    tools=[("tools/app-revenue-estimator.html", "App Revenue Estimator")],
    keys=[
        "Pick the model that matches how users get value: daily habit → subscriptions; content volume → ads; one-off upgrades → IAP.",
        "Store commissions are typically 15–30% of digital sales; physical goods and services use your own payment gateway.",
        "Hard paywalls convert more trial users than freemium in many categories, but reduce top-of-funnel growth.",
        "Hybrid models (ads for free users + subscription to remove them) are common and effective.",
    ],
    sections=[
        ("models", "The main models", f"""
{table(["Model", "How it earns", "Works best for", "Watch-outs"], [
    ["Advertising", "Impressions and clicks (banner, interstitial, rewarded, native)", "High-frequency free apps, games, utilities", "Needs scale; poor placement hurts retention"],
    ["Subscriptions", "Recurring weekly/monthly/annual fees", "Ongoing value: fitness, learning, productivity, content", "Churn management, store rules"],
    ["In-app purchases", "One-off unlocks, consumables, credits", "Games, creative tools, pay-per-use AI", "Balancing free vs paid value"],
    ["Paid upfront", "Price to download", "Niche professional tools", "Low conversion in most markets"],
    ["Commission / marketplace", "Percentage of transactions", "Marketplaces, booking, delivery", "Two-sided growth problem"],
    ["Sponsorship & B2B", "Brand partnerships, white-label licences", "Communities, niche audiences", "Sales effort"],
])}"""),
        ("benchmarks", "What the data says", f"""
<p>RevenueCat's <em>State of Subscription Apps 2026</em> report, drawn from over 115,000 apps, found hard paywalls converting around 10.7% of downloads to paid by day 35 versus about 2.1% for freemium designs, and that AI apps earn more per payer but churn faster. Benchmarks vary widely by category and country, so treat them as a starting hypothesis and run your own experiments.</p>
<p>For ads, revenue is driven by <strong>eCPM</strong> (earnings per thousand impressions), which varies by ad format and country — rewarded video in high-income markets earns many times what a banner in a price-sensitive market earns. Model your own mix with the <a href="{R}tools/app-revenue-estimator.html">App Revenue Estimator</a>.</p>"""),
        ("fees", "Store fees in brief", f"""
<ul>
<li><strong>Apple:</strong> 30% standard commission on digital goods; 15% for developers in the App Store Small Business Program and for subscriptions after the first year.</li>
<li><strong>Google Play:</strong> 15% on the first US$1 million of earnings each year and on subscriptions; 30% above that threshold for other digital goods.</li>
<li>Rules differ by region and change with regulation — always check the current terms for your market.</li>
<li>Physical goods and real-world services (food, rides, products) are paid through your own gateway (for example UPI, cards or wallets via a payment provider).</li>
</ul>"""),
        ("choose", "Choosing your model", f"""
<ol class="steps-list">
<li><strong>Map the value moment.</strong> When does a user first get value, and how often do they return?</li>
<li><strong>Estimate willingness to pay.</strong> Interview ten target users; ask what they pay for today.</li>
<li><strong>Prototype the paywall early.</strong> Test price points and trial lengths before you build every feature.</li>
<li><strong>Instrument everything.</strong> Track trial starts, conversions, churn and ad engagement from day one.</li>
<li><strong>Layer models carefully.</strong> Ads plus an ad-free subscription is a proven hybrid; avoid stacking so many that the experience suffers.</li>
</ol>
{"{CTA}"}"""),
    ],
    faq=[
        ("How much do apps earn from ads?", "It depends on daily active users, impressions per session, ad formats and audience geography. A modest app with tens of thousands of daily users can earn meaningful revenue; small apps rarely do from ads alone."),
        ("Weekly or annual subscriptions?", "Annual plans improve retention and cash flow; weekly plans can convert impulse buyers but often churn faster. Test both against your audience."),
        ("Can I take payments outside the app store?", "For physical goods and services, yes. For digital goods, store rules apply and vary by region; check current policies before launch."),
    ],
)

# 8 ─────────────────────────────────────────────────────────────────────────────
guide(
    slug="mvp-guide",
    cat="Product",
    title="How to Build an MVP App in 8–12 Weeks: The Founder's Playbook",
    h1="How to build an MVP app in 8–12 weeks",
    desc="Scope, prioritise, design, build and launch a minimum viable product — with a week-by-week plan, prioritisation method, success metrics and budget tips.",
    minutes=9,
    tools=[("tools/app-cost-calculator.html", "App Cost Calculator"), ("tools/launch-checklist.html", "App Launch Checklist")],
    keys=[
        "An MVP tests your riskiest assumption with the least build effort.",
        "Write one success metric before building anything.",
        "Use MoSCoW to cut scope: Must, Should, Could, Won't (yet).",
        "Launch to a small, real audience and measure retention, not downloads.",
    ],
    sections=[
        ("what", "What an MVP is — and isn't", f"""
<p>An MVP is the smallest product that lets real users get real value so you can learn whether to invest further. It is not a buggy version of your full vision, nor a clickable mock-up. It should be small in scope but good in quality: one core job, done well.</p>"""),
        ("prioritise", "Prioritise with MoSCoW", f"""
{table(["Bucket", "Rule", "Example (tiffin delivery app)"], [
    ["Must", "Without it the core job fails", "Browse menu, order, pay via UPI, track status"],
    ["Should", "Important, but a workaround exists", "Saved addresses, reorder"],
    ["Could", "Nice to have", "Ratings, referral codes"],
    ["Won't (yet)", "Explicitly postponed", "Loyalty programme, chat with kitchen"],
])}"""),
        ("plan", "A week-by-week plan", f"""
<ol class="steps-list">
<li><strong>Weeks 1–2: Discovery.</strong> User interviews, core flow, feature list, success metric, technical approach.</li>
<li><strong>Weeks 2–3: Design.</strong> Wireframes, a clickable prototype tested with five users, visual design for key screens.</li>
<li><strong>Weeks 3–9: Build.</strong> Two-week sprints with demos; backend first, then core screens; analytics in sprint one.</li>
<li><strong>Weeks 9–10: Test.</strong> Device testing, fixing, closed beta with 20–100 users.</li>
<li><strong>Weeks 10–12: Launch.</strong> Store submission, listing, onboarding, feedback loop. Use our <a href="{R}tools/launch-checklist.html">launch checklist</a>.</li>
</ol>"""),
        ("metrics", "Metrics that matter", f"""
<ul>
<li><strong>Activation:</strong> share of new users who complete the core action.</li>
<li><strong>Retention:</strong> day-1, day-7 and day-30 return rates.</li>
<li><strong>Willingness to pay:</strong> conversions, pre-orders or letters of intent.</li>
<li><strong>Qualitative signal:</strong> would users be very disappointed if the app disappeared?</li>
</ul>"""),
        ("budget", "Budgeting your MVP", f"""
<p>In India, a focused MVP for one platform or a cross-platform app commonly lands between ₹3 and ₹12 lakh depending on features and team. No-code tools can validate demand for less. Price your own scope in the <a href="{R}tools/app-cost-calculator.html">App Cost Calculator</a>.</p>
{"{CTA}"}"""),
    ],
    faq=[
        ("Should my MVP be on both iOS and Android?", "Only if your audience is split and cross-platform is affordable. Otherwise launch on the platform your target users actually use."),
        ("Is a landing page enough to validate?", "A landing page with sign-ups is a strong first signal; the MVP then tests whether people keep using the product."),
        ("When do I stop iterating and scale?", "When retention curves flatten above zero and acquisition costs make sense against lifetime value."),
    ],
)

# 9 ─────────────────────────────────────────────────────────────────────────────
guide(
    slug="progressive-web-apps",
    cat="Technology",
    title="Progressive Web Apps (PWA): The Complete Practical Guide",
    h1="Progressive web apps: the practical guide",
    desc="What makes a PWA installable, how service workers enable offline use, what PWAs can and cannot do on Android and iOS, and when a PWA beats a store app.",
    minutes=8,
    tools=[("tools/app-icon-generator.html", "App Icon Generator"), ("tools/tech-stack-picker.html", "Tech Stack Picker")],
    keys=[
        "A PWA is a website with a web app manifest, a service worker and HTTPS.",
        "PWAs install from the browser, load fast and can work offline.",
        "No store review and instant updates — ideal for content, commerce and internal tools.",
        "Some device APIs and iOS behaviours remain limited; test must-have features first.",
    ],
    sections=[
        ("ingredients", "The three ingredients", f"""
<ol>
<li><strong>HTTPS</strong> — required for service workers and installation.</li>
<li><strong>Web app manifest</strong> — name, icons (192 and 512 px, plus a maskable icon), start URL, display mode and colours. Generate the icon set with our <a href="{R}tools/app-icon-generator.html">Icon Generator</a>.</li>
<li><strong>Service worker</strong> — a script that intercepts network requests to cache assets and data for speed and offline use.</li>
</ol>"""),
        ("caching", "Caching strategies", f"""
{table(["Strategy", "How it works", "Use for"], [
    ["Cache first", "Serve from cache, fall back to network", "Fonts, icons, app shell"],
    ["Network first", "Try network, fall back to cache", "News, prices, account data"],
    ["Stale-while-revalidate", "Serve cache instantly, update in background", "Feeds, catalogues"],
    ["Network only", "Never cache", "Payments, authentication"],
])}"""),
        ("capabilities", "What PWAs can do", f"""
<p>Installation to the home screen, offline pages, push notifications on supported platforms, background sync, camera and microphone access, geolocation, file handling, share targets, badges and more. Capabilities differ by browser and operating system, and iOS historically trails Android — confirm the features you need on real devices.</p>"""),
        ("when", "When to choose a PWA", f"""
<ul>
<li>Your users arrive from search, social or links rather than store browsing.</li>
<li>You update content or pricing frequently.</li>
<li>Low-end devices and limited storage are common in your audience — PWAs are lightweight.</li>
<li>You need one codebase for desktop and mobile.</li>
</ul>
<p>Many teams launch a PWA first, then wrap it with Capacitor or build native apps once demand is proven.</p>
{"{CTA}"}"""),
    ],
    faq=[
        ("Can a PWA be listed on Google Play?", "Yes, PWAs can be packaged for Google Play using Trusted Web Activity tooling. Other stores have different rules."),
        ("Do PWAs work offline?", "Yes, if the service worker caches the pages and data needed. Design the offline experience deliberately."),
        ("Are PWAs good for SEO?", "Yes — they are websites, so their pages can be indexed like any other site when rendered properly."),
    ],
)

# 10 ────────────────────────────────────────────────────────────────────────────
guide(
    slug="app-security-checklist",
    cat="Quality & security",
    title="Mobile App Security Checklist: 30 Controls Before You Launch",
    h1="Mobile app security checklist: 30 controls before launch",
    desc="A practical security checklist for Android and iOS apps based on OWASP MASVS categories — storage, crypto, authentication, network, platform, code quality and privacy.",
    minutes=9,
    tools=[("tools/launch-checklist.html", "App Launch Checklist"), ("tools/privacy-policy-generator.html", "Privacy Policy Generator")],
    keys=[
        "Use the OWASP Mobile Application Security Verification Standard (MASVS) as your framework.",
        "Never store secrets or tokens in plain text on the device.",
        "Enforce TLS everywhere; validate everything on the server.",
        "Collect only the data you need and be able to delete it.",
    ],
    sections=[
        ("storage", "Storage (MASVS-STORAGE)", f"""
<ol>
<li>Store tokens and secrets in the Android Keystore / iOS Keychain only.</li>
<li>Never log personal data, tokens or full API responses.</li>
<li>Exclude sensitive files from backups where appropriate.</li>
<li>Clear sensitive data on logout.</li>
<li>Avoid writing personal data to shared or external storage.</li>
</ol>"""),
        ("crypto", "Cryptography (MASVS-CRYPTO)", f"""
<ol start="6">
<li>Use platform cryptography APIs; never invent algorithms.</li>
<li>No hard-coded keys in the app binary.</li>
<li>Use strong, current algorithms and secure random generators.</li>
</ol>"""),
        ("auth", "Authentication (MASVS-AUTH)", f"""
<ol start="9">
<li>Authenticate and authorise every request on the server.</li>
<li>Short-lived access tokens with refresh-token rotation.</li>
<li>Rate-limit OTP and login endpoints.</li>
<li>Offer biometric unlock as a convenience layer, not the only control.</li>
<li>Provide in-app account deletion where accounts exist.</li>
</ol>"""),
        ("network", "Network (MASVS-NETWORK)", f"""
<ol start="14">
<li>HTTPS/TLS for all traffic; disable cleartext.</li>
<li>Consider certificate pinning for high-risk apps, with a rotation plan.</li>
<li>Validate and sanitise all input server-side.</li>
<li>Never trust client-side checks for prices, roles or limits.</li>
</ol>"""),
        ("platform", "Platform interaction (MASVS-PLATFORM)", f"""
<ol start="18">
<li>Request the minimum permissions, at the moment of use, with clear explanations.</li>
<li>Protect exported components, intents and deep links from abuse.</li>
<li>Configure WebViews carefully — disable JavaScript bridges you do not need.</li>
<li>Mask sensitive screens in the app switcher where appropriate.</li>
</ol>"""),
        ("code", "Code quality and resilience (MASVS-CODE / RESILIENCE)", f"""
<ol start="22">
<li>Keep dependencies updated; scan for known vulnerabilities.</li>
<li>Enable code shrinking/obfuscation for release builds.</li>
<li>Strip debug features, test endpoints and verbose logs.</li>
<li>Use Play Integrity / App Attest for high-value actions.</li>
<li>Fail safely: no stack traces or secrets in error messages.</li>
</ol>"""),
        ("privacy", "Privacy (MASVS-PRIVACY)", f"""
<ol start="27">
<li>Minimise data collection; document why each field exists.</li>
<li>Match store privacy declarations to actual behaviour, including SDKs.</li>
<li>Honour consent choices for analytics and advertising.</li>
<li>Comply with applicable laws, including India's Digital Personal Data Protection Act, 2023, and GDPR for EU users.</li>
</ol>
{"{CTA}"}"""),
    ],
    faq=[
        ("Do small apps need security testing?", "Yes. Small apps are common targets because they are often unprotected. A basic review against this checklist catches most high-risk issues."),
        ("What is OWASP MASVS?", "The Mobile Application Security Verification Standard is an open industry standard defining security requirements for mobile apps, with a companion testing guide (MASTG)."),
    ],
)

# 11 ────────────────────────────────────────────────────────────────────────────
guide(
    slug="app-store-optimization",
    cat="Growth",
    title="App Store Optimization (ASO): The Complete Guide for 2026",
    h1="App store optimization: the complete guide",
    desc="How app store search works on Google Play and the App Store, where keywords go, how to write titles and descriptions, design screenshots, and measure conversion.",
    minutes=9,
    tools=[("tools/aso-optimizer.html", "ASO Text Optimizer"), ("tools/app-name-generator.html", "App Name Generator"), ("tools/store-screenshot-checker.html", "Screenshot & Asset Checker")],
    keys=[
        "ASO = being found (visibility) + being chosen (conversion).",
        "App Store indexes name, subtitle and a hidden 100-character keyword field; Google Play indexes the title and descriptions.",
        "Screenshots and the first lines of text decide most installs.",
        "Ratings, retention and update cadence influence ranking on both stores.",
    ],
    sections=[
        ("how", "How store search ranks apps", f"""
<p>Both stores weigh <strong>text relevance</strong> (do your words match the search?), <strong>performance</strong> (installs, conversion rate, retention, ratings) and <strong>quality</strong> (crashes, policy compliance). Text gets you considered; behaviour keeps you ranked.</p>"""),
        ("fields", "Where keywords go", f"""
{table(["Field", "App Store", "Google Play"], [
    ["Name / title", "30 chars — highest weight", "30 chars — highest weight"],
    ["Subtitle / short description", "30 chars — indexed", "80 chars — indexed"],
    ["Keyword field", "100 chars, hidden, comma-separated", "None"],
    ["Description", "4,000 chars — not used for search ranking", "4,000 chars — indexed; write naturally"],
    ["Promotional text", "170 chars — not indexed, editable anytime", "—"],
])}
<p>Paste your drafts into the <a href="{R}tools/aso-optimizer.html">ASO Text Optimizer</a> to check limits, duplicate keywords and density.</p>"""),
        ("research", "Keyword research in five steps", f"""
<ol class="steps-list">
<li>List the jobs users hire your app for, in their words (and languages — Hindi and Hinglish queries are large in India).</li>
<li>Type seeds into store search and note autocomplete suggestions.</li>
<li>Study top-ranking apps' titles and subtitles for patterns.</li>
<li>Prioritise terms with clear intent and achievable competition.</li>
<li>Assign one primary phrase to the title and supporting terms elsewhere; review monthly.</li>
</ol>"""),
        ("creative", "Screenshots, icon and video", f"""
<ul>
<li>The first two or three screenshots appear in search results — lead with your strongest benefit, not a login screen.</li>
<li>Use short captions (3–6 words) with large type that reads on small phones.</li>
<li>Localise screenshots for key languages and markets.</li>
<li>Test icon variants; simple, high-contrast shapes perform best at small sizes.</li>
</ul>"""),
        ("measure", "Measure and iterate", f"""
<p>Track impressions, product-page views, conversion rate and installs by source in App Store Connect and Play Console. Use store listing experiments to A/B test icons, screenshots and short descriptions. Change one variable at a time and give tests enough traffic to be meaningful.</p>
{"{CTA}"}"""),
    ],
    faq=[
        ("How long does ASO take to work?", "Text changes can influence ranking within days to weeks; behavioural signals like retention build over months."),
        ("Should I use competitor names as keywords?", "No. Using other brands' trademarks in metadata can lead to rejection or removal."),
        ("Do ratings affect ranking?", "Yes. Ratings influence both conversion and ranking. Prompt for reviews after positive moments using the official in-app review APIs."),
    ],
)

# 12 ────────────────────────────────────────────────────────────────────────────
guide(
    slug="validate-app-idea",
    cat="Product",
    title="How to Validate an App Idea Before You Spend on Development",
    h1="How to validate an app idea before you build",
    desc="Seven practical validation methods — from problem interviews to pre-sales — with scripts, success thresholds and a scorecard to decide whether to build.",
    minutes=8,
    tools=[("tools/app-name-generator.html", "App Name Generator"), ("tools/app-revenue-estimator.html", "App Revenue Estimator")],
    keys=[
        "Validate the problem before the solution.",
        "Commitment beats compliments: sign-ups, deposits and time are real signals.",
        "Nearly 2.9 million apps on the App Store and 2.7 million on Google Play (42matters, November 2026) — differentiation matters.",
        "Set pass/fail thresholds before you run each test.",
    ],
    sections=[
        ("why", "Why validation comes first", f"""
<p>The most expensive app is one nobody needs. With millions of apps already competing for attention — 42matters counted roughly 2.9 million on the App Store and 2.7 million on Google Play in late November 2026 — a few weeks of validation can save lakhs of rupees and months of effort.</p>"""),
        ("methods", "Seven validation methods", f"""
<ol class="steps-list">
<li><strong>Problem interviews.</strong> Talk to 10–15 target users about the last time they faced the problem. Ask what they did and what it cost them. Don't pitch.</li>
<li><strong>Search demand.</strong> Check whether people search for the problem and existing solutions on Google, YouTube and app stores.</li>
<li><strong>Competitor review mining.</strong> Read 1–3 star reviews of similar apps — they are a free list of unmet needs.</li>
<li><strong>Landing page test.</strong> Describe the benefit, add a waitlist form, drive a small amount of targeted traffic, and measure sign-up rate.</li>
<li><strong>Concierge MVP.</strong> Deliver the service manually (WhatsApp, spreadsheets) to a handful of users before automating it.</li>
<li><strong>Clickable prototype.</strong> Test a Figma prototype with five users; watch where they hesitate.</li>
<li><strong>Pre-sales.</strong> Ask for a deposit, a paid pilot or a letter of intent — the strongest signal there is.</li>
</ol>"""),
        ("scorecard", "Validation scorecard", f"""
{table(["Signal", "Weak", "Strong"], [
    ["Problem frequency", "Occasional annoyance", "Weekly or daily pain"],
    ["Current workaround", "None — they don't bother", "Paying or spending hours today"],
    ["Landing page sign-up", "Under 5% of targeted visitors", "Over 15% of targeted visitors"],
    ["Prototype test", "Users confused or indifferent", "Users ask when they can have it"],
    ["Pre-sales", "Compliments only", "Deposits or signed pilots"],
])}
<p>Model whether the economics work with the <a href="{R}tools/app-revenue-estimator.html">Revenue Estimator</a>, and find a memorable name with the <a href="{R}tools/app-name-generator.html">Name Generator</a>.</p>
{"{CTA}"}"""),
    ],
    faq=[
        ("How many interviews are enough?", "Patterns usually emerge after 8–12 interviews with the same type of user. If answers keep surprising you, keep going."),
        ("Can I validate without any budget?", "Yes — interviews, review mining, search research and concierge tests cost time, not money."),
        ("Should I keep my idea secret?", "Execution matters far more than secrecy. Talking to users early is almost always worth the small risk."),
    ],
)
