#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check the $10.0K trailer (budget, month, weight) and the size of the upper levels."""
import json, os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def load(name="tier-10k.json"):
    with open(os.path.join(ROOT, "data", name)) as f:
        return json.load(f)

def upfront(d, price="now"):
    items = sum(i[price] for i in d["items"])
    allow = sum(p for _, p, _ in d["allowances"])
    tax = (items + allow) * d["sales_tax"]
    total = items + allow + tax
    return {"named": items, "allowances": allow, "tax": tax, "total": total, "margin": d["ceiling_usd"] - total}

def reserve(d):
    """Straight-line replacement at list price plus tax, per month."""
    y = sum(i["list"] / i["life_y"] for i in d["items"]) + sum(p / life for _, p, life in d["allowances"])
    return y * (1 + d["sales_tax"]) / 12

def monthly(d):
    r = {**d["monthly_other"], "replacement reserve": reserve(d)}
    r["left for new equipment"] = d["ceiling_usd"] * d["monthly_fraction"] - sum(r.values())
    return r

def running(d):
    return sum(v for k, v in monthly(d).items() if k != "left for new equipment")

def hours_to_cover(d):
    """Paid hours a month that cover running costs, before the worker earns anything."""
    return {k: running(d) / d["rate_usd_h"][k] for k in ("low", "high")}

def weight(d):
    w = d["weight_lb"]; load_ = sum(w["load"].values())
    return {"load": load_, "spare payload": w["payload_limit"] - load_, "towed": w["trailer_empty"] + load_}

def million(d):
    sub = sum(r[1] for r in d["budget"])
    return {"subtotal": sub, "tax": sub * d["sales_tax"], "left": d["ceiling_usd"] - sub * (1 + d["sales_tax"])}

def scale(s):
    """Yearly spending each level's monthly ceiling allows, against three yardsticks."""
    out = {}
    for k, up in s["levels"].items():
        y = up / 3 * 12
        out[k] = {"yearly": y, "houses": y / s["house_usd"], "turners": y / s["turner_2025_usd"], "top400s": y / s["top400_2025_usd"]}
    return out

def main():
    d = load()
    for p in ("list", "now"):
        print(f"upfront, {p:4s}", {k: round(v, 2) for k, v in upfront(d, p).items()})
    print("\nmonthly ceiling", round(d["ceiling_usd"] * d["monthly_fraction"], 2))
    for k, v in monthly(d).items():
        print(f"  {k:48s}{v:9,.2f}")
    print(f"  {'running cost':48s}{running(d):9,.2f}")
    print("  paid hours to cover it", {k: round(v, 1) for k, v in hours_to_cover(d).items()})
    print("\nweight, lb", weight(d))
    print("$1.00M sketch", {k: round(v) for k, v in million(load("tier-1m.json")).items()})
    for k, v in scale(load("scale.json")).items():
        print(f"level {k}: ${v['yearly']:,.0f} a year = {v['houses']:,.1f} houses, {v['turners']:.2f} Turners, {v['top400s']:.2f} Top 400s")
    ok = upfront(d, "list")["margin"] >= 0 and monthly(d)["left for new equipment"] >= 0 and weight(d)["spare payload"] >= 0
    return int(not ok)

if __name__ == "__main__":
    sys.exit(main())
