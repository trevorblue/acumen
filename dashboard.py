"""ACUMEN — the four-panel Streamlit dashboard (the artifact you show KWS).

Layout (see docs/ARCHITECTURE.md, "the 90-second demo sequence"):
    TOP-LEFT     Tsavo risk map        (spatial/predict.py -> p_spatial)
    TOP-RIGHT    Live audio detection  (acoustic/predict.py -> p_acoustic)
    BOTTOM-LEFT  Fusion panel          (fusion/fuse.py + calibrate.py)
    BOTTOM-RIGHT Alert panel           (the alert object: action, abstention,
                                         cost_flag, age, counterfactuals)

Run:
    streamlit run dashboard.py

The minimal version (Phases 1-4 only) is what the KWS "woo" prototype needs.
The full version adds the lead-time timeline and counterfactual panel once
those phases exist.
"""

import streamlit as st

st.set_page_config(page_title="ACUMEN", layout="wide")


def main() -> None:
    st.title("ACUMEN — Calibrated, Abstaining Wildlife-Threat Alerting")
    st.caption(
        "This system is honest about its own uncertainty. It does not claim "
        "to predict real poaching — spatial risk shown below is driven by "
        "clearly-labelled SIMULATED incident data until real records are "
        "available."
    )

    top_left, top_right = st.columns(2)
    bottom_left, bottom_right = st.columns(2)

    with top_left:
        st.subheader("Tsavo Risk Map")
        st.info("Wire to spatial/predict.py once Phase 3 is implemented.")

    with top_right:
        st.subheader("Acoustic Detection")
        st.info("Wire to acoustic/predict.py once Phase 2 is implemented.")

    with bottom_left:
        st.subheader("Fusion")
        st.info("Wire to fusion/fuse.py + calibrate.py once Phase 4 is implemented.")

    with bottom_right:
        st.subheader("Alerts")
        st.info("Wire to the alert object once Phase 4 is implemented.")


if __name__ == "__main__":
    main()
