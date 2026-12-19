"""Build monthly consumer price inflation by country from the IMF CPI dataset.

archive/imf-cpi-yoy.csv     IMF CPI dataflow (IMF.STA:CPI), headline CPI (all items, COICOP _T),
                            year-on-year percent change, monthly, retrieved from
                            https://api.imf.org/external/sdmx/2.1/data/CPI/.CPI._T.YOY_PCH_PA_PT.M?startPeriod=1990-01
                            (SDMX-CSV; columns trimmed to the series keys, period and value)
archive/imf-cl-country.xml  IMF country codelist (CL_COUNTRY), for country names

Writes data/monthly.csv, data/latest.csv and data/summary.csv.
Run: python3 scripts/build.py
"""
import csv
import html
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIN_REPORTING = 150  # months with fewer reporting countries are left out of summary.csv (keeps the mix comparable)


def main():
    xml = (ROOT / "archive" / "imf-cl-country.xml").read_text(encoding="utf-8")
    names = {c: html.unescape(n) for c, n in re.findall(r'<str:Code id="([^"]+)"[^>]*>.*?<com:Name xml:lang="en">([^<]+)</com:Name>', xml, flags=re.S)}
    with open(ROOT / "archive" / "imf-cpi-yoy.csv", newline="", encoding="utf-8") as f:
        raw = list(csv.DictReader(f))
    rows = []
    for r in raw:
        assert (r["INDEX_TYPE"], r["COICOP_1999"], r["TYPE_OF_TRANSFORMATION"], r["FREQUENCY"]) == ("CPI", "_T", "YOY_PCH_PA_PT", "M"), r
        if not r["OBS_VALUE"]:
            continue
        y, m = r["TIME_PERIOD"].split("-M")
        rows.append([f"{y}-{m}", r["COUNTRY"], names[r["COUNTRY"]], round(float(r["OBS_VALUE"]), 2)])
    rows.sort(key=lambda x: (x[1], x[0]))
    assert len(rows) > 50000 and len({x[1] for x in rows}) > 180, len(rows)
    with open(ROOT / "data" / "monthly.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "iso3", "country", "inflation_pct"])
        w.writerows(rows)
    latest = {}
    for x in rows:
        latest[x[1]] = x
    with open(ROOT / "data" / "latest.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["iso3", "country", "month", "inflation_pct"])
        for code in sorted(latest, key=lambda c: -latest[c][3]):
            x = latest[code]
            w.writerow([x[1], x[2], x[0], x[3]])
    by = defaultdict(list)
    for x in rows:
        by[x[0]].append(x[3])
    with open(ROOT / "data" / "summary.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "countries_reporting", "countries_above_10pct", "share_above_10pct", "median_inflation_pct"])
        for month in sorted(by):
            v = sorted(by[month])
            if len(v) < MIN_REPORTING:
                continue
            n = len(v)
            med = v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2
            above = sum(1 for a in v if a > 10)
            w.writerow([month, n, above, round(100 * above / n, 1), round(med, 2)])
    print(f"{len(rows)} country-months, {len(latest)} countries, {rows and min(x[0] for x in rows)} to {max(x[0] for x in rows)}")


if __name__ == "__main__":
    main()
