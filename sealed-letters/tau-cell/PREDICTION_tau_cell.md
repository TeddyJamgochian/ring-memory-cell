# PREDICTION — the transparency cell under noise: write, hold and erase with four high-transparency junctions

Ready for sealing. Grok hashes this file before the script's first step(), and that hash is both the seal and the root of every seed.

**Where this comes from.**
- Drafted Nov 5 from the night run on SPEC_controlled_write_shapes_read.md (c61f0872…0c0d), from this desk's checks after it, and from a short pilot at this desk.
- Nothing in those is cited as a finding. Their numbers are used here only as letter-0 anchors and as priors.
- The night run named no next file. This letter is a decision taken after it, with the user's go-ahead of 2026-11-05.
- It steps off the carrier: there is no parking term anywhere in this file.

T = 0.05. The clock is running.

## Standing block
- This letter is written, saved and hashed before the script's first step(). The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No trial, arm or quench is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- This letter changes no standing-block item. Line 8 stays unstarted. 308a1c02 stays unstepped.
- Results are counts of trials in each class, per arm and per quench. No rate, lifetime, Arrhenius factor, survival curve or temperature scale is fitted or named, from any count or time.
- No barrier is named. The junctions are described by the bonds they sit on and their transparency, not by a height.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- Records are not loaded.

## Code: one declared change from the earlier letters
**Why it changes.** The earlier letters copied relax, label_step and classify from run_pi_tilt_read.py. Those blocks compute the card's energy, which includes the parking term, and this letter's drawing has none.

**What the script uses instead.** It imports one project file, SHAPE_LIB.py (1d412410…de75), checked by hash before anything runs. SHAPE_LIB_CHECK.py ran unmodified with ALL PASS at both desks. From it the script uses:
- setting('tau', v, 'centre'), energy, grad, hess, index_zero, chi, dset, crossings and relax;
- relax for the quenches: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000;
- crossings for every label: each bond's crossing of ±π in the A0 frame, with lifting up through π as +1.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in full in the script header:**
- **The batched step kernel** of the build prompt, checked at this desk: TAU_KERNEL_CHECK.out (917f8ed0…12e4f). It must equal SHAPE_LIB's gradient on every row to 1e-9, and its chi must equal SHAPE_LIB's exactly (letter 0).
- **The pumps and the schedule below.**
- **The noisy integrator,** written from the Dynamics block of PREDICTION_restore_noise.md (52da5555…a755).
- **The bookkeeping:** the shared noise, the quenches, the classes and the score, with the exact binomial tail computed by math.comb.
- **The scoped A0 counter.**

## Question
At T = 0.05, on plain frustrated XY, the four junctions at site (10,0) are given transparency τ = 0.9. Every other junction is an ordinary cosine junction, and there is no parking term. Does the cell do all three of these?
- Write X0 from the ground.
- Keep the bit through a 12,000-unit hold in every trial, while the same cell with τ = 0.5 on those four junctions loses it.
- Erase it.

**What came before, used here only for the priors:**
- **Static climbs.** The τ = 0.9 cell's lowest validated exit climbs 1.005467446. The night run found it, and this desk reproduced it with separately written code (VERIFY_tau_centre_saddle.out, 4c5a70dd…3aec). Its ring route sits at 1.373684022 (RING_CONTINUATION.out, 3d5f41c5…812a). The τ = 0.5 cell's climbs 0.212601788. The card's locked cell, which held in all 50 trials of PREDICTION_lock_cell_final_v2.md (a6e943cf…bc7d), climbs 0.979138996.
- **The write at T = 0.** Both cells write, hold and erase at T = 0 with the wire pair's labels, at the same steps as the card to within 25.
- **The pilot,** at this desk with its own seeds, 10 trials per arm: PILOT_tau_cell.out (21b1bc3c…76b1).
  - The τ = 0.9 cell was X0 at t = 120, 1,320 and 2,520 in 10 of 10.
  - The τ = 0.5 cell was X0 at t = 120 in 10 of 10, and on the Ground by t = 1,320 in 10 of 10. Five of its losses used the wire pair and five the vertical pair.
  - The plain cell was on the Ground at t = 120 in 8 of 10, so its bit was gone before it could be counted.
  - The first write-pump step at which the set was X0's was the same in all three arms in 8 trials, and within one step in the other 2.

## Scope
- **Chiral A only, at site (10,0) only.**
- **T = 0.05,** as in the earlier letters. The hop letters' σ = 0.05 is a different object and is not used.
- **The junctions:**
  - Bonds 18 = H(9,0), 20 = H(10,0), 21 = V(10,0) and 285 = V(10,11) have the energy -(4/τ) sqrt(1 - τ sin^2(θ/2)), with stiffness 1 at θ = 0.
  - τ = 0.9 in arms K, KG and KX, and τ = 0.5 in arm U.
  - Every other bond has the energy -cos θ. There is no parking term on any bond, and A = A0 except where a pump runs.
  - **Why 0.9:** its static climb is the closest on the night run's grid to the locked card's, and its ring route sits 0.368 above its lowest exit.
  - **Why U has τ = 0.5:** in the pilot it wrote in every trial and then lost in every trial, so the hold test has power. The plain cell lost its bit before q0 in 8 of 10, which would leave the hold test with almost nothing to count.
  - **Euler margin:** the largest junction curvature is 1, at θ = 0, for both shapes. So λ_max ≤ 8, dt·λ_max ≤ 0.04, and the margin is 50.
- **One ramp,** T_ramp = 120, as in the earlier letters.

## The schedule
The write pump, the erase pump and the continuous pump are as in the sealed write-hold letter (c4651460…861e): the same step rule, with A0 after the ramp.

| Phase | Time | K | U |
| --- | --- | --- | --- |
| write | 0 to 120 | write pump, τ = 0.9 | write pump, τ = 0.5 |
| hold | 120 to 12,120 | A0, τ = 0.9 | A0, τ = 0.5 |
| erase | 12,120 to 12,240 | erase pump, τ = 0.9 | erase pump, τ = 0.5 |

- KG and KX sit at A0 with τ = 0.9 for all 12,240 units, with no pumps.
- The junctions are hardware: no arm's transparency changes at any time.

## Dynamics
- dφ = -∇E(φ; A(t), τ) dt + sqrt(2T dt) ξ, integrated by Euler–Maruyama with every site free.
- T = 0.05 and dt = 0.005.
- Increments are drawn at dt_f = 0.0025. Each fine increment is sqrt(2T·dt_f)·ξ, and each dt step adds the sum of two consecutive fine increments.
- χ, sets and crossings use A0 at every step. A row whose χ changes in a step is labelled with crossings between its state before and after the step. A step with more than one crossing is flagged MULTI.

## Arms, on shared noise
Each arm runs 50 trials from its settled start in letter 0. Trial k in every arm sees the same Brownian path.
- **K, the transparency cell:** starts on K's ground. Write pump, hold, erase pump.
- **U, the weaker cell:** the same schedule, with τ = 0.5 on the four junctions. It differs from K only in that transparency.
- **KG:** starts on K's ground, with no pumps.
- **KX:** starts on K's X0, with no pumps.

## Seeds
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- Trial k, for k = 0 to 49, takes its own generator, numpy.random.default_rng(seed("trial:" + str(k))). Fine step j uses standard normals 144j to 144j + 143 of that generator's stream, one per site, and all four arms use those draws.
- Letter 0's test batch is drawn from numpy.random.default_rng(seed("check:grad")).
- No other seed is used. No registry seed is used, and 20261255–20261259 stay spent. The pilot's seeds came from a different string and are not reused.

## Quenches and classes
**Quenches:**
- q0 at t = 120, the write pump's end;
- q1 to q10 at t = 120 + 1,200·m, for m = 1 to 10. q10 falls at t = 12,120, where the erase pump starts;
- qE at t = 12,240, the erase pump's end.

**How each quench runs.** It relaxes a copy with SHAPE_LIB's relax, at A0 and at the arm's own transparency. The junctions are hardware, so nothing is released. The noisy run continues from the unquenched state. The quench's own crossings are labelled and logged separately from the run's.

**Classes.** Each quenched copy is classed by its set, in A0. Unclassified is checked first, and a quench that is Unclassified gets no other class.
1. **X0:** set [9, 10, 141, 142], with E within 1e-9 of the arm's X0 rest. That is -213.740028833383 for K, KG and KX, and -228.194222286132 for U.
2. **Ground:** set [], with E within 1e-9 of the arm's ground. That is -217.385086507317 for K, KG and KX, and -231.625043365420 for U.
3. **Other:** anything else, reported with its set and E.
4. **Unclassified:** the quench hits its cap, or ends at index ≥ 1 or with a second zero mode.

## Score (named before the run)
The thresholds come from the question: each stage of a working cell is claimed to work every time. They are not taken from the pilot's counts.

**Exclusions.**
- In the write pair and the erase pair, a trial that is Unclassified at the scored quench, or marked unusable, in either arm is left out of that pair's counts and reported. The trials left are that pair's scored trials.
- In the hold, U's state never removes a trial from K's test. A trial in which U is not X0 at q0 is left out of h only, and reported.

**The write, scored on the pair (K, KG) at q0.**
- w counts trials where K is X0 and KG is not, and w′ counts the reverse. n_w = w + w′.
- **The write is confirmed** if K is X0 at q0 in every scored trial, and w > w′ with a tail P(X ≥ w), X ~ Binomial(n_w, 1/2), below 0.01.

**The hold, scored as one paired test on (K, U).**
- **K's part.** K must be X0 at every quench from q1 to q10 in every trial where K is X0 at q0, whether or not that trial is in h's count. A trial leaves K's part only for K's own reasons: K is Unclassified at one of those quenches, or K is marked unusable.
- **h** counts the trials in K's part in which U was X0 at q0 and is not X0 at q10. A trial in which U is not X0 at q0, is Unclassified at q10, or is marked unusable is left out of h only, and reported.
- **The hold is confirmed** if K's part holds and h is at least 7.
- Because K keeps its bit in every trial of its part, no trial counts the other way. The paired tail is 2^-h, and h ≥ 7 puts it at 1/128 or below.

**The erase, scored on the pair (K, KX) at qE.**
- e counts trials where K is on the Ground and KX is not, and e′ counts the reverse. n_e = e + e′.
- **The erase is confirmed** if K is on the Ground at qE in every scored trial, and e > e′ with a tail P(X ≥ e), X ~ Binomial(n_e, 1/2), below 0.01.

**Verdicts:**
- **PASS:** the write, the hold and the erase are all confirmed, and no more than 5 trials are left out of the write pair, the erase pair or K's part of the hold.
- **FAIL:**
  - a scored K trial misses a stage, each judged in its own pair:
    - in the write pair, it is not X0 at q0;
    - in K's part of the hold, it is not X0 at some quench from q1 to q10;
    - in the erase pair, it is not on the Ground at qE;
  - or the write or erase pair has n ≥ 10 and its control matches or beats its arm (w′ ≥ w, or e′ ≥ e).
- **INCONCLUSIVE:** anything else, when nothing has failed. That includes h below 7, where the hold test has too little power, and more than 5 trials left out of the write pair, the erase pair or K's part of the hold.
- **Successor, named now.** This design has no successor. After PASS, what comes next is a decision, not a file named here. After FAIL or INCONCLUSIVE, no next file is named.

## Letter 0: inputs and checks
Expected hashes:
```
drawing_card_v2.py                    9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SHAPE_LIB.py                          1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                    235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
PLAIN_FFXY_PROBE.py                   f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a
CRITERIA_plain_ffxy.md                8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828
PREDICTION_restore_noise.md           52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755
PREDICTION_write_hold.md              c4651460969f9e21aee64d35976c9ea9f83ff0e5268ed4774ad0d50af2d9861e
PREDICTION_lock_cell_final_v2.md      a6e943cf51e0ef5e0477a6de7b5bf46686e3123004a8cb2fe1f878afd522bc7d
SPEC_controlled_write_shapes_read.md  c61f0872bef53e8d84b392e9f32a565a8a9add9e5b79d0d46db087af1c176c0d
VERIFY_tau_centre_saddle.out          4c5a70dd5d25c9b1dceafe79540ded193640d3e9431e12daf1de9d5156463aec
RING_CONTINUATION.out                 3d5f41c5fe7fa5afcce7c093f3af0aa88703c98e9abcd23374827b56c26a812a
TAU_KERNEL_CHECK.out                  917f8ed00da3ccba09b55e9777323afa420d944bb6ab0c4b78f5b45969312e4f
PILOT_tau_cell.out                    21b1bc3c09e5954a69e56426dbf9e850a9ce3ed0741f39a647eb9e2fd20876b1
GROUND_chiralA_H05.npy                file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                      buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)                   file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                                      buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
```
- **Hashes.** All of these are checked before anything runs, and the desk also prints the hash of its own outcome file from the night run. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **Settled starts.** Load the two arrays and relax each at the plain setting, then under each arm's transparency. The results must match within 1e-9, each with its set, at index 0 with one zero mode:
  - τ = 0.9: ground -217.385086507317 with set []; X0 -213.740028833383 with set [9, 10, 141, 142];
  - τ = 0.5: ground -231.625043365420 with set []; X0 -228.194222286132 with set [9, 10, 141, 142].
- **Batched gradient and χ.**
  - The test batch is the four settled starts, each with four displaced copies: per-site normal displacements with standard deviation 0.1, from the check:grad generator.
  - The settings are A0, and the write and erase settings at a = π/2, π and 3π/2. Each is tested with τ = 0.9 and with τ = 0.5.
  - On every row, the batched gradient matches SHAPE_LIB's grad to 1e-9, and the batched χ equals SHAPE_LIB's chi exactly.
- **T = 0 check.**
  - Run the four arms with the noise off, as one batch, through the write pump, a hold of 1,200 units and the erase pump. In this check only, the hold is 1,200 units. Quench at the write's end, at the hold's end and at the erase's end.
  - The results must be:
    - **K:** X0 after the write, with the write pair H(9,0) k=-1 and H(10,0) k=+1; X0 after the hold, with no labels; and the Ground after the erase, with the erase pair H(9,0) k=+1 and H(10,0) k=-1;
    - **U:** the same landings and labels;
    - **KG:** the Ground at every quench, and **KX:** X0 at every quench, with no labels.
  - The two labels of a pair may be logged as one MULTI step or as consecutive steps; either matches. Any other landing stops the file.
  - Crossing times are readings only. At this desk, K wrote at step 13837 (t 69.185) and erased at step 274275 (t 1371.375). U wrote at step 13848 (t 69.240) and erased at step 274267 (t 1371.335).
- **Seeds.** Print seed("trial:0"), seed("trial:1") and seed("check:grad"), and the first three normals of trial 0's stream.
- **A0 counter, scoped.**
  - Count every call made for χ, for sets and for crossing detection, and check that each one passes A0. Calls made for the gradient, the energy or the Hessian at a drive setting are not counted.
  - Print the count. The number of bad calls must be 0.
- **The script's SHA-256** is printed.

## Letter 1: the run
- All four arms, 50 trials each, run through the full schedule with the twelve quenches.
- Every χ change is labelled. At every quench, the χ-sum must hold for the run and, separately, for the quench: the χ change equals the sum of the labelled crossings' windings.
- A trial whose χ-sum fails is marked unusable and reported. It is not dropped.
- The scoped A0 counter runs throughout. Its bad count must be 0 at the end.

## Letter 2: code checks
- **Shared noise.** Trial k's first fine draw is identical across the four arms. Print it for k = 0 and 1.
- **Replay.** Rerun the write pump of arm K from the seeds, in the same batch shape as the run: the same rows, in the same order. Trial 0's unquenched state at q0 must match bit for bit; print its buffer hash.
- **Noise slots.** The run keeps the dt-step increments that trials 0 and 1 used over the first 5,000 dt steps.
  - Rebuild those increments from fresh generators seeded as above, drawing one fine step at a time: fine step j takes normals 144j to 144j + 143, each fine increment is sqrt(2T·dt_f)·ξ, and each dt step adds the sum of two.
  - They must equal the increments the run used, exactly, however the run drew them. Print the largest difference.
- **dt reading (a reading, not a check).** Re-integrate trials 0–4 of K through q1 at dt_f on the same paths. Report their classes at q0 and q1 beside the dt = 0.005 ones. No per-trial tolerance is declared.

## Letter 3: score and priors
- The score above.

**Priors (no weight; each scored hit or miss):**
- **The same bit.** In every trial where K and KX are both X0 at q0, they have the same class at every quench from q1 to q10.
- **The junctions write nothing.** KG is on the Ground at every quench in every trial.
- **Nothing reaches a centre junction in the hold.** No label falls on bonds 18, 20, 21 or 285 during K's hold or KX's run, in any trial.
- **The pumps act through the wire pair.**
  - In every K and U pump that changes the set, the net labels sit on bonds 18 and 20 only.
  - A pump on a cell already on the Ground changes no set, and leaves either no net label or one full turn of site (10,0): H(9,0) +1, H(10,0) -1, V(10,0) -1 and V(10,11) +1. This restates the lock-cell letter's missed prior in the form that run showed.
- **U's losses go to the ground.** No U quench is Other.
- **U's own write lands.** U is X0 at q0 in every trial.
- **The write step is shared.** The first write-pump step at which the set is X0's is the same in K and U, within one step, in every trial.

**Readings, not scored:**
- the class counts per arm at every quench;
- the trial lists behind w, h and e, and the trials left out of each count, with the reason;
- for each U loss, the first quench at which U was not X0, and the net labels on bonds 18, 20, 21 and 285 since the quench before;
- for each K and U trial, the first pump step at which its set was X0's;
- the labels per arm, counted by bond, sign and phase (write, hold or erase), with run and quench labels kept apart;
- every label on a centre junction in K, KG or KX, with its time.

## What each answer means (named before the run)
- **PASS.** At T = 0.05, at site (10,0), on plain frustrated XY and chiral A, with τ = 0.9 on the four centre junctions, cosine junctions everywhere else, no parking term and a 120-unit ramp:
  - the cell writes X0 from the ground;
  - it keeps the bit through 12,000 units in every trial where it was written, while the same cell with τ = 0.5 loses it;
  - and it erases the bit.

  Within that scope, a cell built from ordinary junctions plus four high-transparency junctions writes, holds and erases under noise, as the card's locked cell did. Read is not part of this file.
- **FAIL, a stage misses.** At this noise, transparency and ramp, the named stage does not work every time. The missed trials' classes and labels show what happened instead.
- **FAIL, a control matches its arm.** Given letter 0's T = 0 check, that would point to a fault in the run before it pointed to the physics.
- **INCONCLUSIVE.** Either the weaker cell lost too few trials for the hold test to decide, or too many trials were left out. Both are reported.
- **Either way,** the counts and the seven priors are reported.

## Not this file
- No rate, lifetime, Arrhenius factor, survival curve or temperature scale, from any count or any time. No barrier is named.
- No other site, temperature, transparency, ramp, trial count or hold length. Nothing is retuned after the hash.
- No parking term on any bond. No σ. No sign-flipped (C-image) starts. No line 8. 308a1c02 stays unstepped.
- No read is added. The "No readout" rule stands: the night spec lifted it for static readings only, and this file adds none. The pumps write and erase without reading the bit.
- Records and CANDIDATE.npy are not loaded.

Nothing is written until the hash is printed.
