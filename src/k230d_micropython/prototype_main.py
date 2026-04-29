"""Prototype MicroPython workflow for embedded vision recognition.

This file is a simplified public-facing prototype. Hardware-specific camera and
K230D APIs should be adapted to the actual board SDK and project code.
"""

import math
import time

LED_PIN = 17
BUTTON_PIN = 35
SIMILARITY_THRESHOLD = 0.50


def cosine_similarity(vec_a, vec_b):
    """Return cosine similarity between two feature vectors."""
    if len(vec_a) != len(vec_b):
        raise ValueError("feature vectors must have the same length")
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def extract_feature_placeholder(frame):
    """Placeholder for image feature extraction.

    Replace this function with board-specific vision model output or local
    feature extraction logic.
    """
    return [0.12, 0.30, 0.51, 0.09, 0.44, 0.21]


def match_feature(current_feature, feature_library):
    """Match current feature against a local feature library."""
    best_label = "unknown"
    best_score = -1.0

    for label, vectors in feature_library.items():
        for vector in vectors:
            score = cosine_similarity(current_feature, vector)
            if score > best_score:
                best_score = score
                best_label = label

    if best_score < SIMILARITY_THRESHOLD:
        return "unknown", best_score
    return best_label, best_score


def led_off():
    print("LED OFF")


def led_on():
    print("LED ON")


def led_pattern_1010101010(interval_ms=100):
    """Emit 1010101010 pattern for obstacle type 1."""
    pattern = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]
    for bit in pattern:
        print("LED", "ON" if bit else "OFF")
        time.sleep_ms(interval_ms)


def handle_recognition_result(label):
    """Map recognition result to control behavior."""
    if label == "obstacle_1":
        led_pattern_1010101010()
    elif label == "obstacle_2":
        led_on()
    else:
        led_off()


def main_loop():
    feature_library = {
        "obstacle_1": [[0.10, 0.31, 0.50, 0.08, 0.43, 0.20]],
        "obstacle_2": [[0.45, 0.11, 0.20, 0.62, 0.19, 0.37]],
    }

    while True:
        frame = None  # Replace with camera frame acquisition.
        current_feature = extract_feature_placeholder(frame)
        label, score = match_feature(current_feature, feature_library)
        print("recognition:", label, "score:", round(score, 4))
        handle_recognition_result(label)
        time.sleep_ms(200)


# main_loop()
