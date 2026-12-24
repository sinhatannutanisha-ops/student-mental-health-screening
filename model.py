"""Use the trained model. Kept separate so that the app needs no training libraries."""
import json
import math
from pathlib import Path

MODEL = json.loads((Path(__file__).parent / "model.json").read_text())


def probability(answers: dict) -> float:
    """Chance that the full eight-question score would reach the cut-off."""
    z = MODEL["bias"] + sum(w * answers[q] for q, w in zip(MODEL["questions"], MODEL["weights"]))
    return 1 / (1 + math.exp(-z))
