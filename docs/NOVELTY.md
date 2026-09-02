# Novelty — What's Actually New Here, and What Isn't

Academic honesty about novelty is treated as a first-class engineering
constraint in this repo, not a marketing exercise. This document exists so
nobody — including a future contributor — accidentally overclaims.

## The three genuinely novel components

| Component | The claim | Why it's defensible |
|---|---|---|
| **Modality-aware calibrated, abstaining fusion (N1)** | Confidence is jointly calibrated conditional on which modality is present/missing (`m`), not calibrated-then-averaged | Demonstrable on any labelled data, real or simulated — a property of the *method*, not of having real poaching data |
| **Lead-time evaluation metric** | Score alerts on warning time delivered, not just accuracy | Lead-time metrics exist in disaster/hydrology but not wildlife alerting — likely the easiest genuine-novelty path |
| **Counterfactual explanations for wildlife alerts** | "If X were different, this alert would not have fired" | Established in credit scoring / cybersecurity; absent from wildlife-threat alerting. Honest on the acoustic side (real data), illustrative on the spatial side (simulated) — see the scoping rule in `explain/counterfactual.py` |

## Supporting, not novel (own them, don't oversell them)

N2 (cost-aware alerting) and N3 (confidence decay) are established ML
techniques. They are the project's own ideas — nobody else supplied them —
but ownership and novelty are different questions. Present them as sound,
well-justified supporting components, never as novel contributions.

## Explicitly dead / cut

Multimodal-system-as-novelty (recombination isn't novelty) · first-GEE-for-Tsavo
(geography isn't novelty; Instant Detect 2.0 already runs in Kenya) ·
bidirectional feedback loop (needs live operational data) ·
zero-hardware-as-contribution (a property, not a finding) · seasonal risk as
novelty (Rashidi et al. 2016 overlap) · quantum extensions (no technical
need) · Kenya-as-novelty · causal deterrence without real SMART data
(circular) · continual learning (wrong shape for static data) · any "first
ever" wording · any claim of predicting real poaching.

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
- Counterfactuals are explicitly scoped by which side of that line they draw
  from (`explain/counterfactual.py`).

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
