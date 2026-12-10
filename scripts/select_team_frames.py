"""Reproduce the team's seeded 18-frame selection from the coach's Data-VF.

Each member receives all five sequences plus one extra frame. Within a sequence,
sample one index per equal time stratum and keep gaps of at least ten indices.
This selects by coverage, without inspecting Gold, labels, or semantic difficulty.
"""

import argparse
import hashlib
from pathlib import Path
import random

import numpy as np


MEMBERS = ("MINH", "VU", "VAN")
CAMERAS = ("cam01", "cam03", "cam05", "cam06", "cam07", "cam08", "cam09")


def select_frames(seed):
    rng = random.Random(seed)
    extra_sequences = rng.sample(range(1, 6), 3)
    assignments = {member: [] for member in MEMBERS}
    for sequence in range(1, 6):
        count = 4 if sequence in extra_sequences else 3
        for _ in range(10000):
            indices = [rng.randrange(i * 60 // count, (i + 1) * 60 // count)
                       for i in range(count)]
            if all(right - left >= 10 for left, right in zip(indices, indices[1:])):
                break
        else:
            raise ValueError("Could not sample sufficiently separated indices")
        rng.shuffle(indices)
        for member, index in zip(MEMBERS, indices[:3]):
            assignments[member].append(f"s{sequence:02d}f{index:02d}")
        if count == 4:
            owner = MEMBERS[extra_sequences.index(sequence)]
            assignments[owner].append(f"s{sequence:02d}f{indices[3]:02d}")
    return {member: sorted(frames) for member, frames in assignments.items()}


def validate_sources(data_root, assignments):
    for sequence in range(1, 6):
        folder = data_root / f"sequence_{sequence:02d}"
        bins = sorted((folder / "lidar").glob("*.bin"))
        if len(bins) != 60:
            raise ValueError(f"{folder.name}: expected the coach's 60 BIN files")
        for frames in assignments.values():
            for frame in frames:
                if int(frame[1:3]) != sequence:
                    continue
                source = bins[int(frame[4:6])]
                if not source.stat().st_size or source.stat().st_size % 16:
                    raise ValueError(f"{frame}: empty BIN or invalid byte length")
                points = np.fromfile(source, dtype="<f4").reshape(-1, 4)
                if not np.isfinite(points).all():
                    raise ValueError(f"{frame}: non-finite point values")
                for camera in CAMERAS:
                    image = folder / "cameras" / camera / f"{source.stem}.jpg"
                    if not image.is_file() or not image.stat().st_size:
                        raise ValueError(f"{frame}: missing/empty {camera} image")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=20261210)
    parser.add_argument("--out-dir", type=Path, default=Path("ket-qua"))
    args = parser.parse_args()
    assignments = select_frames(args.seed)
    validate_sources(args.data_vf, assignments)
    outputs = {"frames.txt": "".join(frame + "\n" for member in MEMBERS
                                     for frame in assignments[member])}
    outputs.update({f"frames_L{i}.txt": "\n".join(assignments[member]) + "\n"
                    for i, member in enumerate(MEMBERS, 1)})
    for name, content in outputs.items():
        target = args.out_dir / name
        if target.exists() and target.read_text(encoding="utf-8") != content:
            raise ValueError(f"{target}: refusing to replace a different frame list")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for name, content in outputs.items():
        (args.out_dir / name).write_text(content, encoding="utf-8", newline="")
    print(f"SEED: {args.seed}")
    print("SHA256: " + hashlib.sha256(outputs["frames.txt"].encode()).hexdigest())
    for i, (member, frames) in enumerate(assignments.items(), 1):
        print(f"L{i} / {member}: {' '.join(frames)}")
    print("Verified: 18 BIN files and 126 non-empty camera files; no CVAT task created.")


if __name__ == "__main__":
    main()
