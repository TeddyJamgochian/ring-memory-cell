# PREDICTION: averaged_dial. Does the end-of-turn-1 dial, averaged over the targets, rank fresh erase lines, and does it add anything over counting neighbours?

**Draft 2 (Dec 3), for Pip's diff check and Tom's blind marks.** Not hashed.
- Draft 1 had Pip's blind review. Every item in it is mapped under "Changes from Draft 1" at the end.
- The two desk files are made, with Tom's go: AD_REF, which is combinatorics only, and AD_ANCHORS, the clean anchors with every junction at 0.960.
- No pair on these backgrounds has been probed at any raised level.
- The run script is not written, and Tom's marks are not collected.

**Credit is blended.**
- **Tom:**
  - the direction: this letter, a fresh blind set, the head-to-head against the plain count, and a run sized for the desktop;
  - the dial and quiet-map idea the dial comes from.
- **Vera:**
  - the averaged-dial lead (averaging the end-of-turn-1 readings over the stuck targets ranks both lines);
  - the diagnosis that J's miss came from taking the largest twist instead of averaging;
  - the observation that a lone column-2 cell moves neither line but has the largest D_x.
- **Elsa:**
  - Drafts 1 and 2;
  - the desk protocol: the test-set choice, the dial definitions and the contamination rule, the checks and the scoring;
  - the desk files AD_REF and AD_ANCHORS.
- **Pip:**
  - audit and provenance;
  - the blind review of Draft 1, which Draft 2 applies.

**What it builds on** (full hashes are in Letter 0).
- **triple_backgrounds:**
  - seal 3d5538fe…0c25 and marks b101fca7…06ce0;
  - outcome 8cc885b4…7d88 (READ), from the script b8a45362…c097, and errata 7e7871a0…4f3a;
  - my reading 3753037f…1424, with the re-score TB_RESCORE.py cb9b0f02…2b3c and TB_RESCORE.out 8de3110a…6d86. Its section 5b reproduces Vera's averaged readings;
  - the breakdown archive, desk_triple_backgrounds_breakdown.zip, 895bd511…214b. It holds the outcome, my reading, TB_RESCORE.py and TB_RESCORE.out, each with the hash above.
    - The corrected breakdown that Draft 1 cited as a99a7788…5050 is not cited here, because no copy with that hash is at hand.
    - Nothing in this letter depends on it. (Pip's option b.)
- **pattern_lines:** seal a911323b…f3ad991d and outcome 130b8a71…1e061442 (READ, Grok's run). Two of its pair lines are repeated here.
- **The dial desk run** (desk_dial.zip, 94bcc3c0…0444). Its reading named a pair line as the test that could tell D_x no.

The script hashes this file before its first relaxation, and that hash is the seal. No probe draws anything. The only draws are in four bootstrap readings, which are never scored and are seeded from their labels (see Letter 3).

## Where this comes from
All of this is on the clean row: point B, τ 0.96, Jv/Jh 0.817, T = 0.

- **triple_backgrounds (READ).** The scored dial missed J. It took the largest D_x over the stuck targets, read at 0.980 at the end of turn 1, and against the 20 overshoot lines it gave Spearman ρ +0.006. Against the one-turn lines it gave +0.035.
- **Post hoc, the column-2 count.** Column 2 holds the targets' slip-side neighbours. Counting its stored cells sorted the 20 overshoot lines into three bands that don't overlap. Against the count, ρ was −0.867 for the overshoot lines and −0.828 for the one-turn lines.
- **Post hoc, the averages (Vera).** The same end-of-turn-1 numbers, averaged over the stuck targets, rank both lines:

  | Reading | Overshoot | One turn | Overshoot, no B10 | One turn, no B10 |
  |---|---|---|---|---|
  | Mean D_x over stuck targets | −0.632 | −0.663 | −0.782 | −0.817 |
  | Mean D_k over stuck targets (k_b at the Return) | −0.683 | −0.752 | −0.630 | −0.710 |
  | Mean slip-last k_b at 2π, all three targets | −0.668 | −0.736 | −0.630 | −0.710 |
  | The scored dial (largest D_x) | +0.006 | +0.035 | −0.092 | −0.058 |

  B10's reading is contaminated: one of its targets erased during turn 1, and the runner flagged the probe SLOPE-CROSSED.
- **Why this is a lead, not a result:**
  - the mean was picked after the bands were seen, from five ways of combining the targets;
  - on those same 20 backgrounds, the plain count ranked the lines better than any average did.

  So the open question is twofold. Does the average rank lines it has never seen? Does it tell you anything the count doesn't?
- **The dial desk run.** On the full grid, D_x ordered the extra twist across three lines with ρ 0.99 over 33 levels. Its reading named "a pair line, a mixed-level line or another background" as what could tell it no.

## The blind set: column 6's pair, on 20 fresh backgrounds
**Ruled out:**
- **triple_backgrounds' 20 classes.** They are the lead's own data.
- **Column 2's and column 10's triples.** They are column 6's moved four sites along x, a shift the earlier runs found exact, so their lines are the same 20.
- **Row 0's triple.** At point B it sits close to the top of τ.
  - Its one-turn line on the full grid was 0.996389 (pattern_lines RT-full).
  - The overshoot raises lines. pattern_lines measured seven row-0 singles both ways, and the overshoot raised each one by between +0.011035 and +0.013437. For example, R1 went from 0.983721 one-turn to 0.995256 overshoot.
  - Its overshoot lines would likely sit above 0.998, where the bisection can't place them.
  - The dial's shared level would have no room between the one-turn lines and the overshoot lines.
- **Singles.** With one target, the mean and the largest value are the same number, so the averaged dial and the old dial can't be told apart.

**Chosen: column 6's pair.**
- **The targets** are (6,0) and (6,8), and the middle line cell (6,4) is empty.
- **Classes.** The pair has 64 backgrounds. Under the one map that keeps the pair in place (y → 8 − y, which swaps the two targets), they fall into 40 classes: 16 of one member and 24 of two.
- **Already measured.** pattern_lines measured five of the 40:
  - one-turn pair lines on none, full, column 2, C2's background and W;
  - on the full background, the overshoot pair line too (OP-full, 0.988719).
- **The 35 unmeasured.**
  - In 12, the background is its own mirror, so the two targets sit in mirror-identical places and their readings are equal. Mean and largest then coincide.
  - In the other 23 they don't.
- **The run takes 20 of those 23:** five corner patterns, each with the four settings of the middle-row cells (2,4) and (10,4).
  - A corner pattern is the stored subset of (2,0), (2,8), (10,0) and (10,8).
  - The sixth asymmetric corner pattern, (2,0) with (10,8), is left out: pattern_lines measured one of its four members (C2's background), so it can't be run complete.
  - The rule picks the set by its shape, so nothing about the lines can enter the choice.
- **Blind.** No pair on these backgrounds has been probed at any raised level.
  - The only desk runs on them are AD_ANCHORS's clean anchors. Each relaxes a background with every junction at 0.960 and turns the line.
  - At that level every target erases, so the anchors say nothing about any line.

## Standing
- This file and MARKS_averaged_dial.md are written, saved and hashed before the script's first relaxation.
- Nothing named here is changed after the seal. Every outcome is reported, including any that makes a statement fail, and any mistake found in this letter after the seal is reported, not fixed.
- No rate, lifetime, error rate or temperature scale is named, and no barrier is named. The letter reports counts and levels.
- Energies are printed to 12 decimals, and no tolerance is tighter than 1e-9.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.
- What any answer means for a built device is Tom's reading. Nothing here is a device result.

## Run conditions
- **Where.** The desktop, in one process, as triple_backgrounds ran.
- **Threads.** Before NumPy is imported, OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS and NUMEXPR_NUM_THREADS are set to 1.
- **Awake.** The machine is held awake for the whole run.
- **The wall-time cap is 3 hours,** counted from the script's start, so Letter 0 counts against it.
  - At 2 hours 50 minutes, Letter 1 stops starting probes, keeping the last 10 minutes for Letters 2 and 3.
  - If that happens, the cap was reached, and the outcome reports how far it got.

## Code
- **The script.** A new script, run_averaged_dial.py, imports numpy, hashlib, math and os (os only to set the thread counts), and SHAPE_LIB as L after checking its full hash. To launch the library check and write the log, it may also import subprocess, time, datetime, sys and traceback, and uses them for nothing else. Nothing else is imported.
- **The script's hash.** run_averaged_dial.py is written after the seal, so this letter can't name its hash. Letter 0 prints it, and the outcome names it, as in triple_backgrounds.
- **Reuse.** Code from the sealed triple_backgrounds script (b8a45362…c097) may be reused wherever the rule here is the same. New code is listed in the header.
- **Relaxations.** Every relaxation is SHAPE_LIB's relax under the stated Setting: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000. dset and labels use A0. A relaxation that reaches the cap raises an exception, caught as CAP-HIT.
- **Stiffness.** k_b uses numpy's eigh on SHAPE_LIB's hess, as in triple_backgrounds.

## Question
On column 6's pair, does the averaged end-of-turn-1 dial rank fresh overshoot and one-turn lines? Does the old dial, the largest D_x, fail again? And does the averaged dial order lines that the column-2 and slip-side counts cannot tell apart?

## Geometry
- **Cells, faces, bonds and starts** are as in triple_backgrounds.
  - Sites and faces are x + 12y. H(x,y) is bond 2(x + 12y), and V(x,y) is that bond + 1.
  - Cell (X,Y) has faces F(X−1,Y), F(X,Y), F(X−1,Y−1) and F(X,Y−1), with X in {2, 6, 10} and Y in {0, 4, 8}.
- **The line turned** is column 6, colline(6, −1): bonds 12, 108 and 204, each by −t. It is turned whole, the empty cell's bond 108 included.
- **The targets** are (6,0) and (6,8), always stored.
  - Their slip-last junctions are H(5,0) and H(5,8): bonds 10 and 202.
  - Their turned junctions are bonds 12 and 204.
- **The empty line cell** is (6,4). It is never stored, and its junctions are never raised.
- **A background** is any subset of the six crossing cells. Its code is six bits in this order, with 1 meaning stored: (2,0), (2,4), (2,8), (10,0), (10,4), (10,8).
- **Symmetry.** The map y → 8 − y on cells, all mod 12, keeps the line and the empty cell in place and swaps the two targets. On codes it swaps the first and third bits, and the fourth and sixth.
  - Classes: 16 codes are their own mirror, and the other 48 pair up into 24 classes.
  - Burnside's count agrees: (64 + 16) / 2 = 40.
  - A two-member class is represented by its larger code.
  - No other map of the cell grid keeps this set-up. A y-shift by 4 moves the targets. An x-reflection about column 6 swaps the turned bonds with the slip-last bonds.

**The 20 representatives.**
- **The counts:**
  - N2 is the column-2 count: stored cells among (2,0), (2,4) and (2,8).
  - Ns is the targets' slip-side count: stored cells among (2,0) and (2,8), the cells beside the targets on their slip-last side.
  - N10 is the column-10 count: stored cells among (10,0), (10,4) and (10,8).
  - Nall is every stored crossing cell, N2 + N10.
- **Corner patterns:**
  - Q1 is (2,0);
  - Q2 is (2,0), (10,0) and (10,8);
  - Q3 is (10,0);
  - Q4 is (2,0), (2,8) and (10,0);
  - Q5 is (2,0) and (10,0).

| Id | Code | Background | Corners | (2,4) | (10,4) | N2 | Ns | Nall |
|---|---|---|---|---|---|---|---|---|
| P01 | 100000 | (2,0) | Q1 | no | no | 1 | 1 | 1 |
| P02 | 100010 | (2,0), (10,4) | Q1 | no | yes | 1 | 1 | 2 |
| P03 | 110000 | (2,0), (2,4) | Q1 | yes | no | 2 | 1 | 2 |
| P04 | 110010 | (2,0), (2,4), (10,4) | Q1 | yes | yes | 2 | 1 | 3 |
| P05 | 100101 | (2,0), (10,0), (10,8) | Q2 | no | no | 1 | 1 | 3 |
| P06 | 100111 | (2,0), column 10 | Q2 | no | yes | 1 | 1 | 4 |
| P07 | 110101 | (2,0), (2,4), (10,0), (10,8) | Q2 | yes | no | 2 | 1 | 4 |
| P08 | 110111 | (2,0), (2,4), column 10 | Q2 | yes | yes | 2 | 1 | 5 |
| P09 | 000100 | (10,0) | Q3 | no | no | 0 | 0 | 1 |
| P10 | 000110 | (10,0), (10,4) | Q3 | no | yes | 0 | 0 | 2 |
| P11 | 010100 | (2,4), (10,0) | Q3 | yes | no | 1 | 0 | 2 |
| P12 | 010110 | (2,4), (10,0), (10,4) | Q3 | yes | yes | 1 | 0 | 3 |
| P13 | 101100 | (2,0), (2,8), (10,0) | Q4 | no | no | 2 | 2 | 3 |
| P14 | 101110 | (2,0), (2,8), (10,0), (10,4) | Q4 | no | yes | 2 | 2 | 4 |
| P15 | 111100 | column 2, (10,0) | Q4 | yes | no | 3 | 2 | 4 |
| P16 | 111110 | column 2, (10,0), (10,4) | Q4 | yes | yes | 3 | 2 | 5 |
| P17 | 100100 | (2,0), (10,0) | Q5 | no | no | 1 | 1 | 2 |
| P18 | 100110 | (2,0), (10,0), (10,4) | Q5 | no | yes | 1 | 1 | 3 |
| P19 | 110100 | (2,0), (2,4), (10,0) | Q5 | yes | no | 2 | 1 | 3 |
| P20 | 110110 | (2,0), (2,4), (10,0), (10,4) | Q5 | yes | yes | 2 | 1 | 4 |

**Strata.** A stratum is a set of backgrounds with the same N2 and the same Ns, so they differ only in their column-10 cells and in which corners are stored. There are six: {P09, P10}, {P11, P12}, {P01, P02, P05, P06, P17, P18}, {P03, P04, P07, P08, P19, P20}, {P13, P14} and {P15, P16}. That gives 34 pairs inside strata.
- **What a stratum does not fix.** N10, and so Nall, still varies inside the two six-member strata, from 0 to 3.
  - Only four pairs share it: P02/P17, P05/P18, P04/P19 and P07/P20.
  - A stratum fixes N2 and Ns, not every count.
- **Other strata, for the readings.** By N2 alone there are 58 pairs, and by Ns alone 78.
- **How many can drop out.** K and L stay scorable while at most three backgrounds fail to qualify. In the worst case, 34, 29, 24 and 20 pairs remain with none to three out, and 16 with four.

These counts are AD_REF's.

**The copies** (mirror y → 8 − y, so (6,0) and (6,8) trade places):

| Id | Copy of | Code | Background |
|---|---|---|---|
| K1 | P05 | 001101 | (2,8), (10,0), (10,8) |
| K2 | P20 | 011011 | (2,4), (2,8), (10,4), (10,8) |

**Not run:**
- the 12 mirror-symmetric unmeasured classes: 000010, 000101, 000111, 010000, 010010, 010101, 010111, 101000, 101101, 101111, 111010 and 111101;
- the three unmeasured classes of the sixth corner pattern: 100001, 110001 and 110011;
- pattern_lines' five: 000000, 111111, 111000, 100011 and 101010.

**The table hash.** Join these lines with "\n" and no newline at the end, and hash the UTF-8 bytes:
- the 20 lines "Pnn CODE", in id order;
- then "P05 8-y 001101" and "P20 8-y 011011".

Its SHA-256 is 73a3ef2990f28abc9a4ad4fb1550874504b7bb4595a39542f09cc9ef43a73256, as AD_REF.out prints it.

## Settings, turns, starts
These are triple_backgrounds' own.
- **Settings.** Every Setting is Setting(name, J, τ):
  - J = 1 on horizontal bonds and 0.817 on vertical bonds;
  - τ = 0.96 on every bond except those a probe sets;
  - w and β at the library's defaults.
- **One turn.** Relax at t = k/10 for k = 1 to 62, then at t = 2π, with A = A0 and bonds 12, 108 and 204 each moved by −t. Each relaxation starts from the previous end. Then the Return at A0.
  - One turn is 64 relaxations: 62 rungs, the rung at 2π and the Return.
  - With the probe's start it is 65.
- **The overshoot.** One turn, then relax at t = 2π + k/10 for k = 1 to 20, then for k = 19 down to 1, then at t = 2π, then the Return: 41 more relaxations, so an overshoot probe is 106 with its start. The drive is not wrapped.
- **Clean starts.** A background's start is G + Σ (shift(X) − shift(G)), summed over its stored cells (the targets and the background's cells) in increasing (x, y) order, then relaxed under the clean Setting. It must rest as the union of its cells' faces, at index 0 with one zero mode.
- **A probe's start** is that clean start relaxed under the probe's Setting. If it does not rest with the background's set, at index 0 with one zero mode, the probe is START-FAILED and is reported with what the start became. It is neither held nor slipped, and its line is not turned.

## Probes, fates and the bisection
- **A pair probe** sets bonds 10 and 202 to the probe's level and relaxes the start under that Setting. Bond 106 stays at 0.960.
  - A one-turn probe (Part C) turns the line once.
  - An overshoot probe (Part A) turns it once and then overshoots it.
  - A dial probe (Part B) turns it once and is read at the end of turn 1.
- **The line and target check, before every probe.** Each probe prints its three drive bonds with their signs, and every bond whose τ is not 0.96, with its value. The file stops in Letter 1 if:
  - the drive bonds are not 12, 108 and 204, each by −t; or
  - the raised bonds are not exactly 10 and 202 at the probe's level, or exactly 10, 106 and 202 for the two triple probes (Part D's B20 line and Letter 0's B12 replay).
- **Fates,** read from the end set:
  - a target is ERASED if none of its faces remain, and NOT ERASED otherwise;
  - a crossing cell is KEPT if its faces are exactly those in the start, and CHANGED otherwise;
  - the empty line cell is EMPTY if none of its faces is present, and WRITTEN otherwise;
  - a NOT ERASED target after an overshoot is WHOLE if all four of its faces are present, and PARTIAL otherwise.
- **A stray face** is a face in the end set that is in neither the start set nor any of the nine cells.
- **The pass rule:**
  - every target erased except any that held;
  - every crossing cell kept;
  - the empty line cell EMPTY;
  - no stray face;
  - the end at index 0 with one zero mode;
  - no cap hit.
- **A probe holds** if any target ends NOT ERASED, and slips otherwise.
- **CAP-HIT.** A probe whose relaxation reaches the cap is CAP-HIT, with its rung, set and E. It is neither held nor slipped, and it counts against A.
- **The bisection** is triple_backgrounds' own:
  1. Probe both ends of the bracket. The lower end must slip and the upper end must hold.
  2. If they don't, widen once to [0.960, 0.998] and probe both ends again.
  3. Halve, keeping the lower end slipping and the upper end holding, until the bracket is 0.0001 wide or less.

  It ends as LINE, NO-FLIP-HIGH, NO-FLIP-LOW, REVERSED, START-FAILED or CAP-HIT, with NON-MONOTONE flags as there. Inside one bisection, a halving that lands on a level already probed reuses it.
- **Brackets:**
  - pair overshoot lines (Part A): [0.984, 0.998];
  - pair one-turn lines (Part C, and Part D's pair repeats): [0.965, 0.990];
  - the triple overshoot repeat (Part D): [0.978, 0.996].
- **What each probe records:**
  - every fate, and whether the end matches the pass rule;
  - crossings by rung, the end E and its buffer hash;
  - for an overshoot probe, the largest single release in the overshoot, with its rung and pass.

## The dial
A **dial probe** sets bonds 10 and 202 to **0.990**, relaxes the start under that Setting, and turns the line once. It does not overshoot.
- **Stiffness.** At the relaxed state of rung 6.2, rung 2π and the Return, compute k_b for bonds 10, 106, 202, 12, 108 and 204:
  - k_b = 1 / Σ (v_i · e_b)² / λ_i, summed over the eigenpairs (λ_i, v_i) of L.hess(ph, A, S) with λ_i > 1e-9;
  - A is that rung's field, S is the probe's own Setting, and e_b is row b of L.Bm.
- **Per target** (bond 10 for (6,0), bond 202 for (6,8)):
  - D_x = k_b(2π) / [(k_b(6.2) − k_b(2π)) / (2π − 6.2)], or +∞ if the fall k_b(6.2) − k_b(2π) is 0 or less;
  - D_k = k_b at the Return;
  - K2π = k_b at rung 2π.
- **Clean or contaminated, fixed before any data:**
  - A dial probe is **CLEAN** if both hold:
    - the set after turn 1's Return equals its start set exactly, so both targets are still whole, every crossing cell is kept, the empty cell is empty and there is no stray face;
    - the relaxation at rung 2π has no crossing label.
  - Otherwise it is **CONTAMINATED.** That covers a target that erased during turn 1 (B10's case), a partial target, a changed cell and a slip inside the 6.2-to-2π slope. A START-FAILED or CAP-HIT dial probe is also CONTAMINATED.
  - **A CONTAMINATED probe has no scored dial.** Its background is left out of every statement that reads a dial, and the outcome lists it with what happened.
  - The rule doesn't average around the damage. Once a target erases, the other target's readings come from a different configuration.
  - **No run stops for contamination.** A CONTAMINATED probe only removes its background from the dial statements. The statements' own minimums (16 backgrounds, 20 pairs) decide what is scorable.
    - With at most 2 CONTAMINATED (statement C), at least 18 backgrounds stay CLEAN.
    - So falling below 16 qualifying also takes non-LINE endings, and those are listed.
- **A tiny fall.** A fall that is positive but below 1e-6 gives a finite D_x that is very large and set by numerical noise. It is kept as computed and reported (Letter 3).
- **The dials, from CLEAN probes only:**
  - **AD1, the averaged dial (primary):** the mean of the two targets' D_x. It is +∞ if either is +∞.
  - **AD2:** the mean of the two targets' D_k.
  - **AD3 (reading):** the mean of the two targets' K2π. On every stuck target so far, k_b at 2π and at the Return have been equal, so AD3 is expected to equal AD2. Any difference is reported.
  - **MAX, the old dial (negative control):** the larger of the two D_x, triple_backgrounds' scored rule.
  - **MIN (reading):** the smaller D_x.
- **The lead's rule, as a reading only.** For every dial probe, CONTAMINATED ones included, the outcome also reports the following, over whichever targets are stuck after turn 1:
  - the mean D_x and the mean D_k;
  - the mean K2π over both targets;
  - the largest D_x.

  These are the definitions behind the post-hoc table above.
- **Why 0.990.** Both targets should be stuck after one turn at every background.
  - **Pair lines.** 0.990 is 0.009414 above the highest pair one-turn line measured: P-none's 0.980586. The five measured pair lines run from 0.971445 to 0.980586.
  - **Single lines.** 0.990 is above every column-6 single line pattern_lines measured: its items C1 to C8, C10 and C11, from 0.974959 to 0.989278.
    - Each probes one target with the rest of the column stored, except C8, which has (6,4) empty.
    - The highest is C5, target (6,0) with (10,0), (2,4) and (2,8) stored. It is 0.000722 below 0.990.
  - **Any versus both.** A pair line is read when any target holds. A CLEAN dial probe needs both targets to hold, which is a higher level.
    - Adding a target has lowered column lines: on the bare background, the measured pair line is 0.980586 and the triple line 0.974961.
    - So each target's own level in a pair should sit at or below its single, and both targets should hold at 0.990.
    - That is an inference from those lines, not a measurement on these backgrounds.
    - For the pairs' own targets, pattern_lines' model put the singles on its five measured backgrounds at 0.97660 to 0.98791. Those are model values.
  - **Two checks back it.** Part C's own probe at 0.990 replays every dial probe (Letter 2). Part E reads the dial again at 0.985.

## Part A: the overshoot pair lines (scored)
For P01 to P20, in table order, bisect the overshoot pair line from [0.984, 0.998].

## Part B: the dial probes (scored through B to G and I to L)
For P01 to P20, then K1 and K2, run one dial probe at 0.990. Report its fates at the end of turn 1, CLEAN or CONTAMINATED, every k_b, and each target's D_x, D_k and K2π. For P01 to P20, also report AD1, AD2, AD3, MAX and MIN.

## Part C: the one-turn pair lines (scored)
For P01 to P20, bisect the one-turn pair line from [0.965, 0.990].
- Each bisection probes its top end, 0.990, afresh. It does not reuse Part B's probe.
- That top-end probe is the same physical probe as the background's dial probe, so Letter 2 compares the two.

## Part D: repeats (scored through B)
- pattern_lines' pair one-turn lines, each bisected from [0.965, 0.990]:
  - P-none (000000), 0.980586;
  - P-full (111111), 0.975820.
- triple_backgrounds' B20 overshoot triple line (all three targets stored, bonds 10, 106 and 202 raised), bisected from [0.978, 0.996]: 0.985699.

## Part E: the dial at 0.985 (a reading, never scored)
- For P01 to P20, run one dial probe at 0.985, exactly as in Part B but at that level.
- Report what Part B reports, CLEAN or CONTAMINATED included.
- Part E is never scored and is not part of A. It shows how the dial's ranking depends on the level.
- It runs last, so the cap takes it first.

## Comparing and ranking
- **Lines.** A LINE ranks by its midpoint. Only LINEs enter a correlation or a within-stratum pair.
- **Ties.** Two dial values are equal if both are +∞, or both are finite and |a − b| ≤ 1e-8 · max(1, |a|, |b|). +∞ ranks above every finite dial.
  - For ranks, a list's values are sorted. Each value that is equal to the one before it joins that value's tie group.
  - Each tie group takes the average of its ranks.
  - Counts are integers, and midpoints are exact grid values, so they tie only when exactly equal.
  - The same test decides equal AD1 in a within-stratum pair (below).
- **Spearman ρ** is Pearson's correlation of the two lists' ranks, with ties given their average rank as above. If either list has no spread, ρ is undefined and the statement reads not scorable.
- **Qualifying backgrounds:**
  - a statement on overshoot lines that reads a dial counts the backgrounds whose dial probe is CLEAN and whose Part A ended as a LINE;
  - for one-turn lines, the same with Part C in place of Part A;
  - **H,** which reads no dial, counts every Part A LINE.

  A correlation statement reads not scorable if fewer than 16 backgrounds qualify.
- **Head-to-head.** The dial's ρ and each count's ρ are computed over the same qualifying backgrounds.
- **The within-stratum share** (K and L) uses every pair of qualifying backgrounds in the same stratum.
  - A pair is concordant if the one with the larger AD1 has the lower line, and discordant if it has the higher line.
  - A pair whose AD1 values are equal under the tie test (two +∞ included), or whose midpoints are equal, counts one half.
  - The share is (concordant + ½ · tied) / pairs. It reads not scorable over fewer than 20 pairs.
  - **The same share with N10 in place of AD1** is a reading: the one with more column-10 cells counts as having the larger value. Inside a stratum, N10 and Nall differ by a constant, so they give the same share.
- **The signs.** A larger D_x means more twist left before the stuck junction lets go, so the target holds at a lower level, and its line is lower. A dial that ranks the lines therefore has ρ below 0. More column-2 cells lowered the triple's lines, so a working count has ρ below 0 too.

## Letter 0: inputs and checks
**Expected hashes** (the library rows are triple_backgrounds' own):
```
SHAPE_LIB.py                        1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                  235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
PLAIN_FFXY_PROBE.py                 f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a
PARKED_2x2.npy                      2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
drawing_card_v2.py                  9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
GROUND_chiralA_H05.npy (ground)     file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                    buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
OUTCOME_triple_backgrounds.md       8cc885b4686ea8f82e2c3fe7555b33b6800f6fbd42efae0d4ebda1ddc0117d88
AD_REF.py                           8f60228307936f63685bde49b5a1c1e0b3f118d7d6c9d0bc82196e64c4e7d963
AD_REF.out                          1803ca639340b18f3b6ed1921af3cb69f043925017d30b6c3492d10f0d5c903d
AD_ANCHORS.py                       f5df924652114e09accb9a31fc78d9117291b0aae17eed04d7da35ab1156c5f7
AD_ANCHORS.out                      3bef281574ab989ce2f9da07e4527c2a5ccca71dd499ddfcfbaf72c276ac4df1
```
Every file is checked against its full hash before anything runs, and the two arrays also against their buffer hashes as loaded. Any miss stops the file.

**Read at run time:**
- SHAPE_LIB.py, imported;
- the two start arrays, loaded;
- the files the library check opens;
- OUTCOME_triple_backgrounds.md, for the replay and scorer checks below.

**Provenance only.** These are not read at run time:
```
PREDICTION_triple_backgrounds.md (seal)   3d5538fe34a23bdc826a630c187e606ad997acaaaeb87f384dde7c777d6c0c25
MARKS_triple_backgrounds.md               b101fca74b83eedf5843264eef26ce4b035f919e8620c635fcf52d0425f06ce0
run_triple_backgrounds.py (its script)    b8a4536272aeb3731efd12557aba2b13d6a8c8b2f3ce1a40349308b7f967c097
ERRATA_triple_backgrounds.md              7e7871a092de02332ebd00eba74fda93af27a556b07073d6c078760eb5504f3a
READING_triple_backgrounds.md (mine)      3753037f9fd61daf17d6de5594d70ba52846388c47b48a2d6b000903f8b31424
TB_RESCORE.py                             cb9b0f02a8269393d4d19802c2e877b92c01c97b0b0391276ed21a0018d72b3c
TB_RESCORE.out                            8de3110a518f85a95126b4d3014065e0c472373a76109fc39579e94b620b6d86
desk_triple_backgrounds_breakdown.zip     895bd511b8692b627402d7570dcb8b78d245d60f9715b685f01bbc127624214b
PREDICTION_pattern_lines.md (seal)        a911323b0c945eb7613f7a514919e7c5ce5bfe021003693a1616db59f3ad991d
OUTCOME_pattern_lines.md                  130b8a71bca8ce2950b71ffd55cc876c87afd84b9695bc2284ff96931e061442
desk_dial.zip                             94bcc3c05584bc76a76a00381dbe12ba44c1834beb395e7b4180604f779e0444
READING_dial.md (inside desk_dial.zip)    c89ad307fb8440d4a755f76c20f1f2361a203b9b2e9b57aa9f0009467a2794d7
DECISION_LOG_ad_anchors.md                f305b6efbfb0be7781e04a26b8c8e94ac3667c3b3fae7e62902299e97899d367
```
- The errata file is the one Pip's archive names ERRATA_triple_backgrounds_exact.md. The hash is the same.
- The triple_backgrounds script's hash is as OUTCOME_triple_backgrounds.md records it. The script itself is not in the archive.
- The breakdown zip holds OUTCOME_triple_backgrounds.md, my reading, TB_RESCORE.py and TB_RESCORE.out, with the hashes above.

**The checks, in order.** Each must pass before any probe of Parts A to E, and any mismatch stops the file.
1. **The library check.** SHAPE_LIB_CHECK.py, run unmodified, ends with ALL PASS.
2. **Settings and g,** as in triple_backgrounds:
   - an isotropic Setting with J = 1 and τ = 0.96 equals setting('tau', 0.96, 'all');
   - its relaxed ground is [] with E −1112.453238188528;
   - g(0.96) is 1.6666666666648284.

   Each holds to 1e-9.
3. **The class table:**
   - 64 backgrounds in 40 classes, 16 of one member and 24 of two;
   - the 20 representatives' codes and the copies' codes, as above;
   - the five classes pattern_lines measured;
   - the six strata, with 34 pairs inside them;
   - the table hash, 73a3ef2990f28abc9a4ad4fb1550874504b7bb4595a39542f09cc9ef43a73256.
4. **The stiffness check.** Under the clean Setting at A0, k_b of bonds 10, 106, 202, 12, 108 and 204 matches triple_backgrounds' values to 1e-9:
   - on the relaxed ground, all six are 1.741657373;
   - on B06's clean triple start: 10 1.501697084, 106 1.466960987, 202 1.470858523, 12 1.466960987, 108 1.501697084, 204 1.470858523.
5. **The dial replay.** Rerun triple_backgrounds' B12 dial probe: background 100011, all three targets stored, bonds 10, 106 and 202 at 0.980, one turn. It must reproduce:
   - every set exactly;
   - the 18 k_b values on the KBREP B12 lines of OUTCOME_triple_backgrounds.md, to 1e-9;
   - the three D_x on its DXREP B12 lines, to 1e-6.

   For reference, at rung 2π: bond 10 0.902053951796, 106 0.386072744130, 202 0.386072744129. D_x: (6,0) 2.580754576971, (6,4) 0.268630494580, (6,8) 0.268630494577.
6. **The scorer check.** No relaxation: this is arithmetic on OUTCOME_triple_backgrounds.md.
   - **The inputs** are its REP, DIALREP, DXREP and KBREP 2π lines, with the column-2 count taken from each code's first three bits.
   - **The values recomputed** are the lead's readings:
     - mean D_x and mean D_k over the stuck targets;
     - mean slip-last k_b at 2π over all three targets;
     - the largest D_x;
     - the column-2 count.
   - **The Spearman values** use average ranks, against the 6-decimal overshoot and one-turn lines: over all 20 backgrounds, and over the 19 without B10.
   - **Rounded to 3 decimals,** they must equal:

   | Reading | Overshoot | One turn | Overshoot, no B10 | One turn, no B10 |
   |---|---|---|---|---|
   | Mean D_x, stuck | −0.632 | −0.663 | −0.782 | −0.817 |
   | Mean D_k, stuck | −0.683 | −0.752 | −0.630 | −0.710 |
   | Mean k_b(2π), all three | −0.668 | −0.736 | −0.630 | −0.710 |
   | Largest D_x | +0.006 | +0.035 | −0.092 | −0.058 |
   | Column-2 count | −0.867 | −0.828 | (not checked) | (not checked) |

7. **The clean anchors.** An anchor is a background with the line's targets and every junction at 0.960. Anchors are run for P01 to P20, K1, K2, P-none, P-full and B20 (triple).
   - Before its check, each anchor prints its drive bonds and every bond whose τ is not 0.96. The file stops if the drive bonds are wrong or that list is not empty.
   - Each start must rest as its set, at index 0 with one zero mode.
   - One turn must pass the pass rule with every target erased.
   - Carried through the overshoot, still clean, the end must keep the one-turn end's set, at index 0 with one zero mode, with no crossing in the overshoot.
   - Start E, one-turn end E and overshoot end E must each match the anchor table to 1e-9.
   - B20's row must also equal triple_backgrounds' anchor: −980.853194417774, −990.608123794710, −990.608123794709.

   **The anchor table** is from AD_ANCHORS.out. No junction is raised in it, so it says nothing about any line. B20 came out within 3.4e-13 of triple_backgrounds' anchor.
   ```
   id      code    start E              one-turn end E       overshoot end E
   P01     100000  -1000.761938761056   -1007.825226825365   -1007.825226825365
   P02     100010  -997.000246652375    -1004.115695277297   -1004.115695277297
   P03     110000  -997.149582776401    -1004.264829775886   -1004.264829775886
   P04     110010  -993.594737836767    -1000.761938761056   -1000.761938761057
   P05     100101  -994.059601595650    -1000.761938761056   -1000.761938761056
   P06     100111  -990.543066842496    -997.297443523835    -997.297443523835
   P07     110101  -990.395025223964    -997.149582776401    -997.149582776401
   P08     110111  -987.085403446366    -993.891709871298    -993.891709871298
   P09     000100  -1000.761938761056   -1007.825226825365   -1007.825226825365
   P10     000110  -997.149582776401    -1004.264829775886   -1004.264829775886
   P11     010100  -997.000246652375    -1004.115695277297   -1004.115695277297
   P12     010110  -993.594737836766    -1000.761938761056   -1000.761938761056
   P13     101100  -994.059601595650    -1000.761938761056   -1000.761938761056
   P14     101110  -990.395025223964    -997.149582776401    -997.149582776401
   P15     111100  -990.543066842496    -997.297443523835    -997.297443523835
   P16     111110  -987.085403446366    -993.891709871298    -993.891709871298
   P17     100100  -997.465555196385    -1004.348591596557   -1004.348591596557
   P18     100110  -993.826798204569    -1000.761938761056   -1000.761938761056
   P19     110100  -993.826798204570    -1000.761938761056   -1000.761938761056
   P20     110110  -990.395025223964    -997.382022010194    -997.382022010194
   K1      001101  -994.059601595650    -1000.761938761056   -1000.761938761056
   K2      011011  -990.395025223964    -997.382022010194    -997.382022010194
   P-none  000000  -1004.264829775886   -1011.508626095871   -1011.508626095871
   P-full  111111  -983.982157595419    -990.608123794709    -990.608123794710
   B20     111111  -980.853194417774    -990.608123794710    -990.608123794709
   ```
   - Every row is the pair (6,0) and (6,8) with (6,4) empty, except B20, which is the triple.
   - Every row passed. The start rested as its set at index 0 with one zero mode.
   - One turn erased every target, kept every crossing cell, left (6,4) empty and left no stray face.
   - The overshoot kept that set with no crossing.
   - Each pair's net labels over the turn were H(5,0) +1, H(6,0) −1, H(5,8) +1 and H(6,8) −1.

**The script's SHA-256** is printed. It is not named in this letter (see Code).

## Letter 1
Run in this order, flushing after each probe:
1. Part B: P01 to P20, then K1 and K2.
2. Part A: P01 to P20.
3. Part D: P-none, P-full, B20.
4. Part C: P01 to P20.
5. Part E: P01 to P20.

If the cap is reached, Part E is lost first, then Part C, then Part D.

**For every probe, report:**
- its drive bonds and raised bonds, from the line and target check;
- the level, held, slipped or START-FAILED, and every fate;
- whether the end matches the pass rule;
- stray faces, index, zero modes and E;
- the crossings by rung and the buffer hash;
- for an overshoot probe, WHOLE or PARTIAL for any target that held, and the largest single release with its rung and pass.

**For every bisection,** report its ending, its NON-MONOTONE flags and which targets held at its lowest held probe.

## Letter 2: code checks
- **Replay.** Rerun P20's Part B probe, and P05's Part A probe at 0.984. Each replay first passes the line and target check.
  - Fates, sets, net labels and crossings must match exactly.
  - P20's k_b must match to 1e-9.
  - Buffer hashes from both runs are printed; a buffer mismatch alone does not fail the replay.
  - A probe that didn't run before the cap is not replayed, and that is reported.
- **Part C's top end.** Each Part C bisection's probe at 0.990 is the same probe as that background's Part B dial probe.
  - Fates, sets, net labels and crossings must match exactly, and E to 1e-9.
  - Buffer hashes are printed for both.
  - Any difference is listed.
  - A bisection that didn't run before the cap is not compared, and that is reported.
- **The anchors' energies.** For every background, three start energies must agree to 1e-9:
  - the start E of the clean start that its Letter 1 probes used;
  - its anchor's start E in Letter 0;
  - the anchor table's start E.
- **Recompute.** Recompute the class table, the copies and the table hash. They must match.

## Letter 3: score and marks
**The file is INCONCLUSIVE** if any of these happened:
- Letter 0 stopped;
- Letter 1 stopped on a line or target check;
- Letter 2 does not match;
- the cap was reached before Part A finished.

Otherwise it is READ.
- If the cap cut Part C or Part D, the statements that need them read not scorable.
- If the cap cut Part E, that is reported. Part E is never scored.

**Reported:**
- **Per background:**
  - code, N2, Ns, N10 and Nall;
  - Part A's and Part C's endings and midpoints;
  - the dial probe's fates, CLEAN or CONTAMINATED, every k_b, and each target's D_x, D_k and K2π;
  - AD1, AD2, AD3, MAX and MIN.
- **Per copy:** its readings beside its representative's, targets swapped, with the differences.
- **The sorted lines:** the 20 overshoot lines and the 20 one-turn lines, each sorted with N2 and Ns beside them, and the range of each N2 group and each Ns group.
- **Every Spearman ρ that the statements use,** with the number of backgrounds behind it.
- **The excluded backgrounds:**
  - every background left out of a dial statement, CONTAMINATED or with a non-LINE ending, with the reason;
  - the range of each line with them and without them.

  Contamination is likeliest on the backgrounds with the highest lines, so leaving them out can narrow the range.
- **Readings:**
  - AD3 and MIN against both lines;
  - N10 and Nall against both lines;
  - ρ(AD1, MAX) and ρ(AD1, MIN) over the CLEAN backgrounds. D and G can only both hold if AD1 and MAX rank the backgrounds differently.
  - every D_x whose fall is positive but below 1e-6, with its fall;
  - the lead's rule over all 20 dial probes, CONTAMINATED ones included: mean D_x and mean D_k over the stuck targets, mean K2π over both, and the largest D_x, against both lines;
  - Part E at 0.985: each probe's CLEAN or CONTAMINATED, AD1, AD2, MAX and MIN, and ρ of each against both lines.
- **The within-stratum shares,** pair by pair.
  - The same shares with strata by N2 alone and by Ns alone (readings).
  - The share with N10 in place of AD1 (a reading), in the (N2, Ns) strata, for both lines.
- **Part C against Part B:** Letter 2's comparison of each 0.990 probe, with any difference.
- **Four bootstrap readings, never scored.** Each one:
  - resamples the qualifying backgrounds 10,000 times with replacement;
  - draws the indices with numpy.random.default_rng(numpy.random.SeedSequence([0xAD1A, s])).integers(0, n, size=(10000, n)), where:
    - s is the first 8 bytes of the SHA-256 of the label's UTF-8 bytes, read as an unsigned 64-bit little-endian integer;
    - n is the number of qualifying backgrounds;
    - index i is the i-th qualifying background in P-id order;
  - computes ρ(AD1, line) − ρ(count, line) in each resample, skipping any resample where either ρ is undefined and counting those;
  - reports the mean, and the 2.5th and 97.5th percentiles (NumPy's default linear method).

  The labels are exactly:
  - `averaged_dial overshoot AD1 minus N2`
  - `averaged_dial overshoot AD1 minus Ns`
  - `averaged_dial one-turn AD1 minus N2`
  - `averaged_dial one-turn AD1 minus Ns`
- **The repeats** beside their known values.
- **The flags:**
  - every NON-MONOTONE flag, START-FAILED probe, CAP-HIT, PARTIAL target, WRITTEN empty cell and stray face;
  - every probe whose end did not match the pass rule for a reason other than its targets.
- **The largest single release** in any overshoot, with its rung, pass and probe.

**Statements** (no weight; each marked statement is scored hit or miss).
- Tom's marks are in MARKS_averaged_dial.md.
- A statement marked true is a hit if it holds, and one marked false is a hit if it does not.
- A statement that is not scorable is reported as such, and one left unmarked is reported unmarked.
- The statements share their lines, and AD1 enters six of them (D, E, I, J, K and L), so they are not twelve independent tests. The outcome reports them as one list, to be read together.

- **A. A clean run.** Every probe in Parts A, C and D, and every CLEAN dial probe in Part B:
  - starts from a start that rests with its background's set;
  - changes no crossing cell, leaves the empty line cell EMPTY and leaves no stray face;
  - ends at index 0 with one zero mode and no cap hit;
  - after an overshoot, leaves no target PARTIAL.
- **B. Reproduction and symmetry:**
  - P-none's and P-full's one-turn lines are within 0.0003 of 0.980586 and 0.975820;
  - B20's overshoot line is within 0.0003 of 0.985699;
  - each copy's dial probe matches its representative's with the targets swapped: the same cleanliness, k_b within 1e-8 and D_x within 1e-5.
- **C. The dial level works.** At most 2 of the 20 dial probes (P01 to P20) are CONTAMINATED.
- **D. The averaged dial ranks the overshoot lines:** ρ(AD1, overshoot line) ≤ −0.5.
- **E. The averaged dial ranks the one-turn lines:** ρ(AD1, one-turn line) ≤ −0.5.
- **F. The averaged stiffness ranks both:** ρ(AD2, overshoot line) ≤ −0.5 and ρ(AD2, one-turn line) ≤ −0.5.
- **G. The old dial fails again:** −0.3 < ρ(MAX, overshoot line) < 0.3, and −0.3 < ρ(MAX, one-turn line) < 0.3.
- **H. The column-2 count carries over to pairs:** ρ(N2, overshoot line) ≤ −0.5.
- **I. On the overshoot lines, the averaged dial ranks them, and at least as well as either count:** ρ(AD1) ≤ −0.5, ρ(AD1) ≤ ρ(N2) and ρ(AD1) ≤ ρ(Ns), over the same backgrounds.
- **J. On the one-turn lines, the same:** ρ(AD1) ≤ −0.5, ρ(AD1) ≤ ρ(N2) and ρ(AD1) ≤ ρ(Ns), over the same backgrounds.
- **K. The averaged dial orders overshoot lines that N2 and Ns can't tell apart:** the within-stratum share is 0.70 or more.
- **L. The same for the one-turn lines:** the within-stratum share is 0.70 or more.

**How each is read, fixed before the seal:**
- **A** covers every probe in Parts A, C and D, and Part B's CLEAN dial probes. Any exception, CAP-HIT included, makes A not hold, and every exception is listed.
  - Part B's CONTAMINATED probes are counted under C instead, and listed there.
  - Part E's probes are readings and are not in A.
- **B** holds if all three repeats end as LINEs within 0.0003 of their values and both copies match.
  - A repeat ending REVERSED or START-FAILED makes B not scorable.
  - Any other non-LINE ending, or a copy mismatch, makes B not hold.
- **C** counts CONTAMINATED dial probes among P01 to P20. It holds at 2 or fewer.
- **D, E and F** each hold if every ρ they name is at or below −0.5 over the qualifying backgrounds. An undefined ρ, or fewer than 16 qualifying, makes the statement not scorable.
- **G** holds if both of its ρ lie strictly between −0.3 and +0.3. It is read over the same backgrounds as D and E, and follows the same not-scorable rules.
- **H** is computed over the backgrounds whose Part A ended as a LINE, at least 16 of them.
- **I and J** hold if all three conditions hold, each ρ computed over that statement's qualifying backgrounds. So I needs D's condition, and J needs E's. Not scorable as for D.
- **K and L,** over the within-stratum pairs:
  - they hold if the share is 0.70 or more over at least 20 pairs;
  - they do not hold if the share is below 0.70 over at least 20 pairs;
  - they are not scorable over fewer than 20 pairs.

## What each answer means (named before the run)
- **A and B holding.** The run is clean, reproduces three known lines, and the pair's mirror holds to the readings' precision, so each representative stands for its class.
- **C holding.** One shared level, 0.990, gives clean dial readings on these backgrounds. The contamination rule then costs at most two backgrounds.
- **D and E holding.** One one-turn probe per background, read at the end of turn 1 and averaged over the targets, ranks fresh lines it was not tuned on. The post-hoc lead survives a blind test.
- **D or E not holding.** The lead does not carry to pairs. On the triple, it may only have been following the bands it was picked after.
- **F holding.** The raw stiffness, averaged, ranks the lines too, without the slope reading that D_x needs.
- **G holding.** The old dial's failure was not a quirk of the triple: taking the largest twist is the wrong way to combine targets.
- **G not holding.** For pairs, the largest twist ranks the lines too. The triple's miss was then specific to its three-target geometry.
- **H holding.** Counting column 2 still ranks lines when the line has an empty cell. H not holding would mean the count's form depends on the target pattern, which is the gap a geometry-free dial could fill.
- **I and J holding.** On these backgrounds, the averaged dial ranks the lines (ρ at or below −0.5), and at least as well as either count does.
- **K and L holding.** The averaged dial orders lines inside a stratum, where N2 and Ns are equal. It carries information those counts don't have: from column-10 cells and from which corners are stored.
  - The column-10 count varies inside the two large strata too.
  - The N10 share (a reading) shows whether the dial does better than simply counting column 10.
- **K and L not holding, with D and E holding.** The dial mostly re-counts neighbours. On this geometry a count is as good and costs no probe.
- **For a fab.** A dial that screens backgrounds cheaply would tell a design where to spend full bisections. Whether that matters for a built device is Tom's reading. Nothing here is a device result.

## Not this file
- **Column 6's pair only, on 20 backgrounds.** Not run:
  - the 12 mirror-symmetric classes;
  - the sixth corner pattern;
  - row 0's triple;
  - singles;
  - other columns.
- **Erase only.** No writes, and no quiet map.
- **One scored dial level (0.990),** with 0.985 read but never scored, and one overshoot length (2.0 rad), with a quasi-static drive.
- **No draws and no spread,** except the junctions a probe sets. No J spread, no noise, no inertia, T = 0.
- **One point and one grid:** (0.817, 0.96), the 3×3 cell grid on the 12×12 torus.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Flagged for the read-through
- **F1. Codes** read (2,0), (2,4), (2,8), (10,0), (10,4), (10,8), left to right, with 1 meaning stored. The targets and the empty cell are not part of the code.
- **F2. The mirror** y → 8 − y acts on cells mod 12 and swaps the targets. It is −y followed by +8, two maps whose copies matched exactly in triple_backgrounds.
- **F3. Raised bonds.** Pair probes raise only the targets' slip-last junctions, 10 and 202, as pattern_lines' pairs did. The empty cell's bond 106 stays at 0.960.
- **F4. The empty cell.** Turning the line turns bond 108 on the empty cell too. Writing it fails the pass rule, which is why EMPTY is a fate.
- **F5. Contamination** is read from the whole set after turn 1's Return, not from the targets alone, plus the rung-2π crossing flag. A crossing before rung 6.2 that leaves a target erased is caught by the set.
- **F6. Contaminated probes** are left out of the scored dials, never repaired. The lead's own rule (stuck targets only) is reported beside them as a reading.
- **F7. The level.** 0.990 is chosen from lines already measured: pattern_lines' pair and single lines. No pair on these backgrounds has been probed at any raised level. AD_ANCHORS ran them only with every junction at 0.960.
- **F8. One primary dial.** AD1 is scored in D, E, I, J, K and L. AD2 is scored once, in F. AD3 and MIN are readings. That keeps the number of scored dial comparisons small.
- **F9. Two counts.** The head-to-head is against both N2 (the lead's count) and Ns (the targets' own slip-side neighbours). The dial must match or beat each, so it can't win against a weak count chosen afterwards.
- **F10. Strata** fix both counts at once. Inside a stratum, only column-10 cells and the corner layout differ. N10 is not fixed, so its own within-stratum share is reported as a reading.
- **F11. No statement uses a bootstrap or any draw.** The bootstraps are readings, with their labels and seeding written here, so two scorers get the same intervals.
- **F12. Pace.** About 42,000 relaxations:
  - Part A: 20 bisections at about 10 probes, at 106 relaxations each;
  - Part B: 22 probes at 65;
  - Part C: 20 bisections at about 10 probes, at 65 each;
  - Part D: two one-turn bisections and one overshoot bisection;
  - Part E: 20 probes at 65;
  - 25 anchors at 106 each, the replays and the library check.

  **Time.** At triple_backgrounds' pace (9,047.705 s for 45,653 relaxations, about 0.198 s each), that is about 2.3 hours with the library check. Part E is about 4 minutes of it. The cap is 3 hours. Widenings and slow probes near a flip add some time.
  - Some low-line backgrounds may need Part A's widening.
  - The lowest pair one-turn line measured (0.971445) plus the full-grid pair's overshoot rise (+0.012899, from 0.975820 to OP-full's 0.988719) is 0.984344. That is right at the bracket's lower end.
- **F13. Order.** B, A, D, C, then E.
  - The dial probes run first because they are cheap and every scored statement after B reads them.
  - Part D (about 8 minutes) runs before Part C (about 43), so a cap hit costs Part C's statements before it costs B's repeats.
  - Part E is a reading and runs last.
- **F14. Ties.** The dials converge to |grad| < 1e-9, so two backgrounds that are equal in fact can differ by noise. The tie test (|a − b| ≤ 1e-8 · max(1, |a|, |b|)) keeps that noise out of the ranks and out of K and L.
- **F15. A free replay.** Part C's probe at 0.990 is Part B's dial probe run again. Letter 2 requires the two to match, so every dial probe is checked once more at no cost.
- **F16. The pairs' anchors** show no net label in row 4. The turn moves bond 108 on the empty cell with no net crossing there. The triple's row 4 shows H(5,4) +1 and H(6,4) −1. This is the pairs' clean behaviour at 0.960, and the anchors' energies and sets are checked, not their labels.

## Choices for Tom
1. **The test set.** Column 6's pair on 20 backgrounds (five complete corner patterns × four middle-row settings). Alternatives:
   - Add the 12 mirror-symmetric classes, one-turn lines and dial probes only, to widen the counts' range. About 30 minutes. Mean and largest coincide there, so they don't help G.
   - Row 0's triple is not offered, for the reasons above.
2. **The dial level,** 0.990. The 0.985 reading is now in, as Part E: about 4 minutes, never scored, run last. Pip leaned to it, and so did the cover note. It can be struck.
3. **The contamination rule.** CONTAMINATED probes are left out of the scored set. Alternative: count an erased target as having no twist left (D_x = 0, D_k = 0) and keep the background. That repairs the reading after the configuration has changed, which is why the draft doesn't.
4. **Primary dial:** AD1 (mean D_x), the strongest of the lead's averages once B10 is left out (−0.782, −0.817). It was picked from five combinations after the data were seen, which is why this is a blind test. AD2 is scored once. AD3 is a reading. Draft 2 adds the AD1-against-MAX and AD1-against-MIN rank readings.
5. **Thresholds:**
   - **D, E, F and H: −0.5.** The lead's clean values were −0.78 and −0.82. −0.5 leaves room for the shrink a post-hoc lead usually shows, and stays far from the old dial's +0.006.
   - **G: ±0.3.** Pip notes it is noisy at about 18 to 20 backgrounds, and that ±0.35 would be sturdier. Draft 2 keeps ±0.3.
   - **K and L: 0.70, over at least 20 pairs.** Draft 1 had 0.65. Pip leaned to 0.70: the 34 pairs come from 20 backgrounds, so they are far from independent. This is your call.
   - **C: 2 contaminated.**
   - **B: 0.0003 for lines.** For the copies, 1e-8 on k_b and, new in Draft 2, 1e-5 on D_x. Pip's estimate is that a 1e-8 error in k_b can move D_x by about 1.8e-6 at B12's fall.
   - **The minimum qualifying for a correlation: 16.**
6. **One process.** Two processes would roughly halve the wall time. The draft keeps one, as every sealed lattice run has.
7. **The desk files** are made, with your go:
   - AD_REF, which is combinatorics only;
   - AD_ANCHORS, with every junction at 0.960 and no line probed.

   Their hashes are in Letter 0, and the decision log for the anchor run is in the provenance list.
8. **New: a pair overshoot repeat.** pattern_lines measured one pair overshoot line: OP-full, 0.988719, on the full background.
   - Repeating it would check Part A's own probe type against a known line, for about 4 minutes.
   - It could go in B or be a reading after Part D.
   - Draft 2 doesn't add it. B's overshoot repeat stays B20's triple.

## Still open
- Pip's diff check of Draft 2, especially M1 to M5 and the tie rule.
- Tom's calls:
  - K and L at 0.70;
  - Part E;
  - the OP-full repeat (choice 8);
  - whether to cite a99a7788 after all. If so, its full hash must be read from the desktop's file.
- Tom's blind marks, in MARKS_averaged_dial.md.
- The seal: this file and the marks are hashed.
- After the seal, the runner writes run_averaged_dial.py.

## Changes from Draft 1
Draft 1 is PREDICTION_averaged_dial_draft1.md, SHA-256 8d1117c0533a0d988f8ad367a769a3c216b3175c0eb88045a1329f353f42b4f9. Pip's review items, in its order:

**Must-fix**
- **M1, K and L wording.** They hold at 0.70 or more over at least 20 pairs, do not hold below 0.70 over at least 20, and are not scorable under 20. See "How each is read".
- **M2, the tie rule.** Dials are equal within 1e-8 · max(1, |a|, |b|), and +∞ ties with +∞. Ties are grouped after sorting, for ρ ranks and for K and L. Counts and midpoints are exact. See "Comparing and ranking" and F14.
- **M3, I and J.** Each now also needs ρ(AD1) ≤ −0.5, so I needs D's condition and J needs E's. The meaning paragraph is reworded to match.
- **M4, the order.** The order is now B, A, D, C, then E. A cap hit loses E, then C, then D. See Letter 1 and F13.
- **M5, nothing left to fill:**
  - the table hash 73a3ef29…3256;
  - AD_REF's and AD_ANCHORS's hashes and the anchor table, in Letter 0;
  - full 64-hex hashes for every provenance file, in a new Letter 0 list.
  - **The script's hash.** It can't be named before the script exists. Code and Letter 0 now say so; it is printed at run time, as in triple_backgrounds.
  - **The breakdown.** a99a7788…5050 is replaced by the archive zip 895bd511…214b, which holds the same four files (Pip's option b).

**Medium**
- **The dial level's justification** now names the lines it cites:
  - the five pair lines;
  - pattern_lines' items C1 to C8, C10 and C11, with C5 the highest at 0.989278;
  - the model's 0.97660 to 0.98791 for the pairs' own targets.

  It says plainly that "both hold" is an inference.

  **A correction to the review.** The review takes 0.989278 to be the middle cell's single on W's background. pattern_lines' sealed table (its Part A) says C5 probes (6,0), with (10,0), (2,4) and (2,8) stored. Its projection, 0.98970, happens to equal T-W's projection for (6,4), which may be where the two were matched. Either way it is the highest measured column-6 single.
- **The 0.985 reading** is added as Part E, run last and never scored. Part C's 0.990 probe must match Part B's in Letter 2.
- **Contamination as selection.** The outcome reports the excluded backgrounds, with the line ranges with and without them.
- **No stop rule.** A sentence now says no run stops for contamination, and that with C holding at least 18 stay CLEAN.
- **Mean against max.** ρ(AD1, MAX) and ρ(AD1, MIN) over the CLEAN backgrounds are added as readings.
- **The copies' D_x tolerance** is now 1e-5. k_b stays at 1e-8.
- **A and the dial probes.** A covers Part B's CLEAN probes only. CONTAMINATED ones count under C, and Part E is outside A.

**Minor**
- **m1:** a sentence on why no other symmetry applies (Geometry, and AD_REF's header).
- **m2:** a positive fall below 1e-6 is kept and reported.
- **m3:** a turn is 64 relaxations, 65 with the start and 106 with the overshoot.
- **m4:** the cap's clock includes Letter 0.
- **m5:** the bootstrap seed uses the label's UTF-8 bytes, read as an unsigned 64-bit little-endian integer, with backgrounds indexed in P-id order.
- **m6:** "Priors" is now "Statements".
- **m7:** the row rise is re-cited: seven row-0 singles measured both ways rose by +0.011035 to +0.013437 (R1: 0.983721 to 0.995256).

**Also from the review**
- A double-counting sentence under Statements.
- The N10 within-stratum share is added as a reading, with Nall, the 58 and 78 pair counts and the four pairs that share Nall.
- Vera's credit now uses her words, and adds her lone-column-2-cell observation.
- The blind sentence is exact: no pair on these backgrounds has been probed at any raised level.
- The anchors' energies are added to Letter 2's checks.
- K and L are at 0.70. That was Pip's lean, and it is your call.

**Found while making Draft 2**
- **"One-turn only" was wrong.** pattern_lines also measured the full background's pair overshoot line, OP-full 0.988719. Draft 2 says so, and choice 8 offers it as a repeat.
- **What a stratum fixes.** The question, K, L and their meanings now say "N2 and Ns", not "the counts", because N10 varies inside strata.
- **K and L's floor.** K and L stay scorable with up to three backgrounds out, by AD_REF's worst-case count.
- **F12** adds Part E and a note that some low-line backgrounds may need Part A's widening. F14 to F16 are new.
