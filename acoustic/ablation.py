"""Phase 2 — R3 ablation: which acoustic backbone(s), and combined how?

Converts an assumed design choice into a measured finding. See
`notebooks/ACOUSTIC_NOTES.md` D-11, D-12 and D-25/D-26 for the reasoning, and
`config.yaml: acoustic.ablation` for the configuration this reads. That file
is authoritative for the arm list; the groups below explain *why* each exists.

O7 ASKS A TWO-BACKBONE QUESTION; THIS ANSWERS A WIDER ONE
---------------------------------------------------------
O7 as written in ROADMAP.md is "does the dual-backbone design beat either
single backbone" -- a six-arm question about YAMNet and BirdNET. The arm list
grew to fifteen because the original two were chosen before the AudioSet
leaderboard was checked, and both sit near its bottom (YAMNet ~0.306 mAP,
BirdNET bioacoustic-only) while frozen embeddings make extra arms nearly free.

    Group A (6)   yamnet/birdnet alone + 4 fusion strategies   <- O7 proper
    Group B (1)   raw_spectrogram_baseline (D-20)              <- is ANY
                                                                  pretrained
                                                                  backbone
                                                                  earning its
                                                                  place?
    Group C (4)   perch_v2, beats_bio and pairings             <- stronger
    Group D (4)   clap (zero-shot), panns_cnn14 and pairings      alternatives

**Report A as O7's answer.** B, C and D are a separate contribution --
"the conventional YAMNet+BirdNET pairing is not the best available choice" --
and must be written up as such, not folded into O7 to make its result look
stronger. Conflating them is the failure mode an examiner will find: an
objective answered with a different experiment than the one it specifies.

WHY THE FUSION STRATEGIES ARE SEPARATE ARMS
-------------------------------------------
The original contract said "both fused" but never said *how*, and the ways to
combine two backbones are not equivalent:

    yamnet_only     1024-d  ->  head                     general-audio baseline
    birdnet_only    1024-d  ->  head                     bioacoustic baseline
    early_concat    2048-d  ->  head                     can learn CROSS-backbone
                                                         interactions
    late_mean       two heads -> average the 7 scores    independent votes
    late_learned    two heads -> weighted combination    learned vote weights
    per_class       human classes from YAMNet,           routes each class to the
                    animal classes from BirdNET          backbone assumed best

Only `early_concat` can represent "BirdNET says distress AND YAMNet says
gunshot", which is the co-occurrence evidence the blueprint calls hard to
explain as anything other than active poaching. The late options combine only
at the output, after that interaction has been discarded.

WHY THIS IS CHEAP
-----------------
The backbones are FROZEN. Embeddings are therefore computed once over the
whole corpus and cached to disk; each config then trains only a small head,
which takes seconds.

    expensive, once :  N clips x 6 backbones -> cached N x D arrays
    cheap, many times: cached arrays -> small head -> scores

The embedding pass reads `config.yaml: acoustic.backbones`, which MUST remain
a superset of every `backbones:` list in `acoustic.ablation.configs`. It was
not, for a while: four backbones were named by arms and absent from that key,
which would have failed 8 of 15 arms at run time (C-07).

PROTOCOL — the part that keeps the result honest
------------------------------------------------
Training fifteen configs, reading test accuracy, and reporting the best is
selection on the test set, and it biases the headline number upward. Fifteen
arms makes this worse than six, not better: more arms means more chances for
one to win on noise alone.

    1. train every config on          TRAIN
    2. choose the winner on           CALIB      <- selection happens here
    3. report the winner once on      TEST       <- touched once, at the end
    4. repeat across 5 seeds; if configs differ by less than seed variance,
       report "no significant difference", never a winner

With 15 arms, step 4 is not optional. Report the full 15-row table with
per-seed spread, not just the winner -- a winner quoted alone from 15 arms is
a number an examiner is right to distrust.

A negative result is still a result: if no fused config beats the better
single backbone, that is reported as the finding.

COMPUTE COST IS A RESULT, NOT A FOOTNOTE
----------------------------------------
Dual-backbone inference costs roughly 2x single-backbone. On a
battery-powered AudioMoth a 1% accuracy gain at double the energy may be the
wrong engineering choice, so latency and model size are reported alongside
detection metrics for every config.
"""


def compute_embeddings(records: list[dict], backbone: str, cache_dir: str) -> str:
    """Run a frozen backbone over every record once and cache the result.

    Returns the path to the cached array. Subsequent ablation runs read this
    rather than recomputing, which is what makes testing fifteen configs cheap.

    `backbone` is any key of `config.yaml: acoustic.backbone_inputs` --
    yamnet, birdnet, perch_v2, beats_bio, clap, panns_cnn14 -- each of which
    declares its own expected sample rate, window length and embedding width.
    Do NOT assume 16 kHz / 3 s / 1024-d: the arms differ on all three, and
    reading the per-backbone spec is what keeps that from silently truncating.

    Two arms need special handling and must not be silently skipped:

    - `raw_spectrogram_baseline` (D-20) passes an empty `backbones: []` and
      has no pretrained model -- this function is not called for it. It
      computes a fixed-size log-mel spectrogram directly from the audio (e.g.
      `librosa.feature.melspectrogram`), cached the same way, so `train_head`
      stays backbone-agnostic.
    - `clap_zeroshot` has NO trained head at all. CLAP scores a clip by
      cosine similarity against the seven text prompts in
      `acoustic.open_world.clap_zero_shot.prompts` -- one per class, all seven
      required, or the arm cannot produce an output comparable to the other
      fourteen (C-07). It therefore skips `train_head` entirely and is
      unaffected by `seed`, so its per-seed variance is zero by construction;
      say so in the write-up rather than reporting it as a stable arm.

    Neither is implemented yet; flagged here so they are not lost when this
    file moves past NotImplementedError.
    """
    raise NotImplementedError


def train_head(embeddings, labels, fusion: str, seed: int, config: dict):
    """Train one small multi-label head on cached embeddings.

    Sigmoid activation with binary cross-entropy, never softmax: several
    classes are genuinely true at once in field audio (see ACOUSTIC_NOTES
    F-06/D-07).
    """
    raise NotImplementedError


def run_ablation(records: list[dict], config: dict) -> dict:
    """Run every config in `config['acoustic']['ablation']['configs']`.

    For each config and each seed: train on TRAIN, evaluate on CALIB for
    selection, and record metrics. Only the selected winner is finally scored
    on TEST.

    Returns a results dict keyed by config name, each holding per-seed metrics
    plus mean and standard deviation, so that differences smaller than seed
    variance can be identified and reported as such.
    """
    raise NotImplementedError


def select_winner(results: dict, select_on: str = "calib") -> tuple[str, bool]:
    """Pick the best config on the selection split.

    Returns (config_name, is_significant). `is_significant` is False when the
    top configs are separated by less than seed standard deviation, in which
    case the write-up must say the comparison was inconclusive rather than
    naming a winner.
    """
    raise NotImplementedError
