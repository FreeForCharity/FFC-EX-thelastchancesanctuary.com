#!/usr/bin/env python3
"""Add the charity's legal details to the footer on every page.

Facts come from the IRS record (ProPublica, EIN 26-4586244, Form 990-EZ
for 2025) and Petfinder, which lists the group as "BBTLCS/dba The Last
Chance Sanctuary". City and state only, per FFC's footer address rule.
"""
import pathlib

MARK = "<!-- legal-details -->"
LINE = (
    MARK + '<p style="margin:0 0 6px;">The Last Chance Sanctuary is the trade name of '
    "Biker Bills Tigger Land Cat Sanctuary Inc, a volunteer-run 501(c)(3) nonprofit "
    "in Melbourne, Florida (Brevard County). EIN 26-4586244. "
    "Donations are tax-deductible to the extent allowed by law.</p>"
)
ANCHOR = '<footer class="ffc-attribution-footer"'

n = 0
for f in pathlib.Path(".").rglob("*.html"):
    if any(p in f.parts for p in ("node_modules", ".git")):
        continue
    t = f.read_bytes().decode("utf-8")
    if MARK in t or ANCHOR not in t:
        continue
    i = t.index(ANCHOR)
    j = t.index(">", i) + 1
    nl = "\r\n" if "\r\n" in t else "\n"
    t = t[:j] + nl + LINE + t[j:]
    f.write_bytes(t.encode("utf-8"))
    n += 1
    print(f)
print(f"updated {n} page(s)")
