"""Phase 3 — generate SIMULATED incident labels for the risk model.

*** THE SINGLE MOST IMPORTANT FILE FOR SCIENTIFIC HONESTY IN THIS REPO. ***

Every zone record produced here MUST carry `label_source = "SIMULATED"`.
Positives and negatives MUST be drawn the SAME way, differing only by the
label — never by different construction logic. Building positives from one
rule and negatives from another is exactly the circular/biased-evaluation
flaw described in the knowledge-capture doc, Section 13 and build rule 27.5.4.

This is the socket Phase 10 (real-data revival) swaps out: if real
georeferenced incidents ever arrive (e.g. via KWS / Gitahi et al.), replace
this module's output with real labels and set label_source = "REAL". Nothing
downstream needs to change.
"""


def simulate_incidents(grid: list[dict], config: dict) -> list[dict]:
    """Returns grid records with `incident_label` (0/1) and
    `label_source = "SIMULATED"` added. Do not omit label_source.
    """
    raise NotImplementedError
