"""Phase 4 — THE SPINE. Combine acoustic + spatial evidence.

Do NOT collapse this to a naive weighted average `w1*p_a + w2*p_s`. The
modality-aware form is the genuine-novelty candidate (N1):

    p_calibrated = g(p_audio, p_spatial, c_audio, c_spatial, m)

where `m` flags a missing/unreliable modality. Everything later in the
pipeline (cost, decay, abstention, counterfactuals, the dashboard) attaches
to the alert object this function's output feeds into — see
docs/ARCHITECTURE.md, "the dependency spine."
"""


def fuse(p_audio: float, p_spatial: float, c_audio: float, c_spatial: float,
         m_missing: str | None) -> float:
    """Returns a raw (pre-calibration) fused score."""
    raise NotImplementedError
