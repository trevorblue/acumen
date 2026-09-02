# Roadmap — The Full Phased Build Plan

Two tracks run in parallel. **WOO** (Phases 1–4) is the smallest thing that
makes a data-holder (e.g. Kenya Wildlife Service) think "this is real, and
our data would make it complete." **THESIS** (Phases 5+) completes the
academic contribution. Nothing in WOO is wasted — it's the first half of
THESIS.

The one rule that governs all phasing: **you are always adding onto a
running system, never building a new disconnected thing.** Before starting a
later phase, name exactly what it attaches to. If it doesn't attach to
something already built, it isn't ready yet.

| Phase | Track | Builds | Attaches to | "Done" looks like |
|---|---|---|---|---|
| **1 — Foundation** | WOO + THESIS | Repo skeleton, env, pull all acoustic + spatial datasets | — (creates the sockets) | `core.py` runs and loads data without crashing |
| **2 — Acoustic branch** | WOO + THESIS | Fine-tune YAMNet + BirdNET, R3 ablation | Phase 1 `acoustic/` stage | A real gunshot is correctly classified with a confidence score |
| **3 — Spatial branch** | WOO + THESIS | GEE grid, **clearly-labelled simulated** incidents, XGBoost risk model | Phase 1 `spatial/` stage | A coloured Tsavo risk map renders; the "your data goes here" slot is visible |
| **4 — Fusion + calibration** | WOO + THESIS | `g(p_audio, p_spatial, c_audio, c_spatial, m)`, calibration, abstention | Phases 2 + 3 | One honest `p_calibrated` comes out (or the system abstains) — **the spine** |
| *— end of WOO prototype —* | | | | |
| **5 — Cost + decay** | THESIS | N2 cost-aware alerting, N3 confidence decay | The calibrated score, post-Phase-4 | Threshold-vs-cost tables and decay curves |
| **6 — Lead-time metric** | THESIS | `L_i = t_i - t_first_alert_i`, recall at warning horizons | Evaluation layer, reads Phase 3 + 4 output | Warning-time metrics reported; shown to reveal what accuracy hides |
| **7 — Dashboard** | WOO (minimal) + THESIS (full) | Four-panel Streamlit UI | Alert object (Phase 4) + every field since | The panels render real pipeline data |
| **8 — Counterfactuals** | THESIS | SHAP + minimal-perturbation search | Fusion function + alert object (Phase 4) | Every alert carries a minimal, valid, honestly-scoped counterfactual |
| **9 — RL adversary** *(optional)* | THESIS | Adaptive poacher agents, environment frozen before testing | Simulation layer (replaces Phase 3's incident generator) | System shown to hold (or degrade gracefully) across multiple adversary types |
| **10+ — Real-data revival** *(if it arrives)* | Upgrade | Swap Phase 3's simulated labels for real ones | Phase 3 socket | Spatial half becomes a real, validated predictor — everything downstream upgrades automatically |

## Daily discipline

> "Did I write code yesterday?" Three no's in a row means the thesis is in
> danger. Every new idea goes in a notebook, not into the build, until the
> spine (Phase 4) works.

## What data would revive Phase 9/10 work

See [`DATA_SOURCES.md`](DATA_SOURCES.md) for the full dataset register and
exactly which restricted dataset unlocks which capability.
