"""Check inline relative Markdown links and images in tracked repository files."""

import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

INLINE_LINK = re.compile(r"\]\(\s*(?:<([^>\n]+)>|([^\s)]+))")
CODE_FENCE = re.compile(r"^\s{0,3}(\x60{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"(\x60+).*?\1")


def inline_targets(lines):
    fence = None
    for number, line in enumerate(lines, start=1):
        marker = CODE_FENCE.match(line)
        if marker:
            marks, suffix = marker.groups()
            if fence is None:
                fence = marks
            elif marks[0] == fence[0] and len(marks) >= len(fence) and not suffix.strip():
                fence = None
            continue
        if fence:
            continue
        for match in INLINE_LINK.finditer(INLINE_CODE.sub("", line)):
            yield number, match[1] or match[2]


def broken_links(root, paths):
    tracked = {root / path for path in paths}
    tracked_directories = {
        parent for path in tracked for parent in path.parents if parent.is_relative_to(root)
    }
    for document in sorted(path for path in tracked if path.suffix.lower() == ".md"):
        for line, target in inline_targets(document.read_text(encoding="utf-8").splitlines()):
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            raw_path = unquote(url.path)
            origin = root if raw_path.startswith("/") else document.parent
            destination = (origin / raw_path.lstrip("/")).resolve()
            if destination not in tracked and destination not in tracked_directories:
                yield f"{document.relative_to(root)}:{line}: missing repository target {target}"


def main():
    root = Path(__file__).resolve().parents[1]
    output = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    paths = output.decode().rstrip("\0").split("\0")
    errors = list(broken_links(root, paths))
    if errors:
        print("\n".join(errors))
        return 1
    print("Markdown repository-relative file links and image paths passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
