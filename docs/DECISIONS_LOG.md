# Decisions & Methodology Log

> **What this is.** A running record of technical/methodological questions raised
> during development, the reasoning behind them, and what was decided — including
> known limitations that were *accepted deliberately*, not overlooked. Unlike
> [`ARCHITECTURE.md`](ARCHITECTURE.md) (what the system *is*) or
> [`ROADMAP.md`](ROADMAP.md) (what's built *when*), this file exists so a question
> asked once — "wait, isn't averaging over a zone going to lose detail?" — doesn't
> have to be re-asked and re-answered six months later. New entries go at the top.
> Each entry: **Question/Issue → Reasoning → Decision → Status.**

---

## 2026-10-04 — Notebook 03 ran for the first time, and the input contract broke

**Issue.** Notebook 03 had been written but never executed. Running it surfaced
two environment faults and then a design fault that matters more than either.

**The environment faults.** The kernel was a Microsoft Store Python 3.13, not
the project venv — the kernelspec's `argv[0]` was a bare `"python"` that
resolved via PATH (C-16). Fixed to an absolute path. Then, with the right
kernel, a failed model load left a 46 MB all-zero embedding store on disk that
`progress_report()` displayed as `0.0%`, indistinguishable from an interrupted
run (C-14); and the cleanup for *that* half-deleted the store, which crashed
section 5 on the next run (C-15). Both now repaired and tested.

**The design fault.** `config.yaml` declares six backbones. Four want a sample
rate or window the 16 kHz / 3.0 s cache cannot supply, and notebook 03 met that
by upsampling and zero-padding — which satisfies the array shapes while giving
the model input it was not trained on.

**Reasoning, and two corrections to earlier claims in this session.**

First, the padding is **not a leak**. It is identical for every clip in every
class, so it cannot carry class information. F-18 was a leak because padding
was *differential* (78.5% of padded clips were `gunshot`). This was initially
called a shortcut of the same kind; that was wrong, and notebook 03's own D-28
note had it right.

Second, the severity was initially estimated by measuring band energy **in the
cache** — which is capped at 8 kHz and therefore structurally unable to show
what resampling discarded. Measuring the sources instead gives 1.1–7.1% of
energy above 8 kHz by class, with a severe tail (`animal_normal` reaches
99.5%). The conclusion survived, but the method that produced it could not have
falsified it.

**What the measurements actually found** (F-36, F-37):

| | |
|---|---|
| Sources above 16 kHz | **79%** recoverable; 21% permanent, 77% of `chainsaw` |
| Sources reaching 5.0 s | 61.6% overall, **7.3% of `gunshot`** |
| Sources reaching 10.0 s | 42.3% overall, **0.6% of `gunshot`** |

**Duration, not sample rate, is the larger problem**, and it lands on the class
the system exists to detect. `perch_v2` and `clap` see ~93% and ~99% synthesised
context on `gunshot` regardless of what is done about bandwidth.

**Decision** (D-33, D-34). The ablation runs on clean cached embeddings and
augmentation trains the selected arm — those are two runs with two input
pipelines, and the thesis must say so. Per-backbone input is **decoded on the
fly** rather than cached, because the embedding pass reads each clip once and a
per-rate cache would cost 37 GB to be read one time. Long windows pad with
**real train-split ambience**, reusing the mechanism F-18 already justified,
rather than zeros.

**Consequence that must not be skipped.** Decoding at four rates discards the
"every clip is exactly 48,000 samples at exactly RMS 0.05" invariant, and that
invariant is what closed the duration and level shortcuts *by construction*.
The D-01 contract has to be parameterised on `(sr, sec)` and the verification
extended per rate **before** anything is re-decoded. Skipped, the shortcuts
return differently per backbone — harder to detect than the problem being
fixed.

**A third defect, found by writing the verification rather than by
reasoning (C-17).** Testing D-34's fix measured the RMS each backbone was
actually being handed:

```
yamnet 0.0500 | birdnet 0.0500 | panns_cnn14 0.0500
perch_v2 0.0387 | clap 0.0274
```

`adapt()` zero-padded *after* notebook 02 had normalised to RMS 0.05, and
padding dilutes RMS by the square root of the content fraction —
`0.05 x sqrt(3/10) = 0.0274` for CLAP exactly. F-19 closed the level shortcut
by giving RMS **zero variance**; that held within each backbone but broke
between them, so three arms saw one level and two saw others. A confound that
is constant within a condition and varies across conditions is invisible to a
per-arm sanity check, which is why nothing had caught it.

Fixed by the same change, not a separate one: `prepare` normalises **last**,
after windowing and padding, so the contract is enforced on what the model
receives rather than on an intermediate. Re-verified on the live path after the
move to `acoustic/contract.py`: all six backbones at 0.0500, DC below 3e-10,
exact-silence 0.00%.

The general lesson is recorded with C-17: **assert the contract on the array
that leaves the pipeline, not the one the cache holds.** Three steps ran after
the last normalisation and two of them changed the quantity being guaranteed.

**Status.** All of today's findings recorded (F-36, F-37, D-33, D-34, C-14,
C-15, C-16). Implementation open — see `DEFECT_REGISTER.md` §0 items 6–9.

---

## 2026-09-24 — Supervisor corrections: 15 objectives collapse to 5

**Issue.** The supervisor returned the proposal with 32 markups. Two change the
shape of the project rather than its prose: *"Too many specific objectives. My
friend, you can't do all these. Reduce the objectives to about 3-5 major
objectives by combining related tasks... Many of the current objectives are
implementation tasks rather than research objectives"*, and a replacement
general objective given verbatim. He also renamed the study, dropping the
ACUMEN acronym entirely.

**Reasoning.** He is distinguishing a research objective (a question whose
answer is not known in advance) from an implementation task (work whose outcome
is known once it is built). By that test the old O11 (cost-aware alerting),
O12 (decay formulations), O13 (scenario generator) and O14 (audio-grounded
simulation) are build steps, not questions. They do not disappear — they become
the *method* by which the surviving objectives are answered, and they stay in
Chapter 3.

**Decision.** Five objectives, mapping from the old fifteen:

| New | Old | Theme |
|---|---|---|
| 1 | O1 + O2 | calibrated fusion **and** abstention, merged — they are one mechanism, since the abstain threshold is read off the calibrated score |
| 2 | O3 + O5 | acoustic transfer **and** the backbone ablation, merged — the ablation is how transfer gets attributed |
| 3 | O6 + O7 | lead-time metric **and** alarm propagation, merged — propagation is measured *in* lead-time terms |
| 4 | O4 | counterfactual explanation, unchanged |
| 5 | O8-O15 | robustness under simulated conditions, plus the real-data integration point |

**Consequence not yet actioned.** Objective numbers are referenced across 20
files (`config.yaml`, `tests/check_objective_readiness.py`,
`docs/ARCHITECTURE_TIERS.md`, `README.md`, Mission Control, notebooks 01-03).
Those references also already disagree with the chapter: the chapter listed
15, the codebase cites numbers up to O28. Renumbering was **not** done in this
pass — doing it blind would silently repoint assertions that currently pass.
It needs one deliberate sweep against the table above.

**Status.** Chapter 1 and the front matter rewritten
(`SU-Thesis-Template-25/Chapter1/chapter1_REVISED.tex`,
`SU-Thesis-Template-25/frontmatter_REVISED.tex`). Codebase renumbering open.

---

## 2026-09-15 (later) — Unblocking three sources, and what it did to the numbers

### Making unreadable data readable, and why that belongs in Phase 2

**Question/Issue:** Notebook 01 was honestly reporting a corpus *smaller than
the one on disk*. Three sources were present but unreadable, and the
consequences were not cosmetic:

| Blocker | Consequence |
|---|---|
| ESC-50 audio sealed inside two `.parquet` tables | `vehicle` and `chainsaw` had **zero** data — two of seven declared classes were undetectable, not merely weak |
| Kenyan Swahili archive never extracted | `human_voice` rested on **6 clips**; every statistic about it was noise |
| `ffmpeg` absent | 68 Amboseli elephant recordings unreadable (F-17) |

Illegal logging and poacher vehicles are core threats in the Tsavo brief. A
system that structurally cannot hear a chainsaw is a hole in the contribution,
not a limitation for the discussion section.

**Reasoning — why this went in notebook 01 rather than 02.** CRISP-DM Phase 2
is Data Understanding: look and measure, do not transform. None of these three
steps transforms audio — no resampling, no normalisation, no augmentation. They
make data *openable* so the survey can see it, which is acquisition, and
acquisition precedes understanding. Deferring them to Phase 3 would have meant
building a preparation pipeline against a corpus known to be incomplete, then
rewriting it.

**Decision:** a new idempotent §2.0 in notebook 01, placed before the survey:

1. **§2.0a provisions `ffmpeg` from inside the notebook** via `imageio-ffmpeg`,
   copying the binary to a stable `tools/ffmpeg/ffmpeg.exe` because `audioread`
   searches `PATH` for that literal name. A manual system install was attempted
   and silently did not land — `winget list` reported no package. Provisioning
   in the notebook makes the dependency explicit and reproducible, the same
   argument as pinning a library version. It verifies by **decoding a real
   `.m4a`**, not by checking the binary exists.
2. **§2.0b decodes ESC-50 from Parquet**, mapping `chainsaw`+`hand_saw` ->
   `chainsaw` and `engine`+`car_horn` -> `vehicle`. `airplane`, `helicopter`,
   `train` and `siren` are **deliberately excluded**: aircraft have a very
   different spectral signature from a ground engine, and folding them in would
   train `vehicle` to fire on overflights, including anti-poaching aircraft.
3. **§2.0c registers the Kenyan Swahili corpus**, excluding macOS resource
   forks at extraction rather than cleaning up afterwards (the F-12 lesson).

**Outcome — three things worked, two numbers moved, one moved the wrong way:**

| | Before | After |
|---|---:|---:|
| Real audio files | 59,502 | 64,359 |
| Classes with data | 5 of 7 | **7 of 7** |
| `human_voice` | 6 clips | 4,703 clips, 48 kHz |
| Chance (majority class) | 41.6% | 33.8% |
| Loudness probe | 59.7% (+18.1%) | **43.4% (+9.7%)** |
| Rig baseline | 85.9% | **86.9%** |

**The loudness shortcut is revised down to "partial" — a correction, not a
remedy.** No audio was modified between the runs. The earlier figure was
measured on four classes with one of them at six clips; adding two real classes
moves `chance` itself and dilutes a confound concentrated in a lopsided corpus.
The mechanism survived intact: loudness still predicts *source identity* at
29.6% against 6.7% chance, roughly 4.4x.

**The rig baseline got worse, and that is reported rather than buried.** ESC-50
lowers it (two classes from one corpus, like the Katsis pairing); the 4,697
single-class Swahili files raise it, and are ~29x larger, so they dominate. A
fix that improves one measure and degrades another is the normal case.

**Limitation accepted deliberately:** `vehicle` and `chainsaw` have 80 clips
(~6.7 min) each and are **single-source**, so leave-one-source-out (D-13)
cannot be run for them. This is enough to stop claiming the classes are
undetectable and **not** enough to claim they are well supported. Report them
separately, never pooled into a headline accuracy.

> **⚠ SUPERSEDED 2026-09-19 — the figures above are the state at 2026-09-15
> and are kept as history. Do not quote them as current.**
>
> | Stated above | Current |
> |---|---|
> | `chainsaw` 80 clips, single-source | **618 clips, 3 rigs** (Zenodo 5824433, D-22) |
> | `vehicle` 80 clips, single-source | **314 clips, 2 rigs** (freesound re-label, D-21) |
> | D-13 cannot run for them | **D-13 runs for all 7 classes** |
> | Rig baseline 86.9% | **83.7% on the balanced sample** after D-08 ambience mining (86.0% on the full corpus — quote the balanced figure, and always say which) |
> | Loudness probe 43.4% | **−0.3% lift** after D-16 normalisation — closed |
> | Real audio files 64,359 | see `NOTEBOOK_02_HANDOFF.md` |
>
> **What survives:** Rodopi is 8 kHz and therefore train-only under D-03, so
> `chainsaw` remains the thinnest class *at test time*. The instruction to
> report `vehicle` and `chainsaw` separately, never pooled into a headline
> accuracy, **still stands.**

**Three process failures worth not repeating (F-20, F-22):**

- Installing `pyarrow` upgraded pandas to 3.0.5, whose `.values` returns numpy
  `str` dtype; scikit-learn 1.9.1 cannot index it, and both probes died.
  Environments must be pinned before results are quoted.
- The findings JSON hardcoded `"SHORTCUT CONFIRMED"` and carried that claim
  into a run measuring only a partial effect. Verdict strings are now
  **computed** from the measured lift.
- Checking `exit code 0` and `errors: 0` passed while the notebook had not been
  written back at all. **Verify the artefact, not the process signal** — the
  reliable check was deleting the output file and seeing whether it returned.

**Status:** complete and verified. Notebook 01 runs end to end with zero errors
and no unexecuted cells; all seven declared classes have data; `blockers` is
now empty. Full detail in
[`notebooks/ACOUSTIC_NOTES.md`](../notebooks/ACOUSTIC_NOTES.md) as **F-20**
through **F-23**, with F-19 revised.

---

## 2026-09-15 — The acoustic corpus has a loudness shortcut, and how it was nearly missed

### Probing for spurious correlations: bandwidth ruled out, loudness confirmed

**Question/Issue:** Notebook 01 established that folder identity predicts the
class label at 100%, which is tautological — our labelling policy *is* a
function `folder → class`, so `H(Y | folder) = 0` by construction. The real
question is what a model could exploit *from the waveform itself*. Recomputing
the baseline over recording **rigs** rather than folders gave 85.9%, an honest
upper bound. But a bound is not a mechanism. Which concrete acoustic feature
carries the leak?

**Reasoning:** The method used was a **probe** — train a trivial classifier
(logistic regression, 5-fold stratified CV) on one suspected feature *alone*.
If it beats the majority-class baseline, a real model can exploit that feature
without learning what anything sounds like.

Probe 1 tested **bandwidth** (95% spectral rolloff, energy above 4 kHz), on the
theory that the 8 kHz Katsis sources would be trivially separable from the
44.1 kHz Kaggle ones even after resampling. Result: **37.9% against 41.6%
chance** — *below* chance. Class means for high-frequency energy overlap almost
completely (ambience 0.140, gunshot 0.143). Bandwidth is not the shortcut.

**That negative result was then over-read** into "the corpus is largely safe",
which does not follow. A negative probe rules out **one feature**, not the
hypothesis. Worse, the evidence for the actual culprit had been printed by
§2.4b since the first run, in a `peak_med` column that was read past: peak
amplitude varies roughly **15×** across sources.

Probe 2 tested **loudness** (peak, RMS, dBFS, crest factor — four numbers, none
describing content):

```
chance (majority class)         : 41.6%
bandwidth-only probe            : 37.9%   <- no shortcut
LOUDNESS-only probe             : 59.7%   <- +18.1%, CONFIRMED
loudness -> SOURCE identity     : 29.5%   (chance 8.3% over 12 sources)
```

> **These figures are superseded — see the entry above dated 2026-09-15 (later).**
> They were measured before three sources were unblocked, on a corpus missing
> `vehicle` and `chainsaw` and with `human_voice` at six clips. On the full
> corpus the loudness probe reads **43.4% against 33.8% chance (+9.7%,
> partial)**. The reasoning below stands; only the magnitude changed.

Loudness tracks class directly: ambience 0.063 median peak, gunshot 0.642 —
gunshots are ~10× louder *in this corpus*. That is a fact about gain settings,
microphone sensitivity, capture distance and publisher normalisation. It is a
property of the recording chain, not of gunshots.

**Why this matters more than the bandwidth confound would have.** In
deployment, loudness is governed by **distance**. A gunshot 2 km from the sensor
arrives quiet; wind against the microphone arrives loud. A model that has
learned "loud implies gunshot" fails precisely on the distant shots the system
exists to catch, while firing on nearby weather — strong in training, inverted
in the field. The numbers make the irony explicit: the two *quietest* sources
are `katsis_gunshot` and `katsis_background` (~-40 dBFS), the only genuine
AudioMoth field recordings in the corpus; the two loudest are curated Kaggle
sets. The corpus teaches "loud equals gunshot" while its only field-realistic
gunshots are the quiet ones.

**Decision (D-16):** two measures, applied together.

1. **Per-clip RMS normalisation during ingest**, which removes absolute level
   as a usable feature exactly as resampling removes sample rate.
2. **Random gain augmentation** (-20 to +6 dB) on top, because normalisation
   standardises the corpus but leaves the model with no experience of varying
   levels. This also models the real deployment condition and composes with
   band-limiting (D-02) to approximate genuine distance attenuation — the same
   physics the S5 propagation engine simulates, keeping classifier and
   simulation consistent.

**This amends D-01.** The ingest normalisation contract specified sample rate,
channel count and duration but said *nothing about amplitude*. That omission is
what allowed the confound.

**Limitation accepted deliberately:** loudness is not purely nuisance — a
near-field gunshot genuinely is loud, and normalisation discards that signal
along with the confound. Accepted because the signal is unreliable in
deployment (it encodes distance, not class) while the confound is systematic.
To be stated in the thesis rather than left implicit.

**Two methodological lessons worth not re-learning:**

- A negative probe result rules out one feature, not the hypothesis. Probe each
  suspected feature separately.
- Probe the features **the data itself points at**. The §2.4b table had been
  printing the answer all along; the failure was in reading, not measurement.

**Status:** confirmed and documented. Both probes now live in notebook 01
(§2.4e bandwidth, §2.4f loudness) so they are reproducible rather than one-off
scripts; **59.7%** is recorded as the "before" number (729 clips, 12 sources).
An earlier scratchpad run of the same probe gave 56.4% on a different file
sample — sampling noise, not a methodological difference; the notebook figure
is the one to cite. Remedy to be implemented in
notebook 02 and `acoustic/ingest.py`, and verified by re-running §2.4f on
normalised audio — it should fall back to chance. Full detail in
[`notebooks/ACOUSTIC_NOTES.md`](../notebooks/ACOUSTIC_NOTES.md) as **F-19** and
**D-16**.

---

## 2026-09-09 (later)

### Mining the original HTML blueprints: 35 ideas audited, novelty-checked, integrated or reconciled

**Question/Issue:** Five early-stage HTML planning documents
(`ACUMEN_Master_Blueprint.html`, `-MORE.html`, `-MOREEE.html`, `_v3.html`,
`ACUMEN_Roadmap.html`) predate the current locked project structure and
were never systematically checked against it. `_v3.html` (53 sections)
confirmed to be the most complete — the other three are earlier drafts it
supersedes, with nothing found in them that `_v3.html` dropped. Its
Section 46 "Master Feature Classification" table lists 35 candidate
features across categories A (core)/B (self-contained)/C (needs live
infrastructure)/D (hybrid), an honest triage the project had never
reconciled against what's actually locked.

**Reasoning — the audit, by category:**
- **11 of 35** are already built and match a locked contribution (the
  acoustic classifier, fusion layer, NDVI/seasonal covariates, confidence
  decay = S2, cost-of-response = S1, sensor placement, 3D terrain
  visualisation, etc.)
- **1 was already explicitly cut** — the bidirectional feedback loop,
  already in `NOVELTY.md`'s dead list.
- **8 evolved, partially match, or turned out to be the same idea under a
  different name** — see reconciliation table below.
- **16 were never carried forward.** Of these, 10 are self-contained and
  buildable now with no extra infrastructure; the remaining 6 (community
  intelligence prior, patrol coverage modifier, outcome-driven retraining,
  offline priority queue, multi-species convergence, source reliability
  weighting, tactical response engine — several correctly already flagged
  by the blueprint itself as Category C, needing live patrol GPS,
  community-reporting infrastructure, or multi-site data this project has
  no route to) were correctly never built.

**The critical finding — do not skip novelty-checking blueprint ideas just
because they're old.** Before integrating any of the 10 self-contained
"never carried forward" ideas, live-checked the three that read as
strongest. All three had real, close prior art:
- CLAP zero-shot bioacoustic detection is already done — BioLingual
  (`github.com/david-rx/BioLingual`) and a Microsoft Research paper
  benchmark exactly this, including on gunshots specifically.
- The proposed "behavioural disturbance layer" (GPS-collar movement
  anomaly as a live poacher-detection signal) **is de Knegt et al. (2021)
  again** — already this project's own cited closest precedent. The
  blueprint's "novel contribution" framing for this was simply wrong.
- "Proactive deployment engine" (dynamic risk-based patrol allocation) is
  not new — PAWS already does game-theoretic patrol planning, and more
  recent published work does live risk-based deployment.

This is exactly the failure mode the project has already been burned by
once (the seasonal-risk claim missing Rashidi et al.) and caught itself on
again this session (M2, M4). The blueprint documents were written without
this verification step and would have reintroduced the same risk if
integrated uncritically.

**Decision:**
1. Added all 9 self-contained, buildable-now ideas as **O16-O24** in
   `ROADMAP.md`, explicitly walled off from the locked O1-O15/N/S/F/M
   structure and explicitly marked as carrying **no novelty claim** —
   including the three checked above, each annotated with the prior art
   that rules out a novelty claim for it.
2. Added the 10 infrastructure-dependent ideas to `RESEARCH_PROGRAMME.md`
   §4 as a new subsection (C10), consistent with how the rest of that
   document already handles "needs data/infrastructure this project
   doesn't have."
3. Did **not** add anything to `NOVELTY.md`'s N/S/F/M contribution
   tables — nothing surfaced clears the bar these already went through.

**The 8 "evolved / partial / related-but-different" items, reconciled:**

| Blueprint idea | Resolution |
|---|---|
| SHAP Explainability | Superseded by counterfactual explanations (N3) as the actual locked claim. SHAP itself remains cited as a supporting technique. No action needed — already correctly evolved, just never narrated as such until now |
| 3D Column Risk Map | Not the same as the 3D terrain work already built (`terrain_3d.html`) — the blueprint frames these as complementary, not redundant: column map = strategic overview for commanders, terrain drill-down = ground-truth for a specific alert. Worth building the simple column view too, since it's cheap and serves a different reader than the terrain view does |
| Seasonal / migration corridor flags | Partially present (HydroSHEDS rivers, LandDX elephant GPS, seasonal CHIRPS/NDVI already on disk) but never explicitly framed as migration corridors. Buildable now as covariate engineering, no new data needed — candidate for Phase 3 |
| 3D Terrain Drill-Down | Already built, in a more advanced real-data form than originally scoped. No action |
| Acoustic Localisation / Triangulation | Discussed earlier in the project's own history as "feasible, simulated" but is **not** one of the 7 locked findings, and the meta-warning caps that list at 7. If built at all, treat it the same way M3 was treated — build it, describe it in methods, do not claim it as a finding |
| Patrol Effort Bias Correction | Same idea as C3 (detection-bias-aware calibration) in `RESEARCH_PROGRAMME.md`, under a different name. No new action — already captured |
| Cross-Site Transfer Prior | Genuinely distinct from Finding 2 (Belize↔Vietnam acoustic transfer, already in hand) — this would transfer *spatial risk patterns* across protected areas, needing another organisation's multi-site data this project has no route to. Newly added to RESEARCH_PROGRAMME.md §C10 |
| Patrol Recency Decay | Already named as an aspiration in `DATA_SOURCES.md`'s "what patrol data unlocks." No new action |

**Status:** `ROADMAP.md` and `RESEARCH_PROGRAMME.md` updated. The five
source HTML files remain at the repo root as historical record, not
tracked in git (predate the repo).

---

## 2026-09-09

### First-pass novelty verification against live literature: two claims need rework

**Question/Issue:** `NOVELTY.md` had carried "Novelty verification for N1-N3,
M1-M4: NOT DONE" as an open item since the findings convergence. Before
sending Chapter 1 to Dr. Omondi and claiming "no existing framework
combines X, Y, Z" in the proposal text, the underlying claims needed an
actual literature check rather than continuing to sit unverified.

**Reasoning:** Ran live web searches against all seven claims (N1-N3,
M1-M4). This is a real first pass, not the full pipeline `NOVELTY.md`
itself specifies (Scholar/Semantic Scholar/Elicit/Consensus/Connected
Papers/citation-graph tracing), so results are provisional, not final
clearance — but they are substantive: two claims turned out to have a
close, same-mechanism, same-or-adjacent-domain paper already published,
which is exactly the failure mode that killed the project's earlier
seasonal-risk novelty claim (Rashidi et al.).

**Decision:** Recorded full per-claim results in `NOVELTY.md` under a new
"First-pass verification results" section. Summary:
- **Survive as written:** N3 (counterfactual explanations for
  wildlife-threat alerts) and M3 (CRW+SSF+Boids integration, already
  self-hedged as the weakest kind of novelty).
- **Survive with citations added and narrower wording:** N1 (a
  dual-threshold multimodal abstention paper exists for autonomous-vehicle
  perception, arXiv:2502.07255 — same architecture, different domain) and
  N2 (Tabor & Holland 2021 already names detection-to-alert latency as a
  conservation-alerting gap, so the claim narrows from "identifies the
  need" to "formalizes and computes a metric").
- **Need real rework, not just a citation:** M1 (existing poaching
  agent-based models already move agents non-uniformly by memory of
  animal/ranger locations, so "not uniform random" alone isn't the novel
  part) and especially **M2** (Weldy et al., *Methods in Ecology and
  Evolution*, 2025/2026, composes real foreground sounds over real
  backgrounds for acoustic classifier training under data scarcity — same
  field, same core mechanism, near-simultaneous publication) and **M4**
  (CF-GODE and CEMA already do counterfactual explanation for dynamic,
  time-evolving multi-agent systems, in epidemiology and autonomous-driving
  domains respectively — the general technique isn't new, only a
  conservation-specific application could be).

**Status:** Recorded in `NOVELTY.md`. Full pipeline (Scholar/Semantic
Scholar/Elicit/Consensus/Connected Papers) and Dr. Omondi's confirmation
still required before any of the seven is treated as cleared — his
knowledge of the field surfaces terminology-different overlaps that
keyword search structurally cannot. M2 and M4 specifically should not be
presented in their current form without first reading the two close papers
in full, not just their abstracts.

---

## 2026-09-08

### Consolidating the KWS data-request strategy from four conflicting analyses

**Question/Issue:** Four independent analyses of "what data should we ask
KWS for, and what would it unlock" were produced (two advisor documents,
one reconciliation document, and this session's own brainstorm). They
overlapped heavily but contradicted each other on structure, volume,
priority order, and how much research ambition to show a data partner.
They needed merging into repo documentation without losing anything.

**Reasoning and decisions made** (each recorded so it can be reversed):

1. **Split into two documents rather than one.**
   `docs/DATA_REQUIREMENTS.md` is partner-facing; `docs/RESEARCH_PROGRAMME.md`
   is internal. Rationale: one advisor warned — correctly — that showing a
   data holder a dozen ambitious research directions reads as a fishing
   expedition, while the project owner explicitly wanted everything
   captured for preparedness. Splitting satisfies both; nothing is lost.

2. **Priority structure: value tiers, with sensitivity as a column.** One
   source used a flat 1-4 list, one used 3 starred tiers, one used 7 flat
   priorities. Adopted 3 value tiers containing all 7 datasets, plus an
   explicit statement that coarsened and historical-only data is accepted.
   Rationale: "how valuable" and "how easy to say yes to" are different
   questions and a reader needs both.

3. **Kept all 7 datasets**, including the two that only one source listed:
   alert-response lifecycle records and negative/ranger-observation
   records. Both are load-bearing (the first for measuring alert fatigue
   and calibrating against real outcomes, the second for
   detection-probability modelling) and dropping either would have been a
   real loss.

4. **Kept field-level specifications in full.** The most valuable single
   contribution across the four sources was exact column names. Added a
   cross-cutting note that **joinability** (`linked_incident_id` etc.)
   matters more than any individual dataset.

5. **Recent vs historical resolved as "both, with an easy partial yes."**
   One source asked for 2015-2025; the recent end is the most sensitive.
   The ask now states the full window but explicitly flags that a pre-2020
   subset alone would be valuable.

6. **Lead the "what we deliver" list with sensor-placement guidance**, not
   validated risk maps. Rationale: it is the only deliverable that saves a
   partner money *before* they spend it, and the easiest for a
   non-technical decision-maker to approve. Validation serves us, not them.

7. **Volume figures kept, with an honesty caveat added.** Asking for
   "1,000+ incidents" from a landscape whose recorded total may be far
   lower signals poor homework. The documents now state minimum-viable
   (~200) first, explain what each tier unlocks, and recommend asking the
   holder what actually exists rather than asserting a number. Class
   imbalance (up to ~1:200) is flagged as the harder constraint than N.

8. **Reframed "MSc vs PhD" as "thesis scope vs beyond."** The source
   documents sorted research directions by degree level; per an earlier
   instruction that PhD planning shouldn't sit in project docs, the
   sequencing is kept but framed as in-scope vs future research.

9. **Added material no source had:** NACOSTI/agency/ethics authorisation as
   a timeline item that may gate everything; a decision rule for
   late-arriving data (before cutoff → thesis, after → follow-up paper); a
   failure-modes table; and the observation that if most Tsavo incidents
   are snaring rather than shooting, that is a hard ceiling on what the
   acoustic branch can ever contribute — which makes `weapon_or_method`
   one of the most important fields in the request.

10. **Added a conditional Paper 4** (validation on real data) to
    `PUBLICATION_STRATEGY.md`, explicitly marked as not-planned work the
    thesis does not depend on.

**Status:** Both documents written and linked from the README. Outreach
(emails, contacts, timelines) deliberately deferred — the instruction was
to capture the content first and address contact strategy later.

---

## 2026-09-07

### The findings/novelty convergence — what counts as a finding, locked

**Question/Issue:** With the spatial branch running on simulated incident
labels and the entire agent/ecosystem layer being invented, does simulation
produce anything claimable, or is a large part of the project decoration?
Multiple independent advisors (Trevor's own analysis, Dr. Omondi's team, and
an AI assistant) worked this through separately and initially disagreed —
looking, from the outside, like pandering or flip-flopping.

**Reasoning:** All three converged, independently, on the same rule: **a
simulation finding is real when it measures how your method behaves; it is
not a finding when it claims how the world is.** A finding does not require
real-world ground truth — it requires a measurable, defensible claim. You
control the simulation's conditions, so you can measure your method's
response to them with complete precision; that measurement is real. What
you cannot do is claim the simulated *world* resembles the real world,
because there's no reality to compare against.

The disagreement traced to scope, not principle: one advisor initially
applied the rule only to adversarial stress-tests and wrongly filed alarm
propagation and sensitivity analysis as "feasibility only." The correction
(not a reversal — the boundary moved outward to where it should have been
from the start): alarm propagation is a finding because you control the
toggle and measure the lead-time difference; sensitivity analysis is a
finding (not "damage control") because it tells you which assumptions the
conclusions depend on and where to focus real-data collection. The test
distinguishing genuine correction from pandering: a real correction names
*exactly* what was wrong and why — all three did.

**Decision:** Locked a 7-finding list (never to be added to without a
genuinely new argument):
- **3 real-data findings (Tier 1):** calibrated/abstaining fusion produces
  honest confidence; cross-region gunshot transfer degradation (Belize↔
  Vietnam) is measurable; counterfactual explanations work for acoustic
  alerts.
- **4 simulation findings (Tier 2, honestly framed):** alarm propagation
  on/off changes lead time by a measured amount; sensor density/placement
  shapes the lead-time curve; multi-poacher load raises abstention (not
  false alarms); sensitivity analysis identifies which assumptions dominate
  and confirms calibration stability.

Cut or narrowly reframed: species-specific alert performance (partly
circular — the cost table already tells the system to prioritise rhino
zones, so "rhino zones get earlier alerts" is largely a restatement; keep
only as a *verification* of the cost table, never as a *discovery*).
Explicitly never claimable: agent realism, "how elephants actually behave,"
"the real lead time rangers would see," predicting real poaching.

Also locked: 4 methodology contributions claimed modestly, never led with
(covariate-weighted scenario generation, audio-grounded simulation,
CRW+SSF+Boids movement integration, counterfactuals extended to dynamic
multi-agent settings) — see `docs/NOVELTY.md` for the full table with
honest caveats on each.

**Status:** Settled and locked. Full debate record (who said what, how it
resolved, what remains genuinely open) preserved at
`ACUMEN_Findings_Convergence_Report.md` (repo root). `docs/NOVELTY.md`
rewritten to match this as the canonical, current novelty/findings
reference — treat it as superseding any earlier N1/N2/N3 numbering.
**Explicit warning recorded alongside the decision itself:** every advisor
in this process ended every message by offering to plan *more* — three
independent analyses converged and then all three offered further analysis
anyway. ~3 weeks of reframing produced a defensible thesis position, this
locked finding list, ~35GB of data, and three converging expert opinions —
and zero trained models. At the point of convergence, more framing has zero
marginal value. The next action is not a document, it's
`acoustic/ingest.py`.

---

## 2026-09-04

### Movebank baboon and wildebeest studies: real data, wrong region — dropped

**Question/Issue:** `movebank_baboons/events.csv` (7.1GB, 39M rows) and
`movebank_wildebeest/events.csv` (285K rows) had been blocked behind a
per-study license gate; after the license-md5 retry succeeded and both
files came back as real, well-formed GPS tracking data (correct column
headers, correct species names, no HTML), they were initially treated as
verified additions to the spatial dataset register. A closer geographic
check reversed that.

**Reasoning:**
- Baboon file: full-file streaming min/max scan across all 39M rows gives
  latitude 0.339°N–0.373°N. Tsavo sits at roughly 2–4°S. This is the
  Crofoot/Mpala Research Centre "Collective movement in wild baboons"
  study — real science, but located in Laikipia, ~300km north of Tsavo.
  No baboon study on Movebank's public catalog (2,157 studies checked)
  covers the Tsavo area.
- Wildebeest file: an initial check only looked at latitude (-2.96° to
  -1.11°), which coincidentally overlaps Tsavo's latitude band, and was
  wrongly called "verified" on that basis. Checking longitude too
  (34.81°E–37.71°E, vs. Tsavo's 37.70°E–39.32°E) shows only 2 of 285,027
  points actually fall inside the Tsavo bounding box — this is the
  Stabach et al. "White-bearded wildebeest in Kenya" study, based in the
  Loita Plains/Masai Mara ecosystem, ~250km west of Tsavo.
- Checking only one coordinate axis is not sufficient for a regional
  relevance check — two ecosystems can share a latitude band (or a
  longitude band) while being hundreds of km apart. Both axes need to be
  checked against the actual bounding box.
- A real, in-region alternative exists: Movebank lists a "Tsavo Lion
  Study" (Earthwatch Institute, coordinates -3.79°S/38.87°E, inside the
  Tsavo bbox) — this appears to be the source of the `movebank_tsavo_lions`
  dataset already on disk and verified earlier, which stays.

**Decision:** Drop `movebank_baboons` and `movebank_wildebeest` from the
verified spatial dataset count. Both remain on disk (real data, not
deleted) but are marked out-of-region / not used by the Tsavo spatial
model. No substitute in-region baboon or wildebeest Movebank study was
found; this is an accepted gap rather than a search failure.

**Status:** Corrected on Mission Control dashboard and in
`docs/DATA_SOURCES.md`. Standing lesson: any future "does this dataset
cover Tsavo?" check must verify both latitude AND longitude against the
real bounding box, not just one axis.

---

### IUCN Red List API: what it gives us, and the giraffe taxonomy snag

**Question/Issue:** After manually downloading range-polygon shapefiles for
Tsavo-relevant mammal species via the IUCN Red List website, discovered the
account also offers API v4 access. Two questions: (1) does the API give us
the range polygon geometry directly, avoiding the manual per-species
click-through? (2) Tsavo's giraffes are Masai giraffe — does that resolve to
its own IUCN assessment?

**Reasoning:**
1. Probed `/api/v4/assessment/{id}` for all fields. It returns rich
   attribute data — country-level presence/origin/seasonality (`locations`),
   `habitats`, `threats`, `population_trend`, `conservation_actions`,
   `red_list_category`, criteria, citation, etc. — but `assessment_ranges`
   is a **boolean flag** ("yes a polygon shapefile exists for this
   assessment"), not the geometry itself. IUCN does not expose range-polygon
   downloads through the public API; that's only available via the
   website's per-species "Range data - Polygons (SHP)" button.
2. Queried `Giraffa tippelskirchi` (Masai giraffe as its own species, per
   the newer 4-species giraffe taxonomy some researchers use) — the taxon
   exists in IUCN's backbone but has **zero assessments**. IUCN's official
   Red List assessment (last updated 2018) still treats giraffe as one
   species, `Giraffa camelopardalis` (category: Vulnerable), with
   `Giraffa camelopardalis ssp. tippelskirchi` nested underneath it as a
   subspecies, not a separately assessed species.

**Decision:**
- Use the API to batch-fetch **attribute data only** (habitats, threats,
  population trend, country presence, conservation actions) for all 11
  Tsavo-relevant mammal species in one automated pass — script at
  `data/spatial/iucn/fetch_iucn_attributes.js`, output in
  `data/spatial/iucn/attributes/*.json` + `species_summary.csv`.
- Continue the manual "Range data - Polygons (SHP)" download per species on
  the website for actual spatial geometry — no way to avoid this via API.
- For giraffe, use `Giraffa camelopardalis` (the real, assessed IUCN entry,
  category VU) rather than the unassessed `tippelskirchi` — recorded as
  `"Giraffe (ssp. Masai Giraffe in Tsavo)"` in the summary so the Tsavo
  subspecies context isn't lost even though the assessment scope is the
  full species.

**Status:** Attribute data for all 11 species fetched and verified
(`species_summary.csv`, 11/11 OK). Manual SHP polygon downloads: 10/11 done
and content-verified (magic bytes + DBF species-name check) — Elephant,
Black Rhino, White Rhino, Buffalo, Lion, Giraffe, Plains Zebra, Hippo,
Leopard, Cheetah, filed at `data/spatial/iucn/ranges/`. One caught and
rejected: a "Leopard" search initially returned *Canthigaster leoparda*
(a pufferfish), re-downloaded correctly as *Panthera pardus*. Spotted
Hyena (*Crocuta crocuta*) still outstanding.

---

### Technical plan: first-person walk mode + minimap for the 3D terrain

**Request:** Turn the orbit-camera terrain viewer (built from real elevation/
NDVI/WorldCover/water data, ~13,500 real-placed trees) into something with a
game-style first-person walk mode — move through the terrain at human eye
height and see real trees/rivers up close — plus a picture-in-picture
minimap showing a live top-down view with a position marker, the way games
show one.

**Exact technical approach:**

1. **Rendering engine:** Three.js r128 (already loaded via cdnjs, no new
   dependency). No new libraries needed for any part of this.

2. **First-person camera & input:** hand-written controller, not Three.js's
   official `PointerLockControls` addon — that addon isn't reliably
   available as a standalone non-module script under the CDN allowlist this
   artifact platform enforces (same reason the orbit controls were
   hand-written earlier rather than using `OrbitControls.js`). Built from:
   - Browser's native **Pointer Lock API** (`element.requestPointerLock()`)
     for mouse-look — `mousemove` gives `movementX/movementY` directly,
     converted to yaw/pitch on the camera's Euler rotation, pitch clamped to
     avoid flipping.
   - `keydown`/`keyup` listeners tracking WASD state, combined each
     `requestAnimationFrame` tick into a movement vector transformed by the
     camera's current yaw (so "forward" always means "where you're facing"),
     scaled by frame delta-time so speed doesn't depend on framerate.

3. **Staying on the ground (terrain-following):** reuses the exact
   `heightAt(u,v)` bilinear-interpolation function already written for tree
   placement — samples the real 220×220 elevation grid at the camera's
   current position every frame and sets `camera.position.y = terrainHeight
   + eyeHeight (~1.7m)`. O(1) per frame, exact, no new raycasting geometry
   needed since the same height data already backs the mesh and the trees.

4. **Tree avoidance:** not full physics — a simple radius check against
   nearby tree-trunk positions (all ~13,500 real positions are already
   embedded in the page). To avoid checking all 13,500 every frame, trees
   get bucketed into the same 400×400 placement grid cells used for
   generation; each frame only checks the camera's current cell + 8
   neighbors for a near-instant lookup, blocking movement that would step
   inside a trunk's radius.

5. **Minimap:** a second `THREE.OrthographicCamera` positioned high above
   the whole scene looking straight down, rendering the **same scene
   object** (same terrain, same trees — no duplicate data) into a second
   rectangular region of the canvas via `renderer.setScissorTest(true)` +
   `setViewport()`/`setScissor()` — the standard Three.js multi-viewport
   technique, avoiding a second WebGL context entirely. A small marker mesh
   at the player's real (x,z) position, rotated to match facing direction,
   is placed on a separate Three.js **render layer** so it's visible only to
   the minimap camera, not the first-person view.

6. **Mode toggle:** a HUD button/key swaps between the existing orbit "map
   mode" (live now) and the new walk mode; the minimap stays visible
   whenever walk mode is active.

**What still needs building separately:** animals/people visible while
walking need the agent movement-simulation logic (still an empty stub,
`agents/environment.py`) — trees and rivers show up correctly today with
zero new data since that's already real, placed data; moving entities are a
later addition once that simulation layer exists.

**Status:** Plan confirmed, not yet built — awaiting go-ahead to implement.

---

### Spatial-side gap review: water was genuinely missing

**Question raised:** After the acoustic-side sweep, a matching review of the
spatial side was requested — does the covariate set have real gaps, not just
"looks complete"?

**Finding, verified real:** the spatial layer set (elevation, NDVI, fire,
roads, settlements, population, protected-area boundary, fencing, rainfall,
ENSO, species occurrences) had **no surface-water layer at all** — a real
omission in a dryland ecosystem where water is arguably the single strongest
driver of animal (and by extension poacher) distribution. Confirmed
`JRC/GSW1_4/GlobalSurfaceWater` is a real GEE dataset (30m, occurrence/
seasonality/permanence) and is immediately usable since GEE is already
authenticated for this project.

**Other claims checked and confirmed real:**
- Sentinel-1 SAR (`COPERNICUS/S1_GRD`) — real GEE collection, useful because
  it penetrates cloud cover that blocks optical NDVI during the wet season
- ESA WorldCover (`ESA/WorldCover/v200`) — real, 10m land cover classes
- Slope/ruggedness — not a new dataset at all, just a computation
  (`ee.Terrain.slope()` or a local numpy calc) on the elevation raster
  already downloaded — free, no new download needed
- GBIF/iNaturalist described as "samples" (900/600 records) — accurate;
  those were deliberately partial pulls, not exhaustive
- IUCN Red List range maps — claimed freely downloadable; **not yet verified**,
  IUCN spatial data has historically required a data-request agreement, not
  instant download — checking before relying on this one

**Decision:** Treat water (JRC Global Surface Water) as the one must-fix
gap — genuinely higher priority than anything else outstanding on either
branch. Also pulling: Sentinel-1 SAR, ESA WorldCover, VIIRS nighttime lights,
HydroSHEDS rivers (all real GEE datasets, all free), computing slope/
ruggedness locally from the elevation file already on disk, expanding CHIRPS
to multiple years for real seasonal baselines instead of one partial year,
and pulling full (not sample) GBIF exports for the actual poaching-target
species (elephant, rhino) specifically.

**Status:** In progress.

---

### Macaulay Library: the "unlock" turned out to be the wrong key, and there's no bulk API anyway

**Issue:** Obtained an eBird API key (via ebird.org/api/keygen, same Cornell
login as Macaulay Library) and confirmed it works — but it authenticates the
**eBird species-observation API** (who-saw-what-bird-where records), not
Macaulay's actual audio-recording catalog. Checked whether GBIF's mirror of
the Macaulay Library collection (a real, listed GBIF dataset) carries the
audio: queried it for Kenya and for the Tsavo bounding box specifically with
`mediaType=Sound` — **zero results either way**. Macaulay's own support docs
describe downloading media as a manual "click Download on each specimen
page" process — no documented public bulk API exists.

**Decision:** Deprioritize Macaulay Library entirely rather than pursue
manual one-by-one downloads. Xeno-Canto (9,065 real Kenya recordings, 769
species) already covers essentially the same ground — bird/animal calls —
that Macaulay would add, so the marginal value doesn't justify the manual
effort. The eBird key itself is kept (harmless, already saved) but isn't
being used for anything since GBIF/iNaturalist already cover the same
species-observation data it would provide.

**Status:** Resolved — Macaulay Library marked as a dead end for this
project, not an open task.

---

### Freesound: API key alone doesn't unlock downloads, but previews do

**Issue:** Freesound's simple API key ("token" auth) works fine for search
but returned `401 Unauthorized` on the actual sound-download endpoint —
downloading original files requires full OAuth2 (a real user login-approval
flow), not just an API key.

**Workaround found:** search results include a `previews` field with direct
CDN URLs (`cdn.freesound.org/previews/...`) for HQ/LQ mp3 and ogg versions of
every sound — these need **no auth at all** (confirmed via a plain
unauthenticated request, HTTP 200). Previews are compressed/lower fidelity
than the original upload, but are real, complete, usable audio clips — fine
for training-data purposes, not worth the extra complexity of a full OAuth2
authorization-code flow for this project's needs.

**Decision:** Use preview URLs instead of pursuing OAuth2. Searched across 12
relevant ambience terms (savanna, forest night, wind, rain, crickets, birds,
thunder, campfire, jungle, insects, dry leaves) and downloaded the resulting
301 unique real sounds via their preview URLs.

**Status:** Resolved — Freesound treated as unlocked via this route, no OAuth2
needed.

---

### Rate-limited downloads silently saved as valid-looking files

**Issue:** After the 9,073-file Xeno-Canto parallel download "completed" with
zero 0-byte failures, a spot-check of 8 random files found one that was
actually an HTML page, not audio. A full scan of all 9,065 files found
**631** were HTML error pages saved with an `.mp3`/`.wav` extension — Xeno-
Canto's server returned `429 Too Many Requests` under the 16-way parallel
load, and curl saved that error response body as if it were the file.

**Why the earlier check missed it:** "zero 0-byte files" only catches
completely empty saves — an HTTP error page is a few hundred bytes of real
content, so it passes a size check while being completely wrong. This is the
same class of mistake as the earlier missing-`-L` bug (134-byte redirect
stubs) — **file size or file existing is not the same claim as file being
correct.** The real check has to inspect actual content (here: does it start
with `<html`/`<!`, not real audio magic bytes).

**Fix:** Deleted the 631 bad files, rebuilt a retry list for exactly those
IDs, and re-ran with far gentler settings — parallelism dropped from 16 to 3,
retry delay raised from default to 8s, `--retry-all-errors` added so 429
responses actually trigger a retry instead of being treated as a completed
(if wrong) download.

**Status:** Retry in progress. Lesson banked: **any bulk parallel download
needs a full-content validity scan afterward, not just a size/existence
check** — this is now the standard verification step for every batch pull in
this project, not a one-off fix.

---

### Additional-data sweep: acoustic found real gains, spatial mostly already covered

**Question raised:** After the initial acoustic-side "what else is out there" search
turned up real new datasets (Kaggle firearms/gunshot sets, Vietnam cross-region
gunshot data, a Swahili audio substitute), was the same sweep done for the
spatial side, or does spatial just look "done" without having actually been
checked as thoroughly?

**Search performed:** Kaggle + web search across Kenya wildlife, poaching,
national park boundary, land cover, and wildlife-GPS-tracking terms; also
re-checked whether Movebank's separate Data Repository portal offers
unauthenticated access distinct from the main Movebank API (it doesn't — also
returns 401).

**Findings:**
| Source | What it actually is | Verdict |
|---|---|---|
| **DSAIL_Porini** (Kaggle) | Real — annotated camera-trap photographs from a Kenyan conservancy | **Genuine future-extension candidate**, not usable today — it's image data, and the spatial branch is deliberately tabular (zonal-statistics + XGBoost), not a CNN (see the earlier "images vs. numbers" entry). Adopting it means adding a whole new image-classification module — an architecture decision, not a quick download. Parked, not pursued. |
| "Poaching and animal detection dataset" (Kaggle) | Misleading title — a generic multi-species animal-photo classifier that includes **Bear** as a class | Not Africa-specific or poaching-specific despite the name. Rejected. |
| Movebank Data Repository (`datarepository.movebank.org`) | A second, separate Movebank portal | Also account-gated (HTTP 401) — same wall as the main Movebank API. Confirms the earlier "Movebank needs an account" finding rather than offering a bypass. |

**Decision:** No spatial-side action taken from this sweep — every CORE spatial
source was already covered before this search (WorldPop, WDPA, OSM, GBIF,
iNaturalist, CHIRPS, ONI, LandDX, GEE). The acoustic/spatial asymmetry in "how
much new stuff turned up" is real and expected: acoustic had more scattered
independent datasets across platforms to begin with, spatial's CORE list was
already closer to exhaustive.

**Status:** Resolved — spatial side confirmed thoroughly searched, not just
assumed complete. DSAIL_Porini logged here so it isn't re-discovered and
re-evaluated from scratch later if an image/CV module ever gets considered.

---

### The GEE bounding box was clipping real Tsavo territory

**Question raised:** Does the GEE bounding box (`37.5–39.5°E, -4.0–-2.0°S`, used
since early in this session for GBIF/iNaturalist/GEE queries alike) actually
cover the entire Tsavo region?

**Check performed:** Rather than assume, extracted the real Tsavo East +
Tsavo West + Tsavo Road and Railways Reserve polygons from the WDPA data
already downloaded (`data/spatial/wdpa/`) and compared bounds directly.

**Finding:** No — the assumed box was wrong. Real combined bounds:
`37.758–39.270°E, -4.140 to -1.990°S`. The box's southern edge (-4.0) fell
**15.5km short** of the true southern extent of Tsavo East, and the northern
edge (-2.0) clipped a negligible ~1km sliver. The east/west edges were fine.

**Decision:** Corrected to `37.70–39.32°E, -4.20 to -1.94°S` (the real bounds
plus a small safety buffer). Already-running GEE exports (NDVI, fire) were
cancelled and restarted with the corrected box; elevation was also redone
(and upgraded from 90m to full 30m native resolution in the same pass, since
a rerun was already needed). **Not yet fixed retroactively:** the earlier GBIF
(900 records) and iNaturalist (600 records) pulls used the old, slightly
clipped box — those samples may be under-representing the southern strip of
Tsavo East. Low priority to redo since both were partial samples already
(900 of ~518k, 600 of ~48k), not exhaustive pulls.

**Independent cross-check (not just trusting the one WDPA file):** compared
against Tsavo's published coordinates/areas (Wikipedia, sourced from KWS) —
Tsavo East center 2.779°S/38.772°E (13,747 km² published vs. 13,381 km² as
measured from the WDPA polygon), Tsavo West center 3.383°S/38.000°E
(9,065 km² published vs. 7,024 km² measured). The area figures differ by a
normal margin for different measurement methodologies, not a sign of a wrong
boundary. Converting the published center-points + areas into a rough
expected extent, the corrected box (`37.70–39.32°E, -4.20 to -1.94°S`)
comfortably contains it — confirmed sufficient from a second, independent
source, not just the WDPA shapefile alone.

**Status:** Resolved for GEE layers — elevation, NDVI, and fire all
cancelled and re-exporting with the corrected, independently-verified bounds
(elevation upgraded from 90m to full 30m native resolution in the same pass).
Open: decide whether the GBIF/iNaturalist samples are worth re-pulling with
the corrected box before Phase 3 — both were partial samples already (900 of
~518k, 600 of ~48k), so the southern-strip gap only affects how representative
that sample is, not a claim of completeness that was already made.

---

### Zonal averaging vs. within-zone variation (the "one color per square" concern)

**Question raised:** The spatial grid divides Tsavo into ~500m zones and reduces
each satellite layer to one averaged number per zone (e.g. "average NDVI"). Isn't
that bad — won't a zone that's half steep hillside and half flat riverbank get
smeared into one misleading "medium" number that describes neither half well?

**Reasoning:** Yes — this is a real, named problem in spatial statistics (the
*Modifiable Areal Unit Problem*, MAUP): the zone size you pick changes the
answer, and no zone size eliminates the effect, only trades it off. Smaller
zones preserve more real variation but mean sparser data per zone and far more
compute; bigger zones average more away. The raw satellite numbers themselves
are precise (SRTM elevation ≈ ±16m accuracy, Sentinel-2 reflectance is a direct
sensor reading) — the *averaging step*, not the underlying data, is where
detail gets lost.

**Decision / mitigation:**
1. Don't only store the per-zone **mean** — also compute the **standard
   deviation / range** of each covariate within the zone, so "this zone is
   uniformly flat" and "this zone has wildly mixed terrain" are distinguishable
   signals the model can use, not collapsed into the same number.
2. State the MAUP tradeoff explicitly as a **documented limitation** in the
   eventual thesis write-up, not something papered over — this is the honest,
   defensible framing, consistent with the project's whole "honesty over
   performance" thesis (see [`NOVELTY.md`](NOVELTY.md)).
3. `grid_resolution_m` in `config.yaml` stays flagged as a `RESEARCH CHOICE` —
   a deliberate, revisitable parameter, not a hardcoded assumption.

**Status:** Open — zone size (currently 500m) not yet finalized; revisit before
Phase 3 (`spatial/extract.py`) is actually implemented.

---

### Spatial model architecture: tabular (XGBoost), not a CNN

**Question raised:** The GEE layers we're pulling (elevation, NDVI, fire) are
*images*. Does the spatial model use a CNN on those images? Or does it need
plain numbers?

**Reasoning:** A CNN operating on raw satellite pixels would need thousands of
labelled example images to learn from, and is built for tasks like "is there an
elephant in this photo" — not "given a handful of descriptive numbers about a
patch of land, estimate its risk." The project's spatial branch was always
designed around **zonal statistics**, not pixel-level deep learning: divide
Tsavo into a grid, reduce each raster layer to one summary number per zone
(mean, and now also spread — see MAUP entry above), and train a tree-based
model (XGBoost) on the resulting table of per-zone numbers. `ConvLSTM` appears
in the docs only as an optional *comparison* model, never the default.

**Decision:** Confirmed — no CNN. The pipeline is:
`GeoTIFF images → zonal-statistics reduction (per-zone numbers) → XGBoost`.
This is exactly what `spatial/extract.py` (covariate extraction) and
`spatial/train.py` (XGBoost) are scaffolded to do — the extraction logic
itself just hasn't been implemented yet (still a stub).

**Status:** Confirmed design — no further discussion needed unless the
ConvLSTM comparison (Phase 3+, optional) gets picked up later.

---

### The color/legend on the elevation preview isn't the data

**Question raised:** When shown the rendered Tsavo elevation image (a colored
terrain map with a legend), the question was whether the model reads colors
off the image via that legend, and how precise that would be.

**Reasoning:** The color image was a human-readable visualization I generated
*after* downloading the real file — every pixel in the actual `.tif` file is
already a raw number (e.g. `347.2` meters). The colored picture-with-legend
exists only so a person can look at it; the model (and the extraction code)
never touches colors or a legend — it reads the real numbers directly from the
file.

**Decision:** No color→number translation ever happens in the pipeline; no
accuracy is lost at that step. Documented here mainly because it's a
reasonable and common point of confusion when GIS data gets visualized.

**Status:** Resolved — conceptual clarification only, no code implication.

---

### Google Earth Engine: the 50MB direct-download limit

**Issue:** Pulling NDVI at native 10m resolution for the full Tsavo bounding
box computed to ~275MB and was rejected outright by Earth Engine's
`getDownloadURL` method, which caps at 50MB per request.

**Reasoning:** This is a hard server-side limit on that specific *synchronous*
download method, not a resource/cost choice. Two ways around it:
1. **Lower resolution** (bigger pixels → smaller file) — fits under 50MB,
   returns in seconds, directly to disk. Used for the elevation layer (90m).
2. **Async batch export** (`ee.batch.Export.image.toDrive`) — no size limit,
   but runs as a background job on Google's servers (minutes, not seconds) and
   lands in the user's Google Drive rather than straight to this machine,
   requiring a follow-up fetch step.

**Decision:** User chose full native resolution (option 2) for NDVI (10m,
Sentinel-2) and fire (~1km native, MODIS) once the tradeoff was explained.
Elevation stays at the coarser 90m direct-download version already obtained
and verified.

**Status:** In progress — exports not yet triggered as of this log entry
(paused for this documentation request first).

---

### Google Earth Engine authentication

**Issue:** `earthengine authenticate` reported credentials already existed on
this machine (from a prior, unrelated project), but `ee.Initialize()` still
failed with "no project found" — GEE now requires a linked Google Cloud
Project ID, not just a bare authenticated Google account.

**Resolution:** User located their existing project (`climate-data-kenya`) via
`code.earthengine.google.com`, visible in the top-right project switcher.
`ee.Initialize(project='climate-data-kenya')` succeeded; verified with a real
query against `USGS/SRTMGL1_003`.

**Status:** Resolved — GEE is live and authenticated for this project going
forward.

---

## 2026-09-03 — 2026-09-04 (data acquisition session)

### OneDrive sync was silently corrupting large downloads

**Issue:** ESC-50 and the Kenya OSM extract both failed mid-transfer
(`curl` exit 56) or completed at the wrong byte count multiple times, with no
consistent pattern pointing to a bad URL or server-side problem.

**Reasoning:** This entire project directory lives inside a folder actively
synced by OneDrive. OneDrive can lock or partially read a file while it's
still being written by another process, which is consistent with large
in-progress downloads getting corrupted partway through.

**Test & decision:** Downloaded the same file to a location *outside* the
OneDrive-synced folder (`%LOCALAPPDATA%\Temp\acumen_dl\`) — it completed
correctly on the first try. Fix adopted: for any large (~100MB+) download,
fetch it outside the synced folder first, verify integrity, then move the
verified file into `data/`.

**Status:** Resolved and confirmed working (used successfully for the ESC-50
retry).

### A real bug: missing `-L` flag corrupted 7,787 files

**Issue:** A parallel batch download of all 7,787 individual Katsis gunshot
files "succeeded" (curl reported no errors) but every file was exactly 134
bytes.

**Root cause:** The Mendeley file URLs return an HTTP redirect to the actual
S3-hosted file. The parallel `curl -K` batch command omitted `--location`
(`-L`), so every file saved was the *redirect response body*
("Found. Redirecting to...") rather than the actual audio.

**Fix:** Re-ran the same batch with `-L` added; all 7,787 files re-downloaded
correctly (verified via WAV file-header magic bytes on every file, not just a
sample).

**Status:** Resolved. Lesson: always spot-check *content*, not just that a
download "succeeded" — file existing and file being correct are different
claims (this also came up separately when a dashboard progress-bar mislabel
made completed downloads look ambiguous — fixed by adding explicit
`100% — complete` / `locked — 0%` text labels rather than relying on bar
length alone).

### Access requirements that changed or were mis-recorded vs. the original research

Several sources assumed accessible in the original knowledge-capture document
turned out, on actually testing them, to need something more:

| Source | Originally assumed | Actually confirmed |
|---|---|---|
| Xeno-Canto | Public API, no key | Now requires a registered account + API key (v3 API change) |
| Movebank | Public studies need no login | Tested `direct-read` API directly → HTTP 401; genuinely needs an account now |
| Mozilla Common Voice (Swahili) | "license terms unchecked" | Tested the dataset API directly → `{"message":"no user"}`; needs a logged-in session |
| LandDX | "Elephant GPS movement tracks" | Is actually land-use/fencing/boma infrastructure data (polygons, lines, points), hosted on ArcGIS Online by the Mara Elephant Project — different content than described, but genuinely public and downloadable via a no-login REST endpoint once located |

**Decision:** Don't trust a source's originally-assumed access level — test the
actual endpoint before recording it as open or locked. LandDX in particular
was almost left in permanent "review" limbo before actually querying the
ArcGIS Online sharing API (`arcgis.com/sharing/rest/search`) turned up a real
public download link.

**Status:** All four resolved (three confirmed locked, one confirmed public
and downloaded — 111MB, verified valid).

### Acoustic backbone: fine-tune both YAMNet *and* BirdNET

**Question raised:** An external advisor's build plan listed BirdNET as
"pre-trained" only (not fine-tuned), while the original knowledge-capture doc
said both backbones get fine-tuned.

**Decision:** Went with the source-of-truth doc — both backbones fine-tuned —
since the R3 ablation (comparing YAMNet-only vs BirdNET-only vs both) is only
a fair comparison if both are trained the same way.

**Status:** Decided; not yet implemented (Phase 2 acoustic training is still
a stub).

---

## 2026-09-14 — Three-tier architecture, simulation promoted to core, tool stack locked

### 1. The architecture is tiered A / B / C, and the tiering is the epistemic argument

**Decision:** Split the system architecture into three tiers rather than one.
**Tier A** (thesis, buildable now, zero external dependencies), **Tier B**
(unlocks on partner incident/patrol/audio data), **Tier C** (full field
deployment). Full spec in [`ARCHITECTURE_TIERS.md`](ARCHITECTURE_TIERS.md).

**Why:** A thesis that blurs "proven", "designed" and "aspirational" invites
an examiner to doubt all three. Drawing the lines first, and stating which
claims survive under which data conditions, turns "we could not get poaching
data" from an apology into a methodological position.

**Key property:** nothing is rebuilt between tiers. The decision core
(fusion, calibration, abstention, cost, decay, counterfactual) is written once
in Tier A and is identical in C; only its inputs and deployment location
change. The inheritance table in `ARCHITECTURE_TIERS.md` is the contract.

### 2. Phase 9 reclassified: the simulation is CORE, not optional

**Decision:** `ROADMAP.md` Phase 9 split into **9a — Simulation environment
(CORE)** and **9b — RL adversary (optional)**. Objectives O8-O15 moved from
`9 (optional)` to `9a (core)`.

**Why:** Eight of the fifteen objectives (O8-O15) live in the simulation,
carrying all four M-contributions and all four F-findings. Labelling Phase 9
wholly "optional" made over half the thesis optional, which was never the
intent.

**Reframing:** the hyperrealistic simulation is **not a component of Tier A —
it is the environment in which Tier A exists.** A virtual Tsavo driven by real
covariates, populated by real composed audio, exercised by movement-realistic
agents, inside which the complete alert pipeline runs end to end. An earlier
architecture draft filed it as "A6, one module among eight"; that was wrong
and is corrected.

**The through-line:** the simulation changes job three times and never
disappears — the world (A), then a fitted digital twin (B), then the
pre-production testbed where new calibrators and thresholds are shadow-tested
before touching live hardware (C). Building it properly in Tier A is not a
stopgap for missing data; it is infrastructure the mature system keeps using.

### 3. Simulation validation: all four means are now architectural components

**Gap found and closed.** `NOVELTY.md` specifies four non-data-grounded
validation means; the first architecture draft implemented only sensitivity
analysis. Now explicit as layer **L4b**:

1. **Face validity** — exportable scenario playback for expert review (this is
   why the renderer S9 is a validation component, not decoration)
2. **Macro-pattern plausibility** — *automated* checks that simulated incidents
   cluster near water/roads, peak in dry season, avoid ranger posts
3. **Sensitivity (F4)** — SALib Sobol/Morris
4. **Internal consistency** — statistical property tests **in CI**: von Mises
   turning angles, SSF selection ratios, Boids invariants

### 4. Simulation build: headless engine, separate renderer

**Decision:** the simulation engine (S1-S8) never knows the renderer (S9)
exists. Engine runs headless writing rows to DuckDB; renderer reads one stored
run and replays it.

**Why:** the failure mode that kills theses is building a real-time animated
simulator, discovering it runs at 30 ticks/sec when 10 million ticks are
needed, and having graphics that cannot be turned off. Every scientific ABM
separates these. Renderer is budgeted in days, not months, and built **last** —
after L4b validation, so what is shown is known-correct.

**Non-obvious build-order instruction:** fit the movement parameters *before*
implementing movement. Run HMM state segmentation on the real Movebank lion
GPS first, extract step-length and turn-angle distributions, *then* write
CRW/SSF/Boids against those numbers. Building movement first means inventing
parameters that later have to be defended.

### 5. Tier A needs a database — DuckDB, not PostgreSQL

**Correction.** An earlier draft said Tier A needed no database. Wrong, and
the simulation is exactly why: an ABM over ~22,000 cells x hundreds of agents
x thousands of ticks x many runs produces millions of rows that need to be
*queried*, not dumped to CSV.

**DuckDB** for Tier A — embedded, columnar, serverless, reads Parquet
natively, spatial extension, zero ops. **PostgreSQL + PostGIS** becomes
correct at Tier B, where row-level security and audit trails become
contractual obligations under a data-sharing agreement — not before.

### 6. Model inventory expanded beyond XGBoost

**Why:** XGBoost is correct for static tabular per-cell covariates
(Grinsztajn et al. 2022, already cited), but one model per task is an
assertion where an MSc expects a benchmarked set.

Added to the plan:
- **MaxEnt** (`elapid`) — the presence-only standard in species-distribution
  modelling. Its absence is the single most likely methodological question
  from an ecology-side examiner.
- **LightGBM**, RandomForest, Logistic Regression — spatial comparison set
- **HMM** (`hmmlearn`) and **LSTM/Transformer** on the **real** 3,619 Movebank
  lion GPS fixes — currently unused real data
- Acoustic baselines the dual-backbone must beat: MFCC+SVM, MFCC+RandomForest,
  small CNN from scratch

**Guardrail recorded — the temporal-model circularity trap:** training an LSTM
on *simulated incident sequences* teaches it the generator's dynamics, not the
world's. Sequence models are legitimate only where the sequences are **real**
(Movebank GPS, acoustic waveforms). The thesis must be explicit about which
side of that line each model sits on.

### 7. The base-rate argument belongs in Chapter 1

**Finding, not decision.** Gunshot *training* data is abundant (~18,700 real
recordings); rarity does not affect training at all. It bites at deployment:
at roughly 2-in-a-million base rate, a 99%-accurate classifier yields ~0.02%
precision — 99.98% of alerts false.

**Why this matters:** it is the strongest available justification for the
whole thesis. Every design choice answers that number — the VAD gate collapses
the denominator ~100x, the spatial branch is a prior, abstention prevents the
false-positive flood consuming rangers, and calibration is the only thing that
makes a threshold rational. Rarity is not a problem *for* the thesis; it is
the reason the thesis is necessary.

**Evaluation consequence:** never report ROC-AUC under this imbalance. Report
PR-AUC, precision at fixed recall, and **false alarms per sensor per day**.

### 8. Sculley's nine components mapped to Tier A

Tier A addresses all nine components of Sculley et al. (2015) *Hidden
Technical Debt in Machine Learning Systems*, **seven fully and two at reduced
scale** (machine resource management, serving infrastructure) appropriate to a
single-node research system. Note component 9, monitoring: normally the one a
student cannot demonstrate without a live deployment — **the simulation
supplies the stream to monitor.** Citation added for Chapter 2.

### 9. `notebooks/resarch.md` contains no ACUMEN material

**Finding.** The 3,906-line research file pasted in this session contains
**zero** mentions of ACUMEN, Tsavo, poaching or acoustics. It is concatenated
transcripts from a separate credit-scoring/SACCO project, a production
fraud-detection architecture walkthrough, and an AI-agency career roadmap.

**Value extracted:** the fraud architecture is structurally near-identical to
ACUMEN's alert pipeline (risk aggregation = fusion spine; decision engine =
dual-threshold abstention; case management = ranger dispatch; feedback loop =
Phase 10 revival). That correspondence is worth citing in Chapter 2 as
industrial precedent for the operational design, rather than presenting the
pipeline shape as novel. Two risks it flagged that ACUMEN must address:
**train/serve skew** (solved here with feature-parity tests, not a feature
store) and **drift monitoring** (specialised here to calibration drift).

**Status:** file left untracked in `notebooks/`. Not project material; do not
commit without deciding it belongs.

---

## How to use this file going forward

Add a new entry (top of the relevant date section, or a new date section)
whenever:
- A methodological question gets raised and actually reasoned through (not
  just answered in passing)
- A limitation is knowingly accepted rather than fixed (record *why*)
- A tool/library/API behaves differently than assumed and the assumption gets
  corrected
- A real bug's root cause reveals something worth remembering (not just "fixed
  a typo")

Skip logging: routine progress updates (those belong in the dashboard's
activity log), pure UI/styling iteration, anything already fully captured in
`ARCHITECTURE.md` / `ROADMAP.md` / `DATA_SOURCES.md` / `NOVELTY.md`.
