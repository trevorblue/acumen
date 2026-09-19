# ACUMEN — Findings & Novelty Convergence Report

> **What this document is.** A complete record of a multi-advisor debate about what
> ACUMEN's actual findings and novelty are, how the disagreement arose, how it resolved,
> what is now settled, and what remains open. Written so the reasoning survives, not just
> the conclusions.
>
> **Participants:** Trevor (project owner), Advisor A, Advisor B, Advisor C.
> Three independent analyses converged on the same rule from different starting points.

---

## Table of Contents

1. [The Question That Started It](#1-the-question)
2. [The Core Rule (the thing everyone converged on)](#2-the-core-rule)
3. [The Disagreement — What Actually Happened](#3-the-disagreement)
4. [The Resolution, Point by Point](#4-the-resolution)
5. [SETTLED — What All Three Agree On](#5-settled)
6. [The Final Findings List (locked)](#6-final-findings)
7. [What Was Cut, and Why](#7-what-was-cut)
8. [NOT SETTLED — Genuine Open Items](#8-not-settled)
9. [The Methodology Contributions](#9-methodology)
10. [Thesis / Publication / PhD Assessment](#10-assessment)
11. [The Meta-Finding About This Process Itself](#11-meta)
12. [What Happens Next](#12-next)

---

<a id="1-the-question"></a>
## 1. The Question That Started It

Trevor asked, in substance:

> "Given how much of this project is simulated — what are we actually doing? What's on
> stage? And is the agent/simulation layer capable of producing findings and novelty, or
> is it only the calibration/counterfactual/lead-time method pieces that count?"

This is the question that forced the whole debate. It matters because ACUMEN's spatial
half runs on **simulated incident labels** (real poaching coordinates are withheld), and
the agent/ecosystem layer is **entirely simulated**. If simulation produces nothing
claimable, a large part of the project is decoration.

### 1.1 The underlying anxiety

The honest subtext: *"Have I built an elaborate thing that can't claim anything?"*

That anxiety was legitimate. The original ACUMEN failed for exactly that reason — it made
impressive-sounding claims it could not validate. The fear of repeating that failure is
what drove the question.

---

<a id="2-the-core-rule"></a>
## 2. The Core Rule (the thing everyone converged on)

All three advisors, independently, arrived at the same principle:

> ### **A simulation finding is real when it measures HOW YOUR METHOD BEHAVES.**
> ### **It is not a finding when it claims HOW THE WORLD IS.**

### 2.1 Why this rule is correct

A scientific finding does not require real-world ground truth. It requires a
**measurable, defensible claim about something.** In a simulation you control the
conditions, therefore you can measure your method's response to those conditions with
complete precision. That measurement is real.

What you cannot do is claim the simulated *world* resembles the real world, because you
have no reality to compare against.

### 2.2 The rule illustrated

| Statement | Finding? | Why |
|---|---|---|
| "Elephants in Tsavo behave like this" | **NO** | Unverifiable — no real data |
| "When alarm propagation is enabled in our simulation, median lead time increases by X minutes" | **YES** | You control the toggle; the difference is measured |
| "Our agents are realistic" | **NO** | No way to measure closeness to reality |
| "Calibration remains stable across all tested parameter ranges" | **YES** | Directly measured property of the method |
| "This is the lead time rangers would really see" | **NO** | Claims reality |
| "Under these assumptions, lead time is most sensitive to reaction distance" | **YES** | A measured sensitivity of the method |

### 2.3 The compact version

> **Point the agents at stress-testing your method → they generate findings.**
> **Point them at "being realistic" → they generate unverifiable claims.**

---

<a id="3-the-disagreement"></a>
## 3. The Disagreement — What Actually Happened

This section exists because the debate looked, from the outside, like advisors
contradicting each other and possibly pandering. It was neither. Here is the actual
sequence.

### 3.1 The sequence of positions

| Stage | Who | Position |
|---|---|---|
| 1 | **Advisor C** (initial) | "Simulation is a demo, not a finding." Applied the rule ONLY to stress-tests (adaptive adversary, multi-threat load, degradation) |
| 2 | **Advisor A** | Applied the same rule far more broadly — alarm propagation toggle, terrain effects, species performance, sensitivity analysis all pass it |
| 3 | **Advisor B** (initial) | Endorsed Advisor C's narrower framing, added "graceful degradation" as an extra finding |
| 4 | **Advisor C** (corrected) | Conceded: right principle, wrong scope. Advisor A's broader application is correct |
| 5 | **Advisor B** (corrected) | After reading Advisor A, also conceded the broader scope, and independently flagged the species-performance circularity |
| 6 | **All three** | Converged |

### 3.2 The nature of the error

Advisor C's error was **scope, not principle.**

- The principle stated ("measures method, not reality") was correct from the start.
- The application was too narrow — it counted only adversarial stress-tests, and wrongly
  filed alarm propagation and sensitivity analysis as "feasibility only."
- Advisor A applied the *same* principle correctly across more cases.

This is why it is a correction, not a reversal. The rule never changed; the boundary
around it moved outward to where it should always have been.

### 3.3 Was it pandering?

Trevor's challenge — *"seems you are just pandering"* — was fair to raise, because
flip-flopping and agreement-chasing look identical from the outside.

**The test that distinguishes them:** a genuine correction *names what specifically was
wrong and why*. Pandering agrees without specifying. All three advisors, in their
corrections, named the exact items they had misclassified and the reason. That is
correction.

### 3.4 The two specific things Advisor C got wrong

**(a) Alarm propagation dismissed as feasibility-only.**
Wrong because you *control the toggle*. Running the simulation with propagation on and
off, and measuring the difference in lead time, is a controlled experiment on your own
method. The claim isn't "elephants propagate alarms" (unverifiable) — it's "when this
mechanism is active, our detection behaves differently by this measured amount."

**(b) Sensitivity analysis treated as damage control.**
Wrong framing. Advisor C presented it as "how we defend ourselves against lacking ground
truth." Advisor A correctly reframed it as a **result**: it tells you which assumptions
the conclusions depend on, where the method is fragile versus robust, and where real
data-collection effort should be focused. That is a finding, and a useful one.

---

<a id="4-the-resolution"></a>
## 4. The Resolution, Point by Point

| Item | Advisor A | Advisor B | Advisor C | RESOLVED |
|---|---|---|---|---|
| Alarm propagation toggle | Finding | Feasibility only | Feasibility → **corrected to Finding** | **FINDING** — you control the toggle |
| Sensitivity analysis | Finding | Not addressed | Defensive → **corrected to Finding** | **FINDING** — tells you where the model is fragile |
| Terrain effects | Finding | Not emphasised | Missed → conceded | **FINDING** (secondary priority) |
| Species-specific performance | Finding | Not included | Weak/circular | **CUT or narrowly reframed** |
| Multi-poacher load | Finding | Finding | Finding | **FINDING** — unanimous |
| Sensor placement | Finding | Finding | Finding | **FINDING** — unanimous |
| Graceful degradation | Not raised | Finding (their addition) | Agreed | **FINDING** (optional, folds into robustness) |
| Animal realism | Not a finding | Not a finding | Not a finding | **NOT A FINDING** — unanimous |
| Total volume | ~10 items | ~9 items | Too many | **CAP AT 7** |

---

<a id="5-settled"></a>
## 5. SETTLED — What All Three Agree On

Treat these as closed. Do not relitigate.

### 5.1 The six settled principles

1. **The simulation is a testbed for measuring honesty, not a claim about reality.**
   Its purpose is that *you know the truth because you made it*, so you can check whether
   your method behaves honestly. This sentence should appear in the thesis introduction
   and the paper's methods section.

2. **Real-data findings are the core.** Calibrated/abstaining fusion, cross-region
   transfer, and counterfactuals form the spine because they run on real acoustic data.

3. **Stress-tests are genuine findings.** Adversary, multi-threat load, degradation — all
   measure method behaviour under controlled pressure.

4. **Animal realism is never a finding.** Claims about how real elephants behave cannot be
   verified and must never be made.

5. **RL buys exactly one thing:** the adaptive-adversary claim ("honesty survives an
   opponent that actively learns to break it" is stronger than "honesty survives my
   scripted rules"). It is optional, Phase 9, and only worth the weeks if that specific
   claim matters.

6. **Nothing is real until there are results.** A plan is not a thesis.

### 5.2 The honest-phrasing rules (use verbatim)

**Always say:**
- "Under our simulated scenarios…"
- "Assuming plausible ranges of animal reaction distances…"
- "In a Tsavo-like environment with these covariate-weighted distributions…"
- "This demonstrates feasibility and provides hypotheses for field testing."
- "This shows how our method behaves under these assumptions."

**Never say:**
- "This proves the system works in real Tsavo."
- "This is the real lead time rangers would see."
- "This is how elephants actually behave."

---

<a id="6-final-findings"></a>
## 6. The Final Findings List (LOCKED — seven items)

### 6.1 Tier 1 — Real-data findings (the core)

| # | Finding | Data | Contribution type |
|---|---|---|---|
| 1 | **Calibrated + abstaining fusion produces honest confidence** — when it says 80%, it is right 80% of the time; when evidence is thin, it abstains rather than guessing | Real acoustic | Methodological |
| 2 | **Cross-region transfer degradation is measurable** — a Belize-trained gunshot detector degrades in quantifiable ways on Vietnam data, and augmentation recovers some of it | Real (Belize ↔ Vietnam) | Empirical |
| 3 | **Alerts can explain themselves** — counterfactual "what would have to change" explanations for acoustic alerts | Real acoustic (spatial side illustrative) | Interpretability |

> **Note on Finding 2 — ⚠ REVISED 2026-09-19, and the revision is severe.**
>
> This was written when the Vietnam gunshot dataset was believed to hold
> **6,801 files**. It holds 4,365, **of which only 87 are usable** — the rest
> is Katsis/Belize audio duplicated into the archive (F-13). Testing
> Belize→Vietnam transfer on Belize audio measures nothing.
>
> **Finding 2 therefore rests on n = 87, not n = 6,801.** That is a 78×
> reduction in the evidence base for what this section calls "the cleanest
> standalone publishable unit".
>
> **What survives.** The finding is still real and still worth reporting: 87
> genuinely Vietnamese gunshots, held out as `test_crossdomain` (D-24), with
> bootstrap confidence intervals (`ci_resamples: 2000`) rather than a point
> estimate. Cross-region degradation *is* measurable on 87 clips.
>
> **What does not survive** is the claim to be the cleanest publishable unit.
> At n=87 the confidence interval will be wide, and **the interval must be
> quoted every time the finding is stated** — never the point estimate alone.
> Demote this from headline to supporting, or state n=87 in the same sentence
> as the claim. An examiner who finds the 87 unaided will treat every other
> number in the thesis as unverified.
>
> No further Vietnamese data can be recovered; this is a hard limit, not a
> processing gap.

### 6.2 Tier 2 — Simulation findings (honestly framed)

| # | Finding | What the agent layer provides | Contribution type |
|---|---|---|---|
| 4 | **Alarm propagation changes lead time by a measured amount** (propagation on vs off) | A controllable toggle — the difference is the measurement | Empirical (simulated) |
| 5 | **Sensor density and placement shape the lead-time curve** — e.g. doubling sensors moves median lead time from A to B; gains diminish past N sensors | Configurable sensor layouts | Practical design insight |
| 6 | **Multi-poacher load raises abstention, not false alarms** — under ambiguity the system declines rather than guesses | Multiple simultaneous threats | Robustness |
| 7 | **Sensitivity: which assumptions dominate** — lead time is most sensitive to reaction distance and poacher stealth; calibration is stable across all tested ranges | Systematic parameter sweeps | Methodological robustness |

### 6.3 Why exactly seven

- Fewer than 3 real-data findings and the thesis rests too heavily on simulation.
- More than ~7 total and an MSc becomes unfinishable, especially with 4 simulation
  chapters queued before the classifier is trained.
- All three advisors independently flagged volume as the risk. Seven is the agreed cap.

### 6.4 Optional eighth (if time permits)

**Graceful degradation** — sensor dropout, added noise, or a missing modality causes
confidence to fall smoothly rather than collapse. Advisor B's addition. Folds naturally
into the robustness chapter with Finding 6.

---

<a id="7-what-was-cut"></a>
## 7. What Was Cut, and Why

| Cut item | Reason |
|---|---|
| **"Our agents behave like real animals"** | Unverifiable. No ground truth to measure closeness against |
| **"This is how elephants actually respond to gunshots"** | Claims reality. Would be refuted instantly |
| **"This is the real lead time rangers would see"** | Claims reality. The number is arithmetic on your own assumptions |
| **Species-specific alert performance** | **Partly circular.** If the cost table is explicitly designed to prioritise rhino zones, then "rhino zones get earlier alerts" is largely a restatement of what you told it to do |
| **The three-layer architecture as novelty** | Recombination of existing components. Settled earlier in the project and unchanged |
| **"Novel because it's Kenyan"** | Geography is not novelty. Kenya is among the most covered regions for this work |

### 7.1 If you keep species-specific performance anyway

Frame it narrowly as a **verification**, not a discovery:

> "We verify that cost-aware alerting produces species-differentiated performance
> consistent with the specified cost table."

**Not:** "We discover that rhino zones are more vulnerable." (You assumed that.)

---

<a id="8-not-settled"></a>
## 8. NOT SETTLED — Genuine Open Items

These were discussed but not resolved. They require Trevor's decision or external input.

### 8.1 Open — requires a decision

| Item | Status | What it depends on |
|---|---|---|
| **Whether to build RL at all** | Undecided | Time remaining after the spine + real-data findings are done. Only buys Finding 5's adaptive-adversary variant |
| **Whether to include terrain-effects as a formal finding** | Leaning yes, low priority | Whether the simulation gets built far enough to run terrain comparisons |
| **Whether species-specific performance is included** | Leaning cut | If included, must use the narrow verification framing |
| **Which methodology contributions to formally claim** | Undecided | Depends on novelty verification searches clearing |

### 8.2 Open — requires external input (data or literature)

| Item | Status | Blocker |
|---|---|---|
| **Novelty verification for all claims** | NOT DONE | Must run Scholar / Semantic Scholar / Elicit / Consensus / Connected Papers searches, then confirm with Dr. Omondi |
| **Whether any finding upgrades from "simulated" to "validated"** | Blocked | Requires real georeferenced KWS/Gitahi incident data |
| **Attenuation model validation** | Blocked | No distance-labelled gunshot recordings found; attenuation stays an assumption |
| **Alarm-call-specific audio** | Partially open | Xeno-Canto `type` filter may solve it; elephant vocalisations still being sourced |

### 8.3 Open — acknowledged as permanently unresolvable without data

| Item | Why it cannot be resolved |
|---|---|
| **"How close are the agents to reality?"** | Measuring closeness to reality requires reality. No formula, statistic, or quantum method can create that information from nothing. This is a fundamental limit, not a design failure |
| **Real-world lead-time numbers** | Requires real incident timestamps |
| **Whether the spatial risk model predicts real poaching** | Requires real incident locations |

> This third category was the subject of a separate deep investigation, including a
> literature search on validation methods and an explicit check of whether quantum
> approaches could help. Conclusion: they cannot. Quantum offers no demonstrated advantage
> on classical data, and dequantization results show classical methods match claimed
> quantum speedups when given equivalent data access. Quantum does not address the actual
> bottleneck, which is absence of ground truth.

---

<a id="9-methodology"></a>
## 9. The Methodology Contributions

Distinct from findings. These are contributions in *how* the work is done. All three
advisors converged on treating these as real but modest — claim them, but do not lead
with them.

| # | Contribution | Why it counts | Claim strength |
|---|---|---|---|
| M1 | **Covariate-weighted scenario generation** — scenarios drawn from distributions weighted by real landscape covariates (water, roads, cover, species occurrence) rather than uniform randomness | Most conservation ABMs use hand-crafted scenarios or uniform placement | Moderate |
| M2 | **Audio-grounded simulation** — sensors receive *composed real waveforms* (real gunshot + real ambience + real animal calls, distance-attenuated) rather than boolean `gunshot=True` labels | More rigorous than synthetic acoustic features; tests the real classifier under field-like conditions | Moderate–strong |
| M3 | **Integrated CRW + SSF + Boids movement stack** — correlated random walk for directional persistence, step-selection functions for environment-driven movement, flocking for group interaction and alarm propagation | Each piece is known; the integration for this specific problem is the contribution | Modest — hedge carefully |
| M4 | **Counterfactual explanations extended to dynamic multi-agent alerting** — most counterfactual work is static/tabular/single-instance; this covers time-evolving, multi-sensor, cost-sensitive, abstaining decisions | A genuine extension of an established method to a new setting | Moderate–strong |

### 9.1 Honest caveat on M2

The *sounds* are real. The *composition* (attenuation model, mixing levels, overlap) is
assumed. So the correct framing is **"real acoustic components, assumed composition."**
Vary the composition parameters in sensitivity analysis and report across the range.

### 9.2 Honest caveat on M3

"Each piece is known" is doing real work in that sentence. This is combination novelty,
which is the weakest kind. Claim it modestly or fold it into the methods description
rather than the contributions list.

---

<a id="10-assessment"></a>
## 10. Thesis / Publication / PhD Assessment

All three advisors independently reached compatible conclusions.

### 10.1 Thesis-worthy?

**Yes, comfortably.** Findings 1–3 (real data) alone clear an MSc bar. Adding 4–7 puts it
above. Under the faculty's stated standard — judged mainly on applied data-science skill,
novelty required but bounded at roughly 60% similarity — this is well within range.

**Honest ceiling:** solid and defensible, not headline-grabbing. Examiners reward
defensible-and-proven over ambitious-and-hollow.

### 10.2 Publishable?

**Yes, with a ceiling.**

| Realistic | Not realistic |
|---|---|
| Workshop papers (NeurIPS / ICML "AI for Social Good", climate/biodiversity workshops) | Top-tier ML venues |
| Ecological Informatics, Remote Sensing in Ecology & Conservation, Methods in Ecology & Evolution, Environmental Modelling & Software, Ecological Modelling, AAMAS | Nature / Science tier |
| arXiv preprint (cs.LG, cs.CV, q-bio.QM), EcoEvoRxiv | |

**What caps it:** simulation-only validation for Tier 2. Reviewers will ask "why believe
this without deployment data?" You have an answer (methodological contribution under
stated assumptions) but expect the argument.

**What lifts it:** Finding 2 (cross-region transfer) is entirely real-data and carries no
simulation caveat. It is the cleanest standalone publishable unit.

### 10.3 The three-paper structure (converged)

| Paper | Findings | Why this order | Target venues |
|---|---|---|---|
| **Paper 1** — Cross-region acoustic transfer | 2 | Real data only, clear measurable results, minimal caveats, can be written first | ICASSP, AI-for-Social-Good workshops, arXiv |
| **Paper 2** — Core method | 1, 3 (+ lead-time framework) | The methodological core; needs calibration, abstention, counterfactuals implemented | Ecological Informatics, Methods in Ecology & Evolution, AAAI/ICML workshops |
| **Paper 3** — Robustness & simulation | 4–7 (+ M1–M4) | Depends on the full simulation being built | Ecological Modelling, Environmental Modelling & Software, AAMAS |

### 10.4 PhD relevance

**Yes — and this is the strongest part of the assessment.**

What it demonstrates: uncertainty quantification and calibration (an active, funded
area), multimodal fusion, honest evaluation under data scarcity, and — noted by multiple
advisors as significant — **identifying one's own methodological traps (circularity,
simulation limits) before being forced to.** Supervisors look for that specifically.

**Aligned directions:** trustworthy AI, UQ/conformal prediction groups, AI-for-conservation,
bioacoustics, agent-based modelling.

**The condition:** all of it is downstream of producing results. An application saying "I
designed a framework" is weak; "here are calibration curves, measured transfer
degradation, and a preprint" is strong.

**What converts it:** finish it → one preprint (Finding 2 is easiest standalone) → clean
public repo → present it once, anywhere.

### 10.5 Research narrative for PhD applications (drafted)

> "My MSc work focuses on trustworthy AI for conservation under data scarcity. I developed
> a calibrated, abstaining multimodal alerting framework with counterfactual explanations,
> and evaluated it using a structured multi-agent simulation that stress-tests honesty
> under adaptive adversaries, multi-threat scenarios, and sensor degradation. This work
> addresses a core challenge in conservation AI: how to evaluate methods when real
> incident data are unavailable. I aim to extend this in a PhD by (1) obtaining real
> poaching incident data for empirical validation, (2) improving uncertainty
> quantification and interpretability for high-stakes environmental decisions, and (3)
> designing simulation-to-reality transfer methods for conservation monitoring."

---

<a id="11-meta"></a>
## 11. The Meta-Finding About This Process Itself

Worth recording because it is a genuine risk, not a footnote.

### 11.1 The pattern that emerged

**Every advisor, in every message, ended by offering to plan more.** Experiment plans,
chapter outlines, paper structures, research statements, novelty-claim drafts.

Three independent analyses converged on the same conclusion — and then all three offered
to produce more analysis.

### 11.2 Why this is dangerous

The framing work was necessary. The original ACUMEN would have failed a defense. Roughly
three weeks of reframing produced:

- A defensible thesis position
- A locked finding list
- 25GB of acquired data
- A folder structure and build spec
- Three converging expert analyses

**What it did not produce: a single trained model.**

At the point of convergence, additional analysis from any advisor produces zero marginal
value. The risk shifted from "wrong framing" to "endless framing."

### 11.3 The stated resolution

> The single most valuable thing to report back is not another idea. It is a confusion
> matrix.

The next action is not a document. It is `acoustic/ingest.py`.

---

<a id="12-next"></a>
## 12. What Happens Next

### 12.1 The build order (unchanged, now unblocked)

| Step | Action | Produces |
|---|---|---|
| 1 | Create `acumen/` folder skeleton, config, requirements, first honesty-guard test | A structure that runs |
| 2 | `acoustic/ingest.py` — load Katsis + ESC-50, tag every clip with `source`, de-duplicate, split train/calib/test | A clean, honest dataset |
| 3 | `acoustic/train.py` — fine-tune YAMNet | **A confusion matrix. The first real result** |
| 4 | Cross-region experiment (Belize ↔ Vietnam) | **Finding 2 — the cleanest publishable unit** |
| 5 | `fusion/calibrate.py` + `abstain.py` | **Finding 1 — the spine** |
| 6 | `explain/counterfactual.py` | **Finding 3** |
| 7 | Minimal simulation (single poacher, basic animal response) | The testbed |
| 8 | Findings 4–7 experiments | Tier 2 results |

### 12.2 The parallel track (non-blocking)

- Run novelty verification searches for Findings 1, 3 and M1–M4
- Take the verification evidence to Dr. Omondi
- Email k4all re: the georeferenced dataset
- Ask Omondi to pursue the Gitahi Tsavo records
- Source elephant vocalisations (LDC corpus, Cornell ELP, ElephantVoices)
- Add surface-water covariates (JRC Global Surface Water via GEE) — the one significant
  spatial gap

### 12.3 The single sentence to remember

> **The framing is finished. Three independent analyses agree. The only thing that
> converts any of this into a thesis, a paper, or a PhD is producing results — and the
> first result is a confusion matrix from a gunshot classifier trained on real audio.**

---

## Appendix A — The Debate in One Table

| Question | Answer | Confidence |
|---|---|---|
| Can simulation produce findings? | Yes — when measuring method behaviour | **Settled, unanimous** |
| Is alarm propagation a finding? | Yes — you control the toggle | **Settled after correction** |
| Is sensitivity analysis a finding? | Yes — it identifies fragility | **Settled after correction** |
| Is animal realism a finding? | No — unverifiable | **Settled, unanimous** |
| Is species-specific performance a finding? | Weak/circular — cut or reframe narrowly | **Settled, leaning cut** |
| How many findings? | Seven | **Settled** |
| Is the architecture novel? | No — recombination | **Settled earlier** |
| Is being Kenyan novelty? | No — but it is a data-access and product advantage | **Settled earlier** |
| Can we measure closeness to reality? | No — requires reality | **Settled, permanent limit** |
| Would quantum help? | No — no advantage on classical data; doesn't address the bottleneck | **Settled with sources** |
| Should RL be built? | Only if time remains after the spine | **Open — Trevor's call** |
| Has novelty been verified? | **NO — not yet done** | **OPEN — action required** |

## Appendix B — Terms Used Precisely

| Term | Meaning in this project |
|---|---|
| **Finding** | A measurable, defensible claim about how the method behaves |
| **Feasibility demonstration** | Showing something *can* be built/detected, without claiming it reflects reality |
| **Validated** | Checked against real-world ground truth. **Currently impossible for the spatial half** |
| **Under stated assumptions** | The mandatory qualifier on every simulation result |
| **Circular evaluation** | Testing against answers you invented yourself; the test cannot fail, so passing means nothing |
| **The stage** | ACUMEN the system — the testbed in which the findings are demonstrated |
| **The play** | The findings themselves — the actual contribution |
