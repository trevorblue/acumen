"""Phase 4-5 — the A-E one-change-at-a-time ablation (Section 17.2).

| Config | Calibration | Abstention | Cost-aware | Decay |
|--------|-------------|------------|------------|-------|
|   A    |     No      |     No     |     No     |  No   |
|   B    |     Yes     |     No     |     No     |  No   |
|   C    |     Yes     |     Yes    |     No     |  No   |
|   D    |     Yes     |     Yes    |     Yes    |  No   |
|   E    |     Yes     |     Yes    |     Yes    | Yes   |

Isolates the effect of each component. Never introduce two changes at once.
"""

ABLATION_CONFIGS = {
    "A": dict(calibration=False, abstention=False, cost_aware=False, decay=False),
    "B": dict(calibration=True,  abstention=False, cost_aware=False, decay=False),
    "C": dict(calibration=True,  abstention=True,  cost_aware=False, decay=False),
    "D": dict(calibration=True,  abstention=True,  cost_aware=True,  decay=False),
    "E": dict(calibration=True,  abstention=True,  cost_aware=True,  decay=True),
}


def run_ablation_table(dataset, config: dict) -> dict:
    raise NotImplementedError
