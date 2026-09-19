# Acoustic dataset inventory — what exists, what is missing

*Audited 2026-09-16 against files actually on disk. **Updated 2026-09-19**
after notebook 02 resolved four of the gaps below.*

> **RESOLVED 2026-09-19 — read this before the sections that follow.**
>
> | Gap as recorded below | Resolution |
> |---|---|
> | `chainsaw` 83 files, one source | **618 files across 3 rigs.** Rodopi's 535 onsets expanded into windows (D-22) |
> | `vehicle` 80 files, one source | **314 files across 2 rigs.** The 234 freesound clips exploded into multi-label rows (D-21) |
> | `animal_distress` needs extraction | **292 files.** 85 elephantvoices + 207 Xeno-Canto alarm calls |
> | `ambience` not Tsavo | **4.12 h mined** from GBIF and Xeno-Canto quiet stretches (D-08). Still ~20% of the 20–50 h minimum |
> | Vietnam 4,365 files, unusable | **87 clean gunshots + 642 noise isolated**, held out as `test_crossdomain` (D-15, D-24) |
>
> **Every class now supports leave-one-source-out.** Current figures:
> `NOTEBOOK_02_HANDOFF.md`.

The target system is 7 trained classes + 2 rule-based detectors
(`config.yaml`, D-09). This maps each one to the data that feeds it.

---

## Summary

| | |
|---|---|
| Classes with usable data | **7 of 7** |
| Classes needing no further download | **7 of 7** |
| Rule detectors needing no training data | 2 of 2 |
| Genuinely missing downloads | **none** |
| Outstanding work | extraction / re-labelling of data already held |

**The headline: nothing is missing that has to be downloaded.** Every gap that
remains is a processing job on audio already on disk.

---

## 1 · `gunshot` — threat → dispatch

| Source | Files | Notes |
|---|---:|---|
| `katsis_gunshot` | 7,787 | Belize AudioMoth, **real field gunshots**, 8 kHz |
| `vietnam_gunshot` | 4,365 | **only 87 are usable** — rest is Belize contamination (F-13) |
| `nieves_acaron` | 2,148 | multi-firearm, edge-collected |
| `kaggle_firearms58` | 1,450 | 58 firearm types, **every clip exactly 0.5 s** (F-18) |
| `kaggle_gunshot_general` | 851 | general set |

**Status: abundant.** 12,236 files across 4 independent rigs — the best-supplied
class. Leave-one-source-out (D-13) runs comfortably here.

**Caveats:** the Vietnam corpus is 87 clean clips, not 4,365 (F-13); the
Kaggle 0.5 s clips need real-ambience padding, not silence (F-18/F-25).

---

## 2 · `ambience` — normal → baseline material

| Source | Files | Hours | Provenance |
|---|---:|---:|---|
| `katsis_background` | 28,195 | — | **Belize**, same AudioMoth as the gunshots |
| `freesound_ambience` | 2,996 | 55.3 | global crowd-sourced, **incl. 20 African files** |
| `congo_soundscapes` | 1 | 24.0 | Congo rainforest, one continuous file |

**Status: abundant in quantity, wrong in provenance.**

`katsis_background` is the single most valuable source in the corpus, but not
as "what Tsavo sounds like" — its value is that it is **same-rig negatives**
for the Katsis gunshots (F-02). Matched recording conditions are the entire
gap between the meaningless 100% folder baseline and the honest 86.9% rig
baseline.

**African ambience already present (F-26), 20 files / 0.4 h** — previously
overlooked:
`African bush in Mali` · `Wind in the African bush (Mali)` ·
`Night in the Serengeti with elephant rumble` · `Uganda village at night` ·
`South Africa – St. Lucia Forest & Bird Ambience`

**The real Tsavo fix needs no download (D-08):** the 2,033 `gbif_tsavo_sounds`
recordings and 9,063 `xenocanto_kenya` recordings contain real Tsavo/Kenyan
background in the **silence between vocalisations**. Mining those gaps is the
fix for F-07, and it converts two single-class rigs into two-class ones,
lowering the honest baseline (F-21).

---

## 3 · `human_voice` — threat → verify authorisation

| Source | Files | Speakers | Notes |
|---|---:|---:|---|
| **`DDD_KenyaLuhya_ASR`** | **24,736** | **67** | 13.9 GB, CC-BY-4.0, **not yet extracted** |
| `kenyan-swahili-read-speech` | 4,697 | **1** | 48 kHz, single anonymous male |
| `freesound_ambience` (subset) | 29 | — | voices inside ambience clips (F-26) |
| `swahili_callcenter` | 6 | — | 8 kHz telephone band, retained only as a 2nd rig |

**Status: solved, pending extraction.**

The Luhya corpus is the fix for the single-speaker problem. 67 speakers across
**8 dialects** — Bukusu 9,457 · Wanga 9,144 · Kabarasi 1,858 · Kisa 1,272 ·
Banyala 1,200 · Batsotso 832 · Samia 629 · Bunyala 168 — gender-mixed, with
age and dialect encoded in every folder name
(`Luhya_Banyala_F_32_240725_1000`).

**This makes leave-one-speaker-out validation possible**, which the Swahili
corpus alone could never support.

> **Language is not the point.** This class answers *"is a person speaking near
> this sensor"*, not *"what did they say"*. Speaker diversity and full-band
> audio matter; the specific language does not.

**Note:** Common Voice Swahili (22.4 GB) was **delisted from Mozilla Data
Collective** between 2026-09-14 and 15 (F-24). It is not recoverable and is not
needed — D-19 replaces it with Luhya.

---

## 4 · `animal_normal` — normal → no action, confirms wildlife presence

| Source | Files | Notes |
|---|---:|---|
| `xenocanto_kenya` | 9,063 | Kenyan birds, 13.5 GB |
| `gbif_tsavo_sounds` | 2,033 | **100% verified inside the Tsavo bounding box** |
| `elephant_yamnet_repo` | 313 | |
| `elephantvoices` (social calls) | ~120 | Amboseli, Kenya — see §5 |
| `xenocanto_mammals` | 44 | |

**Status: abundant.** ~11,500 files. `gbif_tsavo_sounds` is the only source in
the entire corpus recorded *in Tsavo itself*.

---

## 5 · `animal_distress` — threat evidence → welfare check

**Previously recorded as "zero files". That was wrong.**

All 251 `elephantvoices` files carry a JSON sidecar naming the call type, and
ElephantVoices' own ethogram already separates alarm/aggression from social
calls. 54 distinct call types are present.

**Distress / alarm / aggression (~85 files):**

| Call type | Files |
|---|---:|
| Roaring-Rumble | 14 |
| Rumble-Roar-Rumble | 11 |
| Roar | 10 |
| Husky-Cry | 8 |
| Roar-Rumble | 7 |
| Separated-Rumble | 7 |
| Cry-Rumble | 6 |
| Aggressive-Whoosh | 6 |
| Rumble-Roar | 4 |
| Alarmed-Trumpet | 2 |
| Threat-Rumble | 2 |
| Protest-Trumpet | 1 |

**Social / normal (~120 files):** Grumble-Rumble 16 · Contact-Rumble 9 ·
Greeting-Rumble 7 · Comment-Rumble 7 · Baroo-Rumble 7 · Musth-Rumble 6 ·
Estrous-Rumble 6 · Lets-Go-Rumble 6 · Play-Trumpet 4 · Social-Trumpet 4 …

**Status: data exists, needs label extraction (D-09).** No download required —
parse the JSON titles.

**Three files are not elephant calls at all** and must be excluded:
`Boyd Matson with Joyce Poole on National Geographic Weekend 7 April 2013`
(a radio interview), `ElephantVoices`, `ElephantVoices EleBeats First Go`.

> **Caution on the split.** `Estrous-Roar` contains "roar" but is a *mating*
> call, not distress. Keyword matching alone mislabels it. Classify from
> ElephantVoices' published ethogram, not from substring matching.

**Honest limitation:** ~85 files is thin, and it is **one source, one species,
one location** (Amboseli). `animal_distress` will be the weakest of the seven
classes and must be reported separately, never pooled.

---

## 6 · `vehicle` — threat → track and intercept

| Source | Files | Notes |
|---|---:|---|
| `esc50_vehicle` | 80 | `engine` + `car_horn`, 6.7 min, decoded from Parquet |
| **`freesound_ambience` (subset)** | **234** | **3.0 h — currently mislabelled `ambience`** (F-26) |

**Status: better than recorded, after re-labelling.**

The 234 freesound files are field recordings *containing* distant traffic —
`Windy field ambience with insects and distant traffic`. Both labels are true
simultaneously, which is exactly what D-07's sigmoid multi-label head exists
for. Re-labelled (D-21) they become:

- the **most realistic `vehicle` data in the corpus** — real engines at
  distance, already mixed into real environmental background, which is what
  O13's augmentation was going to synthesise;
- a **second source**, which makes leave-one-source-out (D-13) runnable for a
  class that ESC-50 alone could not support.

---

## 7 · `chainsaw` — threat → investigate

| Source | Files | Notes |
|---|---:|---|
| `esc50_chainsaw` | 80 | `chainsaw` + `hand_saw`, 6.7 min |
| `freesound_ambience` (subset) | 3 | `Chain Saw and Tree Fall`, `Chainsaw ambience`, `Toy Chainsaw` (F-26) |

> **RESOLVED 2026-09-19.** The optional download recommended below was taken.
> **Zenodo 5824433 (Rodopi)** added 8 long field recordings with 535
> TextGrid-annotated onsets, expanded into windows under D-22:
> **`chainsaw` is now 618 files across 3 rigs, and D-13 runs for it.**
> The table below is the pre-acquisition state, kept for the record.

83 files was thin. Promoting the 3 freesound files (D-21) gave a nominal second
rig, but one of them is a **toy** chainsaw and was dropped — leaving 2.

**This was the single best candidate for an optional extra download**, and it is
the one gap on this page that a download actually closed. The Rodopi recordings
are field audio — a chainsaw heard across a forest through vegetation, not
ESC-50's close-range studio clips — which is the deployment condition.

> **Residual caveat:** Rodopi is **8 kHz**, so under D-03 it is train-only and
> never appears in reported test numbers. `chainsaw` test performance still
> rests on ESC-50 plus 2 freesound clips. The class is no longer unprovable,
> but it remains the thinnest of the seven **at test time**.

---

## 8 · Rule-based detectors — no training data required

| Detector | Method | Data needed |
|---|---|---|
| `silence_anomaly` (O19) | energy drop vs 14-day rolling per-sensor baseline, z > 3.0 | **none** — arithmetic only |
| `unknown_anomaly` | all class scores < 0.25 | **none** — free consequence of sigmoid (D-07) |

Both are specified in `config.yaml` and need no corpus at all. `silence_anomaly`
is the blueprint's answer to "what is normal": *"The normal Tsavo soundscape at
2am has a baseline energy level… When humans approach, animals go quiet."*

---

## What is actually missing

### Nothing that must be downloaded.

**All five gaps below were closed by notebook 02 on 2026-09-19.** Kept with
outcomes so the fix for each is traceable.

| Gap | Fix | Download? | Outcome |
|---|---|---|---|
| `animal_distress` unlabelled | parse elephantvoices JSON (D-09) | ❌ no | ✅ **292 files, 2 rigs** |
| `ambience` not Tsavo | mine GBIF/Xeno-Canto silence gaps (D-08) | ❌ no | ⚠️ **4.12 h mined** — real, but ~20% of the 20–50 h minimum. **Still a stated limitation** |
| `vehicle` single-source | re-label 234 freesound files (D-21) | ❌ no | ✅ **314 files, 2 rigs** |
| Luhya not usable yet | extract the 13.9 GB archive | ❌ already downloaded | ✅ **extracted, 29,468 `human_voice` files** |
| `chainsaw` thin (83 files) | ~~optional~~ second source from Freesound | ✅ **taken** | ✅ **618 files, 3 rigs** via Zenodo 5824433, not Freesound |

### Structural limits that no download fixes

| Limit | Why |
|---|---|
| **Snaring is silent** | A major Tsavo poaching method with no acoustic signature. The branch is structurally blind to it (F-11). Thesis limitation, not a data gap. |
| **Vietnam n=87** | 87 clean Vietnamese gunshots exist. No more can be recovered (F-13). |
| **`animal_distress` is thin, and acoustically two different things** | 292 clips: **207 Xeno-Canto alarm calls across 113 bird species** + 85 Amboseli elephant clips. *Corrected 2026-09-19 — this previously read "Amboseli elephants only, no other source labels distress", which was wrong.* A bird alarm and an elephant rumble share a label but share almost no acoustic structure. Report per source. |
| **346 freesound files are CC BY-NC** | Non-commercial restriction inherited by anything trained on them. Decide: exclude, or attribution appendix (F-26). |

---

## Immediate next actions

1. **Extract Luhya** — 13.9 GB, already downloaded, unblocks `human_voice`
2. **Notebook 02**: apply D-09 (distress split), D-21 (freesound re-label),
   D-08 (Tsavo ambience mining), D-01/D-16 (windowing + normalisation)
3. **Optional**: pull a second chainsaw source from Freesound CC0
