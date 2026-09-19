# Architecture

ACUMEN has two evidence branches that meet at a single fusion spine. Every
later capability — cost-awareness, decay, abstention, counterfactuals, the
dashboard — attaches to that spine or to the alert object it produces. Read
the diagram bottom-up: nothing above a box can be built before that box
exists.

## The dependency spine

```mermaid
flowchart TB
    subgraph ACOUSTIC["Acoustic branch — REAL public audio"]
        A1[YAMNet] --> A3[p_acoustic, c_acoustic]
        A2[BirdNET] --> A3
    end

    subgraph SPATIAL["Spatial branch — SIMULATED incident labels"]
        S1[GEE covariates<br/>NDVI, terrain, roads, water,<br/>settlements, fire, WorldPop] --> S2[XGBoost risk model]
        S2 --> S3[p_spatial, c_spatial]
    end

    A3 --> F1
    S3 --> F1

    subgraph FUSION["Fusion layer — THE SPINE (N1)"]
        F1[fuse: g(p_audio, p_spatial,<br/>c_audio, c_spatial, m)] --> F2[calibrate:<br/>conformal / Platt / isotonic]
        F2 --> F3[abstain:<br/>murky-middle -> ABSTAIN]
    end

    F3 --> AL[Alert object<br/>the socket everything plugs into]

    AL --> C1[cost.py — N2<br/>asymmetric cost threshold]
    AL --> C2[decay.py — N3<br/>confidence fades with age]
    AL --> C3[counterfactual.py<br/>minimal perturbation that flips the alert]
    AL --> C4[leadtime.py<br/>warning-time metric]
    AL --> DASH[dashboard.py<br/>four-panel Streamlit UI]

    style FUSION fill:#2b6cb0,color:#fff
    style AL fill:#c05621,color:#fff
```

## Why the branches are asymmetric

| | Acoustic branch | Spatial branch |
|---|---|---|
| Inputs | Real public audio (Katsis, ESC-50, Xeno-Canto, ...) | Real GEE covariates |
| Labels | Real (gunshot / not-gunshot is a fact about the recording) | **Simulated** — real poaching-incident labels are withheld for operational security |
| Claim it supports | "Our classifier detects gunshots" — provable | "Our fusion pipeline runs and behaves honestly under stated assumptions" — provable; "our model predicts real poaching risk" — **not** provable without real incidents |

This asymmetry is deliberate, not a shortcut — see
[`docs/NOVELTY.md`](NOVELTY.md#circular-evaluation) for why treating simulated
labels as ground truth would be circular evaluation, and how the codebase
guards against it structurally (the `label_source` field, described below).

## The alert object (the contract nothing may break)

```jsonc
{
  "alert_id": "str",
  "zone_id": "str",
  "timestamp": "datetime",
  "p_acoustic": 0.0,
  "p_spatial": 0.0,
  "m_missing": "str | null",        // which modality (if any) is missing/unreliable
  "p_calibrated": 0.0,               // after fusion + calibration
  "confidence_interval": [0.0, 0.0],
  "action": "ALERT | NO_ALERT | ABSTAIN",
  "species": "str",                  // drives cost
  "cost_flag": "str",                // which cost scenario triggered
  "age_minutes": 0.0,
  "p_decayed": 0.0,                  // after N3
  "counterfactuals": [],             // filled in Phase 8
  "evidence_is_real": false          // true only if spatial label_source == REAL
}
```

`rig` (on acoustic records), `label_source` (on spatial records), and
`evidence_is_real` (on the alert object) are **non-negotiable fields**. They
are what keeps real and simulated evidence traceable end to end and are the
mechanical enforcement of the project's central honesty rule. No module may
drop them; see [`CONTRIBUTING.md`](../CONTRIBUTING.md).

> **`rig` replaced `source` on 2026-09-19, and the difference is not cosmetic.**
> `source` meant the dataset folder, and folder predicts class *perfectly* —
> a 100% baseline that is a tautology, since `H(Y|folder) = 0` by construction.
> A **rig** is one physical recording setup, so folders sharing a recorder
> collapse into one (`katsis_gunshot` + `katsis_background` → `katsis_audiomoth`).
> That collapse is what turns a meaningless 100% into an honest **86.9%**, and
> it is why leave-one-source-out (D-13) groups by rig. The field that was
> described here as "the anti-shortcut tag" *was the shortcut*.
> See `notebooks/ACOUSTIC_NOTES.md` F-02.

## Build-order rules

1. Never build a module before the one it takes input from exists (check the
   phase table in [`ROADMAP.md`](ROADMAP.md)).
2. The alert object schema above is fixed early and never broken — later
   phases only add fields.
3. `rig` / `label_source` are added at ingestion and preserved by every
   downstream module. (`rig`, not `source` — see the note above.)
4. Positives and negatives in `spatial/simulate.py` are drawn the **same
   way**, differing only by the label.
5. Acoustic sources are de-duplicated **before** train/calib/test splitting.
6. The calibration split is held out chronologically and never trained on.
7. Real and simulated data never merge into one undifferentiated table.
