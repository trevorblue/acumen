# Pipeline reference — everything the data went through

**For writing notebooks 03 and 04 yourself.** This is the technical handover:
what is on disk, what was done to it, which function did it and why, and —
the part that matters most — **what was applied to the cached audio versus
what was deliberately left for the training loader.**

Nothing here is a plan. Everything described has run.

---

## 1 · What is on disk

```
data/acoustic/                    ~58 GB raw, 21 source folders
outputs/prep/manifest.parquet     11,352 rows · the index
outputs/prep/cache/*.npy          one file per clip, 48,000 float32
```

**The cache filename is `<clip_id>.npy`, and `clip_id = sha1(path|win)[:16]`.**
It is a content address and it is one-way — nothing recovers class, split or
rig from it. **The manifest is the only thing that knows what a clip is.**
That was C-08: the cache existed for five days with no manifest, which made
2.2 GB of correct audio unusable.

### Manifest columns

| Column | What it is |
|---|---|
| `clip_id` | `sha1(path\|win)[:16]` — names the cached array |
| `clip_path` | `cache/<clip_id>.npy` |
| `path` | repo-relative path of the SOURCE recording |
| `group` | **the unit of splitting** — see §5 |
| `cls` | one of the 7 classes |
| `labels` | 7-element multi-hot vector — **the training target** |
| `rig` | the physical recorder, NOT the folder |
| `split` | `train` / `calib` / `test` / `test_bandlimited` / `test_crossdomain` |
| `band_limited` | below 16 kHz — train-only under D-03 |
| `centre` | onset in seconds, or NaN if the window was random |
| `win` | window index within `path` |
| `source`, `licence`, `mtime`, `call_type`, `fs_name`, `cls_extra`, `test_only`, `bytes`, `capture_date` | provenance |

> `mtime` is **provenance only**. It encodes download order, which correlates
> with class, and sorting by it *was* sorting by class (DEF-1). Section 6.1
> prints a standing check that refuses it as a split key.

---

## 2 · The contract — what every cached clip has been through

```python
decode → 16 kHz → mono → remove DC → window to exactly 3.0 s
       → normalise to RMS 0.05 → 48,000 float32 samples
```

Implemented as `prepare_clip()`. **Order is load-bearing:**

```python
y = load_mono_16k(path, offset=..., duration=...)   # seek to the onset if known
y = remove_dc(y)                 # DC first, so normalisation sees a centred signal
y = window_fixed(y, ...)         # exactly 48,000 samples
y = normalise_rms(y)             # level
y = codec_roundtrip(y)           # DISABLED — APPLY_CODEC = False
y = remove_dc(y)                 # the encoder ADDS a DC offset
return normalise_rms(y)          # level last, so RMS is exact
```

The two repeats are not redundancy. `normalise_rms` **scales** without
recentring, so a codec-introduced offset survives it. Skipping the second
`remove_dc` took the DC leak from +0.8% back to +5.0%.

**Result, measured on every class:**

```
rms      = 0.0500 ± 0.0000
duration = 3.0    ± 0.0
```

Zero variance beats a reduced number: those features were not weakened, they
**cannot carry information at all**.

---

## 3 · AUGMENTATION — the critical distinction

### 3a · Applied to the cache, permanently baked in

Only one thing in the pipeline is augmentation in the usual sense, and it is
inside `window_fixed`, for clips **shorter than 3.0 s**.

**1,619 of 11,352 clips were padded. 78.5% of those are `gunshot`**, because
`kaggle_firearms58` ships 1,450 clips of exactly 0.5 s.

**What padding does, and why each part exists:**

```python
bed = random ambience clip from a 40-clip pool     # NOT silence (F-18)
bed_gain = rng.uniform(0.2, 0.8)                   # randomised MIX LEVEL
ramp = 2 ms crossfade on the event                 # NOT 10 ms
left = rng.integers(0, pad_total + 1)              # randomised POSITION
out[left:left+len(ev)] += ev                       # MIX, not replace
if rng.random() < 0.25:  add a second event        # bursts happen
```

Every randomisation closes a specific measured leak:

| Fixed value | What it leaks |
|---|---|
| silence as padding | "short burst then silence = gunshot" — `silence_ratio` at +22.7% |
| a constant bed gain | a fixed event-to-bed ratio is itself predictable |
| an always-centred event | position becomes a feature |
| a hard splice | the discontinuity is detectable |
| always one event | count becomes a feature |

**The 2 ms crossfade is not arbitrary.** A gunshot reaches peak in ~1 ms, and
that attack is its most identifying feature. A 10 ms ramp — the first version
— was ten times longer than the thing it smoothed, and since only one source
is short enough to need padding, it would have blunted **one** gunshot source
while leaving the others sharp. A new confound traded for the old one (F-32).

### 3a-bis · The cache is 16 kHz, and four backbones are not — D-34

**Added 2026-10-04.** The contract above describes the **16 kHz / 3.0 s**
cache, which is unchanged and still canonical. But `config.yaml` declares six
backbones and only two of them want that shape:

| Backbone | Wants | From the cache |
|---|---|---|
| `yamnet` | 16 kHz, 3.0 s | native |
| `beats_bio` | 16 kHz, any | native |
| `birdnet` | 48 kHz, 3.0 s | 67% empty spectrum |
| `panns_cnn14` | 32 kHz, any | 50% empty spectrum |
| `perch_v2` | 32 kHz, 5.0 s | 40% pad + 50% empty spectrum |
| `clap` | 48 kHz, 10.0 s | 70% pad + 67% empty spectrum |

Upsampling raises the Nyquist ceiling without adding content beneath it, so the
band above 8 kHz is empty — **absent, not attenuated** (F-36). It is *not* a
leak: the pad and the missing band are identical across every class, so they
carry no class information. It is an uneven **handicap**, and since ranking
these backbones is the ablation's whole purpose, unevenness confounds the
result.

**Measured, from the sources rather than from the cache:**

```
recoverable bandwidth   79% of clips  (21% permanent, 77% of chainsaw)
source reaches  5.0 s   61.6%  --  gunshot  7.3%
source reaches 10.0 s   42.3%  --  gunshot  0.6%
```

**Duration is the bigger problem and it lands on `gunshot` (F-37).** No
re-decode fixes it; the audio is not in the file. And a third defect sat
underneath both: `adapt()` padded *after* normalisation, so RMS arriving at the
models ranged 0.0274 to 0.0500 across backbones where the guarantee is zero
variance (C-17).

**Remedy (D-34):** per-backbone input is **decoded from source on the fly**
during the embedding pass — 0 GB extra, against 37 GB for per-rate caches that
would each be read exactly once. Long windows pad with **real train-split
ambience** rather than zeros, reusing §3a's mechanism. And the D-01 contract is
parameterised on `(sr, sec)`, because "exactly 48,000 samples at RMS 0.05" is
what closed the duration and level shortcuts by construction, and that
guarantee has to hold at every rate rather than only at 16 kHz.

---

### 3b · Defined but NOT applied — these are yours to use in training

**These four exist, and none touches the cache.** The cache holds clean
canonical audio by design.

| Function / spec | Where it lives | Why deferred |
|---|---|---|
| `random_gain(y, db_range=(-20, +6))` | `NOTEBOOK_02_HANDOFF.md` §5 | Baked in, a clip gets one fixed gain forever and the model learns *"this clip is quiet"*. Applied per epoch it learns *"level carries no information"* |
| `band_limit(y, cutoff_hz=4000)` | notebook 02 cell 41, **0 call sites** | D-02, *recommended not required* — the bandwidth probe found +1.5%, so this models distance, it does not close a confound |
| `real_audio_mixing` | `config.yaml` | O13 and the DEF-3 remedy. **Leak-proof spec** — see below |
| codec augmentation | `config.yaml`, planned | Makes the +9.0% codec leak unusable rather than removing it |

> **`codec_roundtrip` IS in `prepare_clip`, but `APPLY_CODEC = False`.** It
> was tried and turned off: re-encoding cannot remove artefacts already baked
> in, it adds a second layer. The leak is declared, not fixed.

### 3c · The mixing spec, and the leak it nearly had

```yaml
real_audio_mixing:
  source: manifest                       # rows, NOT raw folders
  backgrounds: [gbif_tsavo, xenocanto]   # rig names
  restrict_backgrounds_to_split: train   # NON-NEGOTIABLE
  snr_db_range: [-5, 20]
  apply_to: [human_voice, gunshot, vehicle, chainsaw, animal_distress]
  apply_probability: 0.5
```

It originally named **raw source folders**. Reading those directly bypasses
every split the manifest encodes — **268 of 915 candidate background clips sit
in calib or test**, so mixing would have put held-out audio into training, and
no assertion in notebook 02 would have seen it, because they all read the
manifest and this routes around it (D-32).

`ambience` and `animal_normal` are excluded from `apply_to`: they **are**
background. Mixing background into background teaches nothing and blurs the
boundary `silence_anomaly` depends on.

Two tests in `tests/test_acoustic_config_contract.py` enforce both guards.

---

## 4 · Helper functions, and what each is for

### Loading and guarding

| Function | Purpose |
|---|---|
| `is_real_audio_path(p)` | **F-12**: 2,397 fake macOS `.wav` files, 163–319 bytes, no RIFF header. Rejects `._` prefixes and `__macosx` paths |
| `ensure_ffmpeg()` | ffmpeg is provisioned into `tools/ffmpeg/` by the notebook, not installed system-wide. **audioread caches its backend at import**, so this must run in setup — adding it later lost 81 `.m4a` files silently |
| `load_mono_16k(path, offset, duration)` | decode → resample → mono. `offset` matters: reading the first 30 s and asking for a window at minute 45 clamps every late event to the same window. 182 Rodopi clips came out byte-identical before this |

### Signal

| Function | Purpose |
|---|---|
| `remove_dc(y)` | subtract the mean. A constant offset is a recording-chain trace; it predicted class at +9.5% |
| `normalise_rms(y, 0.05)` | the F-19 remedy. Returns silent clips untouched — dividing by a near-zero RMS explodes the noise floor |
| `window_fixed(y, ...)` | exactly 48,000 samples. Closes the duration shortcut **by construction** |
| `band_limit(y, 4000)` | low-pass. Defined, not applied |
| `codec_roundtrip(y)` | MP3 encode/decode. In the contract, switched off |

### Labelling

| Function | Purpose |
|---|---|
| `ev_call_type(path)` | reads the JSON sidecar beside an elephantvoices file. **D-09** — `Estrous-Roar` contains "roar" but is a mating call; classify from the published ethogram, never substring matching |
| `parse_textgrid(path)` | Praat IntervalTier → `[(xmin, xmax, label)]`. Gives Rodopi its 535 chainsaw onsets |
| `find_quiet_spans(y, n_want)` | **D-08** — mines ambience from the silence *between* vocalisations in GBIF/Xeno-Canto. 4.14 h of regional background with no download |

### Corpus shaping

| Function | Purpose |
|---|---|
| `rig_baseline(frame)` | `acc(G) = (1/N) Σ_g max_y count(g,y)`. **The number your model must beat.** By folder it is 100% (tautology); by rig it is 83.5% |
| `stratified_sample(frame, cap)` | up to `cap` rows per class, spread evenly across rigs, so one large rig cannot dominate a class (D-23) |

### Integrity

| Function | Purpose |
|---|---|
| `audio_sha1(y)` | hash of the **decoded** signal at 16-bit. Filename dedup is useless — the same recording arrives under different names |
| `envelope_fingerprint(y)` | coarse loudness contour. SHA-1 alone misses a 3× louder copy and a noise-added copy; both are the same recording |
| `deduplicate(frame)` | two passes over **cached** audio, keyed on `(content, cls)` — a multi-label clip legitimately appears twice under different labels and must not be deduped away |

---

## 5 · Splitting — the part with the most scar tissue

**The unit is `group`, not `path` and not the row.**

```python
_rank_within_rig()   # later sessions first where a real capture date exists,
                     # seeded shuffle otherwise. PER RIG, never global.
_allocate()          # rarest-class-first, greedy, whole recordings
assign_splits()      # forces Vietnam → test_crossdomain, band-limited → train
                     # or test_bandlimited, then allocates the rest
```

**Why rarest-class-first.** One recording can carry several classes — a Rodopi
file is both `chainsaw` and `ambience` — so classes cannot be stratified
independently. Assigning by volume lets `gunshot`'s 2,498 clips fill the quota
while `vehicle` takes leftovers, which is a milder form of the original bug.

**Three leaks this survived:**

1. **mtime** encoded download order ≈ corpus ≈ class. `gunshot` got 0 calib and
   0 test clips; `chainsaw` got 3 test (DEF-1)
2. **1,908 rows appended after the resolver** arrived with `group = NaN`, and
   pandas `groupby` drops NaN keys silently (C-13)
3. **one file, two group strings** — the resolver normalised path separators,
   the fallback did not (C-13)

None was catchable in-kernel. All three were found by reading the manifest
back **in a subprocess**.

---

## 6 · The numbers your model has to beat

```
chance            22.3%   always answer the biggest class
shortcut probe    40.4%   4 numbers, no audio: duration, silence, DC, flatness
rig baseline      83.5%   knowing only which recorder made the file
```

**`model − 40.4%` is what listening to the audio actually bought you.** That
subtraction is only available because the packaging-only score was measured
first.

Full ladder, with what failing each rung means: `NOTEBOOK_02_HANDOFF.md` §8.

---

## 7 · Where to look for the rest

| | |
|---|---|
| Current figures, splits, the validation ladder | `NOTEBOOK_02_HANDOFF.md` |
| Every finding, decision and correction — 80 entries | `ACOUSTIC_NOTES.md` |
| What is still open | `docs/DEFECT_REGISTER.md` |
| The system you are building | `README.md` §"Tier A architecture" |
| Standing checks you can re-run | `tests/verify_prepared_corpus.py` (29), `tests/check_objective_readiness.py` (17), `tests/test_acoustic_config_contract.py` (11) |
