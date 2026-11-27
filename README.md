# Housing prices and first marriage in Hong Kong

This portfolio case study extends the data-preparation work for the CISC7204 Semester Project. It asks how private domestic property prices and median ages at first marriage moved in Hong Kong between 1997 and 2025. The semester project was collaborative. My responsibilities were housing-price data preparation, reproducible cleaning and chart documentation, and integration of the team proposal. This repository presents a focused descriptive case study based on the team's submitted presentation.

## Research question and method

Do increases and decreases in the territory-wide private domestic property price index coincide with shifts in median age at first marriage? The script checks the 29 calendar-year observations, draws separate level charts with their own units, and calculates same-year Pearson correlations on annual percentage changes in prices and annual differences in median age. Changes are computed from 1998 through 2025 using the preceding observation in the included series. Each correlation uses 28 pairs.

## Findings

- The housing index rose from 163.1 in 1997 to 290.1 in 2025, an increase of 77.87%. It fell 26.13% between 2021 and 2025.
- Median age at first marriage rose from 29.6 to 32.9 years for men and from 26.8 to 31.3 years for women. Both medians also rose by 0.7 years from 2021 to 2025.
- The correlation between annual price growth and the same-year change in median age was −0.336 for men and −0.045 for women in the included window.

![Hong Kong private domestic property price index from 1997 to 2025](price-index.png)

![Hong Kong median first-marriage age for men and women from 1997 to 2025](first-marriage-age.png)

## Data and reuse

| Field | Origin and preparation |
| --- | --- |
| `year` | Calendar year, 1997–2025. |
| `price_index` | Rating and Valuation Department, [territory-wide annual price indices](https://data.gov.hk/en-data/dataset/hk-rvd-tsinfo_rvd-property-market-statistics/resource/29b540e9-a25f-4a94-ab17-8bc18e7ea997). Extract the **All Classes** column, with 1999 = 100. All 29 values were cross-checked against the team presentation. |
| `men_median_age`, `women_median_age` | Census and Statistics Department, [Vital events, Table 115-01011](https://data.gov.hk/en-data/dataset/hk-censtatd-tablechart-115-01011). Use the two annual median-age-at-first-marriage series in years, as compiled in the team presentation. |

The included CSV contains public, annual aggregate statistics. Source data belong to the Government of the Hong Kong SAR and its respective departments. Reuse is subject to the [DATA.GOV.HK terms](https://data.gov.hk/en/terms-and-conditions). To refresh the snapshot, export the two sources, select the stated series and years, join by calendar year, and preserve the headers above.

## Reproduce

From this directory with Python 3.10 or later:

```sh
python -m pip install -r requirements.txt
python analysis.py
```

The script reads the included `annual-series.csv`, prints the summary, and regenerates both PNGs. The team presentation used a broader specification and included baseline values before 1997. The change analysis here starts in 1998 and reports only the descriptive estimates for this snapshot.

## Limitations

The analysis uses a small sample of annual aggregates. The price index measures the private market at territory level and does not directly measure household affordability. Aggregate associations cannot establish how changes in housing prices affect individual decisions. Employment, income, public housing, migration, or longer-run demographic changes may also affect the observed patterns.
