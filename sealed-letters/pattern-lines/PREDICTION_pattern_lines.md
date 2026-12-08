# PREDICTION: pattern_lines, where the erase lines sit across stored patterns (draft 3)

**Draft 3, for Tom's read-through and marks.** It is not sealed, and nothing below runs until Tom's go and the seal. Tom renames the sealed copy PREDICTION_pattern_lines.md. His marks go in MARKS_pattern_lines.md, which is hashed with the seal. The changes from draft 2 are listed near the end, after draft 2's own list.

**Why there is a draft 3.** Draft 2 was marked, sealed and started on the desktop.
- It stopped INCONCLUSIVE in Letter 0, at anchor 24 (RP-full). Outcome 9a55013a…2c28, session 3e6cebd1…6b7d.
- No scored arm ran, so every item, repeat and sweep is still blind.
- The letter's numbers were right. The runner reused T-full's pattern object for RP-full, and that object still carried column 6, so the anchor turned the wrong line.

Draft 3:
- says plainly that an anchor is a pattern and a line together;
- has every anchor and every probe print and check its drive bonds before it runs, and every probe its raised bonds too;
- adds Part D, the same kind of lines under the overshoot erase.

**Credit is blended.**
- **Tom's direction:**
  - ranking stored patterns with the joint lines as the biggest risk;
  - choosing patterns by what they change for the erased line;
  - pointing at row 0's crossing columns first;
  - the call for this letter;
  - Part D's scope, and stating the carry-over as a number.
- **Pip:**
  - the audit of draft 1, which gives draft 2's scoring fixes and three of its additions;
  - checks of the dial, follow-up and 2.0 packages, and of draft 3.
- **Elsa:**
  - the pattern sweep and its fit, the items, projections and anchors;
  - the repeated-erase, dial, follow-up and 2.0 checks behind Part D;
  - this draft.
- **Grok:** the erase_spec run, whose outcome started this; draft 2's run, and the diagnosis that localized its stop.
- **Reviewers:**
  - the outside assessment that put patterns and writes first;
  - Claude, as a reviewer separate from Pip:
    - verifying the repeat-erase, sweep and breakdown packages, with reruns that settled the third turn;
    - setting Part D's priority on singles, pairs and triples, and raising the choice between 1.5 and 2.0;
    - auditing draft 3, which added the line and target check on every probe and K's named scope.

**What it builds on.**
- erase_spec: seal 973b7fe3…3c21, outcome b12e864e…3377.
- Its breakdown on the spent draws: desk_outcome_breakdown_erase_spec.zip, 49211a81…59fd7.
- The first pattern sweep: desk_pattern_sweep_erase.zip, f6776f25…0bf9.
- Draft 2's run: outcome 9a55013a…2c28. It was INCONCLUSIVE in Letter 0, and no scored arm ran.
- The overshoot work, on the full grid only:
  - desk_repeat_erase.zip, 27113dc1…cbdf;
  - desk_dial.zip, 94bcc3c0…0444;
  - desk_followup_overshoot.zip, cbc5ed0e…70ed;
  - desk_overshoot20.zip, b9111f60…c837.

Grok hashes this file before the script's first relaxation, and that hash is the seal. This letter draws nothing, so there are no seeds.

## Where this comes from
All of this is desk work on the clean row (point B, τ 0.96, Jv/Jh 0.817, T = 0). None of it is a run of record.
- **erase_spec (READ).**
  - The column erase followed the counting rule on fresh draws.
  - Row 0's line sat between 0.98485 and 0.98522 with only row 0 stored, against 0.9833 on the full grid.
  - In designed row DR8, two cells at 0.99 on one row were both erased, where a lone cell at 0.99 held (DR7).
- **The first pattern sweep.** A target cell's single line is the slip-last τ at which its fate flips, with every other junction clean. Across 11 settings of the crossing cells:
  - row 0's single line ran from 0.9807 to 0.9874, and column 6's from 0.9799 to 0.9873;
  - column 6's triple line was 0.97499 with nothing else stored and 0.96919 on the full grid, and its pair line ((6,0) and (6,8)) was 0.98055 and 0.97586;
  - an empty cell on the line moved no other cell's line (to 0.0001), and it stayed empty;
  - in 704 probes, no probe touched an off-line cell.
- **The fit.** Fitted after the sweep, each single line is additive in the stored crossing cells, with one term per place. The largest error is 0.00016 for rows and 0.00012 for columns.
- **This letter's anchors** (PL_ANCHORS.py and .out). Every pattern here rests on the clean row, and its line erases cleanly with every junction at τ 0.96. That holds after one turn and after the overshoot. No junction is moved in them, so they say nothing about where any line sits.
- **The overshoot (desk, full grid only, since draft 2).**
  - A failed one-turn erase leaves the cell half-on: exactly the two faces beside the slip-last junction stay flipped (8 of 8 stuck cells).
  - A second turn erases it if the stuck junction slips before the turned junction backs out, and that race sets the two-turn line. On the full grid:

    | Line | One turn | Two turns |
    |---|---|---|
    | Row single | 0.98339 | 0.99509 |
    | Column single | 0.98130 | 0.99122 |
    | Column triple | 0.96919 | 0.98572 |
  - **The overshoot is one turn, then 2π + 2.0 and back.** It gave the same fates as two turns at 42 levels around those lines.
  - **Every cell ended either erased or exactly as freshly stored,** to 4e-9 in phase.
  - **A cleared line released no slip-sized energy.** The largest single release was 0.008.
  - **2.0 was chosen over 1.5 by a logged rule.** On the full grid, the race ends by 1.4 rad, and the first slip on a cleared line comes at 2.7.
  - **The desk ran only the full grid.** No item or sweep of this letter was probed, and the full grid's overshoot lines are repeats here (OS-col, OS-row, OT-full).

## Standing
- This file and MARKS_pattern_lines.md are written, saved and hashed before the script's first relaxation.
- Nothing named here is changed after the seal. Every outcome is reported, including any that makes a statement fail, and any mistake found in this letter after the seal is reported, not fixed.
- No rate, lifetime, error rate or temperature scale is named, and no barrier is named. The letter reports counts and levels.
- Energies are printed to 12 decimals, and no tolerance is tighter than 1e-9.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.
- Row 8's line in this letter (item R6) is the grid's row y = 8. It is not the line 8 of the line above, which stays unstarted.
- What any answer means for a built device is Tom's reading. Nothing here is a device result.

## Run conditions
- **Threads.** Before NumPy is imported, OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS and NUMEXPR_NUM_THREADS are set to 1.
- **Awake.** The machine is held awake for the whole run.
- **The wall-time cap is 6 hours.** If the run reaches it, the file is INCONCLUSIVE, and the outcome reports how far it got.

## Code
- **The script.** A new script, run_pattern_lines.py, imports numpy, hashlib, math and os (os only to set the thread counts), and SHAPE_LIB as L after checking its full hash. Nothing else is imported.
- **Reuse.** Code from the sealed erase_spec script (45bad250…3726) may be reused where the rule is the same. New code is listed in the header.
- **Relaxations.** Every relaxation is SHAPE_LIB's relax under the stated Setting: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000. dset and labels use A0.

## Question
At point B on the clean row, does each single erase line move with the stored pattern as the first sweep's additive model says, on 19 patterns the fit never saw? And where do column 6's pair and triple lines, and row 0's pair and triple lines, sit on the patterns the model puts lowest or highest?

And under the overshoot (Part D):
- Do the single lines keep their one-turn pattern shifts?
- Where do the full grid's single, pair and triple lines sit?
- Where do three more triples sit?

## Geometry
- **Cells, faces and bonds** are as in erase_spec.
  - Sites and faces are x + 12y. H(x,y) is bond 2(x + 12y), and V(x,y) is that bond + 1.
  - Cell (X,Y) has faces F(X−1,Y), F(X,Y), F(X−1,Y−1) and F(X,Y−1), with X in {2, 6, 10} and Y in {0, 4, 8}.
- **Four lines are turned,** each in the erase sense:

| Line | Drive |
|---|---|
| Row 0 | rowline(0, +1): bonds 2, 10, 18 by +t |
| Row 8 | rowline(8, +1): bonds 194, 202, 210 by +t |
| Column 6 | colline(6, −1): bonds 12, 108, 204 by −t |
| Column 10 | colline(10, −1): bonds 20, 116, 212 by −t |

- **The slip-last junction** of a target cell is its right bond H(X,Y) in a row erase, and its left bond H(X−1,Y) in a column erase.

## Settings, one turn, starts
- **Settings.** Every row's Setting is Setting(name, J, τ), with J = 1 on horizontal bonds and 0.817 on vertical bonds, τ = 0.96 on every bond except those a probe sets, and w and β at the library's defaults.
- **One turn** is erase_spec's: for t = k/10, k = 1 to 62, then t = 2π, relax with A = A0 and the line's three bonds moved by its drive, each from the previous end. Then the Return at A0: 64 relaxations.
- **The overshoot** (Part D only) is one turn, then a ramp past 2π and back. That is 41 relaxations after the turn's 64.
  - Relax at t = 2π + k/10 for k = 1 to 20, then for k = 19 down to 1, then at t = 2π, then the Return at A0.
  - At every t, the line's three bonds are moved by its drive, and each relaxation starts from the previous end.
  - The drive is not wrapped: at t = 2π + 2.0, a row's three bonds sit at A0 + 8.283.
- **Clean starts.** P3, G and X are built as in erase_spec. A pattern's start is G + Σ (shift(X) − shift(G)), summed over its stored cells in increasing (x, y) order, then relaxed under the clean Setting. It must rest as the union of its cells' faces, at index 0 with one zero mode.
- **A probe's start** is the pattern's clean start relaxed under the probe's Setting. If it does not rest with the pattern's set, at index 0 with one zero mode:
  - the probe is START-FAILED and is reported with what the start became;
  - it is neither held nor slipped, and its line is not turned.

## The model (sealed)
**The single line** of a target cell is the slip-last τ at which its fate flips from ERASED (below) to NOT ERASED (above), with every other junction clean. The model is the base plus one term for each stored cell off the target's line, by its place relative to the target. Stored cells on the target's own line add nothing.

**Row line Y, target (x, Y).** The place of a stored cell (x′, y′) is set by two offsets:
- across: x′ − x mod 12 is 0 (own), 4 (right) or 8 (left);
- along: y′ − Y mod 12 is 4 (+4) or 8 (−4).

Base 0.98510.

| Place | Term |
|---|---|
| own +4 | −0.00134 |
| own −4 | −0.00152 |
| right +4 | +0.00120 |
| right −4 | +0.00129 |
| left +4 | −0.00059 |
| left −4 | −0.00082 |

**Column line X, target (X, y).** The place of a stored cell (x′, y′) is set by two offsets:
- row: y′ − y mod 12 is 0 (own row), 4 (up) or 8 (down);
- side: x′ − X mod 12 is 8 (L) or 4 (R).

Base 0.98507.

| Place | Term |
|---|---|
| own L | −0.00729 |
| own R | +0.00223 |
| up L | +0.00120 |
| up R | −0.00059 |
| down L | +0.00120 |
| down R | −0.00059 |

**Code-check vectors,** computed from the model, never run:

| Vector | Line, target | Stored off the line | Projection |
|---|---|---|---|
| V1 | row 0, (6,0) | nothing | 0.98510 |
| V2 | row 0, (6,0) | every cell | 0.98332 |
| V3 | column 6, (6,0) | nothing | 0.98507 |
| V4 | column 6, (6,0) | every cell | 0.98123 |
| V5 | row 0, (6,0) | (6,4), (6,8) | 0.98224 |
| V6 | column 6, (6,0) | (10,0) | 0.98730 |

**The overshoot projection (sealed).** Under the overshoot, a single line is projected as the full grid's overshoot line plus the item's one-turn shift from the full grid, carried over unchanged:
- overshoot projection = OS + (item's projection − the model's full-grid projection for the same line and target);
- OS is 0.99122 for a column single and 0.99509 for a row single. These are the desk's two-turn lines on the full grid, which the overshoot matched to within 1% of the gap between the one-turn and two-turn lines.
- The model's full-grid projections are 0.98123 for a column (V4) and 0.98332 for a row (V2).

**The compressed alternative** (Elsa's addition, scored only through Q).
- **The idea.** Suppose a stored pattern acts on the stuck junction as a fixed background current. Then the same current moves the line less at higher τ, because the junction's critical current, g(τ) = 2/(1 + sqrt(1 − τ)), rises faster there.
- **The scale factor.** The shift scales by r = g′(one-turn full-grid line) / g′(overshoot full-grid line):

  | Line | g′ at one turn | g′ under the overshoot | r |
  |---|---|---|---|
  | Column | 5.659 (0.98130) | 8.922 (0.99122) | 0.634 |
  | Row | 6.089 (0.98339) | 12.463 (0.99509) | 0.489 |
- **The projection.** Compressed projection = OS + r × shift.

## Part A: the 19 items (scored)
Each item stores the line's cells (all three unless noted) plus the crossing cells listed, and probes one target. The projection is the model's.

| Item | Line | Target | Crossing cells stored | Places | Projection |
|---|---|---|---|---|---|
| C1 | column 6 | (6,0) | (2,0) | own L | 0.97778 |
| C2 | column 6 | (6,0) | (2,0), (10,4), (10,8) | own L, up R, down R | 0.97660 |
| C3 | column 6 | (6,0) | (2,0), (2,4), (2,8) | own L, up L, down L | 0.98018 |
| C4 | column 6 | (6,0) | (10,0), (10,4), (10,8) | own R, up R, down R | 0.98612 |
| C5 | column 6 | (6,0) | (10,0), (2,4), (2,8) | own R, up L, down L | 0.98970 |
| C6 | column 6 | (6,0) | (2,4) | up L | 0.98627 |
| C7 | column 6 | (6,0) | (2,0), (10,0), (2,4) | own L, own R, up L | 0.98121 |
| C8 | column 6, (6,4) empty | (6,0) | (2,0) | own L | 0.97778 |
| C9 | column 10 | (10,4) | (6,4), (2,8), (2,0) | own L, up R, down R | 0.97660 |
| C10 | column 6 | (6,0) | (10,0), (2,4), (10,4), (2,8), (10,8) | own R, up L, up R, down L, down R | 0.98852 |
| C11 | column 6 | (6,0) | (2,8) | down L | 0.98627 |
| R1 | row 0 | (6,0) | (6,8) | own −4 | 0.98358 |
| R2 | row 0 | (6,0) | (10,8) | right −4 | 0.98639 |
| R3 | row 0 | (6,0) | (2,8) | left −4 | 0.98428 |
| R4 | row 0 | (6,0) | (6,4), (10,8), (2,8) | own +4, right −4, left −4 | 0.98423 |
| R5 | row 0 | (6,0) | (6,8), (2,4), (10,4) | own −4, left +4, right +4 | 0.98419 |
| R6 | row 8 | (2,8) | (2,0), (6,4), (10,4) | own +4, right −4, left −4 | 0.98423 |
| R7 | row 0 | (6,0) | (6,8), (2,4), (2,8), (10,4), (10,8) | own −4, left ±4, right ±4 | 0.98466 |
| R8 | row 0 | (6,0) | (6,4), (6,8), (2,8) | own +4, own −4, left −4 | 0.98142 |

- **C9** is C2 moved by (+4, +4), and **R6** is R4 moved by (−4, +8). The full grid's symmetry says each should match its original.
- **C8** is C1 with (6,4) empty on the line.
- **C2** is the pattern the model puts lowest for a column single line.
- **C11** stores a down-L cell alone, and C6 an up-L cell alone. The model's equal terms for these two were inferred, never measured apart.
- **R8** is the lowest row pattern the fit has not seen.

**Each item runs:**
- **two scored probes.** The target's slip-last τ is set to the projection − 0.0004, called ERASED, and to the projection + 0.0004, called NOT ERASED. Both values are computed in float64 from the five-decimal projection.
- **a bisection, as a reading.** It starts from the bracket [projection − 0.006, projection + 0.006].

## The repeat (reading)
- **R-low** is row 0, target (6,0), with (2,4), (2,8), (6,4) and (6,8) stored. That is the model's lowest row pattern, projection 0.98083.
- It is also the first sweep's "others-10" setting for (6,0), measured there at 0.98067. So it is in sample, and it is read as a repeat, not scored.
- It is bisected from [0.97483, 0.98683].

## Parts B and C: joint lines (readings)
All the named targets' slip-last junctions are raised to the same level together. The line is the level at which any target first ends NOT ERASED.

| Sweep | Line | Targets | Background | Model singles | First sweep |
|---|---|---|---|---|---|
| T-none | column 6 | all three | nothing else stored | 0.98507 each | 0.97499 |
| T-full | column 6 | all three | full grid | 0.98123 each | 0.96919 |
| T-C3 | column 6 | all three | C3's: column 2 stored | 0.98018 each | |
| T-C2 | column 6 | all three | C2's | (6,0) 0.97660, (6,4) 0.98791, (6,8) 0.98791 | |
| T-C4 | column 6 | all three | C4's: column 10 stored | 0.98612 each | |
| T-W | column 6 | all three | (2,0), (2,8), (10,4) | (6,0) 0.97839, (6,4) 0.98970, (6,8) 0.97839 | |
| P-none | column 6 | (6,0), (6,8) | nothing else stored | 0.98507 each | 0.98055 |
| P-full | column 6 | (6,0), (6,8) | full grid | 0.98123 each | 0.97586 |
| P-C3 | column 6 | (6,0), (6,8) | C3's | 0.98018 each | |
| P-C2 | column 6 | (6,0), (6,8) | C2's | (6,0) 0.97660, (6,8) 0.98791 | |
| P-W | column 6 | (6,0), (6,8) | (2,0), (2,8), (10,4) | 0.97839 each | |
| RP-full | row 0 | (2,0), (6,0) | full grid | 0.98332 each | |
| RP-none | row 0 | (2,0), (6,0) | only row 0 stored | 0.98510 each | |
| RP-low | row 0 | (2,0), (6,0) | R-low's | (2,0) 0.98473, (6,0) 0.98083 | |
| RT-full | row 0 | all three | full grid | 0.98332 each | |

**P-W** is the symmetric pattern the model puts lowest for the pair. It is lower than P-C3's, because C3's (2,4) adds an up-L or down-L term to both targets.

**The bisection brackets:**
- the column triples start from [0.960, 0.980];
- the column pairs start from [0.965, 0.985];
- RP-full, RP-none and RT-full start from [0.983, 0.998];
- RP-low starts from [0.975, 0.995].

## Part D: the overshoot (scored and readings)
Every Part D probe works like the others, with one extra step. It sets its targets, relaxes the start under that Setting, turns the line once, then overshoots it (Settings, one turn, starts). Its fates are read at the end, after the overshoot's Return.

**The overshoot singles (scored).** Fifteen of the single patterns. Each has the same pattern, line and target as its Part A item or the repeat.

| Single | From | Line | Target | One-turn projection | Shift | Overshoot projection | Compressed |
|---|---|---|---|---|---|---|---|
| OC1 | C1 | column 6 | (6,0) | 0.97778 | −0.00345 | 0.98777 | 0.98903 |
| OC2 | C2 | column 6 | (6,0) | 0.97660 | −0.00463 | 0.98659 | 0.98828 |
| OC3 | C3 | column 6 | (6,0) | 0.98018 | −0.00105 | 0.99017 | 0.99055 |
| OC4 | C4 | column 6 | (6,0) | 0.98612 | +0.00489 | 0.99611 | 0.99432 |
| OC6 | C6 | column 6 | (6,0) | 0.98627 | +0.00504 | 0.99626 | 0.99442 |
| OC7 | C7 | column 6 | (6,0) | 0.98121 | −0.00002 | 0.99120 | 0.99121 |
| OC8 | C8 | column 6, (6,4) empty | (6,0) | 0.97778 | −0.00345 | 0.98777 | 0.98903 |
| OC11 | C11 | column 6 | (6,0) | 0.98627 | +0.00504 | 0.99626 | 0.99442 |
| OR1 | R1 | row 0 | (6,0) | 0.98358 | +0.00026 | 0.99535 | 0.99522 |
| OR3 | R3 | row 0 | (6,0) | 0.98428 | +0.00096 | 0.99605 | 0.99556 |
| OR4 | R4 | row 0 | (6,0) | 0.98423 | +0.00091 | 0.99600 | 0.99553 |
| OR5 | R5 | row 0 | (6,0) | 0.98419 | +0.00087 | 0.99596 | 0.99552 |
| OR7 | R7 | row 0 | (6,0) | 0.98466 | +0.00134 | 0.99643 | 0.99575 |
| OR8 | R8 | row 0 | (6,0) | 0.98142 | −0.00190 | 0.99319 | 0.99416 |
| OR-low | R-low | row 0 | (6,0) | 0.98083 | −0.00249 | 0.99260 | 0.99387 |

- **Left out:**
  - C5, C10 and R2 project above 0.997 under the overshoot, so their upper scored probe would sit at the 0.998 ceiling.
  - C9 and R6 are exact symmetric copies of C2 and R4.
- **OC8** keeps (6,4) empty on the line, as C8 does.
- **OC2** is the overshoot single the model puts lowest.

**Each overshoot single runs:**
- **two scored probes,** at the overshoot projection − 0.0010 (called ERASED) and + 0.0010 (called NOT ERASED), computed in float64 from the five-decimal projection;
- **a bisection, as a reading.**
  - If both scored probes ended as called, they are its starting bracket, already probed.
  - Otherwise it starts from [projection − 0.006, the lower of projection + 0.006 and 0.998].

**The overshoot's full-grid repeats and joint lines (readings).**

| Sweep | Line | Targets | Background | Bracket | Desk value |
|---|---|---|---|---|---|
| OS-col | column 6 | (6,0) | full grid | [0.988, 0.994] | 0.99122 |
| OS-row | row 0 | (6,0) | full grid | [0.992, 0.998] | 0.99509 |
| OT-full | column 6 | all three | full grid | [0.982, 0.990] | 0.98572 |
| OP-full | column 6 | (6,0), (6,8) | full grid | [0.980, 0.996] | |
| ORP-full | row 0 | (2,0), (6,0) | full grid | [0.990, 0.998] | |
| OT-none | column 6 | all three | nothing else stored | [0.986, 0.996] | |
| OT-C3 | column 6 | all three | C3's: column 2 stored | [0.975, 0.995] | |
| OT-C2 | column 6 | all three | C2's | [0.975, 0.995] | |

- **OS-col, OS-row and OT-full repeat the desk's full-grid lines.** They are the base for the shifts in O, P and Q, and V compares them with the desk.
- **OP-full and ORP-full are the first pair lines measured under the overshoot.** OS-col, OP-full and OT-full together give the column counting rule's three lines on one pattern.
- **OT-none, OT-C3 and OT-C2 test whether the triple's pattern shifts carry over.** OT-none's carry-over projection is 0.99152: OT-full plus (0.97499 − 0.96919), the first sweep's one-turn triple lines.
- **Whole or partial.** A target that ends NOT ERASED is also read WHOLE if all four of its faces are present, and PARTIAL otherwise.

## Probes, fates and the bisection
- **A probe** sets the named slip-last junctions to the probe's level, relaxes the start under that Setting, and turns the line once. A Part D probe then overshoots the line before its fates are read.
- **The line and target check, before every probe.** Each probe prints, before it runs:
  - its line's three drive bonds, with their signs;
  - every bond whose τ is not 0.96, with its value.

  The file stops in Letter 1 if:
  - the drive bonds are not its item's or sweep's line (Geometry); or
  - the raised bonds are not exactly its targets' slip-last junctions at the probe's level.

  This guards against a line left over from the previous probe. OS-col and OS-row, for one, run back to back on the same full-grid start.
- **Fates,** read from the end set:
  - a stored line cell is ERASED if none of its faces remain, and NOT ERASED otherwise;
  - an empty line cell is EMPTY if none of its faces appear, and WRITTEN otherwise;
  - an off-line cell is KEPT if its faces are exactly those in the start, and CHANGED otherwise;
  - in Part D, a NOT ERASED target is also WHOLE or PARTIAL.
- **A stray face** is a face in the end set that is in neither the start set nor any of the nine cells.
- **What the probe records:**
  - every fate;
  - whether the end matches the pass rule: every stored line cell erased except any target that held, every empty line cell EMPTY, every off-line cell KEPT, no stray face, the end at index 0 with one zero mode, no cap hit and a usable χ-sum;
  - crossings by rung, the end E and its buffer hash.
- **A target held** if it ends NOT ERASED. In a joint sweep, the probe counts as held if any target held.
- **The bisection:**
  1. Probe both ends of the bracket. The lower end must slip and the upper end must hold. A Part D single whose scored probes ended as called starts with those two as its ends, already probed.
  2. If they don't, widen once to [0.960, 0.998] and probe both ends again.
  3. Halve, keeping the lower end slipping and the upper end holding, until the bracket is 0.0001 wide or less.
- **A bisection ends in one of five ways:**
  - **LINE:** a bracket was found. Both ends and the midpoint are reported, to 6 decimals.
  - **NO-FLIP-HIGH:** after widening, the target slipped even at 0.998, so its line is above 0.998.
  - **NO-FLIP-LOW:** after widening, the target held even at 0.960. The level 0.960 is the clean anchor's Setting, so this contradicts the anchor, and it is reported as such.
  - **REVERSED:** after widening, the target held at 0.960 and slipped at 0.998.
  - **START-FAILED:** a probe's start did not rest. The bisection stops at that probe.
- **NON-MONOTONE.** When an item or sweep is done, every probe in it is checked against its final bracket: levels at or below the lower end must have slipped, and levels at or above the upper end must have held. Any probe that does not is flagged NON-MONOTONE and listed. That includes an item's two scored probes. A flag does not change a score; it is reported beside every statement that reads the probe.

## Comparing lines
- **Ranking.** A LINE ranks by its midpoint. NO-FLIP-HIGH ranks above every LINE, and NO-FLIP-LOW ranks below every LINE.
- **"Below"** means ranking strictly lower.
- **Ties.** Equal midpoints, or two no-flips in the same direction, are a TIE. The statement reads not scorable, and the tie is reported.
- **Anything else** that a comparison needs makes it not scorable: REVERSED, START-FAILED, or a line not measured.

## Letter 0: inputs and checks
**Expected hashes:**
```
SHAPE_LIB.py                        1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                  235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
PLAIN_FFXY_PROBE.py                 f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a
PARKED_2x2.npy                      2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
drawing_card_v2.py                  9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
OUTCOME_erase_spec.md               b12e864e0c9164230efeda3b227e79ae3bd9cdd999aab194c619ebbb6ff23377
desk_outcome_breakdown_erase_spec.zip 49211a813c4d9dbe5e2617c47d13821a3ef4bd393079a11e3bb4706ac1459fd7
desk_pattern_sweep_erase.zip        f6776f25e471f37d739012100f4437befa2251e60b7e9c43977eb1a83def0bf9
PATTERN_SWEEP.py                    799c32a0c25c4c34dcdfdd8a9cbffd3ee7bdbd16d2818231339215cd29bf946b
MODEL_REF.py                        830502ec413d77db811338a5b5c40ae971a4e85ab07803204d87a824e9fc51e0
MODEL_REF.out                       faa155aab9bb97fc280b4d8f336ad811078830b3d7e1f7a97cbca47265040a7e
PL_ANCHORS.py                       97d9082347f1faa8a389bec79264f7a77804d705d47b1ee62a6929f0b8f72366
PL_ANCHORS.out                      73dc81734755793f66a23f92489e6fbd7a0a7b7f7b146f686930ad738ebca3f3
desk_repeat_erase.zip               27113dc157924cf4b155f73be495023e953b21fe130186793ed8b85413accbdf
desk_dial.zip                       94bcc3c05584bc76a76a00381dbe12ba44c1834beb395e7b4180604f779e0444
desk_followup_overshoot.zip         cbc5ed0ea52e46d1cade433a20670e79a17161cbe7c925168b81db7a79ec70ed
desk_overshoot20.zip                b9111f6068b5019312ca52a84d6b7bcc7a72f8a85ffc6553bc351e37f790c837
GROUND_chiralA_H05.npy (ground)     file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                    buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **The hash checks.** Before anything runs, every file in the table is checked against its full hash. GROUND_chiralA_H05.npy and PARKED_3x2_t060.npy are also checked against their buffer hashes, as loaded. Any miss stops the file, and these are the only hash checks that can stop it.
- **Read at run time:**
  - SHAPE_LIB.py, imported;
  - the two start arrays, loaded;
  - the files the library check opens: SHAPE_LIB_CHECK.py, PLAIN_FFXY_PROBE.py, PARKED_2x2.npy and drawing_card_v2.py.
- **Provenance only.** Nothing is read from these at run time: OUTCOME_erase_spec.md, the six desk zips, PATTERN_SWEEP.py, MODEL_REF.py and .out, and PL_ANCHORS.py and .out. PARKED_2x2.npy's hash is the one Grok printed in OUTCOME_erase_spec.md, because the desk does not have that file.
- **The library check.** SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **The code check comes first.** Before the script relaxes anything, its model must reproduce all of these. Any mismatch stops the file.
  - The six vectors, the 19 items' projections and R-low's projection, to 5 decimals.
  - Part D's 15 overshoot and compressed projections, to 5 decimals.
  - r for columns and rows, to 3 decimals.
  - OT-none's carry-over projection.
- **Settings and g.** An isotropic Setting with J = 1 and τ = 0.96 on every bond must equal setting('tau', 0.96, 'all') in J, w, τ and β. Its relaxed ground must be [] with E −1112.453238188528, and g(0.96) must be 1.6666666666648284, each within 1e-9.
- **The clean anchors (asserted). An anchor is a pattern and a line together.**
  - **Shared starts.** T-full and RP-full share the full-grid start but turn different lines. T-full turns column 6: bonds 12, 108 and 204, by −t. RP-full turns row 0: bonds 2, 10 and 18, by +t. Build each anchor's turn from its own row of the table, never from another anchor's pattern object.
  - **Drive bonds first.** Before its energy check, every anchor prints its line's three drive bonds with their signs. The file stops if they are not the line in the table's Line column (Geometry gives each line's bonds).
  - **The checks.** Every pattern below must rest as its set, at index 0 with one zero mode. Its line, turned with every junction clean, must pass. The start and end E must be within 1e-9, and the net labels exact.
  - **Readings.** Crossings and buffer hashes are printed beside PL_ANCHORS.out.

| Anchor | Line | Start E | End E | Net labels |
|---|---|---|---|---|
| C1 | column 6 | −997.297443523835 | −1007.825226825364 | H(5,0) +1, H(6,0) −1, H(5,4) +1, H(6,4) −1, H(5,8) +1, H(6,8) −1 |
| C2 | column 6 | −990.310737492025 | −1000.529369327257 | as C1 |
| C3 | column 6 | −990.608123794710 | −1000.826398916577 | as C1 |
| C4 | column 6 | −990.608123794709 | −1000.826398916578 | as C1 |
| C5 | column 6 | −990.310737492025 | −1000.529369327257 | as C1 |
| C6 | column 6 | −997.297443523835 | −1007.825226825365 | as C1 |
| C7 | column 6 | −990.543066842496 | −1000.761938761056 | as C1 |
| C8 | column 6 | −1000.761938761056 | −1007.825226825365 | H(5,0) +1, H(6,0) −1, H(5,8) +1, H(6,8) −1 |
| C9 | column 10 | −990.310737492025 | −1000.529369327257 | H(9,0) +1, H(10,0) −1, H(9,4) +1, H(10,4) −1, H(9,8) +1, H(10,8) −1 |
| C10 | column 6 | −983.982157595419 | −993.891709871298 | as C1 |
| C11 | column 6 | −997.297443523835 | −1007.825226825365 | as C1 |
| R1 | row 0 | −997.465555196385 | −1007.825226825365 | H(1,0) +1, H(2,0) −1, H(5,0) +1, H(6,0) −1, H(9,0) +1, H(10,0) −1 |
| R2 | row 0 | −997.465555196385 | −1007.825226825365 | as R1 |
| R3 | row 0 | −997.465555196385 | −1007.825226825365 | as R1 |
| R4 | row 0 | −990.395025223964 | −1000.613013636274 | as R1 |
| R5 | row 0 | −990.395025223964 | −1000.613013636274 | as R1 |
| R6 | row 8 | −990.395025223964 | −1000.613013636274 | H(1,8) +1, H(2,8) −1, H(5,8) +1, H(6,8) −1, H(9,8) +1, H(10,8) −1 |
| R7 | row 0 | −983.982157595419 | −994.059601595651 | as R1 |
| R8 | row 0 | −990.543066842496 | −1000.761938761056 | as R1 |
| R-low | row 0 | −987.233428656443 | −997.382022010195 | as R1 |
| T-none | column 6 | −1000.826398916578 | −1011.508626095871 | as C1 |
| T-full | column 6 | −980.853194417774 | −990.608123794710 | as C1 |
| T-W | column 6 | −990.310737492026 | −1000.529369327257 | as C1 |
| RP-full | row 0 | −980.853194417774 | −990.860128312507 | as R1 |
| RP-none | row 0 | −1001.078421414984 | −1011.508626095871 | as R1 |

The other sweeps use these anchors' patterns:
- T-C3 and P-C3 use C3's;
- T-C2 and P-C2 use C2's;
- T-C4 uses C4's;
- P-W uses T-W's;
- P-none uses T-none's, and P-full uses T-full's;
- RP-low uses R-low's;
- RT-full uses RP-full's;
- Part D's singles use their Part A item's or R-low's;
- OS-col, OT-full and OP-full use T-full's;
- OS-row and ORP-full use RP-full's;
- OT-none uses T-none's, OT-C3 uses C3's and OT-C2 uses C2's.

A sweep that uses another anchor's pattern takes only its stored cells and its start. It never takes that anchor's line.

**The clean overshoot anchors (asserted).** These cover each pattern and line that Part D uses: C1, C2, C3, C4, C6, C7, C8, C11, R1, R3, R4, R5, R7, R8, R-low, T-none, T-full and RP-full.
- **How they run.** The anchor's one-turn end is carried on through the overshoot, with every junction clean, and prints its drive bonds first.
- **The checks.** The line is already erased, so the end must keep the one-turn end's set, at index 0 with one zero mode, with no crossing in the overshoot. Its E must be within 1e-9 of that anchor's end E in the table above.
- **A reading.** The largest single release in the overshoot, E(previous end, new A) − E(new end, new A), is printed beside PL_ANCHORS.out. On the desk it is at most 0.0077, at every overshoot anchor.

**The script's SHA-256** is printed.

## Letter 1
Run in this order, flushing after each probe:
1. Part A, items C1 to R8 in the table's order, each with its two scored probes and then its bisection;
2. the repeat, R-low;
3. Parts B and C, in the sweeps table's order;
4. Part D, in this order:
   - OS-col, OS-row, OT-full, OP-full and ORP-full;
   - then the overshoot singles, in the table's order, each with its two scored probes and then its bisection;
   - then OT-none, OT-C3 and OT-C2.

The Settings check and the anchors run once, in Letter 0.

For every probe, report:
- its drive bonds and raised bonds, from the line and target check;
- the level, held, slipped or START-FAILED, and every fate;
- whether the end matches the pass rule;
- stray faces, index, zero modes and E;
- the crossings by rung and the buffer hash;
- for a Part D probe, also:
  - WHOLE or PARTIAL for any target that held;
  - the largest single release in the overshoot, and its rung.

For every bisection, report its ending and its NON-MONOTONE flags.

## Letter 2: code checks
- **Replay.** Rerun C2's, R4's and OC2's two scored probes. Every fate, set, net label and crossing must match exactly, and the buffer hashes are printed from both runs.
- **Recompute.** Recompute the six vectors, the 20 projections, Part D's 15 overshoot and compressed projections, r and OT-none's projection from the model. They must match the printed ones.

## Letter 3: score and priors
**The file is INCONCLUSIVE** if any of these happened:
- Letter 0 stopped;
- Letter 1 stopped on a line or target check;
- Letter 2 does not match;
- the wall-time cap was reached.

Otherwise it is READ.

**Reported:**
- per item: the two scored probes' fates beside their calls, and the bisection's ending beside the projection, with the difference for a LINE;
- for the repeat and each sweep: its ending, beside the first sweep's value or the model singles;
- RP-full's gap from 0.98339, the first sweep's full-grid row single;
- every NON-MONOTONE flag, every START-FAILED probe, and every probe whose end did not match the pass rule for a reason other than its target;
- the lowest single and joint lines, with their patterns, for one turn and for the overshoot separately;
- for Part D:
  - per overshoot single: the scored probes beside their calls, and the bisection's ending beside the overshoot projection and the compressed value, with both differences for a LINE;
  - OS-col, OS-row and OT-full beside the desk's 0.99122, 0.99509 and 0.98572;
  - the full grid's single, pair and triple lines under the overshoot, side by side with one turn's;
  - each overshoot single's and triple's overshoot shift beside its one-turn shift;
  - every PARTIAL target, and the largest single release in any overshoot.

**Priors (no weight; each scored hit or miss).** Tom's marks are in MARKS_pattern_lines.md. A statement marked true is a hit if it holds, and one marked false is a hit if it does not. A statement that is not scorable is reported as such, and one left unmarked is reported unmarked.
- **A.** All 19 items' scored probes end as called.
- **B.** All eleven column items' scored probes end as called.
- **C.** All eight row items' scored probes end as called.
- **D.** C2's line is the lowest single line among the items other than C9, and below 0.97989, the first sweep's lowest single line.
- **E.** C8's line is within 0.0002 of C1's, and every C8 probe leaves (6,4) EMPTY.
- **F.** C9's line is within 0.0002 of C2's, and R6's is within 0.0002 of R4's.
- **G.** T-C3's triple line is below T-full's.
- **H.** T-C2's triple line is below T-full's.
- **I.** P-C3's pair line is below P-full's.
- **J.** RP-full's row pair line is above 0.98389, the full-grid row single (0.98339) plus 0.0005.
- **K.** Every probe in Part A, the repeat and Parts B and C:
  - starts from a start that rests with its pattern's set;
  - changes no off-line cell, writes no empty line cell and leaves no stray face;
  - ends at index 0 with one zero mode, no cap hit and a usable χ-sum.
- **L.** Every line the letter measures in Part A, the repeat and Parts B and C, single or joint, is at or above 0.965.
- **M.** P-W's pair line is below P-C3's.
- **N.** All fifteen overshoot singles' scored probes end as called.
- **O.** Each overshoot single keeps its measured one-turn shift. Its overshoot line minus the full grid's (OS-col or OS-row) is within 0.0010 of its one-turn line minus the first sweep's full-grid single (0.98130 or 0.98339).
- **P.** Each of OT-none, OT-C3 and OT-C2 keeps its measured one-turn shift. Its overshoot line minus OT-full's is within 0.0015 of its one-turn triple line (T-none, T-C3 or T-C2) minus T-full's.
- **Q.** Each overshoot single's shift is the compressed one. Its overshoot shift, as in O, is within 0.0010 of r times its one-turn shift: r = 0.634 for columns and 0.489 for rows.
- **R.** On the full grid, the column lines keep their one-turn order under the overshoot: OT-full is below OP-full, and OP-full is below OS-col.
- **S.** ORP-full is above OS-row plus 0.0005.
- **T.** Every Part D probe:
  - starts from a start that rests with its pattern's set;
  - changes no off-line cell, writes no empty line cell and leaves no stray face;
  - ends at index 0 with one zero mode, no cap hit and a usable χ-sum;
  - leaves no target PARTIAL.
- **U.** Every overshoot line is at or above 0.978.
- **V.** OS-col, OS-row and OT-full are each within 0.0003 of the desk's 0.99122, 0.99509 and 0.98572.

**How each is read, fixed before the seal:**
- **A, B, C.** A scored probe ends as called if its start rests and the target's fate is its call. A START-FAILED scored probe does not end as called. Each statement holds if every scored probe in its items ends as called, and the others are listed.
- **D** holds if C2's line ranks strictly below every other item's line except C9's, and below 0.97989. A tie for lowest reads not scorable.
- **E** holds if C8 and C1 both end as LINEs whose midpoints differ by 0.0002 or less, and no C8 probe ends with (6,4) WRITTEN.
  - A C8 probe that wrote (6,4) makes E not hold.
  - Otherwise, if either ending is not a LINE, E reads not scorable.
- **F** holds if C9 and C2, and R6 and R4, all end as LINEs, and each pair's midpoints differ by 0.0002 or less. If any of the four is not a LINE, F reads not scorable.
- **G, H, I, M** compare lines, under Comparing lines.
- **J** holds if RP-full ranks above 0.98389: a LINE with a midpoint above 0.98389, or NO-FLIP-HIGH.
  - A LINE at or below 0.98389, or NO-FLIP-LOW, makes J not hold.
  - REVERSED or START-FAILED makes J not scorable.
  - RP-full's gap from 0.98339 is reported either way.
- **K** holds over every probe in Part A, the repeat and Parts B and C. The exceptions are listed. Part D's probes are read by T.
- **L** holds if every bisection in Part A, the repeat and Parts B and C ends as a LINE with a midpoint of 0.965 or more, or as NO-FLIP-HIGH. Part D's bisections are read by U.
  - A LINE below 0.965, or NO-FLIP-LOW, makes L not hold.
  - Otherwise, any REVERSED or START-FAILED ending makes L not scorable.
- **N** is read as A is, over Part D's fifteen singles.
- **O.** For each overshoot single, compute (overshoot midpoint − OS midpoint) − (one-turn midpoint − 0.98130 or 0.98339). It reads only singles whose one-turn line (its Part A item, or R-low) and overshoot line both end as LINEs; OS-col is used for columns and OS-row for rows.
  - O holds if every such difference is 0.0010 or less in size.
  - If OS-col or OS-row is not a LINE, the singles on that line are not read.
  - If fewer than eight singles can be read, O reads not scorable.
  - Every difference is reported, and every single not read is listed.
- **P.** For each of the three triples, compute (overshoot midpoint − OT-full's) − (one-turn triple midpoint − T-full's).
  - P holds if all three differences are 0.0015 or less in size.
  - If any of the eight lines it needs is not a LINE, P reads not scorable.
- **Q** is read as O is, with r times the one-turn shift in place of the one-turn shift. O and Q can both hold only where the shifts are small, so both differences are reported for every single.
- **R** compares lines, under Comparing lines. It holds if OT-full ranks below OP-full, and OP-full ranks below OS-col.
- **S** holds if ORP-full ranks above OS-row's midpoint plus 0.0005: a LINE with a midpoint above it, or NO-FLIP-HIGH.
  - A LINE at or below it, or NO-FLIP-LOW, makes S not hold.
  - If OS-row is not a LINE, or ORP-full is REVERSED or START-FAILED, S reads not scorable.
- **T** holds over every Part D probe. The exceptions are listed.
- **U** is read as L is, over Part D's bisections, with 0.978 in place of 0.965.
- **V** holds if each of the three ends as a LINE whose midpoint is within 0.0003 of its desk value.
  - Any other ending makes V not hold, except REVERSED or START-FAILED, which make it not scorable.

**Readings, not scored:**
- every bisection's bracket and ending;
- the five repeats (T-none, T-full, P-none, P-full and R-low) beside the first sweep's values;
- Part D's joint lines, and each triple's compressed value (r = 0.617, from g′ 4.123 at 0.96919 and 6.677 at 0.98572) beside its measured shift;
- the crossings, and the rung at which each target's slip-last junction crossed;
- the buffer hashes beside PL_ANCHORS.out.

## What each answer means (named before the run)
- **A, B, C holding.** The pattern dependence is additive and known to ±0.0004 on patterns the fit never saw. A spec can then compute each cell's single line from the stored pattern.
  - **Missing:** the failing items, and by how much, say where the model needs terms for cells acting together. C6 against C11 says whether up and down really are the same.
- **D holding.** The model finds the worst single pattern among those tried. The column single line's margin over the nominal τ is then about 0.0166 at its lowest.
- **E holding.** An empty cell on the line neither moves its neighbours' lines nor gets written.
- **F holding.** The model carries to other lines by the grid's symmetry.
- **G, H, I and M holding.** The full grid is not the worst case for the joint lines, and the patterns that lower the singles lower the joint lines too. The binding line's margin over the nominal τ is then smaller than the full grid's 0.0092 on some pattern.
  - **Missing:** the joint lines do not follow the singles' order, and the singles alone do not find the worst joint pattern.
- **J holding.** On the clean row, a stiff partner raises the row line clearly above the single line, the opposite of the columns, as DR8 showed. RP-low and RT-full say how far that holds.
- **K holding.** The erase touches only its line on every pattern tried.
- **L holding.** No line comes within 0.005 of the nominal τ on any pattern tried.
  - **Missing:** the line, the pattern and the level, which together set the margin a fab would have to meet.
- **N and O holding.** Under the overshoot, a stored pattern moves a single line by the same τ as under one turn. The one-turn model then sets the overshoot's single lines too, from 0.98659 (C2's pattern) up.
- **Q holding, and O not.** The pattern acts as a fixed current on the stuck junction, and its effect on τ shrinks under the overshoot: by about a third for columns and a half for rows. The overshoot's worst single line is then higher than N and O project.
  - **Neither:** the shifts change some other way, and the overshoot needs its own pattern model.
- **P holding.** The triples' pattern shifts carry over too, so the one-turn triple lines measured here also set the overshoot's.
- **R holding.** The column counting rule keeps its order under the overshoot. With OS-col, OP-full and OT-full, the method has a complete column rule on the full grid.
- **S holding.** A stiff partner still raises the row line under the overshoot.
- **T holding.** The overshoot touches only its line and leaves no target half-on, on every pattern tried.
- **U holding.** No overshoot line comes within 0.018 of the nominal τ on any pattern tried.
- **V holding.** The run reproduces the desk's overshoot lines, so the shifts are measured from the same base.
- **For a fab.** A static trim cannot cancel a shift that changes with the stored data. Whether a process can hold the margin the worst pattern leaves, and what any answer means for a built device, is Tom's reading. Nothing here is a device result.

## Not this file
- **No draws and no spread,** except the junctions a probe sets. Each probe moves only its targets' slip-last junctions.
- **Erase only.** There are no writes, and so nothing yet on the joint effects in writes or on laying correlation along rows.
- **Four lines.** Row 0 and column 6, plus two moved copies (row 8 and column 10). Joint lines only on column 6 and row 0. Part D uses row 0 and column 6 only.
- **One overshoot length,** 2.0 rad. The others are not tried here.
- **The model's terms** come from the first sweep alone. They are tested here and not refitted.
- **No J spread, no noise, no inertia, T = 0.** A turn is a ladder of static rests.
- **One point and one grid:** (0.817, 0.96), the 3×3 cell grid on the 12×12 torus.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Flagged for the desk's read-through
- **F1. Settings.** Setting(name, J, τ), with w and β at the library's defaults.
- **F2. Drives.** Rows turn by +t and columns by −t, as in erase_spec. Row 8 and column 10 are the moved copies.
- **F3. Places.**
  - Rows: own, right and left are x offsets of 0, +4 and −4 mod 12, and +4 and −4 are y offsets.
  - Columns: L is x − 4 and R is x + 4, and up and down are y + 4 and y − 4.
  - Every offset is relative to the target.
- **F4. The model.** Its terms are the fit's, rounded to 5 decimals. Its projections reproduce the first sweep's lines within 0.0002 (vectors V1 to V6 against 0.98517, 0.98339, 0.98514, 0.98130, 0.98227 and 0.98730).
- **F5. Starts.** Twists are summed in increasing (x, y) order. Buffers are a reading: a start built in another order differs in its last bits, while its energy matches to 1e-12. A probe whose start fails to rest is START-FAILED.
- **F6. Probes.** Only the target's fate decides a probe. The rest is checked against the pass rule and reported. A stray face is in neither the start set nor any of the nine cells.
- **F7. The bisection.** One widening at most, and five endings. At 0.960 a probe is the clean anchor's Setting, so NO-FLIP-LOW or REVERSED would contradict an asserted anchor.
- **F8. Scored levels.** These are the projection ± 0.0004 in float64, the projection being the model's five-decimal value as printed.
- **F9. Joint sweeps.** Every target is set to the same level, and a probe counts as held if any target holds.
- **F10. Row joint brackets.** RP-full, RP-none and RT-full run up to 0.998, and a row line may sit above that (NO-FLIP-HIGH). RP-low starts lower, at [0.975, 0.995], because its (6,0) single is 0.98083.
- **F11. Line 8.** Item R6 turns the grid's row y = 8. It has nothing to do with the standing line 8.
- **F12. Pace.** About 45,600 relaxations.
  - **The one-turn part,** as in draft 2: about 25,800.
    - Part A, 19 × 11 probes;
    - the repeat, 9 probes;
    - Parts B and C, 15 × 10 probes;
    - each probe takes 65 relaxations;
    - plus 25 anchors, the Letter 2 replays and the library check.
  - **Part D:** about 18,900.
    - 15 singles at about 7 probes each, if their scored probes end as called, and 11 if not;
    - 73 probes in its eight sweeps;
    - each probe takes 106 relaxations.
  - **The rest:** 18 overshoot anchors at 41 relaxations each, and OC2's replay.

  **Time.** At erase_spec's average pace (26,614.7 s for 138,551 relaxations, about 0.19 s each), that is about 2.4 hours. It is about 2.8 hours if every overshoot single misses its calls. Probes near a flip relax more slowly, and widenings are not counted, so allow up to about 5 hours. The cap is 6 hours.
- **F13. Comparisons.** Ranking, ties and no-flip directions are as in Comparing lines. A tie reads not scorable rather than a miss, because two lines within one step of each other cannot be put in order.
- **F14. NON-MONOTONE.** This checks every probe of an item or sweep against its final bracket, including the scored probes. It is reported, never scored.
- **F15. Run conditions.** Four thread counts set to 1 before NumPy, the machine held awake, and a 6-hour cap.
- **F16. R-low is a repeat.** Its pattern is the first sweep's "others-10" for (6,0), measured at 0.98067, so it cannot test the fit. R8 is the lowest row pattern the fit has not seen, and is scored in its place.
- **F17. The overshoot.** One turn, then t = 2π + k/10 up to k = 20, back down to k = 1, then 2π and the Return: 41 relaxations after the turn. The drive is not wrapped, and every relaxation starts from the previous end.
- **F18. Part D's singles.** Each has the same pattern, line and target as its Part A item or the repeat. Their scored probes sit at the overshoot projection ± 0.0010. The bisection starts from those two probes when both ended as called.
- **F19. The carry-over.**
  - The overshoot projection is the desk's full-grid overshoot line plus the item's one-turn shift from the model's full-grid projection.
  - O and Q use measured lines instead: this run's OS-col or OS-row, the Part A or repeat line, and the first sweep's full-grid single.
  - P uses this run's own one-turn and overshoot triple lines.
- **F20. Whole or partial.** A held target is WHOLE if all four of its faces are present. On the desk, every held cell under the overshoot was WHOLE and matched a freshly stored cell.
- **F21. An anchor is a pattern and a line.** Each prints its drive bonds before its energy check. T-full and RP-full share a start and turn different lines. A sweep borrows another anchor's stored cells and start, never its line.
- **F22. The overshoot anchors.** They carry the one-turn anchors' ends on through the overshoot, with every junction clean. The line is already erased, so each end must equal its one-turn end.
- **F23. Order.** Part D runs after Parts B and C. Within it, the full-grid repeats and pairs come first, then the singles, then the three triples. If the cap is reached, the triples are what is lost first.
- **F24. The line and target check.** Every probe, not only the anchors, prints its drive bonds and raised bonds before it runs. The file stops in Letter 1 if either is not its row of the table. Scored probes have no expected energy to fail against, so this is their only guard against a leftover line.

## Choices for Tom
1. **Items:** 19 (11 column, 8 row). Any can be cut, or added, before the seal.
2. **Margin:** ±0.0004, about 2.5 times the fit's worst error in sample.
3. **Readings:** 15 joint sweeps and 1 repeat. They are scored only through D to M as written.
4. **Where it runs.** It could run at the desk under a hashed log instead of going to Grok. Either way, the items stay blind until it runs: the desk has not probed any of them.
5. **Fresh draws on random patterns,** testing a pattern-aware spec, are left for a later letter, once the joint lines have a model.
6. **Part D's scope:** 15 singles, the three full-grid repeats, the two full-grid pairs and three triples.
   - If the run must be shorter, cut OT-none, OT-C3 and OT-C2 first, then the row singles.
   - Keep the column singles, OS-col, OT-full and OP-full. Together they are the column rule on one pattern.
7. **The overshoot length** is 2.0 rad, chosen by a logged rule (desk_overshoot20.zip). Changing to 1.5 before the seal is one constant (k up to 15) plus the pace.
8. **Tolerances:**
   - ±0.0010 for N, O and Q;
   - ±0.0015 for P;
   - 0.0003 for V;
   - 0.978 for U.
9. **Q is Elsa's addition:** the compressed carry-over, as a competing number. It can be cut.

## Changes from draft 1 (Pip's audit, Dec 1)
1. **D leaves out C9.** C9 is C2's symmetric copy on the same bracket, and a tie with it would have failed D.
2. **No-flip has a direction.** NO-FLIP-HIGH and NO-FLIP-LOW are scored by direction in D, G, H, I, J, L and M, so a line below 0.960 cannot score as a pass. REVERSED and START-FAILED are named too.
3. **"Below" has a tie rule.** Equal midpoints read not scorable (Comparing lines).
4. **J's threshold is 0.98389,** the full-grid row single plus 0.0005, and the gap from 0.98339 is reported.
5. **The Settings check and anchors are listed once,** in Letter 0.
6. **PATTERN_SWEEP.py (799c32a0…) is in the hash table.** The library check's files are no longer called provenance only.
7. **New definitions and flags:**
   - a stray face is defined;
   - a start that fails to rest is START-FAILED, and K now covers it;
   - MARKS_pattern_lines.md's short form of K includes index 0 and one zero mode;
   - every probe is checked against its final bracket and flagged NON-MONOTONE if it disagrees.
8. **Run conditions.** Threads are pinned, the machine is held awake, there is a 6-hour cap, and the pace note covers slow probes near a flip and widenings.
9. **erase_spec's draw 40 is no longer cited** for a second stiff cell on a row. DR8 is cited alone.
10. **P-W and T-W are added,** on (2,0), (2,8) and (10,4): the symmetric pattern the model puts lowest for the pair, at 0.97839 each. Statement M compares P-W with P-C3.
11. **R-low and RP-low are added.** Pip's lowest row pattern turns out to be in sample: it is the first sweep's "others-10" for (6,0), measured at 0.98067. So R-low is a repeat, read and not scored. R8 (0.98142), the lowest row pattern the fit has not seen, is scored instead. RP-low is the row pair on R-low's background.
12. **C11, (2,8) alone for (6,0),** tests down L against C6's up L. Both project to 0.98627.

## Changes from draft 2 (Dec 1)
1. **Why:** draft 2's sealed run stopped in Letter 0 on RP-full's anchor (outcome 9a55013a…2c28). No scored arm ran.
2. **An anchor is a pattern and a line.** T-full and RP-full share a start and turn different lines, and a sweep borrows another anchor's stored cells and start, never its line.
3. **Every anchor and every probe checks its line.**
   - Each prints its drive bonds before it runs, and every probe also prints its raised bonds.
   - The file stops if either is wrong: in Letter 0 for an anchor, in Letter 1 for a probe.
   - "Letter 1 stopped" is added to the INCONCLUSIVE conditions.
4. **Part D is added:** the overshoot erase (one turn, then 2π + 2.0 and back). It has:
   - 15 scored overshoot singles;
   - three full-grid repeats (OS-col, OS-row and OT-full);
   - the full-grid column and row pairs (OP-full and ORP-full);
   - three triples (OT-none, OT-C3 and OT-C2).
5. **The overshoot projection** carries each item's one-turn shift over unchanged, as a number. The compressed alternative is stated beside it.
6. **Statements N to V are added.** K and L now name their scope (Part A, the repeat and Parts B and C), which is what they covered in draft 2. Part D's probes are read by T, and its lines by U. A to M are otherwise unchanged.
7. **The 18 clean overshoot anchors are added.** The 25 one-turn anchors are unchanged, value for value.
8. **The code check, Letter 2 and Letter 3** take in Part D. The hash table adds the four overshoot desk zips.
9. **Flags F17 to F24 are added, and F12's pace is updated:** about 45,600 relaxations, about 2.4 hours, allowing up to about 5 hours under the 6-hour cap.
10. **Unchanged:** every one-turn arm (Part A, the repeat, Parts B and C), their brackets, calls, model and anchors.

## Still open
- **Marks:** Tom's block in MARKS_pattern_lines.md, and any reviewer's blind block. Tom's draft 2 marks (b3ba9c35…) can carry over for A to M; N to V are new.
- **The write spec,** and its joint effects along rows before any layout is chosen.
