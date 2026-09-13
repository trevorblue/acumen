<div align="center">

# ACUMEN

**A calibrated, abstaining multimodal framework for honest wildlife-threat alerting**
*Tsavo ecosystem, Kenya — MSc thesis project*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](requirements.txt)
[![Status](https://img.shields.io/badge/status-research%20prototype-orange.svg)](docs/ROADMAP.md)
[![CI](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF.svg?logo=github-actions&logoColor=white)](.github/workflows/ci.yml)

[Overview](#overview) ·
[Architecture](#architecture) ·
[Three tiers](#the-system-in-three-tiers) ·
[Contributions](#contributions) ·
[Getting started](#getting-started) ·
[Data](#data) ·
[Data we need](#what-would-close-the-validation-gap) ·
[Docs](#documentation)

</div>

---

## Overview

ACUMEN fuses acoustic gunshot/wildlife-call detection with spatial risk
covariates to alert rangers to likely poaching threats in Tsavo.

> [!IMPORTANT]
> **ACUMEN does not claim to detect real poaching.** Georeferenced incident
> records are withheld for operational security, so no real answer key
> exists to validate a spatial predictor against. Its claim is narrower and
> fully provable: **it is honest about its own uncertainty.** When it says
> "80% threat," it is empirically right about 80% of the time. When
> evidence is thin, it says so and abstains instead of guessing.

Two evidence branches feed a single calibrated decision:

| | Acoustic branch | Spatial branch |
|---|---|---|
| Inputs | Public gunshot, vehicle, and wildlife-call recordings | Google Earth Engine covariates — NDVI, terrain, water, roads, fire, population density |
| Labels | Real | **Simulated and clearly flagged** — real incident data doesn't exist for this project |
| What it proves | "This classifier detects gunshots" | "This pipeline runs and behaves honestly under stated assumptions" |
| What it does **not** prove | — | "This predicts real poaching risk" |

That asymmetry is deliberate, not a shortcut. It's the reason the whole
project is designed the way it is — see [Why this design](#why-this-design)
below, and [`docs/NOVELTY.md`](docs/NOVELTY.md) for the full reasoning.

### Where to start

| If you're… | Read this first |
|---|---|
| An examiner or reviewer | [`docs/NOVELTY.md`](docs/NOVELTY.md) — what's claimed, what's explicitly not, and why |
| An engineer picking up the code | [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) → [`CONTRIBUTING.md`](CONTRIBUTING.md) → the module stubs |
| Asking "is this just a notebook?" | [`docs/ARCHITECTURE_TIERS.md`](docs/ARCHITECTURE_TIERS.md) — the three tiers, the simulation build, and the nine-component systems mapping |
| A data holder (KWS, conservancy, researcher) | [`docs/DATA_SOURCES.md`](docs/DATA_SOURCES.md) — what data would upgrade which claim, and in what format |
| Wondering how a decision was reached | [`docs/DECISIONS_LOG.md`](docs/DECISIONS_LOG.md) — every methodological question, with reasoning |
| Here for the research contribution | [`ACUMEN_Findings_Convergence_Report.md`](ACUMEN_Findings_Convergence_Report.md) → [`docs/PUBLICATION_STRATEGY.md`](docs/PUBLICATION_STRATEGY.md) |

## Why this design

Training and evaluating a model against labels you invented yourself is
**circular evaluation**: it always scores well, and that score means
nothing. The original framing of this project — "an AI system that detects
poaching" — collapsed under that problem, because the only labels available
for the spatial half are simulated.

The fix isn't better modeling; it's a narrower, honest claim. ACUMEN
doesn't claim to know *where poaching happens* — it claims to know *how
confident it should be*, a property fully demonstrable on data that
actually exists. Every module boundary, the mandatory `source` /
`label_source` fields on every record, and the calibration discipline in
this codebase exist to make that claim mechanically enforceable, not just
asserted in a paper.

> *"Did I, at any point, make up the answer I'm now checking against?"*
> If yes, it's rigged — get real answers, or relabel the claim as an
> openly simulated what-if. If no, the answer came from outside you, and
> passing the test means something. Every module here is built to make
> that question easy to answer.

### Why accuracy is the wrong target here

Gunshot *training* data is abundant — roughly **18,700 real recordings**
across the Katsis, Vietnam, Nieves-Acaron and Kaggle corpora. Rarity doesn't
affect training at all. It bites at deployment, and the arithmetic is the
single strongest argument for everything else on this page:

```
50 sensors × 28,800 three-second windows/day  =  1,440,000 windows/day
real gunshot sensor-detections/day            ≈            3

        base rate  ≈  2 in 1,000,000

a "99% accurate" classifier on that stream:
        true positives   =         3 × 0.99  ≈       3
        false positives  = 1,440,000 × 0.01  =  14,400

        precision = 3 / 14,403  ≈  0.02%   →   99.98% of alerts false
```

> [!IMPORTANT]
> **A 99%-accurate model is operationally worthless at this base rate**, and
> reporting its accuracy would itself be a form of dishonesty. Every design
> decision in ACUMEN is an answer to that number: the energy/VAD gate
> collapses the denominator ~100× before the model ever runs, the spatial
> branch supplies a prior, abstention stops the false-positive flood
> consuming ranger capacity, and calibration is the only thing that makes any
> threshold rational. **Rarity isn't an obstacle this project works around —
> it's the reason the project needs to exist.**

One consequence, applied throughout: **never report AUC-ROC on this problem.**
It looks excellent and means nothing under extreme imbalance. Report PR-AUC,
precision at fixed recall, and false alarms per sensor per day.

## Architecture

```mermaid
flowchart LR
    subgraph ACOUSTIC["🎙 Acoustic — real data"]
        direction TB
        A1[YAMNet + BirdNET] --> A2["p_acoustic, c_acoustic"]
    end

    subgraph SPATIAL["🛰 Spatial — real covariates, simulated labels"]
        direction TB
        S1[GEE covariates] --> S2[XGBoost risk model] --> S3["p_spatial, c_spatial"]
    end

    A2 --> FUS
    S3 --> FUS

    subgraph FUS["⚖️ Fusion spine"]
        direction TB
        F1["calibrate(g(...))"] --> F2["abstain if murky"]
    end

    FUS --> ALERT["📦 Alert object"]
    ALERT --> COST[cost.py]
    ALERT --> DECAY[decay.py]
    ALERT --> CF[counterfactual.py]
    ALERT --> LT[leadtime.py]
    ALERT --> UI["🖥 dashboard.py"]

    style FUS fill:#2b6cb0,color:#fff
    style ALERT fill:#c05621,color:#fff
```

Full diagram, the alert-object schema, and the build-order rules that keep
every module honest: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

### The decision the system is actually built to make

Most alerting systems have two outcomes. ACUMEN has three — and the third
one is the point:

```mermaid
flowchart TD
    P["p_calibrated<br/><sub>calibrated confidence</sub>"] --> Q{"Is the evidence<br/>strong enough<br/>either way?"}

    Q -->|"confident threat"| A["🚨 ALERT<br/><sub>act on this</sub>"]
    Q -->|"confident all-clear"| N["✓ NO_ALERT<br/><sub>stand down</sub>"]
    Q -->|"murky middle"| AB["🤷 ABSTAIN<br/><sub>says so, rather than<br/>spending ranger trust<br/>on a guess</sub>"]

    A --> EX["every outcome carries a counterfactual:<br/><sub>'if X were different, this would have flipped'</sub>"]
    N --> EX
    AB --> EX

    style AB fill:#c05621,color:#fff
    style A fill:#9b2c2c,color:#fff
    style N fill:#276749,color:#fff
```

A system that always answers is easy to build and easy to distrust. False
alarms are what make rangers stop responding, so a system that knows when
to stay quiet is worth more in the field than one with a marginally better
accuracy score.

### The alert object

Every module downstream of the fusion spine reads and writes this one
contract. It is fixed early and never broken — later phases only add
fields, never remove or repurpose them:

```jsonc
{
  "alert_id": "str",
  "zone_id": "str",
  "timestamp": "datetime",
  "p_acoustic": 0.0,
  "p_spatial": 0.0,
  "m_missing": "str | null",     // which modality is missing/unreliable
  "p_calibrated": 0.0,           // after fusion + calibration
  "confidence_interval": [0.0, 0.0],
  "action": "ALERT | NO_ALERT | ABSTAIN",
  "species": "str",              // drives cost weighting
  "cost_flag": "str",
  "age_minutes": 0.0,
  "p_decayed": 0.0,              // confidence after time-decay
  "counterfactuals": [],
  "evidence_is_real": false      // true only if the spatial label_source is REAL
}
```

`source`, `label_source`, and `evidence_is_real` are **non-negotiable
fields**. They are what keeps real and simulated evidence traceable end to
end — the mechanical enforcement of the project's central honesty rule. No
module may drop them.

### Confidence doesn't stay still

An alert from forty minutes ago is not the same evidence as one from forty
seconds ago. Confidence decays with age, and a stale alert is
down-weighted rather than silently treated as current:

```mermaid
stateDiagram-v2
    [*] --> Fresh: detection fires
    Fresh --> Aging: time passes
    Aging --> Stale: p_decayed falls below threshold
    Stale --> [*]: dropped from the active picture

    Fresh --> Confirmed: corroborated by a second modality
    Aging --> Confirmed: corroborated by a second modality
    Confirmed --> [*]: acted on

    note right of Aging
        p_decayed = decay(p_calibrated, age_minutes)
    end note
```

### What happens when a shot is fired

```mermaid
sequenceDiagram
    participant P as Poacher
    participant S as Acoustic sensor
    participant AC as Acoustic branch
    participant SP as Spatial branch
    participant F as Fusion spine
    participant R as Ranger

    P->>S: gunshot
    S->>AC: audio clip (ambience + shot, attenuated)
    AC->>F: p_acoustic, c_acoustic
    SP->>F: p_spatial, c_spatial (zone covariates)
    Note over F: fuse → calibrate → threshold
    alt confident
        F->>R: alert + counterfactual + cost flag
        Note over R: lead time = t_alert − t_shot
    else murky
        F-->>R: ABSTAIN (logged, not surfaced as a threat)
    end
```

## The system, in three tiers

The architecture is deliberately split into three tiers, and **the tiering is
itself the epistemic argument.** A thesis that blurs "proven", "designed" and
"aspirational" invites an examiner to doubt all three. Drawing the lines
first, and stating exactly which claims survive under which data conditions,
turns *"we couldn't get poaching data"* from an apology into a methodological
position.

| | Tier | What it is | Status |
|---|---|---|---|
| **A** | **Thesis system** | A complete alerting system running inside a hyperrealistic virtual Tsavo. Uses only the 33 real datasets on disk plus clearly-flagged simulated incident labels | ✅ **Buildable today — this is what gets submitted** |
| **B** | **Data-unlocked** | Same architecture. Real incident/patrol/audio data replaces simulated labels, and the simulation becomes a *fitted digital twin* | ⬜ Blocked on partner data |
| **C** | **Field system** | Physical sensors, edge inference, store-and-forward over LoRa, live alerts to rangers | ⬜ **Designed and specified, not demonstrated** |

**Nothing is rebuilt between tiers.** The fusion, calibration, abstention,
cost and explanation layers are written once in Tier A and are identical in
Tier C; only what feeds them changes. The simulation never disappears either —
it changes job three times: it is *the world* in A, a *fitted digital twin*
in B, and the *pre-production testbed* in C, where new calibrators and
thresholds are shadow-tested before they ever touch live hardware.

Full specification, including the tier inheritance contract, every tool choice
with its rejected alternative, and what the architecture deliberately refuses
to build: [`docs/ARCHITECTURE_TIERS.md`](docs/ARCHITECTURE_TIERS.md).

### Tier A architecture

Read it left to right in nine numbered stages. **Every box names the tool that
builds it.** The critical structural fact: the simulation (stage 3) is not a
step in the pipeline, it is the *enclosure* stages 4 and 5 happen inside.

```mermaid
flowchart LR

%% ══════════════ 1. REAL DATA ══════════════
subgraph ST1["① REAL DATA ON DISK — 42 GB, all verified"]
    direction TB
    A1["<b>Audio corpora</b><br/>33 datasets · 18,700 gunshots<br/>28k background · 9k wildlife<br/><i>DVC</i>"]
    A2["<b>Earth Engine covariates</b><br/>elevation · slope · TRI · NDVI · NDWI<br/>water · roads · land cover · rainfall<br/><i>earthengine-api · rasterio</i>"]
    A3["<b>Lion telemetry</b><br/>3,619 real Movebank fixes<br/><i>movingpandas</i>"]
end

%% ══════════════ 2. PREPARE ══════════════
subgraph ST2["② PREPARE — fit parameters before building anything"]
    direction TB
    B1["<b>HMM state segmentation</b><br/>extract step-length + turn-angle<br/>distributions from REAL tracks<br/><i>hmmlearn</i>"]
    B2["<b>Zonal statistics</b><br/>rasters → one row per 1 km cell<br/><i>rasterstats · geopandas</i>"]
    B3["<b>Grid store</b><br/>~22,000 cells, queryable<br/><i>DuckDB + spatial</i>"]
    B2 --> B3
end

A1 --> ST3
A3 --> B1
A2 --> B2
B3 --> ST3
B3 --> ST6
B1 --> ST3

%% ══════════════ 3. THE SIMULATION ══════════════
subgraph ST3["③ THE VIRTUAL TSAVO — the enclosure · Phase 9a CORE"]
    direction TB
    C1["<b>S1 · World state</b><br/>real covariates held in memory<br/>O-1 lookup every tick<br/><i>NumPy · DuckDB</i>"]
    C2["<b>S3 · Movement · M3</b><br/>CRW von Mises + SSF logit + Boids<br/>parameters FITTED, not invented<br/><i>numba · scipy.stats</i>"]
    C3["<b>S4 · Scenarios · M1</b><br/>entry points drawn from a covariate<br/>probability surface, seeded RNG<br/><i>NumPy</i>"]
    C4["<b>S6 · Alarm cascade · F1</b><br/>hear → flee → call → propagate<br/>makes the SECOND signal<br/><i>networkx</i>"]
    C5["<b>S5 · Acoustic propagation · M2</b><br/>real gunshot WAV attenuated by distance,<br/>air absorption, terrain occlusion from the<br/>real DEM, vegetation; mixed with real<br/>Kenyan ambience + real alarm calls<br/><i>pyroomacoustics · librosa · soundfile</i>"]
    C1 --> C2 --> C3 --> C4 --> C5
end

%% ══════════════ 4. SENSING ══════════════
subgraph ST4["④ SENSING — inside the simulation, but the model is REAL"]
    direction TB
    D1["<b>S7 · Virtual sensors</b><br/>each receives its OWN waveform,<br/>never a boolean. Placement sweep = F2<br/><i>TensorFlow</i>"]
    D2["<b>Dual-backbone classifier</b><br/>YAMNet ‖ BirdNET, two-phase<br/>transfer learning. Ablation = S3/R3<br/><i>tensorflow-hub · birdnetlib</i>"]
    D1 --> D2
end

ST3 --> ST4

%% ══════════════ 5. SPATIAL BRANCH ══════════════
subgraph ST6["⑤ SPATIAL BRANCH — real covariates, SIMULATED labels"]
    direction TB
    E1["<b>Risk model</b><br/>XGBoost primary<br/>vs LightGBM · RandomForest ·<br/>LogReg · MaxEnt<br/><i>xgboost · lightgbm · elapid</i>"]
    E2["<b>Simulated incident labels</b><br/>evidence_is_real = false<br/>training input ONLY"]
    E3["<b>🗺 RISK SURFACE</b><br/>one calibrated value per 1 km cell<br/>= the Tsavo risk map"]
    E2 -.->|"never leaves this box"| E1
    E1 --> E3
end

%% ══════════════ 6. EVIDENCE BUS ══════════════
F1["<b>⑥ EVIDENCE BUS</b><br/>one schema, every modality<br/>source · label_source ·<br/>evidence_is_real NON-NULLABLE<br/><i>Pydantic v2</i>"]

D2 -->|"p_acoustic, c_acoustic"| F1
E3 -->|"p_spatial, c_spatial"| F1

%% ══════════════ 7. DECISION CORE ══════════════
subgraph ST7["⑦ DECISION CORE — identical code in Tier C"]
    direction TB
    G1["<b>Fuse</b><br/>g p,c,m — m = missingness mask<br/><i>NumPy, deliberately framework-free</i>"]
    G2["<b>Calibrate</b><br/>Platt · isotonic · conformal<br/>versioned SEPARATELY from the model<br/><i>scikit-learn · MAPIE</i>"]
    G3["<b>Abstain</b><br/>τℓ = 0.35 · τu = 0.65<br/>three outcomes, never a bare score<br/><i>plain Python</i>"]
    G4["<b>Cost + decay</b><br/>argmin expected cost<br/>confidence decays with evidence age<br/><i>plain Python</i>"]
    G5["<b>Counterfactual</b><br/>minimal change that flips the call,<br/>generated AT decision time<br/><i>DiCE</i>"]
    G1 --> G2 --> G3 --> G4 --> G5
end

F1 --> ST7

%% ══════════════ 8. OUTCOMES ══════════════
G5 --> H1["🚨 <b>ALERT</b><br/>dispatch"]
G5 --> H2["🤷 <b>ABSTAIN</b><br/>hold · watch · say why"]
G5 --> H3["✓ <b>NO_ALERT</b><br/>stand down"]

%% ══════════════ 9. EVAL, VALIDATE, OPERATE ══════════════
subgraph ST9["⑨ EVALUATE · VALIDATE · OPERATE"]
    direction TB
    I1["<b>L4 Evaluation</b><br/>lead time Lᵢ · recall at horizon<br/>PR-AUC · Brier · ECE · ablations<br/>never AUC-ROC<br/><i>scikit-learn · custom</i>"]
    I2["<b>L4b Simulation validation</b><br/>face validity · macro-pattern checks ·<br/>sensitivity · property tests in CI<br/><i>SALib · pytest</i>"]
    I3["<b>L5 Ops</b><br/>runs · artefacts · circularity gate<br/><i>MLflow · DVC · Docker · Actions</i>"]
    I4["<b>L6 Console</b><br/>risk map · scenario playback ·<br/>alert inspector · calibration<br/><i>Streamlit · pydeck · plotly</i>"]
end

H1 --> ST9
H2 --> ST9
H3 --> ST9
E3 -.->|"rendered"| I4
ST3 -.->|"agent-ticks, sweeps"| I2

style ST3 fill:#c05621,color:#fff
style ST4 fill:#9b2c2c,color:#fff
style ST6 fill:#4a5568,color:#fff
style E3 fill:#276749,color:#fff
style F1 fill:#2b6cb0,color:#fff
style ST7 fill:#2b6cb0,color:#fff
style H2 fill:#c05621,color:#fff
```

### Reading it in one paragraph

Real audio, real covariates and real lion tracks sit on disk **①**. Before
anything is built, the lion tracks are fitted with a hidden Markov model to
extract genuine movement statistics, and the rasters are reduced to one row
per square kilometre **②**. Those feed the simulation **③**, which is a
virtual Tsavo: real terrain, agents moving on fitted parameters, poachers
entering at covariate-weighted points, alarm calls cascading, and a real
gunshot waveform physically attenuated across the landscape. Sensors inside
that world **④** each receive their own waveform and score it with the real
trained dual-backbone classifier. Separately, the same grid trains a spatial
risk model **⑤** whose output is the Tsavo risk map — and whose simulated
labels never leave that box. Both branches emit records onto one bus **⑥**
where provenance is a non-nullable field. The decision core **⑦** fuses,
calibrates, applies the abstention thresholds, weighs cost, and writes a
counterfactual, producing one of three outcomes **⑧**. Everything is then
evaluated, validated and operated **⑨**.

### Every tool, and what it is responsible for

| Stage | Tool | Responsible for |
|---|---|---|
| ① | **DVC** | Versioning 42 GB by content hash; the `dvc repro` pipeline DAG |
| ① | **earthengine-api** | Building the covariate stack once, offline. Never called at decision time |
| ① | **rasterio · geopandas · shapely** | Raster and vector I/O |
| ① | **movingpandas** | Handling real GPS trajectories as trajectories, not point soup |
| ② | **hmmlearn** | Behavioural-state segmentation of real lion tracks → the step-length and turn-angle distributions the simulation moves on |
| ② | **rasterstats** | Zonal reduction of rasters onto the 1 km grid |
| ②⑨ | **DuckDB + spatial** | The grid, every simulated agent-tick, evidence records, alert objects. Embedded, columnar, serverless |
| ③ | **Mesa** | ABM scaffolding: scheduler, spatial index, agent lifecycle, data collector |
| ③ | **numba · NumPy** | JIT on the movement inner loop. Decides whether a sweep takes 20 minutes or overnight |
| ③ | **scipy.stats** | von Mises turning angles, gamma step lengths |
| ③ | **networkx** | The alarm-propagation cascade graph |
| ③ | **pyroomacoustics** | Physically plausible propagation: spreading, air absorption, occlusion. This is what makes the audio *hyper*realistic rather than just quieter |
| ③ | **librosa · soundfile** | Composing each sensor's waveform; mel-spectrograms |
| ④ | **TensorFlow · tensorflow-hub** | YAMNet backbone, two-phase transfer learning |
| ④ | **birdnetlib** | BirdNET backbone, the bioacoustic half of the ablation |
| ⑤ | **XGBoost** | Primary spatial risk model. Tabular, sparse, heterogeneous — where trees still win |
| ⑤ | **LightGBM · scikit-learn** | Comparison set: LightGBM, RandomForest, logistic-regression floor |
| ⑤ | **elapid** | **MaxEnt**, the presence-only standard in species-distribution modelling. Its absence would be the first question from an ecology examiner |
| ⑥ | **Pydantic v2** | The Evidence Record. Makes `evidence_is_real` a *type error* when missing, not a convention that rots |
| ⑥ | **Pandera** | DataFrame-level schema contracts, where Pydantic guards records |
| ⑦ | **NumPy / plain Python** | Fusion, abstention rule, cost argmin, decay — deliberately framework-free so an examiner can read them line by line |
| ⑦ | **scikit-learn** | Platt scaling and isotonic calibration, serialised as an artefact separate from the model |
| ⑦ | **MAPIE** | Conformal prediction sets with distribution-free coverage |
| ⑦ | **DiCE** | Counterfactuals. *Not* SHAP — SHAP is attribution, which answers a different question |
| ⑨ | **SALib** | Sobol and Morris sensitivity. This *is* objective O11 / finding F4 |
| ⑨ | **MLflow** | Runs, params, metrics; model and calibrator registered as separate artefacts |
| ⑨ | **pytest · ruff · GitHub Actions** | CI, lint, and the circularity gate that fails the build if a simulated label reaches an evaluation path |
| ⑨ | **Docker** | Reproducible environment an examiner can actually run |
| ⑨ | **Streamlit · pydeck · plotly** | The console. Renders a stored run; computes nothing |

> [!NOTE]
> **Where the risk map lives.** The spatial branch is *not* inside the
> simulation. The same real covariate grid feeds both: the simulation uses it
> to drive terrain, movement and acoustic attenuation, while the spatial
> branch runs zonal statistics over it and trains a risk model on top. The
> output is the **risk surface** — one value per 1 km cell, the coloured Tsavo
> risk map that Phase 3 delivers. At decision time the fusion layer looks up
> `p_spatial` for the cell an acoustic detection came from.
>
> The dotted arrow matters: **simulated incident labels touch the risk model
> during training only.** They never enter the Evidence Bus, and every
> downstream record carries `evidence_is_real = false` for anything resting on
> them. This is why the risk map is an *illustrative* product in Tier A and
> becomes a *validated* one only in Tier B, when real incident records replace
> that dotted input.

Four things that diagram is saying:

1. **The sensors sit inside the simulation, and they run the real model.** A
   virtual sensor receives a physically-composed real waveform, not a boolean,
   and scores it with the actual trained YAMNet+BirdNET classifier. The
   acoustic branch is never simulated; only the *delivery of audio to it* is.
2. **Everything right of the Evidence Bus is tier-invariant.** Moving to
   physical hardware swaps what feeds the bus and changes nothing downstream.
3. **Two modalities, two provenance classes, one decision.** The acoustic path
   is real end to end. The spatial path has real covariates but simulated
   labels, so the risk surface it produces is illustrative. Fusion combines
   them *while keeping that distinction attached to every record*, which is
   what the missingness mask `m` and the provenance fields exist for.
4. **Calibration visibly corrects overconfidence.** In the worked example a
   raw fused score of 0.71 becomes a calibrated 0.58, which lands *between*
   the thresholds and produces `ABSTAIN` — the outcome a thresholded
   classifier cannot produce.
Supporting layers, all part of Tier A: **L4** evaluation (lead time, PR-AUC,
ECE, ablations), **L4b** simulation validation (the four non-data-grounded
means: face validity, macro-pattern plausibility, SALib sensitivity, and
internal-consistency property tests in CI), **L5** persistence and ops
(DuckDB, MLflow, DVC, Docker, the circularity gate), and **L6** the Streamlit
console.

> [!NOTE]
> **On systems completeness.** Sculley et al. (2015), *Hidden Technical Debt
> in Machine Learning Systems*, makes the canonical point that ML code is a
> small fraction of a real ML system, surrounded by nine infrastructure
> components. Tier A addresses **all nine** — seven fully, and two
> (machine-resource management, serving infrastructure) at a scale appropriate
> to a single-node research system. Note the ninth, monitoring: normally the
> component a student cannot demonstrate without a live deployment. **The
> simulation supplies the stream to monitor.**

## Contributions

Locked 2026-09-07 after a multi-advisor convergence on what simulation is
and isn't allowed to claim — full debate record at
[`ACUMEN_Findings_Convergence_Report.md`](ACUMEN_Findings_Convergence_Report.md).
The rule that settled it: *a simulation finding is real when it measures
how the method behaves; it is not a finding when it claims how the world
is.*

| Tier | Count | Examples |
|---|---|---|
| Core novelty | 3 | Modality-aware calibrated abstaining fusion · lead-time evaluation metric · counterfactual "what-if" alert explanations |
| Supporting (own, not novel) | 3 | Cost-aware alerting · temporal confidence decay · dual-backbone ablation |
| Simulation findings (locked) | 4 | Alarm-propagation effect on lead time · sensor placement · multi-poacher load · sensitivity analysis |
| Methodology contributions | 4 | Covariate-weighted scenario generation · audio-grounded simulation · CRW+SSF+Boids movement model · counterfactuals in dynamic settings |

**Eight of the fifteen objectives (O8–O15) are delivered by the simulation**,
carrying all four methodology contributions and all four simulation findings.
That is why Phase 9a is core rather than optional, and why the simulation is
built as the environment the system runs inside rather than a module bolted
onto it.

Exact claim wording, what's explicitly excluded (agent realism, real
poaching prediction, real Tsavo lead-time), the formulas and citations
behind the simulation mathematics, and why quantum computing doesn't fit
here: [`docs/NOVELTY.md`](docs/NOVELTY.md).

## Repository structure

<details>
<summary>Full directory tree</summary>

```
acumen/
├── core.py                  # central controller — runs the pipeline end-to-end
├── dashboard.py              # Streamlit 4-panel dashboard
├── config.yaml                # every threshold/path/research-choice, nothing hard-coded
├── requirements.txt
├── pyproject.toml             # ruff + pytest config
│
├── data/
│   ├── acoustic/               # raw audio, gitignored — see docs/DATA_SOURCES.md
│   ├── spatial/                 # GEE exports, gitignored
│   └── simulated/                # simulated incident labels, clearly separated
│
├── acoustic/                   # real data
│   ├── ingest.py                  # load + tag with `source` (anti-shortcut)
│   ├── train.py                    # fine-tune YAMNet / BirdNET
│   ├── predict.py                   # -> p_acoustic, c_acoustic
│   └── ablation.py                   # dual-backbone vs single-backbone
│
├── spatial/                    # simulated labels, real covariates
│   ├── extract.py                 # GEE covariates into a Tsavo grid
│   ├── simulate.py                 # simulated incidents — see its docstring
│   ├── train.py                     # XGBoost risk model
│   └── predict.py                    # -> p_spatial, c_spatial
│
├── fusion/                     # the spine
│   ├── fuse.py                    # g(p_audio, p_spatial, c_audio, c_spatial, m)
│   ├── calibrate.py                 # conformal / Platt / isotonic
│   ├── abstain.py                    # murky-middle -> ABSTAIN
│   ├── cost.py                        # cost-aware alerting
│   └── decay.py                        # confidence decay
│
├── explain/
│   └── counterfactual.py       # SHAP + minimal-perturbation search
│
├── evaluate/
│   ├── metrics.py                # ECE, Brier, reliability, coverage
│   ├── leadtime.py                 # the lead-time metric
│   └── ablation_table.py            # one-change-at-a-time ablation table
│
├── agents/                     # optional, later phase
│   ├── environment.py             # frozen before evaluation
│   └── rl_agent.py                  # adaptive adversary
│
├── tests/                      # contract tests (schema + honesty guards)
├── notebooks/                  # exploratory work — never the source of truth
├── outputs/                    # models, figures, logs — gitignored
│
├── docs/                       # see Documentation below
├── CONTRIBUTING.md
├── CITATION.cff
└── .github/                     # CI workflow + issue/PR templates
```

</details>

## Getting started

```bash
git clone https://github.com/trevorblue/acumen.git
cd acumen

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

> [!NOTE]
> The codebase currently ships **Phase 1 scaffolding**: every module is a
> fully-specified stub — signature plus a docstring describing its
> contract — not a placeholder, and not yet a trained model. See the
> [roadmap](#roadmap) for exactly what exists and what comes next.

```bash
pytest              # contract tests — currently guard the schema, not behaviour
ruff check .         # lint
streamlit run dashboard.py   # the (currently empty) four-panel UI shell
```

Google Earth Engine access requires a Google account with GEE enabled —
run `earthengine authenticate` before `spatial/extract.py`.

## Data

The acoustic branch runs entirely on public data. The spatial branch's
*covariates* are public; its *incident labels* are simulated because real
ones are withheld. 33 real datasets are acquired and content-verified as of
this writing — not just checked for file size, but for actual content
(magic bytes, real species names in shapefile attribute tables, correct
geographic bounds). Full register and access routes:
[`docs/DATA_SOURCES.md`](docs/DATA_SOURCES.md).

What data would close the validation gap — exact fields, realistic volumes,
sensitivity safeguards, and what a data partner gets in return:
[`docs/DATA_REQUIREMENTS.md`](docs/DATA_REQUIREMENTS.md). The research
agenda that data would open up, plus the failure modes planned for in
advance: [`docs/RESEARCH_PROGRAMME.md`](docs/RESEARCH_PROGRAMME.md).

## What would close the validation gap

The spatial branch is the honest weak point: real covariates, simulated
incident labels. One dataset changes that, and the request is deliberately
tiered so that a partial answer is still useful — a single all-or-nothing
ask usually gets a polite no.

| Tier | What | Sensitivity | What it unlocks |
|---|---|---|---|
| **0** | Ranger post locations · patrol-effort aggregates · response-time distributions · census counts per block | Low | Response times give the lead-time metric a real baseline — "12 minutes of warning" currently has nothing to compare against. Census counts replace guessed animal density |
| **1** | Poaching incidents **>5 years old**, snapped to a 5–10km grid, dates rounded to month | Low–medium | **Breaks circular evaluation on its own.** Historical data is far less operationally sensitive than recent — the highest value-to-resistance ask on the list |
| **2** | Carcass records (incl. decomposition stage → time-since-death) · human-wildlife conflict records · recent incidents, coarsened | Medium | Time-since-death reveals the *real current detection latency* — the number this project claims to improve. HWC records are usually far easier to obtain and still spatially informative |
| **3** | Precise recent coordinates · arrest/intelligence records · entry routes | High | Deployment-grade modelling — **deliberately not requested.** Asking for operationally sensitive data can poison the whole request, and the research doesn't need it |

Two asks sit outside that table and are worth separating out:

- **Any real Tsavo field audio** — even *unlabelled* ambient recordings.
  Near-zero sensitivity, and it is exactly the target-domain background
  needed to attack the Belize→Kenya transfer problem. Probably the single
  most winnable ask here.
- **Collared elephant/rhino telemetry** — the only thing that could ever
  validate the movement models underpinning the simulation layer, which
  currently cannot be validated even in principle.

**An uncomfortable but important constraint:** even in the best case, N will
be small. Kenya's elephant poaching collapsed after the 2012–2014 peak, so a
10–15 year window might realistically yield a few hundred to ~1,500 records
— not tens of thousands. That is not a problem for this design: gradient-
boosted trees on zonal covariates are correctly sized for a few hundred
events, where a CNN on raw imagery would be hopeless. The architecture
already anticipated the data regime that actually exists.

Full field-level schemas, per-claim volume justifications, sensitivity
safeguards, and what a partner receives in return:
[`docs/DATA_REQUIREMENTS.md`](docs/DATA_REQUIREMENTS.md). What the data
would open up, and the failure modes planned for in advance:
[`docs/RESEARCH_PROGRAMME.md`](docs/RESEARCH_PROGRAMME.md).

## Roadmap

Ten phases across two parallel tracks — **WOO**, the prototype that earns
real data access, and **THESIS**, the full contribution — plus 15
objectives (O1–O15), each mapped to exactly one contribution and phase.

| | Phase | Track | "Done" looks like | Status |
|---|---|---|---|---|
| 1 | Foundation | WOO + THESIS | Repo skeleton, env, all datasets pulled and verified | ✅ **Complete** |
| 2 | Acoustic branch | WOO + THESIS | A real gunshot is correctly classified with a confidence score | 🔜 **Next up** |
| 3 | Spatial branch | WOO + THESIS | A coloured Tsavo risk map renders; the "your data goes here" slot is visible | ⬜ Queued |
| 4 | Fusion + calibration | WOO + THESIS | One honest `p_calibrated` comes out — or the system abstains | ⬜ Queued |
| — | *end of WOO prototype* | | | |
| 5 | Cost + decay | THESIS | Threshold-vs-cost tables and decay curves | ⬜ Queued |
| 6 | Lead-time metric | THESIS | Warning-time metrics reported | ⬜ Queued |
| 7 | Dashboard | THESIS | The four panels render real pipeline data | ⬜ Queued |
| 8 | Counterfactuals | THESIS | Every alert carries a minimal, valid, honestly-scoped counterfactual | ⬜ Queued |
| 9a | **Simulation environment** | THESIS | The full alert pipeline runs end-to-end inside a synthetic park and emits real Evidence Records | ⬜ **Core** |
| 9b | RL adversary | THESIS | System holds (or degrades gracefully) across adversary types | ⬜ Optional |
| 10 | Real-data revival | Upgrade | Simulated labels swapped for real ones — everything downstream upgrades automatically | ⬜ If data arrives |

> [!IMPORTANT]
> **Phase 9 was reclassified on 2026-09-14.** It had been labelled wholly
> "optional", which was wrong: **eight of the fifteen objectives (O8–O15) live
> in the simulation**, carrying all four methodology contributions and all four
> simulation findings. If the simulation is optional, over half the thesis is
> optional. It is now split into **9a — simulation environment (core)** and
> **9b — RL adversary (optional)**.

Full table with per-phase dependencies and the objectives mapping:
[`docs/ROADMAP.md`](docs/ROADMAP.md).

## Evaluation

- **Calibration** — ECE, reliability diagrams, Brier score, NLL
- **Classification** — precision, recall, F1, AUC-ROC
- **Operational** — false alarms per monitoring hour
- **Abstention** — coverage, performance-vs-coverage curves
- **Lead-time** — mean/median warning time, recall at ≥5/15/30/60-minute horizons
- **Counterfactuals** — validity, minimality, plausibility
- **Ablation** — a strict one-change-at-a-time table, never two changes at once

Baselines always include acoustic-only, spatial-only, naive unweighted
fusion, logistic-regression fusion, and uncalibrated fusion, so calibration
and abstention have to earn their keep, not be assumed to.

> [!WARNING]
> **AUC-ROC is not reported on the detection task.** At a base rate near two
> in a million it flatters every model and distinguishes none of them. PR-AUC,
> precision at fixed recall, and false alarms per sensor per day are the
> metrics that track what a ranger actually experiences.

### Models actually trained

One model per task is an assertion; a benchmarked set is a result.

| Task | Primary and comparison set | Data |
|---|---|---|
| Acoustic classification | **YAMNet ‖ BirdNET** dual backbone, two-phase transfer learning. Baselines to beat: MFCC+SVM, MFCC+RandomForest, small CNN from scratch | **Real** |
| Spatial risk | **XGBoost** primary, with LightGBM, RandomForest, logistic regression, and **MaxEnt** — the presence-only standard in species-distribution modelling | Real covariates, **simulated labels** |
| Animal movement | **LSTM/Transformer** on GPS sequences and **HMM** behavioural-state segmentation, used to fit the simulation's movement parameters | **Real** — 3,619 lion fixes |
| Fusion `g(·)` | Rule-based vs. learned MLP vs. weighted average — the comparison is itself a result | Mixed |
| Calibration | Platt, isotonic, temperature scaling, conformal (MAPIE) | Held-out |

> [!CAUTION]
> **The temporal-model circularity trap.** Training a sequence model on
> *simulated incident sequences* teaches it the generator's dynamics, not the
> world's — that is circular. LSTMs are legitimate here only where the
> sequences are **real**: the Movebank GPS tracks and the acoustic waveforms.
> The thesis states explicitly which side of that line every model sits on.

## Limitations

> [!WARNING]
> These are not caveats added for modesty — they define the boundary of
> what this project is allowed to claim. Crossing any of them turns a
> defensible result into an indefensible one.

- **No real poaching-incident data.** The spatial model is trained and
  evaluated on simulated labels. Every claim about it is scoped as
  illustrative or "under stated simulated assumptions," never real-world
  prediction.
- **Acoustic transfer is assumed, not validated.** Models train on
  Belize/public recordings; performance on real Tsavo field audio is
  untested without deployed sensors.
- **Spatial-side counterfactuals explain the model's own reasoning, not
  real poaching drivers.** Only acoustic-side counterfactuals are grounded
  in real data.
- **No causal claims.** Deterrence and patrol-impact questions require real
  treatment data this project does not have.
- **Optional RL-adversary results support only "robustness under simulated
  adversaries,"** never "proof against real poachers."

Full list of claims this project explicitly does not make, and why:
[`docs/NOVELTY.md`](docs/NOVELTY.md).

## Documentation

| Document | Covers |
|---|---|
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Full pipeline diagram, alert-object schema, build-order rules |
| [`docs/ARCHITECTURE_TIERS.md`](docs/ARCHITECTURE_TIERS.md) | The three tiers and how they inherit, the Tier A simulation build (S1–S9), every tool choice with its rejected alternative, and what the architecture deliberately refuses to build |
| [`docs/ROADMAP.md`](docs/ROADMAP.md) | The 10-phase build plan, WOO vs THESIS tracks, objectives O1–O15 |
| [`docs/DATA_SOURCES.md`](docs/DATA_SOURCES.md) | Every dataset, access routes, the data-request framing |
| [`docs/NOVELTY.md`](docs/NOVELTY.md) | What's novel, what's dead, circular evaluation, the simulation mathematics, literature-verification method |
| [`docs/DECISIONS_LOG.md`](docs/DECISIONS_LOG.md) | Running log of methodological questions, reasoning, decisions, and limitations accepted deliberately |
| [`docs/DATA_REQUIREMENTS.md`](docs/DATA_REQUIREMENTS.md) | What data would close the validation gap — exact fields, volumes, sensitivity safeguards, and what partners get back |
| [`docs/RESEARCH_PROGRAMME.md`](docs/RESEARCH_PROGRAMME.md) | The full research agenda real data would open up, constraints, and failure modes planned for in advance |
| [`docs/PUBLICATION_STRATEGY.md`](docs/PUBLICATION_STRATEGY.md) | Thesis title, abstract structure, publishability assessment, the three-paper plan |
| [`ACUMEN_Findings_Convergence_Report.md`](ACUMEN_Findings_Convergence_Report.md) | Full record of the multi-advisor findings/novelty debate |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Non-negotiable engineering rules that keep results honest |
| [`ACUMEN_Complete_Knowledge_Capture_v2.md`](ACUMEN_Complete_Knowledge_Capture_v2.md) | The complete research log — every decision, dead end, and formula, with reasoning |

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). In short: never build a module
before what it depends on exists, never break the alert-object schema,
never let real and simulated data merge into one undifferentiated table,
and never tune a test environment because the system scored badly against
it.

## Citation

```bibtex
@software{acumen2026,
  title  = {ACUMEN: Acoustic-Covariate Unified Monitoring for Ecological
            Networks -- A Calibrated, Abstaining Multimodal Framework for
            Honest Wildlife-Threat Alerting},
  author = {{ACUMEN Project}},
  year   = {2026},
  url    = {https://github.com/trevorblue/acumen}
}
```

Machine-readable version: [`CITATION.cff`](CITATION.cff).

## Acknowledgements

Developed as an MSc thesis project. Supervised input from Dr. Evans Omondi
and Dr. Kennedy Senagi shaped the reframing from "detect real poaching" to
"be honest about uncertainty" that this repository implements.

## License

[MIT](LICENSE).

---

<details>
<summary><b>About the name</b></summary>
<br>

**ACUMEN** stands for **A**coustic-**C**ovariate **U**nified **M**onitoring
for **E**cological **N**etworks — and it's a real English word too (keen
insight, sound judgment under uncertainty), which fits: this system doesn't
claim to see poaching happen, it claims to know how much to trust what it
sees.

- **Acoustic** — the real-data branch
- **Covariate** — the spatial branch's inputs are real GEE *covariates*;
  it's the incident labels scored against them that are simulated, and
  that distinction is load-bearing everywhere in this repo (`label_source`)
- **Unified** — the fusion spine, one calibrated decision, not two scores
- **Monitoring** — built for continuous field deployment, not a one-off detector
- **Ecological** — the Tsavo ecosystem and conservation domain
- **Networks** — the physical sensor network, and the ecological network
  of species the multi-agent simulation models

</details>

<div align="center">

*A working prototype on honest data beats a blueprint on imagined data.*

</div>
