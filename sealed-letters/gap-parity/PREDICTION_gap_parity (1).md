# PREDICTION — gap parity at the gate-0 corner

Draft 1 for check. Not sealed. Not hashed. Drafted Nov 3 from two exploration logs, SESSION_w0_corner.md (82f4e5b0…0440) and SESSION_parity_unequal.md (fa88913f…acf7). Nothing in either log is cited as a finding. Their numbers are used here only as letter-0 anchors.

T = 0. No clock. No noise. No seeds. Hash before the first step(). Every category below is named before the script prints.

## Standing block
- This letter is written, saved and hashed before the script's first step(). The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No row is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- No rate, lifetime, Arrhenius factor, temperature or survival probability is named or computed.
- No barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- The card stays on np.sum.
- Records are not loaded.
- 308a1c02 stays unstepped.
- The clock and line 8 stay unstarted.

## Copy, don't import
- The script imports no code from other project files.
- Three blocks are copied word for word from run_pi_tilt_read.py (5eba512b…5d03). Each keeps its source line range and SHA-256 in a comment:

  | Block | Lines | SHA-256 |
  | --- | --- | --- |
  | relax | 234–279 | 0ef8d1d53704a6cba9a08c428346a51947e23936ec3af96db4587b8ef10a9cfb |
  | label_step | 282–299 | 5021130938bfedd1b1fc39962c8c40148af56be38d697d5cf5b6bafd910cf66a |
  | classify | 302–322 | a0164f79fd50119c04a778dfdb2597300a712aae22b2fc2421fd928a1ccd398c |

  These carry the same declared change as in the shape-steer runs: χ and raw are computed at A0, and the gradient at A and w.
  Each block's SHA-256 is taken over its line range joined with LF, plus a final LF, so that it can be reproduced. Line 322 is blank.
- New code is declared, and listed in full in the script header:
  - the gate-0 build-half settings and the Part B erase-half setting, both taken from SPEC_open_gate_v2.md (c6384f26…49d2);
  - the pair and P3 + P3 constructions, using v1's recipe: move P3 with S^k (SAME.act), add the two deviations from the ground, wrapped, align the global phase at a far site, and relax parked;
  - the per-map mirror gap, as in the middle-18 letter.
- The script's own SHA-256 is printed in letter 0. Standard libraries (numpy, hashlib) are imported normally, with versions printed. SciPy is not imported.

## Question

At the gate-0 corner, which walls on the wire can move?

The two exploration sessions showed a pattern between a = 0.20 and 0.60:
- no wall that faced a gap of even width moved;
- the wall of a three-column part that faced a gap of odd width eroded at 0.20 and grew at 0.60.

The rules below stop at 0.60 because at 0.80 walls facing even gaps did move. X0 grew into its gap of 10 and stopped with 2 left, and both of the g = 3 pair's gaps ended at 2.

No scored start has been run at these tilts. The g = 1 pair has run only at a = 0.05 (SESSION_open_gate_2.md, 2a7dfe28…ec8f).

## Definitions
- **The wire** is the twelve columns of rows 11 and 0. A column is flipped when its two cells differ from chiral A.
- **A run** is a maximal block of consecutive flipped columns, counted around the 12-column ring. **A gap** is a maximal block of unflipped columns. Width is the number of columns.
- **A wall moves** when a column beside it winds or unwinds. Take a left wall between columns c−1 and c, with the run starting at c. Growth winds H(c−1, 0), and erosion unwinds H(c, 0). A right wall is the mirror case.
- **The drive** is the gate-0 build half from SPEC_open_gate_v2.md, with b_x = −(−1)^x on the twelve wire bonds H(x, 0):

  | Sub-phase | Wire bonds | Other bonds |
  | --- | --- | --- |
  | open | A = A0 + a·b_x, w = 0 | A0, w = 1 |
  | close | A = A0 + a·b_x, w = 1 | A0, w = 1 |
  | park | A0, w = 1 | A0, w = 1 |

  Each sub-phase relaxes to rest with the copied relax: step 0.025, every site free, stop at |g| < 1e-9, cap 4,000,000. A cap hit, or a relax that ends at index ≥ 1 or with a second zero mode, marks the row unclassified. No nudge.
- **Tilts:** a ∈ {0.20, 0.30, 0.45, 0.60}.

## The rules under test
- **Rule E (even gaps hold).** At every tilt above, a wall that faces a gap of even width does not move.
- **Rule O (odd gaps move three-column edges).** At a = 0.20 and a = 0.60, the wall of a three-column part that faces a gap of odd width moves. At 0.20 it erodes or its gap closes. At 0.60 it grows.
- The two rules are scored separately.

## Starts
No scored start has been run at these tilts. The 5-run, a reading only, has: in Part B its gate-0 build halves at a = 0.60 (w_e = 0.6 and 0.75) left it unchanged for 10 periods.

| Arm | Set | Gaps | How it is built |
| --- | --- | --- | --- |
| 4-run | [1, 2, 3, 4, 133, 134, 135, 136] | 8 | From the g = 3 pair, with one period at a = 0.55 (build gate 0, erase gate 0.5), as in SESSION_parity_unequal.md |
| P3 + P3 | [1, 2, 3, 8, 9, 10, 133, 134, 135, 140, 141, 142] | 2 and 4 | P3 plus S^7(P3), by v1's recipe |
| g = 1 pair | [0, 1, 2, 9, 10, 132, 133, 134, 141, 142] | 1 and 6 | X0 plus S^8(P3), by v1's recipe |
| Q of the g = 1 pair | Q image of the pair | 1 and 6 | SAME.act with Q = (mx, 7, 0, −1). Code check only |
| 5-run | [7, 8, 9, 10, 11, 139, 140, 141, 142, 143] | 7 | P3 under the drive at a = 0.60, which is letter-0 anchor (i). Reading only |

## Scored rows (named before the run)
**Rule E: 12 rows**
- **4-run, at each tilt:** unchanged. Both of its walls face the gap of 8.
- **P3 + P3, at each tilt:** unchanged. Every wall faces a gap of 2 or 4.
- **g = 1 pair, at each tilt:** no label on H(2,0), H(3,0), H(8,0) or H(9,0). These are the bonds at the two walls facing the gap of 6. Labels at the one-column gap are allowed.

**Rule O: 2 rows**
- **g = 1 pair, a = 0.20:** a label on H(0,0) or H(11,0). The P3 part's wall at the one-column gap erodes, or the gap closes.
- **g = 1 pair, a = 0.60:** H(11,0) k=−1 is logged, and the landing is the six-column run [0, 1, 2, 9, 10, 11, 132, 133, 134, 141, 142, 143]. The gap closes, and the merged run's walls then face the gap of 6 and hold.

**Readings these rows can rule out**

| Reading | 4-run | P3 + P3 | g = 1 pair |
| --- | --- | --- | --- |
| Gap parity (E and O) | holds | holds | only the walls at the one-column gap move |
| Width parity: odd-width runs move like P3, even-width runs hold | holds | both P3s move | the P3 part moves at both walls |
| Gap size: walls facing the larger gap move; a lone run moves like P3 | moves like P3 | walls facing the gap of 4 move | walls facing the gap of 6 move |

If gap parity is right, each rival reading misses at least one row.

## Outcome categories, per row
1. **Unclassified:** a cap hit or a saddle.
2. **Unchanged:** the set is the start set, E is within 1e-9 of the start, and every bond angle is within 1e-4° of the start.
3. **Changed:** report every label with its bond, sign and sub-phase, plus the landing set and E.

## Letter 0: inputs, anchors and constructions
Expected hashes:
```
drawing_card_v2.py           9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SAME.py                      93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b
run_pi_tilt_read.py          5eba512b3e869cc30d5b41a03301bb98c7b61442b49d9f1cef522d8817fc5d03
SPEC_open_gate_v2.md         c6384f26b3debf648213b48dc81d2da3a48f7cb3f55c5936c740c5e12cee49d2
SESSION_w0_corner.md         82f4e5b0d889a0f053c0551d74cf9d3e64407ac70cdd2d1cbb20e341e8b90440
SESSION_parity_unequal.md    fa88913f0d024c5f36d3be83abaab4c88cf08863bc402cf002bc38c59408acf7
GROUND_chiralA_H05.npy       file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                             buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)          file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                             buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
PARKED_3x2_t060.npy (P3)     file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                             buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- The hashes are checked against this list before anything runs.
- The card's self-test passes. SAME.py keeps 2304 maps and rejects 0.
- At each tilt, the open, close and park settings are kept by exactly 48 maps, with point parts e, mx, my and r180.
- **Anchors.** Each must reproduce its exploration numbers. Any difference stops the file.
  - (i) P3 at a = 0.60: labels H(7,0) k=−1 and H(11,0) k=−1. The landing is the five-column run, at park E −198.342657798532.
  - (ii) The g = 2 pair at a = 0.60: label H(4,0) k=+1, at park E −195.997086431786.
  - (iii) The g = 3 pair at a = 0.20: label H(2,0) k=−1, at park E −197.289888617669.
- **Constructions.** Each start must be an index-0 rest with one zero mode and its set intact. Print its E to 12 decimals and its own mirrors, computed with the per-map gap.
  - (iv) **4-run.** Start from the g = 3 pair (E −196.469385646103) and run one period at a = 0.55.
    - Build half: label H(1,0) k=−1, park E −195.997086431786.
    - Erase half: labels H(9,0) k=+1 and H(10,0) k=−1, landing [1, 2, 3, 4, 133, 134, 135, 136], park E −199.080477165937.
  - (v) **P3 + P3.** E is not known in advance and is printed.
  - (vi) **g = 1 pair.** E −196.385057326035. Its Q image is built from it with SAME.act.
  - (vii) **5-run.** This is anchor (i)'s landing.
- If a construction fails, its arm is not run, and its rows are reported as unscored. If more than one arm is lost, the file stops.
- Print the cells touched by D.wind(b, 1) for b = 2x, x = 0 to 11.
- Check that every A passed to chi, dset and crossing detection equals A0. Log the count of calls and of bad calls.
- The script's hash is printed.

## Letter 1: the read
- Twenty build halves: the 4-run, P3 + P3, the g = 1 pair, its Q image and the 5-run, each at a = 0.20, 0.30, 0.45 and 0.60.
- Each row is classified as above.

## Letter 2: code checks
- The χ-sum is true at every sub-phase end. A step with more than one winding is flagged and decomposed.
- The Q image matches the g = 1 pair under Q at every sub-phase end: E within 1e-9, angles within 1e-4°.
- The 4-run, P3 + P3 and the 5-run keep their own mirrors at every sub-phase end.
- Any failure here is a code failure.

## Letter 3: scoring
- **Rule E holds on this file if all 12 of its rows hit.**
- **Rule O holds on this file if both of its rows hit.**
- Every miss is reported with its row, its labels and its landing. Unclassified and unscored rows are reported and excluded.

The file can fail on the physics.

## What each answer means (named before the run)
- **E holds.** Gap parity, not run width or gap size, decides which walls can move at a ≤ 0.60. The parity lock is then a property of this card under this drive. An object that takes one step under this drive faces flipped gap parities, so the same drive can't move it again.
- **E misses on P3 + P3 or the g = 1 pair.** Width parity or gap size is back in play. The missed row says which.
- **E misses only on the 4-run.** Four-column runs move, so the rule needs a size term.
- **O misses.** Walls facing odd gaps are allowed to move but are not made to. The lock is unchanged, but the step that starts an object moving is less reliable than assumed.

## Not this file
- No rate, lifetime, Arrhenius factor, temperature or survival probability. No barrier is named.
- No other tilt, gate or start. Nothing is retuned: not the step, the cap, the tolerances or the schedule.
- The 4-run and 5-run built here are records of this run. They are not loads for any later file.
- CANDIDATE.npy and the records are not loaded.
- No clock and no noise. Line 8 is not started. 308a1c02 stays unstepped.

Nothing is written until the hash is printed.
