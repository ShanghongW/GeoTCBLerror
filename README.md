# The geometry of stress and energy-transfer errors in turbulence closures

This repository contains the analytical examples and the data and Python scripts
used to draw Figures 1–5 and the graphical abstract.

## Quick start

From the repository root, run:

```sh
python -m pip install -r requirements.txt
python plot/FigAll.py
```

The scripts write PDF and PNG files to `figures/` (PDF and JPEG for the
graphical abstract). To draw one figure, run its script, e.g. `python plot/Fig4.py`.
No display or LaTeX installation is required.

## Recalculate Figure 1

```sh
python calcu/Fig1.py
python plot/Fig1.py
python plot/FigGraphicalAbstract.py
```

The first command regenerates and replaces `data/Fig1.npz` without reading
any simulation data. The archive is included so that plotting also works
without this step. Read it with `numpy.load(..., allow_pickle=False)`.

- **(a)** `local_error` and `local_arc` give the illustrative error vector and unit arc.
- **(b)** `uniform_fits` contains the two independent least-squares solutions
  P2 and P3 in that order. Column names are in `uniform_columns`; the constrained
  coefficient c is zero for P2. At unit strain intensity the parallel error
  equals the transfer error. `uniform_contour` gives the (b, c) stress contour.
- **(c)** `points` contains P0 and the stress minimum P* on the admissible
  line. `line`, `tangent` and `strain` specify the line segment, its direction
  and the two strain intensities. The axes of `levels` are objective (stress,
  transfer) and point (P0, P*). `contours` adds the curve sample and coordinate
  axes. `gradients` contains the two objective gradients at P*.

## Simulation-derived plots

| Script | Input in data/ | Quantity |
| --- | --- | --- |
| Fig2.py | Fig2.npz | Full-stress transfer rate and backscatter frequency |
| Fig3.py | Fig3.csv | Stress and deviatoric transfer errors relative to the six-term fits |
| Fig4.py | Fig4.npz, Fig4_wind.npz | Radial–height sections of ten-term minus six-term squared errors and mean radial wind |
| Fig5.py | Fig5.csv | Cumulative changes in parallel stress and deviatoric transfer errors with strain intensity |

In Figure 4, the dashed contours show unfiltered radial velocity in m/s
(positive outwards). The array `ur` is averaged over 720 azimuths and 36 outputs
at the same normalised radii and heights as the error fields.

These inputs are processed plotting data. The repository does not contain
the raw simulation fields or the fitting pipeline for Figures 2–5.
`plot/FigStyle.py` provides common drawing and export settings.
