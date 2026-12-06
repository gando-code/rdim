"""Synthetic Rdim smoke test. Run with Python 3.10+; standard library only."""
import json
import random
import statistics

SEED = 20261205
SAMPLES = 300
TRAINING_WINDOWS = 200
WIDTH = 28
CHANNELS = 7
START, STOP = 10, 18

def generate_window(rng, scenario):
    rows = []
    for t in range(WIDTH):
        pulse = 3.0 if START <= t < STOP else 0.0
        row = [rng.gauss(0, 1) for _ in range(CHANNELS)]
        if scenario == "coherent":
            row = [sample + pulse for sample in row]
        if scenario == "one_sensor":
            row[0] += 4 * pulse
        rows.append(row)
    return rows

def window_score(rows, reducer):
    pooled = [reducer(row) for row in rows]
    return max(statistics.mean(pooled[i:i + 8]) for i in range(WIDTH - 7))

def run():
    rng = random.Random(SEED)
    methods = {"mean": statistics.mean, "median": statistics.median}
    training = [generate_window(rng, "null") for _ in range(TRAINING_WINDOWS)]
    threshold = {name: max(window_score(window, reducer) for window in training)
                 for name, reducer in methods.items()}
    outcomes = {}
    for scenario in ("null", "coherent", "one_sensor"):
        windows = [generate_window(rng, scenario) for _ in range(SAMPLES)]
        outcomes[scenario] = {
            name: sum(window_score(window, reducer) > threshold[name] for window in windows)
            for name, reducer in methods.items()
        }
    return {"seed": SEED, "windows_per_scenario": SAMPLES,
            "training_windows": TRAINING_WINDOWS, "thresholds": threshold,
            "alerts": outcomes,
            "zero_of_300_one_sided_95pct_upper": 1 - 0.05 ** (1 / SAMPLES)}

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
