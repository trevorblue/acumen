"""Phase 4 — make the fused score honestly probabilistic.

A calibrated score of 0.8 must be right ~80% of the time on held-out data.
Fit on a held-out set that is (a) split chronologically and (b) NEVER used
for training (config.yaml: fusion.calibration_holdout_fraction).

Supports conformal (MAPIE — the dissertation-strength choice), Platt, and
isotonic, selectable via config.yaml: fusion.calibration_method.
"""


def fit_calibrator(raw_scores: list[float], outcomes: list[int], method: str):
    raise NotImplementedError


def calibrate(raw_score: float, calibrator) -> tuple[float, tuple[float, float]]:
    """Returns (p_calibrated, confidence_interval)."""
    raise NotImplementedError
