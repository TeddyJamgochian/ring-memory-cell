# Ring / winding-number memory cell

**Archived on Zenodo: [https://doi.org/10.5281/zenodo.24988725](https://doi.org/10.5281/zenodo.24988725)**

<sub>The full set, including the larger files, is in the Zenodo record (version 1.0, published December 8, 2026). This GitHub copy has changed since; see [`CHANGES.md`](CHANGES.md).</sub>

Simulation files, sealed prediction letters, outcomes, session logs, and desk-check bundles for a simulated memory cell in a 12×12 fully frustrated superconducting-island array, where a bit is a block of flipped faces held in a local energy minimum. All results are from simulation; nothing has been built or measured in hardware.

## Integrity

- SHA-256 hashes for the files are listed in [`SHA256SUMS.txt`](SHA256SUMS.txt).
- Files that are only in the Zenodo record are listed in [`ZENODO-ONLY-SHA256SUMS.txt`](ZENODO-ONLY-SHA256SUMS.txt).
- The October 18, 2026 archives carry OpenTimestamps proofs (`.ots` files in [`archives-oct18/`](archives-oct18/)).
- [`verify_seals.py`](verify_seals.py) checks files against the checksum lists (Python 3, standard library only). From this top folder, run:

  ```
  python3 verify_seals.py
  ```

  It reads `SHA256SUMS.txt` and, if present, `ADDITIONS-SHA256SUMS.txt` and `KIT-SHA256SUMS.txt`. For each listed file it reports OK, FAIL or MISSING. Files listed in `ZENODO-ONLY-SHA256SUMS.txt` that are not here are reported as `ZENODO-ONLY` (expected absent in this GitHub copy). It also lists files that no checksum list covers. Exit code 0 means no FAIL and no MISSING. It only reads files.

- With GNU coreutils, check this GitHub copy with `sha256sum -c GITHUB-SHA256SUMS.txt`. (Plain `sha256sum -c SHA256SUMS.txt` reports the 3 Zenodo-only files as missing here.)

A map of the folders and files is in [`README_MAP.md`](README_MAP.md). Wren's collection notes are in [`NOTES.txt`](NOTES.txt), and [`README.txt`](README.txt) is Wren's original short pack stub.

## Rerunning

[`RERUN.md`](RERUN.md) says how to rerun the library check and a sealed test, which files are still missing, and what has been rerun so far.

## Credit

Credit is blended across Teddy Jamgochian and the human and AI collaborators who wrote, reviewed, and ran the work. Packager: Wren, collection only.

## License

This work is licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [`LICENSE`](LICENSE).
