"""Phase 8 — counterfactual "what-if" explanations for each alert.

For every alert, find the smallest interpretable change that flips the
decision (or moves confidence across the abstention threshold):

    minimize  ||x - x'|| + lambda * I[decision(x') != decision(x)]

restricted to interpretable features: acoustic confidence, spatial risk
score, fire-nearby presence, species cost weight, time since last detection.

*** MANDATORY SCOPING (knowledge-capture doc, Section 8.5) ***
Counterfactuals are explanations of the MODEL'S reasoning, not claims about
real poaching drivers.
  - Acoustic-side counterfactuals (real data)      -> genuinely meaningful.
  - Spatial/fused-side counterfactuals (simulated)  -> illustrative only,
    demonstrates the method works, NOT that the drivers are real.
Every counterfactual object returned here must carry a field stating which
side it draws from, so the dashboard can label it correctly.
"""


def top_features(alert: dict, fusion_fn) -> list[str]:
    """SHAP-based feature attribution -> top-k influential features."""
    raise NotImplementedError


def find_counterfactual(alert: dict, fusion_fn, feature_ranges: dict) -> dict:
    """Returns {"perturbation": dict, "grounding": "real" | "simulated",
    "valid": bool, "minimality": float}.
    """
    raise NotImplementedError
