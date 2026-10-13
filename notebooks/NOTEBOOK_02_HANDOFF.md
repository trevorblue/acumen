# Notebook 02 → 03 hand-off

**Purpose.** Everything notebook 03 needs from notebook 02, in one place. Read
this instead of re-opening the notebook. Figures are taken from the executed
outputs, not retyped from memory.

> ## ✅ READY — manifest written, split fixed
>
> **Both blockers are cleared (2026-09-19).**
>
> - **C-08** — the manifest was never saved. Now written by §8 to
>   `outputs/prep/manifest.parquet`, and read back in a fresh subprocess so
>   the absence of it can never pass silently again.
> - **DEF-1** — the split sorted on file mtime, which is download order, so
>   five of seven classes were unusable. Replaced by a stratified grouped
>   allocation (**D-29**).
>
> ```
> split            train  calib  test  test_bandlimited  test_crossdomain
> cls                                                                    
> ambience          1489    206   206               132               459
> animal_distress    204     44    44                 0                 0
> animal_normal     1747    375   375                 0                 0
> chainsaw           507     25    25               141                 0
> gunshot           1748    271   271               121                87
> human_voice       1751    374   374                 0                 0
> vehicle            264     56    56                 0                 0
> ```
>
> `gunshot` went from **0 calibration clips to 271**. Every class clears a
> floor of 25, and the assertion enforcing it was verified to *fail* against
> both original bugs.
>
> **DEF-9 and DEF-10 are now closed too (D-31).** `test_bandlimited` holds
> **395 clips** of 8 kHz AudioMoth audio — Katsis gunshots, Rodopi chainsaws —
> never trained on and reported separately. `chainsaw` gains **143
> field-recorded test clips** where it had none, and the gap between reported
> and deployment-realistic performance becomes a measured number.
>
> **Five splits, three of them reported separately:** `test` is the headline,
> D-03-clean; `test_crossdomain` is cross-**region** (D-24); `test_bandlimited`
> is cross-**quality** (D-31). Never pool them.

> **Updated 2026-09-20 after the acquisition (F-35).** FSC22, five
> field-recorded Freesound chainsaws and six more Cornell ELP recordings are
> in. The unit of splitting changed from **file** to **source recording**
> (`group`), because FSC22 cuts several 5 s segments from one recording — see
> C-13 for the two leaks that surfaced while wiring it.
>
> `chainsaw`'s reported test set is still **25 clips**, but from
> **4 rigs** instead of one: esc50, fs_funwithsound, fs_spaudiobooks, fsc22_chainsaw.
> **The gain is diversity, not volume** — and 141
> field-recorded Rodopi clips now sit in `test_bandlimited` where they can be
> evaluated at all.
>
> `congo_soundscapes` is now **7 recorder positions**, not one file.

**Status:** complete and verified. 72 cells, **38/38 code cells executed, zero errors**, all leakage assertions passing, the per-class floor holding, and the fresh-process readback passing. A standing suite of 29 checks lives in `tests/verify_prepared_corpus.py`. Last verified 2026-09-20.

## 0. What these words mean

*Everything below this section assumes these four terms. None of them was ever
written down, so they are defined here once.*

### The manifest

**A table.** One file: `outputs/prep/manifest.parquet`.

**One row = one 3-second clip.** 11,352 of them. Each row says what that clip is:

```
clip_id   cls       split   rig               band_limited   labels
0000c5bb  gunshot   train   katsis_audiomoth  True           [1,0,0,0,0,0,0]
0002835d  ambience  test    freesound         False          [0,0,0,0,0,0,1]
```

The audio is a **separate** file — `cache/0000c5bb.npy`, 48,000 float32
samples. The manifest is the only thing that says *which of those is a
gunshot*. Filenames are content hashes and carry no meaning on their own.

> Without the manifest you have 2.2 GB of audio and no answer key. That is
> exactly what C-08 was, for five days.

### A split

**Which job a clip has.** Five of them:

| Split | Clips | What it is for |
|---|---:|---|
| `train` | 7,582 | the model learns from these |
| `calib` | 1,351 | **never trained on** — fits the confidence mapping (N1) |
| `test` | 1,351 | touched **once**, at the very end → the headline number |
| `test_bandlimited` | 394 | 8 kHz AudioMoth audio → *does it hold at field quality?* (D-31) |
| `test_crossdomain` | 546 | Vietnamese clips → *does it cross a region?* (D-24) |

**Why hold anything back at all:** a model evaluated on clips it trained on
always looks excellent, because it memorised them. Held-out data is the only
way to find out whether it learned the sound or the corpus.

**Never pool the three test splits.** Each answers a different question, and
averaging them produces a number that answers none of them.

### A rig

**One physical recording setup** — the device, its settings, where it stood.
**Not** the folder the files sit in.

Researchers put *one* AudioMoth in a tree in Belize. Afterwards someone sorted
the output: files with a gunshot into one folder, files without into another.
**Two folders, one microphone.** So both map to `rig = katsis_audiomoth`.

That distinction decides the baseline. Folder was *created by sorting on the
answer*, so predicting from it is 100% and meaningless. Rig was not, so
predicting from it is **83.3%** — a number worth beating (C-09, F-02).

### A backbone

A **frozen**, pretrained model that converts audio into numbers:

```
3 seconds of audio  ->  YAMNet  ->  1,024 numbers describing that sound
```

Frozen means never modified. Run it over the corpus once, cache the numbers,
and every later experiment reads the cache. That is what makes 15 ablation
arms affordable (D-11, D-27).

---

## 0b. How training will actually work

```
1. EMBED    freeze a backbone, run it over all 11,352 clips once
            3 s of audio -> 1,024 numbers.  Cache to disk.
            <- notebook 03.  SLOW: ~30 min (YAMNet) to hours (transformers)

2. TRAIN    a small "head" learns  1,024 numbers -> 7 scores
            using `train` rows only
            <- notebook 04.  FAST: seconds, because it reads the cache

3. CALIBRATE on `calib`
            turns raw scores into probabilities that mean what they say

4. SCORE    on `test`, ONCE                      <- the headline number
            then separately on test_bandlimited and test_crossdomain
```

Step 1 runs **once per backbone**. Steps 2–4 repeat per arm and cost almost
nothing. That asymmetry is the whole reason the ablation is affordable.

**The head is small on purpose.** With 7,582 training rows, a large head
would memorise them. The backbone supplies the representation; the head only
has to draw boundaries in it.

---

## 1. What notebook 02 was for

Notebook 01 measured three ways a model could score well **without listening**:

| Probe | Result | Meaning |
|---|---:|---|
| chance (majority class) | 33.8% | the floor |
| bandwidth only | 35.2% | no shortcut |
| **loudness only** | **43.4%** | partial shortcut |
| **duration only** | **56.4%** | the largest confound |
| rig-only baseline | **86.9%** | knowing the *recorder* alone |

Notebook 02 applied the remedies and re-ran the identical probes. **The point
was never preparation for its own sake — it was to make those numbers fall.**

---

## 2. Did the remedies work? Measured, chance = 22.3%

| Feature family | Lift | Verdict |
|---|---:|---|
| **LEVEL** (`rms`, `dbfs`) | **−0.3%** | **CLOSED** — D-16 |
| **duration** | **CONSTANT** | **removed by construction** — D-01 |
| **DC offset** | **+0.0%** | **CLOSED** |
| SHAPE (`crest`, `peak`) | +13.6% | genuine acoustic content |
| sparsity (`silence_ratio`) | +10.7% | **mixed** — see §6 |
| codec (`spectral_flatness`) | **+9.0%** | **NOT closed** — see §6 |

**Proof the contract is applied, not merely written:**

```
rms      = 0.0500 ± 0.0000   in every one of 7 classes
duration = 3.0    ± 0.0      in every one of 7 classes
```

Zero variance beats a reduced number: those features were not weakened, they
**cannot carry information at all**.

**Rig baseline: 86.9% → 83.7%** on the balanced sample, below where notebook 01
started. Within the training split alone it is now **82.9%** (was 86.0% before
D-29 — the training set is no longer one corpus per class).

---

## 3. The prepared corpus

```
outputs/prep/manifest.parquet 11,352 rows · 19 cols · incl. `labels` multi-hot
outputs/prep/cache/*.npy      11,220 clips · 48,000 float32 each · ~2.2 GB
```

Every clip has passed the full contract:

```
decode → 16 kHz → mono → remove DC → window to exactly 3.0 s
       → normalise to RMS 0.05 → 48,000 samples
```

### Class composition, and why every class matters

| Class | Files | Rigs | Verdict | D-13 runnable |
|---|---:|---:|---|---|
| `ambience` | 36,993 | **7** | normal | yes |
| `human_voice` | 29,468 | 4 | threat | yes |
| `gunshot` | 12,323 | 5 | threat | yes |
| `animal_normal` | 11,409 | 4 | normal | yes |
| `chainsaw` | **618** | 3 | threat | yes |
| `vehicle` | **314** | 2 | threat | yes |
| `animal_distress` | **292** | 2 | threat_evidence | yes |

**All seven support leave-one-source-out.** Three of them could not this
morning — `chainsaw`, `vehicle` and `animal_distress` each had one rig.

### Balanced sample actually used

```
11,224 prepared → 11,352 after dedup and the silent-clip drop
cap 2,500 per class · imbalance 126.7:1 → 8.6:1
```

Every clip of every thin class is kept (`vehicle`, `chainsaw`,
`animal_distress` all at 100%); only surplus is trimmed from the large classes.
The draw round-robins across rigs, so `katsis_background`'s 28,195 Belize files
cannot crowd out Tsavo (D-23).

---

## 4. Splits — read this before training

| Split | Purpose |
|---|---|
| `train` | training only |
| `calib` | **never trained on.** Stratified per class, floor of 25 (D-29 — replaced D-05's mtime proxy) |
| `test` | touched **once**, at the end |
| `test_crossdomain` | **547 Vietnamese clips** — separate cross-region evaluation |

**Three rules enforced by assertion, not by discipline:**

1. **Split by RECORDING, globally.** 9,707 recordings, none straddling. Windows
   cut from one file share a microphone and a session, and one file can carry
   two labels (D-21), so a per-row or per-class split leaks.
2. **Band-limited audio is train-only** (D-03). 8 kHz sources must not inflate
   a reported test number.
3. **`test_crossdomain` is never trained on and never pooled into `test`**
   (D-15, D-24). Report it separately — that *is* the R1 cross-region result.

> The run **fails loudly** if any of these break. That is deliberate: a warning
> in a 68-cell notebook scrolls past, and an earlier version silently put 547
> clips of 8 kHz Vietnamese audio into the reported test split.

---

## 5. What notebooks 03 and 04 must do between them

*Retitled 2026-10-04 (D-33). This section was "What notebook 03 must do" and
listed eight requirements, two of which contradict each other. See the
resolution below before reading the tables.*

### 5.1 Notebook 03 — embed

| | Source |
|---|---|
| Read the cache, not the raw audio | `outputs/prep/cache/` |
| Frozen backbones, embeddings cached once | D-11, D-12 |
| One `(N, dim)` float32 array + `_done` mask per backbone | resumable by construction (C-08) |
| Row order fixed by `clip_id` sort | row *i* must mean the same clip in every backbone's array, or the arms are incomparable |
| Fresh-process readback before trusting the arrays | C-13 — three leaks were found this way that no in-kernel check could see |

### 5.2 Notebook 04 — train and report

| | Source |
|---|---|
| Sigmoid head, 7 independent outputs | D-07 — several classes can be true at once |
| **Apply `random_gain` per epoch** | D-16, deliberately *not* baked into the cache |
| **Apply `band_limit` per epoch** | D-02, recommended not required |
| **Apply codec augmentation per epoch** | the remedy for the +9.0% leak (§6) |
| **Mix `human_voice` into real ambience** | DEF-3; spec is leak-guarded and test-enforced |
| Report per-class, never pooled | thin classes would be hidden by an average |
| Report `animal_distress` per rig | it bundles bird alarms with elephant rumbles |
| Report `test_crossdomain` separately | D-15 |

### 5.3 The contradiction, and how it is resolved — D-33

**"Frozen backbones, embeddings cached once" and "apply augmentation per
epoch" cannot both hold.** Augmentation acts on the *waveform*, upstream of the
backbone. If the waveform changes every epoch then so does the embedding, so it
cannot be computed once and cached. The original §5 asked for both in the same
notebook. Only one is available at a time:

| | Gets you | Costs you |
|---|---|---|
| **Cached embeddings** | 15 arms for the price of ~3 | no per-epoch waveform augmentation |
| **Per-epoch waveform augmentation** | the invariance D-16 and DEF-3 are for | every backbone re-runs every epoch; 75 trainings becomes infeasible on CPU |

**Resolution: both, in sequence, not at once.**

1. **The ablation runs on clean cached embeddings.** Its question is *which
   backbone configuration transfers best* — augmentation is not what
   distinguishes one arm from another, so withholding it costs the comparison
   nothing and buys back two orders of magnitude of compute. This is what
   objective 2 needs and it is what produces the ablation table.
2. **Augmentation applies when training the single selected arm.** At one
   backbone instead of six, and one configuration instead of fifteen,
   re-running the backbone each epoch is affordable. This is where `random_gain`,
   the DEF-3 mixing and codec augmentation earn their place, because the
   deployed detector is the thing that must be level- and codec-invariant.

The ablation table and the deployed detector are therefore **two different
runs with two different input pipelines**, and the thesis must say so rather
than implying one run produced both.

3. **One extra embedding pass, for the target-domain augmentation question.**
   The transfer objective asks two things: which backbone configuration, and
   *which target domain augmentation* best preserves performance. All 15
   declared arms vary only `backbones` and `fusion`, so point 1 covers the arm
   ranking. But `augmentation.real_audio_mixing.backgrounds` is
   `[gbif_tsavo, xenocanto]` — Kenyan backgrounds — so **that spec is the
   target-domain augmentation the objective names.** Measuring whether it
   recovers cross-region transfer needs **two embedding passes for the selected
   backbone, clean and target-mixed.** `cross_domain.reuse_cached_embeddings:
   true` covers leave-one-corpus-out; it does not cover this. Cost is
   1 backbone × 2 conditions, not 6 × 15.

> **Why augmentation is deliberately not in the cache.** Baked in, each clip
> gets one fixed gain forever and the model learns *"this clip is quiet"*.
> Applied per epoch, it learns *"level carries no information"*. Level
> normalisation (D-16) standardises the corpus but leaves the model with no
> experience of varying level, which is the real deployment condition: the same
> event arrives at very different amplitudes depending on range. The cache holds
> clean canonical audio by design.

```python
# D-16 -- per epoch, never baked into the cache. Moved out of notebook 02,
# where it was defined and never called. Belongs to notebook 04 (5.2).
def random_gain(y, db_range=(-20.0, 6.0), rng=None):
    rng = rng if rng is not None else np.random.default_rng(SEED)
    db = rng.uniform(*db_range)
    return (y * (10.0 ** (db / 20.0))).astype(np.float32)
```

### Ablation

`config.yaml` declares **15 arms**. The file now parses — it never did before
2026-09-18 (C-06), so every decision recorded as "declared in config.yaml" was
text nothing could read.

The deployed system still uses **one or two** backbones. The ablation is a
bake-off to *choose*, not a stack to run together. Frozen backbones mean
embeddings compute once and cache, so 15 arms cost little more than three.

**`clap` and `panns_cnn14` input specs in `config.yaml` are UNVERIFIED** —
documented defaults, not confirmed by loading weights. Check before use.

**Three loader references in notebook 03 §4 are also unverified** and will
surface at the smoke test, not before (C-14):

| Reference | Doubt |
|---|---|
| `hub.load("https://tfhub.dev/google/yamnet/1")` | `tfhub.dev` was superseded by Kaggle Models |
| `microsoft/BEATs-base` | this Hugging Face id may not exist |
| `bird-vocalization-classifier/4` loaded as `perch_v2` | that is Perch **1.x**, not the 2.0 the docstring claims — and if Perch 2.0's embedding width differs, `dim: 1536` is wrong too |

Notebook 03 §4.1 reports which backbones are importable before any of this is
reached; all six currently read BLOCKED because no ML framework is installed.

---

## 6. Limitations to state in the thesis

| Limitation | Detail |
|---|---|
| **Codec leak +9.0%** | Re-encoding cannot remove artefacts already baked in — it adds a layer. Format correlates with source. **Remedy: codec augmentation during training**, and declare it. |
| **`silence_ratio` is mixed** | +10.7% overall, **+5.5% survives on never-padded clips**. Genuine temporal sparsity, but **77.5% of padded clips are `gunshot`**, so part is artefact. Quote +5.5% as the genuine component. |
| **Tsavo ambience: 4.12 h** | Against a stated 20–50 h minimum (~20%). GBIF holds 11.7 h *including* the calls, so the ceiling is arithmetic. **Scope the claim to *Kenyan* ambience**, Tsavo subset identified. |
| **`vehicle` is distant traffic** | 234 of 314 clips are field ambience *containing* distant engines. The model may favour distant vehicles over close ones — the opposite of the operational need. |
| **`chainsaw` is 618 clips** | Three rigs now, but one is 3 Freesound files and one of those is a *toy* chainsaw. |
| **`animal_distress` bundles two acoustically unrelated phenomena** | 85 Amboseli elephant calls (one site) + **207 Xeno-Canto bird alarms across 113 species**. A rumble and a bird alarm share a label and almost no acoustic structure — a single class boundary has to cover both. Report per source, never pooled, and expect the class to behave as two. |
| **Snaring is silent** | Major Tsavo method, no acoustic signature. Caught only indirectly via `vehicle` / `human_voice`. |
| ~~**`mtime` is a proxy for capture time**~~ | **SUPERSEDED by D-29.** mtime is no longer used for splitting at all — it encoded download order, which correlates with class, so sorting by it *was* sorting by class. Kept as provenance only. Original note: D-05's chronological split used file modification time; most sources carry no real timestamp. |

---

## 7. Where the detail lives

| What | Where |
|---|---|
| All findings and decisions (82 entries) | `notebooks/ACOUSTIC_NOTES.md` |
| Notebook 01's figures | `notebooks/NOTEBOOK_01_HANDOFF.md` |
| Per-class data sources | `notebooks/DATASET_INVENTORY.md` |
| Classes, threat map, 15 ablation arms | `config.yaml` |
| Prepared audio | `outputs/prep/cache/` |
| Notebook 01's machine-readable results | `outputs/eda/acoustic_eda_findings.json` |

---

## 8. How you will know the model trained well

**There is no single number that says "it worked".** There is a ladder, and
each rung rules out a different way of being fooled. All three baselines below
were computed in notebook 02 §7 from this corpus — they are measurements of
how easy it is to score well *without listening*, not targets picked by hand.

### The three numbers, and where they come from

| Baseline | Value | What it is |
|---|---:|---|
| **chance** | **22.3%** | always answer with the biggest class. `human_voice` is 2,499 of 11,352 |
| **shortcut probe** | **40.4%** | a logistic regression given **four numbers** — `duration_s`, `silence_ratio`, `dc_offset`, `spectral_flatness` — and **no audio at all** |
| **rig baseline** | **83.3%** | for each recorder, always answer with that recorder's most common class. Never opens the audio |

The rig baseline is high because single-purpose rigs give the answer away:

```
kenyan_swahili     863 clips   always "human_voice"    100% correct
kaggle_firearms58  423 clips   always "gunshot"        100% correct
katsis_audiomoth   858 clips   always "gunshot"         56% correct   <- records two classes
gbif_tsavo       1,037 clips   always "animal_normal"   68% correct
                                                       ------
                                                        83.3%
```

### The ladder

| # | Test | Must beat | Failing it means the model learned... |
|---|---|---|---|
| 1 | chance | **22.3%** | nothing — something is broken |
| 2 | **the shortcut probe** | **40.4%** | only packaging. **`model − 40.4%` is what listening to the audio actually bought you** |
| 3 | the rig baseline | **83.3%** | which microphone recorded it |
| 4 | per class, not the mean | every class > chance | the 3 big classes. A model can score 85% while never predicting `vehicle` — which is exactly what the probe did (0.000 on all three small classes) |
| 5 | **leave-one-source-out** (D-13) | no collapse | *Katsis*, not gunshots. **The strongest test available** |
| 6 | `test_bandlimited` (D-31) | no collapse | clean audio, not the sound |
| 7 | `test_crossdomain` (D-24) | no collapse | one region |
| 8 | **ECE** | low | nothing about honesty. *This is N1, the central claim* |
| 9 | `raw_spectrogram_baseline` (D-20) | backbone > spectrogram | the backbone earned nothing |
| 10 | 5 seeds | gap > seed spread | noise. A "winner" inside seed variance is not a winner |

**Rung 2 is the one most often skipped, and it is the sharpest here**, because
the subtraction is direct: the packaging-only score is already measured.

### The protocol that protects it

```yaml
select_on: calib        # pick the winner here
report_on: test         # touch this ONCE, at the very end
seeds: [0, 1, 2, 3, 4]  # report mean +/- sd
report_per_class: true  # never only the macro mean
rank_arms_on: [gunshot, human_voice, animal_normal, ambience]
```

Selecting on the split you report is how a number gets published that does not
reproduce. `rank_arms_on` excludes `chainsaw`, `vehicle` and `animal_distress`
from **arm ranking** — test sets of 25, 47 and 44 — while still reporting
them in full with intervals (L-5).

### The short version

Beat **40.4%** by a wide margin, beat **83.3%**, score above chance on all seven
classes *individually*, and do not collapse when a whole rig is held out.

Pass those four and the model learned sound. Pass rung 8 as well and its
confidence means something.

**Pass 1–4 but fail 5** and you have the most common outcome in applied ML:
a model that looks excellent and has memorised the recording equipment.
