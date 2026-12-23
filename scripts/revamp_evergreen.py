#!/usr/bin/env python3
"""Sitewide evergreen-first pass: nav, image credits, AdSense tag, quieter shop CTAs."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAV_RE = re.compile(r'<nav class="nav"[^>]*>.*?</nav>', re.S)
ADSENSE = (
    '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
    '?client=ca-pub-5681559774142917" crossorigin="anonymous"></script>'
)
GA4 = "G-663R8VD62L"
CF = "cloudflareinsights.com/beacon.min.js"

NAV_SCRIPT = (
    '<script>document.addEventListener("click",function(e){document.querySelectorAll'
    '("details.nav-browse[open]").forEach(function(d){if(!d.contains(e.target))'
    'd.removeAttribute("open")})});document.addEventListener("keydown",function(e)'
    '{if(e.key==="Escape")document.querySelectorAll("details.nav-browse[open]")'
    '.forEach(function(d){d.removeAttribute("open")})});</script>'
)


def prefix_for(path: Path) -> str:
    rel = path.relative_to(ROOT)
    depth = len(rel.parts) - 1
    return "../" * depth if depth else "./"


def nav_html(p: str) -> str:
    cats = f"""        <a href="{p}guides/">Guides</a>
        <a href="{p}#gallery">Gallery</a>
        <details class="nav-browse">
          <summary>Categories</summary>
          <div class="nav-menu">
            <div class="nav-col"><p class="nav-head">By region</p>
              <a href="{p}iceland-nordic-wall-art.html">Iceland &amp; Nordic</a>
              <a href="{p}british-isles-wall-art.html">Scotland, England &amp; Ireland</a>
              <a href="{p}alps-wall-art.html">The Alps</a>
              <a href="{p}western-europe-wall-art.html">Western &amp; Central Europe</a>
              <a href="{p}southern-europe-wall-art.html">Italy, Greece &amp; the Mediterranean</a>
              <a href="{p}asian-wall-art.html">Asia</a>
              <a href="{p}africa-middle-east-wall-art.html">Africa, Middle East &amp; Turkey</a>
              <a href="{p}north-america-wall-art.html">USA &amp; Canada</a>
              <a href="{p}south-america-wall-art.html">South America</a>
              <a href="{p}oceania-pacific-wall-art.html">Oceania &amp; the Pacific</a>
              <a href="{p}imagined-landscape-wall-art.html">Imagined Places</a>
            </div>
            <div class="nav-col"><p class="nav-head">By scene</p>
              <a href="{p}waterfall-wall-art.html">Waterfalls</a>
              <a href="{p}lake-wall-art.html">Lakes</a>
              <a href="{p}mountain-wall-art.html">Mountains</a>
              <a href="{p}coastal-wall-art.html">Coastal &amp; Sea</a>
              <a href="{p}castle-wall-art.html">Castles &amp; Palaces</a>
              <a href="{p}village-old-town-wall-art.html">Villages &amp; Old Towns</a>
              <a href="{p}bridge-canal-wall-art.html">Bridges &amp; Canals</a>
              <a href="{p}temple-ancient-wall-art.html">Temples &amp; Ancient Sites</a>
              <a href="{p}countryside-forest-wall-art.html">Countryside, Forests &amp; Meadows</a>
              <a href="{p}desert-canyon-wall-art.html">Deserts &amp; Canyons</a>
            </div>
            <div class="nav-col"><p class="nav-head">By room</p>
              <a href="{p}moon-poster-bedroom.html">Bedroom</a>
              <a href="{p}peel-and-stick-wall-murals.html">Feature wall (wall murals)</a>
              <a class="nav-all" href="{p}browse.html">All categories &amp; search</a>
            </div>
          </div>
        </details>
        <a href="{p}buy.html">Prints</a>
        <a href="{p}about.html">About</a>
        <a href="{p}contact.html">Contact</a>
        {NAV_SCRIPT}"""
    return f'<nav class="nav" aria-label="Primary" data-nav="cats">\n{cats}\n      </nav>'


def credit_href(path: Path) -> str:
    return "/image-policy/"


def rewrite_credits(text: str, path: Path) -> str:
    href = credit_href(path)
    text = re.sub(
        r'<a href="[^"]*image-policy\.html" class="image-policy-link">Image policy</a>',
        f'<a href="{href}" class="image-policy-link source-link">Source</a>',
        text,
    )
    text = re.sub(
        r'<figcaption class="img-credit">AI-generated image\.\s*<a href="[^"]*image-policy\.html">Image policy</a></figcaption>',
        f'<figcaption class="img-credit"><a href="{href}" class="source-link">Source</a></figcaption>',
        text,
    )
    text = re.sub(
        r'<a href="[^"]*image-policy\.html">AI-generated · Image policy</a>',
        f'<a href="{href}" class="source-link">Source</a>',
        text,
    )
    text = text.replace("AI-generated image. ", "")
    text = text.replace("AI-generated · Image policy", "Source")
    # Keep legal/policy pages able to discuss image creation; strip labels next to pictures.
    if path.name not in {"image-policy.html", "editorial.html", "disclosure.html", "privacy.html"}:
        text = text.replace("AI-generated", "illustration")
    return text


def add_adsense(text: str) -> str:
    if "pagead2.googlesyndication.com/pagead/js/adsbygoogle.js" in text:
        return text
    if "</head>" in text:
        return text.replace("</head>", f"{ADSENSE}</head>", 1)
    return text


def rewrite_footer_policy_links(text: str) -> str:
    text = text.replace('href="./image-policy.html"', 'href="/image-policy/"')
    text = text.replace('href="../image-policy.html"', 'href="/image-policy/"')
    text = text.replace('href="/image-policy.html"', 'href="/image-policy/"')
    text = text.replace('href="image-policy.html"', 'href="/image-policy/"')
    return text


def quiet_shop_ctas(text: str, path: Path) -> str:
    if path.name == "index.html":
        text = text.replace(
            "Want a poster? Buy at the link.",
            "See this print",
        )
    return text


def process(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    if GA4 not in original and path.name not in {"how-to-turn-chatgpt-art-into-a-framed-poster.html"}:
        # still process nav/credits if present
        pass
    text = original
    p = prefix_for(path)
    if NAV_RE.search(text):
        text = NAV_RE.sub(lambda m: nav_html(p), text, count=1)
    text = rewrite_credits(text, path)
    text = rewrite_footer_policy_links(text)
    text = quiet_shop_ctas(text, path)
    if path.suffix == ".html" and path.name != "how-to-turn-chatgpt-art-into-a-framed-poster.html":
        text = add_adsense(text)
    if text != original:
        path.write_text(text, encoding="utf-8")
        return True
    return False


def main() -> None:
    changed = 0
    for path in sorted(ROOT.rglob("*.html")):
        if ".git" in path.parts:
            continue
        if process(path):
            changed += 1
    print(f"updated {changed} html files")


if __name__ == "__main__":
    main()
