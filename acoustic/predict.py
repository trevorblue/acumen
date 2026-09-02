"""Phase 2 — run trained acoustic models to produce p_acoustic / c_acoustic.

input:  acoustic records + trained model path(s)
output: same records with `p_acoustic` (threat probability) and
        `c_acoustic` (confidence) filled in.
"""


def predict(records: list[dict], model_path: str) -> list[dict]:
    raise NotImplementedError
