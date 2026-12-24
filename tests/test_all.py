# SPDX-License-Identifier: AGPL-3.0-or-later
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import job, tier

class Money(unittest.TestCase):
    d = tier.load()
    def test_fits_even_at_list_price(self):
        for p in ("list", "now"): self.assertGreaterEqual(tier.upfront(self.d, p)["margin"], 0)
    def test_month_fits(self):
        m = tier.monthly(self.d)
        self.assertAlmostEqual(sum(m.values()), 10000 / 3, places=2)
        self.assertGreater(m["left for new equipment"], 0)
    def test_trailer_not_overloaded(self):
        self.assertGreater(tier.weight(self.d)["spare payload"], 0)
    def test_million_sketch_fits(self):
        self.assertGreater(tier.million(tier.load("tier-1m.json"))["left"], 0)

class Gate(unittest.TestCase):
    j = tier.load("jobs.json")["jobs"]
    def go(self, k, price, **kw): return job.decide(self.j[k], price, **kw)["go_at_10k"]
    def test_small_job_new_house(self): self.assertTrue(self.go("faucet", 300, built=1995))
    def test_exactly_1000_is_not_under(self):
        self.assertTrue(self.go("faucet", 999.99, built=1995)); self.assertFalse(self.go("faucet", 1000, built=1995))
    def test_permit_helper_and_split_jobs_refused(self):
        self.assertFalse(self.go("water_heater", 900, built=1995))
        self.assertFalse(self.go("faucet", 300, built=1995, permit=True))
        self.assertFalse(self.go("trim", 300, built=1995, helpers=True))
        self.assertFalse(self.go("trim", 300, built=1995, part_of_larger=True))
    def test_license_lifts_price_limit_not_capability(self):
        self.assertTrue(self.go("paint_room", 2500, built=1995, licensed=True))
        self.assertFalse(self.go("roof", 9000, built=1995, licensed=True))
    def test_lead(self):
        self.assertTrue(self.go("drywall_patch", 300, built=1950, inside=6))
        self.assertFalse(self.go("drywall_patch", 300, built=1950, inside=6.1))
        self.assertTrue(self.go("drywall_patch", 300, built=1978, inside=50))
        self.assertTrue(self.go("drywall_patch", 300, built=1950, inside=50, certified=True))
        self.assertTrue(self.go("fence_repair", 300, built=1950, outside=20))
        self.assertFalse(self.go("fence_repair", 300, built=1950, outside=21))
    def test_unknown_age_is_treated_as_old(self): self.assertFalse(self.go("drywall_patch", 300, inside=10))
    def test_window_always_counts(self): self.assertTrue(job.lead_reasons(self.j["window"], 1960))
    def test_every_level_has_jobs(self): self.assertEqual({v["level"] for v in self.j.values()}, {1, 2, 3, 4, 5})

if __name__ == "__main__": unittest.main()
