"""Compare horizontal and vertical errors for control and check points."""
from pathlib import Path
import csv
from math import hypot

with Path(__file__).with_name("alignment.csv").open() as source:
    rows = csv.reader(source)
    next(rows)
    for group, n, east, north, vertical in rows:
        xy = hypot(float(east), float(north))
        print(f"{group} (n={n}) horizontal RMSE {xy:.3f} m, vertical RMSE {vertical} m")
