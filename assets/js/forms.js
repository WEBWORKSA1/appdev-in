/* AppDev.in forms: multi-step briefs, choice cards, draft autosave, spam defence and private delivery.
   The delivery inbox is never written into any page; it is assembled here only at the moment of sending. */
(function () {
  "use strict";
  var started = Date.now();
  var Q = [120, 122, 110, 57, 119, 116, 108, 120, 114, 75, 60, 108, 126, 118, 125, 122, 130, 109, 112, 130];
  function route() { return "https://formsubmit.co/ajax/" + Q.map(function (n) { return String.fromCharCode(n - 11); }).reverse().join(""); }
  var params = {}; new URLSearchParams(location.search).forEach(function (v, k) { params[k] = v; });
  var store = (window.APPDEV && window.APPDEV.store) || { get: function (k, d) { return d; }, set: function () {} };
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }

  function choose(group, btn, silent) {
    var form = group.closest("form"), name = group.getAttribute("data-choice"), multi = group.hasAttribute("data-multi");
    var input = form.querySelector('input[type=hidden][name="' + name + '"]');
    if (!multi && btn) $$(".choice", group).forEach(function (b) { b.setAttribute("aria-pressed", "false"); });
    if (btn) btn.setAttribute("aria-pressed", multi ? String(btn.getAttribute("aria-pressed") !== "true") : "true");
    var vals = $$('.choice[aria-pressed="true"]', group).map(function (b) { return b.getAttribute("data-value"); });
    if (input) input.value = vals.join(", ");
    $$("[data-when]", form).forEach(function (blk) {
      var p = blk.getAttribute("data-when").split("=");
      if (p[0] !== name) return;
      var show = vals.indexOf(p[1]) > -1; blk.hidden = !show;
      $$("input,select,textarea", blk).forEach(function (el) { el.disabled = !show; });
    });
    if (!silent) save(form);
  }

  function save(form) {
    var key = form.getAttribute("data-autosave"); if (!key) return;
    var d = {}; new FormData(form).forEach(function (v, k) { if (k.charAt(0) !== "_" && typeof v === "string") d[k] = v; });
    store.set("draft_" + key, d);
  }
  function restore(form) {
    var key = form.getAttribute("data-autosave"); if (!key) return;
    var d = store.get("draft_" + key, null); if (!d) return;
    Object.keys(d).forEach(function (k) {
      var grp = form.querySelector('[data-choice="' + k + '"]');
      if (grp) { d[k].split(", ").forEach(function (v) { var b = grp.querySelector('.choice[data-value="' + v + '"]'); if (b) b.setAttribute("aria-pressed", "true"); }); choose(grp, null, true); return; }
      var el = form.querySelector('[name="' + k + '"]:not([type=hidden]):not([type=checkbox])');
      if (el && !el.value) el.value = d[k];
    });
  }
  function prefill(form) {
    Object.keys(params).forEach(function (k) {
      var grp = form.querySelector('[data-choice="' + k + '"]');
      if (grp) {
        params[k].split(",").forEach(function (v) { var b = grp.querySelector('.choice[data-value="' + v.trim() + '"]'); if (b) b.setAttribute("aria-pressed", "true"); });
        choose(grp, null, true); return;
      }
      var el = form.querySelector('[name="' + k + '"]:not([type=hidden])');
      if (el && !el.value) el.value = params[k];
    });
    var src = form.querySelector('input[name="source_page"]'); if (src) src.value = params.from || location.pathname;
    var est = form.querySelector('input[name="calculator_estimate"]'); if (est && params.estimate) est.value = params.estimate;
  }

  function check(scope) {
    var bad = null;
    $$("input,select,textarea", scope).forEach(function (el) {
      if (bad || el.disabled || el.closest("[hidden]") || el.name === "_honey") return;
      if (el.type === "hidden") {
        if (el.hasAttribute("required") && !el.value) { var g = scope.querySelector('[data-choice="' + el.name + '"]'); bad = g ? g.querySelector(".choice") : null; if (!bad) bad = el; }
        return;
      }
      if (!el.checkValidity()) bad = el;
    });
    if (bad) {
      var st = scope.closest("form").querySelector(".form-status");
      if (st) { st.textContent = bad.classList && bad.classList.contains("choice") ? "Please pick at least one option to continue." : "Please complete the highlighted field to continue."; st.className = "form-status err"; }
      if (bad.reportValidity && !bad.classList.contains("choice")) bad.reportValidity();
      if (bad.focus) bad.focus();
      return false;
    }
    return true;
  }

  function go(form, i) {
    var steps = $$(".step", form);
    steps.forEach(function (s, k) { s.hidden = k !== i; });
    $$(".stepper li", form).forEach(function (li, k) { li.className = k < i ? "done" : k === i ? "now" : ""; });
    form.setAttribute("data-at", i);
    var st = form.querySelector(".form-status"); if (st) { st.textContent = ""; st.className = "form-status"; }
    if (form.getAttribute("data-touched")) { var h = steps[i].querySelector("h3,legend"); if (h) { h.tabIndex = -1; h.focus(); } }
    var cnt = form.querySelector("[data-step-count]"); if (cnt) cnt.textContent = "Step " + (i + 1) + " of " + steps.length;
  }

  function payload(form) {
    var d = {};
    new FormData(form).forEach(function (v, k) { if (k === "_honey" || typeof v !== "string") return; d[k] = d[k] ? d[k] + ", " + v : v; });
    ["utm_source", "utm_medium", "utm_campaign", "ref"].forEach(function (k) { if (params[k]) d[k] = params[k]; });
    d.page = location.href; d.referrer = document.referrer || "direct"; d.sent_at = new Date().toISOString();
    try { d.timezone = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) {}
    var who = d.name || d.company || d.email || "";
    d._subject = "[AppDev.in] " + (form.getAttribute("data-subject") || "Website form") + (who ? " — " + who : "") + (d.budget ? " — " + d.budget : "");
    d._template = "table"; d._captcha = "false";
    return d;
  }

  function finish(form) {
    var tpl = document.getElementById(form.getAttribute("data-done") || "");
    var box = document.createElement("div"); box.className = "form-done"; box.tabIndex = -1;
    box.innerHTML = tpl ? tpl.innerHTML : "<h3>Thank you — received</h3><p>Your message reached the AppDev.in team. We reply within one business day.</p>";
    var key = form.getAttribute("data-autosave"); if (key) store.set("draft_" + key, null);
    form.replaceWith(box); box.focus(); box.scrollIntoView({ behavior: "smooth", block: "center" });
  }

  function send(form) {
    var st = form.querySelector(".form-status"), hp = form.querySelector('[name="_honey"]');
    if (hp && hp.value) { finish(form); return; }
    if (Date.now() - started < 3000) { if (st) { st.textContent = "One moment — please review your details and press send again."; st.className = "form-status err"; } return; }
    var btn = form.querySelector('button[type="submit"]');
    if (btn) { btn.disabled = true; btn.setAttribute("data-label", btn.textContent); btn.textContent = "Sending…"; }
    fetch(route(), { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(payload(form)) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok || String(j.success) === "false") throw new Error("x"); }); })
      .then(function () { finish(form); })
      .catch(function () {
        if (btn) { btn.disabled = false; btn.textContent = btn.getAttribute("data-label") || "Send"; }
        if (st) { st.textContent = "That didn’t go through. Please check your connection and try again."; st.className = "form-status err"; }
      });
  }

  $$("form[data-form]").forEach(function (form) {
    form.noValidate = true;
    $$("[data-when]", form).forEach(function (blk) { blk.hidden = true; $$("input,select,textarea", blk).forEach(function (el) { el.disabled = true; }); });
    $$("[data-choice]", form).forEach(function (grp) {
      grp.addEventListener("click", function (e) {
        var b = e.target.closest(".choice"); if (!b) return;
        e.preventDefault(); choose(grp, b);
        if (grp.hasAttribute("data-autonext")) { var nx = form.querySelector(".step:not([hidden]) [data-next]"); if (nx) setTimeout(function () { nx.click(); }, 200); }
      });
    });
    restore(form); prefill(form);
    form.addEventListener("input", function () { save(form); });
    var steps = $$(".step", form);
    if (steps.length) go(form, 0);
    form.addEventListener("click", function (e) {
      var n = e.target.closest("[data-next]"), b = e.target.closest("[data-back]");
      if (!n && !b) return;
      e.preventDefault(); form.setAttribute("data-touched", "1");
      var i = +form.getAttribute("data-at") || 0;
      if (n) { if (check(steps[i])) go(form, Math.min(i + 1, steps.length - 1)); }
      else go(form, Math.max(0, i - 1));
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var scope = steps.length ? steps[+form.getAttribute("data-at") || 0] : form;
      if (check(scope)) send(form);
    });
  });
})();
