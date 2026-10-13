# -*- coding: utf-8 -*-
"""Everything the notebook checks, plus checks it does not run."""
import io
import json
import pathlib

import numpy as np
import pandas as pd
import yaml

m = pd.read_parquet("outputs/prep/manifest.parquet")
ac = yaml.safe_load(io.open("config.yaml", encoding="utf-8"))["acoustic"]
CACHE = pathlib.Path("outputs/prep/cache")
acq = pd.DataFrame(json.loads(pathlib.Path("data/acoustic/acquired_2026_09_20.json")
                              .read_text(encoding="utf-8")))
FLOOR = 25
results = []


def check(name, ok, detail=""):
    results.append((ok, name, detail))
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))


print("=" * 78)
print("  A. SPLIT INTEGRITY  (the notebook checks these)")
print("=" * 78)
for unit in ("group", "path"):
    s = m.groupby(unit).split.nunique()
    check(f"no {unit} straddles splits", (s == 1).all(), f"{int((s>1).sum())} straddling")
check("group never null", m.group.notna().all())
t = m.groupby(["cls", "split"]).size().unstack(fill_value=0)
for c in ("train", "calib", "test"):
    if c not in t:
        t[c] = 0
low = [f"{c}.{s}={t.loc[c,s]}" for c in t.index for s in ("calib", "test")
       if t.loc[c, s] < FLOOR]
check(f"every class clears the floor of {FLOOR}", not low, "; ".join(low))
bl = sorted(m[m.band_limited].split.unique())
check("band-limited stay out of the reported test split",
      set(bl) <= {"train", "test_bandlimited", "test_crossdomain"}, str(bl))
xd = m[m.split == "test_crossdomain"]
check("test_crossdomain is Vietnam only", set(xd.rig.unique()) == {"vietnam"},
      str(sorted(xd.rig.unique())))

print()
print("=" * 78)
print("  B. THE NEW ACQUISITION  (checks the notebook does NOT run)")
print("=" * 78)
key = m.path.str.replace("\\", "/", regex=False)
akey = set(acq.path.str.replace("\\", "/", regex=False))
inman = m[key.isin(akey)]
check("all 144 acquired clips reached the manifest", len(inman) == len(acq),
      f"{len(inman)} of {len(acq)}")
check("acquired clips carry the right classes",
      set(inman.cls) == set(acq.cls), str(sorted(set(inman.cls))))
blr = inman[inman.band_limited]
check("the two 11 kHz clips are flagged band-limited", len(blr) == 2,
      f"{len(blr)} flagged")
check("...and they are NOT in the reported test split",
      not (blr.split == "test").any(), str(sorted(blr.split.unique())))
fsc = inman[inman.rig.str.startswith("fsc22")]
multi = fsc.groupby("group").size()
check("FSC22 multi-segment groups exist (so grouping mattered)",
      (multi > 1).any(), f"largest group = {int(multi.max())} segments")
seg = fsc.groupby("group").split.nunique()
check("no FSC22 source recording is split across sets", (seg == 1).all(),
      f"{int((seg>1).sum())} straddling")

print()
print("=" * 78)
print("  C. DID IT ACTUALLY FIX DEF-10?")
print("=" * 78)
ch = m[m.cls == "chainsaw"]
cht = ch[ch.split == "test"]
check("chainsaw test draws from >1 rig", cht.rig.nunique() > 1,
      f"{cht.rig.nunique()} rigs: {sorted(cht.rig.unique())}")
check("chainsaw has field-recorded audio under evaluation",
      (ch.split == "test_bandlimited").sum() > 0,
      f"{int((ch.split=='test_bandlimited').sum())} Rodopi clips in test_bandlimited")
cg = m[m.cls == "congo_dummy"] if False else m[m.rig.str.startswith("congo_")]
check("congo is 7 recorder positions, not 1", cg.rig.nunique() == 7,
      f"{cg.rig.nunique()} rigs")
check("no row kept the literal rig 'PER_FILE'", not (m.rig == "PER_FILE").any())

print()
print("=" * 78)
print("  D. AUDIO ON DISK MATCHES THE MANIFEST")
print("=" * 78)
sample = m.sample(min(300, len(m)), random_state=0)
missing = [c for c in sample.clip_id if not (CACHE / f"{c}.npy").exists()]
check("sampled clips all have a cached array", not missing, f"{len(missing)} missing")
arrs = [np.load(CACHE / f"{c}.npy") for c in sample.clip_id[:120]
        if (CACHE / f"{c}.npy").exists()]
check("arrays are (48000,) float32",
      all(a.shape == (48_000,) and a.dtype == np.float32 for a in arrs))
rms = np.array([float(np.sqrt((a ** 2).mean())) for a in arrs])
check("RMS normalised to 0.05", bool(np.allclose(rms, 0.05, atol=2e-3)),
      f"mean {rms.mean():.4f} sd {rms.std():.5f}")
check("no silent clips survived", bool((rms > 1e-4).all()))

print()
print("=" * 78)
print("  E. CONFIG CONTRACT")
print("=" * 78)
C = set(ac["classes"])
arm = {b for a in ac["ablation"]["configs"] for b in (a.get("backbones") or [])}
pr = ac["open_world"]["clap_zero_shot"]["prompts"]
mix = ac["augmentation"]["real_audio_mixing"]
check("every arm backbone declared", not arm - set(ac["backbones"]))
check("backbone_inputs complete", not set(ac["backbones"]) - set(ac["backbone_inputs"]))
check("CLAP has 7/7 prompts", isinstance(pr, dict) and not C - set(pr))
check("threat_map covers every class", not C - set(ac["threat_map"]))
check("sigmoid multi-label head", ac["head_activation"] == "sigmoid")
check("select_on != report_on", ac["ablation"]["select_on"] != ac["ablation"]["report_on"])
check("mixing draws from the manifest", mix.get("source") == "manifest")
check("mixing restricted to train", mix.get("restrict_backgrounds_to_split") == "train")
check("manifest carries labels + group",
      {"labels", "group"} <= set(m.columns))

# ---------------------------------------------------------------------------
# D-34 / C-17: the contract must hold at EVERY rate a backbone asks for, not
# only at the 16 kHz cache. Before this, `adapt()` upsampled and zero-padded
# the cached clip, which left the band above 8 kHz empty (F-36) and diluted
# RMS to 0.0274 for CLAP against 0.0500 for yamnet (C-17) -- a level
# difference that varied BETWEEN backbones, where the F-19 guarantee is that
# level has zero variance.
#
# Config-level checks only: these run without audio, without ffmpeg and
# without a model, so they execute in CI. The waveform-level assertions live
# in notebook 03 section 3.1 and run against real clips.
# ---------------------------------------------------------------------------
bi = ac["backbone_inputs"]
check("every backbone declares a model_handle",
      all(bi[b].get("model_handle") for b in ac["backbones"]))

unresolved = [b for b in ac["backbones"]
              if str(bi[b].get("model_handle", "")).startswith("UNRESOLVED")]
check(f"model handles resolved ({len(unresolved)} pending)", not unresolved,
      ", ".join(unresolved) or "all set")

# every declared shape must be constructible: an integer number of samples
shapes = {}
for b in ac["backbones"]:
    sr_b = bi[b]["sample_rate"]
    sec_b = bi[b]["clip_seconds"] or ac["clip_seconds"]
    shapes[b] = (int(sr_b), float(sec_b), int(round(sr_b * sec_b)))
check("every backbone shape is a whole number of samples",
      all(abs(sr * sec - n) < 1e-6 for sr, sec, n in shapes.values()),
      f"{len({(s, c) for s, c, _ in shapes.values()})} distinct shapes")

# the cache can only natively serve backbones that want its own shape; the
# rest MUST be decoded from source, so flag how many that is
native = [b for b, (sr_b, sec_b, _) in shapes.items()
          if (sr_b, sec_b) == (ac["sample_rate"], float(ac["clip_seconds"]))]
check("cache-native backbones identified", len(native) >= 1,
      f"{len(native)} native ({', '.join(native)}), "
      f"{len(shapes) - len(native)} need source decode")

# a backbone asking for a LONGER window than the cache holds must have real
# ambience to pad with, and that ambience must come from train (D-32)
longer = [b for b, (_, sec_b, _) in shapes.items()
          if sec_b > float(ac["clip_seconds"])]
amb_train = int(((m.cls == "ambience") & (m.split == "train")).sum())
check(f"train ambience available to pad {len(longer)} long window(s)",
      not longer or amb_train >= 40,
      f"{amb_train} train ambience clips, need >= 40 (F-18 pool size)")

print()
print("=" * 78)
bad = [n for ok, n, _ in results if not ok]
print(f"  {len(results) - len(bad)} passed, {len(bad)} failed")
if bad:
    for n in bad:
        print(f"    FAILED: {n}")
print("=" * 78)
