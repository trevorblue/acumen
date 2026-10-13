# Checkpoint — 2026-10-05

**Why this file exists.** A marker of exactly where the work stands, written
before digressing to something else, so picking it back up does not require
re-deriving the state. Everything below was verified by running it, not
recalled.

---

## 1 · The one-line answer

**Notebook 03 works and has produced real embeddings for the first time.**
`yamnet` ran 64/64 clips through the full contract and passed the
fresh-process verification. Nothing is on disk yet because the test store was
deliberately cleared. Two model choices are open; everything structural is
finished.

---

## 2 · Verified state

| | |
|---|---|
| `tests/verify_prepared_corpus.py` | **33 passed, 1 failed** |
| `tests/test_contract_parity.py` | **19 passed, 0 failed** |
| `tests/check_objective_readiness.py` | **16 ready, 1 scoped** |
| `notebooks/ACOUSTIC_NOTES.md` | **89 entries** — F-37, D-34, C-18 highest |
| `outputs/embeddings/` | **empty** — test store cleared on purpose |

The single failure is a **true positive**: `beats_bio`'s `model_handle` is
deliberately `UNRESOLVED`, and the check exists to fail until it is set.

### The proof that notebook 03 works

Run in the `ACUMEN embed (TF + ONNX)` kernel, `LIMIT = 64`:

```
ffmpeg    : ...\tools\ffmpeg\ffmpeg.exe
[yamnet] input: source-decode, pad: train-split ambience (D-32)
[yamnet] DONE 64/11,352 in 0.1 min
[PASS] yamnet: 64/11,352 rows, dim=1024, 0 all-zero of 64 sampled
[PASS] row order is the manifest sorted by clip_id (11,352 rows)
       row 0 = 0000c5bb628a8237  (human_voice)
       row 11351 = fffe34a01dc3e8ba  (gunshot)
```

Full-run estimates, measured: **`yamnet` 10 min**, **`perch_v2` 17 min** (ONNX,
CPU) for all 11,352 clips.

---

## 3 · What was done this session

### Defects fixed — six, all tested

| | What was wrong |
|---|---|
| **C-14** | A failed model load left a 46 MB all-zero store that `progress_report()` showed as `0.0%`, indistinguishable from an interrupted run. Model now loads *before* the store opens; §4.1 preflight added |
| **C-15** | Clearing C-14's store half-deleted it (the live kernel had the file memory-mapped), crashing §5. `open_store` now repairs both orphan states |
| **C-16** | The notebook kernel was a **Microsoft Store Python 3.13**, not `.venv` — the kernelspec's `argv[0]` was a bare `"python"` resolving via PATH. This was the `yaml` error |
| **C-17** | `adapt()` padded *after* normalising, so RMS reaching the models ran 0.0274 (clap) to 0.0500 (yamnet) — level variance **between** backbones, where F-19's guarantee is zero variance. Found by writing the test for D-34, not by review |
| **C-18** | Notebook 03 never provisioned ffmpeg, because it never decoded anything until D-34. `NoBackendError` on the first mp3. A standalone test had missed it by picking a `.wav` |
| **D-33** | `NOTEBOOK_02_HANDOFF.md` §5 required embeddings cached once **and** augmentation per epoch, which cannot both hold. Split into 5.1 / 5.2 / 5.3 |

### Findings measured

- **F-36 — bandwidth.** 79% of clips can recover real spectrum from source;
  21% cannot, including **77% of `chainsaw`**. Severity was first estimated
  from the cache, which is capped at 8 kHz and could not show what was
  discarded; re-measured from sources at 1.1–7.1% of energy above 8 kHz, with
  a severe tail (`animal_normal` reaches 99.5%).
- **F-37 — duration, the larger problem.** `gunshot` sources reach 5 s in
  **7.3%** of cases and 10 s in **0.6%**. `perch_v2` and `clap` were seeing
  ~93% and ~99% synthesised context on the project's primary class, and no
  re-decode fixes it.

### Built

| | |
|---|---|
| `acoustic/contract.py` | **new** — the D-01 contract in one place, parameterised on `(sr, sec)` |
| `tests/test_contract_parity.py` | **new** — 19 checks that notebook 02's copy and the module cannot diverge |
| notebook 03 §3.1 | decode from source per backbone; real train-split ambience padding; provenance sidecar |
| notebook 03 §1 | ffmpeg provisioning (C-18) |
| notebook 03 §3 | the band column — `clap` reads 30% time / 33% band, where it used to read 100% |
| notebook 02 | `load_mono(path, sr, …)`, `window_fixed(…, n_out, sr)`. **Byte-identical at 16 kHz** — the cache and the 29 checks remain valid, no re-run needed |
| `tests/verify_prepared_corpus.py` | 5 new per-rate checks |
| `config.yaml` | `model_handle` per backbone; `_probe_dim` measures real embedding width instead of trusting a constant |

### Environment

```
C:\Users\Admin\acumen-embed          tensorflow 2.21, tensorflow_hub, onnxruntime,
                                     librosa, soundfile, pandas, pyarrow, yaml
Jupyter kernel                       "ACUMEN embed (TF + ONNX)"
```

Installed outside the repo because TensorFlow's bundled headers pushed the path
to **264 characters**, over Windows' 260 limit. A shorter location fixed it
without touching the registry.

---

## 4 · Open — nothing structural, two model choices

| # | Item | Owner |
|---|---|---|
| **1** | **`perch_v2` route.** Its TensorFlow export is **CUDA-only** (`The current platform CPU is not among the platforms required by the module: [CUDA]`), so it cannot run here. Options: ONNX `sammlapp/Perch_v2_headless` → Perch 2.0, 1536-d, **verified on this CPU at 11.2 clips/s**; or `bird-vocalization-classifier/8` → Perch 1.x, 1280-d, plain `hub.load`, one config line | **user** |
| **2** | **`beats_bio`.** Costs 1 of 15 arms. BEATs is not a transformers architecture, so it needs a custom loader rather than a handle. CC-BY-NC-SA. Untouched pending a decision | **user** |
| 3 | Install the torch stack (`clap`, `panns_cnn14`, `beats_bio`) and `birdnetlib` | assistant |
| 4 | Smoke-test each remaining backbone, then run full | assistant |
| 5 | Commit — **12 files are uncommitted**, listed below | either |

### Known trap

**§4.1 shows `perch_v2` as READY and it is not.** The preflight checks whether
modules import, which is cheap; it cannot know a model demands a GPU without
loading it. Do not add `perch_v2` to `BACKBONES_TO_RUN` before item 1 is
settled.

### Uncommitted at checkpoint

```
 M config.yaml
 M docs/DECISIONS_LOG.md
 M docs/DEFECT_REGISTER.md
 M notebooks/02_acoustic_preparation.ipynb
 M notebooks/03_acoustic_embeddings.ipynb
 M notebooks/ACOUSTIC_NOTES.md
 M notebooks/NOTEBOOK_02_HANDOFF.md
 M notebooks/PIPELINE_REFERENCE.md
 M tests/verify_prepared_corpus.py
?? acoustic/contract.py
?? tests/test_contract_parity.py
?? docs/CHECKPOINT_2026-10-05.md
```

---

## 5 · To resume

1. Select the **`ACUMEN embed (TF + ONNX)`** kernel in notebook 03 — the
   `.venv` kernel has no TensorFlow and §4.1 will show everything BLOCKED.
2. `LIMIT = 64` for a ten-second confidence check; `LIMIT = None` for the real
   10-minute `yamnet` run.
3. Settle items 1 and 2 above before widening `BACKBONES_TO_RUN`.

Detail lives where it always does: `notebooks/ACOUSTIC_NOTES.md` (89 entries),
`docs/DECISIONS_LOG.md`, `docs/DEFECT_REGISTER.md` §0, and
`notebooks/NOTEBOOK_02_HANDOFF.md` §5.
