# Acoustic Branch — Working Notes

Running record of everything we find out about the acoustic data and the
acoustic model. Findings, corrections, decisions, and open questions.

**Scope:** the acoustic branch only (Phase 2, plus the S5 audio side of the
simulation in Phase 9a). Spatial findings go in `docs/DECISIONS_LOG.md`.

**How to use this file:** append a dated entry whenever we learn something that
would be expensive to rediscover. Corrections stay visible as corrections, they
are not quietly edited away. Anything that hardens into a rule moves into
`acoustic/ingest.py` or `docs/DECISIONS_LOG.md` and gets marked *promoted* here.

**Maintained automatically.** Every acoustic finding, decision, technique,
correction and architecture change is written here as it happens, without
being asked. If a conversation about the acoustic branch produced something
worth keeping and it is not in this file, that is a bug.

Companion notebooks: [`01_acoustic_eda.ipynb`](01_acoustic_eda.ipynb) ·
[`00b_ingest_prototype_SUPERSEDED.ipynb`](00b_ingest_prototype_SUPERSEDED.ipynb) *(was `02_ingest_prototype.ipynb`)*

---

## Corpus inventory (re-measured 2026-09-14 AFTER extraction and cleaning)

**14 source folders · 59,246 real audio files**

Supersedes the pre-extraction table. Three archives were extracted, 2,397 fake
files were removed (F-12), and the misfiled Tsavo recordings were brought in
(F-08, D-08).

| Source | Files | Provisional class | Note |
|---|---:|---|---|
| `katsis_background` | 28,195 | ambience | **extracted**; same-rig negatives for Katsis gunshots |
| `xenocanto_kenya` | 9,063 | animal_call | Kenya-wide, not Tsavo-specific |
| `katsis_gunshot` | 7,787 | gunshot | Belize |
| `vietnam_gunshot` | 4,365 | gunshot + noise | **extracted and cleaned**; only **690 are gunshots**, see F-13 |
| `freesound_ambience` | 2,996 | ambience | global, crowd-sourced |
| `nieves_acaron` | 2,148 | gunshot | **extracted** |
| `gbif_tsavo_sounds` | 2,033 | animal_call + **real Tsavo ambience** | **newly added**, 100% inside the Tsavo bbox |
| `kaggle_firearms58` | 1,450 | gunshot | |
| `kaggle_gunshot_general` | 851 | gunshot | |
| `elephant_yamnet_repo` | 313 | animal_call | labelled rumble/roar/trumpet |
| `elephantvoices` | 250 | animal_call | 23-context ethogram |
| `xenocanto_mammals` | 44 | animal_call | global |
| `swahili_callcenter` | 6 files / 34 min | human_voice | 8 kHz, band-limited, F-03 |
| `congo_soundscapes` | 1 × 24 h | ambience | Congo rainforest, not Tsavo |
| `esc50_hf` | 0 (2 parquet) | multi-class | still undecoded, F-04 |

**Corrected gunshot count.** Previously recorded as 19,048 by treating every
file in a "gunshot" corpus as a gunshot. Vietnam is mostly noise (F-13), so
the real figure is roughly **12,900** positives across Katsis, Nieves-Acaron,
Kaggle and Vietnam. Still abundant; the earlier number was simply wrong.

---

## The four remedies for the band-limiting problem (F-03)

Recorded together because they are easy to confuse, and three of them apply
well beyond the speech class.

| # | Remedy | Entry | Fixes | Cost |
|---|---|---|---|---|
| 1 | Download full-band Swahili | **D-14**, acquisition log | the **cause** — no full-band speech exists in the corpus | a download |
| 2 | Band-limit augmentation on **all** classes | **D-02** | the **shortcut** — bandwidth stops predicting the class | ~0.5 day |
| 3 | Band-limited sources are train-only | **D-03** | keeps the confound out of reported numbers | one line |
| 4 | Leave-one-source-out evaluation | **D-13** | **measures** whether any of the above worked | reporting protocol |

**Remedies 2 and 4 are worth doing even if the speech class were deleted
entirely.** D-02 is independently justified by distance attenuation, since a
gunshot 2 km away is genuinely band-limited. D-13 is the only one that tests
whether the model learned the sound or the recording, and it applies equally
to F-02 (recorder fingerprint) and F-07 (Belizean ambience).

See **D-06** for why the remedies do not remove the need for the download.

---

## Findings

### F-01 · 62% of the corpus is still inside archives
*2026-09-14*

Three corpora were downloaded and verified but never extracted:
`katsis_background` (1.3 GB), `nieves_acaron` (1.5 GB), `vietnam_gunshot`
(396 MB). "Verified" in the dashboard means *the bytes are real audio*, not
*ready to train on*. Those are different claims and the dashboard conflated them.

`katsis_background` is the highest-value unblock: 28,195 negatives recorded on
the **same AudioMoth deployment** as the Katsis gunshots. Same-rig negatives are
the main structural defence against the source shortcut (F-02). Without them,
every negative in the corpus comes off different equipment from every positive.

```bash
cd data/acoustic
unzip katsis_background/background.zip                -d katsis_background/
unzip nieves_acaron/edge-collected-gunshot-audio.zip  -d nieves_acaron/
unzip vietnam_gunshot/clips.zip                       -d vietnam_gunshot/
```

**Status:** **RESOLVED.** All three archives were extracted; no `.zip` files
remain under `data/acoustic/`, and notebook 01's `blockers.archived` list is
empty. `katsis_background` in particular is now live, which is what gives the
corpus its one large **same-rig negative** set and the entire gap between the
100% folder baseline and the 86.9% rig baseline (F-02, F-16).

The extraction also surfaced F-12 (2,397 fake macOS `.wav` files) and F-14
(256 paths over the Windows limit), both since handled.

---

### F-02 · `source` may be sufficient to predict the label
*2026-09-14*

Most classes are fed by sources that contain only that class. A classifier can
then score highly by identifying **which recorder was used**, not what the sound
is. It would collapse in Tsavo, where every clip comes off one rig.

This is the reason `source` is a mandatory field on every record. Notebook 02
computes the **accuracy achievable from `source` alone**; that number is the
floor the audio model must clear by a wide margin, and it belongs in the thesis
beside the headline accuracy.

**Mitigations, in order of preference:**
1. More than one source per class (extraction in F-01 helps: Katsis background
   gives ambience a same-rig source)
2. Leave-one-source-out evaluation
3. At minimum, report per-source performance, never only the pooled number

**Status:** open, measured in notebook 02.

---

### F-03 · `swahili_callcenter` is 8 kHz telephone audio
*2026-09-14* — **supersedes an earlier wrong call, see C-01**

Measured from the WAV headers:

| File | Rate | Channels | Length |
|---|---|---|---|
| Sample 01, 2 speakers | 8000 Hz | mono | 5.0 min each |
| Sample 02, 2 speakers | 8000 Hz | mono | 6.2 min each |
| Sample 03, 2 speakers | 8000 Hz | mono | 5.8 min each |
| **total** | | | **33.9 min** |

Windowed at 3 s that is **677 clips**, or 1,355 with a 1.5 s hop. **Quantity was
never the problem.**

The problem is bandwidth. 8 kHz sampling means **nothing above 4 kHz exists** —
it was filtered out at recording time. Upsampling to 16 kHz cannot recover it;
the upper half of the spectrum stays empty.

Since every other source is 16 kHz or higher, the model does not have to learn
what Swahili speech sounds like. It can score 100% on `human_voice` by learning
*"no energy above 4 kHz"*. Perfect on the test set, useless on an AudioMoth,
which records full-band.

**Status:** **largely RESOLVED 2026-09-15.** Notebook 01 §2.0c registered
4,697 Kenyan Swahili clips at **48 kHz** against this source's 8 kHz, so
`human_voice` now has genuine high-frequency consonant energy and the bandwidth
basis for the confound is removed from the data itself (D-14), not merely
masked by augmentation (D-02).

**Two caveats that keep this from being fully closed.** The new corpus is a
**single anonymous male speaker** — it fixes bandwidth and sample size but
risks teaching *one voice* rather than Swahili speech, the same confound shape
as F-19. Common Voice (many speakers) is still to fetch, under a current
dataset ID (F-23). And `swahili_callcenter`'s 6 clips are retained only as a
second rig for `human_voice`, never as a data source.

---

### F-04 · Two declared classes have no data
*2026-09-14*

`config.yaml` declares six classes:
`gunshot, vehicle, chainsaw, human_voice, animal_call, ambience`.
**`vehicle` and `chainsaw` have zero files mapped.**

ESC-50 contains both (car horn, engine, train, helicopter, chainsaw), but the
local copy is two parquet files with the audio embedded, and the plain `esc50/`
folder is empty. Either decode the parquet, or fetch the original WAVs from
[github.com/karolpiczak/ESC-50](https://github.com/karolpiczak/ESC-50) which
also ships `meta/esc50.csv` with per-clip labels (needed anyway, since ESC-50 is
multi-class and cannot take a single folder-level label).

**Decide deliberately: feed both classes, or remove them from `config.yaml`.**
Do not leave a class declared and unfed.

**Status:** **RESOLVED 2026-09-15** by notebook 01 §2.0b. ESC-50 was decoded
out of its Parquet tables, giving `chainsaw` 80 clips (`chainsaw` + `hand_saw`)
and `vehicle` 80 clips (`engine` + `car_horn`), 6.7 minutes each. Mapping and
exclusions are recorded in **D-17**.

**The resolution is partial in a way that must be stated.** 80 clips is enough
to stop claiming the classes are undetectable and **not** enough to claim they
are well supported. Both are **single-source**, so leave-one-source-out (D-13)
cannot be run for them, and both must be reported separately rather than pooled
into a headline accuracy.

---

### F-05 · Weak labels on positive classes
*2026-09-14*

A file labelled *gunshot* may be 10 seconds in which the shot occupies 0.3 s.
Uniform windowing then produces roughly seven clips labelled `gunshot` that
contain **no gunshot**, teaching the model that silence is a gunshot.

**Proposed fix:** for positive classes, window around the detected energy onset
rather than uniformly. Uniform windowing is fine for ambience and other
negatives, where the label genuinely applies to the whole file.

**Status:** open, not yet implemented in notebook 02.

---

### F-06 · Plain softmax classification is the wrong shape for field audio
*2026-09-14*

Real audio has overlapping simultaneous sounds — a gunshot on top of wind, birds
and a distant engine, all in the same 3 s window. A softmax classifier forces
probabilities across all six classes to sum to 100%, which is only correct when
exactly one class is true. It is the wrong model for a scene where several
classes are genuinely true at once.

**Status:** resolved, see D-07.

---

### F-07 · The `ambience` class contains almost no Tsavo
*2026-09-14* — **raised by the user, confirmed by checking the sources**

| "Ambience" source | Files | Actually from |
|---|---:|---|
| `katsis_background` | 28,195 | **Belize** — tropical forest, Central America |
| `freesound_ambience` | 2,996 | **Global** crowd-sourced (Freesound.org contributors worldwide) |
| `congo_soundscapes` | 1 × 24 h | **Congo** — dense rainforest |

Tsavo is semi-arid savanna and bushland. Belize and Congo are dense tropical
rainforest: different insect and bird species, different vegetation density and
therefore different reverberation. **About 90% of the `ambience` class is
Belizean rainforest.** A model trained on this learns what *Belize* sounds like
and calls it normal.

This is the same domain-transfer problem as R1 (Belize gunshots to Kenya), but
applied to the background rather than the event, and it had not been noticed.

**Status:** **step 1 RESOLVED.** The 2,033 GBIF Tsavo recordings now sit in
`data/acoustic/gbif_tsavo_sounds/` and are counted by every survey, baseline
and probe in notebook 01.

**Steps 2–4 of D-08 remain open**, and they are the part that matters for
F-07: mining the quiet stretches *between* vocalisations as genuine Tsavo
ambience. Until that is done, `gbif_tsavo_sounds` is a **single-class rig**
(`animal_normal`) and therefore contributes to the shortcut rather than
defending against it — the same structural issue as the Kenyan Swahili corpus
in F-21. Mining it would convert it to a two-class rig, exactly the way Katsis
already works.

---

### F-08 · 2,033 real Tsavo recordings exist but are filed outside the acoustic corpus
*2026-09-14*

`data/spatial/gbif_sounds_meta/audio/` holds 2,033 recordings that the acoustic
inventory never counted, because they sit under `data/spatial/` rather than
`data/acoustic/`. Notebook 01 therefore missed them entirely.

Coordinates verified from `tsavo_sound_records.json`:

```
lat  -3.748 to -2.168      lon  37.501 to 39.412
inside Tsavo bbox: 2033 of 2033  (100.0%)
countries: Kenya 1983, Tanzania 50   (the Tanzania records are the border strip)
```

**Every record is genuinely from Tsavo.** They are species-targeted recordings
(a microphone pointed at a bird, frog or insect), so the *foreground* is a
vocalisation, but the *background* of each one is real Tsavo ambience: real
insects, real wind through real acacia, real distant fauna. That background is
exactly the material F-07 says is missing.

The same argument applies at one remove to `xenocanto_kenya` (9,063 Kenyan
recordings) whose inter-call gaps are real Kenyan bush, though not
Tsavo-specific.

**Status:** open, remedy in D-08.

---

### F-09 · A class detector is not a model of "normal"
*2026-09-14* — conceptual clarification, raised by the user

These are different objects and the distinction had been left implicit:

- **The `ambience` class** answers *"is ambient sound present in this clip?"*
- **A baseline of normal** answers *"does this moment sound different from how
  this sensor usually sounds, at this hour, in this season?"*

A hyena whooping at 02:00 in Tsavo is normal; the same whoop at 14:00 is odd.
The class detector outputs `animal_call ≈ 0.9` in both cases and cannot tell
them apart. Only a per-location, per-time baseline can.

That baseline is **O16** (autoencoder trained on normal background, flags poor
reconstruction) and **O19** (silence anomaly). Both are currently Phase 9 and
optional, so **the core system has no notion of "normal" and will not acquire
one in Phase 2.** Stating this plainly because "we have an ambience class" reads
as if the problem were already solved, and it is not.

**Status:** scoped, no change to plan — but the limitation is now explicit.

---

### F-10 · `config.yaml` flattened the blueprint's detection taxonomy
*2026-09-14* — **user was right, I was wrong; see C-02**

The blueprint specifies a detection table with seven entries, each carrying a
*meaning* and an *operational action*, not a flat list of classes:

| Detection | Meaning | Action | Source given |
|---|---|---|---|
| Gunshot | poaching event | dispatch | Katsis et al. |
| Human Voice | human presence in protected zone | verify authorisation | Common Voice (Swahili) |
| Vehicle Engine | unauthorised vehicle in no-drive zone | **track and intercept** | ESC-50 + Freesound |
| Animal Distress | wildlife under threat or injured | welfare check | ElephantVoices + Macaulay |
| **Predator-Prey** | **normal wildlife activity** | **no action, confirms wildlife presence** | Macaulay |
| Silence Anomaly | animals go quiet as humans approach | investigate unusual quiet | **no training data needed** |
| Unknown Anomaly | anything outside normal patterns | flag for human review | — |

`config.yaml` reduced this to six flat classes and lost the semantics. The
worst loss: **Animal Distress and Predator-Prey carry opposite operational
meanings and were collapsed into one `animal_call` class.**

Two consequences that were being treated as open questions but are in fact
already settled by the blueprint:

- **Vehicle and human voice are threats in their own right**, not merely
  negatives that stop the model confusing a backfire with a gunshot. The
  blueprint assigns each its own response action. So `p_acoustic` should not be
  `P(gunshot)` alone.
- **"Normal" has a cheap specification.** The blueprint states Silence Anomaly
  requires no training data: *"The normal Tsavo soundscape at 2am has a
  baseline energy level from insect noise, wind, and distant animal calls. When
  humans approach, animals go quiet. This sudden drop is detectable with simple
  threshold logic."* That is a rolling per-sensor energy baseline, which is
  Phase 2 cheap, not Phase 9 machinery.

**Status:** **RESOLVED.** D-09's reconciliation is implemented, not merely
proposed — `config.yaml` carries the full 7-class taxonomy (`animal_distress`
split from `animal_normal`) plus `threat_map` and `rule_detectors`, verified
present on disk. This status line was stale; the fix landed the same day the
reconciliation was written up, and nobody had come back to close the finding
it resolved. Same pattern as F-01/F-03/F-04/F-08/F-17 — closing a finding is
not automatic when its remedy lands, it has to be done.

---

### F-11 · Snaring is acoustically silent
*2026-09-14*

Snaring is a major poaching method in Tsavo and produces **no acoustic
signature whatsoever**. No arrangement of classes detects it. The acoustic
branch is structurally blind to it, and the spatial branch can only express it
as elevated risk, never as detection.

Belongs in the thesis limitations section, stated plainly rather than left for
an examiner to raise.

**Status:** limitation, accepted and to be documented.

### F-12 · 2,397 fake "gunshot" files in the Vietnam corpus
*2026-09-14* — found during extraction, would have poisoned training

`vietnam_gunshot/clips.zip` contains a hidden `__MACOSX/` directory mirroring
the real folder tree. It holds AppleDouble resource forks named exactly like
the real recordings, e.g. `._gunshot_20191028_160127_1_.wav`.

| | Real files | `__MACOSX` files |
|---|---|---|
| count | 4,365 | **2,397** |
| size | 109 KB to 192 KB | **163 to 319 bytes** |
| first 4 bytes | `RIFF` | `\x00\x05\x16\x07` |
| actually audio | yes | **no** |

They pass a filename check, they pass a suffix check, and they sit in folders
named `gunshot/`. **A naive ingest would have loaded 2,397 files of 163-byte
Apple metadata as gunshot training examples.**

Caught only because an extracted-file count disagreed with the archive listing
by 256, and the discrepancy was chased rather than rounded away.

**Action taken:** `__MACOSX/`, `._*` and `.DS_Store` deleted from
`data/acoustic/vietnam_gunshot/`. Recoverable from `clips.zip`, which is kept.

**Generalise this:** ingest must exclude any path containing `__MACOSX` or any
basename starting with `._`, and must verify the `RIFF`/`ID3`/`OggS` magic
bytes rather than trusting the extension. Only this one source was affected
(all 13 others scanned clean), but the check is cheap and permanent.

**Status:** cleaned; filter to be added to `acoustic/ingest.py`.

---

### F-13 · The Vietnam corpus has 690 gunshots, not 6,762 — and only 87 are usable
*2026-09-14* — materially changes the R1 cross-region experiment

> **Two numbers live in this entry. Do not confuse them.**
>
> | Number | Meaning | When to quote it |
> |---:|---|---|
> | **690** | every gunshot in the archive, across all three subsets | when describing what the download contains |
> | **87** | gunshots in the one subset free of Belize contamination | **everywhere else — this is the usable figure** |
>
> The other 603 sit in `imagesvietnam_belize_clips`, which mixes Vietnam and
> Belize by its own name, so they cannot test Belize→Vietnam transfer. Every
> other document in this project quotes **87**, and that is correct.

After removing the junk, the corpus turns out to be pre-split and pre-labelled,
with the labels held in folder names:

| subset | gunshot | noise | total |
|---|---:|---:|---:|
| `imagesvietnam_belize_clips` | 597 | 642 | 1,239 |
| `imagesvietnamunbalanced_clips` | **87** | 642 | 729 |
| `testdatacombined_clips` | 6 | 2,391 | 2,397 |
| **TOTAL** | **690** | **3,675** | **4,365** |

Two things follow, and both matter.

**1. It is mostly noise, not gunshots.** The dataset register recorded "6,801
files, cross-region generalization" and that number was carried forward as if
it were 6,801 Vietnamese gunshots. The real figure is **690 gunshots**, an
order of magnitude fewer.

**2. One subset is contaminated for our purpose.**
`imagesvietnam_belize_clips` is, by its own name, Vietnam **and Belize** clips
combined. R1 trains on Belize and tests on Vietnam to measure cross-region
transfer. Testing on a set that already contains Belize clips would inflate the
result and the experiment would not measure what it claims.

**The clean R1 test set is `imagesvietnamunbalanced_clips` only: 87 gunshots
and 642 noise.**

**Consequences for R1:**
- 87 positive test cases is a small sample. Report confidence intervals, not a
  bare accuracy figure; at n=87 the interval will be wide and saying so is the
  honest result.
- The other subsets remain usable as *training* material, but must never enter
  the R1 test split.
- The corpus ships its own `train`/`valid`/`test` folders. Ours are assigned by
  D-05 (chronological, calibration held out). Do not silently inherit theirs;
  decide deliberately and record which is used.

**Status: closed 2026-09-19 by D-24.** The 87 clean gunshots plus their 642
noise clips are isolated as a third split, `test_crossdomain`, which no
training or calibration touches. `config.yaml` sets
`cross_domain.ci_method: bootstrap` with 2,000 resamples, so the finding is
reported as an interval rather than a point estimate, as this entry required.

> **The n=87 consequence was propagated 2026-09-19 (C-07).** The Findings
> Convergence Report had called cross-region transfer *"the cleanest standalone
> publishable unit"* on the strength of 6,801 files. That claim now carries the
> correction: it rests on **n=87**, the interval must be quoted with it, and it
> is supporting evidence rather than a headline.

---

### F-14 · 256 files were unreachable because Windows stops at 260 characters
*2026-09-14* — this was the "256 missing files" mystery, finally explained

Counting the Vietnam corpus three different ways gave two different answers:

| Method | Count |
|---|---:|
| `rglob("*.wav")` | 6,762 |
| `rglob("*")` then check `.suffix` | **6,506** |
| `os.walk` + `endswith` | 6,762 |

The 256-file gap was not missing data. **256 files have full paths of 289 to 290
characters, and Windows `os.stat()` fails above 260.** The files exist, are
listed by some traversal methods, and cannot be opened by Python at all.

Cause: a long repository path (`OneDrive/Desktop/Sentinel Soundscope Thesis/
ACUMEN PROJECT/ACUMEN/...`), plus four levels of nesting inside the archive,
plus ~130-character hex filenames.

```
...\clipsforzenodo\imagesvietnam_belize_clips\train\gunshot\
5B9FE44F_3709e9f5ff-aa0a-4ba9-9e61-d64d96665276...wav     = 290 chars
```

**Remedy chosen (user selected option A of three):** rename the 256 offending
files to `{first 8 chars of stem}__{8-hex digest of original relative path}.wav`,
which is 22 characters. Every rename is recorded in
`data/acoustic/vietnam_gunshot/_longpath_renames.csv`, and `clips.zip` is
retained, so the change is fully reversible.

**Options rejected:**
- *Use the `\\?\` extended-length prefix everywhere.* Works for `os.stat`, but
  librosa, TensorFlow data pipelines and other third-party readers frequently
  break on extended-length paths. Would have to be threaded through every
  loader forever.
- *Drop the 256 files.* Simplest, but discards 6% of the Vietnam corpus for a
  purely cosmetic reason.

**Result:** 0 files over the limit, 0 files failing `os.stat`.

**Generalise:** ingest should assert that every path it emits is under 260
characters on Windows, and fail loudly rather than silently skipping. A file
that cannot be opened must never be counted as present.

### F-15 · Bandwidth splits the corpus along class lines, and resampling will not fix it
*2026-09-14* — found by running notebook 01. **Mechanism confirmed, magnitude WRONG: see C-03, which measured the effect as below chance.**

Measured sample rates by source:

| Source | Rate | Files |
|---|---|---:|
| `katsis_gunshot` | **8 kHz** | 7,787 |
| `katsis_background` | **8 kHz** | 28,195 |
| `congo_soundscapes` | **8 kHz** | 1 |
| `vietnam_gunshot` | mixed 8 / 16 kHz | 4,365 |
| `nieves_acaron` | 44.1 kHz | 2,148 |
| `freesound_ambience` | mostly 48 kHz | 2,996 |
| `gbif_tsavo_sounds` | 44.1 / 48 kHz | 2,033 |
| `xenocanto_kenya` | 44.1 / 48 kHz | 9,063 |
| `swahili_callcenter` | **8 kHz** | 6 |

The split is not random. **Field recordings are 8 kHz; curated online archives
are 44.1 or 48 kHz.** AudioMoth deployments routinely run at 8 kHz to conserve
battery and storage, so Katsis being 8 kHz is a deliberate, realistic field
setting rather than a defect. Xeno-Canto and GBIF contributors record on good
equipment. The corpus therefore encodes *provenance* in its bandwidth.

Sample rate against class:

| Class | Rates observed | Verdict |
|---|---|---|
| gunshot | 8k, 16k, 44.1k, 48k | spans the range — **safe** |
| ambience | 8k, 44.1k, 48k | spans the range — **safe** |
| **animal** | 24k, 44.1k, 48k | **never below 16 kHz — confounded** |
| **human_voice** | 8k only | **never above 8 kHz — confounded** (F-03) |

**Why gunshot and ambience are safe:** Katsis supplies *both* at 8 kHz. The
same-rig negatives (F-01) are doing exactly the job they were kept for, and
bandwidth cannot separate those two classes.

**Two classes remain separable by bandwidth alone**, in opposite directions.
A model could score well on `animal` by detecting *"energy above 8 kHz exists"*
and on `human_voice` by detecting *"nothing above 4 kHz"*, without learning
either sound.

**The trap: resampling does not fix this.** Normalising everything to 16 kHz
(D-01) makes the *format* uniform but not the *content*:

```
Katsis      8 kHz  -> upsampled to 16 kHz  -> spectrum empty above 4 kHz
Xeno-Canto 48 kHz  -> downsampled to 16 kHz -> spectrum full to 8 kHz
```

Both files are now 16 kHz arrays of identical shape. One has energy in the
upper half and one does not. **The giveaway survives resampling intact.** Only
augmentation removes it.

**Remedy:** this is D-02 (band-limit augmentation on all classes), and F-15
raises its status from "sensible precaution for the speech class" to
**mandatory for the whole corpus**. Randomly low-passing animal and ambience
clips is what stops high bandwidth predicting `animal`.

**Also confirms the deployment argument for D-02:** if real Tsavo sensors run
AudioMoths at 8 kHz as Katsis did, then the 44.1/48 kHz training material is
the *unrealistic* part, and a model tuned to full-band audio would degrade in
the field. Training with band-limit augmentation is closer to the deployment
condition, not further from it.

**Status:** **not supported by measurement — see C-03, and the probe results.**
This entry reasoned from sample-rate metadata that bandwidth *would* split the
corpus along class lines, and on that basis D-02 was upgraded to "required".
The bandwidth probe then measured the claim directly:

```
chance               : 33.8%
bandwidth-only probe : 35.2%   (+1.5%)
```

Essentially chance, with **0.000 recall** for `chainsaw`, `vehicle` and
`human_voice`. Class means for energy above 4 kHz overlap almost completely
(ambience 0.140, gunshot 0.143).

**D-02 is back to *recommended*, not required** (C-03). It remains worth doing
because band-limiting models real distance attenuation (D-16's interaction
note), but not as a remedy for a shortcut that measurement does not find.

The lesson is the same one F-19 records from the other direction: reasoning
from metadata about what a model *could* exploit is a hypothesis, and the probe
is what settles it.

### F-16 · Shortcut exposure, per class: two protected, two exposed
*2026-09-14* — the summary of F-02, F-15 and C-03 in one place

**The problem in one sentence:** a model can score well by recognising *which
dataset* a clip came from rather than what it sounds like, and that strategy
collapses in Tsavo where every recording comes off one identical rig.

**The defence, in one sentence:** a class is protected when the same recording
setup also supplies a *different* class, because then recognising the setup
reveals nothing.

| Class | Status | Why |
|---|---|---|
| **gunshot** | **protected** | Katsis supplies gunshots *and* ambience from the same AudioMoth deployment, so "sounds like Katsis" does not disclose the class |
| **ambience** | **protected** | same reason, the other half of the Katsis pair |
| **animal** | **exposed** | every animal source (Xeno-Canto, GBIF, ElephantVoices, elephant repo) supplies animal calls and nothing else |
| **human_voice** | **exposed** | one source only, and it is band-limited (F-03) |

This is why the bandwidth probe came back below chance (C-03): gunshot and
ambience are 420 of the 729 probed clips, both span the full bandwidth range,
and no bandwidth rule can separate them. **The same-rig pairing kept for F-02
is what neutralised F-15.**

#### Caveat on the 100% source-only baseline

The figure reported by notebook 01 is **partly an artifact of how "source" was
defined**, and should not be quoted without this qualification.

The notebook treats each *folder* as a source and the label policy maps each
folder to exactly one class, so folder predicts class perfectly **by
construction**. It is a restatement of the label map, not a discovered property
of the audio.

The quantity that actually matters is whether the **recording setup** predicts
the class, and at that granularity `katsis_gunshot` and `katsis_background` are
one source supplying two classes, not two sources supplying one each. Measured
that way the baseline is lower than 100%.

**MEASURED 2026-09-14**, notebook 01 section 2.4c:

```
folder-level baseline (artefact) : 100.0%
RIG-level baseline (honest)      :  85.9%
```

The 14-point gap is entirely the Katsis pairing. Rigs supplying more than one
class, and therefore giving a model nothing when recognised:

| Rig | Files | Classes supplied |
|---|---:|---|
| `katsis_audiomoth` | 35,982 | ambience **and** gunshot |

Rigs supplying exactly one class, and therefore still exploitable:
`xenocanto` (9,107), `freesound_ambience` (2,996), `nieves_acaron` (2,148),
`gbif_tsavo_sounds` (2,033), `kaggle_firearms58` (1,450),
`kaggle_gunshot_general` (851), `elephant_yamnet_repo` (313),
`elephantvoices` (250), `swahili_callcenter` (6), `congo_soundscapes` (1).

**Quote 85.9%, not 100%.** The folder figure restates the label map and an
examiner could fairly dismiss it. The rig figure is defensible and names the
mechanism. Both are reported side by side in the notebook with the difference
explained.

#### Remedies, mapped to the exposure

| Exposure | Remedy | Where | Status |
|---|---|---|---|
| `animal` | **D-08** — mine ambience from the gaps in `gbif_tsavo_sounds`, making that source supply two classes exactly as Katsis does | notebook 02 | open |
| `human_voice` | **D-14** — full-band Swahili, or drop the class (F-04) | download in progress | open |
| residual, all classes | **D-02** — band-limit augmentation | notebook 02 | open |
| **verification** | **D-13** — leave-one-source-out; the only test that catches *any* route, not just bandwidth | notebooks 06-07 | open |

**Nothing here is solved yet beyond the Katsis pairing, which was inherited
rather than engineered.** The probe (C-03) ruled out one route; it did not
remove the opportunity.

### F-17 · 68 elephantvoices files are undecodable, and the source is Kenyan
*2026-09-14* — found by reading notebook 01's output rather than its summary

The notebook reported "21 unreadable" in its sampled probe. Chasing it changed
three assumptions about this source.

**The format is not uniform.** `elephantvoices` is not 250 MP3s:

| Format | Count | `soundfile` | `librosa` |
|---|---:|---|---|
| `.mp3` | 182 | reads fine | reads fine |
| `.m4a` | **68** | `LibsndfileError` | `NoBackendError` |

**The cause is a missing system dependency, not corrupt audio.** `libsndfile`
has no AAC/MP4 support, and librosa's `audioread` fallback requires **ffmpeg**,
which is not installed on this machine. 27% of the source is therefore
unreadable by any current path.

**Fix:** install ffmpeg, or transcode the 68 files to WAV once. Until then any
ingest silently loses 68 labelled elephant recordings — silently, because a
`try/except` around the loader would skip them without comment. **Ingest must
count and report skipped files, never swallow them.**

**Two things the same investigation turned up:**

1. **251 JSON sidecars** hold per-recording metadata: `title`, `track`,
   `duration`, `description`, `uploader`, `webpage_url`. Far richer than a
   folder-level label.
2. **The recordings are from Amboseli, Kenya**, per the descriptions —
   roughly 100 km west of Tsavo West. This source had been treated as generic
   captive/archive audio; it is in fact **East African field audio from a
   comparable ecosystem**, which makes it considerably more domain-relevant
   than its position in the inventory implied.

**Bears directly on D-09.** The call type is in the title:
`Alarmed-Trumpet`, `Aggressive-Whoosh`, `Baroo-Rumble`, `Contact-Rumble`,
`Lets-Go-Rumble`. Those names distinguish *alarm and aggression* from *contact
and social* calls, which is exactly the `animal_distress` versus
`animal_normal` split D-09 needs and which no other source provides labels for.
**Parse the JSON titles rather than assigning one folder-level label.**

**Status:** **decode RESOLVED 2026-09-15** by notebook 01 §2.0a. `ffmpeg` is
now provisioned by the notebook itself (**D-18**) and all **68 `.m4a` files
decode**, verified by decoding real files rather than by checking the binary
exists. The Amboseli call-type labels are therefore reachable.

**Still open:** parsing the 251 JSON sidecars to split `animal_distress` from
`animal_normal` (D-09). That is a labelling task for notebook 02 — the data is
merely no longer blocked.

---

### F-18 · `kaggle_firearms58` clips are 0.5 s against a 3.0 s window
*2026-09-14*

Every file in `kaggle_firearms58` is **exactly 0.500 seconds**, 1,450 of them,
44.1 kHz mono. The target window is 3.0 s (D-01).

Padding each to 3 s makes every clip **83% padding**. A model trained on that
learns "short burst followed by silence", which is a property of this corpus's
packaging rather than of gunshots. It would then fail on a real 3-second field
window where the shot sits anywhere in the frame and is surrounded by
continuous ambience rather than digital silence.

The whole source is 1,450 files but only **12 minutes** of audio, which is also
a reminder that file count misleads (C-01).

**Options:**

1. **Pad with real ambience rather than silence.** O13's audio mixing already
   composes real gunshots into real Kenyan background; applying it here turns
   the deficiency into realistic training data, and randomising the shot's
   position within the window also removes the fixed-onset artefact.
2. Exclude the source. It is 0.2% of total audio, so little is lost.
3. Keep it for the R1 leave-one-corpus-out fold only, never in the main
   training mix.

**Preference: option 1**, because it needs machinery that is being built
anyway, and it converts a liability into the most realistic positives in the
corpus.

**Note for F-05 windowing:** a fixed 0.5 s clip has no "onset to centre on" —
onset-aware windowing is meaningless here. Sources must declare whether they
are event-clipped or continuous, and be windowed accordingly.

**Status:** open, decide in notebook 02.

### F-19 · Loudness is a shortcut — revised down to PARTIAL on the full corpus
*2026-09-15* — found by re-reading the silence/clipping table properly;
**figures revised the same day after §2.0 unblocked three sources**

> **Supersedes two earlier numbers. Cite only the last row.**
>
> | Run | Corpus | Classes | Chance | Loudness | Lift | Verdict |
> |---|---|---:|---:|---:|---:|---|
> | scratchpad script | pre-unblock | 4 | 41.6% | 56.4% | +14.8% | confirmed |
> | notebook §2.4f | pre-unblock | 4 | 41.6% | 59.7% | +18.1% | confirmed |
> | **notebook §2.4f** | **post-unblock** | **6** | **33.8%** | **43.4%** | **+9.7%** | **partial** |
>
> The first two were measured on a corpus missing `vehicle` and `chainsaw`
> entirely, with `human_voice` resting on **six clips**. Adding two real
> classes moves `chance` itself (41.6% → 33.8%) and dilutes a confound that
> was concentrated in a small, lopsided corpus. **This is a correction, not
> a remedy taking effect** — nothing was done to the audio between the runs.

The bandwidth probe (C-03) came back below chance, and I treated that as
evidence the corpus was largely safe. It was evidence about **one feature**.
Notebook 01's §2.4b table already showed peak amplitude varying roughly 15x
across sources, in a column I had read past.

**Probe 2, loudness only.** Four features per clip, all describing *how loud*
and nothing about content: peak, RMS, dBFS, crest factor.

```
chance (majority class)        :  33.8%
bandwidth-only probe           :  35.2%    <- no shortcut (+1.5%)
LOUDNESS-only probe            :  43.4%    <- +9.7%, PARTIAL shortcut
predicting SOURCE from loudness:  29.6%    (chance 6.7%)
```

**The second line is the more damning one and it survived the corpus change.**
Loudness identifies *which source a clip came from* at roughly **4.4x chance**.
That is the mechanism stated plainly: loudness is a recording-chain
fingerprint, and provenance correlates with label.

Per-class recall from loudness alone: `animal` 0.793, `gunshot` 0.486,
`ambience` 0.171, and **0.000 for `chainsaw`, `vehicle` and `human_voice`** —
the confound sits in the classes that dominate the corpus, not in the new ones.

> **Which numbers to quote.** The figures above are notebook 01 §2.4f, 729 clips
> over 12 sources. An earlier scratchpad run of the same probe gave 56.4% /
> +14.8%; it sampled different files, so the two differ by sampling noise, not
> method. **Cite 59.7%** — it is the reproducible one. The conclusion is
> unchanged and slightly stronger.

**Median peak amplitude by source** — this is the fingerprint:

| Source | peak | RMS | dBFS |
|---|---:|---:|---:|
| `katsis_gunshot` | **0.055** | 0.0099 | -40.1 |
| `katsis_background` | 0.059 | 0.0116 | -38.7 |
| `freesound_ambience` | 0.074 | 0.0116 | -38.7 |
| `gbif_tsavo_sounds` | 0.187 | 0.0165 | -35.7 |
| `xenocanto_kenya` | 0.191 | 0.0189 | -34.4 |
| `xenocanto_mammals` | 0.350 | 0.0340 | -29.5 |
| `elephantvoices` | 0.380 | 0.0697 | -23.1 |
| `nieves_acaron` | 0.444 | 0.0117 | -38.8 |
| `elephant_yamnet_repo` | 0.521 | 0.0898 | -20.9 |
| `swahili_callcenter` | 0.554 | 0.0475 | -26.5 |
| `kaggle_gunshot_general` | 0.778 | 0.1512 | -16.4 |
| `kaggle_firearms58` | **0.844** | 0.1349 | -17.4 |

Spread: **15.4x** between quietest and loudest source.

**And it aligns with class:**

| Class | median peak | dBFS | crest |
|---|---:|---:|---:|
| ambience | 0.063 | -38.7 | 5.5 |
| animal | 0.309 | -29.2 | 7.6 |
| human_voice | 0.554 | -26.5 | 11.7 |
| **gunshot** | **0.642** | -24.4 | 6.3 |

Gunshots are roughly **10x louder than ambience** in this corpus. Per-class
recall from loudness alone: animal 0.716, gunshot 0.575, ambience 0.407.
`human_voice` scores 0.000 on **6 clips**, which is not evidence either way.

**One source worth noting: `nieves_acaron`.** It has the fourth-highest peak
(0.444) but an RMS near the *quietest* sources (0.0117, -38.8 dBFS). High peak,
low average energy means isolated sharp transients in otherwise quiet audio —
event-clipped gunshots with real silence around them. It is a reminder that peak
and RMS are not interchangeable, and that a single loudness statistic would have
mischaracterised this source in either direction.

**Why this is worse than the bandwidth confound would have been.**

Loudness in this corpus is a property of the *recording chain* — gain settings,
microphone sensitivity, distance from the source at capture, and whatever
normalisation each publisher applied. It is not a property of the event.

In deployment, **loudness is governed by distance**. A gunshot 2 km from the
sensor arrives quiet; wind close to the microphone arrives loud. A model that
has learned "loud implies gunshot" will therefore fail precisely on the distant
shots the system exists to catch, while firing on nearby wind. It is the
textbook shortcut: strong in training, inverted in the field.

**Note the irony in the numbers.** The two *quietest* sources are
`katsis_gunshot` and `katsis_background` — real AudioMoth field recordings at
around -40 dBFS. The two *loudest* are the Kaggle sets, which are curated
close-range or normalised clips. So the corpus teaches "loud equals gunshot"
while the only field-realistic gunshots in it are the quiet ones.

**Lesson recorded.** A negative probe result rules out one feature, not the
hypothesis. I generalised from bandwidth to "the corpus is largely safe", which
was wrong. Probe each suspected feature separately, and probe the ones the data
itself points at: the §2.4b table had been printing the answer since the first
run.

**Status:** confirmed, remedy in D-16. The probe now lives in notebook 01 as
**§2.4f**, alongside the bandwidth probe it corrects, so the result is
reproducible rather than a one-off script. §4.3 of the notebook carries the
caveat that made this finding late; §4.3b carries the numbers.

---

### F-20 · An unrelated `pip install` silently broke the probes

*2026-09-15*

Installing `pyarrow` (needed to read the ESC-50 tables, §2.0b) pulled a
**pandas upgrade to 3.0.5**. In pandas 3, `df.column.values` returns numpy's
new `str` dtype rather than `object`. scikit-learn 1.9.1 cannot index that:

```
TypeError: only integer scalar arrays can be converted to a scalar index
```

Both probes died. `nbconvert` exited non-zero, but **five cells silently
retained no outputs** and an earlier check that looked only at "errors: 0"
passed, because the notebook had never been written back.

Confirmed by isolating the variable rather than guessing:

| label array | result |
|---|---|
| `df.cls.values` (pandas 3 `str`) | **TypeError** |
| `df.cls.astype(object).values` | works |
| `np.asarray(df.cls.tolist(), dtype=object)` | works |

**Fix:** every label array passed to sklearn is now `.astype(object).values`.

**Two lessons.**
1. A dependency installed for one purpose can change the behaviour of
   unrelated code. Environments need pinning before the results matter.
2. **Verify the artefact, not the exit code.** The reliable check was deleting
   `acoustic_eda_findings.json` and seeing whether it came back.

**Status:** fixed. Pin `pandas`, `numpy` and `scikit-learn` in
`requirements.txt` before any result is quoted in the thesis.

---

### F-21 · Fixing a data gap made the rig baseline slightly worse

*2026-09-15*

Unblocking three sources moved the honest baseline the *wrong* way:

```
RIG-level baseline  85.9%  ->  86.9%
```

Both effects are real and pull in opposite directions:

| Change | Effect on the baseline |
|---|---|
| ESC-50 adds `chainsaw` **and** `vehicle` from one corpus | **lowers** it — a multi-class rig reveals nothing when recognised, exactly like the Katsis pairing |
| Kenyan Swahili adds 4,697 files under **one** class | **raises** it — a large single-class rig is a free win for a shortcut |

The Swahili set is ~29x larger, so it dominates. **Report both the improvement
and this regression**; a fix that improves one measure and degrades another is
the normal case, and hiding the second half is what makes a methods chapter
untrustworthy.

**Remedy already planned:** D-08 mines ambience from single-class rigs, which
converts them to multi-class. Applying the same idea to the Swahili corpus
(speech clips contain real silence between utterances) would pull this number
back down.

**Status:** open, addressed by D-08 in notebook 02.

---

### F-22 · A probe result is a statement about a corpus, not about audio

*2026-09-15* — generalises F-19's revision

The loudness probe returned 56.4%, then 59.7%, then 43.4%, **without a single
sample of audio being modified**. Only the corpus composition changed.

Because `chance` is the majority-class rate, it moves whenever classes are
added, removed or rebalanced — 41.6% at four classes, 33.8% at six. A probe
accuracy quoted on its own is therefore uninterpretable and not comparable to
its own earlier value.

**Reporting rule adopted:** every probe number is quoted with **number of
classes, clips per class, and the chance rate that run produced**. The
notebook's findings JSON now stores `chance`, `n_clips` and a **computed**
verdict string; the verdict had previously been hardcoded as
`"SHORTCUT CONFIRMED"` and survived, wrongly, into a run that measured only a
partial effect.

**Status:** adopted. Applies to every before/after comparison in notebook 02.

---

### F-23 · Mozilla Data Collective dataset IDs expire when a version is superseded

*2026-09-15*

The Common Voice Swahili ID recorded on 2026-09-14
(`cmqim4c1000tmnr07zq3vwhor`) now returns **404**. The domain and URL pattern
are still correct — verified by fetching the Kenyan dataset
(`cmocxuhkn00y4md07d8bllj2x`), which resolves fine and reports "Read Speech in
Kenyan Swahili (6h)", 1.59 GB, CC-BY-NC-4.0.

`datacollective.mozillafoundation.org` 301-redirects to
`mozilladatacollective.com`; both are live. **Each Common Voice release gets
its own dataset ID, so the ID dies when that version is superseded.**

**Practice:** resolve the ID at download time via the API rather than storing
it, since the key already authorises this:

```
GET https://mozilladatacollective.com/api/datasets?search=swahili
Authorization: Bearer <MDC key>
```

**Status:** superseded the same day — see **F-24**. The ID did not rotate.
The dataset is gone from the platform entirely.

---



### F-24 · Common Voice Swahili has been delisted from Mozilla Data Collective

*2026-09-15* — supersedes F-23's assumption that the ID had merely rotated

Queried the API by locale rather than guessing at URLs:

```
GET /api/datasets?locale=sw    -> 2 results
GET /api/datasets?locale=swa   -> 1 result  (TWB parallel sentences, TEXT not audio)
```

| id | name | size | licence |
|---|---|---:|---|
| `cmt7e4pfp004nnz08j3shtpcx` | Free Form Sheng (mobile money) 🚧 | 87 MB | Safi (paid) |
| `cmocxuhkn00y4md07d8bllj2x` | Read Speech in Kenyan Swahili (6h) | 1.7 GB | CC-BY-NC-4.0 |

**`Common Voice Scripted Speech 26.0 — Swahili` (22.4 GB) is not in the
listing.** It was present on 2026-09-14 and is absent on 2026-09-15. This is a
delisting, not a version bump: no Swahili Common Voice release appears under
either locale code. The 22.4 GB download that failed part-way was most likely
being withdrawn mid-transfer.

**Consequence for D-14.** D-14 named Common Voice as "the primary fix with no
substitute" for `human_voice`, on the grounds that it supplies **full-band
speech from many speakers**. The reasoning stands; the named source no longer
exists. A substitute must meet the same two criteria, and **speaker diversity
matters more than the language**, because the class detects *that a human is
speaking*, not what was said. See **D-19**.

**Practice confirmed:** query `GET /api/datasets?locale=<code>` at acquisition
time. Storing a dataset ID is unsafe; storing the query is not. The parameter
is `locale`, not `search` — `?search=` is silently ignored and returns the
default listing, which is how a wrong URL looked plausible twice.

**Status:** confirmed by API. Remedy in D-19.

---

### D-19 · Replace Common Voice with the DDD Kenyan ASR corpora

*2026-09-15* — remedies F-24, revises D-14

Five new datasets surfaced by the platform's own recommendations, all verified
live via the API:

| Dataset | Size | Licence | id |
|---|---:|---|---|
| **`ddd-kenya-luhya-70hrs-asr`** | 14.9 GB | **CC-BY-4.0** | `cmkh2stj6004mmj0751rn8vq6` |
| `ddd-kenya-somali-68hrs-asr-part1` | 8.2 GB | CC-BY-4.0 | `cmmng8btl000yl807k8qtx891` |
| `ddd-kenya-somali-68hrs-asr-part2` | 8.7 GB | CC-BY-4.0 | `cmmnixx2d0043ml07zbq1i7oi` |
| `ddd-kenya-somali-68hrs-asr-part3` | 1.4 GB | CC-BY-4.0 | `cmmniydvi0047ml07nt6z5xud` |
| Free Form Sheng (mobile money) 🚧 | 87 MB | Safi, **paid** | rejected, as on 2026-09-14 |

**Why a Luhya or Somali corpus is a valid substitute for a Swahili one.** The
`human_voice` class answers *is a person speaking near this sensor*, not *what
did they say*. No transcription, no language identification. What the class
needs from its data is therefore:

1. **many speakers** — the decisive property, and precisely what the current
   Kenyan Swahili set lacks (one anonymous male, F-21);
2. **full-band audio**, so the model is not restricted to below 4 kHz (F-03);
3. **Kenyan speakers and recording conditions**, for accent and channel
   realism.

All three DDD corpora are crowdsourced from many contributors in Kenya, which
satisfies every criterion. Language identity is close to irrelevant for this
task, and the Tsavo region is in any case multilingual.

**Licensing is a real improvement, not a footnote.** These are **CC-BY-4.0**
against the Kenyan Swahili set's CC-BY-**NC**-4.0. The non-commercial clause
constrains any downstream use of a model trained on it; CC-BY does not.

**Decision: take `ddd-kenya-luhya-70hrs-asr` first, and only that.** It is the
single best addition — many speakers, permissive licence, Kenyan. Somali part 1
is a reasonable second if a further accent group is wanted. **Do not download
all 33 GB.** The class needs a few thousand clips, not 138 hours; fetch one
corpus and subsample.

**Two caveats to carry into the write-up.**

- These are **read/crowdsourced ASR corpora**: close-mic, clean, one speaker
  per clip. A human voice at 50 m in bush, partly masked by wind and
  vegetation, is a different signal. The domain gap narrows but does not close,
  and O13's mixing (composing real speech into real Kenyan background) is what
  actually addresses it.
- Each corpus is a **single-class rig** and therefore worsens the rig baseline
  exactly as the Swahili set did (F-21), unless the silence between utterances
  is mined as ambience — the D-08 treatment. ASR corpora contain a great deal
  of such silence, so this is cheap.

**Status:** agreed, download pending. Supersedes D-14's naming of Common Voice
while preserving its reasoning.

---
### F-25 · Duration is the largest shortcut found — bigger than loudness

*2026-09-15* — the combined probe (§2.4g) closing F-22's list of untested
features found something, rather than clearing the list quietly

Four features tested together: clip duration, silence ratio, DC offset,
spectral flatness (a codec-artefact proxy). None describe content.

```
chance                       :  33.8%
bandwidth-only probe (2.4e)  :  35.2%   (+1.5%)
loudness-only probe (2.4f)   :  43.4%   (+9.7%)
COMBINED PROBE (4 features)  :  57.2%   (+23.4%)   <- larger than loudness
```

**Per-feature breakdown — duration alone carries nearly all of it:**

| Feature | Accuracy | Lift over chance |
|---|---:|---:|
| **`duration_s`** | **56.4%** | **+22.6%** |
| `dc_offset` | 40.1% | +6.4% |
| `silence_ratio` | 36.6% | +2.8% |
| `spectral_flatness` (codec proxy) | 34.7% | +0.9% |

**Median duration by class, over the probe sample (960 clips, 6 classes):**

| Class | median duration |
|---|---:|
| gunshot | 2.00 s |
| ambience | 4.00 s |
| human_voice | 4.14 s |
| chainsaw | 5.00 s |
| animal | 5.00 s |
| vehicle | 5.00 s |

**The mechanism is the same shape as F-18, generalised.** `katsis_gunshot` is a
fixed 4.000 s; `kaggle_firearms58` is a fixed 0.500 s; other gunshot sources
are continuous recordings. `gunshot`'s classes mix short event clips with long
continuous ones, while most other classes in this probe are close to the 5.0 s
duration cap used when loading (`librosa.load(..., duration=5.0)`), so they
cluster near the cap. The model can therefore separate `gunshot` from the rest
largely by **how long the clip is**, independent of what it contains.

**Why this is worse than the loudness confound, not just bigger.** A model
that has learned "short clip = gunshot" needs only the *file length* to
score decently. In deployment there is no such thing as clip length — a
continuous AudioMoth stream gets windowed uniformly by the ingest pipeline
(D-01), so every window the deployed model ever sees is exactly the same
duration. A shortcut that only exists because of *how the training data was
packaged*, and vanishes entirely once real windowing is applied, is the
purest case yet of the general problem this whole probe series has been
chasing.

**The remedy is mostly already planned, not new work.** D-01's normalisation
contract already specifies windowing every clip to a fixed 3.0 s before the
model sees it. Once implemented, `duration_s` becomes **constant** across the
entire corpus by construction — it cannot carry any information about class,
because it no longer varies. This probe's 56.4% is therefore expected to
collapse to exactly the majority-class rate once D-01 is applied, the same
"before/after" logic as D-16.

**What windowing does NOT fix on its own, and why `silence_ratio`'s smaller
lift (+2.8%) matters.** Windowing `kaggle_firearms58`'s 0.5 s clips to 3.0 s
with **silence padding** makes `duration_s` constant, but the *padding
itself* remains detectable as unusually high `silence_ratio` — 83% of the
window is digital silence (F-18). This is exactly why F-18 recommended
padding with real ambience (O13-style mixing) rather than silence: it closes
the duration shortcut and the silence-padding shortcut with the same fix,
rather than trading one confound for a smaller one.

**DC offset (+6.4%) is unexplained and should be watched, not yet acted on.**
It is small relative to duration, but larger than the codec proxy, and is a
plausible route to `source`-identifiability (different recording equipment
can leave different DC bias) independent of anything already covered by
D-01/D-16. Flagged for the same "watch it" position bandwidth is now in.

**Lesson reinforced (F-22, again).** The combined probe was framed as
"closing the list" — the honest framing is that it *tested* the list. Three
of four features came back weak to negligible. The fourth was the largest
confound in the entire investigation. A probe series is done when every
plausible feature has been tested, not when the results happen to be small.

**Status:** confirmed. Remedy already specified (D-01's fixed-length
windowing); not yet applied to the corpus. **56.4% is the "before" number** —
re-run §2.4g after notebook 02 implements windowing; it should fall to
~33.8%. `silence_ratio`'s residual lift should be watched separately and
closed by real-audio padding (F-18), not by windowing alone.

---

### F-26 · `freesound_ambience` is label-contaminated, and it holds African ambience nobody counted

*2026-09-16* — found by actually reading the folder's own metadata catalogue
instead of repeating "90% Belize" from an earlier note

`data/acoustic/freesound_ambience/meta/catalog_expanded.json` carries a
descriptive `name`, `duration` and `license` for all **2,996 files (55.3
hours)**. Nobody had read it. Two separate things fall out.

**1. Threat-class audio is sitting inside the `ambience` class.**

| Content | Files | Duration | Why it matters |
|---|---:|---:|---|
| vehicle | **234** | 3.0 h | `threat_map` says vehicle -> **threat, track and intercept** |
| human_voice | 29 | 0.9 h | `threat_map` says human_voice -> **threat, verify authorisation** |
| chainsaw | 3 | ~0 h | `threat_map` says chainsaw -> **threat, investigate** |
| **gunshot** | **1** | ~0 h | `An AK-47 being shot // distinctive metallic kalashnikov-esque report` |

Under the current folder-level label policy every one of these is labelled
`ambience`, whose verdict is **`normal`**. The corpus therefore teaches, as
ground truth, that an AK-47 firing is a normal background sound requiring no
action. That single file is the clearest case, but the 234 vehicle files are
the bigger training signal.

**The nuance that decides the remedy.** Most of the 234 are not dedicated
vehicle recordings — they are genuine field ambience *containing* distant
traffic: `Windy field ambience with insects and distant traffic`,
`Wind Mistral_Medium_Dry Grass_Crickets_Distant traffic`. They are not
mislabelled so much as **single-labelled**, and the clip genuinely contains
two classes at once.

**This is exactly the case D-07 chose sigmoid multi-label output for.** A clip
holding wind, crickets and a distant engine should score high on `ambience`
*and* `vehicle` simultaneously, because both are true. The defect is not the
audio, it is the one-label-per-folder policy applied to it.

**2. African ambience exists on disk and was never counted.**

F-07 recorded that `ambience` contains "almost no Tsavo". True, but the
stronger claim that it is ~90% Belize rainforest overlooked **20 African
recordings, 0.4 hours**, already present:

```
African bush in Mali. Some birds and light wind.        115.5 s
Wind in the African bush (Mali)                         108.0 s
Cows herd walking at night in the African bush (Mali)   170.7 s
Night in the Serengeti with elephant rumble              29.0 s   <- East African savanna
Uganda village at night                                  78.1 s
AMB Outside Night Time Suburban Area South Africa       140.5 s
South Africa - St. Lucia Forest & Bird Ambience          59.9 s
Rumble of the rain in Africa during the rain season      59.1 s
```

0.4 hours is not a solution to F-07 — D-08's mining of the 2,033 GBIF Tsavo
recordings remains the real fix. But "the corpus contains no African ambience"
was wrong, and the Serengeti recording in particular is the same broad
ecosystem as Tsavo.

**3. A licensing constraint that has to reach the thesis.**

| Licence | Files |
|---|---:|
| CC0 (public domain) | 1,367 |
| CC BY (attribution) | 1,272 |
| **CC BY-NC (non-commercial)** | **346** |
| Sampling+ | 11 |

**346 files are non-commercial-only.** Any model trained on them inherits that
restriction. This needs either an attribution appendix, or exclusion of the
NC subset, decided deliberately rather than discovered at submission.

**Status:** confirmed by reading the catalogue. Remedy in **D-21**.

---

### D-21 · Re-label `freesound_ambience` from its catalogue, not its folder

*2026-09-16* — remedies F-26

**1. Use the catalogue as a label source, not the folder name.** Every file has
a human-written `name`. Notebook 02 parses it and assigns **multi-label**
targets, which is what D-07's sigmoid head already expects:

```python
# a clip can be BOTH, and usually is
"Windy field ambience with insects and distant traffic"
    -> ambience: 1, vehicle: 1
```

**2. Quarantine, do not silently delete, the hard cases.** The AK-47 file and
the three chainsaw files are genuine threat-class audio. Two defensible
options, and the choice must be recorded:

- **promote** them into their true class, which adds a *second source* for
  `chainsaw` and would make leave-one-source-out (D-13) runnable for a class
  that currently cannot support it (F-04); or
- **exclude** them, on the grounds that four files cannot be validated by
  listening at scale and a wrong positive label is worse than a missing one.

**Preference: promote the 3 chainsaw files, exclude the single gunshot.**
Chainsaw gains a second rig, which is structurally valuable. One gunshot file
adds nothing to a class that already has 12,236 files, and a mislabelled
positive in a threat class is the costlier error.

**3. The 234 vehicle-bearing ambience clips are an asset, not a liability.**
They are real recordings of an engine at distance, mixed into real
environmental background — which is precisely the deployment condition O13's
augmentation tries to synthesise. Multi-labelled, they become the most
realistic `vehicle` training data in the corpus, and they give `vehicle` a
**second source**, which ESC-50 alone cannot provide (F-04).

**4. Record the licence split.** Tag every record with its licence in the
manifest so the NC subset can be filtered on demand, and so the attribution
list can be generated rather than reconstructed later.

**Expected effect on the rig baseline.** `freesound_ambience` currently counts
as a single-class rig (2,996 files, `ambience`), which inflates the 86.9%
figure. Re-labelling makes it multi-class, and it is the third-largest rig in
the corpus — so this should *lower* the honest baseline, in the same way the
Katsis pairing and ESC-50 do (F-16, F-21).

**Status:** agreed, to be implemented in notebook 02 before splitting.

---

### F-27 · The `chainsaw` gap is closable, and the fix ships with event onsets

*2026-09-17* — searched Zenodo, GitHub, Kaggle, IEEE DataPort and the
ecoacoustics literature for the two gaps the inventory named

**Acquired: Zenodo 5824433**, *A dataset of environmental audio recordings
containing chainsaw events* (Stefanakis & Astaras, 2022).

| | |
|---|---|
| Licence | **CC-BY-4.0** — attribution required, no NC clause |
| Size | 454 MB |
| Contents | 9 `.wav` + 9 `.TextGrid`, **8 unique recordings** (see below) |
| Format | 8 kHz WAV, Cornell SWIFT ARUs |
| Location | Rodopi Mountain-Range National Park, Greece, 2018–2019 |
| Access | open, no registration |
| Code | <https://github.com/spl-icsforth/An-open-access-system-for-long-range-chainsaw-sound-detection> (MIT, pretrained models included) |

**Why this matters more than nine files suggests.** These are long environmental
recordings, not clips, and every chainsaw event inside them carries a
**human-annotated onset** in the paired TextGrid. That is the only source in
this entire corpus that ships exact event times, and it is precisely what F-05's
onset-aware windowing needs — everywhere else the positives are weakly labelled.

**It is field audio, which ESC-50 is not.** `esc50_chainsaw`'s 80 clips are
curated close-range recordings. This is a chainsaw heard *across a forest*,
attenuated through vegetation, mixed with wind and birdsong. Together they give
`chainsaw` a **second, genuinely different rig**, which makes leave-one-
source-out (D-13) runnable for a class that could not support it (F-04).

**The published dataset contains a duplicate, found by checksum.**

```
RP3_0h30_to1h20.wav   md5:6bbce1d8e1c513af5a3e272a428c6255
RP6_0h30_to1h20.wav   md5:6bbce1d8e1c513af5a3e272a428c6255   <- byte-identical
RP3_0h30_to1h20.TextGrid  md5:bb82f28b510c9f952937817f6fcf6bf0
RP6_0h30_to1h20.TextGrid  md5:bb82f28b510c9f952937817f6fcf6bf0   <- also identical
```

The same 48.2 MB recording is published twice under two names. **8 unique
recordings, not 9.** Counting both would inflate the corpus and, far worse,
could place the same audio in train *and* test. This is a published, peer-
reviewed dataset — a useful reminder that D-04's dedup is not defensive
paranoia about our own handling, but a guard against defects in sources we did
not create.

**Caveat: 8 kHz**, below the 16 kHz ingest target (D-01), so it enters as a
band-limited source under **D-03** — train-only, never in reported test
numbers, the same treatment `katsis_*` and `swahili_callcenter` already get.

**What the search did NOT find: Tsavo ambience.** No open Kenyan-savanna
soundscape corpus exists. Closest candidates were Kibale NP Uganda (tropical
forest, availability unconfirmed) and BioSoundSCape (fynbos, wrong biome). The
shortfall against `DATA_REQUIREMENTS.md`'s stated **20–50 h minimum of Tsavo
ambience** therefore stands, and cannot be closed by acquisition. The remedy
remains D-08 plus scoping the thesis claim to *Kenyan* rather than *Tsavo*
ambience, with the residual domain gap stated explicitly.

**Measured yield, after parsing the TextGrids and excluding the duplicate:**

| | |
|---|---:|
| Unique recordings | 8 |
| Total span | **7.92 h** |
| Discrete chainsaw events | **535** |
| Labelled chainsaw audio | **18.1 min** |
| Labelled non-event audio | **7.61 h** |
| 3.0 s windows from chainsaw | ~362 |
| 3.0 s windows from ambience | ~9,132 |

**This roughly quadruples the chainsaw class and triples its duration.**
`esc50_chainsaw` is 80 clips totalling 6.7 minutes; Rodopi adds 18.1 minutes
across **535 distinct events** recorded at varying distances and conditions.
Event diversity matters more than the minute count: 535 separate onsets is far
more variation than 80 curated clips of a saw held near a microphone.

**Average event length is ~2 s**, shorter than the 3.0 s window (D-01), so
onset-centred windowing (F-05) is not optional here — a naive fixed grid would
split most events across two windows and label both partially.

**The 7.61 h of non-event audio is the second prize.** It is real ARU forest
background from the same deployment, which makes `chainsaw_rodopi` a genuine
**two-class rig** and therefore *lowers* the rig baseline (F-16, F-21). It is
Greek temperate forest, not Kenyan savanna, so it does not address F-07 — but
as matched-condition negatives for the chainsaw positives it is exactly the
structure the Katsis pairing provides for gunshots.

**Status:** acquired, checksum-verified, TextGrids parsed and measured into
`data/acoustic/chainsaw_rodopi/`. All 18 files downloaded, 0 failures. Fetch
script: `notebooks/fetch_chainsaw_rodopi.py`. Candidate search recorded in
`notebooks/CANDIDATE_DATASETS.md`.

---

### D-22 · Rodopi enters as a train-only rig; FSC22 waits for dedup

*2026-09-17* — implements F-27, and defers a tempting but risky second source

**1. Rodopi joins the corpus as `chainsaw_rodopi`, train-only.**

- **Drop the duplicate**: keep `RP3_0h30_to1h20`, exclude `RP6_0h30_to1h20`.
  Record the exclusion rather than silently deleting the file.
- **Band-limited (D-03)**: 8 kHz, so train-only. It may not appear in any
  reported test number.
- **Parse the TextGrids** to extract chainsaw onsets. Praat TextGrid is a plain
  text interval format; no Praat install is needed to read it. These onsets
  drive F-05's onset-aware windowing for this source.
- **Mine the negatives too.** Each recording is mostly *not* chainsaw. The
  non-event stretches are real forest ambience from a genuine ARU deployment,
  which makes this a **two-class rig** — chainsaw *and* ambience — exactly the
  structural property that lowers the rig baseline (F-16, F-21). Do this in the
  same pass as D-08's silence mining.

**2. The detector becomes a third-party benchmark, not our model.**

The authors' MIT-licensed repository ships pretrained models and was evaluated
on precisely this data. That allows a comparison no internal ablation can give:
*"on the authors' own evaluation set, our dual-backbone classifier scored X
against their published system's Y."* A third-party baseline is materially
stronger than comparing our configs only against each other, and it slots into
the same protocol as D-20's `raw_spectrogram_baseline`.

**Honest limits on that comparison.** Their training data was never released, so
we cannot verify what their model saw, and their system targets a single class
where ours targets seven. Report it as an external reference point, not as a
like-for-like contest.

**3. FSC22 is deferred, deliberately, until dedup exists.**

FSC22 (2,025 clips, 27 classes, covering chainsaw, axe, handsaw, generator and
vehicle) would hit three thin classes at once. It is **not** taken now:

- It was **built from Freesound audio**, and `freesound_ambience` is 2,996
  Freesound files. Overlap is likely, and FSC22 renames everything to
  `<class>_<n>.wav`, so **filename matching cannot detect it**. Only D-04's
  decoded-audio hashing can.
- Its **licence could not be verified** — Kaggle and MDPI both block automated
  fetching. An unresolvable licensing question is not worth introducing into a
  thesis corpus.
- The clips it would add to `chainsaw` are the same *curated close-range* kind
  we already have 80 of. Rodopi adds the kind we lack.

**Sequence when it is revisited:** check the licence by hand → download to
`data/acoustic/_staging/` where the survey cannot see it → run D-04 dedup
against `freesound_ambience` → only then decide which classes to promote.

**Status:** Rodopi agreed and acquired; ingest rules to be implemented in
notebook 02. FSC22 deferred pending dedup, not rejected.

---

### D-23 · Rig-stratified balanced sampling, over a decode-once cache

*2026-09-17* — settles how notebook 02 handles a 64,359-file corpus

**The framing matters: this is a correctness decision first, a compute
decision second.** It would be easy to present sampling as a concession to a
slow machine. It is not.

**The corpus is roughly 70:1 imbalanced, and was 376:1 before F-27.**

| Class | Files |
|---|---:|
| `ambience` | 31,192 |
| `human_voice` | 29,439 (after Luhya) |
| `gunshot` | 12,236 |
| `animal_normal` | 11,703 |
| `chainsaw` | ~445 |
| `vehicle` | 314 |
| `animal_distress` | ~290 |

Trained on those proportions, the cheapest way for a model to reduce its loss
is to predict `ambience` and ignore every rare class, because the rare classes
contribute almost nothing to the objective. **Balancing is therefore required
for the model to learn the threat classes at all**; the reduction in compute is
a side effect, not the motivation.

---

**1. Cap each class, and stratify the draw by rig and by recording.**

```
for class in classes:
    for rig in rigs supplying that class:        # spread across rigs
        for recording in rig:                    # spread across recordings
            take N windows
```

The stratification is the part that earns its place. Drawing 2,500 `ambience`
windows uniformly would take roughly 90% of them from `katsis_background`
(28,195 Belize files), reproducing F-07's problem inside the sample itself.
Stratifying by rig forces Tsavo, Congo, Freesound and Rodopi to appear.

**Cap: ~2,500 clips per class**, giving ~17,500 total.

**Every clip of every rare class is used.** `chainsaw`, `vehicle` and
`animal_distress` all sit below the cap, so sampling discards nothing from
them — it only removes surplus from classes that have far too much.

---

**2. Decode once, cache to disk, never decode again.**

The expensive operation is decoding and resampling, not windowing. It runs once:

```
raw audio -> decode + resample 16 kHz + mono + window 3.0 s + normalise -> .npy
             hours, ONE TIME                                                seconds to reload
```

One 3 s clip at 16 kHz is 48,000 float32 = 192 KB, so ~17,500 clips is about
**3.4 GB cached**. Afterwards every probe, augmentation test and ablation reads
from cache in seconds. This mirrors the pattern `acoustic/ablation.py` already
specifies for frozen-backbone embeddings, and is what makes testing seven
ablation configs cheap rather than seven times expensive.

---

**3. Process in resumable batches, holding nothing large in memory.**

Not a theoretical concern on this machine: `pq.read_table()` on ESC-50 already
failed with `ArrowMemoryError` at 0.44 GB free RAM, and the fix was streaming
in 50-row batches. The same discipline applies here — write each batch to disk
as it completes, skip clips already cached, and never materialise the corpus.

---

**What must be stated in the thesis.** The sampling cap, the rig-stratified
draw, and the fact that headline numbers come from the balanced set rather than
the raw corpus. The unused ~46,000 files are not deleted; the manifest records
them, and the full corpus remains available for a confirmation run once the
pipeline is settled.

**Status:** agreed, to be implemented in notebook 02.

---

### F-28 · The remedies verified — and a probe that was asking two questions

*2026-09-17* — notebook 02 §7, the before/after that D-01 and D-16 existed for

**Headline: the two shortcuts notebook 01 measured are closed.**

| Feature family | Before (nb 01) | After preparation | Verdict |
|---|---:|---:|---|
| **LEVEL** (`rms`, `dbfs`) | part of 43.4% | **−0.0% vs chance** | **CLOSED** — D-16 |
| **duration** | **56.4%** (+22.6%) | **CONSTANT** | **removed by construction** — D-01 |
| DC offset | part of 57.2% | +2.1% | **CLOSED** |
| padding (`silence_ratio`) | part of 57.2% | +6.6% | reduced 3x, residual |
| codec (`spectral_flatness`) | part of 57.2% | +7.4% | halved, residual |
| SHAPE (`crest`, `peak`) | — | +13.8% | **expected, not a confound** |

**Proof the contract is applied, not merely written:**

```
rms       = 0.0500 +/- 0.0000   in every one of 7 classes
duration  = 3.0    +/- 0.0      in every one of 7 classes
```

Zero variance is a stronger result than a reduced number. The features were not
weakened, they were **removed by construction** — nothing can be predicted from
a column identical in every clip.

---

**The verification's own first verdict was wrong, and the way it was wrong is
the finding.**

The first run reported `NOT FIXED` for loudness at +12.3% over chance, while
the per-class table alongside it showed `rms = 0.0500 +/- 0.0000`. Both could
not be true. The probe had grouped four features as one "loudness family":

| Feature | What it measures once RMS is fixed |
|---|---|
| `rms`, `dbfs` | **level** — set by the recording chain. A confound. |
| `crest`, `peak` | **shape** — set by the sound source. Genuine content. |

At identical RMS, mean peak is 0.837 for `gunshot` against 0.305 for
`human_voice`. That is not a recording artefact — **a gunshot is impulsive and
speech is not**, and a classifier should use it. Calling it a shortcut is like
calling "has a beak" a shortcut for birds.

**Lesson, and it generalises past this project:** a probe over a bundle of
features cannot distinguish a removed confound from legitimate signal that
happens to live in the same bundle. Probe families must be split along the
*causal* line — what the recording chain controls versus what the source
controls — not along convenience. Grouped probes can mis-score a remedy in
either direction.

---

**Two real bugs the split probe then exposed.**

**1. F-18's remedy was written but never wired up (+22.7%).** `window_fixed()`
accepted an `ambience_pool` argument and `prepare_clip()` never passed one, so
its `None` default silently fell through to zero-padding — the exact behaviour
F-18 warned against. `silence_ratio` alone predicted class at +22.7% over
chance.

Building a real ambience pool and passing it cut that to **+6.6%**.

> *Explicit is better than implicit.* A default argument that quietly does the
> wrong thing is worse than no default: the remedy appeared complete in review
> and was absent in execution. Nothing in the code said so; only the probe did.

**2. DC offset was never addressed (+9.5%).** A constant offset is a trace of
the recording chain, and RMS normalisation **scales** a signal without
**shifting** it. Subtracting the mean — one line — took it to +2.1%, closed.

---

**What remains open, honestly.**

- **padding +6.6%.** Reduced threefold but not gone. Short clips are now mixed
  into real ambience rather than silence, yet the mixture is still faintly
  detectable. Worth one more pass: vary the mixing gain, and randomise where in
  the window the event sits.
- **codec +7.4%.** Halved as a side effect of DC removal and normalisation.
  Closing it properly would mean re-encoding the whole corpus through one codec,
  or adding codec augmentation. Neither is free, and at +7.4% it is the smallest
  remaining leak.
- **SHAPE +13.8%** is not open. It is the model using acoustics, which is the
  point.

**Status:** D-01 and D-16 verified closed with before/after evidence. DC
closed. Padding and codec reduced, residual documented rather than rounded
away.

---

### F-29 · Every remedy implemented, and the two bugs that surfaced doing it

*2026-09-18* — notebook 02 rebuilt end to end after C-04 found four remedies
documented as done and absent from the code

**Every class can now support leave-one-source-out.** That was true for four
classes this morning and is true for seven now:

| Class | Files | Rigs before | Rigs after | D-13 runnable |
|---|---:|---:|---:|---|
| `gunshot` | 12,236 | 4 | 4 | yes |
| `ambience` | 32,202 | 3 | **6** | yes |
| `human_voice` | 29,468 | 3 | 4 | yes |
| `animal_normal` | 11,409 | 4 | 4 | yes |
| `chainsaw` | **618** | **1** | **3** | **yes** — was blocked |
| `vehicle` | **314** | **1** | **2** | **yes** — was blocked |
| `animal_distress` | 292 | 2 | 2 | yes |

**The rig baseline finally fell.** It had risen twice and been reported as a
negative result both times:

```
notebook 01, full corpus         86.9%
after Luhya, balanced sample     91.2%     <- worse
after D-08 mining, balanced      84.0%     <- below the starting point
```

D-08 converted `gbif_tsavo` and `xenocanto` from single-class to multi-class by
mining the quiet stretches between animal calls, and Rodopi's non-event spans
did the same for `rodopi_aru`. Three exploitable rigs became protective.
Class imbalance fell from **110:1 to 8.6:1**.

**Probe state after preparation** (chance 22.5%):

| Family | Lift | Reading |
|---|---:|---|
| LEVEL (`rms`, `dbfs`) | **+0.1%** | **CLOSED** — D-16 |
| duration | **CONSTANT** | **removed by construction** — D-01 |
| DC offset | **+0.8%** | **CLOSED** |
| SHAPE (`crest`, `peak`) | +10.7% | genuine acoustic content |
| sparsity (`silence_ratio`) | +10.4% | partly genuine — see below |
| codec (`spectral_flatness`) | +8.3% | open, smallest remaining |

---

**Two bugs surfaced, both invisible until a check was made to speak.**

**1. A silent `except` hid a NameError for three runs.**

D-08 mining returned zero spans. The obvious reading was that the threshold was
wrong, so the threshold logic was rewritten — twice. It was never the problem.
The loop carried `except Exception: continue`, so the actual cause printed
nothing and the cell reported a tidy `0 spans from 150 files`.

Replacing `continue` with a counted, named error gave the answer immediately:

```
0 spans | 0 too short | 150 failed to load
   150x NameError
```

`load_mono_16k()` is defined in §4. The mining runs in §2.8. **The function did
not exist yet.** An ordering bug, not a tuning one.

**This project has cited F-17 — *"ingest must count and report skipped files,
never swallow them"* — repeatedly, and then wrote a loop that swallows.** The
lesson is not that exceptions should be logged; it is that a check which cannot
report failure will report success instead, and that reading is worse than no
check at all. The loader now lives in §1 with the other shared helpers.

**2. Dedup caught a defect in the code that prepares the data, not the data.**

The first clean run dropped **182 exact duplicates**, all of them Rodopi
recordings matching *themselves*:

```
[exact] RP14_10h5m_to_10h30m.wav == RP14_10h5m_to_10h30m.wav
```

`prepare_clip()` decoded the first 30 s of a file and then windowed around an
onset that could be 45 minutes in. Every late event clamped to the same final
window and produced byte-identical audio. A Rodopi recording runs up to four
hours; the fix is to **seek to the onset** rather than read from zero.

**D-04 exists to find duplicate recordings in the corpus. It found a bug in the
pipeline instead** — and that is the stronger argument for keeping it: a check
written against one failure mode caught a different one nobody had thought of.
After the fix, 182 dropped to **2**, and those two are genuine cross-source
matches between ESC-50 and Freesound — the same overlap predicted for FSC22
(D-21), now observed in data already held.

---

**One reclassification, flagged rather than quietly made.**

`silence_ratio` was originally scored as a pure padding artefact. It is not:
it measures **temporal sparsity**, and a gunshot genuinely is a brief burst
inside an otherwise quiet window while steady ambience is not. It is relabelled
*partly genuine*, the same distinction as the level/shape split in F-28.

**This is exactly the move someone would make to flatter a result**, so it is
recorded as a judgement rather than a measurement. The justification rests on
the acoustics, not on convenience, and it should be challenged if the reasoning
does not hold.

---

**Still open, unrounded.**

- **codec +8.3%.** Would need re-encoding the corpus through one codec, or codec
  augmentation. Smallest remaining leak, lowest priority.
- **Tsavo ambience: 815 windows, 0.68 h mined** (396 from `gbif_tsavo_sounds`,
  419 from `xenocanto_kenya`, 300 files sampled, 4 failed to load) against
  `DATA_REQUIREMENTS.md`'s 20–50 h minimum — roughly **3% of it**. Narrowed,
  not closed. Full detail in F-30. Scope the thesis claim to *Kenyan* ambience
  with the Tsavo subset identified (F-07).
- **`vietnam_gunshot`, 4,365 rows still `MIXED`.** Only 87 are clean Vietnamese
  (F-13); isolating them for D-15's cross-domain fold is outstanding.
- **Scale.** 3,000 of 11,224 balanced clips prepared. The pipeline is settled,
  so a full run is now only time.

**Status:** all four C-04 remedies implemented and measured. D-01, D-16 and DC
removal verified closed with before/after evidence.

---

### F-30 · D-08 mining yield, measured

*2026-09-18* — the numbers behind “mining works now”

After the ordering bug was fixed (F-29), mining the quiet stretches between
animal calls produced:

| Source | Files sampled | Spans mined | Too short | Failed to load |
|---|---:|---:|---:|---:|
| `gbif_tsavo_sounds` | 150 | **396** | 1 | 3 (`NoBackendError`) |
| `xenocanto_kenya` | 150 | **419** | 0 | 1 (`NoBackendError`) |
| **total** | 300 | **815** | 1 | 4 |

**815 windows × 3.0 s = 0.68 hours** of regional ambience.

**Against the requirement.** `DATA_REQUIREMENTS.md` states a minimum viable
**20–50 hours of Tsavo ambience**, with 200+ hours as strong. 0.68 h is
**roughly 3% of the minimum**.

**This does not close F-07 and must not be presented as if it does.** What it
achieves is structural rather than volumetric:

- `gbif_tsavo` goes from `animal_normal` only to `animal_normal + ambience`
- `xenocanto` goes from `animal_normal` only to `animal_normal + ambience`
- `ambience` rises from 3 rigs to **6**

Those conversions are what pulled the balanced rig baseline from 91.2% to
**84.0%**, below notebook 01's 86.9% for the first time. The value of D-08 here
is that it removes two free wins for a shortcut, not that it supplies the hours
the requirement asks for.

**Scaling it further is possible but bounded.** Only 150 files per source were
sampled, out of 2,033 GBIF and 9,063 Xeno-Canto. Mining all of them at 3 spans
each would give roughly 33,000 windows ≈ **27 h** — which would meet the
minimum on paper. But the GBIF recordings total only 11.7 h *including* the
calls, so 27 h of distinct 3 s windows cannot be extracted from them without
heavy overlap. **The realistic ceiling is a few hours, not twenty.**

**The four `NoBackendError` failures** are the same missing-decoder family as
F-17. They are counted and named here rather than swallowed, which is the only
reason they are visible at all.

**Status:** mining implemented and measured. F-07 narrowed, not closed. The
thesis claim must be scoped to *Kenyan* ambience with the Tsavo subset
identified, and the shortfall against the stated requirement declared.

---

### F-31 · Full-scale preparation run — what worked, and the one remedy that did not

*2026-09-18* — notebook 02 at full scale, 11,224 clips, all five outstanding
remedies applied

**Corpus after preparation:**

| Class | Files | Rigs before | Rigs after | D-13 runnable |
|---|---:|---:|---:|---|
| `gunshot` | 12,323 | 4 | **5** | yes |
| `ambience` | **36,974** | 3 | **7** | yes |
| `human_voice` | 29,468 | 3 | 4 | yes |
| `animal_normal` | 11,409 | 4 | 4 | yes |
| `chainsaw` | 618 | 1 | 3 | yes |
| `vehicle` | 314 | 1 | 2 | yes |
| `animal_distress` | 292 | 2 | 2 | yes |

**The rig baseline fell below its starting point.**

```
notebook 01, full corpus     86.9%
full corpus now              86.0%
BALANCED SAMPLE              83.7%   <- the figure to quote
within train only            85.5%
```

**Probe state, 11,220 prepared clips, chance 22.3%:**

| Family | Lift | Verdict |
|---|---:|---|
| LEVEL (`rms`, `dbfs`) | **+0.0%** | **CLOSED** |
| duration | **CONSTANT** | **removed by construction** |
| DC offset | **+0.3%** | **CLOSED** |
| SHAPE (`crest`, `peak`) | +13.4% | genuine acoustic content |
| sparsity (`silence_ratio`) | +10.2% | mixed; +5.5% survives on unpadded clips |
| codec (`spectral_flatness`) | **+9.1%** | **NOT CLOSED — see below** |

> **These are the 2026-09-18 run's figures.** The re-run after D-29 gives
> DC **+0.0%**, SHAPE **+13.6%**, sparsity **+10.7%**, codec **+9.0%** —
> the same conclusions, moved by the split change and by dropping one silent
> clip. Quote the current numbers from `NOTEBOOK_02_HANDOFF.md`; this table
> stays as the record of that run.

---

**Vietnam resolved after sitting unused for the whole project (F-13, D-15).**

```
imagesvietnamunbalanced_clips/{train,valid,test}/gunshot/  =  87
imagesvietnamunbalanced_clips/{train,valid,test}/noise/    = 642
other subfolders (Belize-contaminated)                     = 3,636  EXCLUDED
```

**87 matches the count F-13 reached independently**, which is a useful check that
the right folder was identified rather than a plausible-looking one.

The **642 `noise` clips were never counted by anyone**. They are Vietnamese
field background — not merely a second *rig* for `ambience` but a second
**region**, which every other ambience source lacks.

**D-08 mining scaled from 150 to 900 files per source:**

| Source | Spans | Too short | Failed |
|---|---:|---:|---:|
| `gbif_tsavo_sounds` | 2,455 | 9 | 7 |
| `xenocanto_kenya` | 2,490 | 7 | 1 |
| **total** | **4,945** | | |

**4.12 h**, up from 0.68 h. Still **~20% of the stated 20–50 h minimum**, and the
ceiling remains arithmetic: GBIF holds 11.7 h including the calls.

---

**The codec remedy did not work, and the reason is structural.**

A uniform MP3 round-trip was added so that every clip would carry identical
encoder artefacts, on the same logic as D-01 resampling everything to 16 kHz.
It demonstrably alters the signal — on synthetic input, spectral flatness moves
from 0.563 to 0.120. But the leak did not move:

```
before the round-trip    +8.3%
after the round-trip     +9.1%
```

**Re-encoding cannot remove artefacts that are already baked in.** A clip that
arrived as a low-bitrate MP3 has already lost the information the encoder
discarded; passing it through a second encoder *adds* a new layer on top rather
than erasing the first. The original codec's fingerprint survives.

**This is a real limit, not a tuning failure.** Options, none free:

1. **Accept and declare it.** +9.1% is the smallest remaining leak. Report it
   as a known confound and state that format correlates with source.
2. **Degrade far harder** — re-encode at a low bitrate so the new artefacts
   dominate the old. This damages the fine spectral detail `animal_normal` and
   `animal_distress` depend on, and BirdNET exists precisely for that detail.
3. **Codec augmentation instead** — randomly re-encode during training so the
   model cannot rely on any one signature. Does not remove the leak from the
   corpus, but stops the model exploiting it.

**Recommended: option 3, with option 1 as the reported position.** Option 2
trades a measured 9.1% confound for unmeasured damage to two classes.

**The round-trip is currently left ON.** It is controlled by `APPLY_CODEC`, so
the comparison can be run both ways before the thesis commits to a position.

---

**Three bugs, all of them ordering problems.**

**1. `audioread` caches its backend scan at import time.** `ensure_ffmpeg()` ran
in §4; `librosa` was imported in §1. By the time ffmpeg reached `PATH`,
audioread had already concluded none existed — so **81 `.m4a` files failed**,
every one of them in `animal_distress`, the thinnest class in the corpus.

Moving the provisioning into setup took failures from **81 to 4**, and those
four are `bad length`, not decode errors.

**2. The codec round-trip introduced its own DC offset.** `remove_dc` ran
*before* the encoder and only `normalise_rms` ran after — which scales without
recentring. DC went from +0.8% back up to **+5.0%**. Adding `remove_dc` after
the round-trip returned it to **+0.3%**.

**3. Cached clips from an earlier run were silently reused.** The first
full-scale run reported `cached: 0, skipped: 11,143`, so the probe numbers came
from audio prepared under a *different* contract. Clearing the cache before a
contract change is now mandatory, not optional — a cache keyed on path and
window index cannot know the recipe changed.

**Status:** four of five remedies verified. Codec remedy ineffective for a
structural reason, documented rather than retried.

---

### F-34 · The source datasets were built for easier questions than this one

*2026-09-20* — prompted by: *"the people using the same dataset had no issue, what were they using?"*

---

A reasonable objection: ESC-50 gives `chainsaw` 40 clips and people publish on
it. Rodopi detects chainsaws from 8 recordings. Why is this corpus "thin"
when the same data was sufficient for everyone who produced it?

**Because they were answering different questions.**

| Dataset | Its question | Its train/test relationship |
|---|---|---|
| **ESC-50** | *does architecture A beat architecture B?* — a **benchmark**: 2,000 clips, 50 classes, **40 each** | both halves drawn from the same 2,000 curated clips |
| **Katsis** | *gunshot or not, in Belize, on an AudioMoth?* | same device, same forest, both sides |
| **Rodopi** | *long-range chainsaw detection in Rodopi NP* — it is in the repository name | same forest, same recorders |
| **Nieves-Acaron / Kaggle** | firearm variety for firearm-sound research | controlled recordings |

Nobody deploys ESC-50. It is a measuring stick for comparing architectures,
and **40 clips per class is entirely adequate for that**.

---

**The structural difference.**

```
THEM   train and test drawn from the SAME recordings, equipment and place
       -> "does it work on more of what it has already seen?"

US     train on Belize, Greece, Freesound
       test on Kenya, on 8 kHz, on a region never seen in training
       -> "does it work on something genuinely new?"
```

Rodopi's system detects chainsaws in Rodopi, and its 8 recordings are enough
for that. This project needs chainsaws detected in **Tsavo bushland** —
different vegetation, humidity, microphone, distance. The same 8 recordings
support far less once the question moves.

---

**The corpus is not too small. It is too narrow.**

```
chainsaw   618 clips     <- not a small number
           3 rigs        <- the actual constraint
           1 rig testable after D-03
```

618 clips from 618 different forests would be a strong dataset. 618 clips from
3 recording setups tells you about 3 recording setups. **Count is not the
binding constraint; diversity of recording conditions is** — which is also
why DEF-5 concluded that adding `katsis_background`'s other 27,000 clips would
not help. More clips from one AudioMoth teach the AudioMoth.

---

**A methodological note worth carrying into the write-up.**

A random train/test split does not control for recording setup. Split any of
these corpora at random and clips from the same session land on both sides, so
the reported figure is partly measuring *"can it recognise this recording
session"*.

That is precisely what the rig baseline measures here, and why it is **83.3%**
rather than the tautological 100% a folder-level split would give (C-09).

> **This is not a weakness to apologise for.** Measuring the gap honestly —
> rig baseline, leave-one-source-out (D-13), `test_bandlimited` (D-31),
> `test_crossdomain` (D-24) — is most of what separates a thesis from a
> benchmark run. The sufficiency of a dataset is a property of the **question**,
> not of the dataset.

---

### F-33 · The test set contains no 8 kHz audio, so it is cleaner than deployment

*2026-09-19* — found by checking rig composition after D-29 fixed the split

---

D-29 made the split usable, and that made something visible that the broken
split had been hiding. Checking which **rigs** appear in each split:

```
rig                  train  calib   test
katsis_audiomoth      1064      0      0   <- TRAIN ONLY
rodopi_aru             729      0      0   <- TRAIN ONLY
swahili_callcenter       6      0      0   <- TRAIN ONLY
congo_elp                1      0      0   <- TRAIN ONLY
                      ----
                      1800  = exactly the band-limited count
```

**This is not a defect. It is D-03 working exactly as specified** —
band-limited sources are train-only and must not enter the reported test
split. The four rigs above are all 8 kHz.

**The consequence was never written down:**

> **Every number this project reports is measured on 16 kHz+ audio** —
> Xeno-Canto, GBIF, Luhya, Freesound, Kaggle, ESC-50. The deployment target is
> an **AudioMoth**, which is what Katsis and Rodopi *are*. The test set is
> therefore cleaner than anything the field will produce, and the gap between
> the reported number and the deployed number is **unmeasured**.

This is the mirror image of the codec finding. D-03 protects the headline
figure from being inflated by band-limiting; in doing so it makes that figure
unrepresentative of the condition the system is built for. **Both halves are
true and only one was recorded.**

---

**A second consequence, specific to `chainsaw`.**

```
chainsaw  train  568   3 rigs: rodopi 535, esc50 31, freesound 2
          calib   25   2 rigs: esc50 24, freesound 1
          test    25   1 rig : esc50 25          <- single source
```

Every other class draws test clips from **2 to 4 rigs**. `chainsaw` draws from
one. Its 83 testable clips are 80 ESC-50 plus 3 Freesound, because Rodopi —
the only genuine *field* chainsaw source in the corpus — is 8 kHz and
therefore train-only.

So the reported `chainsaw` score answers *"can it detect a curated,
close-range ESC-50 chainsaw recording"*, not *"can it detect a chainsaw heard
across a forest through vegetation"*, which is the deployment condition and
precisely why Rodopi was acquired (F-27, D-22).

---

**Proposed remedy: a fourth split, following D-24's precedent.**

D-24 resolved an identical collision — two correct rules meeting on the same
clips — by creating a third split rather than bending either rule. The same
move works here:

```
test_bandlimited    held-out Katsis and Rodopi recordings
                    never trained on
                    reported SEPARATELY from the headline test split
                    answers: "what happens on AudioMoth-quality audio?"
```

**What this buys:**

- the headline figure stays clean under D-03, unchanged;
- the deployment-realistic figure is **measured instead of guessed**;
- `chainsaw` gains a field-recorded test set, which is the only way to check
  whether Rodopi's 535 clips taught anything that transfers;
- the difference between the two numbers becomes a *reportable finding* —
  "performance degrades by X when the audio is band-limited" is a result, and
  a useful one for anyone planning a real deployment.

**Cost:** one re-run of notebook 02. No audio is reprocessed.

> **The pattern, for the third time.** D-03 (F-33), D-05 (D-29) and D-21
> (DEF-2) were all rules that were correct in isolation and had an unstated
> consequence. None of them was wrong. Each needed one line measuring what it
> actually did to the data. **A rule is not validated by being right; it is
> validated by measuring its effect.**

**Status:** open, recorded as DEF-9 and DEF-10 in `docs/DEFECT_REGISTER.md`.
Not blocking — the corpus is usable today, and this improves what can be
claimed about it.

---

### F-32 · The crossfade was blunting the feature it protects, and splits leaked across labels

*2026-09-19* — the last two fixable failures, plus the bug found chasing them

---

**1. A 10 ms crossfade on a 1 ms event.**

F-18's padding remedy mixes short clips into real ambience, and a crossfade was
added to remove the click at the splice. The ramp was **10 ms**.

**A gunshot reaches peak in roughly 1 ms.** That attack transient is its single
most identifying feature — it is what separates a gunshot from a car door or a
branch snapping. A 10 ms ramp is **ten times longer than the thing it was
smoothing away**.

Worse, only clips shorter than 3.0 s are padded, and **77.5% of those are
`gunshot`** — almost all from `kaggle_firearms58`'s 1,450 half-second clips. So
the fade would have blunted *one gunshot source* while leaving
`katsis_gunshot`, `nieves_acaron` and `kaggle_gunshot_general` sharp.

**That is a new confound traded for an old one**, and a worse trade: the
original padding artefact was detectable but harmless to the signal, while this
would have damaged the signal itself.

**Fixed: 2 ms.** Long enough to remove the click, short enough to leave the
attack intact.

**The general point.** A remedy that touches only part of a class creates
exactly the kind of source-identifiable difference the remedies exist to
remove. **Before applying any transform, ask which rows it will actually
touch** — if the answer is "one source", it is a confound generator, not a fix.

---

**2. Splits leaked because one file can carry two labels.**

Splitting was per row and per class. Two separate things break that:

- **D-08 mining and the Rodopi events cut several windows from one recording.**
  Those windows share a microphone, a session and a background. They are not
  independent samples, and D-04 cannot catch the leak because the audio
  genuinely differs.
- **D-21's multi-label explosion puts one file in two classes.** A Freesound
  clip containing wind and a distant engine appears once as `ambience` and once
  as `vehicle`. Splitting per class put **the same audio in train under one
  label and test under the other**.

The assertion added alongside the fix caught it immediately:

```
[FAIL] 9 recordings appear in more than one split
```

**Fixed by assigning one split per recording, globally**, before any class
logic runs. Now: **9,707 recordings, none straddling.**

> **A fix created this.** D-21 was correct — those clips genuinely are two
> things — but making a row appear twice broke an assumption the splitter had
> never had to state: *one path, one split*. Assumptions that were true by
> accident fail silently when the data shape changes.

---

**3. A dropped line that took three runs to find.**

Rewriting `assign_splits` for recording-level splitting removed the line that
*creates* the timestamp column, while leaving the code that sorts by it:

```
AttributeError: 'DataFrameGroupBy' object has no attribute 'mtime'
```

It took three runs to see, because the failing output was being sent to
`/dev/null` — **the same mistake this file has now recorded four times**
(F-17, F-29, C-04, and here). The pattern is not carelessness about logging; it
is that a hidden error looks exactly like a clean run until something else
contradicts it.

**The run that found it wrote the log to a file instead.** The error was
obvious within seconds of actually reading it.

---

**Verified state after all three fixes**, chance 22.3%:

| Family | Lift | Verdict |
|---|---:|---|
| LEVEL | −0.3% | CLOSED |
| duration | CONSTANT | removed by construction |
| DC offset | +0.3% | CLOSED |
| SHAPE | +13.6% | genuine |
| sparsity | +10.7% | mixed, +5.5% genuine |
| codec | +9.1% | declared, structurally unfixable |

```
9,707 recordings, none straddling
[PASS] no leakage detected
0 errors, 0 unexecuted cells
```

**Status:** all fixed and verified. Notebook 02 complete.

---


## Decisions

### D-01 · Normalisation contract
*2026-09-14*

Every clip, from every source, is reduced to the same shape before it reaches a
model. This is what makes 15 heterogeneous corpora trainable as one set.

```
decode → resample to 16 kHz → average to mono → window to 3.0 s
       → NORMALISE LOUDNESS (D-16)  → 48,000 float32 samples
```

**Amplitude was missing from this contract until 2026-09-15.** The omission is
what allowed F-19: rate, channels and duration were standardised while loudness
was not, leaving a 15x spread across sources for a model to exploit.

Resampling must be **identical across sources**. Mixed resampling methods leave
per-source artefacts, which is F-02 by another route.

`config.yaml: acoustic.sample_rate = 16000`, `clip_seconds = 3.0`.

**Status:** agreed. To be promoted into `acoustic/ingest.py`.

---

### D-02 · Band-limit augmentation on all classes
*2026-09-14* — remedy for F-03. Briefly marked mandatory by F-15, then returned to **recommended** by the measurement in C-03. Independently motivated by distance attenuation.

Randomly low-pass a fraction of clips from **every** class during training:

```python
def random_bandlimit(y, sr, p=0.3):
    if np.random.rand() > p:
        return y
    cutoff = np.random.choice([3000, 4000, 6000, 8000])
    sos = scipy.signal.butter(8, cutoff, "lowpass", fs=sr, output="sos")
    return scipy.signal.sosfilt(sos, y).astype(np.float32)
```

Once every class sometimes arrives band-limited, bandwidth predicts nothing and
the F-03 shortcut is dead by construction.

**This is more than a patch.** Air absorbs high frequencies faster than low ones,
so a gunshot **2 km away is genuinely band-limited** by the time it reaches a
sensor: the crack becomes a thud. The corpus is almost entirely close-range
recordings, so without this augmentation the classifier is tuned for gunshots at
50 m and will miss them at distance. That is the actual deployment condition, and
it is exactly what the S5 acoustic-propagation engine models, so the augmentation
keeps the Tier A classifier and the simulation physically consistent.

**Rejected alternative:** low-passing the entire corpus to 4 kHz so all classes
match. It equalises the classes but discards the high-frequency transient content
that makes a gunshot detectable at all.

**Status:** agreed, not yet implemented.

---

### D-03 · Band-limited sources are train-only
*2026-09-14*

```python
BAND_LIMITED = {"swahili_callcenter"}
df.loc[df.source.isin(BAND_LIMITED), "split"] = "train"
```

Keeps a known confound out of every reported number. One line, do it regardless
of what else is done.

Pairs with **D-13**, leave-one-source-out, which turns the same weakness into a
measured result rather than a caveat.

**Status:** agreed, not yet implemented.

---

### D-04 · Dedup hashes decoded audio, not file bytes
*2026-09-14*

The same recording saved as 44.1 kHz WAV in one corpus and 16 kHz FLAC in another
has completely different bytes but identical content. Byte hashing would miss it,
and the duplicate would land in train *and* test.

Two passes: SHA-1 of the decoded, resampled, quantised samples for exact matches,
plus a coarse quantised energy-envelope fingerprint for near matches (re-encodes,
trims, gain changes).

**Dedup runs before splitting, always.** Reversing that order silently inflates
every number that follows.

**Status:** prototyped in notebook 02.

---

### D-05 · Calibration split is held out chronologically
*2026-09-14*

Calibration takes the **latest** clips per class, not a random sample, and is
never trained on. Calibration is what makes "0.8 means 0.8" true; training on it
makes the calibration a lie. Chronological holdout also measures calibration
under mild distribution shift rather than on a reshuffle of the same session.

**Status:** prototyped in notebook 02.

---

### D-06 · The remedies and the download fix different problems
*2026-09-14*

Question raised: do the D-02, D-03 and D-13 remedies make the Common Voice
download unnecessary? **No.** They address two separate failures.

| | Problem | Fixed by |
|---|---|---|
| 1 | The model can *cheat* — bandwidth alone identifies `human_voice` | **D-02 augmentation** (plus D-03, D-13) |
| 2 | The model has never *seen* full-band speech | **only the download** |

After D-02 the shortcut is gone, so the model is forced to learn what speech
actually sounds like. But the only speech it has is telephone-band, so it learns
*speech below 4 kHz*. An AudioMoth in the field records full-band, where the
upper half of a voice spectrum carries most of the consonant energy. The model
would be genuinely blind to half the signal it will meet.

**Priority, given `human_voice` is a secondary class and gunshot is the core claim:**

- **D-02 and D-03 are do-regardless.** D-03 is one line. D-02 is justified on its
  own terms by distance attenuation and would be worth implementing even if the
  speech class were deleted entirely.
- **The download is required only if `human_voice` is to be a working class.**
  The honest alternative is to drop `human_voice` from `config.yaml` alongside
  `vehicle` and `chainsaw` (F-04) and ship a four-class model, stating why.
- **D-13 is reporting discipline**, do it when writing up.

**Status:** agreed. Download pending.

---

### D-07 · Sigmoid per-class output, not softmax
*2026-09-14* — resolves F-06

Six independent binary detectors instead of one six-way vote:

```
"gunshot present?"       → 0.83
"vehicle present?"       → 0.02
"chainsaw present?"      → 0.01
"human_voice present?"   → 0.04
"animal_call present?"   → 0.71   ← both can score high
"ambience present?"      → 0.95   ← at once, correctly
```

Each class gets its own sigmoid output rather than sharing a softmax. Fusion
only reads `p_acoustic = P(gunshot present)`; the other five outputs are
available as auxiliary context but nothing downstream depends on them summing
to anything.

This also means training data should not be "clean" isolated clips — O13's
audio-grounded augmentation (real gunshot mixed into real Kenyan ambience and
animal calls) is not just a realism nicety, it is what teaches the model that
a positive detection co-occurs with everything else in the scene, rather than
appearing in isolation the way most of the raw source clips do.

**Status:** agreed. To be reflected in `acoustic/train.py`'s head architecture
(sigmoid activation, binary cross-entropy per class, not `softmax` +
categorical cross-entropy) when it moves out of prototype.

---

### D-08 · Build a real Tsavo ambience set from data already on disk
*2026-09-14* — remedies F-07 and F-08

1. **Bring the 2,033 GBIF Tsavo recordings into the acoustic corpus.** Already
   downloaded and verified; needs a path move (or symlink) and an entry in the
   label policy.
2. **Extract the low-energy segments** from those recordings, and from
   `xenocanto_kenya`, as genuine Tsavo and Kenyan ambience. The quiet stretches
   between vocalisations are real field background, which is what the class
   actually needs.
3. **Reclassify the role of `katsis_background`.** It remains valuable as
   *same-rig negatives for the Katsis gunshots* — matched recording conditions
   are its real contribution, see F-02 — but it must not be treated as "what
   Tsavo sounds like."
4. **Document the residual domain gap** and report ambience performance split by
   provenance (Tsavo, Kenya-wide, Belize, global) rather than pooled.

**Status:** agreed, not yet implemented.

---

### D-09 · Reconcile the class list with the blueprint taxonomy
*2026-09-14* — resolves F-10, supersedes the flat six-class list

**Trained from audio, independent sigmoids (D-07):**

| # | Class | Role |
|---|---|---|
| 1 | `gunshot` | human-origin threat |
| 2 | `vehicle` | human-origin threat |
| 3 | `chainsaw` | human-origin threat |
| 4 | `human_voice` | human-origin threat |
| 5 | `animal_distress` | indirect threat evidence |
| 6 | `animal_normal` | predator-prey and contact calls, **explicitly not a threat** |
| 7 | `ambience` | baseline material |

**Rule-based, no training required:**

| # | Detector | Method |
|---|---|---|
| 8 | `silence_anomaly` | energy drop against a rolling per-sensor, per-hour baseline |
| 9 | `unknown_anomaly` | all seven sigmoids low, so the sound matches nothing known |

**`p_acoustic` is redefined** as the probability that a *human-origin* sound is
present, combining classes 1 to 4 (noisy-OR or max), rather than
`P(gunshot)` alone. The specific triggering class is carried in the alert
object, because the ranger response to a chainsaw differs from the response to
a gunshot.

**`unknown_anomaly` is nearly free given D-07.** Because the head uses sigmoid
rather than softmax, an unfamiliar sound produces low scores across every class
instead of being forced into a bucket. That is open-world behaviour already,
and it routes naturally to `ABSTAIN`.

**Splitting `animal_call`** into `animal_distress` and `animal_normal` restores
the blueprint's distinction and is the class-level answer to "is this commotion
a human interruption or ordinary animal activity." Note the honest limit: an
alarm call does not encode its own cause. Attributing the cause requires
co-occurrence with a human-origin detection, which is a fusion-layer job, not a
classifier job.

**Status:** **IMPLEMENTED 2026-09-14** in `config.yaml`. Seven classes, sigmoid
head, `threat_map`, `risk_aggregation: noisy_or` over the four human-origin
classes, and both rule detectors are now declared in config. Still to build:
the code that reads them.

---

### D-10 · Build everything, including the previously-optional items
*2026-09-14* — researcher direction

O16 (autoencoder + CLAP zero-shot), O19 (silence anomaly) and O22
(weather-adjusted confidence) are **promoted from optional Phase 9 to core
Phase 2**. The optional label reflected novelty status and time, not
difficulty.

Also now implemented in `config.yaml` rather than merely proposed:

- 7 classes with `animal_call` split into `animal_distress` / `animal_normal`
- `head_activation: sigmoid`, `loss: binary_crossentropy` (D-07)
- `threat_map` assigning each class a verdict: threat / threat_evidence / normal
- `risk_aggregation: noisy_or` over `[gunshot, vehicle, chainsaw, human_voice]`,
  so **`p_acoustic` is P(human-origin sound present), not P(gunshot)**
- `rule_detectors` for silence and unknown anomaly, neither needing training
- `augmentation` block covering band-limit (D-02) and real-audio mixing (O13)
- `weather_adjusted_confidence` (O22) reading CHIRPS
- `open_world` block for the autoencoder and CLAP (O16)

**Effort:** roughly 5 to 6 weeks for the full Phase 2, against about 2 as
previously scoped. Full dependency-ordered table in `docs/ROADMAP.md`,
"Phase 2 scope expansion".

**Framing constraint carried forward:** O16 is an established technique
(BioLingual, and a Microsoft Research paper benchmarking CLAP on gunshots). It
ships as implemented capability, never as a contribution.

**Scope risk, recorded once and not repeated:** Phases 4 to 8 hold the actual
thesis claims. Items 10 and 11 in the build table are the detachable ones if
the calendar tightens; O19 still covers anomaly detection without them.

**Status:** config declared; implementation is the Phase 2 work itself.

---

---

### D-11 · Dual backbone, early fusion, with late fusion as fallback
*2026-09-14*

**Not specified anywhere before this date.** `docs/ARCHITECTURE.md` drew two
arrows into `p_acoustic` without saying how they combined.

**What the two backbones are:**

| | YAMNet | BirdNET |
|---|---|---|
| Pretrained on | AudioSet, ~2M clips, 521 general sound classes | ~6,000 bird and wildlife species |
| Strong at | gunshots, engines, machinery, speech | animal vocalisations in fine detail |
| Blind spot | coarse on species and call type | has never heard a gunshot or a chainsaw |

**Why two is principled rather than arbitrary:** their strengths partition the
class list almost exactly along the `threat_map` split.

```
gunshot, vehicle, chainsaw, human_voice   ->  YAMNet's domain (human-origin)
animal_distress, animal_normal            ->  BirdNET's domain (biological)
ambience                                  ->  both contribute
```

Neither backbone alone covers the taxonomy.

**Decision: early fusion.** Concatenate the two 1024-d embeddings into 2048
and train one head. It is the only option that can learn *cross-backbone
interactions* such as "BirdNET says distress AND YAMNet says gunshot", which
is precisely the co-occurrence the blueprint describes as hard to explain as
anything other than active poaching. Late fusion combines only at the output,
after that interaction has already been discarded.

**Fallback:** `late_mean` if concatenation overfits. 2048 features on roughly
20,000 examples is a wide input.

**Rejected as the default:** per-class routing. It looks principled but
hard-codes an assumption the ablation has not tested. If BirdNET turns out to
be good at chainsaws, routing has already thrown that away. It stays in the
ablation as a config, just not as the default.

**Status:** agreed, declared in `config.yaml: acoustic.backbone_fusion`.

---

### D-12 · R3 expands to six configurations with a selection protocol
*2026-09-14*

Rather than choosing a fusion method by argument, all of them are measured.

| Config | Head input | Tests |
|---|---|---|
| `yamnet_only` | 1024 | general-audio baseline |
| `birdnet_only` | 1024 | bioacoustic baseline |
| `early_concat` | 2048 | cross-backbone interactions |
| `late_mean` | 2 x 7 scores, averaged | independent votes |
| `late_learned` | 2 x 7 scores, weighted | learned vote weights |
| `per_class` | class-dependent | routing to the "home" backbone |

**Why this is affordable:** the backbones are frozen, so embeddings are
computed **once** over the corpus and cached. Each config then trains only a
small head, seconds per run. Six configs cost barely more than three.

**Protocol, to avoid selecting on the test set:**

1. Train every config on **train**
2. Compare and choose the winner on **calib**
3. Report the winner once on **test**
4. Five seeds per config; if configs differ by less than seed standard
   deviation, report **"no significant difference"**, never a winner

**Compute cost is reported as a first-class metric**, not a footnote. Dual
backbone inference costs roughly 2x single. On a battery-powered AudioMoth a
1% accuracy gain at double the energy may be the wrong engineering choice, so
`inference_ms_per_clip` and `model_size_mb` sit beside PR-AUC for every config.

**This strengthens the S3 claim.** Instead of "dual-backbone helps", the
finding becomes a comparative study of five fusion architectures across two
pretrained backbones, with cost. Anyone building a multi-backbone audio system
faces exactly this choice, so the result is useful beyond this thesis. A
negative result, that no fused config beats the better single backbone, is
still reported as the finding.

**Status:** agreed, declared in `config.yaml: acoustic.ablation` and in the
contract of `acoustic/ablation.py`.

---

### D-13 · Leave-one-source-out evaluation
*2026-09-14* — the fourth remedy, and it addresses three findings at once

Train with one source held out entirely, then test on it. This is the direct
measurement of whether the model learned the **sound** or the **recording**.

| Held out | Answers |
|---|---|
| `swahili_callcenter` | did it learn *speech*, or just *"nothing above 4 kHz"*? (F-03) |
| `katsis_gunshot` | did it learn *gunshots*, or the Katsis AudioMoth's hiss? (F-02) |
| `katsis_background` | did it learn *ambience*, or Belizean rainforest specifically? (F-07) |

**Why it deserves its own entry rather than a line inside D-03:** it is the
only one of the four remedies that *measures* the problem instead of
suppressing it. D-02 makes the shortcut unusable, D-03 keeps the confound out
of reported numbers, the download removes the cause — but only this one tells
you whether any of that worked.

**It also converts a weakness into a result.** "Speech detection holds at
X when the only speech source is withheld" is a robustness finding worth
reporting. Without it, the band-limiting issue stays a caveat in the
limitations section.

**Protocol:** report per-source performance always, never only the pooled
number. Pooled accuracy hides exactly the failure this is designed to catch.

**Status:** agreed, not yet implemented.

---

### D-14 · Full-band Swahili is the primary fix, with no substitute
*2026-09-14* — remedy 1 of 4 for F-03

Common Voice clips are recorded at **32 or 48 kHz**. Once `human_voice` is fed
mostly by full-band audio, bandwidth stops being a reliable cue for that class,
because the basis for the F-03 shortcut is removed from the data itself rather
than masked.

**This is the primary fix and there is no substitute for it.** The other three
remedies each do something real, but none puts full-band speech in front of the
model:

- **D-02** makes the shortcut unusable, but the model still only ever hears
  telephone-band speech, so it learns *speech below 4 kHz*
- **D-03** keeps the confound out of reported numbers, but changes nothing about
  what was learned
- **D-13** measures the damage, but does not repair it

An AudioMoth records full-band, and the upper half of a voice spectrum carries
most of the consonant energy. Without remedy 1 the model is blind to half the
signal it will actually meet.

**The honest alternative**, if the download does not happen: drop `human_voice`
from `config.yaml` alongside `vehicle` and `chainsaw` (F-04) and ship a model
with fewer classes, stating why. That is defensible. Shipping a speech class
trained only on 8 kHz telephone audio, without saying so, is not.

**Status:** two datasets selected on Mozilla Data Collective, download pending
terms acceptance. See the acquisition log.

### D-15 · R1 redesigned as leave-one-corpus-out
*2026-09-14* — remedies the n=87 problem in F-13

**The constraint is real and cannot be engineered away.** Checking whether more
Vietnamese clips could be recovered from the contaminated subset: 86 of the 87
pure-Vietnam gunshots also appear in the mixed Vietnam+Belize folder, and the
remaining 511 in that folder are Belize by elimination. So the mixed folder *is*
separable, but separating it yields no additional Vietnamese audio. **87 is all
the Vietnamese gunshots that exist here.**

*(Useful side effect: those 511 identified Belize clips are additional Belize
training material.)*

**The redesign.** R1 was framed as "train Belize, test Vietnam", but the
question it actually asks is:

> Does the model learn *gunshots*, or does it learn *recording conditions*?

Vietnam was only one way to ask that. There are five gunshot corpora, each from
different equipment and settings, so the experiment becomes **five held-out
domain tests instead of one**:

| Fold | Train on | Test on | n (test gunshots) |
|---|---|---|---:|
| 1 | Nieves, Kaggle58, KaggleGen, Vietnam | **Katsis** | 7,787 |
| 2 | Katsis, Kaggle58, KaggleGen, Vietnam | **Nieves-Acaron** | 2,148 |
| 3 | Katsis, Nieves, KaggleGen, Vietnam | **Kaggle firearms58** | 1,450 |
| 4 | Katsis, Nieves, Kaggle58, Vietnam | **Kaggle general** | 851 |
| 5 | Katsis, Nieves, Kaggle58, KaggleGen | **Vietnam (pure only)** | 87 |

**Why this is stronger than the original design:**

1. **Five results rather than one.** Consistency across five held-out domains is
   far better evidence of genuine transfer than a single country pair.
2. **Four folds have healthy sample sizes.** The n=87 fold becomes one weak data
   point among five rather than the entire experiment.
3. **It uses only data already on disk.** No new acquisition.
4. **It is a better thesis claim.** "Performance across five held-out recording
   domains" beats "we tested one country pair", and it is exactly the question a
   reviewer would ask about deployment in a sixth, unseen domain: Tsavo.
5. **It doubles as the F-02 shortcut test.** If the model has learned recording
   fingerprints rather than gunshots, every held-out fold collapses, and that is
   visible immediately.

**Constraints that carry over:**

- **Fold 5 must use `imagesvietnamunbalanced_clips` only.** The mixed subset
  contains Belize clips, so testing on it after training on Belize proves
  nothing (F-13).
- **Report confidence intervals on every fold**, and state n=87 plainly for
  fold 5. A wide interval honestly reported is a result; a confident-sounding
  number from 87 samples is not.
- Reuse the D-12 protocol: cached embeddings, so five folds cost little more
  than one.

**Status:** agreed, declared in `config.yaml: acoustic.cross_domain`.

### D-16 · Per-clip loudness normalisation, plus random gain augmentation
*2026-09-15* — remedy for F-19

**Two measures, both standard practice, applied together.**

**1. Normalise every clip to a common loudness before the model sees it.**

```python
def normalise(y, target_rms=0.05):
    rms = np.sqrt(np.mean(y ** 2))
    return y * (target_rms / (rms + 1e-9)) if rms > 0 else y
```

This removes absolute loudness as a usable feature, exactly as resampling
removes sample rate. It goes in `acoustic/ingest.py` alongside the D-01
normalisation contract, which currently specifies rate, channels and duration
but says nothing about amplitude. **That omission is what allowed F-19.**

**2. Random gain augmentation on top.**

```python
def random_gain(y, db_range=(-20, +6)):
    return y * (10 ** (np.random.uniform(*db_range) / 20))
```

Normalisation alone standardises the corpus but leaves the model with no
experience of varying levels. Random gain teaches invariance to level and, like
band-limiting (D-02), it models the real deployment condition: the same event
arrives at very different amplitudes depending on range.

**Verification:** re-run the loudness probe on normalised audio. It should fall
to chance. Record both numbers, before and after — **43.4% against 33.8%
chance** is the "before" (notebook 01 §2.4f, post-unblock, 6 classes, 960
clips). Two earlier figures (56.4%, 59.7%) are superseded: they were measured
on a 4-class corpus missing `vehicle` and `chainsaw`. See the table at F-19,
and quote corpus composition alongside the number (F-22).

**Interaction with D-02 and O13.** Distance attenuates high frequencies *and*
reduces amplitude. Band-limiting without gain reduction models half the effect.
Applied together they approximate genuine distance attenuation, which is also
what the S5 propagation engine simulates, keeping the classifier and the
simulation physically consistent.

**Caveat to carry into evaluation.** Loudness is not *purely* nuisance: a
near-field gunshot genuinely is loud. Normalisation discards that signal along
with the confound. This is accepted deliberately, because the signal is
unreliable in deployment (it encodes distance, not class) while the confound is
systematic. Note it in the thesis rather than leaving it implicit.

**Status:** agreed, to be implemented in notebook 02 and `acoustic/ingest.py`.

---

### D-17 · ESC-50 category mapping, and what is deliberately excluded

*2026-09-15* — implements the remedy for F-04

ESC-50 is 2,000 clips across 50 everyday-sound categories, 40 clips each, 5
seconds each, distributed as two Parquet tables with the WAV bytes held in an
`audio` column. Notebook 01 §2.0b decodes only the categories that map to a
declared class:

| ACUMEN class | ESC-50 categories | Rationale |
|---|---|---|
| `chainsaw` | `chainsaw`, `hand_saw` | both are logging; the hand saw is the quiet manual case a chainsaw-only detector would miss |
| `vehicle` | `engine`, `car_horn` | ground vehicles, which is what "unauthorised vehicle in a no-drive zone" means operationally |

**Deliberately excluded, with reasons, because silent omissions become
questions in a viva:**

- **`airplane`, `helicopter`** — aircraft have a very different spectral
  signature from a ground engine. Folding them into `vehicle` would teach the
  class to fire on overflights, **including anti-poaching aircraft**, which
  inverts the alert's meaning.
- **`train`** — tempting, because the Mombasa–Nairobi railway crosses Tsavo.
  But it is a distinct, predictable, recurring sound that deserves its own
  treatment rather than being smuggled into a threat class.
- **`siren`** — emergency services, not a poaching indicator.

**A structural benefit worth claiming.** ESC-50 supplies **two classes from one
corpus**, so it behaves like the Katsis AudioMoth pairing (F-02): recognising
"this is ESC-50" tells a model nothing about the label, which *lowers* the
rig-level baseline rather than raising it.

**Status:** implemented and verified in notebook 01 §2.0b. 160 clips on disk.

---

### D-18 · Provision `ffmpeg` from the notebook, not from the machine

*2026-09-15* — implements the remedy for F-17

`libsndfile` has no AAC support and librosa's `audioread` fallback shells out
to **ffmpeg**, a separate program rather than a Python package. A manual system
install was attempted and **silently did not land** — `winget list` reported no
package present, and a recursive search of the user profile, Program Files,
chocolatey and scoop found no binary.

**Decision: the notebook provisions its own ffmpeg.** `imageio-ffmpeg` ships a
static build as a wheel; §2.0a copies it to a stable `tools/ffmpeg/ffmpeg.exe`
and prepends that directory to `PATH`. The stable filename matters because
`audioread` searches `PATH` for the literal name `ffmpeg`, and the wheel names
its binary after platform and version.

**Why this is the better engineering answer, not just the expedient one.** A
manual system install is invisible to anyone re-running the work and cannot be
version-checked from the repository. Provisioning inside the notebook makes the
dependency explicit, reproducible on a clean machine, and subject to the same
review as a pinned library. An ffmpeg already on `PATH` still wins, so a real
system install is respected where one exists.

**The verification is the point.** The cell decodes actual `.m4a` files and
reports how many succeeded. "The binary exists" is not the claim that matters;
"the format decodes" is. `tools/` is git-ignored — the binary is provisioned,
never committed.

**Status:** implemented and verified. 68/68 `.m4a` files readable.

---


### D-20 · A no-backbone ablation arm, instead of a custom-trained encoder

*2026-09-15* — response to an external proposal to replace YAMNet/BirdNET
with a domain-specific encoder trained from scratch

**The proposal, fairly stated.** Keep the six-config ablation as baselines and
add a seventh arm: a model whose acoustic representation is learned from this
project's own data rather than reused from a general-purpose pretrained
network — log-mel spectrogram in, a trainable encoder, then the classifier.
Framed as testing *"does a domain-specific representation beat generic
pretrained ones, particularly under cross-location and cross-device
conditions."* That is a legitimate research question, and the framing —
baselines plus a proposed arm, not a replacement — is sound methodology in the
abstract.

**Why it does not fit this project's actual data, stated concretely rather
than as a general objection.** The proposal's own worked example assumes a
dataset shaped like a planned field-collection campaign: multiple forests,
multiple recording devices, multiple balanced sub-datasets, so that
cross-location and cross-device splits are meaningful. This corpus is not
that. `chainsaw` and `vehicle` are 80 clips from **one** source (F-04);
`human_voice` was six clips until §2.0c (F-03); several rigs are single-class
(F-16, F-21). A from-scratch encoder has far more free parameters than the
current thin classifier head, hunting for *any* separating signal — including
which recording booth produced a clip. More capacity trained on thin,
single-source data does not reduce that risk, it increases it. Concretely:
YAMNet already heard thousands of real chainsaws before this project existed;
an encoder trained fresh on 80 ESC-50 clips has heard one recording booth's
worth. The classes where data is thinnest are exactly the classes where this
proposal is riskiest, which inverts its own "more rigorous" framing.

**Time cost, stated plainly.** Building and debugging a working encoder,
guarding it against overfitting to recording conditions, and running the
cross-splits described is weeks of work, not a config change — layered onto a
thesis that already carries three architecture tiers, nine MLOps levels
mapped against them, a full simulation environment, and fifteen objectives
reconciled against all of it. Notebook 02 has not been rebuilt yet.

**Decision: take the cheap 90% of the idea's value, decline the expensive
10%.** Add a seventh ablation arm that needs no pretrained backbone at all —
a small classifier over raw log-mel spectrograms directly:

```yaml
ablation:
  configs:
    - {name: yamnet_only,          backbones: [yamnet],          fusion: none}
    - {name: birdnet_only,         backbones: [birdnet],         fusion: none}
    - {name: early_concat,         backbones: [yamnet, birdnet], fusion: early}
    - {name: late_mean,            backbones: [yamnet, birdnet], fusion: late_mean}
    - {name: late_learned,         backbones: [yamnet, birdnet], fusion: late_learned}
    - {name: per_class,            backbones: [yamnet, birdnet], fusion: per_class_routing}
    - {name: raw_spectrogram_baseline, backbones: [],            fusion: none}
```

This slots into D-12's existing protocol (`select_on: calib`, `report_on:
test`, five seeds) unchanged, needs no fine-tuning of a large model, and needs
no new field data. It answers the *inverse* of the original proposal's
question, and does so honestly at this project's actual data scale: **is
transfer learning from a general-purpose backbone necessary here, or would a
model trained purely on this corpus do as well?** On thin, single-source
classes it is expected to do *worse* than the frozen-backbone configs, and
demonstrating that empirically is a legitimate, citable result — "we tested
whether transfer learning was necessary at this data scale, and it
demonstrably was" — rather than an assumed justification for the existing
design.

**Implementation note.** `acoustic/ablation.py:compute_embeddings` currently
takes one `backbone: str` and returns a cached embedding array; a `backbones:
[]` config has no backbone to embed with; and instead computes a fixed-size
log-mel spectrogram (or a small trainable conv stack over it) directly from
the audio, cached the same way. This needs a code path, not just a config
entry — flagged here so it is not overlooked when `compute_embeddings` is
implemented.

**Deferred, not declined.** A genuinely domain-specific encoder, fine-tuned or
trained from scratch, belongs in **Future Work**, tied explicitly to "once a
dedicated field-collection campaign across multiple locations and devices
exists" — which is honest about why it was not attempted now, and costs a
paragraph rather than a second thesis.

**Status:** agreed. Seventh ablation arm added to `config.yaml`; the
`compute_embeddings` code path for it is not yet implemented.

---
### D-24 · Cross-domain clips get their own split, because D-03 and D-15 collide

*2026-09-18* — raised by a leakage assertion failing, not by review

**The conflict.** Two rules written weeks apart, each sound on its own:

| Rule | Requires | Protects |
|---|---|---|
| **D-03** | band-limited (8 kHz) audio is **train-only** | the headline test metric is not earned on telephone-band audio the deployed sensor will never hear |
| **D-15** | the Vietnamese clips are **test-only** | the cross-region experiment stays valid; training on them destroys the only question they answer |

**Vietnam is 8 kHz *and* the cross-region corpus**, so both rules apply to the
same 547 clips and demand opposite placements. The run stopped with:

```
[FAIL] D-03 VIOLATED: 547 band-limited clips outside train
D-15: 547 test-only clips, all confined to the test split
```

**Neither rule is wrong.** They were written for different purposes and neither
anticipated the other. Nothing in the prose would have surfaced this — the
contradiction only exists once both are code acting on the same rows.

**Resolution: a third split, `test_crossdomain`.**

- never trained on → **D-15 satisfied**
- never pooled into the reported test figure → **D-03 satisfied**
- reported as its own cross-region evaluation, which is what R1 asks for anyway

```
split            calib  test  test_crossdomain  train
gunshot            270   270                87   1869
ambience           206   206               460   1618
```

**Why not simply overrule one.** Overruling D-03 would let 8 kHz Vietnamese
audio into the headline number. Overruling D-15 would put the cross-region test
corpus into training. Both are silent failures that would look like success.

**The general lesson.** Two independently reasonable constraints can be jointly
unsatisfiable, and the collision is invisible until they operate on shared data.
**This is the argument for assertions over warnings**: a warning in a 67-cell
notebook scrolls past, and 547 clips of the wrong audio would have entered the
reported test metric with nobody the wiser.

**Status:** implemented and asserted. `test_crossdomain` is excluded from
ordinary split assignment and checked in §6.1.

---

### D-25 · Add Perch 2.0 and BEATs-bio as measured arms, not assumed upgrades

*2026-09-18* — both newer than BirdNET and plausibly better for the animal
classes, but each carries a constraint the current pair does not

**Why look at all.** `animal_normal` (11,409 files) and `animal_distress` (292)
are carried almost entirely by BirdNET, which is why it is in the stack. Two
models released since are candidates:

| | Perch 2.0 | BEATs-bio |
|---|---|---|
| Source | Google Research, 2025 | Earth Species Project |
| Hugging Face | `cgeorgiaw/Perch` | `EarthSpeciesProject/esp-aves2-sl-beats-bio` |
| Architecture | EfficientNet-B3 | BEATs, post-trained on bioacoustics |
| Species | **~15,000** (BirdNET ~6,000) | n/a — encoder only |
| Embedding | 1536-d | 768-d |
| **Licence** | **Apache-2.0** | **CC-BY-NC-SA-4.0** |
| Input | **32 kHz, 5.0 s** | 16 kHz, variable |

---

**Constraint 1 — Perch does not fit the D-01 contract.**

D-01 fixes every clip at **16 kHz / 3.0 s**. Perch expects **32 kHz / 5.0 s**.

Upsampling 16 kHz to 32 kHz does not restore the discarded band; it only
satisfies the input shape while feeding the model silence above 8 kHz — in a
frequency range where bird calls carry much of their information, and which is
the reason to prefer Perch in the first place.

**Doing this properly means a second cache** at 32 kHz / 5.0 s built from the
original files, roughly **3.3x the size per clip** of the existing one. That is
a real cost and should be paid deliberately, not discovered mid-experiment.

**Constraint 2 — BEATs-bio is CC-BY-NC-SA-4.0.**

Non-commercial is already present in this project (346 Freesound files, and the
Kenyan Swahili corpus). **Share-alike is the newer problem**: it can propagate
to derivative works, and a model trained through that encoder is arguably
derivative. For a thesis this is likely acceptable; for anything deployed or
released it needs a licence review, not an assumption.

**BirdNET is also CC-BY-NC-SA-4.0**, so this adds no new restriction relative to
the current stack — but it does mean that swapping BirdNET for **Perch
(Apache-2.0)** would make the whole stack permissively licensed, which
`beats_bio` would then undo.

---

**Decision: add four arms to the D-12 ablation, measure, and let the numbers
choose.**

```yaml
- {name: perch_only,    backbones: [perch_v2],          fusion: none}
- {name: beats_only,    backbones: [beats_bio],         fusion: none}
- {name: perch_birdnet, backbones: [perch_v2, birdnet], fusion: early}
- {name: yamnet_perch,  backbones: [yamnet, perch_v2],  fusion: early}
```

This follows D-20's reasoning exactly: a newer model is a **hypothesis**, and
the existing protocol (`select_on: calib`, `report_on: test`, five seeds)
already exists to test hypotheses. Swapping BirdNET out on the strength of a
model card would be the same error as assuming dual-backbone helps.

**What would make the swap worth its costs.** Perch earns the second cache only
if it beats BirdNET on `animal_normal` and `animal_distress` by more than seed
variance. If it does not, the extra cache and the 32 kHz pipeline are pure
overhead and the finding is *"a newer, larger bioacoustic model did not help at
this data scale"* — which is a legitimate result and worth reporting either way.

**Practical entry point:** `kitzeslab/bioacoustics-model-zoo` wraps Perch and
others behind `predict` / `embed` / `train`, which avoids writing a loader per
backbone.

**Status:** declared in `config.yaml`. Not yet implemented — needs the 32 kHz
cache for Perch and the `avex` package for BEATs-bio.

---

### D-26 · Add CLAP and PANNs — one for the thin classes, one as an honest middle

*2026-09-19* — extends D-25 after checking the AudioSet leaderboard

**Context that reframes the backbone question.** Current AudioSet standings:

| Model | mAP | Note |
|---|---:|---|
| SSLAM | 0.502 | 2025, self-supervised |
| EAT / A-JEPA | 0.486 | |
| AST | 0.485 | |
| BEATs | 0.480 | |
| CLAP | 0.463 | audio-**text** |
| PANNs CNN14 | 0.431 | CNN |
| **YAMNet** | **~0.306** | not in the top ten |

**YAMNet is roughly 40% behind the leader.** That looks damning and mostly is
not, for a reason already written into `config.yaml`: *"on a battery-powered
AudioMoth a 1% accuracy gain at 2x energy may be the wrong engineering
choice."* YAMNet is MobileNet-sized; SSLAM is a large transformer. The
deployment target is a sensor on batteries in bush.

**The leaderboard also measures a different task.** 0.502 mAP over AudioSet's
527 classes with abundant data says little about seven classes where two have
under 700 clips.

---

**1. CLAP — added for a reason unrelated to its rank.**

CLAP maps audio and *text* into one space, so it classifies from a written
prompt with **no training examples**:

```
"the sound of a chainsaw cutting a tree"
"a vehicle engine idling in the distance"
```

`chainsaw` has 618 clips and `vehicle` 314 — the two thinnest trained classes.
**CLAP needs none.** It is the only candidate whose strength lines up exactly
with where this corpus is weakest.

It is also already in the plan: **O16 lists CLAP zero-shot detection** as
optional Phase 9 work. The leaderboard places it mid-table among supervised
models while needing no labels, which argues for promoting it.

`laion/clap-htsat-unfused` is **Apache-2.0** and runs through a one-line
`transformers` pipeline, so the integration cost is low.

**2. PANNs CNN14 — the realistic YAMNet replacement.**

0.431 mAP against YAMNet's ~0.306, mature, installable via `panns_inference`,
and **a CNN rather than a transformer** — which keeps it plausible for edge
deployment in a way SSLAM and EAT are not. If the ablation shows it beats
YAMNet at acceptable latency, it is a drop-in improvement.

**3. Not pursued: SSLAM, EAT, A-JEPA, BAT.**

Highest scores, but research-grade code with awkward or gated weights, large
transformers ill-suited to a battery sensor, and tuned for a task whose shape
does not match this one. Chasing the top of a leaderboard measured on a
different problem is not the same as improving this system.

---

**What this does and does not change.**

The deployed system still uses **one or two** backbones. The ablation is a
bake-off to *choose*, not a stack to run together — frozen backbones mean
embeddings are computed once and cached, so fifteen arms cost little more than
three (D-12).

**Unverified and flagged as such.** The `clap` and `panns_cnn14` entries in
`backbone_inputs` carry documented defaults for sample rate and embedding
dimension, **not** values confirmed by loading the weights. They must be
checked at implementation; recording a guess as though it were measured is the
pattern C-04 and C-06 both came from.

**Status:** declared in `config.yaml`, 15 arms total. Not implemented.

---


### D-27 · The 15-arm ablation answers two questions, and must be reported as two

*2026-09-19* — a scope decision, forced by the audit in C-07

---

**The problem.** O7 in `ROADMAP.md` reads:

> *Quantify by ablation whether the **dual-backbone** acoustic design beats
> **either single backbone**.*

That is a question about **two** backbones and has a six-arm answer. The
ablation now has **fifteen arms across six backbones**, because D-25 and D-26
added Perch 2.0, BEATs-bio, CLAP and PANNs after the AudioSet leaderboard
showed the original pairing sitting near its bottom.

**Fifteen arms is more work, not a better answer to O7.** An objective is a
promise about what will be measured. Reporting a 15-arm table under O7 answers
a question the objective did not ask, and an examiner who reads the objective
and then the results table will notice the mismatch before anything else on
the page.

**Decision: report the arms as two separate results.**

| | Arms | Answers | Written up as |
|---|---|---|---|
| **Result A** | `yamnet_only`, `birdnet_only`, `early_concat`, `late_mean`, `late_learned`, `per_class` | **O7 exactly as written** — does fusing the two chosen backbones beat either alone, and does *how* they fuse matter | O7's result |
| **Result B** | `raw_spectrogram_baseline`, `perch_only`, `beats_only`, `perch_birdnet`, `yamnet_perch`, `clap_zeroshot`, `panns_only`, `yamnet_clap`, `panns_birdnet` | **was the backbone choice itself right** — and does any pretrained backbone beat a plain spectrogram | a separate contribution, its own subsection |

**Why this is the stronger write-up, not the more modest one.**

Result B is the more interesting finding *if* it goes against the design —
"the conventional YAMNet+BirdNET pairing, which much of the conservation
acoustics literature reaches for by default, is not the best available choice"
is a publishable sentence. Folding it into O7 hides it. Keeping it separate
gives the thesis **two** findings where merging gives one blurred one.

And `raw_spectrogram_baseline` (D-20) belongs in B, not A, for a reason worth
stating: it asks whether **any** pretrained backbone earns its place. If a
plain log-mel spectrogram matches them, that is a finding about the whole
design, and it should not be buried inside a comparison between two of them.

> **The failure this avoids.** The natural move — run fifteen arms, report the
> best one, call it O7's answer — is selection over fifteen candidates
> presented as a two-way comparison. It inflates the headline number twice
> over: once by picking a winner from fifteen, and once by attributing that
> winner to an objective that specified six.

**Protocol consequences, both already in `config.yaml`:**

- Selection happens on `calib`, `test` is touched once (`select_on: calib`,
  `report_on: test`). With 15 arms this stops being hygiene and becomes load-bearing.
- **5 seeds**, and the full table reported with per-seed spread — not just the
  winner. With 15 arms, the chance that one wins on noise alone is no longer
  small, and a winner quoted without its spread is a number an examiner is
  right to distrust.
- `clap_zeroshot` trains no head and so has **zero seed variance by
  construction**. State that rather than letting it look like the most stable
  arm in the table.

---


### D-28 · Zero-pad to each backbone's window, and report the handicap it creates

*2026-09-19* — forced by D-25/D-26; the six backbones disagree about input length

---

D-01 fixed every prepared clip at **3.0 s, 16 kHz**. The six backbones do not
agree that this is the right shape:

| Backbone | wants | adaptation |
|---|---|---|
| `yamnet` | 16 kHz, 3.0 s | none |
| `birdnet` | 48 kHz, 3.0 s | resample |
| `beats_bio` | 16 kHz, variable | none |
| `panns_cnn14` | 32 kHz, variable | resample |
| `perch_v2` | 32 kHz, **5.0 s** | resample + **pad 2.0 s** |
| `clap` | 48 kHz, **10.0 s** | resample + **pad 7.0 s** |

Resampling is uncontroversial. **Padding is not**, because F-18 is exactly a
padding failure: 0.5 s Kaggle gunshots padded to 3.0 s with digital silence
taught *"short burst then silence = gunshot"*, and `silence_ratio` alone
predicted class at +22.7% over chance.

**Why that failure does not recur here.** F-18's padding was *differential* —
only short clips were padded, and **77.5% of them were `gunshot`**. The
artefact correlated with the label because the *decision to pad* correlated
with the label.

After D-01 every clip is exactly 3.0 s. Padding to 10 s gives **every clip
exactly 7 s of zeros**, in every class:

```
content ratio  = 0.30   in all 7 classes
RMS over 10 s  = 0.05 x sqrt(0.30) = 0.027   in all 7 classes
```

Constant across classes means zero information. The same argument that closed
F-25 (duration is constant, therefore cannot predict) applies unchanged.

**Decision: zero-pad, centred, and do not pad with ambience.**

Padding with real ambience was considered and rejected. It would inject Belize
or Freesound background into *every* clip of every class, including the
cross-domain Vietnam hold-out — mixing one corpus's acoustics into another
corpus's test set, which is precisely what D-15 exists to prevent.

---

**The cost, which must be reported with the arm and not buried.**

CLAP sees **3 s of content in a 10 s window — 70% silence**. It was trained on
full 10 s audio, so its embedding will be partly a description of the silence.
Perch sees 60% content and is less affected.

> **This handicaps `clap_zeroshot` and `yamnet_clap` for a reason that has
> nothing to do with CLAP's ability to recognise a chainsaw.** If those arms
> lose, the finding is *"CLAP given 3 s of content in a 10 s window
> underperforms"* — **not** *"CLAP is unsuited to this task"*. Writing the
> second when only the first was measured would be a false negative dressed as
> a result.

**The unbiased alternative, deliberately not taken:** re-read each source
recording and cut a genuine 10 s window around the same onset. Methodologically
cleaner, but it abandons the cached-clip contract, re-decodes the entire corpus
per backbone, and reintroduces every path-length and codec failure notebook 02
closed. **Recorded as future work**, and as the first thing to try if CLAP's
arms underperform by a margin that matters.

**Consequence for the write-up:** the comparison is fair among
`yamnet`, `birdnet`, `beats_bio` and `panns_cnn14`, which all receive their
native input. `perch_v2` and `clap` carry a stated handicap. Do not rank all
six in one column without that footnote.

---


### D-29 · The split is stratified per class, and mtime never touches it again

*2026-09-19* — replaces D-05's chronological proxy, which was actively harmful

---

**The defect.** The split sorted recordings by file modification time and took
the newest slice for calibration. The result, on a corpus of 11,209 clips:

```
class            calib   test   xdom   train
gunshot              0      0     87    2411    <- no calibration, no in-domain test
human_voice          0     16      0    2483
animal_distress      0     85      0     207
chainsaw            80      3      0     535    <- 3 test clips
vehicle             79    205      0      29    <- 29 training clips
```

**Five of seven classes unusable.** Calibration is contribution N1, so a class
with zero calibration clips cannot deliver the thesis's central claim.

---

**Why mtime was worse than useless.**

mtime records when a corpus was **downloaded or decoded**, not when it was
recorded. Download happens in batches, and a batch is almost purely one class:

```
esc50_chainsaw / esc50_vehicle   newest   2026-09-15 11:46   <- decoded last
gbif_tsavo_sounds                         2026-09-14 16:41
xenocanto_kenya                           2026-09-04 15:00
freesound_ambience                        2026-09-04 06:39
katsis_gunshot                   oldest   2026-09-04 01:13   <- every gunshot
```

So **sorting by mtime was sorting by class.** ESC-50 was decoded last because
of the F-20 parquet memory failure, which is why `chainsaw` and `vehicle`
landed in calibration. Katsis was fetched first, which is why every `gunshot`
landed in train.

> This is not a weak signal that failed to help. It is a signal that encoded
> **exactly the variable the split must be independent of**. A random split
> would have been strictly better.

---

**Why four verified runs missed it.** Every assertion in the notebook asked
*"is anything leaking?"* — no recording in two splits, no duplicate across
splits, no cross-domain clip astray. All of them passed, and all of them were
correct. **None asked whether a class had enough rows on each side to be
usable.** A split can be perfectly leak-free and still worthless.

---

**Real capture timestamps do not exist for most of the corpus.** Measured:

```
clips whose filename carries a real capture date : 1,990 of 11,208 = 18%

ddd_luhya    100%        katsis        0%
vietnam      100%        kaggle        0%
rodopi_aru   100%        esc50         0%
congo_elp    100%        gbif_tsavo    0%
                         xenocanto     0%
```

**D-05 is therefore demoted from a requirement to a conditional:** chronological
hold-out where real capture time exists, stratified otherwise, and the notes
state which applies to which rig. Written as an unconditional requirement, it
forced the substitution of a proxy that nobody validated.

---

**The replacement algorithm.**

```
1. FORCE    Vietnam -> test_crossdomain (D-24);  band-limited -> train (D-03)
2. GROUP    one class-count vector per recording
3. TARGET   per class: 15% to calib and test, never below a floor of 25
4. ORDER    sort recordings RAREST-CLASS-FIRST
5. ASSIGN   whole recording to whichever of calib/test has the largest
            deficit on that recording's rarest class
6. ASSERT   fail the notebook if any class falls under the floor
```

**Step 4 is the step that fixes it.** One recording can carry several classes
(Rodopi gives `chainsaw` *and* `ambience`), so the classes cannot be stratified
independently — this is a grouped multi-label allocation. Assigning by volume
lets `gunshot`'s 2,498 clips fill the quota while `vehicle` takes the
leftovers, which is a milder form of the original bug. The scarcest class must
claim what it needs before the large ones are touched.

**Measured result:**

```
split            train  calib  test  test_crossdomain
ambience          1620    206   206               460
animal_distress    204     44    44                 0
animal_normal     1747    375   375                 0
chainsaw           568     25    25                 0
gunshot           1869    271   271                87
human_voice       1751    374   374                 0
vehicle            218     47    47                 0

[PASS] every class clears the floor of 25
[PASS] no leakage detected — 0 recordings straddle splits
[OK]   D-03 allows ['train', 'test_crossdomain'] — crossdomain exempt (D-24)
```

`gunshot` went from **0 calibration clips to 271**.

**The rig baseline within train moved 86.0% → 82.9%**, because the training set
is no longer one corpus per class.

---

**The floor assertion was tested against the bugs it exists to catch.**
A check that cannot fail is worthless:

```
CURRENT split                             [PASS] no problems
replay gunshot calib/test -> train        [FAIL] gunshot: only 0 in calib; only 0 in test
cut chainsaw test back to 3 clips         [FAIL] chainsaw: only 3 in test
```

---

**`chainsaw` test is 25 clips, and that is the ceiling, not a flaw.** 535 of
its 618 clips are 8 kHz Rodopi, which D-03 bars from test. 83 are testable;
25 to calib and 25 to test is the most that leaves a usable train set. Report
it with a bootstrap interval, never a bare number — and note that in a
7-class macro-average, 25 clips is one seventh of the mean and wide enough to
produce a false winner among 15 ablation arms.

---

> **The lesson, which is not about sorting keys.** The notebook's own comment
> read: *"Chronological proxy: file mtime. Real capture timestamps would be
> better, but most sources do not carry them — stated as a limitation, not
> hidden."*
>
> The limitation was **stated and never measured**. One line would have
> exposed it:
>
> ```python
> pd.crosstab(pd.qcut(frame.mtime.rank(), 4), frame.cls)
> ```
>
> mtime quartiles are nearly pure single classes. **Declaring a proxy is not
> validating it.** A proxy must be tested against the thing it is required to
> be independent of, before it is trusted — and the test is usually one line.

---

### D-30 · The multi-label target is a vector in the manifest, not an inference

*2026-09-19* — removes an ambiguity that would have reached notebook 04

---

`config.yaml` declares a multi-label head:

```yaml
head_activation: sigmoid
loss: binary_crossentropy
```

But the manifest encoded labels two ways at once, and D-21's note overstated
one of them:

```
rows carrying a second label in `cls_extra` : 46
paths appearing under more than one `cls`   : 102
```

D-21 claimed *"exploded 266 multi-label rows … these clips now count toward
BOTH labels."* **266 rows were created; 46 of them are genuinely two-label.**
The rest are separate 3-second windows of one recording, each carrying one
label — which is correct behaviour, but not multi-label.

**Decision: write the target into the manifest rather than let notebook 04
infer it.**

```
labels(clip) = multihot( {cls} ∪ {cls_extra if present} ),  over config.acoustic.classes
```

keyed on `clip_id`, which is unique (11,208 rows, 11,208 distinct ids). The
manifest now carries a `labels` column: a 7-element 0/1 vector per clip.

```
multi-label clips (>1 hot bit): 46
```

**Why in the manifest and not in the trainer.** An inference made in notebook
04 would be invisible to notebook 03, to the ablation, and to anyone reading
the data. A column is checkable, and the fresh-process readback now asserts it
is present — so a future rewrite cannot quietly drop it, the way C-08's
manifest write was dropped.

---


## Corrections

### D-31 · A fifth split, so the band-limiting gap is measured rather than guessed

*2026-09-19* — closes DEF-9 and DEF-10, implements F-33's proposed remedy

---

**The problem F-33 exposed.** D-03 keeps 8 kHz sources out of the reported
test split, which is correct. Its consequence was never stated: the test split
then contains **no band-limited audio at all**, while the deployment target is
an AudioMoth — which is exactly what Katsis and Rodopi are.

```
rig                  train  calib   test
katsis_audiomoth      1064      0      0
rodopi_aru             729      0      0
swahili_callcenter       6      0      0
congo_elp                1      0      0
                      ----
                      1800   = exactly the band-limited count
```

Every number was measured on audio cleaner than the field will ever deliver,
and the size of that gap was **unknown**.

---

**Decision: a fifth split, `test_bandlimited`.**

This follows D-24's precedent exactly. D-24 met two correct rules colliding on
the same clips (D-03 says band-limited is train-only; D-15 says Vietnam is the
cross-region test) and resolved it by **adding a split rather than bending a
rule**. The same move applies here.

| Split | Holds | Answers |
|---|---|---|
| `test` | full-band audio only | the headline number, D-03-clean |
| `test_crossdomain` | Vietnamese 8 kHz | cross-**region** transfer (D-15) |
| **`test_bandlimited`** | **held-out Katsis + Rodopi** | **cross-*quality* transfer** |

**Parameters:** 20% of the band-limited pool, floor of 25 per class, allocated
by the same rarest-class-first grouped algorithm as D-29, and only for classes
with at least 50 band-limited clips — `human_voice` has 6 (the
`swahili_callcenter` clips) and is excluded as too thin to measure anything.

---

**What it buys.**

1. **The headline figure is unchanged and still D-03-clean.** Nothing about
   the reported test split moves.
2. **The deployment-realistic figure gets measured.** *"Performance degrades
   by X on 8 kHz audio"* becomes a result rather than a caveat — and it is a
   directly useful number for anyone planning a real deployment.
3. **`chainsaw` gains a field-recorded test set (DEF-10).** Its reported test
   set is 25 ESC-50 clips, all curated and close-range, because Rodopi — the
   only genuine *field* chainsaw source — is 8 kHz and train-only. Rodopi
   clips in `test_bandlimited` are the only way to check whether the 535
   training clips taught anything that transfers to a chainsaw heard across a
   forest, which is the deployment condition and the reason Rodopi was
   acquired (F-27, D-22).
4. **Rodopi has only 8 recordings**, so holding some out is a genuine
   leave-one-session-out for `chainsaw` rather than a random slice.

---

**Also implemented in the same pass.**

**D-05 becomes conditional, and is honoured where it is achievable.** Within
each rig, recordings that carry a real capture date are ordered latest-first,
so later sessions are claimed for calib/test; rigs with no dates fall back to
a seeded shuffle. Measured coverage:

```
ddd_luhya    100%        katsis        0%
vietnam      100%        kaggle        0%
rodopi_aru   100%        esc50         0%
congo_elp    100%        gbif_tsavo    0%     -> 18% of clips overall
```

The ranking is **per rig, never global**. A global date sort would hand
calib/test to the dated rigs and skew their composition — trading one
selection bias for another.

**The proxy check is now a standing assertion.** DEF-1's root cause was that
mtime was adopted as a stand-in for capture time with the limitation *stated
and never measured*. Section 6.1 now runs the one line that would have exposed
it:

```python
q = pd.crosstab(pd.qcut(split_df.mtime.rank(method="first"), 4, labels=False),
                split_df.cls)
purity = (q.max(axis=1) / q.sum(axis=1)).max()
```

If mtime quartiles are near-pure single classes, mtime encodes class, and
anything sorted by it is sorted by class. The check prints that number every
run, so the reason mtime is provenance-only stays visible instead of living in
a comment nobody re-reads.

> **A rule is not validated by being right.** D-03, D-05 and D-21 were each
> correct in isolation and each had an unstated consequence. Correctness is
> not the same as knowing what a rule does to the data — and the difference
> is usually one line of measurement.

---

### D-32 · Mixing draws backgrounds from the manifest, never from source folders

*2026-09-19* — closes a leak in DEF-3's specification before it was implemented

---

`real_audio_mixing` (O13) is the remedy for DEF-3: `human_voice` is recoverable
**83% of the time from packaging alone**, because Luhya and Kenyan Swahili are
both read speech recorded in a quiet room. Mixing real ambience in destroys the
silence-ratio signature and makes the class resemble field audio at once.

The remedy belongs in the **training loader**, applied per epoch — baked into
the cache, each clip gets one fixed mix forever and the model memorises that
mix rather than learning that background is irrelevant. That deferral is
correct.

**But the specification named raw source folders:**

```yaml
backgrounds: [xenocanto_kenya, gbif_tsavo_sounds]
```

Folders, not manifest rows. An implementation reading those directly would
bypass every split the manifest encodes:

```
gbif_tsavo  ambience: train 329, calib 67, test 60
xenocanto   ambience: train 318, calib 75, test 66

available with the guard    : 647
available without it        : 915   ->  268 clips from calib/test
```

**268 clips of held-out audio could have been mixed into training data**, and
**no assertion in notebook 02 would have seen it** — every one of them reads
the manifest, and this routes around the manifest entirely.

**Decision:**

```yaml
source: manifest                       # rows, not folders
backgrounds: [gbif_tsavo, xenocanto]   # rig names, as in manifest.rig
restrict_backgrounds_to_split: train   # non-negotiable
apply_to: [human_voice, gunshot, vehicle, chainsaw, animal_distress]
```

`ambience` and `animal_normal` are excluded from `apply_to`: they **are**
background, so mixing background into background teaches nothing and would
blur the boundary `silence_anomaly` (O19) depends on.

Two tests in `tests/test_acoustic_config_contract.py` enforce the guard and
the target class, so neither can be dropped silently — which is exactly how
C-08's manifest write disappeared.

> **The pattern, again.** An unimplemented spec is not a safe spec. This one
> was written months before the splits existed, was never wrong at the time,
> and became wrong the moment the manifest did the work the folders used to.
> **Specifications go stale in the same way figures do**, and nothing was
> checking them because nothing read them yet (C-06, C-07).

---

### C-19 · BirdNET's embedding tensor is pruned by TensorFlow 2.21

*2026-10-13* — two separate defects in one loader, both found by running it

---

**Defect one, mine.** The loader did:

```python
e = analyzer.embeddings([y])[0] if hasattr(analyzer, "embeddings") else ...
```

`TypeError: 'list' object is not callable`. `Analyzer.embeddings` **is a list
attribute, not a method**, so the `hasattr` guard passes and the call fails.
Written from documentation, never executed — exactly the risk C-14 recorded
against three handles, here realised in a call signature instead.

**Defect two, not mine.** `birdnetlib._return_embeddings` reads the tensor at
`output_layer_index - 1`. That index is **correct**: 545,
`model/GLOBAL_AVG_POOL/Mean`, shape `(N, 1024)`, confirmed by walking all 567
tensors in the interpreter. But reading it raises

```
ValueError: Tensor data is null. Run allocate_tensors() first
```

even immediately after `allocate_tensors()`. **TensorFlow 2.21's TFLite prunes
intermediate tensors that are not graph outputs**, so the embedding layer is
computed and discarded before anything can read it. Walking the tensor list
shows this directly — index 545 and 544 report `unreadable` while every other
1024-wide tensor reads fine.

So birdnetlib is not wrong; the runtime changed underneath it.

**Fix.** Drive the interpreter directly with
`experimental_preserve_all_tensors=True`, which keeps intermediates
materialised, and read index `output_layer_index - 1` exactly as birdnetlib
intends. The `Analyzer` is still constructed, because it locates and downloads
the model files.

```
model : BirdNET_GLOBAL_6K_V2.4_Model_FP32.tflite
tensor: idx 545 -> (1, 1024) float32, finite, range [0.000, 1.984]
batch : (4, 1024)
speed : 10.3 clips/s -> ~18 min for 11,352 (model only)
```

**Defect three, caused by fixing defect two.** With
`experimental_preserve_all_tensors=True` the interpreter keeps **all 567**
intermediate tensors materialised, so memory scales with batch size. At the
notebook's `BATCH = 16` the process died with **exit code 139 -- a segfault**,
on 7.68 GB. The standalone probe had used batch 4 and survived, which is why
the first fix looked complete.

The loader now chunks internally at 4 and concatenates, so the notebook-wide
`BATCH` can stay sensible for the other backbones and only birdnet pays for the
preservation flag. The input tensor is still resized only when the chunk size
changes, not per clip.

**Verified end to end from the notebook:** 32/32 clips, dim 1024, 0 all-zero,
and the fresh-process readback passes alongside the two completed backbones.

**Worth noting for the thesis.** The embedding this produces is BirdNET's
global average pool, the same vector its own classifier consumes — not a
re-derivation. The difference from birdnetlib's path is purely how the tensor
is retrieved.

---

### C-21 · `find_spec` says a module exists, not that it imports

*2026-10-13* — the isolation in D-37 worked; the check on it did not

---

With `clap` isolated in its own venv, the full run died immediately:

```
ImportError: Unable to find a usable engine; tried using: 'pyarrow', 'fastparquet'.
```

But the environment check written when that venv was built had reported
`pyarrow present`. Both are true:

```
pyarrow IMPORT FAILS: ImportError
  pyarrow requires NumPy 2.0 or newer, found 1.26.4
```

**`importlib.util.find_spec` locates the module on disk. It does not import
it.** `pyarrow` 26.0.0 was installed and present; it simply refuses to import
against the numpy 1.26.4 that `laion-clap` pinned. A compiled package can be
installed and unusable at the same time, and `find_spec` cannot tell the
difference.

**This is the §4.1 preflight's weakness, hit somewhere else.** C-20 already
recorded that the preflight *"reports whether a module imports; it cannot
report whether it works"*. That was understated: it does not even report
whether a module imports. It reports that a file is on the path.

**Fix for this instance:** `pyarrow<19`, which supports numpy 1.x.

```
pyarrow 18.1.0 -> imports OK
manifest reads: 11352 rows
```

**Fix for the general case:** when checking an environment, import the module
rather than locating it. `find_spec` is the right tool for the §4.1 preflight,
because importing TensorFlow and Torch to decide whether to import them is
expensive and the loaders fail loudly anyway. It is the wrong tool for
verifying a freshly built environment, where the whole question is whether a
version resolution left something broken.

**The isolation itself was sound.** `acumen-embed` kept numpy 2.4.6 and
TensorFlow 2.21 throughout, and the four backbones completed:

```
yamnet       11,352/11,352  dim 1024
birdnet      11,352/11,352  dim 1024
perch_v2     11,352/11,352  dim 1536
panns_cnn14  11,352/11,352  dim 2048
```

What broke was a **second-order consequence inside the isolated venv** —
numpy went down, and a package nothing had asked about went with it. Isolating
a dependency conflict does not contain its effects within the thing you
isolated; it moves them.

---

### C-20 · panns_inference shells out to `wget`, which Windows does not have

*2026-10-13* — import-time failure, before any project code runs

---

`import panns_inference` fails:

```
FileNotFoundError: ~/panns_data/class_labels_indices.csv
  panns_inference/config.py line 16
```

`config.py` fetches that file **at import time** with

```python
os.system('wget -O "{}" "http://storage.googleapis.com/.../class_labels_indices.csv"')
```

`'wget' is not recognized as an internal or external command` — it is not a
Windows utility. `os.system` does not raise on failure, so the download
silently does nothing and the next line opens a file that was never written.
`inference.py` does the same for the 300 MB Cnn14 checkpoint from Zenodo.

Neither is a dependency problem, and neither shows up in `pip install` output:
the package installs cleanly and fails only when imported.

**Fix.** Provision `~/panns_data/` with `urllib.request` instead:

```
class_labels_indices.csv   14,675 bytes   (AudioSet labels)
Cnn14_mAP=0.431.pth        ~300 MB        (Zenodo record 3987831)
```

Note also `AudioTagging(device='cuda')` is the default signature — the loader
passes `device="cpu"` explicitly, which matters on this machine.

**General point.** Two of five backbones failed on first execution for reasons
that had nothing to do with the model, the audio or the contract: a list
mistaken for a method, a pruned tensor, and a Unix tool assumed present. None
was visible from reading documentation, and none would have been caught by any
check that did not actually load the model. The §4.1 preflight reports whether
a module *imports*; it cannot report whether it *works*.

---

### C-18 · Decoding from source needed ffmpeg, and notebook 03 never provisioned it

*2026-10-05* — found by running the notebook in the embed kernel, not by a script

---

With TensorFlow installed and `yamnet` READY, §5 loaded the model, opened the
store, and then died on the first batch:

```
[yamnet] model ready in 28s
[yamnet] 64 to compute (0 already done), dim=1024, 16000 Hz, 3.0 s
[yamnet] FAILED -- NoBackendError:
```

`NoBackendError` is audioread reporting that it has no decoder. **Notebook 03
had never needed one.** Before D-34 it read `outputs/prep/cache/*.npy`, which
is a numpy array and needs no decoding at all. §3.1 reads the *originals*, so
mp3 and m4a now go through audioread, which needs ffmpeg on PATH — and only
notebook 02 provisions it.

**Why a standalone script did not catch this.** The verification I had written
picked a 48 kHz `gunshot`, which happened to be a `.wav`. soundfile handles
`.wav` natively, so ffmpeg was never exercised. The notebook samples 64 clips
at random and hit an mp3 immediately. **A test that selects its own inputs can
agree with the code about which inputs matter.**

**Fix.** `ensure_ffmpeg()` copied into notebook 03 §1 — the same function
notebook 02 uses, including the vendored `tools/ffmpeg/ffmpeg.exe` fallback and
the `imageio-ffmpeg` provisioning path. It must be in §1 specifically:
**audioread scans PATH for decoders once and caches the result**, so adding
ffmpeg after librosa has decoded anything is invisible. That same mistake in
notebook 02 silently cost 81 `.m4a` files, every one in `animal_distress`, the
thinnest class (D-18, F-17). §1 also now raises if ffmpeg cannot be found at
all, rather than letting the run reach §5 and fail there.

**Verified after the fix**, in the `ACUMEN embed (TF + ONNX)` kernel:

```
ffmpeg    : ...\tools\ffmpeg\ffmpeg.exe
[yamnet] DONE 64/11,352 in 0.1 min
[PASS] yamnet: 64/11,352 rows, dim=1024, 0 all-zero of 64 sampled
[PASS] row order is the manifest sorted by clip_id (11,352 rows)
```

That is the first time any backbone in this project has produced a real
embedding, and the first time §6's fresh-process readback has had real data to
check.

**Note on the store state after the failure.** `yamnet.npy` was left with 0
rows done — and unlike C-14 that is *correct*, not phantom: the model really
had loaded, so `open_store` ran legitimately and `0.0%` described the truth.
The C-14 reordering is what makes the difference readable.

---

### C-17 · Zero-padding diluted RMS differently for each backbone

*2026-10-04* — found by the test written to verify D-34's fix

---

Verifying the decode path turned up a third defect in the old
upsample-the-cache route, separate from the empty spectrum (F-36) and the
synthesised context (F-37). Measured RMS of what each backbone was being
handed:

```
backbone       window   content   RMS handed over
yamnet          3.0 s     100%    0.0500
birdnet         3.0 s     100%    0.0500
panns_cnn14     3.0 s     100%    0.0500
perch_v2        5.0 s      60%    0.0387
clap           10.0 s      30%    0.0274
```

**`adapt()` zero-padded *after* notebook 02 had normalised to RMS 0.05.**
Padding adds samples of zero energy while leaving the signal untouched, so the
measured RMS falls by the square root of the content fraction:
`0.05 × sqrt(3/10) = 0.0274` for CLAP, exactly the observed value.

**Why this matters more than it looks.** F-19 and D-16 closed the level
shortcut by giving RMS *zero variance* across the corpus — level cannot predict
class because every clip has the same level. That guarantee survived here
**within** each backbone, but `adapt()` broke it **between** backbones: three
arms received 0.0500, one 0.0387, one 0.0274. Any difference in arm performance
attributable to input level would have been read as a difference between
backbones. A confound that is constant within a condition and varies across
conditions is exactly the kind that a per-arm sanity check cannot see.

**Already fixed by D-34**, and not by a separate patch: `prepare_at` applies
`normalise_rms` as the final step *after* windowing and padding, so the
contract is enforced on what the model actually receives rather than on an
intermediate. Verified at all six backbone shapes: RMS 0.0500 within 1e-4,
exact-silence fraction below 1%, DC below 1e-3, lengths exact.

**Lesson.** The D-01 contract has to be asserted on the array that *leaves* the
pipeline, not on the one the cache holds. Three steps ran after the last
normalisation — resample, crop/pad, hand to the model — and two of them changed
the quantity being guaranteed.

---

### D-35 · Perch 2.0 runs through ONNX, because its TensorFlow export is CUDA-only

*2026-10-12* — decided after probing the model itself

---

`perch_v2` could not be loaded. Resolving why took three steps, and the
conclusion was not the one the first two suggested.

**Step 1 — the version looked wrong.** `bird-vocalization-classifier/8` loads
on CPU and returns a **1280-d** embedding, against config's 1536. Versions 5,
6 and 7 are 404. 1280 is Perch 1.x; config was written for Perch 2.0.

**Step 2 — the right artefact exists under a different variation.**
`.../TensorFlow2/perch_v2/1` loads, and its signature confirms every value in
`config.yaml` from the model itself:

```
in   inputs             (None, 160000) float32   <- 160000 / 32000 = exactly 5.0 s
out  embedding          (None, 1536)             <- config's dim
out  label              (None, 14795)            <- ~15,000 species
out  spatial_embedding  (None, 16, 4, 1536)
out  spectrogram        (None, 500, 128)
```

So `sample_rate: 32000`, `clip_seconds: 5.0` and `dim: 1536` were all correct,
confirmed against the artefact rather than against documentation.

**Step 3 — it still would not run, and no handle fixes it.**

```
The current platform CPU is not among the platforms required by the
module: [CUDA]
```

Perch 2.0's TensorFlow export was produced from JAX **targeting CUDA**. The
requirement is compiled into the published file. This machine is CPU-only
(7.68 GB, Intel integrated graphics), so the TF route is unusable here
regardless of version string, calling convention or loader code. That is worth
stating plainly because the first two steps both looked like fixable
configuration problems and neither was.

**Decision: load Perch 2.0 from its ONNX export.**
`sammlapp/Perch_v2_headless` / `perch_v2_embedding_only.onnx`, embedding head
only, no classifier. Verified on this CPU:

```
inputs : [('inputs', ['batch', 160000], 'tensor(float)')]
outputs: [('embedding', ['batch', 1536], 'tensor(float)')]
11.2 clips/s  ->  ~17 min for 11,352 clips
```

**The alternative was Perch 1.x** (`bird-vocalization-classifier/8`, 1280-d),
which loads through plain `tensorflow_hub` with one config line changed and no
new runtime. Rejected: Perch 2.0 is state of the art on BirdSet and BEANS and
is the arm most likely to win the ablation, so accepting the previous
generation to avoid one dependency would weaken the comparison the transfer
objective exists to make.

**Costs accepted.** A third runtime (`onnxruntime`) alongside TensorFlow and
Torch, and a model fetched from a community re-export rather than from Google
directly. The second is the one to state in the thesis: the weights are Perch
2.0's, but the artefact is third-party. `_probe_dim` checks the width it
actually returns against config at load time, so a wrong file fails
immediately rather than after 11,352 clips.

**Handle format** in `config.yaml` is `onnx:<hf-repo>:<filename>`, parsed by
`load_perch_v2`, so swapping the export is a config edit and not a code edit.

---

### D-37 · CLAP runs in its own environment, because it downgrades numpy

*2026-10-13* — predicted, then confirmed with `pip install --dry-run`

---

`laion-clap` was flagged from the start as the dependency most likely to
conflict. Checking before installing, rather than installing and inspecting the
wreckage:

```
pip install --dry-run laion-clap
Would install ... laion_clap-1.1.7 numpy-1.26.4 transformers-5.19.0 ...
                                   ^^^^^^^^^^^^
```

It downgrades **numpy 2.4.6 -> 1.26.4**. That sits underneath TensorFlow 2.21
and all four backbones already working in `acumen-embed`:

| backbone | status at the time |
|---|---|
| `yamnet` | 11,352/11,352 COMPLETE |
| `perch_v2` | 11,352/11,352 COMPLETE |
| `birdnet` | running |
| `panns_cnn14` | loads, 2048-d verified |

**Decision: a third environment, `C:\Users\Admin\acumen-clap`.**

```
.venv          notebooks 01-02, the manifest, the test suites   numpy 2.4.6
acumen-embed   yamnet, birdnet, perch_v2, panns_cnn14           numpy 2.4.6
acumen-clap    clap only                                        numpy 1.26.4
```

**This costs nothing architecturally, because the design already assumed it.**
Embeddings are plain `.npy` arrays and the row order is fixed by sorting the
manifest on `clip_id` (§1.1), so any environment can write a store and any
other can read it. That is the same reasoning that put the ML stack outside
`.venv` in the first place — stated then as *"embeddings are plain .npy, so a
separate venv can write them and this kernel can read them back"*. CLAP is the
case that reasoning was written for.

**The alternative was dropping CLAP**, which costs 2 of 14 arms
(`clap_zeroshot`, `yamnet_clap`). Rejected: `clap_zeroshot` is the only arm
that trains no head at all, scoring by cosine similarity against the seven
prompts in `config.yaml`, and it is the open-world component's acoustic half.
Losing it would remove the only arm that can say anything about a sound never
seen in training.

**Operational note.** `acumen-clap` also sits at a short path for the same
reason `acumen-embed` does: TensorFlow's bundled headers once pushed a path to
264 characters against Windows' 260 limit, and the repo path is long.

**What this does NOT excuse.** Three environments is three chances for a
version to drift unnoticed. Each store's `_meta.json` records the contract and
handle that produced it, and §6's fresh-process readback checks shape, dtype,
finiteness and row order regardless of which environment wrote the file. The
isolation is safe because the verification does not trust the writer.

---

### D-36 · beats_bio is removed from the study

*2026-10-12* — scoped out rather than half-built

---

BEATs was one of six declared backbones. `AutoModel.from_pretrained` could not
load it, and no checkpoint id fixes that: **BEATs is not a transformers
architecture.** Microsoft publishes it as raw checkpoints from
`github.com/microsoft/unilm/tree/master/beats`, so a working loader means
hand-written code against Microsoft's own checkpoint format, not a handle.

**What it was worth.** Exactly **one of fifteen** ablation arms (`beats_only`).
Licence CC-BY-NC-SA-4.0 — non-commercial and share-alike. It was also the only
other 16 kHz-native backbone besides `yamnet`, so it would have needed no rate
adaptation; that was the one real argument for keeping it.

**The two options, stated honestly.**

| | Cost | Risk |
|---|---|---|
| Drop it | 1 arm of 15; the core 7 arms untouched | none |
| Build a custom loader | an hour-plus against an unfamiliar checkpoint format, with torch and transformers needed to test | may not work, and the time is unrecoverable if it does not |

**Decision: drop it.** One arm in fifteen does not justify open-ended work on a
non-standard format, and *"BEATs was excluded because no transformers-compatible
bioacoustic checkpoint was available within scope"* is a cleaner sentence in a
thesis than reporting an arm that failed to load. Attempting it and abandoning
it halfway would have been the worst of the three outcomes.

**What changed.** `config.yaml`: removed from `backbones`, from
`backbone_inputs`, and the `beats_only` arm deleted — **the study is now 14
arms across 5 backbones**. Notebook 03: `load_beats_bio` removed, `LOADERS`
and `REQUIRES` updated. All replaced by comments stating what was there and
why it went, so the absence is legible rather than mysterious.

This also clears the one standing failure in `verify_prepared_corpus.py`
("model handles resolved"), which existed to fail while `beats_bio`'s handle
was `UNRESOLVED`.

---

### D-34 · Per-backbone input is decoded on the fly, not cached

*2026-10-04* — the remedy for F-36 and F-37

---

Four of six backbones want a sample rate or a window the 16 kHz / 3.0 s cache
cannot supply. Upsampling and zero-padding satisfied the shapes while starving
the models (F-36, F-37). Two ways to supply real input:

| | Extra disk | |
|---|---|---|
| A cache per backbone requirement | **37 GB** | 48k/3s 6.1 GB, 32k/3s 4.1 GB, 32k/5s 6.8 GB, 48k/10s 20.3 GB |
| Decode during the embedding pass | **0 GB** | source → adapt → embed → store only the embedding |

**Decision: decode on the fly.** A cache exists so repeated training epochs do
not re-decode the same audio. The embedding pass reads each clip **exactly once
per backbone**, so a 37 GB intermediate would be written to be read one time.
Decoding costs perhaps 20–60 min per backbone over 11,352 clips, against 30 min
to several hours of model inference — it is not the bottleneck. Total stored
output stays **299 MB**.

**The 16 kHz cache is kept, unchanged.** It is the canonical artefact: it serves
`yamnet` and `beats_bio` natively, it is what `verify_prepared_corpus.py`
checks, and it is what makes notebook 02's guarantees auditable. Nothing about
D-01 is withdrawn.

**Four consequences, each with its own remedy.**

1. **The D-01 invariant stops being one number.** The cache guarantees every
   clip is exactly 48,000 samples at exactly RMS 0.05, DC removed — zero
   variance, which closed the duration and level shortcuts *by construction*
   rather than by measurement. Decoding at four rates makes the invariant
   `sr × sec` samples per backbone. **The contract must be parameterised on
   `(sr, sec)` and the verification extended per rate**, before any re-decode
   rather than after: skipped, the shortcuts return *differently per backbone*,
   which confounds the ranking in a way no single probe catches.

2. **Long windows pad with real ambience, not zeros.** F-37: `gunshot` sources
   reach 5 s in 7.3% of cases and 10 s in 0.6%. `window_fixed` already solves
   this shape of problem for the sub-3 s case with a 40-clip ambience pool at
   randomised gain and position (F-18). Extended to 5 s and 10 s with both
   existing constraints intact: backgrounds from the **train split only**
   (D-32) and the pool **rate-matched** to the backbone.

3. **`clip_id` identifies a window, not a waveform.** `sha1(path|win)` is
   stable, but the samples it yields now depend on the rate requested. The
   embedding store records the `(sample_rate, clip_seconds)` that produced it,
   so `yamnet.npy` carries "16000 Hz / 3.0 s". Decoding on the fly helps here:
   no ambiguous intermediate file exists on disk at all.

4. **Decode determinism is re-exposed.** The cache froze one decode per mp3 and
   m4a. Decoding per run reintroduces ffmpeg-version sensitivity, which matters
   for a reproducibility claim. The ffmpeg version is recorded beside the
   embeddings.

**What is still not fixed, and belongs in the thesis as a limitation:** the 21%
of clips whose source is already at or below 16 kHz gain no bandwidth (77% of
`chainsaw`), and `gunshot`'s short sources mean `perch_v2` and `clap` see mostly
synthesised context on that class even with ambience padding.

---

### C-16 · The notebook ran on a Microsoft Store Python, not the project venv

*2026-10-04* — `ModuleNotFoundError: No module named 'yaml'` in cell 1

---

Notebook 03's setup cell failed on `import yaml` while `numpy` and `pandas` on
the two lines above it imported fine. That combination is the diagnosis: the
kernel was not the project environment.

The culprit was the kernelspec at
`.venv/share/jupyter/kernels/python3/kernel.json`:

```json
"argv": ["python", "-m", "ipykernel_launcher", "-f", "{connection_file}"]
```

**`argv[0]` is a bare `python` with no path**, so it resolves against whatever
PATH launches the kernel. From an activated shell that is `.venv`; from VS
Code's Jupyter extension it fell through to the Microsoft Store
`PythonSoftwareFoundation.Python.3.13` under `AppData/Local/Microsoft/WindowsApps`,
which carries `numpy` and `pandas` but not `PyYAML`, `librosa`, `soundfile` or
`pyarrow`. The notebook had never been on the project interpreter.

**This also explains why the first diagnosis was wrong.** Reproducing the
failure from an activated shell ran it in `.venv`, which *has* `yaml`, so the
run proceeded to the next error — the missing TensorFlow — and that was reported
as the cause. Both errors were real and sequential; the environment the
reproduction ran in was not the environment that failed.

**Fix.** `argv[0]` rewritten to the absolute `.venv` interpreter, display name
changed to `Python 3 (ACUMEN .venv)` so the picker is unambiguous, original kept
as `kernel.json.bak`. All four registered kernels re-checked; none now has a
relative `argv[0]`:

```
python3     Python 3 (ACUMEN .venv)    3.11.9 | ALL PRESENT
acumen      ACUMEN (.venv)             3.11.9 | ALL PRESENT
dsa8401     Python (dsa8401)           3.11.9 | librosa,soundfile,pyarrow
python311   Python 3.11                3.11.9 | ALL PRESENT
```

`dsa8401` belongs to an unrelated project and would pass `import yaml` before
failing later on `librosa` — a worse failure, because it is further from its
cause.

**Lesson for diagnosis, not just for this bug:** when a notebook fails on an
import, establish *which interpreter the kernel is* before reproducing
anything. A reproduction in a different environment answers a different
question.

---

### F-37 · Duration, not sample rate, is what breaks perch_v2 and clap on gunshot

*2026-10-04* — header read of every source file's duration

---

Re-decoding from source fixes sample rate (F-36). It cannot fix **duration**:
if the source recording is shorter than the window a model wants, there is no
more audio in the file to take. Measured against each backbone's required
window:

```
source >=  3.0 s :  9,654 / 11,273  (85.6%)   yamnet, birdnet, panns, beats
source >=  5.0 s :  6,945 / 11,273  (61.6%)   perch_v2
source >= 10.0 s :  4,772 / 11,273  (42.3%)   clap
```

**Per class, and this is the finding:**

```
class              >=10s    >=5s
gunshot             0.6%    7.3%
human_voice        26.0%   64.2%
vehicle            43.9%   97.9%
ambience           57.5%   62.3%
animal_distress    66.9%   80.4%
animal_normal      73.2%   95.3%
chainsaw           77.8%  100.0%
```

**`gunshot` reaches 5 s in 7.3% of cases and 10 s in 0.6%.** Gunshots are short
events and the source corpora ship them as short files — `kaggle_firearms58`
is 1,450 clips of exactly 0.5 s (F-18). So `perch_v2` receives ~93% invented
input on `gunshot` and `clap` receives ~99%, **no matter what is done about
sample rate**, and `gunshot` is the class the system exists to detect.

This is larger than the bandwidth problem. Bandwidth costs 1-7% of energy on
average (F-36 revision); this costs 93-99% of the *window* on the primary
class, for two of six backbones.

**Remedy, and the machinery already exists.** Notebook 02 solved this for the
<3 s case: `window_fixed` pads short clips with **real ambience** from a
40-clip pool at randomised gain and position, not digital silence — that was
F-18's fix, and D-28 records why zeros were acceptable only because the pad was
constant across classes. Extend the same mechanism to the long windows: when a
model wants 10 s and the source holds 2 s, surround the event with real
ambience rather than zeros. Two constraints carry over unchanged:

- backgrounds from the **train split only** (D-32's leak guard — 268 of 915
  candidate background clips sit in calib or test)
- the ambience pool must be **rate-matched** to the backbone

**If that is not done**, `perch_v2` and `clap` should be dropped from the
`gunshot` ranking and reported only on classes whose sources are long enough
(`chainsaw` 100%/77.8%, `animal_normal` 95.3%/73.2%, `vehicle` 97.9%/43.9%).
Reporting a pooled gunshot figure for an arm that saw 99% synthetic context
describes the padding, not the backbone.

**Note also that 14.4% of sources do not even reach 3.0 s**, which is the
existing 1,619-clip padded population (F-18) seen from the source side rather
than the cache side. The two numbers agree.

*Method: `soundfile.info` frames/samplerate per distinct source path, mapped
back to clips. 79 of 10,396 files unreadable by soundfile (all `.m4a`,
readable via the ffmpeg path) and excluded.*

---

### F-36 · 79% of clips can recover real bandwidth; chainsaw can only recover 23%

*2026-10-04* — header read of all 10,317 readable source files

---

The cache is 16 kHz, so its Nyquist is 8 kHz: nothing above 8 kHz exists in any
cached clip. Four of six backbones want a higher rate, and notebook 03 was
meeting that by upsampling, which fills the duration but invents no spectrum.
The question that decides whether re-decoding from source is worth anything is
**how many source recordings actually hold content above 8 kHz.**

```
 source rate    files    clips   clips %   recover?
       8,000    1,088    1,809     16.0%   no
      11,025        2        2      0.0%   no
      16,000      556      556      4.9%   no
      22,050        9        9      0.1%   YES
      24,000       62       62      0.5%   YES
      32,000        2        2      0.0%   YES
      44,100    3,317    3,413     30.3%   YES
      48,000    5,253    5,392     47.8%   YES
      96,000       15       15      0.1%   YES
     384,000       13       13      0.1%   YES

above 16 kHz : 8,906  (79.0%)
<= 16 kHz    : 2,367  (21.0%)
```

**79% is recoverable. The 21% is permanent** — for those clips, upsampling and
re-decoding produce the identical empty band, because the original recording
never held anything above 8 kHz (or 4 kHz, for the 1,809 clips at 8 kHz).

**And it is very unevenly distributed across classes:**

| class | source above 16 kHz |
|---|---|
| `animal_normal` | 2,425 / 2,431 — 99.8% |
| `human_voice` | 2,493 / 2,499 — 99.8% |
| `animal_distress` | 280 / 281 — 99.6% |
| `vehicle` | 369 / 376 — 98.1% |
| `gunshot` | 1,808 / 2,498 — 72.4% |
| `ambience` | 1,369 / 2,490 — 55.0% |
| **`chainsaw`** | **162 / 698 — 23.2%** |

`chainsaw` is the problem: **77% of its clips can never exceed 8 kHz**, because
they are AudioMoth field recordings sampled at 8 kHz — the same material that
justifies the `test_bandlimited` split existing. Of the four classes the
ablation ranks on (`gunshot`, `human_voice`, `animal_normal`, `ambience`),
`ambience` at 55% is the weak one.

**Consequence.** Re-decoding per backbone is worth doing — it recovers real
spectrum for four fifths of the corpus — but it is a **partial** fix, and the
residual is itself a limitation to state: after re-decoding, a 48 kHz backbone
still receives a hard-empty band above 8 kHz for 21% of clips overall and for
77% of `chainsaw`. Any per-class result on `chainsaw` therefore carries a
bandwidth caveat that `human_voice` does not.

**Separately, CLAP's 10 s window is not a bandwidth problem and re-decoding
does not fix it.** Clips are 3 s of event. The manifest records `centre`, so a
genuine 10 s window can be extracted wherever the source recording is long
enough; where it is not, CLAP keeps its zero pad and should be reported apart
from the arms that do not.

**REVISION, same day: the severity above is overstated.** The recoverable
percentages are correct, but they count *clips*, not *information*. Measuring
where each class actually keeps its spectral energy (150 cached clips per
class, FFT, energy share per band) gives:

```
class                0-.5k   .5-1k    1-2k    2-4k    4-6k    6-8k      >4k
chainsaw             71.5%   11.4%    7.4%    6.7%    2.2%    0.9%     3.1%
human_voice          78.6%   14.1%    3.7%    2.3%    1.0%    0.3%     1.3%
vehicle              75.5%    8.4%    7.2%    5.1%    2.8%    0.9%     3.8%
gunshot              47.2%   14.8%   14.3%   17.1%    4.4%    2.3%     6.7%
animal_normal        38.3%    6.6%   13.2%   28.2%    9.8%    4.0%    13.8%
animal_distress      37.3%    5.3%   11.3%   24.1%   15.8%    6.2%    22.0%
ambience             30.8%    7.8%   10.6%   26.8%   18.1%    5.9%    24.0%
```

**All four threat classes keep the bulk of their energy below 1 kHz** —
`chainsaw` 71.5% under 500 Hz (the engine fundamental), `human_voice` 78.6%,
`vehicle` 75.5%. Above 4 kHz they hold 1.3% to 6.7%. This agrees with the
independent bandwidth probe at **+1.5%** (D-02), which is why `band_limit` was
already marked *recommended, not required*.

So `chainsaw`'s 23% recoverability, flagged above as the worst case, costs much
less than it appears: 77% of its clips are capped at 4 kHz, but only 3.1% of
its energy sits above 4 kHz.

**Where it does still matter.** Energy share is not discriminative value — a
band can hold 2% of the power and still be what separates two classes (a
gunshot's high-frequency crack against a chainsaw's). And the two classes with
real high-frequency content are the two already weakest: `animal_distress`
(22% above 4 kHz — and the bird-alarm half of that bimodal class is precisely
the high-frequency half) and `ambience` (24%, one of the four ranked classes,
and only 55% recoverable).

**Net:** re-decoding per backbone moves from *"must fix before the ablation can
be trusted"* to *"worth doing, and now quantified"*. `yamnet` should be run
first regardless, being the only backbone at 100% time and 100% band.

*Method: `soundfile.info` header read, one per distinct source path, weighted
by clip count. 79 of 10,396 files were unreadable and are excluded. Band
energies from `np.fft.rfft` on Hanning-windowed cached clips, 150 per class,
seed 0.*

---

### C-15 · A half-deleted store crashed section 5, and the cleanup caused it

*2026-10-04* — self-inflicted while clearing the C-14 phantom store

---

Clearing the C-14 phantom store ran

```
rm -f outputs/embeddings/yamnet.npy outputs/embeddings/yamnet_done.npy
```

`yamnet_done.npy` was deleted. **`yamnet.npy` was not** — the live Jupyter
kernel still had it memory-mapped, and Windows refuses to unlink a mapped
file (`Device or resource busy`). `rm` reports the failure and carries on, so
the pair was left half-deleted, and that is the one state `open_store` could
not survive:

```python
if arr_p.exists():                      # True  -- the array survived
    arr = open_memmap(arr_p, mode="r+")
    done = np.load(done_p)              # FileNotFoundError -- mask is gone
```

**The array and its mask are one unit, and the code treated the array's
existence as proof of the pair's existence.** Same assumption shape as C-08:
one artefact's presence taken as evidence about another's.

**Fix.** `open_store` now handles both orphan states explicitly:

- **Orphan array** (array, no mask) — deleted and recomputed. This is the
  *correct* reading, not just the convenient one: zeros are a valid embedding,
  so without the mask the array's contents cannot be distinguished from never
  written. The mask is the only record of which rows are real.
- **Orphan mask** (mask, no array) — mask discarded, reporting how many rows
  it falsely claimed.

Both print a loud warning rather than repairing silently. `progress_report()`
gained `ORPHAN ARRAY` / `ORPHAN MASK` states, because the old output called a
lone array `not started`, which is the exact misreading C-14 was about. Shape
mismatches on either file now name `config.yaml`'s `dim` key as a possible
cause alongside a changed manifest.

**Verified** by building each orphan state deliberately and checking the
repair — 3/3, store directory left clean. The test runs the notebook's own
cells, not a copy of them.

**Operational note.** A store file cannot be deleted while any kernel has it
mapped. Restart the kernel first, then delete, then confirm *both* files are
gone — checking only the one you cared about is how this happened.

---

### D-33 · The ablation runs on clean embeddings; augmentation trains the winner

*2026-10-04* — resolving a contradiction inside `NOTEBOOK_02_HANDOFF.md` §5

---

§5 was titled **"What notebook 03 must do"** and listed eight requirements.
Two of them cannot both be satisfied:

- *Frozen backbones, embeddings cached once* (D-11, D-12)
- *Apply `random_gain` / `band_limit` / codec augmentation **per epoch***
  (D-16, D-02, the §6 codec remedy)

Augmentation acts on the **waveform**, upstream of the backbone. If the
waveform changes every epoch then so does the embedding, so it cannot be
computed once and cached. The document asked for both in one notebook and
nothing had ever tried to run it, so the conflict went unnoticed — the same
shape of defect as C-06 and C-07, where configuration no code exercised was
configuration nothing validated.

**Only one is available at a time.**

| | Gets you | Costs you |
|---|---|---|
| Cached embeddings | 15 arms for the price of ~3 | no per-epoch waveform augmentation |
| Per-epoch augmentation | the invariance D-16 and DEF-3 exist for | 6 backbones × 5 seeds × 15 arms re-run every epoch — infeasible on CPU, 7.68 GB, no CUDA |

**Decision: both, in sequence, not at once.**

1. **The ablation runs on clean cached embeddings.** Its question is *which
   backbone configuration transfers best*. Augmentation is not what
   distinguishes one arm from another, so withholding it costs the comparison
   nothing and buys back two orders of magnitude of compute. This produces the
   ablation table, which is what the transfer-and-ablation objective needs.
2. **Augmentation applies when training the single selected arm.** One backbone
   instead of six, one configuration instead of fifteen — re-running the
   backbone each epoch is then affordable. `random_gain`, the DEF-3
   `human_voice` mixing and codec augmentation all land here, because the
   **deployed** detector is the thing that has to be level- and codec-invariant.

**Consequence for the thesis.** The ablation table and the deployed detector
are two different runs with two different input pipelines. That must be stated,
not glossed — otherwise the reported ablation reads as though it were measured
under the same augmentation regime as the final model, which it was not. The
honest framing: the ablation selects an architecture on clean audio; the
selected architecture is then trained with augmentation, and its numbers are
the ones that describe the detector.

**One gap, found on audit the same day.** The transfer-and-ablation objective
asks *two* questions: which backbone configuration, and **which target domain
augmentation** best preserves performance. Point 1 above holds for the first —
verified: all 15 declared arms vary only `backbones` and `fusion`, none varies
augmentation. But `augmentation.real_audio_mixing.backgrounds` is
`[gbif_tsavo, xenocanto]`, which are Kenyan backgrounds: **that spec *is* the
target-domain augmentation the objective names.** Measuring whether it recovers
cross-region transfer needs **two embedding passes for the selected backbone,
clean and target-mixed, not one.** `cross_domain.reuse_cached_embeddings: true`
covers the leave-one-corpus-out comparison; it does not cover this one. Cost is
1 backbone × 2 conditions rather than 6 × 15, so it stays affordable — but it
is a planned embedding run that the §5.1/5.2 split did not originally name.

**This also settles the notebook 03/04 scope question.** 03 embeds, 04 trains.
§5 is now split into 5.1 (notebook 03) and 5.2 (notebook 04), with 5.3 holding
this reasoning, so the contradiction is no longer load-bearing.

---

### C-14 · A failed model load left 46 MB of zeros that read as progress

*2026-10-04* — found by running notebook 03's cells for the first time

---

Notebook 03 had never been executed. Running it end to end threw

```
ModuleNotFoundError: No module named 'tensorflow'
  File "<cell 12>", line 29, in run_backbone
  File "<cell 10>", line  3, in load_yamnet
```

which is the expected consequence of no ML framework being installed. The
defect is not the missing module. It is **what the failure left behind.**

`run_backbone` called `open_store(backbone, dim)` *before*
`LOADERS[backbone]()`. `open_store` creates the memmap on first call, so the
crash left a **46 MB all-zero `yamnet.npy`** and a `yamnet_done.npy` on disk.
`progress_report()` then prints that backbone as `0.0%` — which is
indistinguishable from a genuine run that was interrupted before its first
checkpoint. The model had never loaded. Nothing had been attempted.

**This is C-08's failure mode in a new place: state on disk that misrepresents
what happened.** Zeros are a valid embedding value, which is exactly why the
`_done` mask exists; the mask was correct here, but the array's *existence*
was itself the misleading signal.

**Two fixes.**

1. **New §4.1, a preflight check.** `importlib.util.find_spec` per backbone,
   which asks whether a module could be imported without executing it —
   milliseconds, even for TensorFlow and Torch. Prints a READY/BLOCKED table,
   the exact `pip install` for whatever is missing, and the count of runnable
   backbones. All six currently read BLOCKED.
2. **`run_backbone` reordered.** Two gates before any file is touched: is the
   backbone importable, and is there anything left to do. Then the model
   loads. `open_store` is called only once a model is in hand. Added
   `pending_count()`, which reads the `_done` mask to answer "is this
   finished?" without creating a store to ask.

The run loop also now catches per backbone, so a 404 from one model host
cannot abort a completed run of another.

**Verified:** the notebook now executes all 9 code cells with zero exceptions
and writes **no files**; all six backbones report `not started` rather than
`0.0%`. The phantom store from the reproduction was deleted.

**Install note.** The six backbones need both TensorFlow and Torch. They must
**not** go into the kernel that runs notebooks 01–02: `numpy` is 2.4.6 and
`pandas` 3.0.5 here, newer than `laion-clap` and `panns-inference` accept, and
pip resolves that by downgrading them — under the 29 corpus checks and 11
config-contract tests that currently pass. Embeddings are plain `.npy`, so a
separate venv can write them and this kernel can read them back.

**Three loader references are still unverified** and will surface during the
smoke test, not before: `tfhub.dev` URLs were superseded by Kaggle Models, the
`microsoft/BEATs-base` Hugging Face id may not exist, and `perch_v2` points at
`bird-vocalization-classifier/4`, which is Perch 1.x rather than the Perch 2.0
the docstring claims.

---

### C-13 · Two leaks in one wiring job, both invisible to an in-kernel check

*2026-09-20* — caught by the fresh-process readback, twice, on consecutive runs

---

Wiring the 2026-09-20 acquisition (F-35) required changing the unit of
splitting from **file** to **source recording**, because FSC22 cuts several
5 s segments from one recording and those segments share a microphone, a
session and a background. Splitting by file puts segments of one recording in
train and test at once — F-32's leak in a new guise.

The change was correct. **The wiring leaked twice**, and both times the
fresh-process readback found it while every in-notebook assertion passed.

---

**Leak 1 · 1,908 rows arrive after the resolver, with no group.**

```
AssertionError: 94 recordings straddle splits
```

The resolver cell sets `group` on the manifest as it stands at section 2.1b.
**Three later sections append rows:**

| Section | Adds | Rows |
|---|---|---:|
| D-22 | Rodopi events expanded into windows | 729 |
| D-08 | mined ambience spans | 913 |
| D-21 | multi-label explosion | 266 |

Those rows arrive with `group = NaN`. **`pandas.groupby` drops NaN keys
silently**, so all 1,908 fell out of the allocation entirely and were never
assigned a split as a unit.

The guard that should have caught it was written as:

```python
if "group" not in out.columns:
    out["group"] = out.path
```

The column *existed*. It was simply full of nulls for a sixth of the corpus,
so the guard never fired. **A presence check is not a validity check.**

---

**Leak 2 · one file, two group strings.**

```
AssertionError: 42 paths straddle splits
```

After the fillna, `group` straddling dropped to zero — and `path` straddling
did not. That should be impossible: if a path has one group, and that group
has one split, the path has one split.

```
group=.../freesound_ambience/audio/242084_Car_Start___Drive.mp3     calib
group=...\freesound_ambience\audio\242084_Car_Start___Drive.mp3     test
```

The resolver normalised separators to `/`. The fillna took the **raw Windows
path**, with `\`. One file therefore produced **two distinct group strings**,
became two allocation units, and landed in two splits.

Fixed by normalising on both sides.

---

**Why neither was catchable in-kernel.**

Both were *about the manifest as written to disk*. Inside the notebook,
`split_df` was consistent with itself at every point that was checked — the
leakage assertions passed on both runs. The failure only appears when the
table is read back by a process that does not share the kernel's state.

> **This is the second time the fresh-process readback has paid for itself.**
> It was added for C-08, where the manifest was never written at all. Here it
> caught two leaks in work that every other check called clean.
>
> **A check that runs in the same process as the thing it checks can only
> verify self-consistency.** Correctness against what was actually persisted
> is a different question, and it needs a different process to ask it.

---

**Verified state after both fixes** — 38/38 cells, 0 errors:

```
split            train  calib  test  test_bandlimited  test_crossdomain
cls                                                                    
ambience          1489    206   206               132               459
animal_distress    204     44    44                 0                 0
animal_normal     1747    375   375                 0                 0
chainsaw           507     25    25               141                 0
gunshot           1748    271   271               121                87
human_voice       1751    374   374                 0                 0
vehicle            264     56    56                 0                 0

[PASS] no group straddles splits        0
[PASS] no path straddles splits         0
[PASS] every class clears the floor of 25
[PASS] band-limited stay out of the reported test split
[PASS] fresh-process readback: 11,352 rows, 7 classes, 5 splits
```

A standing suite of **29 checks** now lives in
`tests/verify_prepared_corpus.py` — split integrity both ways, the
acquisition landing correctly, DEF-10's closure, audio on disk against the
manifest, and the config contract.

---

### C-12 · Two errors in one ingest script, both from assuming instead of measuring

*2026-09-20* — caught by verifying the output rather than trusting the writer

---

FSC22 and five hand-picked Freesound recordings were ingested to close DEF-10
(`chainsaw`'s reported test set was 25 ESC-50 clips from one rig). The ingest
worked. The **metadata it wrote was wrong twice**, and both errors came from
inspecting one example and generalising.

---

**Error 1 · sample rate written as a constant.**

One FSC22 file was opened, it reported 44,100 Hz, and the script wrote
`sample_rate: 44100, band_limited: False` for all 144 rows. Measured:

```
11025:  2      24000: 59      44100: 25      48000: 43      96000: 15
```

**122 of 144 rows were wrong**, and two files are **11,025 Hz** — below the
16 kHz ingest target, so band-limited and train-only under D-03. Written as
constants they would have entered the reported test split carrying exactly the
band-limiting D-03 exists to keep out.

**Error 2 · a source-ID parser that silently returned `None`.**

`group` — the field telling the splitter which rows share a source recording
— was built from a leading numeric Freesound ID. Only **12 of 75** chainsaw
clips have one; the rest are named descriptively:

```
515303__matt-beer__chainsaw.wav     <- parses
8 Chainsaw Pulls.wav.wav            <- returns None
Engine Rev.wav.wav                  <- returns None
TROUSSELLE_Jeanne_20212022_Chainsaw.wav.wav   <- returns None
```

All 63 unparsed rows collapsed into one group, `fsc22_chainsaw:None`.

**That produced a false finding, which was reported before it was checked:**
*"63 of the 75 chainsaw clips are segments of a single recording."* The
opposite is true — they come from **~74 distinct recordings**. FSC22's
chainsaw class is genuinely diverse; the parser was not.

> **The second error is worse than the first.** A wrong constant is wrong.
> A parser that returns `None` on two thirds of its input and is used anyway
> **manufactures structure that is not in the data** — and that structure was
> about to drive how the splitter grouped recordings.

**Both fixed by measurement:** every file's sample rate is now read from the
file, and `group` is derived from the source **name**, falling back to a
normalised stem when no ID exists. Verified: no group now holds more than 6
clips, and the largest are genuine multi-segment recordings.

**Third time this pattern has appeared in two days** — D-32 (folder names in a
config), C-11 ("58 firearm types" in an inventory), and now this. Each time an
action was designed from a *description* rather than from the data.

---

### F-35 · FSC22 and five field recordings close the `chainsaw` test gap

*2026-09-20*

---

**Acquired:**

| Source | Licence | Clips | Source recordings | Rigs |
|---|---|---:|---:|---:|
| FSC22 `Chainsaw` | CC-BY | 75 | ~74 | 1 |
| FSC22 `VehicleEngine` | CC-BY | 64 | 52 | 1 |
| Freesound, hand-picked | CC0 | 5 | 5 | **4** |

**Overlap with the existing corpus was measured before merging, not after.**
FSC22 is built from Freesound and `freesound_ambience` holds 2,996 Freesound
files. Matching on the sound ID both keep in their filenames:

```
40 overlapping source recordings
   Insect 22 | VehicleEngine 9 | Thunderstorm 3 | Wind 3 | Footsteps 2 | Rain 1
   Chainsaw 0
```

Eleven rows were dropped by ID at ingest. D-04's decoded-audio dedup still
runs afterwards — the ID check is cheap and certain where IDs exist, and dedup
covers everything else.

**The five Freesound recordings were chosen for one property: distance.**
`chainsaw` already has close-range studio audio (ESC-50). What it lacked was a
chainsaw heard *across* something, which is the deployment condition:

```
FunWithSound  distant-chainsaw-1, -2   distant, outdoors, wind
derplayer     rain + birds + distant chainsaw
SPAudiobooks  trimming trees, New Zealand forest
wrinkledsack  outdoors, Rode NTG-3, Illinois
```

Four different recordists in four places — so **four rigs**, not one.

**Effect on the class:**

```
                       before          after ingest
chainsaw, testable     25 clips        ~104 clips
rigs (full-band)       1 (esc50)       5
source recordings      ~25             ~93
```

`vehicle` gains 63 full-band clips from 52 recordings, which is the more
diverse half of this acquisition.

**Not yet in the corpus.** These are staged in
`data/acoustic/acquired_2026_09_20.json` with class, rig, group, licence and
measured sample rate. Notebook 02 must read that file, group by `group` rather
than by file, and re-run.

---

### C-11 · A proposed remedy would have removed the corpus's widest firearm variety

*2026-09-20* — withdrawn before implementation, after being asked what was in the data

---

**The proposal.** L-7 records that padding is skewed — **78.5% of padded clips
are `gunshot`**, because `kaggle_firearms58` ships 1,450 clips of exactly 0.5 s
that must be padded to 3.0 s. Measuring where those clips sit:

```
kaggle_firearms58   train 423   calib 90   test 91
```

181 padded clips in the reported splits. The proposed remedy was to make the
rig **train-only**, by the same rule D-03 already applies to band-limited
audio, so that no padded clip could reach a reported number.

**It was wrong on both halves.**

---

**1. The problem it solved had already been ruled out.**

C-05 tested exactly this. It measured the `silence_ratio` lift on clips that
were **never padded**:

```
all clips         33.0%   lift +10.7%
NEVER PADDED only 32.1%   lift  +6.2%
```

The lift **survives** on unpadded clips. The signal is genuine temporal
structure — a gunshot really is a brief burst inside a quiet window — not an
artefact of how short clips were stretched. That was established on
2026-09-18, and the remedy was proposed anyway.

**2. The cost was far larger than stated.**

`kaggle_firearms58` was described in these notes as *"58 firearm types"* and
never opened. Its filenames:

```
sw-10-8-38spl-revolver   lorcin-380acp   ruger-22lr   fn-p90
beretta-92   glock   remington   hk   mp5   winchester   ak   sks
                                            -> 42+ distinct weapons
```

**It is the widest firearm variety in the corpus.** Making it train-only would
have left `gunshot` evaluated on 180 clips from two rigs, with far less weapon
diversity — and weapon diversity is precisely what a gunshot detector must
generalise across.

---

**Withdrawn.** L-7 needs no remedy. Declare the skew, change nothing.

> **The failure was in the order of operations.** The remedy was designed from
> a *description* of the rig ("58 firearm types", a line in an inventory)
> rather than from the rig. One `ls` of the folder would have stopped it, and
> one re-read of C-05 would have stopped it twice.
>
> This is the third time in two days that a plausible action was proposed from
> a document rather than from the data (D-32's folder names, C-10's grouped
> code block, and now this). **The documents are downstream of the data, and
> every one of them can be stale. Check the thing, not the note about the
> thing.**

**Caught by being asked “what even is in that, like only one type of gun?”**
— which is the question the proposal should have started from.

---

### C-10 · A training augmentation lived in the preparation notebook for five days

*2026-09-19* — found by asking "does notebook 02 contain only notebook-02 work?"

---

`random_gain` was defined in `02_acoustic_preparation.ipynb` and **never
called** — not once, from the commit that introduced it (`0508ed5`,
2026-09-14) until it was removed. Dead from the moment it was typed.

**It did not creep in. It was copied in.** `NOTEBOOK_01_HANDOFF.md` presents
the D-01 ingest contract as two functions side by side:

```python
def normalise(y, target_rms=0.05):     # preparation  -> notebook 02
    ...
def random_gain(y, db_range=(-20, +6)):  # TRAINING    -> notebook 04
    ...
```

Both are correct code. The **grouping** is what is wrong: one shapes the
cache, the other must never touch it. Writing notebook 02, both were
transcribed, because the handoff presented them as a single contract under one
heading.

---

**Why a dead function mattered.**

It sat directly beneath `normalise_rms`, which *is* applied to every cached
clip. Anyone auditing what shaped the cache would reasonably conclude that
random gain was baked in. It was not — and nothing in the notebook said so.

That misreading has teeth. If gain *were* baked in, each clip would carry one
fixed level forever and the model would learn **"this clip is quiet"** instead
of **"level carries no information"** — the exact failure D-16 exists to
prevent. A reader checking whether D-16 was honoured would have found the
function, assumed it ran, and concluded the opposite of the truth.

---

**Fixed:**

- removed from notebook 02, with a comment recording where it went and why;
- the implementation moved to `NOTEBOOK_02_HANDOFF.md` §5, under
  *"Augmentations belong in the training loader, not the cache"*;
- `NOTEBOOK_01_HANDOFF.md`'s block split in two, so the next reader cannot
  repeat the transcription.

No re-run was needed: a function with no call sites cannot change output.

---

> **The same shape as D-32, hours apart.** Neither the handoff block nor
> `real_audio_mixing`'s `backgrounds:` line was *false*. Both were organised
> in a way that invited a wrong implementation — one by grouping two stages
> under one heading, the other by naming folders where rows were meant.
>
> **Documentation fails differently from code.** Code fails loudly when wrong.
> A document that is merely *arranged* badly produces a confident, plausible,
> incorrect implementation, and nothing anywhere reports an error.

---

### C-09 · Two notebooks numbered 02, teaching two incompatible contracts

*2026-09-19* — spotted by the user, not by the audit script

---

```
notebooks/02_acoustic_preparation.ipynb   209 KB   68 cells run, 0 errors
notebooks/02_ingest_prototype.ipynb        21 KB   0 of 11 code cells ever run
  -> renamed 00b_ingest_prototype_SUPERSEDED.ipynb
```

The audit script compared *figures across documents*. It never asked whether
two files claimed the same position in the pipeline. **The user opened the
folder and saw it immediately.**

`02_ingest_prototype.ipynb` is the 2026-09-14 design sketch, superseded by
`02_acoustic_preparation.ipynb`. It was never executed. It is also still the
contract that `acoustic/ingest.py`, `docs/ARCHITECTURE.md` and the
knowledge-capture doc all described — so **the never-run notebook was the one
the rest of the project agreed with.**

---

**The schema conflict, and why one field matters far more than the others:**

| Prototype (never run) | Notebook 02 (ran) | Verdict |
|---|---|---|
| `true_label` | `cls` | naming |
| `audio_path` | `path` / `clip_path` | naming |
| `timestamp` | *dropped* | mtime orders D-05's hold-out, then goes — it describes the download, not the recording |
| 3 splits | **4** (`+ test_crossdomain`) | D-24, resolving the D-03/D-15 collision |
| 6 classes | **7** | D-09 splits `animal_distress` from `animal_normal` |
| **`source`** | **`rig`** | **not a rename — see below** |

**`source` was the bug, described as the fix.** Three files called it *"the
anti-shortcut tag"*. It meant the dataset folder, and the prototype's own
cell 17 computed `source_only_baseline_accuracy` from it:

```
folder-level baseline : 100.0%     <- H(Y|folder) = 0, a tautology
RIG-level baseline    :  86.9%     <- the honest number
```

A **rig** is one physical recording setup, so `katsis_gunshot` and
`katsis_background` collapse into one `katsis_audiomoth`. That collapse is the
entire distance between a meaningless 100% and a number worth reporting, and
it is why `katsis_background` is valuable as *same-rig negatives* rather than
as generic ambience (F-02). Leave-one-source-out (D-13) has always grouped by
rig; only the documentation still said `source`.

> **A field named for its purpose is not a field that serves it.** `source`
> was introduced *specifically* to prevent shortcut learning, and was itself
> the most perfect shortcut in the corpus. The name asserted the property.
> Nothing measured it until F-02 did.

---

**Fixed in the three places that carried the old contract:**

| File | Change |
|---|---|
| `acoustic/ingest.py` | docstring rewritten to the real manifest schema; `load_dataset(dataset_dir, rig)`; the four-split and global-recording-split rules stated |
| `docs/ARCHITECTURE.md` | build rule 3 now names `rig`; the non-negotiable-fields note explains why, rather than renaming silently |
| `ACUMEN_Complete_Knowledge_Capture_v2.md` §27.3 | superseded banner with the four changes; original block kept as history |

**Resolved 2026-09-19: renamed to `00b_ingest_prototype_SUPERSEDED.ipynb`**
and given a banner cell stating what it gets wrong and what it got right.
It keeps its git history and its design rationale; it no longer competes
for the `02` slot. *"Run notebook 02"* is now unambiguous.

> Deleting it was the alternative. Keeping it costs 21 KB and preserves the
> one place where `source` is visible as a deliberate design choice rather
> than an oversight — which is what makes F-02 a finding rather than a typo.

---

### C-08 · Notebook 02 prepared 11,220 clips and never wrote down what they were

*2026-09-19* — the most expensive defect found in the project, and it was
found by reading, not by running

---

**What was on disk:**

```
outputs/prep/cache/0000c5bb628a8237.npy     192,128 bytes
outputs/prep/cache/0002835df3325165.npy     192,128 bytes
...                                          x 11,220,  2.2 GB total
```

**What was not on disk: anything saying which class, split, rig or source any
of them belonged to.**

`clip_id = sha1(f"{path}|{win}")[:16]` — a content address. It is stable and
correct and it is **one-way**. Nothing recovers `gunshot`, `train`,
`katsis_audiomoth` from a hex string.

Every labelling decision the notebook made lived in `split_df`, a pandas
DataFrame **in kernel memory**:

| Decision | What it produced | Where it lived |
|---|---|---|
| D-08 | 4.12 h of mined Tsavo ambience with onsets | `split_df` |
| D-21 | the multi-label explosion — one file, two classes | `split_df` |
| D-22 | 535 Rodopi events expanded into windows | `split_df` |
| D-04 | which clips survived dedup | `split_df` |
| D-24 | the `test_crossdomain` hold-out | `split_df` |
| global split | 9,707 recordings, none straddling | `split_df` |

`to_parquet` appears **zero times** in the notebook. When the kernel stopped,
all of it went.

---

**Why four verified runs did not catch it.**

Every check in the notebook ran **inside the kernel that built `split_df`**.
The dedup assertion, the leakage assertion, the straddling assertion, all six
probe families — each one read the variable from memory and each one passed
honestly. They were testing the right things. They simply could not observe
the one property that mattered to the next notebook: *does this survive the
process exiting?*

**A notebook cannot verify its own persistence from inside itself.** The
check has to run somewhere the variable does not exist.

> **The audit question that found it was not "is this correct?" but "what does
> notebook 03 open?"** The first question had been asked many times and
> answered yes. The second had never been asked at all, because notebook 03
> does not exist yet, so nothing had ever tried to consume the output.

---

**The superseded prototype had the step.** `02_ingest_prototype.ipynb`,
written 2026-09-14 and never run, ends with:

```
## 6. Persist the prototype manifest
split_df[cols].to_csv(out / "ingest_prototype_manifest.csv", index=False)
```

**The design knew. The rewrite lost it.** `02_acoustic_preparation.ipynb`
replaced that notebook with something far better in every other respect --
real windowing, real dedup, real onset handling, four splits instead of three
-- and dropped the one cell that made any of it reachable. The prototype was
never run, so its persist step never produced anything; the production
notebook ran four times and produced everything except the index.

That is worse than a step nobody thought of. It is a step that was thought of,
implemented, and then lost in a rewrite that improved everything around it.

**The fourth instance of one pattern.** F-17 (errors swallowed by
`except: continue`), C-04 (remedies recorded as done, absent from code), C-06
(`config.yaml` never parsed), and now this:

> **Work that was done is not the same as work that was saved, and a passing
> check is not the same as a check that could have failed.**

In all four, the work itself was correct. What was missing was any path by
which the *absence* could announce itself.

---

**Remedy — section 8, three cells:**

1. **Write the manifest.** `split_df` + `clip_id` + `clip_path` →
   `outputs/prep/manifest.parquet`. Rows whose array is missing are dropped
   and counted, never silently kept.
2. **Read it back in a `subprocess`** — a genuinely fresh interpreter, where
   `split_df` does not exist. Asserts the columns notebook 03 needs, that rows
   resolve to real `(48000,) float32` arrays, and that the no-straddling
   contract still holds *when read from disk rather than memory*.
3. The check **fails the notebook** on a bad readback rather than printing a
   warning.

**Cost to recover: near zero.** Section 5 already skips any clip whose `.npy`
exists (`if dest.exists(): skipped += 1; continue`), so re-running reuses all
11,220 cached arrays. Only the cheap DataFrame work recomputes.

**Status: remedy written and syntax-verified; notebook 02 must be re-run once
to emit `manifest.parquet`.** Until that run completes, notebook 03 has no
input, and the 2.2 GB cache remains unusable.

---

### C-07 · The config declared six backbones in one key and two in another

*2026-09-19* — found by a cross-document audit, not by running anything

---

After the ablation grew from 6 arms to 15 (D-25, D-26), a sweep over every
`.md` file and `config.yaml` was run to find claims that had gone stale. It
found two defects in `config.yaml` itself that **no notebook would have caught,
because no notebook reads those keys yet.** Both would have surfaced as
run-time failures in notebook 03.

---

**1. Four backbones were named by arms and absent from the list that builds
them.**

```
acoustic.backbones        : [yamnet, birdnet]
arms reference            : yamnet, birdnet, perch_v2, beats_bio, clap, panns_cnn14
>>> referenced but not declared: beats_bio, clap, panns_cnn14, perch_v2
```

The embedding pass reads `acoustic.backbones` to decide what to compute.
**Eight of the fifteen arms name a backbone that key never mentions** —
`perch_only`, `beats_only`, `perch_birdnet`, `yamnet_perch`, `clap_zeroshot`,
`panns_only`, `yamnet_clap`, `panns_birdnet`.

What makes this the dangerous kind of bug: the arms were added correctly, the
per-backbone input specs (`backbone_inputs`) were added correctly, and
`config.yaml` parses without complaint. **Three of the four places were
updated and the fourth was not.** A schema check passes; only a
cross-reference between two keys catches it.

**Fixed:** `acoustic.backbones` now lists all six, with a comment stating the
invariant — *this key must remain a superset of every arm's `backbones:` list*.

---

**2. The CLAP zero-shot arm had five prompts for seven classes.**

```
classes (7) : gunshot vehicle chainsaw human_voice animal_distress animal_normal ambience
prompts (5) : "a gunshot" "a chainsaw" "a vehicle engine" "people talking"
              "an animal in distress"
>>> no prompt: animal_normal, ambience
```

CLAP classifies by cosine similarity against text prompts, so **its class list
*is* its prompt list.** With five prompts it emits a 5-way score and cannot
produce the 7-class output that `pr_auc` and `ece` compare across the other
fourteen arms. The arm would have run, produced numbers, and those numbers
would have been incomparable — the worst outcome, because nothing fails.

Worse for the thesis specifically: the two missing prompts are **both of the
non-threat classes.** Without them the arm has no way to say *"nothing
threatening here"* — every clip would be forced onto a threat label. That is
the opposite of what the system is for.

**Fixed:** prompts are now a `class: prompt` mapping, all seven present, so a
missing one is visible as a missing key rather than a short list.

> **The general point.** Both defects are the same shape as C-06 (`config.yaml`
> never parsed) and C-04 (remedies recorded as done while absent from code):
> **configuration that nothing reads yet is configuration nothing validates.**
> The gap between "written in the config" and "exercised by code" is where
> these live, and it is widest exactly when a section has just been extended.

**Added a standing check.** Five invariants now verify from `config.yaml`
alone, with no model and no audio:

| Invariant | Status |
|---|---|
| every arm's backbone is declared in `acoustic.backbones` | PASS |
| every declared backbone has a `backbone_inputs` spec | PASS |
| CLAP has one prompt per class (7/7) | PASS |
| `threat_map` covers every class | PASS |
| `risk_classes` is a subset of `classes` | PASS |

---

**Stale claims found in the same sweep, now corrected:**

| File | Claim | Reality |
|---|---|---|
| `docs/DATA_SOURCES.md` | Vietnam "6,801 files" | 4,365 held, **87 usable** (F-13) |
| `docs/DATA_SOURCES.md` | Common Voice "account-gated, not downloaded" | **delisted** and unrecoverable (F-24) |
| `docs/DATA_SOURCES.md` | Luhya and Rodopi absent entirely | both acquired, both now listed |
| `docs/DECISIONS_LOG.md` | "D-13 cannot be run for them" | runs for **all 7 classes** |
| `notebooks/DATASET_INVENTORY.md` | chainsaw "the single best candidate for an optional download" | download taken, 618 files / 3 rigs |
| `notebooks/NOTEBOOK_01_HANDOFF.md` | "D-13 **cannot run**"; "46 entries" | runs; 64 entries |
| `acoustic/ablation.py` | "WHY SIX CONFIGS AND NOT THREE" | fifteen configs |

**One scope problem, not a stale figure — see D-27.** O7 in `ROADMAP.md` asks
a *two-backbone* question. The ablation now runs fifteen arms across six
backbones, which is a wider question. Answering O7 with the 15-arm table would
be answering a different experiment than the objective specifies.

---

### C-06 · `config.yaml` never parsed — for the entire project

*2026-09-18* — found only because adding backbone entries meant loading the
file for the first time

**One missing space made the file invalid YAML:**

```yaml
operationally_constrained:{ miss: 3,  false_alarm: 2 }
                          ^ YAML requires a space after the colon
```

`yaml.safe_load()` raises `ScannerError: mapping values are not allowed here`.
Verified against the committed version at `HEAD`, so this is **not** a defect
introduced today — **the file has never been loadable.**

---

**What that means for everything recorded as “declared in config.yaml”.**

These decisions were all marked as implemented on the grounds that they were
written into the config:

| Decision | Recorded status |
|---|---|
| D-07 sigmoid multi-label head | "agreed. To be reflected in `acoustic/train.py`" |
| D-09 seven-class taxonomy | "**IMPLEMENTED** in `config.yaml`" |
| D-11 dual-backbone fusion | "agreed, declared in `config.yaml`" |
| D-12 ablation protocol | "agreed, declared in `config.yaml`" |
| D-15 leave-one-corpus-out | "agreed, declared in `config.yaml`" |

**All of it was text in a file no program could read.** The `threat_map`, the
class list, the ablation table, the rule-detector thresholds — none of it could
ever have reached code.

**Why it went unnoticed.** Nothing had loaded the file yet. Notebooks 01 and 02
hard-code their own constants (`TARGET_SR`, `CLIP_SEC`, `CLASSES`,
`THREAT_MAP`), so they ran fine while silently duplicating what the config was
supposed to own. The duplication *is* what hid the fault: two sources of truth,
one of them broken, and the working one made the broken one invisible.

**This is C-04's pattern again, in a new place.** A thing was recorded as done
because it had been *written*, and nothing checked whether it could be *used*.
The remedy is the same: verify the artefact, not the intention.

---

**Fixes applied.**

1. **The space.** `config.yaml` now parses.
2. **A guard in notebook 02.** The config is loaded and asserted against the
   notebook's own constants:

```python
assert ACO["sample_rate"] == TARGET_SR
assert ACO["clip_seconds"] == CLIP_SEC
assert list(ACO["classes"]) == CLASSES
assert ACO["threat_map"] == THREAT_MAP
```

If the file breaks again, or drifts from what the notebook actually does, the
run stops. **A config that is never loaded cannot be wrong in any way that
matters — and cannot be right either.**

**Still outstanding:** notebooks 01 and 02 should eventually *read* their
constants from the config rather than declare their own and assert agreement.
Asserting is a bridge, not the destination — it catches drift but still leaves
two definitions.

**Status:** fixed, guarded, and the affected decisions re-checked. D-09's status
line in particular should read "declared in config.yaml, which now loads" rather
than "IMPLEMENTED".

---

### C-05 · Reclassifying `silence_ratio` from "leak" to "partly genuine" — a judgement, not a measurement

*2026-09-18* — recorded separately because it is the kind of call that should
be easy to challenge, and burying it inside a findings entry would make it hard

**What changed.** The verification probe originally scored `silence_ratio` under
a family labelled `padding (F-18)`, treating any lift over chance as evidence
that silence-padding was leaking the label. It is now labelled
`sparsity (part real)` and its lift is reported as *partly genuine content*
rather than counted as a confound.

**Measured values across the runs:**

| Run | Lift over chance | Then labelled |
|---|---:|---|
| before any padding fix | **+22.7%** | padding leak |
| after real-ambience padding | +6.6% | padding leak |
| after randomised gain/position | +10.7% | reclassified here |
| current | **+10.4%** | sparsity, partly genuine |

---

**The argument for the reclassification.**

`silence_ratio` is the fraction of samples below −40 dB relative to the clip's
own peak. After D-16 normalisation every clip has identical RMS, so this is not
measuring *level* — it measures **how the energy is distributed in time**:

| Class | Temporal structure | Expected `silence_ratio` |
|---|---|---|
| `gunshot` | one brief transient, quiet either side | **high** |
| `chainsaw` | continuous motor | low |
| `ambience` | steady, energy spread evenly | low |
| `human_voice` | syllabic, short gaps between words | moderate |

**A gunshot genuinely is a brief burst inside an otherwise quiet window.** That
is not an artefact of how the file was packaged — it is what a gunshot *is*.
A classifier that uses temporal sparsity to separate impulsive from continuous
sounds is doing acoustics, not exploiting the corpus.

This is the same distinction F-28 drew between **level** (set by the recording
chain, a confound) and **shape** (set by the source, genuine). `silence_ratio`
sits on the shape side.

---

**The argument against, which is not weak.**

Padding *does* inflate this feature, and the inflation is not hypothetical:

- `kaggle_firearms58` is 1,450 clips of exactly **0.5 s**. Windowed to 3.0 s,
  **83% of every one of those clips is material that was not in the original
  recording** (F-18).
- The measured drop from +22.7% to +6.6% when silence padding was replaced with
  real ambience proves a substantial part of the original signal *was* artefact.
- The rise back to +10.7% after randomising the mix gain and event position is
  unexplained. It may be the randomisation itself adding variance that
  correlates with class, since only short clips get padded at all — and short
  clips are disproportionately `gunshot`.

**That last point is the strongest objection: the clips that receive padding are
not a random sample of the corpus.** If `gunshot` is over-represented among
padded clips, then padding-induced sparsity correlates with `gunshot` for
reasons that have nothing to do with acoustics.

---

**Why this is being flagged rather than quietly applied.**

Relabelling an inconvenient leak as "genuine signal" is exactly the move
someone makes to flatter a result. The reasoning above has to stand on the
acoustics alone; the fact that it makes a number look better is not evidence
for it.

**The honest position:** the feature is *mixed*. Part of the lift is real
temporal structure and part is padding artefact, and **the current experiment
cannot separate them**, because padded and unpadded clips are not balanced
across classes.

**Test that would settle it, not yet run:** measure `silence_ratio` lift on
*only* clips that were never padded — those longer than 3.0 s before windowing.
If the lift survives on unpadded clips alone, it is genuine. If it collapses,
it was artefact and this reclassification is wrong.

---

**---

**TEST RUN 2026-09-18 — notebook 02 §7.2. Both positions were partly right.**

| Subset | Clips | `silence_ratio` lift |
|---|---:|---:|
| all clips | 2,978 | **+10.4%** |
| **never padded** (raw length ≥ 3.0 s) | 2,525 | **+6.2%** |
| padded (raw length < 3.0 s) | 453 | — |

**The lift survives on clips that were never padded**, so genuine temporal
structure is real: `silence_ratio` is not purely an artefact.

**But roughly 40% of the lift was artefact.** +10.4% falling to +6.2% means
about four points came from packaging rather than acoustics. Presenting the
full +10.4% as "genuine content" would have overstated it substantially.

**And the skew objection was correct, emphatically:**

```
gunshot          77.5% of padded clips
human_voice      17.7%
animal_normal     3.1%
animal_distress   1.8%
```

Padding is applied almost entirely to gunshots — `kaggle_firearms58`'s 1,450
half-second clips dominate the padded set (F-18). So padding-induced sparsity
does correlate with `gunshot` for reasons unrelated to sound.

**Revised position, replacing both earlier readings.** `silence_ratio` is a
**mixed feature**: roughly **+6.2% genuine** temporal structure and roughly
**+4.2% artefact** concentrated in a single class.

- The original label ("pure padding leak") was **wrong** — it would have
  discarded real signal.
- The reclassification ("partly genuine") was **right in kind but too generous
  in degree** — it implied the whole lift was legitimate.
- **Quote +6.2% as the genuine component**, and state the padded-clip skew as a
  known limitation wherever `gunshot` performance is reported.

**What this says about the method, not just the feature.** The reclassification
rested on an argument that sounded right, and an argument that sounds right is
not a measurement. The test took one cell and overturned a substantial part of
it. **Any judgement that changes how a number is read should arrive with the
experiment that could refute it — run, not merely proposed — before the number
is quoted anywhere.**

**Status:** resolved by measurement. Genuine component +6.2%, artefact
component ~+4.2%, class skew documented. Outstanding: reduce the artefact by
giving `kaggle_firearms58` real onsets instead of centring every 0.5 s clip.

---

### C-04 · Four remedies were recorded as done while being absent from the code

*2026-09-18* — found by auditing notebook 02's outputs against its own plan,
after the class-composition table showed `chainsaw: 80 sampled, 1 rig`

The verification in §7 was passing on the things it measured, which made it easy
to miss that several remedies had never run at all. Each failure had a different
mechanism, and the mechanisms are more useful than the list.

---

**1. Rodopi events parsed, never expanded (D-22).**

§2.4 parsed 535 chainsaw onsets out of the TextGrids and printed them. The
recordings were then marked `SEE_EVENTS` — a sentinel meaning *"do not use this
file directly, its labels live in the events table"*. That was correct: a
30-minute recording is not a training clip.

**The step that turns events into rows was never written.** The sentinel
excluded the files and nothing re-included them, so the entire acquisition sat
in the corpus contributing nothing:

```
chainsaw:  80 sampled, 1 rig, 80 available      <- ESC-50 only
from events: 8                                  <- 8 files parked, 0 windows cut
```

**Why it survived review.** The parse printed encouraging numbers — 535 events,
7.61 h of ambience — and those numbers were true. A print statement proves a
computation ran; it says nothing about whether its result was used. The claim
*"the chainsaw gap is closed"* was made on the strength of a parse, not an
integration.

**2. Multi-labels stored where nothing reads them (D-21).**

D-21 tagged 234 Freesound clips as containing both ambience and a vehicle, and
wrote the second label to a `cls_extra` column. The sampler groups by `cls`.
`cls_extra` was never read by anything, so all 234 counted as ambience and
`vehicle` stayed at 80 clips from one rig.

**A truth recorded in a column nothing reads is worse than one not recorded at
all, because it looks handled.** The underlying error is representational: a
clip that genuinely belongs to two classes cannot be expressed by one column,
and the side-column workaround hid that rather than solving it.

**3. D-08 never built, and an automated check said otherwise.**

Tsavo ambience mining was agreed on 2026-09-14, listed in this notebook's own
plan, and skipped. Worse, a check run to confirm it reported **present** —
because it searched the whole notebook for the strings `silence` and `gbif`,
both of which appear elsewhere: `silence_ratio` is a probe feature and
`gbif_tsavo_sounds` is a key in the `SOURCES` dict.

**Grepping for a topic word matches prose, comments and unrelated identifiers.**
The check should have looked for the *function that does the work*, in code
cells only. A verification that cannot fail is not a verification.

**4. Augmentations reported as missing when they were correctly deferred.**

The same audit listed `random_gain` and `band_limit` as unapplied remedies. That
was wrong in the opposite direction — they are **augmentations**, and baking
them into a cache would defeat them:

| | baked into cache | applied per epoch |
|---|---|---|
| each clip gets | one fixed gain, forever | a different gain every epoch |
| the model learns | "this clip is quiet" | "level carries no information" |

They belong in the training loader, not the preparation pass. **An audit that
flags correct design as a defect costs as much trust as one that misses a real
defect**, and this one did both in the same pass.

---

**What the four have in common.** Every one passed a plausible check:
a print statement, a populated column, a string match, a list of function names.
None of those checks asked the only question that matters — *does this change
what the model is trained on?*

**Practice adopted:** a remedy is verified by measuring its effect on the
training set, never by confirming that its code exists. The class-composition
table (`sampled`, `rigs`, `D13_runnable`) is now the gate: a remedy that does
not move those numbers has not landed, whatever the code says.

**Status:** all four addressed in notebook 02 §2.6–2.9. Rodopi events expanded
into windows, multi-label rows exploded, D-08 mining implemented, and the
augmentation deferral documented as deliberate rather than left to look like
an omission.

---

### C-01 · "human_voice has 6 files, not trainable"
*2026-09-14*

**Wrong.** I judged the class on file count. Those 6 files are 34 minutes of
audio, which windows into 677 to 1,355 clips — comfortably enough to train a
class. The real defect is bandwidth, not quantity (F-03).

**Lesson:** for audio, file count is close to meaningless. Measure **duration**.
One 24-hour file (`congo_soundscapes`) outweighs 9,000 short clips.

---

### C-02 · "There is no human-versus-animal classifier in the blueprint"
*2026-09-14*

**Wrong.** I searched the blueprint HTML for phrases like "human interruption"
and "animal to animal", found nothing, and told the user the capability they
remembered did not exist. It does exist, under different wording: the detection
table distinguishes **Predator-Prey (normal wildlife activity, no action)** from
**Animal Distress (wildlife under threat)**. That is precisely the distinction
they were describing.

**Lesson:** when a user insists they remember a feature, search the source for
the *concept* under several phrasings before concluding it is not there. A
negative grep result is weak evidence, not proof of absence.

---

## How the acoustic branch works, end to end

Written out in full because it is the thing being built, and because several
conversations were lost re-deriving it. This section is the reference for
implementation.

### What it outputs, per 3-second window

```
sensor tsavo-e-041   ·   04:12:07   ·   3-second window

    DETECTED                          SCORE    VERDICT
    -----------------------------------------------------
    +  gunshot                         0.87    THREAT
    +  animal_distress                 0.71    threat evidence
    +  human_voice                     0.64    THREAT
    +  ambience                        0.93    normal
    -  vehicle                         0.03
    -  chainsaw                        0.01
    -  animal_normal (predator-prey)   0.08
    -----------------------------------------------------
    silence_anomaly                    no      baseline steady
    unknown_anomaly                    no      matches known sounds

    RISK SCORE              0.87   HIGH
    WHY                     gunshot at high confidence, corroborated by
                            human voice and animals in distress, same window
    CLASSIFICATION QUALITY  0.81   good, clear signal, low background noise
```

Several detections at once, each named, each marked threat or normal, plus a
risk score, a reason, and a quality rating. Nothing is forced to pick one label.

### The pipeline

```
15 source folders, mixed formats, 8-48 kHz, mono and stereo, 0.5 s to 24 h
        |
        |  decode -> resample to 16 kHz -> average to mono -> window to 3.0 s
        v
   48,000 float32 samples          every clip, every source, identical shape
        |
        +---------------------------+
        |                           |
        v                           v
   YAMNet (frozen)            BirdNET (frozen)
   1024-d embedding           1024-d embedding
        |                           |
        +------------+--------------+
                     v
              concatenate -> 2048-d           (D-11, early fusion)
                     |
                     v
              small trainable head
              7 independent sigmoids          (D-07, multi-label)
                     |
        +------------+------------------+
        v                               v
   threat_map lookup            rule detectors (no training)
   verdict per class            silence_anomaly, unknown_anomaly
        |
        v
   noisy-OR over threat classes
   p_acoustic = P(human-origin sound present)
```

### Why the heterogeneity stops mattering

Everything upstream of the 48,000-sample line is format wrangling. After it,
a Katsis WAV from Belize and a Xeno-Canto MP3 from Kenya are the same array
shape, and the model cannot tell which folder a clip came from. The dataset
boundary ceases to exist at ingest.

### Why so little training data is needed

The backbones are not trained. They are pretrained feature extractors, and
only a small head is fitted:

```
3 s clip  ->  frozen backbones  ->  2048 numbers  ->  ~6,000 trainable params
              (~3.7M params, untouched)
```

Fitting a few thousand parameters on roughly 20,000 examples is a comfortable
ratio. Training the backbones from scratch would need millions of examples.

### How training actually proceeds

Not one pass over everything. Thousands of small corrections:

```
1. take 32 random rows from the WHOLE table, classes and sources mixed
2. model scores them
3. compare to true labels -> one "wrongness" number
4. nudge the head's weights slightly
5. repeat with a new random batch, thousands of times
```

Because it is many small nudges rather than one lesson, the model will seize
on **any** pattern that reduces error fastest, including a fake one. That is
why F-02, F-03 and F-07 matter: every one of them is a fake pattern that would
work on the training set and fail in Tsavo.

### The risk formula

```python
p_acoustic = 1 - PROD(1 - score[c])   for c where threat_map[c] == "threat"
                                      i.e. gunshot, vehicle, chainsaw, human_voice
```

Any one human-origin sound raises risk. Several together raise it further.

`animal_distress` is deliberately excluded from this product. It never raises
risk on its own, because an alarm call does not encode its own cause: an
elephant alarms at a lion exactly as it alarms at a poacher. It only acts as
corroboration when a human-origin class also fires, which is the fusion-layer
answer to "human interruption or ordinary animal activity".

---

### C-03 · F-15 overstated the bandwidth shortcut; the probe measured it as absent
*2026-09-14* — remedy 1 of 5, applied, and it corrected a claim I had made from reasoning alone

**What I claimed (F-15):** field audio is 8 kHz and curated archives are
44.1/48 kHz, so bandwidth encodes provenance; `animal` is never below 16 kHz
and `human_voice` never above 8 kHz; therefore a model could score well on
those classes without learning sound. I upgraded D-02 from *recommended* to
**mandatory** on that basis.

**What the probe measured.** Two features per clip and nothing else, both
describing only where spectral energy stops (95% rolloff, and fraction of
energy above 4 kHz), loaded exactly as ingest will load them — resampled to
16 kHz — so the probe tests the shortcut that *survives resampling*:

```
chance (predict majority class) :  41.6%
BANDWIDTH-ONLY PROBE            :  37.9%     <- BELOW chance
source-only baseline (folder)   : 100.0%
```

729 clips, four classes, 5-fold stratified cross-validation.

Per-class recall from bandwidth alone:

| Class | Recall | n |
|---|---:|---:|
| ambience | 0.000 | 140 |
| animal | 0.561 | 303 |
| gunshot | 0.364 | 280 |
| human_voice | 0.667 | 6 |

**Why the reasoning failed.** It was right about the *mechanism* and wrong
about the *magnitude*, for a reason already sitting in the notes: **Katsis
supplies both gunshot and ambience at 8 kHz.** Those two classes are 420 of the
729 clips, and both span the full bandwidth range, so bandwidth cannot separate
the bulk of the corpus. The same-rig negatives kept for F-01/F-02 turn out to
have neutralised F-15 as a side effect.

Residual signal does exist for `animal` (0.561 recall against ~0.416 chance),
which is the part of F-15 that was real. `human_voice` scores 0.667 on **six
clips**, which is noise, not evidence.

**What changes:**

- **D-02 returns to *recommended*, not mandatory.** It stays worth doing: it is
  cheap, it is independently justified by distance attenuation (a gunshot 2 km
  away is genuinely band-limited), and it removes the residual `animal` signal.
  But it is no longer load-bearing.
- **Remedy 3 (downsample everything to 8 kHz) is not justified by this
  evidence.** It would discard 4-8 kHz content across the whole corpus to fix a
  problem measured at below chance. Park it unless the hardware decision makes
  8 kHz the deployment reality anyway.
- **Remedy 4 (domain-adversarial training) is not justified either**, on this
  evidence. That is roughly a week of work avoided.

**What does NOT change.** The **source-only baseline is still 100%** (F-02).
Bandwidth is not how a model would cheat, but *something* about source identity
still identifies the class perfectly. A neural network sees the full spectrum,
not two summary numbers, and can extract far subtler fingerprints — room tone,
microphone response, codec artefacts. **The probe rules out one specific
cheat, not cheating in general.** D-13 (leave-one-source-out) remains the only
remedy that tests for the general case.

**Method note for the thesis.** The probe is a cheap, general technique worth
describing in Chapter 3: before training, ask whether a trivial model using
only a suspected shortcut feature can predict the label. It costs minutes and
it either confirms a hazard or, as here, prevents weeks of unnecessary
mitigation. Re-run it on augmented audio to demonstrate that an augmentation
actually removed what it was meant to remove.

---

## References for the thesis

Found while researching the bandwidth confound (F-15) and the source shortcut
(F-02). These belong in Chapter 2 (literature) and Chapter 3 (methodology,
justifying the augmentation and evaluation protocol).

> **Verification status:** URLs and titles confirmed by retrieval on
> 2026-09-14. **Author lists and exact publication venues are NOT yet
> verified** and must be checked before they enter `references.bib`. This
> project has been burned once already by a fabricated citation
> (Campos et al. / PAWS) and once by a misattributed one (Gathura / Kyale).
> Do not copy these into the bibliography until each has been opened.

### Directly on shortcut learning in audio

| Ref | Title | Why it matters here |
|---|---|---|
| **arXiv:2605.13672** | *SpurAudio: A Benchmark for Studying Shortcut Learning in Few-Shot Audio Classification* | **The closest prior work to F-02/F-15.** Mixes foreground events with unrelated background textures to induce spurious correlations, then varies them at test time to separate genuine foreground learning from shortcut reliance. Reports that state-of-the-art audio classifiers degrade severely when the correlation is broken, **and that the vulnerability persists in large pretrained audio foundation models** — i.e. YAMNet and BirdNET do not protect us. Cite when justifying D-02, D-13 and the bandwidth probe. |
| **arXiv:2601.17782** | *Shortcut Learning in Binary Classifier Black Boxes: Applications to Voice Anti-Spoofing and Biometrics* | Same failure mode in a neighbouring audio domain. Useful for arguing the problem is general to audio, not peculiar to this corpus. |
| **arXiv:2603.16201** | *Robust Generative Audio Quality Assessment: Disentangling Quality from Spurious Correlations* | Source for **remedy 4**: applies domain-adversarial training to force the encoder to be invariant to domain factors, reporting improved robustness and generalisation. |

### General shortcut / spurious-correlation literature

| Ref | Title | Use |
|---|---|---|
| **arXiv:2402.12715** | *Spurious Correlations in Machine Learning: A Survey* | The survey to cite for the general framing in Chapter 2. |
| **arXiv:2412.05152** | *Navigating Shortcuts, Spurious Correlations, and Confounders: From Origins via Detection to Mitigation* | Organises the field into origins / detection / mitigation, which maps cleanly onto our five remedies. Good structural citation for the methodology chapter. |
| **arXiv:2308.12553** | *Don't blame Dataset Shift! Shortcut Learning due to Gradients and Cross Entropy* | Argues shortcut learning arises from the optimisation itself, not only from biased data. Relevant because it means **curating the corpus alone will not save us** — the augmentation and adversarial remedies are doing necessary work. |

### Preprocessing practice (bioacoustics)

Standard practice confirmed across bioacoustic model documentation: audio is
converted to mono, resampled to a single model-specific rate, and cropped or
padded to a fixed duration; models differ in their required rate (16 kHz for
ProtoCLR, 22.05 kHz for EAT, 32 kHz for ConvNeXt and BirdMAE), which supports
D-01's insistence that resampling be uniform across sources. Waveform-level
augmentation with multi-label mixing, additive background noise and gain
perturbation is also standard, which supports D-02 and O13.

Also relevant, and already in the project bibliography:

- **Hill et al. (2018)**, AudioMoth — supports the claim in F-15 that 8 kHz is
  a deliberate field configuration for battery and storage, not a defect.

---

---

## Open questions

- [x] ~~Do `vehicle` and `chainsaw` feed fusion as threats?~~ **Settled by F-10:**
      the blueprint assigns each its own response action, so yes, they are threats
      in their own right. Remains open only for `chainsaw`, which still has no data
      until ESC-50 is decoded (F-04)
- [x] ~~Add `alarm_call` as a distinct class?~~ **Superseded by D-09**, which splits
      `animal_call` into `animal_distress` and `animal_normal` per the blueprint's
      own taxonomy. The 207 Xeno-Canto alarm recordings feed `animal_distress`
- [ ] Sign off D-09 before `config.yaml` is edited: 7 trained classes + 2 rule-based
      detectors, and `p_acoustic` redefined as P(human-origin sound present)
- [ ] Is `chainsaw` distinct enough from `vehicle` to justify its own class, or should
      they merge into one `machinery` class? Both are engine-driven and both mean
      unauthorised human machinery in a protected zone
- [ ] After D-08, is there enough real Tsavo ambience to hold out a Tsavo-only
      ambience test set, or does it all have to go to training?
- [ ] Onset-aware windowing for positive classes — implement or defer? (F-05)
- [ ] What is the source-only baseline accuracy on the full corpus? (F-02)
- [ ] Does Congo soundscape need per-window screening, or is all 24 h usable as
      ambience? It is real forest audio, so it may contain non-ambience events.
- [ ] Xeno-Canto recordings are weakly labelled by species, with variable
      lead-in silence. Same F-05 problem, different class.
- [ ] Is BirdNET's expected input identical to YAMNet's (16 kHz, 3 s)? If not,
      the normalisation contract D-01 needs a per-backbone branch.

---

---

## Acquisition log

### 2026-09-14 · Common Voice Swahili — first token attempt failed

A key was supplied for the Hugging Face download. Verified against
`huggingface.co/api/whoami-v2` before use: **rejected, HTTP 401**. The string
was 64 lowercase hex characters with no `hf_` prefix — not the shape of a real
HF access token (`hf_` + ~37 chars). Likely copied from the wrong place, or is
a key for a different service.

**Not recorded here:** the key itself. Never committed, never logged.

Correct token source: [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens),
role "Read" is sufficient. Also requires accepting the dataset terms once,
logged in as the same account, at
[huggingface.co/datasets/mozilla-foundation/common_voice_17_0](https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0)
before a token will actually authorise the download.

**Status:** superseded, see next entry — the download platform itself has moved.

### 2026-09-14 · Correction: Common Voice moved to Mozilla Data Collective

The `commonvoice.mozilla.org/en/datasets` flow referenced earlier in this file
is **out of date**. Confirmed by web search: effective October 2025, Common
Voice datasets (now at version 23.0, 149 languages, plus new "Spontaneous
Speech" recordings) are distributed exclusively through **Mozilla Data
Collective**, a separate platform from both the old Common Voice site and
Hugging Face.

**Correct source:**
[datacollective.mozillafoundation.org/datasets](https://datacollective.mozillafoundation.org/datasets)

Requires its own account and its own terms acceptance — **not** a Hugging Face
account, and any key it issues will not be an `hf_...` token. Format not yet
confirmed; will be verified against the right endpoint before use, same
practice as the first (failed) attempt.

**Status:** open, key format pending verification.

### 2026-09-14 · Confirmed: the Hugging Face mirror is dead, not just superseded

Fetched `huggingface.co/datasets/mozilla-foundation/common_voice_17_0` directly.
The dataset files are gone; the page itself now shows empty and states:

> "Effective October 2025, Mozilla Common Voice datasets are now exclusively
> available through Mozilla Data Collective."

**huggingface.co/settings/tokens is no longer relevant to this acquisition at
all.** No HF account or token is needed for Common Voice going forward — the
earlier guidance pointing there is retired. Mozilla Data Collective is the only
path.

**Status:** confirmed dead end, do not revisit.

### 2026-09-14 · Mozilla Data Collective key confirmed working, two datasets selected

The key given earlier (rejected by Hugging Face) was never an HF key — it is a
valid **Mozilla Data Collective** key, created under credential name "TREVOR".
My earlier test was against the wrong service; the mismatch was mine, not a bad
key.

**API confirmed live:** `Authorization: Bearer <key>` against
`https://mozilladatacollective.com/api/...`. Verified with `GET /datasets`,
`GET /datasets/filters`, `GET /datasets/{id}` — all working, all public data
matches what the site shows.

**Search for locale `sw` returned three results:**

| id | Name | Price | Size | Format | Notes |
|---|---|---|---|---|---|
| `cmt7e4pfp004nnz08j3shtpcx` | Free Form Sheng (code-switching) | **$10,500** | 87 MB | WAV | rejected — paid, and Sheng not pure Swahili |
| `cmqim4c1000tmnr07zq3vwhor` | Common Voice Scripted Speech 26.0 — Swahili | free (CC0) | 22.4 GB | MP3 | crowd-sourced, many speakers, Swahili speakers worldwide |
| `cmocxuhkn00y4md07d8bllj2x` | Read Speech in Kenyan Swahili (6h) | free (CC-BY-NC-4.0) | 1.7 GB | WAV | **single anonymous male speaker**, CLEAR Global / Gamayun kit, 4,700 utterances, Kenyan accent specifically |

**Decision: pull both.** The Kenyan set is regionally closer to a real Tsavo
deployment but is one speaker — on its own it risks teaching the model one
voice rather than Swahili speech in general, the same shortcut problem in a
new shape. Common Voice adds speaker diversity; the Kenyan set adds accent
match. Together they cover each other's weakness.

**Blocked on:** `POST /datasets/{id}/download` returns `403 Terms must be
accepted before downloading` for both, even with a valid key. This is a
**per-dataset** gate that has to be clicked through the website while logged
in — the API cannot accept terms on your behalf. Sent the two dataset URLs for
manual accept; will retry the same API call once done.

**Update 2026-09-14 evening:** terms accepted, downloads started via the
website. `kenyan-swahili-read-speech.tar.gz` (1.6 GB) **complete** in
`~/Downloads/`. Common Voice 26.0 Swahili (22.4 GB) **still downloading**,
roughly 1.5% at time of writing. Neither is extracted into `data/acoustic/`
yet.

**Status:** key working, waiting on terms acceptance (2 clicks) on:
- [cmocxuhkn00y4md07d8bllj2x](https://mozilladatacollective.com/datasets/cmocxuhkn00y4md07d8bllj2x)
- [cmqim4c1000tmnr07zq3vwhor](https://mozilladatacollective.com/datasets/cmqim4c1000tmnr07zq3vwhor)

**Not recorded here:** the key itself.

---

---

## External data still to fetch

| What | Where | Why |
|---|---|---|
| **`ddd-kenya-luhya-70hrs-asr`** | Mozilla Data Collective, id `cmkh2stj6004mmj0751rn8vq6` — resolve with `GET /api/datasets?locale=luy` | Many-speaker full-band Kenyan speech for `human_voice`. **Replaces Common Voice, which is delisted (F-24).** CC-BY-4.0. Subsample; do not take all 14.9 GB |
| **ESC-50** | [github.com/karolpiczak/ESC-50](https://github.com/karolpiczak/ESC-50) | The only source for `vehicle` and `chainsaw` (F-04); ships per-clip labels |

Save both under `data/acoustic/<source_name>/`, matching the existing layout.
