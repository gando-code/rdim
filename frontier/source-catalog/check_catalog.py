"""Verify complete coverage and traceability of the supplied threat catalog."""

from collections import Counter
import csv
from pathlib import Path
import re


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_catalog(directory):
    with (directory / "register.csv").open(encoding="utf-8", newline="") as csv_file:
        rows = list(csv.DictReader(csv_file))
    by_id = {row["id"]: row for row in rows}
    expected_ids = {
        f"{kind}{tier:02}-{entry:02}"
        for kind in ("T", "R")
        for tier in range(14)
        for entry in range(1, 11)
    }
    require(len(rows) == len(by_id) and set(by_id) == expected_ids,
            "Missing, extra, or duplicate catalog IDs")
    chapter_names = {row["chapter"] for row in rows}
    chapters = {name: (directory / name).read_text(encoding="utf-8") for name in chapter_names}
    pairs = 0
    for identifier, row in by_id.items():
        expected_kind = "threat" if identifier.startswith("T") else "recovery"
        require(row["kind"] == expected_kind, f"{identifier} has the wrong kind")
        require(bool(row["name"]) and identifier in chapters[row["chapter"]],
                f"{identifier} has no visible source entry")
        require(not row["empirical_occurrence_probability"],
                f"{identifier} must not carry a narrative value as an empirical probability")
        pages = [int(page) for page in row["source_pages"].split(",")]
        require(all(1 <= page <= 156 for page in pages), f"{identifier} has invalid page references")
        if identifier[1:3] == "00":
            require(not row["pair_id"], f"{identifier} cannot be paired as an original source row")
            continue
        counterpart_prefix = "R" if expected_kind == "threat" else "T"
        counterpart_id = counterpart_prefix + identifier[1:]
        counterpart = by_id[counterpart_id]
        require(row["pair_id"] == counterpart_id and counterpart["pair_id"] == identifier,
                f"{identifier} has an invalid reciprocal pair")
        require(row["chapter"] == counterpart["chapter"] and row["family"] == counterpart["family"]
                and row["source_pages"] == counterpart["source_pages"],
                f"{identifier} is inconsistent with its pair")
        require(re.fullmatch(r"\d+%", row["historical_label"]) is not None,
                f"{identifier} has no historical narrative label")
        if expected_kind == "threat":
            section = chapters[row["chapter"]].split(f"## {identifier} ", 1)[1].split("\n## ", 1)[0]
            required_labels = (
                f"{counterpart_id} source recovery proposal",
                "Source locator", "Source mechanism", "Source diagnostic and recovery",
                f"Corrected diagnostic and recovery ({row['family']})",
            )
            require(all(label in section for label in required_labels),
                    f"{identifier} has missing evidence or correction fields")
            require("Diag:" in section and "Fix:" in section,
                    f"{identifier} lacks both source diagnostic and proposed fix")
            pairs += 1
    for entry in range(1, 11):
        for prefix in ("T", "R"):
            first = by_id[f"{prefix}05-{entry:02}"]
            repeated = by_id[f"{prefix}06-{entry:02}"]
            require(first["name"] == repeated["name"]
                    and first["source_pages"] != repeated["source_pages"],
                    f"The source occurrence {prefix}06-{entry:02} must be preserved")
    counts = Counter(row["kind"] for row in rows)
    return counts, pairs


if __name__ == "__main__":
    counts, paired_rows = check_catalog(Path(__file__).resolve().parent)
    print(f"{counts['threat']} threats, {counts['recovery']} recovery concepts, "
          f"{paired_rows} paired rows, 20 independently listed opening concepts")
