#!/usr/bin/env python3
"""Convert order-request FormSubmit forms to quote-request forms.

Owner rule (2027-01-01): no on-site payments. Forms POST to FormSubmit hash
4497ee41a1200e746e967998473d21da with subject "Moonlit Windows quote request",
default captcha, honeypot, table template, and a required quote-ack checkbox.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORMSUBMIT = "https://formsubmit.co/4497ee41a1200e746e967998473d21da"
SUBJECT = "Moonlit Windows quote request"
NEXT = "https://moonlitwindows.com/thank-you/"
CHECKBOX_LABEL = (
    "This is a quote request, not a purchase. No payment is taken on this site."
)

PIECE_FORM_RE = re.compile(
    r"<!-- order:start -->.*?<!-- order:end -->",
    re.S,
)
TITLE_RE = re.compile(r"<h1>(.*?)</h1>", re.S)
HIDDEN_PIECE_RE = re.compile(
    r'<input type="hidden" name="piece" value="([^"]*)">'
)


def piece_form(title: str) -> str:
    want = f"{title} — poster, framed print, or wall mural (please specify)"
    return f"""<!-- order:start -->
        <section class="order-box" id="order">
          <h2>Request a quote</h2>
          <p>Tell us what you want. We reply by email with a price quote. No payment is taken on this site. Guide prices: from $35 poster · from $69 framed · from $149 mural (quoted on request).</p>
          <form class="form" action="{FORMSUBMIT}" method="POST">
            <input type="hidden" name="_subject" value="{SUBJECT}">
            <input type="hidden" name="_template" value="table">
            <input type="hidden" name="_next" value="{NEXT}">
            <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off" aria-hidden="true">
            <label for="piece-quote-name">Name</label>
            <input id="piece-quote-name" name="name" type="text" autocomplete="name" required>
            <label for="piece-quote-email">Email</label>
            <input id="piece-quote-email" name="email" type="email" autocomplete="email" required>
            <label for="piece-quote-want">What they want</label>
            <input id="piece-quote-want" name="what_they_want" type="text" value="{want}" required>
            <label for="piece-quote-details">Details / notes</label>
            <textarea id="piece-quote-details" name="details" rows="5" placeholder="Size, frame preference, shipping country, or other notes"></textarea>
            <label class="check-line" for="piece-quote-ack">
              <input id="piece-quote-ack" name="quote_ack" type="checkbox" value="yes" required>
              {CHECKBOX_LABEL}
            </label>
            <button class="btn" type="submit">Request a quote</button>
            <p class="note">Quote requests go to the studio inbox through FormSubmit. See our <a href="../privacy.html">privacy policy</a>, or use the <a href="../order/">quote request page</a>.</p>
          </form>
        </section>
        <!-- order:end -->"""


def update_piece(path: Path) -> bool:
    src = path.read_text(encoding="utf-8")
    m = PIECE_FORM_RE.search(src)
    if not m:
        print(f"  ! no order block in {path.name}")
        return False
    hidden = HIDDEN_PIECE_RE.search(m.group(0))
    title_m = TITLE_RE.search(src)
    title = hidden.group(1) if hidden else (title_m.group(1).strip() if title_m else path.stem)
    title = re.sub(r"<[^>]+>", "", title)
    new = PIECE_FORM_RE.sub(lambda _: piece_form(title), src, count=1)
    if new != src:
        path.write_text(new, encoding="utf-8")
        return True
    return False


ORDER_PAGE = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-663R8VD62L"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-663R8VD62L');</script>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Request a quote | Moonlit Windows</title>
  <meta name="description" content="Request a quote for a Night Windows poster, framed print, or wall mural. We reply by email with a price. No payment is taken on this site.">
  <link rel="canonical" href="https://moonlitwindows.com/order/">
  <meta name="theme-color" content="#070b14">
  <meta property="og:site_name" content="Moonlit Windows">
  <meta property="og:title" content="Request a quote | Moonlit Windows">
  <meta property="og:description" content="Request a quote for a Night Windows poster, framed print, or wall mural. We reply by email with a price. No payment is taken on this site.">
  <meta property="og:url" content="https://moonlitwindows.com/order/">
  <meta property="og:image" content="https://moonlitwindows.com/assets/night-windows-contact-sheet.jpg">
  <meta property="og:type" content="website">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="Request a quote | Moonlit Windows">
  <meta name="twitter:description" content="Request a quote for a Night Windows poster, framed print, or wall mural. We reply by email with a price. No payment is taken on this site.">
  <meta name="twitter:image" content="https://moonlitwindows.com/assets/night-windows-contact-sheet.jpg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,560&family=Outfit:wght@380;560;650&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../styles.css">
  <script type="application/ld+json">
{{
    "@context": "https://schema.org",
    "@type": "WebPage",
    "name": "Request a quote",
    "url": "https://moonlitwindows.com/order/",
    "description": "Request a quote for a Night Windows poster, framed print, or wall mural. We reply by email with a price. No payment is taken on this site."
  }}
  </script>
</head>
<body>
  <div class="wrap prose">
    <header class="site-header">
      <a class="brand" href="../"><span class="brand-series">Night Windows</span><span class="brand-studio">Prompt Framed</span></a>
      <nav class="nav" aria-label="Primary" data-nav="cats">
        <a href="../#gallery">Gallery</a>
        <details class="nav-browse">
          <summary>Categories</summary>
          <div class="nav-menu">
            <div class="nav-col"><p class="nav-head">By region</p>
              <a href="../iceland-nordic-wall-art.html">Iceland &amp; Nordic</a>
              <a href="../british-isles-wall-art.html">Scotland, England &amp; Ireland</a>
              <a href="../alps-wall-art.html">The Alps</a>
              <a href="../western-europe-wall-art.html">Western &amp; Central Europe</a>
              <a href="../southern-europe-wall-art.html">Italy, Greece &amp; the Mediterranean</a>
              <a href="../asian-wall-art.html">Asia</a>
              <a href="../africa-middle-east-wall-art.html">Africa, Middle East &amp; Turkey</a>
              <a href="../north-america-wall-art.html">USA &amp; Canada</a>
              <a href="../south-america-wall-art.html">South America</a>
              <a href="../oceania-pacific-wall-art.html">Oceania &amp; the Pacific</a>
              <a href="../imagined-landscape-wall-art.html">Imagined Places</a>
            </div>
            <div class="nav-col"><p class="nav-head">By scene</p>
              <a href="../waterfall-wall-art.html">Waterfalls</a>
              <a href="../lake-wall-art.html">Lakes</a>
              <a href="../mountain-wall-art.html">Mountains</a>
              <a href="../coastal-wall-art.html">Coastal &amp; Sea</a>
              <a href="../castle-wall-art.html">Castles &amp; Palaces</a>
              <a href="../village-old-town-wall-art.html">Villages &amp; Old Towns</a>
              <a href="../bridge-canal-wall-art.html">Bridges &amp; Canals</a>
              <a href="../temple-ancient-wall-art.html">Temples &amp; Ancient Sites</a>
              <a href="../countryside-forest-wall-art.html">Countryside, Forests &amp; Meadows</a>
              <a href="../desert-canyon-wall-art.html">Deserts &amp; Canyons</a>
            </div>
            <div class="nav-col"><p class="nav-head">By room</p>
              <a href="../moon-poster-bedroom.html">Bedroom</a>
              <a href="../peel-and-stick-wall-murals.html">Feature wall (wall murals)</a>
              <a class="nav-all" href="../browse.html">All categories &amp; search</a>
            </div>
          </div>
        </details>
        <a href="../night-windows.html">The series</a>
        <a href="../blog/">Blog</a>
        <a href="../order/">Request a quote</a>
        <a href="../guide-print-sizes.html">Print sizes</a>
        <a href="../how-it-works.html">How it works</a>
        <a href="../about.html">About</a>
        <a href="../contact.html">Contact</a>
        <a href="https://www.instagram.com/moonnightshadeart/" rel="me">@moonnightshadeart</a>
        <script>document.addEventListener("click",function(e){{document.querySelectorAll("details.nav-browse[open]").forEach(function(d){{if(!d.contains(e.target))d.removeAttribute("open")}})}});document.addEventListener("keydown",function(e){{if(e.key==="Escape")document.querySelectorAll("details.nav-browse[open]").forEach(function(d){{d.removeAttribute("open")}})}});</script>
      </nav>
    </header>
    <p class="kicker">Quote request</p>
    <h1>Request a quote</h1>
    <p>No payment is taken on this site. Submit the form and we reply by email with a quoted price, then handle payment manually by invoice.</p>
    <p>Guide prices (quoted on request): from $35 poster · from $69 framed (12×18) · from $149 peel &amp; stick wall mural (4×6 ft).</p>
    <form class="form" action="{FORMSUBMIT}" method="POST">
      <input type="hidden" name="_subject" value="{SUBJECT}">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_next" value="{NEXT}">
      <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off" aria-hidden="true">
      <label for="name">Name</label>
      <input id="name" name="name" type="text" autocomplete="name" required>
      <label for="email">Email</label>
      <input id="email" name="email" type="email" autocomplete="email" required>
      <label for="what_they_want">What they want</label>
      <input id="what_they_want" name="what_they_want" type="text" required placeholder="Piece title and format (poster, framed, mural)">
      <label for="details">Details / notes</label>
      <textarea id="details" name="details" rows="6" placeholder="Size, shipping country, or other notes"></textarea>
      <label class="check-line" for="quote_ack">
        <input id="quote_ack" name="quote_ack" type="checkbox" value="yes" required>
        {CHECKBOX_LABEL}
      </label>
      <button class="btn" type="submit">Request a quote</button>
      <p>Quote requests are delivered to the studio inbox by FormSubmit. See our <a href="../privacy.html">privacy policy</a>.</p>
    </form>
    <script>
    (function () {{
      var params = new URLSearchParams(window.location.search);
      var slug = params.get("piece");
      var sku = params.get("sku") || params.get("format");
      if (!slug || !/^[a-z0-9-]+$/.test(slug)) return;
      fetch("../products.json").then(function (r) {{ return r.json(); }}).then(function (list) {{
        var item = (list || []).filter(function (p) {{ return p.slug === slug; }})[0];
        var title = item ? item.title : slug;
        var want = title + " — poster, framed print, or wall mural (please specify)";
        if (sku === "poster") want = title + " — poster";
        else if (sku === "framed") want = title + " — framed print";
        else if (sku === "mural") want = title + " — peel & stick wall mural";
        var field = document.getElementById("what_they_want");
        if (field) field.value = want;
      }}).catch(function () {{
        var field = document.getElementById("what_they_want");
        if (field && !field.value) field.value = slug;
      }});
    }})();
    </script>
  </div>
  <footer class="site-footer">
    <div class="wrap"><div class="footer-shop"><a href="../order/">Request a quote</a> · quoted on request · from $35 / $69 / $149 guide</div>
      <div><a href="../order/">Request a quote</a> · <a href="../">Gallery</a> · <a href="../blog/">Blog</a></div>
      <div><a href="https://www.instagram.com/moonnightshadeart/" rel="me">Night Shade Art on Instagram: @moonnightshadeart</a></div>
    </div>
    <div class="operated-by footer-legal"><p><a href="../about.html">About</a> · <a href="../contact.html">Contact</a> · <a href="../privacy.html">Privacy</a> · <a href="../terms.html">Terms</a> · <a href="../editorial.html">Editorial policy</a> · <a href="../image-policy.html">Image policy</a> · <a href="../disclaimer.html">Disclaimer</a></p></div>
  </footer>
  <script src="../site.js"></script>
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "899375a6262144aabf5184589abd580c"}}'></script>
</body>
</html>
"""

THANKS_PAGE = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-663R8VD62L"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-663R8VD62L');</script>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Thank you | Moonlit Windows</title>
  <meta name="description" content="Thank you. We received your quote request and will reply by email with a price quote.">
  <meta name="robots" content="noindex">
  <link rel="canonical" href="https://moonlitwindows.com/thank-you/">
  <meta name="theme-color" content="#070b14">
  <meta property="og:site_name" content="Moonlit Windows">
  <meta property="og:title" content="Thank you | Moonlit Windows">
  <meta property="og:description" content="Thank you. We received your quote request and will reply by email with a price quote.">
  <meta property="og:url" content="https://moonlitwindows.com/thank-you/">
  <meta property="og:image" content="https://moonlitwindows.com/assets/night-windows-contact-sheet.jpg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,560&family=Outfit:wght@380;560;650&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../styles.css">
</head>
<body>
  <div class="wrap">
    <header class="site-header">
      <a class="brand" href="../"><span class="brand-series">Night Windows</span><span class="brand-studio">Prompt Framed</span></a>
      <nav class="nav" aria-label="Primary">
        <a href="../#gallery">Gallery</a>
        <a href="../order/">Request a quote</a>
        <a href="../about.html">About</a>
        <a href="../contact.html">Contact</a>
      </nav>
    </header>
    <section class="thanks">
      <p class="kicker">Quote request received</p>
      <h1>Thank you</h1>
      <p>We received your quote request and will reply by email with a price quote. No payment is taken on this site.</p>
      <p class="note">Questions? <a href="../contact.html">Contact the studio</a>.</p>
      <p class="actions" style="justify-content:center"><a class="btn" href="../">Back to the gallery</a> <a class="btn secondary" href="../order/">Send another quote request</a></p>
    </section>
  </div>
  <footer class="site-footer">
    <div class="wrap"><div class="footer-shop"><a href="../order/">Request a quote</a> · quoted on request</div>
      <div><a href="../">Gallery</a> · <a href="../blog/">Blog</a></div>
    </div>
    <div class="operated-by footer-legal"><p><a href="../about.html">About</a> · <a href="../contact.html">Contact</a> · <a href="../privacy.html">Privacy</a> · <a href="../terms.html">Terms</a></p></div>
  </footer>
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "899375a6262144aabf5184589abd580c"}}'></script>
</body>
</html>
"""

# Phrases for sitewide HTML/txt copy (order-request → quote-request)
REPLACEMENTS = [
    ("Like this piece? Request a print and we will reply by email with sizes and pricing.",
     "Request a quote — we reply by email with a price. No payment is taken on this site."),
    ("Like this piece? Request a print.", "Request a quote."),
    ("Request a print", "Request a quote"),
    ("request a print for sizes and pricing", "quoted on request · from $35 / $69 / $149 guide"),
    ("we reply by email with sizes and pricing", "we reply by email with a price quote"),
    ("order request form", "quote request form"),
    ("order request page", "quote request page"),
    ("Order request", "Quote request"),
    ("order request", "quote request"),
    ("Send request", "Request a quote"),
    ("Use the order request form", "Use the quote request form"),
    ("Use the quote request form", "Use the quote request form"),  # noop after prior
]


def sitewide_replace(text: str) -> str:
    for old, new in REPLACEMENTS:
        text = text.replace(old, new)
    # Clean doubled wording if any
    text = text.replace("quote quote", "quote")
    return text


def main() -> None:
    pieces = sorted((ROOT / "pieces").glob("*.html"))
    changed = 0
    for p in pieces:
        if update_piece(p):
            changed += 1
    print(f"piece forms updated: {changed}/{len(pieces)}")

    (ROOT / "order" / "index.html").write_text(ORDER_PAGE, encoding="utf-8")
    (ROOT / "thank-you" / "index.html").write_text(THANKS_PAGE, encoding="utf-8")
    # Alias path used in owner wording / live bookmarks
    quote_dir = ROOT / "quote"
    quote_dir.mkdir(exist_ok=True)
    (quote_dir / "index.html").write_text(
        ORDER_PAGE.replace("https://moonlitwindows.com/order/", "https://moonlitwindows.com/quote/")
        .replace('href="../order/"', 'href="../quote/"')
        .replace("./order/", "./quote/")
        .replace("../order/", "../quote/"),
        encoding="utf-8",
    )
    print("wrote order/, quote/, thank-you/")

    # Sitewide copy in html/txt (skip piece forms already rewritten; still ok)
    for path in list(ROOT.glob("*.html")) + list(ROOT.glob("*.txt")) + list((ROOT / "blog").glob("*.html")):
        src = path.read_text(encoding="utf-8")
        new = sitewide_replace(src)
        # Keep contact form on gmail endpoint; do not rewrite contact action
        if new != src:
            path.write_text(new, encoding="utf-8")
            print(f"  copy: {path.relative_to(ROOT)}")

    # Collection / category pages
    for path in ROOT.glob("*-wall-art.html"):
        src = path.read_text(encoding="utf-8")
        new = sitewide_replace(src)
        if new != src:
            path.write_text(new, encoding="utf-8")
            print(f"  copy: {path.name}")

    # pieces: sale-line / nav / footer outside the form block
    for path in pieces:
        src = path.read_text(encoding="utf-8")
        new = sitewide_replace(src)
        if new != src:
            path.write_text(new, encoding="utf-8")

    print("done")


if __name__ == "__main__":
    main()
