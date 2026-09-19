# Roadmap — The Full Phased Build Plan

> System architecture across the three tiers (what is buildable now, what
> unlocks on partner data, what the field deployment adds):
> [`ARCHITECTURE_TIERS.md`](ARCHITECTURE_TIERS.md). Phase 9a is specified
> there in full as the simulation build (S1-S9).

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
| **9a — Simulation environment** *(CORE — reclassified 2026-09-13)* | THESIS | The virtual Tsavo: real covariate grid, CRW+SSF+Boids movement, covariate-weighted scenarios, audio-grounded sensing (real composed waveforms), alarm propagation | Phase 3's grid + Phase 2's classifier + Phase 4's spine | The full alert pipeline runs end-to-end inside a synthetic park and emits real Evidence Records |
| **9b — RL adversary** *(optional)* | THESIS | Adaptive poacher agents, environment frozen before testing | Phase 9a simulation layer | System shown to hold (or degrade gracefully) across multiple adversary types |
| **10+ — Real-data revival** *(if it arrives)* | Upgrade | Swap Phase 3's simulated labels for real ones | Phase 3 socket | Spatial half becomes a real, validated predictor — everything downstream upgrades automatically |

## Objectives (locked 2026-09-07, mapped to phases and contributions)

See [`NOVELTY.md`](NOVELTY.md) for what N1-N3/S1-S3/F1-F4/M1-M4 mean. O1 is
the overarching objective; O2-O15 are specific, each mapped to exactly one
contribution and phase so nothing is pursued without a reason to.

| # | Objective | Contribution | Phase |
|---|---|---|---|
| O1 | Design and evaluate a multimodal wildlife-threat alerting system that is honest about its own uncertainty, using acoustic and spatial signals for Tsavo | N1 (overarching) | — |
| O2 | Develop a calibrated fusion layer whose confidence matches empirical correctness, and which abstains when evidence is weak | N1 | 4 |
| O3 | Propose and formally define a lead-time evaluation metric, demonstrate its computation in simulation | N2 | 6 |
| O4 | Generate counterfactual explanations showing what minimal changes would flip a decision or change confidence | N3 | 8 |
| O5 | Formulate a cost-aware alerting rule weighting missed detections and false alarms by species-specific operational cost | S1 | 5 |
| O6 | Model the time-decay of alert confidence so stale detections are principled down-weighted | S2 | 5 |
| O7 | Quantify by ablation whether the dual-backbone acoustic design beats either single backbone | S3 | 2 |
| O7b | **[ADDED 2026-09-19, D-27]** Quantify whether the *choice* of backbone was right at all — nine further arms covering Perch 2.0, BEATs-bio, CLAP, PANNs, and a no-backbone log-mel baseline | S3 (extends) | 2 |

> **O7 and O7b are reported separately — see D-27.** O7 as written asks a
> two-backbone question with a six-arm answer. The ablation grew to **15 arms
> over 6 backbones** (D-25, D-26) after the AudioSet leaderboard showed the
> original YAMNet+BirdNET pairing near its bottom. Reporting all fifteen under
> O7 would answer a different experiment than the objective specifies, and
> would present selection-over-fifteen as a two-way comparison. O7 takes the
> six-arm table; O7b takes the other nine and is a contribution in its own
> right — *"the pairing conservation acoustics reaches for by default is not
> the best available choice"* is a finding, and folding it into O7 hides it.
| O8 | Measure the effect of alarm propagation (enabled vs disabled) on lead-time distributions | F1 | **9a (core)** |
| O9 | Evaluate how sensor density and placement affect lead-time curves | F2 | **9a (core)** |
| O10 | Evaluate how multi-poacher load affects abstention and false-alarm rates | F3 | **9a (core)** |
| O11 | Identify which behavioural/environmental assumptions most influence alerting performance via sensitivity analysis | F4 | **9a (core)** |
| O12 | Introduce a covariate-weighted scenario generation framework (not uniform randomness) | M1 | **9a (core)** |
| O13 | Implement an audio-grounded simulation — sensors receive composed real waveforms, not boolean labels | M2 | **2 for the mixing/augmentation piece** (strengthens the real classifier directly), **9a (core)** for full scenario playback |
| O14 | Integrate correlated random walks, step-selection functions, and flocking into a unified movement model | M3 | **9a (core)** |
| O15 | Extend counterfactual explanation methods to dynamic, multi-agent, time-evolving alerts | M4 | **9a (core)** |

**Note on O13 / Phase 2:** the audio-mixing/augmentation half of the
audio-grounded simulation (real gunshot clips mixed with real Kenyan
ambience + real animal calls, distance-attenuated) is deliberately pulled
into Phase 2, not left in Phase 9 with the rest of the simulation. It
directly strengthens the real acoustic classifier — it's a legitimate,
real-audio-components way to partially bridge the Belize→Kenya domain gap
(train/test on Belize gunshots recomposed into African soundscapes) — so it
belongs in `acoustic/ingest.py`'s augmentation step, not gated behind the
full agent simulation. The *full* audio-realistic scenario playback (a
poacher fires, animals alarm, sensors each hear a different composed clip,
tick by tick) stays Phase 9, as the demo centerpiece.

O5-O7 strengthen the thesis but are not novelty claims. O8-O15 are the
simulation-borne objectives; see `docs/NOVELTY.md` for why each is capped at
"claim modestly."

### Phase 2 scope expansion (2026-09-14)

O16, O19 and O22 were labelled optional. **All three are promoted to Phase 2
core** at the researcher's direction. The "optional" label reflected novelty
status and time, not difficulty; none of them is hard, and two are close to
free.

**The full Phase 2 acoustic build, in dependency order:**

| # | Item | Effort | Depends on |
|---|---|---|---|
| 1 | 7-class dual-backbone classifier (sigmoid, multi-label) | ~2 wk | ingest |
| 2 | `threat_map` + noisy-OR risk aggregation | ~1 d | 1 |
| 3 | **O19 silence anomaly** | **~0.5 d** | nothing, buildable today |
| 4 | **O22 weather-adjusted confidence** | ~1 d | CHIRPS (on disk) |
| 5 | Onset-aware windowing (F-05) | ~2 d | ingest |
| 6 | Band-limit augmentation (D-02) | ~0.5 d | ingest |
| 7 | Real-audio mixing (O13) | ~2 d | ambience set (D-08) |
| 8 | R3 ablation | ~3 d | 1 |
| 9 | R1 cross-region | ~2 d | 1 |
| 10 | **O16a autoencoder anomaly** | ~4 d | clean ambience set |
| 11 | **O16b CLAP zero-shot** | ~3 d | nothing, pretrained drop-in |

**Roughly 5 to 6 weeks.** Phase 2 was previously scoped at about two.

**Framing constraint on O16:** CLAP for bioacoustics is already published
(BioLingual; a Microsoft Research paper benchmarks it on gunshots among
others). It ships as *an established technique implemented for this domain*,
never as a contribution. Framed that way it strengthens the system at no cost
to defensibility; framed as novel it is indefensible.

**Scope risk, recorded once:** Phases 4 to 8 carry the actual thesis claims
(N1 calibrated abstaining fusion, N2 lead time, N3 counterfactuals). If Phase 2
consumes the calendar those get squeezed. Items 10 and 11 are the detachable
ones; dropping them still leaves anomaly detection covered by O19.

### Reclassification of Phase 9 (2026-09-13)

Phase 9 was previously labelled wholly "optional." That labelling was wrong
and is corrected above. **Eight of the fifteen objectives (O8-O15, carrying
all four M-contributions and all four F-findings) live in the simulation.**
If the simulation is optional, then over half the thesis objectives are
optional, which was never the intent.

Phase 9 is therefore split:

- **9a — Simulation environment: CORE.** The hyperrealistic virtual Tsavo is
  not a module bolted onto the system; it is the *environment in which the
  system is exercised end-to-end*. Real covariates drive the world, real
  composed waveforms reach the sensors, the real trained classifier scores
  them, and the real fusion/calibration/abstention spine decides. It is what
  allows the complete alerting behaviour to be demonstrated without either
  real incident data or deployed hardware.
- **9b — RL adversary: OPTIONAL.** Genuinely secondary; it stresses 9a
  rather than enabling it.

## Additional operational objectives (O16-O24) — engineering additions, not novelty claims

Sourced from `ACUMEN_Master_Blueprint_v3.html` (repo root, session 2026-09-09
review), which independently proposed 35 features across four categories
(A = core, B = self-contained addition, C = needs live-infrastructure this
project doesn't have, D = hybrid). Category A and most of Category B either
already match N1-N3/S1-S3 under different names, or were never carried
forward. The nine below are the self-contained, buildable-now items with no
locked-doc equivalent yet. **None of these carry a novelty claim** — three
were checked live and found to have real prior art (noted per row); the
rest were never claimed as novel by the source document either. Build them,
if built, as engineering additions the same way S1-S3 are framed: sound,
owned, not novel.

| # | Objective | Prior art / basis | Phase |
|---|---|---|---|
| O16 | **[PROMOTED TO PHASE 2 CORE, 2026-09-14]** Add open-world acoustic detection: an autoencoder trained only on normal background soundscape (flags anything that reconstructs poorly, without needing to know what it is), plus CLAP-based zero-shot detection from a text description for a threat type never in training | Autoencoder anomalous-sound detection is established (mostly industrial-audio literature). CLAP for bioacoustics is **already done**: BioLingual (`github.com/david-rx/BioLingual`) and a Microsoft Research paper benchmark exactly this across birds/frogs/whales/gunshots. **Ships as an implemented feature framed as established technique, never as a contribution.** | **2 (core)** |
| O17 | Add a real-time behavioural-disturbance signal from GPS-collar movement data (path deviation, speed spike, herd scatter) as an extra input to the fusion score | **This is de Knegt et al. (2021) again** — already our closest cited precedent (Chapter 1). Framing this as a new signal rather than a re-implementation of the cited paper would be indefensible | 9 (optional) |
| O18 | Add a live, continuously-updating "which zones are under-covered right now" dashboard for commanders, distinct from the static risk map | Dynamic, risk-based patrol deployment is not new — PAWS itself does game-theoretic patrol planning; more recent work (SmartPatrol, robust RL for green security) does live risk-based deployment | 9 (optional) |
| O19 | **[PROMOTED TO PHASE 2 CORE, 2026-09-14]** Add environmental/silence-anomaly detection — flag when the acoustic baseline itself changes (e.g. sudden animal silence), not just discrete events | Not independently checked; framed by the source as an operational feature, not a claimed contribution. **Requires no training data at all** — rolling per-sensor energy baseline plus a threshold, roughly half a day of work. | **2 (core)** |
| O20 | Add a species-specific hard-rule override to the cost-aware alerting layer (e.g. a rhino-zone detection always escalates regardless of score) | Extends S1 (cost-aware alerting) rather than adding a new mechanism | 5 |
| O21 | Add a temporal risk multiplier — adjust the spatial risk score by hour, lunar phase, and season, using data already on disk | Free to compute from existing GEE/CHIRPS data; not independently novelty-checked | 3 (optional) |
| O22 | **[PROMOTED TO PHASE 2 CORE, 2026-09-14]** Add weather-adjusted acoustic confidence — report reduced reliability under rain/wind rather than a flat confidence number | Self-contained, cheap; not independently novelty-checked. CHIRPS rainfall already on disk. | **2 (core)** |
| O23 | Add a template-based natural-language alert narrative, converting the counterfactual/SHAP output into one operational sentence | Trivial (slot-filling, not new AI); improves usability of N3's output, doesn't extend its claim | 7 |
| O24 | Design (not build, until real sensors exist) a sensor-network health monitor distinguishing "no signal" from "no threat" | Meaningless without a real deployed network — design the schema now, defer implementation | 9 (optional, design-only) |

## Daily discipline

> "Did I write code yesterday?" Three no's in a row means the thesis is in
> danger. Every new idea goes in a notebook, not into the build, until the
> spine (Phase 4) works.

## What data would revive Phase 9/10 work

See [`DATA_SOURCES.md`](DATA_SOURCES.md) for the full dataset register and
exactly which restricted dataset unlocks which capability.
