"""Check cited arXiv papers and DOIs using fixed metadata services."""

import argparse
import json
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from research.claims import ROOT, tracked_paths

ARXIV = re.compile(r"https://arxiv\.org/(?:abs|pdf)/((?:[a-z.-]+/)?\d+(?:\.\d+)?)(v\d+)?")
DOI = re.compile(r"https://doi\.org/(10\.\d{4,9}/[A-Za-z0-9._;/()\-]+)")
ATOM = {"a": "http://www.w3.org/2005/Atom"}


def collect():
    references = defaultdict(set)
    for path in (p for p in tracked_paths() if p.suffix == ".md"):
        content = (ROOT / path).read_text(encoding="utf-8")
        for identifier, version in ARXIV.findall(content):
            references[("arxiv", identifier + version)].add(path.as_posix())
        for identifier in DOI.findall(content):
            references[("doi", identifier.rstrip(".,;)").lower())].add(path.as_posix())
    return references


def fetch(url):
    request = urllib.request.Request(
        url, headers={"User-Agent": "Rdim research citation review (github.com/gando-code/rdim)"}
    )
    with urllib.request.urlopen(request, timeout=12) as result:
        return result.read(2_000_000)


def classify_crossref(message):
    updates = []
    for field in ("updated-by", "update-to"):
        for item in message.get(field, []):
            updates.append({"relation": field, "type": item.get("type"), "doi": item.get("DOI")})
    return {"status": "review" if updates else "resolved", "updates": updates,
            "title": (message.get("title") or [""])[0]}


def check_doi(identifier, source_files):
    url = "https://api.crossref.org/works/" + urllib.parse.quote(identifier, safe="")
    try:
        result = classify_crossref(json.loads(fetch(url))["message"])
    except (OSError, ValueError, KeyError) as error:
        result = {"status": "unverified", "detail": str(error)}
    return {"kind": "doi", "id": identifier, "sources": sorted(source_files), **result}


def arxiv_abstract_version(identifier):
    url = "https://arxiv.org/abs/" + urllib.parse.quote(identifier, safe="/")
    page = fetch(url).decode()
    canonical = re.search(r'<meta\s+property="og:url"\s+content="([^"]+)"', page)
    match = ARXIV.fullmatch(canonical[1]) if canonical else None
    if match is None or match[1] != identifier or not match[2]:
        raise ValueError("arXiv abstract has no matching version metadata")
    return match[2], None, "arxiv_abstract"


def check_arxiv(refs):
    if not refs:
        return []
    identifiers = sorted({re.sub(r"v\d+$", "", reference) for reference in refs})
    query = urllib.parse.urlencode({"id_list": ",".join(identifiers), "max_results": len(identifiers)})
    try:
        document = ET.fromstring(fetch("https://export.arxiv.org/api/query?" + query))
        records = {}
        for entry in document.findall("a:entry", ATOM):
            link = entry.findtext("a:id", namespaces=ATOM) or ""
            matched = ARXIV.search(link.replace("http:", "https:"))
            if matched:
                identifier, version = matched.groups()
                records[identifier] = (version or "", entry.findtext("a:updated", namespaces=ATOM), "arxiv_atom")
        error = None
    except (OSError, ET.ParseError) as exc:
        records, error = {}, str(exc)
    fallback_errors = {}
    with ThreadPoolExecutor(max_workers=2) as pool:
        missing = {identifier: pool.submit(arxiv_abstract_version, identifier)
                   for identifier in identifiers if not records.get(identifier, ("",))[0]}
        for identifier, result in missing.items():
            try:
                records[identifier] = result.result()
            except (OSError, ValueError) as exc:
                fallback_errors[identifier] = str(exc)
    output = []
    for reference, source_files in sorted(refs.items()):
        base = re.sub(r"v\d+$", "", reference)
        latest, updated, provider = records.get(base, ("", None, None))
        pinned = reference[len(base):]
        status = "review" if latest and pinned and pinned != latest else "resolved" if latest else "unverified"
        output.append({"kind": "arxiv", "id": reference, "sources": sorted(source_files),
                       "status": status, "latest_version": latest or None, "updated": updated,
                       "provider": provider, "detail": fallback_errors.get(base, error) if not latest else None})
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path, help="Earlier JSON digest for identifying changed metadata")
    args = parser.parse_args()
    references = collect()
    with ThreadPoolExecutor(max_workers=2) as pool:
        doi_checks = [pool.submit(check_doi, identifier, source_files)
                      for (kind, identifier), source_files in references.items() if kind == "doi"]
        records = check_arxiv({identifier: files for (kind, identifier), files in references.items()
                               if kind == "arxiv"})
        records.extend(check.result() for check in doi_checks)
    previous = {(item["kind"], item["id"]): item
                for item in json.loads(args.previous.read_text())["records"]} if args.previous else {}
    for record in records:
        earlier = previous.get((record["kind"], record["id"]))
        if earlier and record["status"] == "resolved" and earlier.get("latest_version") != record.get("latest_version"):
            record["status"] = "review"
    print(json.dumps({"scope": "citation metadata; unavailable responses remain unverified",
                      "records": sorted(records, key=lambda x: (x["kind"], x["id"]))},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
