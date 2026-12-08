# PREDICTION — π read at P3's middle bond

Draft 1 for check. Not sealed. Not hashed. Drafted Nov 2 from the positioning pass (experiment 2) and the π-tilt read (OUTCOME_pi_tilt_read.md, c64eec83…4b5f).

T = 0. No clock. No cycle. Hash before the first step(). Every outcome category below is named before the script prints.

## Standing block
- This letter is written, saved and hashed before the script's first step(). The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No start is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- No rate, lifetime, Arrhenius factor, temperature or survival probability is named or computed.
- No barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- The card stays on np.sum.
- Records are not loaded.
- 308a1c02 stays unstepped.
- The clock and line 8 stay unstarted.

## Copy, don't import
- The script is the π-tilt script (5eba512b…5d03), copied whole. Its copied blocks keep their source file, line range and SHA-256 notes. The script imports no code from other project files.
- Three changes are allowed, and each is marked in the script:
  1. **The arms.** P3 and C(P3) under bond 18, and the letter-0 control, P3 under bond 16. No other arm runs.
  2. **One added reading.** For a state and a kept map, take the largest gauge-invariant bond-angle gap between the state's image and the state itself. This is SAME.py's best_gap without the minimum over maps, and it is copied from there with that one change. It is used twice: to compute P3's stabiliser in letter 0, and to give the symmetry residual at the end of each phase.
  3. **The categories below.** They replace the π-tilt letter's list for these arms.
- Nothing else changes: the relax, crossing detection and labelling, the χ-sum check, the nudge, the tolerances, the step (0.025), the cap (4,000,000) and the phase order (open → closed → parked). As in the π-tilt script, every χ, set and crossing computation uses A0.
- The script's own SHA-256 is printed in letter 0. Standard libraries (numpy, hashlib) are imported normally, with versions printed. SciPy is not imported.

## Question

Does a π tilt on P3's middle bond (18) erase the middle column, or does the column come back because both of its neighbours are bit columns?

Every π landing so far fits two readings:
- **Eraser.** The tilted bond ends on its unwound side whatever surrounds it, and the rest then relaxes.
- **Majority.** The tilted column ends as the majority of the six cells around it: two on each side along the wire, one above and one below.

In all eight π-read arms, at most two of the tilted column's six neighbours were bit cells, so the two readings agree there. P3's middle column has four. It is the one start on the desk where the readings disagree.

## Algebra (before the run)
- P3's stabiliser has four maps: (e, 0, 0, +1), (mx, 7, 0, −1), (my, 0, 0, +1) and (r180, 7, 0, −1) (OUTCOME_direction_read.md). Each one carries bond 18 to itself with o·eps = +1, so it keeps all three bond-18 settings. Checked against SAME.py's maps on Nov 2.
- So every state along the run keeps those four maps at T = 0, until a nudge fires. The nudge is equivariant. If it fires, its two signs are images of each other or each is symmetric, and the landings must form a set closed under the four maps.
- These named landings keep all four maps:
  - P3: [8, 9, 10, 140, 141, 142]
  - the ground: []
  - the split pair: [8, 10, 140, 142], with 16 and 20 wound and 18 unwound
  - the middle only: [9, 141]
- X0 ([9, 10, 141, 142]) and S(X0) ([8, 9, 140, 141]) are swapped by (mx, 7, 0, −1) and (r180, 7, 0, −1). So neither can be a lone landing, and after a nudge they could only come as a pair.
- Bond 18's A0 angle in P3 is +54.262812°, so the tilt pushes it toward the cut from the positive side. By S, the ground under bond 18 would settle at −141.847810°, the S image of the ground's +141.847810° under bond 20. For this bond, then, the unwound side of the cut is negative and the wound side positive. The read is whether bond 18 crosses.
- Energies of the loaded arrays under the bond-18 settings:

  | Setting | P3 | Ground |
  | --- | --- | --- |
  | parked | −199.673205267194 | −203.646752981719 |
  | open | −198.505068924089 | −202.232539419346 |
  | closed | −198.493077466958 | −202.192851249390 |

  The ground's open energy under bond 18 equals the π-tilt letter's bond-16 open energy, as (e, 1, 0, −1) requires.
- C keeps the bond-18 settings (π ≡ −π mod 2π), so C(P3)'s run must be the C image of P3's (letter 2).

## Scope
- T = 0, parked base setting (A = A0 on every bond, w = 1 on all 288 bonds, H = 0.5), as in the π-tilt letter.
- One bond, 18. Settings: A[18] = A0[18] + π with the gate open (w[18] = 0), then closed (w[18] = 1), then parked. All other bonds stay at A0 with w = 1.
- P3 is scored. C(P3) is a code check. P3 under bond 16 is letter 0's control.
- No other start under bond 18 adds anything:
  - X0 under 18 is the mirror image of X0 under 20, by X0's own mirror (mx, 8, 0, +1).
  - S(X0) under 18 is the mirror image of S(X0) under 16.
  - The ground under 18 is an image under (e, 1, 0, −1) of the ground under 16.

  All three ran in the π-tilt read.

## Starts
- P3 is loaded from the shipped array and settled with the copied relax, exactly as in the π-tilt letter. Expected: 80 steps, E −199.673205267194, set [8, 9, 10, 140, 141, 142].
- C(P3) is built by applying C with SAME.py to settled P3. Expected: 0 steps, the same E, χ the negative of P3's.
- Each start is read before the π phase: E, χ set (A0), index, zero modes, and max |g| on every site.

## Outcome categories (named before the run)
Applied in this order to the final parked rest, in A0:
1. **Unclassified.** Cap or nudge stop.
2. **On-cut.** Bond 18 ended the open or the closed phase within 1e-4 deg of ±180°. Not scored.
3. **Symmetry broken.** No nudge fired, and the final rest differs from its image under one of P3's four maps by more than 1e-4 deg in some bond angle. It is reported with the first phase whose residual exceeded 1e-6 deg, and it is not scored. It is not a code failure, because rounding can grow near a symmetric unstable state. If a nudge fired, the landings are reported as a set and checked for closure under the four maps instead.
4. **Keeps.** The final set is P3's, E is within 1e-9 of P3's, and every bond angle is within 1e-4 deg of P3's.
5. **Erases to ground.** The final set is [].
6. **Split pair.** The final set is [8, 10, 140, 142].
7. **Middle only.** The final set is [9, 141].
8. **Other rest.** Any other set, or a different rest with one of the sets above.

For each start the report gives:
- the category, the final E and the χ set (A0);
- the steps in each phase;
- every crossing, with its bond, label and target state;
- the lowest nonzero eigenvalue at the final rest;
- the open landing's set (whether bond 18 crossed), with bond 18's A0 angle there and its side of the cut;
- the A0 angles of the four bonds of each of bond 18's two faces (cells 9 and 141) at the end of each phase;
- the symmetry residual under each of P3's four maps at the end of each phase;
- the on-cut flags (open and closed).

## What each answer means (named before the run)
- **Keeps.** The π tilt acts as a majority gate on the middle column. A sign-free keeper built from π resets stays open (positioning pass, reframing 2).
- **Erases to ground.** The π tilt erases whatever surrounds it, and the lone columns it leaves do not hold. The keeper route needs a different knob.
- **Split pair or middle only.** A lone column parks on this drawing. The noise letter's classes then need a single-column rest class.
- **Other rest.** It is reported as found, and no reading is claimed.

## Letter 0: inputs and control
Expected hashes:
```
drawing_card_v2.py           9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SAME.py                      93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b
run_parkedB2.py              84308424d596abcfa2632900a01c548d9f8210d52d8d9d405a3a96fba297e39e
restore-cycle script         c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
OUTCOME_restore_cycle.md     387e9569e5b16a8434dcb94ea257d917c8a1d0a6bd323537c231ff4b8cb17919
WIRE_SYM.out                 591231dac80bb75f16f03b50e39fd2c47781a981ff5c215e44e9165e1967c314
PREDICTION_pi_tilt_read.md   e49a3ace33ffe2df5fc5c45000be75e2778cb429ae3b0eda6dd00d44419d20a3
π-tilt script                5eba512b3e869cc30d5b41a03301bb98c7b61442b49d9f1cef522d8817fc5d03
OUTCOME_pi_tilt_read.md      c64eec83cfcf68b6d0dc147042be819a5a7a5a8a93dc44f139bd14227f194b5f
GROUND_chiralA_H05.npy       file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                             buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)          file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                             buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
PARKED_3x2_t060.npy (P3)     file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                             buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- The hashes are checked against this list before anything runs.
- The card's self-test passes. SAME.py keeps 2304 maps and rejects 0.
- Settled P3 and C(P3) match the Starts section to 1e-9.
- P3's stabiliser, computed with the copied gap, is exactly the four maps in the Algebra section. Each carries bond 18 to itself with o·eps = +1.
- The loaded arrays' energies under the three bond-18 settings match the Algebra section to 1e-9.
- **Control.** P3 under bond 16, run with this script, must reproduce the π-tilt outcome's row:
  - category Erases;
  - open phase: 3408 steps, crossing bond 16 label −1 to target X0, bond 16 at +170.042663°;
  - closed phase: 0 steps;
  - parked phase: 20278 steps, E −200.455783854094, set [9, 10, 141, 142], bond 16 at +78.681835°.

  Any difference stops the file.
- Print the cells touched by D.wind(16,1), D.wind(18,1) and D.wind(20,1). Expected: [8, 140], [9, 141] and [10, 142].
- Letter 0 prints the bonds and the cells that S and (e, 1, 0, −1) carry bonds 16, 18 and 20 onto, with sign, and stops if S does not carry 20 to 18 or (e, 1, 0, −1) does not carry 16 to 18.
- Check that the A passed to chi, dset and crossing detection equals A0 exactly, and log the count of calls and of bad calls.
- The script's hash is printed.

## Letter 1: the read
- P3 and C(P3) are each relaxed through open → closed → parked under bond 18, then classified.
- Every χ change is a sum of the detected single-bond windings, computed with A0.

## Letter 2: code checks
- **C pair.** C(P3)'s results must match P3's with χ flipped: the rests (E within 1e-9, angles within 1e-4 deg under C), the crossings (bond, and label flipped), the category, and identical step counts. Any mismatch is a code failure.
- **Symmetry of the inputs.** The bond-18 settings, and settled P3 itself, must be invariant under P3's four maps (E within 1e-9, angles within 1e-4 deg). Any failure here is a code failure. A landing that breaks symmetry is category 3, not a code failure.

## Letter 3: predictions
Priors (no weight). Each is scored hit or miss, and a miss is reported as a miss. On-cut, unclassified and symmetry-broken outcomes are excluded from scoring.
- **Open phase.** Bond 18 does not cross: the open landing's set is still P3's.
- **Final.** Keeps (P3).

Reason for both: in the π read, the tilted bond's open landing sat nearer the cut as bit cells were added around its column. With none (the ground) it stopped 38.152190° short of the cut. With two, it stopped 9.957337° short (X0's missing edge, and P3's edge after crossing) or 4.488289° short (X0's core after crossing). The priors bet that four bit cells keep bond 18 on its wound side.

If the priors miss, the file still decides the readings. Keeps supports the majority reading. Erases to ground, or the split pair, supports the eraser reading.

The file can fail on the physics.

## Not this file
- No rate, lifetime, Arrhenius factor, temperature or survival probability. No barrier is named.
- No other bond and no other start. Nothing is retuned: not the step, the cap, the nudge, the tolerances or the phase order.
- The split pair and the middle-only state are not built as starts. If either lands, it is a record of this run, not a load for any later file.
- CANDIDATE.npy and the records are not loaded.
- No clock. Line 8 is not started. 308a1c02 stays unstepped.

Nothing is written until the hash is printed.
