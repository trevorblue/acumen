# Publication Strategy — Thesis, Papers, PhD Positioning

Locked 2026-09-07, alongside [`NOVELTY.md`](NOVELTY.md) (the contributions
this all leads with) and [`ROADMAP.md`](ROADMAP.md) (the build order that
produces the results this depends on). Full debate record at
[`ACUMEN_Findings_Convergence_Report.md`](../ACUMEN_Findings_Convergence_Report.md).

> **Everything here is downstream of results that don't exist yet.** This
> document is planning, not a substitute for `acoustic/ingest.py`. See
> NOVELTY.md's closing "meta-warning" before treating any of this as the
> next action.

## Thesis title (recommended)

> **"ACUMEN: A Calibrated, Abstaining Multimodal Wildlife-Threat Alerting
> Framework — Honest About Its Own Uncertainty"**

## Abstract structure (recommended)

1. **Problem** — real poaching incident data are withheld for operational
   security, so claiming "we detect real poaching" is unverifiable.
2. **Reframe** — instead, claim "we are honest about our uncertainty."
3. **Core contributions** — N1 (calibrated abstaining fusion), N2 (lead-time
   metric), N3 (counterfactual explanations).
4. **Supporting contributions** — S1 (cost-aware alerting), S2 (confidence
   decay), S3 (dual-backbone ablation).
5. **Simulation findings** — F1-F4 (alarm propagation, sensor placement,
   multi-poacher load, sensitivity analysis) — framed as method behaviour
   under stated assumptions.
6. **Methodology contributions** — M1-M4 (covariate-weighted scenarios,
   audio-grounded simulation, CRW+SSF+Boids, dynamic counterfactuals) —
   mentioned, not led with.
7. **Conclusion** — this establishes feasibility and provides an explicit
   validation roadmap for real-data deployment (see NOVELTY.md's "not
   settled" table for exactly what real data would upgrade which claim).

## Thesis-worthy? Publishable?

**Thesis-worthy: yes, comfortably.** N1-N3 alone (real acoustic data) clear
an MSc bar under a novelty-required-but-bounded-at-~60%-similarity standard.
Adding F1-F4 puts it above. Honest ceiling: solid and defensible, not
headline-grabbing — examiners reward defensible-and-proven over
ambitious-and-hollow.

**Publishable: yes, with a ceiling.**

| Realistic | Not realistic |
|---|---|
| Workshop papers (NeurIPS/ICML "AI for Social Good", climate/biodiversity workshops) | Top-tier ML venues |
| Ecological Informatics, Remote Sensing in Ecology & Conservation, Methods in Ecology & Evolution, Environmental Modelling & Software, Ecological Modelling, AAMAS | Nature / Science tier |
| arXiv preprint (cs.LG, cs.CV, q-bio.QM), EcoEvoRxiv | |

**What caps it:** simulation-only validation for the Tier-2 (F1-F4) results
— reviewers will ask "why believe this without deployment data?" There's an
answer (methodological contribution under stated assumptions), but expect
the pushback. **What lifts it:** the cross-region transfer finding (real
Belize↔Vietnam data, no simulation caveat at all) is the cleanest
standalone publishable unit in the whole project.

## The three-paper structure

| Paper | Contributions | Title (draft) | Why this order | Target venues |
|---|---|---|---|---|
| **1 — Cross-region acoustic transfer** | S3 (dual-backbone ablation) + the Belize↔Vietnam transfer-degradation result | "Cross-Region Gunshot Detection for Wildlife Conservation: Measuring Transfer Degradation and Augmentation Benefits" | Real data only, clear measurable results, minimal caveats, can be written first, needs nothing from the simulation | ICASSP, NeurIPS/ICML "AI for Social Good" workshop, arXiv preprint + journal extension later |
| **2 — Core method** | N1, N3 (+ S1, S2 as supporting) | "Trustworthy Wildlife-Threat Alerting: Calibrated Multimodal Fusion with Counterfactual Explanations" | The methodological core; needs calibration, abstention, and counterfactuals fully implemented | Ecological Informatics, Methods in Ecology and Evolution, AAAI/ICML "AI for Social Good" workshops |
| **3 — Robustness & simulation** | F1-F4 + M1-M4 | "Evaluating Wildlife-Threat Alerting under Adaptive Adversaries and Multi-Threat Scenarios: A Simulation-Based Robustness Study" | Depends on the full simulation (RL, multi-poacher, sensor experiments) being built — strongest as a follow-up to Paper 2 | Ecological Modelling, Environmental Modelling & Software, AAMAS (agent-based modelling conference) |

Note N2 (the lead-time metric itself, as a proposed evaluation framework)
sits conceptually with Paper 2's methodological core even though its
demonstration leans on the simulated timeline — introduce the metric in
Paper 2, report its Tier-2 behaviour (F1/F2) in Paper 3.

**Conditional Paper 4 — validation on real data.** If georeferenced
incident records are obtained (see
[`DATA_REQUIREMENTS.md`](DATA_REQUIREMENTS.md)), a fourth paper becomes
available: validating the spatial branch and the lead-time metric against
real Tsavo incidents, and reporting the simulation-to-reality gap. This is
strictly conditional — it is not planned work, and the thesis does not
depend on it. See [`RESEARCH_PROGRAMME.md`](RESEARCH_PROGRAMME.md) §7 for
the decision rule on data arriving mid-thesis: past an agreed cutoff date,
real data becomes this paper rather than a thesis chapter, so the thesis
ships on schedule either way.

## Final checklist (verify before treating this as recorded)

- [x] N1-N3 are the core novelty claims
- [x] S1-S3 are supporting (not novel, but the project's own design)
- [x] F1-F4 are simulation findings (method behaviour, not reality)
- [x] M1-M4 are methodology contributions (claim modestly)
- [x] O1-O15 map correctly to contributions and phases (`ROADMAP.md`)
- [x] Never claim animal realism, real poaching prediction, or real Tsavo
      lead-time (`NOVELTY.md`, "explicitly dead / cut")
