"""Phase 2 — fine-tune the acoustic backbones (YAMNet, BirdNET).

input:  acoustic records (train split) from acoustic/ingest.py
output: saved model weights under outputs/models/acoustic/
"""


def train_yamnet(train_records: list[dict], config: dict) -> str:
    """Fine-tune YAMNet (feature extraction -> partial unfreeze -> two-phase
    protocol, per docs/ARCHITECTURE.md transfer-learning strategy).
    Returns the path to the saved model.
    """
    raise NotImplementedError


def train_birdnet(train_records: list[dict], config: dict) -> str:
    """Fine-tune BirdNET as the second acoustic backbone."""
    raise NotImplementedError
