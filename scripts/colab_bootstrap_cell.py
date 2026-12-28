# ===========================================================================
# AETHER — COLAB SESSION BOOTSTRAP
# Run this FIRST, as the top cell, before notebook 02 or notebook 03.
#
# Colab deletes /content when a session disconnects, which is why tonight
# started from an empty VM. This points data/ and outputs/ at Google Drive
# instead, so kg.csv and every notebook output survive. Tomorrow morning you
# run this cell, then notebook 03, and the 1 GB download and the notebook 02
# rerun do not happen again.
#
# No notebook edits needed: BASE_DIR stays Path.cwd().
# ===========================================================================

from pathlib import Path
import shutil
import urllib.request

from google.colab import drive

drive.mount("/content/drive")

STORE = Path("/content/drive/MyDrive/aether")
(STORE / "data").mkdir(parents=True, exist_ok=True)
(STORE / "outputs").mkdir(parents=True, exist_ok=True)

# /content/data and /content/outputs become links into Drive, so anything the
# notebooks write lands in Drive without their knowing about it.
for name in ("data", "outputs"):
    link = Path("/content") / name
    if link.is_symlink():
        link.unlink()
    elif link.exists():
        raise SystemExit(
            f"/content/{name} already exists as a real folder. Move or delete it "
            f"first — refusing to touch it, because it may hold a run you want."
        )
    link.symlink_to(STORE / name)

KG = STORE / "data" / "kg.csv"
if not KG.exists():
    print("Downloading PrimeKG into Drive (about 1 GB). This happens once.")
    # Dataverse returns 403 to Python's default user agent, so identify as a browser.
    request = urllib.request.Request(
        "https://dataverse.harvard.edu/api/access/datafile/6180620",
        headers={"User-Agent": "Mozilla/5.0"},
    )
    partial = KG.with_suffix(".part")
    with urllib.request.urlopen(request) as response, open(partial, "wb") as f:
        shutil.copyfileobj(response, f)
    partial.rename(KG)

print(f"kg.csv            {KG.stat().st_size / 1e9:.2f} GB")
print(f"outputs/nb02      {'present' if (STORE / 'outputs' / 'nb02').exists() else 'NOT YET — run notebook 02'}")
print(f"outputs/nb03      {'present' if (STORE / 'outputs' / 'nb03').exists() else 'NOT YET — run notebook 03'}")
