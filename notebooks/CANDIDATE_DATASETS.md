# Candidate datasets — searched 2026-09-17

Searched for data addressing the two real gaps in the corpus:
**`chainsaw` (83 files, effectively one source)** and **Tsavo/savanna ambience
(~4–6 mineable hours against a documented 20–50 h minimum)**.

Every entry below was checked against its source page. Where a claim could not
be verified (Kaggle and MDPI block automated fetching), it says so.

---

> **ACQUIRED 2026-09-17.** Zenodo 5824433 was downloaded, checksum-verified,
> and is in the corpus. Measured yield: **8 unique recordings, 7.92 h span,
> 535 chainsaw events (18.1 min) and 7.61 h of non-event audio.** The published
> dataset contained a duplicate (`RP3` ≡ `RP6`), caught by checksum. `chainsaw`
> went from 80 files on one rig to **618 on three**, which is what makes D-13
> runnable for it.
>
> **FSC22 remains deferred**, as recommended below — dedup now exists (D-04),
> so it could be revisited, but its licence is still unverified.

## Tier 1 — take these

### 1. Chainsaw events in environmental recordings *(Zenodo 5824433)*

**The single best fit for the `chainsaw` gap.**

| | |
|---|---|
| Source | <https://zenodo.org/records/5824433> |
| Licence | **CC-BY-4.0** — no non-commercial clause |
| Size | 454 MB |
| Contents | 5 long environmental recordings + 5 `.TextGrid` annotation files |
| Format | `.wav`, **8 kHz** |
| Location | Rodopi Mountain-Range National Park, Greece, 2018–2019 |
| Access | Open, **no registration** |
| Code | <https://github.com/spl-icsforth/An-open-access-system-for-long-range-chainsaw-sound-detection> |

**Why it matters more than the file count suggests.** These are not five clips —
they are long field recordings with **human-annotated temporal locations** of
chainsaw events. One recording yields many windows, and the TextGrid gives exact
onsets, which is precisely what F-05's onset-aware windowing needs.

**It is genuine field audio, not studio audio.** ESC-50's 80 clips are curated
close-range recordings; this is a chainsaw heard across a forest, through
vegetation, mixed with wind and birdsong. That is the deployment condition.

**It gives `chainsaw` a true second rig**, which makes leave-one-source-out
(D-13) runnable for a class that currently cannot support it (F-04).

> **Caveat: 8 kHz.** Below the 16 kHz ingest target (D-01), so it must be
> flagged as band-limited and handled under **D-03** (band-limited sources are
> train-only, never in reported test numbers). The same treatment
> `katsis_*` and `swahili_callcenter` already get.

---

### 2. FSC22 — Forest Sound Classification dataset

| | |
|---|---|
| Source | <https://www.kaggle.com/datasets/irmiot22/fsc22-dataset> · also IEEE DataPort |
| Paper | Bandara et al., *Sensors* 23(4):2032, 2023 — <https://www.mdpi.com/1424-8220/23/4/2032> |
| Size | 2,025 clips, **5 s each**, 27 classes (34 sub-classes) |
| Parent categories | Mechanical · Animal · Environmental · **Vehicle** · **Forest Threat** · Human |
| Relevant classes | **axe, chainsaw, handsaw, generator**, vehicle engine, firework |
| Licence | **not verified** — Kaggle blocks automated fetching, check before use |

**Hits three of our thin classes at once**: `chainsaw`, `vehicle`, and forest
threat sounds, all pre-labelled at the 5 s granularity we window from.

> 🔴 **Serious caveat — probable overlap with what we already have.** FSC22 was
> *"created as a public benchmark dataset, using audio samples collected from
> Freesound.org"*. Our `freesound_ambience` is 2,996 Freesound files. **These
> two sets almost certainly share clips.**
>
> This is exactly the case **D-04** exists for: deduplicate on **decoded audio**,
> not filenames or IDs. The same recording downloaded twice under different
> names would otherwise land in train *and* test, inflating every number.
> **Do not merge FSC22 without running dedup first.**

---

## Tier 2 — worth investigating, not yet verified

### 3. Worldwide Soundscapes / ecoSound-web

| | |
|---|---|
| Meta-database | <https://zenodo.org/records/10598949> |
| Platform | <https://ecosound-web.de/> |
| Scale | **416 datasets**, 351 contributors, all realms |

An *inventory of inventories*. It will not hand over Kenyan savanna audio
directly, but it is the most systematic route to finding whether such a dataset
exists and who holds it. **Worth one focused search session** given that Tsavo
ambience is the gap no download has yet filled.

### 4. DeepForestSound / Sebitoli (Kibale NP, Uganda)

Passive acoustic monitoring, 20 Song Meter Mini recorders, 1-minute segments
every 15 minutes, Feb–Aug 2025. **East African**, though tropical forest rather
than semi-arid savanna. Availability not confirmed — described in
<https://arxiv.org/pdf/2604.08087>, dataset access unstated.

### 5. Elephant Listening Project (Cornell)

Over **700,000 hours** from 150+ locations. We already hold one 24-hour Congo
file from this project. Whether more is openly downloadable is unconfirmed;
their AWS public bucket is the route to check.

---

## Rejected, with reasons

| Candidate | Why not |
|---|---|
| **SeisSavanna** (<https://github.com/AlexSzen/SeisSavanna>) | **Seismic, not acoustic.** Ground vibration from a geophone, not a microphone. Interesting for a different sensor modality; useless for YAMNet/BirdNET which take audio. |
| **HiruDewmi elephant repo** | **Already held** — this is our `elephant_yamnet_repo`, 313 files. |
| **ElephantVoices** | **Already held** — our 250 files + 251 sidecars. |
| **Macaulay Library** | No bulk audio API. Confirmed dead end previously; Xeno-Canto covers the same ground. |
| **LDC Asian Elephant** | Paywalled, and the wrong species. |
| **Rainforest Connection (RFCx)** | Their Kaggle competition data is **species classification**, not chainsaw/gunshot. The chainsaw detection is in their deployed product, not released as a dataset. |
| **BioSoundSCape (Fynbos)** | South African, but fynbos shrubland — a different biome from Tsavo bushland, and bird-focused. |

---

## What this does and does not fix

| Gap | Fixed? | By what |
|---|---|---|
| `chainsaw` single-source | ✅ **yes** | Zenodo 5824433 gives a real second rig, field-recorded, with onsets |
| `chainsaw` thin (83 files) | ✅ **yes** | Zenodo long recordings + FSC22 clips |
| `vehicle` thin | ⚠️ partly | FSC22 has a vehicle class, but overlap with our Freesound set must be checked |
| **Tsavo ambience below minimum** | ❌ **no** | **Nothing found.** No open Tsavo/Kenyan-savanna soundscape corpus surfaced. |
| Snaring silent | ❌ never | Structural, not a data problem (F-11) |

**The honest conclusion: the `chainsaw` gap is closable today; the Tsavo
ambience gap is not.** The remedy for the latter stays D-08 — mine the silence
between vocalisations in the 2,033 GBIF Tsavo recordings — plus scoping the
thesis claim to *Kenyan* rather than *Tsavo* ambience, and stating the residual
domain gap explicitly.

---

## Recommended order

1. **Zenodo 5824433** — small, CC-BY, no account, immediately useful. Do this one.
2. **Check FSC22's licence**, then download *and dedup against `freesound_ambience`
   before merging* (D-04).
3. **One search session on ecoSound-web** for Kenyan savanna PAM data.
4. Everything else: leave it. The corpus is sufficient; the outstanding work is
   notebook 02, not acquisition.
