# Defect register — acoustic branch

*Opened 2026-09-19, after notebook 02's first full run and a cross-document audit.*

### What the prefixes mean

| Prefix | Means | Where it lives |
|---|---|---|
| **DEF-n** | **Defect** — open, needs fixing | this file |
| **L-n** | **Limitation** — permanent, cannot be fixed, must be stated in the thesis | this file |
| **F-n** | **Finding** — something discovered about the data | `notebooks/ACOUSTIC_NOTES.md` |
| **D-nn** | **Decision** — a choice made and justified | `notebooks/ACOUSTIC_NOTES.md` |
| **C-nn** | **Correction** — something this project got wrong and fixed | `notebooks/ACOUSTIC_NOTES.md` |
| **O-n** | **Objective** — the thesis objectives O1–O24 | `docs/ROADMAP.md` |

**One page. Every open item, numbered, with its severity and its fix.**
When something is fixed, move it to §4 with the commit that closed it.

| | |
|---|---|
| **Open, blocking** | **2** — §0 items 6 and 12 (parameterise the contract; install the ML stack) |
| **Open, quality** | **1** — DEF-3 only (real-audio mixing, O13 work) |
| **Open, contract** | **3** — §0 items 7, 8, 9 (D-34: ambience padding at 5 s / 10 s, decode on the fly, provenance) |
| **Open, hygiene** | **2** — §0 items 10, 11 (`beats_bio` handle, `perch_v2` version) |
| **Permanent limitations** | **9** — cannot be fixed, must be stated in the thesis |
| **Closed** | **18** — DEF-1/2/4/6/7/8 (2026-09-19), C-14/C-15/C-16 (2026-10-04) |

> **2026-10-04 — C-17 closed the same day it was found.** `adapt()` padded
> after normalising, so RMS reaching the models ranged 0.0274 (clap) to 0.0500
> (yamnet) — level variance *between* backbones, where F-19's guarantee is zero
> variance. Found by writing the test for D-34, not by review. Fixed by
> normalising last; verified at all six shapes on the live path.

> **2026-10-04 — two new permanent limitations, from F-36 and F-37.**
> **Bandwidth:** 21% of clips have a source at or below 16 kHz and gain nothing
> from re-decoding — 77% of `chainsaw`. **Duration:** `gunshot` sources reach
> 5 s in 7.3% of cases and 10 s in 0.6%, so `perch_v2` and `clap` see mostly
> synthesised context on the project's primary class no matter what. Neither is
> a bug. Both must be stated.

> **2026-09-19 — DEF-1, DEF-2, DEF-4, DEF-6, DEF-7 and DEF-8 are closed.**
> Notebook 02 was re-run end to end: **37/37 cells, 0 errors**, every class
> clears the split floor, the fresh-process readback passes, and the new
> assertion was verified to fail against both of the original bugs. What
> remains is **DEF-3** (mix `human_voice` into real ambience — O13 work, a
> separate pass) and **DEF-5** (decide the 2,500-per-class cap deliberately).

---

## 0 · Open work — the short list

*Everything below this section is detail. This is what is actually left.*

| # | What | Type | Where it happens |
|---|---|---|---|
| ~~**1**~~ | ✅ **DONE 2026-09-20.** FSC22 + five hand-picked field Freesound chainsaws ingested. `chainsaw` test is still 25 clips — that is the floor, and its testable pool is capped — but now from **4 rigs**, and **141 field-recorded Rodopi clips** sit in `test_bandlimited`. Diversity, not volume (F-35, C-12, C-13) | done | — |
| **2** | **`animal_distress` bundles two unrelated sounds** — 207 bird alarms + 85 elephant rumbles under one label, one decision boundary covering both | labelling | notebook 02 re-run, no new data |
| **3** | **`human_voice` 83% predictable from packaging** (DEF-3). Mixing into real ambience closes it. Spec is safe and test-enforced; the implementation is per-epoch | scheduled | notebook 04 |
| **4** | **Codec augmentation** (L-1) — re-encode randomly at train time so the model cannot rely on encoder fingerprints | augmentation | notebook 04 |
| **5** | **Send the KWS ambience ask** (L-2) — the request is already written in `docs/DATA_REQUIREMENTS.md` §2.3 and has never been sent | outreach | not code |

| **6** | **Parameterise the D-01 contract on `(sr, sec)`** and extend `verify_prepared_corpus.py` to assert the invariant per rate (D-34) | **blocking** | notebook 02 |
| **7** | **Extend ambience padding to the 5 s and 10 s windows** — train-split pool only, rate-matched (D-34, F-37) | contract | notebook 02 |
| **8** | **Decode per-backbone input on the fly** in the embedding pass instead of upsampling the 16 kHz cache (D-34, F-36) | contract | notebook 03 |
| **9** | **Record `(sample_rate, clip_seconds)` and the ffmpeg version** beside each embedding store (D-34) | provenance | notebook 03 |
| **10** | **`beats_bio` model handle is `UNRESOLVED`** — BEATs is not a transformers architecture; pick an EarthSpeciesProject checkpoint (C-14) | blocked | `config.yaml` |
| **11** | **`perch_v2` version pin unconfirmed** — spec verified correct for Perch 2.0, but the handle resolved to 1.x. The `_probe_dim` check will report it (C-14) | unverified | `config.yaml` |
| **12** | **No ML framework installed** — 0 of 6 backbones runnable. Must go in a **separate venv**: `laion-clap` and `panns-inference` will downgrade `numpy` 2.4.6 / `pandas` 3.0.5 | **blocking** | environment |

**6 must be done before 8.** Re-decoding without the parameterised contract
reintroduces the duration and level shortcuts, differently for each backbone.
7 and 8 are then one notebook-02/03 pass. 10, 11 and 12 are prerequisites for
any embedding run at all.

**1 and 2 are one notebook-02 re-run together.** 3 and 4 both wait on
notebook 04. 5 is an email.

> **A sixth item was here and has been withdrawn.** It proposed making
> `kaggle_firearms58` train-only, to keep padded clips out of the reported
> splits. Checking the rig first would have stopped it — see L-7.

---

## 1 · Blocking — fix before any model is trained

### DEF-1 · The train/test split is unusable for 5 of 7 classes

> ✅ **CLOSED 2026-09-19.** Replaced by the stratified grouped split (D-29). `gunshot` went from 0 calibration clips to 271; every class clears the floor of 25; the assertion was tested against both original bugs and fails on each.

**What it is.** Five classes have too few clips in a split to be used at all.

```
class            calib   test   xdom   train    problem
gunshot              0      0     87    2411    no calibration, no in-domain test
human_voice          0     16      0    2483    no calibration, test unusable
animal_distress      0     85      0     207    no calibration
chainsaw            80      3      0     535    3 test clips
vehicle             79    205      0      29    29 training clips
```

**Why it happened.** The split sorts recordings by **file modification time**, and
mtime records when a corpus was *downloaded or decoded*, not when it was
recorded. mtime clusters by download batch and each batch is mostly one class,
so whole classes fall inside or outside the cut. ESC-50 was decoded last
(a parquet memory problem), so `chainsaw` and `vehicle` went to calibration.
Katsis was first, so every `gunshot` went to train.

**Why nothing caught it.** Every existing assertion was about *leakage* — no
recording in two splits — and all of them passed, correctly. None asked whether
a class had enough rows on each side to be usable.

**Why it is blocking.** Calibration is contribution **N1**, the central claim of
the thesis. A class with zero calibration clips cannot be calibrated. A class
with three test clips cannot have a precision reported.

**Fix.** Replace the mtime sort with a stratified group assignment:

```
1. FORCE    Vietnam -> test_crossdomain (D-24); band-limited -> train (D-03)
2. GROUP    build a class-count vector per recording
3. TARGET   per class: 15% to calib and test, never below a floor of 25
4. ORDER    sort recordings RAREST-CLASS-FIRST          <- the step that fixes it
5. ASSIGN   whole recording to whichever of calib/test has the largest
            deficit on that recording's rarest class
6. ASSERT   print the per-class table and FAIL if any class is under the floor
```

Step 4 is the crux. Assigning by volume lets `gunshot`'s 2,498 clips fill the
quota while `vehicle` takes leftovers — a milder version of the same bug.
Scarcest class claims first.

**Simulated on the real manifest — every class clears the floor:**

```
split            train  calib  test  test_crossdomain
ambience          1620    206   206               460
animal_distress    204     44    44                 0
animal_normal     1747    375   375                 0
chainsaw           568     25    25                 0
gunshot           1869    271   271                87
human_voice       1751    374   374                 0
vehicle            219     47    47                 0

[PASS] every class clears the floor of 25
[PASS] 0 of 10,254 recordings straddle splits
[PASS] band-limited occupy only train + test_crossdomain (D-03 holds)
```

**Cost:** one re-run of notebook 02. The prepared clips are cached and
content-addressed, so no audio is reprocessed.

**Side effect to declare:** D-05's chronological calibration is abandoned. Its
intent — calibrate on data recorded *after* training data — was never actually
achieved, because mtime is download order. Real capture timestamps do not exist
for most of these corpora. A seeded stratified split with the limitation stated
is more defensible than a split ordered by download history.

---

### DEF-2 · The multi-label training target is ambiguous

> ✅ **CLOSED 2026-09-19.** The manifest now carries a `labels` column — a 7-element multi-hot vector per clip (D-30). 46 clips have more than one hot bit, confirming the rule and correcting D-21's "266".

**What it is.** `config.yaml` declares a multi-label head:

```yaml
head_activation: sigmoid
loss: binary_crossentropy
```

But the manifest encodes labels two ways at once:

```
rows carrying a second label in `cls_extra` : 46
paths appearing under more than one `cls`   : 102
```

D-21's note claims *"exploded 266 multi-label rows … these clips now count
toward BOTH labels."* That is true for **46** of them. The other 220 are
separate 3-second windows of the same recording, each carrying one label.

**Why it is blocking.** Notebook 04 cannot build a training target without a
rule, and guessing produces a silently wrong one.

**Fix.** State the rule, implement it, assert it:

```
target(clip) = multihot( {cls} ∪ {cls_extra if present} ),  keyed on clip_id
```

`clip_id` is unique (verified: 11,208 rows, 11,208 distinct ids), so every clip
resolves to exactly one 7-dimensional target. 46 clips get two hot bits; the
rest get one. Correct the D-21 note from 266 to 46.

---

## 2 · Quality — will degrade results, not prevent them

### DEF-3 · `human_voice` is 83% predictable from packaging alone

> ⚠️ **Spec corrected 2026-09-19 — it permitted a leak.** The remedy itself is
> still open (it belongs in the training loader, not the cache), but the
> specification said:
>
> ```yaml
> backgrounds: [xenocanto_kenya, gbif_tsavo_sounds]   # raw source folders
> ```
>
> Naming **folders** rather than manifest rows means an implementation could
> mix ambience that now sits in `calib` or `test` into a training clip —
> **test audio inside training data.** None of notebook 02's assertions would
> catch it, because they check the manifest and this routes around it.
> Measured: **268 of the 915 candidate background clips are in calib/test.**
>
> Now specified as `source: manifest`,
> `restrict_backgrounds_to_split: train`, with `apply_to` naming the five
> classes that get a background (excluding `ambience` and `animal_normal`,
> which *are* background). Two tests in
> `tests/test_acoustic_config_contract.py` enforce both, so the guard cannot
> be dropped silently the way C-08's manifest write was.

```
                 precision    recall  f1-score   support
    human_voice      0.374     0.828     0.516      2499
```

The shortcut probe — given **only** duration, silence ratio, DC offset and
spectral flatness, no audio content — finds `human_voice` 83% of the time.

**Cause.** Luhya and Kenyan Swahili are both *read speech recorded in a quiet
room*. Continuous speech has a distinctive silence-ratio signature.

**This is a domain mismatch, not only a shortcut.** Deployment is a person
talking near a sensor in the bush, over wind and birdsong. A model trained on
clean read speech learns the wrong thing regardless of the probe.

**Fix — already an objective.** `config.yaml` declares `real_audio_mixing`
(O13). Mixing `human_voice` clips into real ambience at varied SNR destroys the
silence-ratio signature *and* makes the class resemble field audio. The same
treatment helps the padded `gunshot` clips.

---

### DEF-4 · Class imbalance is 8.6 : 1 after balancing

> ✅ **PARTLY CLOSED 2026-09-19.** The split fix removes the worst of it — no class is now starved of train or test rows. Imbalance across classes remains (`vehicle` 218 vs `gunshot` 1,869 in train), so class weights in the loss are still required in notebook 04.

`vehicle` 314 against `gunshot` 2,500. This is exactly why the shortcut probe
scored **0.000** on the three smallest classes — a classifier under imbalance
stops predicting them at all.

**Fix.** Class weights in the binary cross-entropy, inversely proportional to
support. Without it the real model reproduces the probe's behaviour and
`vehicle`, `chainsaw` and `animal_distress` are never predicted.

---

### DEF-5 · Training uses 12% of the available data

> ✅ **CLOSED 2026-09-19 — decided, not drifted.** The 2,500-per-class cap **stays**. Adding katsis_background's other 27,000 clips would add rig-specific signal, not generalisable signal: the binding constraint on this corpus is rig diversity, not clip count, and the rig baseline is the number to beat. Training uncapped-with-class-weights is recorded as a future comparison, not an assumption.

```
usable clips in the corpus : 91,417
balanced sample            : 11,208
train split                : 7,977
```

The 2,500-per-class cap is correct for **measuring** the rig baseline — it stops
`katsis_background` dominating. It was never deliberately decided as the right
choice for **training**. With six backbones concatenated that is 6,912
dimensions against 7,968 rows, and 28,000 Katsis negatives plus 24,000 Luhya
files sit unused.

**Fix.** Decide explicitly, and record the decision either way: cap for the
baseline, train on more with class weights. Not obviously wrong as it stands —
but currently an accident rather than a choice.

---

### DEF-6 · One silent clip in the calibration split

> ✅ **CLOSED 2026-09-19.** Clips whose RMS cannot reach the target are dropped and counted, like section 5's failures. One was found and removed: `esc50_vehicle/car_horn/1-26176-A-43.wav`.

```
esc50_vehicle/car_horn/1-26176-A-43.wav   ->  RMS 7.45e-09
```

The 3-second window landed on a silent stretch of the source clip. It is in
`calib`, where `vehicle` had only 79. One clip of 11,209, but it teaches
nothing and sits in a small split.

**Fix.** Drop clips whose RMS cannot reach the 0.05 target, and count them like
the other failures rather than passing them through.

---

### DEF-9 · The reported test set contains no band-limited audio at all

> ✅ **CLOSED 2026-09-19.** `test_bandlimited` added (**D-31**) — 395 clips held out across Katsis, Rodopi and Congo, never trained on, reported separately. The band-limiting gap is now measured instead of guessed.

**What it is.** Checking rig composition after DEF-1 was fixed:

```
rig                  train  calib   test
katsis_audiomoth      1064      0      0   <- TRAIN ONLY
rodopi_aru             729      0      0   <- TRAIN ONLY
swahili_callcenter       6      0      0
congo_elp                1      0      0
                      ----
                      1800  = exactly the band-limited count
```

**This is D-03 working correctly**, not a bug — band-limited sources are
train-only by design. What was never recorded is the consequence:

> **Every reported number is measured on 16 kHz+ audio.** The deployment
> target is an AudioMoth, which is what Katsis and Rodopi *are*. The test set
> is cleaner than anything the field will produce, and the size of that gap is
> **unmeasured**.

It is the mirror of the codec finding: D-03 stops band-limiting inflating the
headline figure, and in doing so makes that figure unrepresentative of the
condition the system exists for. Both halves are true; only one was written
down.

**Not blocking.** The corpus is usable today. This changes what may be
*claimed*, and closing it would let the gap be measured rather than guessed.

**Fix — a fourth split, following D-24's precedent.** D-24 resolved an
identical collision by adding a split instead of bending a rule:

```
test_bandlimited    held-out Katsis and Rodopi recordings
                    never trained on
                    reported SEPARATELY from the headline test split
```

The headline figure stays clean under D-03; the deployment-realistic figure
gets measured. *"Performance degrades by X on band-limited audio"* then
becomes a reportable finding rather than an unknown. One re-run, no audio
reprocessed. Recorded as **F-33**.

---

### DEF-10 · `chainsaw`'s test set is a single source

> ✅ **CLOSED 2026-09-19.** D-31 gives `chainsaw` **143 field-recorded test clips** from Rodopi, where it previously had zero. The headline `test` figure stays D-03-clean at 25 ESC-50 clips; field performance is a separate, honest number.

```
chainsaw  train  568   3 rigs: rodopi 535, esc50 31, freesound 2
          calib   25   2 rigs: esc50 24, freesound 1
          test    25   1 rig : esc50 25          <- single source
```

Every other class draws test clips from **2–4 rigs**. `chainsaw` draws from
one, because its 83 testable clips are 80 ESC-50 plus 3 Freesound — Rodopi,
the only genuine *field* chainsaw source, is 8 kHz and therefore train-only
under D-03.

So the reported `chainsaw` score answers *"can it detect a curated,
close-range ESC-50 recording"* — not *"can it detect a chainsaw across a
forest"*, which is the deployment condition and exactly why Rodopi was
acquired (F-27, D-22).

**Fix.** DEF-9's `test_bandlimited` closes this too: it gives Rodopi
chainsaws somewhere to be evaluated, which is the only way to check whether
those 535 training clips taught anything that transfers.

**If not fixed:** report the `chainsaw` figure as ESC-50-only, with a
bootstrap interval, and state that field-chainsaw performance is untested.

---

## 3 · Hygiene — cosmetic, minutes each

### DEF-7 · The band-limited assertion message is stale

> ✅ **CLOSED 2026-09-19.** The message now reads `[OK] D-03 allows ['train', 'test_crossdomain'] — test_crossdomain is exempt (D-24)`.

```
band-limited clips : 2,347
  splits they occupy: ['test_crossdomain', 'train']  (D-03 requires ['train'])
```

Reads as a violation. It is **D-24 working exactly as designed** — band-limited
Vietnam audio is deliberately held in `test_crossdomain`. Only the message is
wrong.

### DEF-8 · Documented figures drifted from the latest run

> ✅ **CLOSED 2026-09-19.** Figures re-read from the current run: LEVEL −0.3%, DC +0.0%, codec +9.0%, ambience 4.14 h, rig baseline 83.7% balanced / 82.9% within train.

| Figure | Docs say | This run |
|---|---|---|
| LEVEL lift | −0.3% | **+0.1%** |
| DC offset lift | +0.3% | **+0.0%** |
| codec lift | +9.1% | **+9.0%** |
| mined ambience | 4.12 h | **4.14 h** |

All small, none change a conclusion. Sync them so no two documents disagree.

---

## 3b · Current split, for reference

```
split            train  calib  test  test_bandlimited  test_crossdomain
cls                                                                    
ambience          1489    206   206               131               460
animal_distress    204     44    44                 0                 0
animal_normal     1747    375   375                 0                 0
chainsaw           425     25    25               143                 0
gunshot           1748    271   271               121                87
human_voice       1751    374   374                 0                 0
vehicle            218     47    47                 0                 0
```

`test_crossdomain` = cross-**region** (Vietnam, D-24).
`test_bandlimited` = cross-**quality** (8 kHz AudioMoth audio, D-31).
Both are held out of training and reported separately from the headline `test`.

---

## 4 · Permanent limitations — cannot be fixed, must be stated

> **Revised 2026-09-19.** This table previously read *"why no fix exists"* for all seven. That was wrong for four of them. Only L-3 genuinely has no remedy — and that is because nothing is broken.

| # | Limitation | Remedy, or why none exists |
|---|---|---|
| L-1 | **Codec artefacts leak +9.0%** | **REMEDY EXISTS — codec augmentation.** The leak cannot be removed from the data (no lossless originals exist), but re-encoding randomly at train time means the fingerprint varies per epoch and the model cannot rely on it. Already noted for notebook 04. **It also vanishes entirely in production** — one AudioMoth, one codec — so this is a lab-only confound, which means field performance will be *worse* than lab, not better. |
| L-2 | **Tsavo ambience: 4.14 h against 20–50 h** | **PARTIAL REMEDIES.** (a) The 20–50 h figure is this project's own *ask-list* number from `DATA_REQUIREMENTS.md` §2.3, not a mathematical requirement — and that ask **has never been sent to KWS**. (b) O19's rolling-baseline detector needs *continuous* audio, and **31.7 h of it is already on disk**, including a single unbroken 24 h Congo recording — enough to demonstrate the method on real field soundscape. What cannot be had is Tsavo-recorded audio, so O13/O16/O19/O22 are *demonstrated*, not *validated in Tsavo*. |
| L-3 | **Snaring is silent** | **No remedy, and none is needed — nothing is broken.** Snaring produces no acoustic signature, so it is outside the reach of any microphone-based system. This is a scope statement, not a defect: the claim is *"acoustically detectable threats"*, never *"poaching"*. Detectable seismically (SeisSavanna demonstrates geophone detection in savanna), which defines an extension path rather than a permanent blind spot — but that is different hardware and outside this thesis. |
| L-4 | **Vietnam n = 87** | **REMEDY EXISTS — Vietnam is not the only cross-region pair.** Measured regional coverage: Kenya 5,648 clips, Belize 1,064, Greece 729, US 601, Vietnam 547. Belize→Kenya and Belize→Greece transfer are both measurable with far more data than 87 clips. The *Vietnam* result stays n=87 with its interval; the **cross-region claim** need not rest on it. |
| L-5 | **`chainsaw` test ceiling is 83 clips** | 535 of 618 are 8 kHz Rodopi, train-only under D-03. After the split fix, test is **25**. |
| L-6 | **`animal_distress` is thin, and its elephant half is one site** | 292 clips: **207 Xeno-Canto alarm calls across 113 species** plus 85 Amboseli elephant clips. *Corrected 2026-09-19 — previously written as "one species, one site", which describes only the elephant 29%.* The bird half is genuinely diverse; the elephant half is one site. Report per source, never pooled. |
| L-7 | **Padding is 78.5% `gunshot`** | **NO REMEDY NEEDED — the concern was tested and did not hold.** C-05 measured the `silence_ratio` lift on clips that were **never padded**: it survives at **+6.2%**, so the signal is genuine temporal structure, not a padding artefact. A gunshot really is a brief burst in a quiet window. *A remedy proposed on 2026-09-19 — make `kaggle_firearms58` train-only — was **withdrawn**: that rig holds 42+ distinct weapons (Glock, AK, SKS, MP5, Beretta, Remington, FN P90 …), the widest firearm variety in the corpus. Removing it would have left `gunshot` tested on 180 clips from 2 rigs with far less weapon diversity, to fix something C-05 had already ruled out.* Declare the skew; change nothing. |

### What each limitation costs, in objectives

**Only L-2 blocks anything.** The rest narrow what may be *claimed*, not what
can be *built*.

| Limitation | Objectives touched | Effect |
|---|---|---|
| **L-2** Tsavo ambience 4.14 h | **O13** audio-grounded simulation · **O16** autoencoder · **O19** silence anomaly · **O22** weather-adjusted confidence · plus `false_alarms_per_sensor_day` | **Blocks validation, not implementation.** All four are built and demonstrated on available regional audio; none can be *validated on Tsavo*. Demote to **Tier A "illustrative"**, with Tier B validation deferred to partner data. |
| **L-1** codec +9.0% | O7, O7b | Report every arm against the **86.9% rig baseline**, never as raw accuracy. The leak is part of why rig predicts class, so the rig baseline already absorbs it. |
| **L-5** chainsaw test = 25 | O7, O7b | **Under-stated earlier.** `chainsaw` is one seventh of any macro-average, computed from 25 clips. Its interval is wide enough to produce a false arm ranking. Report per-class PR-AUC with intervals, and rank arms only on classes that can support a ranking — naming which. |
| **L-4** Vietnam n = 87 | cross-region transfer (Tier A) | Finding survives; the "cleanest publishable unit" framing does not. Quote the bootstrap interval in the same sentence as the claim. |
| **L-6** `animal_distress` 1 species, 1 site | co-occurrence evidence | **Not in `risk_classes`** — `[gunshot, vehicle, chainsaw, human_voice]` — so the noisy-OR risk score is unaffected. It weakens only the "BirdNET distress AND YAMNet gunshot" co-occurrence argument. |
| **L-3** snaring is silent | O1 scope | The claim is *"acoustically detectable threats"*, never *"poaching"*. |
| **L-7** padding 78.5% `gunshot` | none | Tested by C-05; the lift survives on never-padded clips. Declare the skew, change nothing. |

> **The honest summary.** Four objectives move from *validated* to
> *demonstrated*. That is what the Tier A / B / C architecture exists to
> absorb, and stating it deliberately is stronger than letting an examiner
> find it. What may **not** be written anywhere is *"validated on Tsavo
> soundscapes."*

---

## 5 · Closed this session

| ID | What it was | Closed by |
|---|---|---|
| C-06 | `config.yaml` had **never been parsed by anything**, for the entire project | `bee0700` |
| C-07 | Config declared 6 backbones in one key, 2 in another — 8 of 15 arms could not run. CLAP had 5 prompts for 7 classes | `d63b823` |
| C-08 | 11,220 clips prepared, **no record of what any of them were** — the index lived only in kernel memory | `2e34f0d` |
| C-09 | Two notebooks numbered 02; `source` (the dataset folder) documented as *"the anti-shortcut tag"* when it **is** the 100% shortcut | `9b42e8c`, `d8c599e` |
| — | Vietnam quoted as 6,801 files across the docs; a headline claim rested on it | `d63b823` |
| — | Mission Control six days stale — Vietnam, Common Voice, dual-backbone, 6 classes all wrong | artifact v23 |

---

## 6 · Not defects

| Observation | Why it is fine |
|---|---|
| 4 clips failed preparation | 4 of 11,224. Counted and named, not swallowed — which is the behaviour F-17 exists to enforce. |
| 11 duplicates dropped | Dedup working. Caught two genuinely identical Xeno-Canto `Cuculus_solitarius` recordings. |
| Probe scores **0.000** on 3 classes | This is the **shortcut** probe. Zero means packaging reveals nothing about those clips. A pass, not a failure. *(Caveat: they are also the 3 smallest classes, and imbalance alone suppresses them — see DEF-4. Do not over-claim.)* |
| Probe table says loudness `NOT FIXED` | The label is wrong. "Loudness" bundles **LEVEL** (rms/dbfs — the confound, now **+0.1%**, dead) with **SHAPE** (crest/peak at fixed RMS — genuine content, **+13.6%**, signal you want). |
