"""Which build this is. The Windows build writes the real values here just before packaging (`tools/release_notes.py
--stamp`, workflow step "Stamp the build"); a copy run from source has none, and the Update button then compares with the
Updater's record.
"""
TAG = ""        # for example "preview-run-49031997227", the name of this build's release
BUILT = ""      # when the build ran, ISO 8601 in UTC
NOTES = ""      # what changed since the build before, shown once after updating ("What's new")
