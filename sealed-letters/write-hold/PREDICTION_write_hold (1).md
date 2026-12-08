# PREDICTION — the pair pump under noise: write, erase and hold

Ready for sealing. Grok hashes this file before the script's first step(), and that hash is both the seal and the root of every seed. Drafted Nov 3 from the aimed-write exploration, SESSION_aimed_write.md (ea72d11d…24f1), run against SPEC_aimed_write.md (c251c8e7…40c2), with the corrections from the other window's check. Nothing in that log is cited as a finding. Its numbers are used here only as letter-0 anchors and as priors.

T = 0.05. The clock is already running; the restore-noise letter (52da5555…a755) started it.

## Standing block
- This letter is written, saved and hashed before the script's first step(). The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No trial, arm or quench is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- This letter changes no standing-block item. Line 8 stays unstarted. 308a1c02 stays unstepped.
- Results are counts of trials in each class, per arm and per quench. No rate, lifetime, Arrhenius factor, survival curve or temperature scale is fitted or named, from any count or time.
- No barrier is named. The drive's own energy along the pump is not reported as the height of anything.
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

  They carry the same declared change as in the restore-noise letter: χ and raw are computed at A0, and the gradient at A and w.
- New code is declared and listed in full in the script header:
  - the pump settings and the continuous pump, below;
  - a batched gradient over trials that takes a setting per row, and must match the card's gradient on every row to 1e-9 (letter 0);
  - a batched χ at A0, which must equal the card's χ exactly on every row (letter 0). A row whose χ changes in a step is labelled with the copied label_step, one row at a time;
  - the noisy integrator, written from the Dynamics block of PREDICTION_restore_noise.md (52da5555…a755);
  - the shared noise, the quench, the classes and the score, with the exact binomial tail computed by math.comb;
  - the A0 counter, scoped as in letter 0.

## Question

At T = 0.05 on the parked drawing, does the pair pump at site (10,0) write X0 from the ground, and erase it back, in every trial, where parking does neither? And how does the written bit then hold?

What the exploration read, used here only for the priors:
- At T = 0 the write and the erase were confirmed on two codes, the probe's and the session's own copied code.
- At T = 0.05 with a 60-unit ramp, the write landed X0 in 20 of 20 trials, and the erase the ground in 20 of 20.
- After the write, W lost the same trials to the ground as the parked X0 did, at every quench, and no quench was anything but X0 or the ground.

## Scope
- **Chiral A only, one site.** The pump runs at site (10,0) only.
- **One temperature, T = 0.05**, as in the restore-noise letter. The hop letters' σ = 0.05 is a different object and is not used.
- **One ramp, T_ramp = 120.** At T = 0, every ramp on the exploration's grid, from 60 to 1,920, wrote and erased as named. 60 is the shortest one tested, with no margin below it, so this letter uses 120, which keeps one tested step below. The exploration's noise reading ran at 60; 120 has not been run under noise. A longer ramp also leaves the written bit under noise for longer before q0, about 50 time units here, and the miss rule in the score allows for that.
- **Parked base setting, card v2:** A = A0 on every bond, w = 1 on all 288 bonds, H = 0.5. No gate opens.

## The pump
- **Write:** A[18] = A0 − a and A[20] = A0 + a. **Erase:** A[18] = A0 + a and A[20] = A0 − a. All other bonds stay at A0, and w = 1 everywhere.
- **Continuous pump.** Step n advances the state from t = n·dt to (n+1)·dt using the setting at a = 2π·n·dt/T_ramp while n·dt < T_ramp, and A0 after that.
- After the ramp the setting is A0 exactly, so the pump ends on the parked drawing. The step onto A0 is the same size as every step before it. Nothing is switched off and nothing is added to the state.

## Dynamics
- dφ = −∇E(φ; A(t), w) dt + √(2T dt) ξ, integrated by Euler–Maruyama, with every site free.
- T = 0.05 and dt = 0.005.
- Increments are drawn at dt_f = 0.0025, and consecutive pairs are summed to make each dt increment.
- Each fine increment is √(2T·dt_f)·ξ, and each dt step adds the sum of two.
- χ, sets and crossings use A0 at every step. Every χ change is labelled with the copied label_step. A step with more than one winding is flagged MULTI and decomposed.

## Arms, on shared noise
Each arm runs 50 trials. Each arm starts from its settled start in letter 0. Trial k in every arm sees the same Brownian path.
- **W:** start on the ground, run the write pump.
- **E:** start on X0, run the erase pump.
- **G0:** start on the ground, parked throughout.
- **X0P:** start on X0, parked throughout.

The pump runs for T_ramp = 120, with G0 and X0P parked for the same time. Then every arm is parked for a hold of 5 × 1,200 time units. Each trial runs 6,120 time units in all.

## Seeds
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- Trial k, for k = 0 to 49, takes its own generator, numpy.random.default_rng(seed("trial:" + str(k))). Fine step j uses standard normals 144j to 144j + 143 of that generator's stream, one per site, and all four arms use those draws.
- Letter 0's test batch is drawn from numpy.random.default_rng(seed("check:grad")).
- No other seed is used. No registry seed is used, and 20261255–20261259 stay spent.

## Quenches and classes
- **Quenches.** q0 is at the pump's end, t = 120. q1 to q5 are at t = 120 + 1,200·m, for m = 1 to 5.
  - Each quench relaxes a copy with the copied relax at the parked setting: step 0.025, every site free, stop at |g| < 1e-9, cap 4,000,000.
  - The noisy run continues from the unquenched state.
  - The quench's own χ changes are labelled and logged separately from the run's.
- **Classes.** Each quenched copy is classed by its set, in A0. Unclassified is checked first, and a quench that is Unclassified gets no other class.
  1. **X0:** [9, 10, 141, 142], with E within 1e-9 of −200.455783854094.
  2. **Ground:** [], with E within 1e-9 of −203.646752981719.
  3. **Other:** anything else, reported with its set and E. It is named when it is S(X0) [8, 9, 140, 141], X0 one column right [10, 11, 142, 143], P3 [8, 9, 10, 140, 141, 142], or P3 one column right [9, 10, 11, 141, 142, 143].
  4. **Unclassified:** the quench hits its cap, or ends at index ≥ 1 or with a second zero mode.

## Score (named before the run)
The thresholds come from the question: a write is claimed to work every time, because it is deterministic at T = 0. They are not taken from the exploration's counts.
- **A write miss.** A W trial is a write miss if either:
  - its set never equals X0's, [9, 10, 141, 142], at any step of the pump; or
  - it is not X0 at q0, while X0P is X0 at q0 in the same trial.
- **A shared loss.** A W trial is a shared loss if its set equalled X0's during the pump, and it is not X0 at q0, in a trial where X0P is not X0 at q0 either. Shared noise can take both bits in the same window, so a shared loss is reported and is neither a miss nor a confirmed write.
- **Exclusions.** A trial that is Unclassified at q0, or marked unusable, in either arm of a pair is left out of that pair's counts and reported. A shared loss is left out of the (W, G0) pair in the same way. The trials left are that pair's scored trials.
- **Pairs at q0.** The pairs are (W, G0) and (E, X0P), counted over their scored trials.
  - w counts trials where W is X0 and G0 is not; w′ counts the reverse.
  - e counts trials where E is on the Ground and X0P is not; e′ counts the reverse.
  - n_w = w + w′ and n_e = e + e′. Each tail is P(X ≥ w) or P(X ≥ e) for X ~ Binomial(n, 1/2), computed exactly.
- **The write is confirmed** if no scored W trial is a write miss, and w > w′ with a tail below 0.01.
- **The erase is confirmed** if E is on the Ground at q0 in every scored trial of its pair, and e > e′ with a tail below 0.01.
- **PASS:** the write and the erase are both confirmed, and neither pair has more than 5 trials left out.
- **FAIL:**
  - any scored W trial is a write miss;
  - or any scored E trial is not on the Ground at q0;
  - or a pair has n ≥ 10 and its control matches or beats its arm (w′ ≥ w, or e′ ≥ e).
- **INCONCLUSIVE:** anything else. That includes more than 5 trials left out of a pair, when nothing has failed.
- **Successor, named now.** This design has no successor. After PASS, what comes next is a decision, not a file named here. After FAIL or INCONCLUSIVE, no next file is named.

## Letter 0: inputs and checks
Expected hashes:
```
drawing_card_v2.py            9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SAME.py                       93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b
run_pi_tilt_read.py           5eba512b3e869cc30d5b41a03301bb98c7b61442b49d9f1cef522d8817fc5d03
PREDICTION_restore_noise.md   52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755
SPEC_aimed_write.md           c251c8e7aaf684f5eb5b2db3670b18103c89da998505db87836fcc685c7c40c2
SESSION_aimed_write.md        ea72d11df4b899fd9fe09810888b7d501ea863705fb488432b39792c3a5424f1
run_aimed_write.py            d76b3ccc44f77557cab4797db5b144418efdb921015b2d8ce7edaec6fd4d33be
GROUND_chiralA_H05.npy        file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                              buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)           file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                              buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
```
- The hashes and the three block hashes are checked before anything runs.
- The card's self-test passes. SAME.py keeps 2304 maps and rejects 0.
- **Settled starts** must match: the ground at −203.646752981719 with set [], and X0 at −200.455783854094 with set [9, 10, 141, 142].
- **Batched gradient and χ.**
  - The test batch is the two settled starts, each with four displaced copies: per-site normal displacements with standard deviation 0.1, from the check:grad generator.
  - The settings are the parked setting, and the write and erase settings at a = π/2, π and 3π/2.
  - On every row, the batched gradient matches D.grad to 1e-9, and the batched χ equals D.chi exactly.
- **T = 0 check.**
  - Run the batched integrator and the batched χ with the noise off, on the four arms' starts as one batch, through the pump and the q0 quench.
  - The results must be:
    - W → X0, with the write pair H(9,0) k=−1 and H(10,0) k=+1;
    - E → Ground, with the erase pair H(9,0) k=+1 and H(10,0) k=−1;
    - G0 → Ground and X0P → X0, with no labels.
  - The two labels of a pair may be logged as one MULTI step or as consecutive steps; either matches.
  - Any other landing stops the file.
  - Crossing times are readings only. The exploration's T = 0 run at T_ramp = 120 crossed at about t = 69.3 for the write and about t = 51.3 for the erase.
- **Seeds.** Print seed("trial:0"), seed("trial:1") and seed("check:grad"), and the first three normals of trial 0's stream.
- **A0 counter, scoped.**
  - Count every call made for χ, for sets and for crossing detection, and check that each one passes A0. Calls made for the gradient, the energy or the Hessian at a drive setting are not counted.
  - Print the count. The number of bad calls must be 0.
- The script's SHA-256 is printed.

## Letter 1: the run
- All four arms, 50 trials each, through the pump and the hold, with the six quenches.
- Every χ change is labelled. At every quench, the χ-sum must be true for the run and, separately, for the quench.
- A trial whose χ-sum fails is marked unusable and reported. It is not dropped.
- The scoped A0 counter runs throughout. Its bad count must be 0 at the end.

## Letter 2: code checks
- **Shared noise.** Trial k's first fine draw is identical across the four arms. Print it for k = 0 and 1.
- **Replay.** Rerun the pump of arm W from the seeds, with the same batch. Trial 0's unquenched state at q0 must match bit for bit; print its buffer hash.
- **dt reading (a reading, not a check).** Re-integrate trials 0–4 of W through q1 at dt_f on the same paths. Report their classes at q0 and q1 side by side with the dt = 0.005 ones. No per-trial tolerance is declared.

## Letter 3: score and priors
- The score above.
- **Priors (no weight; each scored hit or miss):**
  - **The same bit.** In every trial where W and X0P are both X0 at q0, W and X0P have the same class at every quench from q1 to q5.
  - **Noise alone writes nothing.** G0 is on the Ground at every quench in every trial.
  - **An erased bit stays erased.** E is on the Ground at every quench from q1 to q5 in every trial.
  - **Losses go to the ground.** No W or X0P quench is Other.
- **Readings, not scored:**
  - the class counts per arm at every quench;
  - for each W trial, the first pump step at which its set was X0's, and its class at q0;
  - the shared-loss trials, with their numbers;
  - for the trials in the first prior, the largest bond-angle gap between W's and X0P's unquenched states at q1;
  - the pump's labels counted by bond and sign;
  - the hold's labels counted by bond and sign;
  - the full trial lists for each class.

## What each answer means (named before the run)
- **PASS.** At T = 0.05, at site (10,0), on this drawing and on chiral A, with a 120-unit ramp, the pump writes X0 from the ground and erases it back in every scored trial, and parking does neither. Within that scope, the write and the erase work under noise. The hold counts then show how the written bit fares. They are readings, and counts, not lifetimes.
- **FAIL, a write or an erase misses.** At this noise and ramp, the pump does not write every time, or the written bit does not last to the pump's end while a parked bit does, or the pump does not erase every time. The missed trials' classes and labels show what happened instead.
- **FAIL, a control matches its arm.** Parking did as well as the pump. Given letter 0's T = 0 check, that would point to a fault in the run before it pointed to the physics.
- **INCONCLUSIVE.** Too many trials were left out to decide. The exclusions and shared losses are reported.
- **Shared losses** are reported with their trial numbers either way. They decide the letter only if they push a pair past 5 trials left out.
- **Either way,** the hold counts and the four priors are reported. A miss on the first prior means a written bit and a prepared one parted under the same noise; its trial list says where.

## Not this file
- No rate, lifetime, Arrhenius factor, survival curve or temperature scale, from any count or any time. No barrier is named.
- No other site, temperature, ramp, trial count or hold length. Nothing is retuned after the hash.
- No gate opens. No C starts, no σ, no line 8. 308a1c02 stays unstepped.
- No read is added; the "No readout" rule stands. The pumps write and erase without reading the bit.
- Records and CANDIDATE.npy are not loaded.
- The hold's next step is not this file.

Nothing is written until the hash is printed.
