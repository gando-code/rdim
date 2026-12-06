"""Create a review-only pitch packet from an explicitly marked GitHub release."""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlencode

MARKER = re.compile(r"^ *```rdim-result *\n(.*?)^ *``` *$", re.MULTILINE | re.DOTALL)
PARTNERS = {
    "science": ("CERN Open Science Office", "os-office@cern.ch",
                "What accompanying provenance would make this result independently reviewable?"),
    "hsf": ("HEP Software Foundation", "hsf-steering@googlegroups.com",
            "Which working group would be best placed to independently rerun this case?"),
    "gwosc": ("GWOSC", "gwosc@igwn.org",
              "Is there a public control dataset or data-quality case that would challenge this interpretation?"),
    "openlab": ("CERN openlab", "openlab-communications@cern.ch",
                "Could you point me to a team that can critique a two-site evaluation of this result?"),
    "zenodo": ("Zenodo Support", "support@zenodo.org",
               "How would you version the evidence, software and subsequent replication as separately citable objects?"),
    "escience": ("Netherlands eScience Center", "info@esciencecenter.nl",
                 "What protocol would make independent evaluations of this result comparable across sites?"),
}
ROUTES = {
    "negative-result": ("hsf", "gwosc", "science"),
    "independent-replication": ("science", "zenodo", "escience"),
    "new-benchmark": ("hsf", "openlab", "escience"),
}


def parse_result(release):
    body = release.get("body") or ""
    markers = MARKER.findall(body)
    if not markers:
        if re.search(r"^ *```rdim-result\b", body, re.MULTILINE):
            raise ValueError("Incomplete rdim-result block.")
        return None
    if len(markers) != 1:
        raise ValueError("Exactly one rdim-result block is required.")
    data = json.loads(markers[0])
    fields = {"result_id", "kind", "finding", "scope", "evidence_asset"}
    if not isinstance(data, dict) or set(data) != fields:
        raise ValueError("The result fields must match the published template.")
    if any(not isinstance(v, str) or not v.strip() or not v.isprintable() for v in data.values()):
        raise ValueError("Use nonempty, single-line text for every field.")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,63}", data["result_id"]):
        raise ValueError("Use a stable, lowercase result ID.")
    if data["kind"] not in ROUTES or len(data["finding"]) > 600 or len(data["scope"]) > 300:
        raise ValueError("Use a supported kind and a concise finding and scope.")
    assets = {asset["name"] for asset in release.get("assets", []) if asset.get("state") == "uploaded"}
    if data["evidence_asset"] not in assets:
        raise ValueError("The named evidence file must be uploaded to the release.")
    return data


def eligible(release):
    return not release.get("draft") and not release.get("prerelease") and bool(release.get("published_at"))


def prepare(release, releases, repository):
    if not eligible(release):
        return None, "Skipped a draft, prerelease or unpublished release."
    result = parse_result(release)
    if not result:
        return None, "Skipped a release without a meaningful-result marker."
    for previous in releases:
        if not eligible(previous):
            continue
        if (previous["published_at"], previous["id"]) >= (release["published_at"], release["id"]):
            continue
        try:
            old = parse_result(previous)
        except ValueError:
            continue
        if old and old["result_id"] == result["result_id"]:
            return None, f"Already prepared for this result under release {previous['tag_name']}."
    url = f"https://github.com/{repository}/releases/tag/{quote_segment(release['tag_name'])}"
    source = f"https://github.com/{repository}"
    drafts = []
    for partner in ROUTES[result["kind"]]:
        name, address, ask = PARTNERS[partner]
        subject = f"Rdim | {result['kind'].replace('-', ' ').title()} for independent review"
        body = (
            f"Hello {name} team,\n\n"
            f"I’m sharing a published result from Rdim, an open research project. {result['finding']}\n\n"
            f"Scope and limitations: {result['scope']}\n\n"
            f"The release includes {result['evidence_asset']} for review. {ask}\n\n"
            f"Evidence: {url}\nProject: {source}\n"
        )
        drafts.append({"institution": name, "to": address, "subject": subject, "body": body})
    return {"result_id": result["result_id"], "release": url, "drafts": drafts}, "Prepared three pitches for review."


def quote_segment(segment):
    from urllib.parse import quote

    return quote(segment, safe="")


def write_packet(output, packet):
    output.mkdir(parents=True, exist_ok=True)
    (output / "pitches.json").write_text(json.dumps(packet, indent=2, ensure_ascii=False) + "\n")
    entries = ["# Rdim release pitches", "", "Open each draft in Gmail and review before sending.", ""]
    for draft in packet["drafts"]:
        params = {key: draft[key] for key in ("to", "subject", "body")}
        url = "https://mail.google.com/mail/?view=cm&fs=1&" + urlencode(params)
        entries.extend([f"## {draft['institution']}", "", f"[Open in Gmail]({url})", "",
                        f"**Subject** — {draft['subject']}", "", draft["body"]])
    (output / "pitches.md").write_text("\n".join(entries))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("event", type=Path)
    parser.add_argument("releases", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    event = json.loads(args.event.read_text())
    repository = event["repository"]["full_name"]
    if repository.lower() != "gando-code/rdim":
        raise ValueError("This routing configuration is for Rdim.")
    releases = [item for page in json.loads(args.releases.read_text()) for item in page]
    packet, status = prepare(event["release"], releases, repository)
    print(status)
    if packet:
        write_packet(args.output, packet)


if __name__ == "__main__":
    main()
