#!/usr/bin/env python3
"""Mural CTAs are now quote requests (no Payment Links).

  python3 scripts/apply_mural_links.py --check

Delegates writes to migrate_quote_forms.py.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIECES = ROOT / "pieces"


def check() -> int:
    bad = []
    for page in sorted(PIECES.glob("*.html")):
        text = page.read_text(encoding="utf-8")
        if "buy.stripe.com" in text:
            bad.append(f"{page.name}: Stripe URL")
        if "formsubmit.co/4497ee41a1200e746e967998473d21da" not in text:
            bad.append(f"{page.name}: missing quote FormSubmit endpoint")
        if "mural" not in text.lower() and "wall mural" not in text.lower():
            # soft: mural note expected on piece pages
            if "mural-note" not in text:
                bad.append(f"{page.name}: missing mural note")
    if bad:
        print("FAIL")
        for b in bad:
            print(" ", b)
        return 1
    print(f"OK: mural copy + quote forms on {len(list(PIECES.glob('*.html')))} pieces")
    return 0


def main() -> int:
    if "--write" in sys.argv:
        return subprocess.call([sys.executable, str(ROOT / "scripts" / "migrate_quote_forms.py")])
    return check()


if __name__ == "__main__":
    raise SystemExit(main())
