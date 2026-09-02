"""Phase 4+ — calibration, classification, and operational metrics.

ECE, reliability diagrams, Brier score, NLL, precision/recall/F1/AUC-ROC,
false alarms per monitoring hour, coverage + performance-vs-coverage curves,
and the Alert Severity Calibration Score (a genuinely-yours evaluation idea —
see knowledge-capture doc, Section 10.5).
"""


def expected_calibration_error(probs: list[float], outcomes: list[int], n_bins: int = 10) -> float:
    raise NotImplementedError


def brier_score(probs: list[float], outcomes: list[int]) -> float:
    raise NotImplementedError


def alert_severity_calibration_score(alerts: list[dict]) -> float:
    raise NotImplementedError
