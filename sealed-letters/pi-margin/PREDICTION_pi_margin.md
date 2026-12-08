# PREDICTION — the margin of a stored block on the τ array: how large an offset on one bond P3 and X0 survive with no tilt, and whether that bond's transparency predicts it (T = 0)

Draft 3 for check. Not sealed. Drafted by Pip on Nov 16 at Tom's request. The design is Fable's, from Fable's handover of Nov 16. It has two fixes Pip raised, for a sign that never fails and for X0 rows that don't form, with their wording settled in the exchange with Tom on Nov 16, and a batch-means line added in the same exchange. Draft 2 adds three points from Fable's review: each sign's margin reported on its own, the steps after the first failure up to 1.0 as a reading, and the note on faces and offsets. Draft 3 adds three points from Fable's check of draft 2: statement F with ρ_side on S18, the pi_balance control's result at ±0.4 on S16 as a reading, and Fable's changed marks on A and D. All of it grew out of Tom's coaching of those windows and the back and forth around them, so the credit is blended. It builds on pi_tau (84daa3d5…4175), pi_balance (0dd780ff…5e08, outcome e956fd3c…a372) and pi_forecast (6a252d5d…9159, outcome 0a4f2ea4…270b). Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.

**Where this comes from.**
- **pi_tau.** On the clean τ = 0.94 array, P3 under π on bond 16 or bond 20 shed one column in all 50 draws. Under π on its middle bond, 18, it split three ways.
- **pi_balance and pi_forecast.** Each row ran an imbalance-alone control: an offset of ±0.4 on bond 16 with no middle tilt, then the return. It failed on 7 of 50 rows in each file.
- **Fable's hint (post hoc).** Across those two files, 14 draws failed the control. Read after the fact, the offset of 0.4 on bond 16 alone disturbed P3 in 10 of 10 draws with τ16 below 0.905, and in 4 of 90 at or above it. J on that bond looked ordinary in those draws. If this holds, the memory's weak point is its least transparent junction.

The hint was found after seeing the data. This letter writes the test down first, on 50 draws no one has seen, and then runs them.

T = 0. No noise and no time.

## Standing block
- This letter is written, saved and hashed before the script's first relaxation. The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No row, ε value, bisection or relaxation is dropped or rerun without being reported.
- Letters 0 and 1 run in order, and Letter 1 runs only if Letter 0 read as named. Letter 2 runs whatever Letter 1 shows. Letter 3 scores.
- The batch means (Letter 0) are printed and flushed to the log before any relaxation of any draw.
- Results are the classes, sets, energies and eigenvalues of static rests, the labels of each relaxation, the first-failure sizes and margins, and the rank correlations. No rate, lifetime, error rate or temperature scale is named, and no barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Code
**From the library.** The script imports one project file, SHAPE_LIB.py (1d412410…de75), checked by hash before anything runs and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From it the script uses Setting (per-bond J, w, τ and β), setting('tau', 0.94, 'all'), energy, grad, hess, index_zero, dset, relax and crossings. Setting carries no offsets: relax, energy, grad and hess take A as their own argument, so each offset is a copy of A0 with one entry changed, passed in. The library is not edited.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in the script header:** the strength function g, the offset A arrays, the side tilt that makes X0, the offset-phase index (as in pi_tau: the eigenvalues of hess at the offset A), the classes, the outward search and its bisection, the margins, the rank correlation, the batch means, the draws (v2's draw rule, with this letter's seeds), and the score. pi_forecast's script, run_pi_forecast.py (beec39bb…310c), may be reused where the rule is the same.

## Question
With no tilt, how large an offset on one bond does a stored block survive, and does that bond's transparency τ predict the size?

## Settings
- **A0 setting.** Every bond at A0. J and τ as the row's own (clean or draw). w = 0 on every bond.
- **Offset (b, ε).** A passed as a copy of A0 with A[b] = A0[b] + ε. Nothing else is changed. J, τ and w as in the A0 setting. There is no tilt on any other bond.
- **Side tilt.** A passed as a copy of A0 with A[16] = A0[16] + π, which is pi_tau's π on bond 16. It is used only to make X0.
- Letter 0 prints A0 on bonds 16, 18 and 20. If any is not 0, the file stops.

## Faces and offsets (a reading, not checked by the desk)
Fable's reading: in this model only the flux through each face matters. An offset ε on one bond is exactly +ε through one of the two faces that share it and −ε through the other, equal and opposite. So each scan is equally a push through a figure-eight loop over the two faces that share the scanned junction, and the results carry over to that description unchanged. Fable checked this in an independent rebuild: moving the middle tilt's π off bond 18 onto three other bonds that give every face the same flux reproduced the tilt energy and the landing to 12 decimals. The desk has not checked it, and nothing in this letter's score depends on it.

## The two signs
Each sign of ε, − and +, is reported on its own. The record does not fix which sign of a single-bond offset is the write direction and which is the erase direction for each scan on this array, so this letter does not name them. Each sign is named by its sign, and the letter reports which class each sign produced. Any naming as write or erase is a reading for after the run.

## The sequence (one run)
1. **Offset.** Relax the scan's start under Offset (b, ε).
2. **Return.** Relax from the offset's end under the A0 setting with the row's own J and τ. The offset is removed here.

Both relaxations are SHAPE_LIB's relax: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000. χ, dset and crossings use A0 in both phases. Every χ change must equal the sum of its labelled windings; a run whose χ-sum fails is marked unusable and reported.

**Recorded after each phase:** E (under that phase's A), the set (in A0), the index, zero modes and λ1, the angles of bonds 16, 18 and 20 in A0 in degrees, and the labels. The offset phase's index is recorded only. The class is read only from the return.

## Starts (each row)
- **P3.** PARKED_3x2_t060.npy relaxed under the row's A0 setting. It must rest as [8, 9, 10, 140, 141, 142], at index 0 with one zero mode and no labels. A draw whose P3 fails this is reported and left out of every count.
- **X0.** From the row's rested P3, one run of the side tilt then the return to A0, as in the sequence above with the side tilt in place of the offset. X0 is the return's end, used as it is. It must rest as [9, 10, 141, 142] at index 0 with one zero mode. The labels of both phases are recorded.
- **A row whose side tilt does not leave [9, 10, 141, 142] at index 0 with one zero mode** is left out of the X0 scan only. It is listed with what it became, and it stays in both P3 scans. If the clean row fails this, the file stops in Letter 0.

## The three scans (each row)
- **S16.** Start P3, offset on bond 16.
- **S18.** Start P3, offset on bond 18.
- **S20.** Start X0, offset on bond 20.

"That bond" in the statements below is the scan's own bond: 16 for S16, 18 for S18, 20 for S20. Its transparency is the row's τ on that bond, and its J the row's J on that bond.

## Classes of the return's landing
In this order; the first that applies is the class:
1. **Unclassified:** either relaxation hits its cap, or the return ends at index ≥ 1 or with a second zero mode, or the run is marked unusable.
2. **Kept:** the return's set equals the scan start's set (P3's for S16 and S18, X0's for S20).
3. **Empty:** set [].
4. **Left:** set [8, 9, 140, 141].
5. **Right:** set [9, 10, 141, 142].
6. **P3:** set [8, 9, 10, 140, 141, 142].
7. **Other:** anything else, reported with its set and E.

Because Kept comes first, Right cannot appear on S20 and P3 cannot appear on S16 or S18. Kept is judged on the set alone. Whether a Kept run has labels in either phase is recorded as a reading.

## Control
- **ε = 0.** For each row and each scan, one run at ε = 0. It must land Kept with no labels in either phase.
- On the clean row, a miss on any scan stops the file in Letter 0.
- On a draw, a miss is flagged. That scan's search is still run and reported, and that draw is left out of that scan's score.

## The search (each row, each scan, each sign)
For each sign s, − and +, separately:
- **Outward steps.** Run at ε = s × k/10 for k = 1, 2, …, 31 (k/10 computed as a Python float division), and then at ε = s × π (math.pi), in that order. The margin search stops at the first run that is not Kept. Unclassified is not Kept and is the first failure, with its class reported.
- **No failure.** If every run up to and including s × π is Kept, the sign shows no failure, and its first-failure size is "≥ π".
- **Bisection.** Otherwise the failure lies between the last Kept size (0 if the first step failed, which the control covers) and the first failed size. Run at the midpoint of the two sizes, with sign s. If the midpoint is Kept, it becomes the lower end; if it is not Kept, it becomes the upper end. Halve until upper minus lower is below 1e-3 rad. The first-failure size is the final interval's midpoint.
- **What the block became.** The class and set at the first failed outward step, and at the bisection's final upper end, are reported.
- **Steps after the first failure (a reading only).** If the first failed outward step is at k ≤ 9 (|ε| below 1.0), keep stepping on the same grid, ε = s × k/10 for each later k up to 10 (|ε| = 1.0), after the bisection. Report the class at each of these steps, in order, from the first failure to 1.0. Any of them that lands Kept is reported as a return to Kept, with its ε and that class sequence. These steps never change the first-failure size or the margin, and they are not bisected. If the first failure is at |ε| = 1.0 or above, or the sign shows no failure, there are no such steps.

**Margin.** If a sign shows no failure up to π, its margin is reported as "≥ π". A draw's margin is the smaller of its two signs, so it is "≥ π" only if both are. Each sign's first-failure size is reported separately as that sign's margin, named − or +, with the class it produced. Which sign set the draw's margin is also reported (+ if they are equal).

**Stated limit.** The margin is set by the first failed step. A failure window narrower than 0.1 that lies below the first one found would be missed. Above the first failure, the steps up to 1.0 see a return to Kept only if it covers one of their grid points, so a Kept window narrower than 0.1 can be missed there, and a return to Kept above 1.0 is not looked for. Inside the final 0.1 interval, the bisection finds one change from Kept to not Kept; if there is more than one, it finds one of them.

## Rank correlation
- **Spearman's ρ** with average ranks for ties: rank each list from smallest to largest, give tied values the average of the ranks they span, and take the Pearson correlation of the two rank lists.
- **"≥ π" margins.** For the rank correlation in A, such draws take the top rank, tied among themselves. The same rule is used for every ρ in this letter.
- **Not scorable.** If more than a quarter of a scan's scored draws are "≥ π", A reads not scorable for that scan. A scan's ρ is also not scorable if either rank list is constant, or if the scan has fewer than 3 scored draws.
- **Per scan, the script reports three:** ρ_τ (margin against that bond's τ), ρ_J (margin against that bond's J) and ρ_Ic (margin against that bond's Ic = J g(τ)). ρ_Ic is a reading only.
- **On S18 only, a fourth:** ρ_side, the margin against the smaller of Ic on bond 16 and Ic on bond 20, the two side bonds of P3, with the same rules for ranks, ties and "≥ π". It is scored only in F.
- **g(τ).** TH = numpy.linspace(0, π, 400001). g(τ) = the largest value of sin(TH)/sqrt(1 − τ sin²(TH/2)) over TH, as in pi_forecast.

## Rows
- **Clean:** J = 1 and τ = 0.94 on every bond. Its scans are run and reported as readings. It is not in any ρ, median or count of draws.
- **Draws:** 50 draws at v2's spreads, fresh to this letter (rooted at this seal, so none of them is a pi_tau, pi_balance or pi_forecast draw).

## The draws
As in v2's D arm, pi_balance and pi_forecast, with this letter's seeds:
- Draw k, for k = 0 to 49, takes numpy.random.default_rng(seed("margin:" + str(k))). It draws ξ = standard_normal(288) and then η = standard_normal(288), in that order, indexed by bond.
- J_b = 1 + 0.05 ξ_b, clipped to [0.5, 1.5]; τ_b = 0.94 + 0.03 η_b, clipped to [0.80, 0.99]. The clip count is printed.

## Seeds
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- The only labels are "margin:0" to "margin:49". Use only these seeds; no other seed may be used: no registry seed, no earlier letter's hash, and no desk-check string. None of these labels has been used before.

## Letter 0: inputs and checks
Expected hashes:
```
drawing_card_v2.py                  9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SHAPE_LIB.py                        1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                  235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
CRITERIA_plain_ffxy.md              8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828
PREDICTION_uniform_array_v2.md      78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9
PREDICTION_pi_tau.md                84daa3d5905eca9f0c809ba716ae5eca910211c7978abae380ada9ff5d094175
OUTCOME_pi_tau.md                   6676e8b5588b38e32d239ff108ce0b481552e1d7deb0976c75d0338b70d5009c
PREDICTION_pi_balance.md            0dd780ff01f3c479886988c3c8d0e8d0c711768e7ebafa6d18eae86c09305e08
OUTCOME_pi_balance.md               e956fd3c355949480afef905a5b2ce75a0d305454098759354860dbb71d1a372
PREDICTION_pi_forecast.md           6a252d5d7a77c4b304ed6ec04d71cb1da2cbbc416cf55a75e767da8620729159
OUTCOME_pi_forecast.md              0a4f2ea47eb0e03e89fc0d4f5e65cb8c7e19a7baa08511fd6fa97b8bc355270b
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **Hashes.** All of these are checked before anything runs, and any miss stops the file. The earlier letters and outcomes are checked for provenance only; nothing is read from them. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **A0.** A0[16], A0[18] and A0[20] are printed and must be 0.
- **Clean start.** P3 relaxed under the clean A0 setting must give E −1132.725561290245 within 1e-9, set [8, 9, 10, 140, 141, 142], index 0, one zero mode, no labels.
- **Clean X0.** The side tilt on the clean P3, then the return, must leave [9, 10, 141, 142] at index 0 with one zero mode. If it does not, the file stops. Its E, and the labels of both phases, are printed. pi_tau's clean X0, loaded from PARKED_2x2.npy, rested at E −1133.989965055457; the new E is printed beside it as a reading, not a stop.
- **Clean controls.** The ε = 0 run on S16, S18 and S20 of the clean row must each land Kept with no labels in either phase.
- **The offset-phase index.** At A0, the eigenvalue code matches index_zero on the clean P3 start within 1e-9.
- **g.** Print g(0.94). It must be 1.6064915440790137 within 1e-9.
- **Seeds and draws.** Print seed("margin:0") and seed("margin:49"), the first three ξ and η of draw 0, and the clip count over all 50 draws.
- **Batch means, printed before any draw is relaxed.** Over the 50 draws: the mean J and the mean τ on bond 16, bond 18 and bond 20, each beside the mean J and the mean τ over all 288 bonds of all 50 draws (14,400 values each). Also, as a reading, each probed bond's place among the 288 bonds when the bonds are ordered by their 50-draw mean τ, and by their 50-draw mean J (1 = highest). Flush the log after this.
- **The script's SHA-256** is printed.
- **The file stops** if any check above misses. The batch means and the X0 energy beside pi_tau's are readings and never stop the file.

## Letter 1: the scans
In this order, flushing the log after each row:
1. **The clean row:** S16, S18 and S20, each its ε = 0 control (already run in Letter 0, and printed again here) and then the search for each sign.
2. **Each of the 50 draws, in order:** settle P3, make X0, then for each of S16, S18 and S20, the ε = 0 control and the search for each sign. A draw whose X0 does not form skips S20, and the log says so with what the side tilt left.

## Letter 2: code checks
- **Replay.** For draws "margin:0" and "margin:49", on S16, rerun the two runs at the final bisection interval's ends (the Kept lower end and the failed upper end) for the sign that set the margin. Every phase's E, set and labels must match the run's exactly. Print the landing's buffer hash from both runs. If that sign showed no failure, replay its run at s × π instead. If a draw is not counted, replay its P3 settle instead, and print its buffer hash from both runs.
- **X0 replay.** Rebuild X0 for draws 0 and 49 from their rested P3. The buffer hash must match the run's exactly.
- **Draw replay.** Rebuild draws 0 and 49 from fresh generators. Their J and τ must equal the run's exactly.

## Letter 3: score and priors
**The scored set of a scan.** The counted draws (P3 rested) that pass that scan's ε = 0 control, and for S20, whose X0 formed. The clean row is never in it.

**Per scan, reported:**
- the number of counted draws, the draws that failed the control (listed), and for S20 the rows left out because X0 did not form (listed with what they became) and the size of the scored set;
- every draw's margin; each sign's margin, − and +, with the class it produced at the first failed step and at the final upper end; and which sign set the margin;
- the count of "≥ π" margins, and the median, minimum and maximum of the finite margins;
- for each sign separately, the count of "≥ π", the median, minimum and maximum of its finite margins, and how many draws' first failures landed in each class;
- every return to Kept found by the steps after the first failure, with its draw, sign, ε and class sequence, and the number of draws and signs that showed one;
- ρ_τ, ρ_J and ρ_Ic, and on S18 ρ_side, each with its number of draws, or not scorable with the reason.

**Median.** The middle value of the scored set's margins in order, or the mean of the two middle values if the count is even.

**The file is INCONCLUSIVE** if Letter 0 stopped, if any replay in Letter 2 does not match, or if S16's scored set has fewer than 30 draws. Otherwise it is READ.

**Priors (no weight; each scored hit or miss).**

Tom's, set before the seal. Each statement below is marked true or false by Tom. A statement marked true is a hit if it holds; a statement marked false is a hit if it does not. A statement that reads not scorable is reported as not scorable, neither hit nor miss.
- A. On each scan, the margin's rank correlation with that bond's transparency is at least +0.6.
- B. Every draw with τ16 below 0.905 has a P3 margin under 0.4 on bond 16.
- C. At most 3 draws with τ16 at 0.93 or above have a margin under 0.4.
- D. Raw J predicts the margin worse than transparency does.
- E. X0's median margin is smaller than P3's.
- F. On S18, the margin tracks the weaker side junction better than the scanned bond's own transparency.

**How each is read, fixed before the seal:**
- **A.** ρ_τ on S16, S18 and S20. A holds if ρ_τ ≥ +0.6 on all three. If any scorable scan has ρ_τ below +0.6, A does not hold. If every scorable scan is at or above +0.6 but at least one scan is not scorable, A reads not scorable.
- **B.** S16's scored set. Among its draws with τ16 < 0.905, B holds if every one has a margin < 0.4. A "≥ π" margin is not under 0.4. If the scored set has no draw with τ16 < 0.905, B reads not scorable.
- **C.** S16's scored set. Among its draws with τ16 ≥ 0.93, C holds if the number with a margin < 0.4 is 3 or fewer. The draws counted are listed.
- **D.** On each scan, compare |ρ_J| with |ρ_τ|. D holds if |ρ_J| < |ρ_τ| on all three scans. A scorable scan where |ρ_J| ≥ |ρ_τ| makes D not hold. A scan is not scorable for D under the same rules as for A (more than a quarter "≥ π", a constant rank list, or fewer than 3 draws). If no scorable scan makes D fail but at least one scan is not scorable, D reads not scorable.
- **E.** P3's median margin is S16's (bond 16). X0's median margin is S20's (bond 20). E holds if X0's median is strictly smaller than P3's. If S20's scored set has fewer than 40 draws, E reads not scorable. If either median involves a "≥ π" margin, E reads not scorable.
- **F.** S18's scored set. F holds if ρ_side is strictly larger than ρ_τ on S18, each taken with its sign. If S18 is not scorable under A's rules, F reads not scorable.

Tom's marks: A true, B true, C true, D false, E true, F true.

Fable's marks: A false, B true, C true, D false, F true; no mark on E. Fable's reason for A and D false is S18 alone. Under an offset on the middle bond, Fable expects a side column to give way first, as in pi_tau's Left and Right landings, where only a side bond slipped, so τ18 should predict that margin poorly. Fable expects S16 and S20 to meet A and D on their own.

Other priors (by name), if given: each a separate block under its giver's name, set before the seal and scored the same way.

**Readings, not scored:**
- every run's E, set, index, labels and class, and the angles of bonds 16, 18 and 20 at the offset's end and at the return;
- the clean row's margins on all three scans, with both signs;
- the gap between the two signs' first-failure sizes for each draw and scan;
- ρ_τ for each sign's margin alone, on each scan;
- the class sequence of the steps after each first failure, up to 1.0;
- on S16, each draw's result under pi_balance's control rule at ε = +0.4 and at ε = −0.4 (Kept with no labels in the return, or not), taken from the runs already made at those two steps;
- ρ_Ic on each scan, beside ρ_τ and ρ_J;
- the Kept runs whose offset or return phase has labels, by scan;
- on any sign that reaches π, whether the runs at +π and −π land alike (the two offsets differ by a full turn);
- for each draw, J and τ on bonds 16, 18 and 20, beside its margins;
- the batch means and the probed bonds' places among the 288.

## What each answer means (named before the run)
- **A high ρ_τ on a scan, with fresh draws.** On this model, the margin of a stored block against an offset on that bond is set by that junction's transparency, as Fable's hint suggested. A floor on τ would then be a candidate design rule for surviving a given disturbance, on this model only.
- **B and C holding.** The threshold near τ16 = 0.905, read after the fact, also sorts fresh draws at an offset of 0.4. Missing them means the hint was partly a fit to seen data.
- **ρ_τ well above |ρ_J|.** Transparency matters more than raw J for the margin at these spreads. The spreads differ (J by 0.05 around 1, τ by 0.03 around 0.94), so this compares the two as drawn, not per unit.
- **X0's margin smaller or larger than P3's.** Whether the 2-wide pair is more or less fragile on its edge bond than the 3-wide block on bond 16. What that means for which state to store is a reading for Tom.
- **The two signs differing, or a return to Kept above the first failure.** The block's tolerance is not the same both ways, or failure is not a single threshold on that sign. Which sign is write and which is erase is a reading for after the run, from the classes each sign produced.
- **F holding.** Under an offset on the middle bond, what gives way is a side column, and the block's margin there is set by its weaker side junction, as pi_forecast found for the landing.
- **A low ρ on every scan.** The margin is not predicted by one bond's own values, and the hint does not carry over.
- What any answer means for a built device is a reading for Tom after the run. Nothing here is a device result.

## Not this file
- **No dynamics.** No noise, pumps, time, inertia or read current. Nothing is read during an offset.
- **No tilt.** No π on bond 18. The side tilt is used only to make X0.
- **Nothing else varied.** Offsets only on bond 16 or 18 for P3 and bond 20 for X0, one bond at a time. No other start, drawing, size, edge, chirality or spread. No parking. Nothing is retuned after the hash.
- **No fit.** The margins are ranked against single-bond values, and on S18 also against the smaller Ic of the two side bonds. No model of the margin is fitted.
- **No nudge.** A relaxation ending at index ≥ 1 is Unclassified.
- **No conversions.** No rate, error rate, lifetime or temperature scale, no barrier named, no climb computed. A margin is an offset size in radians on this model, not a barrier.
- **Untouched.** Records and CANDIDATE.npy are not loaded. No line 8. 308a1c02 stays unstepped.

Nothing is written until the hash is printed.
