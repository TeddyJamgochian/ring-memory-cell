# PREDICTION — the π read on the τ array: what a π tilt on one wire bond does to P3, X0 and the ground (T = 0)

Draft 3 for check. Not sealed. Drafted by Pip on Nov 7 from the Nov 2 π-tilt letters (pi-tilt read, e49a3ace…20a3; middle-18, cf4a3b06…c3e9) and the P3_tau letter (5b206343…d354). Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.

**Where this comes from.**
- **The card.** On the card's cosine junctions with parking, a π tilt on P3's middle bond, H(9,0), erased P3 to the ground (middle-18 letter, outcome 79ea37c4…56f6). A π tilt on a core bond erased X0, and on a missing-edge bond it changed nothing (π-tilt read, outcome c64eec83…4b5f).
- **The τ array.** P3 rests on the clean τ = 0.94 array with no parking term, and in all 50 draws at v2's spreads (P3_tau, outcome 5da4e01c…0f18). Its rest there is stiffer than on the card: λ1 0.240 against 0.184.
- **The question it opens.** The ladder past P3 forks on what a π tilt on P3's middle bond does. The card's answer was an erase. The τ array is a different junction shape with no parking, so the card's answer is not assumed here.

T = 0. No noise and no time.

## Standing block
- This letter is written, saved and hashed before the script's first relaxation. The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No start, bond, draw or relaxation is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- Results are the classes, sets, energies and eigenvalues of static rests, and the labels of each relaxation. No rate, lifetime or temperature scale is named, and no barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Code
**From the library.** The script imports one project file, SHAPE_LIB.py (1d412410…de75), checked by hash before anything runs and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From it the script uses Setting (per-bond J, w, τ and β), setting('tau', 0.94, 'all'), energy, grad, hess, index_zero, dset, relax and crossings. Setting carries no offsets; relax, energy, grad and hess take A as their own argument, so the tilt is a copy of A0 with one bond set to π, passed in. The library is not edited.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in the script header:** the tilted setting, the classes, and the draws (v2's draw rule, with this letter's seeds).

## Question
On the 12 × 12 drawing, on chiral A, with τ-type junctions and no parking term, what does a π tilt on one of P3's three wire bonds do to P3, to X0 and to the ground, once the tilt is removed?

## The three bonds
- **Bond 16, H(8,0):** P3's left column edge.
- **Bond 18, H(9,0):** P3's middle bond. This is the answer.
- **Bond 20, H(10,0):** P3's right column edge, and a pump bond of the memory cell.

These are the three bonds the P3_tau method check labelled when P3 was lost on cosine junctions.

## Settings
- **A0 setting.** Every bond at A0. J and τ as the row's own (clean or draw). w = 0 on every bond.
- **π on bond b.** The A0 setting with A passed as a copy of A0 whose entry b is π. J, τ and w as in the A0 setting.
- **Letter 0 prints A0 on bonds 16, 18 and 20.** If any of them is not 0, the file stops, because then A[b] = π is not the C-invariant tilt the earlier letters tested.

## The sequence
Each start, on each bond b, runs once:
1. **Tilt.** Relax from the settled start under π on bond b.
2. **Return.** Relax from the tilt's end under the A0 setting.

Both relaxations are SHAPE_LIB's relax: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000.

**Bookkeeping in A0.** χ, dset and crossings are computed with A0 in both phases, never with the tilted A. Each relaxation's crossings are its labels. Every χ change must equal the sum of its labelled windings; a relaxation whose χ-sum fails is marked unusable and reported, not dropped.

**Recorded after each phase:** E (under that phase's A), the set (in A0), the index and zero modes, λ1, bond b's angle in A0 in degrees, and the labels.

**Index in the tilt phase.** index_zero builds its Hessian at A0, so it is used only for the return. For the tilt's end, the script takes the eigenvalues of hess at the tilted A: the index is the count below −1e-9, zero modes the count within 1e-9, and λ1 the smallest above 1e-9. This is new code and is listed in the header. On the clean P3 start with A0 passed in, it must give the same index, zero modes and λ1 as index_zero, within 1e-9; Letter 0 checks this.

**On-cut flag.** If bond b ends the tilt within 1e-4 degrees of ±180° in A0, the side the return falls to is not the state's choice. That run is flagged on-cut, reported in full, and classed On-cut.

## Starts
On each row's own junctions, relax each shipped array as loaded under the A0 setting:
- **ground**, from GROUND_chiralA_H05.npy;
- **X0**, from PARKED_2x2.npy;
- **P3**, from PARKED_3x2_t060.npy.

Each must rest with its own set, at index 0 with one zero mode and no labels. On the clean array they must match within 1e-9:
- ground −1138.056800749073, set [];
- X0 −1133.989965055457, set [9, 10, 141, 142];
- P3 −1132.725561290245, set [8, 9, 10, 140, 141, 142].

These are the sealed clean values from v2 and P3_tau.

## Classes of the return's landing
In this order; the first that applies is the class:
1. **Unclassified:** either relaxation hits its cap, or the return ends at index ≥ 1 or with a second zero mode, or the run is marked unusable.
2. **On-cut:** the flag above fired.
3. **No change:** the landing's set equals the start's set.
4. **Erases to ground:** the start is X0 or P3 and the landing's set is [].
5. **Sheds:** the start is P3 and the landing's set is a nonempty strict subset of P3's: X0 [9, 10, 141, 142], S(X0) [8, 9, 140, 141], or any other, reported with its set.
6. **Erases partly:** the start is X0 and the landing's set is a nonempty strict subset of X0's.
7. **Writes:** the start is the ground and the landing's set is nonempty.
8. **Other:** anything else, reported with its set and E.

## Rows
- **The answer:** the clean array, J = 1 and τ = 0.94 on every bond.
- **Readings:** v2's spreads at τ = 0.94, 50 draws.

Every row runs all three starts on all three bonds: 9 runs per row, 459 runs in all.

## The draws
As in v2's D arm, with this letter's seeds:
- Draw k, for k = 0 to 49, takes numpy.random.default_rng(seed("disorder:" + str(k))). It draws ξ = standard_normal(288) and then η = standard_normal(288), in that order, indexed by bond.
- J_b = 1 + 0.05 ξ_b, clipped to [0.5, 1.5]; τ_b = 0.94 + 0.03 η_b, clipped to [0.80, 0.99].
- The number of clipped values is printed.
- A draw whose starts fail to rest as named is reported and left out of the draw counts only.

## Seeds
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- The only labels are "disorder:0" to "disorder:49". No other seed is used: no registry seed, no earlier letter's hash, and no desk-check string.

## Score (named before the run)
This is a read, not a pass or fail. The result is a class per run.
- **The answer** is the class of P3 under π on bond 18, on the clean array.
- **The table** is the class of every start on every bond, on the clean array: 9 cells.
- **The draws** give, for each of the 9 cells, the count of draws in each class.
- **The file is INCONCLUSIVE** if the answer's run is Unclassified or On-cut. Otherwise it is READ, and the answer is its class.

## Letter 0: inputs and checks
Expected hashes:
```
drawing_card_v2.py                  9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SHAPE_LIB.py                        1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                  235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
CRITERIA_plain_ffxy.md              8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828
PREDICTION_uniform_array_v2.md      78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9
PREDICTION_P3_tau.md                5b206343263db1347e3ad46ee04504119ae1447ed3df563bca897be30869d354
OUTCOME_P3_tau.md                   5da4e01cd81f9d8c101f01a8079bbd23960212932220a126325aa1669e5a0f18
GROUND_chiralA_H05.npy              file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                    buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)                 file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                                    buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **Hashes.** All of these are checked before anything runs. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **A0 on the three bonds.** Print A0[16], A0[18] and A0[20]. Each must be 0.
- **Bond names.** Print the head and tail sites of bonds 16, 18 and 20, and confirm they are H(8,0), H(9,0) and H(10,0).
- **Clean starts.** The three clean rests above must match within 1e-9, at index 0 with one zero mode and no labels.
- **A no-tilt control.** On the clean array, each start relaxed under the A0 setting once more must stay put: the same set, E within 1e-9, no labels.
- **The tilt-phase index.** The check named under the sequence: at A0, the new eigenvalue code matches index_zero on the clean P3 start.
- **The bookkeeping.** On the clean P3 start, print χ's set computed with A0 and with π on bond 18, both with nothing moved. Confirm the script's dset and crossings receive A0.
- **The draws.** Print the first three ξ and η of draw 0 and the clip count.
- **Seeds.** Print seed("disorder:0") and seed("disorder:49").
- **The script's SHA-256** is printed.
- **The file stops** if any check above misses.

## Letter 1: the run
In this order, flushing the log after each row:
1. The clean array: three starts on three bonds.
2. Each of the 50 draws: three starts on three bonds.

## Letter 2: code checks
- **Replay.** Rerun the clean answer run, P3 under π on bond 18 and its return. Every phase's E, set and labels must match the run's exactly, bit for bit. Print the buffer hash of the landing from both runs.
- **Draw replay.** Rebuild draws 0 and 49 from fresh generators seeded as above. Their J and τ must equal the run's exactly.

## Letter 3: score and priors
- The score above: the answer, the clean table, the draw counts, and READ or INCONCLUSIVE.

**Priors (no weight; each scored hit or miss).** Set by Tom before the seal.

1. **Ground stays.** On the clean array, the ground on bonds 16, 18 and 20 is No change. A miss lists each of those bonds whose class is otherwise.
2. **X0's edge.** On the clean array, X0 on bond 16 is No change, and X0 on bond 20 is Erases to ground. A miss lists the cell, its class and its set. Bond 18 is not in this prior.
3. **P3's side bonds.** On the clean array, P3 on bond 16 is Sheds with set [9, 10, 141, 142], and P3 on bond 20 is Sheds with set [8, 9, 140, 141]. A miss lists the cell, its class and its set. Bond 18 is not in this prior.
4. **The middle set.** On the clean array, P3 on bond 18 lands on a set different from P3 on bond 16 and different from P3 on bond 20. A miss lists the three sets.
5. **Draws stay with the clean class.** For each of the 9 cells, at least one draw is counted and at most 5 counted draws have a class different from that cell's clean class. A miss lists each such cell, the clean class, the number counted, and the number that differ.
6. **Off the cut.** None of the 9 clean runs is On-cut. A miss lists the cells that are.

**Readings, not scored:**
- for every run, both phases' E, set, index, zero modes, λ1, bond b's angle and labels;
- for every draw whose class differs from the clean array's in the same cell, the draw, the cell, the class, and J and τ on bonds 16, 18 and 20;
- where the tilt phase ends on a set different from the start's, that set, as a reading of what the tilt alone does.

## What each answer means (named before the run)
- **P3 erases to ground under bond 18.** On the τ array as on the card, the middle π tilt is an eraser for P3.
- **P3 sheds a column.** The tilt removes part of P3 and leaves a bit. Which bit, and whether it depends on the bond, is in the table.
- **P3 shows no change.** P3 survives the middle π tilt on these junctions, unlike the card.
- **Anything else** is reported as it stands.
- **The ladder.** What a given answer means for the majority-gate or eraser fork in the positioning doc is a reading for Tom after the run, not a finding named here.
- **Either way,** every run, class and prior is reported.

## Not this file
- **No dynamics.** No noise, no pumps, no time, no inertia and no read current.
- **Nothing else varied.** No other bond, tilt value, drawing, chirality or start. No sign-flipped (C-image) starts. No S(X0) start. No parking term on any bond. Nothing is retuned after the hash.
- **No nudge.** A relaxation that ends at index ≥ 1 is Unclassified, not nudged.
- **No conversions.** No rate, lifetime or temperature scale, and no barrier named. No climb is computed.
- **Untouched.** Records and CANDIDATE.npy are not loaded. No line 8. 308a1c02 stays unstepped.

Nothing is written until the hash is printed.
