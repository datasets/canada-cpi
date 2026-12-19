"""Download Statistics Canada table 18-10-0004-01 (Consumer Price Index, monthly) into archive/tmp/.
    python3 scripts/fetch.py        (standard library only)

The full-table CSV is a 15 MB zip (160 MB unzipped), so it goes to archive/tmp/, which is
git-ignored; archive/sources.json records the URL, size, sha256 and date, and the table's
metadata file is kept as archive/18100004_MetaData.csv. Requests carry an
identified User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request, zipfile

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
TMP = ARCHIVE / "tmp"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www150.statcan.gc.ca/n1/tbl/csv/18100004-eng.zip"

TMP.mkdir(parents=True, exist_ok=True)
for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=300) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)
(TMP / "18100004-eng.zip").write_bytes(body)
with zipfile.ZipFile(TMP / "18100004-eng.zip") as z:
    z.extractall(TMP)
(ARCHIVE / "18100004_MetaData.csv").write_bytes((TMP / "18100004_MetaData.csv").read_bytes())
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": "18100004-eng.zip", "url": URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{URL}: {len(body)} bytes")
