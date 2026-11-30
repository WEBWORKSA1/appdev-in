"""Shared building blocks for AppDev.in page generators (standard library only)."""
import html
import json
import re

SITE = "https://appdev.in"
NAME = "AppDev.in"
UPDATED = "2026-11-30"
UPDATED_HUMAN = "30 November 2026"
CONTACT_BAR_URL = "https://web.works/contact"

E = html.escape


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def faq(items, heading="Frequently asked questions"):
    """items: list of (question, answer_html). Returns (html, schema_dict)."""
    body = "".join(f"<details><summary>{E(q)}</summary><div>{a}</div></details>" for q, a in items)
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in items]}
    hid = slug(heading)
    return f'<section class="faq" aria-labelledby="{hid}"><h2 id="{hid}">{E(heading)}</h2>{body}</section>', schema


def inline_cta(title="Planning an app? Get matched quotes — free",
               text="Tell us what you're building in 2 minutes. We review every brief and connect you with up to three vetted teams that fit your budget.",
               href="get-quote.html", label="Get free quotes", root=""):
    return (f'<aside class="inline-cta no-print"><div><h3>{E(title)}</h3><p>{E(text)}</p></div>'
            f'<a class="btn" href="{root}{href}">{E(label)} →</a></aside>')


def side_cta(root=""):
    return (f'<div class="cta-box"><span class="eyebrow" style="color:#ffb08f">Free · No obligation</span><h3>Get your app built right</h3>'
            f'<p>Share your idea once. Receive matched proposals from vetted Indian and global app teams.</p>'
            f'<a class="btn" href="{root}get-quote.html">Start my brief →</a></div>')


def toc(items):
    lis = "".join(f'<li><a href="#{i}">{E(t)}</a></li>' for i, t in items)
    return f'<nav class="toc" aria-label="On this page"><b>On this page</b><ol>{lis}</ol></nav>'


def choice_group(name, options, multi=False, required=True, autonext=False):
    """options: list of (value, emoji, title, small)."""
    attrs = f'data-choice="{name}"' + (" data-multi" if multi else "") + (" data-autonext" if autonext else "")
    btns = "".join(
        f'<button type="button" class="choice" aria-pressed="false" data-value="{E(v)}"><span class="ce" aria-hidden="true">{e}</span>'
        f'<span><b>{E(t)}</b>{f"<small>{E(s)}</small>" if s else ""}</span></button>' for v, e, t, s in options)
    req = " required" if required else ""
    return f'<input type="hidden" name="{name}"{req}><div class="choices" role="group" {attrs}>{btns}</div>'


def hp():
    return '<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'


def consent_line(extra=""):
    return (f'<p class="consent-line">By sending, you agree to our <a href="{{ROOT}}privacy.html">privacy policy</a>{extra}. '
            'We never sell your details. You can ask us to delete them at any time.</p>')


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"
