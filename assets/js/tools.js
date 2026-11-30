/* AppDev.in tools: cost calculator, quick estimator, stack picker, icon generator, screenshot checker,
   privacy policy generator, ASO optimizer, revenue estimator, name generator, freelancer rate calculator, checklist helpers.
   Everything runs in the browser; nothing you type here leaves your device. */
(function () {
  "use strict";
  var ROOT = (window.APPDEV && window.APPDEV.root) || document.documentElement.getAttribute("data-root") || "";
  var store = (window.APPDEV && window.APPDEV.store) || { get: function (k, d) { return d; }, set: function () {} };
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function num(el, d) { var v = parseFloat(el && el.value); return isNaN(v) ? (d || 0) : v; }
  function usd(n) { return "$" + Math.round(n).toLocaleString("en-US"); }
  function inr(n) {
    n = Math.round(n);
    if (n >= 1e7) return "₹" + (n / 1e7).toFixed(2).replace(/\.?0+$/, "") + " crore";
    if (n >= 1e5) return "₹" + (n / 1e5).toFixed(1).replace(/\.0$/, "") + " lakh";
    return "₹" + n.toLocaleString("en-IN");
  }
  function seg(root, name) { var b = root.querySelector('[data-seg="' + name + '"] [aria-pressed="true"]'); return b ? b.getAttribute("data-v") : null; }
  $$("[data-seg]").forEach(function (g) {
    g.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      $$("button", g).forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      g.dispatchEvent(new Event("change", { bubbles: true }));
    });
  });
  function download(name, blob) {
    var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 800);
  }
  function bars(el, rows) {
    var max = Math.max.apply(null, rows.map(function (r) { return r[1]; }).concat([1]));
    el.innerHTML = rows.map(function (r) { return '<div class="bar"><span>' + esc(r[0]) + '</span><i class="' + (r[3] || "") + '" style="width:' + (r[1] / max * 100) + '%"></i><em>' + esc(r[2]) + "</em></div>"; }).join("");
  }

  /* ---------- App cost model (shared) ---------- */
  var COST = {
    platform: { android: [1, "Android"], ios: [1, "iOS"], both: [1.8, "iOS + Android (native)"], cross: [1.25, "Cross-platform (Flutter / React Native)"], pwa: [0.8, "Web app / PWA"] },
    base: { simple: 160, medium: 360, complex: 750 },
    design: { template: 0.9, custom: 1.12, premium: 1.32 },
    rate: { "in-free": [14, "India · freelancer"], "in-agency": [22, "India · agency"], "ee": [45, "Eastern Europe"], "uk": [85, "UK / Western Europe"], "us": [120, "USA / Canada"] }
  };
  var FEATURES = [
    ["login", "Email / phone sign-up & login", 30], ["social", "Google / Apple sign-in", 18], ["profile", "User profiles & settings", 22],
    ["push", "Push notifications", 24], ["chat", "In-app chat / messaging", 90], ["pay", "Payments (UPI, cards, wallets)", 60],
    ["subs", "Subscriptions / in-app purchases", 50], ["maps", "Maps & live location", 50], ["search", "Search & filters", 30],
    ["admin", "Admin panel / CMS", 100], ["analytics", "Analytics dashboard", 45], ["offline", "Offline mode & sync", 60],
    ["media", "Camera, photo & file upload", 36], ["video", "Video streaming / calls", 95], ["booking", "Booking & calendar", 65],
    ["reviews", "Ratings & reviews", 22], ["i18n", "Multi-language (incl. Indian languages)", 30], ["ai", "AI assistant / LLM features", 90],
    ["ar", "AR / 3D", 150], ["wear", "Smartwatch / wearable", 100], ["iot", "Bluetooth / IoT devices", 110],
    ["shop", "Product catalogue, cart & checkout", 90], ["feed", "Social feed, likes & comments", 75], ["referral", "Referral & invite codes", 18]
  ];
  function estimate(o) {
    var feat = (o.features || []).reduce(function (s, k) { var f = FEATURES.filter(function (x) { return x[0] === k; })[0]; return s + (f ? f[2] : 0); }, 0);
    var hours = (COST.base[o.complexity] + feat) * COST.platform[o.platform][0] * COST.design[o.design];
    hours *= 1.2; // project management + QA + release
    var rate = COST.rate[o.region][0];
    var lo = hours * 0.85 * rate, hi = hours * 1.2 * rate;
    var team = hours < 500 ? 2 : hours < 1000 ? 3 : hours < 1800 ? 4 : 6;
    var weeks = Math.ceil(hours / (team * 32));
    return { hours: hours, lo: lo, hi: hi, rate: rate, team: team, weeks: weeks, feat: feat };
  }
  function budgetBand(inrMid) {
    if (inrMid < 2e5) return "under-2L"; if (inrMid < 5e5) return "2-5L"; if (inrMid < 15e5) return "5-15L"; if (inrMid < 40e5) return "15-40L"; return "40L-plus";
  }
  var PLAT_TO_FORM = { android: "android", ios: "ios", both: "android,ios", cross: "cross-platform", pwa: "web-app" };

  /* Full calculator */
  var cost = $('[data-tool="cost"]');
  if (cost) {
    var fl = $("#feat-list", cost);
    fl.innerHTML = FEATURES.map(function (f) { return '<label class="check"><input type="checkbox" value="' + f[0] + '"' + (["login", "profile", "push"].indexOf(f[0]) > -1 ? " checked" : "") + "> <span>" + esc(f[1]) + "</span></label>"; }).join("");
    var fx = $("#fx", cost);
    function runCost() {
      var o = { platform: seg(cost, "platform"), complexity: seg(cost, "complexity"), design: seg(cost, "design"), region: $("#region", cost).value,
        features: $$("#feat-list input:checked", cost).map(function (i) { return i.value; }) };
      var r = estimate(o), rate = num(fx, 88), cur = seg(cost, "cur");
      var fmt = cur === "inr" ? function (n) { return inr(n * rate); } : usd;
      $("#c-range", cost).textContent = fmt(r.lo) + " – " + fmt(r.hi);
      $("#c-hours", cost).textContent = Math.round(r.hours * 0.85).toLocaleString() + "–" + Math.round(r.hours * 1.2).toLocaleString() + " h";
      $("#c-weeks", cost).textContent = r.weeks + "–" + Math.ceil(r.weeks * 1.3) + " weeks";
      $("#c-team", cost).textContent = r.team + " people";
      $("#c-rate", cost).textContent = cur === "inr" ? "₹" + Math.round(r.rate * rate).toLocaleString("en-IN") + "/h" : "$" + r.rate + "/h";
      $("#c-maint", cost).textContent = fmt((r.lo + r.hi) / 2 * 0.15) + " – " + fmt((r.lo + r.hi) / 2 * 0.25) + " / yr";
      var mid = (r.lo + r.hi) / 2, base = COST.base[o.complexity] * COST.platform[o.platform][0] * COST.design[o.design] * 1.2;
      var featH = r.hours - base;
      bars($("#c-bars", cost), [["Discovery & UX", base * 0.18, Math.round(base * 0.18) + " h", "v"], ["Core build", base * 0.52, Math.round(base * 0.52) + " h", ""],
        ["Features", featH, Math.round(featH) + " h", "b"], ["QA & release", base * 0.3, Math.round(base * 0.3) + " h", "g"]]);
      var q = "get-quote.html?platforms=" + encodeURIComponent(PLAT_TO_FORM[o.platform]) + "&budget=" + budgetBand(mid * rate) +
        "&estimate=" + encodeURIComponent(usd(r.lo) + "–" + usd(r.hi) + " (" + Math.round(r.hours) + " h, " + o.complexity + ", " + COST.rate[o.region][1] + ")") + "&from=cost-calculator";
      $("#c-cta", cost).href = ROOT + q;
      store.set("last_estimate", { lo: r.lo, hi: r.hi, at: Date.now() });
    }
    cost.addEventListener("change", runCost); cost.addEventListener("input", runCost); runCost();
  }

  /* Quick estimator (home) */
  var quick = $('[data-tool="quick"]');
  if (quick) {
    function runQuick() {
      var p = $("#q-platform", quick).value, c = $("#q-complexity", quick).value, rg = $("#q-region", quick).value;
      var r = estimate({ platform: p, complexity: c, design: "custom", region: rg, features: c === "simple" ? ["login", "push"] : c === "medium" ? ["login", "profile", "push", "pay", "search", "admin"] : ["login", "social", "profile", "push", "pay", "chat", "maps", "admin", "analytics", "search"] });
      $("#q-out", quick).textContent = inr(r.lo * 88) + " – " + inr(r.hi * 88);
      $("#q-usd", quick).textContent = "≈ " + usd(r.lo) + " – " + usd(r.hi) + " · " + r.weeks + "–" + Math.ceil(r.weeks * 1.3) + " weeks · team of " + r.team;
      $("#q-cta", quick).href = ROOT + "get-quote.html?platforms=" + encodeURIComponent(PLAT_TO_FORM[p]) + "&budget=" + budgetBand((r.lo + r.hi) / 2 * 88) + "&from=home-estimator";
    }
    quick.addEventListener("change", runQuick); runQuick();
  }

  /* ---------- Tech stack picker ---------- */
  var stack = $('[data-tool="stack"]');
  if (stack) {
    var STACKS = {
      native: ["Native (Swift/SwiftUI + Kotlin/Jetpack Compose)", "Best performance, newest OS features and deep device access; two codebases to maintain.", "guides/native-vs-cross-platform.html"],
      flutter: ["Flutter", "One Dart codebase for Android, iOS, web and desktop with pixel-consistent UI and fast iteration.", "guides/flutter-vs-react-native.html"],
      rn: ["React Native + Expo", "JavaScript/TypeScript and React skills reused across platforms with native UI components and over-the-air updates.", "guides/flutter-vs-react-native.html"],
      kmp: ["Kotlin Multiplatform", "Share business logic in Kotlin while keeping fully native UIs — ideal for Android-first teams going to iOS.", "guides/native-vs-cross-platform.html"],
      pwa: ["Progressive Web App", "One web codebase, instant updates, installable from the browser, no store review — lighter device access.", "guides/progressive-web-apps.html"],
      capacitor: ["Ionic / Capacitor", "Wrap a web app (React, Vue, Angular) in a native shell with plugins for camera, push and storage.", "guides/native-vs-cross-platform.html"],
      nocode: ["No-code / AI app builder", "Visual builders and AI generators ship a validated MVP in days; plan for limits as you scale.", "guides/mvp-guide.html"]
    };
    function runStack() {
      var sc = {}; Object.keys(STACKS).forEach(function (k) { sc[k] = 0; });
      var answered = 0;
      $$("[data-q]", stack).forEach(function (q) {
        var b = q.querySelector('[aria-pressed="true"]'); if (!b) return; answered++;
        b.getAttribute("data-pts").split(",").forEach(function (p) { var kv = p.split(":"); sc[kv[0]] += parseFloat(kv[1]); });
      });
      var out = $("#s-out", stack);
      if (answered < 3) { out.innerHTML = '<p class="muted">Answer at least three questions to see your ranked match. (' + answered + "/6 answered)</p>"; return; }
      var max = Math.max.apply(null, Object.keys(sc).map(function (k) { return sc[k]; })) || 1;
      var ranked = Object.keys(sc).sort(function (a, b) { return sc[b] - sc[a]; });
      out.innerHTML = '<p class="small muted">' + answered + "/6 answered · ranked by fit</p>" + ranked.slice(0, 4).map(function (k, i) {
        var s = STACKS[k], pct = Math.round(sc[k] / max * 100);
        return '<div class="card" style="margin-bottom:10px;' + (i === 0 ? "border:2px solid var(--primary)" : "") + '"><div style="display:flex;justify-content:space-between;gap:8px;align-items:center"><h3 style="margin:0;font-size:1.05rem">' + (i === 0 ? "🏆 " : "") + esc(s[0]) + '</h3><span class="tag ' + (i === 0 ? "o" : "") + '">' + pct + '% fit</span></div><p class="small" style="margin:.5em 0">' + esc(s[1]) + '</p><a class="small" href="' + ROOT + s[2] + '">Read the guide →</a></div>';
      }).join("") + '<a class="btn" style="width:100%;margin-top:6px" href="' + ROOT + "get-quote.html?stack=" + encodeURIComponent(STACKS[ranked[0]][0]) + '&from=stack-picker">Get quotes from ' + esc(STACKS[ranked[0]][0].split(" (")[0]) + " teams</a>";
    }
    stack.addEventListener("click", function (e) {
      var b = e.target.closest("[data-q] button"); if (!b) return;
      $$("button", b.closest("[data-q]")).forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      runStack();
    });
    runStack();
  }

  /* ---------- ZIP (store) + CRC32 for the icon generator ---------- */
  var CRC = (function () { var t = new Uint32Array(256); for (var n = 0; n < 256; n++) { var c = n; for (var k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  function crc32(u8) { var c = 0xffffffff; for (var i = 0; i < u8.length; i++) c = CRC[(c ^ u8[i]) & 255] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; }
  function makeZip(files) {
    var enc = new TextEncoder(), parts = [], central = [], offset = 0;
    files.forEach(function (f) {
      var name = enc.encode(f.name), crc = crc32(f.data), size = f.data.length;
      var h = new DataView(new ArrayBuffer(30));
      h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0, true); h.setUint16(8, 0, true);
      h.setUint16(10, 0, true); h.setUint16(12, 33, true); h.setUint32(14, crc, true); h.setUint32(18, size, true); h.setUint32(22, size, true);
      h.setUint16(26, name.length, true); h.setUint16(28, 0, true);
      parts.push(new Uint8Array(h.buffer), name, f.data);
      var c = new DataView(new ArrayBuffer(46));
      c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0, true); c.setUint16(10, 0, true);
      c.setUint16(12, 0, true); c.setUint16(14, 33, true); c.setUint32(16, crc, true); c.setUint32(20, size, true); c.setUint32(24, size, true);
      c.setUint16(28, name.length, true); c.setUint16(30, 0, true); c.setUint16(32, 0, true); c.setUint16(34, 0, true); c.setUint16(36, 0, true);
      c.setUint32(38, 0, true); c.setUint32(42, offset, true);
      central.push(new Uint8Array(c.buffer), name);
      offset += 30 + name.length + size;
    });
    var cdSize = central.reduce(function (s, p) { return s + p.length; }, 0);
    var e = new DataView(new ArrayBuffer(22));
    e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true);
    e.setUint32(12, cdSize, true); e.setUint32(16, offset, true);
    return new Blob(parts.concat(central, [new Uint8Array(e.buffer)]), { type: "application/zip" });
  }

  /* ---------- Icon generator ---------- */
  var icons = $('[data-tool="icons"]');
  if (icons) {
    var SIZES = [
      ["ios", "AppIcon-1024.png", 1024, "App Store"], ["ios", "Icon-180.png", 180, "iPhone @3x"], ["ios", "Icon-167.png", 167, "iPad Pro @2x"],
      ["ios", "Icon-152.png", 152, "iPad @2x"], ["ios", "Icon-120.png", 120, "iPhone @2x"], ["ios", "Icon-87.png", 87, "Settings @3x"],
      ["ios", "Icon-80.png", 80, "Spotlight @2x"], ["ios", "Icon-60.png", 60, "Notification @3x"], ["ios", "Icon-58.png", 58, "Settings @2x"], ["ios", "Icon-40.png", 40, "Notification @2x"],
      ["android", "play-store-512.png", 512, "Google Play listing"], ["android", "mipmap-xxxhdpi/ic_launcher.png", 192, "xxxhdpi"], ["android", "mipmap-xxhdpi/ic_launcher.png", 144, "xxhdpi"],
      ["android", "mipmap-xhdpi/ic_launcher.png", 96, "xhdpi"], ["android", "mipmap-hdpi/ic_launcher.png", 72, "hdpi"], ["android", "mipmap-mdpi/ic_launcher.png", 48, "mdpi"],
      ["android", "adaptive/ic_launcher_foreground-432.png", 432, "Adaptive foreground (108dp @4x)"],
      ["web", "icon-512.png", 512, "PWA / manifest"], ["web", "icon-192.png", 192, "PWA / manifest"], ["web", "maskable-512.png", 512, "Maskable (safe zone)"],
      ["web", "apple-touch-icon.png", 180, "Apple touch icon"], ["web", "favicon-32.png", 32, "Favicon"], ["web", "favicon-16.png", 16, "Favicon"]
    ];
    var srcImg = null, made = [];
    var dz = $("#ic-drop", icons), file = $("#ic-file", icons);
    function load(f) {
      if (!f || !/^image\//.test(f.type)) { $("#ic-msg", icons).textContent = "Please choose a PNG, JPG, WebP or SVG image."; return; }
      var img = new Image();
      img.onload = function () {
        srcImg = img;
        var w = img.naturalWidth, h = img.naturalHeight;
        $("#ic-msg", icons).innerHTML = "Loaded " + w + "×" + h + "px." + (Math.min(w, h) < 1024 ? ' <span class="bad-t">Tip: use a 1024×1024 source for crisp large icons.</span>' : ' <span class="ok-t">Great source size.</span>') + (w !== h ? " Non-square image will be centred." : "");
        render();
      };
      img.src = URL.createObjectURL(f);
    }
    dz.addEventListener("click", function () { file.click(); });
    dz.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); file.click(); } });
    file.addEventListener("change", function () { load(file.files[0]); });
    ["dragenter", "dragover"].forEach(function (ev) { dz.addEventListener(ev, function (e) { e.preventDefault(); dz.classList.add("drag"); }); });
    ["dragleave", "drop"].forEach(function (ev) { dz.addEventListener(ev, function (e) { e.preventDefault(); dz.classList.remove("drag"); }); });
    dz.addEventListener("drop", function (e) { load(e.dataTransfer.files[0]); });
    function draw(size, opts) {
      var cv = document.createElement("canvas"); cv.width = cv.height = size; var x = cv.getContext("2d");
      x.imageSmoothingQuality = "high";
      if (opts.fill) { x.fillStyle = opts.bg; x.fillRect(0, 0, size, size); }
      var pad = size * opts.pad, box = size - pad * 2, w = srcImg.naturalWidth, h = srcImg.naturalHeight, s = Math.min(box / w, box / h);
      x.drawImage(srcImg, (size - w * s) / 2, (size - h * s) / 2, w * s, h * s);
      return cv;
    }
    function render() {
      if (!srcImg) return;
      var bg = $("#ic-bg", icons).value, pad = num($("#ic-pad", icons), 0) / 100, want = $$("[data-plat]:checked", icons).map(function (c) { return c.value; });
      made = []; var th = $("#ic-thumbs", icons); th.innerHTML = "";
      SIZES.filter(function (s) { return want.indexOf(s[0]) > -1; }).forEach(function (s) {
        var maskable = /maskable|adaptive/.test(s[1]);
        var cv = draw(s[2], { fill: s[0] === "ios" || maskable || $("#ic-fill", icons).checked, bg: bg, pad: maskable ? Math.max(pad, 0.1) : pad });
        var path = s[0] + "/" + s[1];
        made.push({ path: path, cv: cv });
        var fig = document.createElement("figure");
        fig.innerHTML = '<img alt="" src="' + cv.toDataURL("image/png") + '"><b>' + s[2] + "×" + s[2] + "</b><br>" + esc(s[3]) + '<br><a href="#" data-dl="' + esc(path) + '">Download</a>';
        th.appendChild(fig);
      });
      $("#ic-zip", icons).disabled = !made.length;
      $("#ic-count", icons).textContent = made.length + " icons ready";
    }
    icons.addEventListener("change", function (e) { if (e.target !== file) render(); });
    icons.addEventListener("input", function (e) { if (e.target.id === "ic-pad" || e.target.id === "ic-bg") render(); });
    icons.addEventListener("click", function (e) {
      var a = e.target.closest("[data-dl]"); if (!a) return; e.preventDefault();
      var m = made.filter(function (x) { return x.path === a.getAttribute("data-dl"); })[0];
      if (m) m.cv.toBlob(function (b) { download(m.path.split("/").pop(), b); }, "image/png");
    });
    $("#ic-zip", icons).addEventListener("click", function () {
      var btn = this; btn.disabled = true; btn.textContent = "Building ZIP…";
      Promise.all(made.map(function (m) { return new Promise(function (res) { m.cv.toBlob(function (b) { b.arrayBuffer().then(function (ab) { res({ name: m.path, data: new Uint8Array(ab) }); }); }, "image/png"); }); }))
        .then(function (files) {
          var manifest = JSON.stringify({ icons: [{ src: "icon-192.png", sizes: "192x192", type: "image/png" }, { src: "icon-512.png", sizes: "512x512", type: "image/png" }, { src: "maskable-512.png", sizes: "512x512", type: "image/png", purpose: "maskable" }] }, null, 2);
          files.push({ name: "web/manifest-icons.json", data: new TextEncoder().encode(manifest) });
          files.push({ name: "README.txt", data: new TextEncoder().encode("App icons generated with AppDev.in Icon Generator.\niOS: drag the ios/ PNGs into Assets.xcassets > AppIcon (Xcode 15+ can use the single 1024px icon).\nAndroid: copy mipmap-* folders into app/src/main/res/. Upload play-store-512.png in Play Console.\nWeb: reference web/ icons in your manifest and <head>.\n") });
          download("app-icons.zip", makeZip(files));
          btn.disabled = false; btn.textContent = "Download all as ZIP";
        });
    });
  }

  /* ---------- Screenshot checker ---------- */
  var shots = $('[data-tool="shots"]');
  if (shots) {
    var IOS = [[1320, 2868, '6.9" iPhone'], [1290, 2796, '6.9"/6.7" iPhone'], [1260, 2736, '6.9" iPhone'], [1284, 2778, '6.5" iPhone'], [1242, 2688, '6.5" iPhone'],
      [1206, 2622, '6.3" iPhone'], [1179, 2556, '6.1" iPhone'], [1242, 2208, '5.5" iPhone'], [2064, 2752, '13" iPad'], [2048, 2732, '12.9" iPad'], [1668, 2388, '11" iPad']];
    function checkOne(w, h, kind) {
      var r = [];
      if (kind === "ios" || kind === "all") {
        var m = IOS.filter(function (s) { return (s[0] === w && s[1] === h) || (s[0] === h && s[1] === w); })[0];
        r.push(m ? ['<span class="ok-t">✓ App Store</span>', m[2] + (w > h ? " (landscape)" : " (portrait)")] : ['<span class="bad-t">✗ App Store</span>', "Not a standard App Store size — export at e.g. 1320×2868 or 1290×2796 (iPhone) / 2064×2752 (iPad)."]);
      }
      if (kind === "play" || kind === "all") {
        var mn = Math.min(w, h), mx = Math.max(w, h), issues = [];
        if (mn < 320) issues.push("shortest side is under 320px"); if (mx > 3840) issues.push("longest side is over 3840px"); if (mx > mn * 2) issues.push("aspect ratio is longer than 2:1");
        if (w === 1024 && h === 500) r.push(['<span class="ok-t">✓ Play feature graphic</span>', "1024×500 feature graphic"]);
        else if (w === 512 && h === 512) r.push(['<span class="ok-t">✓ Play icon</span>', "512×512 store icon"]);
        else r.push(issues.length ? ['<span class="bad-t">✗ Google Play</span>', issues.join("; ")] : ['<span class="ok-t">✓ Google Play</span>', mn >= 1080 ? "Meets size rules and the 1080px+ recommendation for promotional surfaces" : "Meets minimum rules — 1080px+ on the short side is recommended"]);
      }
      return r;
    }
    function go(files) {
      var kind = seg(shots, "store") || "all", out = $("#sh-out", shots); out.innerHTML = "";
      Array.prototype.forEach.call(files, function (f) {
        if (!/^image\//.test(f.type)) return;
        var img = new Image();
        img.onload = function () {
          var w = img.naturalWidth, h = img.naturalHeight, rs = checkOne(w, h, kind);
          var li = document.createElement("li");
          li.innerHTML = '<div style="display:flex;gap:12px;align-items:center"><img src="' + img.src + '" alt="" style="width:46px;height:64px;object-fit:cover;border-radius:6px;border:1px solid var(--line)"><div><b>' + esc(f.name) + '</b><br><span class="small muted">' + w + "×" + h + "px · " + (f.size / 1024).toFixed(0) + " KB · " + esc(f.type.replace("image/", "").toUpperCase()) + (f.size > 8 * 1024 * 1024 ? ' · <span class="bad-t">over 8 MB</span>' : "") + "</span></div></div><div class=\"small\" style=\"text-align:right\">" + rs.map(function (x) { return x[0] + "<br><span class=\"muted\">" + esc(x[1]) + "</span>"; }).join("<br>") + "</div>";
          out.appendChild(li);
        };
        img.src = URL.createObjectURL(f);
      });
    }
    var sf = $("#sh-file", shots), sd = $("#sh-drop", shots);
    sd.addEventListener("click", function () { sf.click(); });
    sd.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); sf.click(); } });
    sf.addEventListener("change", function () { go(sf.files); });
    ["dragenter", "dragover"].forEach(function (ev) { sd.addEventListener(ev, function (e) { e.preventDefault(); sd.classList.add("drag"); }); });
    ["dragleave", "drop"].forEach(function (ev) { sd.addEventListener(ev, function (e) { e.preventDefault(); sd.classList.remove("drag"); }); });
    sd.addEventListener("drop", function (e) { go(e.dataTransfer.files); });
    shots.addEventListener("change", function (e) { if (e.target.closest("[data-seg]") && sf.files.length) go(sf.files); });
  }

  /* ---------- Privacy policy generator ---------- */
  var pp = $('[data-tool="privacy"]');
  if (pp) {
    var DATA = { identity: "Name and email address or phone number you provide when creating an account", contact: "Messages you send us through support channels",
      location_precise: "Precise device location (only while the feature that needs it is in use, and only with your permission)", location_approx: "Approximate location derived from IP address or network",
      media: "Photos, videos or files you choose to upload", camera: "Camera access (only to capture content you choose)", mic: "Microphone access (only for audio features you start)",
      contacts: "Address-book contacts (only if you choose to find or invite friends)", device: "Device identifiers, model, operating-system version and language",
      usage: "App usage and interaction data (screens viewed, features used, session length)", crash: "Crash logs and diagnostics", payments: "Purchase history (payments are processed by the app store or payment provider; we do not store full card details)",
      health: "Health or fitness information you choose to record" };
    var SDK = { admob: ["Google AdMob", "advertising", "https://policies.google.com/privacy"], fa: ["Google Analytics for Firebase", "analytics", "https://firebase.google.com/support/privacy"],
      crashlytics: ["Firebase Crashlytics", "crash reporting", "https://firebase.google.com/support/privacy"], gsi: ["Google Sign-In", "authentication", "https://policies.google.com/privacy"],
      apple: ["Sign in with Apple", "authentication", "https://www.apple.com/legal/privacy/"], meta: ["Meta (Facebook) SDK", "login and analytics", "https://www.facebook.com/privacy/policy/"],
      revenuecat: ["RevenueCat", "subscription management", "https://www.revenuecat.com/privacy"], stripe: ["Stripe", "payment processing", "https://stripe.com/privacy"],
      razorpay: ["Razorpay", "payment processing", "https://razorpay.com/privacy/"], onesignal: ["OneSignal", "push notifications", "https://onesignal.com/privacy_policy"],
      sentry: ["Sentry", "error monitoring", "https://sentry.io/privacy/"], mixpanel: ["Mixpanel", "product analytics", "https://mixpanel.com/legal/privacy-policy/"] };
    function v(id) { var el = $("#" + id, pp); return el ? el.value.trim() : ""; }
    function gen() {
      var app = v("pp-app") || "[App name]", dev = v("pp-dev") || "[Developer / company]", mail = v("pp-email") || "[contact email]", country = v("pp-country") || "India", date = v("pp-date") || new Date().toISOString().slice(0, 10);
      var data = $$("[data-pp-data]:checked", pp).map(function (c) { return DATA[c.value]; });
      var sdks = $$("[data-pp-sdk]:checked", pp).map(function (c) { return SDK[c.value]; });
      var kids = $("#pp-kids", pp).checked, del = v("pp-delete"), ads = $$('[data-pp-sdk][value="admob"]:checked', pp).length > 0;
      var t = [];
      t.push("PRIVACY POLICY — " + app.toUpperCase(), "Effective date: " + date, "",
        dev + ' ("we", "us") built ' + app + ' (the "App"). This policy explains what information the App collects, why, how it is shared, and the choices you have. By using the App you agree to this policy.', "",
        "1. INFORMATION WE COLLECT");
      if (data.length) data.forEach(function (d) { t.push("  • " + d); }); else t.push("  • The App does not collect personal information.");
      t.push("", "2. HOW WE USE INFORMATION", "  • To provide, maintain and improve the App's features", "  • To create and secure your account and prevent fraud or abuse",
        "  • To respond to support requests and send service messages", "  • To understand usage and fix crashes" + (ads ? "\n  • To show advertising, which may be personalised where you have consented" : ""), "",
        "3. THIRD-PARTY SERVICES");
      if (sdks.length) { t.push("The App uses the following services, which process data under their own policies:"); sdks.forEach(function (s) { t.push("  • " + s[0] + " — " + s[1] + " — " + s[2]); }); }
      else t.push("The App does not use third-party services that collect personal information.");
      t.push("", "4. SHARING", "We do not sell your personal information. We share it only with service providers listed above that help us run the App, when required by law, or to protect the rights and safety of users and the public.", "",
        "5. DATA RETENTION", "We keep personal information only for as long as your account is active or as needed to provide the App, comply with legal obligations and resolve disputes.", "",
        "6. YOUR CHOICES AND RIGHTS", "You can access, correct or delete your information, and withdraw consent at any time, by contacting " + mail + "." + (del ? " You can also request account and data deletion at " + del + "." : "") +
        " Device permissions (location, camera, microphone, contacts, notifications) can be changed in your phone's settings." + (ads ? " You can limit personalised ads through your device's advertising settings." : ""), "",
        "7. SECURITY", "We use reasonable administrative, technical and physical safeguards, including encryption in transit. No method of transmission or storage is completely secure.", "",
        "8. CHILDREN", kids ? "The App is designed for a general audience that may include children. We collect only the minimum information required, do not show personalised advertising to children, and comply with applicable children's privacy laws. Parents may contact us to review or delete a child's information." :
        "The App is not directed to children under 13 (or the minimum age in your country). We do not knowingly collect their personal information; if you believe a child has provided it, contact us and we will delete it.", "",
        "9. INTERNATIONAL USERS", "We are based in " + country + ". Your information may be processed in other countries where our service providers operate, with appropriate safeguards. Where applicable laws (such as India's Digital Personal Data Protection Act, the EU/UK GDPR or US state privacy laws) give you additional rights, we honour them.", "",
        "10. CHANGES", "We may update this policy. We will post the new version in the App and update the effective date. Material changes will be notified in the App.", "",
        "11. CONTACT", dev + " · " + mail);
      $("#pp-out", pp).textContent = t.join("\n");
    }
    pp.addEventListener("input", gen); pp.addEventListener("change", gen); gen();
    $("#pp-txt", pp).addEventListener("click", function () { download("privacy-policy.txt", new Blob([$("#pp-out", pp).textContent], { type: "text/plain" })); });
    $("#pp-html", pp).addEventListener("click", function () {
      var lines = $("#pp-out", pp).textContent.split("\n");
      var body = [], inList = false;
      lines.forEach(function (l, i) {
        var li = /^\s+• /.test(l);
        if (li && !inList) { body.push("<ul>"); inList = true; }
        if (!li && inList) { body.push("</ul>"); inList = false; }
        if (i === 0) body.push("<h1>" + esc(l) + "</h1>");
        else if (/^\d+\. /.test(l)) body.push("<h2>" + esc(l) + "</h2>");
        else if (li) body.push("<li>" + esc(l.replace(/^\s+• /, "")) + "</li>");
        else if (l) body.push("<p>" + esc(l) + "</p>");
      });
      if (inList) body.push("</ul>");
      var html = "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>" + esc(lines[0]) + "</title><style>body{font:16px/1.6 system-ui,sans-serif;max-width:760px;margin:40px auto;padding:0 20px;color:#111}h1{font-size:1.6rem}h2{font-size:1.1rem;margin-top:1.6em}</style></head><body>" + body.join("\n") + "</body></html>";
      download("privacy-policy.html", new Blob([html], { type: "text/html" }));
    });
  }

  /* ---------- ASO text optimizer ---------- */
  var aso = $('[data-tool="aso"]');
  if (aso) {
    var STOP = "a,an,and,the,for,to,of,in,on,with,your,you,is,are,it,this,that,by,from,at,as,or,be,our,we,can,will,all,more,app,apps,get,new,now,just,into,their,its,has,have,not,no,so,up,out,any,also,best,free".split(",");
    function words(t) { return (t.toLowerCase().match(/[a-z0-9ऀ-ॿ]+/g) || []).filter(function (w) { return w.length > 2 && STOP.indexOf(w) < 0; }); }
    function runAso() {
      var plat = seg(aso, "plat") || "ios";
      $$("[data-plat-only]", aso).forEach(function (el) { el.hidden = el.getAttribute("data-plat-only") !== plat; });
      $$("[data-limit]", aso).forEach(function (el) {
        var lim = +el.getAttribute("data-limit"), len = el.value.length, c = $('[data-count-for="' + el.id + '"]', aso);
        if (c) { c.textContent = len + " / " + lim; c.className = "counter" + (len > lim ? " over" : len > lim * 0.9 ? " near" : ""); }
      });
      var tips = [], title = $("#aso-title", aso).value, sub = plat === "ios" ? $("#aso-sub", aso).value : $("#aso-short", aso).value;
      var desc = $("#aso-desc", aso).value, kw = $("#aso-kw", aso).value;
      if (!title) tips.push(["warn", "Add an app name — it carries the most ranking weight on both stores."]);
      if (/[A-Z]{5,}/.test(title) || /#1|\bbest\b|\btop\b|free|download now|sale/i.test(title + " " + sub)) tips.push(["bad", "Avoid ALL-CAPS, ranking claims (#1, best, top) or promotional words in the name and subtitle/short description — store policies disallow them."]);
      if (/[\u{1F300}-\u{1FAFF}]/u.test(title)) tips.push(["bad", "Remove emoji from the app name."]);
      if (plat === "ios") {
        if (/,\s/.test(kw)) tips.push(["warn", "Remove spaces after commas in the keyword field — every character counts (100 max)."]);
        var nameWords = words(title + " " + sub), kws = kw.toLowerCase().split(",").map(function (s) { return s.trim(); }).filter(Boolean);
        var dup = kws.filter(function (k) { return nameWords.indexOf(k) > -1; });
        if (dup.length) tips.push(["warn", "Already indexed from your name/subtitle, so remove from keywords: " + dup.join(", ")]);
        var seen = {}, rep = kws.filter(function (k) { if (seen[k]) return true; seen[k] = 1; return false; });
        if (rep.length) tips.push(["warn", "Duplicate keywords: " + rep.join(", ")]);
        if (kws.some(function (k) { return /s$/.test(k) && kws.indexOf(k.slice(0, -1)) > -1; })) tips.push(["warn", "Singular and plural of the same word waste space — keep one."]);
        if (kw.length && kw.length < 80) tips.push(["ok", "You still have " + (100 - kw.length) + " keyword characters to use."]);
      } else {
        if (desc && desc.length < 1500) tips.push(["warn", "Google Play indexes the full description — aim for 2,500–4,000 characters of natural, useful copy."]);
        if (desc && !/\n/.test(desc.slice(0, 600))) tips.push(["warn", "Break the first lines into short paragraphs or bullet points — most users never tap “more”."]);
      }
      var all = words(desc), total = all.length || 1, cnt = {};
      all.forEach(function (w) { cnt[w] = (cnt[w] || 0) + 1; });
      var bi = {}, raw = (desc.toLowerCase().match(/[a-z0-9]+/g) || []);
      for (var i = 0; i < raw.length - 1; i++) { if (STOP.indexOf(raw[i]) < 0 && STOP.indexOf(raw[i + 1]) < 0 && raw[i].length > 2 && raw[i + 1].length > 2) { var p = raw[i] + " " + raw[i + 1]; bi[p] = (bi[p] || 0) + 1; } }
      var top = Object.keys(cnt).sort(function (a, b) { return cnt[b] - cnt[a]; }).slice(0, 10);
      var topBi = Object.keys(bi).filter(function (k) { return bi[k] > 1; }).sort(function (a, b) { return bi[b] - bi[a]; }).slice(0, 6);
      top.forEach(function (w) { if (cnt[w] / total > 0.04 && cnt[w] > 4) tips.push(["bad", "“" + w + "” makes up " + (cnt[w] / total * 100).toFixed(1) + "% of the description — that reads as keyword stuffing. Keep each term under ~3%."]); });
      $("#aso-density", aso).innerHTML = top.length ? '<ul class="res-list">' + top.map(function (w) { return "<li><span>" + esc(w) + "</span><b>" + cnt[w] + "× · " + (cnt[w] / total * 100).toFixed(1) + "%</b></li>"; }).join("") + "</ul>" + (topBi.length ? '<p class="small" style="margin-top:10px"><b>Repeated phrases:</b> ' + topBi.map(function (k) { return esc(k) + " (" + bi[k] + ")"; }).join(", ") + "</p>" : "") : '<p class="muted small">Paste a description to see keyword density.</p>';
      $("#aso-tips", aso).innerHTML = tips.length ? tips.map(function (t) { return '<li><span>' + (t[0] === "ok" ? "✅" : t[0] === "bad" ? "⛔" : "⚠️") + " " + esc(t[1]) + "</span></li>"; }).join("") : "<li><span>✅ No issues found so far.</span></li>";
      $("#aso-p-title", aso).textContent = title || "Your App Name";
      $("#aso-p-sub", aso).textContent = sub || (plat === "ios" ? "Your subtitle" : "Your short description");
      $("#aso-p-desc", aso).textContent = (desc || "Your description preview appears here…").slice(0, plat === "ios" ? 170 : 160) + ((desc || "").length > 170 ? "… more" : "");
    }
    aso.addEventListener("input", runAso); aso.addEventListener("change", runAso); runAso();
  }

  /* ---------- Revenue estimator ---------- */
  var rev = $('[data-tool="revenue"]');
  if (rev) {
    function runRev() {
      var mau = num($("#r-mau", rev)), dau = mau * num($("#r-dau", rev)) / 100, sess = num($("#r-sess", rev)), imp = num($("#r-imp", rev)), ecpm = num($("#r-ecpm", rev));
      var fee = (seg(rev, "fee") === "30" ? 30 : 15) / 100;
      var subConv = num($("#r-sconv", rev)) / 100, subPrice = num($("#r-sprice", rev)), iapConv = num($("#r-iconv", rev)) / 100, arppu = num($("#r-arppu", rev));
      var subs = mau * subConv, adUsers = Math.max(0, dau - dau * subConv);
      var ads = adUsers * sess * imp * 30 / 1000 * ecpm;
      var subRev = subs * subPrice * (1 - fee), iap = mau * iapConv * arppu * (1 - fee);
      var total = ads + subRev + iap;
      $("#r-total", rev).textContent = usd(total) + " / month";
      $("#r-year", rev).textContent = usd(total * 12) + " / year · ≈ " + inr(total * 12 * num($("#r-fx", rev), 88));
      $("#r-arpu", rev).textContent = "$" + (mau ? total / mau : 0).toFixed(3) + " ARPU / month";
      bars($("#r-bars", rev), [["Ads", ads, usd(ads), ""], ["Subscriptions", subRev, usd(subRev), "g"], ["In-app purchases", iap, usd(iap), "b"]]);
      $("#r-kv", rev).innerHTML = "<span>Daily active users</span><b>" + Math.round(dau).toLocaleString() + "</b><span>Ad impressions / month</span><b>" + Math.round(adUsers * sess * imp * 30).toLocaleString() + "</b><span>Paying subscribers</span><b>" + Math.round(subs).toLocaleString() + "</b><span>Store commission</span><b>" + fee * 100 + "%</b>";
    }
    rev.addEventListener("input", runRev); rev.addEventListener("change", runRev); runRev();
  }

  /* ---------- Name generator ---------- */
  var nm = $('[data-tool="names"]');
  if (nm) {
    var PRE = ["Go", "My", "Get", "Try", "Use", "Snap", "Quick", "Smart", "Hello", "Tap", "One", "Super", "Daily", "Pocket", "Hyper", "Neo", "Zen", "True", "Bright", "Swift"];
    var SUF = ["ly", "ify", "io", "hub", "kit", "go", "pal", "nest", "box", "wise", "loop", "mate", "flow", "spot", "stack", "base", "verse", "lab", "dock", "zy"];
    var DESI = ["Apna", "Jaldi", "Seva", "Desi", "Bharat", "Kaam", "Saathi", "Dost", "Mitra", "Ghar", "Bazaar", "Yatra", "Chalo", "Sahi", "Nayi", "Ekta", "Shubh", "Mast"];
    var CAT = { finance: ["Pay", "Cash", "Coin", "Ledger", "Wallet", "Save", "Rupee", "Fund"], health: ["Fit", "Pulse", "Care", "Well", "Vita", "Heal", "Move", "Calm"],
      food: ["Bite", "Dish", "Tiffin", "Chef", "Plate", "Spice", "Feast", "Thali"], education: ["Learn", "Quiz", "Study", "Class", "Guru", "Brain", "Skill", "Tutor"],
      shopping: ["Cart", "Shop", "Deal", "Mart", "Bag", "Store", "Pick", "Buy"], travel: ["Trip", "Route", "Ride", "Map", "Stay", "Roam", "Trek", "Go"],
      productivity: ["Task", "Note", "Plan", "Focus", "Done", "Desk", "Flow", "List"], social: ["Chat", "Circle", "Meet", "Crew", "Buzz", "Gang", "Share", "Vibe"] };
    function cap(s) { return s ? s.charAt(0).toUpperCase() + s.slice(1).toLowerCase() : s; }
    function rnd(a, seed) { return a[Math.abs(seed) % a.length]; }
    function genNames() {
      var kw = cap(($("#n-kw", nm).value || "").replace(/[^a-z0-9]/gi, "")), cat = $("#n-cat", nm).value, style = seg(nm, "style") || "mix";
      var base = kw ? [kw] : []; base = base.concat(CAT[cat] || []);
      var out = {}, seed = Date.now() % 9973, tries = 0;
      while (Object.keys(out).length < 30 && tries++ < 600) {
        seed = (seed * 31 + 7) % 100003;
        var b = rnd(base, seed), b2 = rnd(CAT[cat] || base, seed >> 3), n;
        var mode = style === "mix" ? ["pre", "suf", "combo", "desi", "short"][seed % 5] : style;
        if (mode === "pre") n = rnd(PRE, seed >> 2) + b;
        else if (mode === "suf") n = b.replace(/[aeiou]$/i, "") + rnd(SUF, seed >> 2);
        else if (mode === "combo") n = b === b2 ? b + rnd(SUF, seed >> 4) : b + b2;
        else if (mode === "desi") n = rnd(DESI, seed >> 2) + b;
        else n = b.slice(0, 4) + rnd(["a", "o", "i", "y", "ix", "ex", "um", "ly"], seed >> 2);
        n = cap(n.charAt(0)) + n.slice(1);
        if (n.length >= 4 && n.length <= 14) out[n] = 1;
      }
      var favs = store.get("name_favs", []);
      $("#n-out", nm).innerHTML = Object.keys(out).map(function (n) {
        var q = encodeURIComponent(n);
        return '<li><span><b>' + esc(n) + '</b> <span class="small muted">' + n.length + ' chars</span></span><span class="small" style="display:flex;gap:10px;flex-wrap:wrap;justify-content:flex-end">' +
          '<a target="_blank" rel="noopener" href="https://play.google.com/store/search?q=' + q + '&c=apps">Play</a>' +
          '<a target="_blank" rel="noopener" href="https://www.google.com/search?q=site%3Aapps.apple.com+%22' + q + '%22">App Store</a>' +
          '<a target="_blank" rel="noopener" href="https://www.google.com/search?q=%22' + q + '%22+app">Web</a>' +
          '<button class="btn sm ghost" type="button" data-fav="' + esc(n) + '">' + (favs.indexOf(n) > -1 ? "★" : "☆") + "</button></span></li>";
      }).join("");
      drawFavs();
    }
    function drawFavs() {
      var favs = store.get("name_favs", []);
      $("#n-favs", nm).innerHTML = favs.length ? favs.map(function (f) { return '<span class="tag o">' + esc(f) + "</span>"; }).join(" ") : '<span class="muted small">Star names to shortlist them here (saved on this device).</span>';
    }
    nm.addEventListener("click", function (e) {
      var f = e.target.closest("[data-fav]"); if (!f) return;
      var favs = store.get("name_favs", []), n = f.getAttribute("data-fav"), i = favs.indexOf(n);
      if (i > -1) favs.splice(i, 1); else favs.push(n);
      store.set("name_favs", favs.slice(-40)); f.textContent = i > -1 ? "☆" : "★"; drawFavs();
    });
    $("#n-go", nm).addEventListener("click", genNames);
    $("#n-kw", nm).addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); genNames(); } });
    genNames();
  }

  /* ---------- Freelancer rate calculator ---------- */
  var rate = $('[data-tool="rate"]');
  if (rate) {
    function runRate() {
      var cur = seg(rate, "cur") || "inr", f = cur === "inr" ? inr : usd;
      var income = num($("#rt-income", rate)), exp = num($("#rt-exp", rate)), tax = num($("#rt-tax", rate)) / 100, wks = num($("#rt-weeks", rate)), hrs = num($("#rt-hours", rate)), margin = num($("#rt-margin", rate)) / 100;
      var gross = (income + exp) / Math.max(0.01, 1 - tax), billable = Math.max(1, wks * hrs), hourly = gross / billable * (1 + margin);
      $("#rt-hourly", rate).textContent = (cur === "inr" ? "₹" + Math.round(hourly).toLocaleString("en-IN") : "$" + Math.round(hourly)) + " / hour";
      $("#rt-kv", rate).innerHTML = "<span>Day rate (8 h)</span><b>" + f(hourly * 8) + "</b><span>Monthly retainer (80 h)</span><b>" + f(hourly * 80) + "</b><span>Billable hours / year</span><b>" + Math.round(billable).toLocaleString() + "</b><span>Revenue needed / year</span><b>" + f(gross * (1 + margin)) + "</b>";
      var ph = num($("#rt-proj", rate)), buf = num($("#rt-buf", rate)) / 100;
      $("#rt-quote", rate).textContent = f(ph * (1 + buf) * hourly);
      $("#rt-quote-note", rate).textContent = Math.round(ph * (1 + buf)) + " h incl. " + Math.round(buf * 100) + "% contingency";
    }
    rate.addEventListener("input", runRate); rate.addEventListener("change", runRate); runRate();
  }

  /* ---------- Checklist helpers ---------- */
  $$("[data-reset-roadmap]").forEach(function (b) {
    b.addEventListener("click", function () {
      var k = b.getAttribute("data-reset-roadmap"); store.set("rm_" + k, {});
      $$('[data-roadmap="' + k + '"] input[type=checkbox]').forEach(function (c) { c.checked = false; c.dispatchEvent(new Event("change")); });
    });
  });
  $$("[data-print]").forEach(function (b) { b.addEventListener("click", function () { window.print(); }); });
})();
