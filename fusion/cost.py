"""Phase 5 — N2, cost-aware alerting (supporting contribution, not novelty).

Decision rule: alert when expected cost of missing exceeds expected cost of
a false alarm:

    p > C_false_alarm / (C_miss + C_false_alarm)

CRITICAL: never invent one subjective cost table. Run every scenario in
config.yaml: cost.scenarios and report how threshold/recall/false-alarm-rate
move (sensitivity analysis), per knowledge-capture doc Section 7.2.
"""


def cost_threshold(c_miss: float, c_false_alarm: float) -> float:
    return c_false_alarm / (c_miss + c_false_alarm)


def apply_cost_scenario(p_calibrated: float, species: str, scenario: dict) -> dict:
    """Returns {"alert": bool, "cost_flag": str}."""
    raise NotImplementedError
