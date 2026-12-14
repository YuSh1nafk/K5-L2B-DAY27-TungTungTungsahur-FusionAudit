import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import fusion_checks_l2 as checks


class BranchBRulesTest(unittest.TestCase):
    def context(self, rows):
        return {"seq": "sequence_test", "dir": Path("unused"), "tracks": {1: rows},
                "th": dict(checks.DEFAULTS)}

    def test_height_width_ratio_and_boundary(self):
        rows = [{"frame": 0, "h": 1.1, "w": 2.0},
                {"frame": 1, "h": 2.4, "w": 2.0},
                {"frame": 2, "h": 2.6, "w": 2.0},
                {"frame": 3, "h": 1.5, "w": 2.0}]
        result = checks.height_width_ratio(self.context(rows))
        self.assertEqual([(f["frame_from"], f["frame_to"]) for f in result], [(1, 2)])
        self.assertIn("1.30", result[0]["value"])

    def test_sustained_drop(self):
        rows = [{"frame": i, "z": 0, "h": 2} for i in range(7)]
        ctx = self.context(rows)
        counts = [100, 100, 100, 20, 20, 100, 100]
        cloud = np.array([[0.0, 0.0, 0.0]])
        with patch.object(checks, "read_pcd_xyz", return_value=cloud), \
             patch.object(checks, "points_in_box", side_effect=counts):
            result = checks.support_drop(ctx)
        self.assertEqual([(f["frame_from"], f["frame_to"]) for f in result], [(3, 4)])
        self.assertEqual(result[0]["checked"], "")

    def test_zero_baseline_is_ignored(self):
        rows = [{"frame": i, "z": 0, "h": 2} for i in range(5)]
        cloud = np.array([[0.0, 0.0, 0.0]])
        with patch.object(checks, "read_pcd_xyz", return_value=cloud), \
             patch.object(checks, "points_in_box", return_value=0):
            self.assertEqual(checks.support_drop(self.context(rows)), [])

    def test_gap_does_not_compare_nonconsecutive_frames(self):
        rows = [{"frame": i, "z": 0, "h": 2} for i in (0, 1, 2, 4, 5)]
        ctx = self.context(rows)
        cloud = np.array([[0.0, 0.0, 0.0]])
        with patch.object(checks, "read_pcd_xyz", return_value=cloud), \
             patch.object(checks, "points_in_box", side_effect=[100, 100, 100, 1, 1]):
            self.assertEqual(checks.support_drop(ctx), [])

    def test_rules_are_registered_but_not_enabled_by_default(self):
        for name in ("support_drop", "height_width_ratio"):
            self.assertIn(name, checks.RULES)
            self.assertNotIn(name, checks.DEFAULTS["rules_on"])


if __name__ == "__main__":
    unittest.main()
