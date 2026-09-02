# Data Sources

Every dataset ever considered, tagged by role:

- **CORE** — used in the build, public, sufficient on its own for the whole thesis.
- **CANDIDATE** — optional covariate, add only if it improves the map; never a novelty claim.
- **ACCESS-ROUTE** — an organisation/author you request restricted data *from*, not a dataset itself.
- **CONTEXT** — an existing system to compare against in the literature review, not a data source.

## Acoustic

| Dataset | Role | Provides | Access |
|---|---|---|---|
| Katsis gunshot (Belize, AudioMoth) | CORE | Real gunshot recordings | Public |
| Nieves-Acaron multi-firearm | CORE | Firearm variety | Public |
| Kaggle gunshot set | CORE | More gunshot examples | Public |
| ESC-50 | CORE | Vehicles, chainsaws, environmental sounds | Public |
| Mozilla Common Voice (Swahili) | CORE | Human voice (authorised vs. intruder) | Public |
| Macaulay Library | CORE | Wildlife audio, many species | Public |
| Xeno-Canto | CORE | Bulk bird/animal calls, East African species | Public API |
| Elephant Voices | CORE | Elephant call library | Public |
| Freesound | CORE | Savanna ambience (noise-robustness) | Public (CC) |
| Rainforest Connection / RFCx | CANDIDATE + CONTEXT | Real rainforest audio; comparable deployed system | Partial |

## Spatial / environmental

| Dataset | Role | Provides | Access |
|---|---|---|---|
| Google Earth Engine (Sentinel-2, Landsat) | CORE | NDVI, vegetation imagery | Public |
| SRTM (via GEE) | CORE | Terrain / elevation / slope | Public |
| OpenStreetMap | CORE | Roads, settlements, boundaries | Public |
| WorldPop | CORE | Human population density | Public |
| MODIS / VIIRS active fire (via GEE) | CORE | Human-incursion signal | Public |
| Protected Planet / WDPA | CORE | Exact Tsavo boundary polygon | Public |
| GBIF | CORE | Species occurrence GPS points | Public API |
| iNaturalist (Kenya) | CORE | Crowd-sourced observations | Public |
| LandDX Kenya-Tanzania | CORE | Elephant GPS movement tracks | Public |
| Movebank | CORE | Large-mammal tracking archive | Public |
| Wildwatch Kenya | CANDIDATE | Zooniverse citizen-science observations | Public |
| CHIRPS | CANDIDATE | Rainfall (seasonal covariate) | Public |
| SEAS5 (ECMWF) | CANDIDATE | Seasonal rainfall forecast | Public |
| ENSO / ONI index | CANDIDATE | El Niño index | Public |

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
