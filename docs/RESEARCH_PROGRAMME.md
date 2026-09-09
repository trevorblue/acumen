# Research Programme — What Real Data Would Open Up

> **Internal document.** The companion to
> [`DATA_REQUIREMENTS.md`](DATA_REQUIREMENTS.md), which is written to be
> read by a data partner. This one is not: it holds the full research
> agenda, including directions well beyond the current thesis scope.
>
> **Why they are separate.** A partner needs to see concrete deliverables
> and a bounded ask. A list of a dozen ambitious research directions reads,
> from the other side of the table, as a fishing expedition — "our data is
> going into someone's speculative programme." That impression is worth
> avoiding. Everything is preserved here instead, so it exists in full when
> someone asks *"what would you actually do with the data?"* — in a viva, a
> meeting, or a proposal.
>
> **The framing rule that governs everything below** is unchanged from
> [`NOVELTY.md`](NOVELTY.md): a finding is real when it measures how the
> method behaves. Real data doesn't relax that rule — it widens what can be
> measured.

---

## 1. Three categories, kept distinct

Conflating these is the most common way this conversation goes wrong.

| Category | Meaning | Example |
|---|---|---|
| **A — Upgrades** | Existing work moves from *illustrative* to *validated*. Same question, better evidence | The spatial risk model, trained on real incidents instead of invented ones |
| **B — Newly possible** | Questions we already have, that we currently cannot answer at all | Real lead-time; causal deterrence; pattern-oriented validation |
| **C — Genuinely new** | Research questions that do not exist anywhere in the current plan, in any form | Ranger trust modelling; detection-bias-aware calibration |

Category C is where the intellectually interesting work is. Category A is
what a data partner cares about.

### 1.1 Counting what is in here — read this before quoting a number

The material behind this document and
[`DATA_REQUIREMENTS.md`](DATA_REQUIREMENTS.md) was consolidated from four
independent analyses, producing roughly **74 distinct line items**. Those
are **not 74 research ideas**, and describing them that way invites someone
to start counting and find the claim inflated. The honest breakdown:

| Type | Approx. count | What it is |
|---|---|---|
| **Research ideas** | **~15** | Things that could actually be done and published — C1–C9 plus the Category B items |
| **Data asks** | ~23 | Datasets and fields to request (carcass records, HWC, water points, moon phase, narrative reports, negative observations, field schemas…) |
| **Tactics and framing** | ~17 | *How* to ask, not what: lead with sensor placement · the coarsening offer · state volumes explicitly · the two-document split · co-authorship |
| **Constraints and risk management** | ~11 | Small-N realism · class imbalance · authorisation timeline · late-data decision rule · failure modes · the weapon-type ceiling |
| **Alternative routes** | 3 | MIKE/PIKE · proxy jurisdiction · academic author routes |
| **Organisational** | 5 | Conditional Paper 4 · the A/B/C categories · overlap analysis · sequencing |

**The defensible phrasing is "roughly fifteen research directions, of which
about five are realistically reachable"** (see §4.10) — not "seventy-four
ideas." The first invites a serious conversation; the second invites
scrutiny it won't survive.

This is not a downgrade of the other ~59 items. The tactics and constraints
are arguably the more valuable half — they determine whether any data is
obtained at all. They simply are not research contributions, and should
never be counted as such.

---

## 2. Category A — Upgrades to existing work

| Currently | With real data |
|---|---|
| Spatial model trained on labels we invented | Trained on real labels → becomes an actual predictor |
| Evaluation is structurally circular | Evaluation is honest — we didn't write the answers |
| Lead-time is arithmetic on our own assumptions | Real, measured lead-time |
| Simulation seeded from literature-informed guesses | Anchored on real incident density (KDE or equivalent) |
| Spatial-side counterfactuals explain our own assumptions | Explain real relationships |
| Cost table is invented (four hypothetical scenarios) | Derived from real consequences: animals lost, arrests, response cost |
| Simulation findings F1–F4 hold "under stated assumptions" | Several become validated outright |
| Animal density in simulation is assumed | Set from real census counts |
| Attenuation model is a pure assumption | Measured, if distance-labelled audio is available |

## 3. Category B — Newly possible

**3.1 Pattern-oriented validation.** Compare the simulation's macro-patterns
against real ones — do simulated incidents cluster near water, roads,
dry-season, as real ones do? This is the standard ABM validation method and
it is *entirely closed to us today* because we have nothing to compare
against. Note the known limitation: matching macro-patterns is
plausibility, not proof of mechanism — many different wrong mechanisms
produce the same aggregate pattern.

**3.2 Measuring how wrong our assumptions were.** Take the
literature-informed parameters, compare them to observed reality, publish
the gap. *"Simulation parameters drawn from literature diverge from observed
patterns by X"* is a finding nobody has, and it is useful to every future
simulation-based conservation study — not just this one.

**3.3 Sim-to-real transfer.** Train on simulation, test on real; measure the
gap in both directions. An active research area with no conservation
examples.

**3.4 Causal deterrence estimation.** Does patrol presence actually reduce
poaching, and by how much? Requires real treatment data — currently dead in
the roadmap, revivable only with patrol records.

**3.5 Real-world lead-time.** The headline metric stops being "under
assumptions" and becomes actual minutes of warning against actual incidents.

**3.6 Fitting adversary behaviour instead of writing it.** Learn poacher
behaviour from where incursions actually occurred relative to what was
available — inverse reinforcement learning, or a discrete-choice/step-
selection formulation. **This is the only thing that breaks *structural*
circularity** (see NOVELTY.md's RL section): it moves the behaviour model
from "rules I wrote" to "behaviour estimated from data."

**3.7 Prospective validation.** Predict forward, wait, check. Requires
ongoing data access, but it is the strongest possible form of evidence and
essentially nobody in this space does it.

**3.8 Validated sensor placement.** Optimise placement against where poaching
actually happens, rather than against simulated incidents — the single most
directly deployable output in the entire project.

## 4. Category C — Genuinely new research directions

Nine directions that exist nowhere in the current plan. Each is stated with
the data it needs and the claim it would support.

### C1 — Learned abstention thresholds

**Now:** the abstention band is hand-tuned.
**With data:** learn the threshold that minimises real expected operational
loss:

```
a*(x) = argmin_a  Σ_y  P(y | x) · C(a, y)
```

where `x` is acoustic + spatial + temporal evidence, `y` the verified
outcome (false alarm / confirmed threat / wildlife harm), and `C(a, y)` the
operational cost of dispatching, delaying, abstaining, or missing.

**Novel because:** abstention bands in conservation ML are hand-tuned
everywhere. Nobody learns them from real operational cost.
**Needs:** alert-response lifecycle records (§2.4) + incident ledger.

### C2 — Ranger trust modelling (empirical alert fatigue)

**Now:** we *assume* false alarms erode trust. Untested.
**With data:** measure it — does response latency increase after false
alarms? Is there a trust threshold below which alerts get ignored? Does
recovery occur after a run of true positives?

**Novel because:** this would be the **first empirical measurement of alert
fatigue in conservation.** ACUMEN's entire premise rests on this effect
existing, and no one has ever measured it.
**Needs:** alert-response lifecycle records with timestamps, over time.
**Assessment: the single strongest idea in this document** — it tests the
project's own foundational assumption.

### C3 — Detection-bias-aware calibration

**Now:** calibration assumes labels are unbiased.
**With data:** they aren't — incidents are only recorded where patrols
looked, so

```
P(threat | x, patrolled)  ≠  P(threat | x)
```

Producing honest confidence under known observation bias is an **open
problem** in conservation ML.

**Novel because:** it is unsolved, and it is a direct extension of N1, the
project's core contribution — not a side quest.
**Needs:** patrol coverage + incident ledger, joined.

### C4 — Active learning for patrol routing

**Now:** route patrols to highest risk (what PAWS does).
**With data:** route to highest *uncertainty*, so each patrol maximises what
the model learns:

```
target = argmax_i  Uncertainty(x_i) × Accessibility(i)
```

**Novel because:** uncertainty-driven data collection is a different
objective from risk-driven patrol routing. It also directly attacks C3's
bias problem at the source.
**Needs:** patrol data + incident outcomes.

### C5 — Counterfactuals as ranger training material

**Now:** counterfactuals explain alerts to developers.
**With data:** test whether showing rangers *"this fired because of X; absent
X, no alert"* improves their own calibration and appropriate trust.

**Novel because:** a human-factors study in conservation AI — first of its
kind in this domain.
**Needs:** ranger participation and feedback, alert outcomes. Requires
ethics clearance.

### C6 — Alarm-response asymmetry across species (species as sentinels)

**Now:** simulated animals all react similarly.
**With data:** do elephant alarm calls predict human presence better than
zebra? Which species is the most reliable sentinel?

**Novel because:** an ecological finding the system produces as a byproduct.
**Needs:** field audio + telemetry + incident ledger.

### C7 — Adversarial adaptation over time

**Now:** we assume poachers adapt (standard game-theoretic assumption).
**With data:** measure whether incident distributions actually shift after
detection is deployed — geographically, or by method (e.g. shooting →
snaring).

**Novel because:** it is the empirical test of an assumption that is
universally made and never validated.
**Needs:** multi-year incident data spanning a deployment change.

### C8 — Optimal abstention under ranger scarcity

**Now:** abstain when confidence is low.
**With data:** when rangers are the bottleneck — Kenya runs a ~1,000-ranger
deficit — the question is not *"is this a threat?"* but *"is this worth one
of my few available responses?"* Abstention becomes **resource allocation**,
not just uncertainty quantification.

**Novel because:** it connects the project's own headline constraint to its
own headline mechanism. Reframes N1 from a statistical property into an
operations-research problem.
**Needs:** patrol capacity + incident ledger + response records.

### C9 — Hierarchical threat verification

**Now:** binary threat / no-threat.
**With data:** model a verification ladder:

```
y ∈ { 0: no threat
      1: suspicious cue
      2: ranger verification required
      3: confirmed illegal activity
      4: animal injury or mortality linked to threat }
```

**Novel because:** not every gunshot is poaching; not every human presence
is illegal. This is a richer and far more operationally faithful problem
formulation than binary classification — and the `verification_status` and
`case_outcome` fields requested in DATA_REQUIREMENTS.md are exactly what
make it estimable.
**Needs:** incident ledger with verification status.

### C10 — Live-operations extensions (needs infrastructure this project doesn't have)

Ten more ideas surfaced from `ACUMEN_Master_Blueprint_v3.html` (session
2026-09-09 review), all requiring live, deployed infrastructure — patrol
GPS feeds, community-reporting channels, multi-species collar networks, a
real sensor network to monitor — that this project does not have and
cannot simulate meaningfully. Correctly left as future work, not built:

| Idea | What it would add | What it needs |
|---|---|---|
| **Community intelligence prior** | A verified community report temporarily elevates a cell's spatial risk for a time window — a human-eyewitness signal satellites can't see | A community-reporting channel and its verification process |
| **Patrol coverage modifier** | Adjusts alert urgency by how exposed a location is right now (unpatrolled vs. a ranger 2km away) | Live ranger GPS positions |
| **Patrol effort bias correction** | Corrects the bias that heavily patrolled areas show more incidents simply because someone was there to record them | Historical patrol logs — **this is the same idea as C3 (detection-bias-aware calibration) above, under a different name; no new action, already captured** |
| **Cross-site transfer prior** | Initialise the spatial model with general poaching patterns learned across many other protected areas before Tsavo-specific data refines it — a meta-learning warm start | Access to another organisation's multi-site dataset (e.g. an EarthRanger-scale deployment). **Distinct from Finding 2 (Belize↔Vietnam acoustic transfer) — that transfers an acoustic classifier across two audio corpora already in hand; this would transfer spatial risk patterns across protected areas, needing data this project has no route to** |
| **Outcome-driven retraining** | Verified alert outcomes become labelled training examples that retrain both branches — a stronger version of the (already-cut) bidirectional feedback loop | Incident-outcome logging over time |
| **Offline alert priority queue** | Alerts cache locally with an expiry window and deliver in priority order when connectivity returns, so the system stays useful in real dead-zones | An offline-first mobile/field architecture |
| **Multi-species convergence score** | One species fleeing a zone is a weak signal; three species simultaneously fleeing is a strong one — composite disturbance across species | Multi-species live GPS tracking |
| **Source reliability weighting** | Each alert source (sensor, reporter) gets a dynamic credibility score from its track record, weighting its contribution to the fused confidence | Multiple sources with a track record over time |
| **Patrol recency decay** | Poachers avoid freshly patrolled areas; a cell's effective risk should dip after a patrol sweeps it and recover over time | Patrol-movement data — **already named as an aspiration in `DATA_SOURCES.md`'s "what patrol data unlocks," not newly identified** |
| **Tactical response engine** | Fastest route, estimated response time, recommended team size, likely escape routes for a dispatched alert | A real road/terrain network; a lighter version (response time + team size only) is feasible without one |

## 4.10 Reachability — which of these the data actually permits

**"Restricted" and "does not exist" are different problems.** A restricted
dataset can be released by a willing partner. A dataset that was never
collected cannot be produced by anyone, at any level of goodwill. Several
directions above depend on the second kind, and that needs stating before
any of them is presented as a plan.

| Direction | Enabling data | Does it plausibly exist? |
|---|---|---|
| C3 detection-bias-aware calibration | Patrol coverage + incidents | **Yes** — SMART-style patrol records are standard practice |
| C4 active learning for patrol routing | Patrol + incident outcomes | **Yes** |
| C6 species as sentinels | Field audio + telemetry + incidents | **Yes**, though it needs three datasets joined |
| C8 abstention under scarcity | Patrol capacity + incidents | **Yes** |
| C9 hierarchical threat verification | Incident ledger with verification status | **Yes** — the most reachable of all |
| C1 learned abstention thresholds | Alert-response records **with confidence scores** | **Doubtful** — presupposes an automated alerting system already running and logging model confidence |
| C2 ranger trust / alert fatigue | Alert → dispatch → arrival → verification timeline, over time | **Doubtful** — same dependency. This is the strongest idea in the document and possibly the least obtainable |
| C7 adversary adaptation | Multi-year incidents spanning a detection deployment | **Doubtful** — requires a deployment to have happened and been recorded |
| C5 counterfactuals as ranger training | Ranger participation, ethics clearance | **Not a dataset at all** — a human-subjects study |

**Realistic count: about five of the nine are reachable** with data that
plausibly exists somewhere. Most of Category B (§3) is also reachable, since
it needs only the incident ledger.

### What each dataset unlocks on its own

Partial data is still useful, and this mapping is the most practical table
in the document for a live conversation:

| If only this is obtained | What becomes possible |
|---|---|
| **Incident ledger alone** | Validated spatial model · real lead-time · pattern-oriented validation (§3.1) · measuring assumption error (§3.2) · sim-to-real gap (§3.3) · cost table grounded in reality · **C9** · the acoustic-ceiling measurement |
| **+ patrol records** | Detection-bias correction · causal deterrence (§3.4) · **C3** · **C4** · **C8** |
| **+ field audio** | Belize→Kenya transfer tested on Kenyan audio · attenuation measured (needs distance labels) · **C6** |
| **+ telemetry** | Movement models validated · alarm propagation checked against real movement |
| **+ alert-response records** | **C1** · **C2** |
| **+ multi-year spanning a deployment** | **C7** |
| **+ ranger participation** | **C5** |

## 5. Overlap analysis — what is actually distinct

Several of these sound similar. They are not, and the distinctions matter
when deciding which to pursue.

| Theme | Directions | What separates them |
|---|---|---|
| **Calibration under real constraints** | C1, C3, C8 | C1 optimises the *threshold*; C3 corrects *label bias*; C8 allocates *scarce response capacity*. Same layer, three different problems |
| **Human factors / trust** | C2, C5 | C2 *measures* trust decay; C5 *intervenes* to improve it |
| **Dynamics over time** | C7, C6 | C7 is adversarial (poachers adapting); C6 is ecological (species response) |
| **Patrol strategy** | C4, C3 | C4 is prospective (where to send patrols next); C3 is retrospective (correcting bias already in the data) |
| **Problem formulation** | C9, C1 | C9 changes the *label structure*; C1 changes the *decision policy* over it |

**Fully distinct, no overlap with anything else:** C2 (alert fatigue), C6
(sentinel species), C7 (adversary adaptation), C5 (counterfactual training).

## 6. Sequencing — thesis scope vs. beyond

**In scope for the current thesis** (doable now, or with only a partial
incident ledger):

- Everything already locked as N1–N3, S1–S3, F1–F4, M1–M4 (see
  [`NOVELTY.md`](NOVELTY.md)) — none of it depends on KWS data
- **C9 (hierarchical verification)** — needs only the incident ledger, and
  it strengthens the existing problem formulation rather than adding a new
  research thread
- **C1 (learned abstention thresholds)** — needs alert outcomes; falls
  naturally out of the existing cost-aware work (S1)

**Beyond the thesis — future research, if data and time allow:**
C2, C3, C4, C5, C6, C7, C8, plus Category B items 3.4 (causal deterrence),
3.6 (fitting adversary behaviour), and 3.7 (prospective validation).

Strongest three of those, on novelty and defensibility: **C2** (nobody has
measured alert fatigue), **C3** (an unsolved methodological problem), **C7**
(the untested assumption everyone relies on).

## 7. Constraints that apply to all of it

**Class imbalance is a harder constraint than sample size.** Even 500
incidents across a 22,000 km² landscape gridded into cells produces extreme
imbalance — PAWS-family work reports ratios up to 1:200. Consequences:
evaluate with precision-recall rather than ROC, choose negative sampling
deliberately and document it, and expect calibration to be the hard part.

**Small N validates the existing architecture choice.** A realistic ceiling
of a few hundred to ~1,500 incidents is exactly the regime where gradient-
boosted trees on zonal covariates work and a CNN on raw imagery does not.
The spatial architecture was already correctly sized for the data that
actually exists — worth stating explicitly rather than leaving as luck.

**Ask what exists before asserting a number.** Requesting "1,000+ incidents"
from a landscape whose recorded total may be far lower signals we haven't
done our homework. Better: state minimum viable (~200), state what each
volume tier unlocks, and ask the holder what the real figure is.

**A decision rule for late-arriving data.** Data arriving mid-thesis is
disruptive, not purely good. Decide the cutoff *in advance*: before an
agreed date → integrate into the thesis; after → it becomes a follow-up
paper and the thesis ships as planned. Without a rule set beforehand, the
temptation to re-do the spatial chapter at month ten is very hard to
resist.

**Authorisation is a timeline item.** NACOSTI permit, agency research
approval, institutional ethics clearance. These plausibly gate everything
and should run in parallel with development, not after it. C5 (human
subjects) needs ethics clearance regardless of data access.

## 8. What can be done with no partner data at all

> **The standing gap, stated plainly: nothing has actually been requested
> from anyone yet.** The k4all enquiry about their public poaching dataset,
> and the request for the Gitahi et al. Tsavo records via supervision, have
> both been outstanding for the length of the project. Every dataset in
> [`DATA_REQUIREMENTS.md`](DATA_REQUIREMENTS.md) is currently
> hypothetical for the simple reason that no one has been asked. That is
> the single largest unforced gap in this plan, and it is free to close.

Nothing else here is blocked either; these are actionable now:

| Action | Value |
|---|---|
| **Build the ingestion module for the requested schema** before asking | Turns "we would build the slot your data fits" into "the slot already exists" — a materially stronger position, and it costs one module |
| **CITES MIKE / PIKE data** | Real, aggregated, public illegal-killing proportions by site. Enables a genuine macro-pattern plausibility check against *real* numbers — currently impossible in any form |
| **Proxy jurisdiction** | If any region publishes georeferenced incident data, de-simulate the spatial branch on real incidents from elsewhere, then discuss transfer to Tsavo. Converts simulated findings into real-data findings without needing a Tsavo partner at all |
| **Pre-draft the data-sharing agreement** | Removes friction and signals seriousness before the first conversation |
| **Publish the data specification itself** | "Here is precisely the schema a conservation alerting system needs" is a small but real contribution, and it is already written (§2 of DATA_REQUIREMENTS.md) |

## 9. Failure modes to plan for

Real data can go wrong in specific, predictable ways. Naming them in advance
prevents a scramble later.

| Failure mode | Consequence | Mitigation |
|---|---|---|
| **N is far smaller than hoped** (e.g. 60 incidents) | Cannot train a spatial model; calibration unstable | Fall back to macro-pattern plausibility only; pool with HWC and veterinary records; report honestly rather than over-modelling |
| **Most incidents are snaring, not shooting** | The acoustic branch's real-world ceiling is low | This is a finding, not a failure — report the measured acoustic-detectable fraction. It is exactly the kind of honesty the project claims to practise |
| **Severe detection bias, no patrol data to correct it** | Risk map learns *patrol routes*, not poaching | Do not claim spatial validation; use the data for temporal/seasonal analysis only |
| **Data arrives too late** | Timeline chaos | The §7 decision rule |
| **Coordinates coarsened beyond usefulness** (e.g. 50 km cells) | Too coarse for zone-level risk | Still supports seasonality, method mix, and the acoustic-ceiling estimate |
| **Data arrives under terms that forbid publication** | Results unpublishable | Agree publication terms *before* accepting data, not after |
| **Real results are worse than simulated ones** | Uncomfortable, not invalid | Expected, and reportable. A measured sim-to-real gap is item 3.3 — a contribution in itself |
