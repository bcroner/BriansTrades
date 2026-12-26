# BriansTrades

Different price points for different capabilities. For the initial price point, everyday handyman capabilities, and scaling up to full construction company capabilities and beyond.

Each price level costs 100 times the one before it and can do everything below it. The levels match [SophiesBakeries](https://github.com/bcroner/SophiesBakeries) and [BriansManufacturing](https://github.com/bcroner/BriansManufacturing).

| Price | What it is | First new things it can do |
|---|---|---|
| **$10.0K** | One person with a tool trailer | Repairs, doors, trim, paint, tile, faucets, shelves |
| **$1.00M** | Licensed contractor with crews | Remodels, roofs, wiring, plumbing, heating, additions, whole houses |
| **$100M** | Full construction company | Apartments, stores, schools, clinics, neighborhoods |
| **$10.0B** | National builder | Towers, hospitals, factories, bridges |
| **$1.00T** | Beyond | New cities, national rail, power and water |

> **Status: specification draft, version 0.1.** Nothing here has been bought or built.

## Read

- [docs/SPEC.md](docs/SPEC.md): all five price levels, and the decisions still open
- [docs/TIER-10K.md](docs/TIER-10K.md): the $10.0K handyman trailer, priced
- [docs/GUIDES.md](docs/GUIDES.md): step-by-step guides and prices for its 16 jobs

## Run

Python 3, no packages needed.

```
python3 tools/tier.py                     # budget, month, trailer weight, upper-level sizes
python3 tools/job.py                      # every job and the level that takes it
python3 tools/job.py faucet --price 300 --built 1995
python3 tools/job.py drywall_patch --price 350 --built 1962 --inside 12
python3 tools/quote.py                    # price range of the 16 handyman jobs
python3 tools/quote.py faucet --hours 2 --materials 180 --built 1995
python3 tools/guide.py                    # rebuild the guides page from data/guides.json
python3 -m unittest discover -s tests
```

`tools/job.py` checks California's license exemption and the federal lead-paint rule. It is a planning aid, not legal advice.

Licensed under GNU AGPL v3.0.
