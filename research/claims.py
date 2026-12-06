"""Enforce evidence, probability, and license scope for checked-in records."""

import csv
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRONTIER = ROOT / "frontier"
SOURCE = FRONTIER / "source-catalog"
FIELDS = {"case", "stage", "source", "falsifier", "recovery_target"}
CODE = {".py", ".yml", ".yaml"}
RESEARCH = {".md", ".jpg", ".csv", ".json"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_evidence(records, identifiers):
    require(len(records) == len(identifiers), "Evidence register coverage differs")
    require({row["case"] for row in records} == identifiers, "Missing or duplicate case")
    for row in records:
        require(set(row) == FIELDS and all(isinstance(v, str) and v.strip() for v in row.values()),
                f"Incomplete evidence record: {row!r}")
        require(row["stage"] in {"formal", "synthetic"}, f"Human evidence review needed: {row['case']}")
        require(row["source"] == f"frontier/SPECIFICATIONS.md#{row['case']}",
                f"Unresolved source for {row['case']}")


def historic_records():
    with (SOURCE / "register.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    chapters = {name: (SOURCE / name).read_text() for name in {row["chapter"] for row in rows}}
    for row in rows:
        identifier = row["id"]
        require(not row["empirical_occurrence_probability"], f"{identifier}: empirical odds inserted")
        require(row["source_pages"].strip(), f"{identifier}: source missing")
        chapter = chapters[row["chapter"]]
        require(identifier in chapter, f"{identifier}: source entry missing")
        if identifier.startswith("T") and identifier[1:3] != "00":
            section = chapter.split(f"## {identifier} ", 1)[1].split("\n## ", 1)[0]
            require("Corrected diagnostic and recovery" in section, f"{identifier}: falsifier missing")
            require(row["pair_id"] in section, f"{identifier}: recovery target missing")
    return len(rows)


def tracked_paths():
    raw = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    return [Path(p) for p in raw.decode().split("\0") if p]


def license_scope(path):
    if path.as_posix() == "LICENSE" or path.parts[0] == "LICENSES":
        return "notice"
    if path.name in {".gitignore", "Makefile", "requirements-dev.txt"} or path.suffix in CODE:
        return "Apache-2.0"
    if path.suffix in RESEARCH or path.name == "CITATION.cff":
        return "CC-BY-4.0"
    raise ValueError(f"{path} requires an explicit license scope")


def main():
    specs = (FRONTIER / "SPECIFICATIONS.md").read_text()
    identifiers = set(re.findall(r"^## (Z\d{2})\b", specs, re.MULTILINE))
    with (FRONTIER / "register.csv").open(encoding="utf-8", newline="") as stream:
        entries = list(csv.DictReader(stream))
    require({row["id"] for row in entries} == identifiers, "Frontier register coverage differs")
    require(all(not row["field_occurrence_probability"] for row in entries), "Frontier odds inserted")
    records = json.loads((ROOT / "research" / "evidence.json").read_text())
    validate_evidence(records, identifiers)
    for notice in ("LICENSE", "LICENSES/CC-BY-4.0.txt", "LICENSES/README.md"):
        require((ROOT / notice).is_file(), f"Missing license notice: {notice}")
    paths = tracked_paths()
    for path in paths:
        license_scope(path)
    print(f"Validated {historic_records()} source entries, {len(records)} frontier evidence records, "
          f"and {len(paths)} tracked file license scopes.")


if __name__ == "__main__":
    main()
