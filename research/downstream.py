"""Map citation changes to explicitly dependent Rdim claims."""

import json
import re
from pathlib import Path

DEPENDENCIES = {
    ("arxiv", "2412.19881"): ("Z05", "Z06"),
    ("arxiv", "2506.19907"): ("Z05",),
    ("arxiv", "2105.14346"): ("Z04",),
    ("arxiv", "2602.12266"): ("Z07",),
    ("arxiv", "2611.34924"): ("Z09",),
    ("arxiv", "astro-ph/0310808"): ("Z10",),
}


def triage(records):
    alerts = []
    unmapped = []
    for row in records:
        if row["status"] not in {"review", "unverified"}:
            continue
        identifier = re.sub(r"v\d+$", "", row["id"]) if row["kind"] == "arxiv" else row["id"]
        key = row["kind"], identifier
        claims = DEPENDENCIES.get(key, ())
        issue = {"kind": key[0], "source": key[1], "status": row["status"],
                 "human_review": True, "affected_claims": list(claims),
                 "source_files": row.get("sources", [])}
        (alerts if claims else unmapped).append(issue)
    return {"alerts": alerts, "unmapped_source_events": unmapped}


def run(path):
    return triage(json.loads(Path(path).read_text())["records"])
