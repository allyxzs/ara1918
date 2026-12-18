import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from smoking_planner.core import demo_request, plan_smoke
from smoking_planner.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestSmoke(unittest.TestCase):
    def test_demo_pork_shoulder(self):
        r = plan_smoke(demo_request())
        self.assertTrue(3 < r["hours"] < 9, r["hours"])
        self.assertEqual(r["target_temp_c"], 95)
        self.assertIsNotNone(r["stall_window_h"])
        self.assertGreater(r["wood_chunks"], 2)

    def test_hotter_is_faster(self):
        slow = plan_smoke({**demo_request(), "smoker_temp_c": 100})
        fast = plan_smoke({**demo_request(), "smoker_temp_c": 140})
        self.assertLess(fast["hours"], slow["hours"])

    def test_wrap_saves_time(self):
        wrapped = plan_smoke(demo_request())
        unwrapped = plan_smoke({**demo_request(), "wrap": False})
        self.assertLess(wrapped["hours"], unwrapped["hours"])

    def test_chicken_no_stall_safe_temp(self):
        r = plan_smoke({"meat": "chicken", "weight_kg": 1.8, "smoker_temp_c": 150,
                        "wood": "apple", "rub_salt_pct": 0.8, "wrap": False})
        self.assertEqual(r["target_temp_c"], 74)
        self.assertIsNone(r["stall_window_h"])

    def test_salt_math(self):
        r = plan_smoke({**demo_request(), "weight_kg": 2.0, "rub_salt_pct": 1.0})
        self.assertAlmostEqual(r["salt_g"], 20.0)

    def test_rejects_bad_input(self):
        with self.assertRaises(ValueError):
            plan_smoke({**demo_request(), "meat": "tofu"})
        with self.assertRaises(ValueError):
            plan_smoke({**demo_request(), "wood": "pine"})
        with self.assertRaises(ValueError):
            plan_smoke({**demo_request(), "smoker_temp_c": 40})

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo", "defumacao.json"), encoding="utf-8") as fh:
            r = plan_smoke(json.load(fh))
        self.assertGreater(r["hours"], 0)

    def test_trilingual_page_and_readmes(self):
        for lang in ('"en":{', '"pt":{', '"es":{'):
            self.assertIn(lang, PAGE)
        for key in ("title", "subtitle", "hero", "results", "try", "tryhint",
                    "run", "ok", "err", "limits", "k1", "k2", "k3", "k4"):
            self.assertEqual(PAGE.count('"%s":"' % key), 3, key)
        self.assertIn("localStorage", PAGE)
        self.assertIn("ara1918-lang", PAGE)
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            self.assertIn("README.pt-BR.md", txt)
            self.assertIn("assets/demo.gif", txt)


if __name__ == "__main__":
    unittest.main()
