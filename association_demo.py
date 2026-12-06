"""Show KD-tree association on the bundled synthetic VisDrone-style annotations."""
import argparse
import csv
from pathlib import Path

import matplotlib
import numpy as np
from scipy.spatial import KDTree

from tracklets import split_tracklets

matplotlib.use("Agg")
from matplotlib import pyplot as plt

ROOT = Path(__file__).resolve().parent


def candidate_links(tracklets, features):
    spread = features.std(axis=0)
    scaled = (features - features.mean(axis=0)) / np.where(spread == 0, 1, spread)
    tree = KDTree(scaled)
    for later, track in enumerate(tracklets):
        frame = track["observations"][0][0]
        distances, order = tree.query(scaled[later], k=len(tracklets))
        for distance, earlier in zip(distances, order):
            previous_end = tracklets[earlier]["observations"][-1][0]
            if 0 < frame - previous_end <= 10 and distance <= 1:
                yield int(earlier), later
                break


def plot(tracklets, links, destination):
    figure, (before, after) = plt.subplots(1, 2, figsize=(8, 3), sharex=True, sharey=True)
    for axis, title in ((before, "Tracklets"), (after, "Candidate link")):
        axis.set_title(title)
        axis.set_xlabel("Video frame")
        axis.grid(alpha=0.2)
        for index, track in enumerate(tracklets, 1):
            points = np.asarray(track["observations"])
            axis.plot(points[:, 0], points[:, 1] + points[:, 3] / 2, "o-", label=f"Tracklet {index}")
    before.set_ylabel("Horizontal box center (px)")
    before.legend(loc="center right")
    for earlier, later in links:
        a = tracklets[earlier]["observations"][-1]
        b = tracklets[later]["observations"][0]
        after.plot([a[0], b[0]], [a[1] + a[3] / 2, b[1] + b[3] / 2], "k--")
    figure.tight_layout()
    figure.savefig(destination, dpi=150)
    plt.close(figure)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("association.png"))
    args = parser.parse_args()
    with (ROOT / "examples" / "annotations.txt").open(newline="", encoding="utf-8") as stream:
        tracks = list(split_tracklets(csv.reader(stream), max_gap=3))

    # Synthetic appearance features in the splitter's output order.
    features = np.array([[0.9, 0.1], [0.88, 0.12], [0.12, 0.9]])
    links = list(candidate_links(tracks, features))
    plot(tracks, links, args.output)
    for earlier, later in links:
        print(f"Tracklet {earlier + 1} -> {later + 1}")


if __name__ == "__main__":
    main()
