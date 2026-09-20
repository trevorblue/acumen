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

---

# Second search — 2026-09-20

Aimed at the three gaps left in `docs/DEFECT_REGISTER.md` §0. **Verified
claims are marked; everything else is from the source page and not
independently checked.**

---

## Gap 1 · `chainsaw` — the reported test set is 25 clips

Your headline `test` figure rests on 25 ESC-50 clips from one rig, because
Rodopi is 8 kHz and train-only under D-03 (DEF-10). **Full-band chainsaw audio
is the one download that converts a weak number into a reportable one.**

### 1a. FSC22 — previously deferred, now unblocked ⭐

| | |
|---|---|
| Source | <https://www.kaggle.com/datasets/irmiot22/fsc22-dataset> · also IEEE DataPort |
| Paper | Bandara et al., *Sensors* 23(4):2032, 2023 |
| Size | 2,025 clips, 5 s each, 27 classes |
| Per class | **75 clips** |
| **Licence** | **CC-BY** — *reported by the source, not verified on the page itself* |
| Relevant classes | **chainsaw, axe, handsaw, wood chop, tree falling**, generator, vehicle |

**This was deferred in the first search purely because the licence was
unverified.** That was the only blocker, and the reported licence is CC-BY.

> ⚠️ **It is built from Freesound**, and `freesound_ambience` is 2,996
> Freesound files. **They almost certainly share clips.** D-04 exists for
> exactly this — deduplicate on **decoded audio**, not filenames — and it is
> already implemented and tested. Run it before merging, not after.

**Realistic yield:** 75 chainsaw + 75 axe + 75 handsaw. Even after dedup this
plausibly triples a 25-clip test set, and adds `axe`/`handsaw` as related
forest-threat sounds.

### 1b. Freesound directly — the narrow, surgical option

You have already pulled 2,996 files from Freesound, so **the pipeline exists**.
Query the search API filtered to `chainsaw`, `license:"Creative Commons 0"`,
and `samplerate:44100`, then pull via the preview CDN route the earlier run
used.

**Advantage over FSC22:** you choose the clips, so you can require full-band
and reject anything already in `freesound_ambience` by ID before downloading.

### 1c. AudioSet — available, but the worst fit

AudioSet has a `Chainsaw` class; the balanced set guarantees ≥59 samples per
class. **Not recommended:** clips are 10 s YouTube segments, ~5% are already
dead, audio quality is uncontrolled, and the licence position on YouTube audio
is murky for a thesis corpus.

### 1d. Dead end, checked and closed

**Zenodo 4466883** (*"Mel-log energies analysis of authentic audible intrusion
activities in a Malaysian forest"*) appears in chainsaw searches and **contains
no audio** — it is a single 400 KB PDF. CC-BY-4.0, but a paper, not a dataset.

---

## Gap 2 · `animal_distress` — 292 clips covering two unrelated phenomena

**Do the free thing first.** The class bundles 207 bird alarm calls across 113
species with 85 Amboseli elephant clips — a bird alarm and an elephant rumble
share a label and almost no acoustic structure. **Splitting the label costs
nothing and fixes more than any download would.** Only then is more data worth
chasing.

### 2a. Elephant Listening Project — AWS bucket ✅ **VERIFIED BY ME**

| | |
|---|---|
| Bucket | `s3://congo8khz-pnnn/` · region `us-west-2` |
| Access | **public, no credentials** — I listed it directly |
| Contents | **11,985 `.wav` files, 13.2 TB** |
| Sites | **7 recorder positions** — `nn01a` … `nn01g` |
| Each file | ~1.1 GB ≈ **24 h continuous**, 8 kHz mono |
| Licence | scientific use with attribution to *Cornell Elephant Listening Project*; **no media use** |

```
aws s3 ls --no-sign-request s3://congo8khz-pnnn/recordings/wav/
```

**You already hold one file from this bucket** —
`nn01a_20171022_000000.wav`, the 24 h Congo recording, 1.38 GB.

**What it is actually good for, and what it is not:**

| | |
|---|---|
| ✅ **O19's rolling baseline** | needs *continuous* audio. You have 24 h; this has effectively unlimited |
| ✅ **`ambience` rig diversity** | 7 recorder positions instead of 1 file |
| ❌ **the Tsavo gap (L-2)** | it is **Congo rainforest**, not Kenyan savanna |
| ⚠️ **8 kHz** | band-limited — train-only under D-03, or `test_bandlimited` under D-31 |
| ⚠️ **unlabelled soundscape** | elephant calls are *in* it, not *marked* in it. `metadata/csv/` was empty when I listed it |

**Take a sample, not the corpus.** 13.2 TB is far past useful; a handful of
24 h files from different sites is the whole benefit.

### 2b. Forest elephant call corpus — **unverified, worth one look**

Pickering et al. 2025, *Remote Sensing in Ecology and Conservation*
(<https://doi.org/10.1002/rse2.70008>) reports **1,254 labelled vocalizations
— 779 rumbles, 424 roars, 51 trumpets** from forest elephants in the Central
African Republic.

**That would be a genuine second elephant site**, which is exactly what the
Amboseli-only half of `animal_distress` lacks. **The publisher returned HTTP
403 to automated fetching**, so the data-availability statement is unread.
Open it in a browser and look for a Dryad/Zenodo DOI.

### 2c. DeepForestSound — still unconfirmed

Kibale NP, Uganda · 20 Song Meter Mini recorders · <https://arxiv.org/pdf/2604.08087>.
Carried over from the first search; availability still unstated. **East
African**, which makes it more relevant than Congo.

---

## Gap 3 · `human_voice` — 83% predictable from packaging

**The honest finding of this search: do not buy data for this one.**

Luhya and Kenyan Swahili are both read speech in quiet rooms. The candidates
for outdoor speech are **CHiME-3/4** — café, street junction, bus, pedestrian
area. That is **urban** noise, distributed through the LDC under a restrictive
licence, and a city street is no closer to Tsavo bushland than a studio is.

**DEF-3's mixing remedy is better on every axis:** it is free, it uses ambience
you already hold, the SNR is controllable, and `config.yaml` already specifies
it with a leakage guard and two enforcing tests (D-32).

---

## Recommended order

| | Action | Cost | Buys |
|---|---|---|---|
| **1** | **Split `animal_distress`** into bird-alarm and elephant-distress | free, one re-run | fixes the bimodal class; no download |
| **2** | **Freesound CC0 chainsaw**, full-band only | ~1 h | turns a 25-clip test set into a reportable one |
| **3** | **FSC22**, dedup against `freesound_ambience` first | ~1 h | + axe, handsaw, tree-fall |
| **4** | Sample 3–4 ELP files from different sites | ~5 GB | O19's continuous baseline, `ambience` rigs |
| **5** | Open the Pickering paper by hand | 10 min | possibly a second elephant site |
| **—** | ~~outdoor speech corpora~~ | | **don't** — mix instead (DEF-3) |

**1 and 2 together are one notebook-02 re-run.**

---

## What this search did not find

**No open Tsavo or Kenyan-savanna soundscape corpus exists.** Same conclusion
as the first search. L-2 is unchanged: the routes are the KWS request already
written in `docs/DATA_REQUIREMENTS.md` §2.3 and never sent, or fieldwork.

