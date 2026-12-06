"""Prepare a label-free timing challenge and score independently committed labels."""

import hashlib
import json
import random

from research.timing import METHODS, SCENARIOS, generate, score


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def prepare(seed, salt, samples=300):
    if len(salt) < 32:
        raise ValueError("Use a private random salt of at least 32 characters.")
    rng = random.Random(seed)
    calibration = [generate(rng, "nominal") for _ in range(200)]
    thresholds = {name: max(score(rows, name) for rows in calibration) for name in METHODS}
    cases = [(scenario, generate(rng, scenario))
             for scenario in SCENARIOS for _ in range(samples)]
    rng.shuffle(cases)
    features = {str(i): rows for i, (_, rows) in enumerate(cases)}
    labels = {str(i): scenario for i, (scenario, _) in enumerate(cases)}
    private = {"salt": salt, "labels": labels, "feature_digest": digest(features)}
    public = {"features": features, "thresholds": thresholds, "labels_commitment": digest(private),
              "method": "reference_median", "samples_per_scenario": samples}
    return public, private


def predict(public):
    method = public["method"]
    if method != "reference_median":
        raise ValueError("The registered method is reference_median.")
    predictions = {}
    for key, rows in public["features"].items():
        value = score(rows, method)
        predictions[key] = None if value is None else value > public["thresholds"][method]
    return {"challenge_digest": digest(public), "decisions": predictions}


def evaluate(public, private, predictions, frozen_digest):
    if digest(private) != public["labels_commitment"] or digest(public["features"]) != private["feature_digest"]:
        raise ValueError("Labels or features do not match the commitment.")
    decisions = predictions["decisions"]
    labels = private["labels"]
    if (digest(predictions) != frozen_digest or predictions["challenge_digest"] != digest(public)
            or decisions.keys() != labels.keys() or decisions.keys() != public["features"].keys()
            or any(type(value) is not bool and value is not None for value in decisions.values())):
        raise ValueError("Predictions do not match the recorded commitment or challenge.")
    counts = {}
    for scenario, present in SCENARIOS.items():
        values = [decisions[key] for key, label in labels.items() if label == scenario]
        trials = public["samples_per_scenario"]
        if len(values) != trials or trials < 300:
            raise ValueError("Unexpected scenario size. Use at least 300 per stratum.")
        counts[scenario] = {
            "trials": trials, "alerts": values.count(True), "abstentions": values.count(None),
            "false_alerts": values.count(True) if not present else 0,
            "misses_including_abstentions": trials - values.count(True) if present else 0,
        }
    passed = (all(not counts[s]["false_alerts"] and not counts[s]["abstentions"]
                  for s in ("nominal", "common_drift", "shared_link_pulse", "local_sensor_fault"))
              and all(counts[s]["alerts"] / counts[s]["trials"] >= .8
                      for s in ("coherent", "timing_offsets")))
    return {"scope": "synthetic challenge", "scientific_screen": "met" if passed else "failed",
            "counts": counts, "prediction_digest": frozen_digest}
