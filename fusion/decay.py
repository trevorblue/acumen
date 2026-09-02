"""Phase 5 — N3, confidence decay (supporting contribution, not novelty).

Compare shapes; do not assert one without evidence: none / linear /
exponential / piecewise. Default exponential form:

    p_t = p_0 * exp(-lambda * delta_t)
"""


def decay(p_0: float, age_minutes: float, lam: float, shape: str = "exponential") -> float:
    raise NotImplementedError
