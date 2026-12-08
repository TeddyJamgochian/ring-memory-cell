# PREDICTION — two-line writes among stored patterns on the anisotropic τ array (every vertical J at 0.795 of the horizontal): the writes with the least clean margin, two writes with the diagonal cells full, and line erases on four lines with every cell stored, at five sizes of spread (T = 0)

Final, for the seal (draft 2 with Tom's marks entered, Nov 24). Drafted by Elsa on Nov 24 at Tom's request, and revised the same day after the review of draft 1 (Settled since draft 1, at the end). Tom asked for three things in this letter:
- the survey's verdict recorded as written;
- at least one set of patterns with the diagonal cells full;
- the reversed turns tested, if the line erase stays in the design (it stays; Settled since draft 1, point 1).

It also takes Fable's notes on the survey: the edges are scanned in 0.001 steps, only the writes with the least margin are carried, the skew results are stated as measured, and the diagonal cells, which split_write and the first survey left empty, are filled.

The credit is blended: Tom's direction and coaching, the three changes above and the decisions on draft 1; Elsa's design and desk checks; Fable's notes on the survey; and the review of draft 1, which found the fault in I's not-scorable rule. It builds on split_write (seal 77aba00c…54bb, outcome d044afb2…15a8) and the v2 draw rule (78664457…4bc9). Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.

**The survey's verdict, as written.** The rule set before the survey ran, in the proposal Tom approved on Nov 24, was: if no ratio passes every pattern under every drive, this layout is finished. The drives were each line turned alone in the write sense (the row line Rln, the column line Cln) and the four writes. No ratio passed. Turned alone, the row line lost the whole row in pattern 1100 at every ratio from 0.780 to 0.810: cells (10,0), (6,0) and (2,0), all on the horizontal side. It also lost (10,0) in patterns 1101 and 1110 at every ratio except 0.795, and in 1111 at every ratio except 0.790 and 0.795 (CW_PATTERN_SURVEY.out). The column line alone never failed, and neither line alone failed with the test cell empty. **By that rule, this layout is finished, and nothing in this letter changes that verdict.**

This letter tests a narrower reading, which Tom chose after seeing the survey: a write always turns both lines, and no line is ever turned alone in the write sense. Because the reading was chosen after the result, what this letter finds holds only under it. The lone row line is not run again. Under the narrower reading it is never used, and the survey's result for it stands as recorded here.

**Where this comes from (desk checks, unsealed, clean rows at Jv/Jh = 0.795 unless stated).**
- **Patterns.** Every pattern stores the test cell T = (10,0). Each of its four line-mates, L = (6,0), R = (2,0), U = (10,4) and D = (10,8), is full (1) or empty (0), written LRUD. The four diagonal cells of the 3 × 3 grid, (2,4), (6,4), (2,8) and (6,8), are all empty (D0) or all full (D1). That gives 32 patterns. split_write and the first survey kept the diagonal cells empty. CW_PATTERN_SURVEY2.out and CW_EDGE_SCAN.out fill them.
- **Writes alone have a common window, 0.783 to 0.805.** With both lines turned, all four writes passed on all 32 patterns at every ratio tested from 0.783 to 0.805. Some write failed at 0.782, and some at 0.806.
  - Every ratio from 0.780 to 0.784 and from 0.806 to 0.810 was run in 0.001 steps, on every pattern and write (CW_EDGE_SCAN.out; with the diagonal cells empty, 0.780 and 0.810 come from CW_PATTERN_SURVEY.out).
  - Between those ranges, the steps were 0.005 with the diagonal cells empty (CW_PATTERN_SURVEY.out), and 0.785, 0.795 and 0.805 with them full (CW_PATTERN_SURVEY2.out).
  - The writes are W2, W6, W104 and W108.
- **How the clean writes fail.** Every failure lost exactly one stored cell, the cell just left of the written one: (10,0) for W2, (2,0) for W6, (6,4) for W104 and (6,8) for W108. Losses at the low edge were on the vertical side, and losses at the high edge on the horizontal side. No write was missed, and no failure added a stray face. The edges lie between the steps. At 0.795, the window reaches 1.5% to 1.6% of the ratio below and 1.3% to 1.4% above.
- **Margins by pattern** (CW_EDGE_SCAN.out, CW_PATTERN_SURVEY.out).
  - **Low edge.**
    - Failing from 0.782 down and passing at 0.783: W2 on 1000 and 1100, with the diagonal cells empty or full ((10,0) lost), and W6 on 0100 and 1100 with them empty ((2,0) lost).
    - Failing at 0.781 and 0.780: W6 on 0101, 0110, 1101 and 1110, empty.
    - Failing at 0.780 only: W6 on 0111 and 1111, empty; W104 on 0100 and 0110, and W108 on 0100 and 0101, full.
  - **High edge.**
    - Failing from 0.806 up and passing at 0.805: W6 on 0111 and 1111, empty ((2,0) lost).
    - Failing at 0.810 only: W6 on 0101, 0110, 1101 and 1110, empty.
  - Every other write passed at every ratio tested from 0.780 to 0.810. With the diagonal cells full, W6 never failed, and W2 failed at exactly the ratios and patterns where it failed with them empty. With the diagonal cells empty, W104 and W108 never failed.
- **The reversed lines.** Four lines were each turned alone the other way: row 0, column 10, row 4 and column 6. Each cleared every stored cell on its line and nothing else, in all 32 patterns at 0.795: 128 runs, all passing (CW_PATTERN_SURVEY2.out). The same 128 runs at 0.783 and at 0.805, the two ends of the write's window, also all passed: 256 runs (CW_ERASE_WINDOW.out, from the same script).
- **Skew** (CW_SKEW_CHECK.out). The check ran W2 at 0.795 on patterns 1100, 1000 and 1111, diagonal cells empty, with one line leading by 0.3, 0.6, 1.0, 1.5, 2.0, 3.0 or 6.3 rad. At 6.3 rad, one line finishes its turn before the other starts.
  - **Row line leading.** All three patterns passed up to 1.0 rad. Pattern 1100 lost (6,0) at 1.5 rad, and (6,0) and (10,0) at 2.0 and 3.0 rad, on the horizontal side. Patterns 1000 and 1111 passed up to 3.0 rad.
  - **Column line leading.** Patterns 1100 and 1000 passed up to 1.0 rad and lost (10,0) from 1.5 rad: on the horizontal side at 1.5 rad and on the vertical side at 2.0 and 3.0 rad. They lost it with (2,0) empty (1000) as well as full. Pattern 1111 passed up to 2.0 rad and lost (10,0) at 3.0 rad.
  - **At 6.3 rad, either line leading.** Pattern 1100 lost the whole row, 1000's write did not land, and 1111 passed.
  - **Reading the steps.** 1.0 rad is the largest lead tested at which every pattern passed, so the edge lies between 1.0 and 1.5 rad. At every lead and pattern tested, the row line leading passed wherever the column line leading passed.
- **At 0.795, every arm of this letter lands as named** (CW_PW_ANCHORS.out). All thirteen arms pass on the clean row. Every pass with a partner state comes back exactly: energies agree within 7e-13, and site phases within 3e-8 after one common shift.
  - LW1 and SKEW-C come back to the 1100 start, and HW1 to the 1111 start.
  - LW2, HW2 and SKEW-R come back to their own starts.
  - E-R0s comes back to G.

  The edges reproduce: at 0.782, LW1 and DW1 lose (10,0) and LW2 loses (2,0), all on the vertical side; at 0.783 all three pass. At 0.805, HW1 and HW2 pass; at 0.806 both lose (2,0) on the horizontal side.
- **A re-write turns the written cell's site once.** In a re-write the written cell is already full. The arm ends with net labels on the written cell's vertical pair, V(X,0) +1 and V(X,11) −1. That is a full turn of the cell's site phase, which leaves the state as it was. split_write's RW did the same (CW_PW_ANCHORS.out).
- **What spread did to split_write** (OUTCOME_split_write.md). split_write had five write arms: W, WN and RW, and the lone lines R and C. All five passed on 30, 27, 10, 3 and 1 of 30 draws at sizes 0.05, 0.1, 0.25, 0.5 and 1.0. At 0.1, every failed arm lost (6,0), the cell just left of the written one. At 0.25, 34 of the 55 failed write arms lost it, alone or with other cells. The line erase passed every draw through 0.5, and 23 of 30 at 1.0. The knob erase passed every draw at every size.
- **Half-bits** (OUTCOME_split_write.md). A half-bit is a strip of two faces beside one junction. In split_write, every stray face, every partial loss and every unfinished line erase was a half-bit. None came at sizes 0.05 to 0.25, including the flank rows at 0.25; they came at 0.5 and 1.0.

This letter asks how much spread the two-line write tolerates on the patterns where its clean margin is least, and on two with the diagonal cells full. It also asks how much spread the line erase tolerates with every cell of the grid stored. It reads, without scoring, what one line running 1.0 rad ahead of the other does under spread, in each order. T = 0. No noise, no time, no bias.

## Standing block
- This letter is written, saved and hashed before the script's first relaxation. The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No row, arm, rung or relaxation is dropped or rerun without being reported.
- Letters 0 and 1 run in order, and Letter 1 runs only if Letter 0 read as named. Letter 2 runs whatever Letter 1 shows. Letter 3 scores.
- The batch means (Letter 0) are printed and flushed to the log before any relaxation of any draw.
- Results are the classes, sets, energies and eigenvalues of static rests, the labels and crossings of each run, the pass counts, the per-bond J, τ and Ic, the per-junction numbers, and the return tests' two differences. No rate, lifetime, error rate or temperature scale is named, and no barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Code
**From the library.** The script imports one project file, SHAPE_LIB.py. It is checked against its full SHA-256 before anything runs and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From the library the script uses Setting, setting('tau', 0.94, 'all'), relax, index_zero, energy, dset, the label helpers and A0, as CW_PW_ANCHORS.py (6028fae2…420b) does. Each row's Setting is Setting(name, J = the row's per-bond J, τ = the row's per-bond τ), with w and β left at the library's defaults. A is passed to relax as its own argument. The library is not edited.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in the script header:**
- the row Settings and the scaled draws;
- the shift and the pattern starts;
- the drives and the turn, in both senses and skewed either way;
- the thirteen arms and their classes;
- g, the per-junction numbers and the side of each loss;
- partial cells, and the return test with its partners;
- the batch means and the score.

CW_PW_ANCHORS.py and the sealed split_write runner may be reused where the rule is the same. The runner's hash is printed beside this script's.

## Question
The array's vertical junctions are 0.795 of its horizontal ones, and a write always turns both lines. Does each write land only its cell and leave every other stored cell as it was? This is asked on the stored patterns where the write's clean margin is least, and on two patterns with the diagonal cells full. Does each line, turned alone the other way, clear its line and nothing else with every cell of the grid stored? At what size of spread does each stop holding in every draw? Do the failures follow the clean edges: the same cell lost, on the same side?

## Geometry, cells and lines
- Sites and faces are x + 12y. H(x,y) is bond 2(x + 12y) and V(x,y) is bond 2(x + 12y) + 1, so every odd bond is vertical. Indices are taken mod 12.
- **Cells.** A cell is the block of four faces around a site (X, Y), on a grid four sites apart (X in {2, 6, 10}, Y in {0, 4, 8}). Cell (X, Y)'s **left bond** is H(X − 1, Y) and its **right bond** is H(X, Y). Its **site bonds** are its left and right bonds and its **vertical pair** V(X, Y) and V(X, Y − 1). All nine cells are used:

| Cell | Role | Faces | Left | Right | Vertical pair |
|---|---|---|---|---|---|
| (10,0) | T, test cell | [9, 10, 141, 142] | 18 H(9,0) | 20 H(10,0) | 21 V(10,0), 285 V(10,11) |
| (6,0) | L | [5, 6, 137, 138] | 10 H(5,0) | 12 H(6,0) | 13 V(6,0), 277 V(6,11) |
| (2,0) | R | [1, 2, 133, 134] | 2 H(1,0) | 4 H(2,0) | 5 V(2,0), 269 V(2,11) |
| (10,4) | U | [45, 46, 57, 58] | 114 H(9,4) | 116 H(10,4) | 117 V(10,4), 93 V(10,3) |
| (10,8) | D | [93, 94, 105, 106] | 210 H(9,8) | 212 H(10,8) | 213 V(10,8), 189 V(10,7) |
| (2,4) | diagonal | [37, 38, 49, 50] | 98 H(1,4) | 100 H(2,4) | 101 V(2,4), 77 V(2,3) |
| (6,4) | diagonal | [41, 42, 53, 54] | 106 H(5,4) | 108 H(6,4) | 109 V(6,4), 85 V(6,3) |
| (2,8) | diagonal | [85, 86, 97, 98] | 194 H(1,8) | 196 H(2,8) | 197 V(2,8), 173 V(2,7) |
| (6,8) | diagonal | [89, 90, 101, 102] | 202 H(5,8) | 204 H(6,8) | 205 V(6,8), 181 V(6,7) |

- **Lines.** A row line turns the left bonds of the three cells on its row. A column line turns the right bonds of the three cells in its column. Five lines are used:
  - row 0: bonds 2, 10 and 18;
  - row 4: bonds 98, 106 and 114;
  - column 2: bonds 4, 100 and 196;
  - column 6: bonds 12, 108 and 204;
  - column 10: bonds 20, 116 and 212.
- **Senses.** **Forward** (the write sense) turns a row line's bonds by −t and a column line's by +t. **Reversed** (the erase sense) is the opposite.
- **Drives.**

| Drive | Lines turned | Sense | Effect when it works |
|---|---|---|---|
| **W2** | row 0 and column 2 | forward | writes (2,0) |
| **W6** | row 0 and column 6 | forward | writes (6,0) |
| **W104** | row 4 and column 10 | forward | writes (10,4) |
| **ER0** | row 0 alone | reversed | clears (2,0), (6,0) and (10,0) |
| **EC10** | column 10 alone | reversed | clears (10,0), (10,4) and (10,8) |
| **ER4** | row 4 alone | reversed | clears (2,4), (6,4) and (10,4) |
| **EC6** | column 6 alone | reversed | clears (6,0), (6,4) and (6,8) |
| **W2, row leading** | row 0 and column 2, the row line 1.0 rad ahead | forward | writes (2,0) (a reading) |
| **W2, column leading** | row 0 and column 2, the column line 1.0 rad ahead | forward | writes (2,0) (a reading) |

- **Half-selected cells.** In a write, the other cells on the driven row are reached by the row line only, and the other cells in the driven column by the column line only.
- **The cell just left** of a written cell (X, Y) is (X − 4, Y), mod 12: (10,0) for W2, (2,0) for W6 and (6,4) for W104.
- **The shift.** Moving a state by (dx, dy) takes the phase at site x + 12y to site ((x + dx) mod 12) + 12((y + dy) mod 12). Only dx in {−8, −4, 0} and dy in {0, 4, 8} are used. A0 (A0[V(x,y)] = πx, every other A0 zero) is unchanged up to whole turns by an even dx and by any dy, and even shifts keep the ground's chirality.
- Letter 0 prints the head and tail sites and the names of the 36 site bonds in the table and the fifteen line bonds, and confirms them. Any miss stops the file.

## The rows' Settings
- **Anisotropic at 0.795.** The row's J on every horizontal bond, and 0.795 times the row's J on every vertical bond; τ as the row's own. On a clean row, J = 1 and τ = 0.94 before the factor.
- **Clean edge rows** are built the same way at ratios 0.782, 0.783, 0.805 and 0.806.

## One turn
**A turn** of a drive, from a start:
1. For each rung t = k/10, k = 1, 2, …, 62 (Python float division), then t = 2π (2 × math.pi), relax with A = A0, each driven bond's A moved by −t or +t as its line and sense give. Each relaxation starts from the previous end.
2. **Return:** relax with A = A0.

At t = 2π every offset equals A0 up to a full turn, so the Return is the record's return to A0. The turn is slow going forward and instant coming back, as in split_write.

**A skewed turn** (SKEW-R, SKEW-C) has 73 rungs. Let t_k = k/10 for k = 1 to 62, t_63 = 2π, t_k = 2π for k > 63 and t_k = 0 for k ≤ 0. At rung j (j = 1 to 73), the leading line's offset is t_j and the lagging line's is t_(j−10). Then the Return at A0. The leading line runs the turn's rungs and holds at 2π. The lagging line runs the same rungs ten rungs later, so both end at 2π. In SKEW-R the row line leads; in SKEW-C the column line leads. Each rung is named by its two offsets, row|column: for example 1.5|0.5 in SKEW-R and 0.5|1.5 in SKEW-C.

Every relaxation is SHAPE_LIB's relax under the stated Setting: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000. dset and labels use A0.
- **A run's net labels** are the sum of its relaxations' labels.
- **Its crossings** are every relaxation's nonzero labels, listed by rung, so a pair that cancels is listed.
- Every χ change must equal the sum of its labels; a run whose χ-sum fails is marked unusable.

**Recorded at the end of each run:**
- E, set, index, zero modes and λ1, from index_zero under the row's Setting;
- the net labels, the crossings, the number of crossings and of bonds whose crossings cancel;
- the faces added and lost against the start;
- the class and the verdict.

Every arm records the set at the end of every relaxation, the Return included.

## Starts
**On each clean row,** from the row's own rested arrays, as CW_PW_ANCHORS.py builds them:
- **P3:** PARKED_3x2_t060.npy relaxed under the row's Setting. It must rest as [8, 9, 10, 140, 141, 142], index 0, one zero mode, no labels. It is used only to make X.
- **G (ground):** GROUND_chiralA_H05.npy relaxed likewise. It must rest as [], index 0, one zero mode, no labels.
- **X (X0 at (10,0)):** from the row's rested P3, the side tilt (a copy of A0 with A[16] = A0[16] + π), relaxed, then relaxed under A0. It must rest as [9, 10, 141, 142], index 0, one zero mode. The tilt step's labels are expected to be H(8,0) −1, and the A0 step's none.
- **A pattern start** is named by its diagonal mode and its LRUD bits, as in "D0 1000". Its cells are T, the line-mates whose bit is 1, and, in D1, the four diagonal cells. The start is the relaxation of G + Σ (shift(X) − shift(G)) over its cells. Each shift moves site (10,0) to that cell's site (dx = X − 10, dy = Y), so T's term is X − G. It must rest as the union of its cells' faces, index 0, one zero mode, no labels.

Seven pattern starts are used: D0 1000, D0 1100, D0 0111, D0 1111, D1 1000, D1 0100 and D1 1111. The edge rows build only those their arms and partners need.

**On each draw:** G is GROUND_chiralA_H05.npy relaxed under the draw's Setting. Each of the seven pattern starts is the clean main row's rested start relaxed under the draw's Setting. Each must rest with its set, index 0 and one zero mode, and its settle labels are recorded. P3 and X are not made on the draws.

On the clean rows every start must rest as named, or the file stops in Letter 0. A draw any of whose eight starts fails is reported with what it became and left out of that size's scored set.

## The arms
| Arm | Start | Drive | Passes if the end set is |
|---|---|---|---|
| **LW1** (low edge) | D0 1000 | W2 | the start's set plus (2,0)'s faces (D0 1100's set) |
| **LW2** (low edge, re-write) | D0 1100 | W6 | the start's set |
| **HW1** (high edge) | D0 0111 | W6 | the start's set plus (6,0)'s faces (D0 1111's set) |
| **HW2** (high edge, re-write) | D0 1111 | W6 | the start's set |
| **DW1** (diagonals full, written column) | D1 1000 | W2 | the start's set plus (2,0)'s faces |
| **DW2** (diagonals full, written row) | D1 0100 | W104 | the start's set plus (10,4)'s faces |
| **E-R0** | D1 1111 | ER0 | the start's set minus row 0's cells |
| **E-C10** | D1 1111 | EC10 | the start's set minus column 10's cells |
| **E-R4** | D1 1111 | ER4 | the start's set minus row 4's cells |
| **E-C6** | D1 1111 | EC6 | the start's set minus column 6's cells |
| **E-R0s** | D0 1100 | ER0 | [] |
| **SKEW-R** (reading) | D0 1100 | W2, the row line leading by 1.0 rad | the start's set |
| **SKEW-C** (reading) | D0 1000 | W2, the column line leading by 1.0 rad | the start's set plus (2,0)'s faces (D0 1100's set) |

Every pass also needs the end at index 0 with one zero mode, no cap hit and a usable χ-sum. Labels never decide a pass.

The **write** is the six arms LW1, LW2, HW1, HW2, DW1 and DW2. The **line erase** is the five arms E-R0, E-C10, E-R4, E-C6 and E-R0s. A draw **passes the write** if all six write arms pass, and **passes the line erase** if all five erase arms pass. SKEW-R and SKEW-C are readings: they are reported like arms and scored nowhere.

**Why these.**
- LW1 and LW2 are two of the four writes that fail at 0.782 with the diagonal cells empty: one writes an empty cell and one re-writes a full one. HW1 and HW2 are the two writes that fail at 0.806, one of each kind.
- DW1 is LW1 with the diagonal cells full. Two of them, (2,4) and (2,8), are then stored cells on the written column.
- DW2 writes the middle row with the diagonal cells full, so two stored cells, (2,4) and (6,4), are on the written row, and T is in the written column.
- The four line erases start with every cell of the grid stored. E-R0s clears row 0 from the pattern on which the lone row line lost the row.
- SKEW-R and SKEW-C read what the narrower reading costs: the two lines must overlap in time. On the clean row, W2 on 1100 broke between 1.0 and 1.5 rad of lead with either line first, and with the column line first 1000 broke from 1.5 rad too. SKEW-R runs the row-first case on 1100, and SKEW-C the column-first case on 1000, each at 1.0 rad, the largest lead that passed every pattern tested.

**Stray faces and partial cells.**
- **A stray face** is a face at the end that is not in the start's set and, for a write arm, not among the written cell's faces.
- **A partial cell** is one of the nine cells with one, two or three of its four faces in the end set.

**A failed arm is classed,** by the first class that applies:
1. **Unclassified:** a cap is hit, the end is at index ≥ 1 or has a second zero mode, or the run is unusable.
2. **Lost:** a face that is in both the start's set and the arm's pass set is missing.
3. **Missed:** LW1, HW1, DW1, DW2 or SKEW-C, the arms that write an empty cell, does not end with all four of the written cell's faces.
4. **Not erased:** an erase arm ends with a face of a cell it should clear.
5. **Stray:** the end has a stray face.

For every run, whatever its class, these are listed: the faces added and lost, the lost cells, the written cell if missed, the cells not erased, the partial cells and the stray faces.

## Rows
- **Clean main (0.795):** all thirteen arms. The reproduction check and readings. Never scored.
- **Clean edges:** LW1, LW2 and DW1 at 0.782 and 0.783, and HW1 and HW2 at 0.805 and 0.806. Each edge row builds P3, G and X, and the starts its arms and partners need. Asserted, never scored.
- **Draws.** Five sizes of spread, s = 0.05, 0.1, 0.15, 0.25 and 0.5, with 30 draws each, all thirteen arms at 0.795.
  - Draw k, for k = 0 to 29, takes numpy.random.default_rng(seed("patternwrite:" + str(k))), drawing ξ = standard_normal(288) and then η = standard_normal(288).
  - At size s: J_b = 1 + 0.05 s ξ_b, clipped to [0.5, 1.5], then times 0.795 on every vertical bond; τ_b = 0.94 + 0.03 s η_b, clipped to [0.80, 0.99]. At s = 1.0 this would be v2's draw rule with the vertical factor.
  - The same ξ and η serve every size, so a draw index is one pattern of disorder at every size.
  - The clip count is printed per size.

## Seeds
- HASH is this file's SHA-256, in lowercase hex. seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- The only labels are "patternwrite:0" to "patternwrite:29". No other seed may be used: no registry seed, no earlier letter's hash, and no desk-check string. These labels are new; none has been used.

## g(τ), the per-junction numbers, the side of a loss and the return test
TH = numpy.linspace(0, π, 400001). g(τ) is the largest value of sin(TH)/sqrt(1 − τ sin²(TH/2)) over TH, as in pi_forecast. Ic = J g(τ), with J including the vertical factor.

**Per-junction numbers.** For a cell (X, Y), let **Vbar** be the mean Ic of its vertical pair. Then **v_L** = Vbar / Ic of its left bond, and **v_R** = Vbar / Ic of its right bond. Both equal 0.795 on the clean row. In a write arm or a skewed arm, a half-selected cell's **turned number** is v_L if the cell is on the driven row and v_R if it is in the driven column.

**The side of a loss.** It is read for every cell, in any arm, whose four faces are all in the start's set and in the arm's pass set but not all in its end set. The rule is split_write's:
- **The loss rung** is the first rung, the Return included, at the end of which none of the cell's four faces is in the set.
- **The bonds that count** are the cell's four site bonds that have crossed at least once on any rung up to and including the loss rung, whether or not their crossings later cancel.
- **The side.** If both bonds of the vertical pair count and not both horizontal bonds, the loss is on the **vertical side**. If both horizontal bonds count and not both vertical bonds, it is on the **horizontal side**. Anything else, or no loss rung, is **other**.

On the clean rows the vertical side is the low-ratio failure and the horizontal side the high-ratio one. The edge rows run the rule on both sides (CW_PW_ANCHORS.out, CW_SIDE_RULE_CHECK.out).

**The return test.** Each passing arm that has a partner is compared with it:
- LW1 and SKEW-C with the D0 1100 start, and HW1 with the D0 1111 start;
- LW2, HW2 and SKEW-R each with its own start;
- E-R0s with G.

DW1, DW2 and the other four erase arms have no partner. Two numbers are reported:
- the end energy minus the partner's;
- the largest site-phase difference after removing one common shift, with site 0 as the anchor and each difference wrapped into (−π, π].

A pass **comes back exactly** if the first is within 1e-9 and the second within 1e-6. At T = 0 a pass that comes back exactly would come back the same way every time. The test also sees changes the set cannot show, such as a winding around the torus (CW_RETURN_CHECK.out).

## Letter 0: inputs and checks
Expected hashes:
```
drawing_card_v2.py                  9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SHAPE_LIB.py                        1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                  235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
CRITERIA_plain_ffxy.md              8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828
PREDICTION_uniform_array_v2.md      78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9
PREDICTION_split_write.md           77aba00c1aa10373554a1a41616b660b7d8ba9b4a6a7de92c68483a89c3654bb
OUTCOME_split_write.md              d044afb28d569564727e68776d41600edd310582e6f68bbcb1f2fbcb47f915a8
CW_PW_ANCHORS.py                    a839049e05ab19b727ef5b29c97c56085f2e5870f6b5663729f2063feb7a4402
CW_PW_ANCHORS.out                   b6bd96f4c1988fd8ef69497cddd72e9f133e5104dce992c77d06c764530b8de4
CW_EDGE_SCAN.py                     310f83ecf03ad0d91ddda7ee2cc228b6a10d08890a30060e445d0ff69649e5a3
CW_EDGE_SCAN.out                    fe0f4ef0870ec73a221b0df40aa2d05fa51b20e825d38b47dbd8a43541abbac7
CW_PATTERN_SURVEY.py                58033753f16f9b5b45c5044e74fc2c5f1cf2bf8b433aa8898f9191f01ece7f91
CW_PATTERN_SURVEY.out               833055098110087e9fca745a03f332b64434a7edce771064d148b8c57a976d01
CW_PATTERN_SURVEY2.py               932755d72057baeca4dc5f478a120e2a7f3ba125ea99b6eaa06d5cc51fa2b653
CW_PATTERN_SURVEY2.out              246ea644667e0af938ca34f5e19709de9977199b96e4499456b43c12785035ed
CW_ERASE_WINDOW.out                 596eab4b7590d548c8e43f388d507b85a4e66a5357011f80892816d863f0ffec
CW_SKEW_CHECK.py                    86d84b019aa09017083d5bf122663d08743ec8b54bce3c2fef3a0dcb71d8b1f9
CW_SKEW_CHECK.out                   aeecefbcfc893b48e28fd5f0ab2e5e6a81246b0d2e437d28341f8628346938d6
CW_SIDE_RULE_CHECK.py               68c3be1d04f667b19ea391d4a54159a0d9461940d273a757ad9f0e874af75762
CW_SIDE_RULE_CHECK.out              768d0604d730fc8b959267702cd45abb297b4b7fb535a42a7e26f5b769623996
CW_RETURN_CHECK.py                  e94edcd33fa3ab2f419428f7e24d245f78a968a27b408f28c42320e8252868db
CW_RETURN_CHECK.out                 010ddbed119bc3768210288d5e08f575a6669eb9a40381bed5cf621d87692af7
CW_CYCLE_CHECK.py                   26cccd9a68bbb3d82da5dcb0145ad9835757904da54c35844ef3a4ad346ad2c1
CW_CYCLE_CHECK.out                  cc29586b703c9727414df2ce52ba1a089c242c6463e9aadc04286d6132a76fcc
GROUND_chiralA_H05.npy (ground)     file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                    buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **Hashes.** All are checked before anything runs, SHAPE_LIB.py against the full hash; any miss stops the file. Earlier files are hashed for provenance only; nothing is read from them at run time. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **Bond names,** as in the cell table and the line list.
- **Settings.** A Setting built the same way with no vertical factor must equal setting('tau', 0.94, 'all') in J, w, τ and β. It must also give the clean ground's E −1138.056800749073 within 1e-9. Print J on bonds 18, 20, 21 and 285 in the clean main Setting: 1, 1, 0.795 and 0.795.
- **Clean starts,** each within 1e-9, each with the set, index, zero modes and labels named under Starts, as in CW_PW_ANCHORS.out:

| Row | P3 | G | X |
|---|---|---|---|
| 0.795 | −1017.682232502248 | −1022.481441756397 | −1018.876128961566 |
| 0.782 | −1010.469943830565 | −1015.233546984868 | −1011.660934975386 |
| 0.783 | −1011.024341978754 | −1015.790692207172 | −1012.215548057409 |
| 0.805 | −1023.237596748706 | −1028.064039821819 | −1024.433887558110 |
| 0.806 | −1023.793484927478 | −1028.622643975893 | −1024.990022574412 |

| Row | Start | E |
|---|---|---|
| 0.795 | D0 1000 | −1015.478772492410 |
| 0.795 | D0 1100 | −1012.289362594310 |
| 0.795 | D0 0111 | −1008.559544123128 |
| 0.795 | D0 1111 | −1005.320141748689 |
| 0.795 | D1 1000 | −1001.729468534833 |
| 0.795 | D1 0100 | −1001.729468534834 |
| 0.795 | D1 1111 | −992.481410891118 |
| 0.782 | D0 1000 | −1008.298525662104 |
| 0.782 | D0 1100 | −1005.146440044606 |
| 0.782 | D1 1000 | −994.672959412957 |
| 0.783 | D0 1000 | −1008.850433226647 |
| 0.783 | D0 1100 | −1005.695458219165 |
| 0.783 | D1 1000 | −995.215271959290 |
| 0.805 | D0 0111 | −1014.048912067587 |
| 0.805 | D0 1111 | −1010.780625398667 |
| 0.806 | D0 0111 | −1014.598257543857 |
| 0.806 | D0 1111 | −1011.327099544446 |

- **Reproduction (asserted), clean main row (0.795),** as in CW_PW_ANCHORS.out. Every arm passes and ends at index 0 with one zero mode. End energies are within 1e-9. Net labels are exactly:

| Arm | End E | Net labels |
|---|---|---|
| LW1 | −1012.289362594310 | H(1,0) −1, H(2,0) +1 |
| LW2 | −1012.289362594310 | H(5,0) −1, H(6,0) +1, V(6,0) +1, V(6,11) −1 |
| HW1 | −1005.320141748689 | H(5,0) −1, H(6,0) +1 |
| HW2 | −1005.320141748689 | H(5,0) −1, H(6,0) +1, V(6,0) +1, V(6,11) −1 |
| DW1 | −998.717512778555 | H(1,0) −1, H(2,0) +1 |
| DW2 | −998.579478456250 | H(9,4) −1, H(10,4) +1 |
| E-R0 | −1002.289534679144 | H(1,0) +1, H(2,0) −1, H(5,0) +1, H(6,0) −1, H(9,0) +1, H(10,0) −1 |
| E-C10 | −1002.006991675266 | H(9,0) +1, H(10,0) −1, H(9,4) +1, H(10,4) −1, H(9,8) +1, H(10,8) −1 |
| E-R4 | −1002.289534679144 | H(1,4) +1, H(2,4) −1, H(5,4) +1, H(6,4) −1, H(9,4) +1, H(10,4) −1 |
| E-C6 | −1002.006991675265 | H(5,0) +1, H(6,0) −1, H(5,4) +1, H(6,4) −1, H(5,8) +1, H(6,8) −1 |
| E-R0s | −1022.481441756397 | as E-R0 |
| SKEW-R | −1012.289362594310 | H(1,0) −1, H(2,0) +1, V(2,0) +1, V(2,11) −1 |
| SKEW-C | −1012.289362594310 | H(1,0) −1, H(2,0) +1 |

- **Edge rows (asserted),** as in CW_PW_ANCHORS.out. Every end is at index 0 with one zero mode, with no missed write, no stray face and no partial cell. End energies are within 1e-9, and net labels are exact.
  - **0.782.** LW1 fails, class Lost: it loses (10,0) on the vertical side, loss rung 2.1, the bonds that count V(10,0) and V(10,11). It ends [1, 2, 5, 6, 133, 134, 137, 138], E −1008.298525662104, net labels H(1,0) −1, H(2,0) +1, V(10,0) +1, V(10,11) −1.
  - **0.782.** LW2 fails, class Lost: it loses (2,0) on the vertical side, loss rung 2.1, the bonds that count V(2,0) and V(2,11). It ends [5, 6, 9, 10, 137, 138, 141, 142], E −1008.298525662104, net labels V(2,0) +1, H(5,0) −1, H(6,0) +1, V(6,0) +1, V(2,11) −1, V(6,11) −1.
  - **0.782.** DW1 fails, class Lost: it loses (10,0) on the vertical side, loss rung 2.0, the bonds that count V(10,0) and V(10,11). It ends [1, 2, 5, 6, 37, 38, 41, 42, 49, 50, 53, 54, 85, 86, 89, 90, 97, 98, 101, 102, 133, 134, 137, 138], its start minus (10,0) plus (2,0), E −994.942651016719, net labels H(1,0) −1, H(2,0) +1, V(10,0) +1, V(10,11) −1.
  - **0.783.** LW1, LW2 and DW1 pass, with E −1005.695458219165, −1005.695458219165 and −992.231783705163, and net labels as on the main row.
  - **0.805.** HW1 and HW2 pass, with E −1010.780625398668 and −1010.780625398667, and net labels as on the main row.
  - **0.806.** HW1 fails, class Lost: it loses (2,0) on the horizontal side, loss rung 2.0, the bonds that count H(1,0) and H(2,0). It ends [5, 6, 9, 10, 45, 46, 57, 58, 93, 94, 105, 106, 137, 138, 141, 142], E −1014.598257543857, net labels H(1,0) +1, H(2,0) −1, H(5,0) −1, H(6,0) +1.
  - **0.806.** HW2 fails the same way, with the same end and E. Its net labels are those plus V(6,0) +1 and V(6,11) −1.
- **Return checks (asserted).** On the clean main row every partnered arm comes back exactly, as in CW_PW_ANCHORS.out: LW1 and SKEW-C to D0 1100, HW1 to D0 1111, LW2, HW2 and SKEW-R to their own starts, and E-R0s to G. On the edge rows every passing partnered arm comes back exactly: LW1 and LW2 at 0.783, and HW1 and HW2 at 0.805.
- Any mismatch on a clean row stops the file. Each end's E is printed beside CW_PW_ANCHORS.out.
- **Crossings (a reading).** Every clean arm's crossings by rung are printed beside CW_PW_ANCHORS.out, with any difference reported.
- **g.** g(0.94) must be 1.6064915440790137 within 1e-9.
- **Seeds and draws.** Print seed("patternwrite:0") and seed("patternwrite:29"), the first three ξ and η of draw 0, and the clip count per size.
- **Batch means, before any draw is relaxed.** Per size, print the mean J and τ over the fifteen line bonds and over the eighteen vertical site bonds in the cell table, beside the mean over all 288 bonds. Flush the log.
- **The script's SHA-256** is printed.

## Letter 1
Run in order, flushing after each row:
1. the Settings check;
2. the clean main row;
3. the clean edge rows: 0.782, 0.783, 0.805, then 0.806;
4. the draws by size, 0.05, 0.1, 0.15, 0.25 and 0.5, each size's draws 0 to 29 in order.

For each row, report the starts. For each arm, report:
- the verdict, class, added and lost faces, lost cells, missed cell, cells not erased, partial cells and stray faces;
- E, index, zero modes, net labels, crossings by rung and crossing counts;
- for each lost cell, its side, loss rung and the bonds that count;
- for each passing arm with a partner, its return test.

## Letter 2: code checks
- **Replay.** For draws 0 and 29 at sizes 0.05 and 0.5, rebuild the eight starts (buffer hashes must match) and rerun LW1, HW1 and E-R0. Every E, set, net label and crossing must match exactly. Print the end's buffer hash from both runs. If a draw is not counted in its size's scored set, replay its G settle instead.
- **Draws.** Rebuild draws 0 and 29 from fresh generators at sizes 0.05 and 0.5. J and τ must match exactly.

## Letter 3: score and priors
**The scored set** of a size is its draws whose eight starts formed. Report its size, the draws left out and what they became. The clean rows are never in it.

**The file is INCONCLUSIVE** if Letter 0 stopped, any replay in Letter 2 does not match, or any size's scored set has fewer than 20 draws. Otherwise it is READ.

**Reported:**
- per size: the scored-set size, and the number of draws passing each arm, the write, the line erase, SKEW-R and SKEW-C;
- the largest size at which every scored draw passes the write, and the same for the line erase;
- every failed arm, with its class, faces, cells, net labels and crossings;
- for every lost cell in any arm: the cell and the arm; the side of the loss, with its loss rung and the site bonds that count; v_L and v_R; and the J, τ and Ic of its four site bonds;
- per size, the smallest and largest turned number among half-selected stored cells that kept their bits in the write arms, and among those that lost them, split by side;
- per draw index, the sizes at which it passes the write;
- per size, the number of passing partnered arms that come back exactly, and every one that does not, with both of its numbers.

**Priors (no weight; each scored hit or miss).**

Tom's, set before the seal. Tom marks each statement below true or false. A statement marked true is a hit if it holds, and one marked false is a hit if it does not. A statement that reads not scorable is reported as not scorable, neither hit nor miss.
- A. At size 0.05, every scored draw passes the write.
- B. At size 0.1, every scored draw passes the write.
- C. At size 0.25, at least half the scored draws pass the write.
- D. Full diagonal cells cost the low-edge write nothing: at every size, DW1 passes on at least as many scored draws as LW1.
- E. At every size, every scored draw passes the line erase.
- F. At sizes 0.05 and 0.1, every write arm that fails loses the cell just left of the written one, and no other cell.
- G. No half-bits below 0.5: at sizes 0.05, 0.1, 0.15 and 0.25, no write arm of any scored draw ends with a stray face or a partial cell.
- H. The number of scored draws passing the write never rises with size.
- I. Losses follow the clean edges: in LW1, LW2 and DW1 more cells are lost on the vertical side than on the horizontal, and in HW1 and HW2 more on the horizontal side than on the vertical.
- J. The widest clean margin fails least: summed over the five sizes, DW2 fails on no more scored draws than any other write arm.

**How each is read, fixed before the seal:**
- **A, B.** Holds if every scored draw at that size passes all six write arms. Any failing draw makes the statement not hold, and the draws and arms are listed.
- **C.** Holds if, at size 0.25, the number of scored draws passing all six write arms is at least half the scored set. The count is reported.
- **D.** Holds if, at each of the five sizes, the number of scored draws on which DW1 passes is at least the number on which LW1 passes. The counts are reported, with the draws on which one of the two passes and the other fails.
- **E.** Holds if every scored draw at every size passes all five erase arms. Any failure makes E not hold, and the runs are listed with their classes.
- **F.** This is read over every failed write arm at sizes 0.05 and 0.1. It holds if each one's lost cells are exactly one cell, the cell just left of the written one: (10,0) for LW1 and DW1, (2,0) for LW2, HW1 and HW2, and (6,4) for DW2. A failed arm with no lost cell, or with any other lost cell, makes F not hold, and the runs are listed. If no write arm fails at those sizes, F reads not scorable.
- **G.** Holds if no write arm of any scored draw at sizes 0.05, 0.1, 0.15 and 0.25 ends with a stray face or a partial cell. Any such run makes G not hold, and the runs are listed with their faces.
- **H.** Holds if the counts satisfy: count at 0.05 ≥ at 0.1 ≥ at 0.15 ≥ at 0.25 ≥ at 0.5. The counts are reported.
- **I.** This is read over every cell lost in a write arm at every size, in two groups: the low-edge group (LW1, LW2 and DW1) and the high-edge group (HW1 and HW2). It holds if, in the low-edge group, the losses on the vertical side outnumber those on the horizontal side, and, in the high-edge group, the losses on the horizontal side outnumber those on the vertical side. Losses read as other count on neither side. Zero counts as a number: a group whose side losses are all on its own side, with none on the other, meets its half. The counts are reported by arm and side. I reads not scorable only if a group has no loss on either side, that is, if it loses no cell or every loss in it reads as other.
- **J.** For each write arm, count its failures over the five sizes' scored draws. Holds if DW2's count is no larger than each of the other five arms' counts. The six counts are reported. If no write arm fails at any size, J reads not scorable.

Tom's marks, set before the seal:

| A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|
| T | T | T | T | T | T | T | T | T | T |

Other priors (by name), each a separate block under its giver's name, set before the seal and scored the same way. A reviewer's block, if given, is written blind and added here before the seal.

**Readings, not scored:**
- the clean rows' arms and crossings;
- every arm's crossings by rung, with per arm the number of crossings and of bonds whose crossings cancel;
- which cells are lost, in which arms, and on which side, with their loss rungs;
- v_L and v_R of every half-selected stored cell, kept or lost, and the turned numbers' kept and lost ranges by side;
- for horizontal-side losses, v_L and v_R read together, since the untouched horizontal bond is in that race too;
- whether every written cell landed in LW1, HW1, DW1, DW2 and SKEW-C, by size;
- the net labels of every passing write arm and skewed arm. Expected: the written cell's pair, H(X − 1, Y) −1 and H(X, Y) +1, plus, for a re-write, the site turn of the written cell's vertical pair;
- SKEW-R and SKEW-C: passes, losses, sides and return tests by size, and the draws on which one passes and the other fails;
- the return test of every passing partnered arm;
- partial cells and stray faces, per arm and size;
- per size, the clip count and the batch means.

## What each answer means (named before the run)
- **A, B or C holding.** At that size of spread, on this model at Jv/Jh = 0.795, each of the six two-line writes lands its cell and leaves every other stored cell as it was. That holds on the patterns where the clean margin is least, and on two with the diagonal cells full: the half-select property under the narrower reading. **Missing:** at that size, some write costs a stored cell, misses or adds faces; the classes and cells say which.
- **D holding.** Filling the diagonal cells did not cost the low-edge write a draw at any size tested. **Missing:** with the diagonal cells full, the same write failed on more draws at some size. The lost cells say whether the extra failures were the stored cells on the written column or the cell just left.
- **E holding.** Each of the four lines, turned alone the other way, cleared its own line and nothing else on every draw through size 0.5, with every cell of the grid stored. Row 0's line did the same with only its own row stored. Together with the write, the two line senses alone would then write single cells and clear whole lines, with no J knob.
- **F holding.** At small spread the write fails only where the clean edges say it fails: the cell just left of the written one. **Missing:** small spread already opens other ways to fail.
- **G holding.** Below size 0.5, a write gains or loses whole cells only.
- **H.** Whether more spread only ever costs passes.
- **I holding.** The side of each loss follows its pattern's clean edge, as if spread moved each cell's ratio. **Missing:** the side does not follow the clean edge, so the clean margin alone does not say how a pattern fails under spread.
- **J holding.** The write with the widest clean margin also failed least often under spread. **Missing:** a wider clean margin did not buy fewer failures. DW2 has three stored half-selected cells, and the number of stored cells on the driven lines may matter as much.
- **SKEW-R and SKEW-C (readings, not scored).** Whether a 1.0 rad lead, which passes on the clean row in both orders, still passes under spread, in each order. A device that cannot fix which line fires first would carry the weaker of the two.
- **None of these answers bears on the survey's verdict.** By the rule set before the survey, the layout as first stated is finished. These answers say only how the narrower reading fares under spread. The narrower reading was chosen after the survey's result.
- The largest size at which every scored draw passes each part is the tolerance this design asks for, read as a count. Every one of 30 draws passing does not show that no draw at that size could fail. A miss on any statement names the draws. Whether a real process meets that tolerance, and what any answer means for a built device, is Tom's reading after the run. Nothing here is a device result.

## Not this file
- No noise, inertia, read current or time. A turn is a ladder of static rests, a T = 0 stand-in for a slow full turn.
- **The turn is slow going forward and instant coming back.** The Return jumps from a whole turn to A0. A slow return is a turn in the erase sense, and on the clean row it erased every bit on the returning lines (CW_CYCLE_CHECK.out, from split_write). How a device would make the forward turn slow and the way back instant is outside this file.
- One ratio on the draws (0.795). The edge rows are clean only. There are no flank rows.
- Six writes chosen by clean margin, not all 32 patterns. Two lines are skewed only in the readings SKEW-R and SKEW-C, at one lead (1.0 rad).
- No line turned alone in the write sense. No knob erase: it passed every draw at every size in split_write and is not retested.
- No read, no sequence of writes, and no write after an erase.
- No J knob during a turn. No tilt except the side tilt that makes X. No nudge. No conversions to rates, lifetimes or barriers.
- Records and CANDIDATE.npy are not loaded; line 8 unstarted; 308a1c02 unstepped.

## Flagged for the desk's read-through
- **F1.** Each row's Setting is Setting(name, J = per-bond J, τ = per-bond τ), with w and β at the library's defaults, as CW_PW_ANCHORS.py builds it. On the draws the vertical factor is applied after the clip. Letter 0 checks an isotropic Setting built the same way against setting('tau', 0.94, 'all').
- **F2.** The line bonds are 2, 10 and 18 (row 0), 98, 106 and 114 (row 4), 4, 100 and 196 (column 2), 12, 108 and 204 (column 6), and 20, 116 and 212 (column 10). Forward turns a row line by −t and a column line by +t; reversed is the opposite.
- **F3.** The shift is CW_PW_ANCHORS.py's. The diagonal cells use dx = −8 or −4 and dy = 4 or 8. Letter 0's sets and energies check it.
- **F4.** On each clean row, the pattern starts are built from that row's own rested G and X. A draw's pattern starts are the clean main row's rested starts relaxed under the draw's Setting. G is made on the draws as the ground file relaxed, because E-R0s is compared with it. P3 and X are not made on the draws.
- **F5.** The last rung is exactly 2π, then the Return at A0, as in CW_PW_ANCHORS.py.
- **F6.** One ξ and one η per draw index serve every size.
- **F7.** X's tilt step crosses H(8,0) −1 on every clean row, and its A0 step crosses nothing (CW_PW_ANCHORS.out). The settle-label checks for X refer to the A0 step.
- **F8.** Pass rules use sets. Net labels are asserted on the clean rows and are readings on the draws. Crossings are listed by rung.
- **F9.** A re-write's net labels include the written cell's vertical pair: V(6,0) +1 and V(6,11) −1 in LW2 and HW2, and V(2,0) +1 and V(2,11) −1 in SKEW-R. This is a full turn of the cell's site, and it leaves the state as it was. It is asserted on the clean main row.
- **F10.** The skewed turns are CW_PW_ANCHORS.py's: 73 rungs and the Return, 74 relaxations each. SKEW-C's schedule is CW_SKEW_CHECK.py's column-first one. Their rungs are named row|column, and their loss rungs the same way.
- **F11.** The return-test partners are fixed in the letter. LW1, HW1 and SKEW-C are compared with other starts, because a write into an empty cell should end in the start that already holds that cell. On the clean main row all seven partnered passes come back exactly.
- **F12.** Pace: about 131,330 relaxations, as in the table below. At split_write's pace (19,164.6 s for 94,439 relaxations, about 0.20 s each), that is about 7 h 25 min. On Elsa's desk the rungs ran at about 0.12 s each, about 4 h 30 min. The library check adds about 270 s.

| Rows | Relaxations |
|---|---|
| Settings check | 1 |
| Clean main row: 4 settles (P3, G, X's two steps), 7 pattern starts, 11 turns of 64 and two skewed turns of 74 | 863 |
| Edge rows at 0.782 and 0.783: 4 + 3 + 3 × 64 each | 199 each |
| Edge rows at 0.805 and 0.806: 4 + 2 + 2 × 64 each | 134 each |
| Draws: 8 settles and 852 for the arms, 150 draws | 860 each, 129,000 in all |
| Replays: 4 × (8 + 3 × 64) | 800 |
| **Total** | **131,330** |

- **F13.** The side of a loss needs the set at the end of every relaxation of every arm, from dset in the A0 frame, as CW_PW_ANCHORS.py records it. The bonds that count are taken over every crossing up to and including the loss rung, on any rung. The edge rows run the rule on both sides.
- **F14.** The return test removes one common shift, with site 0 as the anchor, and wraps each site's difference, as CW_RETURN_CHECK.py and CW_PW_ANCHORS.py do. It costs no relaxation.
- **F15.** A partial cell is read on the nine cells only. A stray face is read over all 144 faces. A half-bit inside a cell is both.

## Changes from split_write
- **Writes always turn both lines.** The lone lines R and C are gone, from the write and from the letter.
- **Stored patterns chosen by clean margin.** Four of the writes with the least clean margin, two at each edge, with the diagonal cells empty, and two writes with them full. split_write stored at most the five cells on one row and one column.
- **Four reversed lines,** each with every cell stored, and row 0's again from 1100. The knob erase is dropped.
- **Edge rows instead of flank rows.** They are clean only, one step either side of each edge.
- **Sizes 0.05, 0.1, 0.15, 0.25 and 0.5.** Size 0.15 splits the largest jump between sizes. Size 1.0 is dropped: split_write's write passed 1 of 30 draws there.
- **Skew is read under spread,** in both orders, as SKEW-R and SKEW-C.
- **Partial cells are listed** for every run.

## Settled since draft 1 (Tom, Nov 24)
1. **The line erase stays.** Without it, erasing needs the J knob, and no erase has yet run under spread with every cell of the grid stored. The 128 erase runs were also run on the clean row at 0.783 and 0.805, the two ends of the write's window, and all 256 passed (CW_ERASE_WINDOW.out).
2. **The ratio stays at 0.795.** 0.794 would give the tight side about 0.001 more, but would mean redoing Letter 0's numbers and the checks that ran only at 0.795. The offset is stated under Where this comes from.
3. **Size 0.15 is added.** It splits the largest jump between sizes, 0.1 to 0.25. D, E, H, I and J now run over five sizes, and G's sizes below 0.5 include 0.15. A, B, C and F are unchanged.
4. **SKEW stays, as SKEW-R; Rln is cut; SKEW-C is added.** The skewed arms read what the narrower reading costs: the two lines must overlap in time. SKEW tested only the row line going first, the more forgiving order, so SKEW-C reads the column-first case, on 1000 with 1100 as its partner. Rln could change nothing under the narrower reading, and the survey's result for it is recorded above. Its 64 relaxations a draw roughly pay for SKEW-C's 74.
5. **The return test stays a reading,** asserted only on the clean rows, as in split_write.
6. **I's not-scorable rule is fixed.** Draft 1 read: "If either group has no loss on the vertical or horizontal side, I reads not scorable." Read literally, that threw I out in the case where it holds most clearly, every low-edge loss on the vertical side. I now reads not scorable only if a group has no loss on either side.

## Marks
- Tom's block is entered above (Nov 24). No other named block and no reviewer's block was given.

Nothing is written until the hash is printed.
