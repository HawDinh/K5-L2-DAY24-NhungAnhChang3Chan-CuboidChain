"""Synthetic geometry checks, deliberately excluded from lab accuracy metrics."""

import importlib.util
import math
from pathlib import Path
from types import SimpleNamespace
import unittest

spec = importlib.util.spec_from_file_location("van_duplicate", Path(__file__).with_name("rule_duplicate.py"))
rule = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rule)


def box(ident, **changes):
    return dict(dict(id=ident, cls="Car", x=0.0, y=0.0, z=0.0,
                     l=4.0, w=2.0, h=1.5, yaw=0.0), **changes)


class DuplicateGeometryTests(unittest.TestCase):
    def test_near_identical_boxes_raise_review_flag(self):
        first, second = box("a"), box("b", x=0.1)
        self.assertEqual(rule.rule_duplicate(first, SimpleNamespace(boxes=[first, second])), ["E6"])

    def test_touching_neighbors_are_not_duplicates(self):
        first, second = box("a"), box("b", y=2.0)
        self.assertEqual(rule.rule_duplicate(first, SimpleNamespace(boxes=[first, second])), [])

    def test_stacked_geometry_is_not_a_duplicate(self):
        first, second = box("a"), box("b", z=3.0)
        self.assertEqual(rule.rule_duplicate(first, SimpleNamespace(boxes=[first, second])), [])

    def test_half_turn_preserves_geometric_overlap(self):
        self.assertAlmostEqual(rule._bev_iou(box("a"), box("b", yaw=math.pi)), 1.0)

    def test_crossing_boxes_below_threshold_are_not_flagged(self):
        first, second = box("a"), box("b", yaw=math.pi / 2)
        self.assertAlmostEqual(rule._bev_iou(first, second), 1 / 3)
        self.assertEqual(rule.rule_duplicate(first, SimpleNamespace(boxes=[first, second])), [])

    def test_class_conflict_is_left_for_separate_review(self):
        first, second = box("a"), box("b", cls="Truck")
        self.assertEqual(rule.rule_duplicate(first, SimpleNamespace(boxes=[first, second])), [])


if __name__ == "__main__":
    unittest.main()
