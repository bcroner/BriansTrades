#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Write docs/GUIDES.md from data/guides.json. Run after editing the data."""
import os
import job, quote
from tier import ROOT, load

PATH = os.path.join(ROOT, "docs", "GUIDES.md")

def build():
    G, JOBS, kit = quote.G, quote.JOBS, load("kit.json")
    rng = lambda v, pre="": f"{pre}{v[0]:g} to {pre}{v[1]:g}"
    o = ["# Guides for the 16 handyman jobs, version 0.2", "",
      "*Generated from [`data/guides.json`](../data/guides.json) by `python3 tools/guide.py`. Edit the data, not this page.*", "",
      "**Status: draft.** These have not yet been tried on real jobs, or reviewed by a licensed tradesperson. Hours and material costs are planning estimates. The product maker's instructions and local code come first where they differ.", "",
      "## Every job", "",
      "1. Look at the job, or photos of it, before giving a price.",
      "2. Run `tools/quote.py`. It adds up the price and checks the license and lead rules.",
      "3. Put the price, the work and what is not included in writing.",
      "4. If a **stop** item appears, stop, make it safe, show the customer, and refer it up.",
      "5. Photograph before and after, and clean up.", "",
      "## Prices", "",
      f"Low is the fewest hours at ${quote.RATE['low']} an hour, high is the most hours at ${quote.RATE['high']}, both with materials and a {G['minimum_hours']}-hour minimum.", "",
      "| Job | Hours | Materials | Price | Under $1,000? |", "|---|---|---|---|---|"]
    for k, g in G["guides"].items():
        lo, hi = quote.span(k); n = JOBS[k]["name"]
        ok = "Yes" if hi < job.LIMIT else f"**Only up to about {int(quote.longest(k) * 2) / 2:g} hours** at the high rate"
        o.append(f"| [{n}](#{anchor(n)}) | {rng(g['hours'])} | {rng(g['materials'], '$')} | ${lo:,.0f} to ${hi:,.0f} | {ok} |")
    over = [JOBS[k]["name"].lower() for k in G["guides"] if quote.span(k)[1] >= job.LIMIT]
    o += ["", f"**Watch these {len(over)}:** {'; '.join(over)}. A larger version crosses California's limit, and then needs a license. Splitting it into smaller bills does not help.", "",
      "**Not in the trailer yet:** " + " and ".join(f"{t} (about ${c})" for t, c in kit["first_month"].items()) + ". Buy them from the first month's equipment money. Until then, skip gutters and fence posts."]
    for k, g in G["guides"].items():
        o += ["", f"## {JOBS[k]['name']}", "",
          f"**Time:** {rng(g['hours'])} hours. **Tools:** {', '.join(g['tools'])}. **Supplies:** {'; '.join(g['supplies'])}.", "",
          "**Before you quote**", ""] + [f"- {x}" for x in g["before"]] + ["", "**Steps**", ""]
        o += [f"{i}. {x}" for i, x in enumerate(g["steps"], 1)]
        o += ["", f"**Done when:** {g['check']}", "", "**Stop if**", ""] + [f"- {x}" for x in g["stop"]]
        if g["refs"]: o += ["", "Reference: " + ", ".join(f"[{t}]({u})" for t, u in (G["refs"][r] for r in g["refs"]))]
    return "\n".join(o) + "\n"

def anchor(s):
    return "".join(c for c in s.lower().replace(" ", "-") if c.isalnum() or c == "-")

if __name__ == "__main__":
    with open(PATH, "w") as f: f.write(build())
    print("wrote docs/GUIDES.md")
