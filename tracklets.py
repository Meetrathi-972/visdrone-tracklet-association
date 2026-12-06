"""Split VisDrone MOT annotations into short, contiguous trajectories."""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


def split_tracklets(rows, max_gap):
    tracks = defaultdict(list)
    for row in rows:
        if not row:
            continue
        frame, object_id, x, y, width, height = map(int, row[:6])
        if object_id < 0 or width <= 0 or height <= 0:
            continue
        if len(row) > 7 and (int(row[6]) == 0 or int(row[7]) in (0, 11)):
            continue
        tracks[object_id].append((frame, x, y, width, height))

    for object_id, observations in sorted(tracks.items()):
        current = []
        for observation in sorted(observations):
            if current and observation[0] - current[-1][0] > max_gap:
                yield {"object_id": object_id, "observations": current}
                current = []
            current.append(observation)
        if current:
            yield {"object_id": object_id, "observations": current}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("annotations", type=Path)
    parser.add_argument("--max-gap", type=int, default=3)
    args = parser.parse_args()
    if args.max_gap < 1:
        parser.error("--max-gap must be positive")
    try:
        with args.annotations.open(encoding="utf-8-sig", newline="") as stream:
            result = list(split_tracklets(csv.reader(stream), args.max_gap))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
