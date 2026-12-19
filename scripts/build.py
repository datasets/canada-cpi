"""Build data/*.csv from archive/tmp/18100004.csv (run scripts/fetch.py first).
    python3 scripts/build.py        (standard library only)

Keeps the 2002=100 series only. canada-cpi.csv: all-items CPI for Canada every month since January
1914, with the change from the same month a year earlier (our calculation, one decimal, from the
published one-decimal index). cpi-by-province.csv: all-items CPI for the ten provinces since 1979.
cpi-components.csv: Canada's eight major components, plus energy and all-items excluding food and
energy. Stops if the header changes or a month repeats.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "archive" / "tmp" / "18100004.csv"
HEADER = ["REF_DATE", "GEO", "DGUID", "Products and product groups", "UOM", "UOM_ID", "SCALAR_FACTOR", "SCALAR_ID",
          "VECTOR", "COORDINATE", "VALUE", "STATUS", "SYMBOL", "TERMINATED", "DECIMALS"]
PROVINCES = ["Newfoundland and Labrador", "Prince Edward Island", "Nova Scotia", "New Brunswick", "Quebec", "Ontario",
             "Manitoba", "Saskatchewan", "Alberta", "British Columbia"]
COMPONENTS = ["Food", "Shelter", "Household operations, furnishings and equipment", "Clothing and footwear", "Transportation",
              "Health and personal care", "Recreation, education and reading",
              "Alcoholic beverages, tobacco products and recreational cannabis", "Energy", "All-items excluding food and energy"]

canada, prov, comp = {}, {}, {}
with open(SRC, encoding="utf-8-sig", newline="") as f:
    r = csv.DictReader(f)
    if r.fieldnames != HEADER:
        raise SystemExit(f"build: header changed: {r.fieldnames}")
    for x in r:
        if x["UOM"] != "2002=100" or x["VALUE"] == "":
            continue
        geo, item, key = x["GEO"], x["Products and product groups"], x["REF_DATE"]
        target = None
        if geo == "Canada" and item == "All-items":
            target, k = canada, key
        elif geo in PROVINCES and item == "All-items":
            target, k = prov, (key, geo)
        elif geo == "Canada" and item in COMPONENTS:
            target, k = comp, (key, item)
        if target is None:
            continue
        if k in target:
            raise SystemExit(f"build: repeated {k}")
        target[k] = float(x["VALUE"])


def write(path, header, out):
    with open(ROOT / "data" / path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(out)
    print(f"data/{path}: {len(out)} rows")


rows = []
for d in sorted(canada):
    prev = f"{int(d[:4]) - 1}{d[4:]}"
    yoy = f"{100 * (canada[d] / canada[prev] - 1):.1f}" if prev in canada else ""
    rows.append([d, f"{canada[d]:.1f}", yoy])
write("canada-cpi.csv", ["date", "cpi", "change_from_year_earlier_pct"], rows)
write("cpi-by-province.csv", ["date", "province", "cpi"], [[d, g, f"{v:.1f}"] for (d, g), v in sorted(prov.items())])
write("cpi-components.csv", ["date", "component", "cpi"], [[d, c, f"{v:.1f}"] for (d, c), v in sorted(comp.items())])
