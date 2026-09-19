# Architecture — Three Tiers

**Status:** locked 2026-09-14. Companion to [`ARCHITECTURE.md`](ARCHITECTURE.md)
(component detail), [`ROADMAP.md`](ROADMAP.md) (phases and objectives),
[`NOVELTY.md`](NOVELTY.md) (contribution taxonomy), and
[`DATA_REQUIREMENTS.md`](DATA_REQUIREMENTS.md) (what Tier B is blocked on).

Interactive version of this document (diagrams, tables):
`https://claude.ai/code/artifact/3a0a7260-ad7e-4a25-8405-362aa6b9119d`

---

## Why tier the architecture at all

A thesis that blurs "proven", "designed" and "aspirational" invites an
examiner to doubt all three. A thesis that draws the lines itself, in
advance, and states precisely which claims survive under which data
conditions, is doing the examiner's job before they can.

**The tiering is not a project-management convenience — it is the epistemic
argument.** It is what turns "we could not get poaching data" from an apology
into a methodological position.

| Tier | What it is | Status |
|---|---|---|
| **A — Thesis System** | A complete alerting system running inside a hyperrealistic virtual Tsavo. Uses only the 33 real datasets on disk plus clearly-flagged simulated incident labels. | **Buildable now. This is what gets submitted.** |
| **B — Data-Unlocked** | Same architecture; real incident/patrol/audio data replaces simulated labels and the simulation becomes a fitted digital twin. | Blocked on partner data. |
| **C — Field System** | Physical sensors, edge inference, store-and-forward, live alerts to rangers. | Specified, **not demonstrated**. Separate project. |

---

## The three constraints that determine every choice

1. **Events are rare, not fast.** A gunshot is a handful-per-week event across
   ~22,000 km². This is an extreme low-base-rate problem, *not* a throughput
   problem. Any architecture optimised for throughput solves the wrong thing.
2. **Connectivity is the exception.** No mains power, no cell coverage across
   most of the area. Offline for days is the *normal* operating mode.
3. **Calibration is the product.** A system whose calibration silently drifts
   is not merely wrong, it is *lying* — which is worse than abstaining.

---

## The base-rate problem (why accuracy is the wrong target)

Gunshot training data is **abundant** — roughly 12,200 real recordings
(Katsis 7,787 + Nieves-Acaron 2,148 + Kaggle 2,301), across 4 independent rigs.

> **Corrected 2026-09-19.** This previously read *"roughly 18,700"* by counting
> Vietnam as 6,801 files. Vietnam holds 4,365 files of which **only 87 are
> usable** — the remainder is Katsis/Belize contamination (F-13), so counting
> them would have double-counted Katsis. The 87 are held out entirely as
> `test_crossdomain` (D-24) and are not training data at all.
**Rarity does not affect training at all.** It bites at deployment:

```
50 sensors x 28,800 three-second windows/day  =  1,440,000 windows/day
real gunshot sensor-detections/day            ~=  3

        base rate  ~=  2 in 1,000,000

a "99% accurate" classifier on that stream:
        true positives   =  3 x 0.99            ~=      3
        false positives  =  1,440,000 x 0.01    =  14,400

        precision = 3 / 14,403  ~=  0.02%   ->  99.98% of alerts false
```

A 99%-accurate model is operationally worthless here. Every design choice is
an answer to that number:

| Choice | Effect on the math |
|---|---|
| **Energy/VAD gate** | Collapses the *denominator* ~100x before the model runs (1.44M -> ~14k windows/day) |
| **Spatial branch** | A prior; conditions on where poaching is plausible at all |
| **Abstention** | The honest answer in the ambiguous band; stops the FP flood consuming rangers |
| **Calibration** | If it says 0.9 and means 0.9, a threshold can be set rationally. Under extreme base rates this is the *only* thing making output usable |

**Evaluation warning:** under this imbalance **never report ROC-AUC** — it
looks excellent and means nothing. Report **PR-AUC**, precision at fixed
recall, and above all **false alarms per sensor per day**, the number a
ranger actually feels.

> This argument belongs in Chapter 1 nearly verbatim. It is the strongest
> available justification for why calibrated abstention matters more than
> accuracy.

---

## How the tiers inherit — nothing is rebuilt

Each tier is the previous one plus a specific unlock. No component is
discarded and rewritten.

| Component | Tier A builds it as… | Tier B upgrades it to… | Tier C runs it as… |
|---|---|---|---|
| **The simulation** | **The world itself.** The only Tsavo available. Validated by four non-data-grounded means | **A digital twin.** Scenario generator fitted to *real* incident locations; validation upgrades from non-data-grounded to **data-grounded** | **The safe testbed.** New calibrators, thresholds, placements shadow-tested before touching live hardware |
| **Evidence Record** | Emitted by virtual sensors | unchanged | Emitted by physical sensors — same schema, same code |
| **Acoustic model** | Trained on real audio; scores composed waveforms | + validated against real Tsavo field audio | + quantised to TFLite; parity-tested against Tier A weights |
| **Spatial model** | XGBoost on real covariates, **simulated labels** | **Real labels** + effort correction + causal deterrence | unchanged from B |
| **Decision core** | Built once, fully | unchanged — only inputs get more trustworthy | unchanged — only deployment location moves |
| **Calibrator** | Fitted on held-out data | Refitted on **real outcomes**; version increments, interface does not | Continuously refitted from field confirmations |
| **Monitoring** | Rolling ECE + abstention rate over the **simulated** stream | Same monitors over a real stream; drift becomes meaningful | Same monitors live + fleet health |
| **Storage** | **DuckDB** — embedded, serverless | + **PostgreSQL/PostGIS** enclave for restricted data | Both — DuckDB at edge/gateway, Postgres at HQ |
| **Lead-time metric** | Computed on simulated streams (O3 as written) | **Measured on real events** | Measured live, per alert |

**The through-line:** the simulation never disappears — it changes job three
times. World (A) -> fitted digital twin (B) -> pre-production testbed (C).
Building it properly in Tier A is not a stopgap for missing data; it is
infrastructure the mature system keeps using for its entire life.

---

# TIER A — The Thesis System

**A complete alerting system running inside a hyperrealistic virtual Tsavo.**
Real covariates drive the world, real composed waveforms reach the sensors,
the real trained classifier scores them, and the real calibration and
abstention spine decides.

> **Correction, 2026-09-14.** An earlier draft filed the simulation as "one
> module among eight." That was wrong. **The simulation is not a component of
> Tier A — it is the environment in which Tier A exists.** `ROADMAP.md` has
> been corrected: Phase 9 is split into **9a (simulation environment, CORE)**
> and **9b (RL adversary, optional)**.

Layers L2 upward are **the same code Tier C runs**. The only difference
between the tiers is whether the world feeding L2 is simulated or physical.

## Layers

| Layer | Contents |
|---|---|
| **L0 — Ground truth** | 33 real datasets, DVC-versioned. ~18,700 real gunshots, 28k background, 9k wildlife calls, 3k ambience, GEE covariate stack, 3,619 real Movebank lion GPS fixes |
| **L1 — THE VIRTUAL TSAVO** *(Phase 9a, CORE)* | **World:** 1 km² grid carrying *real* covariates. **Movement:** CRW (von Mises) + SSF (conditional logit over real terrain) + Boids — M3. **Scenarios:** covariate-weighted entry points and routes — M1. **Audio:** sensors receive *composed real waveforms* — M2. **Alarm propagation:** F1 |
| **L2 — Sensing** | Virtual nodes, **REAL classifier**. `p_acoustic` is a genuine model output on genuine audio. Emits real Evidence Records |
| **L3 — Decision core** | Fusion `g(·)` with missingness mask -> Platt/isotonic/conformal -> τℓ/τu -> expected-cost argmin -> exponential decay -> DiCE counterfactual |
| **L4 — Evaluation** | Lead-time `L_i` and recall-at-horizon (O3), rolling-ECE calibration monitor, abstention-rate drift signal, ablations |
| **L4b — SIMULATION VALIDATION** | All four non-data-grounded means (see below) |
| **L5 — Persistence & ops** | DuckDB, DVC, MLflow, Docker, CI |
| **L6 — Interface** | Streamlit console — scenario playback, risk map, alert inspector, calibration diagnostics |

## L4b — Simulation validation (all four means)

Per [`NOVELTY.md`](NOVELTY.md) §"Simulation validation methodology". **This
was missing from an earlier draft of the architecture and is now explicit.**

1. **Face validity** — exportable scenario playback for domain-expert review.
   (This is why the renderer S9 is a validation component, not decoration.)
2. **Macro-pattern plausibility** — *automated checks* that simulated
   incidents cluster near water/roads, peak in dry season, avoid ranger posts.
3. **Sensitivity analysis (F4)** — SALib Sobol/Morris across the plausible
   parameter range. The real tool: conclusions robust to your own ignorance.
4. **Internal consistency** — statistical property tests **in CI**: von Mises
   turning angles, SSF selection ratios, Boids invariants.

None prove correspondence to reality — that gap is permanent without real
data, and is reported as an explicit validation roadmap rather than hidden.

## Models trained in Tier A

One model per task is an assertion; a benchmarked set is a result.

| Task | Primary + comparison set | Data |
|---|---|---|
| **Acoustic classification** | **YAMNet** (CNN, AudioSet) ‖ **BirdNET** (CNN, bioacoustic), two-phase transfer learning. Baselines to beat: MFCC+SVM, MFCC+RandomForest, small CNN from scratch. Optional: AST, PANNs | **REAL** |
| **Spatial risk (static)** | **XGBoost** primary (Grinsztajn et al. 2022). Comparison: **LightGBM**, RandomForest, Logistic Regression, and **MaxEnt** — the presence-only standard an ecology reviewer *will* ask for | real covariates, simulated labels |
| **Animal movement** | **LSTM/Transformer** on GPS sequences, **HMM** for behavioural-state segmentation | **REAL — 3,619 lion fixes** |
| **Fusion `g(·)`** | Rule-based vs. learned small MLP vs. weighted average. The comparison is itself a result | mixed |
| **Calibration** | Platt, isotonic, temperature scaling, conformal (MAPIE) | held-out |
| **RL adversary** *(9b, optional)* | Adaptive poacher policy against a frozen environment | simulated |

> **The temporal-model circularity trap.** Training an LSTM on *simulated
> incident sequences* teaches it your generator's dynamics, not the world's —
> that is circular. Sequence models are legitimate only where the sequences
> are **real**: the Movebank GPS tracks and the acoustic waveforms. Be
> explicit in the thesis about which side of that line every model sits on.

## Objectives coverage — all 15 delivered in Tier A

Verified against `ROADMAP.md`. The objectives were deliberately written to be
satisfiable without real incident data — O3 itself says "demonstrate its
computation *in simulation*."

| Objective | Contribution | Delivered by |
|---|---|---|
| O1 | N1 overarching | The whole L0–L6 system running end-to-end in the virtual Tsavo |
| O2 | N1 | L3 fusion + calibration + abstention on real acoustic held-out data |
| O3 | N2 | L4 lead-time over simulated streams — **exactly as worded** |
| O4 | N3 | L3 DiCE counterfactual on every alert object |
| O5, O6 | S1, S2 | L3 expected-cost argmin and exponential decay |
| O7 | S3 | L2 dual-backbone ablation on real audio |
| O8–O11 | F1–F4 | **L1 simulation** — alarm propagation, placement sweeps, poacher load, SALib sensitivity |
| O12–O15 | M1–M4 | **L1 simulation** — covariate-weighted scenarios, audio-grounded sensing, CRW+SSF+Boids, dynamic counterfactuals |

**Eight of fifteen objectives live in the simulation**, carrying all four
M-contributions and all four F-findings. This is why Phase 9 was reclassified.

## Sculley's nine ML-system components in Tier A

From *Hidden Technical Debt in Machine Learning Systems* (Sculley et al.,
NeurIPS 2015) — the canonical answer to "is this just a model in a notebook?"

| # | Component | Tier A | How |
|---|---|---|---|
| 1 | Configuration | full | `config.yaml`; Hydra if it grows |
| 2 | Data Collection | full | 33 datasets acquired + content-verified; DVC remote |
| 3 | Data Verification | full | Every file content-checked; + Pandera schemas + CI circularity gate |
| 4 | Feature Extraction | full | librosa mel-spectrograms, zonal stats, pinned as `feature_version` |
| 5 | Machine Resource Mgmt | **reduced** | Single machine; Docker for env reproducibility; numba on the sim hot loop. No cluster, none warranted |
| 6 | Analysis Tools | full | MLflow, `evaluate/`, Streamlit, notebooks |
| 7 | Process Management | full | `dvc repro` DAG + GitHub Actions. **This is orchestration at this scale** — Airflow would be ceremony |
| 8 | Serving Infrastructure | **reduced** | Streamlit + Docker, optional FastAPI. Real serving path exists; not production-scale |
| 9 | Monitoring | full | Rolling-ECE + abstention-rate monitors **over the simulation's alert stream** |

**The defensible claim:** *"Tier A addresses all nine components of Sculley's
ML-systems framework, two at a scale appropriate to a single-node research
system."*

Note component 9: monitoring is normally the one a student cannot demonstrate
without a live deployment. **The simulation supplies the stream to monitor** —
the second place it proves load-bearing rather than decorative.

## What Tier A is forbidden from claiming

That it predicts real poaching. That its spatial risk map reflects Tsavo.
That its lead-time numbers describe real warning time. Every spatial-branch
output carries `evidence_is_real: false`, and the CI gate enforces it.

**Tier A's findings are findings about how the method behaves** — a legitimate
and publishable class of result, and exactly the framing the convergence
report locked in.

---

# Building the Virtual Tsavo (Phase 9a / Layer L1)

The single largest build in Tier A. Carries O8–O15.

> **The decision that determines whether this succeeds: never couple the
> physics to the graphics.** Build a *headless engine* that runs thousands of
> scenarios overnight writing rows to DuckDB, and a *separate renderer* that
> reads one stored run and replays it. Every scientific ABM works this way.
> The failure mode that kills theses: building a real-time animated simulator,
> discovering it runs at 30 ticks/sec when you need 10 million ticks, and
> having graphics you cannot turn off. **The engine must not know the renderer
> exists.**

## Engine components

| | Component | What & why | Built with |
|---|---|---|---|
| **S1** | World state | Loads the 1 km² grid with **real** covariates (static: elevation, slope, TRI, land cover, rivers, roads, settlements, boundary; dynamic: NDVI, rainfall, season, hour, lunar phase). Memory-resident arrays. **Why:** agents need O(1) covariate lookup every tick; a DB query per agent per tick is fatal | NumPy, DuckDB (load once), rasterio |
| **S2** | Agents | Wildlife herds, poachers, rangers, sensors. Mesa supplies scheduler, spatial index, data collector | Mesa |
| **S3** | Movement engine (**M3**) | CRW (von Mises angle, gamma step), SSF (conditional logit over K neighbours scored by real covariates), Boids (separation/alignment/cohesion/flee). **Parameters estimated, not invented** — fitted from 3,619 real lion fixes via HMM state segmentation. **Why numba:** the hot loop; pure Python turns a 20-min sweep into overnight | numba, NumPy, scipy.stats, hmmlearn, movingpandas |
| **S4** | Scenario generator (**M1**) | Entry points and routes drawn from a **probability surface derived from real covariates** (roads, boundary, distance from ranger posts, water) rather than uniform randomness. This *is* M1. Seeded RNG | NumPy + the S1 stack |
| **S5** | Acoustic propagation (**M2**) | A **real gunshot waveform** is drawn from the corpus. Per sensor: geometric spreading, frequency-dependent atmospheric absorption, **terrain occlusion using the real DEM**, vegetation attenuation from real NDVI/land cover; mixed with real Kenyan ambience and (if animals alarmed) real alarm calls. **Each sensor receives its own physically plausible waveform, not a boolean** | pyroomacoustics, librosa, soundfile, the real DEM |
| **S6** | Alarm propagation (**F1**) | Animal hearing a shot above threshold enters alarmed state, flees, alarm-calls; neighbours cascade. Threshold cascade over a proximity graph. **Why it matters:** generates the *second* acoustic signal — the one that may reach a sensor the gunshot never did, which is the lead-time mechanism N2 measures | networkx, Mesa |
| **S7** | Virtual sensors | Static nodes at configurable positions (placement sweep *is* F2). Runs **the real trained model**, emits real Evidence Records into the same bus Tier C uses | TensorFlow, birdnetlib, Pydantic |
| **S8** | Experiment runner | Sweeps across parameter grids with seeds recorded. Writes every agent-tick, evidence record and alert to DuckDB. **Produces F1–F4 and the sensitivity analysis**; makes results regenerable rather than screenshotted | DuckDB, MLflow, SALib, joblib |
| **S9** | Renderer *(separate process)* | Reads one stored run from DuckDB and replays it over a real Tsavo basemap: animated herds, poacher tracks, sensor rings lighting up, alerts popping with calibrated probability and counterfactual. **Computes nothing.** Demo centerpiece **and validation mean #1** | Streamlit, pydeck/deck.gl, plotly, optional video export |

## Can it look like a game?

Yes — S9 is where that lives. What makes it legitimate rather than decorative
is that **it renders a run that already happened**; the science is settled
before a pixel is drawn. Budget it in **days, not months**, and build it only
after S1–S8 produce correct numbers. A beautiful renderer over an unvalidated
engine is the most expensive possible way to fail.

## Build order within the simulation

1. **S1 world state** — load the real grid, verify covariate lookups against source rasters.
2. **S3 movement, parameters first** — fit HMM states to the real lion GPS, extract step-length and turn-angle distributions, *then* implement CRW/SSF/Boids against those. Building movement before fitting it means inventing numbers you will have to defend.
3. **S2 agents + S4 scenarios** — herds and poachers moving plausibly on the real map. Stop and look at trajectories before proceeding.
4. **S6 alarm propagation** — the cascade, still without audio.
5. **S5 acoustic propagation** — the biggest single piece. Verify a composed waveform *by ear* at several distances before trusting it.
6. **S7 sensors** — wire the real classifier in. **First end-to-end alert happens here.**
7. **S8 experiment runner** — sweeps, seeds, DuckDB writes, MLflow tracking. F1–F4 come out of this step.
8. **L4b validation** — macro-pattern checks, internal-consistency property tests, SALib sensitivity. **Do this before the renderer**, so what you show is known-correct.
9. **S9 renderer** — make it beautiful last.

---

# TIER B — The Data-Unlocked System

No new hardware. Swaps the label source and adds what real, restricted,
biased data demands. Blocked on: georeferenced incidents, patrol/SMART
records, Tsavo field audio.

## What unlocks and why it was impossible before

| Unlocked | Requires | Why impossible in Tier A |
|---|---|---|
| **The spatial branch becomes real** | Georeferenced incidents | Training and testing against invented labels is circular by construction. Only exogenous labels fix it |
| **End-to-end fusion validation** | Incidents | Cannot validate a fusion of two signals when one has no ground truth |
| **Detection-bias correction** | Patrol effort logs | Recorded incidents are a product of where rangers *looked*. Without effort data the bias is **unidentifiable** — you cannot separate "no incidents" from "nobody patrolled" |
| **Deterrence estimation (causal)** | Patrol logs + incidents, time-aligned | A causal question about an intervention. Simulation can encode an assumed effect; never estimate the real one |
| **Lead time becomes measured (N2)** | Timestamped real events | `L = t_event - t_alert` needs a real `t_event`. In Tier A both terms come from the same generator |
| **Belize->Kenya transfer validated** | Tsavo field audio | Tier A measures Belize->Vietnam (a real, useful proxy). The operationally decisive claim is transfer to *this* soundscape |
| **Real acoustic triangulation** | Multi-sensor synchronised audio | TDOA localisation needs genuinely synchronised multi-node recordings; no public dataset provides them |
| **Drift monitoring becomes meaningful** | Any real operational stream | Drift is measured against a real reference distribution. Simulated data drifts only if programmed to |
| **The simulation becomes a validated digital twin** | Incidents + telemetry + field audio | In Tier A the twin can only be validated by the four non-data-grounded means. Real data lets it be **fitted and scored against observed outcomes** — the one thing Tier A can never do |

## New components

| | Component |
|---|---|
| **B1** | Secure restricted-data enclave — encrypted at rest, access-controlled, audit-logged; never in Git, never in a public DVC remote |
| **B2** | Ingress data contracts — schema/range/nullity validation on every partner file before it touches a model |
| **B3** | Label store with provenance partition — real / simulated / field-confirmed in separate partitions; joins explicit, never implicit |
| **B4** | Effort-corrected observation model — inhomogeneous Poisson with patrol-effort offset; separates "not seen" from "not there" |
| **B5** | Causal deterrence module — DoWhy/EconML; patrol as treatment, incidence as outcome, covariates as confounders |
| **B6** | Temporal validation harness — train on past, test on future; the only honest split for a time-evolving adversary |
| **B7** | Drift + calibration monitoring — Evidently for data/target drift; custom rolling-ECE for calibration drift |
| **B8** | **Simulation becomes a digital twin** — same Mesa environment, now *fitted*: scenario generator calibrated to real incident locations, movement re-estimated from real telemetry, audio composition validated against real field recordings. **Validation upgrades from non-data-grounded to data-grounded** |

## Tier B tools (additions only)

| Tool | For | Why |
|---|---|---|
| **PostgreSQL + PostGIS** | B1, B3 | At Tier A a DB server was unjustified. Here **row-level security and an audit trail are contractual obligations** under most data-sharing agreements |
| **Pandera / Great Expectations** | B2 | **You cannot trust an external CSV** — shifted columns, mixed dates, sentinel nulls, impossible coordinates. Reject at the door |
| **DoWhy + EconML** | B5 | The deterrence question is explicitly causal; treating it as prediction is the classic error. DoWhy forces you to **state identifying assumptions as a graph** then refutes them. EconML for heterogeneous effects |
| **statsmodels / custom IPP** | B4 | Inhomogeneous Poisson with log-effort offset — the standard ecological treatment for presence-only, effort-biased detections |
| **Evidently AI** | B7 | Conventional data/target drift |
| **Custom rolling-ECE monitor** | B7 | **Must be built.** No mainstream tool treats calibration drift as a first-class SLO — which is why it is a contribution rather than plumbing. The production form of N1 |
| **age / GPG + strict DVC ACL** | B1 | Georeferenced poaching locations are dangerous data. Document the handling chain in the thesis |
| **SMART / EarthRanger connectors** | B2 | The formats partner patrol data will actually arrive in |

**Why Tier B is cheap:** because Tier A already stamps every record with
`label_source` and `evidence_is_real`, switching to real labels is **a change
of data, not a change of architecture**.

---

# TIER C — The Field System

Physical sensors, edge inference, store-and-forward, alerts reaching rangers.
**Specified, not demonstrated.** Requires hardware budget, KWS deployment
permission, NACOSTI permit, community consent for acoustic recording.

## Stack

| | Layer |
|---|---|
| **T0** | Physical sensing — AudioMoth or Pi Zero 2W + I2S MEMS mic, solar + LiPo, LoRa module, DS3231 RTC |
| **T1** | Edge inference — energy/VAD gate -> quantised YAMNet (TFLite) -> emits a record, never audio |
| **T2** | Transport — LoRaWAN -> ChirpStack -> MQTT; SQLite durable queue at every hop; satellite where needed |
| **T3–T8** | **The decision core — unchanged from Tier A** |
| **T9** | Delivery — EarthRanger/SMART, SMS via Africa's Talking, VHF radio fallback |
| **T10** | Outcome capture — ranger confirms on scene -> real label -> calibrator refit |
| **T11** | Fleet operations — OTA firmware updates, battery/health telemetry, watchdogs, theft tracking |
| **T12** | **Digital twin as pre-production testbed** — every new calibrator, threshold pair, cost matrix and sensor placement shadow-tested in the twin **before it touches live hardware**. How you change a deployed alerting system without experimenting on rangers |

## Walkthrough: one gunshot, end to end

Numbers **illustrative**, chosen to show the mechanism.

| Time | Tier | Event |
|---|---|---|
| 04:12:07 | T0 | Shot fired ~1.2 km from `tsavo-e-041`. Mic sampling into a ring buffer; processor asleep; nothing stored or sent |
| +0.0 s | T1 | Energy gate trips, wakes processor. Quantised YAMNet runs *once*: `p_acoustic=0.83`, `c_acoustic=0.61` (wind noise in band). 212-byte record composed. **Audio destroyed on device** |
| +1.4 s | T2 | Sent over LoRa; gateway 6 km away is up. **Had it been down**, the record waits in on-device SQLite for days; idempotent `record_id` prevents duplicates |
| +1.5 s | T3 | Pydantic validation. Provenance fields present and non-null -> admitted. Missing `evidence_is_real` would be rejected, not silently defaulted |
| +1.6 s | T4 | Grid cell `tsv_1km_04412`: 3.1 km from water, 8.4 km from road, NDVI 0.31, no nightlight. XGBoost -> `p_spatial=0.44`, `c_spatial=0.78`. **No network call** — grid built offline and cached |
| +1.7 s | T5 | Both modalities present, `m=[1,1]`. Raw fused **0.71** |
| +1.7 s | T6 | Isotonic calibrator `iso@v7` maps 0.71 -> **0.58**. The raw score was overconfident and the calibrator knew it. 90% conformal set contains *both* classes |
| **+1.8 s** | **T7** | `τℓ=0.35`, `τu=0.65`. Calibrated 0.58 falls **between** them; expected-cost check agrees (four ranger-hours unjustified at p=0.58). **ABSTAIN.** 15-min corroboration window arms; decay clock starts |
| +1.9 s | T8 | Counterfactual generated now: *"becomes ALERT if a second sensor corroborates within the window, or if acoustic confidence had been >= 0.74"* |
| +2.0 s | T9 | Verdict is ABSTAIN -> **nobody is paged.** Lands on the watchlist. No patrol spent, no false confidence broadcast |
| **04:14:31** | T3->T7 | `tsavo-e-039`, 2.1 km away, reports `p_acoustic=0.77` inside the window. Re-fusion and recalibration -> **0.89**, clear of τu. **Flips to ALERT** |
| 04:14:38 | T9 | Alert object to EarthRanger + SMS to duty post, carrying calibrated probability, both sensors, grid cell, counterfactual |
| 04:51 | T10 | Ranger finds fresh tracks and a spent cartridge, confirms. Writes back `label_source: "field_confirmed"` — **a real label the system generated through its own operation** |

**What the trace demonstrates:** the decisive moment is **+1.8 s, where the
system abstained.** A conventional thresholded classifier either fires at 0.58
and burns a patrol on ambiguous evidence, or suppresses at 0.58 and loses the
event. ACUMEN did neither: it said "not yet", named exactly what would change
its mind, waited, and was vindicated two minutes later. **That behaviour is
the thesis, rendered operationally.**

## Tier C tools (additions only)

| Tool | For | Why |
|---|---|---|
| **AudioMoth** | T0 | De facto standard in conservation bioacoustics: ~$80, open hardware, months on 3xAA. **Already cited** (Hill et al. 2018). Custom hardware would be a second research project |
| **Raspberry Pi Zero 2W** | T0 where NN inference needed | Full Linux, so TFLite/SQLite/LoRa work without cross-compilation pain. Over ESP32, which fights you on anything neural |
| **I2S MEMS mic (INMP441)** | T0 | Digital output straight to SoC: no analogue noise path, no ADC to characterise |
| **DS3231 RTC** | T0 | ~2 ppm drift. **Not cosmetic** — lead-time and triangulation are arithmetic on timestamps; SoC clocks drift badly across Tsavo temperatures |
| **TFLite/LiteRT + ONNX Runtime** | T1 | Native path for the existing TF stack; int8 quantisation ~4x smaller/faster at a cost you **measure** rather than assume. ONNX as portability escape hatch |
| **ChirpStack** | T2 | Open source, **self-hostable on the gateway itself** — network works with no internet. Over The Things Stack (cloud), which adds an internet dependency where none can be assumed |
| **Mosquitto (MQTT) + SQLite** | T2 | QoS 1 at-least-once + idempotent IDs. SQLite is what **makes multi-day offline operation actually work**. Over Kafka, which assumes a reachable broker |
| **FastAPI** | T9 | Async, auto-OpenAPI, **natively Pydantic** — the Tier A Evidence Record is reused verbatim as the API contract |
| **EarthRanger API** | T9 | **Meet rangers where they already are.** Shipping a rival UI is the most common way conservation tech dies on adoption rather than accuracy |
| **Africa's Talking** | T9 | Kenya-local SMS provider; reaches a feature phone at a duty post |
| **Mender / balena** | T11 | **The component everyone forgets.** Fifty sensors across 22,000 km² cannot be updated by driving to each tree |
| **Prometheus + Grafana** | T11 | Unjustified at A and B; justified here with a real fleet to watch |
| **Docker Compose** | gateway + HQ | Right-sized for two nodes. Over Kubernetes — orchestration for a cluster that does not exist |

---

## The Evidence Record — the contract that makes all three tiers one codebase

Built once in Tier A (~1 day). Unchanged in B and C.

```jsonc
// The only contract the decision core ever knows about.
// Tier A: emitted by the simulation. Tier C: emitted by a device on a tree.
// A camera trap, a geophone and a ranger's phone all emit THIS.
{
  "record_id":        "uuid",            // idempotent under at-least-once delivery
  "sensor_id":        "tsavo-e-041",
  "modality":         "acoustic",        // acoustic|image|seismic|rf|report|...
  "ts_utc":           "2026-09-13T04:12:07Z",
  "geo":              {"lat":…, "lon":…, "grid_cell":"tsv_1km_04412"},

  "p":                0.83,              // this modality's probability
  "c":                0.61,              // this modality's own confidence

  // ---- provenance plane: non-nullable, CI-enforced, ALL TIERS ----
  "source":           "katsis_belize",   // anti-shortcut field
  "evidence_is_real": true,
  "label_source":     "simulated",       // real|simulated|field_confirmed|none

  // ---- reproducibility ----
  "model_version":     "yamnet-ft@3a91c2",
  "feature_version":   "melspec-v2",     // train/serve skew guard for Tier C
  "calibrator_version":"iso@v7"
}
```

### What plugs in later, and where

| Future capability | Enters at | Core changes |
|---|---|---|
| Camera trap (visual confirmation) | T0->T1->T3 | **None** |
| Seismic geophone (footfall, vehicles) | T0->T1->T3 | **None** |
| RF / radio-signal detector | T0->T1->T3 | **None** |
| Ranger phone report (human as sensor) | T3 direct | **None** |
| UAV patrol | T0/T1 in, T9 tasking | **None inbound** |
| Satellite change detection | T4 | New covariate only |
| Weather station | T4 | New covariate only |
| Acoustic triangulation | T3->T5 | Fusion gains a spatial-correlation term |

---

## Refused at every tier

| Refused | Why |
|---|---|
| **Kafka / Flink / Redis** | Built for events per millisecond; you have events per week. Adds operational burden and a hard connectivity assumption for throughput you will never use |
| **Feature store (Feast/Tecton)** | Solves train/serve skew across many teams and models. You have two branches and one person. **Feature-parity tests** solve it at a fraction of the complexity |
| **Kubernetes / KServe** | One gateway node, one HQ node. `docker compose` is the honest answer, and honest beats impressive in a viva |
| **Neo4j / graph neural layer** | Fraud systems use graphs because fraud is a network of linked entities. Poaching events here have no equivalent entity graph |
| **Sub-100 ms latency budget** | Inverted constraint. The requirement is not "respond in 50 ms" but "behave correctly after 72 hours offline" |
| **Champion/challenger A/B on the full model** | Needs event volume you will never have. Shadow-deploy the **calibrator** instead, where the statistic accumulates far faster |

---

## Build sequence (Tier A)

1. **Train the Phase 2 acoustic model.** Nothing below is meaningful until a model exists.
2. **Wire MLflow for real.** Currently a dead config key; nothing imports it. Without run provenance the R1 cross-region and R3 dual-backbone numbers cannot survive questioning.
3. **DVC over the 42 GB**, with preprocessing as a `dvc repro` DAG.
4. **Define the Evidence Record in Pydantic**, provenance fields non-nullable.
5. **Harden the circularity gate in CI** — extend `tests/test_no_label_leakage.py` so the build fails if a simulated label reaches an evaluation path.
6. **Build the simulation (S1–S9)** per the build order above.
7. **Build the calibration and abstention-rate monitors.**
8. **Streamlit app + Dockerfile.**
9. **Stop.** Tier A is complete and submittable here.

> **Discipline.** Tier B begins the day real data arrives, not before —
> building the enclave, causal module and effort-correction for data you may
> never receive is the most seductive way to lose a term. Tier C begins only
> with hardware budget, KWS permission, NACOSTI permit and community consent
> in place. **In the thesis, Tier C is presented as designed and specified,
> never as demonstrated**, unless boxes genuinely go on trees.
