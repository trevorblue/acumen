# Notebook 01 → 02 hand-off

**Purpose of this file.** Everything notebook 02 needs to know from notebook 01,
in one place. Read this instead of re-opening `01_acoustic_eda.ipynb` (2 MB,
48 cells). Machine-readable equivalent:
`outputs/eda/acoustic_eda_findings.json`.

> **Superseded in part.** This file describes the corpus as it stood when
> notebook 01 finished. Notebook 02 has since resolved Vietnam, mined ambience,
> expanded the Rodopi events and exploded the multi-label rows. For the current
> figures see **`NOTEBOOK_02_HANDOFF.md`**; the table below marks what moved.
>
> | | at notebook 01 | now |
> |---|---:|---:|
> | `chainsaw` | 80 files, 1 rig | **618 files, 3 rigs** |
> | `vehicle` | 80 files, 1 rig | **314 files, 2 rigs** |
> | `animal_distress` | recorded as 0 | **292 files, 2 rigs** |
> | `ambience` | 3 rigs | **7 rigs** |
> | `human_voice` | 4,703 | **29,468** |
> | rig baseline | 86.9% | **83.7%** (balanced) |
> | Vietnam | 4,365 unusable | **87 clean, isolated** |
> | Tsavo ambience | none mined | **4.12 h** |
> | classes supporting D-13 | 4 of 7 | **7 of 7** |

**Status of notebook 01:** complete and verified. 27 code cells, execution
counts 1→27 sequential, zero errors, zero unexecuted cells. Last verified
2026-09-16, commit `9e02ba4`.

---

## 1. The corpus, as it now stands

| | |
|---|---|
| Real audio files | **64,359** (0 junk after the F-12 filter) |
| On disk | 33.3 GB |
| Estimated audio | ~249 hours |
| Potential 3 s clips | ~298,589 |
| Classes with data | **7 of 7** |
| Sample rates present | 8k, 16k, 22.05k, 24k, 32k, 44.1k, 48k |
| Target sample rate | 16 kHz (D-01) |

### Files per class

| Class | Files | Sources | Note |
|---|---:|---:|---|
| `ambience` | 31,192 | 3 | ~90% Belize/Congo/global, **almost no Tsavo** (F-07) |
| `gunshot` | 12,236 | 4 | |
| `animal_normal` | 11,703 | 5 | not yet split from `animal_distress` (D-09) |
| `human_voice` | 4,703 | 2 | **one speaker** (Kenyan Swahili) + 6 legacy clips |
| `chainsaw` | 80 | 1 | 6.7 min, **single-source** |
| `vehicle` | 80 | 1 | 6.7 min, **single-source** |
| `animal_distress` | 0 | — | needs elephantvoices JSON title parsing (F-17/D-09) |

### Rigs — the honest grouping

A *rig* is one physical recording setup. Folders that share a rig are one rig.

| Rig | Files | Classes | Effect |
|---|---:|---|---|
| `katsis_audiomoth` | 35,982 | ambience + gunshot | **protective** (multi-class) |
| `esc50` | 160 | chainsaw + vehicle | **protective** (multi-class) |
| `xenocanto` | 9,107 | animal_normal | exploitable |
| `kenyan-swahili-read-speech` | 4,697 | human_voice | exploitable |
| `freesound_ambience` | 2,996 | ambience | exploitable |
| `nieves_acaron` | 2,148 | gunshot | exploitable |
| `gbif_tsavo_sounds` | 2,033 | animal_normal | exploitable — **mine for ambience (D-08)** |
| `kaggle_firearms58` | 1,450 | gunshot | exploitable, 0.5 s clips (F-18) |
| `kaggle_gunshot_general` | 851 | gunshot | exploitable |
| `elephant_yamnet_repo` | 313 | animal_normal | exploitable |
| `elephantvoices` | 250 | animal_normal | exploitable, **Amboseli, Kenya** |
| `swahili_callcenter` | 6 | human_voice | exploitable, 8 kHz telephone |
| `congo_soundscapes` | 1 | ambience | exploitable, 24 h continuous |

---

## 2. The numbers to quote — and the ones not to

```
folder-level baseline  : 100.0%   <- NEVER quote: tautology, H(Y|folder)=0 by construction
RIG-level baseline     :  86.9%   <- quote THIS
```

### Shortcut probes (960 clips, 6 probe classes, chance = 33.8%)

| Probe | Accuracy | Lift | Verdict |
|---|---:|---:|---|
| bandwidth (rolloff, hi_ratio) | 35.2% | +1.5% | no shortcut |
| loudness (peak, rms, dbfs, crest) | 43.4% | +9.7% | **partial** |
| combined (duration, silence, DC, flatness) | 57.2% | +23.4% | **confirmed** |
| → `duration_s` alone | **56.4%** | **+22.6%** | **the real culprit** |
| → `dc_offset` alone | 40.1% | +6.4% | watch, unexplained |
| → `silence_ratio` alone | 36.6% | +2.8% | F-18 padding |
| → `spectral_flatness` alone | 34.7% | +0.9% | negligible |
| loudness → predicts SOURCE | 29.6% | vs 6.7% chance | ~4.4× — the mechanism |

**These are all "before" numbers.** Notebook 02 must re-run the same probes on
prepared audio and report "after". A remedy is *shown* to work by that pair, not
assumed.

**Quote every probe number with its corpus composition** (class count, clips per
class, chance rate) — see F-22. The loudness figure has already moved three
times (56.4% → 59.7% → 43.4%) purely because the corpus changed underneath it,
with no audio modified.

### Per-class recall from shortcuts alone

`chainsaw` and `human_voice` score **0.000 in all three probes** — they are not
predictable from any packaging artefact tested. The confounds sit in `gunshot`
and `animal`, which dominate the corpus.

---

## 3. What notebook 02 must implement

| # | Decision | What it does | Closes |
|---|---|---|---|
| **D-01** | Normalisation contract | decode → 16 kHz → mono → **window to fixed 3.0 s** → **normalise loudness** | **F-25 duration shortcut** |
| **D-16** | Per-clip RMS normalisation + random gain (−20…+6 dB) | removes absolute level as a feature | **F-19 loudness shortcut** |
| **D-02** | Band-limit augmentation | *recommended, not required* — probe found little | F-15 (downgraded) |
| **D-03** | Band-limited sources train-only | keeps 8 kHz audio out of reported test numbers | F-03 |
| **D-04** | Dedup on **decoded** audio, before splitting | SHA-1 of resampled samples + energy-envelope fingerprint | leakage |
| **D-05** | Chronological calibration split | newest clips held out, never trained on | calibration honesty |
| **D-08** | Mine Tsavo ambience from GBIF/Xeno-Canto **gaps** | turns a single-class rig into two-class | F-07, F-08, F-21 |
| **D-09** | Split `animal_distress` from `animal_normal` | parse elephantvoices JSON titles (`Alarmed-Trumpet` vs `Contact-Rumble`) | F-10 |
| **F-05** | Onset-aware windowing | positives centred on the event, not arbitrary | weak labels |
| **F-18** | Pad 0.5 s clips with **real ambience**, not silence | closes duration *and* silence-padding shortcuts together | F-18, F-25 residual |

### The ingest contract (D-01, as amended)

```
decode → resample 16 kHz → average to mono → window to 3.0 s
       → NORMALISE LOUDNESS (D-16) → 48,000 float32 samples
```

Amplitude was missing from this contract until 2026-09-15. **That omission is
what allowed F-19.**

**Applied in preparation — notebook 02, baked into every cached clip:**

```python
def normalise(y, target_rms=0.05):
    rms = np.sqrt(np.mean(y ** 2))
    return y * (target_rms / (rms + 1e-9)) if rms > 0 else y
```

**Applied per epoch in the training loader — notebook 04, NEVER the cache:**

```python
def random_gain(y, db_range=(-20, +6)):
    return y * (10 ** (np.random.uniform(*db_range) / 20))
```

> **These two were previously shown as one block, and that caused C-10.**
> They belong to different stages and must never be applied together at
> preparation time. Baked into the cache, a clip carries one fixed level
> forever and the model learns *"this clip is quiet"*; applied per epoch, it
> learns *"level carries no information"* — which is the whole point of
> D-16.

---

## 4. Guards to carry over — these caught real bugs

```python
AUDIO_EXT = {".wav", ".mp3", ".flac", ".ogg", ".m4a"}
JUNK_MARKERS = ("__macosx",)

def is_real_audio_path(p: Path) -> bool:
    """F-12: 2,397 fake macOS .wav files (163-319 bytes, no RIFF header)."""
    if p.suffix.lower() not in AUDIO_EXT:
        return False
    if any(m in str(p).lower() for m in JUNK_MARKERS):
        return False
    return not p.name.startswith("._")
```

Other environment facts that cost time to discover:

- **ffmpeg** is provisioned *by the notebook* into `tools/ffmpeg/ffmpeg.exe`
  (D-18), not installed system-wide. `tools/` is gitignored. Needed for the 68
  `.m4a` files.
- **pandas 3.x** returns numpy `str` dtype from `.values`, which **sklearn
  cannot index**. Always `.astype(object).values` for label arrays (F-20).
- **Large parquet reads must stream.** `pq.read_table()` on ESC-50 threw
  `ArrowMemoryError` on a machine with <0.5 GB free. Use
  `pf.iter_batches(batch_size=50)`.
- **Kernel must be `ACUMEN (.venv)`**, not system Python. Wrong kernel has
  caused both a `librosa` ImportError and a pyarrow memory failure.
- **Verify the artefact, not the exit code.** `exit 0` has lied repeatedly in
  this project; delete the output file and check whether it comes back.

---

## 5. Limitations to state in the thesis — do not let an examiner find them first

| Limitation | Detail |
|---|---|
| ~~`vehicle`, `chainsaw` are thin~~ | **Superseded — see the table at the top of this file.** `chainsaw` is now 618 files on 3 rigs and `vehicle` 314 on 2, so **D-13 runs for all 7 classes**. What survives: Rodopi is 8 kHz and train-only (D-03), so `chainsaw` is still the thinnest class *at test time*. Report separately, never pooled. |
| `human_voice` is one speaker | Kenyan Swahili corpus is a single anonymous male. Fixes bandwidth and sample size, risks teaching *one voice*. Luhya corpus (D-19) pending. |
| `ambience` is not Tsavo | ~90% Belize rainforest + global Freesound + one Congo file. D-08 mines real Tsavo background from GBIF gaps. |
| Only four feature families probed | bandwidth, loudness, duration/silence/DC/flatness. Others untested — **absence of evidence is not evidence of absence** (F-19's lesson). |
| Snaring is silent | A major Tsavo poaching method with **no acoustic signature**. The branch is structurally blind to it (F-11). |
| Vietnam corpus | 87 usable gunshots, not 6,762. Hard limit, no fix (F-13). |
| Rig baseline worsened | 85.9% → 86.9% after adding 4,697 single-class Swahili files. A fix improving one measure degraded another (F-21). |

---

## 6. Where the detail lives

| What | Where |
|---|---|
| Full findings and decisions (64 entries) | `notebooks/ACOUSTIC_NOTES.md` |
| Machine-readable results | `outputs/eda/acoustic_eda_findings.json` |
| Per-source inventory / properties | `outputs/eda/acoustic_inventory.csv`, `acoustic_properties.csv` |
| Methodology narrative | `docs/DECISIONS_LOG.md` |
| Class list, threat map, ablation | `config.yaml` |
