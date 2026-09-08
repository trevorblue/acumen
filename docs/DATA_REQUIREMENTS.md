# Data Requirements & Partnership Opportunities

> **Status.** ACUMEN runs end-to-end today on real public acoustic data and
> clearly-labelled simulated spatial scenarios. The system is functional and
> demonstrable now. What it cannot yet do is validate its spatial
> predictions against real outcomes — because real georeferenced incident
> data is, appropriately, restricted.
>
> This document states exactly what data would close that gap, in what
> volume, what we deliver in return, and what becomes possible. It is
> written to be readable by a potential data partner.
>
> Companion document: [`RESEARCH_PROGRAMME.md`](RESEARCH_PROGRAMME.md) —
> the full internal research agenda these datasets would open up, held
> separately because a partner needs the *deliverables*, not the research
> wish-list.

---

## 1. What ACUMEN does today

- **Acoustic detection** — trained and evaluated on real gunshot and
  environmental audio (Belize and Vietnam corpora, ~23GB), including a
  cross-region transfer study
- **Spatial risk mapping** — built on real Earth-observation covariates for
  Tsavo: terrain, vegetation, surface water, roads, settlements, population,
  fire, protected-area boundaries, land cover, radar, nightlights
- **Calibrated fusion** — combines both signals into an alert whose stated
  confidence is statistically honest, and which **abstains** rather than
  guessing when evidence is weak
- **Explainable alerts** — each alert reports what drove it, and what would
  have had to differ for it not to fire

**The honest limitation:** the spatial layer is trained on *simulated*
incident labels. It demonstrates that the machinery works. It does not
demonstrate that it predicts real poaching, and we do not claim that it
does.

## 2. What we are seeking

Seven datasets, grouped by how much they change what ACUMEN can claim.
Each entry states the **minimum viable** volume, not just the ideal — we
can do useful work with partial data, and we would rather receive a
coarsened subset than nothing.

> **What makes every item below easier to say yes to.** Any of these
> degraded forms is acceptable — we would rather have a coarsened subset
> than nothing, and nearly every analysis survives them:
>
> - **Spatial coarsening** — 5 km (or larger) grid cells instead of points
> - **Jittered coordinates** — positions randomly displaced within a known
>   radius, preserving spatial statistics while destroying point precision
> - **Temporal coarsening** — week or month instead of exact timestamps
> - **Aggregated counts** — per zone, per season, with no individual records
> - **Anonymised identifiers** — for patrols, rangers, sensors, animals
> - **Embargoed release** — data held under a delay, or results reviewed
>   before publication
> - **Historical-only** — records more than five years old are far less
>   operationally sensitive than recent ones and still break the core
>   methodological problem. *Even a pre-2020 subset alone would be valuable*

### 2.0 At a glance — and where to start

Two independent axes: how much a dataset changes what ACUMEN can claim, and
how difficult it is to release. **They are not the same question**, and the
best place to start is the bottom-left of this table, not the top.

| Dataset | Value to the work | Release difficulty | §|
|---|---|---|---|
| Georeferenced incident ledger | Critical | High (low if historical/coarsened) | [2.1](#21-georeferenced-incident-ledger) |
| Ranger patrol / SMART records | Critical | Medium–high | [2.2](#22-ranger-patrol-records-smart-or-equivalent) |
| Field acoustic recordings | Critical | **Very low** (unlabelled ambience is near-zero sensitivity) | [2.3](#23-field-acoustic-recordings) |
| Alert-response lifecycle | High | Medium | [2.4](#24-alert-response-lifecycle-records) |
| Veterinary / mortality records | High | Low–medium (often a separate, lighter process) | [2.5](#25-veterinary--mortality-records-kws-and-partner-units-eg-swt) |
| Animal telemetry | High | High for rhino, medium otherwise | [2.6](#26-animal-telemetry-elephant-rhino-other) |
| Negative / ranger observations | High | **Low** (contains no incident information at all) | [2.7](#27-ranger-observations--negative-records) |
| Response-time distributions | Medium–high | **Very low** (aggregate statistics only) | [2.8](#28-supporting-records) |
| Human-wildlife conflict records | Medium–high | **Low** (routinely less restricted than poaching records) | [2.8](#28-supporting-records) |
| Census / ranger posts / water points / weather | Medium | **Very low** | [2.8](#28-supporting-records) |

> **If only a little can be released, ask for these four first.** They are
> individually low-sensitivity, and together they still meaningfully advance
> the work: unlabelled field audio, response-time distributions,
> human-wildlife conflict records, and negative patrol observations. None
> of the four discloses where poaching happened.

### Tier 1 — Critical (transforms the work)

---

#### 2.1 Georeferenced incident ledger

**Purpose:** the single dataset that converts every spatial result from
illustrative to validated.

| | |
|---|---|
| Minimum viable | ~200 incidents |
| Strong | 500–1,000 incidents |
| Ideal | 1,000+ across 8–10 years |
| Time coverage | 3 years minimum · 5–8 strong · 8–10+ ideal (captures seasonal cycles, drought/flood periods, policy changes) |
| Spatial coverage | Must span Tsavo East **and** West; ideally Ngulia Rhino Sanctuary, Taita Hills, adjoining conservancies |

**Fields requested** (all optional except date, location, and category —
partial records are still useful):

```text
incident_id_anonymised              # de-identified unique ID
event_date                          # YYYY-MM-DD
event_time_or_window                # HH:MM, or "morning/afternoon/night"
latitude_or_grid_cell               # decimal degrees OR 5km grid cell ID
longitude_or_grid_cell              # decimal degrees OR 5km grid cell ID
protected_area_or_zone              # e.g. "Tsavo East - Zone 3"
incident_category                   # gunshot · snaring · poisoning · spearing · arrow ·
                                    #   illegal entry · poacher camp · carcass discovered ·
                                    #   HWC · illegal grazing · charcoal · logging ·
                                    #   vehicle intrusion · fire · natural mortality · unknown
incident_subcategory                # optional, e.g. snare type (wire/rope)
species_affected                    # elephant · rhino (black/white) · buffalo · zebra · other
number_of_animals                   # integer
age_class                           # adult · sub-adult · juvenile · calf · unknown
sex                                 # male · female · unknown
weapon_or_method                    # rifle · spear · arrow · snare · poison · vehicle · unknown
detection_source                    # patrol · ranger observation · community report ·
                                    #   camera trap · acoustic sensor · drone · other
response_time_if_available          # minutes/hours from detection to ranger arrival
case_outcome                        # carcass recovered · tusks recovered · arrest ·
                                    #   snare removed · camp destroyed · no action · unknown
verification_status                 # confirmed · probable · suspected · false alarm · unknown
carcass_age_category                # fresh (1-3 wks) · recent (3 wks-1 yr) · old (>1 yr) · unknown
tusk_recovery_status                # recovered · tuskless · missing · unknown
institution_reporting               # KWS officer · MIKE site officer · police · community · other
linked_patrol_id_if_any             # anonymised patrol ID, if found during a patrol
```

**Why specific fields matter beyond the obvious:**

- **`weapon_or_method` is the most under-appreciated field in this entire
  document.** ACUMEN's acoustic branch detects *gunshots*. If most Tsavo
  incidents are snaring rather than shooting, that is a hard ceiling on what
  any acoustic system can contribute — and we would rather know that number
  and report it honestly than build around an assumption.
- `carcass_age_category` recovers an approximate time-of-death when no
  timestamp exists, and — combined with `response_time` — establishes the
  **current real detection latency**, which is the baseline our lead-time
  work has to beat to mean anything.
- `verification_status` tells us label quality. Treating "suspected" and
  "confirmed" as the same label would quietly corrupt calibration.
- `detection_source` reveals how incidents are actually found today.
- `linked_patrol_id_if_any` is what makes detection-bias correction possible
  (see §2.2).

**Sensitivity safeguards we commit to:** 5 km grid cells instead of points ·
week- or month-level dates · aggregated outputs only, never point-resolution
maps in any publication or demo · a signed data-sharing agreement with
explicit use restrictions · data never enters the public repository (already
enforced by `.gitignore`).

---

#### 2.2 Ranger patrol records (SMART or equivalent)

**Purpose:** incidents are only recorded where patrols looked. Without
patrol coverage, both the model and its confidence estimates silently
inherit that bias.

| | |
|---|---|
| Minimum viable | ~500 patrol records |
| Strong | 5,000–50,000 records |
| Ideal | 10,000+ patrols, 100,000+ GPS points |
| Time coverage | **Must overlap the incident window** — otherwise bias correction is impossible |

```text
patrol_id_anonymised                # de-identified unique ID
patrol_start_time / patrol_end_time # YYYY-MM-DD HH:MM
patrol_type                         # routine · targeted · response · joint operation
patrol_mode                         # foot · vehicle · aerial · other
team_size                           # integer
track_geometry_or_grid_visits       # GPS track OR list of grid cells visited
observation_time                    # YYYY-MM-DD HH:MM
observation_grid_cell               # 5km grid cell ID
observation_type                    # threat · wildlife sighting · human activity · vehicle · other
threat_type                         # gunshot · snare · poacher camp · illegal grazing ·
                                    #   charcoal · logging · other
species_if_relevant
effort_minutes                      # active patrolling time
distance_patrolled_km
detection_method                    # visual · auditory · track · camera trap · community report
outcome                             # arrest · snare removed · camp destroyed · warning · no action
linked_incident_id_if_any           # anonymised incident ID
```

**Why it matters:** `track_geometry_or_grid_visits` lets us model *where
rangers actually looked*, which separates "no threat there" from "nobody
checked." `observation_type` provides the **negative observations** that
detection-probability modelling requires (see §2.7).

**Safeguards:** grid-cell summaries instead of raw tracks · no ranger names,
team affiliations, or operational tactics.

> **A much lower-sensitivity version of this ask exists.** If raw patrol
> tracks cannot be released, **patrol-effort aggregates alone**
> — patrol-hours per grid cell per month, with no routes, times, or team
> details — are enough for the single most important use: correcting for
> the fact that incidents are only recorded where rangers looked. This
> version discloses no operational pattern and should be considered the
> default ask if the full records are restricted.

---

#### 2.3 Field acoustic recordings

**Purpose:** our acoustic models are trained on Belize and Vietnam audio.
We can measure how well they transfer *between those two*, but we have no
Kenyan field audio to test against. Even a small sample tells us how much
local adaptation is needed.

| | |
|---|---|
| Minimum viable | 20–50 hours of Tsavo ambience |
| Strong | 200+ hours |
| Distance-labelled clips | 50 minimum · 200+ strong |

> **Lowest-sensitivity high-value ask in this document.** Even *unlabelled
> ambient recordings* with no incidents in them are valuable — they are the
> target-domain background needed to adapt a classifier trained elsewhere.

```text
recording_id
sensor_id_anonymised
sensor_location_or_grid_cell        # can be coarse
start_time / end_time               # YYYY-MM-DD HH:MM:SS
sample_rate                         # e.g. 44100 Hz
habitat_type                        # savanna · woodland · riverine · other
weather_if_available                # rain · wind · clear · other
event_label                         # gunshot · vehicle · elephant · bird · rain · wind · other
label_confidence                    # high · medium · low
event_timestamp_within_recording    # seconds from start
linked_incident_id_if_any
distance_to_known_sound_source      # metres, if known (e.g. from controlled tests)
```

**Why `distance_to_known_sound_source` matters:** ACUMEN's sound-attenuation
model is currently a pure assumption — we chose the coefficients from
physics and literature, and nothing validates them. Even 50 distance-labelled
clips would turn an assumption into a measured parameter.

**Safeguards:** coarsen sensor locations · omit exact deployment dates for
active sensors · de-identified metadata only.

---

### Tier 2 — Highly valuable (opens new analysis)

---

#### 2.4 Alert-response lifecycle records

**Purpose:** measures *operational* utility, not just detection accuracy.
This is the dataset that would let us study whether honest alerting actually
changes ranger behaviour.

| | |
|---|---|
| Minimum viable | 100–200 closed alert cases |
| Strong | 1,000–10,000+ |

```text
alert_id_anonymised
alert_time                          # YYYY-MM-DD HH:MM
alert_location_or_grid_cell
alert_source                        # acoustic sensor · camera trap · ranger observation ·
                                    #   community report · drone · other
alert_category                      # gunshot · vehicle · human presence · animal alarm · other
alert_confidence_if_available       # model score (0-1) or ranger-assessed likelihood
dispatch_time / ranger_arrival_time / verification_time
verification_result                 # confirmed threat · false alarm · inconclusive
response_action                     # arrest · snare removal · camp destruction · warning · none
outcome
response_delay_minutes              # computed
linked_incident_id_if_any
```

**Why it matters:** the full timeline `alert → dispatch → arrival →
verification` is the only way to measure whether false alarms erode ranger
response over time — the assumption ACUMEN's entire premise rests on, and
which nobody has measured. `alert_confidence` paired with
`verification_result` allows calibration to be checked against *real*
operational outcomes.

**Safeguards:** omit sensor locations if sensors are active · grid-cell
aggregation · no ranger identities or response tactics.

---

#### 2.5 Veterinary / mortality records (KWS and partner units, e.g. SWT)

**Purpose:** an independent, often more accessible record of human-caused
wildlife harm — and one that captures snaring and injury that
poaching-incident ledgers frequently under-record.

| | |
|---|---|
| Minimum viable | 100 cases |
| Strong | 1,000–10,000 cases |
| Time coverage | 2 years minimum · 5–10 ideal |

```text
case_id_anonymised
date_time / location_or_grid_cell
species
case_type                           # injury · mortality · disease · HWC · poaching · other
injury_or_mortality_cause           # gunshot · spear · arrow · snare · poison · vehicle ·
                                    #   disease · drought · other
suspected_weapon_or_method
severity                            # mild · moderate · severe · fatal
outcome                             # recovered · treated · relocated · died · euthanised
response_time                       # report → veterinary intervention
carcass_age_category / tusk_recovery_status
institution_reporting               # KWS vet · SWT vet · community · other
linked_incident_id_if_any
sample_id_if_available
```

**Why this route matters strategically:** mobile veterinary units operating
in Tsavo generate georeferenced, dated, method-attributed records of
human-caused wildlife harm as a byproduct of their work. Their disclosure
process is typically lighter than a government agency's, and the records are
Tsavo-specific rather than national.

---

#### 2.6 Animal telemetry (elephant, rhino, other)

**Purpose:** the only data that could ever validate the movement models
underpinning ACUMEN's simulation layer — currently unvalidatable in
principle.

| | |
|---|---|
| Minimum viable | 3–5 individuals, 1,000+ fixes each |
| Strong | 10–30 individuals, 10,000–100,000+ fixes each |
| Time coverage | 3 months minimum · 1–3 years ideal |

```text
animal_id_anonymised
species
timestamp                           # YYYY-MM-DD HH:MM:SS
latitude_or_grid_cell / longitude_or_grid_cell
fix_quality                         # high · medium · low
sex_or_age_class_if_safe_to_share
movement_state_if_available         # resting · foraging · travelling (if pre-classified)
collar_fix_interval                 # e.g. 15 min, 1 hr
```

> **Rhino locations are a security matter, not a privacy matter.** We would
> accept rhino data only heavily coarsened (5 km cells or larger), would
> never publish individual trajectories, and would decline the data entirely
> rather than handle it in a way the holder is uncomfortable with.

---

#### 2.7 Ranger observations / negative records

**Purpose:** "no threat found" is not the same as "nobody looked."
Detection-probability modelling is impossible without the negatives, and
without it every risk estimate is biased toward wherever patrols went.

| | |
|---|---|
| Minimum viable | 1,000 negative patrol grid visits |
| Strong | 10,000–100,000+ |

```text
observation_id_anonymised
timestamp / grid_cell
observation_type                    # wildlife sighting · human activity · vehicle · none
species_sighted
human_activity_type                 # grazing · charcoal · logging · vehicle · other
weather_conditions
patrol_id_linked
```

---

### Tier 3 — Useful context (improves accuracy, not required)

#### 2.8 Supporting records

| Data | Why |
|---|---|
| **Response-time distributions** (aggregate: report → ranger arrival, by zone or by year) | **Requires no incident data at all** — aggregate statistics only. It supplies the operational comparator the lead-time metric currently lacks: "X minutes of warning" means nothing without knowing what response times are today |
| **Human-wildlife conflict records** (location, date, species, type) | Routinely far less restricted than poaching records, and still carries genuine spatial and temporal signal about where people and wildlife come into contact. A realistic substitute source of real, georeferenced, human-caused wildlife events when poaching records cannot be released |
| **Species population estimates by zone** (aerial census, counts by species by year) | Grounds the alerting cost table in real relative values instead of assumed ratios; replaces guessed animal density in simulation |
| **Ranger post locations and staffing** | Real response origins — makes lead-time figures operationally meaningful rather than abstract |
| **Ground-truth weather and fire records** | Validates our *own* satellite-derived covariates against observations |
| **Water-point locations and seasonality** | Water is the single most important dryland covariate; satellite-derived surface water doesn't know which points are reliable in a bad year |
| **Incident-adjacent conditions** (weather at incident time, moon phase, season) | Plausible drivers of both poaching activity and detectability |
| **Narrative incident reports** (no coordinates) | Much lower sensitivity, and still yields seasonality, time-of-day, method, and species patterns |
| **Existing sensor infrastructure — characteristics, not locations** | Whether acoustic or camera infrastructure already exists, and at what scale (count, type, approximate coverage extent). This makes sensor-placement work incremental rather than hypothetical. **We are not asking where active sensors are** — see §2.8b — only whether they exist and roughly how many |

### 2.8b What we are deliberately not asking for

Stated explicitly, because what a request *omits* signals as much as what it
includes:

| Not requested | Why |
|---|---|
| Precise coordinates of recent incidents | High operational sensitivity. The coarsened and historical forms above serve the research purpose without it |
| Arrest, prosecution, or intelligence records | Law-enforcement sensitive, involves identifiable people, and adds little the incident ledger doesn't already provide for this work |
| Known or suspected poacher entry routes | Among the most operationally sensitive information a protected area holds. Its disclosure could cause direct harm |
| Live or near-real-time feeds of any kind | This is retrospective research, not an operational deployment |
| Active sensor locations | Disclosing where detection currently exists is a security risk in itself |

These would each enable deployment-grade modelling, and we are not asking
for them. Requesting operationally sensitive information early — or at all,
without an established relationship — risks the entire request, and the
research does not require it.

### 2.9 Why these volumes — what each threshold actually buys

The numbers above are not arbitrary. Each is the point at which a specific
analysis becomes possible, which is also why partial data is still worth
sending:

| Volume of incidents | What it makes possible | Why that threshold |
|---|---|---|
| **Aggregate counts only** (no individual records) | Macro-pattern plausibility checks — do simulated incidents cluster where real ones do? | Requires only relative frequencies by zone or season |
| **~30–50** | Weak plausibility checks; seasonality and method-mix estimates | Too few for modelling, but enough to describe distributions |
| **~100+ with timestamps** | A lead-time *distribution* rather than a single number | Below this you report a median with no meaningful spread |
| **~100–200 in the calibration split alone** | Stable calibration and conformal coverage | Coverage guarantees become unreliable below roughly this size — and this is the *calibration* subset, not the total |
| **~200+ total** | A spatial risk model over ~20 covariates | Rule of thumb of ~10 events per covariate before overfitting dominates |
| **500–1,000+ across 5–10 years** | Seasonal, inter-annual, and adaptation analyses; walk-forward validation | Needs multiple full seasonal cycles, not one |

> **A note on realism, stated plainly.** Poaching is rare, and recorded
> incident counts in any single landscape may be well below the upper
> figures above. We would rather be told what actually exists than receive
> a number shaped to match our request. The minimum viable figures are
> genuinely usable, and **class imbalance — not sample size — is the harder
> constraint**: a few hundred incidents spread across a landscape of grid
> cells produces extreme imbalance, which shapes evaluation design far more
> than the raw count does.

### 2.10 One request that applies across all datasets

**Joinability.** The `linked_incident_id`, `linked_patrol_id`, and
`patrol_id_linked` fields matter more than any single dataset. Incidents
joined to patrols reveal detection bias; alerts joined to incidents reveal
operational value; veterinary cases joined to incidents reveal what
poaching-only ledgers miss. **Four datasets that can be joined are worth far
more than four that cannot.** Even a shared anonymised key would suffice.

## 3. What we deliver in return

This is intended as an exchange, not a request.

| Deliverable | Description |
|---|---|
| **Sensor placement guidance** | Data-driven recommendations on how many acoustic sensors, and where, to achieve usable warning times — **produced before any hardware is purchased.** Of everything on this list, this is the one that saves money rather than spending it |
| **Validated risk maps** | Zone-level risk surfaces for the covered area, refreshed as data updates |
| **Trained models** | Acoustic detection and spatial risk models, documented |
| **Source code** | The full pipeline, openly licensed |
| **Honest performance reporting** | Including where the system fails, not only where it succeeds |
| **Early access** | To the alerting system ahead of any public release |
| **Capacity transfer** | Walkthroughs and documentation so partner staff can run, interpret, and maintain the pipeline themselves rather than depending on us |
| **Co-authorship** | On resulting publications, where appropriate |

**Responsible handling commitment:** incident locations would never be
published at point resolution; released outputs would be aggregated or
coarsened per partner requirements; data would be held under a signed
agreement and deleted on request; nothing enters the public repository.

## 4. What becomes possible

### 4.1 Immediate, practical outcomes

| Outcome | What it means operationally |
|---|---|
| **Validated risk maps** | Predictions checked against what actually happened, not against assumptions |
| **Real warning times** | Measured minutes of advance warning, not modelled estimates |
| **Detection-bias correction** | Risk estimates corrected for the fact that incidents are only recorded where patrols went |
| **Sensor placement, validated** | Placement optimised against real incident locations — directly actionable before procurement |
| **Cost-grounded alerting** | Thresholds derived from real consequences rather than hypothetical cost scenarios |
| **Quantified false-alarm reduction** | The benefit of calibration and abstention, measured against real events |
| **A measured acoustic ceiling** | What fraction of real incidents are acoustically detectable at all — an honest bound on what this technology can contribute |

### 4.2 Longer-term research directions

Stated as directions of interest, not commitments:

- **Learning adversary behaviour from data** rather than assuming how
  poachers move
- **Measuring alert fatigue** — the first empirical measurement of how false
  alarms affect ranger response over time
- **Calibration under observation bias** — producing honest confidence when
  the labels themselves are biased by where patrols looked
- **Uncertainty-driven patrol guidance** — patrolling where the system is
  most uncertain, so each patrol also improves the model
- **Adversary adaptation over time** — whether incursion patterns shift in
  response to detection

The full internal research agenda, including several directions beyond the
scope of the current thesis, is in
[`RESEARCH_PROGRAMME.md`](RESEARCH_PROGRAMME.md).

## 5. Why the prototype exists first

We built a working system before requesting data, deliberately:

- Any data provided enters a pipeline that already functions, not a proposal
- The exact fields required are known and stated, so nothing is requested
  speculatively
- Results can be produced and returned quickly
- The value of the data can be demonstrated rather than promised

**The simulated components are marked as simulated throughout the codebase
and documentation.** Replacing them with real data is a defined, single
integration point — not a rebuild.

## 6. Alternative and complementary sources

If a given request cannot be met, these routes remain open and are being
pursued in parallel — no single holder is a blocker:

| Route | What it could provide |
|---|---|
| Partner veterinary and conservation trusts operating in Tsavo | Georeferenced human-caused injury/mortality records (§2.5) |
| Published academic datasets (e.g. Gitahi et al. 2014 Tsavo records; de Knegt et al. rhino work) | Georeferenced historical incidents, via author collaboration |
| k4all's proposed public poaching dataset | May have been released since first announced — worth confirming directly |
| CITES MIKE / PIKE programme | Real, aggregated, publicly available illegal-killing proportions by site — usable immediately, no permission required |
| Conservancies and NGOs (Tsavo Trust, Big Life, Save the Elephants, ZSL) | Telemetry, incident records, existing sensor infrastructure |
| Other jurisdictions publishing georeferenced incident data | A proxy dataset to de-simulate the spatial branch, even if not Tsavo |

## 7. Prerequisites and process

Research involving a state agency's data in Kenya realistically requires
research authorisation — a NACOSTI permit, the agency's own research
approval process, and institutional ethics clearance — before data can be
discussed, let alone released. These are timeline items, not formalities,
and should be started in parallel with development rather than after it.

## 8. Contact

*[Name, affiliation, email, supervisor contact]*

We are happy to present the working system in person or remotely, discuss
data-sharing terms including anonymisation and coarsening, and adapt scope
to what is practical.
