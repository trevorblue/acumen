# Contributing to ACUMEN

This is an MSc thesis codebase. The rules below exist to protect the one
thing the whole project depends on: **every result must be honestly earned,
not manufactured by circular evaluation.** Read
[`docs/NOVELTY.md`](docs/NOVELTY.md) before touching the fusion or spatial
modules if that idea is new to you.

## Non-negotiable rules

1. **Never build a module before the thing it takes input from exists.**
   Check the phase table in [`docs/ROADMAP.md`](docs/ROADMAP.md).
2. **The alert object schema is fixed** ([`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)).
   Later phases may only *add* fields — never rename or remove one.
3. **`source` (acoustic) and `label_source` (spatial) are mandatory fields**,
   added at ingestion and preserved by every downstream transform. No PR
   that drops them will be merged.
4. **Positives and negatives in `spatial/simulate.py` are drawn the same
   way**, differing only by the label. Building them from different
   construction logic silently reintroduces circular evaluation — see the
   module's docstring.
5. **De-duplicate acoustic sources before assigning train/calib/test
   splits.** Near-duplicate clips landing on both sides of a split leak the
   test answer.
6. **The calibration holdout is chronological and never trained on.**
7. **Real and simulated data never merge into one undifferentiated table.**
   A downstream consumer must always be able to tell which is which.
8. **Freeze any adversarial-agent environment (Phase 9) before evaluating
   against it.** Tuning the environment because the system scored badly is
   circular evaluation one level up.
9. **Do not hard-code a single cost table.** Cost scenarios
   (`config.yaml: cost.scenarios`) are run as a sensitivity sweep, never
   asserted as one true table.
10. **Counterfactuals must declare which side of the real/simulated line
    they draw from** (`explain/counterfactual.py`) — acoustic-side
    counterfactuals are genuinely meaningful; spatial-side ones are
    illustrative only.

## Before opening a PR

- Run `pytest` and `ruff check .` — both must pass.
- If you touched `fusion/`, `spatial/simulate.py`, or `explain/`, re-read the
  relevant section of [`docs/NOVELTY.md`](docs/NOVELTY.md) and confirm your
  change doesn't quietly cross the real/simulated line.
- State in the PR description which build phase (1–10) your change belongs
  to and what it attaches to.

## Research-choice values

Some values in `config.yaml` are marked `RESEARCH CHOICE` (grid resolution,
abstention band, decay rate λ, cost tables). These are not implementation
details — they are decisions the thesis author must justify in writing.
Don't change them silently in a refactor PR.

## Commit style

Small, single-purpose commits. Reference the phase number and module, e.g.:

```
Phase 4: add conformal calibration to fusion/calibrate.py
```
