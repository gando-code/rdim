"""Build a deterministic source and evidence archive for independent replay."""

import argparse
import gzip
import hashlib
import io
import json
import subprocess
import tarfile
from pathlib import Path

from research.claims import ROOT


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def add_bytes(archive, path, payload):
    member = tarfile.TarInfo(path)
    member.size = len(payload)
    member.mode = 0o644
    archive.addfile(member, io.BytesIO(payload))


def build(destination):
    commit = git("rev-parse", "HEAD").decode().strip()
    paths = git("ls-tree", "-rz", "--name-only", commit).decode().rstrip("\0").split("\0")
    with tarfile.open(fileobj=io.BytesIO(git("archive", "--format=tar", commit))) as original:
        content = {p: original.extractfile(p).read() for p in paths}
    content["REPLAY_MANIFEST.json"] = (json.dumps({
        "source_commit": commit,
        "source_repository": "https://github.com/gando-code/rdim",
        "commands": [
            "python3 frontier/source-catalog/check_catalog.py",
            "python3 rdim_benchmark.py | diff -u benchmark_results.json -",
            "python3 frontier/zayin_diag.py | diff -u frontier/zayin_results.json -",
            "python3 -m research.invariants --seed 20261205 --examples 128",
            "python3 -m research.timing --rotating-seed 20261205",
        ],
        "sha256": {path: hashlib.sha256(data).hexdigest() for path, data in content.items()},
        "scope": "synthetic and formal evidence; timing runtimes vary",
    }, indent=2, sort_keys=True) + "\n").encode()
    destination.parent.mkdir(parents=True, exist_ok=True)
    with (
        destination.open("wb") as raw,
        gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as compressed,
        tarfile.open(fileobj=compressed, mode="w", format=tarfile.PAX_FORMAT) as archive,
    ):
        for path, payload in sorted(content.items()):
            add_bytes(archive, path, payload)
    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    destination.with_name(destination.name + ".sha256").write_text(f"{digest}  {destination.name}\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)


if __name__ == "__main__":
    main()
