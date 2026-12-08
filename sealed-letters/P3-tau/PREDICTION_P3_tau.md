# PREDICTION — does P3 rest on transmission-type junctions with no parking term? (T = 0)

Ready for sealing. Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.

**Where this comes from.**
- **The question.** The positioning doc's horizon map (Nov 7) has the memory cell and the rung ladder meeting at one box: a keep-out rule for weak junctions, and a yes to this question.
  - Every rung above Hold runs through P3, the parked 3×2 rest in PARKED_3x2_t060.npy.
  - P3 rests only with the card's parking term. On cosine junctions it descends to the ground when the parking falls below H ≈ 0.0916.
  - The memory cell's array has transmission-type junctions (τ = 0.94) and no parking term. If P3 rests there, the ladder can be tried on the memory cell's hardware.
- **Item 6** of the doc's Next experiments asked for P3 under a transmission-type bond energy.
- **Why it might.** A transmission-type junction's energy rises toward π faster than a cosine's, which is what the parking term adds. That match held for X0: four τ = 0.9 junctions with no parking held X0 under noise (the τ cell), and so did a uniform τ = 0.94 array (v2).
- **Desk check for this letter** (P3_TAU_DESK_CHECK.out). It gives the card's anchors, the clean τ = 0.94 anchors for the ground and X0, and the method check below. P3 was never relaxed under any transmission-type setting at that desk, so the answer is not known there.

T = 0. No noise and no time.

## Standing block
- This letter is written, saved and hashed before the script's first relaxation. The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No setting, draw or step is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- Results are the classes, sets, energies and eigenvalues of static rests. No rate, lifetime or temperature scale is named, and no barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Code
**From the library.** The script imports one project file, SHAPE_LIB.py (1d412410…de75), checked by hash before anything runs and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From it the script uses:
- Setting(name, J=…, w=…, tau=…), with per-bond arrays, and setting('card') and setting('tau', 0.94, 'all');
- energy, grad, hess, index_zero, dset, relax and crossings.

The library's search is not used: it validates a saddle only when one side lands on X0, so it cannot measure P3's climb unchanged. P3's stiffness is read from λ1 instead.

Each bond's energy is J_b·U(θ_b; τ_b) + H·w_b·f16(θ_b), with H = 0.5 (the library's H_PARK) and f16(θ) = ((1 − cos θ)/2)^16. A bond with no τ is a cosine junction.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in the script header:** the continuation loop, the classes, and the draws.

## Question
On the 12 × 12 drawing, on chiral A, with J = 1 and τ = 0.94 on every bond and no parking term, does P3 rest?

## How: the parking continuation
- **Steps.** w = 1, 0.5, 0.3, 0.2, 0.15, 0.1, 0.07, 0.05, 0.03, 0.02, 0.01, 0. The same w is on every bond. The setting at a step is Setting(name, J = J_b, w = np.full(288, w), tau = τ_b).
- **Starts.** Step 1 relaxes the shipped P3 array, as loaded, under w = 1. Each later step relaxes the rest the step before it ended on.
- **Relaxation.** SHAPE_LIB's relax at A0: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000. Its crossings are the step's labels.
- **Recorded at each step:** E, the set (dset), the index and zero modes (index_zero), λ1 (the lowest eigenvalue above the zero mode), and the labels.
- **P3 survives a step** if the rest has P3's set [8, 9, 10, 140, 141, 142], index 0 and one zero mode, and the step put no label on any bond.
- **The end.** The continuation ends at w = 0, or at the first step P3 does not survive. That step's landing is classed.
- **Why a continuation.** It follows P3 as the parking is taken away, the way the card's threshold was found. A single relaxation from the card's phases could leave P3's basin even where a P3 rest exists. That single relaxation is run too, as a reading.

## Classes of a landing
1. **X0:** set [9, 10, 141, 142], index 0, one zero mode. P3 shed its left column.
2. **S(X0):** set [8, 9, 140, 141], index 0, one zero mode. P3 shed its right column.
3. **Ground:** set [], index 0, one zero mode.
4. **Other:** any other set, index 0, one zero mode, reported with its set and E.
5. **Unclassified:** the relaxation hits its cap, ends at index ≥ 1 or with a second zero mode, or keeps P3's set but with labels.

## The settings
- **The answer:** the clean array, J = 1 and τ = 0.94 on every bond.
- **Readings:**
  - the clean array at τ = 0.80, 0.85, 0.90, 0.97 and 0.99;
  - v2's spreads at τ = 0.94, 50 draws.
- **The method check (letter 0):** cosine junctions with J = 1, the card's own bond shape.

## The draws
As in v2's D arm, with this letter's seeds:
- Draw k, for k = 0 to 49, takes numpy.random.default_rng(seed("disorder:" + str(k))). It draws ξ = standard_normal(288) and then η = standard_normal(288), in that order, indexed by bond.
- J_b = 1 + 0.05 ξ_b, clipped to [0.5, 1.5]; τ_b = 0.94 + 0.03 η_b, clipped to [0.80, 0.99].
- The number of clipped values is printed.

## Seeds
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- The only labels are "disorder:0" to "disorder:49". No other seed is used: no registry seed, no earlier letter's hash, and no desk-check string.

## Score (named before the run)
- **YES:** on the clean τ = 0.94 array, P3 survives every step to w = 0, and it survives to w = 0 in all 50 draws.
- **PARTIAL:** on the clean array P3 survives to w = 0, but in at least one draw it does not. Each such draw is listed with the step it failed at and its landing class.
- **NO:** on the clean array P3 does not survive to w = 0. The step and the landing class are reported. If it fails at w = 1, the report says that P3 does not rest on these junctions even with the card's parking.
- **INCONCLUSIVE:** the clean continuation ends Unclassified.
- **What the map's meeting box takes.** YES lands there. PARTIAL lands with a condition: the failing draws. NO and INCONCLUSIVE do not.

## Letter 0: inputs and checks
Expected hashes:
```
drawing_card_v2.py                  9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SHAPE_LIB.py                        1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                  235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
PREDICTION_restore_noise.md         52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755
PREDICTION_uniform_array_v2.md      78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9
P3_TAU_DESK_CHECK.out               dccb498c1ac5abf6dfdcee0593154922fda5cb0abc7129ac05c974d2f1400c9f
GROUND_chiralA_H05.npy              file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                    buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)                 file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                                    buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **Hashes.** All of these are checked before anything runs. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **The card's rests.** Relax each array as loaded at setting('card'). Each must match within 1e-9, at index 0 with one zero mode and no labels:

  | Start | E | Set |
  |---|---|---|
  | ground | −203.646752981719 | [] |
  | X0 | −200.455783854094 | [9, 10, 141, 142] |
  | P3 | −199.673205267194 | [8, 9, 10, 140, 141, 142] |

  These are the settled values in PREDICTION_restore_noise.md. P3's λ1 (0.183994 at the desk) is a reading.
- **The clean τ = 0.94 rests with no parking.** Relax the ground and X0 as loaded at setting('tau', 0.94, 'all'). Each must match within 1e-9, at index 0 with one zero mode and no labels:
  - ground −1138.056800749073, set [];
  - X0 −1133.989965055457, set [9, 10, 141, 142].

  These are v2's clean-arm values. P3 is not relaxed here.
- **The method check.** Run the continuation on cosine junctions (J = 1, no τ). It must:
  - keep P3 through w = 0.2, at these energies within 1e-9: w = 1, −199.673205267194; w = 0.5, −199.702310040492; w = 0.3, −199.725191961122; w = 0.2, −199.746208262958;
  - lose P3 at w = 0.15, landing on the Ground at −203.646752981725, with labels H(8,0) k=−1, H(9,0) k=+1 and H(10,0) k=−1.

  This is the doc's threshold, H ≈ 0.0916, which lies between w = 0.2 (H = 0.1) and w = 0.15 (H = 0.075). The λ1 values are readings.
- **The draws.** Print the first three ξ and η of draw 0 and the clip count.
- **Seeds.** Print seed("disorder:0") and seed("disorder:49").
- **The script's SHA-256** is printed.
- **The file stops** if any check above misses.

## Letter 1: the run
In this order, flushing the log after each continuation:
1. The continuation on the clean τ = 0.94 array: the answer.
2. As a reading, the single relaxation from the shipped P3 array, as loaded, straight to w = 0 on the clean τ = 0.94 array, classed.
3. The continuation on the clean array at τ = 0.80, 0.85, 0.90, 0.97 and 0.99.
4. The continuation in each of the 50 draws.

## Letter 2: code checks
- **Replay.** Rerun the clean τ = 0.94 continuation from the shipped P3. Every step's E, set and labels must match the run's exactly, bit for bit. Print the buffer hash of the last rest from both runs.
- **Draw replay.** Rebuild draws 0 and 49 from fresh generators seeded as above. Their J and τ must equal the run's exactly.

## Letter 3: score and priors
- The score above, then the verdict: YES, PARTIAL, NO or INCONCLUSIVE.

**Priors (no weight; each scored hit or miss):**
- **P3 starts on these junctions.** On the clean τ = 0.94 array, P3 survives the first step (w = 1).
- **The answer is yes on the clean array.** On the clean τ = 0.94 array, P3 survives to w = 0.
- **Higher τ never hurts.** In the clean τ scan (0.80, 0.85, 0.90, 0.94, 0.97 and 0.99), wherever P3 survives to w = 0 at one τ, it survives to w = 0 at every higher τ.
- **One relaxation agrees.** On the clean τ = 0.94 array, the single relaxation from the shipped P3 lands in the class the continuation ends in (P3 if it survives).
- **Spreads rarely matter.** P3 survives to w = 0 in at least 45 of the 50 draws.

**Readings, not scored:**
- **For every continuation:** each step's E, set, index, zero modes, λ1 and labels.
- **For every setting and draw:** the last w at which P3 survived, and where P3 is lost, the landing class, its E and its labels.
- **For each draw where P3 is lost:** J and τ on H(8,0), H(9,0) and H(10,0), the three wire bonds the cosine landing labelled.
- **The single relaxation's landing,** with its labels.

## What each answer means (named before the run)
- **YES.** In this classical model, at T = 0 on this drawing, P3 rests on the memory cell's junctions with no parking term, clean and with v2's spreads. The rungs above Hold can be tried on the same array. It says nothing yet about holding P3 under noise, which would be its own letter.
- **PARTIAL.** P3 rests on the clean array but not on every disordered draw. The failing draws say which junctions matter, and the meeting box takes the yes only with that condition.
- **NO.** On these junctions, the ladder still needs the parking term, the card's least standard piece, or another junction shape.
- **INCONCLUSIVE.** Reported as it stands, with the step and the reason.
- **Either way,** every continuation, landing and prior is reported.

## Not this file
- **No dynamics.** No noise, no pumps, no time, no inertia and no read.
- **Nothing else varied.** No other drawing, chirality, site or placement of P3. No parking on some bonds only, and no w other than the steps above. No other junction shape. Nothing is retuned after the hash.
- **No conversions.** No rate, lifetime or temperature scale, and no barrier named. No climb is computed.
- **Untouched.** Records and CANDIDATE.npy are not loaded. No line 8. 308a1c02 stays unstepped.

Nothing is written until the hash is printed.
