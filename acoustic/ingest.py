"""Phase 1-2 — load and preprocess raw audio into acoustic records.

> **This module is superseded by `notebooks/02_acoustic_preparation.ipynb`,
> which has RUN.** The contract below was rewritten 2026-09-19 to match what
> that notebook actually emits. Nothing here is implemented yet; when it is,
> it must read the notebook's manifest, not invent a second schema.

Contract — the real one, as written by notebook 02 §8:

    input:  raw audio files under data/acoustic/<dataset_name>/...
    output: outputs/prep/manifest.parquet, one row per prepared clip:

        clip_id       sha1(path|win)[:16], names the cached array
        clip_path     "cache/<clip_id>.npy" -- 48,000 float32 @ 16 kHz
        path          repo-relative path of the SOURCE recording
        cls           one of config.yaml: acoustic.classes (7)
        rig           the physical recording setup -- see below
        split         train | calib | test | test_crossdomain  (FOUR, not three)
        band_limited  True for 8 kHz sources; train-only under D-03
        centre        onset in seconds, or NaN when the window was random
        win           window index within `path`, for multi-window recordings

WHY `rig` AND NOT `source`
--------------------------
This module previously declared a `source` field, described as "the
anti-shortcut tag". **That field was the shortcut**, not the defence against
it. `source` meant the dataset folder, and folder predicts class perfectly:

    folder-level baseline : 100.0%   <- tautology, H(Y|folder) = 0
    RIG-level baseline    :  86.9%   <- the honest number

A `rig` is one physical recording setup, so folders sharing a recorder share a
rig -- `katsis_gunshot` and `katsis_background` are both `katsis_audiomoth`.
That collapse is what makes the baseline mean anything, and it is what makes
`katsis_background` valuable as *same-rig negatives* rather than as generic
ambience (F-02). Leave-one-source-out (D-13) groups by `rig` for this reason.

`rig` is therefore the field ARCHITECTURE.md build rule 3 requires, under the
name that survived contact with the data.

ALSO CHANGED
------------
- **Four splits, not three.** `test_crossdomain` holds the 87 usable Vietnam
  gunshots plus 460 Vietnamese ambience clips, because D-03 (band-limited is
  train-only) and D-15 (Vietnam is the cross-region test) collide on the same
  547 clips. D-24 resolves that with a third held-out split.
- **Splitting is per RECORDING, globally**, before any class logic. D-21 makes
  one file appear under two labels, and per-class splitting put the same audio
  in train under one label and test under the other (F-32).
- `timestamp` is not carried. File mtime orders the chronological calibration
  hold-out (D-05) and is then dropped; it is a property of the download, not
  of the recording, and keeping it invites treating it as the latter.
"""

from pathlib import Path


def load_dataset(dataset_dir: Path, rig: str) -> list[dict]:
    """Walk `dataset_dir`, tag every clip with `rig`, return raw records.

    `rig` is the physical recorder, NOT the folder name -- several folders map
    to one rig. See the module docstring.
    """
    raise NotImplementedError("Phase 1-2: implement per-dataset loaders")


def deduplicate(records: list[dict]) -> list[dict]:
    """De-dup near-identical clips ACROSS rigs before any split is made.

    Must run before `assign_splits` -- see build rule 27.5.5 (prevents
    train/test leakage when the same or near-identical clip appears in two
    merged datasets).

    Key on (decoded audio hash, cls), never on filename or path. A multi-label
    clip legitimately appears twice under different labels (D-21) and must not
    be deduped away; the same recording downloaded twice under different names
    must be. Only decoded audio distinguishes those two cases.
    """
    raise NotImplementedError


def assign_splits(records: list[dict], calib_fraction: float = 0.15) -> list[dict]:
    """Assign train / calib / test / test_crossdomain.

    Calibration is held out chronologically and never trained on (see
    config.yaml: fusion.calibration_holdout_fraction).

    Assign ONE split per recording, globally, before any per-class logic --
    windows cut from one recording share a microphone and a background, and
    are not independent samples (F-32).
    """
    raise NotImplementedError
