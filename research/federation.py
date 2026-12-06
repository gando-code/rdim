"""Build and combine bounded count summaries without publishing site records."""

from research.challenge import digest
from research.timing import SCENARIOS

FIELDS = {"trials", "alerts", "abstentions"}
MIN_STRATUM = 20
PROTOCOL = "rdim-timing-v1"


def site_summary(site, observations):
    counts = {}
    for scenario, decision in observations:
        if scenario not in SCENARIOS or (type(decision) is not bool and decision is not None):
            raise ValueError("Invalid scenario or decision.")
        row = counts.setdefault(scenario, dict.fromkeys(FIELDS, 0))
        row["trials"] += 1
        row["alerts"] += decision is True
        row["abstentions"] += decision is None
    released = {name: row for name, row in counts.items() if row["trials"] >= MIN_STRATUM}
    return {"protocol": PROTOCOL, "site": site, "counts": released}


def combine(summaries):
    sites = set()
    totals = {}
    per_scenario = {}
    for envelope in summaries:
        if set(envelope) != {"protocol", "site", "counts"} or envelope["protocol"] != PROTOCOL:
            raise ValueError("Invalid site envelope or protocol.")
        site = envelope["site"]
        if not isinstance(site, str) or not site or site in sites:
            raise ValueError("Require unique, approved pseudonymous site IDs.")
        sites.add(site)
        for scenario, row in envelope["counts"].items():
            if (scenario not in SCENARIOS or set(row) != FIELDS
                    or any(type(v) is not int or v < 0 for v in row.values())
                    or row["trials"] < MIN_STRATUM or row["alerts"] + row["abstentions"] > row["trials"]):
                raise ValueError("Invalid or suppressed counts in site envelope.")
            dest = totals.setdefault(scenario, dict.fromkeys(FIELDS, 0))
            for key in FIELDS:
                dest[key] += row[key]
            per_scenario[scenario] = per_scenario.get(scenario, 0) + 1
    pooled = {name: row for name, row in totals.items() if per_scenario[name] >= 2}
    return {"protocol": PROTOCOL, "sites": len(sites), "envelope_digest": digest(summaries),
            "pooled": pooled, "sites_per_released_scenario": {s: per_scenario[s] for s in pooled}}
