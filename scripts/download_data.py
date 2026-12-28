"""Fetch PrimeKG (kg.csv) from Harvard Dataverse into data/.

Dataverse rejects Python's default user agent with HTTP 403, so a browser
user agent is required. Verified 24 Oct 2026.
"""
from pathlib import Path
import urllib.request

URL = "https://dataverse.harvard.edu/api/access/datafile/6180620"
DEST = Path(__file__).resolve().parent.parent / "data" / "kg.csv"

def main() -> None:
    DEST.parent.mkdir(parents=True, exist_ok=True)
    if DEST.exists():
        raise SystemExit(f"{DEST} already exists; delete it to re-download.")
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as r, open(DEST, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    print(f"wrote {DEST} ({DEST.stat().st_size:,} bytes)")

if __name__ == "__main__":
    main()
