The air in 2025 held over 40% more carbon dioxide than at any time in the 800,000 years before industry. Antarctic ice holds bubbles of old air, and measuring the carbon dioxide in them gives the air's CO2 going back 800,000 years. Through eight ice-age cycles it swung between about 175 parts per million in the coldest spells and 300 in the warmest; no sample before the industrial era is higher. It crossed 300 around 1910. In 2025 the annual mean at Mauna Loa, Hawaii, was 427.

## What stands out

- **No sample above 300 in 800,000 years before industry.** The highest value in the ice before 1750 is 299 ppm, about 335,000 years ago. The lowest is 174 ppm, about 667,000 years ago.
- **427 in 2025.** The Mauna Loa annual mean was 427 ppm in 2025, more than 40% above anything in the ice-core record before industry, and 54% above the 277 ppm of around 1750.
- **Fast, by ice-age standards.** Coming out of the last ice age, CO2 rose by about 80 ppm, from 181 ppm 24,600 years ago to about 260 ppm, over more than 10,000 years. Since 1959 it has risen 111 ppm (316 to 427) in 66 years.

## Data

- `data/co2-ice-core.csv`: 1,901 measurements from the Antarctic composite, from about 806,000 years ago to 2001: age of the air in years before 1950, the calendar year, CO2 in ppm and the measurement uncertainty.
- `data/co2-mauna-loa-annual.csv`: the annual mean CO2 at Mauna Loa, 1959 to 2025, the direct record for the present day.

Ages count back from 1950 (the convention in climate science), so 0 is 1950 and -51 is 2001. The calendar year uses astronomical numbering: 0 is 1 BC and -10000 is 10001 BC.

## Method

- **The composite.** Bereiter et al. (2015) joined the best record for each period into one series: Law Dome for the last 2,000 years; Dome C, WAIS, Siple Dome, TALDICE and EDML back to 115,000 years; Dome C and Vostok to 393,000 years; Dome C beyond. It replaces the 2008 composite (Lüthi et al.), correcting an analytical bias in the oldest Dome C section. Ages use the AICC2012 ice-core chronology, except for Law Dome, WAIS and Siple Dome.
- **Not annual.** The ice gives a value about every 20 years in the last 2,000 years (more often in the 20th century), about every 130 years back to 100,000 years, and every 700 to 800 years beyond that, with gaps of up to 4,000 years. Short-lived swings could fall between samples, especially in the oldest ice.
- **The two records meet.** Law Dome samples dated 1959 read 312 and 316 ppm; the Mauna Loa annual mean for 1959 is 316.
- Values are copied unchanged from the NOAA files; the build only adds the age in thousands of years and the calendar year (`scripts/build.py`).

## Source and licence

Ice cores: Bereiter, B., Eggleston, S., Schmitt, J., Nehrbass-Ahles, C., Stocker, T.F., Fischer, H., Kipfstuhl, S. and Chappellaz, J. (2015), "Revision of the EPICA Dome C CO2 record from 800 to 600 kyr before present", Geophysical Research Letters 42: 542-549, [doi:10.1002/2014GL061957](https://doi.org/10.1002/2014GL061957). Data: [Antarctic Ice Cores Revised 800KYr CO2 Data](https://www.ncei.noaa.gov/access/paleo-search/study/17975), NOAA NCEI / World Data Service for Paleoclimatology ([file](https://www.ncei.noaa.gov/pub/data/paleo/icecore/antarctica/antarctica2015co2composite.txt)).

Present day: NOAA Global Monitoring Laboratory, [Mauna Loa CO2 annual mean](https://gml.noaa.gov/ccgg/trends/data.html) (Lan, Tans and Thoning, NOAA GML, and C.D. Keeling, Scripps Institution of Oceanography).

Both retrieved 12 December 2026; checksums in `archive/PROVENANCE.md`. NOAA makes both freely available and asks users to cite the sources. The values are measurements, and the Mauna Loa series includes the Scripps Institution of Oceanography's early record. We label this compilation CC-BY-4.0 to carry the credit NOAA asks for; the label adds no restriction to the underlying public-domain measurements. Please cite Bereiter et al. (2015) and NOAA GML.

This is a frozen snapshot. The ice-core composite is a finished record; for the latest monthly and daily CO2 see [core/co2-ppm](https://datahub.io/core/co2-ppm) and [core/co2-ppm-daily](https://datahub.io/core/co2-ppm-daily).
