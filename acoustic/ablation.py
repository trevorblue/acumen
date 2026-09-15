"""Phase 2 — R3 ablation: how should the two acoustic backbones be combined?

Converts an assumed design choice into a measured finding. See
`notebooks/ACOUSTIC_NOTES.md` D-11 and D-12 for the reasoning, and
`config.yaml: acoustic.ablation` for the configuration this reads.

WHY SIX CONFIGS AND NOT THREE
-----------------------------
The original contract compared YAMNet-only, BirdNET-only and "both fused",
but never said *how* "fused" worked. There are three distinct ways to combine
two backbones and they are not equivalent, so all of them are measured:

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
which takes seconds. Six configs cost barely more than three.

    expensive, once :  N clips x 2 backbones -> cached N x 1024 arrays
    cheap, many times: cached arrays -> small head -> scores

PROTOCOL — the part that keeps the result honest
------------------------------------------------
Training six configs, reading test accuracy, and reporting the best is
selection on the test set, and it biases the headline number upward.

    1. train every config on          TRAIN
    2. choose the winner on           CALIB      <- selection happens here
    3. report the winner once on      TEST       <- touched once, at the end
    4. repeat across seeds; if configs differ by less than seed variance,
       report "no significant difference", never a winner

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
    rather than recomputing, which is what makes testing six configs cheap.

    `backbone` is one of "yamnet" / "birdnet" for six of the seven configs.
    The seventh, `raw_spectrogram_baseline` (D-20), passes an empty
    `backbones: []` and has no pretrained model to embed with -- this
    function is not called for it. That config instead computes a fixed-size
    log-mel spectrogram directly from the audio (e.g. via
    `librosa.feature.melspectrogram`), cached the same way, so `train_head`
    below can stay backbone-agnostic. Not yet implemented; flagged here so it
    is not silently skipped when this file moves past NotImplementedError.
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
