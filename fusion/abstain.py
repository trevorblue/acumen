"""Phase 4 — the abstention rule: "I don't know" beats a confident guess in
the murky middle. Protects trust by refusing to cry wolf.
"""


def decide_action(p_calibrated: float, abstention_band: tuple[float, float]) -> str:
    """Returns one of: "ALERT", "NO_ALERT", "ABSTAIN"."""
    raise NotImplementedError
