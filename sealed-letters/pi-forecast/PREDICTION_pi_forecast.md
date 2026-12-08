# PREDICTION — the forecast of the middle π tilt on the τ array: does each draw's junction strength, known before the tilt, name where P3 lands (T = 0)

Draft 1 for check. Not sealed. Drafted by Pip on Nov 15 at Tom's request. The idea comes from two readings of pi_balance made after the run: Elsa's crossing check (the side that let go had the weaker junction, by critical current) and Fable's fit of the switching points on the local junction values. Both grew out of Tom's coaching of those windows and the back and forth around them, so the credit is blended. The pi_balance design, whose rules this letter reuses, is Fable's. It builds on pi_tau (84daa3d5…4175) and pi_balance (0dd780ff…5e08, outcome e956fd3c…a372). Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.

**Where this comes from.**
- **pi_tau.** On the clean τ = 0.94 array, P3 under π on its middle bond, H(9,0) (bond 18), erased to the ground. In 50 draws it split three ways: erased, landed on [8, 9, 140, 141], or landed on [9, 10, 141, 142].
- **pi_balance.** An extra offset on bond 16 did not steer the landing at these spreads. The clean empty window is 0.256 rad wide and does not close. Disorder moved the switching points about as far as the window is wide.
- **Elsa's crossing check (post hoc).** Junction strength is the critical current, Ic = J g(τ), from the τ junction energy. At ε = 0 on pi_balance's 50 draws, 37 shed one side. In 36 of them the side that let go had the lower Ic; with raw J alone, 29. The one miss, draw 24, had ln(Ic16/Ic20) = +0.0019. Draws landing Empty had a smaller |gap| than draws that shed. The switching points line up with the gap.
- **Fable's fit (post hoc).** Each draw's switching point against its six local junction values explains about 89% of the variation over 28 draws, with τ on bond 16 carrying the most weight.

Both readings were made after seeing the data. This letter writes the forecast down first, on draws no one has seen, and then runs them.

T = 0. No noise and no time.

## Standing block
- This letter is written, saved and hashed before the script's first relaxation. The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No draw, ε value, bisection or relaxation is dropped or rerun without being reported.
- Letters 0 and 1 run in order, and Letter 1 runs only if Letter 0 read as named. Letter 2 is scored separately: its result does not change Letter 1's score. Letter 3 runs whatever Letters 1 and 2 show.
- The forecast for every draw, and the forecast table's SHA-256, are printed and flushed to the log before any relaxation of any draw.
- Results are the classes, sets, energies and eigenvalues of static rests, the labels of each relaxation, the switching points, and the forecasts and their score. No rate, lifetime, error rate or temperature scale is named, and no barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Code
**From the library.** The script imports one project file, SHAPE_LIB.py (1d412410…de75), checked by hash before anything runs and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From it the script uses Setting (per-bond J, w, τ and β), setting('tau', 0.94, 'all'), energy, grad, hess, index_zero, dset, relax and crossings. Setting carries no offsets: relax, energy, grad and hess take A as their own argument, so each tilt is a copy of A0 with entries changed, passed in. The library is not edited.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in the script header:** the strength function g, the forecast, the forecast table and its hash, the dead-band rule, the reader of pi_balance's outcome, the tilted A arrays, the tilt-phase index (as in pi_tau: the eigenvalues of hess at the tilted A), the classes, the grid scan, the bisection, the draws (v2's draw rule, with this letter's seeds), and the score. pi_balance's script (d386a936…90f8) may be reused where the rule is the same. The parsing code in Elsa's BALANCE_CROSSINGS_CHECK.py may be reused to read pi_balance's outcome.

## Question
Under the plain π middle tilt (ε = 0, pi_tau's tilt) and then the return to A0, does each draw's junction strength on bonds 16 and 20, computed before any relaxation, forecast where P3 lands: Left, Right or Empty?

## Junction strength and the forecast
- **g(τ).** TH = numpy.linspace(0, π, 400001). g(τ) = the largest value of sin(TH)/sqrt(1 − τ sin²(TH/2)) over TH. This is the critical current of one τ junction per unit J, from U = −(4J/τ) sqrt(1 − τ sin²(θ/2)).
- **Strength.** Ic_b = J_b g(τ_b) for bonds 16 and 20.
- **Gap.** gap = ln(Ic16/Ic20). A negative gap means bond 16 is the weaker.
- **Side forecast.** Right if Ic16 < Ic20, Left if Ic16 > Ic20, Empty if they are exactly equal. (The weaker side lets go: Right is [9, 10, 141, 142], the pair left when column 8, beside bond 16, goes.) This is Elsa's rule as her script scores it.
- **Three-way forecast.** Empty if |gap| ≤ g0; otherwise the side forecast.
- **The dead band g0** is fixed in Letter 0, before any new draw, by the rule below.

## The dead band g0 (fixed before any new draw)
- **Source.** pi_balance's outcome, OUTCOME_pi_balance.md (e956fd3c…a372), on its 50 counted draws. J and τ on bonds 16 and 20 are read from its per-draw J and τ table. Each draw's class at ε = 0 is read from its per-draw switching table as BALANCE_CROSSINGS_CHECK.py reads it: the class on the ε = 0 side of the row's switching points, or the row's single class if it has no switch.
- **Reproduce first.** The read must give, at ε = 0, Right 21, Empty 12, Left 16, Kept 1, and of the 37 sheds, 36 with the lower Ic on the side that let go (miss draw 24, gap +0.0019 to 4 decimals). These are printed. A mismatch is reported and the fallback below is used.
- **Candidates.** 0 and each draw's |gap|.
- **Three-way accuracy at a candidate.** Over all 50 draws, the count whose three-way forecast (Empty if |gap| ≤ the candidate, else the side forecast) equals its class at ε = 0. A draw whose class is Kept, Other or Unclassified is always a miss.
- **g0** is the candidate with the highest count. Ties go to the smallest candidate. g0 is printed with its count, and with the counts at g0 = 0 for comparison.
- **Fallback.** If the outcome file's hash fails, or its tables can't be read, or the reproduction above misses, g0 = 0 (a two-way forecast). The log says so and why. The file goes on.

## Settings
- **A0 setting.** Every bond at A0. J and τ as the row's own (clean or draw). w = 0 on every bond.
- **Tilt (ε).** A passed as a copy of A0 with A[18] = π and A[16] = A0[16] + ε. J, τ and w as in the A0 setting. Letter 1 uses ε = 0 only.
- **Imbalance alone (ε).** A passed as a copy of A0 with A[16] = A0[16] + ε, and A[18] at A0. Letter 2 only.
- Letter 0 prints A0 on bonds 16, 18 and 20. If any is not 0, the file stops.

## The sequence (one run)
1. **Tilt.** Relax the settled P3 start under the tilt's A.
2. **Return.** Relax from the tilt's end under the A0 setting with the row's own J and τ. Every offset is removed here.

Both relaxations are SHAPE_LIB's relax: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000. χ, dset and crossings use A0 in both phases. Every χ change must equal the sum of its labelled windings; a run whose χ-sum fails is marked unusable and reported.

**Recorded after each phase:** E (under that phase's A), the set (in A0), the index, zero modes and λ1, the angles of bonds 16, 18 and 20 in A0 in degrees, and the labels. The tilt phase's index is recorded only. The class is read from the return.

## Classes of the return's landing
In this order; the first that applies is the class:
1. **Unclassified:** either relaxation hits its cap, or the return ends at index ≥ 1 or with a second zero mode, or the run is marked unusable.
2. **Left:** set [8, 9, 140, 141].
3. **Right:** set [9, 10, 141, 142].
4. **Empty:** set [].
5. **Kept:** P3's set.
6. **Other:** anything else, reported with its set and E.

## The draws
As in v2's D arm and pi_balance, with this letter's seeds:
- Draw k, for k = 0 to 199, takes numpy.random.default_rng(seed("forecast:" + str(k))). It draws ξ = standard_normal(288) and then η = standard_normal(288), in that order, indexed by bond.
- J_b = 1 + 0.05 ξ_b, clipped to [0.5, 1.5]; τ_b = 0.94 + 0.03 η_b, clipped to [0.80, 0.99]. The clip count is printed.
- A draw whose P3 start fails to rest as P3, at index 0 with one zero mode and no labels, keeps its printed forecast, is reported, and is left out of the counts only.

## Seeds
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- The only labels are "forecast:0" to "forecast:199". No other seed is used: no registry seed, no earlier letter's hash, and no desk-check string. None of these labels has been used before.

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
BALANCE_CROSSINGS_CHECK.py          5785fdab9240359f3cbe276c29f5906d26d98558407db8617d57cc0f0d23d6bc
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **Hashes.** All of these are checked before anything runs, and any miss stops the file, except OUTCOME_pi_balance.md and BALANCE_CROSSINGS_CHECK.py: a miss on either is reported, the dead band falls back to g0 = 0, and the file goes on. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **A0.** A0[16], A0[18] and A0[20] are printed and must be 0.
- **Clean start.** P3 relaxed under the clean A0 setting must give E −1132.725561290245 within 1e-9, set [8, 9, 10, 140, 141, 142], index 0, one zero mode, no labels.
- **pi_tau reproduced.** On the clean row at ε = 0, the tilt's E must be −1138.096970928477 within 1e-9, with labels H(8,0) −1, H(9,0) +1, H(10,0) −1, and the return Empty at E −1138.056800749073 within 1e-9.
- **The clean forecast.** On the clean row Ic16 = Ic20, so the gap is 0 and the forecast is Empty, which the line above must also show.
- **The tilt-phase index.** At A0, the eigenvalue code matches index_zero on the clean P3 start within 1e-9.
- **g.** Print g(0.94). It must be 1.6064915440790137 within 1e-9. Print g(0.80) and g(0.99) as readings.
- **The dead band.** The reproduction of Elsa's counts, g0, its three-way count, and the count at g0 = 0, as in the section above, or the fallback and its reason.
- **Seeds and draws.** Print seed("forecast:0") and seed("forecast:199"), the first three ξ and η of draw 0, and the clip count over all 200 draws.
- **The script's SHA-256** is printed.
- **The file stops** if any check above misses, except as stated for the dead band.

## Letter 1: the forecast, then the landing (scored)
In this order:
1. **Build all 200 draws** from their seeds. No relaxation yet.
2. **The forecast table.** For every draw, compute Ic16, Ic20, gap, the side forecast and the three-way forecast. Print the table, one line per draw, as `k,Ic16,Ic20,gap,side,three` with floats in Python repr and the forecasts as words, joined by LF with a final LF, in draw order. Print the SHA-256 of that exact text (UTF-8). Flush the log. Print J and τ on bonds 16 and 20 beside each line as a reading; they are not in the hashed text.
3. **Then run** each draw in order: settle the P3 start under the draw's A0 setting, then the run at ε = 0 (tilt, return). Flush the log after each draw.

## Letter 2: switching points against the fits (first 50 draws, scored separately)
On draws "forecast:0" to "forecast:49", with pi_balance's rules unchanged:
- **Control.** Imbalance alone at ε = −0.4 and +0.4, then return. Each must land Kept with no labels in the return; a row where either does not is flagged.
- **Grid.** ε at −0.4 + 0.02 k, k = 0 to 40. Grid index 20 is exactly 0, and its run must match the draw's Letter 1 run exactly (E, set, labels); a mismatch is reported.
- **Bisection.** As in pi_balance: each interval whose ends differ is halved to below 1e-6 rad; a midpoint matching neither end has both halves bisected; an Unclassified midpoint stops that interval, which is reported with its ends and flagged unresolved. A switching point is its final interval's midpoint, named by its classes as below|above.
- **Monotonic** as in pi_balance, judged on the ordered list of grid points and midpoints.
- **The fits, written here before the run** (Elsa's post-hoc linear fits on pi_balance, gap = ln(Ic16/Ic20)):
  - Left|Empty: ε* = −0.056 + 1.627 gap
  - Empty|Right: ε* = +0.073 + 2.446 gap
  - Kept|Right: ε* = +0.018 + 1.891 gap
- **Which points count.** Resolved switching points of counted draws that are monotonic and pass the control, grouped by class pair. The fits are used as written; nothing is refitted.
- **For each of the three pairs:** n, the raw standard deviation of ε*, the residual standard deviation of ε* minus the fit, and the mean residual, all with the population divisor n. Switching points of any other pair are listed as readings.

## Letter 3: code checks
- **Replay.** Rerun the ε = 0 run of draws "forecast:0" and "forecast:199". Every phase's E, set and labels must match exactly. Print the landing's buffer hash from both runs.
- **Draw replay.** Rebuild draws 0 and 199 from fresh generators. Their J and τ must equal the run's exactly.
- **Forecast replay.** Rebuild the forecast table from fresh generators for all 200 draws. Its SHA-256 must equal the one printed before the run.

## Score (named before the run)
**Letter 1, the forecast.**
- **Counts.** Counted draws, and the number in each class. Kept, Other and Unclassified draws are listed with their gaps and left out of the accuracies below.
- **Side accuracy.** Among counted draws that land Left or Right, the number whose landing equals the side forecast, out of how many, as a percentage, with the one-sided sign-test tail: the chance of at least that many hits out of that many tries at one half each.
- **Raw-J reading.** The same count with Ic replaced by J (Right if J16 < J20), beside it.
- **Three-way accuracy.** Among counted draws that land Left, Right or Empty, the number whose landing equals the three-way forecast. Also reported as a 3 × 3 table, forecast against landing.
- **The Empty forecast.** Among counted draws that land Left, Right or Empty, the share of draws forecast Empty that land Empty, beside the share of all of them that land Empty. If no draw is forecast Empty, that is said.
- **Misses.** Every side miss and every three-way miss, listed with its draw, gap, forecast, landing, and J and τ on bonds 16, 18 and 20.
- **The file is INCONCLUSIVE** if Letter 0 stopped, if the forecast table's hash was not printed before the first relaxation of a draw, if the forecast replay does not match, or if fewer than 30 draws land Left or Right. Otherwise it is READ.

**Letter 2, the fits.** The three rows of n, raw sd, residual sd and mean residual, the count of draws counted, monotonic and control-passed, and the class at ε = 0 of each of the 50 rows. A pair with fewer than 3 resolved points is reported as too few.

**Priors (no weight; each scored hit or miss).**

Tom's, set before the seal. Each statement below is marked true or false by Tom. A statement marked true is a hit if it holds; a statement marked false is a hit if it does not.
- A. Side accuracy is at least 90%.
- B. Every counted draw that lands Left or Right lands on its forecast side.
- C. Raw-J side accuracy is lower than Ic side accuracy.
- D. The share of draws forecast Empty that land Empty is higher than the share of all scored draws that land Empty. (If no draw is forecast Empty, D does not hold.)
- E. Three-way accuracy is at least 75%.
- F. At least 5 of the 200 draws land Kept.
- G. In Letter 2, the residual sd is below the raw sd for all three pairs, Left|Empty, Empty|Right and Kept|Right. (A pair with fewer than 3 points counts as not below.)

Tom's marks, given before sealing: A true, B false, C true, D true, E true, F true, G true.

Other priors (by name), if given: each a separate block under its giver's name, set before the seal and scored the same way.

**Readings, not scored:**
- every draw's forecast line, J and τ on bonds 16, 18 and 20, and its landing, energies and labels;
- the angles of bonds 16, 18 and 20 at the tilt's end and at the return, for every draw;
- the gap of each Kept draw beside the gap of the draws that shed;
- in Letter 2, every row's grid classes, switching points, window and flags, and the control result.

## What each answer means (named before the run)
- **High side accuracy on fresh draws.** The landing is written in the junction strengths before the tilt starts. The fork carries a small difference at the crossings into a large one in the faces, and which way it goes is set by the build, not the moment.
- **Side accuracy near one half.** Elsa's 36 of 37 was a fit to seen data, and the side is not forecast by Ic alone.
- **Ic beating raw J.** Transparency matters as well as J, as Fable's fit suggested.
- **A working Empty forecast.** The dead band is a property of the draw's balance, not only of chance.
- **Residuals well below the raw spread.** The built-in offset pi_balance measured is mostly the junction gap, so it could be measured per element and compensated. What that means for a gate or a sensor is a reading for Tom after the run.

## Not this file
- **No dynamics.** No noise, pumps, time, inertia or read current. Nothing is read during a tilt.
- **Nothing else varied.** No tilt other than π on bond 18, with an offset on bond 16 only in Letter 2. No weaker-J or pure-tip scan. No other drawing, size, chirality or start. No parking. Nothing is retuned after the hash.
- **No new fit.** Letter 2 scores the three fits as written. No forecast uses bond 18, the six-value fit, or any value not named here.
- **No memory-margin scan.** The imbalance-alone control runs only at ±0.4 in Letter 2, as in pi_balance.
- **No nudge.** A relaxation ending at index ≥ 1 is Unclassified.
- **No conversions.** No rate, error rate, lifetime or temperature scale, no barrier named, no climb computed.
- **Untouched.** Records and CANDIDATE.npy are not loaded. No line 8. 308a1c02 stays unstepped.

Nothing is written until the hash is printed.
