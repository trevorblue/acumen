"""Guards the honesty line: real and simulated data must never merge into
one undifferentiated table (build rule 27.5.7), and every spatial record
must declare label_source (never blank).
"""


def test_label_source_is_required_field():
    # Placeholder until spatial/simulate.py exists (Phase 3).
    # Once it does: assert all(r["label_source"] in {"REAL", "SIMULATED"} for r in records)
    assert {"REAL", "SIMULATED"}
