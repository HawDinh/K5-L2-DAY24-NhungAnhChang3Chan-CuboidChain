"""VU contribution: flag a vehicle/cyclist whose heading opposes >=2 same-lane neighbors (E1).

Proposal only. Minh owns integration into ket-qua/checks.py. A flag requires human
verification against camera images and does not authorize blind flipping.
"""

import math

VEHICLE_CLASSES = {"Car", "Truck", "Bus", "Cyclist"}
LONG_WINDOW_M = 25.0
LAT_CORRIDOR_M = 2.5
SAME_ANGLE_RAD = math.radians(30)
OPP_ANGLE_RAD = math.radians(150)
MIN_OPPOSING = 2


def _yaw_diff(first, second):
    diff = abs(first - second) % math.tau
    return min(diff, math.tau - diff)


def rule_reverse(box, ctx):
    """Same-lane corridor |u|<=25m, |v|<=2.5m with >=2 opposite-heading neighbors and opp>same => E1.

    Excludes Pedestrian (unconstrained walking direction) and requires at least two
    opposing aligned boxes to avoid flagging isolated two-way oncoming pairs.
    """
    if box["cls"] not in VEHICLE_CLASSES:
        return []

    cos_yaw, sin_yaw = math.cos(box["yaw"]), math.sin(box["yaw"])
    same = 0
    opposite = 0
    for other in ctx.boxes:
        if other["id"] == box["id"] or other["cls"] not in VEHICLE_CLASSES:
            continue
        dx = other["x"] - box["x"]
        dy = other["y"] - box["y"]
        longitudinal = abs(cos_yaw * dx + sin_yaw * dy)
        lateral = abs(-sin_yaw * dx + cos_yaw * dy)
        if longitudinal > LONG_WINDOW_M or lateral > LAT_CORRIDOR_M:
            continue
        diff = _yaw_diff(box["yaw"], other["yaw"])
        if diff <= SAME_ANGLE_RAD:
            same += 1
        elif diff >= OPP_ANGLE_RAD:
            opposite += 1

    if opposite >= MIN_OPPOSING and opposite > same:
        return ["E1"]
    return []
