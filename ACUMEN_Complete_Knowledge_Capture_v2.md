# ACUMEN — Complete Knowledge Capture (v2, Full Inventory)

> **What this document is.** The single, complete record of everything worked
> through for the ACUMEN thesis over roughly three weeks: every idea, question,
> decision, dead end, technique, formula, module, and piece of reasoning. It is
> written so nothing is lost, and so you can rebuild the HTML blueprint from it.
> It captures *why* each conclusion was reached, because the reasoning is what
> protects you from repeating the mistakes.
>
> **This v2 adds** the full three-tier component inventory (every blueprint
> module cross-checked against the source, not memory), the honest
> keep/reframe/cut verdict on each, and the ownership-versus-novelty
> clarification.

> **The one sentence that governs everything:**
> ACUMEN does **not** claim to detect real poaching. It claims to be **honest
> about its own uncertainty**, so its alerts are trustworthy enough to act on.
> That reframing turns a dead project into a defensible thesis.

---

## Table of Contents

**Part I — The Story and the Reasoning**
1. [The Journey — How the Thesis Changed](#1-journey)
2. [Original ACUMEN and Why Its Novelty Failed](#2-original)
3. [Circular Evaluation — The Central Trap](#3-circular)
4. [Agents and Monte Carlo — Full Explanation](#4-agents)
5. [Ownership vs Novelty — A Critical Distinction](#5-ownership)

**Part II — The Thesis**
6. [The Reframed Thesis — Fusion Honesty](#6-reframed)
7. [The Contributions in Detail](#7-contributions)
8. [Counterfactual Explanations — The New Innovation](#8-counterfactual)

**Part III — The Complete Build Inventory (the "everything")**
9. [Tier 1 — Core Thesis Components](#9-tier1)
10. [Tier 2 — Blueprint Modules (reframe or defer)](#10-tier2)
11. [Tier 3 — Dead / Cut](#11-tier3)
12. [The Full Feature List (inputs, models, outputs)](#12-features)
13. [The Simulation & Agent Layer](#13-simulation)
14. [The Engines](#14-engines)
15. [The Interfaces & Visualisation](#15-interfaces)

**Part IV — Method, Data, and Execution**
16. [Data Sources — Have, Add, Chase](#16-data)
17. [Experimental Design — Baselines and Ablations](#17-experimental)
18. [Every Technique Named](#18-techniques)
19. [Novelty Verification — How to Actually Check](#19-verification)
20. [Thesis, Publication, PhD — Honest Assessment](#20-thesis)
21. [Build Sequence and Priorities](#21-build)
22. [Supervisor Input and Key Decisions](#22-supervisor)
23. [The Standing Warnings](#23-warnings)
24. [Data I Need to Complete the Project](#24-data-to-complete)
25. [The Woo-KWS Prototype — Build Strategy](#25-woo-strategy)
26. [The Full Phased Build Plan — With Attachment Points](#26-full-phased-plan)
27. [Build Specification for an AI Coding Partner](#27-build-spec)

**Appendices**
- [A — One-Paragraph Summary](#appendix-a)
- [B — What Died, In One Place](#appendix-b)
- [C — The Reasoning Patterns Worth Keeping](#appendix-c)
- [D — Complete Dataset Register](#appendix-d)
- [E — Merging Similar Datasets: When It Helps and When It Poisons](#appendix-e)

---

# PART I — THE STORY AND THE REASONING

<a id="1-journey"></a>
## 1. The Journey — How the Thesis Changed

The path matters because it explains why the current position is correct.

| Stage | Position | Why it changed |
|---|---|---|
| Start | "ACUMEN: a multimodal anti-poaching intelligence system" | Sounded impressive, rested on claims it could not prove |
| First doubt | Suspected the novelty was thin | Most components already existed off the shelf |
| Hard review | Confirmed most novelty claims fail | Recombination is not novelty; Rashidi 2016 overlaps seasonal risk; no data to validate the exciting claims |
| "It's dead" | Briefly concluded the whole idea was dead | No real data, no field access, no path to prove it |
| Supervisor input | Dr. Omondi: the *framing* is dead, not the *area* | Named acoustic propagation, multimodal early warning, lead-time as still open |
| Faculty clarification | Novelty required but bounded (~60% similarity acceptable); graded mainly on applied skill | Lowered the bar from "groundbreaking" to "defensible and well-executed" |
| Reframe | "A calibrated, abstaining multimodal alerting framework, honest about uncertainty" | Provable on data actually available; sidesteps the data problem |
| Innovation added | Counterfactual explanations for alerts | A capability-level novelty no wildlife system has |
| Instruction | "Build a prototype with what you have to convince data-holders to give you more" | Resolves the no-data deadlock; the prototype IS the data-request artifact |

**The lesson:** the original mistake was picking a problem that required data that does
not exist and cannot be obtained. Every good decision after came from working *forward
from the data actually available* to a claim that data can support — not from an
exciting idea backward.

---

<a id="2-original"></a>
## 2. Original ACUMEN and Why Its Novelty Failed

### 2.1 What the original claimed

- **Three-brain architecture:**
  - Brain 1 — acoustic threat classifier (YAMNet + BirdNET dual backbone)
  - Brain 2 — GEE spatiotemporal risk model for Tsavo (XGBoost / ConvLSTM)
  - Brain 3 — Bayesian fusion layer:
    `P_fused = w1*P_acoustic + w2*P_spatial + w3*(P_acoustic * P_spatial)`
- **Five claimed innovations:** open-world acoustic (autoencoders + CLAP zero-shot),
  Bayesian fusion disturbance layer, Proactive Deployment Engine, 3D terrain
  drill-down, bidirectional feedback loop
- **Quantum extensions:** D-Wave annealing, Quantum Monte Carlo, Quantum Kernel SVM
- **Tsavo-specific framing** as a novelty source

### 2.2 Why each claim failed

| Original claim | Status | Reason |
|---|---|---|
| Multimodal three-brain system as novelty | **DEAD** | Recombines existing tools. Engineering, not novelty |
| Dual-backbone YAMNet + BirdNET as novelty | **Salvaged → ablation** | Stacking off-the-shelf models is not novel. Becomes a contribution only if you *measure* whether two beats one |
| First GEE risk model for Tsavo | **DEAD** | Geography is not novelty. Instant Detect 2.0 and EarthRanger already run in Kenya. The blueprint contradicted its own "first" claim |
| Bidirectional feedback loop | **DEAD in practice** | Needs real operational data over time. Cannot be honestly simulated |
| Zero-hardware reproducibility | **Not a contribution** | A property of the setup, not a finding |
| Seasonal / spatiotemporal poaching-risk modelling | **DEAD** | Rashidi et al. (2016) and PAWS directly overlap. The blueprint's own literature review *missed* Rashidi |
| Quantum extensions | **DROPPED** | No technical need; suggested casually (by Lincoln); will not survive peer review |
| "Tuned for Kenya" as novelty | **DEAD** | Pointing existing tools at Kenyan coordinates invents nothing. Kenya is the *most* studied place — deployed systems and published acoustic-ML papers (Mount Kenya) already exist |

### 2.3 The three directions the supervisor said were still open

Dr. Omondi agreed the combined-technologies framing does not hold, but said the area
is not exhausted. Each named direction needs reframing:

| Named direction | As literally stated | Survives only as |
|---|---|---|
| Acoustic event propagation | Unprovable — no multi-sensor recordings of the same real event | Sound-source localization characterised in simulation (future work) |
| Multimodal early warning | Dead as "we combine modalities" | The evaluation question: *does fusion measurably help?* → the calibrated fusion spine |
| Lead-time evaluation | Cannot be measured — no real incident timestamps | A proposed and formally defined metric, demonstrated on simulated data |

---

<a id="3-circular"></a>
## 3. Circular Evaluation — The Central Trap

> The single easiest way to fail a defense, and it is **invisible from the inside**.

### 3.1 The idea in one sentence

**You cannot test something using answers you made up yourself. If you do, the test
always passes, and passing means nothing.**

### 3.2 The fake-exam analogy

You write the questions. You write the answer key. You mark yourself against your own
key. You score 100%. That 100% proves nothing — you wrote both the questions *and* the
answers. A test whose result is guaranteed is not a test.

### 3.3 How it appears in ACUMEN

1. The spatial model needs examples: "poaching happened here, here, here."
2. You have none, so you invent them with a simulation.
3. To invent them you write a rule, e.g. "poaching happens near water."
4. The simulation obeys → fake poaching near water.
5. The model learns → "poaching happens near water."
6. You test → it says "near water" → 100% correct.

You *decided* the answer at the start; the model *repeated* it at the end. It learned
nothing real. The success was guaranteed the moment you wrote the rule.

### 3.4 Why it is genuinely dangerous (severity order)

1. **It fools YOU first.** You will see 95% accuracy and feel proud. It looks like it
   works, feels like it works, every number says so. But it is the fake exam score.
   You could walk into your defense genuinely believing you have a strong result.
2. **The one question that collapses it.** *"Where did your poaching locations come
   from?"* → "A simulation." → *"What rule did it use?"* → "Near water." → *"So your
   model discovered the rule you wrote. What did it learn about real poaching?"* No
   good answer. The central result evaporates in thirty seconds.
3. **Not fixable after the fact.** No wording saves a result resting on made-up
   answers. Only fixes: real answers, or change the claim.

### 3.5 The way out — and why it is not word games

- **Rigged claim:** "My model predicts *real* poaching." (Fake — tested on made-up data.)
- **Honest claim:** "*If* poaching behaved like my simulation, here is how my method
  performs and where it breaks." (Real — openly a what-if to show the machinery works.)

The dishonesty was never in the simulation. It was in *claiming the simulation was
reality*. Same code. The lie is only in the label. Remove the false label and you are
honest again.

### 3.6 Why the acoustic side matters so much

Your audio data is **real**. A real gunshot is a real gunshot whether you like it or
not. When the acoustic model says "that's a gunshot" and you check against a recording
that genuinely is one — **you did not write that answer key. Reality did.** Passing
that test means something. That is why the spine lives on the acoustic side. The
spatial side (invented incidents) is the fake-exam zone — usable, but only honestly
labelled as "what-if on invented data."

### 3.7 The single test to catch it forever

> **"Did I, at any point, make up the answer I am now checking against?"**
> - **Yes** → rigged; get real answers or relabel as openly-simulated what-if.
> - **No** → the answers came from outside you; passing means something real.

Your gunshot detector passes. Your simulated poaching predictor fails. That is the
whole map.

---

<a id="4-agents"></a>
## 4. Agents and Monte Carlo — Full Explanation

> From the instinct: "what if I build a smart agent (LLM or RL) with Monte Carlo to act
> as an unpredictable poacher, so the model can't just re-learn my rules?" Good
> instinct. Nuanced answer.

### 4.1 Plain definitions

- **Monte Carlo** is *not* an agent. It is a method: run something many times with
  randomness and average, to see the range of what can happen. Named after the casino.
- **An agent** is a simulated actor following behaviour rules. A "poacher agent" is a
  dot on the map that moves toward water, avoids rangers, strikes near herds.
- **Agent-based + Monte Carlo** = many randomised runs of rule-following poachers to
  get a spread of synthetic incidents.

### 4.2 The key insight about "unpredictable"

**Unpredictability is not the same as independence from your assumptions.** A random
agent still shaped by your beliefs (prefers water, just noisily) still leaks your
assumption, with scatter. You added *noise*, not *knowledge* — and noise *disguises*
the circularity instead of removing it. The real goal is **independence from your
assumptions**, not unpredictability.

### 4.3 Every agent type and whether it escapes circularity

| Agent type | What it is | Breaks circularity? |
|---|---|---|
| Rule-based (blueprint default) | You hand-code the behaviour | **No** — you wrote the answer |
| Monte Carlo over rule-based | Same rules, run many times | **No** — your rules, just noisier |
| Data-driven agent | Behaviour learned from real incident data | **Yes, if** data is real and independent — but you do not have it |
| Reinforcement-learning (RL) | Learns a policy to maximise a reward vs a simulated ranger | **Partially** — strategy emerges, but you designed environment + reward |
| Game-theoretic / adversarial (PAWS-style) | Poacher + ranger as strategic players; behaviour from equilibrium | **Partially** — derived from optimization, but you set the game structure |

### 4.4 The crucial distinction — two kinds of circularity

- **Naïve circularity:** "I wrote the rules, then claimed my model learned them." RL and
  game-theoretic agents **do** break this.
- **Structural circularity:** "I designed the world and the objectives, so the agent's
  behaviour still reflects my assumptions." They **do not** break this. The circularity
  *moves* from "my rules" to "my environment and reward." It does not leave.

### 4.5 The honest claim these agents let you make

> "Instead of hand-coding poacher behaviour, we use an adaptive adversary whose
> strategies emerge from interaction with the environment. This lets us evaluate how
> our method behaves under non-trivial, evolving threat patterns. However, the
> environment, rewards, and game structure are still designed by us, so results are
> robustness under a class of simulated adversaries, not proof of real-world
> effectiveness."

### 4.6 Two genuinely new experimental ideas (worth taking)

1. **Use multiple adversary types, not one.** Rule-based + RL agent A + RL agent B
   (different reward) + optional game-theoretic. If your system holds across *several
   different* invented poachers, the robustness claim is far stronger.
2. **Separate environment design from evaluation (a NEW circularity trap).** Design the
   world **once**, before testing. **Never** tweak it because your system scored badly.
   Adjusting the environment until your system looks good rigs it again, more subtly.

### 4.7 The honest use of a smarter agent

Use it **not** to prove Brain 2 predicts real poaching, but to **stress-test how the
method behaves against an adversary that violates its assumptions.** The claim becomes
"robustness under adaptive adversary" — and here unpredictability is exactly what you
want. From "my agent proves prediction works" to "my agent probes how my method fails."

### 4.8 Priority caution

RL is fiddly — reward design, training stability, tuning all eat time. It is a **strong
addition IF the spine already works.** **NOT a day-one task.** Slot it as a *late*
robustness chapter, not an early build.

---

<a id="5-ownership"></a>
## 5. Ownership vs Novelty — A Critical Distinction

> This came up when it turned out N2 (cost-aware) and N3 (decay) were already modules
> in the original blueprint. It caused a scare: "so they aren't my ideas and have no
> novelty?" Both halves of that worry are wrong. Recording the resolution because it is
> a genuinely important principle.

### 5.1 Ownership

"Already in your blueprint" means they were **already YOUR ideas.** They came from you,
in the EarthRanger-derived module list you wrote. No advisor invented them. Ownership
is settled: N2 and N3 are yours.

### 5.2 Novelty is a separate question

- Cost-sensitive decision-making and time-decay of confidence are **established
  techniques in ML generally.** As standalone ideas they are **not novel.**
- **But where an idea came from never determines its novelty.** Only whether it exists
  in the literature does. They would be non-novel whether you, an advisor, or the
  blueprint produced them.

### 5.3 The key point: N2 and N3 were never the novelty claim

The novelty was **always** located in three places, never in N2/N3:

1. **Calibrated, abstaining fusion (N1)** — specifically the modality-aware part
2. **The lead-time evaluation framework** — genuinely absent from wildlife alerting
3. **Counterfactual explanations** — a capability no wildlife system has

N2 and N3 were always the **supporting cast** — worth doing well, never carrying the
novelty. So them being in the blueprint changes nothing about the novelty story.

### 5.4 Why this does not hurt you at all

- **A thesis must use non-novel components.** Every thesis is ~90% established technique
  plus a small novel core. The 60% similarity rule literally assumes most of your work
  overlaps existing methods. You need *a* defensible novel core, not every piece novel.
- **You reached for the right supporting techniques on your own** — a point in your
  favour.

### 5.5 The only real correction (bookkeeping)

When you write up, present N2 and N3 as **sound, well-justified supporting components**
— not as "novel contributions" — with the honest cost-scenario analysis and
decay-shape comparison that make them rigorous. That framing is stronger *because* it
is honest. Your novelty rests on N1 (modality-aware calibration), the lead-time
framework, and counterfactuals. Those three you verify and defend.

---

# PART II — THE THESIS

<a id="6-reframed"></a>
## 6. The Reframed Thesis — Fusion Honesty

### 6.1 The single change that fixes everything

The old thesis tried to prove the system *detects poaching correctly* — impossible with
available data (georeferenced incidents are deliberately withheld for operational
security). The reframed thesis proves the system is *honest about its own confidence*,
fully demonstrable on public and clearly-simulated data. The exciting-but-unprovable
claim is retired. The modest-but-defensible claim becomes the thesis.

### 6.2 Two meanings of "the system works"

| Meaning | Provable now? | Needs |
|---|---|---|
| **It runs** — audio in, calibrated alert out, dashboard shows it | **Yes, today** | Public acoustic data + GEE + simulated labels |
| **It is correct about real poaching** — scores match reality | **No** | Real georeferenced incidents (withheld) |

The thesis proves the first. The prototype proving the first is *also* the artifact you
show data-holders to earn the data that would prove the second. **Build to woo.**

### 6.3 Aim and objectives

**Overall aim:** To design and evaluate a multimodal wildlife-threat alerting system
that is honest about its own uncertainty, so its alerts are trustworthy enough to act
on, using acoustic and satellite-derived spatial signals for the Tsavo ecosystem.

| # | Objective | Maps to |
|---|---|---|
| O1 | Build a working end-to-end multimodal pipeline on public + clearly-labelled simulated data | Prototype spine |
| O2 | Develop a **calibrated fusion layer** whose confidence matches empirical correctness, and which **abstains** when evidence is weak | N1 — the novel spine |
| O3 | Formulate a **cost-aware alerting rule** weighting errors by operational and species cost | N2 (supporting) |
| O4 | Model the **time-decay of alert confidence** so stale detections are down-weighted | N3 (supporting) |
| O5 | Propose and formally define a **lead-time evaluation metric**, demonstrated on simulated scenarios | Lead-time (novel) |
| O6 | Quantify by **ablation** whether the dual-backbone acoustic design beats either single backbone | R3 |
| O7 | Generate **counterfactual explanations** for each alert | Counterfactual (novel) |

### 6.4 The five research questions

1. Does calibrated multimodal fusion produce more reliable confidence than uncalibrated
   fusion?
2. Does abstention reduce harmful false alarms without excessively reducing useful
   detections?
3. How do asymmetric costs change optimal alert thresholds?
4. How does temporal decay affect alert prioritisation in simulated scenarios?
5. Does a lead-time-oriented metric reveal weaknesses that accuracy-based metrics miss?

---

<a id="7-contributions"></a>
## 7. The Contributions in Detail

> Recurring theme: **most of these are not new datasets — they are computations and
> decision-rules layered on top of the system you already build.** The novelty is in
> *how you process and decide*, not in acquiring exotic data.

### 7.1 N1 — Calibrated, Abstaining Fusion (THE SPINE)

**In one line:** when the system says "80% threat," it is actually right 80% of the
time; and when evidence is weak, it says "I don't know" instead of guessing.

**Why it matters:** the old fusion produced a bare number with no meaning. Calibration
makes confidence *mean* something. Abstention protects trust by refusing to cry wolf.
This is the "Chasing Honesty Over Performance" dissertation applied to a new domain —
the strongest, lowest-risk contribution.

**The fusion function (do NOT just average):**

Naive (bad): `s = w_a * p_audio + w_s * p_spatial`

Instead, condition on modality confidence AND missingness:

```
p_calibrated = g(p_audio, p_spatial, c_audio, c_spatial, m)
```

- `p_audio`, `p_spatial` = threat / risk scores
- `c_audio`, `c_spatial` = per-modality confidence
- `m` = flag for missing/unreliable modality
- `g` = the calibration/fusion function

> **The `m` term is the genuine-novelty candidate.** A modality-aware calibration that
> conditions on which modality is present/missing, and jointly calibrates rather than
> calibrating separately then averaging, is a real methodological contribution *if* you
> show it beats separate-calibration-plus-naive-fusion.

**What it needs (a step, not a dataset):**

| Ingredient | Source | Wire-in |
|---|---|---|
| Held-out calibration set with known outcomes | Split from acoustic test data + simulated spatial labels | Hold back ~15% chronologically; never train on it |
| A calibration method | Conformal / Platt / isotonic | Fit on the held-out set; maps raw scores to honest probabilities |
| An abstention band | Computed from calibrated scores | Murky-middle confidence → "abstain" |

**Why defensible with no real poaching data:** you claim the probabilities are honestly
calibrated to *whatever outcomes exist in your evaluation set* — a property of the
method, demonstrable on any labelled data. Sidesteps the data-access problem.

**Metrics:** ECE, reliability diagrams, Brier score, negative log-likelihood,
precision-recall, false alarms per monitoring hour, calibration under missing/degraded
modalities.

### 7.2 N2 — Cost-Aware Alerting (supporting)

**In one line:** missing a rhino poacher is catastrophic; a false alarm is cheap. So
the system reacts on thinner evidence for a rhino than for a common animal.

**The decision rule (derived):** alert when expected cost of not-alerting exceeds
expected cost of alerting:

```
p * C_miss > (1 - p) * C_false_alarm
=>  p > C_false_alarm / (C_miss + C_false_alarm)
```

**CRITICAL — do not invent one subjective cost table.** Run **sensitivity scenarios**
and show how threshold, recall, false-alarm rate, and expected cost move:

| Scenario | Miss cost | False-alarm cost |
|---|---|---|
| Balanced | 1 | 1 |
| Conservation-sensitive | 5 | 1 |
| Critical-species protection | 10 | 1 |
| Operationally constrained | 3 | 2 |

**Note:** this was already a blueprint module ("Cost-of-Response Awareness"). It is
yours, it is supporting, it is not the novelty.

### 7.3 N3 — Confidence Decay (supporting)

**In one line:** a detection from one minute ago is urgent; from three hours ago it is
stale — confidence should fade with time.

**Exponential form:** `p_t = p_0 * exp(-lambda * delta_t)`

**Compare decay shapes** (do not assert one): no decay / linear / exponential /
piecewise operational.

**The real question:** does temporal decay improve prioritisation and reduce stale
alerts without excessively reducing useful detections? Present as scenario-based
evaluation if no real timestamps.

**Note:** also a blueprint module ("Confidence Decay Over Time"). Yours, supporting,
not the novelty.

### 7.4 Lead-Time as an Evaluation Metric (novel)

**In one line:** stop scoring on accuracy alone; score on how much *warning* rangers
get. You define that yardstick.

**Honest scope:** no real number without real timestamps. Deliver as a **formally
defined metric plus a worked example on simulated data**, flagged as awaiting real data.

**Definition:** for a simulated incident at `t_i` with an alert before it:
`L_i = t_i - t_first_alert_i`

**Report:** mean / median lead time; % receiving an early alert; false alarms per unit
of lead time; lead-time weighted precision; **recall at warning horizons** (>=5, >=15,
>=30, >=60 min).

> Proposing a metric counts as a contribution *only if it exposes a genuine weakness in
> existing evaluation.* Show accuracy/F1 hide what your metric reveals. Lead-time metrics
> genuinely do not exist in wildlife alerting (they exist in disaster/hydrology), so this
> may be the **easiest genuine-novelty path.**

### 7.5 R3 — Dual-Backbone Ablation

**In one line:** actually test whether two sound models beat one, instead of assuming.

Train YAMNet-only, BirdNET-only, both fused; compare accuracy, false-alarm rate,
compute cost. Converts an empty "novelty" claim into a real finding. No new data.

---

<a id="8-counterfactual"></a>
## 8. Counterfactual "What-If" Explanations — The New Innovation

> From another advisor. Assessed as the **strongest single novelty lever.** A *different
> kind* of idea: a new output the system produces, not a better way of computing an
> existing one. "We added a capability nobody in this domain has" is harder to refute
> than "we combined known methods."

### 8.1 The idea

For every alert, automatically generate a minimal, human-understandable explanation of
what would have to change for the system *not* to raise it (or to raise a
higher-confidence one). Established in credit scoring and cybersecurity; **absent from
wildlife-threat / anti-poaching alerts.**

### 8.2 What it looks like

The alert extends from `{ score, calibrated_conf, action, species, age }` to include
`counterfactuals`. Examples:
- "If acoustic confidence were 0.15 lower, no alert."
- "If no fire within 5 km, confidence drops from 0.82 to 0.41 (below threshold)."
- "If this zone had no rhino presence records, the cost-weighted alert would not trigger."

### 8.3 How to implement (MSc-feasible)

Using the fusion function `f(x)`, for each alert:
1. Identify top-k influential features (SHAP or similar).
2. Search for the smallest perturbation that flips the decision or moves confidence
   across a threshold (e.g. alert -> abstain).
3. Return the smallest such perturbation.

Via grid search over plausible ranges, or minimising:

```
|| x - x' ||  +  lambda * I[ decision(x') != decision(x) ]
```

Restrict to interpretable features: acoustic confidence, spatial risk score,
fire-nearby presence, species cost weight, time since last detection.

### 8.4 How to evaluate

Not by accuracy. By **validity** (does it flip the model's decision), **minimality**
(how small vs alternatives), **plausibility** (realistic, not "confidence -0.3"),
**usefulness** (show 5-10 examples to rangers, collect informal feedback).

### 8.5 THE CRITICAL CAVEAT (the trap the source omitted)

Counterfactuals are **circular evaluation in a new costume** if careless. "If fire
within 5km were absent, confidence drops" is only meaningful if the fire->risk
relationship is *real*. In the prototype that relationship comes from your **simulated
labels**, which you invented. So you would be explaining your own assumption back to
yourself. Validity/minimality do not catch this — they only check the model's own
decision.

**Mandatory honest scoping:**
- Counterfactuals are **explanations of the model's reasoning, not claims about real
  poaching drivers.**
- **Acoustic side (real data):** "if acoustic confidence were 0.15 lower, no alert" —
  genuinely meaningful. **Solid ground.**
- **Spatial/fused side (simulated):** demonstrates the *method* works, not that the
  *drivers* are real. **Illustrative only.**
- State the split explicitly, or an examiner who understands both counterfactuals and
  your data will pull the thread.

### 8.6 The novelty claim

> "To the best of our knowledge, this is the first work to introduce counterfactual
> explanations for wildlife-threat alerts, giving rangers interpretable insight into
> which evidence drives each alert."

### 8.7 The two other options offered (and why they lose)

| Option | What it is | Verdict |
|---|---|---|
| Causal "deterrence-aware" alerting | Model causal effect of patrols on risk; alert on residual risk | **Skip unless KWS gives real SMART data.** Causal claims need real treatment data. Simulated patrol effects with an invented deterrence coefficient is circular evaluation at its purest — most impressive-sounding chapter, most refutable |
| Continual / lifelong learning with drift detection | Adapt over time; detect shift, re-train | **Wrong shape.** Engineering-heavy, needs data streams over time; you have static data. Dilutes the trust narrative. A different thesis. Future-work sentence |


---

# PART III — THE COMPLETE BUILD INVENTORY

> This is the "everything" — cross-checked against the actual blueprint, not memory.
> There are **three tiers**. Collapsing them was the earlier mistake. Tier 1 is what
> anchors the thesis. Tier 2 is real modules from your blueprint that mostly reframe or
> defer. Tier 3 is dead/cut.

<a id="9-tier1"></a>
## 9. Tier 1 — Core Thesis Components (build + keep)

The spine and its honest contributions. This is what you actually build and defend.

| Component | What it is | Role |
|---|---|---|
| Acoustic classifier (Brain 1) | YAMNet + BirdNET on real public audio | Real ground truth |
| Spatial risk model (Brain 2) | GEE covariates -> risk per zone (simulated labels) | Illustrative |
| Calibrated + abstaining fusion (N1) | The modality-aware honest-confidence core | **The novel spine** |
| Cost-aware alerting (N2) | Asymmetric cost decision rule | Supporting |
| Confidence decay (N3) | Time-decay of alert confidence | Supporting |
| Lead-time metric | Warning-time evaluation framework | **Novel** |
| Dual-backbone ablation (R3) | Does two backbones beat one | Real finding |
| Counterfactual explanations | "What-if" per alert | **Novel capability** |
| Dashboard + drill-down | The artifact you show KWS | Demo + delivery |

<a id="10-tier2"></a>
## 10. Tier 2 — Blueprint Modules (reframe or defer)

> These are REAL modules from your blueprint. They were dropped from earlier lists
> because most are Category C (need real patrol/network data) or Category D (hybrid) and
> cannot anchor the thesis. But "can't anchor" is not "doesn't exist." Here they all are
> with their blueprint category, feasibility, and honest verdict.

### 10.1 The 11 EarthRanger-Derived Modules

| # | Module | Category / Feasibility | Honest verdict |
|---|---|---|---|
| 1 | Temporal Risk Multiplier | B — Self-contained, VERY HIGH | Keep — simple, honest (risk varies by time of day/season) |
| 2 | Detection Reliability (Weather Awareness) | B/C — weather API, HIGH | Optional — down-weight detections in bad weather |
| 3 | Natural-Language Alert Narrative | B — Self-contained, VERY HIGH | Keep as polish — plain-English alert descriptions |
| 4 | Confidence Decay Over Time | B — Self-contained, VERY HIGH | **This is N3** — promoted to a supporting contribution |
| 5 | Cost-of-Response Awareness | B — Self-contained, HIGH | **This is N2** — promoted to a supporting contribution |
| 6 | Sensor Placement Optimisation | D — Hybrid (optimisation is yours; needs positions in deployment) | Reframe — "illustrative given simulated risk," not real optimization |
| 7 | Acoustic Localisation / Triangulation | B/D — self-contained in simulation, MEDIUM | This is the sound-localization idea (also a possible separate thesis). Keep as optional simulated module |
| 8 | Source Reliability Weighting | B — Self-contained, HIGH, "strong & easy" | Keep — weight sensors by how reliable they've been |
| 9 | Patrol Recency Decay | C/D — needs patrol data, LOW (future work) | Defer — needs real patrol data |
| 10 | Tactical Response Engine | C — needs road network, LOW-MED | Defer / reframe — routing is PAWS territory |
| 11 | Sensor Network Health Monitor | C — needs real network, LOW (future work) | Defer — needs a real deployed sensor network |

### 10.2 Acoustic-side depth modules

| Module | What it is | Verdict |
|---|---|---|
| Open-World Acoustic Intelligence | Autoencoder anomaly ("something's wrong even if unknown") + CLAP zero-shot (learn a sound from a text description) | Optional advanced module — anomaly part is doable; keep as extension |
| Silence / anomaly detection | Autoencoder flags unusual sound | Part of open-world module |
| Zero-shot detection via CLAP | Detect a new sound class from a description, no training data | Advanced/optional |
| Authorised vs unauthorised human verification | Distinguish ranger voices from intruders | Optional |
| SpecAugment | Frequency-domain data augmentation | Keep — standard, strengthens the classifier |
| Domain adversarial training | Advanced domain adaptation | Future work |
| Data augmentation with target-domain backgrounds | Mix calls with savanna ambience | Keep — the primary domain-adaptation remedy |

### 10.3 Spatial-side depth modules

| Module | What it is | Verdict |
|---|---|---|
| Rhino Hard-Rule Override | A hard rule forcing alerts for rhino zones regardless of score | Keep — simple, defensible, conservation-sensible |
| Seasonal Risk Adjustment | Risk varies by dry/wet season | **DEAD as novelty** (Rashidi 2016 overlap); may keep as a covariate, never as a contribution |
| GBIF species occurrence density layer | Species presence as a spatial feature | Keep — a real covariate |
| Migration corridor layers | Where animals move through | Keep — a real covariate (from LandDX/Movebank) |

### 10.4 The Wildlife Behavioural Disturbance Layer

| Element | What it is | Verdict |
|---|---|---|
| Three movement signals | Uses animal-movement anomalies (sudden flight, direction change, speed) as a disturbance signal that extends the fusion formula | Interesting, but depends on real-time movement data. Reframe as simulated/illustrative, or defer |

### 10.5 Custom metric

| Element | What it is | Verdict |
|---|---|---|
| Alert Severity Calibration Score | Your own proposed metric for how well alert severity matches outcome | Keep — a genuinely-yours evaluation idea; fits the lead-time/calibration novelty story |

<a id="11-tier3"></a>
## 11. Tier 3 — Dead / Cut

| Component | Why it's dead/cut |
|---|---|
| Multimodal-system-as-novelty | Recombination, not novelty |
| First-GEE-for-Tsavo | Geography is not novelty; already deployed in Kenya |
| Bidirectional feedback loop | Needs real rangers responding over time; can't be honestly simulated |
| Zero-hardware-as-contribution | A property, not a finding |
| Seasonal risk as novelty | Rashidi 2016 overlap |
| Quantum extensions (annealing, QMC, quantum kernel) | No technical need; won't survive peer review |
| Kenya-as-novelty | Pointing tools at coordinates invents nothing |
| Proactive Deployment Engine as real optimization | PAWS already does this; only honest as "illustrative given simulated risk" |
| Causal deterrence (without real SMART data) | Circular — assume the effect, then "discover" it |
| Continual learning | Wrong shape; needs data streams; a different thesis |
| Any "first ever" wording | Refutable |
| Any claim of real poaching prediction | No real data to support it |

<a id="12-features"></a>
## 12. The Full Feature List (inputs, models, outputs)

### 12.1 Acoustic branch — inputs (real features, front of model)

| Feature / input | What it is | Source |
|---|---|---|
| Raw audio clips | Sounds fed to classifiers | Katsis, Nieves-Acaron, Kaggle, ESC-50, Xeno-Canto, Macaulay, Elephant Voices, Freesound |
| YAMNet embeddings | Feature vector per clip | Computed by YAMNet |
| BirdNET embeddings | Feature vector per clip | Computed by BirdNET |
| Acoustic class label | Gunshot / vehicle / chainsaw / human voice / animal call / ambience | Model output |
| `p_acoustic` | Acoustic threat probability | Classifier output |
| `c_acoustic` | Acoustic confidence | Derived |
| Detection timestamp | When the sound occurred | In the audio stream |

### 12.2 Spatial branch — inputs (real features, front of model)

| Feature / covariate | Captures | Source |
|---|---|---|
| NDVI (vegetation) | Greenness / forage / cover | GEE (Sentinel-2 / Landsat) |
| Terrain / elevation | Slope, ruggedness | GEE (SRTM) |
| Distance to roads | Access routes | OSM / GEE |
| Distance to water | Where animals gather | GEE water layers |
| Distance to settlements | Human proximity | OSM / WorldPop |
| Human population density | Incursion pressure | WorldPop |
| Active fire detections | Human-incursion signal | MODIS / VIIRS via GEE |
| Protected-area boundary | Exact park polygon | WDPA / Protected Planet |
| Species presence / density | Which species where (drives cost) | GBIF, iNaturalist |
| Animal movement / corridors | Where large mammals go | LandDX, Movebank |
| `p_spatial` | Spatial risk per zone | Model output |
| `c_spatial` | Spatial confidence | Derived |
| `m` | Modality-missing flag | Computed at fusion |

> **The honest split:** spatial *features* are real (extracted from public layers); the
> spatial *answer key* (incident labels) is invented. Real features, invented labels.
> That is why the acoustic side carries the strongest claims.

### 12.3 Models

| Model | Role | Type |
|---|---|---|
| YAMNet | Acoustic backbone 1 | Pre-trained, fine-tuned |
| BirdNET | Acoustic backbone 2 | Pre-trained, fine-tuned |
| Dual-backbone fusion (R3) | Test if two beats one | Ablation |
| Spatial risk model | Covariates -> risk | XGBoost (baseline), ConvLSTM (comparison) |
| Fusion function g(...) | Combine acoustic + spatial | The core novel component |
| Calibrator | Make confidence honest | Conformal / Platt / isotonic |
| Modality-aware calibrator | Calibration conditioned on m | The genuine-novelty candidate |
| Abstention rule | "I don't know" in the murky band | Selective classification |
| SHAP explainer | Find influential features | For counterfactuals |
| Counterfactual generator | Minimal input change that flips the alert | The distinctive novelty |
| Autoencoder (optional) | Acoustic anomaly detection | Open-world module |
| CLAP (optional) | Zero-shot sound from description | Open-world module |
| RL poacher agent (optional) | Adaptive adversary | Phase 8 robustness |

### 12.4 Computations / decision-rules (back of model, on the output)

| Computation | Formula / rule | Contribution |
|---|---|---|
| Calibrated score | `p_calibrated = g(p_audio, p_spatial, c_audio, c_spatial, m)` | N1 |
| Abstention band | murky-middle -> abstain | N1 |
| Cost threshold | alert if `p > C_false / (C_miss + C_false)` | N2 |
| Cost scenarios | balanced / conservation / critical-species / operational | N2 |
| Confidence decay | `p_t = p_0 * exp(-lambda*delta_t)` | N3 |
| Lead-time | `L_i = t_i - t_first_alert` | Lead-time |
| Counterfactual search | minimise `||x - x'|| + lambda*I[decision(x') != decision(x)]` | Counterfactual |
| Temporal risk multiplier | scale risk by time-of-day/season | Module 1 |
| Source reliability weight | weight a sensor by past reliability | Module 8 |
| Rhino hard-rule | force alert in rhino zones | Spatial override |

### 12.5 The final alert object

```
Alert = {
  score,
  calibrated_conf,
  confidence_interval,
  action | ABSTAIN,
  species,
  cost_flag,
  age,
  counterfactuals,
  narrative        (optional: plain-English description)
}
```

### 12.6 Metrics

| Category | Metrics |
|---|---|
| Calibration | ECE, reliability diagrams, Brier score, negative log-likelihood |
| Classification | precision, recall, F1, AUC-ROC |
| Operational | false alarms per monitoring hour |
| Abstention | coverage, performance-vs-coverage curves |
| Lead-time | mean/median, % early-alerted, recall at >=5/15/30/60 min, lead-time weighted precision |
| Counterfactual | validity, minimality, plausibility |
| Custom | Alert Severity Calibration Score (yours) |

### 12.7 Artifacts

| Artifact | Purpose |
|---|---|
| Trained acoustic models | Reusable classifiers |
| Spatial risk model | Reusable risk mapper |
| Fusion + calibration + abstention pipeline | The novel core |
| Counterfactual module | The distinctive capability |
| Streamlit / pydeck dashboard | The artifact you show KWS |
| Literature matrix | Your novelty proof |
| Ablation results (A-E) | Isolates each component's effect |
| Cost-sensitivity tables | Threshold behaviour |
| Lead-time evaluation | Demonstrates the proposed metric |
| core.py + dashboard.py | The runnable system structure |

<a id="13-simulation"></a>
## 13. The Simulation & Agent Layer

How synthetic incidents are produced. Everything from the agents discussion lives here.

| Component | What it is | Status / honest note |
|---|---|---|
| Rule-based poacher agent | Hand-coded behaviour (near water, avoid rangers) | Baseline. High circularity — one adversary, not truth |
| Monte Carlo engine | Runs agents many times with randomness | A spread of incidents, not one pattern |
| RL poacher agent | Learns a policy vs a simulated ranger | Phase 8 optional. Reduces to a "robustness" claim |
| RL agent B (different reward) | More cautious / opportunistic | Multiple-adversary robustness story |
| Game-theoretic attacker | Equilibrium poacher-vs-ranger (PAWS-style) | Optional. Principled non-trivial patterns |
| Simulated ranger / patrol | The opposing side agents optimise against | Defines the environment |
| Environment definition | Map, resources, ranger positions, reward function | **Freeze before testing** — tweaking to look good is a new circularity trap |

The positive/negative simulation design (from the blueprint): a "positive" round places
an incident at a (simulated) location and extracts its covariates; a "negative" round
picks a random non-incident location. **CAUTION:** the blueprint's original version
built positives and negatives from different constructions — this is exactly the
**circular / biased evaluation** flaw. Keep positives and negatives drawn the same way,
differing only by the label, and always frame as simulated.

<a id="14-engines"></a>
## 14. The Engines

The blueprint framed processing as "engines." What each actually is:

| Engine | What it does | Keep / cut |
|---|---|---|
| Ingestion engine | Pulls acoustic + GEE data into the pipeline | Keep |
| Acoustic engine | Runs YAMNet + BirdNET -> `p_acoustic` | Keep |
| Spatial risk engine | Covariates -> risk per zone | Keep |
| Fusion engine | The N1 calibrated/abstaining core | Keep — the spine |
| Alerting engine | Applies cost, decay, abstention -> alert object | Keep |
| Counterfactual engine | Generates "what-if" explanations | Keep — the novelty |
| Tactical Response Engine | Suggests responses/routes | Defer — needs road network (PAWS territory) |
| Proactive Deployment Engine | Suggests sensor/patrol placement | Reframe — "given simulated risk" only |
| Bidirectional feedback loop | Learns from ranger responses over time | Cut — needs real operational data |
| core.py | Central controller wiring everything together | Keep — the runnable spine |

<a id="15-interfaces"></a>
## 15. The Interfaces & Visualisation

The map, drill-down, dashboard layer. The blueprint specifies a four-panel layout.

| Interface component | What it is | Keep / cut |
|---|---|---|
| Main dashboard (4-panel) | TOP-LEFT risk map, TOP-RIGHT audio, BOTTOM-LEFT fusion, BOTTOM-RIGHT alerts | Keep — the artifact you show KWS |
| Zone risk map | Tsavo map, zones coloured by risk | Keep |
| 3D terrain view | Terrain-rendered surface (pydeck TerrainLayer / column layer) | Optional — demo polish, not a contribution |
| Drill-down / zone explorer | Click a zone -> detail, trend, evidence | Keep — genuinely useful |
| Audio analysis panel | Shows the acoustic detection live | Keep |
| Fusion panel | Shows how the two signals combine | Keep — demonstrates the spine |
| Alert panel | Live list of current alerts | Keep |
| Abstention indicator | Shows when the system says "I don't know" | Keep — demonstrates N1 |
| Counterfactual panel | Shows the "what-if" per alert | Keep — demonstrates the novelty |
| Confidence / calibration display | Honest confidence + interval | Keep — demonstrates the spine |
| Lead-time / timeline view | Warning time before simulated incidents | Keep — demonstrates the metric |
| Heatmap overlay | Risk intensity across the map | Optional — polish |
| Field Update Button | Add new paths / data in real-time | Optional — demo feature |
| Patrol route suggestion | Suggested routes given risk | Reframe — PAWS territory, "illustrative" only |

**The 90-second demo sequence (from the blueprint):** a gunshot sound is detected ->
acoustic panel lights up -> the zone's spatial risk is shown -> fusion produces a
calibrated, honest alert (or abstains) -> the alert panel shows it with its
counterfactual. A second demo shows human-voice detection. This sequence is what proves
the thesis live.


---

# PART IV — METHOD, DATA, AND EXECUTION

<a id="16-data"></a>
## 16. Data Sources — Have, Add, Chase

> The original ACUMEN died because it needed data that does not exist and cannot be
> obtained. This separates what you *have*, what to *add*, and what to *chase*.

### 16.1 Acoustic (you have — all public)

Katsis gunshot (Belize, AudioMoth) — NOTE: a two-stage CNN was already tested on exactly
this Belize data, so your acoustic branch is a *component*, not a novelty; Nieves-Acaron
multi-firearm; Kaggle gunshot; ESC-50 (vehicles, chainsaws); Mozilla Common Voice
Swahili (human voice); Macaulay Library, Xeno-Canto, Elephant Voices (animal calls);
Freesound (ambience).

### 16.2 Spatial / environmental (you have — all public)

GEE (Tsavo terrain, roads, water, vegetation, settlements); GBIF, iNaturalist (species
GPS points); LandDX Kenya-Tanzania (elephant GPS tracks).

### 16.3 New public layers to ADD

| Source | Why | Access |
|---|---|---|
| WorldPop | Human population density — poaching-risk covariate | worldpop.org — free |
| OpenStreetMap | Finer roads, settlements, boundaries | free |
| Protected Planet / WDPA | Exact Tsavo boundary polygons | protectedplanet.net — free |
| MODIS / VIIRS active fire | Human-incursion signal | free via GEE |
| Movebank | More African large-mammal tracks | movebank.org — free |

### 16.4 Poaching-incident data — the honest reality

> Georeferenced poaching incidents are **deliberately withheld** — publishing where
> animals die helps poachers. Confirmed by search: the k4all "public dataset" is a
> *proposal* (future tense), Statista is paywalled aggregate counts, de Knegt / rhino
> papers have restricted data. This is the state of the field, not bad searching.

| Source | What it is | Use |
|---|---|---|
| OpenAfrica CSV / Statista | Aggregate counts, no coordinates | Coarse validation & context only — NEVER training |
| k4all "public poaching dataset" | A *proposal* (Nairobi NP), possibly released since | **Email them** — highest-value 5-minute action |
| Gitahi et al. 2014 Tsavo records | Real georeferenced Tsavo incidents, author-held | Request via Dr. Omondi — the "Branch B" upgrade |
| de Knegt 2021 / rhino 2025 papers | Papers; data restricted | Email authors *with your working prototype* as leverage |

### 16.5 What to ask KWS for (if access opens, via Omondi)

Priority order, framed specifically (vague "poaching data" triggers instant refusal):

1. **Georeferenced Tsavo incident records** — each row: GPS lat/long, date(+time),
   species, outcome (carcass/arrest/snare). The single most valuable thing (= Gitahi).
   With real coordinates the circularity problem dissolves.
2. **Ranger patrol / SMART data** — where rangers went and when. Corrects the bias that
   incidents are only recorded where patrols look. (Also unlocks the causal-deterrence idea.)
3. **Any deployed sensor / acoustic data** — real field audio (which you completely lack).
   Even a little tests whether Belize-trained models work on real Kenyan bush sound.
4. **Historical drought / mortality / census data** — ecosystem baseline.

**How to frame the ask so they say yes:** say exactly which fields and why (research, not
operational); offer to accept it **anonymised or coarsened** (5km grid, not exact
points) — often unlocks a "yes"; show the working prototype; offer something back
(models, maps, code).

**The reality:** everything on this KWS list is data you do NOT have and may not get.
That is precisely why the fusion-honesty cluster is designed to be defensible *without*
it. KWS access is **upside, not a dependency.**

### 16.6 The decisive advantage

N1, N2, N3, lead-time, R3, counterfactuals **do not depend on real poaching incidents to
be defensible.** They are about the system's behaviour and honesty, demonstrable on real
acoustic data + clearly-labelled simulated spatial labels. Real incidents strengthen the
work; their absence does not sink it. The **opposite** of the original ACUMEN.

<a id="17-experimental"></a>
## 17. Experimental Design — Baselines and Ablations

> The part that separates a thesis that passes from one that gets torn apart. From the
> advisor, and correct — use exactly.

### 17.1 Essential baselines (non-negotiable)

| Baseline | Purpose |
|---|---|
| Acoustic-only | Does spatial add value? |
| Spatial-only | Does acoustic add value? |
| Simple unweighted fusion | Does your fusion beat averaging? |
| Logistic-regression fusion | Strong interpretable baseline |
| Random forest / gradient-boosting fusion | Nonlinear fusion baseline |
| Uncalibrated fusion | Value of calibration |
| Calibrated fusion without abstention | Value of abstention separately |
| Calibrated fusion with abstention | Your principal method |
| Single acoustic backbone | Baseline for YAMNet or BirdNET |
| Dual acoustic backbone | Does the second model add value? |

### 17.2 The ablation table — isolate ONE change at a time

| Config | Calibration | Abstention | Cost-aware | Decay |
|---|---|---|---|---|
| A | No | No | No | No |
| B | Yes | No | No | No |
| C | Yes | Yes | No | No |
| D | Yes | Yes | Yes | No |
| E | Yes | Yes | Yes | Yes |

> Prevents the criticism that several changes were added at once and the source of
> improvement is unclear. The single most important experimental discipline.

### 17.3 The two-level evidence separation (keeps you honest)

| Evidence type | Claim you can support |
|---|---|
| Public acoustic data | Acoustic event classification performance |
| Synthetic spatial scenarios | Behaviour of fusion/cost/decay/abstention/lead-time under stated assumptions |
| Real independent poaching incidents | Generalisation to actual poaching risk (FUTURE WORK) |
| Operational ranger data | Practical usefulness / deployment validity (FUTURE WORK) |

Use: "simulation-based methodological evaluation," "proof-of-concept," "under controlled
synthetic scenarios," "not evidence of real-world poaching prevalence," "external
validation remains future work."

### 17.4 Useful expected result shapes

- Abstention: system abstains on 20-30% of ambiguous cases while substantially reducing
  false alarms. **Exact % must come from experiments.**
- `Coverage = non-abstained cases / total cases`. Report performance-vs-coverage curves.

<a id="18-techniques"></a>
## 18. Every Technique Named

### 18.1 Acoustic
YAMNet, BirdNET (backbones); autoencoders (open-world anomaly); CLAP zero-shot;
fine-tuning; **transfer-learning strategies** (feature extraction / partial unfreeze
[recommended] / full fine-tuning; two-phase protocol); **domain adaptation** (data
augmentation with target backgrounds [primary], SpecAugment, domain adversarial training
[advanced]).

### 18.2 Spatial
GEE covariate extraction; gridding; XGBoost (baseline); ConvLSTM (comparison); GBIF
density; seasonal adjustment (dead as novelty); rhino hard-rule override.

### 18.3 Fusion & uncertainty (the core)
Bayesian fusion; **conformal prediction** (distribution-free coverage; dissertation
strength); Platt scaling; isotonic regression; **modality-aware calibration** (the
genuine-novelty candidate); **selective classification / abstention (reject option)**;
**asymmetric loss** (dissertation); temporal decay (exponential/linear/piecewise).

### 18.4 Explanation
SHAP (feature attribution); **counterfactual explanation** (the distinctive novelty).

### 18.5 Agents / simulation
Rule-based agents; Monte Carlo; reinforcement learning; game-theoretic/adversarial
(PAWS-style).

### 18.6 Evaluation metrics
ECE, reliability diagrams, Brier, NLL; precision/recall/F1/AUC-ROC; false alarms per
hour; coverage + performance-vs-coverage; lead-time (mean/median, % early, recall at
horizons, lead-time weighted precision); counterfactual validity/minimality/plausibility;
Alert Severity Calibration Score (yours).

### 18.7 Validation discipline
**Walk-forward / time-ordered cross-validation** (never random split on time series —
prevents leakage of the future into training); **held-out chronological calibration set**
(sized separately for regressor vs classifier — the classifier's is smaller because
positive events are rare, so its intervals are honestly wider).

<a id="19-verification"></a>
## 19. Novelty Verification — How to Actually Check

> **No tool, including any LLM, can certify novelty.** They recall training data or run a
> few searches — neither exhaustive. This is what killed the seasonal-risk claim: Rashidi
> 2016 was never surfaced. The remedy is a pipeline where each tool does its part.

### 19.1 The three-layer pipeline

**Layer 1 — LLMs generate the claim and search terms, not the verdict.**
**Layer 2 — Run queries through LIVE-literature tools:** Google Scholar, Semantic
Scholar (API + citation graph), **Elicit** (searches real papers, extracts findings),
**Consensus** (what the papers say), **Connected Papers** (drop in one paper -> graph of
related work; catches the adjacent paper you'd never keyword-search — would likely have
caught Rashidi), **Research Rabbit**; Scopus / Web of Science if you have access.
**Layer 3 — Trace the citation graph** to catch different-terminology overlaps that
keywords miss.

### 19.2 The decision rule (all three must hold)

Treat as novel only if: (1) keyword search returns nothing doing the same thing, AND
(2) Elicit/Consensus find no paper answering the claim, AND (3) the citation graph shows
a visible gap. If any hits -> repair/narrow. Then **Dr. Omondi** confirms with context no
tool indexes.

### 19.3 Searches for the spine (N1)

`calibrated fusion wildlife poaching acoustic spatial`; `conformal prediction
conservation early warning`; `uncertainty quantification anti-poaching detection`;
`abstention reject option ecological alert system`; `cost-sensitive alerting wildlife
conservation`. Elicit/Consensus: "Has calibrated or abstaining multimodal fusion been
applied to wildlife threat detection?" Connected Papers seeds: PAWS (Xu et al. 2019),
de Knegt 2021.

### 19.4 Searches for counterfactuals

`counterfactual explanations wildlife OR conservation OR poaching alerts`;
`counterfactual explanation anomaly detection alerting`. Elicit/Consensus: "Have
counterfactual explanations been applied to wildlife or conservation alerting?"

### 19.5 The literature matrix (build BEFORE coding)

The single most useful artifact. When every existing paper has gaps in your columns, this
table *is* your novelty proof in one visual.

| Paper | Acoustic? | Spatial? | Multimodal? | Calibration? | Abstention? | Cost? | Decay? | Lead-time? | Counterfactual? | Dataset | Main gap |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PAWS (Xu et al.) | | Y | | partial | | | | | | patrol+geo | predictive, not calibrated |
| Katsis gunshot CNN | Y | | | | | | | | | Belize audio | detection only |
| ZSL/Google YAMNet | Y | | | | | | | | | large audio | screening only |
| Calibrating Multimodal Learning | | | Y | Y | | | | | | general ML | not conservation, not operational |
| Conformal for species distribution | | Y | | Y | | | | | | ecology | not multimodal alerting |
| Conformal for animal ID | | | | Y | partial | | | | | images | not threat alerting |
| **ACUMEN (yours)** | Y | Y | Y | Y | Y | Y | Y | Y | Y | audio+sim | the combination + counterfactuals |

### 19.6 Recommended novelty wording

Avoid "the first." Use "to the best of our knowledge," "to the best of our systematic
search," "an underexplored combination," "limited evidence of."

**Do NOT claim:** "first AI anti-poaching system"; "first multimodal wildlife-monitoring
system"; "first use of satellite data for poaching prediction"; "first use of uncertainty
in conservation"; "first use of YAMNet and BirdNET together"; "accurately predicts real
poaching in Tsavo."

**The defensible combination claim:**
> "Existing conservation systems have separately addressed acoustic gunshot detection,
> spatial poaching-risk prediction, patrol optimisation, and uncertainty modelling.
> However, there is limited evidence of a wildlife-threat alerting framework that
> combines acoustic and spatial evidence with post-hoc confidence calibration, an
> explicit abstention option, asymmetric operational costs, temporal confidence decay,
> lead-time-oriented evaluation, and counterfactual alert explanations. This study
> proposes and evaluates such a framework for the Tsavo ecosystem using public acoustic
> data and clearly labelled simulated spatial scenarios."

### 19.7 The kinds of novelty

A work is novel if it differs from all prior work in at least one of **purpose,
mechanism, or evaluation** — or uniquely combines these, or applies them to a new domain.

> **Combination novelty is the weakest kind.** That is why you want at least ONE genuinely
> new component. Candidates: modality-aware calibration (A); a new cost-aware abstention
> rule (B); the lead-time framework itself (C, possibly easiest); counterfactual
> explanations (strongest lever).

<a id="20-thesis"></a>
## 20. Thesis, Publication, PhD — Honest Assessment

### 20.1 Thesis-worthy?

**Yes** — if focused on calibrated, abstaining alerting and rigorous evaluation, not
overclaiming real poaching prediction. Meets all four MSc criteria (real problem,
rigorous methods, defensible contribution, reproducibility). MSc theses on ML for camera
traps / acoustic monitoring exist at comparable scope. **Honest ceiling:** solid and
defensible, not headline-grabbing. Examiners reward defensible-and-proven over
ambitious-and-hollow.

### 20.2 Publishable?

**Yes, with conditions** — a methods/application paper on trustworthy multimodal alerting.
Venues: Remote Sensing in Ecology and Conservation, Ecological Informatics, Methods in
Ecology and Evolution, Environmental Modelling & Software, AI-for-conservation workshops
(NeurIPS/ICML/ECCV), preprints (arXiv cs.LG/cs.CV/q-bio.QM, EcoEvoRxiv). **Caveat:**
simulation-only methods papers get pushed back — expect the "why believe calibration
without real validation?" fight; may cap at workshop-tier until real data. Needs: clear
gap, rigorous setup (all baselines, transparent simulation + limits), meaningful results,
honest limitations.

### 20.3 PhD-scholarship relevant?

**Yes** — for UQ, AI-for-conservation, bioacoustics, biodiversity monitoring. **But** it
is downstream of actually completing solid experiments. Read the PhD angle as "what
becomes possible IF you execute." Aligned directions exist: WildBotics (EU Horizon), ML
for biodiversity (Zurich/NextBON), bioacoustics + AI (SLU Sweden), UQ/conformal positions.
Maximise it: finish the experiments, produce a preprint, present it, clean GitHub, link to
trustworthy-AI/UQ themes.

### 20.4 Bottom line

Thesis-worthy (conditional on honest framing + novelty check clearing); publishable (as
methods paper, realistically workshop-tier until real data); PhD-relevant (a strong
portfolio piece IF completed and communicated). **All of it depends on building it.** A
working acoustic classifier with real calibration results on day one beats any blueprint.

<a id="21-build"></a>
## 21. Build Sequence and Priorities

### 21.1 Priority order

1. **Spine first** — calibrated, abstaining fusion on real acoustic data.
2. **Supporting experiments** — cost (N2), decay (N3), lead-time metric.
3. **Counterfactuals** — the distinctive novelty.
4. **RL adversary** — only if time remains, as the robustness chapter.

### 21.2 The phased build (blueprint's Week 1-5 + extensions)

| Phase | Build | "Done" looks like |
|---|---|---|
| 1 — Setup + data | Environment, pull acoustic sets, GEE covariates + WorldPop + fire + WDPA, folder + Git | Data on disk, pipeline skeleton runs. "Nothing but setup. No features. No ideas." |
| 2 — Acoustic branch | YAMNet then BirdNET; confusion matrices; 3-config ablation (R3) | One working acoustic classifier. Numbers on paper |
| 3 — Spatial branch | Covariate risk map, CLEARLY-LABELLED simulated incident labels | One working risk map. Tsavo visualised |
| 4 — Fusion + calibration | Combine, then calibration + abstention (N1 spine) | The fusion pipeline exists. One honest P_fused comes out |
| 5 — Cost + decay + lead-time | Cost scenarios (N2), decay shapes (N3), lead-time metric + worked example | The supporting contributions |
| 6 — Counterfactuals | SHAP + minimal-perturbation search, scoped honestly by modality | "What-if" per alert |
| 7 — Dashboard | 4-panel: risk map, audio, fusion, alerts + abstention + counterfactual + lead-time | ACUMEN has a face. You can show it to someone |
| 8 (optional) — RL adversary | RL poacher agents, multiple types, environment frozen before testing | Robustness-under-adversary chapter |
| Parallel | Email k4all; ask Omondi for Gitahi records | Path to the real-data upgrade |

### 21.3 The daily discipline

> "Did I write code yesterday?" Three no's in a row means the thesis is in danger. Every
> new idea goes in a notebook, NOT into the build, until the spine works. The original
> mistake was letting novelty panic override execution. The instruction now: go execute.

### 21.4 System architecture (where every contribution lives)

```
          +------------------------+        +--------------------------+
          |  ACOUSTIC BRANCH        |        |  SPATIAL BRANCH          |
          |  YAMNet + BirdNET       |        |  GEE covariates +        |
          |  -> P_acoustic + conf   |        |  WorldPop + fire + WDPA  |
          |  (R3 ablation here)     |        |  -> P_spatial (per zone) |
          +-----------+-------------+        +------------+-------------+
                      |                                    |
                      +------------------+-----------------+
                                         v
                       +-------------------------------+
                       |  FUSION LAYER  (N1 - spine)   |
                       |  1. combine both signals      |
                       |  2. CALIBRATE the score       |
                       |  3. apply COST weights (N2)   |
                       |  4. apply TIME decay (N3)     |
                       |  5. ABSTAIN if low evidence   |
                       +---------------+---------------+
                                       v
                       +-------------------------------+
                       |  HONEST ALERT OBJECT          |
                       |  { score, calibrated_conf,    |
                       |    interval, action|ABSTAIN,  |
                       |    species, cost_flag, age,   |
                       |    counterfactuals }          |
                       +---------------+---------------+
                                       v
                       +-------------------------------+
                       |  DASHBOARD (4-panel) +        |
                       |  LEAD-TIME METRIC             |
                       +-------------------------------+
```

<a id="22-supervisor"></a>
## 22. Supervisor Input and Key Decisions

### 22.1 The supervisor situation

- **Dr. Evans Omondi** — primary supervisor (requested); published extensively; the
  person to confirm novelty with (has context no tool indexes).
- **Dr. Kennedy Senagi** — co-supervisor.
- (Dr. Henry Muchiri was assigned by Dr. Olukuru at one point; Omondi/Senagi were the
  requested pair.)

### 22.2 What Omondi said (paraphrased)

- Agreed the combined-technologies framing does not hold — seasonal/spatiotemporal
  poaching-risk in Tsavo is already studied extensively.
- Did NOT conclude the area is exhausted.
- Named three still-viable: **acoustic event propagation, multimodal early warning,
  lead-time evaluation** — IF formulated for rigorous validation with available data.
- The condition is the whole point: *can it be formulated so it can be rigorously
  validated with what you have?*

### 22.3 The faculty clarification (changed the bar)

- Judged mainly on **how well you apply the data science skills taught.**
- Novelty required but **bounded — ~60% similarity to existing work acceptable.**
- Lowered the bar from "groundbreaking" to "defensible and well-executed" — exactly what
  the fusion-honesty cluster delivers.

### 22.4 The "build a prototype to get the data" instruction

- To get real data, first **build a prototype with what you have** to convince
  data-holders. Resolves the chicken-and-egg (can't prove without data, can't get data
  without proving). Build on public + simulated data now; the working prototype is the
  artifact to request the restricted georeferenced data. Fits the 60% rule.

### 22.5 Two parallel five-minute actions

1. **Email the k4all group** — was the proposed georeferenced dataset ever released?
2. **Ask Omondi to pursue the Gitahi Tsavo records.**

Either landing turns the prototype into the stronger "validated on real incidents"
version.

<a id="23-warnings"></a>
## 23. The Standing Warnings

1. **Never claim the system predicts real poaching.** The claim is trustworthiness of
   alerts, not correctness about real events.
2. **The synthetic spatial data is the biggest remaining vulnerability.** Keep the
   strongest claims on the REAL acoustic side; keep the spatial side explicitly
   "illustrative."
3. **Circular evaluation is invisible from the inside.** Apply the one-sentence test to
   every result: "Did I make up the answer I'm checking against?"
4. **Smarter agents reduce circularity but do not eliminate it.** The honest claim is
   "robustness under simulated adversaries," never "proof of real poaching."
5. **Freeze the environment before testing.** Tweaking the simulated world until your
   system looks good rigs it again, more subtly.
6. **No LLM can certify novelty — including the ones that helped here.** Run the
   verification pipeline, then confirm with Omondi. The Rashidi miss is the proof.
7. **Counterfactuals are honest on the acoustic side, illustrative on the spatial side.**
8. **Combination novelty is the weakest kind.** Push at least one component (modality-
   aware calibration, the lead-time framework, or counterfactuals) to be genuinely new.
9. **Do not invent one subjective cost table.** Run several cost scenarios.
10. **N2 and N3 are yours but not your novelty.** Present them as sound supporting
    components, never as novel contributions.
11. **Keep positives and negatives drawn the same way** in the simulation (differ only by
    the label) — the blueprint's original different-construction design is the biased/
    circular-evaluation flaw.
12. **The whole thing depends on building it.** Spine on real acoustic data first. Ideas
    go in a notebook until then.

---

---

<a id="24-data-to-complete"></a>
## 24. Data I Need to Complete the Project — and What It Unlocks

> This section answers two questions directly: **what data would make ACUMEN complete**,
> **why**, and **which parts died specifically because that data is missing**. Read it as
> the map between "data I get" and "capability I unlock." It is also the argument you make
> to KWS and dataset holders.

### 24.1 The core principle

ACUMEN has TWO halves. One is fully alive on data you already have; one is crippled by
missing data:

- **Acoustic half — ALIVE.** Real gunshot/sound data exists and is public. Everything on
  this side is honest and provable now.
- **Spatial half — CRIPPLED.** The models can run, but the *incident labels* they need
  are missing, so the spatial side can only be demonstrated on simulated data, never
  validated against reality.

**The single missing ingredient that changes the most is: real georeferenced poaching
incident records.** Almost every dead or crippled part traces back to this one gap.

### 24.2 The master table — what each dataset unlocks

| Data I need | Have it? | What it unlocks | What stays dead/crippled without it |
|---|---|---|---|
| **Georeferenced poaching incidents** (GPS + date + species) for Tsavo | **No** (withheld; = Gitahi 2014) | Real training labels for the spatial model; real validation; non-circular evaluation; genuine spatial-temporal pattern analysis; the "predicts real risk" claim | Spatial model trained only on simulated labels (illustrative); no real validation; circular-evaluation risk; can't claim real prediction |
| **Ranger patrol / SMART data** | **No** (needs KWS) | Corrects detection bias (incidents only recorded where patrols look); enables the **causal deterrence** idea; patrol-recency features | Causal deterrence module DEAD; patrol-recency decay DEAD; detection-bias uncorrected |
| **Real field audio from Tsavo** (deployed sensors) | **No** | Tests whether Belize-trained models transfer to real Kenyan bush; real acoustic validation in-situ | Acoustic transfer only assumed, never tested on real target audio; acoustic localization untested on real recordings |
| **Multi-sensor synchronized audio** (same event, several mics) | **No** | Real acoustic **triangulation / localization**; real **alarm propagation** detection | Acoustic localization stays simulation-only; alarm-propagation DEAD as a real claim |
| **Historical drought / mortality / census** for Tsavo | **Partial/public** | Ecosystem baseline; better seasonal covariates | Weaker environmental context |
| **Live weather feed** | Public API | Detection-reliability (weather awareness) module works live | Weather module stays simulated |
| **Live sensor network telemetry** | **No** | Sensor-network health monitor; real-time operation | Health monitor DEAD; system stays offline/simulated |
| **EarthRanger / live ranger infrastructure** | **No** | Bidirectional feedback loop; tactical response; real deployment | Feedback loop DEAD; tactical engine DEAD; deployment stays conceptual |

### 24.3 The parts that died SPECIFICALLY because of missing data

> These are not dead because they're bad ideas. They're dead because they need data that
> is withheld or that requires a live deployment you don't have. **If the data arrived,
> they would come back to life.** This is the honest "what's blocked and why" list.

| Dead/crippled part | The exact data it needs | Would it revive with that data? |
|---|---|---|
| Spatial model as a *real predictor* (not just illustrative) | Georeferenced incidents (Gitahi/KWS) | **Yes** — becomes real, validatable, non-circular |
| Real (non-circular) evaluation of the spatial side | Georeferenced incidents | **Yes** — the fake-exam problem dissolves |
| Lincoln's Monte Carlo working *properly* (seeded from reality, not assumptions) | Georeferenced incidents | **Yes** — "KDE-anchored Monte Carlo" becomes honest |
| Causal deterrence-aware alerting | Ranger patrol / SMART data | **Yes** — real treatment data makes the causal claim honest |
| Patrol-recency decay module | Ranger patrol data | **Yes** |
| Acoustic triangulation / localization (as a *real* result) | Multi-sensor synchronized field audio | **Yes** — currently simulation-only |
| Alarm-propagation detection (Omondi's named direction) | Multi-sensor synchronized field audio | **Yes** — the reason it's shelved is purely this |
| Acoustic transfer validation (Belize -> Kenya) | Real Tsavo field audio | **Yes** — currently only assumed |
| Bidirectional feedback loop | Live ranger responses over time (EarthRanger) | **Yes** — but needs a real deployment, longest-horizon |
| Sensor network health monitor | Live sensor telemetry | **Yes** — needs a real network |
| Tactical response engine | Road network + live ranger positions | **Partially** — routing is also PAWS territory |
| Proactive deployment / sensor placement (as *real* optimization) | Real incident + ranger data | **Partially** — still overlaps PAWS |

### 24.4 What stays alive WITHOUT any new data (the safe core)

> This is why the thesis is safe regardless of whether KWS ever says yes. None of these
> need the missing data to be defensible:

- Acoustic classifier (real public audio)
- Calibrated + abstaining fusion (N1) — the spine
- Cost-aware alerting (N2), confidence decay (N3) — supporting
- Lead-time metric (proposed + simulated demonstration)
- Dual-backbone ablation (R3)
- Counterfactual explanations (honest on the acoustic side)
- The dashboard
- RL-adversary robustness (optional; simulated by design)

### 24.5 The priority of data requests (what to chase first)

1. **Georeferenced Tsavo incidents (Gitahi/KWS)** — unlocks the MOST (revives the entire
   spatial half + Monte Carlo + real evaluation). Chase via Omondi. Highest value.
2. **Ranger patrol / SMART data** — unlocks causal deterrence + bias correction. Second.
3. **Real Tsavo field audio** — unlocks acoustic transfer validation. Third.
4. **Multi-sensor synchronized audio** — unlocks triangulation + propagation. Fourth
   (hardest to get; may stay future work).
5. Everything else (live weather, telemetry, EarthRanger) — deployment-stage, lowest
   priority for a thesis.

### 24.6 The honest framing for every data request

> "The system runs end-to-end today on public and simulated data. Your [incident records /
> patrol data / field audio] would replace the simulated component, turning [illustrative
> risk / assumed transfer / simulated localization] into validated results. We can accept
> it anonymised or coarsened to a 5km grid. In return we share our trained models, risk
> maps, and code."

---

<a id="25-woo-strategy"></a>
## 25. The Woo-KWS Prototype — Build Strategy

> This is NOT the full thesis. It is the smallest working thing that makes a KWS officer
> think "this is real, and our data would make it complete." A narrower target than the
> thesis.

### 25.1 What convinces a data-holder

They don't care about calibration theory. They care: **does it run, and would our data
obviously slot in?** So the prototype must visibly show a real sound detected, a Tsavo
risk map, the two combining into an alert, and **a visible, labelled empty slot where
their data goes.** The visible gap IS the persuasion — if it looks finished, why would
they help?

### 25.2 The build order (strictly this sequence)

| Build | What | Why this order |
|---|---|---|
| 1 — Acoustic detector | Fine-tune YAMNet on Katsis gunshot + ESC-50; output class + confidence | First because it's the only part on REAL data, so the only part that truly works; and the most visually convincing (a real gunshot lights up) |
| 2 — Tsavo risk map | GEE covariates + WorldPop + fire into a grid; simple risk model on CLEARLY-LABELLED simulated incidents; coloured map | Second because it's the visual centerpiece a KWS officer recognizes instantly — their own park. The "empty slot for your data" lives here |
| 3 — Fusion + honest alert | Combine p_acoustic + p_spatial into one calibrated score that abstains when unsure | Third because it needs 1 and 2 to exist. Even a simple version shows the core idea |
| 4 — Dashboard | Four-panel (risk map, audio, fusion, alert), Streamlit | Last because it's the face you show KWS. The thing in the meeting, on the screen |

**Stop there.** Cost, decay, lead-time, counterfactuals, ablation are thesis work, NOT
woo work. Don't build them for the prototype.

### 25.3 The 90-second KWS demo narrative

> "Here's a real gunshot detected by the acoustic engine. Here's Tsavo with our current
> risk estimate — but notice this risk is driven by *simulated* incidents because we don't
> have real ones. Here's the two combining into an honest alert. Give us your historical
> incident records, and this risk map becomes real instead of simulated."

That sentence is the entire pitch. The prototype exists to make it concrete.

### 25.4 The caution

Don't over-build. "This clearly works and clearly needs our data" beats "this looks
finished." Keep it honest, keep it simple. The visible simulated-data slot is the point.

### 25.5 How this connects to the full thesis

The woo prototype (Builds 1-4) IS the first four phases of the thesis build (Section 21).
Nothing is wasted. After the woo prototype, you continue with cost/decay/lead-time,
counterfactuals, and the ablation to complete the thesis — whether or not KWS data ever
arrives. If it arrives, you revive the spatial half (Section 24.3). If not, the safe core
(Section 24.4) still stands as a complete thesis.

---

---

<a id="26-full-phased-plan"></a>
## 26. The Full Phased Build Plan — With "Where Each Addition Slots In"

> This is the master build plan. Every phase says: **what you build**, **what it produces**,
> and for later phases, **exactly where the new piece attaches to what already exists and
> why.** The rule throughout: you are always *adding onto a running system*, never building
> a new disconnected thing. If a phase's addition doesn't attach to something already
> built, it doesn't belong yet.
>
> **Two tracks run in parallel:** the WOO track (Phases 1-4, the prototype that gets you
> KWS data) and the THESIS track (Phases 5+, which complete the contribution). Phases 1-4
> serve both — nothing is wasted.

### 26.1 The dependency spine (read this first)

Everything hangs off this chain. A phase can only be built once the thing it attaches to
exists:

```
DATA  ->  ACOUSTIC MODEL  ->  \
                               FUSION (the spine)  ->  ALERT OBJECT  ->  DASHBOARD
DATA  ->  SPATIAL MODEL   ->  /                            |
                                                           +-- everything later attaches HERE
                                                               (to the alert object / fusion)
```

**Key insight for "where do I add things":** almost every later addition attaches to
**the fusion layer** or **the alert object**. The fusion layer is where processing
happens; the alert object is what comes out. Cost, decay, abstention, counterfactuals —
all of them read from or write to these two places. That is why the spine must exist
first: it is the socket everything else plugs into.

---

## PHASE 1 — Foundation (Setup + Data)

**Track:** WOO + THESIS (shared)
**Goal:** a running skeleton with all data on disk. No intelligence yet.

**Build:**
- Project folder + Git repo (structure: `core.py`, `dashboard.py`, `data/`, `models/`,
  `acoustic/`, `spatial/`, `fusion/`)
- Environment (Python, dependencies)
- Pull ALL acoustic datasets (Katsis, ESC-50, Xeno-Canto, Macaulay, Elephant Voices,
  Freesound, Mozilla Swahili)
- Pull ALL spatial layers into GEE: terrain, roads, water, vegetation, settlements +
  WorldPop + MODIS fire + WDPA boundary

**Produces:** data on disk, empty pipeline that runs end-to-end doing nothing.

**"Done":** you can run `core.py` and it loads data without crashing. "Nothing but setup.
No features. No ideas."

**Where later things attach:** this phase creates the *sockets* — the folder structure and
the empty pipeline stages that Phases 2+ fill in.

---

## PHASE 2 — Acoustic Branch (the first REAL, working part)

**Track:** WOO + THESIS
**Goal:** a real sound classifier that works on real data.
**Attaches to:** the `acoustic/` stage of the Phase 1 pipeline.

**Build:**
- Fine-tune YAMNet on gunshot + environmental data -> `p_acoustic` + `c_acoustic`
- Add BirdNET as second backbone
- Confusion matrices
- **R3 ablation** (YAMNet-only vs BirdNET-only vs both)

**Produces:** `p_acoustic` (threat probability) and `c_acoustic` (confidence) per sound.

**"Done":** one working acoustic classifier. Real numbers on paper. A real gunshot is
correctly flagged.

**Why first:** it's the ONLY part on real data, so the only part that truly *works*, and
the most visually convincing for KWS.

---

## PHASE 3 — Spatial Branch (the risk map, with the visible data-gap)

**Track:** WOO + THESIS
**Goal:** a Tsavo risk map. Runs on simulated incident labels, clearly marked.
**Attaches to:** the `spatial/` stage of the Phase 1 pipeline.

**Build:**
- Grid Tsavo; extract each covariate into the grid
- Simulate incident labels (CLEARLY LABELLED "SIMULATED — awaiting real records")
- Train a simple risk model (XGBoost baseline) -> `p_spatial` + `c_spatial` per zone
- Render a coloured risk map

**Produces:** `p_spatial` (risk per zone) and a visible map.

**"Done":** one working risk map. Tsavo visualised. The "your data goes here" slot is
visible.

**CAUTION (from Section 13):** draw simulated positives and negatives the SAME way,
differing only by the label — never by different constructions (that's the circular/biased
flaw).

---

## PHASE 4 — Fusion + Honest Alert (THE SPINE — the socket for everything later)

**Track:** WOO + THESIS
**Goal:** combine both branches into ONE honest, calibrated alert.
**Attaches to:** takes `p_acoustic`/`c_acoustic` from Phase 2 AND `p_spatial`/`c_spatial`
from Phase 3. This is where the two branches MEET.

**Build:**
- Fusion function `g(p_audio, p_spatial, c_audio, c_spatial, m)`
- Calibration step (conformal / Platt / isotonic) on a held-out set -> honest confidence
- Abstention band -> returns "I don't know" in the murky middle
- Emit the **alert object**: `{ score, calibrated_conf, interval, action|ABSTAIN,
  species, age }`

**Produces:** the calibrated, abstaining alert. The N1 spine. **The alert object — which
becomes the attachment point for every later phase.**

**"Done":** the fusion pipeline exists. One honest `P_fused` comes out (or it abstains).

**WHY THIS IS THE CRITICAL PHASE:** everything after this **attaches to the fusion layer
or the alert object.** Cost multiplies the score here. Decay reduces it here.
Counterfactuals explain it here. The dashboard displays it. Until this socket exists,
nothing later can plug in. This is the end of the WOO prototype.

---

> ### >>> END OF WOO PROTOTYPE <<<
> Phases 1-4 + a basic dashboard (Phase 7's minimal version) = the artifact you show KWS.
> Stop here for the woo. Everything below completes the THESIS.

---

## PHASE 5 — Supporting Decision-Rules (Cost + Decay)

**Track:** THESIS
**Goal:** make the alert operationally smart.
**Attaches to:** the FUSION LAYER, specifically *after* the calibrated score is produced
but *before* the final alert decision. These are post-processing steps on the output.

**Build & WHERE each attaches:**

| Addition | Attaches to | How it plugs in | Why here |
|---|---|---|---|
| **Cost-aware alerting (N2)** | The calibrated score, inside fusion, at the decision step | Multiply/threshold the calibrated `p` by cost weights: alert if `p > C_false/(C_miss+C_false)`. Add `cost_flag` to the alert object | Cost only makes sense AFTER you have an honest probability (Phase 4). It changes the *decision*, not the probability |
| **Cost scenarios** | The N2 rule | Run the same rule under balanced/conservation/critical/operational cost tables; record how the threshold moves | Sensitivity analysis needs the N2 rule to exist first |
| **Confidence decay (N3)** | The alert object's `age` field + the score | Apply `p_t = p_0 * exp(-lambda*delta_t)` using the detection timestamp; compare decay shapes | Decay acts on an existing alert as it ages — needs the alert object (Phase 4) |

**Produces:** alerts that weigh errors by cost and fade as they age.

**"Done":** the supporting contributions work; you can show threshold-vs-cost tables and
decay curves.

**NOTE:** N2 and N3 are YOURS but are SUPPORTING, not novelty (Section 5). Present as
sound components, not novel claims.

---

## PHASE 6 — Lead-Time Metric (evaluation, not a system part)

**Track:** THESIS
**Goal:** define and demonstrate the warning-time yardstick.
**Attaches to:** the EVALUATION layer, not the running system. It reads alert timestamps
vs (simulated) incident timestamps.

**Build & WHERE:**
- Define `L_i = t_i - t_first_alert_i`
- Compute mean/median lead time, % early-alerted, **recall at >=5/15/30/60 min horizons**,
  lead-time weighted precision
- Worked example on the simulated scenario

**How it plugs in:** it consumes the alert stream (Phase 4) and the simulated incident
timeline (Phase 3). It does not change the system — it *measures* it.

**Produces:** the lead-time evaluation. A **novel** contribution (metrics don't exist in
wildlife alerting).

**"Done":** you can report warning-time metrics and show they reveal what accuracy hides.

**Honest scope:** proposed metric + simulated demonstration only. No real number without
real incident timestamps.

---

## PHASE 7 — Dashboard (the face — displays everything built so far)

**Track:** WOO (minimal version) + THESIS (full version)
**Goal:** the four-panel interface.
**Attaches to:** reads from the alert object (Phase 4) and every field added since.

**Build & WHERE each panel reads from:**

| Panel | Reads from | Shows |
|---|---|---|
| TOP-LEFT — Risk map | Phase 3 (`p_spatial`) | Tsavo zones coloured by risk |
| TOP-RIGHT — Audio panel | Phase 2 (`p_acoustic`) | Live sound detection |
| BOTTOM-LEFT — Fusion panel | Phase 4 (fusion) | How the two combine into the calibrated score |
| BOTTOM-RIGHT — Alert panel | Phase 4 alert object + Phase 5 fields | The alert, with abstention, cost_flag, age |
| (Phase 8+) Counterfactual display | Phase 8 | The "what-if" per alert |
| (Phase 6) Lead-time view | Phase 6 | Warning-time before simulated incidents |

**Produces:** ACUMEN has a face. You can show it to someone.

**"Done":** the four panels render real data from the pipeline.

**Note:** a MINIMAL version of this (just the four panels showing Phases 1-4) is what the
WOO prototype needs. The FULL version adds the counterfactual and lead-time views once
those phases exist.

---

## PHASE 8 — Counterfactual Explanations (the distinctive novelty)

**Track:** THESIS
**Goal:** for each alert, explain what would flip it.
**Attaches to:** the alert object (Phase 4) + the fusion function (Phase 4). It reads the
features that produced the alert and searches for minimal changes.

**Build & WHERE:**
- SHAP on the fusion function -> top-k influential features
- Minimal-perturbation search: smallest change to flip decision or cross a threshold
  (`min ||x - x'|| + lambda*I[decision changes]`)
- Add `counterfactuals` to the alert object
- Add the counterfactual panel to the dashboard (Phase 7)

**How it plugs in:** it wraps the EXISTING fusion function — it doesn't need a new model.
It asks "what input change flips THIS alert." So it needs the fusion (Phase 4) and the
alert object to exist.

**Produces:** "what-if" explanations. A **novel capability** no wildlife system has.

**"Done":** each alert carries a minimal, valid counterfactual.

**CRITICAL SCOPING (Section 8.5):** honest on the ACOUSTIC side (real data), illustrative
on the SPATIAL side (simulated). State the split, or it becomes circular evaluation in a
new costume.

---

## PHASE 9 — RL Adversary Robustness (optional, last)

**Track:** THESIS (optional)
**Goal:** stress-test the method against an adaptive adversary.
**Attaches to:** the SIMULATION layer (Phase 3's incident generation) — it replaces
hand-coded incidents with agent-generated ones, then feeds the SAME evaluation pipeline.

**Build & WHERE:**
- RL poacher agent(s) in the simulated environment
- Multiple adversary types (rule-based + RL A + RL B + optional game-theoretic)
- **Freeze the environment before testing**
- Run the WHOLE existing evaluation (calibration, abstention, cost, lead-time,
  counterfactuals) against each adversary

**How it plugs in:** it doesn't change the system — it changes the *incidents the system is
tested against*. Everything downstream (Phases 4-8) runs unchanged; only the input threat
patterns differ.

**Produces:** a robustness-under-adversary chapter.

**"Done":** you can show the method holds (or degrades gracefully) across multiple
adversaries.

**Honest claim:** "robustness under simulated adversaries," never "proof of real poaching."
RL is fiddly — only if time remains, after the spine and novelty are solid.

---

## PHASE 10+ — Real-Data Revival (IF KWS/data arrives)

**Track:** THESIS UPGRADE (data-dependent)
**Goal:** turn illustrative spatial results into validated ones.
**Attaches to:** replaces Phase 3's SIMULATED labels with REAL ones — everything
downstream automatically becomes real.

**What each dataset revives, and WHERE it plugs in (from Section 24):**

| If this data arrives | Plug it in at | What revives |
|---|---|---|
| Georeferenced Tsavo incidents | Phase 3 (replace simulated labels) | Spatial model becomes a REAL predictor; real (non-circular) evaluation; Monte Carlo seeded from reality; counterfactuals become real on the spatial side too |
| Ranger patrol / SMART data | New module attached to Phase 3 + Phase 5 | Causal deterrence alerting; patrol-recency decay; detection-bias correction |
| Real Tsavo field audio | Phase 2 (validation set) | Acoustic transfer validated (Belize -> Kenya) |
| Multi-sensor synchronized audio | New module attached to Phase 2 | Acoustic triangulation/localization; alarm-propagation (Omondi's direction) |
| Live weather feed | New module attached to Phase 4 | Detection-reliability (weather awareness) |
| Live sensor telemetry / EarthRanger | New modules attached to Phase 4 + dashboard | Sensor-health monitor; bidirectional feedback loop; tactical response |

**The key point:** because the system was built with a clean SIMULATED-label socket at
Phase 3, real data plugs into that ONE socket and everything downstream upgrades
automatically. You don't rebuild — you swap the labels and re-run.

---

### 26.2 The phase-to-track summary

| Phase | WOO? | THESIS? | Novelty tier | Attaches to |
|---|---|---|---|---|
| 1 Foundation | Yes | Yes | — | (creates sockets) |
| 2 Acoustic | Yes | Yes | R3 ablation | Phase 1 acoustic stage |
| 3 Spatial | Yes | Yes | — | Phase 1 spatial stage |
| 4 Fusion + calibration | Yes | Yes | **N1 spine (novel)** | Phases 2 + 3 |
| 5 Cost + decay | No | Yes | Supporting | Fusion layer |
| 6 Lead-time | No | Yes | **Novel** | Evaluation layer |
| 7 Dashboard | Minimal | Full | — | Alert object |
| 8 Counterfactuals | No | Yes | **Novel capability** | Fusion + alert object |
| 9 RL adversary | No | Optional | Robustness | Simulation layer |
| 10+ Real-data revival | No | Upgrade | Validation | Phase 3 socket |

### 26.3 The one rule that governs all phasing

> **You are always adding onto a running system, never building a new disconnected thing.**
> Before building anything in a later phase, name what it attaches to. If it doesn't
> attach to something already built (a branch, the fusion layer, the alert object, the
> evaluation, or the Phase 3 label socket), it is not ready to be built yet. Put it in the
> notebook and keep going on the spine.

---

---

<a id="27-build-spec"></a>
## 27. Build Specification for an AI Coding Partner (Claude Code)

> **Purpose of this section.** The rest of this document is *strategy and reasoning* — the
> what and the why. This section adds the *how* at a level a coding partner needs:
> environment, data schemas, module contracts, and the exact order to build in. It does
> NOT replace your judgement — you still approve tech choices and steer phase by phase —
> but it removes the biggest sources of drift.
>
> **HOW TO USE THIS WITH CLAUDE CODE (read this first):**
> 1. Give Claude Code this whole file. Tell it: *"Read Section 26 (phases) and Section 27
>    (build spec) before writing any code. Build strictly phase by phase. Do not build a
>    later phase until the thing it attaches to exists."*
> 2. Before each phase, tell it: *"State what you're about to build, what libraries you'll
>    use, and what you're assuming. Wait for my approval."* Check its answer against this
>    file. This catches drift early — the same discipline this document preaches.
> 3. Hold the honesty line: whenever it touches spatial labels or evaluation, remind it
>    *"real vs simulated must stay separate and labelled; no shortcut where the class is
>    predictable from the data source."*

### 27.1 Environment and stack (the defaults to propose)

> These are sensible defaults. Claude Code may suggest alternatives; you decide. Stated so
> there's a baseline instead of an open question.

| Concern | Default choice | Note |
|---|---|---|
| Language | Python 3.11 | |
| Acoustic models | TensorFlow / TF-Hub for YAMNet; BirdNET via its Python package | YAMNet is a TF-Hub model; keep TF for it |
| Spatial / EO | `earthengine-api` (GEE Python) + `geemap` for viz | Auth via a Google account with GEE enabled |
| Tabular model | XGBoost (spatial risk baseline) | ConvLSTM only as an optional comparison |
| Calibration | `scikit-learn` (Platt/isotonic) + a conformal library (e.g. MAPIE) | Conformal is the dissertation strength |
| Explanations | `shap` | For counterfactuals |
| Dashboard | Streamlit (fast) or pydeck for 3D map | Streamlit for the woo prototype |
| Data handling | pandas + numpy; audio via librosa/soundfile | |
| Experiment tracking | MLflow (local) | Log every run, param, metric |
| Env management | conda or venv + `requirements.txt` | Pin versions once it works |

### 27.2 The repository structure (create this in Phase 1)

```
acumen/
├── core.py                  # central controller: runs the full pipeline end-to-end
├── dashboard.py             # the Streamlit 4-panel dashboard
├── config.yaml              # all paths, thresholds, cost tables, decay lambda
├── requirements.txt
├── data/
│   ├── acoustic/            # raw audio, organised by class
│   ├── spatial/             # GEE exports, covariate grids
│   └── simulated/           # simulated incident labels (CLEARLY separate)
├── acoustic/
│   ├── ingest.py            # load + preprocess audio, add `source` column
│   ├── train.py             # fine-tune YAMNet / BirdNET
│   ├── predict.py           # -> p_acoustic, c_acoustic
│   └── ablation.py          # R3: yamnet-only vs birdnet-only vs both
├── spatial/
│   ├── extract.py           # pull GEE covariates into a grid
│   ├── simulate.py          # generate simulated incidents (positives & negatives SAME way)
│   ├── train.py             # XGBoost risk model
│   └── predict.py           # -> p_spatial, c_spatial per zone
├── fusion/
│   ├── fuse.py              # g(p_audio, p_spatial, c_audio, c_spatial, m)
│   ├── calibrate.py         # conformal / Platt / isotonic on held-out set
│   ├── abstain.py           # murky-middle -> ABSTAIN
│   ├── cost.py              # N2: cost-threshold decision + scenarios
│   └── decay.py             # N3: confidence decay by age
├── explain/
│   └── counterfactual.py    # SHAP + minimal-perturbation search
├── evaluate/
│   ├── metrics.py           # ECE, Brier, reliability, coverage, etc.
│   ├── leadtime.py          # lead-time metric + horizons
│   └── ablation_table.py    # the A–E config table
├── agents/                  # OPTIONAL, Phase 9
│   ├── environment.py       # simulated Tsavo world (frozen before testing)
│   └── rl_agent.py          # RL poacher (only if time remains)
└── outputs/                 # results, figures, logs, saved models
```

### 27.3 The data contract (how data flows between modules)

> This is the single most drift-prone thing and the file previously lacked it. Define
> these shapes so every module agrees.

**Acoustic record (one row per sound clip):**

> **⚠ SUPERSEDED 2026-09-19.** The block below is the contract as designed,
> before any audio was processed. **The real contract is whatever
> `notebooks/02_acoustic_preparation.ipynb` §8 writes to
> `outputs/prep/manifest.parquet`**, restated in `acoustic/ingest.py`. Four
> things changed on contact with the data:
>
> | Designed | Actual | Why |
> |---|---|---|
> | `source` (the dataset folder) | **`rig`** (the physical recorder) | folder predicts class perfectly — a 100% tautology. Rig collapses folders sharing a recorder and gives the honest 86.9% (F-02). **The field called "anti-shortcut" here *was* the shortcut.** |
> | `true_label`, `audio_path` | `cls`, `path` / `clip_path` | naming only |
> | **6 classes** (`voice`, `animal`) | **7 classes** — `human_voice`, `animal_distress`, `animal_normal` | D-09: distress is the threat evidence, normal is not. Merging them discards the distinction the system exists to make |
> | 3 splits | **4** — plus `test_crossdomain` | D-03 (band-limited is train-only) and D-15 (Vietnam is the cross-region test) collide on 547 clips; D-24 resolves it |
>
> Also added: `band_limited` (D-03), `centre` (onset, F-05), `win` (window
> index). `timestamp` is **not** carried — file mtime orders the chronological
> calibration hold-out (D-05) and is then dropped, because it describes the
> download, not the recording.

```
{
  clip_id: str,
  source: str,          # WHICH dataset (katsis/esc50/...) — REQUIRED (anti-shortcut)
  audio_path: str,
  true_label: str,      # gunshot / vehicle / chainsaw / voice / animal / ambience
  split: str,           # train / calib / test  (de-duplicated across sources first)
  p_acoustic: float,    # filled by predict.py
  c_acoustic: float,
  timestamp: datetime   # detection time (for decay)
}
```

**Spatial zone record (one row per grid zone per time step):**

```
{
  zone_id: str,
  lat: float, lon: float,
  ndvi: float, elevation: float, dist_road: float, dist_water: float,
  dist_settlement: float, population: float, fire_count: int,
  in_protected_area: bool,
  incident_label: int,       # SIMULATED (0/1) — flagged as simulated in `label_source`
  label_source: str,         # "SIMULATED" or "REAL" — NEVER blank
  p_spatial: float,          # filled by predict.py
  c_spatial: float
}
```

**Alert object (the output — the socket everything attaches to):**

```
{
  alert_id: str,
  zone_id: str,
  timestamp: datetime,
  p_acoustic: float, p_spatial: float,
  m_missing: str,            # which modality (if any) is missing/unreliable
  p_calibrated: float,       # after fusion + calibration
  confidence_interval: [lo, hi],
  action: str,               # ALERT / NO_ALERT / ABSTAIN
  species: str,              # drives cost
  cost_flag: str,            # which cost scenario triggered
  age_minutes: float,        # for decay
  p_decayed: float,          # after N3
  counterfactuals: [ ... ],  # filled by explain/ in Phase 8
  evidence_is_real: bool     # TRUE only if spatial label_source == REAL
}
```

> **The `source`, `label_source`, and `evidence_is_real` fields are non-negotiable.** They
> are what keep real and simulated separate and what prevent the shortcut trap. Every
> module must preserve them.

### 27.4 Module contracts (input -> output per module)

| Module | Input | Output | Phase |
|---|---|---|---|
| `acoustic/ingest.py` | raw audio files | acoustic records (with `source`, `split`) | 1-2 |
| `acoustic/train.py` | acoustic records (train split) | saved YAMNet/BirdNET models | 2 |
| `acoustic/predict.py` | acoustic records + models | records with `p_acoustic`, `c_acoustic` | 2 |
| `spatial/extract.py` | GEE + zone grid | zone records (covariates filled) | 3 |
| `spatial/simulate.py` | zone grid | zone records with SIMULATED `incident_label` | 3 |
| `spatial/train.py` | zone records (train) | saved XGBoost model | 3 |
| `spatial/predict.py` | zone records + model | records with `p_spatial`, `c_spatial` | 3 |
| `fusion/fuse.py` | p_acoustic + p_spatial + confidences | raw fused score | 4 |
| `fusion/calibrate.py` | fused score + held-out calib set | `p_calibrated` + interval | 4 |
| `fusion/abstain.py` | `p_calibrated` | action incl. ABSTAIN | 4 |
| `fusion/cost.py` | `p_calibrated` + species + cost table | cost-adjusted decision + `cost_flag` | 5 |
| `fusion/decay.py` | alert + `age_minutes` | `p_decayed` | 5 |
| `evaluate/leadtime.py` | alert stream + simulated incident timeline | lead-time metrics | 6 |
| `explain/counterfactual.py` | alert + fusion function + features | `counterfactuals` | 8 |
| `agents/*` | simulated environment | agent-generated incidents (replace simulate.py output) | 9 |

### 27.5 The critical build-order rules (state these to Claude Code verbatim)

1. **Never build a later module before the one it takes input from exists.** Check the
   Phase column above.
2. **The alert object schema (27.3) is fixed early and never broken.** Later phases ADD
   fields, never rename or remove them.
3. **`source` and `label_source` are added at ingestion and preserved everywhere.** No
   module may drop them.
4. **Positives and negatives in `simulate.py` are drawn the SAME way**, differing only by
   the label. (Prevents the biased-evaluation flaw.)
5. **De-duplicate across acoustic sources BEFORE assigning train/calib/test splits.**
   (Prevents leakage.)
6. **The calibration set is held out chronologically and never trained on.**
7. **Real and simulated data never merge into one undifferentiated table.**

### 27.6 What Claude Code should ask YOU (not assume)

> Tell Claude Code: "For each of these, ask me — do not decide silently."

- Which exact firearm/environment mix goes into the merged gunshot set (affects the
  anti-shortcut balance)
- The cost values for each scenario (you define these from literature)
- The decay rate `lambda` and the abstention band thresholds (these are research choices)
- The grid resolution for Tsavo (affects compute and realism)
- Whether to include the CANDIDATE seasonal covariates (CHIRPS/SEAS5) or keep it minimal
- Whether to attempt Phase 9 (RL) at all

### 27.7 The honest limit of this spec

> Even with all the above, this is not a guarantee of a perfect build. It removes the
> biggest drift sources (structure, schemas, contracts, order) but leaves the genuinely
> judgement-dependent decisions with you, where they belong. A thesis must be something
> YOU can defend, which means YOU make the real choices. Use this spec to make Claude Code
> an aligned, informed partner — then steer it phase by phase. The document is ready; the
> value now comes from opening Phase 1 and writing the first code.

---

<a id="appendix-a"></a>
## Appendix A — One-Paragraph Summary (for reuse)

> ACUMEN is a calibrated, abstaining multimodal wildlife-threat alerting framework for the
> Tsavo ecosystem. It fuses acoustic evidence (YAMNet + BirdNET on real public audio) with
> satellite-derived spatial risk (GEE covariates with clearly-labelled simulated incident
> scenarios), then produces threat scores whose stated confidence matches empirical
> correctness, abstains under weak evidence, weights alerts by asymmetric operational and
> species-specific costs, decays confidence for stale detections, and generates
> counterfactual "what-if" explanations for each alert. It is evaluated with calibration
> metrics, coverage-vs-performance curves, cost sensitivity scenarios, a proposed
> lead-time metric, a one-change-at-a-time ablation, and optionally robustness under
> adaptive RL adversaries. It does not claim to predict real poaching — the contribution is
> trustworthy, honest alerting, demonstrated on public and clearly-simulated data, with
> real-incident validation positioned as the upgrade the working prototype is built to
> unlock.

<a id="appendix-b"></a>
## Appendix B — What Died, In One Place

Multimodal-system-as-novelty; first-GEE-for-Tsavo; bidirectional feedback loop;
zero-hardware-as-contribution; seasonal-risk (Rashidi 2016); quantum extensions;
Kenya-as-novelty; causal deterrence (unless real SMART data); continual learning (wrong
shape); acoustic propagation as a literal real-detection claim; Proactive Deployment
Engine / patrol routes as real optimization (PAWS territory); any "first ever" wording;
any claim of real poaching prediction.

<a id="appendix-c"></a>
## Appendix C — The Reasoning Patterns Worth Keeping

- **Work forward from the data you have, not backward from an exciting idea.**
- **The difference between honest and circular is the label, not the code.**
- **Reality writing the answer key is what makes a test mean something.** Real audio = real
  answers; invented incidents = invented answers.
- **Defensible-and-proven beats ambitious-and-hollow** in every defense.
- **Novelty is a specific gap you fill, not 100% new ingredients.** Claim the gap precisely
  and hedge the wording.
- **Ownership and novelty are different questions.** Where an idea came from never decides
  its novelty; only the literature does.
- **A thesis is ~90% established technique plus a small novel core.** That is normal and
  required, not a weakness.
- **Build first, theorise second.** Results are the only currency that converts to thesis,
  paper, and PhD.

---

<a id="appendix-d"></a>
## Appendix D — Complete Dataset Register (Every Source, Nothing Lost)

> Every data source ever mentioned for ACUMEN, tagged by role. **CORE** = use it, it's in
> the build. **CANDIDATE** = optional covariate/source you listed, use if useful.
> **ACCESS-ROUTE** = an organisation/system you request restricted data *from*, not a
> dataset itself. **CONTEXT** = an existing system to compare against, not a data source.

### D.1 Acoustic datasets

| Dataset | Role | What it provides | Access |
|---|---|---|---|
| Katsis gunshot (Belize, AudioMoth) | **CORE** | Real gunshot recordings (primary threat sound) | Public |
| Nieves-Acaron multi-firearm | **CORE** | Multiple firearm types (gun variety) | Public |
| Kaggle gunshot set | **CORE** | Extra gunshot examples | Public (Kaggle) |
| ESC-50 | **CORE** | Environmental sounds: vehicles, chainsaws, etc. | Public |
| Mozilla Common Voice (Swahili) | **CORE** | Human voice (authorised vs intruder detection) | Public |
| Macaulay Library | **CORE** | Wildlife audio, many species | Public (Cornell) |
| Xeno-Canto | **CORE** | Bulk bird/animal calls, East African species | Public API |
| Elephant Voices | **CORE** | Elephant call library | Public |
| Freesound | **CORE** | Savanna ambience (for noise-robustness) | Public (CC) |
| Rainforest Connection / RFCx | **CANDIDATE + CONTEXT** | Real rainforest acoustic data; also a comparable existing system | Platform — partial access |

### D.2 Spatial / environmental datasets

| Dataset | Role | What it provides | Access |
|---|---|---|---|
| Google Earth Engine (Sentinel-2, Landsat) | **CORE** | NDVI, vegetation, imagery for Tsavo | Public (GEE) |
| SRTM (via GEE) | **CORE** | Terrain / elevation / slope | Public (GEE) |
| OpenStreetMap | **CORE** (added) | Roads, settlements, boundaries (fine detail) | Public |
| WorldPop | **CORE** (added) | Human population density | worldpop.org — free |
| MODIS / VIIRS active fire (via GEE) | **CORE** (added) | Fire = human-incursion signal | Public (GEE) |
| Protected Planet / WDPA | **CORE** (added) | Exact Tsavo boundary polygons | protectedplanet.net — free |
| GBIF | **CORE** | Species occurrence GPS points | Public API |
| iNaturalist (Kenya) | **CORE** | Crowd-sourced species observations | Public |
| LandDX Kenya-Tanzania | **CORE** | Elephant GPS movement tracks | Public |
| Movebank | **CORE** (added) | Large open animal-tracking archive | movebank.org — free |
| Wildwatch Kenya | **CANDIDATE** | Zooniverse citizen-science Kenya wildlife observations | Public (Zooniverse) |
| CHIRPS | **CANDIDATE** | Rainfall estimates (seasonal covariate) | Public (used in MalishaAI) |
| SEAS5 (ECMWF) | **CANDIDATE** | Seasonal rainfall forecast | Copernicus CDS |
| ENSO / ONI index | **CANDIDATE** | El Niño index (seasonal driver) | NOAA — public |

> **Note on the CANDIDATE spatial layers (CHIRPS, SEAS5, ENSO, Wildwatch):** these feed
> the *seasonal* side of the risk model. Remember seasonal risk itself is DEAD as a
> novelty claim (Rashidi 2016 overlap) — so use these only as ordinary covariates that
> improve the map, never as a novelty. They are optional; the CORE layers are enough.

### D.3 Poaching-incident data (the withheld / restricted tier)

| Source | Role | Reality | Use |
|---|---|---|---|
| OpenAfrica poaching CSV | **CONTEXT** | Aggregate counts, no coordinates | Coarse validation only — NEVER training |
| Statista Kenya poaching | **CONTEXT** | Paywalled aggregate counts | Context only |
| k4all "public poaching dataset" | **ACCESS-ROUTE** | A *proposal*, possibly released since | Email them — highest-value 5-min action |
| Gitahi et al. 2014 Tsavo records | **ACCESS-ROUTE** | Real georeferenced Tsavo incidents, author-held | Request via Omondi — the key unlock |
| de Knegt 2021 / rhino 2025 papers | **ACCESS-ROUTE** | Papers; data restricted | Email authors with the prototype |

### D.4 Access-routes and existing systems (request data FROM / compare AGAINST)

| Name | Role | What it could give you / why it matters |
|---|---|---|
| KWS (Kenya Wildlife Service) | **ACCESS-ROUTE** | Georeferenced incidents, patrol/SMART data, field audio — via Omondi |
| SMART | **ACCESS-ROUTE** | Ranger patrol records (the patrol-data unlock) |
| EarthRanger (Vulcan/Allen) | **ACCESS-ROUTE + CONTEXT** | Live ranger infrastructure; also a system to compare against |
| Instant Detect 2.0 (ZSL) | **CONTEXT** | Deployed acoustic+camera system in Kenya — proves Kenya is not an empty gap |
| PAWS | **CONTEXT** | The main spatial-risk/patrol baseline to position against |
| Rainforest Connection / RFCx | **CONTEXT** | Acoustic-monitoring comparator |

### D.5 The one-line summary

- **Build from the CORE rows** — they are all public and sufficient for the whole thesis.
- **CANDIDATE rows** are optional covariates (mostly seasonal) — add only if they improve
  the map; never claim novelty from them.
- **ACCESS-ROUTE rows** are what the woo-prototype is *for* — you request these to upgrade
  the spatial half from simulated to real.
- **CONTEXT rows** go in your literature review / comparison, not your data pipeline.

---

<a id="appendix-e"></a>
## Appendix E — Merging Similar Datasets: When It Helps and When It Poisons

> A real technical question: several datasets look similar (e.g. three different gunshot
> sets). Do you merge them? **Sometimes yes, sometimes it poisons your data.** The answer
> depends on WHY they're similar and HOW you merge. Get this wrong and you silently wreck
> your results.

### E.1 The short rule

**Merge datasets that are the same KIND of thing recorded in DIFFERENT conditions. Do NOT
naively merge datasets that differ in ways your model could learn as a shortcut.** And
**never let one merged source secretly dominate.**

### E.2 When merging HELPS (do it)

Merging is good when the datasets are the same target class recorded under *different
conditions*, because that teaches the model to generalise:

- Three gunshot datasets (Katsis Belize + Nieves-Acaron + Kaggle) → merging is GOOD.
  Different firearms, different environments, different recording gear. The model learns
  "gunshot" robustly instead of memorising one dataset's quirks.
- Multiple animal-call sources (Macaulay + Xeno-Canto + Elephant Voices) → GOOD. More
  species coverage, more recording variety.

The benefit: **more variety = better generalisation.** This is the whole reason to merge.

### E.3 When merging POISONS (the traps)

**Trap 1 — The shortcut / bias trap (the dangerous one).**
If your "gunshot" clips all come from Dataset A (recorded in a rainforest) and your
"not-gunshot" clips all come from Dataset B (recorded in a savanna), the model can cheat.
Instead of learning "what a gunshot sounds like," it learns "rainforest = gunshot, savanna
= not." It scores 99% — and it's useless, because it learned the *background*, not the
*sound*. This is **exactly the circular/biased evaluation flaw** flagged in your blueprint's
simulation design (Section 13). It's the audio version of the same trap.

> **The fix:** the class label (gunshot vs not) must NOT be predictable from which dataset
> a clip came from. Mix sources across BOTH classes. If gunshots come from A and B, then
> non-gunshots must also come from A and B. Never let "which dataset" line up with "which
> class."

**Trap 2 — The imbalance / domination trap.**
If Dataset A has 10,000 clips and Dataset B has 200, a naive merge is 98% Dataset A. The
model effectively ignores B and just learns A. Your "merged" dataset is A wearing a
costume.

> **The fix:** balance them. Either cap the big one, up-weight the small one, or at minimum
> report the mix so you know A is dominating. Don't let raw counts decide influence.

**Trap 3 — The label-mismatch trap.**
Dataset A labels "gunshot" strictly (only clear shots). Dataset B labels "gunshot" loosely
(includes distant/ambiguous bangs). Merge them and your labels now mean two different
things. The model gets confused because the same label covers inconsistent examples.

> **The fix:** check that each dataset defines the class the same way before merging.
> Re-label or exclude the mismatched one.

**Trap 4 — The duplicate / leakage trap.**
If the same clip (or near-duplicate) appears in two datasets, and one copy lands in your
training set and the other in your test set, you've leaked. The model "sees the answer" at
test time. Test scores look great, real performance is worse.

> **The fix:** de-duplicate across merged sources BEFORE splitting into train/test. Split
> by source-group if needed so no clip's twin crosses the train/test line.

### E.4 The decision checklist (run before merging any two datasets)

| Question | If YES | If NO |
|---|---|---|
| Same target class? (both are "gunshot") | Mergeable in principle | Don't merge — different things |
| Different recording conditions? | Good — improves generalisation | Little benefit, but harmless |
| Does the class label line up with which dataset? | **STOP — poison (Trap 1)**. Fix the mix first | Safe on this axis |
| Are the sizes wildly different? | Balance first (Trap 2) | Safe |
| Do both define the label the same way? | Safe | Re-label/exclude (Trap 3) |
| Any duplicate clips across sources? | De-dup before splitting (Trap 4) | Safe |

### E.5 The honest practice for ACUMEN

- **Acoustic (real data — matters most):** merge the gunshot sets, merge the animal-call
  sets — but track which source each clip came from, keep sources spread across classes,
  balance the sizes, de-duplicate, and confirm consistent labelling. Add a `source` column
  to every clip so you can always check for the shortcut trap.
- **Spatial covariates:** these aren't "merged datasets," they're *layers stacked* into the
  same grid (terrain + population + fire + water). Stacking layers is different from merging
  examples — each layer is a new *feature column*, not more *rows*. No poisoning risk from
  stacking, as long as they align to the same grid and time window.
- **Never merge across the honest line:** keep REAL data and SIMULATED data clearly
  separated and labelled. Merging real acoustic data with simulated spatial labels into one
  undifferentiated pile would destroy your ability to say which results are real — the
  entire honesty argument depends on keeping them distinct.

### E.6 The one-sentence takeaway

> Merge same-class data from different conditions to improve generalisation — but always
> add a `source` tag, keep sources balanced and spread across classes, de-duplicate before
> splitting, and never let "which dataset a sample came from" become something the model
> can use to cheat. That last point is the audio twin of circular evaluation.
