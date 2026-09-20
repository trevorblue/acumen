"""Cross-key invariants inside `config.yaml: acoustic`.

These exist because of C-07 (see `notebooks/ACOUSTIC_NOTES.md`). When the
ablation grew from 6 arms to 15, three of the four places that needed updating
were updated and the fourth was not: four backbones were named by arms and
absent from `acoustic.backbones`, the key the embedding pass reads. The file
still parsed, every value was individually well-formed, and 8 of 15 arms would
have failed at run time in notebook 03.

Nothing reads these keys yet, which is exactly the problem -- configuration
that no code exercises is configuration that nothing validates. These tests
are that validation, and they need no model, no audio and no GPU.
"""
import pathlib

import pytest

yaml = pytest.importorskip("yaml")

CONFIG = pathlib.Path(__file__).resolve().parents[1] / "config.yaml"


@pytest.fixture(scope="module")
def acoustic():
    with CONFIG.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh)["acoustic"]


def _arm_backbones(acoustic):
    return {b for arm in acoustic["ablation"]["configs"]
            for b in (arm.get("backbones") or [])}


def test_every_arm_backbone_is_declared(acoustic):
    """`acoustic.backbones` must be a superset of every arm's backbone list.

    This is the C-07 bug. The embedding pass reads `acoustic.backbones` to
    decide what to compute; a backbone named by an arm but missing there is an
    arm that cannot run.
    """
    missing = _arm_backbones(acoustic) - set(acoustic["backbones"])
    assert not missing, (
        f"arms name backbones absent from acoustic.backbones: {sorted(missing)}"
    )


def test_every_declared_backbone_has_an_input_spec(acoustic):
    """Each backbone declares its own sample rate, window and embedding width.

    The six are not interchangeable -- assuming 16 kHz / 3 s / 1024-d silently
    truncates the ones that differ.
    """
    missing = set(acoustic["backbones"]) - set(acoustic["backbone_inputs"])
    assert not missing, f"no backbone_inputs entry for: {sorted(missing)}"


def test_clap_has_one_prompt_per_class(acoustic):
    """CLAP classifies by similarity to text, so its prompt list IS its class list.

    Five prompts for seven classes produced a 5-way score incomparable to the
    other fourteen arms -- and the two missing prompts were both non-threat
    classes, leaving the arm no way to say "nothing threatening here".
    """
    prompts = acoustic["open_world"]["clap_zero_shot"]["prompts"]
    assert isinstance(prompts, dict), (
        "prompts must be a class->prompt mapping, not a bare list: a list "
        "cannot show which class a missing prompt belongs to"
    )
    missing = set(acoustic["classes"]) - set(prompts)
    assert not missing, f"no CLAP prompt for class: {sorted(missing)}"


def test_threat_map_covers_every_class(acoustic):
    missing = set(acoustic["classes"]) - set(acoustic["threat_map"])
    assert not missing, f"classes absent from threat_map: {sorted(missing)}"


def test_risk_classes_are_real_classes(acoustic):
    """noisy-OR aggregates over these; a typo here silently drops a threat."""
    unknown = set(acoustic["risk_classes"]) - set(acoustic["classes"])
    assert not unknown, f"risk_classes names non-classes: {sorted(unknown)}"


def test_head_is_multilabel(acoustic):
    """D-07: field audio overlaps, so several classes are true at once.

    Softmax would force them to compete and make "a gunshot over wind over
    birdsong" unrepresentable.
    """
    assert acoustic["head_activation"] == "sigmoid"
    assert acoustic["loss"] == "binary_crossentropy"


def test_selection_split_is_not_the_reporting_split(acoustic):
    """D-27: with 15 arms, selecting on test would inflate the headline twice.

    Once by picking a winner from fifteen, once by reporting that winner on the
    split it was picked on.
    """
    ablation = acoustic["ablation"]
    assert ablation["select_on"] != ablation["report_on"], (
        "selection and reporting must use different splits"
    )
    assert len(ablation["seeds"]) >= 3, (
        "with 15 arms, differences smaller than seed variance must be "
        "detectable, which needs several seeds"
    )


def test_mixing_backgrounds_come_from_the_manifest(acoustic):
    """DEF-3's remedy must not reintroduce leakage.

    `real_audio_mixing` originally named raw source folders. Reading those
    directly bypasses every split the manifest encodes, so `test` ambience
    could be mixed into a training clip -- test audio inside training data,
    invisible to notebook 02's assertions because they check the manifest and
    this routes around it.
    """
    mix = acoustic["augmentation"]["real_audio_mixing"]
    if not mix.get("enabled"):
        pytest.skip("real_audio_mixing disabled")

    assert mix.get("source") == "manifest", (
        "backgrounds must be drawn from manifest rows, not raw source folders"
    )
    assert mix.get("restrict_backgrounds_to_split") == "train", (
        "backgrounds must come from the train split only, or mixing leaks "
        "calib/test audio into training"
    )


def test_mixing_covers_the_class_it_exists_for(acoustic):
    """`human_voice` is 83% recoverable from packaging alone (DEF-3).

    Mixing is the remedy. If it does not apply to that class, the remedy does
    not address the defect it was written for.
    """
    mix = acoustic["augmentation"]["real_audio_mixing"]
    if not mix.get("enabled"):
        pytest.skip("real_audio_mixing disabled")

    applied = set(mix.get("apply_to", []))
    assert "human_voice" in applied, "DEF-3's target class is not mixed"

    unknown = applied - set(acoustic["classes"])
    assert not unknown, f"apply_to names non-classes: {sorted(unknown)}"

    # background classes must NOT be mixed into: it teaches nothing and blurs
    # the boundary silence_anomaly (O19) depends on.
    assert not ({"ambience", "animal_normal"} & applied), (
        "mixing background into background teaches nothing"
    )


def test_bimodal_classes_are_reported_per_rig(acoustic):
    """`animal_distress` bundles bird alarms and elephant calls.

    Splitting the class is not available: at the D-29 floor the mammal half
    gets 35 training clips, under the floor of 50, and the run would fail. So
    the remedy is a reporting rule, and a rule nothing enforces is a rule that
    gets forgotten (C-06, C-08).
    """
    ablation = acoustic["ablation"]
    per_rig = ablation.get("report_split_by_rig", [])
    assert "animal_distress" in per_rig, (
        "animal_distress must be reported per rig -- a pooled figure describes "
        "neither a bird alarm nor an elephant rumble"
    )
    unknown = set(per_rig) - set(acoustic["classes"])
    assert not unknown, f"report_split_by_rig names non-classes: {sorted(unknown)}"
    assert ablation.get("report_split_by_rig_reason"), (
        "state WHY, or the next person deletes the rule as noise"
    )
