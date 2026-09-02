"""ACUMEN — central pipeline controller.

Wires the acoustic branch, spatial branch, fusion/calibration spine, and the
supporting/novel layers into one runnable end-to-end pipeline, strictly in
build-phase order. See docs/ARCHITECTURE.md for the full dependency spine
and docs/ROADMAP.md for what "done" looks like at each phase.

Usage (once modules are implemented):
    python core.py --phase 4        # run through fusion + calibration
    python core.py --config config.yaml
"""

from __future__ import annotations

import argparse
import yaml


def load_config(path: str = "config.yaml") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_pipeline(config: dict, through_phase: int = 4) -> None:
    """Run the pipeline up to (and including) `through_phase`.

    Phase 1: data on disk, nothing else.
    Phase 2: acoustic branch      -> p_acoustic, c_acoustic
    Phase 3: spatial branch       -> p_spatial, c_spatial (SIMULATED labels)
    Phase 4: fusion + calibration -> the honest, abstaining alert object (the spine)
    Phase 5: cost (N2) + decay (N3) applied to the alert object
    Phase 6: lead-time evaluation computed over the alert stream
    Phase 8: counterfactual explanations attached to each alert
    Phase 9: (optional) RL-adversary robustness evaluation
    """
    raise NotImplementedError(
        "Each phase's module is a stub — see docs/ROADMAP.md and implement "
        "phase by phase, never skipping ahead of what a phase attaches to."
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the ACUMEN pipeline.")
    parser.add_argument("--config", default="config.yaml")
    parser.add_argument("--phase", type=int, default=4)
    args = parser.parse_args()

    config = load_config(args.config)
    run_pipeline(config, through_phase=args.phase)


if __name__ == "__main__":
    main()
