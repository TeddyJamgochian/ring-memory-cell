# PREDICTION: erase_spec, the line erase as a hold-versus-slip spec

**Final text, for the seal.** This is the text Grok hashes, and nothing below runs until Tom's go. Tom's marks are not in this file. They are in MARKS_erase_spec.md, which is hashed with the seal (F17). The changes from drafts 1 and 2 are listed near the end.

**Credit is blended.**
- **Tom's direction:**
  - the hold-versus-slip letter on fresh seeds, with sizes from 0.20 to 0.40 and every cell's fate written before the run;
  - counting by event (cell by draw);
  - the call to test the joint assumption before sealing;
  - his checks of every desk zip against the raw job lines;
  - his weighing of the triple line for a fab;
  - the two untested areas this letter adds: mixed levels across a column's three cells, and the row band from 0.9828 to 0.9833;
  - the swap of draft 1's 0.20 set for a 0.30 set whose physical columns share an offset, with his check that such correlation multiplies the triple line's firings;
  - his check of draft 2: four fixes (the probe cut, the full recheck of the calls, the order of the code check, the hash stop), the point that errors come in whole lines, and his correction on the buffer hashes.
- **Elsa:** the desk checks (role ray scans, joint check and sweeps, anchors), the rule as stated here, the correlated set's draw model, the line allowances' calibration, and this text.
- **Grok:** the tau_point run and its outcome, which this builds on.
- **Reviewers:** their notes on the earlier desk checks.

**What it builds on.**
- tau_point: seal d7784c7d…ee33; outcome 6ee353f3…4d74, as Tom sent it.
- pattern_write: seal 959a3f19…85d3; outcome 8a53ec01…2ca8.
- The v2 draw rule: 78664457…4bc9.

Grok hashes this file before the script's first relaxation. That hash is both the seal and the root of every seed.

## Where this comes from
Desk checks, unsealed, Nov 29–30, on the spent tau_point draws and on clean rows with chosen junctions moved. None of them is a run of record.
- **tau_point (READ), τ-only row.** At size 0.40, five erase runs failed, all of class Not erased, with no off-line cell lost:
  - draw 0, E-C10: (10,0);
  - draw 2, E-C6: (6,0);
  - draw 13, E-C6: (6,0) and (6,8);
  - draw 13, E-R4: (6,4);
  - draw 17, E-C6: (6,4).

  Every other erase run passed, at every τ size (0.05, 0.10, 0.20 and 0.40).
- **Locality.** τ losses come down to a cell's own four junctions (desk_check_existing_draws_pair.zip b9800c65…e279 and desk_check_existing_draws_column.zip f8d2804a…9659).
- **Ray scans by role** (desk_rays_erase_tau040.zip 39dc88f8…17d0 and desk_rays_roles_tau040.zip 3fb6856d…3b65). Each scan moved one cell's four junctions along 12 directions, with everything else clean. The only junction that moves an erase boundary by more than about one scan step (0.0003) is the **slip-last** junction: the cell's left bond in a column erase and its right bond in a row erase.

  | Line | Cells scanned | Highest level that passed | Lowest level that failed |
  |---|---|---|---|
  | Column, one cell | all three cells of E-C6, and (10,0) in E-C10 | 0.98125 | 0.98156 |
  | Row, one cell | (6,0) in E-R0, and (6,4) in E-R4 | 0.98312 | 0.98344 |

  The turned junction shifts either line slightly:
  - moved down with the slip-last junction moved up by the same amount (about 0.022 at the boundary), it lowers the line by about 0.0003;
  - moved up with it, it raises the line by about 0.0003.

  The vertical pair did not move the line within the scans' resolution, about 0.0003.
- **Joint check and sweeps on E-C6** (desk_joint_erase_tau040.zip a9d72b45…0f47). Two or three cells just under the single line fail together.

  | Case | Highest level that passed | Lowest level that failed |
  |---|---|---|
  | Pair at equal levels | 0.97575 | 0.97600 |
  | Triple | 0.96900 | 0.96925 |
  | Pair with (6,0) held at 0.9810 | 0.97550 | 0.97575 |

  On E-R4, pairs and the triple passed at every level tried, up to 0.9828.
- **The rule on the spent draws** (POSTHOC_RULE_TAUPOINT.py and .out). This is not new evidence, since the rule's numbers were found on these draws' neighbourhood. Across the 400 erase runs of the tau_point τ rows, the rule calls every line cell's fate as the outcome recorded it, including the five failures.
- **Anchors for the two new lines** (ES_ANCHORS.py and .out). On the clean row, E-C2 and E-R8 pass. Their energies and net labels match E-C6 and E-R4 after a shift by four sites. The five arms tau_point also ran match its clean row to within 4e-13.

## Standing
- This file is written, saved and hashed before the script's first relaxation. MARKS_erase_spec.md is hashed with it.
- Nothing named here is changed after the seal. Every outcome is reported, including any that makes a statement fail, and any mistake found in this letter after the seal is reported, not fixed.
- The batch means and the PRED block are printed and flushed before any draw is relaxed.
- No rate, lifetime, error rate or temperature scale is named, and no barrier is named. The letter reports counts.
- Energies are printed to 12 decimals. No tolerance is tighter than 1e-9.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.
- Row 8's line in this letter (arm E-R8) is the grid's row y = 8. It is not the line 8 of the line above, which stays unstarted.
- What any answer means for a built device is Tom's reading. Nothing here is a device result.

## Code
- **The script.** A new script, run_erase_spec.py, imports numpy, hashlib and math, and SHAPE_LIB as L after checking its full hash. SciPy is not imported, and no other project file is imported.
- **Reuse.** Code from the sealed tau_point script (ad2321b4…78e8) may be reused where the rule is the same. Every piece of new code is listed in the script header, and the tau_point script's hash is printed beside this script's.
- **Relaxations.** Every relaxation is SHAPE_LIB's relax under the stated Setting: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000. dset and labels use A0.

## Question
At point B (τ 0.96, Jv/Jh 0.817), is the line erase a hold-versus-slip spec on one junction per cell?
- **Rows.** A row cell stays not erased if and only if its slip-last junction's τ is above 0.9833.
- **Columns.** A column line's cells follow the counting rule with lines 0.9814, 0.9759 and 0.9691.

It is asked in two ways:
- **On three sets of fresh τ-only draws,** with every line cell's fate written by the rule before any draw is relaxed:
  - independent junctions at sizes 0.30 and 0.40;
  - a set at size 0.30 in which each physical column of junctions shares an offset. The shared offset puts many column lines near the triple line, which is where the plain map's arithmetic says a fab will meet it.
- **On 29 designed rows** that probe the two untested areas, mixed levels across a column's three cells and the row band from 0.9828 to 0.9833, plus the junctions the spec ignores.

## Geometry, cells and lines
- **Indexing.** Sites and faces are x + 12y. H(x,y) is bond 2(x + 12y) and V(x,y) is bond 2(x + 12y) + 1, so every odd bond is vertical. Indices are taken mod 12.
- **Cells.** A cell is the block of four faces around a site (X, Y), on a grid four sites apart (X in {2, 6, 10}, Y in {0, 4, 8}). Cell (X, Y)'s left bond is H(X − 1, Y), its right bond is H(X, Y), and its vertical pair is V(X, Y) and V(X, Y − 1). All nine cells are used:

| Cell | Faces | Left bond | Right bond | Vertical pair |
|---|---|---|---|---|
| (2,0) | [1, 2, 133, 134] | 2 H(1,0) | 4 H(2,0) | 5 V(2,0), 269 V(2,11) |
| (6,0) | [5, 6, 137, 138] | 10 H(5,0) | 12 H(6,0) | 13 V(6,0), 277 V(6,11) |
| (10,0) | [9, 10, 141, 142] | 18 H(9,0) | 20 H(10,0) | 21 V(10,0), 285 V(10,11) |
| (2,4) | [37, 38, 49, 50] | 98 H(1,4) | 100 H(2,4) | 101 V(2,4), 77 V(2,3) |
| (6,4) | [41, 42, 53, 54] | 106 H(5,4) | 108 H(6,4) | 109 V(6,4), 85 V(6,3) |
| (10,4) | [45, 46, 57, 58] | 114 H(9,4) | 116 H(10,4) | 117 V(10,4), 93 V(10,3) |
| (2,8) | [85, 86, 97, 98] | 194 H(1,8) | 196 H(2,8) | 197 V(2,8), 173 V(2,7) |
| (6,8) | [89, 90, 101, 102] | 202 H(5,8) | 204 H(6,8) | 205 V(6,8), 181 V(6,7) |
| (10,8) | [93, 94, 105, 106] | 210 H(9,8) | 212 H(10,8) | 213 V(10,8), 189 V(10,7) |

- **Lines.** A row line is the left bonds of the three cells on its row. A column line is the right bonds of the three cells in its column. All six lines are used:

| Line | Bonds |
|---|---|
| Row 0 | 2, 10, 18 |
| Row 4 | 98, 106, 114 |
| Row 8 | 194, 202, 210 |
| Column 2 | 4, 100, 196 |
| Column 6 | 12, 108, 204 |
| Column 10 | 20, 116, 212 |

- **The erase sense.** It turns a row line's bonds by +t and a column line's by −t.
- **The slip-last junction** of a cell on an erased line is the one of its two horizontal site bonds that the line does not turn:
  - in a row erase, the cell's right bond;
  - in a column erase, the cell's left bond.

  Each of the 18 horizontal site bonds is therefore the turned junction of one line and the slip-last junction of the line crossing it.

| Arm | Line | Turned bonds | Slip-last bonds, in cell order |
|---|---|---|---|
| E-R0 | row 0 | 2, 10, 18 | 4 (2,0), 12 (6,0), 20 (10,0) |
| E-R4 | row 4 | 98, 106, 114 | 100 (2,4), 108 (6,4), 116 (10,4) |
| E-R8 | row 8 | 194, 202, 210 | 196 (2,8), 204 (6,8), 212 (10,8) |
| E-C2 | column 2 | 4, 100, 196 | 2 (2,0), 98 (2,4), 194 (2,8) |
| E-C6 | column 6 | 12, 108, 204 | 10 (6,0), 106 (6,4), 202 (6,8) |
| E-C10 | column 10 | 20, 116, 212 | 18 (10,0), 114 (10,4), 210 (10,8) |
| E-R0s | row 0 | 2, 10, 18 | 4 (2,0), 12 (6,0), 20 (10,0) |

- **The shift** is CW_TS_ANCHORS.py's. Moving a state by (dx, dy) takes the phase at site x + 12y to site ((x + dx) mod 12) + 12((y + dy) mod 12).
- **Letter 0 checks** the bond names in both tables, and any miss stops the file.

## Settings
- **The clean row (point B).** J = 1 on every horizontal bond and 0.817 on every vertical bond, and τ = 0.96 on every bond. The Setting is Setting(name, J = per-bond J, τ = per-bond τ), with w and β at the library's defaults.
- **A designed row** is the clean row with the τ of the bonds its table entry names set to the stated values.
- **A draw** has J as on the clean row and τ as drawn (under Rows).

## One turn
**A turn** of an arm's line, from a start:
1. For each rung t = k/10, k = 1, 2, …, 62 (Python float division), then t = 2π (2 × math.pi), relax with A = A0, each of the line's three bonds moved by +t (a row line) or −t (a column line). Each relaxation starts from the previous end.
2. **Return:** relax with A = A0.

That is 64 relaxations per turn.
- **A run's net labels** are the sum of its relaxations' labels.
- **Its crossings** are every relaxation's nonzero labels, listed by rung, so a pair that cancels is listed.
- Every χ change must equal the sum of its labels. A run whose χ-sum fails is marked unusable.
- Every arm records the set at the end of every relaxation, the Return included.

**Recorded at the end of each run:**
- E, set, index, zero modes and λ1 (the smallest eigenvalue above 1e-9), from index_zero under the row's Setting;
- the net labels and the crossings by rung, the number of crossings and the number of bonds whose crossings cancel;
- the faces added and lost against the start, and the end's buffer hash.

## Starts
**On the clean row**, built as CW_TS_ANCHORS.py builds them:
- **P3:** PARKED_3x2_t060.npy relaxed under the clean Setting. It must rest as [8, 9, 10, 140, 141, 142], index 0, one zero mode, no labels. It is used only to make X.
- **G (ground):** GROUND_chiralA_H05.npy relaxed likewise. It must rest as [], index 0, one zero mode, no labels.
- **X (X0 at (10,0)):** from the rested P3, the side tilt (a copy of A0 with A[16] = A0[16] + π), relaxed, then relaxed under A0. It must rest as [9, 10, 141, 142], index 0, one zero mode. The tilt step's labels are expected to be H(8,0) −1, and the A0 step's none.
- **Pattern starts:**
  - **D1 1111:** all nine cells stored;
  - **D0 1100:** row 0's three cells, (10,0), (6,0) and (2,0).

  Each is the relaxation of G + Σ (shift(X) − shift(G)) over its cells, with each shift moving site (10,0) to the cell's site (dx = X − 10, dy = Y). Each must rest as the union of its cells' faces, index 0, one zero mode, no labels.

**On a designed row and on each draw**, under that row's Setting:
- G is GROUND_chiralA_H05.npy relaxed.
- D1 1111 and D0 1100 are the clean row's rested starts, relaxed.

Each must rest with its set, at index 0 with one zero mode, and its settle labels are recorded.
- A designed row makes only the one start its arm needs.
- A draw makes all three. A draw any of whose three starts fails is reported with what it became and left out of that size's scored set.

## The arms
| Arm | Start | Line turned | Passes if the end set is |
|---|---|---|---|
| **E-R0** | D1 1111 | row 0 | the start's set minus row 0's cells |
| **E-R4** | D1 1111 | row 4 | the start's set minus row 4's cells |
| **E-R8** | D1 1111 | row 8 | the start's set minus row 8's cells |
| **E-C2** | D1 1111 | column 2 | the start's set minus column 2's cells |
| **E-C6** | D1 1111 | column 6 | the start's set minus column 6's cells |
| **E-C10** | D1 1111 | column 10 | the start's set minus column 10's cells |
| **E-R0s** | D0 1100 | row 0 | [] |

- **Passing.** Every pass also needs the end at index 0 with one zero mode, no cap hit and a usable χ-sum. Labels never decide a pass.
- **E-R0s** is pattern_write's arm: row 0 erased with nothing else stored. E-R8 and E-C2 are new, and complete the grid's six lines.

**Fates.** Every run, whatever its verdict, gives each of the nine cells a fate, read from its end set:
- **A line cell** is **ERASED** if none of its four faces is in the end set. Otherwise it is **NOT ERASED**, and the faces it keeps are listed (all four, or a partial cell).
- **An off-line cell** is **KEPT** if its faces in the end set are exactly those in the start: all four for a stored cell, none for an empty one. Otherwise it is **CHANGED**, and its lost and gained faces are listed.

**A failed arm is classed** by the first class that applies:
1. **Unclassified:** a cap is hit, the end is at index ≥ 1 or has a second zero mode, or the run is unusable.
2. **Lost:** an off-line stored cell is missing a face.
3. **Not erased:** a line cell keeps a face.
4. **Stray:** the end has a face that is not in the start's set.

For every lost cell, its side, loss rung and the bonds that count are read by pattern_write's rule.

## The rule (sealed)
The rule calls every line cell's fate from the τ of the slip-last junctions on its line alone. Every other junction is ignored.
- **Row erases** (E-R0, E-R4, E-R8 and E-R0s). A cell is called **NOT ERASED** if its slip-last τ is above 0.9833, and **ERASED** otherwise.
- **Column erases** (E-C2, E-C6 and E-C10).
  - Order the line's three cells by slip-last τ, highest first: v1 ≥ v2 ≥ v3.
  - Let L = (0.9814, 0.9759, 0.9691), and let j be the largest of 1, 2 and 3 with v_j > L_j, or 0 if there is none.
  - The j cells with the highest slip-last τ are called NOT ERASED, and the others ERASED.
  - A cell's **rank** is its place in that order: 1, 2 or 3. The lowest cell, rank 3, is called NOT ERASED exactly when v3 > 0.9691, so its fate tests the triple line alone.

  Line j "fires" if v_j > L_j: the single line for j = 1, the pair line for j = 2 and the triple line for j = 3.
- **Off-line cells** are called **KEPT**.

The comparisons are strict, on the float64 τ as drawn. Since L1 > L2 > L3, a tie can never put one of two equal cells in the called set and the other out.

**Near the rule.**
- A row-line cell is near the rule if its slip-last τ is within 0.0005 of 0.9833.
- A column line is near the rule if, for some j, v_j is within 0.0005 of L_j. Then all three of its cells are near the rule.

**Scoring a cell.** A line cell **agrees** if its fate is its call, and otherwise **differs**:

| Call | Fate | Name |
|---|---|---|
| NOT ERASED | NOT ERASED | hit |
| NOT ERASED | ERASED | false alarm |
| ERASED | NOT ERASED | miss |
| ERASED | ERASED | quiet |

**Scoring a line.** A **line** is one arm on one scored draw. It **differs** if any of its cells differs. One misjudged column line can flip up to three cells at once, so statements A, B, C and I count lines, and cells are reported beside them.

**The single-only rule** is scored for G and in the readings only. It is the same rule with the pair and triple lines removed: a column cell is called NOT ERASED if its slip-last τ is above 0.9814.

**Edge vectors.** These are used only to check the code and are never run. Each is a clean line with the slip-last τ shown, and every other slip-last τ at 0.96.

| Vector | Arm | Slip-last τ set | Called NOT ERASED |
|---|---|---|---|
| EV1 | E-R4 | H(2,4) 0.9833 | none |
| EV2 | E-C6 | H(5,0) 0.9814 | none |
| EV3 | E-C6 | H(5,0) 0.9759, H(5,4) 0.9759 | none |
| EV4 | E-C6 | H(5,0) 0.9691, H(5,4) 0.9691, H(5,8) 0.9691 | none |
| EV5 | E-C6 | H(5,0) 0.9760, H(5,4) 0.9760, H(5,8) 0.9760 | (6,0), (6,4), (6,8) |
| EV6 | E-C6 | H(5,0) 0.9900, H(5,4) 0.9692 | (6,0) |

**The rule is checked before the script relaxes anything.**
- The script's own implementation must reproduce every row of the designed tables (under Designed rows) and the six edge vectors. The same rows are in RULE_REF.out. This is the first item of Letter 0, and any mismatch stops the file.
- **The PRED block** comes after Letter 0's checks and the batch means, and before the first draw is relaxed. The script prints and flushes the rule's call for every set, draw and arm, one line each, for example:
  - PRED I0.40 k 13 E-C6 call (6,0) (6,8) fires single,pair near no | slip-last (6,0) … (6,4) … (6,8) …
  - PRED I0.40 k 13 E-R4 call (6,4) near no | slip-last (2,4) … (6,4) … (10,4) …

  Each τ is printed with '%.17g'.
- **PRED-HASH** is the SHA-256 of the block's lines joined by "\n". The script prints it next. Then, per set and arm, it prints:
  - the number of lines called to fail and of cells called NOT ERASED;
  - the column lines on which only the pair or triple line fires;
  - the near-rule cells;
  - the lowest cells within 0.002 of 0.9691, and, for C 0.30, whether that count is under 6.

## Designed rows
Each designed row is the clean row with only the junctions listed set as shown; every other bond is at τ 0.96. Each runs one arm from its start (D1 1111, or D0 1100 for DR6), relaxed under the row's Setting. The called set is the rule's: every line cell not named is called ERASED, and every off-line cell KEPT. DX1 and DX2 are readings, reported like the others and scored nowhere.

**Column rows (all from D1 1111).** Levels are the slip-last τ of the line's cells, in the order row 0, row 4, row 8.

| Row | Arm | Junctions set | Called NOT ERASED | What it probes |
|---|---|---|---|---|
| DC1 | E-C6 | H(5,0) 0.9900, H(5,4) 0.9740, H(5,8) 0.9600 | (6,0) | a stiff top cell beside a cell just under the pair line |
| DC2 | E-C6 | H(5,0) 0.9900, H(5,4) 0.9700, H(5,8) 0.9700 | (6,0), (6,4), (6,8) | a stiff top cell; two cells between the triple and pair lines |
| DC3 | E-C6 | H(5,0) 0.9900, H(5,4) 0.9650, H(5,8) 0.9650 | (6,0) | as DC2, the two under the triple line |
| DC4 | E-C6 | H(5,0) 0.9780, H(5,4) 0.9720, H(5,8) 0.9700 | (6,0), (6,4), (6,8) | three unequal cells, all under the pair line, the lowest just over the triple line |
| DC5 | E-C6 | H(5,0) 0.9780, H(5,4) 0.9720, H(5,8) 0.9680 | none | as DC4, the lowest just under the triple line |
| DC6 | E-C6 | H(5,0) 0.9850, H(5,4) 0.9770, H(5,8) 0.9650 | (6,0), (6,4) | single and pair lines fire, the triple does not |
| DC7 | E-C6 | H(5,0) 0.9600, H(5,4) 0.9800, H(5,8) 0.9765 | (6,4), (6,8) | an unequal pair under the single line, on rows 4 and 8 |
| DC8 | E-C2 | H(1,0) 0.9700, H(1,4) 0.9700, H(1,8) 0.9700 | (2,0), (2,4), (2,8) | the triple line on column 2 |
| DC9 | E-C10 | H(9,0) 0.9765, H(9,4) 0.9600, H(9,8) 0.9765 | (10,0), (10,8) | the pair line on column 10, just over |
| DC10 | E-C10 | H(9,0) 0.9750, H(9,4) 0.9600, H(9,8) 0.9750 | none | the same, just under |
| DC11 | E-C2 | H(1,4) 0.9810 | none | the single line on column 2, just under |
| DC12 | E-C2 | H(1,4) 0.9820 | (2,4) | the same, just over |
| DC13 | E-C6 | H(5,0) 0.9900, H(5,4) 0.9900, H(5,8) 0.9680 | (6,0), (6,4) | two stiff cells beside one just under the triple line |
| DC14 | E-C6 | H(5,0) 0.9900, H(5,4) 0.9900, H(5,8) 0.9700 | (6,0), (6,4), (6,8) | the same, just over |

**Row rows.** Levels are the slip-last τ of the line's cells, in the order (2,Y), (6,Y), (10,Y).

| Row | Arm | Junctions set | Called NOT ERASED | What it probes |
|---|---|---|---|---|
| DR1 | E-R4 | H(2,4) 0.9830, H(6,4) 0.9830 | none | a pair in the band |
| DR2 | E-R4 | H(2,4) 0.9830, H(6,4) 0.9830, H(10,4) 0.9830 | none | a triple in the band |
| DR3 | E-R4 | H(2,4) 0.9831, H(6,4) 0.9831, H(10,4) 0.9831 | none | a triple at the top of the band |
| DR4 | E-R0 | H(2,0) 0.9830, H(6,0) 0.9830, H(10,0) 0.9830 | none | the band on row 0 |
| DR5 | E-R8 | H(2,8) 0.9830, H(6,8) 0.9830, H(10,8) 0.9830 | none | the band on row 8 |
| DR6 | E-R0s (D0 1100) | H(2,0) 0.9830, H(6,0) 0.9830, H(10,0) 0.9830 | none | the band with only row 0 stored |
| DR7 | E-R4 | H(2,4) 0.9900, H(6,4) 0.9830, H(10,4) 0.9830 | (2,4) | a stiff cell beside two in the band |
| DR8 | E-R4 | H(2,4) 0.9900, H(6,4) 0.9900, H(10,4) 0.9830 | (2,4), (6,4) | two stiff cells beside one in the band |
| DR9 | E-R8 | H(6,8) 0.9840 | (6,8) | the single line on row 8, just over |
| DR10 | E-R8 | H(6,8) 0.9825 | none | the same, just under |

**Junctions the spec ignores.**

| Row | Arm | Junctions set | Called NOT ERASED | What it probes |
|---|---|---|---|---|
| DI1 | E-C6 | H(5,4) 0.9800 (slip-last), H(6,4) 0.9900 (turned) | none | a stiff turned junction |
| DI2 | E-C6 | H(5,4) 0.9830 (slip-last), V(6,4) 0.9300, V(6,3) 0.9300 | (6,4) | weak verticals |
| DI3 | E-R4 | H(6,4) 0.9845 (slip-last), V(6,4) 0.9900, V(6,3) 0.9900 | (6,4) | stiff verticals |
| DX1 (reading) | E-C6 | H(5,4) 0.9812 (slip-last), H(6,4) 0.9300 (turned) | none | how far a weak turned junction moves the column line |
| DX2 (reading) | E-R4 | H(6,4) 0.9831 (slip-last), H(5,4) 0.9300 (turned) | none | the same for the row line |

## Rows
- **Clean row:** all seven arms, asserted in Letter 0 and never scored.
- **Designed rows:** the 29 rows in the order of the tables: DC1 to DC14, DR1 to DR10, DI1 to DI3, then DX1 and DX2.
- **Draws:** three draw sets of 100 draws each, with all seven arms on every draw.
  - Draw k, for k = 0 to 99, takes numpy.random.default_rng(seed("erasespec:" + str(k))). It draws ξ = standard_normal(288), then η = standard_normal(288), then ζ = standard_normal(24). ξ is drawn to keep the v2 draw order and is otherwise unused.
  - **I 0.30 and I 0.40 (independent junctions).** At size s, τ_b = 0.96 + 0.03 s clip(η_b, −3, 3) on every bond.
  - **C 0.30 (a shared offset along each physical column).** τ_b = 0.96 + 0.03 × 0.30 × clip(u_b, −3, 3), with u_b = √0.5 ζ_c(b) + √0.5 η_b.
    - The column c(b) is x for H(x, y) and 12 + x for V(x, y). So the twelve horizontal junctions with the same x share one offset, and so do the twelve vertical junctions with the same x.
    - Every u_b is a standard normal, so each junction's spread is that of I 0.30.
    - Two junctions in the same column have correlation 0.5, and junctions in different columns are independent.
  - In every set, J is as on the clean row: 1 horizontal and 0.817 vertical.
  - The same η serves every set, so a draw index is one pattern of spread in each.
  - **What the shared offset does.**
    - A column line's three slip-last junctions, H(X − 1, 0), H(X − 1, 4) and H(X − 1, 8), lie in one column, so they share an offset.
    - A row line's three slip-last junctions lie in three different columns, so a row line's cells stay independent of each other. Row lines in C 0.30 are therefore a check against I 0.30.
  - **Clip counts.** Two are printed: η's (the number of |η_b| > 3 over the 100 draws) and C 0.30's (the number of |u_b| > 3).

## Seeds
- HASH is this file's SHA-256, in lowercase hex. seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- The only labels are "erasespec:0" to "erasespec:99". No other seed may be used: no registry seed, no earlier letter's hash and no desk-check string. These labels are new; none has been used.

## Letter 0: inputs and checks
**Expected hashes:**
```
SHAPE_LIB.py                        1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                  235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
drawing_card_v2.py                  9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
CRITERIA_plain_ffxy.md              8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828
OUTCOME_tau_point.md                6ee353f3bfdbccfa5cbf484e51b23856fcb099cd466d923a53d709df3e7a4d74
ES_ANCHORS.py                       6f7e0a245abedcd294b57807fb8dcd702e1a20d52e5992cf13023d9311cab14e
ES_ANCHORS.out                      abfbf1766fe7502ae095d8d54e9f06a61ab639324f303912014ba15565c41108
RULE_REF.py                         bbfeef9aecbef110a5331486acc9e30ecf491b118cbba27f99341727b0c886aa
RULE_REF.out                        0f2032caf2286a656686414c1f8cf25687b15725cc9ab338ae67a50144af7b4c
DECISION_LOG_corr_row.md            782af5f9e564ddff6f324c86bcea2bf90bf1de153d574d49846b55040adc132b
DECISION_LOG_corr_row_addendum.md   dafb58932016cf679549cb35312da4d10101d0f7947f48b1eb4bcf160cab2980
CAL_ALLOWANCES.py                   3baeda49adb66c2f2a6f47a02063690c5ef3efdc572a009ff19e0599781bc7fe
CAL_ALLOWANCES.out                  9c9dc44c38b2e1ad64f8fc32783d9f1450e6ccddac0e7596a64838b84ba9b9a5
POSTHOC_RULE_TAUPOINT.py            17e6c61fb4525415f77e2b22d8f9edbe2b83eae2e3b2c92ae9c7faca13b647d2
POSTHOC_RULE_TAUPOINT.out           4ebb1ac240fe6c631f7a2bc964ef2c6ed77df3412d2617d338c6f06892e307ea
desk_check_existing_draws_pair.zip  b9800c653eb130ec812f5ad0338c30b8d6a5703164e1e59c05f89f9e7db7e279
desk_check_existing_draws_column.zip f8d2804a4bd5997ef6d6eb11fb95b0fc714a9c4ee81f50f32a64d03b14759659
desk_rays_erase_tau040.zip          39dc88f8a4ecaac8f394865468e4fd3febc7d825c6739a3b51ebaabe789817d0
desk_rays_roles_tau040.zip          3fb6856dadf4f3f9c14bbe6613718c956e0487ee1d2825ddd8bee8a7b2383b65
desk_joint_erase_tau040.zip         a9d72b4545458a39f4cc92da06724fcd4296bf6bdbfbf5b5e4b200ea09040f47
GROUND_chiralA_H05.npy (ground)     file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                    buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **Hashes.** Before anything runs:
  - every file in the table is checked against its full hash;
  - GROUND_chiralA_H05.npy and PARKED_3x2_t060.npy are also checked against their buffer hashes, as loaded.

  Any miss stops the file. These are the only hash checks that can stop it; the clean starts' buffer hashes below are a reading. Every file but the library and the two arrays is hashed for provenance only. Nothing is read from them at run time, and the checks below compare against the values this letter states. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **The rule's code check comes first.** Before the script relaxes anything, its rule must reproduce the called set of every designed row (29) and every edge vector (6), as this letter states them. Any mismatch stops the file.
- **Bond names,** as in the cell table and both line tables.
- **Settings.**
  - A Setting built the same way with J = 1 and τ = 0.96 on every bond, with no vertical factor, must equal setting('tau', 0.96, 'all') in J, w, τ and β.
  - Its relaxed ground must rest as [] with E −1112.453238188528, within 1e-9.
  - Print J on bonds 18, 20, 21 and 285 in the clean Setting: 1, 1, 0.817 and 0.817.
- **g.** g(τ) is the largest value of sin(TH)/sqrt(1 − τ sin²(TH/2)) over TH = numpy.linspace(0, π, 400001). g(0.96) must be 1.6666666666648284, within 1e-9.
- **Clean starts,** each within 1e-9 and with the set, index, zero modes and labels named under Starts. The buffer hashes are printed beside ES_ANCHORS.out's, as a reading (F10).

| Start | E | Desk buffer (ES_ANCHORS.out) |
|---|---|---|
| P3 | −1006.617598361622 | e69da6ae…2248 |
| G | −1011.508626095871 | c9dfc161…e3fe |
| X | −1007.825226825365 | 170f5268…fb5e |
| D0 1100 | −1001.078421414984 | a6054a61…66eb |
| D1 1111 | −980.853194417774 | c904c18c…0182 |

- **Clean arms (asserted).** Every arm passes, ending at index 0 with one zero mode. End energies are within 1e-9, net labels are exact, and λ1 is within 1e-9.

| Arm | End E | λ1 | Net labels |
|---|---|---|---|
| E-R0 | −990.860128312507 | 0.184776481213 | H(1,0) +1, H(2,0) −1, H(5,0) +1, H(6,0) −1, H(9,0) +1, H(10,0) −1 |
| E-R4 | −990.860128312507 | 0.184776481213 | H(1,4) +1, H(2,4) −1, H(5,4) +1, H(6,4) −1, H(9,4) +1, H(10,4) −1 |
| E-R8 | −990.860128312507 | 0.184776481213 | H(1,8) +1, H(2,8) −1, H(5,8) +1, H(6,8) −1, H(9,8) +1, H(10,8) −1 |
| E-C2 | −990.608123794709 | 0.188157517028 | H(1,0) +1, H(2,0) −1, H(1,4) +1, H(2,4) −1, H(1,8) +1, H(2,8) −1 |
| E-C6 | −990.608123794710 | 0.188157517028 | H(5,0) +1, H(6,0) −1, H(5,4) +1, H(6,4) −1, H(5,8) +1, H(6,8) −1 |
| E-C10 | −990.608123794710 | 0.188157517028 | H(9,0) +1, H(10,0) −1, H(9,4) +1, H(10,4) −1, H(9,8) +1, H(10,8) −1 |
| E-R0s | −1011.508626095871 | 0.195646480827 | as E-R0 |

- **Clean crossings (a reading),** printed beside ES_ANCHORS.out with any difference reported:
  - the row arms cross the turned bonds +1 at 3.6, and the slip-last bonds −1 at 4.6 (E-R0s at 4.5);
  - the column arms cross the turned bonds −1 at 3.4, and the slip-last bonds +1 at 6.0.
- **Return check (asserted).** E-R0s comes back exactly to G: the end energy minus G's within 1e-9, and the largest site-phase difference after one common shift within 1e-6. ES_ANCHORS.out has −1.137e-13 and 1.264e-09.
- **Seeds and draws.** Print:
  - seed("erasespec:0") and seed("erasespec:99");
  - the first three ξ, η and ζ of draw 0;
  - both clip counts;
  - C 0.30's sample correlations, pooled over the 100 draws, of u between H(x, y) and H(x, y + 4), and between H(x, y) and H(x + 1, y), over every x and y. They should come out near 0.5 and 0.
- **Batch means, before any draw is relaxed.** Per draw set, print the mean τ over the 18 horizontal site bonds and over the 18 vertical site bonds in the cell table, beside the mean over all 288 bonds.
- **The PRED block,** then PRED-HASH and the called counts, as under The rule, with C 0.30's count of lowest cells within 0.002 of 0.9691 and whether it is under 6. Flush the log.
- **The script's SHA-256** is printed.

## Letter 1
Run in order, flushing after each row:
1. the Settings check;
2. the clean row: its five starts and seven arms;
3. the designed rows, DC1 to DX2, in the tables' order;
4. the draws by set, I 0.30, C 0.30 and I 0.40, each set's draws 0 to 99 in order. Within a draw, the starts (G, D0 1100, D1 1111) come first, then the arms in the order E-R0, E-R4, E-R8, E-C2, E-C6, E-C10 and E-R0s.

For each row, report the starts. For each arm, report:
- the verdict and class, the faces added and lost, the cells not erased with the faces each keeps, the lost cells, the partial cells and the stray faces;
- E, index, zero modes, λ1, net labels, crossings by rung, the crossing count, the cancels and the end's buffer hash;
- for each line cell: its call, its fate, AGREE or DIFFER, near or not, and the τ of its four site bonds;
- for each lost cell, its side, loss rung and the bonds that count;
- for E-R0s, the return test against the row's G.

## Letter 2: code checks
- **Replay.** For draws 0 and 99 in C 0.30 and I 0.40, rebuild the three starts (buffer hashes must match) and rerun E-C6, E-R4 and E-R0s. Every E, set, net label and crossing must match exactly. Print the end's buffer hash from both runs.
- **Draws.** Rebuild draws 0 and 99 from fresh generators in C 0.30 and I 0.40. τ must match exactly.
- **Calls.** Rebuild every draw of every set from fresh generators, recompute the whole PRED block from them, and hash it. The hash must equal PRED-HASH, and any line that differs is printed. This needs no relaxation.
- **Designed.** Rerun DC2 and DR3. E, set, net labels and crossings must match exactly.

## Letter 3: score and priors
**The scored set** of a draw set is its draws whose three starts formed. Report its size, the draws left out and what they became. The clean and designed rows are never in it.

**The file is INCONCLUSIVE** if Letter 0 stopped, any check in Letter 2 does not match, or any draw set's scored set has fewer than 90 draws. Otherwise it is READ.

**Reported:**
- per set and arm: the number of scored draws passing, and the lines called to fail beside the lines that fail;
- per set, per arm and summed: the hits, false alarms, misses and quiets, for the rule and for the single-only rule;
- per set: the differing lines, with the differing cells beside them;
- C 0.30's count of lowest cells within 0.002 of 0.9691 (from the PRED block), and whether it is under 6;
- every line cell that differs, with its set, draw and arm. For each one, report:
  - its call and fate, and the faces it keeps;
  - the τ of its four site bonds;
  - for a column cell, its rank and v_j − L_j for j = 1, 2 and 3;
  - for a row cell, its slip-last τ − 0.9833;
  - whether it is near the rule;
- per set, the failing column lines split by what the rule fired: single line, pair line only, triple line only, or none. Beside it, the failing column lines with no cell above 0.9814;
- the draws' own brackets for each line, per set and pooled (see Readings);
- per set, the draws on which E-R0s and E-R0 leave different row-0 cells not erased;
- whether every scored draw passes every arm in I 0.30, and in I 0.40;
- per draw index and arm, the sets in which the arm fails;
- every run of class Unclassified, Lost or Stray, and every off-line cell CHANGED;
- every designed row: its called set beside its fate, its verdict and class, and its crossings;
- per set, the number of E-R0s passes that come back exactly, and every one that does not, with both numbers.

**Priors (no weight; each scored hit or miss).**

Tom's marks are in MARKS_erase_spec.md (F17). Tom marks each statement below true or false there before Grok's seal step. A statement marked true is a hit if it holds, and one marked false is a hit if it does not. A statement that reads not scorable is reported as not scorable, neither hit nor miss, and one left unmarked is reported unmarked.
- **A.** In C 0.30, at most two lines differ from the rule.
- **B.** In I 0.30, at most two lines differ from the rule.
- **C.** In I 0.40, at most four lines differ from the rule.
- **D.** Every line cell that differs from the rule, in any set, is near the rule.
- **E.** The erase touches only its line. In every set, every run of every scored draw ends at index 0 with one zero mode, no cap hit and a usable χ-sum, and every off-line cell is KEPT.
- **F.** On every column line, in any set, that is not near the rule and on which the pair or triple line fires but the single line does not, the cells left not erased are exactly the cells the rule calls.
- **G.** The pair and triple lines earn their place. Summed over the three sets, fewer column-line cells differ from the rule than from the single-only rule.
- **H.** Row 0 erases the same with or without the rest of the grid stored. On every scored draw in every set, E-R0s and E-R0 leave the same row-0 cells not erased.
- **I.** The two new lines follow the rule. Summed over the three sets, at most three lines of E-C2 and E-R8 together differ from it.
- **J.** Every scored designed column row (DC1 to DC14, DI1 and DI2) ends as its table entry says.
- **K.** Every scored designed row-erase row (DR1 to DR10 and DI3) ends as its table entry says.
- **L.** Fates only grow with size. For every draw index scored in both I 0.30 and I 0.40, and every arm, a line cell not erased in I 0.30 is not erased in I 0.40.
- **M.** The triple line sits where the rule puts it. Over the three sets, every lowest cell (rank 3) of a column line with v3 above 0.9696 ends NOT ERASED, and every one with v3 below 0.9686 ends ERASED.

**How each is read, fixed before the seal:**
- **A, B, C.** Each holds if the number of differing lines, over every arm of every scored draw in its set, is within its allowance: at most two for A (C 0.30), two for B (I 0.30) and four for C (I 0.40). The lines are listed with their differing cells, and the cell count is reported beside the line count.
- **D.** Holds if every differing line cell, in every set, is near the rule as defined under The rule. Any differing cell that is not near makes D not hold, and the cells are listed. If no cell differs, D holds.
- **E.** Holds if, in every set, no run of any scored draw is Unclassified and no off-line cell of any run is CHANGED. Any such run makes E not hold, and the runs are listed with their classes and faces.
- **F.** This is read over every column line, in every set, on which the rule fires the pair or the triple line and not the single line, and which is not near the rule.
  - It holds if, on each one, the set of cells with fate NOT ERASED equals the called set.
  - Every such line is listed, near or not, with its called set and fates. The near ones are reported and scored nowhere.
  - If no such line that is not near occurs in any set, F reads not scorable.
- **G.** Count, over the three sets, the column-line cells that differ from the rule and those that differ from the single-only rule. Holds if the first count is smaller. Both counts are reported. If the two rules give the same call to every column cell of every scored draw, G reads not scorable.
- **H.** Holds if, for every scored draw in every set, the row-0 cells with fate NOT ERASED in E-R0s are the same as in E-R0. The draws that differ are listed.
- **I.** Holds if the number of differing lines of E-C2 and E-R8, summed over all scored draws in all three sets, is at most three. The count is reported, with the cells.
- **J, K.** Each holds if every one of its designed rows ends with:
  - exactly the table's called cells NOT ERASED and every other line cell ERASED;
  - every off-line cell KEPT;
  - the end at index 0 with one zero mode, no cap hit and a usable χ-sum.

  Any row that does not makes the statement not hold, and the rows are listed.
- **L.** This is read over every draw index whose draw is scored in both I 0.30 and I 0.40. It holds if, for each such index and arm, every line cell with fate NOT ERASED in I 0.30 is NOT ERASED in I 0.40. The exceptions are listed.
- **M.** This is read over the lowest cell of every column line of every scored draw in the three sets.
  - It holds if every one with v3 > 0.9696 has fate NOT ERASED and every one with v3 < 0.9686 has fate ERASED. The exceptions are listed with their sets, draws and arms, and all three v_j.
  - M reads not scorable if fewer than three lowest cells have v3 in (0.9696, 0.9721], or fewer than three have v3 in [0.9661, 0.9686).

**Other priors.** Each other prior is a separate block under its giver's name, written in MARKS_erase_spec.md before Grok's seal step and scored the same way. A reviewer's block, if given, is written blind from this text, which has no marks.

**Readings, not scored:**
- the clean row's arms and crossings, beside ES_ANCHORS.out;
- the buffer hashes of the clean starts, beside ES_ANCHORS.out;
- DX1 and DX2;
- every arm's crossings by rung. For each cell not erased, whether its slip-last junction crossed at all, and at which rungs;
- the near-rule cells, line by line, in every set, whether they agree or differ;
- the faces kept by each cell not erased (all four, or which);
- the single-only rule's hits, false alarms, misses and quiets;
- per set, the differing cells beside the differing lines;
- the failing column lines by what fired, against the PRED counts;
- **the draws' own brackets,** per set and pooled. For each line, report the highest level among cells that slipped (fate ERASED), the lowest level among cells that held (NOT ERASED), and the number of cells within 0.003 of the line. A bracket is clean if the highest slipped level is below the lowest held one.
  - the triple line: the lowest cells (rank 3), by v3;
  - the pair line: rank-2 cells on lines with v3 < 0.9686, by v2;
  - the single line: rank-1 cells on lines with v2 < 0.9754 and v3 < 0.9686, by v1;
  - the row line: row-line cells, by slip-last τ;
- C 0.30 against I 0.30: the failing lines by what fired, and the differing cells, with row lines and column lines kept apart;
- per set, the clip counts and the batch means, and C 0.30's pooled correlations.

## What each answer means (named before the run)
- **A, B and C holding.** On fresh τ-only draws to size 0.40, with the junctions either independent or sharing a column offset, the line erase at point B ends as the rule calls, within line counts that the desk scans' measurement width alone would rarely exceed (CAL_ALLOWANCES.out). A miss on A, B or C says the spec is off by more than the scans could resolve, or is missing a part; D, F and M say which.
  - **Missing:** the differing cells say where. Each one's v_j − L_j or τ − 0.9833 says whether it sits at a line or far from one.
  - If A misses while B and C hold, the shared offset added the errors. The rank of each differing cell says whether the triple line was involved.
- **D holding.** The rule's only errors are within 0.0005 of a line, where the scans' step and the turned junction's shift already leave room.
  - **Missing:** a cell more than 0.0005 from every line went the other way. Something the rule leaves out moved it: another junction of the cell or line, another line's cells, or the stored pattern.
- **E holding.** Turning one line in the erase sense never touched a cell off that line, in any set.
- **F holding.** The pair and triple lines found on E-C6's clean row hold on fresh draws, with unequal levels and on all three columns, wherever a line is decided clearly (more than 0.0005 from every line).
  - **Missing:** the joint lines sit somewhere else on spread draws. The listed lines say whether they sit higher or lower.
- **G holding.** The counting part of the spec is needed: without it, more column cells would be called wrong.
  - **Not scorable:** the draws never put two or three column cells between the lines, so the joint part was not tested by the draws. J still tests it on the designed rows.
- **H holding.** Within this letter, the row erase does not depend on whether the rest of the grid is stored. Only two patterns are compared: D1 1111 and D0 1100.
- **I holding.** The new lines, column 2 and row 8, follow the rule as the old lines do. The full grid is symmetric under a shift by four sites, so a miss here would point at something the shift does not carry.
- **J holding.** Mixed levels in a column follow the counting rule:
  - a stiff top cell does not pull a second cell at 0.9740 into holding (DC1);
  - one stiff cell plus two cells between the triple and pair lines hold together (DC2), and they do not when the two are under the triple line (DC3);
  - an unequal triple holds or slips on its lowest cell's side of the triple line (DC4 and DC5);
  - unequal pairs, columns 2 and 10, and the single line on column 2 behave as on column 6;
  - the turned junction and the verticals do not move a call made 0.0014 or more from the line (DI1, DI2).

  **Missing:** the rows that fail say which part of the counting rule is wrong. If DC1 fails, a stiff top cell pulls the pair line lower than the 0.97562 seen with the top cell at 0.9810.
- **K holding.** The row band 0.9828 to 0.9831 shows no joint effect: pairs and triples there, on all three rows and with only row 0 stored, all erase. Stiff cells do not pull cells in the band into holding (DR7, DR8), and row 8's single line sits where row 0's and row 4's do (DR9, DR10).
  - Above 0.98312 a single cell can already fail (the scans' bracket runs to 0.98344), so the designed rows probe the band only up to 0.9831. The rest of it is the single line's own uncertainty, and it lies inside the near band.
  - **Missing:** rows have a joint effect too, in a band the joint check did not reach.
- **L holding.** More spread never turns a cell that held back into one that slips.
- **M holding.** The draws place the triple line within 0.0005 of 0.9691, for lowest cells next to every mix of levels the three sets produced, most of them from C 0.30. By the plain map's arithmetic, that is the line a fab meets first at tight spread.
  - **Missing:** the exceptions say which side.
    - Lowest cells that held below 0.9686 put the line lower, or show it moving with the other two cells' levels; DC13 and DC14 bear on this.
    - Lowest cells that slipped above 0.9696 put it higher.
- **C 0.30's correlation of 0.5** is a design choice, made to put many lines near the triple line. It is not a claim about any process's correlation.
- **If C 0.30's PRED count of lowest cells within 0.002 of 0.9691 is under 6,** the set put fewer lines near the triple line than designed, and M rests mostly on I 0.30 and I 0.40. Letter 3 says so, whatever M reads.
- **DX1 and DX2 (readings).** How far a weak turned junction (0.93) moves each line. A NOT ERASED fate in either says that, at that level, the spec's one-junction form errs on the side of calling a cell erased.
- **For a fab.** These answers place the lines, count where each one bound on these draws, and say whether one junction per cell is enough to call a cell's fate. The triple line sits 0.0091 above the nominal τ. Whether a process can hold it, and what any answer means for a built device, is Tom's reading after the run. Nothing here is a device result.

## Not this file
- No noise, inertia, read current or time. A turn is a ladder of static rests, a T = 0 stand-in for a slow full turn, slow going forward and instant coming back.
- No write and no write arm. Writes are still the half of the device without a spec.
- τ spread only. There is no J spread, and no J and τ spread together. In tau_point the erase passed every J draw to size 0.75, and at 1.00 E-C10 failed on 4 of 20. A fab spec will need both spreads at once, in a later letter.
- One correlated draw model: a shared offset along physical columns. There are no offsets along rows, no gradients, and no correlation between columns.
- One point, (0.817, 0.96).
- Two stored patterns only: the full grid (D1 1111) and row 0 alone (D0 1100). There is no line with an empty cell on it and no column erase with only its column stored.
- The rule reads one junction per cell. The turned junction's shift (about 0.0003 for a change of about 0.022) and the pair line's drop next to a stiff cell (0.97562 against 0.97588) are not in it. They are what the near band allows for.
- No erase followed by a write, and no repeated erase.
- No J knob during a turn. No tilt except the side tilt that makes X. No nudge. No conversions to rates, lifetimes or barriers.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Flagged for the desk's read-through
- **F1. Settings.** Each row's Setting is Setting(name, J = per-bond J, τ = per-bond τ), with w and β at the library's defaults, as CW_TS_ANCHORS.py builds it. Letter 0 checks an isotropic Setting built the same way against setting('tau', 0.96, 'all').
- **F2. Lines and sense.** The six lines' bonds are in the line table. The erase sense turns a row line by +t and a column line by −t, as in tau_point's erase arms.
- **F3. Double roles.** Each of the 18 horizontal site bonds is turned by one line and is slip-last on the line crossing it. A cell's two horizontal bonds swap roles between its row erase and its column erase.
- **F4. Comparisons.** The rule's comparisons are strict, on float64 τ as drawn, with no rounding. A τ printed as 0.98330000000000006 is above 0.9833 only if the float is.
- **F5. PRED timing.** The PRED block needs only the drawn τ. It is printed after the batch means and before the first draw's first relaxation, with its hash, and Letter 2 recomputes part of it from rebuilt draws.
- **F6. Designed starts.** A designed row's start is the clean D1 1111 (D0 1100 for DR6) relaxed under the designed Setting. It must rest with its full set, at index 0 with one zero mode.
- **F7. ξ.** ξ is drawn and unused, so η is the second normal draw of each generator, as in the v2 rule and tau_point.
- **F8. One η.** One η per draw index serves every set. C 0.30 adds the column offsets ζ to it.
- **F9. C 0.30.** ζ is drawn third, so η, and with it I 0.30 and I 0.40, are the same as if ζ were not drawn. The clip applies to u, so each junction's spread matches I 0.30's. c(b) is x for H(x, y) and 12 + x for V(x, y). Letter 0 prints the pooled correlations as a check of the build.
- **F10. Buffer hashes.** The desk's buffers for D0 1100 and D1 1111, and for the ends of E-R0, E-C10, E-R4 and E-C6, match tau_point's bit for bit. Its P3, G and X buffers, and E-R0s's end buffer, do not, although every energy matches to 4e-13 and E-R0s's return test matches to every printed digit. Tom's reading: since D0 1100 and D1 1111 match bit for bit, a NumPy difference is unlikely, and tau_point probably printed the hash of a different array for those four. Buffers are a reading in Letter 0 either way, and only the two arrays' buffers can stop the file. Letter 2's replays compare the script only with itself.
- **F11. The near band.** 0.0005 covers the scans' brackets (about 0.0003 wide) and the turned junction's shift at size 0.40 (about 0.00017 for one standard unit of η, using the scans' slope).
- **F12. The pair line next to a stiff cell.** The rule uses 0.9759. The sweep with (6,0) held at 0.9810 put the pair line at 0.97562, inside the near band.
- **F13. Not erased means any face kept.** In tau_point every cell not erased kept two of its four faces (a partial cell). The fate counts any kept face, and the faces are listed.
- **F14. Line 8.** E-R8 turns the grid's row y = 8. It has nothing to do with the standing line 8.
- **F15. Pace.** About 138,550 relaxations, as in the table below. At tau_point's pace (28,690.5 s for 139,126 relaxations, about 0.206 s each), that is about 7 h 56 min. The desk ran the clean row at about 0.105 s each. The library check adds about 240 s.

| Rows | Relaxations |
|---|---|
| Settings check (the isotropic ground) | 1 |
| Clean row: 4 settles (P3, G, X's two steps), 2 pattern starts, 7 turns of 64 | 454 |
| Designed rows: 29 × (1 start + 64) | 1,885 |
| Draws: 3 settles and 7 turns of 64 (451 each), 300 draws | 135,300 |
| Replays: 4 × (3 + 3 × 64), and DC2 and DR3, 2 × 65 | 910 |
| **Total** | **138,550** |

- **F16. Lines and cells.** A line is one arm on one scored draw. A, B, C and I count differing lines, because one misjudged line can flip up to three cells; cells are reported beside them. F sets aside lines near the rule, the band D allows for. The allowances are the smallest counts that the desk's model of the scans' measurement width exceeds rarely (CAL_ALLOWANCES.py and .out, DECISION_LOG_corr_row_addendum.md).
- **F17. Marks.**
  - Tom's marks and any named blocks are in MARKS_erase_spec.md. Grok hashes it at the seal step and prints its hash beside the seal, before the script's first relaxation. It is read only to score.
  - A statement left unmarked is reported unmarked: whether it holds is reported, and it is scored neither hit nor miss.
  - The marks are set before Grok's go, without computing any seed, draw or PRED line from the seal.

## Choices, as sealed
1. **Draws per set:** 100, about the size of tau_point's run.
2. **The sets:** I 0.30, C 0.30 and I 0.40. DECISION_LOG_corr_row.md gives the alternatives not taken: ρ 0.3 or 0.7, C at 0.25, and keeping I 0.20.
3. **Writes:** left out. The role scans showed they need two numbers per side, not one threshold.
4. **Designed rows:** 27 scored rows and 2 readings.
5. **Allowances and band:** A two lines, B two, C four and I three. The near band is 0.0005, and M uses the same margin.
6. **Designed rows run blind.** They are predictions here, not run at the desk. Running them at the desk first would have turned them into anchors and taken them out of the test.

## Changes from draft 1 (Tom, Nov 30)
1. **I 0.20 is replaced by C 0.30.**
   - At 0.20 the rule's own calls would almost never fire the triple line, so the letter could barely see the line where the plain map says a fab meets it.
   - C 0.30 shares an offset along each physical column, at correlation 0.5. It has the same per-junction spread as I 0.30 and the same cost as the set it replaces.
   - The model is Elsa's call, logged before draft 2 was built (DECISION_LOG_corr_row.md, 782af5f9…132b).
2. **The statements.**
   - Statement M reads the triple line from the lowest cells' fates.
   - A now reads C 0.30.
   - L reads I 0.30 against I 0.40.

   The allowances were set again after draft 2 (below).
3. **Designed rows.** DC13 and DC14 put two stiff cells beside one cell just under, or just over, the triple line.
4. **Readings.** The draws' own brackets for each line are new.
5. **Not this file.** It now names J spread, and J and τ spread together, as left for a later letter, and writes as the half without a spec.

## Changes from draft 2 (Tom's check, Nov 30)
1. **The probe cut is sealed.** If C 0.30's count of lowest cells within 0.002 of 0.9691 is under 6, Letter 3 says so. Elsa's earlier cut of 8 was in her log only, and fired about 1 time in 10 on a correct build; it is retired.
2. **The calls are rechecked in full.** Letter 2 recomputes the whole PRED block from rebuilt draws and checks its hash.
3. **The code check comes first.** The rule's code check is the first item of Letter 0, before the script relaxes anything.
4. **The hash stop names the two arrays.** Only the files' hashes and the two arrays' buffer hashes can stop the file. The clean starts' buffers are a reading.
5. **Lines, not cells.**
   - A, B, C and I count differing lines, with cells beside them.
   - The allowances are A two, B two, C four and I three, set by the desk's calibration (DECISION_LOG_corr_row_addendum.md).
   - F sets aside lines near the rule.
6. **The marks file.** Marks move to MARKS_erase_spec.md, hashed with the seal, so the letter could be sealed before the marks were set.
7. **F10** carries Tom's reading of the buffer mismatch.

## Still open
- **Marks.** Tom's block and any other named block, in MARKS_erase_spec.md, set before Grok's seal step.
- **The plain map.** What's settled, what's a reading, what's open. It is in PLAIN_MAP.md beside this text. It is not part of the letter.

Nothing is written until the hash is printed.
