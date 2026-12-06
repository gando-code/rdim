"""Seeded finite invariant checks against Rdim's diagnostic primitives."""

import argparse
import csv
import json
import random
from fractions import Fraction

from frontier.zayin_diag import is_causal_edge, octonion_product, total_variation
from research.claims import SOURCE


def classify_edge(start, end):
    dt, dx = end[0] - start[0], end[1] - start[1]
    return dt >= abs(dx)


def translate_and_boost(point, translation):
    t, x = point
    dt, dx = translation
    # Rational proper, time-orientation-preserving Lorentz boost.
    return Fraction(5 * t - 3 * x, 4) + dt, Fraction(5 * x - 3 * t, 4) + dx


def require(test, fixture, case):
    if not test:
        raise ValueError(f"{fixture}: {case!r}")


def lineage_ids(rows):
    return {row["id"].replace("T06-", "T05-", 1) for row in rows}


def check_lineage():
    with (SOURCE / "register.csv").open(encoding="utf-8", newline="") as stream:
        rows = [row for row in csv.DictReader(stream)
                if row["id"].startswith(("T05-", "T06-"))]
    originals = {row["id"]: row["name"] for row in rows}
    for old, name in originals.items():
        if old.startswith("T06-"):
            require(originals.get(old.replace("T06-", "T05-", 1)) == name, "duplicate lineage", old)
    require(len(rows) == 20 and len(lineage_ids(rows)) == 10, "duplicate lineage", originals)


def run(seed, examples):
    rng = random.Random(seed)
    check_lineage()
    for _ in range(examples):
        first = tuple(rng.randint(-20, 20) for _ in range(2))
        second = tuple(rng.randint(-20, 20) for _ in range(2))
        translation = tuple(rng.randint(-12, 12) for _ in range(2))
        expected = classify_edge(first, second)
        require(is_causal_edge(first, second) == expected, "independent edge oracle", (first, second))
        boosted = [translate_and_boost(p, translation) for p in (first, second)]
        require(is_causal_edge(*boosted) == expected, "frame invariance", (first, second, translation))
        p = Fraction(rng.randrange(101), 100)
        q = Fraction(rng.randrange(101), 100)
        require(total_variation((p, 1-p), (q, 1-q)) == abs(p-q), "observable distance", (p, q))
        require(total_variation((p, 1-p), (p, 1-p)) == 0, "abstention precondition", p)
        a = (rng.choice((-1, 1)), rng.randrange(8))
        b = (rng.choice((-1, 1)), rng.randrange(8))
        require(octonion_product(a, octonion_product(a, b)) ==
                octonion_product(octonion_product(a, a), b), "octonion left alternativity", (a, b))
    return {"seed": seed, "examples_per_property": examples,
            "properties": ["edge oracle", "frame invariance", "observable distance",
                           "abstention precondition", "octonion alternativity", "duplicate lineage"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20261205)
    parser.add_argument("--examples", type=int, default=128)
    args = parser.parse_args()
    try:
        print(json.dumps(run(args.seed, args.examples), indent=2))
    except ValueError as error:
        print(json.dumps({"seed": args.seed, "failure": str(error)}, indent=2))
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()
