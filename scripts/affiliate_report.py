#!/usr/bin/env python3
"""Retired: Stripe / Payment Link affiliate reporting.

On-site checkout was removed 1 Jan 2027. Quote requests go through FormSubmit;
payment is handled manually by invoice. This script no longer calls a payments API.

Exit 0 with a short note so old cron / docs that invoke it do not fail loudly.
"""
from __future__ import annotations

import sys


def main() -> int:
    print(
        "affiliate_report.py: disabled. "
        "No Stripe checkout remains; use email quote / invoice records instead."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
