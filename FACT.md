# Fact check: co2-ice-cores

```sh
python3 scripts/build.py
awk -F, 'NR>1 && $1>=200' data/co2-ice-core.csv | sort -t, -k4 -g | tail -1   # highest before industry: 298.6 ppm, 335,102 years before 1950
awk -F, 'NR>1' data/co2-ice-core.csv | sort -t, -k4 -g | head -1               # lowest: 173.71 ppm, 667,410 years before 1950
grep -E '^(1959|2025),' data/co2-mauna-loa-annual.csv                         # 315.98 and 427.35
```

Cross-check against the archived NOAA files in archive/.
