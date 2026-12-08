# PREDICTION — a coincident write by a split full turn on an anisotropic τ array (every vertical J at 0.795 of the horizontal), with two line erases on the same array: check that only the crossing is written, that every other cell on its row and column stays as it was, and that each erase clears its line and nothing else, at five sizes of spread (T = 0)

Final, for the seal (draft 5 with Tom's calls entered, Nov 23). Drafted by Elsa on Nov 23 at Tom's request. Draft 2 took Fable's review of draft 1: the 0.1 size, flanking ratios at one size, the control on the clean row only, an erase arm on this array, a number for each turned junction, and the crossings kept. It also made changes forced by the desk checks Elsa ran for that review (Nov 23, listed below). Draft 3 took the review of draft 2: K could hold without saying anything, and the side of a loss was not defined when a cell's two bonds slip on separate rungs. Draft 4 took the review of draft 3:
- the turn is slow going forward and instant coming back;
- a tie-break for the flank size;
- wording for K;
- harmless misses of H listed apart;
- a test that each passing arm comes back to exactly the state it should;
- v_L and v_R read together for horizontal losses.

Draft 5 adds the marks: Tom's, which he set from Elsa's best guesses, and Elsa's own block. Nothing else changes from draft 4.

The credit is blended throughout: the design is Tom's and Elsa's together, from Tom's ideas (sent to Elsa before she drafted), direction and coaching; the desk checks are Elsa's, carried out under that direction; the reviews (Fable's of draft 1, and those of drafts 2 and 3) are blended with Tom's discussion; the spread sweep came from Tom's work with Grok on the row erase, carried over. Drafts 1 (242f790b…837f), 2 (e102b0fc…4605), 3 (2900e87a…888e) and 4 (cc2c87f4…87d0) were never sealed or run, so their seed labels are still unused and are kept. It builds on row_erase (seal 77ebbf97…0d42, outcome f889fe41…85d3), the v2 draw rule (78664457…4bc9), and the record's write, a pump of the pair H(9,0), H(10,0) through a full turn. Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.

**Where this comes from (desk checks, unsealed, clean rows unless stated).**
- **Static offsets do not write.** With a pair's offsets stepped up in 0.1 rungs and back down to A0, the ground came back at every peak tried: 3.4 to 6.2 for one pair alone, and 1.6 to 4.4 per line with the row and column offsets adding on the selected pair. A stored X0 under one line's offsets alone was erased from a peak of 1.7, below the 1.9 per line at which the added offsets first cross (CW_EXPLORE.out; the run was stopped before its last case).
- **The record's write is a pump.** The pair turned through a full turn, then returned to A0, writes the ground to X0 and leaves a stored X0 in place. J on row 0's horizontal bonds, or on the vertical bonds at row 0's sites, held at 0.6, 0.7, 0.8, 1.2, 1.5 or 2.0 during the pump, did not stop it (PUMP_INHIBIT_PROBE.out).
- **Split, the pump selects.** One line turns only a cell's left bond and the other only its right bond. A one-bond turn left an empty cell empty, and the two-bond turn at the crossing wrote. On the isotropic array a one-bond turn erased a stored X0, so every stored bit on the selected row and column was lost (SPLIT_PUMP_PROBE.out).
- **Which junction gives way.** With one stored X0 and one bond turned (CW_SIDES_CHECK.out): from Jv/Jh 0.78 to 0.82 the turned junction slips by itself and slips back, and the bit stays. At 0.70 to 0.76 the two vertical junctions at the cell's site slip first, and the bit is lost. At 0.84 to 0.90 the cell's two horizontal junctions slip first, with the erase labels, and the bit is lost. The left and right turns behave alike on the clean row. The side rule below reads the losses at 0.70 and 0.84 correctly. It also reads an erase whose two horizontal slips come on separate rungs (CW_SIDE_RULE_CHECK.out).
- **The five-cell window is narrower.** When the crossing is written while the half-selected cells are turned, all five write arms pass on the clean row from 0.785 to 0.805 in steps of 0.005, and fail at 0.780 and at 0.810 to 0.820 (CW_WINDOW_SCAN.out, CW_ANCHORS_2.out). Every failure is cell (6,0)'s bit, lost in WN and RW: through its vertical pair at 0.780, and through its horizontal pair from 0.810. Draft 1's 0.80 sat 0.005 inside the top edge. This draft uses the middle, 0.795. The edges lie between the steps, so the window reaches between 1.3% and 1.9% of the ratio on each side of 0.795.
- **At 0.795 every arm lands as named,** and the five write arms also pass at 0.785 and 0.805 (CW_ANCHORS_3.out).
- **A line turned the other way erases its line.** One line turned alone in the erase sense (left bonds by +t, or right bonds by −t) cleared every stored bit on its line, left the other line's bits and the empty selected cell as they were, and added nothing: at 0.785, 0.795 and 0.805 (CW_ANCHORS_3.out), and at 0.80 (CW_CYCLE_CHECK.out). The row knob at 0.2 still clears line 0 and keeps the ground at 0.795 (CW_ANCHORS_3.out).
- **Slow forward, instant back.** Bringing the lines back slowly after a write is a turn in the erase sense. One line brought back alone erased every bit on its line, the new one included; both together erased every bit on both lines (CW_CYCLE_CHECK.out, at 0.80). This letter's turn is slow going forward and instant coming back. The Return jumps from a whole turn to A0, and the landscape at a whole turn is the landscape at A0. For the same reason a full turn made all at once would do nothing: the write happens during the slow forward turn.
- **A passing arm comes back exactly.** On the clean main row each passing arm ends in the state it should equal: W in X, WN and RW in NX, R and C in N, KG in G, and ER and KN in the same state. The end energies agree within 4e-13 and the site phases within 3e-8 after one common shift. A copy of N twisted once around the torus has N's set but not N's energy or phases (CW_RETURN_CHECK.out). At T = 0 an exact return means one half-select stands for any number of them.
- **Net labels, not crossings.** On the clean rows a one-line turn slips the turned bonds and slips them back: the crossings cancel in pairs, and the bits keep their sets (CW_CROSSINGS_CHECK.out, CW_ANCHORS_3.out). Pass rules use sets; the label statement uses net labels.
- **Spread is the open question.** On four desk draws at v2's full spread (desk seeds), the one-cell test passed in one draw at 0.78 and in the same draw at 0.80. Two of the failing draws kept the bit under one bond's turn and lost it under the other's (ANISO_FINE_PROBE.out). The five-cell window is narrower than that one-cell test, and v2's J spread alone is 5%, so the sizes in this draft go down to 0.05 of v2's.

This letter asks how much spread the split write and the two line erases tolerate. T = 0. No noise, no time, no bias.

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
**From the library.** The script imports one project file, SHAPE_LIB.py, checked against its full SHA-256 before anything runs and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From it the script uses Setting, setting('tau', 0.94, 'all'), relax, index_zero, energy, dset, the label helpers and A0, as CW_ANCHORS_3.py (69d5840e…5828) does. Each row's Setting is Setting(name, J = the row's per-bond J, τ = the row's per-bond τ), with w and β left at the library's defaults. A is passed to relax as its own argument. The library is not edited.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in the script header:** the row Settings, the scaled draws, the shift and the multi-bit starts, the turn in both senses, the knob run, the nine arms and their classes, the flank-size rule, g, the per-junction numbers, the side of each loss, the return test, H's site-turn test, the batch means and the score. CW_ANCHORS_3.py, CW_SIDE_RULE_CHECK.py and CW_RETURN_CHECK.py may be reused where the rule is the same.

## Question
On an array whose vertical junctions are 0.795 of its horizontal ones, does turning a row line's left bonds and a column line's right bonds through a full turn write only the cell where they cross, while every stored and every empty cell that only one line reaches stays as it was? Does one line turned alone the other way, or the row knob at 0.2, clear its line and nothing else? At what size of spread does each stop holding in every draw, and does spread move the write's window or narrow it?

## Geometry, cells and lines
- Sites and faces are x + 12y. H(x,y) is bond 2(x + 12y) and V(x,y) is bond 2(x + 12y) + 1, so every odd bond is vertical. Indices are taken mod 12.
- **Cells.** A cell is the block of four faces around a site (X, Y), on a grid four sites apart (X in {2, 6, 10}, Y in {0, 4, 8}). Cell (X, Y)'s **left bond** is H(X − 1, Y) and its **right bond** is H(X, Y). Its **site bonds** are its left and right bonds and its **vertical pair** V(X, Y) and V(X, Y − 1). Five cells are used:

| Cell | Faces | Site bonds |
|---|---|---|
| (10,0), selected | [9, 10, 141, 142] | 18, 20, 21, 285: H(9,0), H(10,0), V(10,0), V(10,11) |
| (2,0), row only | [1, 2, 133, 134] | 2, 4, 5, 269: H(1,0), H(2,0), V(2,0), V(2,11) |
| (6,0), row only | [5, 6, 137, 138] | 10, 12, 13, 277: H(5,0), H(6,0), V(6,0), V(6,11) |
| (10,4), column only | [45, 46, 57, 58] | 114, 116, 117, 93: H(9,4), H(10,4), V(10,4), V(10,3) |
| (10,8), column only | [93, 94, 105, 106] | 210, 212, 213, 189: H(9,8), H(10,8), V(10,8), V(10,7) |

- **The row line** turns the left bonds of the three cells on row 0: bonds 2, 10 and 18.
- **The column line** turns the right bonds of the three cells in column 10: bonds 20, 116 and 212.
- **Senses.** **Forward** (the write sense): the row line's bonds by −t and the column line's by +t. **Reversed** (the erase sense): the row line's bonds by +t and the column line's by −t.
- **Half-selected cells.** (2,0) and (6,0) are reached by the row line only, and (10,4) and (10,8) by the column line only. The selected cell (10,0) is reached by both.
- **The knob.** J on row 0's twelve horizontal bonds, 0, 2, …, 22, multiplied by λ, as in row_erase.
- **The shift.** Moving a state by (dx, dy) takes the phase at site x + 12y to site ((x + dx) mod 12) + 12((y + dy) mod 12). Only dx in {−8, −4, 0} and dy in {0, 4, 8} are used. A0 (A0[V(x,y)] = πx, every other A0 zero) is unchanged up to whole turns by an even dx and by any dy, and even shifts keep the ground's chirality.
- Letter 0 prints the head and tail sites and the names of the twenty site bonds in the table and confirms them. Any miss stops the file.

## The rows' Settings
- **Anisotropic, at ratio r.** The row's J on every horizontal bond and r times the row's J on every vertical bond; τ as the row's own. The **main ratio** is 0.795; the **flank ratios** are 0.785 and 0.805. On a clean row, J = 1 and τ = 0.94 before the factor.
- **Isotropic control.** The clean row with no factor: J = 1 and τ = 0.94 on every bond. It runs on the clean row only.

## One turn, and one knob run
**A turn** with lines L (left bonds) and R (right bonds), in sense σ (+1 forward, −1 reversed), from a start:
1. For each rung t = k/10, k = 1, 2, …, 62 (Python float division), then t = 2π (2 × math.pi): relax with A = A0, A[L] = A0[L] − σt and A[R] = A0[R] + σt, each from the previous end.
2. **Return:** relax with A = A0.

At t = 2π every offset equals A0 up to a full turn, so the Return is the record's return to A0.

**A knob run at 0.2**, from a start: relax under the knob at 0.9, 0.8, …, 0.2, then 0.3, …, 0.9, then the row's Setting, each from the previous end, with A = A0 throughout. The knob Setting is a copy of the row's J and τ with J on bonds 0, 2, …, 22 multiplied by λ, as CW_ANCHORS_3.py builds it.

Every relaxation is SHAPE_LIB's relax under the stated Setting: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000. dset and labels use A0. **A run's net labels** are the sum of its relaxations' labels. **Its crossings** are every relaxation's nonzero labels, listed by rung, so a pair that cancels is listed. Every χ change must equal the sum of its labels; a run whose χ-sum fails is marked unusable.

**Recorded at the end of each run:** E, set, index, zero modes and λ1 (from index_zero under the row's Setting), the net labels, the crossings, the number of crossings and of bonds whose crossings cancel, the faces added and lost against the start, the class and the verdict.

## Starts
**On each clean row,** from the row's own rested arrays, as CW_ANCHORS_3.py builds them:
- **P3:** PARKED_3x2_t060.npy relaxed under the row's Setting. It must rest as [8, 9, 10, 140, 141, 142], index 0, one zero mode, no labels. It is used only to make X.
- **G (ground):** GROUND_chiralA_H05.npy relaxed likewise. It must rest as [], index 0, one zero mode, no labels.
- **X (X0 at (10,0)):** from the row's rested P3, the side tilt (a copy of A0 with A[16] = A0[16] + π), relaxed, then relaxed under A0. It must rest as [9, 10, 141, 142], index 0, one zero mode. The tilt step's labels are expected to be H(8,0) −1, and the A0 step's none.
- **N (four half-selected bits):** the relaxation of G + Σ (shift(X) − shift(G)) over the cells (2,0), (6,0), (10,4) and (10,8), each shift moving site (10,0) to that cell's site (dx = X − 10, dy = Y). It must rest as [1, 2, 5, 6, 45, 46, 57, 58, 93, 94, 105, 106, 133, 134, 137, 138], index 0, one zero mode, no labels.
- **NX (all five cells stored):** the relaxation of X + the same sum. It must rest as N's set plus [9, 10, 141, 142], index 0, one zero mode, no labels.

**On each draw:** G is GROUND_chiralA_H05.npy relaxed under the draw's Setting; N and NX are the rested N and NX of the clean row at the draw's ratio, relaxed under the draw's Setting. Each must rest with the set above, index 0 and one zero mode; its settle labels are recorded. P3 and X are not made on the draws.

On the clean rows every start must rest as named, or the file stops in Letter 0. A draw any of whose three starts fails is reported with what it became and left out of that row group's scored set.

## The arms
| Arm | Start | Run | Passes if the end set is |
|---|---|---|---|
| **W** (write) | G | both lines, forward | exactly [9, 10, 141, 142] |
| **WN** (write among bits) | N | both lines, forward | exactly NX's set |
| **RW** (re-write among bits) | NX | both lines, forward | exactly NX's set |
| **R** (row line alone) | N | row line, forward | exactly N's set |
| **C** (column line alone) | N | column line, forward | exactly N's set |
| **ER** (row line erase) | N | row line, reversed | exactly [45, 46, 57, 58, 93, 94, 105, 106] |
| **EC** (column line erase) | N | column line, reversed | exactly [1, 2, 5, 6, 133, 134, 137, 138] |
| **KN** (knob erase) | NX | knob run at 0.2 | exactly [45, 46, 57, 58, 93, 94, 105, 106] |
| **KG** (knob on the ground) | G | knob run at 0.2 | exactly [] |

Every pass also needs the end at index 0 with one zero mode, no cap hit and a usable χ-sum. Labels never decide a pass; they are scored in H. The **write arms** are W, WN, RW, R and C; the **line erase** is ER and EC; the **knob erase** is KN and KG. A row **passes the write** if all five write arms pass, and likewise for each erase.

**A stray face** is a face at the end that is in neither the start's set nor, for W, WN and RW, [9, 10, 141, 142].

**A failed arm is classed,** first that applies: **Unclassified** (a cap is hit, the end is at index ≥ 1 or has a second zero mode, or the run is unusable); **Lost** (a face that is in both the start's set and the arm's end set above is missing); **Missed** (W or WN without all of [9, 10, 141, 142]); **Not erased** (for ER, EC and KN, a face that should be cleared is still there); **Stray** (a stray face). The added and lost faces are listed for every run, whatever its class.

## Rows
- **Clean main (0.795):** all nine arms. The reproduction check and readings. Never scored.
- **Clean control (1.00):** all nine arms. The reproduction check and readings. Never scored.
- **Clean flanks (0.785 and 0.805):** the five write arms. The reproduction check and readings. Never scored.
- **Main draws.** Five sizes of spread, s = 0.05, 0.1, 0.25, 0.5 and 1.0, with 30 draws each, all nine arms. Draw k, for k = 0 to 29, takes numpy.random.default_rng(seed("splitwrite:" + str(k))), drawing ξ = standard_normal(288) and then η = standard_normal(288). At size s and ratio r: J_b = 1 + 0.05 s ξ_b clipped to [0.5, 1.5], then times r on every vertical bond; τ_b = 0.94 + 0.03 s η_b clipped to [0.80, 0.99]. At s = 1.0 this is v2's draw rule with the vertical factor. The same ξ and η serve every size and ratio, so a draw index is one pattern of disorder at every size. The clip count is printed per size.
- **The flank size.** After every main draw has run, each size gets a distance from half, |2 × count − n| / n. Here n is its scored-set size and count is the number of its scored draws passing the write. The flank size is the size with the smallest distance. A tie goes to the largest tied size at which at least half the scored draws pass; if no tied size has half passing, it goes to the smallest tied size. So if the counts jump from all to none between two sizes, the flanks run at the last size where all pass. The five counts, the distances and the choice are printed and flushed before any flank draw is relaxed.
- **Flank draws.** At the flank size, draws 0 to 29 at 0.785, then at 0.805, with the five write arms.

## Seeds
- HASH is this file's SHA-256, in lowercase hex. seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- The only labels are "splitwrite:0" to "splitwrite:29". Use only these seeds; no other seed may be used: no registry seed, no earlier letter's hash, and no desk-check string. These labels were named in draft 1, which was never sealed or run, so none of them has been used.

## g(τ), the per-junction numbers, the side of a loss and the return test
TH = numpy.linspace(0, π, 400001). g(τ) = the largest value of sin(TH)/sqrt(1 − τ sin²(TH/2)) over TH, as in pi_forecast. Ic = J g(τ), with J including the vertical factor.

**Per-junction numbers.** For a cell (X, Y), with **Vbar** the mean Ic of its vertical pair: **v_L** = Vbar / Ic of its left bond, and **v_R** = Vbar / Ic of its right bond. Both equal the row's ratio on its clean row. The cell's **turned number** is v_L for the row-only cells, v_R for the column-only cells, and both for the selected cell.

**The side of a loss.** It is read for every cell whose four faces are all in a write arm's start set but not all in its end set. Each write arm records the set at the end of every relaxation, the Return included.
- **The loss rung** is the first rung at the end of which none of the cell's four faces is in the set.
- **The bonds that count** are the cell's four site bonds that have crossed at least once in any rung up to and including the loss rung, whether or not their crossings later cancel. Two bonds need not cross on the same rung.
- **The side.** If both bonds of the vertical pair count and not both horizontal bonds, the loss is on the **vertical side**. If both horizontal bonds (left and right) count and not both vertical bonds, it is on the **horizontal side**. Anything else, or no loss rung, is **other**.

The turned bond is one of the horizontal pair, so a horizontal loss needs the cell's other horizontal bond to cross. On the clean rows the vertical side is the low-ratio failure and the horizontal side the high-ratio one (CW_SIDES_CHECK.out, CW_WINDOW_SCAN.out). The rule reads every desk case as expected, including the reversed row line's erase of cell (2,0), whose two horizontal slips come at rungs 3.3 and 5.3 (CW_SIDE_RULE_CHECK.out).

**The return test.** Each passing arm's end is compared with the state it should equal:
- W with X, on the clean rows only, since X is not made on the draws;
- WN and RW with NX;
- R and C with N;
- KG with G;
- ER and KN with each other's end;
- EC has no partner.

Two numbers are reported: the end energy minus the reference's; and the largest site-phase difference after removing one common shift, with site 0 as the anchor and each difference wrapped into (−π, π]. A pass **comes back exactly** if the first is within 1e-9 and the second within 1e-6. At T = 0 a pass that comes back exactly would come back the same way every time. The test also sees changes the set cannot show, such as a winding around the torus (CW_RETURN_CHECK.out).

## Letter 0: inputs and checks
Expected hashes:
```
drawing_card_v2.py                  9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SHAPE_LIB.py                        1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                  235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
CRITERIA_plain_ffxy.md              8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828
PREDICTION_uniform_array_v2.md      78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9
PREDICTION_row_erase.md             77ebbf97b50ae086e360de77311aaaa454cab372a51d329c67c548b865b70d42
OUTCOME_row_erase.md                f889fe4174c7905671fb6fccd8199249a4a4efa04181f9f3bbeb2b3b7f9b85d3
CW_ANCHORS_3.py                     69d5840e5c910b9bd93a1cb40b9f63db527a5656ec7fe00775c2393282835828
CW_ANCHORS_3.out                    36a566b3f7dbdb7b5521a32b028b80370d32985db01c12622e3571f2abc0f8d9
CW_ANCHORS.py                       395fe420b55d52ad92c1b9e150e5dec9110670a921f68b14f488e41878dbfe0b
CW_ANCHORS.out                      3ec60ea87783db46e8ab3d9cd829007afa9fa4c660ef392ee5c2c5b4d304ee89
CW_ANCHORS_2.py                     95b3b27104922276e25b7c4b86c342d73523f4f731f2a455a909092317e4cd44
CW_ANCHORS_2.out                    379695a490fa94b769bac9680f6a1ab200f11bfea6dcb607d91db09d6be9e2bb
CW_WINDOW_SCAN.py                   f4addcfc670a76755a4c329e87e84c1ffe6a2c8a43abc0a708c6c30147ae8bfd
CW_WINDOW_SCAN.out                  7eee519cc722545c33903ae3aa8f5960a880c5728a110e6f9bf8f528b5cb8475
CW_SIDES_CHECK.py                   6a552bace62ca40888475bb350c7d266a2a6e50323a3d49fa243a7baaccc4ba1
CW_SIDES_CHECK.out                  862bf42d260921892398ff77439c44ef4bd066568079862b59deab4ffdd9a1d8
CW_CYCLE_CHECK.py                   26cccd9a68bbb3d82da5dcb0145ad9835757904da54c35844ef3a4ad346ad2c1
CW_CYCLE_CHECK.out                  cc29586b703c9727414df2ce52ba1a089c242c6463e9aadc04286d6132a76fcc
CW_SIDE_RULE_CHECK.py               68c3be1d04f667b19ea391d4a54159a0d9461940d273a757ad9f0e874af75762
CW_SIDE_RULE_CHECK.out              768d0604d730fc8b959267702cd45abb297b4b7fb535a42a7e26f5b769623996
CW_RETURN_CHECK.py                  e94edcd33fa3ab2f419428f7e24d245f78a968a27b408f28c42320e8252868db
CW_RETURN_CHECK.out                 010ddbed119bc3768210288d5e08f575a6669eb9a40381bed5cf621d87692af7
CW_CROSSINGS_CHECK.py               ca2dddd95deb8a7201ba2ef1ecf23e0bbce3adaf5de0f1e16b359989a90f0532
CW_CROSSINGS_CHECK.out              47844c28b25184b5ad38f5be743d1dd4c7da1b75b140d0ab240da8ffc8872aa0
SPLIT_PUMP_PROBE.out                5c4bc904b1ab660e646f277a16ff35850886caee0582c1b82c67df5d67d69742
ANISO_SPLIT_PROBE.out               b5ef91e75175adecc57330f64c95b22b202a568bcd5be9c9045c1012b6cbfc04
ANISO_FINE_PROBE.out                2634cc861838446b13d8d1b2c58e94eba396c37475c5868325479b6ff994be9d
ANISO_ERASE_CHECK.out               9fc370f6c2f60104369e3a25b2e1bd7a3242e052c744030e94d09de5d637a198
PUMP_INHIBIT_PROBE.out              45ff219ee6c07da6a0cb9834b1e2ed406d1f997b7665efa937c83366f8c46aab
CW_EXPLORE.out                      a1f8d542173eedd798295a3cd464f6d2eb020b89d69af761d9de767664d84078
GROUND_chiralA_H05.npy (ground)     file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                    buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **Hashes.** All are checked before anything runs, SHAPE_LIB.py against the full hash; any miss stops the file. Earlier files are hashed for provenance only; nothing is read from them at run time. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **Bond names,** as in the cell table.
- **Settings.** The control's Setting must equal setting('tau', 0.94, 'all') in J, w, τ and β, and give the clean ground's E −1138.056800749073 within 1e-9. Print J on bonds 18, 20, 21 and 285 in each clean anisotropic Setting (1, 1, r and r).
- **Clean starts,** each within 1e-9, each with the set, index, zero modes and labels named under Starts, as in CW_ANCHORS_3.out:

| Row | P3 | G | X | N | NX |
|---|---|---|---|---|---|
| 0.795 | −1017.682232502248 | −1022.481441756397 | −1018.876128961566 | −1008.282966137062 | −1005.320141748689 |
| 1.00 | −1132.725561290245 | −1138.056800749073 | −1133.989965055457 | −1122.024737430105 | −1118.657102200577 |
| 0.785 | −1012.133335975049 | −1016.905176272771 | −1013.324976250757 | −1002.807167992184 | −999.867490873811 |
| 0.805 | −1023.237596748706 | −1028.064039821819 | −1024.433887558110 | −1013.766249111070 | −1010.780625398667 |

- **Reproduction (asserted), clean main row (0.795),** as in CW_ANCHORS_3.out: W ends [9, 10, 141, 142], net labels exactly H(9,0) −1, H(10,0) +1; WN ends NX's set with the same net labels; RW ends NX's set, net labels exactly H(9,0) −1, H(10,0) +1, V(10,0) +1, V(10,11) −1; R and C end N's set with no net label; ER ends [45, 46, 57, 58, 93, 94, 105, 106], net labels exactly H(1,0) +1, H(2,0) −1, H(5,0) +1, H(6,0) −1; EC ends [1, 2, 5, 6, 133, 134, 137, 138], net labels exactly H(9,4) +1, H(10,4) −1, H(9,8) +1, H(10,8) −1; KN ends [45, 46, 57, 58, 93, 94, 105, 106], net labels exactly H(1,0) +1, H(2,0) −1, H(5,0) +1, H(6,0) −1, H(9,0) +1, H(10,0) −1; KG ends [] with no net label; every end at index 0 with one zero mode.
- **Reproduction (asserted), clean flanks (0.785 and 0.805):** the five write arms end and label exactly as on the main row; every end at index 0 with one zero mode.
- **Reproduction (asserted), clean control (1.00):** W ends [9, 10, 141, 142], net labels exactly H(9,0) −1, H(10,0) +1; WN and RW end [9, 10, 141, 142], losing all sixteen faces of N; R and ER end [45, 46, 57, 58, 93, 94, 105, 106], net labels exactly H(1,0) +1, H(2,0) −1, H(5,0) +1, H(6,0) −1; C and EC end [1, 2, 5, 6, 133, 134, 137, 138], net labels exactly H(9,4) +1, H(10,4) −1, H(9,8) +1, H(10,8) −1; KN and KG end as on the main row, with the same net labels; every end at index 0 with one zero mode.
- **Side-rule checks (asserted).** On the control row, every lost cell's side is horizontal, with the loss rungs of CW_SIDE_RULE_CHECK.out: in WN, 1.2 for (2,0) and 1.3 for the other three; in RW, 1.3 for all four; in R, 1.1 for (2,0) and 1.2 for (6,0); in C, 1.3 for both. Two more clean rows, at 0.78 and 0.81, are never scored. Each has P3, G, X and N built as under Starts, with energies printed and not asserted, and runs WN only. There WN ends [1, 2, 9, 10, 45, 46, 57, 58, 93, 94, 105, 106, 133, 134, 141, 142], losing cell (6,0)'s bit with loss rung 2.0: on the vertical side at 0.78, and on the horizontal side at 0.81. These rows run the rule down both of its sides.
- **Return checks (asserted), clean main row.** Every arm comes back exactly, as in CW_RETURN_CHECK.out: W to X, WN and RW to NX, R and C to N, KG to G, and ER and KN to each other's end. On the other clean rows the return test is a reading.
- Any mismatch on a clean row stops the file. Each end's E is printed beside CW_ANCHORS_3.out.
- **Crossings (a reading).** Every clean arm's crossings by rung, printed beside CW_ANCHORS_3.out, with any difference reported.
- **g.** g(0.94) must be 1.6064915440790137 within 1e-9.
- **Seeds and draws.** Print seed("splitwrite:0") and seed("splitwrite:29"), the first three ξ and η of draw 0, and the clip count per size.
- **Batch means, before any draw is relaxed.** Per size and per ratio (0.795, 0.785, 0.805), the mean J and τ over the six turned bonds and over the ten vertical site bonds in the cell table, beside the mean over all 288 bonds. Flush the log.
- **The script's SHA-256** is printed.

## Letter 1
In order, flushing after each row: the clean main row, the clean control, the clean flanks (0.785, then 0.805); then the main draws by size, 0.05, 0.1, 0.25, 0.5 and 1.0, each size's draws 0 to 29 in order; then the flank size, with the counts behind it; then the flank draws, 0.785 and then 0.805. For each row: the starts, and for each arm its verdict, class, added and lost faces, E, index, zero modes, net labels, crossings by rung and crossing counts, and for each passing arm its return test.

## Letter 2: code checks
- **Replay.** For draws 0 and 29 at sizes 0.05 and 1.0 (main ratio), rerun WN, R and ER from their rested starts, and for draw 0 at the flank size at 0.805, rerun WN. Every E, set, net label and crossing must match exactly; print the end's buffer hash from both runs. If a draw is not counted in that row group, replay its G settle instead.
- **Starts and draws.** Rebuild every start for those five rows (buffer hashes must match), and rebuild draws 0 and 29 from fresh generators at sizes 0.05 and 1.0, and draw 0 at the flank size at 0.805 (J and τ must match exactly).

## Letter 3: score and priors
**The scored set** of a row group (one size at the main ratio, or one flank ratio) is its draws whose three starts formed. Its size is reported, with the draws left out and what they became. The clean rows are never in it. Every statement below is about the main ratio except K.

**The file is INCONCLUSIVE** if Letter 0 stopped, any replay in Letter 2 does not match, or any row group's scored set has fewer than 20 draws. Otherwise it is READ.

**Reported:** per row group, the scored-set size and the number of draws passing each arm, the write, the line erase and the knob erase; the largest size at which every scored draw passes the write, and the same for each erase; every failed arm with its class, faces, net labels and crossings; for every cell that lost its bit in a write arm, the cell, the arm, the side of the loss with its loss rung and the site bonds that count, v_L and v_R, and the J, τ and Ic of its four site bonds; per row group, the smallest and largest turned number among half-selected cells that kept their bits in WN and among those that lost them, split by side; per draw index, the sizes at which it passes the write; per row group, the number of passing arms that come back exactly, and every passing arm that does not, with both of its numbers.

**Priors (no weight; each scored hit or miss).**

Tom's, set before the seal. Each statement below is marked true or false by Tom. A statement marked true is a hit if it holds; a statement marked false is a hit if it does not. A statement that reads not scorable is reported as not scorable, neither hit nor miss.
- A. At size 0.05, every scored draw passes the write.
- B. At size 0.1, every scored draw passes the write.
- C. At size 0.25, at least half the scored draws pass the write.
- D. No stray writes: at every size, no arm of any scored draw ends with a stray face.
- E. The crossing always writes: at every size, every scored draw's W and WN end with all of [9, 10, 141, 142].
- F. Every failed write arm, at every size, is classed Lost and has no stray face.
- G. The number of scored draws passing the write never rises with size.
- H. Every passing W and WN carries net labels exactly H(9,0) −1 and H(10,0) +1, and every passing R and C carries no net label.
- I. At every size, every scored draw passes the line erase (ER and EC).
- J. At every size, every scored draw passes the knob erase (KN and KG).
- K. At the flank size, the main ratio has at least as many draws passing the write as each flank ratio.

**How each is read, fixed before the seal:**
- **A, B.** Holds if every scored draw at that size passes all five write arms. Any failing draw makes the statement not hold, and the draws and arms are listed.
- **C.** Holds if, at size 0.25, the number of scored draws passing all five write arms is at least half the scored set. The count is reported.
- **D.** Holds if no arm of any scored draw at any size has a stray face. Any such run makes D not hold, and the runs are listed with their faces.
- **E.** Holds if every scored draw's W and WN at every size end with all of [9, 10, 141, 142]. Any miss makes E not hold, and the runs are listed.
- **F.** Over every failed write arm at every size: holds if each one is classed Lost and has no stray face. Any other failed write arm makes F not hold, and the runs are listed. If no write arm fails, F reads not scorable.
- **G.** Holds if the counts satisfy: count at 0.05 ≥ at 0.1 ≥ at 0.25 ≥ at 0.5 ≥ at 1.0. The counts are reported.
- **H.** Over every passing W, WN, R and C at every size: holds if each carries exactly the net labels named, with nothing else. A cancelling pair in the crossings does not count against it. Any other net label list makes H not hold, and the runs are listed. RW is not part of H. The misses are listed in two kinds:
  - a **site-turn miss**, if its net labels minus the named ones can be written, bond by bond, as n(tail) − n(head), with a whole number n at each site and the library's tail and head of each bond (the run then differs from the named labels only by whole turns of sites' phases);
  - a **real miss**, for every other miss.

  Both kinds count as misses.
- **I.** Holds if every scored draw at every size passes ER and EC. Any failure makes I not hold, and the runs are listed with their classes.
- **J.** Holds if every scored draw at every size passes KN and KG. Any failure makes J not hold, and the runs are listed with their classes.
- **K.** Over the draw indices scored in all three row groups at the flank size (0.785, 0.795, 0.805): holds if the count passing the write at 0.795 is at least the count at 0.785 and at least the count at 0.805. The three counts are reported. K reads not scorable if fewer than 20 indices are scored in all three, or if 0.795 passes the write on all of those indices or on none of them. All or none would let K hold by default.

Tom's marks (set Nov 23, before the seal; Tom took them from Elsa's best guesses):

| A | B | C | D | E | F | G | H | I | J | K |
|---|---|---|---|---|---|---|---|---|---|---|
| true | false | false | false | true | false | true | true | true | true | true |

Other priors (by name), each a separate block under its giver's name, set before the seal and scored the same way:

**Elsa's** (set Nov 23, before the seal). The statements are A to K above, read as they are. Elsa's marks rest only on the desk checks named in this letter; no draws were run for them. They are the same marks as Tom's, and are scored as a block of their own.

| A | B | C | D | E | F | G | H | I | J | K |
|---|---|---|---|---|---|---|---|---|---|---|
| true | false | false | false | true | false | true | true | true | true | true |

No reviewer's block was given.

**Readings, not scored:**
- the clean rows' arms and crossings, including RW's full turn of site (10,0);
- every arm's crossings by rung, and per arm the number of crossings and of bonds whose crossings cancel;
- which cells lose bits, in which arms, and on which side;
- v_L and v_R of every half-selected cell, kept or lost, and the turned numbers' kept and lost ranges by side;
- for horizontal-side losses, v_L and v_R read together, since the untouched horizontal bond is in that race too;
- the return test of every passing arm;
- RW's net labels on the draws;
- the flank rows' passes, losses and sides;
- per size, the clip count and the batch means.

## What each answer means (named before the run)
- **A, B or C holding.** At that size of spread, two crossing lines write one cell and leave every other cell on their row and column as it was, on this model at Jv/Jh = 0.795: the half-select property a crossbar memory needs.
- **D holding.** No arm writes a face it should not, at any size tested.
- **E holding.** The crossing writes at every size tested.
- **F holding.** Spread breaks the write only by costing half-selected bits, never by writing stray faces or missing the write.
- **G.** Whether more spread only ever costs passes.
- **H holding.** Where the write arms pass, the write goes through the selected pair only, and the one-line turns leave no net trace. **H missing on site-turn misses only.** The extra trace is whole turns of sites' phases, which leave the state as it was. **A real miss.** A write or a one-line turn went through other bonds or left a winding.
- **I holding.** One line turned the other way clears its own line and nothing else at every size tested. Together with the write, the two line sets alone would then write single cells and clear whole lines, with no J knob.
- **J holding.** The sealed row erase still clears line 0 and spares the ground on this array.
- **K holding.** At that size the middle passes at least as many draws as either flank. That fits a window that narrows in place, and also a shift smaller than the flank step. **K missing.** A flank passes more draws, which points toward a shift that way. A gap of one or two draws can come from the draws alone, even with paired draws, so K only points a direction; the sides of the losses, read at every size, decide.
- The largest size at which every scored draw passes each part is the tolerance this design asks for, read as a count: every one of 30 draws passing does not show that no draw at that size could fail. A miss on any statement names the draws. Whether a real process meets that tolerance, and what any answer means for a built device, is Tom's reading after the run. Nothing here is a device result.

## Not this file
- No noise, inertia, read current or time. A turn is a ladder of static rests, a T = 0 stand-in for a slow full turn.
- **The turn is slow going forward and instant coming back.** The Return jumps from a whole turn to A0. A slow return is a turn in the erase sense, and on the clean row it erased every bit on the returning lines (CW_CYCLE_CHECK.out). How a device would make the forward turn slow and the way back instant is outside this file.
- Three ratios, one selected cell and five cells. No read, no sequence of writes, and no write after an erase.
- No J knob during a turn. No tilt except the side tilt that makes X. No nudge. No conversions to rates, lifetimes or barriers.
- Records and CANDIDATE.npy are not loaded; line 8 unstarted; 308a1c02 unstepped.

## Flagged for the desk's read-through
- **F1.** Each row's Setting is Setting(name, J = per-bond J, τ = per-bond τ), with w and β at the library's defaults, as CW_ANCHORS_3.py builds it. Letter 0 checks the control against setting('tau', 0.94, 'all').
- **F2.** The turned bonds are 2, 10 and 18 (row line) and 20, 116 and 212 (column line), named H(1,0), H(5,0), H(9,0), H(10,0), H(10,4) and H(10,8). Forward turns them in the record's write sense (left −t, right +t); reversed is the opposite.
- **F3.** The shift is CW_ANCHORS_3.py's. Letter 0's sets and energies check it.
- **F4.** On each clean row, N and NX are built from that row's own rested G and X. A draw's N and NX are the rested arrays of the clean row at the draw's ratio, relaxed under the draw's Setting. P3 and X are not made on the draws.
- **F5.** The last rung is exactly 2π, then the Return at A0, as in CW_ANCHORS_3.py.
- **F6.** One ξ and one η per draw index serve every size and ratio; the vertical factor is applied after the clip.
- **F7.** X's tilt step crosses H(8,0) −1 on every clean row, and its A0 step crosses nothing (CW_ANCHORS_3.out). The settle-label checks for X refer to the A0 step.
- **F8.** Pass rules use sets; H uses net labels; crossings are listed by rung. The one-line arms on the clean rows show cancelling pairs, so a test on crossings instead of net labels would fail the clean rows.
- **F9.** RW's net labels on the clean anisotropic rows include V(10,0) +1 and V(10,11) −1, a full turn of site (10,0) that leaves the state as it was. RW is judged on its set and is not part of H.
- **F10.** The knob arms follow CW_ANCHORS_3.py: a Setting copied from the row's J and τ, J on bonds 0, 2, …, 22 times λ, A = A0 throughout. On a draw, λ multiplies the draw's own J.
- **F11.** The flank size is chosen by the rule under Rows after every main draw has run, and is printed before any flank draw is relaxed. Its tie-break sends a jump from all passing to none to the last all-pass size, where the flanks are likeliest to differ from the middle, not to 0.05.
- **F12.** Pace. Clean main and control rows: 6 settles, 7 turns of 64 and 2 knob runs of 16, 486 each. Clean flank rows: 6 and 5 turns of 64, 326 each. Side-rule rows: 5 settles and WN, 69 each. Main draws: 3 settles, 7 turns and 2 knob runs, 483 each, 150 rows. Flank draws: 3 and 5 turns, 323 each, 60 rows. With the replays, about 94,450 relaxations. The turn's rungs ran at about 0.12 s each on Elsa's desk, about 3 h 10 min in all; at row_erase's pace (about 0.21 s), about 5 h 25 min. The library check adds about 300 s.
- **F13.** The side of a loss needs the set at the end of every relaxation of every write arm, from dset in the A0 frame, as CW_SIDE_RULE_CHECK.py records it. The bonds that count are taken over every crossing up to and including the loss rung, on any rung. The side-rule checks in Letter 0 run the rule on both sides.
- **F14.** The return test removes one common shift, with site 0 as the anchor, and wraps each site's difference into (−π, π], as CW_RETURN_CHECK.py does. It costs no relaxation. H's site-turn test can be built by fixing n = 0 at site 0, setting n along a spanning tree from n(tail) − n(head) = the extra label, and checking every other bond.

## Settled since draft 4
- **The marks are set.** Tom's block takes Elsa's best guesses: A, E, G, H, I, J and K true; B, C, D and F false. Elsa's block carries the same marks under her name. Neither block saw any draw.

## Settled since draft 3
- **Slow forward, instant back.** The letter now says what its turn is: slow going forward and instant coming back. A full turn made all at once would do nothing, and a slow way back erases (from the review of draft 3).
- **The flank size's tie-break** goes to the largest tied size where at least half the draws pass, or to the smallest if none do. This replaces draft 3's separate fallback and gives the same choice when every size is all or none (from the review of draft 3).
- **K only points a direction;** the sides of the losses decide (from the review of draft 3).
- **H's misses are listed in two kinds,** site-turn misses and real misses (from the review of draft 3).
- **The return test** is reported for every passing arm and asserted on the clean main row (from the review of draft 3; CW_RETURN_CHECK.out).
- **v_L and v_R are read together for horizontal-side losses** (from the review of draft 3).
- **"Every draw passes" is read as a count,** not as a size at which no draw could fail. The letter names no rate, so the caution is worded in counts.

## Settled since draft 2
- **K reads not scorable when the middle passes all or none** of the indices scored in all three row groups at the flank size, so it cannot hold by default (from the review of draft 2).
- **The flank size has a fallback:** if every size is all or none, it is the largest all-pass size, not 0.05.
- **The side of a loss counts bonds over rungs.** Draft 2 asked for two site bonds crossing on one rung, and would have called an erase that slips on separate rungs "other" (from the review of draft 2). The rule now looks at every crossing up to the rung where the cell's last face leaves the set.
- **Letter 0 checks the side rule:** on the control row's losses, and on two clean rows at 0.78 and 0.81 where WN loses cell (6,0) on each side.

## Settled since draft 1
- **The ratio is 0.795,** the middle of the five-cell clean window, not 0.80, which sat 0.005 inside its top edge.
- **The sizes are 0.05, 0.1, 0.25, 0.5 and 1.0.** The 0.1 size is Fable's. 0.75 is dropped and 0.05 added, because the five-cell window is narrower than draft 1 said.
- **Flanks at 0.785 and 0.805,** the five write arms only, at one size chosen by rule. The flanks are Fable's; 0.78 and 0.82 fail on the clean row, so they moved in.
- **The control runs on the clean row only** (Fable).
- **The erase is on this array** (Fable): the sealed row knob at 0.2 (KN, KG), and the reversed lines (ER, EC), which are new.
- **A number for each junction:** v_L and v_R in place of draft 1's local ratio, and the side of each loss (Fable's per-junction reading; the sides from CW_SIDES_CHECK.out).
- **Crossings kept,** by rung, with counts per arm (Fable).
- **The one-line arms already carry stored and empty cells on the driven line:** R, C, ER and EC start from N, where each line reaches two stored cells and the empty cell (10,0).

## Tom's calls (Nov 23, before the seal)
1. Both erases are kept: the line erase (ER, EC) and the knob erase (KN, KG).
2. The flank size is chosen by the rule, with its tie-break.
3. The sizes are 0.05, 0.1, 0.25, 0.5 and 1.0, with 30 draws each.
4. No reviewer's block; the priors are Tom's and Elsa's blocks above.
5. The exact return stays a reading, not part of a pass. The priors count set-based passes (A, B, C, G and K among them), so changing the pass would change what they count; W cannot be tested on draws, which make no X to compare it with. Every pass that does not come back exactly is listed in the outcome. The only known way to keep the right faces and end in another state is a winding around the torus, which costs about 18 in energy; if any such pass appears, a later letter can make the exact return part of the pass.
6. No noise subset (left for the noise letter).

Nothing is written until the hash is printed.
