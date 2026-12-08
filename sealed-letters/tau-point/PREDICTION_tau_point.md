# PREDICTION — the two-line write at the τ point (every bond at τ = 0.96, every vertical J at 0.817 of the horizontal): pattern_write's writes, two writes at the lower τ edge, and the line erases, under spread in J alone and in τ alone, at four sizes each (T = 0)

Final for sealing (Nov 28). Drafted by Pip at Tom's request from Elsa's desk results and the MW cell-window run, and revised the same day after Tom's decisions on the run: the τ-only row first, 20 draws per size, the skew arms off the spread draws, the ±3 sd clip on both rows, MW2 kept and the ladders as written. Tom set his marks on Nov 28 before the seal. The seal is the SHA-256 Grok prints before the first relaxation. Nothing is deposited.

The design follows the plan proposed with Elsa's desk results and approved by Tom: pattern_write's structure at the new design point, with spread in J only and spread in τ only as separate rows, and a per-cell rule sealed alongside. It answers three questions in one run:
- does the wider clean window survive spread;
- which kind of spread matters more;
- is the tolerance local to each cell, read by its role.

The credit is blended: Tom's direction and coaching, including the choice to test the window under spread before trusting it, and his decisions on draft 3 (τ-only first, 20 draws, the skew arms, and the clip); Elsa's τ scan, desk checks, role mapping, the choice of the point and the single-cell run on MW1 and MW2; the reviewers' notes on the window scan (the count, the 41 losses inside the window, the role question, the τ margin, the τ-shift estimate and the clip); and Pip's draft. It builds on pattern_write (seal 959a3f19…85d3, outcome 8a53ec01…2ca8), split_write (seal 77aba00c…54bb, outcome d044afb2…15a8) and the v2 draw rule (78664457…4bc9). Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.

**What pattern_write found, as recorded** (OUTCOME_pattern_write.md, READ). At τ = 0.94 and Jv/Jh = 0.795, with spread in J and τ together, the six-arm write passed 30, 28, 16, 7 and 1 of 30 draws at sizes 0.05, 0.1, 0.15, 0.25 and 0.5. The line erase passed all 30 at every size. Tom's marks scored 4 of 10: A, E, G and H hit; B, C, D, F, I and J missed. J missed: the write with the widest clean margin, DW2, failed most often (48 failed draws over the five sizes). So a wider clean window is a lead, not a verdict, and this letter tests it under spread before anything rests on it.

**Where this comes from (desk checks, unsealed, clean rows on the 12 × 12 torus at T = 0 unless stated).** A "full check" runs all 32 patterns × 4 writes (W2, W6, W104, W108), 128 cases. A "five-arm" result uses LW1, LW2, HW1, DW1 and DW2 only, and is an upper bound on the full window.
- **The point.** τ = 0.96 on every bond, Jv/Jh = 0.817.

| | Window | Margin at the point | Full check |
|---|---|---|---|
| Ratio, at τ = 0.96 | 0.759–0.874 | −0.058 / +0.057 (7.1% / 7.0% of the ratio) | all 128 pass at 0.759, 0.817 and 0.874 |
| τ, at ratio 0.817 | 0.945–0.971 | −0.015 / +0.011 | all 128 pass at 0.945 and 0.971; exactly 4 fail at 0.944 |

  (CW_TAU_VERIFY.out. The ratio edges were found in 0.001 steps, CW_TAU_WINDOW.out.)
- **What fails just outside each edge** (CW_TS_ANCHORS_ALL.out, CW_TAU_VERIFY.out).
  - Ratio 0.758: DW1 loses (10,0) on the vertical side.
  - Ratio 0.875: LW1 loses (10,0) and LW2 loses (2,0), both on the horizontal side.
  - τ 0.944: W6 on D0 0101, 0110, 1101 and 1110 each lose (2,0) on the horizontal side. These are the patterns with R stored and exactly one of U and D. None is among pattern_write's arms. Those arms first fail at τ 0.943 (DW1, (10,0), horizontal side). This letter adds W6 on 0101 and on 0110 as MW1 and MW2. CW_TAU_EDGE_CASES.out shows the four patterns, and five of pattern_write's arms, passing at τ 0.952, 0.948, 0.946 and 0.945.
  - τ 0.972: HW1 and HW2 half-write the empty cells of column 6: faces 42, 54, 90 and 102, with (6,4) and (6,8) partial.
- **The line erase at the point.** All 128 erase runs pass: the four lines turned alone the other way (row 0, column 10, row 4, column 6) over all 32 patterns (CW_TAU_ERASE.out; the desk note calls this file erase96.out).
- **At the point, every arm of this letter lands as named** (CW_TS_ANCHORS_ALL.out). All fifteen arms pass on the clean row. Every pass with a partner comes back exactly: energies within 2e-13, site phases within 2e-8 after one common shift.
- **Why this point, and not the fallback.** The spread per unit size is 0.03 in τ and 0.05 (relative) in J. The tight τ side, 0.011, is about 0.37 of the τ spread per unit size. The ratio margin, about 7%, is about 1.4 of the J spread per unit size. So τ is the binding constraint. The fallback (0.965, 0.832) passes all 128 cases at its centre (CW_TAU_VERIFY.out), but its window, 0.764–0.900, and its τ margin, −0.015 / +0.008, are five-arm upper bounds, and its tight τ side is narrower. The τ centre at ratio 0.817 is about 0.958; it has not been scanned.
- **τ through critical current** (Pip's arithmetic from the letter's g, not a desk check). g′(τ)/g(τ) is about 2.08 at τ = 0.96, so 0.03 of τ moves a junction's Ic by about 6.25%, against 5% for 0.05 of relative J.
- **The τ band** (context; spacing 4).

| τ | Window | Width | Basis |
|---|---|---|---|
| 0 | no stored cell rests at any ratio 0.6–1.0 | none | CW_BIT_EXISTS.out |
| 0.50, 0.80, 0.90 | closed | none | five arms |
| 0.94 | 0.783–0.805 | 0.022 | full set (CW_EDGE_SCAN.out, pattern_write) |
| 0.96 | 0.759–0.874 | 0.115 | full set at both edges and 0.817 |
| 0.965 | 0.764–0.900 | 0.136 | five arms; all 128 pass at 0.832 |
| 0.97 | 0.802–0.915 | 0.113 | full set at both edges and 0.858 |
| 0.98 | 0.908–0.978 | 0.070 | five arms |
| 0.99 | none from 0.74 to 1.05 | none | five arms |

  Below about 0.94 the vertical-side edge climbs past the horizontal-side edge. Above about 0.97 the turned column line half-writes its empty cells, which sets the lower edge and shuts the window at 0.99.
- **Losses by role in pattern_write** (PW_ROLES.out). Each write arm exposes the stored cells on its two turned lines. Over the six write arms and 150 draws there were 2,250 exposed stored cells and 252 losses.

| Role, relative to the written cell | Lost | Exposed | Flagged by the window | Flagged and survived | Lost inside the window |
|---|---|---|---|---|---|
| Same row, just left | 157 | 900 | 227 | 106 | 36 |
| Same row, just right | 35 | 900 | 209 | 177 | 3 |
| Same column | 60 | 450 | 145 | 87 | 2 |
| **Total** | **252** | **2,250** | **581** | **370** | **41** |

  - (10,0) and (2,0) dominate because they are the cells just left of the written cell in the W2 and W6 arms, and (10,0) is also DW2's column cell. Every cell is an even shift of every other, so the concentration is a matter of role, not site.
  - Every loss was a cell on one of the two turned lines. No stored cell off both lines was lost.
- **The common window does not explain every loss** (PW_SIDES.out). The window, 0.7825 / 0.8055, flagged 581 cells. 209 were lost on the side their numbers pointed to, 2 on the other side, and 370 survived. Of the 1,669 inside it, 41 were lost (18 vertical, 23 horizontal). So it accounts for 211 of the 252 losses, not all of them. Any rule sealed here must not be over-claimed.
- **Single-cell windows** (CW_CELL_WINDOW.out, and CW_CELL_WINDOW_MW.out for MW1 and MW2). Each disturbs only one exposed cell's turned bond (strengthening it lowers the turned number t) or only its untouched horizontal bond (weakening it raises the untouched number u), everything else clean. The disturbance is by J, or by that bond's τ (the τ axis), with t and u read in critical-current terms. These are single-case edges, found to about 0.001; they are not checked on all 128 cases.

| Role (arm, cell) | (0.94, 0.795) J axis: t_low / u_high | (0.96, 0.817) J axis | (0.96, 0.817) τ axis |
|---|---|---|---|
| Row, just left (LW1 (10,0); LW2 (2,0) the same) | 0.7761 / 0.8044 | 0.7331 / 0.8729 | 0.7316 / 0.8440 |
| Row, just left (HW1 (2,0)) | 0.7737 / 0.8149 | 0.7305 / 0.8851 | 0.7288 / no edge down to τ 0.30 |
| Row, just left (MW1 (2,0); MW2 (2,0) the same) | — | 0.7322 / 0.8787 | 0.7302 / no edge down to τ 0.30 |
| Row, just right (LW1 (6,0)) | 0.7550 / 0.8336 | 0.7420 / 0.9061 | 0.7406 / 0.8584 |
| Column (DW2 (10,0)) | 0.7690 / 0.8229 | 0.7244 / 0.8947 | 0.7241 / 0.8537 |
| Common window (uniform ratio) | 0.7825 / 0.8055 | 0.7585 / 0.8745 | — |

  - On the turned side, J and τ give the same edge within 0.002, so critical current is the right variable there.
  - On the untouched side it is not. A τ deficit fails sooner than a J deficit of the same critical current, except in HW1's pattern: the cell just left fails at 0.8440 instead of 0.8729. A rule written only in critical current should under-flag τ-driven horizontal-side losses, and the τ-only row is where that would show. This fits the post-hoc finding that, at every size, the cells pattern_write lost had lower τ on their junctions than the ones it kept, by 0.4 to 0.8 of the spread in that mean (PW_TAU_CHECK.out). That finding is correlational.
  - MW1 and MW2 give the same four edges on cell (2,0) (CW_CELL_WINDOW_MW.out). Both clean arms pass at E −997.465555196385, matching the main-row anchors; MW2's energies agree with MW1's within 2e-12. g(0.96) is 1.6666666666648284. The passing and failing cases:

| Edge | Value | Passing case | Failing case |
|---|---|---|---|
| J axis t_low | 0.7322 | f 1.115752, E −997.860725797855 | f 1.116424, E −1001.218464667741, (2,0) vertical |
| J axis u_high | 0.8787 | f 0.929738, E −997.230328789019 | f 0.929179, E −1000.486996734338, (2,0) horizontal |
| τ axis t_low | 0.7302 | τ 0.994734, E −997.316589305424 | τ 0.995039, E −996.441861112617, (2,0) vertical |
| τ axis u_high | none | still passing at τ 0.30, E −1006.699144949703 | — |

  A single junction cannot push MW's (2,0) out on the horizontal side along τ, yet a uniform τ of 0.944 fails W6 on that side. So the lower τ edge is collective, not single-junction. The per-role single-cell rule should be expected to under-flag losses near that edge in the τ-only row. That is one reason I compares the two rows, and it is also where F, which uses the by-axis rule, may miss: in the τ-only row that rule never flags MW's cell just left as horizontal.
- **A per-role rule tested on pattern_write** (PW_ROLE_RULE.out). The rule uses the J-axis edges at (0.94, 0.795) for each arm's roles, fixed from clean physics, not fitted to the outcome.

| Rule | Flagged and lost | Flagged and survived | Lost unflagged | Total errors |
|---|---|---|---|---|
| Common window (baseline) | 211 | 370 | 41 | 411 |
| Per-role, single-cell edges | 155 | 99 | 97 | 196 |

  It halves the total errors but misses more losses: 55 of its 97 misses are cells just left. Neither rule wins on every count, so both are sealed here, with the metric fixed before the seal.

**Notes carried from the desk and the reviews.**
- **The inside-window residual.** 41 of pattern_write's 252 losses sat inside the clean window. The window explains 211 of 252.
- **The two-cell concentration** is by role, not by site.
- **Monotonicity.** In pattern_write, LW1 failed draw 22 at size 0.15 and draw 21 at 0.25, and passed them at 0.5. The write as a whole was monotone on every draw. This letter does not claim monotonicity for any single arm.
- **0.35% critical-current spread at size 0.05** is Fable's estimate, not a measured number. (Pip's arithmetic agrees if the J and τ parts of one junction's spread at τ 0.94 add in quadrature: about 0.25% each, 0.35% together. That is still an estimate.)
- **The τ-shift estimate** (from the review; an estimate). Between τ 0.96 and 0.97 the window's centre moves about 0.04 for every 0.01 of τ. At pattern_write's largest size, a cell's mean τ had a spread of about 0.0066 (PW_TAU_CHECK.out: 0.00657), which would move its window by about 0.03, roughly half the half-width. That is one reason the τ-only row is kept separate.
- **A wider clean window is a lead, not a verdict.** In pattern_write, J missed.
- **The draw rule's τ clip.** v2 clips τ at 0.99, only 0.03 above a 0.96 base: at size 1.0 about one bond in six would clip, and at 0.5 about one in forty-five (2.3%). This letter changes the clip (The rows' Settings).
- **Pattern_write's Code section** named the draft-1 anchors file, CW_PW_ANCHORS.py 6028fae2…420b (Elsa's slip). Its Letter 0 table named a839049e…4402, the file actually checked, and that check passed. This letter names every file by the hash computed on the file it cites, except CW_CELL_WINDOW_MW.py and .out, whose hashes are as Tom reported them (the files are not on the drafting machine).

This letter asks, at one design point, how much spread in J alone and how much spread in τ alone the two-line write tolerates on pattern_write's patterns and on the two patterns that set the lower τ edge. It asks whether the line erase still holds, and whether losses can be told in advance from each exposed cell's own numbers, read by its role. T = 0. No noise, no time, no bias.

## Standing block
- This letter is written, saved and hashed before the script's first relaxation. The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No row, arm, rung or relaxation is dropped or rerun without being reported.
- Letters 0 and 1 run in order, and Letter 1 runs only if Letter 0 read as named. Letter 2 runs whatever Letter 1 shows. Letter 3 scores.
- The batch means (Letter 0) are printed and flushed to the log before any relaxation of any draw.
- Results are the classes, sets, energies and eigenvalues of static rests, the labels and crossings of each run, the pass counts, the per-bond J, τ and Ic, the per-junction numbers, the per-cell rules' flags, and the return tests' two differences. No rate, lifetime, error rate or temperature scale is named, and no barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Code
**From the library.** The script imports one project file, SHAPE_LIB.py. It is checked against its full SHA-256 before anything runs and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From the library the script uses Setting, setting('tau', 0.94, 'all') for the Settings check, relax, index_zero, energy, dset, the label helpers and A0, as CW_PW_ANCHORS.py (a839049e…4402) and CW_TS_ANCHORS.py (116186ae…5117) do. Each row's Setting is Setting(name, J = the row's per-bond J, τ = the row's per-bond τ), with w and β left at the library's defaults. A is passed to relax as its own argument. The library is not edited.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in the script header:**
- the row Settings, the two kinds of scaled draws and the clip;
- the shift and the pattern starts;
- the drives and the turn, in both senses and skewed either way;
- the fifteen arms and their classes;
- g, the per-junction numbers and the side of each loss;
- the three per-cell rules and their counts;
- partial cells, and the return test with its partners;
- the batch means and the score.

Code from CW_TS_ANCHORS.py (116186ae…5117), CW_WIN_LIB.py (9b33a0ba…a276), CW_PW_ANCHORS.py (a839049e…4402) and the sealed pattern_write runner may be reused where the rule is the same. The pattern_write runner's hash is printed beside this script's. The MW single-cell edges come from CW_CELL_WINDOW_MW.py (0989f664…857a) and .out (db59e868…7f99), hashed as reported; those files are not imported at run time. The full hashes are in Letter 0.

## Question
Every bond is at τ = 0.96 and every vertical junction at 0.817 of the horizontal ones, and a write always turns both lines. Under spread in J alone, and under spread in τ alone, does each write land only its cell and leave every other stored cell as it was? This is asked on pattern_write's six writes and on the two writes that set the lower τ edge. Does each line, turned alone the other way, clear its line and nothing else with every cell of the grid stored? At what size of each spread does each stop holding in every draw? Can the losses be told in advance from each exposed cell's own numbers, by its role, and better than by the common window?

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
| **W2, row leading** | row 0 and column 2, the row line 1.0 rad ahead | forward | writes (2,0) (a reading, clean main row only) |
| **W2, column leading** | row 0 and column 2, the column line 1.0 rad ahead | forward | writes (2,0) (a reading, clean main row only) |

- **Half-selected cells.** In a write, the other cells on the driven row are reached by the row line only, and the other cells in the driven column by the column line only.
- **Roles.** Relative to a written cell (X, Y), mod 12:
  - **the cell just left** is (X − 4, Y): (10,0) for W2, (2,0) for W6 and (6,4) for W104;
  - **the cell just right** is (X + 4, Y): (6,0) for W2, (10,0) for W6 and (2,4) for W104;
  - **a column cell** is any other cell in the written column.
- **The shift.** Moving a state by (dx, dy) takes the phase at site x + 12y to site ((x + dx) mod 12) + 12((y + dy) mod 12). Only dx in {−8, −4, 0} and dy in {0, 4, 8} are used. A0 (A0[V(x,y)] = πx, every other A0 zero) is unchanged up to whole turns by an even dx and by any dy, and even shifts keep the ground's chirality.
- Letter 0 prints the head and tail sites and the names of the 36 site bonds in the table and the fifteen line bonds, and confirms them. Any miss stops the file.

## The rows' Settings
- **Clean, at the point.** J = 1 on every horizontal bond and 0.817 on every vertical bond; τ = 0.96 on every bond.
- **Clean ratio-edge rows** are built the same way at ratios 0.758, 0.759, 0.874 and 0.875, with τ = 0.96.
- **Clean τ-edge rows** are built the same way at τ = 0.944, 0.945, 0.971 and 0.972 on every bond, with ratio 0.817.
- **τ-only draws.** J as on the clean row (1 horizontal, 0.817 vertical). τ_b = 0.96 + 0.03 s c(η_b).
- **J-only draws.** J_b = 1 + 0.05 s c(ξ_b), then times 0.817 on every vertical bond. τ_b = 0.96 on every bond.
- **The clip.** c(z) = max(−3, min(3, z)): each standard normal is clipped at three standard deviations before it is scaled. The clip is the same at every size and in both rows. It replaces v2's clips (J to [0.5, 1.5], τ to [0.80, 0.99]). At the largest τ-only size, 0.4, τ stays within 0.96 ± 0.036, that is [0.924, 0.996], below 1. At the largest J-only size, 1.0, J stays within [0.85, 1.15] before the vertical factor. For a standard normal, 0.27% of values lie beyond ±3, about 0.78 of a draw's 288 bonds. Because the clip acts before scaling, the same bonds clip at every size: 0.27% at 0.4 as at 0.05. (Under v2's 0.99 clip, the share at 0.4 would be 0.62%, one-sided.) The actual count is printed per draw and per row.
- The per-unit spreads, 0.05 relative in J and 0.03 in τ, are v2's. A size s is a multiple of them, so the two rows' sizes are each in their own spread's units.

## One turn
**A turn** of a drive, from a start:
1. For each rung t = k/10, k = 1, 2, …, 62 (Python float division), then t = 2π (2 × math.pi), relax with A = A0, each driven bond's A moved by −t or +t as its line and sense give. Each relaxation starts from the previous end.
2. **Return:** relax with A = A0.

At t = 2π every offset equals A0 up to a full turn, so the Return is the record's return to A0. The turn is slow going forward and instant coming back, as in pattern_write.

**A skewed turn** (SKEW-R, SKEW-C; clean main row only) has 73 rungs. Let t_k = k/10 for k = 1 to 62, t_63 = 2π, t_k = 2π for k > 63 and t_k = 0 for k ≤ 0. At rung j (j = 1 to 73), the leading line's offset is t_j and the lagging line's is t_(j−10). Then the Return at A0. In SKEW-R the row line leads; in SKEW-C the column line leads. Each rung is named by its two offsets, row|column.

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
**On each clean row,** from the row's own rested arrays, as CW_TS_ANCHORS.py builds them:
- **P3:** PARKED_3x2_t060.npy relaxed under the row's Setting. It must rest as [8, 9, 10, 140, 141, 142], index 0, one zero mode, no labels. It is used only to make X.
- **G (ground):** GROUND_chiralA_H05.npy relaxed likewise. It must rest as [], index 0, one zero mode, no labels.
- **X (X0 at (10,0)):** from the row's rested P3, the side tilt (a copy of A0 with A[16] = A0[16] + π), relaxed, then relaxed under A0. It must rest as [9, 10, 141, 142], index 0, one zero mode. The tilt step's labels are expected to be H(8,0) −1, and the A0 step's none.
- **A pattern start** is named by its diagonal mode and its LRUD bits, as in "D0 1000". Its cells are T, the line-mates whose bit is 1, and, in D1, the four diagonal cells. The start is the relaxation of G + Σ (shift(X) − shift(G)) over its cells. Each shift moves site (10,0) to that cell's site (dx = X − 10, dy = Y), so T's term is X − G. It must rest as the union of its cells' faces, index 0, one zero mode, no labels.

Eleven pattern starts are used: D0 1000, D0 1100, D0 0111, D0 1111, D1 1000, D1 0100, D1 1111, D0 0101, D0 1101, D0 0110 and D0 1110. D0 1101 and D0 1110 are only partners for the return test. The edge rows build only those their arms and partners need.

**On each draw:** G is GROUND_chiralA_H05.npy relaxed under the draw's Setting. Each of the eleven pattern starts is the clean main row's rested start relaxed under the draw's Setting. Each must rest with its set, index 0 and one zero mode, and its settle labels are recorded. P3 and X are not made on the draws.

On the clean rows every start must rest as named, or the file stops in Letter 0. A draw any of whose twelve starts fails is reported with what it became and left out of that size's scored set.

## The arms
| Arm | Start | Drive | Passes if the end set is |
|---|---|---|---|
| **LW1** (low ratio edge) | D0 1000 | W2 | the start's set plus (2,0)'s faces (D0 1100's set) |
| **LW2** (low ratio edge, re-write) | D0 1100 | W6 | the start's set |
| **HW1** (high ratio edge) | D0 0111 | W6 | the start's set plus (6,0)'s faces (D0 1111's set) |
| **HW2** (high ratio edge, re-write) | D0 1111 | W6 | the start's set |
| **DW1** (diagonals full, written column) | D1 1000 | W2 | the start's set plus (2,0)'s faces |
| **DW2** (diagonals full, written row) | D1 0100 | W104 | the start's set plus (10,4)'s faces |
| **MW1** (lower τ edge) | D0 0101 | W6 | the start's set plus (6,0)'s faces (D0 1101's set) |
| **MW2** (lower τ edge) | D0 0110 | W6 | the start's set plus (6,0)'s faces (D0 1110's set) |
| **E-R0** | D1 1111 | ER0 | the start's set minus row 0's cells |
| **E-C10** | D1 1111 | EC10 | the start's set minus column 10's cells |
| **E-R4** | D1 1111 | ER4 | the start's set minus row 4's cells |
| **E-C6** | D1 1111 | EC6 | the start's set minus column 6's cells |
| **E-R0s** | D0 1100 | ER0 | [] |
| **SKEW-R** (reading, clean main row only) | D0 1100 | W2, the row line leading by 1.0 rad | the start's set |
| **SKEW-C** (reading, clean main row only) | D0 1000 | W2, the column line leading by 1.0 rad | the start's set plus (2,0)'s faces (D0 1100's set) |

Every pass also needs the end at index 0 with one zero mode, no cap hit and a usable χ-sum. Labels never decide a pass.

The **write** is the eight arms LW1, LW2, HW1, HW2, DW1, DW2, MW1 and MW2. The **six-arm write** is pattern_write's six (the write without MW1 and MW2); it is a reading. The **line erase** is the five arms E-R0, E-C10, E-R4, E-C6 and E-R0s. A draw **passes the write** if all eight write arms pass, and **passes the line erase** if all five erase arms pass. SKEW-R and SKEW-C run on the clean main row only, as a reproduction and a reading, and are scored nowhere.

**Why these.**
- LW1, LW2, HW1, HW2, DW1 and DW2 are pattern_write's six writes, kept so the two letters' arms match.
- MW1 and MW2 are two of the four writes that set the lower τ edge at this point: they pass at τ 0.945 and lose (2,0) on the horizontal side at 0.944, where pattern_write's arms all still pass. The τ-only row can only test that edge if one of them is an arm. Both are kept: they share the edge, and their stored line-mate differs (D in MW1, U in MW2), so each draw samples the edge twice.
- The five line erases are pattern_write's, unchanged.
- SKEW-R and SKEW-C were read under spread in pattern_write (column-first passed fewer draws at every size). Here they run on the clean main row only, to confirm the turn at the new point. Dropping them from the draws saves 148 relaxations a draw, 23,680 over the 160 draws, the cost of about 28 draws.

**Stray faces and partial cells.**
- **A stray face** is a face at the end that is not in the start's set and, for a write arm, not among the written cell's faces.
- **A partial cell** is one of the nine cells with one, two or three of its four faces in the end set.

**A failed arm is classed,** by the first class that applies:
1. **Unclassified:** a cap is hit, the end is at index ≥ 1 or has a second zero mode, or the run is unusable.
2. **Lost:** a face that is in both the start's set and the arm's pass set is missing.
3. **Missed:** LW1, HW1, DW1, DW2, MW1, MW2 or SKEW-C, the arms that write an empty cell, does not end with all four of the written cell's faces.
4. **Not erased:** an erase arm ends with a face of a cell it should clear.
5. **Stray:** the end has a stray face.

For every run, whatever its class, these are listed: the faces added and lost, the lost cells, the written cell if missed, the cells not erased, the partial cells and the stray faces.

## Rows
- **Clean main (τ 0.96, ratio 0.817):** all fifteen arms. The reproduction check and readings. Never scored.
- **Clean edges,** one step either side of each edge of the full-check window. Each builds P3, G and X, and the starts its arms and partners need. Asserted, never scored.
  - Ratio 0.758 and 0.759 (τ 0.96): DW1.
  - Ratio 0.874 and 0.875 (τ 0.96): LW1 and LW2.
  - τ 0.944 and 0.945 (ratio 0.817): MW1 and MW2.
  - τ 0.971 and 0.972 (ratio 0.817): HW1 and HW2.
- **τ-only draws.** Four sizes, s = 0.05, 0.1, 0.2 and 0.4, with 20 draws each, the thirteen arms of the write and the line erase. This row is run first.
- **J-only draws.** Four sizes, s = 0.25, 0.5, 0.75 and 1.0, with 20 draws each, the same thirteen arms. This row is run second.
- Draw k, for k = 0 to 19, takes numpy.random.default_rng(seed("taupoint:" + str(k))), drawing ξ = standard_normal(288) and then η = standard_normal(288). The τ-only row uses η and the J-only row uses ξ. The generator always draws ξ first, then η, so the numbers do not depend on which row runs first. The same ξ and η serve every size of their row, so a draw index is one pattern of disorder at every size.
- **Why these sizes.** In each spread's own units, the τ-only ladder runs from 0.05 to 0.4 and the J-only ladder from 0.25 to 1.0. The tight clean margins are about 0.37 (τ) and 1.4 (ratio) of the spread per unit size, so each ladder runs from well inside its margin to past it. The τ-only ladder is finer and lower because its margin is smaller in its units. Size 1.0 is v2's full spread in J. τ-only sizes above 0.4 are not run; the clip and the half-writes near τ 0.97–0.99 would mix in. This choice is about resolving each row's threshold; it states no expected result.
- **Why 20 draws, not 30.** Twenty draws resolve all-pass from clear failure, and a borderline size can be rerun later on fresh seeds. Two rows of four sizes at 30 draws would cost about 1.6 times pattern_write; twenty also keep the run near pattern_write's length (Flagged, F12).
- **Why τ-only first.** τ is the binding constraint and the open question, where MW1, MW2 and the collective edge are tested, so it is the row we have if a run is interrupted.

## Seeds
- HASH is this file's SHA-256, in lowercase hex. seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- The only labels are "taupoint:0" to "taupoint:19". No other seed may be used: no registry seed, no earlier letter's hash, and no desk-check string. These labels are new; none has been used.

## g(τ), the per-junction numbers, the side of a loss and the return test
TH = numpy.linspace(0, π, 400001). g(τ) is the largest value of sin(TH)/sqrt(1 − τ sin²(TH/2)) over TH, as in pi_forecast. Ic = J g(τ), with J including the vertical factor.

**Per-junction numbers.** For a cell (X, Y), let **Vbar** be the mean Ic of its vertical pair. Then **v_L** = Vbar / Ic of its left bond, and **v_R** = Vbar / Ic of its right bond. Both equal 0.817 on the clean main row. In a write arm, a half-selected cell's **turned number** t is v_L if the cell is on the driven row and v_R if it is in the driven column. Its **untouched number** u is the other one: v_R on the driven row, v_L in the driven column.

**The side of a loss.** It is read for every cell, in any arm, whose four faces are all in the start's set and in the arm's pass set but not all in its end set. The rule is split_write's and pattern_write's:
- **The loss rung** is the first rung, the Return included, at the end of which none of the cell's four faces is in the set.
- **The bonds that count** are the cell's four site bonds that have crossed at least once on any rung up to and including the loss rung, whether or not their crossings later cancel.
- **The side.** If both bonds of the vertical pair count and not both horizontal bonds, the loss is on the **vertical side**. If both horizontal bonds count and not both vertical bonds, it is on the **horizontal side**. Anything else, or no loss rung, is **other**.

On the clean rows the vertical side is the low-ratio failure and the horizontal side the high-ratio one; at the lower τ edge the loss is on the horizontal side. The edge rows run the rule on both sides (CW_TS_ANCHORS_ALL.out).

**The return test.** Each passing arm that has a partner is compared with it:
- LW1 with the D0 1100 start, HW1 with D0 1111, MW1 with D0 1101 and MW2 with D0 1110;
- LW2 and HW2 each with its own start;
- E-R0s with G;
- on the clean main row also SKEW-C with D0 1100 and SKEW-R with its own start.

DW1, DW2 and the other four erase arms have no partner. Two numbers are reported:
- the end energy minus the partner's;
- the largest site-phase difference after removing one common shift, with site 0 as the anchor and each difference wrapped into (−π, π].

A pass **comes back exactly** if the first is within 1e-9 and the second within 1e-6. It is asserted on the clean rows and is a reading on the draws.

## The per-cell rules (sealed with this letter)
Three rules are fixed here, from clean desk numbers and not from any outcome. Each flags, before the run, which exposed cells it expects to be lost. They are scored on every write arm of every scored draw.

**The exposed cells.** In each write arm, the exposed cells are the stored half-selected cells: the stored cells on its driven row or in its driven column, other than the written cell. There are 19 per draw:

| Arm | Start | Cell | Role | t | u |
|---|---|---|---|---|---|
| LW1 | D0 1000 | (10,0) | just left | v_L | v_R |
| LW1 | D0 1000 | (6,0) | just right | v_L | v_R |
| LW2 | D0 1100 | (2,0) | just left | v_L | v_R |
| LW2 | D0 1100 | (10,0) | just right | v_L | v_R |
| HW1 | D0 0111 | (2,0) | just left (HW edges) | v_L | v_R |
| HW1 | D0 0111 | (10,0) | just right | v_L | v_R |
| HW2 | D0 1111 | (2,0) | just left (HW edges) | v_L | v_R |
| HW2 | D0 1111 | (10,0) | just right | v_L | v_R |
| DW1 | D1 1000 | (10,0) | just left | v_L | v_R |
| DW1 | D1 1000 | (6,0) | just right | v_L | v_R |
| DW1 | D1 1000 | (2,4) | column | v_R | v_L |
| DW1 | D1 1000 | (2,8) | column | v_R | v_L |
| DW2 | D1 0100 | (6,4) | just left | v_L | v_R |
| DW2 | D1 0100 | (2,4) | just right | v_L | v_R |
| DW2 | D1 0100 | (10,0) | column | v_R | v_L |
| MW1 | D0 0101 | (2,0) | just left (MW edges) | v_L | v_R |
| MW1 | D0 0101 | (10,0) | just right | v_L | v_R |
| MW2 | D0 0110 | (2,0) | just left (MW edges) | v_L | v_R |
| MW2 | D0 0110 | (10,0) | just right | v_L | v_R |

The first fifteen rows are the cells and roles of PW_ROLE_RULE.out (role_rule.py).

**The flag.** A cell is flagged **vertical** if t < t_low of its role. Otherwise it is flagged **horizontal** if u > u_high of its role. Otherwise it is not flagged. Each rule differs only in its edges:

| Edge set | Common window | Per-role, Ic form (J-axis edges) | Per-role, τ-axis edges |
|---|---|---|---|
| Just left: LW1, LW2, DW1, DW2 | 0.7585 / 0.8745 | 0.7331 / 0.8729 | 0.7316 / 0.8440 |
| Just left: HW1, HW2 | 0.7585 / 0.8745 | 0.7305 / 0.8851 | 0.7288 / none |
| Just left: MW1, MW2 | 0.7585 / 0.8745 | 0.7322 / 0.8787 | 0.7302 / none |
| Just right | 0.7585 / 0.8745 | 0.7420 / 0.9061 | 0.7406 / 0.8584 |
| Column | 0.7585 / 0.8745 | 0.7244 / 0.8947 | 0.7241 / 0.8537 |

Each entry is t_low / u_high. "None" means the cell is never flagged horizontal: no edge was found down to τ 0.30 (CW_CELL_WINDOW.out for HW1; CW_CELL_WINDOW_MW.out for MW1 and MW2).
- **The common window** uses the full-check window at τ 0.96, midway between the last passing and first failing ratios: 0.7585 and 0.8745.
- **The per-role rule, Ic form,** uses the J-axis single-cell edges at (0.96, 0.817). It reads every cell in critical-current terms, whatever moved.
- **The per-role rule by axis** uses the J-axis edges in the J-only row (so it equals the Ic form there) and the τ-axis edges in the τ-only row.
- **MW1 and MW2's cell just left uses the measured edges above.** On the τ axis their untouched side has no edge, as in HW1, so the by-axis rule never flags that cell horizontal in the τ-only row. Draft 1 assigned them the LW1 edges; this draft replaces that assignment with the run.

**The counts.** For each rule, in each row, per size and summed over the row's four sizes:
- **flagged and lost:** flagged on either side and lost on any side, with the number lost on the side other than the flag reported beside it;
- **flagged and survived;**
- **lost unflagged;**
- **total errors:** flagged and survived plus lost unflagged.

These are the counts of PW_ROLE_RULE.out. On pattern_write, at its own point and with its own edges, they were 211 / 370 / 41 = 411 for the common window and 155 / 99 / 97 = 196 for the per-role rule. Those numbers are a reference, not a target: the point, the edges, the arms and the spread all differ here.

Also reported, per row: the losses by role; the lost cells on the horizontal side, and how many of them the per-role Ic form did not flag horizontal; the same for the by-axis rule.

## Letter 0: inputs and checks
Expected hashes. Seven files and the two .npy inputs are carried from PREDICTION_pattern_write.md, whose Letter 0 checked them and passed: drawing_card_v2.py, SHAPE_LIB.py, SHAPE_LIB_CHECK.py, CRITERIA_plain_ffxy.md, PREDICTION_uniform_array_v2.md, PREDICTION_split_write.md and OUTCOME_split_write.md. They are not on the drafting machine, so they were not rehashed for this draft. CW_CELL_WINDOW_MW.py and .out are on Tom's machine, not the drafting machine; their hashes, sizes and line-ending counts are as Tom reported them (script 6,682 bytes, CR 0, LF 194; output 1,429 bytes, CR 10, LF 10). Every other hash below was computed on the file it names (CW_PW_ANCHORS and CW_EDGE_SCAN from pattern_write_bundle.zip, the rest from tau_point_desk_checks.zip and the pattern_write files).
```
drawing_card_v2.py                  9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SHAPE_LIB.py                        1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                  235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
CRITERIA_plain_ffxy.md              8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828
PREDICTION_uniform_array_v2.md      78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9
PREDICTION_split_write.md           77aba00c1aa10373554a1a41616b660b7d8ba9b4a6a7de92c68483a89c3654bb
OUTCOME_split_write.md              d044afb28d569564727e68776d41600edd310582e6f68bbcb1f2fbcb47f915a8
PREDICTION_pattern_write.md         959a3f1986208eaf6ec872961da922d722b101b1f6cf14a76a978fde0bcb85d3
OUTCOME_pattern_write.md            8a53ec01a6e74c11ffc0c779fd8ab66de9a83e7430b53c763e127047b3842ca8
CW_PW_ANCHORS.py                    a839049e05ab19b727ef5b29c97c56085f2e5870f6b5663729f2063feb7a4402
CW_PW_ANCHORS.out                   b6bd96f4c1988fd8ef69497cddd72e9f133e5104dce992c77d06c764530b8de4
CW_EDGE_SCAN.py                     310f83ecf03ad0d91ddda7ee2cc228b6a10d08890a30060e445d0ff69649e5a3
CW_EDGE_SCAN.out                    fe0f4ef0870ec73a221b0df40aa2d05fa51b20e825d38b47dbd8a43541abbac7
DESK_RESULTS_tau_point.md           fe9830769f2a76621115ed348054c9bb48fff1639071515a99fafd5f25a53806
CW_WIN_LIB.py                       9b33a0ba1f7a294e9b88739fd6fe6bb9ce0bef01769748373433728d7746a276
CW_TS_ANCHORS.py                    116186aebc4ce4f3426b97f7bef5f9cdf0e872a06e12f5c20e1aae0497145117
CW_TS_ANCHORS_ALL.out               8bf6a5202b0c254e5e3f1b27ff0051529f27c6a7243b23b3d9b6e585586e1cb6
CW_TAU_WINDOW.py                    22c3557e5ff854468e765c105e176d887602cf016bacebb700479e6977269b04
CW_TAU_WINDOW.out                   246a4210e92e196dc0432860dc2771218231c00e30f21685a97dafbb1740bf9c
CW_TAU_VERIFY.py                    bcf278b77e1529c1e7b79c97d16bf003f8c1e7542afe93aa5849d57c44119332
CW_TAU_VERIFY.out                   dda89b9b8abf18e8f4262fe38269620adbf98bf258c9dee9602c5db7a331ef1f
CW_TAU_ERASE.py                     f6125342780137de9263b2926dfa7535b864abfdb91383446638da4022a04f04
CW_TAU_ERASE.out                    6e7481decb1eb538aa66475e88cf81aa813a2123830a9c646524df2f91e02a2f
CW_TAU_EDGE_CASES.py                de8e09f28575e9bbc987d130963ffa5d9dd6e434691e973628c4ccdc502c2ebc
CW_TAU_EDGE_CASES.out               b1f483445a421667c065ee68149090ddb52626374ebf209696272375754b8215
CW_CELL_WINDOW.py                   105a1fac59f3c06502345e3502338e9cc9de5a2c86f2422ba3060f2c8bdbab2b
CW_CELL_WINDOW.out                  1ada4273a31b420cd651cd9c124e251599f654c9074799972fef1c992ec288f0
CW_CELL_WINDOW_MW.py                0989f6640c6b373e08e37b2c3f200fee4892cded99d0d64085970f8ab2f3857a
CW_CELL_WINDOW_MW.out               db59e8681235f09d9b2500145e488010776f532711eaf3d8d86398f6d6147f99
pw_analysis/rows.py                 1129fd7adba67bc6cec42dc2c714b1b91d7fe7241b914e98d5ea96cbb159d456
pw_analysis/role_rule.py            a1a11dd6aacebcbb52b5d92eb72f99b3662b481b409d4e499cfa883d25301831
pw_analysis/PW_ROLE_RULE.out        ba5373e99c248fae8efe0a6c3820b30cc8f0c8b2c5810946599d387c6032b791
pw_analysis/sides.py                1e0c1aa4e9fc6a398eb9c9609e50af40e75ab7be96ca8f9b98fc5b7926d64ddd
pw_analysis/PW_SIDES.out            fb248217a2b6115e169f8452a84a983afdb7647d727cabd0b21edbbf05c12a3a
pw_analysis/roles.py                b35e3c12771f531f02a66a4c5fd1907e6b3557489024a7885cafcf610c1bd765
pw_analysis/PW_ROLES.out            0db3ab6c495f4aaff9f29ea46ed8597547eb758f318309bfd7a55a01b7c1b174
pw_analysis/tau_check.py            8d1a481b09e767ed3d0b89657a7fc1305fc1a54f48cb77f405cce2b20b57dc4c
pw_analysis/PW_TAU_CHECK.out        363e8e7f80155befc4bb872f9557b597ba296d1c22f987b90b0790a7a0e1e2e9
GROUND_chiralA_H05.npy (ground)     file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                    buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **Hashes.** All are checked before anything runs, SHAPE_LIB.py against the full hash; any miss stops the file. Earlier files are hashed for provenance only; nothing is read from them at run time. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. The desk note cites CW_TS_ANCHORS.out, CW_TS_ANCHORS_MW.out and erase96.out; those are inside CW_TS_ANCHORS_ALL.out and CW_TAU_ERASE.out, the names used here.
- **Bond names,** as in the cell table and the line list.
- **Settings.** A Setting built the same way with τ 0.94 on every bond and no vertical factor must equal setting('tau', 0.94, 'all') in J, w, τ and β. It must also give the clean ground's E −1138.056800749073 within 1e-9, as in pattern_write. Print J and τ on bonds 18, 20, 21 and 285 in the clean main Setting: J 1, 1, 0.817 and 0.817; τ 0.96 on all four.
- **Clean starts,** each within 1e-9, each with the set, index, zero modes and labels named under Starts, as in CW_TS_ANCHORS_ALL.out:

| Row (τ, Jv/Jh) | P3 | G | X |
|---|---|---|---|
| 0.96, 0.817 (main) | −1006.617598361622 | −1011.508626095871 | −1007.825226825365 |
| 0.96, 0.758 | −974.645306479418 | −979.372772044076 | −975.837446186172 |
| 0.96, 0.759 | −975.185286601548 | −979.915562627957 | −976.377648936953 |
| 0.96, 0.874 | −1037.712352641824 | −1042.757128186946 | −1038.938921445979 |
| 0.96, 0.875 | −1038.259574941156 | −1043.307011030310 | −1039.486506295863 |
| 0.944, 0.817 | −1025.174881731636 | −1030.040211438439 | −1026.375864592629 |
| 0.945, 0.817 | −1023.996731993638 | −1028.863660124929 | −1025.198126865320 |
| 0.971, 0.817 | −994.212472288709 | −999.121321289868 | −995.424735334118 |
| 0.972, 0.817 | −993.098585225206 | −998.009060618740 | −994.311272236373 |

| Row (τ, Jv/Jh) | Start | E |
|---|---|---|
| 0.96, 0.817 | D0 1000 | −1004.348591596557 |
| 0.96, 0.817 | D0 1100 | −1001.078421414984 |
| 0.96, 0.817 | D0 0111 | −997.297443523834 |
| 0.96, 0.817 | D0 1111 | −993.975028274442 |
| 0.96, 0.817 | D1 1000 | −990.310737492025 |
| 0.96, 0.817 | D1 0100 | −990.310737492026 |
| 0.96, 0.817 | D1 1111 | −980.853194417774 |
| 0.96, 0.817 | D0 0101 | −1000.761938761056 |
| 0.96, 0.817 | D0 1101 | −997.465555196385 |
| 0.96, 0.817 | D0 0110 | −1000.761938761056 |
| 0.96, 0.817 | D0 1110 | −997.465555196385 |
| 0.96, 0.758 | D1 1000 | −959.041492744415 |
| 0.96, 0.759 | D1 1000 | −959.569073274184 |
| 0.96, 0.874 | D0 1000 | −1035.318045277142 |
| 0.96, 0.874 | D0 1100 | −1031.893889856204 |
| 0.96, 0.875 | D0 1000 | −1035.863171209573 |
| 0.96, 0.875 | D0 1100 | −1032.436391437460 |
| 0.944, 0.817 | D0 0101 | −1019.346961103882 |
| 0.944, 0.817 | D0 1101 | −1016.066030667475 |
| 0.944, 0.817 | D0 0110 | −1019.346961103882 |
| 0.944, 0.817 | D0 1110 | −1016.066030667475 |
| 0.945, 0.817 | D0 0101 | −1018.167081643083 |
| 0.945, 0.817 | D0 1101 | −1014.885188486301 |
| 0.945, 0.817 | D0 0110 | −1018.167081643083 |
| 0.945, 0.817 | D0 1110 | −1014.885188486301 |
| 0.971, 0.817 | D0 0111 | −984.862669865390 |
| 0.971, 0.817 | D0 1111 | −981.529245880689 |
| 0.972, 0.817 | D0 0111 | −983.746082060779 |
| 0.972, 0.817 | D0 1111 | −980.411654521013 |

- **Reproduction (asserted), clean main row,** as in CW_TS_ANCHORS_ALL.out. Every arm passes and ends at index 0 with one zero mode. End energies are within 1e-9. Net labels are exactly:

| Arm | End E | Net labels |
|---|---|---|
| LW1 | −1001.078421414984 | H(1,0) −1, H(2,0) +1 |
| LW2 | −1001.078421414984 | H(5,0) −1, H(6,0) +1, V(6,0) +1, V(6,11) −1 |
| HW1 | −993.975028274442 | H(5,0) −1, H(6,0) +1 |
| HW2 | −993.975028274442 | H(5,0) −1, H(6,0) +1, V(6,0) +1, V(6,11) −1 |
| DW1 | −987.233428656442 | H(1,0) −1, H(2,0) +1 |
| DW2 | −987.085403446366 | H(9,4) −1, H(10,4) +1 |
| MW1 | −997.465555196385 | H(5,0) −1, H(6,0) +1 |
| MW2 | −997.465555196385 | H(5,0) −1, H(6,0) +1 |
| E-R0 | −990.860128312507 | H(1,0) +1, H(2,0) −1, H(5,0) +1, H(6,0) −1, H(9,0) +1, H(10,0) −1 |
| E-C10 | −990.608123794710 | H(9,0) +1, H(10,0) −1, H(9,4) +1, H(10,4) −1, H(9,8) +1, H(10,8) −1 |
| E-R4 | −990.860128312507 | H(1,4) +1, H(2,4) −1, H(5,4) +1, H(6,4) −1, H(9,4) +1, H(10,4) −1 |
| E-C6 | −990.608123794710 | H(5,0) +1, H(6,0) −1, H(5,4) +1, H(6,4) −1, H(5,8) +1, H(6,8) −1 |
| E-R0s | −1011.508626095871 | as E-R0 |
| SKEW-R | −1001.078421414984 | H(1,0) −1, H(2,0) +1, V(2,0) +1, V(2,11) −1 |
| SKEW-C | −1001.078421414984 | H(1,0) −1, H(2,0) +1 |

  MW1 and MW2 come from the second run in CW_TS_ANCHORS_ALL.out (row specs 0.817:0.96:MW1,MW2), whose P3, G and X match the first run's exactly.
- **Edge rows (asserted),** as in CW_TS_ANCHORS_ALL.out. Every end is at index 0 with one zero mode, with no missed write. End energies are within 1e-9, and net labels are exact.
  - **Ratio 0.758.** DW1 fails, class Lost: it loses (10,0) on the vertical side, loss rung 2.3, the bonds that count V(10,0) and V(10,11). It ends [1, 2, 5, 6, 37, 38, 41, 42, 49, 50, 53, 54, 85, 86, 89, 90, 97, 98, 101, 102, 133, 134, 137, 138], its start minus (10,0) plus (2,0), E −959.303275727870, net labels H(1,0) −1, H(2,0) +1, V(10,0) +1, V(10,11) −1.
  - **Ratio 0.759.** DW1 passes, E −956.628962711435, net labels as on the main row.
  - **Ratio 0.874.** LW1 and LW2 pass, each with E −1031.893889856204, net labels as on the main row.
  - **Ratio 0.875.** LW1 fails, class Lost: it loses (10,0) on the horizontal side, loss rung 1.9, the bonds that count H(9,0) and H(10,0). It ends [1, 2, 5, 6, 133, 134, 137, 138], E −1035.863171209573, net labels H(1,0) −1, H(2,0) +1, H(9,0) +1, H(10,0) −1.
  - **Ratio 0.875.** LW2 fails, class Lost: it loses (2,0) on the horizontal side, loss rung 1.9, the bonds that count H(1,0) and H(2,0). It ends [5, 6, 9, 10, 137, 138, 141, 142], E −1035.863171209574, net labels H(1,0) +1, H(2,0) −1, H(5,0) −1, H(6,0) +1, V(6,0) +1, V(6,11) −1.
  - **τ 0.944.** MW1 fails, class Lost: it loses (2,0) on the horizontal side, loss rung 2.0, the bonds that count H(1,0) and H(2,0). It ends [5, 6, 9, 10, 93, 94, 105, 106, 137, 138, 141, 142], E −1019.346961103882, net labels H(1,0) +1, H(2,0) −1, H(5,0) −1, H(6,0) +1.
  - **τ 0.944.** MW2 fails the same way, ending [5, 6, 9, 10, 45, 46, 57, 58, 137, 138, 141, 142], with the same E and net labels.
  - **τ 0.945.** MW1 and MW2 pass, with E −1014.885188486301 and −1014.885188486300, net labels as on the main row.
  - **τ 0.971.** HW1 and HW2 pass, each with E −981.529245880689, net labels as on the main row.
  - **τ 0.972.** HW1 fails, class Stray: no cell is lost and (6,0) is written, but it ends with stray faces [42, 54, 90, 102] and partial cells (6,4) and (6,8). It ends [1, 2, 5, 6, 9, 10, 42, 45, 46, 54, 57, 58, 90, 93, 94, 102, 105, 106, 133, 134, 137, 138, 141, 142], E −972.661762422712, net labels H(5,0) −1, H(6,0) +1, H(6,4) +1, H(6,8) +1.
  - **τ 0.972.** HW2 fails the same way, with the same end and E. Its net labels are those plus V(6,0) +1 and V(6,11) −1.
- **Return checks (asserted).** On the clean main row every partnered arm comes back exactly, as in CW_TS_ANCHORS_ALL.out: LW1 and SKEW-C to D0 1100, HW1 to D0 1111, MW1 to D0 1101, MW2 to D0 1110, LW2, HW2 and SKEW-R to their own starts, and E-R0s to G. On the edge rows every passing partnered arm comes back exactly: LW1 and LW2 at ratio 0.874, MW1 and MW2 at τ 0.945, and HW1 and HW2 at τ 0.971. In the desk runs these agreed within 7e-13 in energy and 2e-8 in phase.
- Any mismatch on a clean row stops the file. Each end's E is printed beside CW_TS_ANCHORS_ALL.out.
- **Crossings (a reading).** Every clean arm's crossings by rung are printed beside CW_TS_ANCHORS_ALL.out, with any difference reported.
- **g.** g(0.96) must be 1.6666666666648284 within 1e-9. CW_CELL_WINDOW_MW.out reports that value. (CW_CELL_WINDOW.out prints it as 1.6666666667.)
- **Seeds and draws.** Print seed("taupoint:0") and seed("taupoint:19"), the first three ξ and η of draw 0, and the clip count per draw and per row (the number of |η_b| > 3 in the τ-only row and of |ξ_b| > 3 in the J-only row).
- **Batch means, before any draw is relaxed.** Per row and size, print the mean J and τ over the fifteen line bonds and over the eighteen vertical site bonds in the cell table, beside the mean over all 288 bonds. Flush the log.
- **The script's SHA-256** is printed.

## Letter 1
Run in order, flushing after each row:
1. the Settings check;
2. the clean main row;
3. the clean edge rows: ratio 0.758, 0.759, 0.874 and 0.875, then τ 0.944, 0.945, 0.971 and 0.972;
4. the τ-only draws by size, 0.05, 0.1, 0.2 and 0.4, each size's draws 0 to 19 in order;
5. the J-only draws by size, 0.25, 0.5, 0.75 and 1.0, each size's draws 0 to 19 in order.

For each row, report the starts. For each arm, report:
- the verdict, class, added and lost faces, lost cells, missed cell, cells not erased, partial cells and stray faces;
- E, index, zero modes, net labels, crossings by rung and crossing counts;
- for each lost cell, its side, loss rung and the bonds that count;
- for each passing arm with a partner, its return test.

For each draw, also report the J, τ and Ic of the 36 site bonds in the cell table, each cell's v_L and v_R, and, for each of the 19 exposed cells, its t, u and the flag of each of the three rules.

## Letter 2: code checks
- **Replay.** For draws 0 and 19 at the smallest and largest size of each row (τ-only 0.05 and 0.4; J-only 0.25 and 1.0), rebuild the twelve starts (buffer hashes must match) and rerun LW1, HW1, MW1 and E-R0. Every E, set, net label and crossing must match exactly. Print the end's buffer hash from both runs. If a draw is not counted in its size's scored set, replay its G settle instead.
- **Draws.** Rebuild draws 0 and 19 from fresh generators at those four sizes. J and τ must match exactly.

## Letter 3: score and priors
**The scored set** of a size is its draws whose twelve starts formed. Report its size, the draws left out and what they became. The clean rows are never in it.

**The file is INCONCLUSIVE** if Letter 0 stopped, any replay in Letter 2 does not match, or any size's scored set has fewer than 14 of its 20 draws. Otherwise it is READ.

**Two numbers per row,** used below. For a row and a part (the write or the line erase):
- **s\*** is the largest size of the row at which every scored draw passes that part, at that size and at every smaller size of the row. It is 0 if some scored draw fails at the row's smallest size.
- **f** is the smallest size of the row at which some scored draw fails that part. It is "none" if no scored draw fails at any size.

**Reported:**
- per row and size: the scored-set size, and the number of draws passing each arm, the write, the six-arm write, the line erase;
- per row: s\* and f for the write and for the line erase;
- every failed arm, with its class, faces, cells, net labels and crossings;
- for every lost cell in any arm: the cell and the arm; its role, if it is an exposed cell; the side of the loss, with its loss rung and the site bonds that count; v_L and v_R; and the J, τ and Ic of its four site bonds;
- per row and size, the smallest and largest turned and untouched numbers among exposed cells that kept their bits, and among those that lost them, split by side;
- per row, the losses by role (just left, just right, column), and any lost cell that is not an exposed cell;
- the per-cell rules' counts, as listed under The per-cell rules;
- per row and draw index, the sizes at which it passes the write;
- per row and size, the number of passing partnered arms that come back exactly, and every one that does not, with both of its numbers.

**Priors (no weight; each scored hit or miss).**

Tom's, set before the seal. Tom marks each statement below true or false. A statement marked true is a hit if it holds, and one marked false is a hit if it does not. A statement that reads not scorable is reported as not scorable, neither hit nor miss.
- A. J-only, size 0.25: every scored draw passes the write.
- B. J-only, size 0.5: every scored draw passes the write.
- C. τ-only, size 0.05: every scored draw passes the write.
- D. τ-only, size 0.1: every scored draw passes the write.
- E. Spread in τ costs more than spread in J, each in its own units: the τ-only row's write first fails at a size at which the J-only row's write still passes every draw.
- F. Tolerance is local, by role: in each row that loses a cell in a write arm, the per-role rule by axis flags more of the lost cells than it leaves unflagged.
- G. In the J-only row, the per-role rule (Ic form) makes fewer total errors than the common window.
- H. In the τ-only row, the per-role rule (Ic form) makes fewer total errors than the common window.
- I. Critical current alone under-flags τ-driven horizontal losses: the share of horizontal-side losses that the per-role rule (Ic form) does not flag horizontal is larger in the τ-only row than in the J-only row.
- J. The line erase holds: at every size of both rows, every scored draw passes the line erase.
- K. Losses stay on the turned lines: no write arm of any scored draw, in either row, loses a stored cell off its driven row and driven column.
- L. The write as a whole is monotone: in each row, no draw index fails the write at one size and passes it at a larger size.

**How each is read, fixed before the seal:**
- **A, B, C, D.** Holds if every scored draw at that size of that row passes all eight write arms. Any failing draw makes the statement not hold, and the draws and arms are listed.
- **E.** Read from the write's s\* and f in each row, with sizes in each row's own units (0.05 relative in J and 0.03 in τ per unit size). It holds if the τ-only row's f is no larger than the J-only row's s\*. It does not hold if the J-only row's f is no larger than the τ-only row's s\*. Otherwise the two rows' thresholds cannot be ordered on these ladders, and E reads not scorable. The four numbers are reported.
- **F.** For each row, summed over its four sizes, the per-role rule by axis's flagged-and-lost count is compared with its lost-unflagged count. F holds if, in every row with at least one lost exposed cell, flagged and lost is larger than lost unflagged. Any row where it is not makes F not hold. If neither row loses an exposed cell, F reads not scorable. The counts are reported by row and role.
- **G, H.** For the row named, summed over its four sizes, the per-role rule (Ic form)'s total errors are compared with the common window's. Holds if the per-role total is smaller. Equal totals do not hold. If neither rule makes an error and no exposed cell is lost in that row, it reads not scorable. Both rules' four counts are reported, per size and summed.
- **I.** In each row, summed over its sizes, take the exposed cells lost on the horizontal side and the number of them that the per-role rule (Ic form) did not flag horizontal (flagged vertical or not flagged). I holds if that share is larger in the τ-only row than in the J-only row. Equal shares do not hold. If either row has no horizontal-side loss of an exposed cell, I reads not scorable. Both shares and their counts are reported, with the same counts for the by-axis rule beside them.
- **J.** Holds if every scored draw at every size of both rows passes all five erase arms. Any failure makes J not hold, and the runs are listed with their classes.
- **K.** Read over every cell lost in a write arm, at every size of both rows. It holds if every lost cell is on the arm's driven row or in its driven column. Any other lost cell makes K not hold, and the runs are listed.
- **L.** For each row and draw index, list the sizes at which that draw passes the write (all eight arms), counting only sizes at which the draw is scored. Holds if, in both rows, no draw index fails the write at one size and passes it at a larger size. Any such draw makes L not hold, and the draws are listed. L is about the write as a whole only; single arms are a reading.

Tom's marks, set before the seal:

| A | B | C | D | E | F | G | H | I | J | K | L |
|---|---|---|---|---|---|---|---|---|---|---|---|
| true | true | true | true | false | true | true | true | false | true | true | false |

Other priors (by name), each a separate block under its giver's name, set before the seal and scored the same way. A reviewer's block, if given, is written blind and added here before the seal.

**Readings, not scored:**
- the clean rows' arms and crossings, SKEW-R and SKEW-C included;
- every arm's crossings by rung, with per arm the number of crossings and of bonds whose crossings cancel;
- which cells are lost, in which arms, and on which side, with their loss rungs;
- per row and size, the pass counts of MW1 and MW2 beside the other write arms;
- the six-arm write's pass counts, beside pattern_write's, noting that pattern_write ran both spreads together at another point;
- per-arm monotonicity, LW1 included, by draw index;
- t and u of every exposed cell, kept or lost, and their kept and lost ranges by side;
- for horizontal-side losses, t and u read together, since the untouched horizontal bond is in that race too;
- the per-cell rules' counts per size, and by role, and, in the τ-only row, how many of MW1's and MW2's horizontal-side losses each rule flagged;
- whether every written cell landed in LW1, HW1, DW1, DW2, MW1 and MW2, by row and size;
- the net labels of every passing write arm. Expected: the written cell's pair, H(X − 1, Y) −1 and H(X, Y) +1, plus, for a re-write, the site turn of the written cell's vertical pair;
- the return test of every passing partnered arm;
- partial cells and stray faces, per arm, row and size, and in particular any half-write of an empty cell on a turned column in the τ-only row;
- per row and size, the clip count and the batch means.

## What each answer means (named before the run)
- **A or B holding.** At that size of spread in J alone, at (0.96, 0.817), each of the eight two-line writes lands its cell and leaves every other stored cell as it was. **Missing:** at that size, some write costs a stored cell, misses or adds faces; the classes and cells say which.
- **C or D holding.** The same, under spread in τ alone. **Missing:** spread in τ alone already breaks a write at that size; the arms say whether it is the lower τ edge (MW1, MW2) or another.
- **E holding.** In v2's units, the write tolerates less spread in τ than in J at this point. What that means for a real junction process depends on that process's own spreads, which is Tom's reading. **Missing:** the J-only row failed at a size at or below where the τ-only row still passed. **Not scorable:** the thresholds fall between the same rungs of the two ladders, and this letter cannot order them.
- **F holding.** Most losses can be told in advance from the lost cell's own numbers, read by its role: the tolerance is local. **Missing:** in some row, more losses came from cells the rule did not flag than from cells it did, so something beyond a cell's own junctions decides. The lower τ edge is a case of that: it is collective, and the by-axis rule never flags MW's cell just left as horizontal.
- **G or H holding.** In that row, the per-role edges predict losses with fewer total errors than one common window. **Missing:** one common window did as well or better there.
- **I holding.** In the τ-only row, critical current alone misses a larger share of horizontal-side losses than in the J-only row, as the single-cell τ-axis windows suggest, and as the collective lower τ edge would also do: a uniform τ of 0.944 fails MW on the horizontal side while a single junction's τ cannot. The by-axis counts are reported beside I but do not decide it. **Missing:** critical current did as well under τ spread as under J spread.
- **J holding.** With every cell of the grid stored, each line turned alone the other way cleared its line and nothing else on every draw of both rows. **Missing:** an erase failed; the runs say which line and how.
- **K holding.** Under either spread, a write only ever cost cells on its own two lines.
- **L holding.** In each row, more spread never turned a failing draw into a passing one for the write as a whole.
- **None of these answers moves the design point after the seal.** If the point fails here, a new point is a new letter.
- The largest size at which every scored draw passes each part is the tolerance this design asks for, read as a count. Every one of 20 draws passing does not show that no draw at that size could fail. A wider clean window that does not survive spread would repeat what J showed in pattern_write. Whether a real process meets either tolerance, and what any answer means for a built device, is Tom's reading after the run. Nothing here is a device result.

## Not this file
- No noise, inertia, read current or time. A turn is a ladder of static rests, a T = 0 stand-in for a slow full turn.
- **The turn is slow going forward and instant coming back.** The Return jumps from a whole turn to A0. A slow return is a turn in the erase sense, and on the clean row it erased every bit on the returning lines (CW_CYCLE_CHECK.out, from split_write). How a device would make the forward turn slow and the way back instant is outside this file.
- One design point on the draws (0.96, 0.817). The edge rows are clean only. The fallback (0.965, 0.832) and the τ centre near 0.958 are not run.
- Spread in J and spread in τ are run separately, never together. A process with both would not be read off either row alone.
- Eight writes chosen by clean margin, not all 32 patterns. No skewed turn under spread. No line turned alone in the write sense. No knob erase.
- Spacing 4 only. Spacing 6 mixed wider spacing with lower exposure and is not used.
- No read, no sequence of writes, and no write after an erase.
- No J knob during a turn. No tilt except the side tilt that makes X. No nudge. No conversions to rates, lifetimes or barriers.
- Records and CANDIDATE.npy are not loaded; line 8 unstarted; 308a1c02 unstepped.

## Flagged for the desk's read-through
- **F1.** Each row's Setting is Setting(name, J = per-bond J, τ = per-bond τ), with w and β at the library's defaults, as CW_TS_ANCHORS.py builds it. On the J-only draws the vertical factor is applied after the clip. Letter 0 checks an isotropic Setting built the same way against setting('tau', 0.94, 'all').
- **F2.** The line bonds are 2, 10 and 18 (row 0), 98, 106 and 114 (row 4), 4, 100 and 196 (column 2), 12, 108 and 204 (column 6), and 20, 116 and 212 (column 10). Forward turns a row line by −t and a column line by +t; reversed is the opposite.
- **F3.** The shift is CW_TS_ANCHORS.py's. The diagonal cells use dx = −8 or −4 and dy = 4 or 8. Letter 0's sets and energies check it.
- **F4.** On each clean row, the pattern starts are built from that row's own rested G and X. A draw's pattern starts are the clean main row's rested starts relaxed under the draw's Setting. G is made on the draws as the ground file relaxed, because E-R0s is compared with it. P3 and X are not made on the draws.
- **F5.** The last rung is exactly 2π, then the Return at A0, as in CW_TS_ANCHORS.py.
- **F6.** One generator per draw index gives ξ then η, in that order, so the numbers do not depend on which row runs first. The τ-only row uses only η and the J-only row only ξ; each serves every size of its row. Letter 1 runs the τ-only draws first, then the J-only draws.
- **F7.** The clip c(z) = max(−3, min(3, z)) acts on ξ and η before scaling. v2's clips are not applied. On the τ-only row, τ stays within [0.924, 0.996] at size 0.4.
- **F8.** Pass rules use sets. Net labels are asserted on the clean rows and are readings on the draws. Crossings are listed by rung.
- **F9.** A re-write's net labels include the written cell's vertical pair: V(6,0) +1 and V(6,11) −1 in LW2 and HW2, and V(2,0) +1 and V(2,11) −1 in SKEW-R. This is a full turn of the cell's site, and it leaves the state as it was. It is asserted on the clean main row.
- **F10.** The skewed turns are CW_TS_ANCHORS.py's: 73 rungs and the Return, 74 relaxations each. They run on the clean main row only.
- **F11.** The return-test partners are fixed in the letter. LW1, HW1, MW1 and MW2 are compared with other starts, because a write into an empty cell should end in the start that already holds that cell. On the clean main row all nine partnered passes come back exactly.
- **F12.** Pace: about 139,126 relaxations, as in the table below. At pattern_write's pace (28,055.783 s for 131,330 relaxations, about 0.214 s each), that is about 29,700 s, 8 h 15 min. At Elsa's desk pace (about 0.12 s each), about 4 h 38 min. The library check adds about 270 s.

| Rows | Relaxations |
|---|---|
| Settings check | 1 |
| Clean main row: 4 settles (P3, G, X's two steps), 11 pattern starts, 13 turns of 64 and two skewed turns of 74 | 995 |
| Ratio edge rows at 0.758 and 0.759: 4 + 1 + 1 × 64 each | 69 each |
| Ratio edge rows at 0.874 and 0.875: 4 + 2 + 2 × 64 each | 134 each |
| τ edge rows at 0.944 and 0.945: 4 + 4 + 2 × 64 each | 136 each |
| τ edge rows at 0.971 and 0.972: 4 + 2 + 2 × 64 each | 134 each |
| Draws: 12 settles and 13 × 64 = 832 for the arms; 2 rows × 4 sizes × 20 draws = 160 draws | 844 each, 135,040 in all |
| Replays: 8 × (12 + 4 × 64) | 2,144 |
| **Total** | **139,126** |

- **F13.** The side of a loss needs the set at the end of every relaxation of every arm, from dset in the A0 frame, as CW_TS_ANCHORS.py records it. The bonds that count are taken over every crossing up to and including the loss rung, on any rung. The edge rows run the rule on both sides.
- **F14.** The return test removes one common shift, with site 0 as the anchor, and wraps each site's difference, as CW_TS_ANCHORS.py does. It costs no relaxation.
- **F15.** A partial cell is read on the nine cells only. A stray face is read over all 144 faces. A half-bit inside a cell is both.
- **F16.** The per-cell rules cost no relaxation. They read t and u from each draw's per-bond Ic, and the losses from each arm's own result. The edges are the numbers in the letter's table; CW_CELL_WINDOW.out and CW_CELL_WINDOW_MW.out are not read at run time.

## Changes from pattern_write
- **The point.** τ = 0.96 on every bond (was 0.94) and Jv/Jh = 0.817 (was 0.795). The full-check window is 0.759–0.874 in ratio and 0.945–0.971 in τ.
- **Two writes added,** MW1 and MW2, which set the lower τ edge. The write is now eight arms; the six-arm write is a reading.
- **Two kinds of spread, run apart.** A τ-only row at sizes 0.05, 0.1, 0.2 and 0.4, run first, and a J-only row at 0.25, 0.5, 0.75 and 1.0. pattern_write ran both together at 0.05 to 0.5.
- **20 draws per size,** not 30; the INCONCLUSIVE floor is 14 of 20, about the same share as 20 of 30.
- **The clip** is at three standard deviations on the unscaled normals, in place of v2's fixed bounds.
- **SKEW-R and SKEW-C** run on the clean main row only.
- **Edge rows** at both ratio edges and both τ edges, each with the arms that fail there.
- **Per-cell rules sealed,** with the comparison metric fixed: the common window, the per-role rule in Ic form, and the per-role rule by axis, each with flagged and lost, flagged and survived, lost unflagged and total errors.
- **Seeds** taupoint:0 to taupoint:19.

## Settled since draft 1
1. **MW1 and MW2's edges.** Elsa ran CW_CELL_WINDOW_MW.py on both arms' cell (2,0) at (0.96, 0.817), both axes. The measured edges replace draft 1's assignment of the LW1 edges. That open point is closed.

## Settled since draft 2 (Tom, Nov 28)
1. **The τ-only row runs first,** then the J-only row. τ is the binding constraint and the open question, where MW1, MW2 and the collective edge are tested, so it is the row we have if a run is interrupted.
2. **20 draws per size,** with the INCONCLUSIVE floor at 14 of 20. Twenty draws resolve all-pass from clear failure, and a borderline size can be rerun later on fresh seeds.
3. **SKEW-R and SKEW-C stay off the spread draws.** They were already read under spread in pattern_write, no statement here depends on them, and they still run on the clean main row.
4. **The clip is at three standard deviations on both rows.** It is symmetric, keeps the rows comparable, and clips only 0.27% of bonds, against v2's one-sided 0.99 clip.

## Settled before the seal (Tom, Nov 28)
1. **MW2 kept.** Its mate differs from MW1's (down on (10,8) in MW1, up on (10,4) in MW2), so under one η the two arms are a paired sample of the collective lower τ edge. It costs about 10,760 relaxations, about 38 min at pattern_write's pace.
2. **The size ladders as written,** τ-only 0.05 to 0.4 and J-only 0.25 to 1.0. The τ rungs bracket the tight side (0.011 of τ, about 0.37 of a size unit) and stop short of the half-writes near 0.97–0.99. The J rungs keep v2's full J spread, whose tails at 1.0 reach the ratio edges.

## Marks
- Tom's marks are in his block above (A true, B true, C true, D true, E false, F true, G true, H true, I false, J true, K true, L false). No other named block and no reviewer's block has been given.

Nothing is written until the hash is printed.
