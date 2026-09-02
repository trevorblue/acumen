"""Phase 2 — R3 ablation: does the dual-backbone design actually beat either
backbone alone? Converts an assumed novelty claim into a measured finding
(see knowledge-capture doc, Section 7.5).

Runs three configs: YAMNet-only, BirdNET-only, both-fused, and compares
accuracy, false-alarm rate, and compute cost.
"""


def run_ablation(test_records: list[dict], config: dict) -> dict:
    """Returns a results dict keyed by config name -> metrics dict."""
    raise NotImplementedError
