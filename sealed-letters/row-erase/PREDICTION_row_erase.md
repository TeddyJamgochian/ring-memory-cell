# PREDICTION — a bias-free row erase on the τ array: lower J on every horizontal bond of row 0, with no bias, and check that X0 and P3 on that row go to the ground while the empty cell and bits on other lines never change (T = 0)

Final letter for the desk's read-through and seal. Drafted by Pip on Nov 23 at Tom's request, through three drafts: draft 2 adopted Elsa's review of draft 1 in full (the knob is the whole row, not one cell), and draft 3 (4374dc72…b644) applied Elsa's reply on draft 2. This file is draft 3 with Tom's marks added and the open points resolved as drafted; the design is unchanged. The credit is blended: Tom's direction and coaching; Claude's find of the bias-free erase (L0_KNOBS_CHECK, Nov 23); Elsa's review, row-knob checks and reply (ROW_KNOB_CHECK, ROW_COLLATERAL_CHECK, CELL_P3_CHECK, TWO_BIT_RULE_CHECK, Nov 23); Pip drafting. Draft 1 (ea3f4263…c603) was never sealed or run, so its seed labels are still unused and are kept. Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.

**Where this comes from (clean row only, unsealed).** On the clean τ = 0.94 array at T = 0, with no bias, J lowered on all twelve horizontal bonds of row 0 (ROW_KNOB_CHECK.out, ROW_COLLATERAL_CHECK.out):
- The ground was Kept at every level down to 0.1.
- X0 went to the ground from 0.4 down, with labels H(9,0)+1 and H(10,0)−1.
- P3 went to the ground from 0.5 down, with labels H(8,0)−1, H(9,0)+1 and H(10,0)−1.
- X0 on lines 2, 4 and 10 and P3 on line 2 were Kept at every level. In the two-bit start (X0 on line 0 and on line 4), the line-0 bit was erased from 0.4 down and the line-4 bit was kept.

Elsa also ran an unsealed 12-draw pilot on her own seeds. Its numbers are withheld until after the seal and are not used here.

This letter asks whether the clean-row result holds across 50 draws no one has seen. T = 0. No noise, no time and no bias.

## Standing block
- This letter is written, saved and hashed before the script's first relaxation. The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No row, level, bisection or relaxation is dropped or rerun without being reported.
- Letters 0 and 1 run in order, and Letter 1 runs only if Letter 0 read as named. Letter 2 runs whatever Letter 1 shows. Letter 3 scores.
- The batch means (Letter 0) are printed and flushed to the log before any relaxation of any draw.
- Results are the classes, sets, energies and eigenvalues of static rests, the labels of each relaxation, the collapse levels and the rank correlations. No rate, lifetime, error rate or temperature scale is named, and no barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Code
**From the library.** The script imports one project file, SHAPE_LIB.py, checked against its full SHA-256 before anything runs and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From it the script uses Setting, setting('tau', 0.94, 'all'), relax, index_zero, dset, the label helpers and A0, as CELL_P3_CHECK.py (35fbb82e…9ad6) and ROW_KNOB_CHECK.py (d010cba5…67ec) do. The knob Setting is built as that script builds it: a copy of the row's J, w, τ and β, with J on the knob's bonds multiplied by λ. A stays A0 in every relaxation. The library is not edited.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in the script header:** the row knob, the row shift and the two-bit start, the ladders and their shared prefix, the bisection, the classes, g, Spearman's ρ, the batch means, the draws (v2's draw rule, with this letter's seeds), and the score. CELL_P3_CHECK.py, ROW_KNOB_CHECK.py, ROW_COLLATERAL_CHECK.py (e7b7db14…f2df; for the row shift and the two-bit start) and run_pi_margin.py (83236da3…bf05) may be reused where the rule is the same.

## Question
Across 50 v2 draws, does lowering J on every horizontal bond of row 0, with no bias, erase X0 and P3 on that row to the ground, while the ground, P3 on line 2, X0 on line 10, and the line-4 bit of a two-bit start never change, and the two-bit start's line-0 bit is erased too?

## Geometry, lines and the knob
- Sites and faces are x + 12y. H(x,y) is bond 2(x + 12y) and V(x,y) is bond 2(x + 12y) + 1.
- **Line n** is the cell around site (10, n). Line 0's X0 is [9, 10, 141, 142]; line 4's X0 is [45, 46, 57, 58]; line 10's X0 is [117, 118, 129, 130]. Lines 2 and 10 are the nearest usable lines on either side of line 0. P3 on line 0 is [8, 9, 10, 140, 141, 142]; P3 on line 2 is [20, 21, 22, 32, 33, 34].
- **The knob (row H):** J on the twelve horizontal bonds of row 0, H(0,0) to H(11,0), bonds 0, 2, 4, …, 22, all multiplied by the same λ.
- **The row shift.** Moving a state by m rows takes the phase at site x + 12y to site x + 12((y + m) mod 12). Only even m is used, which keeps the ground's chirality. This is the shift in ROW_COLLATERAL_CHECK.py (new site x + 12((y + m) mod 12) takes the phase from old site x + 12y).
- Letter 0 prints the head and tail sites of bonds 0 to 22 (even) and confirms they are H(0,0) to H(11,0). Any miss stops the file.

## One run at level λ (as in CELL_P3_CHECK.py)
1. **Down.** Relax under the knob at 0.9, 0.8, …, down to λ, in that order, each from the previous end. The set at the end of this phase (the bottom) is recorded.
2. **Up.** Relax under the knob at each grid level above λ, up to 0.9, in order.
3. **Return.** Relax under the row's own Setting (λ = 1).

A is A0 throughout. Every relaxation is SHAPE_LIB's relax: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000. dset and labels use A0. The run's labels are the sum over all its relaxations, and every crossing is listed. Every χ change must equal the sum of its labels; a run whose χ-sum fails is marked unusable.

**Shared prefix (allowed).** At T = 0 a relaxation depends only on its start and setting, so the Down phase to λ is the first part of the Down phase to every lower level. The script may run it once per row and start, and branch a copy at each level for Up and Return. Letter 2 checks this.

**A level between grid points (bisection only).** Down runs the grid levels from 0.9 to the lowest grid level above λ, then λ; Up runs the grid levels above λ to 0.9. The path never depends on the bisection's history.

**Recorded:** the bottom set, and at the Return E, set, index, zero modes and λ1 (from index_zero under the row's own Setting), the labels and the class.

## Starts (each row)
- **P3 (line 0):** PARKED_3x2_t060.npy relaxed under the row's own Setting. It must rest as [8, 9, 10, 140, 141, 142], index 0, one zero mode, no labels.
- **Ground:** GROUND_chiralA_H05.npy relaxed likewise. It must rest as [], index 0, one zero mode, no labels.
- **X0 (line 0):** from the row's rested P3, the side tilt (a copy of A0 with A[16] = A0[16] + π), relaxed, then relaxed under A0. It must rest as [9, 10, 141, 142], index 0, one zero mode.
- **X0 (line 10):** the clean rested X0 (line 0) moved by 10 rows, relaxed under the row's own Setting. It must rest as [117, 118, 129, 130], index 0, one zero mode, no labels.
- **P3 (line 2):** the clean rested P3 moved by 2 rows, relaxed likewise. It must rest as [20, 21, 22, 32, 33, 34], index 0, one zero mode, no labels.
- **Two-bit:** the clean rested X0 (line 0) plus the line-4 twist, θ = θ_X0 + (θ_X0,line 4 − θ_ground), using the clean rested arrays (θ_X0,line 4 is the clean X0 moved by 4 rows and relaxed), relaxed under the row's own Setting. It must rest as [9, 10, 45, 46, 57, 58, 141, 142], index 0, one zero mode; its settle labels are recorded.
- On the clean row every start must rest as named, or the file stops in Letter 0. A draw any of whose starts fails is reported with what it became and left out of the scored set.

## Classes of the Return's landing
In pi_margin's order, with one set added; the first that applies:
1. **Unclassified:** a cap is hit, the Return ends at index ≥ 1 or with a second zero mode, or the run is unusable.
2. **Kept:** the Return's set equals the start's set.
3. **Empty:** [].
4. **Left:** [8, 9, 140, 141].
5. **Right:** [9, 10, 141, 142].
6. **P3:** [8, 9, 10, 140, 141, 142].
7. **Line 4:** [45, 46, 57, 58].
8. **Other:** anything else, with its set and E.

**Unchanged** means Kept with no labels. **Erased** means Empty from X0 or P3 on line 0. For the two-bit start, **line 0 erased with line 4 unchanged** means the Return lands class Line 4 ([45, 46, 57, 58] exactly) and no label falls on any bond outside row 0's horizontal bonds.

## The scans (each row)
- **Every start runs every grid level** λ = 0.9, 0.8, …, 0.1 (k/10, Python float division), whatever each lands.
- **Collapse level (X0 and P3 on line 0).** The first failure is the highest grid level whose run is not unchanged. Bisect between it and the grid level above it (1.0, the start itself, if the first failure is 0.9): a midpoint that is unchanged becomes the upper end, anything else the lower end; halve until the gap is below 1e-3. The collapse level is the final interval's midpoint. The class, set and labels at the first failed grid level and at the final lower end are reported. With no failure, the collapse level is "< 0.1".
- **The other starts** (ground, P3 line 2, X0 line 10, two-bit) are classed at every grid level, with no bisection.
- **P3's partial sheds (a reading).** Any P3 run that lands Left, Right, Line 4 or Other, with its level, set and labels.
- **Stated limit.** A failure window narrower than 0.1 above the first one found would be missed.

## Rows
- **Clean:** J = 1 and τ = 0.94 on every bond. Its scans are Letter 0's reproduction check and readings. On the clean row only, X0 moved by 2 and by 4 rows is also scanned, and the vertical row knob is run, for the reproduction.
- **Draws:** draw k, for k = 0 to 49, takes numpy.random.default_rng(seed("rowerase:" + str(k))), drawing ξ = standard_normal(288) and then η = standard_normal(288). J_b = 1 + 0.05 ξ_b clipped to [0.5, 1.5]; τ_b = 0.94 + 0.03 η_b clipped to [0.80, 0.99]. The clip count is printed. A lowered J is λ times the draw's own J.

## Seeds
- HASH is this file's SHA-256, in lowercase hex. seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- The only labels are "rowerase:0" to "rowerase:49". Use only these seeds; no other seed may be used: no registry seed, no earlier letter's hash, and no desk-check string. These labels were named in draft 1, which was never sealed or run, so none of them has been used.

## g(τ)
TH = numpy.linspace(0, π, 400001). g(τ) = the largest value of sin(TH)/sqrt(1 − τ sin²(TH/2)) over TH, as in pi_forecast. Ic = J g(τ).

## Letter 0: inputs and checks
Expected hashes:
```
drawing_card_v2.py                  9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SHAPE_LIB.py                        1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                  235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
CRITERIA_plain_ffxy.md              8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828
PREDICTION_uniform_array_v2.md      78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9
PREDICTION_pi_margin.md             a8d545cdb1f16572cf996d245a961aad9fc9695e706a2e31b7da89bc5cea8371
OUTCOME_pi_margin.md                a57d142817378ac61489d0ba22d1ab3bfad17ac40562a987908fd527616190a4
run_pi_margin.py                    83236da30304fb22d7490b82faa78e02bcea3e8ac0898c0db191a3dae155bf05
CELL_P3_CHECK.py                    35fbb82e60fafca1f3a7254520a6148c0254dd87cf98607b77d33681a99d9ad6
ROW_KNOB_CHECK.py                   d010cba5e5c267e4b0c9fc64015b65784d07185827e21cdc823231cdb69567ec
ROW_KNOB_CHECK.out                  7afdf56b42c41235902cc883740e76d2c66ac4b2b749565519ffee0b400eea15
ROW_COLLATERAL_CHECK.py             e7b7db146047ca0f72255b85b811fcc340b98fe9d3189e1ed5293692b5a1f2df
ROW_COLLATERAL_CHECK.out            cf8010499deb46cf4c0174edb7d5b181f84dc7c7ef8069f47eeb0704ebb4c244
TWO_BIT_RULE_CHECK.py               955c5719f573c467546c11e145e2ee1579c79b3b35af2619221659cab0d60408
TWO_BIT_RULE_CHECK.out              1aff5cb7c22d973d4188e3621dc168e8806457563b0b6b2e35338b8d2e53020f
GROUND_chiralA_H05.npy (ground)     file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                    buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **Hashes.** All are checked before anything runs, SHAPE_LIB.py against the full hash; any miss stops the file. Earlier files are hashed for provenance only. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **Bond names,** as above.
- **Knob Setting.** On the clean row, the λ = 1 copy must give the clean ground's energy within 1e-9 of the row's own Setting.
- **Clean starts.** P3 E −1132.725561290245 and the ground E −1138.056800749073, each within 1e-9; X0 (line 0) E printed beside −1133.989965055457. X0 moved by 2, 4 and 10 rows must rest as [21, 22, 33, 34], [45, 46, 57, 58] and [117, 118, 129, 130], each at E −1133.989965055457 within 1e-9 with no labels. P3 moved by 2 rows must rest as [20, 21, 22, 32, 33, 34]. The two-bit start must rest as [9, 10, 45, 46, 57, 58, 141, 142] at E −1130.098700406819 within 1e-9, index 0, one zero mode, with no settle labels, as in TWO_BIT_RULE_CHECK.out.
- **Reproduction (clean row, asserted).** From ROW_KNOB_CHECK.out's rowH lines: the ground unchanged at all nine levels; X0 unchanged at 0.9 to 0.5 and Empty at 0.4 to 0.1 with labels exactly H(9,0)+1, H(10,0)−1, each at index 0; P3 unchanged at 0.9 to 0.6 and Empty at 0.5 to 0.1 with labels exactly H(8,0)−1, H(9,0)+1, H(10,0)−1, each at index 0. From ROW_COLLATERAL_CHECK.out: X0 on lines 2, 4 and 10 and P3 on line 2 unchanged at all nine levels; the two-bit start unchanged at 0.9 to 0.5 and landing [45, 46, 57, 58] at 0.4 to 0.1 with labels exactly H(9,0)+1, H(10,0)−1. From ROW_KNOB_CHECK.out's rowV lines, with the vertical row knob (J on V(x,0) and V(x,11) for x = 0 to 11, bonds 2x + 1 and 2(x + 132) + 1, as ROW_KNOB_CHECK.py defines it; used in Letter 0 only): the ground unchanged at all nine levels; X0 unchanged at 0.9 to 0.6 and Empty at 0.5 to 0.1 with labels exactly V(10,0)+1, V(10,11)−1, each at index 0; P3 unchanged at all nine levels. Any mismatch stops the file.
- **g.** g(0.94) must be 1.6064915440790137 within 1e-9.
- **Seeds and draws.** Print seed("rowerase:0") and seed("rowerase:49"), the first three ξ and η of draw 0, and the clip count.
- **Batch means, before any draw is relaxed.** The mean J and τ over the twelve knob bonds and over bonds 16, 18 and 20 for the 50 draws, beside the mean over all 288 bonds. Flush the log.
- **The script's SHA-256** is printed. The line-0 X0 energy and the batch means are readings.

## Letter 1
In order, flushing after each row: the clean row (starts, every start's scan, the line 2 and line 4 X0 scans, the vertical row knob's three scans), then each draw (starts, every start's scan, the bisections for X0 and P3).

## Letter 2: code checks
- **Replay.** For draws "rowerase:0" and "rowerase:49", rerun from scratch, without the shared prefix, the X0 runs at the final bisection interval's two ends, and the P3, ground and two-bit runs at 0.1. Every E, set and label must match exactly; print the Return's buffer hash from both runs. If X0 shows no collapse, replay its run at 0.1 instead. If a draw is not counted, replay its P3 settle instead.
- **Starts and draws.** Rebuild every start for draws 0 and 49 (buffer hashes must match), and rebuild both draws from fresh generators (J and τ must match exactly).

## Letter 3: score and priors
**The scored set** is the counted draws (all six starts formed). Its size is reported, with the draws left out and what they became. Every statement is read over the scored set. The clean row is never in it. A change in the ground, P3 on line 2, X0 on line 10 or the two-bit start is a miss where a statement names it, never an exclusion.

**The row levels.** A grid level is a **P3 level** if every scored draw's P3 run there lands Empty. It is a **row level** if, in addition, every scored draw's X0 run lands Empty, the ground, P3 on line 2 and X0 on line 10 are unchanged, and the two-bit run has line 0 erased with line 4 unchanged. The full lists are reported, and for each excluded level the draws that rule it out.

**Reported:** per draw, X0's and P3's collapse levels, with the classes, sets and labels at the first failed level and the final lower end; the class at every grid level for every start; P3's partial sheds; the two-bit start's landing at every level; the median, minimum and maximum collapse level for X0 and P3, and the count of "< 0.1"; the P3 levels and the row levels; per draw, J, τ and Ic on bonds 16, 18 and 20 and the row's weakest-Ic bond beside both collapse levels.

**The file is INCONCLUSIVE** if Letter 0 stopped, any replay in Letter 2 does not match, or the scored set has fewer than 30 draws. Otherwise it is READ.

**Rank correlation.** Spearman's ρ with average ranks for ties, as in pi_margin. A "< 0.1" collapse level takes the bottom rank, tied among themselves. A ρ is not scorable if more than a quarter of the scored draws are "< 0.1", if either rank list is constant, or if there are fewer than 3 draws.

**Priors (no weight; each scored hit or miss).**

Tom's, set before the seal. Each statement below is marked true or false by Tom. A statement marked true is a hit if it holds; a statement marked false is a hit if it does not. A statement that reads not scorable is reported as not scorable, neither hit nor miss.
- A. Lowering the row knob, with no bias, erases X0 to the ground in every scored draw.
- B. Lowering the row knob, with no bias, erases P3 to the ground in every scored draw at one common level.
- C. The ground is unchanged at every level in every scored draw.
- D. Every erase carries only its block's own labels: H(9,0)+1 and H(10,0)−1 for X0 and for the two-bit start's line-0 bit, and H(8,0)−1, H(9,0)+1 and H(10,0)−1 for P3.
- E. For X0 and for P3, the collapse level tracks the weakest Ic among the block's own row-0 bonds more closely than the weakest J among them.
- F. One grid level erases X0, P3 and the two-bit start's line-0 bit in every scored draw, while the ground, P3 on line 2, the X0 on line 10, and the two-bit start's line-4 bit stay unchanged in every scored draw.

**How each is read, fixed before the seal:**
- **A.** A holds if every scored draw's X0 has a collapse level and lands Empty at both its first failed grid level and its final lower end. A draw with "< 0.1", or another landing, makes A not hold, and the draw is listed.
- **B.** B holds if there is at least one P3 level. If there is none, B does not hold, and for each grid level the draws whose P3 did not land Empty are listed. P3's first failure is not used in B.
- **C.** C holds if every ground run at all nine levels is unchanged in every scored draw. Any other run makes C not hold, and the runs are listed.
- **D.** Over every X0 and P3 run, grid or bisection, that lands Empty, and every two-bit run that lands Line 4. D holds if each one's labels are exactly its block's labels above and nothing else, including no cancelling pair. Any other label list makes D not hold, and the runs are listed. If no run lands Empty, D reads not scorable.
- **E.** The block's own row-0 bonds are 18 and 20 for X0, and 16, 18 and 20 for P3. For each block, ρ_Ic is ρ of the collapse level against the smallest Ic among those bonds, and ρ_J against the smallest J among them. E holds if |ρ_Ic| > |ρ_J| for both blocks. A scorable block with |ρ_Ic| ≤ |ρ_J| makes E not hold. If no block makes E fail but one is not scorable, E reads not scorable.
- **F.** F holds if there is at least one row level. If there is none, F does not hold, and the reasons for each level are listed.

Tom's marks, given before sealing: A true, B true, C true, D true, E true, F true.

No other priors were given.

**Readings, not scored:**
- ρ of each collapse level against the smallest τ, J and Ic among the block's own bonds, and among all twelve row bonds;
- whether X0's and P3's collapse levels agree per draw, and ρ between them;
- P3's partial sheds, and every return to unchanged below a first failure;
- the two-bit start's landing at every level, beside the single X0's;
- the clean row's scans, including X0 on lines 2 and 4 and the vertical row knob.

## What each answer means (named before the run)
- **A or B holding.** Lowering the row's horizontal J alone clears that block on this model at these spreads, with no bias.
- **C holding.** The empty cell is not written by the same lowering.
- **D holding.** The erase goes through the block's own row-0 bonds only.
- **E.** Whether the weaker junction's strength or its raw J sets how far the knob must go.
- **F holding.** One fixed knob level clears both kinds of block on the row, also when another line holds a bit, and leaves the empty cell and the bits on the nearest lines on either side alone: the condition for a row erase.
- A miss on any of them names the draws. What any answer means for a built device is Tom's reading after the run.

## Not this file
- No dynamics, noise, bias, pumps, time or read current. No write. One knob (row 0's horizontal J); no one-cell knob, no vertical knob, no τ knob. No tilt except the side tilt that makes X0. No nudge. No conversions to rates, lifetimes or barriers. Records and CANDIDATE.npy are not loaded; line 8 unstarted; 308a1c02 unstepped.

## Flagged for the desk's read-through
- **F1.** relax(phase, A, Setting) returns the phase and a per-bond label array, and Setting takes J, w, τ and β, as CELL_P3_CHECK.py uses them.
- **F2.** The Up phase stops at 0.9 and the Return is the row's own Setting, with no separate 1.0 rung, as in the check scripts.
- **F3.** The shared prefix gives the same runs as running each level from scratch.
- **F4.** The off-grid path rule for bisection midpoints is new; the checks ran grid levels only.
- **F5 (settled).** The row shift is the one in ROW_COLLATERAL_CHECK.py (e7b7db14…f2df).
- **F6 (settled).** The letter's two-bit rule and ROW_COLLATERAL_CHECK.py's (which subtracts the ground moved by 4 rows) rest at the same set, E, index and zero modes, with no settle labels (TWO_BIT_RULE_CHECK.out, 1aff5cb7…020f). The letter's rule stays as written.
- **F7.** The knob bonds are 0, 2, …, 22, and the vertical row knob's are 2x + 1 and 2(x + 132) + 1 for x = 0 to 11, as in ROW_KNOB_CHECK.py.
- **F8.** index_zero under the row's own Setting gives the Return's index, as in pi_margin.
- **F9.** Pace: the build prompt's runtime estimate uses pi_margin's 0.22 s per relaxation.

## Decided before the seal
- The per-level procedure stays down, up, then return.
- The grid floor stays 0.1.
- P3's erase is judged at one common level (B, F), not at its first failure; its partial sheds are a reading.
- The ρ statistic uses the weakest bond.
- From Elsa's reply on draft 2: the single other-line X0 is on line 10, and the two-bit start covers line 4 (was OPEN 1); D covers the two-bit start's line-0 erase (was OPEN 2); F requires that erase (was OPEN 3) and also P3 on line 2 unchanged.

## Open points (resolved by Tom before the seal, Nov 23, as drafted)
1. A second knob row, the vertical row knob on the draws, or a whole-row write: none (the vertical row knob runs on the clean row only, for the reproduction).
2. A noise subset: none (left for the noise letter).
3. Other priors by name: none.

Nothing is written until the hash is printed.
