# Novelty — What's Actually New Here, and What Isn't

Academic honesty about novelty is treated as a first-class engineering
constraint in this repo, not a marketing exercise. This document exists so
nobody — including a future contributor — accidentally overclaims.

> **Status: LOCKED as of 2026-09-07.** This is the converged, final
> contributions/findings list, reached after a multi-advisor debate recorded
> in full at [`ACUMEN_Findings_Convergence_Report.md`](../ACUMEN_Findings_Convergence_Report.md)
> (repo root). Do not relitigate the settled items below without a genuinely
> new argument — see §7 there ("The Meta-Finding") for why re-opening
> settled framing has zero marginal value at this point.

## The core rule (read this first)

> **A simulation finding is real when it measures HOW YOUR METHOD BEHAVES.**
> **It is not a finding when it claims HOW THE WORLD IS.**

A scientific finding does not require real-world ground truth — it requires
a measurable, defensible claim about something. In a simulation you control
the conditions, so you can measure your method's response to those
conditions with complete precision. That measurement is real. What you
cannot do is claim the simulated *world* resembles the real world, because
there is no reality to compare against.

| Statement | Finding? | Why |
|---|---|---|
| "Elephants in Tsavo behave like this" | NO | Unverifiable, no real data |
| "When alarm propagation is enabled, median lead time increases by X min" | YES | You control the toggle; the difference is measured |
| "Our agents are realistic" | NO | No way to measure closeness to reality |
| "Calibration remains stable across all tested parameter ranges" | YES | Directly measured property of the method |
| "This is the lead time rangers would really see" | NO | Claims reality |

**Always say:** "under our simulated scenarios…", "assuming plausible
ranges of…", "this demonstrates feasibility and provides hypotheses for
field testing."
**Never say:** "this proves the system works in real Tsavo," "this is the
real lead time rangers would see," "this is how elephants actually behave."

## N — Core novel contributions (lead with these)

| # | Contribution | Claim | Data basis |
|---|---|---|---|
| **N1** | Modality-aware calibrated, abstaining fusion — **the spine** | "Calibrated, abstaining prediction is established in clinical and autonomous-systems settings. We find limited evidence of its application to multimodal wildlife-threat alerting, and extend it with modality-aware calibration conditioned on which evidence source is missing." | Real acoustic + simulated spatial |
| **N2** | Lead-time evaluation metric | "Lead-time-oriented evaluation is established in disaster, epidemiological, and collision-avoidance early warning. We find no application of it to wildlife-threat alerting, where evaluation remains accuracy-based, and adapt it to this setting." (Moderate strength, not "novel metric" — the general technique of lead-time evaluation exists in four adjacent fields; the contribution is the domain adaptation) | Simulated timeline |
| **N3** | Counterfactual "what-if" explanations | "To the best of our knowledge, the first work to introduce counterfactual explanations for wildlife-threat alerts." | Real acoustic (strong) + illustrative spatial (weaker) |

These three alone clear an MSc thesis bar. N1 is the methodological spine,
N2 is the evaluation innovation, N3 is the interpretability innovation — no
existing wildlife-alerting system offers any of the three.

## S — Supporting contributions (yours, not novel — own them, don't oversell)

| # | Contribution | Claim | Type |
|---|---|---|---|
| **S1** | Cost-aware alerting (asymmetric miss/false-alarm cost) | "We formulate alerting as a cost-sensitive decision problem, weighting missed detections and false alarms by species-specific operational cost." | Established technique, your design |
| **S2** | Temporal confidence decay | "We model the time-decay of alert confidence so stale detections are principled down-weighted." | Established technique, your design |
| **S3** | Dual-backbone ablation (YAMNet vs BirdNET vs fused) | "We quantify whether dual-backbone acoustic classification beats either single backbone in accuracy, false-alarm rate, and compute cost." | Empirical finding, real acoustic data |

Ownership and novelty are different questions — S1–S3 are the project's own
ideas, but cost-sensitive decision-making and time-decay are established ML
techniques. Present them as sound supporting components, never as novelty.

## F — Simulation findings (Tier 2, honestly framed — locked at 4)

These measure method behaviour under controlled, simulated conditions.
Genuine findings under the core rule above — not feasibility demos, not
claims about reality.

| # | Finding | Data basis | Type |
|---|---|---|---|
| **F1** | Alarm propagation on/off → measured lead-time effect | Simulated agents + real acoustic | Empirical (simulated) |
| **F2** | Sensor density/placement → lead-time curve (gains diminish past N sensors) | Simulated sensors + real acoustic | Practical design insight |
| **F3** | Multi-poacher load → abstention rises, not false alarms | Simulated poachers + real acoustic | Robustness |
| **F4** | Sensitivity: which assumptions dominate (reaction distance, poacher stealth); calibration stable across all tested ranges | Systematic parameter sweeps | Methodological robustness |

**Optional 8th (if time permits, folds into F3's robustness chapter):**
graceful degradation — sensor dropout / added noise / missing modality
causes confidence to fall smoothly rather than collapse.

### Why exactly 3 real + 4 simulation = 7, and no more

All three advisors independently flagged volume as the actual risk, not
framing quality. Fewer than 3 real-data findings and the thesis rests too
heavily on simulation; more than ~7 total and an MSc becomes unfinishable —
especially with simulation chapters queued before the classifier is even
trained. **Seven is the agreed, locked cap. Do not add more.**

## M — Methodology contributions (mention modestly, never lead with)

Contributions in *how* the work is done, not standalone findings.

> **M3 is demoted as of 2026-09-09.** It no longer appears in the
> contributions list below. Build it — CRW+SSF+Boids is still the right
> engineering choice for the movement model — but describe it in the
> methods chapter as implementation detail, not claim it as a
> contribution. See the verification results further down for why.

| # | Contribution | Claim | Strength |
|---|---|---|---|
| **M1** | Covariate-weighted scenario generation | "We introduce a covariate-weighted scenario generation framework for wildlife-threat simulation, producing field-like incident distributions rather than uniform randomness." | Moderate |
| **M2** | Audio-grounded simulation | "We implement an audio-grounded simulation where sensors receive composed waveforms from real recordings, enabling evaluation of acoustic classifiers under realistic, multi-source soundscapes." | Moderate–strong |
| **M4** | Counterfactuals in dynamic multi-agent settings | "We extend counterfactual explanation methods from static/tabular data to time-evolving, multi-sensor alerts." | Moderate–strong |

**Why these are modest, all three:**
- Each piece is known individually.
- The integration for this specific problem (wildlife-threat alerting) is
  the contribution.
- Frame as "we introduce a framework," not "we invented X."

**Honest caveat on M2:** the *sounds* are real; the *composition*
(attenuation, mixing levels, overlap) is assumed — frame as "real acoustic
components, assumed composition," vary composition parameters in
sensitivity analysis. See the verification results below — a
near-simultaneous paper (Weldy et al., MEE) does the same core mechanism
in the same field, so this needs citing and narrowing before it's written
up, not just hedging.

### M3 in detail — the actual mathematics behind "realistic" movement

The instinct behind M3 was "can we make the agents as close to real
movement as possible" — the answer is that a real, published, citable field
already exists for this, and none of it makes the simulated numbers *true*
(sophistication is not validation — see the validation section below), but
it does make the demonstration far more rigorous than ad-hoc rules.

| Layer | Technique | What it does | Use it for |
|---|---|---|---|
| Individual movement | **Correlated Random Walk (CRW)** | Each step's turning angle + length drawn from distributions, correlated with the previous step's direction — gives natural wandering momentum instead of a robotic straight flee | The foundation everything else builds on. **Use in the thesis** |
| Environment-driven movement | **Step Selection Function (SSF)** | At each step, models which of the available nearby locations the animal chooses, based on real covariates (water, cover, roads) — the exact GEE layers already in `data/spatial/` | Drives movement directly from real data already on disk. **Use in the thesis** — proven formally equivalent to a biased CRW, so combining CRW+SSF is theoretically sound, not just convenient |
| Collective scatter / panic | **Vicsek model + Boids flocking** | Self-propelled-particle model: each agent gets separation, alignment, cohesion, and a flee force; panic spreading through the group emerges from local rules, no one programs "the herd scatters chaotically" | Visually the most compelling for a demo; the panic-spreading behaviour **is** alarm propagation (F1), formalized as "rate of information transfer through the influence zone" in the literature (startle-cascade models) |
| Deepest / most rigorous | **Ornstein-Uhlenbeck process / Langevin SDE** | Continuous-time stochastic differential equation with a drift term (direction) and diffusion term (randomness) — the same mathematics used for real particles in a fluid | **Cite only, do not build** — diminishing returns for an MSc timeline |
| Long-range exploration (contested) | **Lévy walks** | Heavy-tailed step-length distribution, mostly small moves with occasional long dashes | Known controversy in the literature over whether it's robust — use knowingly if used at all, not the default choice |

#### The actual formulas

> **Honest note on sourcing:** the earlier research pass into this
> mathematics (session history, not preserved as a formal bibliography
> anywhere in the repo) described these findings narratively — "a proven
> result," "a novel individual-based combination" — without leaving a
> citation list. The formulas and citations below are the real, standard,
> foundational literature for each named technique, written from what these
> methods actually are, not a reproduction of that earlier search. Verify
> page/equation numbers against the originals before quoting them in the
> thesis.

**Correlated Random Walk (CRW).** Position updates by step length and a
turning angle correlated with the previous step:
```
x(t+1) = x(t) + l(t) · [cos θ(t), sin θ(t)]
θ(t)   = θ(t-1) + Δθ(t),   Δθ(t) ~ von Mises(μ=0, κ)
```
`κ` (concentration) controls correlation strength — `κ=0` is an
uninformative random walk, `κ→∞` is a straight line. Step length `l(t)` is
typically drawn from an exponential or Weibull distribution.
*Kareiva, P. & Shigesada, N. (1983). "Analyzing insect movement as a
correlated random walk." Oecologia, 56(2-3), 234-238.* · Turchin, P.
(1998). *Quantitative Analysis of Movement.* Sinauer Associates — the
standard textbook treatment.

**Step Selection Function (SSF).** A conditional logistic regression
(discrete-choice model) over used vs. available steps, weighting each
candidate location `s` by its covariates `x(s)`:
```
Pr(select s | available set S) = exp(β·x(s)) / Σ_{s'∈S} exp(β·x(s'))
```
`β` is fit per covariate (distance to water, land-cover class, slope, …) —
these are exactly the GEE layers already in `data/spatial/`.
*Fortin, D., Beyer, H.L., Boyce, M.S., Smith, D.W., Duchesne, T., & Mao,
J.S. (2005). "Wolves influence elk movements: behavior shapes a trophic
cascade in Yellowstone National Park." Ecology, 86(5), 1320-1330* (the
technique's origin) · *Thurfjell, H., Ciuti, S., & Boyce, M.S. (2014).
"Applications of step-selection functions in ecology and conservation."
Movement Ecology, 2(1), 4* (the standard review, and the source for the
CRW-equivalence result cited above).

**Boids (flocking).** Reynolds' three steering rules, summed as weighted
vectors per agent `i` over its neighbor set `N_i` within radius `r`, plus a
threat term:
```
v_i(t+1) = v_i(t) + w_s·Sep_i + w_a·Align_i + w_c·Coh_i + w_f·Flee_i

Sep_i   = -Σ_{j∈N_i} (p_j - p_i) / |p_j - p_i|²        (avoid crowding)
Align_i = mean_{j∈N_i}(v_j) - v_i                       (match neighbors' heading)
Coh_i   = mean_{j∈N_i}(p_j) - p_i                       (steer toward group center)
Flee_i  = -(p_threat - p_i) / |p_threat - p_i|          (away from threat)
```
*Reynolds, C.W. (1987). "Flocks, herds and schools: A distributed
behavioral model." ACM SIGGRAPH Computer Graphics, 21(4), 25-34.* — this is
the original Boids paper, the field's foundational citation.

**Vicsek model (self-propelled particles).** Each agent's heading averages
its neighbors' headings within radius `r`, plus noise `η`, at constant
speed `v₀`:
```
θ_i(t+1) = ⟨θ_j(t)⟩_{j ∈ N_i(r)} + η_i(t),   η_i ~ Uniform(-η/2, η/2)
p_i(t+1) = p_i(t) + v₀·[cos θ_i(t+1), sin θ_i(t+1)]·Δt
```
*Vicsek, T., Czirók, A., Ben-Jacob, E., Cohen, I., & Shochet, O. (1995).
"Novel Type of Phase Transition in a System of Self-Driven Particles."
Physical Review Letters, 75(6), 1226-1229.*

**Alarm propagation / startle cascade** — the specific literature behind
F1's mechanism: propagation strength depends on the local density of
clustered individuals, not just distance from the source.
*Sosna, M.M.G., Twomey, C.R., Bak-Coleman, J., Poel, W., Daniels, B.C.,
Romanczuk, P., & Couzin, I.D. (2019). "Individual and collective encoding
of risk in animal groups." PNAS, 116(41), 20556-20561.*

**Ornstein-Uhlenbeck / Langevin SDE (cite only, do not build).** Velocity
follows a mean-reverting stochastic differential equation; position is its
time integral:
```
dV(t) = -β(V(t) - μ) dt + σ dW(t)      (Langevin/OU velocity process)
dX(t) = V(t) dt
```
`β` = reversion rate, `μ` = drift/attractor velocity, `σ` = diffusion
strength, `dW` = Wiener process increment.
*Johnson, D.S., London, J.M., Lea, M.A., & Durban, J.W. (2008).
"Continuous-time correlated random walk model for animal telemetry data."
Ecology, 89(5), 1208-1215.* — the standard ecology application of this SDE.

**Lévy walks (contested, cite with the caveat attached).** Step lengths
drawn from a heavy-tailed power law rather than CRW's exponential tail:
```
P(l) ∝ l^(-μ),   1 < μ ≤ 3
```
*Viswanathan, G.M., Afanasyev, V., Buldyrev, S.V., Murphy, E.J., Prince,
P.A., & Stanley, H.E. (1996). "Lévy flight search patterns of wandering
albatrosses." Nature, 381(6581), 413-415* — the original claim ·
*Edwards, A.M., et al. (2007). "Revisiting Lévy flight search patterns of
wandering albatrosses, bumblebees and deer." Nature, 449(7165), 1044-1048*
— the paper that overturned much of it (misidentified patterns in the
original data). This is exactly why the table above calls Lévy walks
"known controversy in the literature" — cite both sides if used at all.

**Recommended stack for the actual build:** CRW + SSF for movement
(citable, driven by real covariates already on disk, ~80% of the rigor for
~20% of the effort), Boids/Vicsek for collective scatter and the
alarm-propagation mechanism. Cite Ornstein-Uhlenbeck/Langevin SDE and Lévy
walks as "further realism possible in future work" rather than building
them.

**The caution that matters most here:** this rabbit hole has no bottom —
six months could go into stochastic differential equations and still
produce no working acoustic classifier. And critically, **none of it
makes the simulated numbers real** — a Vicsek startle cascade with an
Ornstein-Uhlenbeck layer is more sophisticated and more visually
convincing, but the alarm radius, flee speed, and information-transfer
rate are still chosen by you. Sophistication is not validation; it is the
trap wearing its most impressive costume. Match effort to audience: CRW+SSF
for the thesis (rigorous, citable, cheap), full Boids/Vicsek with a
startle wave for the investor/product demo (where "looks real" is genuinely
the whole job, and no one asks a demo to be validated).

**On quantum, for the same "make it more realistic" instinct:** the same
question was asked of quantum computing/ML (quantum uncertainty for animal
reactions, poacher decisions, sensor detection). Settled and cut — see "Why
quantum doesn't fit" below. The uncertainty here is statistical/stochastic
(human/animal-scale decisions), not quantum (subatomic-particle-scale); the
stochastic-processes table above is the correct, rigorous answer to that
instinct, not quantum mechanics.

## Counterfactuals (N3) — the one extra guardrail

Counterfactuals are circular evaluation in a new costume if handled
carelessly. "If fire-within-5km were absent, confidence drops" is only
meaningful if the fire→risk relationship is *real*. On the spatial side that
relationship comes from simulated labels you invented — validity/minimality
metrics do **not** catch this, they only check whether a perturbation flips
*your model's* decision, not whether the decision was meaningful to begin
with. Mandatory scoping: counterfactuals are explanations of the *model's
reasoning*, not claims about real poaching drivers. Acoustic-side
counterfactuals (real data) are genuinely meaningful; spatial/fused-side
counterfactuals are illustrative only. State the split explicitly wherever
a counterfactual is shown — this is why `explain/counterfactual.py` scopes
by data source.

## RL adversary agents — where they fit, and the circularity they do and don't remove

RL and game-theoretic poacher agents **reduce** circularity but do **not
eliminate** it — they change what claim you're allowed to make, not whether
a claim is fully clean.

| Agent type | Circularity | Why |
|---|---|---|
| Rule-based | Very high | You wrote the rules; evaluating against them tests whether the model can rediscover your own assumptions |
| Monte Carlo over rule-based | Still high | Randomness adds noise around your assumption, not independence from it |
| Reinforcement learning | Partial | You still design the environment, reward, and action space — but specific strategies are emergent, not hand-coded |
| Data-driven (needs real data) | Low, if data is real and held out properly | The ideal — not available here |

**The distinction that matters:** *naive* circularity ("I wrote the rules,
then claimed my model learned them") is what RL breaks. *Structural*
circularity ("I designed the world and the reward, so behaviour still
reflects my assumptions") is what RL does **not** break — it just moves the
circularity from "my rules" to "my environment and reward design."

**The honest claim RL earns, verbatim:**
> "We employ reinforcement-learning poacher agents that learn to maximise a
> reward representing successful incursions while avoiding rangers. These
> agents are not intended to replicate real poachers, but to provide
> adaptive, non-trivial threat patterns against which to evaluate our
> alerting method... results should be interpreted as robustness under a
> specific class of simulated adversaries, not as proof of real-world
> effectiveness."

**Guardrails if RL is built (Phase 9, optional):**
1. Define the environment (map, resources, ranger positions, reward) once,
   *before* training — never tweak it in response to how well the alerting
   system performs. Any change makes it a distinct, separately-reported
   scenario.
2. Use multiple adversary types (rule-based baseline + at least one RL
   agent, ideally two with different reward weightings) and evaluate across
   all of them — "robustness across adversary types," not one hand-picked
   scenario.
3. Keep evaluation metrics about *method* properties (calibration error,
   abstention behaviour, counterfactual stability, lead-time distribution)
   across adversaries — never "did the system beat the poacher," which
   isn't a meaningful question for a simulated adversary.

RL is optional, Phase 9, and buys exactly one thing: the adaptive-adversary
variant of F3 ("honesty survives an opponent that actively learns to break
it" is a strictly stronger claim than "honesty survives my scripted
rules"). Not worth building before N1-N3 and F1-F4 exist.

## Why calibrated abstention is necessary here (the base-rate argument)

Gunshot *training* data is abundant (~18,700 real recordings). Rarity does not
affect training. It bites at deployment, and the arithmetic is the strongest
single justification for N1:

    50 sensors x 28,800 three-second windows/day  =  1,440,000 windows/day
    real gunshot sensor-detections/day            ~=  3
    base rate ~= 2 in 1,000,000

    a 99%-accurate classifier:
        TP = 3 x 0.99          ~=      3
        FP = 1,440,000 x 0.01  =  14,400
        precision = 3 / 14,403 ~= 0.02%   ->  99.98% of alerts false

A 99%-accurate model is operationally worthless at this base rate. Every design
choice answers that number: the VAD gate collapses the denominator ~100x, the
spatial branch supplies a prior, abstention prevents the false-positive flood
consuming ranger capacity, and calibration is the only thing that makes any
threshold rational. **Rarity is not a problem for the thesis; it is the reason
the thesis is necessary.**

**Evaluation consequence:** never report ROC-AUC under this imbalance — it looks
excellent and means nothing. Report PR-AUC, precision at fixed recall, and
false alarms per sensor per day. Belongs in Chapter 1 nearly verbatim.

**Systems framing for Chapter 2:** Sculley, D. et al. (2015), *Hidden Technical
Debt in Machine Learning Systems*, NeurIPS. The canonical statement that ML
code is a small fraction of a real ML system, surrounded by nine infrastructure
components. See [`ARCHITECTURE_TIERS.md`](ARCHITECTURE_TIERS.md) for how Tier A
maps onto all nine.

## Simulation validation methodology (the formal answer to "how do you know this isn't just made up")

You cannot measure how close the simulation is to reality without real data
to compare against — that's not a limitation of effort, it's the definition
of the problem (measuring "how close is my simulation to reality" requires
reality). This is a recognized regime in the agent-based-modelling
literature, not a workaround: validation methods split into **data-grounded**
and **non-data-grounded**, and non-data-grounded validation is legitimate
and published precisely when high-fidelity ground-truth data is scarce
(e.g. a COVID-19 ABM published under the title *"Validating model output in
the absence of ground truth data"* faced this exact problem).

Four things are actually available, none of which prove the simulation
matches reality, all of which are legitimate:

1. **Face validity** — show simulation output to a domain expert (a ranger,
   ecologist, or Tsavo researcher) and ask "does this look plausible?" Not
   measurement, expert judgment — catches gross errors, cannot confirm
   accuracy.
2. **Macro-pattern plausibility** — do simulated incidents cluster near
   water/roads and in dry season, as literature suggests, and avoid ranger
   posts? Matching is evidence of plausibility, **not proof of truth** —
   many different wrong mechanisms can reproduce the same macro-pattern
   (a formally recognized weak point of this kind of validation: given a
   set of statistical dependencies, many different causal structures could
   have produced them).
3. **Sensitivity analysis** — the real tool. You can't measure the *right*
   value for e.g. alarm radius, but you can measure how much conclusions
   depend on getting it wrong. If core behaviour (does calibration hold?
   does honesty hold?) stays stable across the whole plausible parameter
   range, conclusions are robust to your own ignorance — this is F4.
4. **Internal consistency** — verify the simulation does what it's supposed
   to (stochastic processes have the right statistical properties, no
   implementation bugs). Measures correctness of implementation, not
   correspondence to reality.

**None of these tells you the agents are actually like real animals — that
gap is permanent without real data.** Report it as an explicit validation
roadmap rather than hiding it:

> "This work establishes feasibility of calibrated, abstaining multimodal
> alerting and lead-time evaluation in simulation. Full empirical
> validation requires: georeferenced, time-stamped poaching incidents in
> Tsavo; multi-sensor acoustic recordings during such incidents; animal
> telemetry or movement data under disturbance. We specify the exact data
> structures our method requires, so future collaborations with KWS and
> conservancies can plug real data into our pipeline."

## Explicitly dead / cut — never claim these

- "Our agents behave like real animals" — unverifiable, no ground truth
- "This is how elephants actually respond to gunshots" — claims reality
- "This is the real lead time rangers would see in Tsavo" — the number is
  arithmetic on your own assumptions
- "We predict real poaching in Tsavo" — no ground truth, circular
- **Species-specific alert performance** — partly circular: if the cost
  table is explicitly designed to prioritise rhino zones, "rhino zones get
  earlier alerts" is largely a restatement of what you told it to do. If
  kept at all, frame narrowly as *verification* ("we verify that cost-aware
  alerting produces species-differentiated performance consistent with the
  specified cost table"), never as *discovery* ("we discover rhino zones
  are more vulnerable")
- The three-layer architecture as novelty — recombination of existing
  components (YAMNet, BirdNET, XGBoost, Bayesian fusion all pre-exist)
- "Novel because it's Kenyan" — geography isn't novelty; Kenya is among the
  most-covered regions for this work (Ol Pejeta, Lewa, Instant Detect 2.0,
  published Mount Kenya acoustic ML). Being Kenyan **is** a real strategic
  advantage — data access (KWS/Gitahi records are plausibly reachable to a
  Kenyan researcher, not to an outsider), ground-truth context, and product
  positioning — just never a novelty claim. ACUMEN itself is the same kind
  of distinction: the system is the stage, not the play. Nobody publishes
  "I built a system" — the three N1-N3 contributions are what get
  demonstrated on it. When asked "what's novel here," point at N1-N3, never
  at the architecture
- Bidirectional feedback loop, zero-hardware-as-contribution, seasonal risk
  as novelty (Rashidi et al. 2016 overlap), quantum extensions (no
  demonstrated advantage on classical data — see below), causal deterrence
  without real SMART data (circular), continual learning (wrong shape for
  static data), any "first ever" wording

## Why quantum doesn't fit (settled, don't re-raise)

Checked properly, not dismissed lazily: quantum ML shows no demonstrated
advantage on real-world classical data (the field's own honest
self-assessment, 2026), and dequantization results (Ewin Tang 2018 onward,
reconfirmed 2025) show classical methods reproduce claimed quantum speedups
once given equivalent data access. It also doesn't touch the actual
bottleneck — absence of ground truth — which no formula, statistic, or
quantum trick can create from nothing. The right mathematics for this
project's uncertainty is stochastic processes (CRW, SSF, Ornstein-Uhlenbeck
where cited), not quantum — same rigor, right scale.

## Circular evaluation — the trap this whole repo is built to avoid

You cannot validate a model against an answer you invented yourself. If
spatial incident labels are simulated by a rule ("poaching happens near
water"), and the model is trained and tested against that same rule, a
perfect score proves nothing — it only proves the model can repeat back what
you told it.

**The test:** *"Did I, at any point, make up the answer I'm now checking
against?"*
- Yes → rigged. Either get real answers, or relabel the claim as an openly
  simulated what-if.
- No → the answers came from outside you. Passing means something real.

This is why:
- The acoustic branch carries the strongest claims — a real gunshot
  recording is a real gunshot whether the model likes it or not.
- Every spatial record must carry `label_source = "SIMULATED"` or `"REAL"` —
  see `spatial/simulate.py` and the alert-object contract in
  [`ARCHITECTURE.md`](ARCHITECTURE.md).
- Counterfactuals (N3) are explicitly scoped by which side of that line they
  draw from (`explain/counterfactual.py`).

## What's genuinely NOT settled (open items, need a decision or data)

| Item | Status | Depends on |
|---|---|---|
| Whether to build RL adversary agents at all | Undecided | Time remaining after N1–N3 + F1–F4 are done. Only buys the adaptive-adversary variant of F3 |
| Terrain-effects as a formal 8th-ish finding | Leaning yes, low priority | Whether simulation gets built far enough to run terrain comparisons |
| Novelty verification for N1–N3, M1–M4 | **FIRST PASS DONE (2026-09-09), full pipeline still open** | Live web search run for all 7 claims — see §"First-pass verification results" below. Still needs the full Scholar/Semantic Scholar/Elicit/Consensus/Connected Papers pipeline plus Dr. Omondi's confirmation before any claim is treated as cleared |
| Whether any finding upgrades from "simulated" to "validated" | Blocked | Requires real georeferenced KWS/Gitahi incident data |
| Attenuation model validation | Blocked | No distance-labelled gunshot recordings found; stays an assumption, varied in sensitivity analysis |

**Permanently unresolvable without real data (not a design failure, a fact
about the problem):** "how close are the agents to reality?", real-world
lead-time numbers, whether the spatial model predicts real poaching. See
the knowledge-capture doc, "The Deepest Question," for the full reasoning.

### First-pass verification results (live web search, 2026-09-09)

A first pass against live literature for all seven claims (N1–N3, M1–M4).
This is real search, not assumption — but it is `WebSearch`, not the full
Scholar/Semantic Scholar/Elicit/Consensus/Connected Papers/citation-graph
pipeline this document specifies above. Absence of a hit here is evidence,
not proof. Treat every row below as provisional until the full pipeline
runs and Dr. Omondi has weighed in — his knowledge of the field surfaces
work that differs in terminology, which keyword search structurally
cannot.

| Claim | Result | Action required |
|---|---|---|
| **N3** counterfactual explanations for wildlife-threat alerts | **Survives cleanly.** Nothing found combining counterfactual explanation with poaching/wildlife alerting. | None yet — still needs the full pipeline before being called cleared |
| **N1** modality-aware calibrated abstaining fusion | **Domain survives, technique does not.** [Kumar et al., "Beyond Confidence: Adaptive Abstention in Dual-Threshold Conformal Prediction for Autonomous System Perception," arXiv:2502.07255](https://arxiv.org/abs/2502.07255) does dual-threshold abstention + calibration for multimodal (camera/LiDAR) perception — same architecture pattern, different domain. Also [Ma et al. 2023](https://arxiv.org/abs/2306.01265) (already known). | **Cite both.** Reframe N1's claim as the domain application (wildlife-threat alerting), not the fusion-calibration-abstention pattern itself, which is not new to ML broadly |
| **N2** lead-time evaluation metric | **Partially survives.** [Tabor & Holland, "Opportunities for improving conservation early warning and alert systems," *Remote Sensing in Ecology and Conservation*, 2021](https://zslpublications.onlinelibrary.wiley.com/doi/10.1002/rse2.163) already names detection-to-alert latency as a gap in conservation alert systems generally. Does not formalize a metric or compute recall-at-horizon. | **Cite it.** Narrow the claim from "identifies the need for lead-time evaluation" to "formalizes and computes a lead-time metric," since the need was already named |
| **M1** covariate-weighted scenario generation | **Weakened.** Existing poaching agent-based models already move agents adaptively (by memory of animal/ranger locations) rather than uniformly at random; broader ecological ABM work already conditions movement on habitat covariates. | The "not uniform random" framing is not novel on its own. Narrow to what is actually distinct: driving the simulation from the *same real GEE covariate layers* used by the operational spatial branch, at the same resolution |
| **M2** audio-grounded simulation (composed real waveforms, not boolean labels) | **Most seriously damaged.** [Weldy et al., *Methods in Ecology and Evolution*, 2025/2026](https://besjournals.onlinelibrary.wiley.com/doi/10.1111/2041-210x.70089) generates soundscapes by layering real foreground sounds over real backgrounds for acoustic classifier training under data scarcity — same field, same core mechanism, near-simultaneous. | **Cite it as required reading before writing this section.** What may remain distinct: coupling this to a *live multi-agent alerting-pipeline test* rather than offline classifier-training augmentation. That is a narrower claim than currently written and should be checked against the full paper, not just the abstract |
| **M3** CRW + SSF + Boids integration | **Unchanged, then demoted anyway.** No paper found combining all three for this purpose. **Decision 2026-09-09: demote to methods-section implementation detail regardless** — still the right engineering choice, just not claimed as a contribution. See the M table above. | Removed from the contributions list. Build it, describe it in methods, don't claim it |
| **M4** counterfactuals extended to dynamic multi-agent settings | **Weakened, now pinned.** [Jiang, Huang, Luo & Sun, "CF-GODE: Continuous-Time Causal Inference for Multi-Agent Dynamical Systems," KDD 2023, arXiv:2306.11216](https://arxiv.org/abs/2306.11216) already performs counterfactual/causal inference for dynamic, time-evolving multi-agent systems (epidemiology/policy domain). | **Cite CF-GODE explicitly.** Narrow the claim to the domain application (wildlife-threat alerting); the general technique of counterfactuals-in-dynamic-multi-agent-settings is not new |

**Also found, not one of the seven but directly relevant:** [WildFlow,
"Generative AI Against Poaching: Latent Composite Flow Matching for
Wildlife Conservation," arXiv:2508.14342](https://arxiv.org/abs/2508.14342)
(2025) — a very recent poaching-prediction paper that explicitly models
detection bias (poaching as a latent state distinct from detection
probability during patrols) on real Ugandan park data. This is close
enough in subject matter to be **required related-work discussion**,
separate from any of the seven novelty claims — it does not compete with
N1-N3 or the M-items directly, but a Chapter 1 that discusses PAWS and
de Knegt without mentioning it will look under-researched to anyone who
knows the 2025-2026 literature.

**Two citation errors caught while verifying supporting material, not the
seven claims themselves, but load-bearing for Chapter 1's related work:**
"Campos et al. (2020), PAWS, AAAI" does not exist (the real paper is Fang
et al. 2016); "Gathura et al. (2011)," repeatedly asserted across several
advisor documents as the required Tsavo-specific citation, has the wrong
author — the real paper is **Kyale, D., Ngene, S., & Maingi, J. (2011).
"Biophysical and human factors determine the distribution of poached
elephants in Tsavo East National Park, Kenya." Pachyderm, 49, 48-60.**
Use Kyale et al., not "Gathura et al.," in any citation of this paper.

**Net effect on the claim list:** N3 is the strongest of the six remaining
claims as currently written (M3 no longer counts, having been demoted
outright). N1 and N2 need citations added and narrower wording but
survive. **M2 needs real rework, not just a citation** — a close,
same-mechanism paper (Weldy et al.) is already published in the same
field. **M4 survives with a pinned citation and narrower wording** —
CF-GODE does the general technique in a different domain, so the
domain-specific claim (wildlife-threat alerting) still holds.

## The defensible combination claim

> Existing conservation systems have separately addressed acoustic gunshot
> detection, spatial poaching-risk prediction, patrol optimisation, and
> uncertainty modelling. However, there is limited evidence of a
> wildlife-threat alerting framework that combines acoustic and spatial
> evidence with post-hoc confidence calibration, an explicit abstention
> option, asymmetric operational costs, temporal confidence decay,
> lead-time-oriented evaluation, and counterfactual alert explanations. This
> study proposes and evaluates such a framework for the Tsavo ecosystem
> using public acoustic data and clearly labelled simulated spatial
> scenarios.

Preferred hedge wording: "to the best of our knowledge," "to the best of our
systematic search," "an underexplored combination," "limited evidence of."
Never "the first."

## How novelty is actually verified (not just assumed)

No LLM can certify novelty — it recalls training data or runs a few
searches, neither exhaustive. (This is exactly how the original
seasonal-risk claim missed Rashidi et al. 2016.) The verification pipeline:

1. **Generate** the claim and search terms.
2. **Search live literature**: Google Scholar, Semantic Scholar, Elicit,
   Consensus, Connected Papers (catches adjacent work keyword search
   misses), Research Rabbit.
3. **Trace the citation graph** for different-terminology overlaps.
4. Treat a claim as novel only if keyword search, Elicit/Consensus, and the
   citation graph all come back empty — then confirm with a subject-matter
   supervisor who has context no tool indexes.

**How to phrase a clear search result — do not say "zero results" or
"nothing found."** That framing invites the immediate follow-up "did you
search the right terms?", and it doesn't distinguish a genuinely thin
literature from a search that just missed the right vocabulary. Say
instead what was actually done and what it showed:

> "We searched multiple databases with several query formulations,
> including alternative terminology. Each component appears established in
> isolation across other domains — abstention and conformal prediction in
> clinical and autonomous systems, lead-time evaluation in disaster and
> epidemiological early warning, counterfactual explanation in general
> explainable AI — but we find no in-domain combination applied to
> wildlife-threat alerting."

Same underlying finding, but it names the databases, names the adjacent
fields the pieces come from, and states the claim as a bounded combination
gap rather than an absence of evidence — which survives a follow-up
question instead of inviting one.

## The meta-warning (read before doing more framing work)

Every advisor across this whole process ended every message by offering to
plan more — experiment plans, chapter outlines, paper structures, research
statements. Three independent analyses converged on the same conclusion,
and all three then offered to produce *more* analysis anyway.

Roughly three weeks of reframing produced: a defensible thesis position, a
locked finding list, ~35GB of acquired data, a folder structure and build
spec, three converging expert analyses. **It did not produce a single
trained model.** At the point of convergence, additional framing produces
zero marginal value.

> The single most valuable thing to report back is not another idea. It is
> a confusion matrix.

The next action is not a document. It is `acoustic/ingest.py`.
