# PREDICTION — the balance of the middle π tilt on the τ array: where each draw's landing switches as one side is tipped (T = 0)

Final draft for check. Not sealed. Drafted by Pip on Nov 15. The design is Fable's (a cold-reading window Tom brought in): per-draw switching points found by bisection, their spread as the element's built-in offset, the expected order of landings, the false-gate controls, and the named test of the mirror reading, and, in draft 2, the bisection, monotonic and unresolved rules and the pure-tip reading. Draft 3 adds five small corrections from Fable's check of draft 2: the pure tip named in the run order and in Not this file, every switching point entering the spread, an Unclassified end, and the replay's fallback. It builds on the pi_tau letter (84daa3d5…4175, outcome 6676e8b5…009c). Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.

**Where this comes from.**
- **pi_tau.** On the clean τ = 0.94 array, P3 under π on its middle bond, H(9,0) (bond 18), erased to the ground. The tilt slipped H(8,0) −1, H(9,0) +1 and H(10,0) −1. In 50 draws it split: 17 erased, 16 landed on [8, 9, 140, 141], and 17 landed on [9, 10, 141, 142]. P3 under π on bond 16 or bond 20 shed one column in all 50 draws.
- **Fable's reading.** The clean grid is mirror-symmetric, so both side columns leave together and the cell lands empty. Any imbalance lets one side go first, and the 2-wide pair left behind is stable. If so, a small deliberate imbalance steers the landing, and the middle tilt is a balanced decision element. Whether disorder or the imbalance wins is the question.

T = 0. No noise and no time.

## Standing block
- This letter is written, saved and hashed before the script's first relaxation. The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No row, ε value, bisection or relaxation is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- Results are the classes, sets, energies and eigenvalues of static rests, the labels of each relaxation, and the switching points. No rate, lifetime, error rate or temperature scale is named, and no barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Code
**From the library.** The script imports one project file, SHAPE_LIB.py (1d412410…de75), checked by hash before anything runs and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From it the script uses Setting (per-bond J, w, τ and β), setting('tau', 0.94, 'all'), energy, grad, hess, index_zero, dset, relax and crossings. Setting carries no offsets: relax, energy, grad and hess take A as their own argument, so each tilt is a copy of A0 with entries changed, passed in. The library is not edited.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in the script header:** the tilted A arrays, the tilt-phase index (as in pi_tau: the eigenvalues of hess at the tilted A), the classes, the grid scan, the bisection, and the draws (v2's draw rule, with this letter's seeds). pi_tau's script (8b0b541d…899c) may be reused where the rule is the same.

## Question
With π on P3's middle bond, an extra offset ε on bond 16 tips one side. As ε runs from negative to positive, at what ε does each draw's landing switch, how widely do those switching points spread across draws, and is there a window where the cell lands empty?

## Settings
- **A0 setting.** Every bond at A0. J and τ as the row's own (clean or draw). w = 0 on every bond.
- **Tilt (ε).** A passed as a copy of A0 with A[18] = π and A[16] = A0[16] + ε. J, τ and w as in the A0 setting.
- **Imbalance alone (ε).** A passed as a copy of A0 with A[16] = A0[16] + ε, and A[18] at A0.
- **Weaker-J tilt (δ).** A as in Tilt with ε = 0, and the row's J on bond 16 multiplied by (1 − δ).
- **Pure tip (ε).** A passed as a copy of A0 with A[18] = π, A[16] = A0[16] + ε/2 and A[20] = A0[20] − ε/2. In pi_tau's clean answer, the tilt slipped bonds 16 and 20 with the same sign, H(8,0) −1 and H(10,0) −1, so the mirror carries bond 16's angle to bond 20's with the same sign. Equal offsets on the two bonds keep the mirror, and opposite offsets break it. A one-bond offset mixes the two.
- Letter 0 prints A0 on bonds 16, 18 and 20. If any is not 0, the file stops.

## The sequence (one run)
1. **Tilt.** Relax the settled P3 start under the tilt's A (and J, for the weaker-J tilt).
2. **Return.** Relax from the tilt's end under the A0 setting with the row's own J. Every imbalance is removed here.

Both relaxations are SHAPE_LIB's relax: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000. χ, dset and crossings use A0 in both phases. Every χ change must equal the sum of its labelled windings; a run whose χ-sum fails is marked unusable and reported.

**Recorded after each phase:** E (under that phase's A and J), the set (in A0), the index, zero modes and λ1, the angles of bonds 16, 18 and 20 in A0 in degrees, and the labels.

## Classes of the return's landing
In this order; the first that applies is the class:
1. **Unclassified:** either relaxation hits its cap, or the return ends at index ≥ 1 or with a second zero mode, or the run is marked unusable.
2. **Left:** set [8, 9, 140, 141].
3. **Right:** set [9, 10, 141, 142].
4. **Empty:** set [].
5. **Kept:** P3's set.
6. **Other:** anything else, reported with its set and E.

## Rows
- **Clean:** J = 1 and τ = 0.94 on every bond.
- **Draws:** 50 draws at v2's spreads, fresh to this letter (rooted at this seal, so none of them is a pi_tau draw).

## The grid and the bisection (each row)
- **Grid.** ε at the 41 values −0.4 + 0.02 k radians, k = 0 to 40, which includes ε = 0. One run at each.
- **Boundaries.** Wherever two neighbouring points give different classes, that interval holds a switching point. An interval with an Unclassified end is not bisected: its two ends and their classes are reported, and it is flagged unresolved.
- **Bisection.** Each such interval is halved by running at its midpoint. If the midpoint's class matches one end, the half whose ends differ is kept. If it matches neither end, both halves are kept and each is bisected in turn. This is expected, for example when Empty lies between Left and Right, and is not a flag. Each interval is halved until it is narrower than 1e-6 rad. A switching point is reported as its final interval's midpoint, with the classes on each side.
- **Unresolved.** If a midpoint is Unclassified, that interval is not bisected further. Its two ends and their classes are reported, and the interval is flagged unresolved. An unresolved interval's switching point is left out of the spread. The rest of the row is kept.
- **The ordered list.** A row's points are all its grid points and all its midpoints, sorted by ε, each with its class. Monotonic and the window are judged on this list.
- **Monotonic** means each class in the ordered list, leaving out Unclassified, appears as one unbroken run, and Empty, if both Left and Right also appear, lies between them. Any part of that order counts: one class only, two classes, or all three. A row that isn't monotonic is reported in full and flagged.
- **Lower and upper.** The letter does not assume which pair sits at negative ε. A row's lower boundary is its switching point at the smallest ε, and its upper boundary its switching point at the largest. The classes on each side are reported with each.
- **The empty window.** If Empty lies between two switching points, its width is the distance between them. If Empty runs to ε = −0.4 or +0.4, the window is reported as open to the edge, with the switching point that bounds it. If Empty does not appear, its width is 0.
- **No switch.** A row whose ordered list has a single class is counted and reported as no switch, with that class.

## Controls
- **Imbalance alone.** For each row, ε = −0.4 and ε = +0.4 with no middle tilt, then return. Each must land as Kept with no labels in the return. A row where either does not is flagged, and every switching point of that row is reported but left out of the spread.
- **Removal.** Built into every run: the class is read only after the return, with every imbalance off. For each grid run, whether the tilt's end set equals the return's set is also reported.
- **Weaker J (clean row only).** The weaker-J tilt at δ = −0.2 + 0.02 k, k = 0 to 20, with bisection as above. Reported as a reading next to the ε scan.
- **Pure tip (clean row only).** The pure-tip setting on the same ε grid as the main scan, with bisection as above. Reported as a reading next to the ε scan. It is not scored and does not enter the spread.

## The draws
As in v2's D arm, with this letter's seeds:
- Draw k, for k = 0 to 49, takes numpy.random.default_rng(seed("balance:" + str(k))). It draws ξ = standard_normal(288) and then η = standard_normal(288), in that order, indexed by bond.
- J_b = 1 + 0.05 ξ_b, clipped to [0.5, 1.5]; τ_b = 0.94 + 0.03 η_b, clipped to [0.80, 0.99]. The clip count is printed.
- A draw whose P3 start fails to rest as P3, at index 0 with one zero mode and no labels, is reported and left out of the counts only.

## Seeds
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- The only labels are "balance:0" to "balance:49". No other seed is used: no registry seed, no earlier letter's hash, and no desk-check string.

## Score (named before the run)
This is a measurement, not a pass or fail.
- **The built-in offset.** Take every resolved switching point of the counted, monotonic draws, whether it is a row's lower boundary, its upper boundary or one between them, grouped by the pair of classes on its two sides. For each group report the mean, standard deviation, minimum, maximum and count. The standard deviation is the element's built-in offset spread.
- **Counts.** The number of counted draws, monotonic draws, draws with no switch (by class), draws with an unresolved interval, and draws with a window open to the edge.
- **The empty window.** The clean row's window width (or open to the edge), and for the draws, the number with width 0, the number open to the edge, and the mean, minimum and maximum of the rest.
- **Steering.** Whether one ε exists at which every counted draw lands Left, and one at which every counted draw lands Right. If so, report the smallest |ε| for each.
- **Mirror.** Whether the pair at the lowest ε of the ordered list is the same in every counted draw that shows a pair there.
- **The file is INCONCLUSIVE** if the clean row is Unclassified at ε = 0, fails its imbalance-alone control, or is non-monotonic. An unresolved interval alone does not make it INCONCLUSIVE. Otherwise it is READ.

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
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **Hashes.** All of these are checked before anything runs. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **A0.** A0[16], A0[18] and A0[20] are printed and must be 0.
- **Clean start.** P3 relaxed under the clean A0 setting must give E −1132.725561290245 within 1e-9, set [8, 9, 10, 140, 141, 142], index 0, one zero mode, no labels.
- **pi_tau reproduced.** On the clean row, the run at ε = 0 must reproduce pi_tau's answer: the tilt's E −1138.096970928477 within 1e-9, labels H(8,0) −1, H(9,0) +1, H(10,0) −1, and the return Empty at E −1138.056800749073 within 1e-9.
- **The mirror's sign (a reading, not a stop).** At the end of that ε = 0 tilt, print the angles of bonds 16 and 20 in A0. Equal angles support the pure tip's opposite offsets. If they are equal and opposite instead, that is reported, and the pure tip is still run as written.
- **The tilt-phase index.** At A0, the eigenvalue code matches index_zero on the clean P3 start within 1e-9.
- **The draws.** Print the first three ξ and η of draw 0 and the clip count.
- **Seeds.** Print seed("balance:0") and seed("balance:49").
- **The script's SHA-256** is printed.
- **The file stops** if any check above misses.

## Letter 1: the run
In this order, flushing the log after each row:
1. The clean row: imbalance-alone control, ε grid, bisections, weaker-J scan, pure-tip scan.
2. Each of the 50 draws: imbalance-alone control, ε grid, bisections.

## Letter 2: code checks
- **Replay.** Rerun the clean row's run at the grid value nearest its first switching point, on each side. Every phase's E, set and labels must match the run's exactly. Print the landing's buffer hash from both runs. If the clean row has no switch, the replay is run at ε = 0 and at ε = 0.02 instead.
- **Draw replay.** Rebuild draws 0 and 49 from fresh generators. Their J and τ must equal the run's exactly.

## Letter 3: score and priors
- The score above, and READ or INCONCLUSIVE.

**Priors (no weight; each scored hit or miss).**

Tom's, set before the seal. Each statement below is marked true or false by Tom. A statement marked true is a hit if it holds; a statement marked false is a hit if it does not.
- A. The clean row's empty window closes (below 1e-4 rad).
- B. The clean row shows all three classes, Left, Empty and Right, within ±0.4.
- C. The same sign of ε favours the same side in every counted draw (the Mirror score).
- D. Full steering exists both ways within ±0.4.
- E. At least 40 of the 50 draws are monotonic.
- F. The imbalance-alone control passes in all 50 draws.
- G. Fewer than 10 draws have a window of width 0.

Tom's marks: A true, B true, C true, D false, E true, F false, G true.

Fable's, a separate block under Fable's name, set before the seal and scored the same way: A false; B, C, D, E, F and G true. Fable gives A at about 3 to 1 against, because 17 random draws erased in pi_tau, and random draws would almost never land on a balance point with no width.

**Readings, not scored:**
- every row's grid classes, switching points with the classes on each side, window width, and flags;
- for every switching point, the angles of bonds 16, 18 and 20 at the tilt's end on each side;
- for each draw, J and τ on bonds 16, 18 and 20, beside its switching points;
- the weaker-J scan's and the pure tip's classes, switching points and windows.

## Fable's named test (before the run)
Fable's mirror reading predicts that **the empty window closes on the clean grid.** For this letter, "closes" means the clean row's empty-window width is below 1e-4 rad: Empty appears only at the balance point, as a special case. If the clean row's window is 1e-4 rad or wider, or open to the edge, the mirror reading is wrong as stated, and that is reported as such. If either edge of the clean row's window is unresolved, the test reads UNRESOLVED.

## What each answer means (named before the run)
- **A narrow spread and full steering.** An ε that lands every draw on one pair, and an opposite ε that lands every draw on the other, with switching points tightly grouped. The middle tilt behaves like a balanced decision element on this array, and the spread is the number an input must beat.
- **A wide spread or no full steering.** Disorder decides as much as the imbalance does at these sizes. The fork is not a gate here as it stands.
- **A wide empty window in the draws.** Empty is a real basin, not only the balance point.
- **The ladder.** What any answer means for logic is a reading for Tom after the run. The next steps Fable named (a stored pair beside the fork as the input, its shift compared with this spread, and then a clocked ramp) are not run here.

## Not this file
- **No dynamics.** No noise, pumps, time, inertia or read current. Fable's dynamics check, that opposite signs mirror and a switched landing never switches back under noise, is a later letter.
- **Nothing else varied.** No tilt other than π on bond 18. No imbalance on any bond but 16, apart from the pure tip's −ε/2 on bond 20 on the clean row. No other drawing, size, chirality or start. No parking. Nothing is retuned after the hash.
- **No nudge.** A relaxation ending at index ≥ 1 is Unclassified.
- **No conversions.** No rate, error rate, lifetime or temperature scale, no barrier named, no climb computed.
- **Untouched.** Records and CANDIDATE.npy are not loaded. No line 8. 308a1c02 stays unstepped.

Nothing is written until the hash is printed.
