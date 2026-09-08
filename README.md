<div align="center">

# ACUMEN

### **A**coustic-**C**ovariate **U**nified **M**onitoring for **E**cological **N**etworks

*A framework for honest wildlife-threat alerting — Tsavo ecosystem, Kenya*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](requirements.txt)
[![Status](https://img.shields.io/badge/status-research%20prototype-orange.svg)](docs/ROADMAP.md)
[![CI](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF.svg?logo=github-actions&logoColor=white)](.github/workflows/ci.yml)
[![Thesis](https://img.shields.io/badge/MSc-Thesis%20Project-6f42c1.svg)](docs/NOVELTY.md)
[![Findings](https://img.shields.io/badge/findings-7%20locked-2bffa8.svg)](docs/NOVELTY.md)
[![Data](https://img.shields.io/badge/real%20datasets-30%2B-2bffa8.svg)](docs/DATA_SOURCES.md)

</div>

---

## Why the name

**Acumen** is also a real word — keen insight, sound judgment under
uncertainty — which is no accident: that's the whole thesis in one word.
Spelled out, its original full name:

**Acoustic-Covariate Unified Monitoring for Ecological Networks**

| Word | Maps to |
|---|---|
| **Acoustic** | The real-data branch — gunshot/wildlife-call classification on public recordings |
| **Covariate** | The spatial branch's inputs are real GEE *covariates* (NDVI, terrain, water, roads, fire) — precise on purpose: the covariates are real, the incident labels scored against them are simulated, and that distinction is load-bearing everywhere in this repo (`label_source`) |
| **Unified** | The fusion spine (`N1`) — acoustic and spatial evidence meet at one calibrated, abstaining decision, not two separate scores |
| **Monitoring** | Built for continuous field deployment on a sensor network, not a one-off detector |
| **Ecological** | The Tsavo ecosystem this is built for, and the conservation domain generally |
| **Networks** | Both senses at once — the physical sensor network, and the ecological network of species/relationships the multi-agent simulation models |

> **ACUMEN does not claim to detect real poaching.** It claims to be
> **honest about its own uncertainty**, so its alerts are trustworthy enough
> to act on. Every design decision in this repository — the module
> boundaries, the mandatory `source`/`label_source` fields, the calibration
> discipline — exists to make that claim mechanically enforceable, not just
> asserted in a paper.

## What this is

ACUMEN fuses two evidence streams for wildlife-threat detection in Tsavo:

- **Acoustic** (real): a dual-backbone classifier (YAMNet + BirdNET) trained
  on public gunshot, vehicle, and wildlife-call recordings.
- **Spatial** (illustrative): Google Earth Engine covariates — NDVI,
  terrain, roads, water, fire, population density — scored against
  **clearly-labelled simulated** incident data, because real georeferenced
  poaching records are (rightly) withheld for operational security.

The two streams meet at a **calibrated, abstaining fusion layer**: when it
says "80% threat," it is empirically right ~80% of the time, and when
evidence is weak it says *"I don't know"* instead of guessing. On top of
that spine sit asymmetric cost-aware alerting, temporal confidence decay, a
proposed **lead-time evaluation metric**, and **counterfactual
explanations** ("if X were different, this alert would not have fired") for
every alert — a capability no wildlife-alerting system currently offers.

**Read this before anything else:** [`docs/NOVELTY.md`](docs/NOVELTY.md) —
what's actually novel here, what's dead, and why circular evaluation is the
single biggest risk this codebase is engineered to prevent.

## Project at a glance

| | |
|---|---|
| **Real datasets acquired & content-verified** | 33 (~35GB core, ~42GB including exploratory pulls) — every one checked past filename/size to actual file content |
| **Acoustic sources** | 14 — Belize gunshots, cross-region Vietnam gunshots, multi-firearm sets, 9,065 Xeno-Canto recordings (769 species), elephant-specific ethograms, real ambience/negatives |
| **Spatial covariates** | 19 — full-resolution GEE elevation/NDVI/fire/water/SAR/land-cover/nightlights/rivers, WDPA, OSM, GBIF, CHIRPS, WorldPop |
| **IUCN species range polygons** | 10 of 11 target Tsavo mammals, content-verified against each shapefile's own attribute table (not trusted by filename) |
| **Locked findings** | 7 (3 real-data, 4 simulation) — see [`docs/NOVELTY.md`](docs/NOVELTY.md) |
| **Locked contributions** | 3 core (N1-N3) + 3 supporting (S1-S3) + 4 methodology (M1-M4) |

Every number above is real and re-checkable — see
[`docs/DATA_SOURCES.md`](docs/DATA_SOURCES.md) for the full register and
[`docs/DECISIONS_LOG.md`](docs/DECISIONS_LOG.md) for every integrity check
that caught a bad download along the way (rate-limited files saved as fake
successes, a truncated boundary, a mislabelled shapefile) before it could
quietly become a wrong result.

## Table of contents

- [Project at a glance](#project-at-a-glance)
- [Why "honesty" is the whole thesis](#why-honesty-is-the-whole-thesis)
- [Architecture](#architecture)
- [Contributions at a glance](#contributions-at-a-glance)
- [Repository structure](#repository-structure)
- [Getting started](#getting-started)
- [The four-panel dashboard](#the-four-panel-dashboard)
- [Data](#data)
- [Roadmap](#roadmap)
- [Evaluation](#evaluation)
- [Limitations — read this](#limitations--read-this)
- [Documentation index](#documentation-index)
- [Contributing](#contributing)
- [Citation](#citation)
- [Acknowledgements](#acknowledgements)
- [License](#license)

## Why "honesty" is the whole thesis

The original framing — *"a multimodal AI system that detects poaching in
Tsavo"* — is not provable: georeferenced incident records are deliberately
withheld, so there is no real answer key to validate a spatial predictor
against. Training and testing a model against labels you invented yourself
is **circular evaluation**: it always scores well, and that score means
nothing.

The reframe: instead of claiming to know *where poaching happens*, ACUMEN
claims to know *how confident it should be* — a property that's fully
demonstrable on data that actually exists. The acoustic branch runs on real
recordings, so its results are real. The spatial branch is honestly labelled
as simulated everywhere it appears — in the data schema, in the dashboard,
and in every claim in the eventual thesis text.

> *"Did I, at any point, make up the answer I'm now checking against?"*
> If yes — it's rigged, get real answers or relabel it as an openly
> simulated what-if. If no — the answer came from outside you, and passing
> the test means something. Every module in this repo is built to make that
> question easy to answer.

## Architecture

```mermaid
flowchart LR
    subgraph ACOUSTIC["🎙 Acoustic — REAL data"]
        direction TB
        A1[YAMNet + BirdNET] --> A2["p_acoustic, c_acoustic"]
    end

    subgraph SPATIAL["🛰 Spatial — SIMULATED labels"]
        direction TB
        S1[GEE covariates] --> S2[XGBoost risk model] --> S3["p_spatial, c_spatial"]
    end

    A2 --> FUS
    S3 --> FUS

    subgraph FUS["⚖️ Fusion spine — N1"]
        direction TB
        F1["calibrate(g(...))"] --> F2["abstain if murky"]
    end

    FUS --> ALERT["📦 Alert object"]
    ALERT --> COST["cost.py — N2"]
    ALERT --> DECAY["decay.py — N3"]
    ALERT --> CF["counterfactual.py"]
    ALERT --> LT["leadtime.py"]
    ALERT --> UI["🖥 dashboard.py"]

    style FUS fill:#2b6cb0,color:#fff
    style ALERT fill:#c05621,color:#fff
```

Full diagram, the alert-object schema, and the build-order rules that keep
every module honest: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Contributions at a glance

**Locked 2026-09-07** after a multi-advisor convergence — full debate
record at
[`ACUMEN_Findings_Convergence_Report.md`](ACUMEN_Findings_Convergence_Report.md).
The core rule that settled it: *a simulation finding is real when it
measures how the method behaves, not when it claims how the world is.*

**N — core novelty (lead with these):**

| # | Contribution | Claim | Status |
|---|---|---|---|
| N1 | Modality-aware calibrated, abstaining fusion | **The spine.** "80% threat" is empirically right ~80% of the time; abstains rather than guessing | Phase 4 |
| N2 | Lead-time evaluation metric | Scores warning time delivered, not just accuracy — exists in disaster/hydrology, new to wildlife alerting | Phase 6 |
| N3 | Counterfactual "what-if" explanations | "If X were different, this alert would not have fired" — no wildlife-alerting system currently offers this | Phase 8 |

**S — supporting, established techniques applied honestly** (S1 cost-aware
alerting, S2 confidence decay, S3 dual-backbone ablation) · **F — 4 locked
simulation findings** (alarm propagation, sensor placement, multi-poacher
load, sensitivity analysis) · **M — 4 methodology contributions**
(covariate-weighted scenarios, audio-grounded simulation, CRW+SSF+Boids
movement, dynamic-setting counterfactuals). Full tables, exact claim
wording, actual formulas + citations for the simulation mathematics, and
everything explicitly **not** claimed:
[`docs/NOVELTY.md`](docs/NOVELTY.md).

## Repository structure

```
acumen/
├── core.py                  # central controller — runs the pipeline end-to-end
├── dashboard.py              # Streamlit 4-panel dashboard (the artifact you demo)
├── config.yaml                # every threshold/path/research-choice, nothing hard-coded
├── requirements.txt
├── pyproject.toml             # ruff + pytest config
│
├── data/
│   ├── acoustic/               # raw audio, gitignored — see docs/DATA_SOURCES.md
│   ├── spatial/                 # GEE exports, gitignored
│   └── simulated/                # simulated incident labels, CLEARLY separated
│
├── acoustic/                   # Brain 1 — real data
│   ├── ingest.py                  # load + tag with `source` (anti-shortcut)
│   ├── train.py                    # fine-tune YAMNet / BirdNET
│   ├── predict.py                   # -> p_acoustic, c_acoustic
│   └── ablation.py                   # R3: single-backbone vs dual-backbone
│
├── spatial/                    # Brain 2 — simulated labels, real covariates
│   ├── extract.py                 # GEE covariates into a Tsavo grid
│   ├── simulate.py                 # ⚠ simulated incidents — see its docstring
│   ├── train.py                     # XGBoost risk model
│   └── predict.py                    # -> p_spatial, c_spatial
│
├── fusion/                     # THE SPINE (N1)
│   ├── fuse.py                    # g(p_audio, p_spatial, c_audio, c_spatial, m)
│   ├── calibrate.py                 # conformal / Platt / isotonic
│   ├── abstain.py                    # murky-middle -> ABSTAIN
│   ├── cost.py                        # N2 — cost-aware alerting
│   └── decay.py                        # N3 — confidence decay
│
├── explain/
│   └── counterfactual.py       # SHAP + minimal-perturbation search
│
├── evaluate/
│   ├── metrics.py                # ECE, Brier, reliability, coverage
│   ├── leadtime.py                 # the novel lead-time metric
│   └── ablation_table.py            # the A–E one-change-at-a-time table
│
├── agents/                     # Phase 9, optional
│   ├── environment.py             # frozen BEFORE evaluation
│   └── rl_agent.py                  # adaptive adversary
│
├── tests/                      # contract tests (schema + honesty guards)
├── notebooks/                  # exploratory work — never the source of truth
├── outputs/                    # models, figures, logs — gitignored
│
├── docs/
│   ├── ARCHITECTURE.md           # full diagram, alert schema, build-order rules
│   ├── ROADMAP.md                  # the phased build plan (WOO + THESIS tracks)
│   ├── DATA_SOURCES.md              # every dataset, tagged CORE/CANDIDATE/ACCESS-ROUTE
│   └── NOVELTY.md                    # what's novel, what's dead, and why
│
├── ACUMEN_Complete_Knowledge_Capture_v2.md   # the full research log — every decision, why
├── CONTRIBUTING.md
├── CITATION.cff
└── .github/                     # CI workflow + issue/PR templates
```

## Getting started

```bash
git clone https://github.com/trevorblue/acumen.git
cd acumen

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

The codebase currently ships **Phase 1 scaffolding**: every module is a
fully-specified stub (signature + docstring describing its contract) rather
than a placeholder — see [`docs/ROADMAP.md`](docs/ROADMAP.md) for what's
implemented and what's next. To pick up development:

```bash
pytest              # contract tests — currently guard the schema, not behaviour
ruff check .         # lint
streamlit run dashboard.py   # the (currently empty) four-panel UI shell
```

Google Earth Engine access requires a Google account with GEE enabled —
`earthengine authenticate` before running `spatial/extract.py`.

## The four-panel dashboard

```mermaid
flowchart TB
    subgraph D[" "]
    direction LR
        TL["🗺 Tsavo Risk Map<br/><sub>p_spatial, coloured by zone</sub>"] --- TR["🎧 Audio Panel<br/><sub>live p_acoustic</sub>"]
        BL["⚖️ Fusion Panel<br/><sub>calibrated score + abstention</sub>"] --- BR["🚨 Alert Panel<br/><sub>action, cost_flag, counterfactual</sub>"]
    end
```

The 90-second demo it's built for: a gunshot is detected → the acoustic
panel lights up → the zone's simulated risk is shown → fusion produces a
calibrated, honest alert (or abstains) → the alert panel shows it with its
counterfactual, explicitly labelled as illustrative wherever it touches
simulated spatial evidence. This sequence — and the visible, labelled "your
data goes here" slot on the risk map — is also the pitch used to request
real incident data from data-holders (see
[`docs/DATA_SOURCES.md`](docs/DATA_SOURCES.md#the-request-framing-that-works)).

## Data

Everything the acoustic branch needs is public and already listed. The
spatial branch's *covariates* are public; its *incident labels* are
simulated because real ones are withheld. Full register, access routes, and
exactly what each restricted dataset would unlock:
[`docs/DATA_SOURCES.md`](docs/DATA_SOURCES.md).

| | Acoustic branch | Spatial branch |
|---|---|---|
| Features | Real public audio | Real GEE covariates |
| Labels | Real | **Simulated**, clearly flagged (`label_source`) |
| Claim supported today | "Detects gunshots" | "Runs and behaves honestly under stated assumptions" |
| Claim **not** supported | — | "Predicts real poaching risk" |

## Roadmap

Ten phases across two parallel tracks (**WOO** — the prototype that earns
real data access; **THESIS** — the full contribution), plus 15 objectives
(O1-O15) each mapped to exactly one contribution and phase, so nothing is
pursued without a reason to. Full tables:
[`docs/ROADMAP.md`](docs/ROADMAP.md).

```
1 Foundation → 2 Acoustic → 3 Spatial → 4 Fusion+Calibration ── end of WOO ──▶
                                                                     │
5 Cost+Decay → 6 Lead-time → 7 Dashboard → 8 Counterfactuals → 9 RL (optional)
                                                                     │
                                                    10 Real-data revival (if data arrives)
```

Where publication and thesis-writing plans currently stand — title,
abstract structure, and the three-paper strategy this feeds into — is
tracked separately at
[`docs/PUBLICATION_STRATEGY.md`](docs/PUBLICATION_STRATEGY.md).

## Evaluation

- **Calibration:** ECE, reliability diagrams, Brier score, NLL
- **Classification:** precision, recall, F1, AUC-ROC
- **Operational:** false alarms per monitoring hour
- **Abstention:** coverage, performance-vs-coverage curves
- **Lead-time:** mean/median warning time, recall at ≥5/15/30/60-minute horizons
- **Counterfactuals:** validity, minimality, plausibility
- **Ablation:** a strict one-change-at-a-time A→E table (never two changes
  introduced at once) — see `evaluate/ablation_table.py`

Baselines always include acoustic-only, spatial-only, naive unweighted
fusion, logistic-regression fusion, and uncalibrated fusion, so calibration
and abstention are shown to earn their keep, not assumed to.

## Limitations — read this

- **No real poaching-incident data.** The spatial model is trained and
  evaluated on simulated labels. Every claim about it is scoped as
  "illustrative" or "under stated simulated assumptions," never as
  real-world prediction.
- **Acoustic transfer is assumed, not validated.** Models are trained on
  Belize/public recordings; performance on real Tsavo field audio is
  untested without deployed sensors.
- **Counterfactuals on the spatial side explain the model's own reasoning,
  not real poaching drivers.** Only acoustic-side counterfactuals are
  grounded in real data.
- **No causal claims.** Deterrence effects, patrol impact, and similar
  causal questions require real treatment data (ranger patrol / SMART
  records) this project does not have.
- **RL-adversary results (Phase 9, optional) support only "robustness under
  simulated adversaries,"** never "proof against real poachers."

See [`docs/NOVELTY.md`](docs/NOVELTY.md) for the complete list of claims
this project explicitly does **not** make, and why.

## Documentation index

| Document | Covers |
|---|---|
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Full pipeline diagram, alert-object schema, build-order rules |
| [`docs/ROADMAP.md`](docs/ROADMAP.md) | The 10-phase build plan, WOO vs THESIS tracks |
| [`docs/DATA_SOURCES.md`](docs/DATA_SOURCES.md) | Every dataset, access routes, the data-request framing |
| [`docs/NOVELTY.md`](docs/NOVELTY.md) | What's novel, what's dead, circular evaluation, literature-verification method |
| [`docs/DECISIONS_LOG.md`](docs/DECISIONS_LOG.md) | Running log of methodological questions, reasoning, decisions, and known limitations accepted deliberately |
| [`docs/PUBLICATION_STRATEGY.md`](docs/PUBLICATION_STRATEGY.md) | Thesis title, abstract structure, publishability assessment, the three-paper plan and venues |
| [`ACUMEN_Findings_Convergence_Report.md`](ACUMEN_Findings_Convergence_Report.md) | Full record of the multi-advisor findings/novelty debate — what was disputed, how it resolved, what's genuinely still open |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Non-negotiable engineering rules that keep results honest |
| [`ACUMEN_Complete_Knowledge_Capture_v2.md`](ACUMEN_Complete_Knowledge_Capture_v2.md) | The complete research log — every decision, dead end, and formula, with reasoning |

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). The short version: never build a
module before what it depends on exists, never break the alert-object
schema, never let real and simulated data merge into one undifferentiated
table, and never tune a test environment because the system scored badly
against it.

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

[MIT](LICENSE) — see the license file for the full text.

---

<div align="center">

*A working prototype on honest data beats a blueprint on imagined data.*

</div>
