# Data Sources

Every dataset ever considered, tagged by role:

- **CORE** — used in the build, public, sufficient on its own for the whole thesis.
- **CANDIDATE** — optional covariate, add only if it improves the map; never a novelty claim.
- **ACCESS-ROUTE** — an organisation/author you request restricted data *from*, not a dataset itself.
- **CONTEXT** — an existing system to compare against in the literature review, not a data source.

## Acoustic

| Dataset | Role | Provides | Access |
|---|---|---|---|
| Katsis gunshot (Belize, AudioMoth) | CORE | 7,787 real gunshot recordings | Public — downloaded, verified |
| Katsis background audio | CORE | 28,195 negative/background clips | Public — downloaded, verified |
| Nieves-Acaron multi-firearm | CORE | 2,150 files, firearm variety | Public — downloaded, verified |
| Kaggle gunshot set | CORE | 2 datasets, 58 gun types + general | Public — downloaded, verified |
| Vietnam gunshot (cross-region) | CANDIDATE | 4,365 files, of which **only 87 are usable** — the rest is Katsis/Belize contamination (F-13). Held out as `test_crossdomain` (D-24) | Public (Zenodo) — downloaded, verified |
| ESC-50 | CORE | Vehicles, chainsaws, environmental sounds (decoded from Parquet, streamed — F-20) | Public — downloaded, verified |
| **Rodopi chainsaw events** (Zenodo 5824433) | CORE | 8 long field recordings, 535 TextGrid-annotated chainsaw onsets → **618 chainsaw clips on 3 rigs**. 8 kHz, so band-limited/train-only (D-03) | Public (CC-BY-4.0) — downloaded, MD5-verified |
| ~~Mozilla Common Voice (Swahili)~~ | **DELISTED** | — | **Withdrawn from Mozilla Data Collective between 2026-09-14 and 15 (F-24). Not recoverable. Replaced by Luhya (D-19)** |
| **DDD_KenyaLuhya_ASR** | CORE | **24,736 files, 67 speakers, 8 dialects**, gender/age-labelled. Makes leave-one-speaker-out possible | Public (CC-BY-4.0) — downloaded, verified |
| Kenyan Swahili read speech | CANDIDATE | 4,697 files but **one anonymous male speaker** — full-band, kept as a second rig only | Public — downloaded, verified |
| Swahili call-center audio | CANDIDATE | 6 files, 8 kHz telephone band — retained solely as a third `human_voice` rig | Public — downloaded, verified |
| Macaulay Library | CORE | Wildlife audio, many species | **Dead end** — no bulk audio API (key obtained is eBird-only); Xeno-Canto covers this ground |
| Xeno-Canto (Kenya, 769 species) | CORE | Bulk bird/animal calls, East African species | Public API — 9,065/9,073 downloaded, verified |
| Xeno-Canto alarm calls | CORE | 207 alarm-call recordings (found within existing pull) | Public API — verified |
| Xeno-Canto large mammals | CORE | 44 elephant/rhino/lion/buffalo/hyena recordings (global) | Public API — verified |
| Elephant Voices (SoundCloud ethogram) | CORE | 250 elephant call recordings | Public — downloaded, verified |
| HiruDewmi labeled elephant repo | CORE | 313 labeled clips (rumble/roar/trumpet) | Public (GitHub) — downloaded, verified |
| Congo Soundscapes (Cornell ELP) | CANDIDATE | 24hr real forest soundscape, AWS public bucket | Public — downloaded, verified |
| GBIF Tsavo sound recordings | CANDIDATE | 2,033 files, real taxonomic diversity (insects/frogs/mammals) | Public API — downloaded, verified |
| Freesound | CORE | 2,996 savanna-ambience sounds, 24 categories | Public (CC) — downloaded, verified |
| LDC Asian Elephant Vocalizations | — | Wrong species (Asian, not African) + paywalled | Skipped |
| Rainforest Connection / RFCx | CANDIDATE + CONTEXT | Real rainforest audio; comparable deployed system | Partial |

## Spatial / environmental

| Dataset | Role | Provides | Access |
|---|---|---|---|
| Google Earth Engine: elevation + NDVI + fire | CORE | Full-res terrain, vegetation, incursion signal | Public — downloaded, verified |
| Google Earth Engine: NDWI, WorldCover, SAR, VIIRS nightlights, HydroSHEDS rivers | CORE | Water index, land-cover classes, radar, human-activity proxy, rivers | Public — downloaded, verified |
| SRTM (via GEE) | CORE | Terrain / elevation / slope | Public — downloaded, verified (slope + TRI computed locally, no extra download) |
| JRC Global Surface Water | CORE | Water occurrence/seasonality/transition, 30m | Public — downloaded, verified |
| OpenStreetMap (Kenya extract) | CORE | Roads, settlements, boundaries | Public — downloaded, verified (334MB) |
| WorldPop | CORE | Human population density | Public — downloaded, verified |
| Protected Planet / WDPA | CORE | Exact Tsavo boundary polygon | Public — downloaded, verified (11.1MB) |
| GBIF | CORE | Species occurrence GPS points (incl. full elephant/rhino pulls, 6,293 records) | Public API — downloaded, verified |
| iNaturalist (Kenya) | CORE | Crowd-sourced observations | Public — downloaded, sample (600 of ~48,000) |
| LandDX Kenya-Tanzania | CORE | Fencing / land-use shapefiles | Public (ArcGIS API) — downloaded, verified (111MB) |
| Movebank: Tsavo Lion Study | CORE | Real GPS tracking, Diana/Kiboche/Romeo, 2002-2007 | Public (account) — downloaded, verified in-bbox (3,619 fixes) |
| Movebank: baboon study (Crofoot/Mpala) | — | Real GPS data, but located in Laikipia, ~300km N of Tsavo | Downloaded but **out-of-region, not used** |
| Movebank: wildebeest study (Stabach/Loita) | — | Real GPS data, but located in Masai Mara/Loita Plains, ~250km W of Tsavo | Downloaded but **out-of-region, not used** (only 2/285,027 points fall in Tsavo bbox) |
| IUCN Red List range polygons (11 species) | CANDIDATE | Species-richness covariate — elephant, both rhinos, buffalo, lion, giraffe, zebra, hippo, leopard, cheetah, spotted hyena | Public (account) — 10/11 downloaded + verified, 1 pending |
| IUCN Red List API (attribute data) | CONTEXT | Habitats, threats, population trend, conservation status per species — documentation/context, not a model input | Public API — downloaded, all 11 species |
| Wildwatch Kenya | CANDIDATE | Zooniverse citizen-science observations | Public — not pursued |
| CHIRPS | CANDIDATE | Rainfall, 5+ years for seasonal baselines | Public — downloaded, verified (67 months, 932MB) |
| SEAS5 (ECMWF) | CANDIDATE | Seasonal rainfall forecast | Public — not pursued |
| ENSO / ONI index | CANDIDATE | El Niño index | Public — downloaded, verified (920 rows, 1950-present) |

> Seasonal layers (CHIRPS, SEAS5, ENSO, Wildwatch) feed the *seasonal* side
> of the risk model only. Seasonal risk itself is **not a novelty claim** —
> Rashidi et al. (2016) already cover it. Use them only as ordinary
> covariates that improve the map.

## Poaching-incident data (withheld / restricted tier)

Georeferenced poaching incidents are deliberately withheld — publishing
where animals die helps poachers. This is the state of the field, not a
research failure.

| Source | Role | Reality | Use |
|---|---|---|---|
| OpenAfrica poaching CSV | CONTEXT | Aggregate counts, no coordinates | Coarse context — **never training** |
| Statista Kenya poaching | CONTEXT | Paywalled aggregate counts | Context only |
| k4all "public poaching dataset" | ACCESS-ROUTE | A proposal, possibly released since | Email them |
| Gitahi et al. 2014 Tsavo records | ACCESS-ROUTE | Real georeferenced Tsavo incidents, author-held | Request via supervisor |
| de Knegt 2021 / rhino 2025 papers | ACCESS-ROUTE | Data restricted | Email authors with the working prototype |

## What each restricted dataset unlocks

| Data | Unlocks | Without it |
|---|---|---|
| Georeferenced Tsavo incidents | Real spatial training/validation labels; non-circular evaluation | Spatial model stays illustrative-only |
| Ranger patrol / SMART data | Causal deterrence-aware alerting; patrol-recency features; detection-bias correction | Those modules stay dead |
| Real field audio from Tsavo | Validates Belize→Kenya acoustic transfer | Transfer is assumed, never tested |
| Multi-sensor synchronized audio | Real acoustic triangulation / alarm-propagation | Localization stays simulation-only |

## Access-routes and comparator systems

| Name | Role | Notes |
|---|---|---|
| KWS (Kenya Wildlife Service) | ACCESS-ROUTE | Georeferenced incidents, patrol/SMART data, field audio |
| SMART | ACCESS-ROUTE | Ranger patrol records |
| EarthRanger (Vulcan/Allen) | ACCESS-ROUTE + CONTEXT | Live ranger infrastructure; comparison system |
| Instant Detect 2.0 (ZSL) | CONTEXT | Deployed acoustic+camera system in Kenya |
| PAWS | CONTEXT | Main spatial-risk/patrol baseline to position against |

## The request framing that works

> "The system runs end-to-end today on public and simulated data. Your
> [incident records / patrol data / field audio] would replace the simulated
> component, turning [illustrative risk / assumed transfer / simulated
> localization] into validated results. We can accept it anonymised or
> coarsened to a 5 km grid. In return we share our trained models, risk
> maps, and code."
