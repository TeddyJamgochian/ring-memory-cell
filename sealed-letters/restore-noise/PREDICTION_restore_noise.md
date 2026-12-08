# PREDICTION — the restore cycle under noise

Ready for sealing. Grok hashes this file before the script's first step(), and that hash is both the seal and the root of every seed. Drafted Nov 3 from Pip's draft 1 (Nov 2), with the corrections agreed since.

T = 0.05. This letter starts the clock.

## Standing block
- This letter is written, saved and hashed before the script's first step(). The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No trial, arm or cycle is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- **This letter starts the clock.** That is the only standing-block item it changes. Line 8 stays unstarted. 308a1c02 stays unstepped.
- Results are counts of trials in each class, per arm and per cycle. No rate, lifetime, Arrhenius factor, survival curve or temperature scale is fitted or named, from any count. T is an input, not a licence to read an exponent.
- No barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- The card stays on np.sum. Records are not loaded.

## Copy, don't import
- The script imports no code from other project files. numpy and hashlib are imported normally, with versions printed. SciPy is not imported.
- Three blocks are copied word for word from run_pi_tilt_read.py (5eba512b…5d03). Each keeps its line range and SHA-256 in a comment. Each hash is taken over the block's line range joined with LF, plus a final LF.

  | Block | Lines | SHA-256 |
  | --- | --- | --- |
  | relax | 234–279 | 0ef8d1d53704a6cba9a08c428346a51947e23936ec3af96db4587b8ef10a9cfb |
  | label_step | 282–299 | 5021130938bfedd1b1fc39962c8c40148af56be38d697d5cf5b6bafd910cf66a |
  | classify | 302–322 | a0164f79fd50119c04a778dfdb2597300a712aae22b2fc2421fd928a1ccd398c |

  They carry the same declared change as in the gap-parity letter: χ and raw are computed at A0, and the gradient at A and w.
- New code is declared and listed in full in the script header:
  - the restore-cycle settings in the table below, which must reproduce the restore outcome at T = 0 (letter 0);
  - a batched gradient over trials, which must match the card's gradient on every row to 1e-9 (letter 0);
  - a batched χ at A0, which must equal the card's χ exactly on every row (letter 0). A row whose χ changes in a step is labelled with the copied label_step, one row at a time;
  - the noisy integrator, written from the Dynamics block of PREDICTION_race_clock_v2.md (d83d44d6…03ac);
  - the shared noise, the end-of-cycle quench, and the classes;
  - the score, with the exact binomial tail computed by math.comb.

## Question

At T = 0.05 on the parked drawing, does running the restore cycle keep a P3 bit more often than leaving it parked, without writing on the ground?

The restore cycle repairs edge slips after they happen; it does not make P3 harder to slip. So this asks whether repair keeps up with slipping. The parked arms also give the first sealed counts of how P3 and the ground hold under noise.

## Scope
- **Chiral A only.** The restore cycle wipes C-image bits by design, so C starts are not run.
- **One temperature, T = 0.05**, the race clock's lowest, stated as a choice. The hop letters' σ = 0.05 is a different object on a different drawing and is not used here.
- **Parked base setting, card v2:** A = A0 on every bond, w = 1 on all 288 bonds, H = 0.5. The race clock's own setting, which left the centre bonds uncharged, is not used. Only its integrator is borrowed.

## The cycle
| Phase | Bond 16 | Bond 20 |
| --- | --- | --- |
| open16 | A = A0 − 0.60, w = 0 | A0, w = 1 |
| close16 | A = A0 − 0.60, w = 1 | A0, w = 1 |
| parked | A0, w = 1 | A0, w = 1 |
| open20 | A0, w = 1 | A = A0 − 0.60, w = 0 |
| close20 | A0, w = 1 | A = A0 − 0.60, w = 1 |
| parked | A0, w = 1 | A0, w = 1 |

All other bonds stay at A0 with w = 1. Each phase lasts 200 time units, so one cycle is 1,200 time units.

## Dynamics
- dφ = −∇E(φ; A, w) dt + √(2T dt) ξ, integrated by Euler–Maruyama, with every site free.
- T = 0.05 and dt = 0.005, a tenfold margin on the race clock's stability bound (dt < 0.05).
- Increments are drawn at dt_f = 0.0025, and consecutive pairs are summed to make each dt increment. Any trial can then be re-integrated at dt_f on the same Brownian path.
- Each fine increment is √(2T·dt_f)·ξ, and each dt step adds the sum of two.
- Each trial runs 5 cycles (6,000 time units). Each arm runs 50 trials.
- χ, sets and crossings use A0 at every step. Every χ change during the run is labelled with the copied label_step. A step with more than one winding is flagged MULTI and decomposed.

## Arms, on shared noise
- **R:** start P3, run the cycle.
- **P:** start P3, parked for the same total time.
- **G:** start on the ground, run the cycle.
- **G0:** start on the ground, parked throughout.

Each arm starts from its settled start in letter 0. Trial k in every arm sees the same Brownian path.

## Seeds
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- Trial k, for k = 0 to 49, takes its own generator, numpy.random.default_rng(seed("trial:" + str(k))). Fine step j uses standard normals 144j to 144j + 143 of that generator's stream, one per site, and all four arms use those draws.
- Letter 0's test batch is drawn from numpy.random.default_rng(seed("check:grad")).
- No other seed is used. No registry seed is used, and 20261255–20261259 stay spent.

## Reading at each cycle end
- **Quench.** Relax a copy with the copied relax at the parked setting: step 0.025, every site free, stop at |g| < 1e-9, cap 4,000,000. The noisy run continues from the unquenched state. The quench's own χ changes are labelled and logged separately from the run's.
- **Classes.** Each quenched copy is classed by its set, in A0. Unclassified is checked first, and a quench that is Unclassified gets no other class.
  1. **Kept:** [8, 9, 10, 140, 141, 142], with E within 1e-9 of −199.673205267194.
  2. **Slipped:** X0, [9, 10, 141, 142], or S(X0), [8, 9, 140, 141].
  3. **Ground:** [].
  4. **Grown:** the set is made only of flipped wire columns, and they form one run around the 12-column ring, at least four wide, that contains columns 8, 9 and 10. Column x is flipped when both of its cells, x and 132 + x, are in the set. Runs of four, five and six columns have parked in earlier runs, so this class can occur.
  5. **Other:** anything else, reported with its set and E.
  6. **Unclassified:** the quench hits its cap, or ends at index ≥ 1 or with a second zero mode.
- A lone column is not a class of its own. In the middle-18 run a lone middle column did not hold once parked (outcome 79ea37c4…56f6), so it is expected to quench to the ground.

## Score (named before the run)
All counts are taken at the end of cycle 5.
- **Pairs.** The arms are scored in two pairs, (R, P) and (G, G0). A trial that is Unclassified, or marked unusable, in either arm of a pair is left out of that pair's counts and reported.
- **Keeps.** r counts trials where R is Kept and P is not. p counts trials where P is Kept and R is not. n = r + p. L counts trials where R or P is not Kept, so L is n plus the trials where neither is.
- **Tail.** P(X ≥ r) for X ~ Binomial(n, 1/2), computed exactly. With r = n, it first falls below 0.01 at n = 7.
- **Writes.** W_G counts trials where G is not on the Ground. W_G0 counts the same for G0.
- **PASS:** r > p, the tail is below 0.01, and W_G ≤ W_G0.
- **FAIL:** W_G > W_G0, or n ≥ 10 and p ≥ r.
- **INCONCLUSIVE:** anything else. That covers n < 10 without a pass or a write, and n ≥ 10 with r > p but a tail of 0.01 or more.
- **Successor, named now.**
  - INCONCLUSIVE with L < 10: the successor letter runs this design unchanged at T = 0.10, with seeds from its own hash. Nothing else changes.
  - INCONCLUSIVE with L ≥ 10: no next file.
  - PASS or FAIL: this design has no successor. The aimed write from the ground comes next either way.

## Letter 0: inputs and checks
Expected hashes:
```
drawing_card_v2.py            9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SAME.py                       93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b
run_pi_tilt_read.py           5eba512b3e869cc30d5b41a03301bb98c7b61442b49d9f1cef522d8817fc5d03
restore-cycle script          c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
OUTCOME_restore_cycle.md      387e9569e5b16a8434dcb94ea257d917c8a1d0a6bd323537c231ff4b8cb17919
PREDICTION_race_clock_v2.md   d83d44d6c1e20ed309db47eec821aa2f48f9df1d368f0b41fcedc70795fe03ac
GROUND_chiralA_H05.npy        file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                              buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)           file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                              buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
PARKED_3x2_t060.npy (P3)      file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                              buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- The hashes and the three block hashes are checked before anything runs.
- The card's self-test passes. SAME.py keeps 2304 maps and rejects 0.
- **Settled starts** must match:

  | Start | How | E | Set |
  | --- | --- | --- | --- |
  | ground | settled | −203.646752981719 | [] |
  | P3 | settled | −199.673205267194 | [8, 9, 10, 140, 141, 142] |
  | X0 | settled | −200.455783854094 | [9, 10, 141, 142] |
  | S(X0) | S applied to settled X0, then settled | −200.455783854094 | [8, 9, 140, 141] |

- **Batched gradient and χ.** The test batch is the four settled starts, each with four displaced copies: per-site normal displacements with standard deviation 0.1, from the check:grad generator. On every row, the batched gradient matches D.grad to 1e-9 at each of the five settings (parked, open16, close16, open20, close20), and the batched χ equals D.chi exactly.
- **T = 0 check.** Run the batched integrator and the batched χ with the noise off, on the four settled starts as one batch: dt = 0.005, phases of 200, one cycle, then the quench. The results must be:
  - X0 → Kept, with the one label H(8,0) k=+1 in open16;
  - S(X0) → Kept, with the one label H(10,0) k=+1 in open20;
  - P3 → Kept, with no labels;
  - ground → Ground, with no labels.

  Any other landing stops the file, because the phase lengths would then be wrong. Crossing times are readings only. With the same step, phases of 200 and the noise off, this desk measured X0 crossing 47.035 time units into open16, and S(X0) 47.030 into open20.
- **Seeds.** Print seed("trial:0"), seed("trial:1") and seed("check:grad"), and the first three normals of trial 0's stream.
- Check that every A passed to chi, dset and crossing detection equals A0, and log the count of calls and of bad calls.
- The script's SHA-256 is printed.

## Letter 1: the run
- All four arms, 50 trials each, 5 cycles.
- Every χ change is labelled. At every cycle end, the χ-sum must be true for the run and, separately, for each quench.
- A trial whose χ-sum fails is marked unusable and reported. It is not dropped.

## Letter 2: code checks
- **Shared noise.** Trial k's first fine draw is identical across the four arms. Print it for k = 0 and 1.
- **Replay.** Rerun cycle 1 of arm R from the seeds, with the same batch. Trial 0's end-of-cycle state must match bit for bit; print its buffer hash.
- **dt reading (a reading, not a check).** Re-integrate trials 0–4 of arm R through cycle 1 at dt_f on the same paths. Report the quenched classes side by side with the dt = 0.005 ones. No per-trial tolerance is declared; that is the race clock's lesson.

## Letter 3: score and priors
- The score above.
- **Priors (no weight; each scored hit or miss):**
  - r ≥ p;
  - W_G = W_G0 = 0.
- I don't know how often P3 slips at T = 0.05, and I don't guess a count. The closed-gate exploration's σ = 0.05 came from a different integrator and doesn't set the scale here.

## What each answer means (named before the run)
- **PASS.** At T = 0.05, with these phases, on this drawing and on chiral A, the restore cycle keeps P3 more often than parking does, and it leaves the ground no more often than parking does. Rung 4 holds against real slips, within that scope.
- **FAIL, p ≥ r.** The cycle's repairs buy no more than its own phases cost at this noise. Rung 4 does not survive noise in this form.
- **FAIL, W_G > W_G0.** Under noise the cycle leaves the ground more often than parking does, so it writes. That fails the letter. It would also be the desk's first drive that writes from the ground, so the written sets go to the aimed-write question.
- **INCONCLUSIVE, L < 10.** P3 was lost, in R or P, in fewer than ten trials, so this noise was too weak to test the repair. The successor runs at T = 0.10.
- **INCONCLUSIVE, L ≥ 10.** P3 was lost often enough, but the arms did not separate: the losses were mostly shared, or the split was too even for the tail. The classes say what was lost. No next file.
- **The parked counts are reported either way.** P and G0 are the first sealed counts of hold under noise. They are counts, not lifetimes.

## Not this file
- No rate, lifetime, Arrhenius factor, survival curve or temperature scale, from any count or any time.
- No barrier is named.
- No other temperature, phase length, trial count or cycle count. Nothing is retuned after the hash.
- No C starts, no σ, no line 8. 308a1c02 stays unstepped.
- Records and CANDIDATE.npy are not loaded.
- The aimed write and the alternate-gate walker are not this file.

Nothing is written until the hash is printed.
