# README map

Navigation map for the ring / winding-number memory cell file pack. This file lists where things are and how to check them. It does not describe or interpret results.

## Description

Simulation files, sealed prediction letters, outcomes, session logs, and desk-check bundles for a simulated memory cell in a 12×12 fully frustrated superconducting-island array, where a bit is a block of flipped faces held in a local energy minimum. All results are from simulation; nothing has been built or measured in hardware.

## Folder layout

Paths are relative to the top folder of the pack.

| Folder / file | What it holds |
|---|---|
| `README_MAP.md` | This map. |
| `RERUN.md` | How to rerun the library check and a sealed test, the files still missing, and what has been rerun so far. GitHub copy only. |
| `CHANGES.md` | Changes to the GitHub copy since the Zenodo deposit. GitHub copy only. |
| `README.txt` | Wren's short pack stub (collection only). |
| `NOTES.txt` | Wren's collection notes: paths searched, files not found, file names kept. |
| `SOURCES.txt` | Where on Tom's desktop each packed file came from. |
| `SHA256SUMS.txt` | SHA-256 checksums for the 183 files of the original pack (it does not list itself). |
| `ADDITIONS-SHA256SUMS.txt` | SHA-256 checksums for the 5 files in `additions/`. The Zenodo copy's list has the 3 pi_tau files. |
| `KIT-SHA256SUMS.txt` | SHA-256 checksums for the release-kit files in the top folder: `CHANGES.md`, `LICENSE`, `README.md`, `README_MAP.md`, `RERUN.md` and `verify_seals.py`. The Zenodo copy's list has `README_MAP.md` and `verify_seals.py`. |
| `COMBINED-SHA256SUMS.txt` | `SHA256SUMS.txt` + `ADDITIONS-SHA256SUMS.txt` + `KIT-SHA256SUMS.txt`, sorted by path (188 lines). Zenodo copy only. |
| `GITHUB-SHA256SUMS.txt` | SHA-256 checksums for every file in the GitHub copy except itself. GitHub copy only. |
| `ZENODO-ONLY-SHA256SUMS.txt` | The 3 listed files that are not in the GitHub copy (the two October archive zips and the slope array). GitHub copy only. |
| `verify_seals.py` | Checksum checker (Python 3, standard library only). |
| `sealed-letters/` | Prediction letters, one subfolder per test (31 files). |
| `outcomes/` | Outcome files, one subfolder per test (34 files). There is no `outcomes/gap-parity/`. |
| `sessions-scripts/` | Runner scripts (`.py`), session logs (`SESSION*.md`, 24 files), marks files, `SEALED` marker files, nested checksum files, `gap_parity_stdout.log`, `ERRATA_triple_backgrounds.md` (superseded by `additions/ERRATA_triple_backgrounds_v2.md`), `averaged_dial_run.zip`. |
| `additions/` | The pi_tau files, added after the pack was built: `PREDICTION_pi_tau.md` (from the box, `/workspace/ideas/letters/PREDICTION_pi_tau.md`), `OUTCOME_pi_tau.md` and `SESSION_pi_tau.md` (copied by Wren from Tom's desktop, `C:\Users\Georg\wren-local\lab\pi_tau`). Added to the GitHub copy on 2026-12-10 (see `CHANGES.md`): `ERRATA_triple_backgrounds_v2.md`, the final triple_backgrounds erratum, and `PATTERN_SWEEP.py`, which `arrays-and-library/averaged-dial/AD_ANCHORS.py` imports. |
| `arrays-and-library/` | Arrays (`.npz`, `.npy`) and library files. `c10_fourth_ring_slope.npz` (156.6 MB) is in the Zenodo copy only. It is a duplicate of the bytes inside `archives-oct18/archive-2026-10-18b-sealed-2026-10-18.zip` (`archive-2026-10-18b/lab/c10_fourth_ring_slope.npz`); both have SHA-256 `4fb6811b…e0e9`. |
| `archives-oct18/` | Two October archive zips, their manifests, `.ots` / `.ots.bak` / `.sha256` files, and `timestamp-copies/`. The two zip files are in the Zenodo copy only. |
| `desk-checks-unsealed/` | Two unsealed desk-check zips: `desk_check_existing_draws_column.zip` and `desk_speed.zip`. |

Two file names contain a space and " (1)": `sealed-letters/gap-parity/PREDICTION_gap_parity (1).md` and `sealed-letters/write-hold/PREDICTION_write_hold (1).md`.

Where each copy is: the Zenodo record (version 1.0) holds every file of the pack as first released. This GitHub copy holds all but the three files in `ZENODO-ONLY-SHA256SUMS.txt`, and has changed since the deposit; see `CHANGES.md`.

## Sealed-letter method

Each prediction letter was hashed (SHA-256) before its run. The outcome was recorded afterward. Many runner scripts, session logs and outcome files print the letter's hash on a line starting `SEAL`, `Seal` or `EXPECT_LETTER`.

The SHA-256 lists in this pack check that the deposited files are unchanged since they were packed. They do not by themselves show when a letter was hashed.

## How to verify

Python 3, from the top folder of either copy:

```
python3 verify_seals.py
```

It reads `SHA256SUMS.txt` and, if present, `ADDITIONS-SHA256SUMS.txt` and `KIT-SHA256SUMS.txt`. For each listed file it reports OK, FAIL or MISSING, and it lists files that no list covers. In the GitHub copy, files listed in `ZENODO-ONLY-SHA256SUMS.txt` are reported as `ZENODO-ONLY` (expected absent). Exit code 0 means no FAIL and no MISSING.

With GNU coreutils, in the Zenodo copy:

```
sha256sum -c COMBINED-SHA256SUMS.txt
```

In the GitHub copy, `sha256sum -c` on the original `SHA256SUMS.txt` reports the 3 Zenodo-only files as missing. Use the `GITHUB-SHA256SUMS.txt` file instead:

```
sha256sum -c GITHUB-SHA256SUMS.txt
```

## Sealed tests

Result words are copied from INVENTORY.md §2.1, a desk file that is not in this pack. Hashes are the first 8 and last 4 hex characters of the file's SHA-256.

### Tests listed in INVENTORY.md §2.1

| # | Date | Test | Letter file (SHA-256) | Outcome file (SHA-256) | Script (SHA-256) | Result word (INVENTORY.md) |
|---|---|---|---|---|---|---|
| 1 | 2026-10-16 | paired-definition | `sealed-letters/paired-definition/PREDICTION_paired_definition.md` (0757cda9…9ee8) | `outcomes/paired-definition/OUTCOME_paired_definition.md` (dbc71ca5…713a) | none archived | no result word; intended pass/fail not restated — **unverified** |
| 2 | 2026-10-16 | neighbor-rule | `sealed-letters/neighbor-rule/PREDICTION_c10_fourth_ring_neighbor.md` (9578e895…c3fa) | `outcomes/neighbor-rule/OUTCOME_c10_fourth_ring_neighbor.md` (469968c3…e291) | none archived | **held** (for the readout count) |
| 3 | 2026-10-16 | write-one-ring | `sealed-letters/write-one-ring/PREDICTION_c10_fourth_ring_writeone.md` (27bfe718…c304) | `outcomes/write-one-ring/OUTCOME_c10_fourth_ring_writeone.md` (80fd10a6…8ab0) | none archived | no result word; intended pass/fail not restated — **unverified** |
| 4 | 2026-10-16 | sheet-retention | `sealed-letters/sheet-retention/PREDICTION_c10_fourth_ring_retain.md` (a0b518b3…e967) | `outcomes/sheet-retention/OUTCOME_c10_fourth_ring_retain.md` (313a310d…852f) | none archived | **held** |
| 5 | 2026-10-16 | nonzero-neighbor | `sealed-letters/nonzero-neighbor/PREDICTION_c10_fourth_ring_nonzero.md` (a28989ac…3b6d) | `outcomes/nonzero-neighbor/OUTCOME_c10_fourth_ring_nonzero.md` (a81a4577…8e9a) | none archived | **mixed** |
| 6 | 2026-10-18 | slope (sigma-sweep) | `sealed-letters/slope/PREDICTION_c10_fourth_ring_slope.md` (236bdb94…3e63) | `outcomes/slope/OUTCOME_c10_fourth_ring_slope.md` (df5ef145…c1a7) | `sessions-scripts/slope/c10_slope.py` (2375363e…a046) | **mixed** |
| 6b | 2026-10-18 | slope rescore (follow-on to row 6) | `sealed-letters/slope-rescore/PREDICTION_c10_slope_rescore.md` (018b4199…6f6a) | `outcomes/slope-rescore/OUTCOME_c10_slope_rescore.md` (a9742b0e…0fde) | none archived | no result word; INVENTORY.md says the log labels the "fast" and "burst" sentences **not blind** |
| 7 | 2026-11-02 | pi-tilt read | `sealed-letters/pi-tilt-read/PREDICTION_pi_tilt_read.md` (e49a3ace…20a3) | `outcomes/pi-tilt-read/OUTCOME_pi_tilt_read.md` (c64eec83…4b5f) | `sessions-scripts/pi-tilt-read/run_pi_tilt_read.py` (5eba512b…5d03) | **missed** |
| 8 | 2026-11-02 | pi_middle18 | `sealed-letters/pi-middle18/PREDICTION_pi_middle18.md` (cf4a3b06…c3e9) | `outcomes/pi-middle18/OUTCOME_pi_middle18.md` (79ea37c4…56f6) | `sessions-scripts/pi-middle18/run_pi_middle18.py` (c6b671e3…c639) | **missed** |
| 9 | 2026-11-03 | gap_parity | `sealed-letters/gap-parity/PREDICTION_gap_parity (1).md` (19995f7a…36e2) | none (run log: `sessions-scripts/gap-parity/gap_parity_stdout.log`, 0789cb55…1fe2) | `sessions-scripts/gap-parity/run_gap_parity.py` (f2defd49…ff3b) | **missed** |
| 10 | 2026-11-03 | restore_noise | `sealed-letters/restore-noise/PREDICTION_restore_noise.md` (52da5555…a755) | `outcomes/restore-noise/OUTCOME_restore_noise.md` (11a17a02…d348) | `sessions-scripts/restore-noise/run_restore_noise.py` (d63e1d84…cd4d) | **held** |
| 11 | 2026-11-03 | write_hold | `sealed-letters/write-hold/PREDICTION_write_hold (1).md` (c4651460…861e) | `outcomes/write-hold/OUTCOME_write_hold.md` (284234bb…2f56) | `sessions-scripts/write-hold/run_write_hold.py` (221ca704…c8d2) | **held** |
| 12 | 2026-11-04 | lock_cell (final v2) | `sealed-letters/lock-cell/PREDICTION_lock_cell_final_v2.md` (a6e943cf…bc7d) | `outcomes/lock-cell/OUTCOME_lock_cell.md` (9f959ccd…fb55) | `sessions-scripts/lock-cell/run_lock_cell.py` (76f9a934…de04) | **held** |
| 13 | 2026-11-05/06 | tau_cell | `sealed-letters/tau-cell/PREDICTION_tau_cell.md` (8b426270…0494) | `outcomes/tau-cell/OUTCOME_tau_cell.md` (7dea26b4…84d5) | `sessions-scripts/tau-cell/run_tau_cell.py` (3f8e8a81…86f0) | **held** |
| 14 | 2026-11-06 | uniform_array v2 | `sealed-letters/uniform-array-v2/PREDICTION_uniform_array_v2.md` (78664457…4bc9) | `outcomes/uniform-array-v2/OUTCOME_uniform_array_v2.md` (feb2809b…96a3) | `sessions-scripts/uniform-array-v2/run_uniform_array_v2.py` (4a97a7e9…8f53) | **held** |
| 15 | 2026-11-06 | uniform_inertia | `sealed-letters/uniform-inertia/PREDICTION_uniform_inertia.md` (ee391a89…0417) | `outcomes/uniform-inertia/OUTCOME_uniform_inertia.md` (2a475e71…7559) | `sessions-scripts/uniform-inertia/run_uniform_inertia.py` (f11d8c1e…8b53) | **held** |
| 16 | 2026-11-07 | uniform_read | `sealed-letters/uniform-read/PREDICTION_uniform_read.md` (fdbb4968…9732) | `outcomes/uniform-read/OUTCOME_uniform_read.md` (5d0b76bf…cf7b) | `sessions-scripts/uniform-read/run_uniform_read.py` (d1432d9a…d217) | **held** |
| 17 | 2026-11-07 | P3_tau | `sealed-letters/P3-tau/PREDICTION_P3_tau.md` (5b206343…d354) | `outcomes/P3-tau/OUTCOME_P3_tau.md` (5da4e01c…0f18) | `sessions-scripts/P3-tau/run_P3_tau.py` (f8566843…5d5c) | **held** |
| 18 | 2026-11-07 | pi_tau | `additions/PREDICTION_pi_tau.md` (84daa3d5…094175) | `additions/OUTCOME_pi_tau.md` (6676e8b5…009c) | not found (outcome names script 8b0b541d…899c) | **mixed** |
| 19 | 2026-11-15 | pi_balance (draft 3) | `sealed-letters/pi-balance/PREDICTION_pi_balance.md` (0dd780ff…5e08) | `outcomes/pi-balance/OUTCOME_pi_balance.md` (e956fd3c…a372) | `sessions-scripts/pi-balance/run_pi_balance.py` (d386a936…90f8) | **mixed** |
| 20 | 2026-11-16 | pi_forecast | `sealed-letters/pi-forecast/PREDICTION_pi_forecast.md` (6a252d5d…9159) | `outcomes/pi-forecast/OUTCOME_pi_forecast.md` (0a4f2ea4…270b) | `sessions-scripts/pi-forecast/run_pi_forecast.py` (beec39bb…310c) | **mixed** |
| 21 | 2026-11-16 | pi_margin | `sealed-letters/pi-margin/PREDICTION_pi_margin.md` (a8d545cd…8371) | `outcomes/pi-margin/OUTCOME_pi_margin.md` (a57d1428…90a4) | `sessions-scripts/pi-margin/run_pi_margin.py` (83236da3…bf05) | **mixed** |
| 22 | 2026-11-23 | row_erase | `sealed-letters/row-erase/PREDICTION_row_erase.md` (77ebbf97…0d42) | `outcomes/row-erase/OUTCOME_row_erase.md` (f889fe41…85d3) | `sessions-scripts/row-erase/run_row_erase.py` (22947945…b256) | **held** |
| 23 | 2026-11-24 | split_write | `sealed-letters/split-write/PREDICTION_split_write.md` (77aba00c…54bb) | `outcomes/split-write/OUTCOME_split_write.md` (d044afb2…15a8) | `sessions-scripts/split-write/run_split_write.py` (82a7090a…0ba8) | **mixed** |
| 24 | 2026-11-24 | pattern_write | `sealed-letters/pattern-write/PREDICTION_pattern_write.md` (959a3f19…85d3) | `outcomes/pattern-write/OUTCOME_pattern_write.md` (8a53ec01…2ca8) | `sessions-scripts/pattern-write/run_pattern_write.py` (c608ff71…dd7b) | **mixed** |
| 25 | 2026-11-29 | tau_point | `sealed-letters/tau-point/PREDICTION_tau_point.md` (d7784c7d…ee33) | `outcomes/tau-point/OUTCOME_tau_point.md` (6ee353f3…4d74) | `sessions-scripts/tau-point/run_tau_point.py` (ad2321b4…78e8) | **mixed** |
| 26 | 2026-12-01 | erase_spec | `sealed-letters/erase-spec/PREDICTION_erase_spec.md` (973b7fe3…3c21) | `outcomes/erase-spec/OUTCOME_erase_spec.md` (b12e864e…3377) | `sessions-scripts/erase-spec/run_erase_spec.py` (45bad250…3726) | **mixed** |
| 27 | 2026-12-01 | pattern_lines (draft 3) | `sealed-letters/pattern-lines/PREDICTION_pattern_lines.md` (a911323b…991d) | `outcomes/pattern-lines/OUTCOME_pattern_lines.md` (130b8a71…1442) | `sessions-scripts/pattern-lines/run_pattern_lines.py` (cba7cb2d…86d7) | **mixed** |
| 28 | 2026-12-01/02 | triple_backgrounds | `sealed-letters/triple-backgrounds/PREDICTION_triple_backgrounds.md` (3d5538fe…0c25) | `outcomes/triple-backgrounds/OUTCOME_triple_backgrounds.md` (8cc885b4…7d88) | `sessions-scripts/triple-backgrounds/run_triple_backgrounds.py` (b8a45362…c097) | **mixed** |
| 29 | 2026-12-03 | averaged_dial (draft 2) | `sealed-letters/averaged-dial/PREDICTION_averaged_dial_draft2.md` (e148016a…0c62) | `outcomes/averaged-dial/OUTCOME_averaged_dial.md` (c71369f3…5a4b) | `sessions-scripts/averaged-dial/run_averaged_dial.py` (ebef83af…8f63) | **mixed** |

Every file named in this table is in both the GitHub and the Zenodo copies, except the gap_parity outcome (row 9) and the pi_tau runner (row 18), which were not found. Session logs (`SESSION*.md`) are in both copies.

### Other letter/outcome pairs in the pack, not listed in INVENTORY.md §2.1

| Date | Test | Letter file (SHA-256) | Outcome file (SHA-256) | Script (SHA-256) | Result word (INVENTORY.md) |
|---|---|---|---|---|---|
| 2026-10-18 (per letter header) | fault-model | `sealed-letters/fault-model/2026-10-18-fault-model-letter.md` (bd398cd9…81e9) | `outcomes/fault-model/OUTCOME_c10_fault_model.md` (2bfdfbd6…e411) | `sessions-scripts/fault-model/c10_fault_eval.py` (4ca45123…5538), `sessions-scripts/fault-model/c10_fault_train.py` (86708762…fac1) | none recorded. Letter: header says draft; the outcome and evaluation script hash this exact file |
| not recorded in INVENTORY.md §2.1 | restore-cycle | `sealed-letters/restore-cycle/PREDICTION_restore_cycle.md` (efd2d6da…bd07) | `outcomes/restore-cycle/OUTCOME_restore_cycle.md` (387e9569…7919) | `sessions-scripts/restore-cycle/restore_cycle.py` (c6a7b4a3…1d62) | none recorded |

Extra outcome/session variants are in the pack: `OUTCOME_P3_tau_start1.md`, `OUTCOME_averaged_dial_b12set.md`, `OUTCOME_erase_spec_facestop.md`, `OUTCOME_triple_backgrounds_libpath.md`, and the matching `SESSION*` files. INVENTORY.md §2.1 does not record a separate result word for them.

## Known gaps

1. **Six October runners not archived.** No runner script was found for paired-definition, neighbor-rule, write-one-ring, sheet-retention, nonzero-neighbor, or the slope rescore (Wren's NOTES.txt; the Oct 18 archive zips hold no `.py` for them). Label, as agreed by Tom: **"outcome recorded, original runner not archived"**. Later tests that have archived code also cover retention: tau_cell, lock_cell, uniform_array, uniform_inertia and uniform_read.
2. **gap_parity has no outcome file.** The run log `sessions-scripts/gap-parity/gap_parity_stdout.log` and the runner are packed instead.
3. **fault-model and restore-cycle have no session files.**
4. **No sealed one-column package found.** `NOTE_one_column.md` names `one_column_20.py`, which is not on disk. The box has only one-column drafts 1 and 2.
5. **Some sealed letters' headers still say draft or not sealed.** The bytes were not edited. Evidence for which file was sealed, from files in this pack:

   | Letter file | Header wording | Evidence it is the sealed / run file |
   |---|---|---|
   | `sealed-letters/gap-parity/PREDICTION_gap_parity (1).md` (19995f7a…36e2) | "Draft 1 for check. Not sealed. Not hashed." | Line 1 of `gap_parity_stdout.log` and line 4 of `run_gap_parity.py` print 19995f7a… |
   | `sealed-letters/pi-balance/PREDICTION_pi_balance.md` (0dd780ff…5e08) | "Final draft for check. Not sealed." | `SESSION_pi_balance.md` line 1 and `OUTCOME_pi_balance.md` say SEAL 0dd780ff; the runner's `EXPECT_LETTER` is 0dd780ff (draft 3) |
   | `sealed-letters/pi-forecast/PREDICTION_pi_forecast.md` (6a252d5d…9159) | "Draft 1 for check. Not sealed." | `SESSION_pi_forecast.md`, `OUTCOME_pi_forecast.md` and the runner's `EXPECT_LETTER` name 6a252d5d… |
   | `sealed-letters/pi-margin/PREDICTION_pi_margin.md` (a8d545cd…8371) | "Draft 3 for check. Not sealed." | `SESSION_pi_margin.md`, `OUTCOME_pi_margin.md` and the runner's `EXPECT_LETTER` name a8d545cd… |
   | `sealed-letters/pi-middle18/PREDICTION_pi_middle18.md` (cf4a3b06…c3e9) | "Draft 1 for check. Not sealed. Not hashed." | `sessions-scripts/pi-middle18/SEALED` contains cf4a3b06…; `OUTCOME_pi_middle18.md` and the runner's `PRED_HASH` name it |
   | `sealed-letters/pi-tilt-read/PREDICTION_pi_tilt_read.md` (e49a3ace…20a3) | "Draft for check. Not sealed. Not hashed." | `sessions-scripts/pi-tilt-read/SEALED` contains e49a3ace…; `OUTCOME_pi_tilt_read.md` and the runner's `PRED_HASH` name it |
   | `sealed-letters/averaged-dial/PREDICTION_averaged_dial_draft2.md` (e148016a…0c62) | "Draft 2 … Not hashed." | `SESSION_averaged_dial.md`, both averaged_dial outcomes, and the runner's `EXPECT_LETTER` name e148016a… |
   | `sealed-letters/pattern-lines/PREDICTION_pattern_lines.md` (a911323b…991d) | "Draft 3 … It is not sealed" | `SESSION_pattern_lines.md`, `OUTCOME_pattern_lines.md` and the runner's `EXPECT_LETTER` name a911323b… |
   | `sealed-letters/fault-model/2026-10-18-fault-model-letter.md` (bd398cd9…81e9) | "DRAFT letter … Not sealed." | Header says draft; the outcome and evaluation script hash this exact file: `OUTCOME_c10_fault_model.md` line 5 names it (bd398cd9…), and `c10_fault_eval.py` `EXPECT` is bd398cd9…. No `SEALED` marker. |
   | `additions/PREDICTION_pi_tau.md` (84daa3d5…094175) | "Draft 3 for check. Not sealed." | `additions/OUTCOME_pi_tau.md` and `additions/SESSION_pi_tau.md` both print `SEAL 84daa3d5…094175` |

   Early October letters: the five Oct 16 letters' hashes appear in the Oct 18 archive manifest (`archives-oct18/archive-2026-10-18-manifest-2026-10-18.txt`); the slope letter's hash appears in the 18b manifest and in `c10_slope.py` (`EXPECT`); the slope rescore letter's hash appears in `archives-oct18/timestamp-copies/archive-2026-10-18c-manifest-2026-10-18.txt`. The OpenTimestamps files (`.ots`) each contain their manifest's hash. Whether they are anchored in the Bitcoin blockchain was not checked — **unverified**.
6. **pi_tau: letter, outcome and session are all present, in `additions/`.** Sources: `additions/PREDICTION_pi_tau.md` (SHA-256 `84daa3d5905eca9f0c809ba716ae5eca910211c7978abae380ada9ff5d094175`, 14,028 bytes) came from the box, `/workspace/ideas/letters/PREDICTION_pi_tau.md`, and was added with Tom's agreement. `additions/OUTCOME_pi_tau.md` (`6676e8b5…009c`) and `additions/SESSION_pi_tau.md` (`38bc52a2…7da5`) were copied by Wren from Tom's desktop, `C:\Users\Georg\wren-local\lab\pi_tau`. The outcome and session both print `SEAL 84daa3d5…094175`, which is the letter's hash. The letter's own header says "Draft 3 for check. Not sealed." The pi_tau runner (script hash 8b0b541d…899c, named in the outcome and session) was not found on the box.
7. **Box-only supporting files not in the pack** (other desk-check zips, the mirror-write folder, `ERRATA_speed*.md`, and others; INVENTORY.md gap 20). Whether to add them is Tom's decision.
8. **Two files the code needs are not in this pack.** `CRITERIA_plain_ffxy.md` (SHA-256 `8264f158…e828`), which `PLAIN_FFXY_PROBE.py` checks before anything else, so `SHAPE_LIB_CHECK.py` and every runner that launches it stop without it; and `SAME.py`, which `run_lock_cell.py` imports. See `RERUN.md`.

## Credit

The work was done by Tom with AI collaborators (Pip, Elsa, Wren, and others) under his direction. (Draft line; Tom can edit it.)
