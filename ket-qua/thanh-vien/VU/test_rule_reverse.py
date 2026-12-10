"""Synthetic unit tests for rule_reverse (excluded from lab precision/recall metrics)."""

import importlib.util
import math
from pathlib import Path
from types import SimpleNamespace
import unittest

spec = importlib.util.spec_from_file_location("vu_reverse", Path(__file__).with_name("rule_reverse.py"))
rule = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rule)


def box(ident, **changes):
    return dict(
        dict(id=ident, cls="Car", x=0.0, y=0.0, z=0.0, l=4.5, w=1.9, h=1.5, yaw=0.0),
        **changes,
    )


class ReverseHeadingTests(unittest.TestCase):
    def test_reversed_box_against_two_same_lane_neighbors_flags_e1(self):
        target = box("a", x=10.0, yaw=math.pi)
        n1 = box("b", x=0.0, y=0.5, yaw=0.0)
        n2 = box("c", x=20.0, y=-0.4, yaw=0.05)
        self.assertEqual(rule.rule_reverse(target, SimpleNamespace(boxes=[target, n1, n2])), ["E1"])

    def test_single_opposing_neighbor_is_not_flagged(self):
        target = box("a", x=10.0, yaw=math.pi)
        n1 = box("b", x=0.0, yaw=0.0)
        self.assertEqual(rule.rule_reverse(target, SimpleNamespace(boxes=[target, n1])), [])

    def test_tie_between_same_and_opposite_is_not_flagged(self):
        target = box("a", x=10.0, yaw=math.pi)
        same1 = box("s1", x=5.0, yaw=math.pi)
        same2 = box("s2", x=15.0, yaw=math.pi)
        opp1 = box("o1", x=0.0, yaw=0.0)
        opp2 = box("o2", x=20.0, yaw=0.0)
        self.assertEqual(
            rule.rule_reverse(target, SimpleNamespace(boxes=[target, same1, same2, opp1, opp2])),
            [],
        )

    def test_adjacent_opposite_lane_beyond_lateral_corridor_is_ignored(self):
        target = box("a", x=10.0, y=0.0, yaw=math.pi)
        n1 = box("b", x=0.0, y=4.0, yaw=0.0)
        n2 = box("c", x=20.0, y=4.0, yaw=0.0)
        self.assertEqual(rule.rule_reverse(target, SimpleNamespace(boxes=[target, n1, n2])), [])

    def test_distant_neighbor_beyond_longitudinal_window_is_ignored(self):
        target = box("a", x=0.0, yaw=math.pi)
        n1 = box("b", x=10.0, yaw=0.0)
        n2 = box("c", x=30.0, yaw=0.0)
        self.assertEqual(rule.rule_reverse(target, SimpleNamespace(boxes=[target, n1, n2])), [])

    def test_pedestrian_is_never_flagged(self):
        ped = box("p", cls="Pedestrian", x=10.0, l=0.6, w=0.6, h=1.7, yaw=math.pi)
        n1 = box("b", x=0.0, yaw=0.0)
        n2 = box("c", x=20.0, yaw=0.0)
        self.assertEqual(rule.rule_reverse(ped, SimpleNamespace(boxes=[ped, n1, n2])), [])

    def test_crossing_vehicles_at_right_angle_are_ignored(self):
        target = box("a", x=10.0, yaw=0.0)
        n1 = box("b", x=0.0, yaw=math.pi / 2)
        n2 = box("c", x=20.0, yaw=-math.pi / 2)
        self.assertEqual(rule.rule_reverse(target, SimpleNamespace(boxes=[target, n1, n2])), [])

    def test_yaw_wraparound_near_two_pi_matches_zero(self):
        target = box("a", x=10.0, yaw=math.tau - 0.05)
        n1 = box("b", x=0.0, yaw=0.05)
        n2 = box("c", x=20.0, yaw=0.0)
        self.assertEqual(rule.rule_reverse(target, SimpleNamespace(boxes=[target, n1, n2])), [])


if __name__ == "__main__":
    unittest.main()
