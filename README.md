Inflation is rising again around the world. Across the 162 countries with figures for every month from January to June 2026, the median rate went from 2.6% in January to 3.9% in May, then eased to 3.7% in June, and the number of countries with inflation above 10% went from 14 to 23 (21 in June). That is still far from July 2022, when 75 countries had double-digit inflation. This dataset gives year-on-year consumer price inflation for 191 economies every month from as early as 1990, each country's latest rate, and a monthly count of countries above 10%, from the International Monetary Fund.

## What stands out

- **Inflation turned back up in 2026.** India's rate more than doubled, from 2.7% in January to 6.2% in November. The US topped 4% in May, and Pakistan hit 12%.
- **Venezuela has the highest rate**, 377% in October 2026, followed by South Sudan (134%, May 2025, its latest figure) and Iran (89%).
- **2008 was even more widespread than 2022.** Nearly half of countries, 65 of 133, had double-digit inflation in August 2008, against 75 of 177 in July 2022. It was rarest in early 2014: 10 of 185.

## Data

- `data/monthly.csv`: one row per country and month (about 53,000 rows): headline consumer price inflation, percentage change on the same month a year earlier.
- `data/latest.csv`: each country's latest month and rate, highest first. For 15 countries and territories the latest figure is from 2023 or earlier (Yemen's is from 2015, Syria's from 2019, Sudan's and Zimbabwe's from 2023), so check the month.
- `data/summary.csv`: for each month from January 2011, how many countries reported, how many had inflation above 10%, and the median rate. Months with fewer than 150 countries reporting are left out, so the mix of countries stays comparable.

Countries report with different delays, so the latest months cover fewer countries: at the time of writing about 160 have figures for June 2026 and 130 for September. Some countries' series stop years ago (Syria in 2019, Yemen in 2015). Figures are as published by the IMF, which collects them from national statistics offices; definitions and coverage of consumer price indices differ between countries.

## Source and licence

International Monetary Fund, [Consumer Price Index (CPI) dataset](https://data.imf.org/en/datasets/IMF.STA:CPI), headline CPI, year-on-year change, monthly, from the IMF's data API. Our changes: periods reformatted (YYYY-MM), values rounded to two decimals, country names from the IMF codelist, and the latest and summary tables added.

The [IMF terms](https://www.imf.org/en/About/copyright-and-terms) govern this data and take precedence over our label. Their special terms for statistical data let anyone download, copy, publish and distribute it with attribution to the IMF as the source; for any commercial reuse you must email copyright@imf.org to request permission. The general terms also bar implying IMF endorsement and bulk downloading by automated means without permission. We label the package CC-BY-4.0 for the attribution requirement. Please credit the International Monetary Fund.

## Upkeep

Frozen snapshot, retrieved on 26 December 2026 (latest figures to November 2026 for some countries). The source extract and the IMF country codelist are in `archive/` with checksums in `datapackage.json`; `python3 scripts/build.py` rebuilds the three CSVs.
