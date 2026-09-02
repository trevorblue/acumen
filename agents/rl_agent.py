"""Phase 9 (OPTIONAL, last) — adaptive adversary agents.

Honest claim only: "robustness under simulated adversaries," never "proof of
real poaching" (Section 4.5). Use MULTIPLE adversary types (rule-based + RL
agent A + RL agent B with a different reward + optional game-theoretic) — if
the system holds across several different invented poachers, the robustness
claim is far stronger (Section 4.6).

Not a day-one task. Only build once the spine (Phases 1-4) and the novelty
components (Phases 6, 8) are solid.
"""


class RLPoacherAgent:
    def __init__(self, environment, reward_fn, config: dict):
        raise NotImplementedError

    def train(self):
        raise NotImplementedError

    def generate_incidents(self, n: int) -> list[dict]:
        """Replaces spatial/simulate.py's rule-based output for this run."""
        raise NotImplementedError
