"""Synthetic unit tests for rule_offset (excluded from lab precision/recall metrics)."""

import importlib.util
from pathlib import Path
from types import SimpleNamespace
import unittest

import numpy as np

spec = importlib.util.spec_from_file_location("minh_offset", Path(__file__).with_name("rule_offset.py"))
rule = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rule)


def make_box(**changes):
    return dict(
        dict(id="1", cls="Car", x=0.0, y=0.0, z=0.75, l=4.0, w=2.0, h=1.5, yaw=0.0),
        **changes,
    )


def make_ctx(points):
    arr = np.asarray(points, dtype=float)
    return SimpleNamespace(points_in_box=lambda _box: arr)


class OffsetTests(unittest.TestCase):
    def test_centered_cluster_is_not_flagged(self):
        pts = np.column_stack([
            np.linspace(-1.5, 1.5, 30),
            np.linspace(-0.5, 0.5, 30),
            np.full(30, 0.8),
            np.zeros(30),
        ])
        self.assertEqual(rule.rule_offset(make_box(), make_ctx(pts)), [])

    def test_cluster_shifted_to_front_edge_flags_e7(self):
        pts = np.column_stack([
            np.linspace(1.0, 1.8, 30),
            np.linspace(-0.3, 0.3, 30),
            np.full(30, 0.8),
            np.zeros(30),
        ])
        self.assertEqual(rule.rule_offset(make_box(), make_ctx(pts)), ["E7"])

    def test_sparse_cluster_under_threshold_is_not_flagged(self):
        pts = np.column_stack([
            np.linspace(1.0, 1.8, 10),
            np.zeros(10),
            np.full(10, 0.8),
            np.zeros(10),
        ])
        self.assertEqual(rule.rule_offset(make_box(), make_ctx(pts)), [])

    def test_ground_points_alone_do_not_trigger(self):
        pts = np.column_stack([
            np.linspace(1.0, 1.8, 30),
            np.zeros(30),
            np.full(30, 0.1),
            np.zeros(30),
        ])
        self.assertEqual(rule.rule_offset(make_box(), make_ctx(pts)), [])


if __name__ == "__main__":
    unittest.main()
