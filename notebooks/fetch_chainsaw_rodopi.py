# -*- coding: utf-8 -*-
"""
Download Zenodo 5824433 — chainsaw events in environmental recordings.

    Stefanakis N. & Astaras C. (2022). A dataset of environmental audio
    recordings containing chainsaw events. Zenodo.
    https://doi.org/10.5281/zenodo.5824433
    Licence: CC-BY-4.0

Run from the repo root:
    .venv\\Scripts\\python.exe notebooks\\fetch_chainsaw_rodopi.py

Downloads into data/acoustic/chainsaw_rodopi/, verifies every file against the
MD5 the record publishes, and reports duplicates rather than silently keeping
them. Safe to re-run: a file already present with the right checksum is skipped.
"""
from pathlib import Path
import collections
import hashlib
import json
import sys
import urllib.request

RECORD = "5824433"
API = f"https://zenodo.org/api/records/{RECORD}"

REPO = Path(__file__).resolve().parent.parent
DEST = REPO / "data" / "acoustic" / "chainsaw_rodopi"


def md5sum(path: Path, chunk: int = 1 << 20) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def human(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


print(f"record : {API}")
try:
    with urllib.request.urlopen(API, timeout=60) as r:
        meta = json.load(r)
except Exception as e:
    sys.exit(f"FATAL: could not reach Zenodo ({e}).\n"
             f"Zenodo has been reporting intermittent outages -- retry later.")

title = meta.get("metadata", {}).get("title", "?")
licence = meta.get("metadata", {}).get("license", {}).get("id", "?")
files = meta.get("files", [])
total = sum(f.get("size", 0) for f in files)

print(f"title  : {title}")
print(f"licence: {licence}")
print(f"files  : {len(files)}  ({human(total)})\n")

DEST.mkdir(parents=True, exist_ok=True)

# --- download, verifying as we go -----------------------------------------
by_md5 = collections.defaultdict(list)
ok, skipped, failed = 0, 0, []

for f in files:
    name = f["key"]
    want = f["checksum"].split(":", 1)[-1]      # "md5:abc..." -> "abc..."
    size = f.get("size", 0)
    url = f["links"]["self"]
    out = DEST / name
    by_md5[want].append(name)

    if out.exists() and md5sum(out) == want:
        print(f"  [skip] {name:<34} already present, checksum OK")
        skipped += 1
        continue

    print(f"  [get ] {name:<34} {human(size)} ...", end="", flush=True)
    try:
        urllib.request.urlretrieve(url, out)
    except Exception as e:
        print(f" FAILED ({e})")
        failed.append(name)
        continue

    got = md5sum(out)
    if got == want:
        print(" OK")
        ok += 1
    else:
        print(f" CHECKSUM MISMATCH\n         expected {want}\n         got      {got}")
        failed.append(name)

print(f"\ndownloaded {ok}, skipped {skipped}, failed {len(failed)}")
if failed:
    print("FAILED:", ", ".join(failed))

# --- report duplicates rather than hiding them ----------------------------
dupes = {h: names for h, names in by_md5.items() if len(names) > 1}
if dupes:
    print("\n" + "=" * 70)
    print("DUPLICATES INSIDE THE PUBLISHED DATASET")
    print("=" * 70)
    for h, names in dupes.items():
        print(f"  md5 {h[:16]}...  ->  {', '.join(names)}")
    print("\n  These are byte-identical files published under different names.")
    print("  Counting them twice would inflate the corpus and, worse, could put")
    print("  the same audio in both train and test. D-04 dedups on decoded")
    print("  audio, which catches this and the harder cases it cannot see here.")

# --- what actually landed --------------------------------------------------
wavs = sorted(DEST.glob("*.wav"))
grids = sorted(DEST.glob("*.TextGrid"))
unique_wavs = len({md5sum(w) for w in wavs}) if wavs else 0

print("\n" + "=" * 70)
print("RESULT")
print("=" * 70)
print(f"  .wav files      : {len(wavs)}  ({unique_wavs} unique by content)")
print(f"  .TextGrid files : {len(grids)}")
print(f"  location        : {DEST}")
print("\n  NOTE: 8 kHz, below the 16 kHz ingest target (D-01). Treat as a")
print("  band-limited source under D-03 -- train-only, never in reported")
print("  test numbers, same as katsis_* and swahili_callcenter.")
print("\n  The TextGrids carry human-annotated chainsaw onsets, which is what")
print("  F-05's onset-aware windowing needs. Parse them in notebook 02.")
print("\n  CITE: Stefanakis N., Psaroulakis K., Simou N., Astaras C.,")
print("  'An open-access system for long-range chainsaw sound detection',")
print("  EUSIPCO 2022.  Licence CC-BY-4.0 -- attribution is required.")
