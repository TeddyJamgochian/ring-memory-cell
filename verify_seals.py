#!/usr/bin/env python3
"""verify_seals.py - check files against SHA-256 checksum lists (standard library only).

Usage:
    python3 verify_seals.py [ROOT]

ROOT is the folder that holds SHA256SUMS.txt (default: the folder this script is in).

What it reads, if present in ROOT:
    SHA256SUMS.txt              main checksum list (original pack)
    ADDITIONS-SHA256SUMS.txt    extra list for later additions (pi_tau)
    KIT-SHA256SUMS.txt          extra list for release-kit files added to the
                                top folder (README_MAP.md, verify_seals.py)
    ZENODO-ONLY-SHA256SUMS.txt  list of files kept only in the Zenodo copy
                                (used by the GitHub copy of this kit)

Each list's paths are relative to ROOT. A file listed in more than one of
these lists is checked once.

Checksum line format (same as GNU sha256sum):
    <64 hex chars><space><space or *><relative path>
Paths are relative to ROOT and use forward slashes. File names may contain spaces.

For every listed file it reports one of:
    OK              file exists and its SHA-256 matches
    FAIL            file exists but its SHA-256 differs
    MISSING         file is listed but not present
    ZENODO-ONLY     file is listed, not present here, but is listed in
                    ZENODO-ONLY-SHA256SUMS.txt (expected in the GitHub copy)
It also lists files present under ROOT that no checksum list covers.

Exit code: 0 if there are no FAIL and no MISSING files, 1 otherwise.
This script only reads files. It does not change anything.
"""
import hashlib
import os
import sys

LIST_NAMES = ["SHA256SUMS.txt", "ADDITIONS-SHA256SUMS.txt", "KIT-SHA256SUMS.txt"]
ZENODO_ONLY_NAME = "ZENODO-ONLY-SHA256SUMS.txt"
HEX = set("0123456789abcdefABCDEF")


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_list(path):
    entries = []
    bad_lines = []
    with open(path, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            line = raw.rstrip("\r\n")
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            if len(line) < 67 or line[64] != " " or line[65] not in (" ", "*"):
                bad_lines.append((lineno, line))
                continue
            digest = line[:64].lower()
            if any(c not in HEX for c in digest):
                bad_lines.append((lineno, line))
                continue
            rel = line[66:].replace("\\", "/")
            if rel.startswith("./"):
                rel = rel[2:]
            entries.append((digest, rel, lineno))
    return entries, bad_lines


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.abspath(argv[1]) if len(argv) > 1 else here
    if not os.path.isdir(root):
        print("ERROR: not a folder: %s" % root)
        return 2

    lists = [n for n in LIST_NAMES if os.path.isfile(os.path.join(root, n))]
    if not lists:
        print("ERROR: no SHA256SUMS.txt, ADDITIONS-SHA256SUMS.txt or KIT-SHA256SUMS.txt in %s" % root)
        return 2

    zenodo_only = set()
    zo_path = os.path.join(root, ZENODO_ONLY_NAME)
    if os.path.isfile(zo_path):
        entries, _ = read_list(zo_path)
        zenodo_only = {rel for _, rel, _ in entries}

    counts = {"OK": 0, "FAIL": 0, "MISSING": 0, "ZENODO-ONLY": 0}
    covered = set()
    problems = []
    bad_total = 0

    seen = {}
    for name in lists:
        entries, bad_lines = read_list(os.path.join(root, name))
        bad_total += len(bad_lines)
        print("== %s: %d entries" % (name, len(entries)))
        for lineno, line in bad_lines:
            print("  BAD LINE %d: %s" % (lineno, line[:100]))
        for digest, rel, lineno in entries:
            if rel in seen:
                if seen[rel] != digest:
                    counts["FAIL"] += 1
                    problems.append("FAIL     %s  listed with two different hashes (%s and %s)" % (rel, seen[rel], digest))
                continue
            seen[rel] = digest
            covered.add(rel)
            full = os.path.join(root, *rel.split("/"))
            if not os.path.isfile(full):
                if rel in zenodo_only:
                    counts["ZENODO-ONLY"] += 1
                else:
                    counts["MISSING"] += 1
                    problems.append("MISSING  %s  (listed in %s line %d)" % (rel, name, lineno))
                continue
            actual = sha256_of(full)
            if actual == digest:
                counts["OK"] += 1
            else:
                counts["FAIL"] += 1
                problems.append("FAIL     %s  listed %s  actual %s" % (rel, digest, actual))

    # files present but not covered by any list
    skip = set(lists) | {ZENODO_ONLY_NAME}
    unlisted = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            if rel in skip:
                continue
            if rel not in covered:
                unlisted.append(rel)

    if problems:
        print("== Problems")
        for p in problems:
            print("  " + p)

    print("== Files present but not in any checksum list: %d" % len(unlisted))
    for rel in sorted(unlisted):
        print("  UNLISTED %s" % rel)

    print("== Summary for %s" % root)
    print("  OK: %d" % counts["OK"])
    print("  FAIL: %d" % counts["FAIL"])
    print("  MISSING: %d" % counts["MISSING"])
    if zenodo_only or counts["ZENODO-ONLY"]:
        print("  ZENODO-ONLY (expected absent here): %d" % counts["ZENODO-ONLY"])
    if bad_total:
        print("  BAD LINES in checksum lists: %d" % bad_total)

    return 1 if (counts["FAIL"] or counts["MISSING"] or bad_total) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
