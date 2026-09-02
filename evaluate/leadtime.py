"""Phase 6 — the lead-time evaluation metric (a novel contribution: this
yardstick does not currently exist in wildlife alerting).

    L_i = t_i - t_first_alert_i

Honest scope: no real number without real incident timestamps. Ship as a
formally defined metric plus a worked example on simulated data, flagged as
awaiting real-data validation (see Section 7.4).
"""


def lead_times(alerts: list[dict], incident_timeline: list[dict]) -> list[float]:
    raise NotImplementedError


def recall_at_horizons(lead_times_min: list[float], horizons_min: list[int]) -> dict:
    """e.g. {5: 0.62, 15: 0.81, 30: 0.90, 60: 0.95}"""
    raise NotImplementedError
