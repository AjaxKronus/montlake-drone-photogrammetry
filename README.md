# Montlake Triangle drone survey accuracy

All nine drone images aligned with a mean reprojection error of 0.42 pixels. The two independent checkpoints showed a vertical error of 1.277 m RMS.

## How well did the model locate features?

| Point group | Count | Horizontal RMSE | Vertical RMSE |
|---|---:|---:|---:|
| Ground control | 4 | 0.324 m | 0.079 m |
| Independent checks | 2 | 0.643 m | 1.277 m |

Four control points helped fit the image block. The two withheld points provide a separate test of its position. The larger vertical error at those points warrants more ground checks before using the model to measure small changes in elevation.

## Survey and calculation

The ArcGIS Pro adjustment report for Montlake Triangle, Seattle, records nine DJI FC220 images, 35,454 tie points and a ground resolution of 0.009 m per pixel. Reprojection error measures how closely the reconstructed points align with image observations. Ground resolution describes pixel size. Neither directly measures vertical accuracy.

The CSV transcribes the report's axis-specific root mean square errors in metres. The script combines east and north errors by taking the square root of their squared sum. The original camera frames and control coordinates are excluded.

## Reproduce the summary

Run `python analyze.py` with Python 3.10 or newer. The script uses the standard library and reads the included data files.

- [alignment.csv](alignment.csv)
