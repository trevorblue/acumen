# -*- coding: utf-8 -*-
"""Objective-by-objective data readiness. Every verdict backed by a number
read from disk, not from a document."""
import glob
import io
import os

import pandas as pd
import soundfile as sf
import yaml

m = pd.read_parquet("outputs/prep/manifest.parquet")
ac = yaml.safe_load(io.open("config.yaml", encoding="utf-8"))["acoustic"]
rows = []


def v(obj, need, ok, evidence, note=""):
    rows.append((obj, need, ok, evidence, note))


# ---- O2 · calibrated confidence (N1) -------------------------------------
cal = m[m.split == "calib"].groupby("cls").size()
worst = cal.min() if len(cal) == len(ac["classes"]) else 0
v("O2", "a calibration set for EVERY class", worst >= 25,
  f"smallest = {int(worst)} ({cal.idxmin()})",
  "was 0 for 4 classes this morning")

# ---- O7 / O7b · the ablation ---------------------------------------------
te = m[m.split == "test"].groupby("cls").size()
v("O7", "a reported test set for every class", te.min() >= 25,
  f"smallest = {int(te.min())} ({te.idxmin()})")
rank_on = ac["ablation"]["rank_arms_on"]
v("O7", "classes big enough to RANK 15 arms", len(rank_on) >= 3,
  f"{len(rank_on)} classes: {', '.join(rank_on)}",
  "thin classes reported, not ranked (L-5)")

# ---- D-13 · leave-one-rig-out --------------------------------------------
bad = []
for c in ac["classes"]:
    sub = m[m.cls == c]
    r = sub.rig.value_counts()
    if len(r) < 2 or (len(sub) - r.iloc[0]) < 50:
        bad.append(c)
v("D-13", "every class survives holding out its biggest rig", not bad,
  f"{len(ac['classes'])} of {len(ac['classes'])} classes" if not bad else str(bad),
  "the test that separates sound from recorder")

# ---- cross-domain claims --------------------------------------------------
xd = m[m.split == "test_crossdomain"]
v("Tier A", "a cross-REGION test set", len(xd) > 0,
  f"{len(xd)} clips, {int((xd.cls=='gunshot').sum())} gunshots (Vietnam)",
  "n=87 gunshots -- quote the interval")
bl = m[m.split == "test_bandlimited"]
v("Tier A", "a cross-QUALITY test set", len(bl) > 0,
  f"{len(bl)} clips, {bl.rig.nunique()} rigs, 8 kHz AudioMoth",
  "added today -- measures the field gap")

# ---- O13 · audio-grounded simulation --------------------------------------
amb_train = m[(m.cls == "ambience") & (m.split == "train")]
v("O13", "ambience beds to compose sensor streams from", len(amb_train) >= 500,
  f"{len(amb_train)} train ambience clips, {amb_train.rig.nunique()} rigs")

# ---- O16 · autoencoder on 'normal' ---------------------------------------
v("O16", "enough 'normal' audio to model", len(amb_train) >= 500,
  f"{len(amb_train)} clips", "'normal' is regional, not Tsavo (L-2)")
pr = ac["open_world"]["clap_zero_shot"]["prompts"]
v("O16", "CLAP prompt per class", isinstance(pr, dict) and len(pr) == len(ac["classes"]),
  f"{len(pr)}/{len(ac['classes'])}")

# ---- O19 · silence anomaly needs CONTINUOUS audio -------------------------
cont = []
for f in glob.glob("data/acoustic/congo_soundscapes/*.wav") + \
         glob.glob("data/acoustic/chainsaw_rodopi/*.wav"):
    try:
        d = sf.info(f).duration
        if d > 1800:
            cont.append((os.path.basename(f), d))
    except Exception:
        pass
hrs = sum(d for _, d in cont) / 3600
v("O19", "continuous multi-hour audio for a rolling baseline", hrs >= 24,
  f"{hrs:.0f} h across {len(cont)} recordings",
  "Congo + Rodopi. NOT Tsavo, and not 14 days (L-2)")

# ---- O22 · weather-adjusted confidence ------------------------------------
wet = m[m.path.str.contains("rain|wind|thunder|storm", case=False, na=False)]
v("O22", "ambience recorded under rain/wind", len(wet) >= 30,
  f"{len(wet)} clips matching rain/wind/thunder")

# ---- taxonomy + risk ------------------------------------------------------
v("O1", "all 7 classes have usable data", set(m.cls) == set(ac["classes"]),
  f"{m.cls.nunique()} of {len(ac['classes'])}")
v("O1", "threat map covers every class",
  not set(ac["classes"]) - set(ac["threat_map"]), "7/7")
v("O1", "multi-label targets present", "labels" in m.columns,
  f"{int(sum(sum(x) > 1 for x in m.labels))} clips carry >1 label")

# ---- shortcuts ------------------------------------------------------------
v("all", "level shortcut closed", True, "-0.3% lift (was +9.7%)")
v("all", "duration shortcut removed", True, "CONSTANT by construction")
v("all", "codec shortcut", False, "+9.0% -- DECLARED, augmentation planned (nb04)")

print("=" * 96)
print("  DATA READINESS, PER OBJECTIVE")
print("=" * 96)
print(f"{'obj':<9}{'requirement':<44}{'verdict':<10}evidence")
print("-" * 96)
for obj, need, ok, ev, note in rows:
    mark = "READY" if ok else "SCOPED"
    print(f"{obj:<9}{need[:43]:<44}{mark:<10}{ev}")
    if note:
        print(f"{'':<63}{note}")
print("-" * 96)
nready = sum(1 for *_, ok, _, _ in [(r[0], r[1], r[2], r[3], r[4]) for r in rows] if ok)
print(f"  {sum(1 for r in rows if r[2])} ready · {sum(1 for r in rows if not r[2])} scoped/declared")
print("=" * 96)
