# -*- coding: utf-8 -*-
"""Bring FSC22 and the five hand-picked Freesound chainsaws into the corpus.

WHAT THIS CLOSES
  DEF-10  `chainsaw`'s reported test set was 25 ESC-50 clips from ONE rig,
          because Rodopi -- the only field chainsaw source -- is 8 kHz and
          train-only under D-03. Everything added here is 44.1/48 kHz, so it
          can appear in the REPORTED test split.
  (part)  `vehicle` at 312 clips across 2 rigs.

TWO THINGS THAT WOULD HAVE GONE WRONG, BOTH MEASURED FIRST

1. FSC22 is built from Freesound, and `freesound_ambience` is 2,996 Freesound
   files. Matching on the Freesound sound ID that BOTH keep in their filenames
   found **40 overlapping source recordings** -- 22 Insect, 9 VehicleEngine,
   3 Thunderstorm, 3 Wind, 2 Footsteps, 1 Rain. **Zero chainsaw.** Those 40 are
   excluded here by ID, and D-04's decoded-audio dedup still runs afterwards.

2. FSC22's 75 chainsaw clips are NOT 75 recordings. They come from **13**
   source recordings, and **63 of the 75 are segments of a single one**:

       segments per source recording: [63, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]

   Merged naively those 63 look like 63 independent clips and can land in both
   train and test -- exactly the leak F-32 caught. So every row here carries a
   `group` naming its SOURCE recording, and the splitter must treat that as
   the unit, not the file. VehicleEngine is fine by comparison: 61 distinct
   recordings for 75 clips.

RIGS
  The five Freesound clips are four different recordists in four places, so
  they become four rigs, not one. FSC22 is one project and becomes one rig per
  class, with `group` preserving recording identity underneath.
"""
import csv
import io
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ZIP = Path(r"C:\Users\Admin\Downloads\archive (23).zip")
DOWNLOADS = Path(r"C:\Users\Admin\Downloads")
OUT = REPO / "data" / "acoustic"

# FSC22 class -> (our class, rig). Only what the taxonomy actually needs.
WANTED = {
    "Chainsaw":      ("chainsaw", "fsc22_chainsaw"),
    "VehicleEngine": ("vehicle",  "fsc22_vehicle"),
}

FREESOUND = {                       # file substring -> rig (one per recordist)
    "funwithsound":  "fs_funwithsound",
    "derplayer":     "fs_derplayer",
    "spaudiobooks":  "fs_spaudiobooks",
    "wrinkledsack":  "fs_wrinkledsack",
}

sid = lambda s: (re.match(r"(\d+)", str(s)) or [None, None])[1]


def existing_freesound_ids() -> set:
    ids = set()
    for p in (OUT / "freesound_ambience").rglob("*"):
        if p.is_file():
            i = sid(p.name)
            if i:
                ids.add(i)
    return ids


def main() -> int:
    if not ZIP.exists():
        sys.exit(f"missing: {ZIP}")

    ours = existing_freesound_ids()
    z = zipfile.ZipFile(ZIP)
    meta = z.read("Metadata-20220916T202011Z-001/Metadata/Metadata V1.0 FSC22.csv")
    rows = list(csv.DictReader(io.StringIO(meta.decode("utf-8-sig"))))
    by_name = {x["Dataset File Name"]: x for x in rows}
    members = {Path(n).name: n for n in z.namelist() if n.lower().endswith(".wav")}

    manifest, skipped = [], {"overlap": 0, "no_audio": 0}

    for cls_fsc, (cls_ours, rig) in WANTED.items():
        dest = OUT / rig
        dest.mkdir(parents=True, exist_ok=True)
        for x in (r for r in rows if r["Class Name"] == cls_fsc):
            src_id = sid(x["Source File Name"])
            if src_id in ours:                       # (1) overlap, drop by ID
                skipped["overlap"] += 1
                continue
            member = members.get(x["Dataset File Name"])
            if not member:
                skipped["no_audio"] += 1
                continue
            name = f"{src_id}_{x['Dataset File Name']}"
            with z.open(member) as fh, open(dest / name, "wb") as out:
                shutil.copyfileobj(fh, out)
            manifest.append({
                "path": str((dest / name).relative_to(REPO)).replace("\\", "/"),
                "cls": cls_ours, "rig": rig,
                # (2) the unit the splitter must group on
                "group": f"{rig}:{src_id}",
                "source": "FSC22", "licence": "CC-BY",
                "sample_rate": 44100, "band_limited": False,
            })

    # --- the five hand-picked Freesound recordings -----------------------
    dest = OUT / "freesound_chainsaw_field"
    dest.mkdir(parents=True, exist_ok=True)
    seen = set()
    for f in sorted(DOWNLOADS.glob("*chainsaw*")):
        if not f.is_file() or "(1)" in f.name:       # the duplicate download
            continue
        rig = next((r for k, r in FREESOUND.items() if k in f.name.lower()), None)
        if rig is None:
            continue
        i = sid(f.name)
        if i in ours or i in seen:
            skipped["overlap"] += 1
            continue
        seen.add(i)
        shutil.copy2(f, dest / f.name)
        manifest.append({
            "path": str((dest / f.name).relative_to(REPO)).replace("\\", "/"),
            "cls": "chainsaw", "rig": rig,
            "group": f"{rig}:{i}",
            "source": "Freesound (hand-picked, field/distant)", "licence": "CC0",
            "sample_rate": None, "band_limited": False,
        })

    mf = OUT / "acquired_2026_09_20.json"
    mf.write_text(json.dumps(manifest, indent=1), encoding="utf-8")

    import collections
    print(f"wrote {len(manifest):,} rows -> {mf.relative_to(REPO)}")
    print(f"skipped: {skipped}")
    print()
    by_cls = collections.Counter(m["cls"] for m in manifest)
    for c, n in by_cls.items():
        sub = [m for m in manifest if m["cls"] == c]
        print(f"{c:<10} {n:>4} clips · {len({m['rig'] for m in sub})} rig(s) · "
              f"{len({m['group'] for m in sub})} source recordings")
        for rig in sorted({m["rig"] for m in sub}):
            rs = [m for m in sub if m["rig"] == rig]
            print(f"    {rig:<26}{len(rs):>4} clips, {len({m['group'] for m in rs})} recordings")
    return 0


if __name__ == "__main__":
    sys.exit(main())
