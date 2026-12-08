# PREDICTION — restore cycle

The next file is the restore cycle. T = 0. No clock. Hash before the first step(). Every outcome below is named before the script prints.

## Standing block
- This letter is written, saved and hashed before the script's first step(). The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported, pass or fail. No run, start or cycle is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.

## Copy, don't import
- The script imports no code from other project files. Every function it uses from the card, SAME.py or run_parkedB2.py is copied into the script, word for word, before hashing.
- Each copied block names its source file, its line range, and that source file's SHA-256 as listed in letter 0.
- Any change to a copied block is written out in this letter (as with the relax: the site-0 freeze, single allowed wind, refusal of χ changes and step-halving are deleted). No other change is allowed.
- The script's own SHA-256 is printed in letter 0 next to the inputs. A copied block that doesn't match its named source, apart from the changes listed here, voids the file.
- Standard libraries (numpy, hashlib) are imported normally, with their versions printed in letter 0. SciPy is not imported; the card blocks it.

## Scope

- A pass shows that one fixed cycle, with no reads, returns either edge-column loss of P3 (X0 or S(X0)) to P3 and leaves the ground and P3 unchanged, on chiral A, at T = 0.
- The bit is presence or absence: ground versus P3, with errors only toward zero.
- A pass says nothing about the middle column or noise. On the other chirality the fixed tilt is predicted to erase rather than restore, so this cycle cannot serve a memory that holds bits on both grounds.
- If the whole core is lost, nothing restores it. That is the expected limit of two copies.
- The file passes only if letters 0 to 3 all pass. The other chirality is a reading.

## The cycle

parked → open 16 → close 16 → parked → open 20 → close 20 → parked

| Phase    | A                                          | w                                 |
| -------- | ------------------------------------------ | --------------------------------- |
| parked   | A = A0 on every bond, so A[16] = A[20] = 0 | w = 1 on all 288 bonds (H = 0.5)  |
| open 16  | A[16] = −0.60, every other bond A0         | w[16] = 0, every other bond w = 1 |
| close 16 | A[16] = −0.60, every other bond A0         | w = 1 on all 288 bonds            |
| open 20  | A[20] = −0.60, every other bond A0         | w[20] = 0, every other bond w = 1 |
| close 20 | A[20] = −0.60, every other bond A0         | w = 1 on all 288 bonds            |

- A0 is exactly 0 on bonds 16 and 20, which are both horizontal, so A[b] = −0.60 there is the same as A[b] −= 0.60.
- Bond 16's settings are pulse 1's (OUTCOME_park_P3.md). Bond 20's are their mirror image under Q: the forward sign in NOTE_wire.md.
- The cycle never sets A[20] = +0.60. That is the erase sign used by pulse 2 and the joint hop. With it, the cycle would run the hop and take P3 to S(X0).
- The two open phases are never on together. That would be close to the simultaneous route, which failed (hop_simultaneous).
- Every phase uses this file's relax. Pulse 1's route is not used; its de-tilt descent froze site 0.

## The relax

- Fixed-step descent with step 0.025, every site free.
- Stop when |g| < 1e-9 on every site. Cap: 4,000,000 steps.
- Every χ change is logged. None is refused.
- Source: run_parkedB2.py lines 155–171, with the site-0 freeze, single allowed wind, refusal of χ changes and step-halving deleted, so that every site is free and the stop is checked on every site.
- The relax is the same in every phase and for every start. Nothing in it is retuned.

## Rests and the nudge

- A rest has |g| < 1e-9 on every site, index 0, and exactly one zero mode, the global phase. Each phase's rest is reported with its E, its χ set, and its lowest eigenvalue other than that zero mode.
- Two rests are the same when χ agrees on every cell and E agrees to 1e-9.
- The nudge is B2's stage D. It fires when the relax converges to a point with index ≥ 1 or with a second zero mode. Stage D diagonalizes the Hessian with site 0 left out. Take the eigenvector of the lowest eigenvalue from that reduced Hessian, scale it to unit length. Move the point by +0.05 and by −0.05 along it, and relax each with the same relax.
- If both signs land on the same rest, the cycle continues from it. If they land on different rests, that start stops and both are reported: the cycle is not single-valued there.
- If a relax hits its cap, the point is reported as found, with no nudge. A point that never converged cannot be classified.

## Crossings

- A crossing on bond b is found when the wrapped angle change between consecutive steps is at least 2π minus the maximum raw step size used in the relax.
- It is labelled wind(b,k), with the k for which D.wind(b,k) equals that step's χ change. The card fixes the sign convention; no label is translated by hand.
- Every χ change must be a sum of single-bond windings D.wind(b,k) over that step's crossings.
- Crossings are counted gross, not net. For every start, cycle and phase, the report gives the number of crossings on every bond, with labels. A winding that crosses and crosses back counts as two.

## Letter 0: inputs

- Hashes printed before anything runs: the card, SAME.py, the arrays (file and buffer), run_parkedB2.py, OUTCOME_park_P3.md, NOTE_wire.md, OUTCOME_erase16.md and WIRE_SYM.out.
- The card's self-test passes.
- SAME.py keeps 2304 maps and rejects 0.
- The ground, X0 and P3 are loaded from the arrays. S(X0) is built by applying S = (e, 11 0, −1) to the loaded X0; SX0.npy is a record, not a start. C(ground), C(X0) and C(P3) are built by applying C = (e, 0 0, −1) to the loaded arrays.
- Each start is read at the parked setting, off site 0: E, index, zero modes, χ set, and max |g| off site 0 and on every site. The first parked relax settles them. P3 was built with site 0 frozen, so its largest gradient entry is 1.3e-8 at site 0; off site 0 the maximum is 1.0e-10.
- Named readings:
  - every start: index 0, one zero mode, max |g| off site 0 below 1e-9;
  - S(X0): E −200.455783854094 to 1e-9, set [8, 9, 140, 141];
  - X0: the same E as S(X0), to 1e-9;
  - P3: E −199.673205267194 to 1e-9;
  - each C start: the same E as its original to 1e-9, and χ(C·p) = −χ(p).

## Letter 1: the restore, chiral A

Each start runs three cycles. "ground" and "P3" below mean the settled starts: each start's array after its first parked relax.

| Start  | After the bond-16 half | End of cycle 1 | Crossings in cycle 1         |
| ------ | ---------------------- | -------------- | ---------------------------- |
| ground | ground                 | ground         | none                         |
| X0     | P3                     | P3             | one: wind(16,+1), in open 16 |
| S(X0)  | S(X0)                  | P3             | one: wind(20,+1), in open 20 |
| P3     | P3                     | P3             | none                         |

- Cycles 2 and 3 make no crossing from any of the four starts.

## Letter 2: the path

- P3 makes no crossing in any phase of any cycle.
- Each restore makes exactly one crossing, gross, across all bonds and phases of its cycle.
- The core bonds never cross: 18 and 20 for X0; 16 and 18 for S(X0).
- Every relax converges, and the nudge rule never stops a start.
- Every χ change is a sum of single-bond windings.

## Letter 3: the code check

- Run S(X0) through the cycle with its halves swapped, three cycles: parked → open 20 → close 20 → parked → open 16 → close 16 → parked.
- Q (WIRE_SYM.out) maps X0 to S(X0) and the bond-16 half to the bond-20 half. So every rest of this run must be the same as Q applied to the matching rest of X0's run in letter 1. Every crossing must be the Q image of the matching crossing: on the bond Q maps it to, in the matching phase, with the χ change Q gives.
- This checks the code, not the restore. A wrong sign on either bond breaks the match. If letter 3 fails, letters 1 and 2 are not scored until the cause is found.

## What a failure would mean

- If the ground winds, the cycle writes rather than restores. If exactly one written winding is still there, at a rest, at the final parked phase, that also answers NOTE_winding.md's open question: a one-column bit parks.
- If P3 crosses, the cycle overshoots or rewrites instead of keeping.
- If X0 or S(X0) doesn't reach P3, the cycle doesn't restore that slip.

## Reading: the other chirality

Not a pass condition. The C starts run the same cycle, three cycles each. Report the state after each half, every crossing with per-bond gross counts, and every rest's index.

Named for the bond-16 half of cycle 1, where C turns the fixed cycle on a C start into A[16] = +0.60 on the original:
- C(P3): one crossing, wind(16,+1), ending on C(X0). The desk has run the C image of this case: in OUTCOME_erase16.md, P3 under A[16] = +0.60 with the gate open lands on X0 by wind(16,−1). That run took the erase's timed route, and this cycle relaxes to rest in each phase, so this is a prediction, not a result.
- C(X0) and C(ground) stay where they are, with no crossing.
- The label wind(16,+1) is the same as chiral A's restore of X0. The target, C(X0), is what tells them apart.

Readings only: the C starts' final states. The bond-20 half does to a C bit what pulse 2's erase setting would do to X0, which nobody has run. A C start could end on a one-column bit, and whether a one-column bit parks is unmeasured.

Standing fact (T = 0 ordering): the parking term is never negative and is 6.4e-12 at the loaded ground, so no setting of it puts a defect below the ground.

Nothing is written until the hash is printed.
