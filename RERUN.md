# Rerunning

How to rerun the code in this pack, which files are still missing, and what has been rerun so far.

Reruns happen in copies, in a new folder outside the pack. Nothing here changes a sealed letter, outcome, marks file, session log or runner: their bytes and hashes are the record.

## What you need

- Python 3. The archived runs used Python 3.12.10 on Windows. The checks under "Rerun so far" used Python 3.13.18 on Linux.
- NumPy 2.5.3, the version the archived runs used. Each runner prints its NumPy version.
- SciPy, only for `sessions-scripts/slope/c10_slope.py`. Its version was not recorded.
- One thread per linear-algebra library. Every runner sets this for itself. For the library check on its own, set it yourself: `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1`.

## Where things are

- The shape library is `arrays-and-library/averaged-dial/SHAPE_LIB.py` (SHA-256 `1d412410…de75`). Its check, `SHAPE_LIB_CHECK.py`, and the files the check reads are in the same folder, except `PARKED_2x2.npy`, which is one folder up, in `arrays-and-library/`.
- The runners expect their files in folders on the original desktop, such as `C:\Users\…\wren-local\lab\tau_point`. Most name their folders near the top (for example `TAU = r"C:\..."`), and some also name a file by its full path further down. Search a copy for `C:\Users` to find them all.
- Some runners open other runners' files, to check their hashes or reuse their code: `run_pi_tilt_read.py` and `restore_cycle.py` are opened by several, `run_pattern_write.py` opens `run_split_write.py`, and `run_tau_point.py` opens `run_pattern_write.py`. Copy those too.

## Not in this pack yet

- `CRITERIA_plain_ffxy.md` (SHA-256 `8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828`). `PLAIN_FFXY_PROBE.py` checks it before anything else, and `SHAPE_LIB_CHECK.py` runs part of that probe. So the library check, and every runner that launches it, stops without it.
- `SAME.py`, which `sessions-scripts/lock-cell/run_lock_cell.py` imports.
- The six October runners that were never archived (`README_MAP.md`, Known gaps, item 1).

## The library check

From the top folder of the pack, on Linux or macOS:

```
WORK=../shape-lib-check
mkdir "$WORK"
cp arrays-and-library/averaged-dial/* arrays-and-library/PARKED_2x2.npy "$WORK"/
cp additions/CRITERIA_plain_ffxy.md "$WORK"/      # once it is added to the pack
cd "$WORK"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
python3 SHAPE_LIB_CHECK.py
```

On Windows, copy the same files into a new folder by hand (or use Git Bash or WSL for the commands above), set the four variables, and run `python SHAPE_LIB_CHECK.py` there.

It should end `ALL PASS`. It took 231 s on the original desktop. Compare its output with the archived run: lines 28 to 92 of `stdout_averaged_dial.log`, inside `sessions-scripts/averaged-dial/averaged_dial_run.zip`. Expect the Python version and the wall time to differ. The last number on the `low_mode plain ground` line may differ too, because that eigenvalue is degenerate (see "Rerun so far").

## A sealed test: averaged_dial

averaged_dial (letter `e148016a…0c62`) is the most recent sealed test. Every other file its runner checks is in this pack.

```
WORK=../averaged-dial-rerun
mkdir "$WORK"
cp arrays-and-library/averaged-dial/* arrays-and-library/PARKED_2x2.npy "$WORK"/
cp additions/CRITERIA_plain_ffxy.md "$WORK"/      # once it is added to the pack
cp sealed-letters/averaged-dial/PREDICTION_averaged_dial_draft2.md "$WORK"/
cp sessions-scripts/averaged-dial/MARKS_averaged_dial.md "$WORK"/
cp outcomes/triple-backgrounds/OUTCOME_triple_backgrounds.md "$WORK"/
sed -e 's|^TAU = r".*"$|TAU = HERE|' -e 's|^TRIPLE = r".*"$|TRIPLE = HERE|' \
    sessions-scripts/averaged-dial/run_averaged_dial.py > "$WORK"/run_averaged_dial.py
cd "$WORK"
python3 -c "import sys; sys.path.insert(0, '.'); import run_averaged_dial as r; r.preview()"
python3 run_averaged_dial.py
```

- The copy differs from the archived runner only in lines 33 and 34, which point both folders at the working folder. Made this way, with Unix line endings, it prints `SCRIPT 5141f694e48b0a861099380560c2bb513e355c2649294d66fbcda4e8f10983fb` instead of the archived `ebef83af…8f63`. On Windows, make the same copies by hand and change those two lines to `TAU = HERE` and `TRIPLE = HERE`.
- `preview()` takes under a second and should print `PREVIEW PASS`. It checks the letter and marks hashes, the pair class table (`73a3ef29…3256`), the anchor table, the scorer and the runner's self-tests.
- The full run took 8419.5 s (about 2 hours 20 minutes) on the original desktop. It first checks 12 files by hash and runs the library check, then the test.
- It writes `OUTCOME_averaged_dial.md` and `SESSION_averaged_dial.md` in the working folder, and refuses to start if either exists. Delete both before trying again after a stop.
- Compare them with `outcomes/averaged-dial/OUTCOME_averaged_dial.md` and `sessions-scripts/averaged-dial/SESSION_averaged_dial.md`. Lines with the script hash, the Python version, dates and wall times will differ.

## Other tests

The same pattern works for the other runners: copy the runner and every file it names into a new folder, change only its folder lines in the copy, and leave the archived runner as it is. Runners that launch the library check need `CRITERIA_plain_ffxy.md`.

## Rerun so far

- **2026-12-09, Linux, Python 3.13.18, NumPy 2.5.3.** `SHAPE_LIB_CHECK.py` and its files from this pack, run in a copy with part 1 left out, since part 1 needs `CRITERIA_plain_ffxy.md`. Part 1's random draws were kept, so the later parts drew the same numbers. Parts 2 to 5 printed `ALL PASS` in 202 s. Of their 50 output lines, 48 are identical to the archived run. The other two:
  - a finite-difference error estimate: `3.0e-09` archived, `2.9e-09` here;
  - the weight of the plain ground's lowest Hessian mode on the five centre sites: `0.012` archived, `0.007` here. That eigenvalue, `0.189468691`, is at least four-fold degenerate, so which eigenvector the solver returns is arbitrary. The eigenvalue itself, which the check tests, matches.
- **Same day, same machine.** The averaged_dial steps above, without the criteria file: the runner's 12 file-hash checks passed, `preview()` printed `PREVIEW PASS`, and the full run stopped at the library check on the missing criteria file, as expected.
- No sealed test has been rerun from start to finish yet.

These checks were run by Vera, a reviewer window.
