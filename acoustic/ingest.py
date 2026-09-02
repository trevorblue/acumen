"""Phase 1-2 — load and preprocess raw audio into acoustic records.

Contract (see docs/ARCHITECTURE.md):
    input:  raw audio files under data/acoustic/<dataset_name>/...
    output: list[dict] acoustic records with fields:
            clip_id, source, audio_path, true_label, split, timestamp

`source` is REQUIRED on every record — it is the anti-shortcut tag that lets
downstream code verify the class label is not predictable from which dataset
a clip came from (see Appendix E, Trap 1, in the knowledge-capture doc).
"""

from pathlib import Path


def load_dataset(dataset_dir: Path, source: str) -> list[dict]:
    """Walk `dataset_dir`, tag every clip with `source`, return raw records."""
    raise NotImplementedError("Phase 1-2: implement per-dataset loaders")


def deduplicate(records: list[dict]) -> list[dict]:
    """De-dup near-identical clips ACROSS sources before any split is made.

    Must run before `assign_splits` — see build rule 27.5.5 (prevents
    train/test leakage when the same or near-identical clip appears in two
    merged datasets).
    """
    raise NotImplementedError


def assign_splits(records: list[dict], calib_fraction: float = 0.15) -> list[dict]:
    """Assign train / calib / test, keeping the calibration split held out
    chronologically and never trained on (see config.yaml: fusion.calibration_holdout_fraction).
    """
    raise NotImplementedError
