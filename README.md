<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg">
  <img alt="ACUMEN. Acoustic-Covariate Unified Monitoring for Ecological Networks. Tsavo, Kenya." src="docs/assets/banner-light.svg">
</picture>

Most wildlife-threat alerting systems report a number and leave you to guess
how much to trust it. ACUMEN reports a number, states how much that number
should be trusted, and declines to answer when the evidence does not support
one.

That third behaviour is the point of the project.

---

## The premise

A ranger force is the binding constraint on response. In Tsavo that force is
small and the area is roughly 22,000 km². An alert that cannot be trusted is
operationally worse than no alert at all, because it spends the one resource
that is already scarce.

The arithmetic is unforgiving. Suppose fifty sensors record continuously in
three-second windows. That is 1.44 million windows a day. Across the whole
park there might be three real gunshot detections in that time, a base rate
of roughly two in a million. Now deploy a classifier that is 99% accurate:

```
true positives   =        3 × 0.99   ≈       3
false positives  = 1,440,000 × 0.01  =  14,400

precision = 3 / 14,403 ≈ 0.02%
```

Ninety-nine point nine eight percent of its alerts are wrong. A 99% accurate
model is operationally worthless here, and reporting its accuracy would be a
form of lying.

So ACUMEN optimises for something else. Its confidence is calibrated, meaning
that when it says 0.8 it is empirically right about 80% of the time. When the
fused evidence lands in an ambiguous band it returns `ABSTAIN` rather than
guessing, and it says what would have to change for it to commit. Rarity is
not an obstacle this project works around. It is the reason the project needs
to exist.

## What it decides

Every observation resolves to one of three outcomes, never to a bare score.

| Outcome | When | What the ranger gets |
|:--|:--|:--|
| `ALERT` | calibrated probability above the upper threshold, and the expected cost of dispatch is justified | location, calibrated probability, contributing sensors, and the counterfactual |
| `ABSTAIN` | probability falls between the thresholds | nothing is paged; the item is watch-listed and a corroboration window opens |
| `NO_ALERT` | probability below the lower threshold | nothing |

An `ABSTAIN` is not a failure state. It is the honest answer to ambiguous
evidence, and it is the only one of the three that a conventional thresholded
classifier cannot produce.

## The system

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/architecture-tier-a-dark.svg">
  <img alt="ACUMEN Tier A system architecture" src="docs/assets/architecture-tier-a-light.svg">
</picture>

Three things in that diagram are worth pointing at.

**The simulation is the enclosure, not a box in the pipeline.** Layer L1 is a
virtual Tsavo: a 1 km grid carrying real terrain and vegetation covariates,
agents whose movement parameters are fitted from real lion telemetry rather
than invented, and an acoustic engine that attenuates a real gunshot waveform
by distance, air absorption, terrain occlusion and vegetation before mixing it
with real Kenyan ambience. Sensors inside it receive audio, not booleans, and
run the real trained classifier on it.

**Everything to the right of the Evidence Bus is tier-invariant.** The fusion,
calibration, abstention, cost and explanation layers are written once. Moving
from simulation to physical hardware changes what feeds L2 and changes nothing
downstream.

**Provenance is a type, not a convention.** Every record carries
`evidence_is_real` and `label_source` as non-nullable fields, and continuous
integration fails the build if a simulated label reaches an evaluation path.
That is the structural defence against circular evaluation, which is the
failure mode this repository is organised to avoid.

The full specification, including the two further tiers that unlock on partner
data and on field deployment, is in
[docs/ARCHITECTURE_TIERS.md](docs/ARCHITECTURE_TIERS.md).

## What is real and what is not

This distinction is load-bearing, so it is stated plainly rather than buried.

| | Status |
|:--|:--|
| Acoustic corpora | **Real.** 33 datasets, content-verified, roughly 18,700 gunshot recordings plus background, wildlife and ambience |
| Spatial covariates | **Real.** Earth Engine stack over a 1 km Tsavo grid |
| Animal telemetry | **Real.** 3,619 Movebank lion fixes, verified in-region |
| Acoustic classifier and its evaluation | **Real data, real labels.** The claim "this classifier detects gunshots" is fully provable |
| Cross-region transfer, Belize to Vietnam | **Real, measured.** A commonly assumed property, tested rather than asserted |
| **Poaching incident labels** | **Simulated.** Georeferenced records are withheld for operational security. Every output resting on them is scoped as illustrative |
| Lead-time figures | Computed over simulated event streams, which is what the objective specifies |
| Field deployment | **Designed and specified. Not demonstrated.** |

## The boundary

These are not modesty caveats. They define what the work is permitted to
claim, and crossing any of them turns a defensible result into an
indefensible one.

ACUMEN does not predict where poaching will occur. Its spatial risk surface is
illustrative, because no real answer key exists to validate it against. Its
simulation findings are findings about how the method behaves under stated
assumptions, never claims about how Tsavo behaves. The governing rule, applied
throughout:

> A simulation finding is real when it measures how the method behaves. It is
> not a finding when it claims how the world is.

The simulation itself is validated by the four means available without ground
truth: face validity, macro-pattern plausibility, global sensitivity analysis,
and internal consistency testing. None of them prove correspondence to
reality. That gap is permanent without real incident data, and it is reported
as an explicit validation roadmap rather than papered over.

## Where the numbers come from

Acoustic: Katsis (Belize AudioMoth gunshots and background), a Vietnam gunshot
corpus for the cross-region test, Nieves-Acaron and Kaggle for firearm
variety, ESC-50 and Freesound for environmental negatives, Xeno-Canto for
9,065 Kenyan wildlife recordings, ElephantVoices and a labelled elephant
corpus, and Cornell's Congo soundscapes for real forest audio.

Spatial: Earth Engine (elevation, slope, ruggedness, NDVI, NDWI, fire,
land cover, Sentinel-1 radar, nightlights), JRC surface water, HydroSHEDS
rivers, WorldPop, OpenStreetMap, WDPA boundaries, CHIRPS rainfall over five
years, GBIF and iNaturalist occurrences, and IUCN range polygons.

Per-dataset provenance, access route and verification status:
[docs/DATA_SOURCES.md](docs/DATA_SOURCES.md).

## Status

Data acquisition is complete. The codebase is Phase 1 scaffolding: every
module is a specified stub, a signature plus a docstring stating its contract,
not a trained model and not a placeholder.

| Phase | | |
|:--|:--|:--|
| 1 | Foundation | complete |
| 2 | Acoustic branch, dual backbone and ablation | next |
| 3 | Spatial branch, grid and risk model | data complete |
| 4 | Fusion, calibration, abstention | queued |
| 5 | Cost-aware alerting and confidence decay | queued |
| 6 | Lead-time metric | queued |
| 7 | Dashboard | queued |
| 8 | Counterfactual explanation | queued |
| 9a | Simulation environment | **core**, carries eight of fifteen objectives |
| 9b | Adaptive adversary | optional |
| 10 | Real-data revival, if a partner releases records | conditional |

## The repository

```
acoustic/     ingest, two-phase transfer learning, predict, dual-backbone ablation
spatial/      Earth Engine extraction, risk model, incident simulation
fusion/       the spine: fuse, calibrate, abstain, cost, decay
evaluate/     lead-time metric, calibration metrics, ablation tables
explain/      counterfactual generation
agents/       simulation environment and adversary
tests/        contract tests, including the label-leakage gate
docs/         architecture, novelty, roadmap, data, decisions log
```

## Running it

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

Earth Engine and Movebank access require your own credentials. `config.yaml`
holds paths and parameters; nothing is hardcoded.

## Documentation

| | |
|:--|:--|
| [ARCHITECTURE.md](docs/ARCHITECTURE.md) | module contracts and data flow |
| [ARCHITECTURE_TIERS.md](docs/ARCHITECTURE_TIERS.md) | the three tiers, the simulation build, tool choices and what was refused |
| [NOVELTY.md](docs/NOVELTY.md) | contribution taxonomy, what is claimed and at what strength |
| [ROADMAP.md](docs/ROADMAP.md) | phases and the fifteen objectives |
| [DATA_SOURCES.md](docs/DATA_SOURCES.md) | every dataset, its role and its access route |
| [DATA_REQUIREMENTS.md](docs/DATA_REQUIREMENTS.md) | what is being requested from partners, and why |
| [DECISIONS_LOG.md](docs/DECISIONS_LOG.md) | methodological decisions with their reasoning |
| [PUBLICATION_STRATEGY.md](docs/PUBLICATION_STRATEGY.md) | intended outputs |

## Citation

```bibtex
@software{vuhyah_acumen,
  author  = {Vuhyah, Trevor},
  title   = {ACUMEN: Acoustic-Covariate Unified Monitoring for Ecological Networks},
  year    = {2026},
  url     = {https://github.com/trevorblue/acumen}
}
```

MSc Data Science and Analytics, Strathmore University, Nairobi. Study site:
Tsavo Conservation Area, Kenya.

## License

MIT, see [LICENSE](LICENSE).

---

<sub>The name is literal before it is figurative. **Acoustic** and
**Covariate** are the two evidence streams. **Unified Monitoring** is the
fusion spine that combines them into one calibrated judgement. **Ecological
Networks** is the setting: connected habitat, connected sensors, connected
rangers. Acumen also means judgement under uncertainty, which is the only
thing this system genuinely claims to have.</sub>
