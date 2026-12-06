"""Commands and synthetic pilots for independent replication and recovery."""

import argparse
import hashlib
import json
import os
import random
import tempfile
from pathlib import Path

from research import challenge, continuity, downstream, federation, timing


def read(path):
    return json.loads(Path(path).read_text())


def write(path, value):
    Path(path).write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def prepare(args):
    output = Path(args.output)
    private = Path(args.private).resolve()
    if private.is_relative_to(output.resolve()) or private.is_relative_to(Path.cwd().resolve()):
        raise ValueError("The private label file belongs outside the public output and checkout.")
    output.mkdir(parents=True, exist_ok=True)
    public, labels = challenge.prepare(int.from_bytes(os.urandom(16), "big"), os.urandom(32).hex())
    with os.fdopen(os.open(private, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "w") as stream:
        json.dump(labels, stream)
    write(output / "challenge.json", public)
    print(challenge.digest(public))


def predict(args):
    result = challenge.predict(read(args.public))
    write(args.output, result)
    print(challenge.digest(result))


def score(args):
    result = challenge.evaluate(read(args.public), read(args.private), read(args.predictions), args.frozen_digest)
    write(args.output, result)


def reproduce_failure():
    seed = 20261205
    rng = random.Random((seed + 41) * 101 + list(timing.SCENARIOS).index("shared_link_pulse"))
    method = "reference_median"
    training = [timing.generate(random.Random(seed ^ (i * 677 + 7)), "nominal") for i in range(200)]
    threshold = max(timing.score(rows, method) for rows in training)
    for index in range(300):
        rows = timing.generate(rng, "shared_link_pulse")
        value = timing.score(rows, method)
        if value is not None and value > threshold:
            return {"seed": seed, "trial": index, "scenario": "shared_link_pulse",
                    "expected_signal": False, "method": method, "threshold": threshold,
                    "observed_score": value, "rows": rows}
    raise ValueError("The historical failure no longer reproduces; review the published case.")


def failure_packet(target):
    target.mkdir(parents=True, exist_ok=True)
    failure = reproduce_failure()
    write(target / "failure.json", failure)
    write(target / "ro-crate-metadata.json", {
        "@context": "https://w3id.org/ro/crate/1.1/context",
        "@graph": [
            {"@id": "ro-crate-metadata.json", "@type": "CreativeWork",
             "about": {"@id": "./"}, "conformsTo": {"@id": "https://w3id.org/ro/crate/1.1"}},
            {"@id": "./", "@type": "Dataset", "name": "Rdim shared-link failure packet",
             "description": "One synthetic nuisance case producing a false alert.",
             "datePublished": "2026-12-06", "license": {"@id": "https://creativecommons.org/licenses/by/4.0/"},
             "hasPart": [{"@id": "failure.json"}, {"@id": "SHA256SUMS"}]},
            {"@id": "failure.json", "@type": "File", "encodingFormat": "application/json"},
            {"@id": "SHA256SUMS", "@type": "File"},
            {"@id": "https://creativecommons.org/licenses/by/4.0/", "@type": "CreativeWork",
             "name": "CC BY 4.0"},
        ],
    })
    files = ("failure.json", "ro-crate-metadata.json")
    (target / "SHA256SUMS").write_text("".join(
        f"{hashlib.sha256((target / name).read_bytes()).hexdigest()}  {name}\n" for name in files
    ))
    return failure


def pilot(args):
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as directory:
        private = Path(directory) / "labels.json"
        public, labels = challenge.prepare(20261206, "synthetic-local-pilot-only".ljust(32, "0"))
        write(private, labels)
        predictions = challenge.predict(public)
        frozen = challenge.digest(predictions)
        result = challenge.evaluate(public, read(private), predictions, frozen)
        write(output / "challenge-result.json", result)
        observations = [(labels["labels"][key], decision) for key, decision in predictions["decisions"].items()]
    midpoint = len(observations) // 2
    envelopes = [federation.site_summary(site, records) for site, records in
                 [("synthetic-a", observations[:midpoint]), ("synthetic-b", observations[midpoint:])]]
    write(output / "federated-result.json", federation.combine(envelopes))
    counterexample = failure_packet(output / "failure-packet")
    if timing.score(counterexample["rows"], counterexample["method"]) != counterexample["observed_score"]:
        raise ValueError("Failure replay changed")
    write(output / "recovery-drill.json", continuity.run())
    if args.citations:
        impact = downstream.run(args.citations)
    else:
        impact = downstream.triage([{"kind": "arxiv", "id": "2412.19881", "status": "review"}])
        impact["scope"] = "synthetic source revision for pipeline exercise"
    write(output / "claim-impact.json", impact)


def local_site(args):
    rows = read(args.input)
    write(args.output, federation.site_summary(args.site, rows))


def combine_sites(args):
    write(args.output, federation.combine([read(path) for path in args.inputs]))


def impact(args):
    write(args.output, downstream.run(args.citations))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    setup = [
        ("prepare", prepare, ("output", "private")),
        ("predict", predict, ("public", "output")),
        ("score", score, ("public", "private", "predictions", "frozen_digest", "output")),
        ("site", local_site, ("site", "input", "output")),
        ("combine", combine_sites, ("output",)),
        ("pilot", pilot, ("output",)),
        ("impact", impact, ("citations", "output")),
    ]
    for name, handler, positional in setup:
        command = commands.add_parser(name)
        command.set_defaults(handler=handler)
        for field in positional:
            command.add_argument(field)
        if name == "combine":
            command.add_argument("inputs", nargs="+")
        if name == "pilot":
            command.add_argument("--citations")
    args = parser.parse_args()
    args.handler(args)


if __name__ == "__main__":
    main()
