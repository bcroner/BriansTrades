# The $10.0K handyman trailer, version 0.1

One person, one small trailer, and the tools for everyday home repair.

| | |
|---|---|
| Upfront at list prices, with 8% tax | **$9,940.32**: $59.68 under the ceiling |
| Upfront at the lowest prices found | $9,046.92: $953.08 under |
| Monthly ceiling | $3,333.33 |
| Monthly running cost, with reserve | $2,086, leaving **$1,247 for new equipment** |
| Paid work needed to cover running cost | 26 to 42 hours a month |
| Trailer when towed | About 1,980 lb |

Totals come from [`data/tier-10k.json`](../data/tier-10k.json) and `python3 tools/tier.py`. **A vehicle with a hitch and a phone are assumed.** Trailer delivery, registration, business registration and any license fees are not included.

## 1. Equipment

| Item | List | Found | Job |
|---|---|---|---|
| [5 × 8 ft enclosed trailer](https://bosscargotrailers.com/product/titanium-cargo-5x8-single-axle-black-enclosed-cargo-trailer/) | $3,150.00 | $3,150.00 | Locked storage and mobile workshop |
| [Milwaukee M18 FUEL 7-tool kit](https://www.ohiopowertool.com/milwaukee-tools-3697-27) | $1,249.00 | [$799.00](https://eboltsupply.com/products/m18-fuel-7-tool-combo-kit) | Hammer drill, two impact tools, two saws, grinder, light |
| [DeWalt DWS780 miter saw](https://www.dealnews.com/products/De-Walt/De-Walt-12-Double-Bevel-Sliding-Compound-Miter-Saw/487075.html) | $649.00 | $449.00 | Trim, framing and deck boards |
| [DeWalt DWE7491RS table saw](https://www.basketprice.com/p/dewalt-table-saw-10-inch-with-foldable-rolling-table-saw-b00f2cgxgg) | $699.00 | $699.00 | Long cuts in boards and sheets |
| [Bosch VAC090AH extractor](https://www.popularwoodworking.com/toolreviews/dust-extractor-showdown/) | $649.00 | [$539.00](https://protablesawreviews.com/best-shop-vac-for-dust-collection/) | Fine dust in occupied homes |
| [Werner 22 ft leveling ladder](https://www.homedepot.com/p/Werner-22-ft-Reach-Aluminum-5-in-1-Multi-Position-Pro-Ladder-with-Built-in-Leveling-375-lb-Load-Capacity-Type-IAA-Duty-MT-22IAAL/325180097) | $319.00 | $299.00 | Stairs, ceilings, one-story outside work |
| [Milwaukee multi-tool](https://www.walmart.com/ip/Milwaukee-M18-18V-Fuel-Oscillating-Multi-Tool-Brushless-Cordless-Lithium-Ion-2836-20/525054612) | $249.00 | $201.78 | Cuts in tight places |
| **Named equipment** | **$6,964.00** | **$6,136.78** | |
| Allowances, below | $2,240.00 | $2,240.00 | Not quotes |
| Sales tax, 8% assumed | $736.32 | $670.14 | |
| **Total** | **$9,940.32** | **$9,046.92** | |

"Found" prices came from a web search, not a cart. The miter saw price is a November sale that may have ended, and the $799 kit price is from one smaller seller. The plan fits without either.

<details>
<summary><b>Allowances: $2,240</b></summary>

| Item | Allowance |
|---|---|
| Hand tools: levels, squares, pliers, wrenches, pry bars | $420 |
| Cordless finish nailer | $250 |
| Drywall, tile and paint tools | $240 |
| Laser level, stud finder, moisture meter | $180 |
| Plumbing hand tools, drain and toilet augers | $160 |
| Corded rotary hammer for masonry | $150 |
| Two spare batteries | $150 |
| Blades, bits and abrasives | $150 |
| Trailer shelves, tie-downs, hitch and door locks | $150 |
| Voltage testers, meter, wire tools | $130 |
| Respirator, eye, ear and hand protection, hard hat | $110 |
| Extinguisher, first-aid kit | $80 |
| Drop cloths, plastic sheeting, HEPA bags | $70 |
</details>

**Weight:** about 940 lb of tools and materials against a 1,950 lb limit. Much of that is estimated, so weigh it loaded, and check the vehicle's tow and tongue ratings first.

## 2. What it can do

| Takes | Refers up |
|---|---|
| Shelves, TV mounts, furniture assembly, grab bars | New circuits, panels, rewiring |
| Drywall patches, painting, caulk, weatherstrip | Gas lines, water heaters, heating and air |
| Interior doors, trim, stock cabinets | Roofs, and anything above one story outside |
| Faucets, toilets, clogged drains | Walls that hold up the house, foundations |
| Tile, fence, gate and deck-board repairs | Windows, new decks, remodels, additions |
| One-story gutters | Asbestos, mold and lead removal |

Steps, tools and prices for all 16 jobs: [GUIDES.md](GUIDES.md). Fence posts and gutters need about $150 of extra tools, bought from the first month's equipment money.

## 3. When a license is needed

**California** lets an unlicensed person take a job only if **all** of these are true:

- The whole job, labor and materials, is [under $1,000](https://www.cslb.ca.gov/Resources/IndustryBulletins/2024/AB%202622%20Implementation.FINAL.pdf).
- It needs no building permit.
- Nobody else is paid to help.
- It is [not part of a larger project](https://dir.ca.gov/dosh/dosh_publications/Domestic-Svc-for-Homeowners-fs.pdf).

Other states and some cities differ. Advertising as a contractor without a license is not allowed.

**Homes built before 1978** may have lead paint. Anyone paid to disturb [more than 6 sq ft of paint in a room, or 20 sq ft outside](https://www.epa.gov/node/255903), needs EPA lead certification and lead-safe methods. [Window replacement and demolition](https://www.epa.gov/system/files/documents/2026-05/small-entity-compliance-guide-supplement-for-versions-before-2026.pdf) always count, however small.

```
$ python3 tools/job.py drywall_patch --price 350 --built 1962 --inside 12
Patch drywall: $10.0K level
EPA lead certification needed: 12 sq ft of paint disturbed in one room, limit 6
The $10.0K trailer must not take it as described.
```

**[Proposed]** Get lead certification in the first few months. It opens up a large share of older homes.

## 4. Monthly budget

| | |
|---|---|
| Materials bought ahead for jobs (allowance) | $900 |
| [Insurance: liability, commercial auto, tools](https://www.moneygeek.com/insurance/business/contractor/handyman/cost/) | $440 |
| Fuel (allowance) | $250 |
| Screws, caulk, blades, bags (allowance) | $150 |
| Dump fees (allowance) | $80 |
| Maintenance and repairs (allowance) | $60 |
| Phone, invoicing, AGI assistant (allowance) | $60 |
| Battery charging (allowance) | $10 |
| Replacement reserve | $136 |
| **Left for new equipment** | **$1,247** |

Solo handymen typically charge [$50 to $80 an hour](https://www.housecallpro.com/resources/how-to-price-handyman-jobs/). At those rates, 26 to 42 paid hours cover the running cost. Everything after that pays the worker, before taxes. Travel, quotes and shopping are unpaid time.

## 5. AGI assistant [proposed]

Runs on the phone, with no robot at this level.

- **Does:** identifies the problem from photos, drafts the quote, lists parts, shows the steps, runs the job check.
- **Does not:** decide that wiring is dead, that a wall is safe to cut, or that paint is lead-free. A person tests those with instruments.

## 6. Safety

1. **Electricity:** breaker off, then test, and test the tester. Never work on a live circuit.
2. **Before cutting a wall:** check for wires, pipes and studs, and shut off what might be hit.
3. **Ladder:** on firm, level ground, three points of contact, never the top steps.
4. **Table saw:** guard and riving knife on, push stick used, no gloves.
5. **Dust:** extractor on for sanding, and for cutting tile or masonry use water or the extractor plus a respirator.
6. **Possible asbestos:** old popcorn ceilings, floor tile and pipe wrap are left alone until a lab has tested them.
7. **Gas smell:** everyone out, then call the gas company from outside.
8. **Towing:** heavy tools low and slightly ahead of the axle, everything strapped, lights and chains checked every trip.

## 7. Version 0.1 is accepted when

- [ ] A live cart with real tax and delivery is at or under $10,000.
- [ ] The loaded trailer is weighed and is within the trailer's and vehicle's limits.
- [ ] Insurance is quoted for the actual city and work.
- [ ] Ten different level 1 jobs are finished without a missing tool.
- [ ] One month of receipts is at or under $3,333.
