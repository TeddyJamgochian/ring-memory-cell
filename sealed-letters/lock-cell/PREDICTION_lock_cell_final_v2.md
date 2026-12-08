# PREDICTION — the locked cell under noise: write, hold and erase through the lock

Ready for sealing. Grok hashes this file before the script's first step(), and that hash is both the seal and the root of every seed. This file replaces two unsealed versions, neither of which is to be sealed: the draft PREDICTION_lock_cell.md (449789cd…e2f7) and PREDICTION_lock_cell_final.md (8c6d928d…f67a). The only change from the second is in letter 2: the replay's batch shape is stated, and a noise-slot check is added. Drafted Nov 4 from the centre-lock exploration, SESSION_centre_lock.md (e7527804…f7a2), run against SPEC_centre_lock.md (7190aee4…012c), with the correction from the other window's check. Nothing in that log is cited as a finding. Its numbers are used here only as letter-0 anchors and as priors.

That session named no next file. Its spec asked for losses to fall as the lock weight rose, which a floor of zero cannot show. That was a wording mistake in the spec, not a result. This letter is a decision taken after the session, not a successor the session named.

T = 0.05. The clock is running.

## Standing block
- This letter is written, saved and hashed before the script's first step(). The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No trial, arm or quench is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- This letter changes no standing-block item. Line 8 stays unstarted. 308a1c02 stays unstepped.
- Results are counts of trials in each class, per arm and per quench. No rate, lifetime, Arrhenius factor, survival curve or temperature scale is fitted or named, from any count or time.
- No barrier is named. The lock is described by the bonds it covers and its weight, not by a height.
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

  They carry the same declared change as in the earlier letters: χ and raw are computed at A0, and the gradient at A and w.
- New code is declared and listed in full in the script header:
  - the lock, w = w_L on bonds 18, 20, 21 and 285, set per row;
  - the write and erase pumps and the continuous pump, as in the sealed write-hold letter;
  - the schedule below;
  - a batched gradient that takes a setting per row, which must match the card's gradient on every row to 1e-9 (letter 0);
  - a batched χ at A0, which must equal the card's χ exactly on every row (letter 0). A row whose χ changes in a step is labelled with the copied label_step, one row at a time;
  - the noisy integrator, written from the Dynamics block of PREDICTION_restore_noise.md (52da5555…a755);
  - the shared noise, the quenches, the classes and the score, with the exact binomial tail computed by math.comb;
  - the A0 counter, scoped as in letter 0.

## Question

At T = 0.05 on the parked drawing, a cell is locked at w = 2 on the four bonds at site (10,0). Does it do all three of these, through the lock?
- Write X0 from the ground.
- Keep the bit through a 12,000-unit hold in every trial, while the same cell unlocked loses it.
- Erase it.

What the exploration read, used here only for the priors:
- Unlocked X0 lost 20 of 30 trials over 12,000 units. Locked X0 lost none at w = 1.5, 2 or 4. Under shared noise, every trial the unlocked bit lost, all three locked bits kept.
- With the lock at w = 4, the write landed X0 in 30 of 30 trials and every one held for 12,000 units. The erase landed the ground in 30 of 30.
- The locked ground stayed on the ground. The unlocked losses went to the ground, 11 through the wire pair and 9 through the vertical pair.
- At w = 1.5, one noise event crossed bond 20 eight times and netted zero. At w = 2 and 4, nothing touched a locked bond.

## Scope
- **Chiral A only, at site (10,0) only.**
- **T = 0.05**, as in the earlier letters. The hop letters' σ = 0.05 is a different object and is not used.
- **The lock:**
  - w = 2 on bonds 18 = H(9,0), 20 = H(10,0), 21 = V(10,0) and 285 = V(10,11);
  - w = 1 on every other bond, H = 0.5, and A = A0 except where a pump runs.
  - **Why 2:** in the exploration, 1.5 showed one event and 2 showed none. 2 also keeps a 5.6× Euler margin at the locked site, against 2.9× at 4. The bound λ_max ≤ 8(1 + 4w) gives dt < 0.0278 at w = 2.
  - **New at w = 2:** the exploration's pumps through the lock ran at w = 4. The write and erase at w = 2 have run at T = 0 but never under noise. Letter 0's T = 0 check covers the mechanics.
- **One ramp, T_ramp = 120,** as in the write-hold letter.
- **Parked base setting, card v2.** No w below 1, so no gate opens.

## The schedule
- The write pump, the erase pump and the continuous pump are as in the sealed write-hold letter (c4651460…861e): the same step rule, with A0 after the ramp.
- Every arm runs on the same clock:

  | Phase | Time | L | U |
  | --- | --- | --- | --- |
  | write | 0 to 120 | write pump, lock on | write pump, w = 1 |
  | hold | 120 to 12,120 | parked, lock on | parked, w = 1 |
  | erase | 12,120 to 12,240 | erase pump, lock on | erase pump, w = 1 |

- LG and LX are parked with the lock on for all 12,240 units, with no pumps.
- In an arm that uses the lock, it is on from t = 0 to the end and is never switched during the run.

## Dynamics
- dφ = −∇E(φ; A(t), w) dt + √(2T dt) ξ, integrated by Euler–Maruyama, with every site free.
- T = 0.05 and dt = 0.005.
- Increments are drawn at dt_f = 0.0025, and consecutive pairs are summed to make each dt increment.
- Each fine increment is √(2T·dt_f)·ξ, and each dt step adds the sum of two.
- χ, sets and crossings use A0 at every step. Every χ change is labelled with the copied label_step. A step with more than one winding is flagged MULTI and decomposed.

## Arms, on shared noise
Each arm runs 50 trials. Each arm starts from its settled start in letter 0. Trial k in every arm sees the same Brownian path.
- **L, the locked cell:** start on the ground, with the lock on. Write pump, hold, erase pump.
- **U, the unlocked cell:** the same schedule with w = 1 on the four bonds. It differs from L only in the lock weight.
- **LG:** start on the ground, with the lock on and no pumps.
- **LX:** start on X0, with the lock on and no pumps.

## Seeds
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- Trial k, for k = 0 to 49, takes its own generator, numpy.random.default_rng(seed("trial:" + str(k))). Fine step j uses standard normals 144j to 144j + 143 of that generator's stream, one per site, and all four arms use those draws.
- Letter 0's test batch is drawn from numpy.random.default_rng(seed("check:grad")).
- No other seed is used. No registry seed is used, and 20261255–20261259 stay spent.

## Quenches and classes
- **Quenches:**
  - q0 at t = 120, the write pump's end;
  - q1 to q10 at t = 120 + 1,200·m, for m = 1 to 10. q10 falls at t = 12,120, where the erase pump starts;
  - qE at t = 12,240, the erase pump's end.
- **How each quench runs.** It relaxes a copy with the copied relax at the parked setting: w = 1 everywhere, A0, step 0.025, every site free, stop at |g| < 1e-9, cap 4,000,000. The noisy run continues from the unquenched state, with its own setting. The quench's own χ changes are labelled and logged separately from the run's.
- **Classes.** Each quenched copy is classed by its set, in A0. Unclassified is checked first, and a quench that is Unclassified gets no other class.
  1. **X0:** [9, 10, 141, 142], with E within 1e-9 of −200.455783854094.
  2. **Ground:** [], with E within 1e-9 of −203.646752981719.
  3. **Other:** anything else, reported with its set and E.
  4. **Unclassified:** the quench hits its cap, or ends at index ≥ 1 or with a second zero mode.

## Score (named before the run)
The thresholds come from the question: each stage of a working cell is claimed to work every time. They are not taken from the exploration's counts.
- **Exclusions.**
  - In the write pair and the erase pair, a trial that is Unclassified at the scored quench, or marked unusable, in either arm is left out of that pair's counts and reported. The trials left are that pair's scored trials.
  - In the hold, U's state never removes a trial from L's test. A trial in which U is not X0 at q0 is left out of h only, and reported. U's write is the write-hold letter's question, not this one's.
- **The write, scored on the pair (L, LG) at q0.**
  - w counts trials where L is X0 and LG is not; w′ counts the reverse. n_w = w + w′.
  - **The write is confirmed** if L is X0 at q0 in every scored trial, and w > w′ with a tail P(X ≥ w), X ~ Binomial(n_w, 1/2), below 0.01.
- **The hold, scored as one paired test on (L, U).**
  - **L's part.** L must be X0 at every quench from q1 to q10 in every trial where L is X0 at q0, whether or not that trial is in h's count. A trial leaves L's part only for L's own reasons: L is Unclassified at one of those quenches, or L is marked unusable.
  - **h** counts the trials in L's part in which U was X0 at q0 and is not X0 at q10. A trial in which U is not X0 at q0, is Unclassified at q10, or is marked unusable is left out of h only, and reported.
  - **The hold is confirmed** if L's part holds and h is at least 7.
  - Because L keeps its bit in every trial of its part, no trial counts the other way. The paired tail is 2^−h, and h ≥ 7 puts it at 1/128 or below.
- **The erase, scored on the pair (L, LX) at qE.**
  - e counts trials where L is on the Ground and LX is not; e′ counts the reverse. n_e = e + e′.
  - **The erase is confirmed** if L is on the Ground at qE in every scored trial, and e > e′ with a tail P(X ≥ e), X ~ Binomial(n_e, 1/2), below 0.01.
- **PASS:** the write, the hold and the erase are all confirmed, and no more than 5 trials are left out of the write pair, the erase pair or L's part of the hold.
- **FAIL:**
  - a scored L trial misses a stage, each judged in its own pair:
    - in the write pair, it is not X0 at q0;
    - in L's part of the hold, it is not X0 at some quench from q1 to q10;
    - in the erase pair, it is not on the Ground at qE;
  - or the write or erase pair has n ≥ 10 and its control matches or beats its arm (w′ ≥ w, or e′ ≥ e).
- **INCONCLUSIVE:** anything else, when nothing has failed. That includes h below 7, where the hold test has too little power, and more than 5 trials left out of the write pair, the erase pair or L's part of the hold.
- **Successor, named now.** This design has no successor. After PASS, what comes next is a decision, not a file named here. After FAIL or INCONCLUSIVE, no next file is named.

## Letter 0: inputs and checks
Expected hashes:
```
drawing_card_v2.py            9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SAME.py                       93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b
run_pi_tilt_read.py           5eba512b3e869cc30d5b41a03301bb98c7b61442b49d9f1cef522d8817fc5d03
PREDICTION_restore_noise.md   52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755
PREDICTION_write_hold.md      c4651460969f9e21aee64d35976c9ea9f83ff0e5268ed4774ad0d50af2d9861e
SPEC_centre_lock.md           7190aee48fd11e8a40085d89b9a727c69ba0fa184abb33bea2da76efb945012c
SESSION_centre_lock.md        e75278046efc4948ea8b50447e33afb996d60769679826d6dc68e9058351f7a2
GROUND_chiralA_H05.npy        file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                              buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)           file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                              buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
```
- The hashes and the three block hashes are checked before anything runs.
- The card's self-test passes. SAME.py keeps 2304 maps and rejects 0.
- **Settled starts** must match: the ground at −203.646752981719 with set [], and X0 at −200.455783854094 with set [9, 10, 141, 142].
- **Lock rests at w = 2.**
  - X0 relaxed under the lock is at −200.455757774829 and the ground at −203.646752981719. Both keep their sets, at index 0 with one zero mode.
  - Released to the parked setting, each returns to its parked energy within 1e-9.
- **Batched gradient and χ.**
  - The test batch is the two settled starts, each with four displaced copies: per-site normal displacements with standard deviation 0.1, from the check:grad generator.
  - The settings are the parked setting; the lock at 2; and the write and erase settings at a = π/2, π and 3π/2, both with the lock at 2 and without it.
  - On every row, the batched gradient matches D.grad to 1e-9, and the batched χ equals D.chi exactly.
- **T = 0 check.**
  - Run the four arms with the noise off, as one batch, through the write pump, a hold of 1,200 units and the erase pump. In this check only, the hold is 1,200 units. Quench at the write's end, at the hold's end and at the erase's end.
  - The results must be:
    - **L:** X0 after the write, with the write pair H(9,0) k=−1 and H(10,0) k=+1; X0 after the hold, with no labels; and the Ground after the erase, with the erase pair H(9,0) k=+1 and H(10,0) k=−1;
    - **U:** the same landings and labels;
    - **LG:** the Ground at every quench, and **LX:** X0 at every quench, with no labels.
  - The two labels of a pair may be logged as one MULTI step or as consecutive steps; either matches.
  - Any other landing stops the file.
  - Crossing times are readings only. The exploration's T = 0 crossings, at w = 4 and at w = 1 alike, came about 69.3 units into the write pump and about 51.3 units into the erase pump.
- **Seeds.** Print seed("trial:0"), seed("trial:1") and seed("check:grad"), and the first three normals of trial 0's stream.
- **A0 counter, scoped.**
  - Count every call made for χ, for sets and for crossing detection, and check that each one passes A0. Calls made for the gradient, the energy or the Hessian at a drive setting are not counted.
  - Print the count. The number of bad calls must be 0.
- The script's SHA-256 is printed.

## Letter 1: the run
- All four arms, 50 trials each, through the full schedule, with the twelve quenches.
- Every χ change is labelled. At every quench, the χ-sum must be true for the run and, separately, for the quench.
- A trial whose χ-sum fails is marked unusable and reported. It is not dropped.
- The scoped A0 counter runs throughout. Its bad count must be 0 at the end.

## Letter 2: code checks
- **Shared noise.** Trial k's first fine draw is identical across the four arms. Print it for k = 0 and 1.
- **Replay.** Rerun the write pump of arm L from the seeds, in the same batch shape as the run: the same rows, in the same order. Trial 0's unquenched state at q0 must match bit for bit; print its buffer hash.
- **Noise slots.** The run keeps the dt-step increments that trials 0 and 1 used over the first 5,000 dt steps.
  - Rebuild those increments from fresh generators seeded as above, drawing one fine step at a time: fine step j takes normals 144j to 144j + 143, each fine increment is √(2T·dt_f)·ξ, and each dt step adds the sum of two.
  - They must equal the increments the run used, exactly, however the run drew them. Print the largest difference.
- **dt reading (a reading, not a check).** Re-integrate trials 0–4 of L through q1 at dt_f on the same paths. Report their classes at q0 and q1 beside the dt = 0.005 ones. No per-trial tolerance is declared.

## Letter 3: score and priors
- The score above.
- **Priors (no weight; each scored hit or miss):**
  - **The same bit.** In every trial where L and LX are both X0 at q0, they have the same class at every quench from q1 to q10.
  - **The lock writes nothing.** LG is on the Ground at every quench in every trial.
  - **Nothing reaches a locked bond in the hold.** No label falls on bonds 18, 20, 21 or 285 during L's hold or LX's run, in any trial.
  - **The pumps act through the wire pair.** In every L and U pump, the net labels sit on bonds 18 and 20 only.
  - **U's losses go to the ground.** No U quench is Other.
  - **U's own write and erase land.** U is X0 at q0 and on the Ground at qE in every trial.
- **Readings, not scored:**
  - the class counts per arm at every quench;
  - the trial lists behind w, h and e, and the trials left out of each count, with the reason;
  - for each U loss, the first quench at which U was not X0, and the net labels on bonds 18, 20, 21 and 285 since the quench before;
  - for each L and U trial, the first pump step at which its set was X0's;
  - the labels per arm, counted by bond, sign and phase (write, hold or erase), with run and quench labels kept apart;
  - every label on a locked bond in a locked arm, with its time.

## What each answer means (named before the run)
- **PASS.** At T = 0.05, at site (10,0), on this drawing and on chiral A, with the lock at w = 2 and a 120-unit ramp:
  - the locked cell writes X0 from the ground;
  - it keeps the bit through 12,000 units in every trial where it was written, while the same cell unlocked loses it;
  - and it erases the bit, all through the lock.

  Within that scope, the cell writes, holds and erases under noise. Read is not part of this file.
- **FAIL, a stage misses.** At this noise, lock and ramp, the named stage does not work every time. The missed trials' classes and labels show what happened instead.
- **FAIL, a control matches its arm.** Given letter 0's T = 0 check, that would point to a fault in the run before it pointed to the physics.
- **INCONCLUSIVE.** Either the unlocked cell lost too few trials for the hold test to decide, or too many trials were left out. Both are reported.
- **Either way,** the counts and the six priors are reported.

## Not this file
- No rate, lifetime, Arrhenius factor, survival curve or temperature scale, from any count or any time. No barrier is named.
- No other site, temperature, lock weight, ramp, trial count or hold length. Nothing is retuned after the hash.
- No w below 1, so no gate opens. No σ. No sign-flipped (C-image) starts. No line 8. 308a1c02 stays unstepped.
- No read is added; the "No readout" rule stands. The pumps write and erase without reading the bit.
- The card is unchanged: H = 0.5, and f16 and A0 as on card v2. The lock is a declared per-bond weight.
- Records and CANDIDATE.npy are not loaded.

Nothing is written until the hash is printed.
