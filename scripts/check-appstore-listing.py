#!/usr/bin/env python3
"""Check docs/appstore/listing.md against App Store Connect's character limits.

Each field in the listing sits between `<!-- field:NAME max:N -->` and
`<!-- /field -->`. App Store Connect rejects an over-long field at paste time,
usually while someone is trying to submit, so this counts them first.
Stdlib only. Exit status 1 if any field is over its limit or empty.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

LISTING = Path(__file__).resolve().parents[1] / "docs" / "appstore" / "listing.md"
FIELD = re.compile(r"<!-- field:(\w+) max:(\d+) -->\n(.*?)\n<!-- /field -->", re.S)


def main() -> int:
    text = LISTING.read_text(encoding="utf-8")
    fields = FIELD.findall(text)
    if not fields:
        print(f"no fields found in {LISTING}")
        return 1
    failed = False
    for name, limit, body in fields:
        body = body.strip()
        length, limit_n = len(body), int(limit)
        ok = 0 < length <= limit_n
        failed |= not ok
        print(f"  {'ok  ' if ok else 'FAIL'}  {name:<12} {length:>4} / {limit_n}")
        if name == "keywords" and any(not k.strip() for k in body.split(",")):
            print("  FAIL  keywords has an empty entry")
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
