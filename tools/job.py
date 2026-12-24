#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Which level takes a job, and what has to be true before it starts.

Rules covered: California's minor-work exemption (B&P Code 7048) and the EPA
lead rule for homes built before 1978. A planning aid, not legal advice.
"""
import argparse, sys
from tier import load

LEVELS = {1: "$10.0K", 2: "$1.00M", 3: "$100M", 4: "$10.0B", 5: "$1.00T"}
LIMIT = 1000        # total price must be UNDER this
INSIDE, OUTSIDE = 6, 20   # square feet of paint: more than this is not minor

def license_reasons(job, price, helpers=False, part_of_larger=False, permit=None):
    """Reasons an unlicensed person may not take the job. Empty list = exempt."""
    r = []
    if price >= LIMIT: r.append(f"price ${price:,.0f} is not under ${LIMIT:,}, labor and materials together")
    if job["permit"] if permit is None else permit: r.append("usually needs a building permit")
    if helpers: r.append("someone else is being paid to help")
    if part_of_larger: r.append("it is part of a larger project")
    return r

def lead_reasons(job, built, inside=0, outside=0):
    """Reasons EPA lead certification is needed. built=None means unknown: treat as old."""
    if built is not None and built >= 1978: return []
    r = []
    if job.get("window"): r.append("window replacement")
    if job.get("demolition"): r.append("demolition")
    if inside > INSIDE: r.append(f"{inside:g} sq ft of paint disturbed in one room, limit {INSIDE}")
    if outside > OUTSIDE: r.append(f"{outside:g} sq ft of paint disturbed outside, limit {OUTSIDE}")
    return r

def decide(job, price, built=None, inside=0, outside=0, helpers=False, part_of_larger=False, permit=None, licensed=False, certified=False):
    lic = license_reasons(job, price, helpers, part_of_larger, permit)
    lead = lead_reasons(job, built, inside, outside)
    level = max(job["level"], 2 if lic and not licensed else 1)
    return {"level": level, "license": lic, "lead": lead,
            "go_at_10k": level == 1 and (certified or not lead)}

def main(argv=None):
    jobs = load("jobs.json")["jobs"]
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("job", nargs="?", choices=sorted(jobs), metavar="job")
    p.add_argument("--price", type=float, help="total, labor and materials")
    p.add_argument("--built", type=int, help="year the building was built; leave out if unknown")
    p.add_argument("--inside", type=float, default=0, help="sq ft of paint disturbed, worst room")
    p.add_argument("--outside", type=float, default=0, help="sq ft of paint disturbed outside")
    p.add_argument("--permit", choices=["yes", "no"], help="what the city said, if you asked")
    for f in ("helpers", "part-of-larger", "licensed", "certified"):
        p.add_argument("--" + f, action="store_true")
    a = p.parse_args(argv)
    if not a.job:
        for k, j in jobs.items():
            print(f"{LEVELS[j['level']]:>7}  {k:16s}{j['name']}{'  (permit)' if j['permit'] else ''}")
        return 0
    if a.price is None: p.error("--price is needed")
    r = decide(jobs[a.job], a.price, a.built, a.inside, a.outside, a.helpers, a.part_of_larger,
               None if a.permit is None else a.permit == "yes", a.licensed, a.certified)
    print(f"{jobs[a.job]['name']}: {LEVELS[r['level']]} level")
    if r["license"]: print(("License needed, and held: " if a.licensed else "California license needed: ") + "; ".join(r["license"]))
    if r["lead"]: print(("Lead certification needed, and held: " if a.certified else "EPA lead certification needed: ") + "; ".join(r["lead"]))
    print("The $10.0K trailer can take it." if r["go_at_10k"] else "The $10.0K trailer must not take it as described.")
    return int(not r["go_at_10k"])

if __name__ == "__main__":
    sys.exit(main())
