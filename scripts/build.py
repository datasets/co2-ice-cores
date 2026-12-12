"""Build data/ from the archived NOAA files. Run from the repo root: python3 scripts/build.py"""
import csv
from pathlib import Path

root = Path(__file__).resolve().parent.parent

rows = []
for line in (root / "archive/antarctica2015co2composite.txt").read_text(encoding="utf-8-sig").splitlines():
    if not line.strip() or line.startswith("#") or line.startswith("age_gas_calBP"):
        continue
    age, co2, sigma = line.split("\t")
    rows.append((float(age), co2, sigma))

with open(root / "data/co2-ice-core.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["years_before_1950", "thousand_years_before_1950", "year", "co2_ppm", "uncertainty_ppm"])
    for age, co2, sigma in rows:
        w.writerow([f"{age:.2f}", f"{age / 1000:.3f}", round(1950 - age), co2, sigma])

with open(root / "data/co2-mauna-loa-annual.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "co2_ppm", "uncertainty_ppm"])
    for line in (root / "archive/co2_annmean_mlo.csv").read_text().splitlines():
        if line.startswith("#") or line.startswith("year") or not line.strip():
            continue
        w.writerow(line.split(","))

print(len(rows), "ice-core rows")
