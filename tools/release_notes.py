"""Release notes for a Game Grave build, from the commit subjects since the last published build.

  release_notes.py SUBJECTS.txt NOTES.md            one bullet per change, plain words, newest first
  release_notes.py --stamp TAG BUILT NOTES.md OUT    writes gg_desktop/build_stamp.py with the build's name, time and notes

The Update button shows these before you update, and once after Game Grave reopens on the new build.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

SKIP = re.compile(r"^(merge\b|ci\b|ci:|wip\b|revert \"?ci|bump |chore|screenshots?\b|\[skip)", re.I)
LIMIT = 15


def notes(subjects):
    seen, out = set(), []
    for raw in subjects:
        line = re.sub(r"\s+", " ", str(raw)).strip().strip("-* ").replace("—", ":").replace("–", "-")
        if not line or SKIP.search(line) or line.lower() in seen:
            continue
        seen.add(line.lower())
        out.append("- " + line[:1].upper() + line[1:])
    if not out:
        return "- Fixes and polish."
    extra = len(out) - LIMIT
    return "\n".join(out[:LIMIT] + ([f"- And {extra} smaller changes."] if extra > 0 else []))


def stamp(tag, built, text):
    return ('"""Written by the Windows build. See the copy in the repository for what this is."""\n'
            f"TAG = {tag!r}\nBUILT = {built!r}\nNOTES = {text!r}\n")


def main(argv):
    if argv[:1] == ["--stamp"]:
        tag, built, notes_file, out = argv[1:5]
        if not re.fullmatch(r"preview-run-\d+", tag):
            raise SystemExit("bad tag")
        text = Path(notes_file).read_text(encoding="utf-8").strip() if Path(notes_file).is_file() else ""
        Path(out).write_text(stamp(tag, built, text), encoding="utf-8")
        return 0
    source, out = argv[:2]
    lines = Path(source).read_text(encoding="utf-8-sig").splitlines() if Path(source).is_file() else []
    Path(out).write_text(notes(lines) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
