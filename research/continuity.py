"""Run a synthetic archive and witness recovery drill with explicit failure domains."""

import hashlib


def checksum(payload):
    return hashlib.sha256(payload.encode()).hexdigest()


def restore(copies, available, expected, decoder_available):
    if decoder_available:
        for domain in available:
            payload = copies[domain]
            if checksum(payload) == expected:
                return domain
    return None


def run():
    expected = checksum("known state v1")
    scenarios = {
        "one_domain_lost": ({"A": "known state v1", "B": "known state v1"}, ["B"], True, "B"),
        "surviving_archive_corrupt": ({"A": "known state v1", "B": "changed state"}, ["B"], True, None),
        "common_decoder_lost": ({"A": "known state v1", "B": "known state v1"}, ["A","B"], False, None),
        "all_domains_lost": ({"A": "known state v1", "B": "known state v1"}, [], True, None),
    }
    cases = {}
    for name, (copies, available, decoder, expected_domain) in scenarios.items():
        domain = restore(copies, available, expected, decoder)
        if domain != expected_domain:
            raise ValueError(f"Unexpected recovery outcome: {name}")
        cases[name] = {"restored": domain is not None, "witness": domain,
                       "simulated_missing_records": 0 if domain else 1,
                       "operational_recovery_time_seconds": None, "operational_energy_joules": None}
    return {"scope": "synthetic state and simulated failure domains", "cases": cases}
