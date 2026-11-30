/* AppDev.in core: theme, navigation, search, consent, feeds (news, videos, releases), daily rotation, roadmaps, glossary. */
(function () {
  "use strict";
  var doc = document.documentElement;
  var ROOT = doc.getAttribute("data-root") || "";
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem("ad_" + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem("ad_" + k, JSON.stringify(v)); } catch (e) {} }
  };
  window.APPDEV = { store: store, root: ROOT };
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function getJSON(path) { return fetch(ROOT + path, { cache: "no-cache" }).then(function (r) { if (!r.ok) throw 0; return r.json(); }); }
  function ago(iso) {
    if (!iso) return "";
    var d = new Date(iso), s = (Date.now() - d.getTime()) / 1000;
    if (isNaN(s)) return "";
    if (s < 3600) return Math.max(1, Math.round(s / 60)) + " min ago";
    if (s < 86400) return Math.round(s / 3600) + " h ago";
    if (s < 86400 * 30) return Math.round(s / 86400) + " d ago";
    return d.toLocaleDateString(undefined, { year: "numeric", month: "short", day: "numeric" });
  }

  /* Theme */
  var themeBtn = $("#theme-btn");
  if (themeBtn) themeBtn.addEventListener("click", function () {
    var next = doc.getAttribute("data-theme") === "dark" ? "light" : "dark";
    doc.setAttribute("data-theme", next); store.set("theme", next);
  });

  /* Navigation */
  var nav = $("#nav"), menuBtn = $("#menu-btn");
  if (menuBtn && nav) {
    var closeNav = function () { nav.classList.remove("open"); document.body.classList.remove("nav-open"); menuBtn.setAttribute("aria-expanded", "false"); menuBtn.focus(); };
    menuBtn.addEventListener("click", function () { nav.classList.add("open"); document.body.classList.add("nav-open"); menuBtn.setAttribute("aria-expanded", "true"); var c = $(".close-nav", nav); if (c) c.focus(); });
    $$(".close-nav", nav).forEach(function (b) { b.addEventListener("click", closeNav); });
    nav.addEventListener("click", function (e) { if (e.target === nav && e.clientX < nav.getBoundingClientRect().left) closeNav(); });
  }
  $$(".dd > button").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.stopPropagation();
      var dd = b.parentNode, open = !dd.classList.contains("open");
      $$(".dd.open").forEach(function (x) { x.classList.remove("open"); x.firstElementChild.setAttribute("aria-expanded", "false"); });
      dd.classList.toggle("open", open); b.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });
  document.addEventListener("click", function (e) { if (!e.target.closest(".dd")) $$(".dd.open").forEach(function (x) { x.classList.remove("open"); x.firstElementChild.setAttribute("aria-expanded", "false"); }); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { $$(".dd.open").forEach(function (x) { x.classList.remove("open"); }); if (nav && nav.classList.contains("open")) { nav.classList.remove("open"); document.body.classList.remove("nav-open"); } }
  });

  /* Search (Ctrl/Cmd K) */
  var dlg = $("#search-dlg"), sInput = $("#search-q"), sRes = $("#search-res"), index = null, sel = -1;
  function openSearch() {
    if (!dlg) return;
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
    sInput.value = ""; render([]); sInput.focus();
    if (!index) getJSON("data/search-index.json").then(function (j) { index = j; render(match("")); }).catch(function () { index = []; });
  }
  function match(q) {
    if (!index) return [];
    q = q.trim().toLowerCase();
    if (!q) return index.filter(function (x) { return x.f; }).slice(0, 8);
    var words = q.split(/\s+/);
    return index.map(function (x) {
      var hay = (x.t + " " + x.d + " " + (x.k || "")).toLowerCase(), sc = 0;
      words.forEach(function (w) { if (hay.indexOf(w) > -1) sc += x.t.toLowerCase().indexOf(w) > -1 ? 3 : 1; else sc -= 5; });
      return { x: x, sc: sc };
    }).filter(function (r) { return r.sc > 0; }).sort(function (a, b) { return b.sc - a.sc; }).slice(0, 12).map(function (r) { return r.x; });
  }
  function render(list) {
    sel = -1;
    sRes.innerHTML = list.length ? list.map(function (x) { return '<li><a href="' + ROOT + x.u + '"><b>' + esc(x.t) + "</b><small>" + esc(x.c + " · " + x.d) + "</small></a></li>"; }).join("")
      : '<li class="muted small" style="padding:12px">' + (sInput && sInput.value ? "No matches. Try “cost”, “flutter” or “publish”." : "Type to search guides, tools and pages.") + "</li>";
  }
  $$("[data-search]").forEach(function (b) { b.addEventListener("click", openSearch); });
  document.addEventListener("keydown", function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); openSearch(); }
    if (e.key === "/" && !/input|textarea|select/i.test((e.target.tagName || "")) && !e.target.isContentEditable) { e.preventDefault(); openSearch(); }
  });
  if (sInput) {
    sInput.addEventListener("input", function () { render(match(sInput.value)); });
    sInput.addEventListener("keydown", function (e) {
      var links = $$("a", sRes);
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault(); sel = Math.max(0, Math.min(links.length - 1, sel + (e.key === "ArrowDown" ? 1 : -1)));
        links.forEach(function (a, i) { a.classList.toggle("sel", i === sel); });
      } else if (e.key === "Enter" && links.length) { e.preventDefault(); location.href = links[Math.max(sel, 0)].href; }
    });
  }
  if (dlg) dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });

  /* Consent */
  var consent = $("#consent");
  if (consent && !store.get("consent", null)) {
    consent.hidden = false;
    $$("[data-consent]", consent).forEach(function (b) {
      b.addEventListener("click", function () {
        var v = b.getAttribute("data-consent"); store.set("consent", { v: v, at: Date.now() });
        if (v === "essential") { window.adsbygoogle = window.adsbygoogle || []; window.adsbygoogle.requestNonPersonalizedAds = 1; }
        consent.hidden = true;
      });
    });
  } else if (store.get("consent", {}).v === "essential") { window.adsbygoogle = window.adsbygoogle || []; window.adsbygoogle.requestNonPersonalizedAds = 1; }

  /* Year + last visit */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* TOC active section */
  var tocLinks = $$(".toc a");
  if (tocLinks.length && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (en.isIntersecting) tocLinks.forEach(function (a) { a.classList.toggle("on", a.getAttribute("href") === "#" + en.target.id); });
      });
    }, { rootMargin: "-20% 0px -70% 0px" });
    tocLinks.forEach(function (a) { var t = document.getElementById(a.getAttribute("href").slice(1)); if (t) io.observe(t); });
  }

  /* Day-of-year rotation helpers */
  var now = new Date();
  var dayN = Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 864e5);
  var tipBox = $("[data-tip]");
  if (tipBox) getJSON("data/tips.json").then(function (tips) {
    var t = tips[dayN % tips.length];
    tipBox.querySelector("[data-tip-text]").innerHTML = esc(t.tip);
    var l = tipBox.querySelector("[data-tip-link]");
    if (l && t.u) { l.href = ROOT + t.u; l.textContent = t.l || "Learn more"; l.hidden = false; }
  }).catch(function () {});

  /* Countdowns: data-countdown="month-end" | ISO date */
  function endOfMonth(offset) { var d = new Date(); return new Date(d.getFullYear(), d.getMonth() + 1 + (offset || 0), 0, 23, 59, 59); }
  $$("[data-countdown]").forEach(function (el) {
    var spec = el.getAttribute("data-countdown");
    var target = spec === "month-end" ? endOfMonth(0) : spec === "next-month-end" ? endOfMonth(1) : new Date(spec);
    function tick() {
      var s = Math.max(0, (target - new Date()) / 1000);
      var parts = [Math.floor(s / 86400), Math.floor(s % 86400 / 3600), Math.floor(s % 3600 / 60), Math.floor(s % 60)];
      el.innerHTML = ["Days", "Hrs", "Min", "Sec"].map(function (l, i) { return "<div><b>" + (i ? String(parts[i]).padStart(2, "0") : parts[i]) + "</b><span>" + l + "</span></div>"; }).join("");
    }
    tick(); setInterval(tick, 1000);
  });
  $$("[data-month-name]").forEach(function (el) {
    var off = parseInt(el.getAttribute("data-month-name") || "0", 10);
    var d = new Date(now.getFullYear(), now.getMonth() + off, 1);
    el.textContent = d.toLocaleDateString("en-IN", { month: "long", year: "numeric" });
  });
  $$("[data-deadline]").forEach(function (el) {
    var off = parseInt(el.getAttribute("data-deadline") || "0", 10);
    el.textContent = endOfMonth(off).toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric" });
  });

  /* Monthly contest themes rotate by calendar month */
  var themesEl = document.getElementById("contest-themes");
  if (themesEl) {
    try {
      var themes = JSON.parse(themesEl.textContent), m = now.getFullYear() * 12 + now.getMonth();
      [0, 1].forEach(function (off) {
        var t = themes[(m + off) % themes.length];
        var set = function (sel, v) { var el = $('[' + sel + '="' + off + '"]'); if (el) el.textContent = v; };
        set("data-contest-name", t[0]); set("data-contest-brief", t[1]); set("data-contest-award", t[2]); set("data-contest-award-for", t[3]);
      });
      var sel = document.getElementById("f-contest");
      if (sel) { sel.options[0].text = "This month: " + themes[m % themes.length][0]; sel.options[1].text = "Next month: " + themes[(m + 1) % themes.length][0]; }
    } catch (e) {}
  }

  /* News feed */
  function renderNews(box, items, limit, withFilters) {
    var list = items.slice(0, limit || items.length);
    var srcs = [];
    if (withFilters) {
      items.forEach(function (i) { if (srcs.indexOf(i.source) < 0) srcs.push(i.source); });
      var f = document.createElement("div"); f.className = "filters"; f.setAttribute("role", "group"); f.setAttribute("aria-label", "Filter by source");
      f.innerHTML = '<button type="button" aria-pressed="true" data-src="">All</button>' + srcs.map(function (s) { return '<button type="button" aria-pressed="false" data-src="' + esc(s) + '">' + esc(s) + "</button>"; }).join("");
      box.parentNode.insertBefore(f, box);
      f.addEventListener("click", function (e) {
        var b = e.target.closest("button"); if (!b) return;
        $$("button", f).forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        var s = b.getAttribute("data-src");
        draw(s ? items.filter(function (i) { return i.source === s; }) : items);
      });
    }
    function draw(arr) {
      box.innerHTML = arr.length ? arr.slice(0, limit || 200).map(function (i) {
        return '<article class="feed-item"><a class="t" href="' + esc(i.url) + '" target="_blank" rel="noopener">' + esc(i.title) + '</a><span class="s">' + esc(ago(i.date)) + '</span>' +
          (i.summary ? "<p>" + esc(i.summary) + "</p>" : "") + '<span class="s" style="grid-column:1/-1">' + esc(i.source) + (i.topic ? " · " + esc(i.topic) : "") + "</span></article>";
      }).join("") : '<div class="empty">No stories in this source right now.</div>';
    }
    draw(list);
  }
  $$("[data-news]").forEach(function (box) {
    var limit = parseInt(box.getAttribute("data-news") || "0", 10);
    getJSON("data/news.json").then(function (j) {
      var items = j.items || [];
      if (!items.length) throw 0;
      renderNews(box, items, limit, box.hasAttribute("data-filters"));
      $$("[data-news-updated]").forEach(function (el) { el.textContent = "Updated " + ago(j.updated); });
    }).catch(function () { box.innerHTML = '<div class="empty">The news desk refreshes automatically several times a day. Check back shortly.</div>'; });
  });

  /* Videos */
  function vidCard(v) {
    return '<article class="vid"><button class="play" type="button" data-vid="' + esc(v.id) + '" aria-label="Play: ' + esc(v.title) + '" style="background-image:url(https://i.ytimg.com/vi/' + esc(v.id) + '/hqdefault.jpg)"></button>' +
      '<div class="vb"><b>' + esc(v.title) + "</b><span>" + esc(v.channel) + " · " + esc(v.topic || "") + (v.published ? " · " + esc(ago(v.published)) : "") + "</span></div></article>";
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("button.play[data-vid]"); if (!b) return;
    var f = document.createElement("iframe");
    f.src = "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(b.getAttribute("data-vid")) + "?autoplay=1&rel=0";
    f.title = b.getAttribute("aria-label").replace(/^Play: /, "");
    f.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
    f.allowFullscreen = true; f.loading = "lazy";
    b.replaceWith(f);
  });
  $$("[data-videos]").forEach(function (box) {
    var limit = parseInt(box.getAttribute("data-videos") || "0", 10);
    getJSON("data/videos.json").then(function (j) {
      var vids = j.videos || []; if (!vids.length) throw 0;
      if (box.hasAttribute("data-filters")) {
        var topics = []; vids.forEach(function (v) { if (v.topic && topics.indexOf(v.topic) < 0) topics.push(v.topic); });
        var f = document.createElement("div"); f.className = "filters";
        f.innerHTML = '<button type="button" aria-pressed="true" data-t="">All</button>' + topics.map(function (t) { return '<button type="button" aria-pressed="false" data-t="' + esc(t) + '">' + esc(t) + "</button>"; }).join("");
        box.parentNode.insertBefore(f, box);
        f.addEventListener("click", function (e) {
          var b = e.target.closest("button"); if (!b) return;
          $$("button", f).forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
          var t = b.getAttribute("data-t");
          box.innerHTML = (t ? vids.filter(function (v) { return v.topic === t; }) : vids).map(vidCard).join("");
        });
      }
      box.innerHTML = vids.slice(0, limit || vids.length).map(vidCard).join("");
      $$("[data-videos-updated]").forEach(function (el) { el.textContent = "Updated " + ago(j.updated); });
    }).catch(function () {
      box.innerHTML = '<div class="empty">The video library refreshes automatically from official and educator channels. Meanwhile, open a curated search: ' +
        ["Flutter tutorial", "Jetpack Compose", "SwiftUI", "React Native Expo", "Firebase"].map(function (q) { return '<a href="https://www.youtube.com/results?search_query=' + encodeURIComponent(q) + '" target="_blank" rel="noopener">' + q + "</a>"; }).join(" · ") + "</div>";
    });
  });

  /* Releases tracker */
  $$("[data-releases]").forEach(function (box) {
    var limit = parseInt(box.getAttribute("data-releases") || "0", 10);
    getJSON("data/releases.json").then(function (j) {
      var r = j.releases || []; if (!r.length) throw 0;
      box.innerHTML = '<div class="table-scroll"><table class="rel-table"><thead><tr><th>Project</th><th>Latest release</th><th>Released</th><th>Category</th></tr></thead><tbody>' +
        r.slice(0, limit || r.length).map(function (x) {
          return "<tr><td><b>" + esc(x.name) + '</b></td><td><a href="' + esc(x.url) + '" target="_blank" rel="noopener"><code>' + esc(x.version) + "</code></a></td><td>" + esc(ago(x.date)) + "</td><td>" + esc(x.cat) + "</td></tr>";
        }).join("") + "</tbody></table></div>";
      $$("[data-releases-updated]").forEach(function (el) { el.textContent = "Updated " + ago(j.updated); });
    }).catch(function () { box.innerHTML = '<div class="empty">Release data refreshes automatically from official repositories several times a day.</div>'; });
  });

  /* Roadmaps with saved progress */
  $$("[data-roadmap]").forEach(function (rm) {
    var key = "rm_" + rm.getAttribute("data-roadmap"), saved = store.get(key, {});
    var boxes = $$("input[type=checkbox]", rm), bar = $("[data-rm-progress]", rm.parentNode), lab = $("[data-rm-label]", rm.parentNode);
    function upd() {
      var done = boxes.filter(function (b) { return b.checked; }).length;
      if (bar) bar.style.width = (boxes.length ? done / boxes.length * 100 : 0) + "%";
      if (lab) lab.textContent = done + " of " + boxes.length + " topics done";
    }
    boxes.forEach(function (b) {
      b.checked = !!saved[b.value];
      b.addEventListener("change", function () { saved[b.value] = b.checked; store.set(key, saved); upd(); });
    });
    upd();
  });

  /* Glossary A–Z */
  var az = $("#az"), gl = $("#gl"), glq = $("#gl-q");
  if (az && gl) {
    var items = $$("[data-term]", gl);
    function filt(letter, q) {
      q = (q || "").toLowerCase();
      items.forEach(function (el) {
        var t = el.getAttribute("data-term");
        var ok = (!letter || t.charAt(0).toUpperCase() === letter) && (!q || el.textContent.toLowerCase().indexOf(q) > -1);
        el.hidden = !ok;
      });
    }
    az.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      var on = b.getAttribute("aria-pressed") !== "true";
      $$("button", az).forEach(function (x) { x.setAttribute("aria-pressed", "false"); });
      b.setAttribute("aria-pressed", on ? "true" : "false");
      filt(on ? b.textContent : "", glq ? glq.value : "");
    });
    if (glq) glq.addEventListener("input", function () { var p = $('button[aria-pressed="true"]', az); filt(p ? p.textContent : "", glq.value); });
  }

  /* Generic tabs */
  $$("[data-tabs]").forEach(function (tabs) {
    var btns = $$("[role=tab]", tabs);
    function pick(btn, push) {
      btns.forEach(function (b) { var on = b === btn; b.setAttribute("aria-selected", on ? "true" : "false"); b.tabIndex = on ? 0 : -1; var p = document.getElementById(b.getAttribute("aria-controls")); if (p) p.hidden = !on; });
      if (push) history.replaceState(null, "", "#" + btn.getAttribute("data-hash"));
    }
    btns.forEach(function (b, i) {
      b.addEventListener("click", function () { pick(b, true); });
      b.addEventListener("keydown", function (e) {
        if (e.key === "ArrowRight" || e.key === "ArrowLeft") { var n = btns[(i + (e.key === "ArrowRight" ? 1 : btns.length - 1)) % btns.length]; n.focus(); pick(n, true); }
      });
    });
    var h = location.hash.slice(1), start = h && tabs.querySelector('[data-hash="' + h + '"]');
    pick(start || btns[0], false);
  });

  /* Copy buttons */
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-copy]"); if (!b) return;
    var t = document.querySelector(b.getAttribute("data-copy"));
    if (!t) return;
    var txt = t.value !== undefined && t.tagName !== "DIV" ? t.value : t.innerText;
    (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(function () {
      var o = b.textContent; b.textContent = "Copied ✓"; setTimeout(function () { b.textContent = o; }, 1600);
    }).catch(function () { var r = document.createRange(); r.selectNodeContents(t); var s = getSelection(); s.removeAllRanges(); s.addRange(r); });
  });
})();
