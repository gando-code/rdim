"""Paired synthetic stress tests for Rdim's passive timing benchmark."""

import argparse
import json
import random
import statistics
import time

WIDTH = 28
CHANNELS = 7
WINDOW = 8
SCENARIOS = {
    "nominal": False, "common_drift": False, "shared_link_pulse": False,
    "local_sensor_fault": False, "missing_channels": False,
    "coherent": True, "timing_offsets": True, "coherent_with_missing": True,
}
METHODS = ("mean", "median", "reference_median")


def generate(rng, scenario):
    offsets = [rng.choice((-2, -1, 0, 1, 2)) for _ in range(CHANNELS)]
    drift = rng.gauss(0, 0.75) if scenario != "nominal" else 0
    missing = set(rng.sample(range(CHANNELS), 4)) if "missing" in scenario else set()
    rows = []
    for step in range(WIDTH):
        pulse = float(10 <= step < 18)
        shared = drift * step / WIDTH
        if scenario == "shared_link_pulse":
            shared += 3 * pulse
        witness = shared + rng.gauss(0, 0.25)
        values = []
        for channel in range(CHANNELS):
            noise = rng.gauss(0, 1)
            if channel in missing and 8 <= step < 21:
                continue
            offset = offsets[channel] if scenario == "timing_offsets" else 0
            signal = 3 * (10 <= step - offset < 18) if SCENARIOS[scenario] else 0
            local = 12 * pulse if channel == 0 and scenario == "local_sensor_fault" else 0
            values.append(noise + signal + shared + local)
        rows.append((values, witness))
    return rows


def score(rows, method):
    pooled = []
    for values, witness in rows:
        if len(values) < 4:
            pooled.append(None)
            continue
        if method == "mean":
            pooled.append(statistics.mean(values))
        elif method == "median":
            pooled.append(statistics.median(values))
        else:
            pooled.append(statistics.median(values) - witness)
    if any(value is None for value in pooled[8:21]):
        return None
    valid = []
    for start in range(len(pooled) - WINDOW + 1):
        window = pooled[start:start + WINDOW]
        if None not in window:
            valid.append(statistics.mean(window))
    return max(valid, default=None)


def run(seed, samples):
    calibration = [generate(random.Random(seed ^ (i * 677 + 7)), "nominal")
                   for i in range(200)]
    thresholds = {m: max(score(rows, m) for rows in calibration) for m in METHODS}
    results = {}
    for index, (scenario, present) in enumerate(SCENARIOS.items()):
        rng = random.Random((seed + 41) * 101 + index)
        inputs = [generate(rng, scenario) for _ in range(samples)]
        results[scenario] = {}
        for method in METHODS:
            start = time.perf_counter()
            values = [score(rows, method) for rows in inputs]
            abstained = values.count(None)
            alerts = sum(value is not None and value > thresholds[method] for value in values)
            results[scenario][method] = {
                "trials": samples, "alerts": alerts, "abstained": abstained,
                "false_alerts": 0 if present else alerts,
                "missed_detections_including_abstentions": samples - alerts if present else 0,
                "elapsed_ms": round((time.perf_counter() - start) * 1000, 3),
            }
    return results


def summarise(regression, samples):
    output = {}
    for method in METHODS:
        reasons = []
        for scenario in ("nominal", "common_drift", "shared_link_pulse", "local_sensor_fault"):
            counts = regression[scenario][method]
            if counts["false_alerts"] or counts["abstained"]:
                reasons.append(f"{scenario}: expected zero false alerts and zero abstentions")
        for scenario in ("coherent", "timing_offsets"):
            if regression[scenario][method]["alerts"] / samples < 0.8:
                reasons.append(f"{scenario}: detection fraction below 80%")
        output[method] = {"status": "failed" if reasons else "met", "reasons": reasons}
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rotating-seed", type=int, required=True)
    parser.add_argument("--samples", type=int, default=300, choices=(300, 600))
    args = parser.parse_args()
    fixed = run(20261205, args.samples)
    print(json.dumps({
        "scope": "public synthetic stress test; no physical acceptance or cosmic probability",
        "fixed_seed": 20261205, "rotating_seed": args.rotating_seed,
        "workflow_status": "completed",
        "scientific_screen": summarise(fixed, args.samples),
        "fixed": fixed, "exploratory": run(args.rotating_seed, args.samples),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
