"""VAN contribution: flag two near-identical cuboids for human E6 review.

Proposal only. Minh owns integration into ket-qua/checks.py. A flag does not
authorize deletion. The rule cannot detect missing objects (E5).
"""

import math


def _corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    return [(box["x"] + c * u - s * v, box["y"] + s * u + c * v)
            for u, v in ((box["l"] / 2, box["w"] / 2),
                         (-box["l"] / 2, box["w"] / 2),
                         (-box["l"] / 2, -box["w"] / 2),
                         (box["l"] / 2, -box["w"] / 2))]


def _area(poly):
    return abs(sum(a[0] * b[1] - b[0] * a[1]
                   for a, b in zip(poly, poly[1:] + poly[:1]))) / 2


def _bev_iou(first, second):
    output = _corners(first)
    clipper = _corners(second)
    for a, b in zip(clipper, clipper[1:] + clipper[:1]):
        def side(p):
            return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])

        source, output = output, []
        if not source:
            break
        for p, q in zip(source, source[1:] + source[:1]):
            sp, sq = side(p), side(q)
            if (sp >= 0) != (sq >= 0):
                t = sp / (sp - sq)
                output.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
            if sq >= 0:
                output.append(q)
    intersection = _area(output) if output else 0.0
    union = first["l"] * first["w"] + second["l"] * second["w"] - intersection
    return intersection / union if union > 0 else 0.0


def rule_duplicate(box, ctx):
    """Same-class BEV IoU >= 0.8 and vertical overlap >= 0.5 => review E6.

    These thresholds deliberately prioritize obvious duplicate candidates.
    They are a script proposal, not an approved annotation guideline change.
    """
    for other in ctx.boxes:
        if other["id"] == box["id"] or other["cls"] != box["cls"]:
            continue
        if math.hypot(other["x"] - box["x"], other["y"] - box["y"]) > (
            math.hypot(box["l"], box["w"]) + math.hypot(other["l"], other["w"])
        ) / 2:
            continue
        overlap = max(0.0, min(box["z"] + box["h"] / 2, other["z"] + other["h"] / 2)
                      - max(box["z"] - box["h"] / 2, other["z"] - other["h"] / 2))
        if overlap / min(box["h"], other["h"]) >= 0.5 and _bev_iou(box, other) >= 0.8:
            return ["E6"]
    return []
