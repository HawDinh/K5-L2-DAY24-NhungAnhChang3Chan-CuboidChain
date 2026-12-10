"""MINH contribution: flag boxes whose center is shifted far from the point cluster (E7)."""

import math

MIN_BODY_POINTS = 25
GROUND_MARGIN_M = 0.35
OFFSET_RATIO = 0.2


def rule_offset(box, ctx):
    """When >=25 body points exist above ground, flag E7 if all lie >20% past center."""
    pts = ctx.points_in_box(box)
    if len(pts) < MIN_BODY_POINTS:
        return []
    z_bot = box["z"] - box["h"] / 2
    above = pts[pts[:, 2] > z_bot + GROUND_MARGIN_M]
    if len(above) < MIN_BODY_POINTS:
        return []

    dx = above[:, 0] - box["x"]
    dy = above[:, 1] - box["y"]
    cos_yaw, sin_yaw = math.cos(box["yaw"]), math.sin(box["yaw"])
    u = cos_yaw * dx + sin_yaw * dy
    v = -sin_yaw * dx + cos_yaw * dy
    if (
        float(u.max()) < -OFFSET_RATIO * box["l"]
        or float(u.min()) > OFFSET_RATIO * box["l"]
        or float(v.max()) < -OFFSET_RATIO * box["w"]
        or float(v.min()) > OFFSET_RATIO * box["w"]
    ):
        return ["E7"]
    return []
