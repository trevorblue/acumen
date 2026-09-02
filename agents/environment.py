"""Phase 9 (OPTIONAL) — the simulated Tsavo world that adversary agents act in.

FREEZE THIS BEFORE TESTING. Tweaking the environment because your system
scored badly against an adversary re-introduces circularity one level up
(see Section 4.6, "a NEW circularity trap"). Design once, evaluate after.
"""


class TsavoEnvironment:
    """Map, resources, ranger positions, reward function — fixed at
    construction time and never mutated based on evaluation results.
    """

    def __init__(self, config: dict):
        raise NotImplementedError
