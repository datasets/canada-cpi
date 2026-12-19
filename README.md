Prices in Canada are about 28 times what they were in 1914. Inflation peaked at 8.1% in June 2022, the highest since early 1983 but far below the 21% of 1917 and 1920; in 1921 prices fell by 18% in a year. This is Canada's all-items consumer price index every month since January 1914, with annual inflation, plus the ten provinces since 1978 and the main components since 1949, from Statistics Canada.

Updated monthly after each Statistics Canada CPI release (see Upkeep).

## What stands out

- **28 times 1914 prices.** The index (2002 = 100) went from 6.0 in January 1914 to 169 in November 2026.
- **The 2022 spike was big for its time, small for its century.** Annual inflation reached 8.1% in June 2022, the highest since January 1983; it was 12.9% in mid-1981 and 21% in 1917 and 1920.
- **Prices used to fall.** They fell by 18% in the year to June 1921 and 12% in the year to July 1931; the last falling months were in 2020.
- **Since 2019, food and shelter led.** Between November 2019 and November 2026 all-items prices rose 24%, food 35%, shelter 32% and clothing not at all.

## Data

### data/canada-cpi.csv

One row per month, January 1914 to November 2026 (1,355 rows): `date`, `cpi` (all items, 2002 = 100) and `change_from_year_earlier_pct` (our calculation from the index, one decimal; empty for 1914).

### data/cpi-by-province.csv

All-items CPI for the ten provinces, monthly since September 1978 (5,790 rows): `date`, `province`, `cpi`.

### data/cpi-components.csv

Canada's eight major components (food, shelter, household operations, clothing and footwear, transportation, health and personal care, recreation and education, alcohol, tobacco and cannabis), plus energy and all items excluding food and energy, monthly (8,350 rows): `date`, `component`, `cpi`. Most start in 1949; shelter and household operations in 1978, energy and the core measure in 1961.

All indexes are 2002 = 100 and not seasonally adjusted, as published.

## Caveats

- **Early inflation figures are coarse.** Before the 1950s the index is published to one decimal on a level near 6 to 20, so a 0.1 step moves the annual rate by up to 1.7 points. Our annual rates can differ slightly from Statistics Canada's own, which are calculated from the same rounded index.
- **Provincial indexes compare changes, not price levels.** An index of 170 in one province and 160 in another does not mean prices are higher in the first.

## Source and licence

Source: Statistics Canada, Table 18-10-0004-01, Consumer Price Index, monthly, not seasonally adjusted, https://doi.org/10.25318/1810000401-eng, full-table CSV retrieved 19 December 2026 (data to November 2026). `archive/sources.json` records the download's URL, size and sha256; `archive/18100004_MetaData.csv` is Statistics Canada's metadata for the table.

Licence: Statistics Canada Open Licence (https://www.statcan.gc.ca/en/terms-conditions/open-licence), which allows any use, including commercial, with attribution. The package lists it under the CC-BY-4.0 label, the nearest equivalent on DataHub's licence list. Attribution: Source: Statistics Canada, Table 18-10-0004-01, Consumer Price Index, monthly, not seasonally adjusted.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads the table on the 25th of every month, after Statistics Canada's CPI release, and rebuilds `data/`. When the data changed and passes the data gate it is committed to main. The figures quoted above change only with a new record or a big move; an issue asks an agent to check them every January. The build stops if the table's columns change. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
