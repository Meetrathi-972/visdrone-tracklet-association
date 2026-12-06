# VisDrone Tracklet Association

Explore how fragmented tracks can be assembled in aerial video. The project groups observations into tracklets, computes motion and box statistics, and experiments with combining those statistics with visual features for KD-tree matching.

## Try the tracklet splitter

Requires Python 3.10 or newer. The example uses synthetic VisDrone-style MOT annotation rows.

```sh
python tracklets.py examples/annotations.txt --max-gap 3
```

The output contains three tracklets. Object 1 has two tracklets because its observations jump from frame 2 to frame 8. Each observation is [frame, x, y, width, height].

## Experiment notebooks

| Notebook | Stage |
|---|---|
| [Preprocessing](notebooks/Preprocessing.ipynb) | Filter annotations and inspect bounding boxes |
| [Feature extraction](notebooks/tracklets_feature_extraction.ipynb) | Compute tracklet statistics and appearance features |
| [KD-tree association](notebooks/kdtree.ipynb) | Normalize features and investigate nearest-neighbor matching |

The notebooks preserve the exploratory pipeline. To run them on real footage, acquire VisDrone MOT through its dataset maintainers, supply your local frame and annotation folders, and update the historical notebook paths. The quick start verifies tracklet construction. Reproducing the full association experiment requires its feature inputs and evaluation setup.

## Visualize a candidate association

```sh
python -m pip install -r requirements.txt
python association_demo.py
```

The demo uses synthetic appearance features and a temporal gate to propose a link from tracklet 1 to tracklet 2. The dashed line shows the candidate link across the gap. This small example illustrates the association step; it does not report a full tracking benchmark score.

![Three synthetic tracklets and a proposed association across a gap](examples/association.png)
