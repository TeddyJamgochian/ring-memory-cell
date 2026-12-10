# Changes since the Zenodo deposit

The Zenodo record (version 1.0, December 8, 2026, DOI [10.5281/zenodo.24988725](https://doi.org/10.5281/zenodo.24988725)) holds the pack as first released. This GitHub copy has changed since, as listed here. No sealed letter, outcome, marks file, session log or runner changed: every file listed in `SHA256SUMS.txt` that is in this copy is byte-identical to the deposit, and `verify_seals.py` still checks them.

## 2026-12-10

Added:

- `RERUN.md`: how to rerun the library check and a sealed test, the files still missing, and what has been rerun so far.
- `CHANGES.md`: this file.
- `additions/ERRATA_triple_backgrounds_v2.md` (SHA-256 `7e7871a0…4f3a`): the final triple_backgrounds erratum. It says it replaces `67a9a40a…`, the erratum packed as `sessions-scripts/triple-backgrounds/ERRATA_triple_backgrounds.md` (`67a9a40a…9b68`). Both are kept. Its source is the copy sent for review on December 2. `NOTES.txt` ("ERRATA") records that a shorter `ERRATA_triple_backgrounds (1).md` was left out of the pack.
- `additions/PATTERN_SWEEP.py` (SHA-256 `799c32a0…946b`): the helper that `arrays-and-library/averaged-dial/AD_ANCHORS.py` imports. Its hash is the one `AD_ANCHORS.out` prints on line 3. Its source is the pattern_lines draft-3 package.

Changed:

- `README.md`: the Zenodo note (the record is published) and a link to `RERUN.md`.
- `README_MAP.md` (`aad9ea1e…45e7` in the deposit): a description in place of the placeholder; rows for the new files; the superseded erratum; where each copy is, in place of a pointer to `SPLIT.md`, which is not in the pack; a note that `INVENTORY.md` is not in the pack; Known gaps, item 8 (two files the code needs).
- `ADDITIONS-SHA256SUMS.txt`: the two new files in `additions/`.
- `KIT-SHA256SUMS.txt`: the new `README_MAP.md`, and now also `CHANGES.md`, `LICENSE`, `README.md` and `RERUN.md`.
- `GITHUB-SHA256SUMS.txt`: regenerated. It now also covers `LICENSE` and `README.md`, which the first list left out.

Prepared by Vera, a reviewer window, at Tom's request.
