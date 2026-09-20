# -*- coding: utf-8 -*-
"""Fetch one 24 h recording from each Cornell ELP recorder site.

Source : s3://congo8khz-pnnn/  (Sounds of Central African Landscapes)
         Registry of Open Data on AWS -- public, no credentials.
Licence: scientific use with attribution to the Cornell Elephant Listening
         Project. NOT for media use. Cite in the thesis.

WHY ONE FILE PER SITE, not many files from one site.
The corpus already holds nn01a_20171022. What it lacks is not hours of Congo
audio, it is RECORDER POSITIONS -- `ambience` currently has one continuous
source, so a rolling-baseline detector (O19) can only be demonstrated on a
single microphone. Six sites means six rigs.

WHAT THIS DOES AND DOES NOT FIX
  does     O19's rolling baseline needs CONTINUOUS audio; this adds 144 h
  does     `ambience` rig diversity, and `test_bandlimited` material (D-31)
  does NOT the Tsavo gap (L-2). This is Congo rainforest, not Kenyan savanna.
           Nothing in this download changes that, and it must not be written
           up as if it did.

NOTE: 8 kHz. Band-limited under D-03, so train-only or test_bandlimited.
"""
import sys
import time
import urllib.request as request
from pathlib import Path

BUCKET = "https://congo8khz-pnnn.s3.us-west-2.amazonaws.com"
DEST = Path(__file__).resolve().parents[1] / "data" / "acoustic" / "congo_soundscapes"

FILES = [
    "recordings/wav/nn01b/nn01b_20171024_000000.wav",
    "recordings/wav/nn01c/nn01c_20171025_000000.wav",
    "recordings/wav/nn01d/nn01d_20171026_000000.wav",
    "recordings/wav/nn01e/nn01e_20171026_000000.wav",
    "recordings/wav/nn01f/nn01f_20171027_000000.wav",
    "recordings/wav/nn01g/nn01g_20171027_000000.wav",
]


def expected_size(key: str) -> int:
    req = request.Request(f"{BUCKET}/{key}", method="HEAD")
    with request.urlopen(req, timeout=60) as r:
        return int(r.headers["Content-Length"])


def fetch(key: str) -> str:
    name = key.rsplit("/", 1)[-1]
    out = DEST / name
    want = expected_size(key)

    if out.exists() and out.stat().st_size == want:
        return f"[skip] {name}  already complete ({want / 1e9:.2f} GB)"

    tmp = out.with_suffix(".part")
    done = tmp.stat().st_size if tmp.exists() else 0

    # resume a part-file rather than restarting an 8 GB batch on one timeout
    req = request.Request(f"{BUCKET}/{key}")
    if done:
        req.add_header("Range", f"bytes={done}-")

    t0 = time.time()
    with request.urlopen(req, timeout=120) as r, open(tmp, "ab") as fh:
        while chunk := r.read(1 << 20):
            fh.write(chunk)
            done += len(chunk)

    got = tmp.stat().st_size
    if got != want:
        return f"[FAIL] {name}  got {got:,} of {want:,} bytes -- left as .part"

    tmp.rename(out)
    mins = (time.time() - t0) / 60
    return f"[ok]   {name}  {got / 1e9:.2f} GB in {mins:.1f} min"


def main() -> int:
    DEST.mkdir(parents=True, exist_ok=True)
    print(f"destination: {DEST}")
    print(f"{len(FILES)} files, one per recorder site\n", flush=True)

    bad = 0
    for i, key in enumerate(FILES, 1):
        print(f"({i}/{len(FILES)}) {key.rsplit('/', 1)[-1]} ...", flush=True)
        try:
            line = fetch(key)
        except Exception as e:                      # noqa: BLE001
            line = f"[FAIL] {key}  {type(e).__name__}: {e}"
        print("   " + line, flush=True)
        bad += line.startswith("[FAIL]")

    # verify what is actually on disk, not what the loop believed
    print("\nverifying against the bucket:")
    for key in FILES:
        name = key.rsplit("/", 1)[-1]
        p = DEST / name
        if not p.exists():
            print(f"  MISSING  {name}")
            bad += 1
            continue
        want = expected_size(key)
        ok = p.stat().st_size == want
        print(f"  {'OK      ' if ok else 'SIZE BAD'} {name}  {p.stat().st_size / 1e9:.2f} GB")
        bad += not ok

    print(f"\n{'ALL VERIFIED' if not bad else f'{bad} PROBLEM(S)'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
