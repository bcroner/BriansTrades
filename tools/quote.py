#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Quote a level 1 job and run the job check on the result.

python3 tools/quote.py                  every level 1 job, low to high
python3 tools/quote.py faucet --hours 2 --materials 180 --built 1995
"""
import argparse, sys
import job
from tier import load

G = load("guides.json"); JOBS = load("jobs.json")["jobs"]; RATE = load()["rate_usd_h"]

def price(hours, materials, rate):
    return max(hours, G["minimum_hours"]) * rate + materials

def span(k):
    """Cheapest and dearest ordinary case: low hours at the low rate, high at the high."""
    g = G["guides"][k]
    return price(g["hours"][0], g["materials"][0], RATE["low"]), price(g["hours"][1], g["materials"][1], RATE["high"])

def longest(k):
    """Hours that keep the price under the limit, with high materials at the high rate."""
    return (job.LIMIT - G["guides"][k]["materials"][1]) / RATE["high"]

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("job", nargs="?", choices=sorted(G["guides"]), metavar="job")
    p.add_argument("--hours", type=float); p.add_argument("--materials", type=float)
    p.add_argument("--rate", type=float, default=(RATE["low"] + RATE["high"]) / 2)
    p.add_argument("--built", type=int); p.add_argument("--inside", type=float, default=0); p.add_argument("--outside", type=float, default=0)
    a = p.parse_args(argv)
    if not a.job:
        for k in G["guides"]:
            lo, hi = span(k)
            print(f"{JOBS[k]['name']:34s}${lo:6,.0f} to ${hi:6,.0f}{'   can reach the $1,000 limit' if hi >= job.LIMIT else ''}")
        return 0
    if a.hours is None or a.materials is None: p.error("--hours and --materials are needed")
    if min(a.hours, a.materials, a.rate) < 0: p.error("numbers cannot be negative")
    total = price(a.hours, a.materials, a.rate)
    print(f"{JOBS[a.job]['name']}: ${total:,.2f} = {max(a.hours, G['minimum_hours']):g} h at ${a.rate:g} + ${a.materials:,.2f} materials")
    r = job.decide(JOBS[a.job], total, a.built, a.inside, a.outside)
    for t, k in (("California license needed: ", "license"), ("EPA lead certification needed: ", "lead")):
        if r[k]: print(t + "; ".join(r[k]))
    print("OK to offer." if r["go_at_10k"] else "Do not offer this without the license or certification above. Do not split it.")
    return int(not r["go_at_10k"])

if __name__ == "__main__":
    sys.exit(main())
