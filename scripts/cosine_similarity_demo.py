"""Local demo for cosine-similarity-based feature matching."""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Dict, List, Tuple

FeatureLibrary = Dict[str, List[List[float]]]


def cosine_similarity(a: List[float], b: List[float]) -> float:
    if len(a) != len(b):
        raise ValueError("feature vectors must have the same length")
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def match_feature(feature: List[float], library: FeatureLibrary, threshold: float = 0.5) -> Tuple[str, float]:
    best_label = "unknown"
    best_score = -1.0
    for label, vectors in library.items():
        for vector in vectors:
            score = cosine_similarity(feature, vector)
            if score > best_score:
                best_label = label
                best_score = score
    if best_score < threshold:
        return "unknown", best_score
    return best_label, best_score


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    library_path = root / "examples" / "feature_library.example.json"
    library = json.loads(library_path.read_text(encoding="utf-8"))

    test_features = [
        [0.11, 0.29, 0.52, 0.10, 0.42, 0.22],
        [0.48, 0.10, 0.18, 0.60, 0.20, 0.38],
        [0.01, 0.02, 0.01, 0.03, 0.02, 0.01],
    ]

    for index, feature in enumerate(test_features, start=1):
        label, score = match_feature(feature, library)
        print(f"case={index} label={label} score={score:.4f}")


if __name__ == "__main__":
    main()
