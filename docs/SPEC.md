# BriansTrades specification, version 0.1

**Status: draft.** The $10.0K level is worked out in [TIER-10K.md](TIER-10K.md). The others are outlines. Text marked **[proposed]** is a suggestion that needs the owner's yes or no.

## 1. Rules common to every level

| Rule | Meaning |
|---|---|
| Upfront ceiling | The level's price: tools, vehicles, equipment and sales tax |
| Monthly ceiling **[proposed]** | One third of upfront, as in the sibling projects: materials, insurance, fuel, repairs and new equipment |
| Each level adds | Every level can do everything below it |
| Check before work **[proposed]** | `tools/job.py` runs on every job before a price is given |
| Refer up **[proposed]** | A job that is too big goes to the next level. It is never split into small ones to dodge a rule |
| Robots **[proposed]** | People do the work at first. [Grab-a-Bot](https://github.com/bcroner/GrabABot) robots start with carrying and cleanup, then demolition, drywall and painting |
| Payment **[proposed]** | [NOMGR](https://github.com/bcroner/NOMGR) credits, as in [BriansManufacturing](https://github.com/bcroner/BriansManufacturing/blob/main/docs/ORDERS.md) |

## 2. The five levels

| Level | Upfront | Monthly | Who | Takes on |
|---|---|---|---|---|
| 1 | $10.0K | $3,333 | One person | Repairs and small installs, usually under a day |
| 2 | $1.00M | $333,333 | Licensed contractor, about four crews | Permitted work, up to a whole house |
| 3 | $100M | $33.3M | Construction company | Mid-rise, commercial, schools, neighborhoods |
| 4 | $10.0B | $3.33B | National builder | Towers, hospitals, plants, bridges |
| 5 | $1.00T | $333B | Network of builders | Cities and national infrastructure |

## 3. What the upper prices really buy

If each level spent its full monthly ceiling for a year:

| Level | A year of spending | Compared with |
|---|---|---|
| 2 | $4M | About 9 average new houses, at [$428,215 each](https://designestimation.com/cost-per-square-foot-to-build-a-house/) without land |
| 3 | $400M | About 930 houses |
| 4 | $40B | 1.4 times the 2025 revenue of [Turner, the largest US contractor](https://www.constructiondive.com/news/top-commercial-contractors-revenue-2026-enr/820930/) |
| 5 | $4T | 6 times the [combined revenue of the 400 largest US contractors](https://www.constructionplacements.com/construction-companies-in-the-united-states/) |

**Full construction company capability arrives at $100M.** The $10.0B level is already larger than any US contractor. The $1.00T level is larger than the industry, so it cannot simply hire more builders: trained people, robots, materials and approved land would run out before money did.

**[Proposed]** From $100M up, treat the price as a program: many regional companies sharing factories, training and designs, plus the projects they build. The monthly figure is a limit, not a target.

## 4. Level 1: $10.0K, the handyman trailer

A 5 × 8 ft enclosed trailer with the tools for everyday home repair, pulled by a vehicle the owner already has. Full detail: [TIER-10K.md](TIER-10K.md).

## 5. Level 2: $1.00M, the licensed contractor

The big step is legal as much as financial: this is the first level that can pull permits, hire people and take jobs of $1,000 or more in California.

| Budget sketch | |
|---|---|
| [Bobcat T66 track loader](https://www.sancoequipment.com/NEW-Inventory-2026-Bobcat-Compact-Track-Loader-Compact-Track-Loaders-T66-Sanco-Equipment-18494337) | $83,332 |
| [Bobcat E35 mini excavator](https://www.bobcat.com/na/en/equipment/excavators/compact-excavators/e35) | $58,197 |
| Four crew vehicles; dump truck and trailers | $370,000 |
| Tools and kits for framing, roofing, concrete, drywall, electrical, plumbing, HVAC | $130,000 |
| Scaffolding, shoring and fall protection | $60,000 |
| Machine attachments, layout tools, computers, generators and pumps | $135,000 |
| Sales tax at 8% | $66,922 |
| Left for deposits, bonds and first payroll | $96,549 |

Only the two Bobcats use published prices. The rest are allowances in [`data/tier-1m.json`](../data/tier-1m.json). **A yard or shop building is not included.**

- **License:** a general building license, plus licensed electrical, plumbing and HVAC people or subcontractors.
- **First product [proposed]:** one standard backyard home, built repeatedly. Repetition is what makes robots and factory-made panels pay off.
- **Main risk:** cash. One average house costs more than a full month's ceiling, so customer payments must arrive as each stage finishes.

## 6. Level 3: $100M, the construction company

- **Adds:** design and engineering, project managers, tower cranes, concrete and steel crews, a safety department.
- **Panel plant [proposed]:** a factory making walls, floors, roof trusses and bathroom pods, using [BriansManufacturing](https://github.com/bcroner/BriansManufacturing) machines.
- **Natural first customers [proposed]:** the sibling projects' own $100M sites, such as a BriansManufacturing neighborhood facility, a SophiesBakeries restaurant or a [BriansHealthcareStuff](https://github.com/bcroner/BriansHealthcareStuff) clinic.
- **Limit:** large projects usually require bonds, and bond companies look for a record of finished work. That takes years to earn.

## 7. Level 4: $10.0B, the national builder

- **Adds:** heavy civil work, tunneling, marine work, industrial plants, its own cement, steel fabrication and equipment fleet.
- **Builds:** high-rises, regional hospitals, car plants, chip fabs, major bridges.
- **Growth:** the quickest route is buying several established regional companies and keeping their licensed people.

## 8. Level 5: $1.00T, and beyond

- **Builds:** new cities with housing, water, power, transit, schools and hospitals designed together; national rail; grid and water renewal.
- **Trains:** trade schools big enough to supply its own workforce.
- **Publishes:** every design and method, tested down to the $10.0K trailer.
- **Needs public consent:** land, routes and environmental approval are not for sale at any price.

## 9. Safety at every level

Construction accounted for about 1 in 5 US workplace deaths in 2023, and [38.5% of those were falls, slips and trips](https://www.bls.gov/opub/ted/2025/fatal-falls-in-the-construction-industry-in-2023.htm).

1. **Heights:** fall protection from 6 ft up. No roof work at level 1.
2. **Power, gas and water:** shut off, locked and tested before opening anything.
3. **Digging:** utilities marked first by calling 811, even for a fence post.
4. **Old buildings:** lead and asbestos questions are settled before anything is cut, sanded or torn out.
5. **Robots [proposed]:** a separate, simple safety system stops the machine if a person steps into its work area. The AGI cannot override it.
6. **Anyone may stop a job**, and no one is penalized for it.

## 10. Decisions needed

1. **Monthly ceiling:** one third of upfront, as in the siblings?
2. **Upper levels:** a program of many companies **[proposed]**, or one company per price?
3. **First location:** the job checker uses California's rules. Is that where this starts?
4. **People or robots:** human crews with robots joining in stages **[proposed]**, or robots only, as in BriansHealthcareStuff?
5. **Payment:** NOMGR credits only, or dollars too? Lumber, insurance and permits cost dollars today.
6. **First $1.00M product:** a standard backyard home **[proposed]**?

## 11. Road to version 0.2

1. Settle section 10.
2. Price a real cart for the $10.0K trailer and weigh it loaded.
3. Do ten small jobs and record hours, materials and what was missing.
4. Have a licensed tradesperson review the drafted [guides](GUIDES.md), then correct their hours and costs from the ten jobs.
5. Get real quotes for the $1.00M list.
