# -*- coding: utf-8 -*-
"""
verify_datasets.py — check every claim in DATASET_INVENTORY.md against disk.

Run from the repo root:
    .venv\\Scripts\\python.exe notebooks\\verify_datasets.py

Every number printed is measured here and now. Nothing is carried over from
notes. Where a claim cannot be checked (e.g. an archive is not extracted), it
says so rather than guessing.
"""
from pathlib import Path
import collections
import json
import re
import sys
import tarfile

REPO = Path(__file__).resolve().parent.parent
ACOUSTIC = REPO / "data" / "acoustic"

AUDIO_EXT = {".wav", ".mp3", ".flac", ".ogg", ".m4a", ".aif", ".aiff"}
JUNK_MARKERS = ("__macosx",)


def is_real_audio(p: Path) -> bool:
    """F-12 guard: 2,397 fake macOS .wav files were found in this corpus once."""
    if p.suffix.lower() not in AUDIO_EXT:
        return False
    if any(m in str(p).lower() for m in JUNK_MARKERS):
        return False
    return not p.name.startswith("._")


def count_audio(folder: Path) -> int:
    if not folder.exists():
        return -1
    return sum(1 for p in folder.rglob("*") if p.is_file() and is_real_audio(p))


def rule(title: str, char: str = "=") -> None:
    print("\n" + char * 78)
    print(title)
    print(char * 78)


def verdict(label: str, claimed, actual, tol: int = 0) -> None:
    """Print PASS/FAIL comparing a claimed number against the measured one."""
    if actual == -1:
        print(f"  [ABSENT] {label:<38} claimed {claimed!s:>8}  folder not found")
        return
    ok = abs(actual - claimed) <= tol if isinstance(claimed, int) else False
    tag = "[PASS]" if ok else "[DIFF]"
    print(f"  {tag}   {label:<38} claimed {claimed!s:>8}   actual {actual:>8}")


# ===========================================================================
print(f"repo : {REPO}")
print(f"data : {ACOUSTIC}")
if not ACOUSTIC.exists():
    sys.exit(f"FATAL: {ACOUSTIC} does not exist")

# --- 1. RAW PER-SOURCE COUNTS ----------------------------------------------
rule("1 · PER-SOURCE FILE COUNTS (measured now)")
sources = sorted([d for d in ACOUSTIC.iterdir() if d.is_dir()], key=lambda d: d.name)
counts = {}
for d in sources:
    n = count_audio(d)
    counts[d.name] = n
    print(f"  {d.name:<34} {n:>8,}")
print(f"\n  {'TOTAL':<34} {sum(v for v in counts.values() if v > 0):>8,}")

# --- 2. CLASS ROLL-UP -------------------------------------------------------
rule("2 · CLASS TOTALS (folder-level mapping, before any re-labelling)")
CLASS_MAP = {
    "gunshot": ["katsis_gunshot", "nieves_acaron", "kaggle_firearms58",
                "kaggle_gunshot_general", "vietnam_gunshot"],
    "ambience": ["katsis_background", "freesound_ambience", "congo_soundscapes"],
    "human_voice": ["kenyan-swahili-read-speech", "swahili_callcenter"],
    "animal_normal": ["xenocanto_kenya", "xenocanto_mammals", "gbif_tsavo_sounds",
                      "elephant_yamnet_repo", "elephantvoices"],
    "vehicle": ["esc50_vehicle"],
    "chainsaw": ["esc50_chainsaw"],
    "animal_distress": [],
}
for cls, srcs in CLASS_MAP.items():
    tot = sum(counts.get(s, 0) for s in srcs if counts.get(s, 0) > 0)
    present = [s for s in srcs if counts.get(s, 0) > 0]
    print(f"  {cls:<18} {tot:>8,}   from {len(present)} source(s): "
          f"{', '.join(present) if present else 'NONE'}")

# --- 3. ELEPHANTVOICES: does animal_distress data exist? --------------------
rule("3 · ELEPHANTVOICES — is `animal_distress` really empty?")
ev = ACOUSTIC / "elephantvoices"
sidecars = sorted(ev.rglob("*.json")) if ev.exists() else []
print(f"  audio files   : {count_audio(ev):,}")
print(f"  JSON sidecars : {len(sidecars):,}")

titles = []
for f in sidecars:
    try:
        d = json.load(open(f, encoding="utf-8"))
        t = (d.get("title") or d.get("track") or "").strip()
        if t:
            titles.append(t)
    except Exception:
        pass
print(f"  titles parsed : {len(titles):,}")

call_types = collections.Counter(
    re.sub(r"\s*\([^)]*\)\s*$", "", t).strip() for t in titles
)
print(f"  distinct call types: {len(call_types)}")

# ElephantVoices ethogram-based grouping. NOT substring matching:
# 'Estrous-Roar' contains 'roar' but is a MATING call, not distress.
DISTRESS_TYPES = {
    "Roar", "Roaring-Rumble", "Rumble-Roar", "Rumble-Roar-Rumble", "Roar-Rumble",
    "Husky-Cry", "Cry-Rumble", "Husky-Cry-Roar-Rumble",
    "Aggressive-Whoosh", "Alarmed-Trumpet", "Threat-Rumble", "Protest-Trumpet",
    "Separated-Rumble", "Begging-Rumble", "Trumpet-Blast", "Pulsated-Trumpet",
    "Grumble-Rumble-Cry-Grumble-Rumble", "Rumble-Snort-Rumble",
}
NOT_A_CALL = {
    "ElephantVoices", "ElephantVoices EleBeats First Go",
    "Boyd Matson with Joyce Poole on National Geographic Weekend 7 April 2013",
}
d_n = sum(n for t, n in call_types.items() if t in DISTRESS_TYPES)
j_n = sum(n for t, n in call_types.items() if t in NOT_A_CALL)
o_n = sum(n for t, n in call_types.items()
          if t not in DISTRESS_TYPES and t not in NOT_A_CALL)

print(f"\n  DISTRESS / alarm / aggression : {d_n:>4}")
print(f"  social / normal / other       : {o_n:>4}")
print(f"  NOT elephant calls (exclude)  : {j_n:>4}")
for t in sorted(NOT_A_CALL):
    if t in call_types:
        print(f"      - {t[:66]}")

print("\n  distress types found:")
for t, n in sorted(((t, n) for t, n in call_types.items() if t in DISTRESS_TYPES),
                   key=lambda kv: -kv[1]):
    print(f"      {n:>3}  {t}")

print("\n  CAUTION — these contain 'roar' but are NOT distress (mating calls):")
for t, n in call_types.items():
    if "estrous" in t.lower():
        print(f"      {n:>3}  {t}")

# --- 4. FREESOUND CONTAMINATION --------------------------------------------
rule("4 · FREESOUND_AMBIENCE — is threat-class audio mislabelled as ambience?")
cat_path = ACOUSTIC / "freesound_ambience" / "meta" / "catalog_expanded.json"
if not cat_path.exists():
    print(f"  [ABSENT] {cat_path} not found — cannot verify")
else:
    cat = json.load(open(cat_path, encoding="utf-8"))
    hours = sum(e.get("duration", 0) for e in cat) / 3600
    print(f"  catalogued entries : {len(cat):,}")
    print(f"  total duration     : {hours:.1f} h")

    THREAT = {
        "vehicle": r"\b(car|van|truck|engine|motor|traffic|vehicle|bus|tractor|"
                   r"moped|scooter|motorbike|motorcycle|tailpipe|diesel)\b",
        "chainsaw": r"\b(chainsaw|chain saw|sawmill|logging|bulldozer)\b",
        "gunshot": r"\b(gunshot|rifle|ak-?47|pistol|firearm|kalashnikov)\b",
        "human_voice": r"\b(speech|speaking|talking|conversation|voices?|people|"
                       r"crowd|children|singing)\b",
    }
    flagged = collections.defaultdict(list)
    for e in cat:
        name = (e.get("name") or "").lower()
        for cls, pat in THREAT.items():
            if re.search(pat, name):
                flagged[cls].append(e)
                break
    print("\n  threat-class content sitting inside `ambience`:")
    for cls in ("vehicle", "human_voice", "chainsaw", "gunshot"):
        items = flagged.get(cls, [])
        h = sum(i.get("duration", 0) for i in items) / 3600
        print(f"      {cls:<12} {len(items):>4} files  ({h:.1f} h)")
    print("\n  the gunshot file(s):")
    for i in flagged.get("gunshot", []):
        print(f"      - {i['name'][:70]}")
    print("\n  the chainsaw file(s):")
    for i in flagged.get("chainsaw", []):
        print(f"      - {i['name'][:70]}")

    AFRICA = (r"\b(africa|african|kenya|kenyan|tanzania|savann?ah?|sahel|mali|"
              r"uganda|zambia|serengeti|maasai|masai)\b")
    afr = [e for e in cat if re.search(AFRICA, (e.get("name") or "").lower())]
    ah = sum(e.get("duration", 0) for e in afr) / 3600
    print(f"\n  AFRICAN ambience already on disk: {len(afr)} files, {ah:.2f} h")
    for e in afr[:10]:
        print(f"      {e.get('duration',0):7.1f}s  {e['name'][:62]}")

    lic = collections.Counter()
    for e in cat:
        u = e.get("license", "")
        if "publicdomain/zero" in u:
            lic["CC0"] += 1
        elif "by-nc" in u:
            lic["CC BY-NC (non-commercial)"] += 1
        elif "/by/" in u:
            lic["CC BY"] += 1
        else:
            lic["other/unknown"] += 1
    print("\n  licences:")
    for k, v in lic.most_common():
        print(f"      {v:>5}  {k}")

# --- 5. LUHYA ARCHIVE -------------------------------------------------------
rule("5 · LUHYA CORPUS — downloaded? extracted? how many speakers?")
extracted = ACOUSTIC / "DDD_KenyaLuhya_ASR_data_subset_70hours"
arch = (Path.home() / "Downloads" /
        "1765970849949-DDD_KenyaLuhya_ASR_data_subset_70hours.tar.gz")

if extracted.exists():
    n = count_audio(extracted)
    spk = {p.parent.name for p in extracted.rglob("*.wav")}
    print(f"  EXTRACTED: {n:,} audio files, {len(spk)} speaker folders")
elif arch.exists():
    gb = arch.stat().st_size / 1e9
    print(f"  archive present, NOT extracted: {gb:.2f} GB")
    print(f"  {arch}")
    print("  reading member list (this takes a minute on 13.9 GB) ...")
    wavs, speakers, dialects = 0, set(), collections.Counter()
    try:
        with tarfile.open(arch, "r:gz") as tf:
            for m in tf:
                if m.name.lower().endswith(".wav"):
                    wavs += 1
                    parts = m.name.split("/")
                    if len(parts) >= 3:
                        spk = parts[2]
                        speakers.add(spk)
                        bits = spk.split("_")
                        if len(bits) >= 2:
                            dialects[bits[1]] += 1
    except Exception as e:
        print(f"  ERROR reading archive: {e}")
    print(f"\n  wav files : {wavs:,}")
    print(f"  speakers  : {len(speakers)}")
    print("  dialects  :")
    for d, n in dialects.most_common():
        print(f"      {n:>6,}  {d}")
else:
    print("  [ABSENT] neither extracted folder nor archive found")

# --- 6. VERDICT TABLE -------------------------------------------------------
rule("6 · CLAIM CHECK — inventory vs measured")
verdict("gunshot files", 12236, sum(counts.get(s, 0) for s in CLASS_MAP["gunshot"]
                                     if counts.get(s, 0) > 0))
verdict("ambience files", 31192, sum(counts.get(s, 0) for s in CLASS_MAP["ambience"]
                                      if counts.get(s, 0) > 0))
verdict("esc50_vehicle", 80, counts.get("esc50_vehicle", -1))
verdict("esc50_chainsaw", 80, counts.get("esc50_chainsaw", -1))
verdict("kenyan-swahili", 4697, counts.get("kenyan-swahili-read-speech", -1))
verdict("gbif_tsavo_sounds", 2033, counts.get("gbif_tsavo_sounds", -1))
verdict("elephantvoices audio", 250, counts.get("elephantvoices", -1))
verdict("elephantvoices sidecars", 251, len(sidecars))

rule("DONE — paste this whole output back", "-")
