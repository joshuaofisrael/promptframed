#!/usr/bin/env python3
"""Verify quote-request forms; do not emit Stripe Payment Links.

  python3 scripts/apply_quote_links.py --check

Writes nothing unless --write is passed (then delegates to migrate_quote_forms.py).
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIECES = ROOT / "pieces"
FORMSUBMIT = "https://formsubmit.co/4497ee41a1200e746e967998473d21da"
STRIPE_RE = re.compile(r"buy\.stripe\.com|js\.stripe\.com", re.I)
FORM_RE = re.compile(re.escape(FORMSUBMIT))


def check() -> int:
    bad = []
    for page in sorted(PIECES.glob("*.html")):
        text = page.read_text(encoding="utf-8")
        if STRIPE_RE.search(text):
            bad.append(f"{page.name}: Stripe payment URL still present")
        if not FORM_RE.search(text):
            bad.append(f"{page.name}: missing FormSubmit quote endpoint")
        if "quote_ack" not in text:
            bad.append(f"{page.name}: missing required quote_ack checkbox")
    for path in [ROOT / "order" / "index.html", ROOT / "quote" / "index.html"]:
        text = path.read_text(encoding="utf-8")
        if STRIPE_RE.search(text) or not FORM_RE.search(text) or "quote_ack" not in text:
            bad.append(f"{path.relative_to(ROOT)}: quote form incomplete")
    # repo-wide payment URL sweep (html/js/json)
    for path in list(ROOT.glob("*.html")) + list(ROOT.glob("*.js")) + [ROOT / "products.json"]:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        if STRIPE_RE.search(text):
            bad.append(f"{path.relative_to(ROOT)}: Stripe URL in public file")
    if bad:
        print("FAIL")
        for b in bad:
            print(" ", b)
        return 1
    print(f"OK: {len(list(PIECES.glob('*.html')))} piece quote forms + order/quote pages")
    return 0


def main() -> int:
    if "--write" in sys.argv:
        return subprocess.call([sys.executable, str(ROOT / "scripts" / "migrate_quote_forms.py")])
    if "--check" in sys.argv or len(sys.argv) == 1:
        return check()
    print("Usage: apply_quote_links.py [--check|--write]")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
