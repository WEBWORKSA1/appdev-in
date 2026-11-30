"""Auto-refresh for AppDev.in. Runs in GitHub Actions on a schedule; standard library only.

- data/news.json      headlines + short excerpts from official platform blogs and developer communities (links to publishers)
- data/videos.json    latest videos from official and educator YouTube channels (handles resolved once, cached by channel ID)
- data/releases.json  latest stable releases of major app frameworks from GitHub release/tag feeds
- data/meta.json      counts and timestamp; sitemap.xml lastmod bumped for live pages
If a source fails, the previous data is kept so the site never goes blank.
"""
import html
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
UA = "Mozilla/5.0 (compatible; AppDevInBot/1.0; +https://appdev.in/about.html)"
ATOM = "{http://www.w3.org/2005/Atom}"

# Keep feeds on-topic and non-political.
BLOCK = re.compile(r"\b(elections?|vot(e|es|ing)|politic\w*|president\w*|prime minister|parliament|war|military|religio\w*|caste|"
                   r"gambl\w*|casino|betting|porn\w*|nsfw|crypto ?casino)\b", re.I)
MOBILE = re.compile(r"(android|ios|iphone|ipad|swift|kotlin|flutter|dart|react native|expo|mobile|app store|google play|play store|firebase|"
                    r"jetpack|compose|xcode|testflight|pwa|progressive web|app development|\bapps?\b|wear ?os|watchos|visionos|capacitor|ionic)", re.I)

FEEDS = [
    {"name": "Android Developers Blog", "urls": ["https://android-developers.googleblog.com/feeds/posts/default", "https://feeds.feedburner.com/blogspot/hsDu"], "filter": False, "topic": "Android"},
    {"name": "Apple Developer News", "urls": ["https://developer.apple.com/news/rss/news.rss"], "filter": False, "topic": "iOS"},
    {"name": "Flutter", "urls": ["https://medium.com/feed/flutter", "https://blog.flutter.dev/feed"], "filter": False, "topic": "Flutter"},
    {"name": "Kotlin Blog", "urls": ["https://blog.jetbrains.com/kotlin/feed/"], "filter": False, "topic": "Kotlin"},
    {"name": "Swift.org", "urls": ["https://www.swift.org/atom.xml", "https://swift.org/atom.xml"], "filter": False, "topic": "Swift"},
    {"name": "React Native Blog", "urls": ["https://reactnative.dev/blog/rss.xml", "https://reactnative.dev/blog/atom.xml"], "filter": False, "topic": "React Native"},
    {"name": "Expo", "urls": ["https://expo.dev/changelog/rss.xml", "https://expo.dev/blog/rss.xml", "https://blog.expo.dev/feed"], "filter": False, "topic": "React Native"},
    {"name": "Firebase Blog", "urls": ["https://firebase.blog/rss.xml", "https://firebase.googleblog.com/feeds/posts/default"], "filter": False, "topic": "Backend"},
    {"name": "Google Developers Blog", "urls": ["https://developers.googleblog.com/feeds/posts/default", "https://developers.googleblog.com/rss/"], "filter": True, "topic": ""},
    {"name": "Chrome for Developers", "urls": ["https://developer.chrome.com/static/blog/feed.xml", "https://developer.chrome.com/feeds/blog.xml"], "filter": True, "topic": "Web & PWA"},
    {"name": "DEV · Android", "urls": ["https://dev.to/feed/tag/android"], "filter": False, "topic": "Android", "max": 8},
    {"name": "DEV · Flutter", "urls": ["https://dev.to/feed/tag/flutter"], "filter": False, "topic": "Flutter", "max": 8},
    {"name": "DEV · React Native", "urls": ["https://dev.to/feed/tag/reactnative"], "filter": False, "topic": "React Native", "max": 8},
    {"name": "DEV · iOS", "urls": ["https://dev.to/feed/tag/ios"], "filter": False, "topic": "iOS", "max": 8},
]

CHANNELS = [
    {"handles": ["@AndroidDevelopers"], "name": "Android Developers", "topic": "Android", "filter": False},
    {"handles": ["@flutterdev"], "name": "Flutter", "topic": "Flutter", "filter": False},
    {"handles": ["@Firebase"], "name": "Firebase", "topic": "Backend", "filter": False},
    {"handles": ["@GoogleDevelopers"], "name": "Google for Developers", "topic": "", "filter": True},
    {"handles": ["@Kotlin", "@KotlinByJetBrains"], "name": "Kotlin by JetBrains", "topic": "Kotlin", "filter": False},
    {"handles": ["@ChromeforDevelopers", "@ChromeDevs"], "name": "Chrome for Developers", "topic": "Web & PWA", "filter": True},
    {"handles": ["@AppleDeveloper"], "name": "Apple Developer", "topic": "iOS", "filter": False},
    {"handles": ["@PhilippLackner"], "name": "Philipp Lackner", "topic": "Android", "filter": False},
    {"handles": ["@seanallen"], "name": "Sean Allen", "topic": "iOS", "filter": False},
    {"handles": ["@SwiftfulThinking"], "name": "Swiftful Thinking", "topic": "iOS", "filter": False},
    {"handles": ["@CodeWithAndrea"], "name": "Code With Andrea", "topic": "Flutter", "filter": False},
    {"handles": ["@notjustdev"], "name": "notJust.dev", "topic": "React Native", "filter": False},
    {"handles": ["@ExpoDevelopers", "@expo"], "name": "Expo", "topic": "React Native", "filter": True},
    {"handles": ["@Fireship"], "name": "Fireship", "topic": "", "filter": True},
    {"handles": ["@freecodecamp"], "name": "freeCodeCamp.org", "topic": "", "filter": True},
]

TOPICS = [("Flutter", r"flutter|dart"), ("React Native", r"react native|expo|\breact\b"), ("Kotlin", r"kotlin|kmp|multiplatform"),
          ("Android", r"android|jetpack|compose|google play|play store|wear os|gemini nano"), ("iOS", r"\bios\b|iphone|ipad|swift|xcode|app store|visionos|watchos|macos"),
          ("Web & PWA", r"pwa|progressive web|chrome|web app|javascript|css"), ("Backend", r"firebase|supabase|backend|api|database|server|cloud"),
          ("AI", r"\bai\b|gemini|llm|machine learning|\bml\b|agent|gpt|claude"), ("Business", r"monetiz|revenue|subscription|ads|marketing|aso|growth|startup")]

REPOS = [
    {"name": "Flutter", "repo": "flutter/flutter", "cat": "Cross-platform", "tag": r"^\d+\.\d+\.\d+$"},
    {"name": "Dart SDK", "repo": "dart-lang/sdk", "cat": "Language", "tag": r"^\d+\.\d+\.\d+$"},
    {"name": "React Native", "repo": "facebook/react-native", "cat": "Cross-platform", "tag": r"^v?\d+\.\d+\.\d+$"},
    {"name": "Expo", "repo": "expo/expo", "cat": "Cross-platform", "tag": r"^(sdk-)?\d+(\.\d+)*$"},
    {"name": "Kotlin", "repo": "JetBrains/kotlin", "cat": "Language", "tag": r"^v?\d+\.\d+\.\d+$"},
    {"name": "Compose Multiplatform", "repo": "JetBrains/compose-multiplatform", "cat": "Cross-platform", "tag": r"^v?\d+\.\d+\.\d+$"},
    {"name": "Swift", "repo": "swiftlang/swift", "cat": "Language", "tag": r"^swift-\d+\.\d+(\.\d+)?-RELEASE$"},
    {"name": "Capacitor", "repo": "ionic-team/capacitor", "cat": "Hybrid", "tag": r"^v?\d+\.\d+\.\d+$"},
    {"name": "Ionic Framework", "repo": "ionic-team/ionic-framework", "cat": "Hybrid", "tag": r"^v?\d+\.\d+\.\d+$"},
    {"name": "Tauri", "repo": "tauri-apps/tauri", "cat": "Desktop & mobile", "tag": r"^tauri-v\d+\.\d+\.\d+$|^v\d+\.\d+\.\d+$"},
    {"name": "TypeScript", "repo": "microsoft/TypeScript", "cat": "Language", "tag": r"^v\d+\.\d+\.\d+$"},
    {"name": "React", "repo": "facebook/react", "cat": "Web", "tag": r"^v\d+\.\d+\.\d+$"},
    {"name": "Reanimated", "repo": "software-mansion/react-native-reanimated", "cat": "Library", "tag": r"^\d+\.\d+\.\d+$"},
    {"name": "Gradle", "repo": "gradle/gradle", "cat": "Build tools", "tag": r"^v\d+\.\d+(\.\d+)?$"},
    {"name": "fastlane", "repo": "fastlane/fastlane", "cat": "Build tools", "tag": r"^\d+\.\d+\.\d+$"},
    {"name": "Supabase JS", "repo": "supabase/supabase-js", "cat": "Backend", "tag": r"^v\d+\.\d+\.\d+$"},
    {"name": "FlutterFire (core)", "repo": "firebase/flutterfire", "cat": "Backend", "tag": r"^firebase_core-v\d+\.\d+\.\d+$"},
]
PRE = re.compile(r"(alpha|beta|\brc|-rc|dev|pre|nightly|canary|snapshot|eap|m\d)", re.I)


def get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, text/html, */*",
                                               "Accept-Language": "en", "Cookie": "CONSENT=YES+1; SOCS=CAI"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def read_json(name, default):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def write_json(name, obj, pretty=False):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, **({"indent": 1} if pretty else {"separators": (",", ":")}))


def clean(s, n=None):
    s = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(s or ""))).strip()
    if n and len(s) > n:
        s = s[: n - 1].rsplit(" ", 1)[0] + "…"
    return s


def iso(d):
    if not d:
        return ""
    try:
        return parsedate_to_datetime(d).astimezone(timezone.utc).isoformat()
    except Exception:
        pass
    try:
        return datetime.fromisoformat(d.strip().replace("Z", "+00:00")).astimezone(timezone.utc).isoformat()
    except Exception:
        return ""


def topic_for(text, default=""):
    for name, pat in TOPICS:
        if re.search(pat, text, re.I):
            return name
    return default or "General"


def parse_feed(raw):
    root = ET.fromstring(raw)
    items = []
    for it in root.iter("item"):
        items.append({"title": clean(it.findtext("title")), "url": (it.findtext("link") or "").strip(),
                      "date": iso(it.findtext("pubDate") or it.findtext("{http://purl.org/dc/elements/1.1/}date")),
                      "summary": clean(it.findtext("description"), 220)})
    for e in root.iter(ATOM + "entry"):
        link = ""
        for lk in e.findall(ATOM + "link"):
            if lk.get("rel", "alternate") == "alternate":
                link = lk.get("href", "")
        items.append({"title": clean(e.findtext(ATOM + "title")), "url": link,
                      "date": iso(e.findtext(ATOM + "published") or e.findtext(ATOM + "updated")),
                      "summary": clean(e.findtext(ATOM + "summary") or e.findtext(ATOM + "content"), 220)})
    return items


def refresh_news():
    out, seen, report = [], set(), {}
    for f in FEEDS:
        got, cap = 0, f.get("max", 15)
        for url in f["urls"]:
            try:
                items = parse_feed(get(url))
            except Exception as e:
                print("news source failed:", f["name"], url, e, file=sys.stderr)
                continue
            for it in items:
                t = it["title"]
                if not t or not it["url"].startswith("http") or it["url"] in seen or BLOCK.search(t):
                    continue
                if f["filter"] and not MOBILE.search(t + " " + it["summary"]):
                    continue
                seen.add(it["url"])
                it["source"] = f["name"]
                it["topic"] = topic_for(t + " " + it["summary"], f["topic"]) if not f["topic"] else f["topic"]
                out.append(it)
                got += 1
                if got >= cap:
                    break
            if got:
                break
        report[f["name"]] = got
    out.sort(key=lambda x: x["date"], reverse=True)
    print("news by source:", report)
    return out[:150]


def resolve_channel(c, cache):
    for h in c["handles"]:
        if h in cache:
            return cache[h]
    for h in c["handles"]:
        try:
            page = get("https://www.youtube.com/" + h, timeout=25).decode("utf-8", "ignore")
        except Exception as e:
            print("handle failed:", h, e, file=sys.stderr)
            continue
        m = (re.search(r'"externalId":"(UC[\w-]{22})"', page) or re.search(r'<meta itemprop="identifier" content="(UC[\w-]{22})"', page)
             or re.search(r'channel_id=(UC[\w-]{22})', page) or re.search(r'"channelId":"(UC[\w-]{22})"', page))
        if m:
            cache[h] = m.group(1)
            return m.group(1)
    return None


def refresh_videos(old):
    ns = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
    cache = dict(old.get("ids", {}))
    vids, report = [], {}
    for c in CHANNELS:
        cid = resolve_channel(c, cache)
        if not cid:
            report[c["name"]] = "unresolved"
            continue
        try:
            root = ET.fromstring(get("https://www.youtube.com/feeds/videos.xml?channel_id=" + cid))
        except Exception as e:
            print("video feed failed:", c["name"], e, file=sys.stderr)
            report[c["name"]] = "feed failed"
            continue
        n = 0
        for entry in root.findall("a:entry", ns):
            vid = entry.findtext("yt:videoId", default="", namespaces=ns)
            title = html.unescape(entry.findtext("a:title", default="", namespaces=ns))
            link = entry.find("a:link", ns)
            href = link.get("href", "") if link is not None else ""
            if not vid or "/shorts/" in href or "#shorts" in title.lower() or BLOCK.search(title):
                continue
            if c["filter"] and not MOBILE.search(title):
                continue
            if re.match(r"\s*(live|🔴)", title, re.I):
                continue
            vids.append({"id": vid, "title": title, "channel": c["name"], "topic": c["topic"] or topic_for(title, "General"),
                         "published": entry.findtext("a:published", default="", namespaces=ns)})
            n += 1
            if n >= 6:
                break
        report[c["name"]] = n
    vids.sort(key=lambda v: v["published"], reverse=True)
    print("videos by channel:", report)
    return vids, cache


def vkey(v):
    return tuple(int(x) for x in re.findall(r"\d+", v)[:4])


def refresh_releases():
    out, report = [], {}
    for r in REPOS:
        best = None
        for kind in ("releases", "tags"):
            try:
                root = ET.fromstring(get(f"https://github.com/{r['repo']}/{kind}.atom"))
            except Exception as e:
                print("release feed failed:", r["repo"], kind, e, file=sys.stderr)
                continue
            for e in root.findall(ATOM + "entry"):
                link = ""
                for lk in e.findall(ATOM + "link"):
                    link = lk.get("href", "") or link
                tag = link.rstrip("/").rsplit("/", 1)[-1] if link else clean(e.findtext(ATOM + "title"))
                tag = urllib.request.unquote(tag)
                if PRE.search(tag) or not re.search(r["tag"], tag):
                    continue
                cand = {"name": r["name"], "repo": r["repo"], "version": re.sub(r"^(swift-|tauri-|sdk-|firebase_core-)", "", tag).replace("-RELEASE", ""),
                        "url": link or f"https://github.com/{r['repo']}/releases", "date": iso(e.findtext(ATOM + "updated")), "cat": r["cat"]}
                # Highest version wins (patch releases on older branches can be newer by date)
                if best is None or vkey(cand["version"]) > vkey(best["version"]):
                    best = cand
            if best:
                break
        report[r["name"]] = best["version"] if best else "none"
        if best:
            out.append(best)
    out.sort(key=lambda x: x["date"], reverse=True)
    print("releases:", report)
    return out


def bump_sitemap(today):
    path = os.path.join(ROOT, "sitemap.xml")
    try:
        with open(path, encoding="utf-8") as f:
            xml = f.read()
    except FileNotFoundError:
        return
    for page in ("https://appdev.in/</loc>", "https://appdev.in/news.html</loc>", "https://appdev.in/videos.html</loc>", "https://appdev.in/releases.html</loc>"):
        xml = re.sub(re.escape(page) + r"\s*<lastmod>[^<]*</lastmod>", page + "<lastmod>" + today + "</lastmod>", xml)
    with open(path, "w", encoding="utf-8") as f:
        f.write(xml)


def main():
    os.makedirs(DATA, exist_ok=True)
    now = datetime.now(timezone.utc).replace(microsecond=0)
    stamp = now.isoformat()

    old_news = read_json("news.json", {"items": []})
    news = refresh_news()
    if news:
        write_json("news.json", {"updated": stamp, "items": news})
    else:
        news = old_news.get("items", [])

    old_vids = read_json("videos.json", {"videos": []})
    vids, ids = refresh_videos(old_vids)
    if vids:
        write_json("videos.json", {"updated": stamp, "ids": ids, "videos": vids})
    else:
        vids = old_vids.get("videos", [])
        write_json("videos.json", {"updated": old_vids.get("updated"), "ids": ids or old_vids.get("ids", {}), "videos": vids})

    old_rel = read_json("releases.json", {"releases": []})
    rel = refresh_releases()
    if rel:
        known = {x["repo"] for x in rel}
        rel += [x for x in old_rel.get("releases", []) if x.get("repo") not in known]
        write_json("releases.json", {"updated": stamp, "releases": rel}, pretty=True)
    else:
        rel = old_rel.get("releases", [])

    write_json("meta.json", {"updated": stamp, "news": len(news), "videos": len(vids), "releases": len(rel)}, pretty=True)
    bump_sitemap(now.date().isoformat())
    print(f"refreshed: {len(news)} news, {len(vids)} videos, {len(rel)} releases at {stamp}")


if __name__ == "__main__":
    main()
