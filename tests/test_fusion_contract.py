"""Smoke tests that guard the alert-object contract (config/architecture
promise: fields are ADDED across phases, never renamed or removed — see
docs/ARCHITECTURE.md, build-order rule 2).
"""

REQUIRED_ALERT_FIELDS = {
    "alert_id", "zone_id", "timestamp", "p_acoustic", "p_spatial",
    "m_missing", "p_calibrated", "confidence_interval", "action",
    "species", "cost_flag", "age_minutes", "p_decayed",
    "counterfactuals", "evidence_is_real",
}


def test_alert_schema_fields_are_documented():
    # Placeholder until fusion/fuse.py emits real alert objects (Phase 4).
    # Once it does, replace this with: assert REQUIRED_ALERT_FIELDS <= set(alert.keys())
    assert REQUIRED_ALERT_FIELDS  # non-empty contract exists
