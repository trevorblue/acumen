"""Notebook 02's windowing and `acoustic/contract.py` must stay identical.

Notebook 03 imports the module. Notebook 02 keeps its own definitions, because
they are the originals and 38 executed cells plus 11,352 cached clips depend on
them — rewriting a proven path to use an import is a risk with no payoff.

The cost of that choice is two copies of one rule, which is precisely the
setup for C-06, C-07 and C-10: a rule stated twice, changed once. This file is
what makes a divergence fail loudly instead of silently producing a cache that
no longer matches what the backbones are fed.

The RMS assertions below guard C-17 specifically: `adapt()` once padded after
normalising, so the level reaching each model varied 0.0274 to 0.0500 across
backbones where the guarantee is zero variance. `assert_contract` checks the
array that LEAVES the pipeline, which is where that defect was visible and the
cache was not.

Run with plain python (no pytest needed):
    python tests/test_contract_parity.py
"""
import io
import json
import pathlib
import sys
import warnings

import numpy as np

warnings.filterwarnings("ignore")

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from acoustic import contract as K  # noqa: E402

NB02 = REPO / "notebooks" / "02_acoustic_preparation.ipynb"
WINDOW_CELL = "8a5db250"       # the cell defining window_fixed
PRIMS_CELL = "b813efc1"        # remove_dc / normalise_rms / band_limit


def load_cell(cell_id, stop_at=None):
    nb = json.load(io.open(NB02, encoding="utf-8"))
    for c in nb["cells"]:
        if c.get("id") == cell_id:
            src = "".join(c["source"])
            return src[:src.index(stop_at)] if stop_at else src
    raise SystemExit(f"cell {cell_id} not found in {NB02.name}")


# notebook 02's definitions, in an environment holding only its constants
nb02 = {"np": np, "warnings": warnings,
        "TARGET_SR": 16_000, "CLIP_SEC": 3.0, "CLIP_LEN": 48_000,
        "TARGET_RMS": 0.05, "SEED": 7}
exec(compile(load_cell(PRIMS_CELL), "<nb02 prims>", "exec"), nb02)
exec(compile(load_cell(WINDOW_CELL, "# The guarantee at the cache"),
             "<nb02 window>", "exec"), nb02)

results = []


def check(name, ok, note=""):
    results.append((bool(ok), name, note))
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"  {note}" if note else ""))


print("=" * 78)
print("  notebook 02  vs  acoustic/contract.py")
print("=" * 78)

# ---- primitives ----------------------------------------------------------
rng = np.random.default_rng(11)
for n in (1000, 48_000, 160_000):
    y = (rng.standard_normal(n).astype(np.float32) * 0.3 + 0.07)
    check(f"remove_dc agrees on n={n:,}",
          np.allclose(nb02["remove_dc"](y), K.remove_dc(y), atol=1e-7))
    check(f"normalise_rms agrees on n={n:,}",
          np.allclose(nb02["normalise_rms"](y), K.normalise_rms(y), atol=1e-7))

# silent input is the F-19 edge case: must be returned untouched, not divided
z = np.zeros(48_000, dtype=np.float32)
check("normalise_rms leaves silence alone in both",
      np.array_equal(nb02["normalise_rms"](z), K.normalise_rms(z)))

# ---- windowing, no pool (crop and zero-pad paths) ------------------------
for label, n in (("shorter", 8_000), ("exact", 48_000), ("longer", 480_000)):
    y = np.random.default_rng(5).standard_normal(n).astype(np.float32)
    a = nb02["window_fixed"](y, rng=np.random.default_rng(3))
    b = K.window_at(y, 48_000, 16_000, rng=np.random.default_rng(3))
    check(f"window agrees, {label} input, no pool",
          a.shape == b.shape and np.array_equal(a, b),
          f"{len(a):,} samples")

# ---- windowing WITH an ambience pool (the branch with all the randomness) -
pool = [np.random.default_rng(i).standard_normal(16_000 * 4).astype(np.float32)
        * 0.1 for i in range(8)]
for seed in (0, 1, 2, 7, 13):
    y = np.random.default_rng(5).standard_normal(8_000).astype(np.float32)
    a = nb02["window_fixed"](y, ambience_pool=pool,
                             rng=np.random.default_rng(seed))
    b = K.window_at(y, 48_000, 16_000, ambience_pool=pool,
                    rng=np.random.default_rng(seed))
    check(f"window agrees with pool, seed={seed}",
          a.shape == b.shape and np.allclose(a, b, atol=1e-7))

# ---- the module must also hold the contract at the other rates -----------
for sr, sec in ((48_000, 3.0), (32_000, 5.0), (48_000, 10.0), (32_000, 3.0)):
    n_out = K.n_samples(sr, sec)
    p = [np.random.default_rng(i).standard_normal(sr * 4).astype(np.float32)
         * 0.1 for i in range(6)]
    y = np.random.default_rng(5).standard_normal(int(sr * 0.5)).astype(np.float32)
    out = K.normalise_rms(K.remove_dc(
        K.window_at(y, n_out, sr, ambience_pool=p,
                    rng=np.random.default_rng(0))))
    try:
        K.assert_contract(out, sr, sec)
        check(f"contract holds at {sr // 1000}k/{sec:g}s", True,
              f"{n_out:,} samples")
    except AssertionError as exc:
        check(f"contract holds at {sr // 1000}k/{sec:g}s", False, str(exc))

print()
print("=" * 78)
bad = [n for ok, n, _ in results if not ok]
print(f"  {len(results) - len(bad)} passed, {len(bad)} failed")
for n in bad:
    print(f"    FAILED: {n}")
print("=" * 78)
sys.exit(1 if bad else 0)
