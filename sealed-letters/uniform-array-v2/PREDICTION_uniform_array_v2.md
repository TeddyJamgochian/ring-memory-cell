# PREDICTION — the uniform array under noise: write, hold and erase with junction disorder (v2)

Ready for sealing. Grok hashes this file before the script's first step(), and that hash is both the seal and the root of every seed.

**Where this comes from.**
- Drafted Nov 6, after the sealed τ-cell PASS (PREDICTION_tau_cell.md, 8b426270…0494; the desk's outcome 7dea26b4…84d5).
- A literature check the same day found a 2,250-junction array of epitaxial Al/InAs junctions with mean transmission 0.94 and a spread of a few percent. In that platform every junction is high-transmission, so the natural build is a uniform array, not four special junctions in a cosine array.
- This desk then ran a static check (STATIC_uniform_tau.out), static disorder readings (STATIC_uniform_disorder.out, STATIC_centre_scan.out), a kernel check (UNIFORM_KERNEL_CHECK.out) and a short pilot (PILOT_uniform_array.out). Nothing in those is cited as a finding. Their numbers are used here only as letter-0 anchors and as priors.
- The τ-cell letter named no next file. This letter is a decision taken after it, with the user's go-ahead of 2026-11-06 for the uniform array.
- **This is v2.** v1 (PREDICTION_uniform_array.md, edc54beb…a8407) was sealed on Nov 6 and stopped in letter 0 (the desk's OUTCOME_uniform_array.md, 483ed657…e91a). There is no score from v1.
  - v1's T = 0 check accepted a pair's two labels only as one MULTI step or as consecutive steps.
  - On disordered draws the pair's two bonds cross at separate steps. So 49 D trials with the named classes and nets were left out, and the stop rule ended the file. Every U and S trial crossed apart too.
  - That sentence was a mistake in v1. This file corrects it and adds the gap as a reading, and changes nothing else in the design. Its new hash gives new seeds, so new draws and new noise.
- It steps off the sealed carrier: every bond is a transparency-type junction, and there is no parking term anywhere.

T = 0.05. The clock is running.

## Standing block
- This letter is written, saved and hashed before the script's first step(). The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No trial, arm or quench is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- This letter changes no standing-block item. Line 8 stays unstarted. 308a1c02 stays unstepped.
- Results are counts of trials in each class, per arm and per quench. No rate, lifetime, Arrhenius factor, survival curve or temperature scale is fitted or named, from any count or time.
- No barrier is named. Junctions are described by the bonds they sit on, their stiffness and their transparency, not by a height.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- Records are not loaded.

## Code: what the script uses
**From the library.** The script imports one project file, SHAPE_LIB.py (1d412410…de75), checked by hash before anything runs, and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From it the script uses:
- the Setting class, built with per-bond arrays as Setting(name, J=J_b, tau=τ_b), and energy, grad, hess, index_zero, chi, dset, crossings, relax and search;
- relax for the quenches: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000;
- crossings for every label: each bond's crossing of ±π in the A0 frame, with lifting up through π as +1.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in full in the script header:**
- **The batched step kernel** of the build prompt: the τ-cell kernel with one addition, a per-bond stiffness. It was checked at this desk on 250 rows with per-row stiffness and transparency draws: UNIFORM_KERNEL_CHECK.out. It must equal SHAPE_LIB's gradient on every row to 1e-9, and its χ must equal SHAPE_LIB's exactly (letter 0).
- **The disorder draws** below.
- **The pumps and the schedule below.**
- **The noisy integrator,** written from the Dynamics block of PREDICTION_restore_noise.md (52da5555…a755).
- **The bookkeeping:** the shared noise, the quenches, the classes and the score, with the exact binomial tail computed by math.comb.
- **The scoped A0 counter.**

## Question
At T = 0.05, on frustrated XY with every junction of transparency type and no parking term, each junction b has the energy J_b·U(θ; τ_b), where U(θ; τ) = -(4/τ) sqrt(1 - τ sin^2(θ/2)). Its stiffness at θ = 0 is J_b. Each trial draws its own junctions: J_b = 1 + 0.05 ξ_b and τ_b = 0.94 + 0.03 η_b, clipped as below. Does the disordered array do all three of these?
- Write X0 from the ground at site (10,0).
- Keep the bit through a 12,000-unit hold in every trial, while the same stiffness draw with τ = 0.8 on every bond loses it.
- Erase it.

**What came before, used here only for the priors:**
- **Static climbs.** The clean array's lowest validated exit climbs 1.064746600, through a pair channel to the ground (STATIC_uniform_tau.out). That is above the locked card's 0.979138996 and the τ cell's 1.005467446.
  - The climb depends most on the cell's own four junctions (STATIC_centre_scan.out, STATIC_uniform_disorder.out). One of them at stiffness 0.9 gives 0.858277816, at 0.8 gives 0.666353150, and at 0.5 gives 0.207238272. One at 1.1 gives 0.993169169.
  - One junction at half stiffness beside the cell gives 0.944540804, and one far from it gives 1.059975437.
  - Six draws at D's spreads climb from 0.789385320 to 1.024144876, each through a pair channel to the ground.
  - Six draws at S's spreads climb from 0.536638673 to 0.993434846. Two of them leave by other exits, to the sets [9, 10] and [8, 9, 10, 140, 141, 142].
- **The write at T = 0.** The clean array writes, holds and erases at T = 0 with the wire pair's labels: it writes at step 14097 (t 70.485) and erases at step 274014 (t 1370.070). Every static setting above, clean, weakened or drawn, landed with the same classes and nets. Where the junctions are drawn, the pair's two labels fall at separate steps, as v1's letter 0 showed on all 150 disordered rows but one.
- **The pilot,** at this desk with its own seeds, 10 trials per arm, to t = 2,520: PILOT_uniform_array.out.
  - The clean array and both disorder levels (stiffness spreads 0.05 and 0.10) were X0 at t = 120, 1,320 and 2,520 in 10 of 10, with no net label after the write.
  - The 0.10 draw with τ = 0.8 on every bond was X0 at t = 120 in 10 of 10. It was on the Ground by t = 1,320 in 5 and by t = 2,520 in 6. Three losses used the wire pair and three the vertical pair.
  - The same draw with τ = 0.5 on every bond was already on the Ground at t = 120 in 4 of 10, and in one draw X0 did not rest at all.
  - The first write-pump step whose set was X0's differed between arms by up to 1,172 steps in one trial, so no prior is placed on it.

## Scope
- **Chiral A only, at site (10,0) only.**
- **T = 0.05,** as in the earlier letters. The hop letters' σ = 0.05 is a different object and is not used.
- **The junctions.** Every bond b has the energy J_b·U(θ_b; τ_b), with θ_b = φ_HD - φ_TL - A_b. There is no parking term on any bond, and A = A0 except where a pump runs.
- **Why τ = 0.94:** it is the measured mean transmission of the array in Baumgartner et al., PRL 126, 037001 (2021).
- **Why these spreads.** The transmission spread, 0.03, follows that paper's "a few percent". The stiffness spread, 0.05, is a declared estimate, not a measured value: the paper says most junctions switch near one current, with a few weak ones, and gives no stiffness spread. Arm S runs twice that spread as a reading.
- **Why U has τ = 0.8:** by the ratio of energy at π to curvature at 0, a diffusive junction matches one channel at τ ≈ 0.80. In the pilot, τ = 0.8 on the 0.10 stiffness draw wrote in every trial and then lost the bit in 6 of 10 by t = 2,520, so the hold test has power. τ = 0.5 was already on the Ground at t = 120 in 4 of 10, which would leave the hold test with too little to count.
- **No defects are drawn.** One junction at half stiffness on one of the cell's own four bonds lowers the static climb to 0.207238272. Defects are a separate question.
- **Euler margin.** For every τ in [0.80, 0.99] a junction's largest curvature is J_b, at θ = 0. With J_b ≤ 1.5, λ_max ≤ 12, dt·λ_max ≤ 0.06, and the margin is 33.
- **One ramp,** T_ramp = 120, as in the earlier letters.

## The disorder draws
- Trial k, for k = 0 to 49, takes its own generator, numpy.random.default_rng(seed("disorder:" + str(k))). It draws ξ = standard_normal(288) and then η = standard_normal(288), in that order, indexed by bond.
- **D, DG and DX:** J_b = 1 + 0.05 ξ_b, clipped to [0.5, 1.5]; τ_b = 0.94 + 0.03 η_b, clipped to [0.80, 0.99].
- **S:** J_b = 1 + 0.10 ξ_b, clipped to [0.5, 1.5]; τ_b as for D.
- **U:** J_b as for D; τ_b = 0.80 on every bond.
- **C:** J_b = 1 and τ_b = 0.94 on every bond.
- The draws are hardware: fixed for the whole trial, the same in every phase. The number of clipped values is printed per arm.

## The schedule
The write pump and the erase pump are as in the sealed write-hold letter (c4651460…861e): the same step rule, with A0 after the ramp.

| Phase | Time | D, U, C and S |
| --- | --- | --- |
| write | 0 to 120 | write pump |
| hold | 120 to 12,120 | A0 |
| erase | 12,120 to 12,240 | erase pump |

- DG and DX sit at A0 for all 12,240 units, with no pumps.
- No arm's junctions change at any time.

## Dynamics
- dφ = -∇E(φ; A(t), J, τ) dt + sqrt(2T dt) ξ, integrated by Euler–Maruyama with every site free.
- T = 0.05 and dt = 0.005.
- Increments are drawn at dt_f = 0.0025. Each fine increment is sqrt(2T·dt_f)·ξ, and each dt step adds the sum of two consecutive fine increments.
- χ, sets and crossings use A0 at every step. A row whose χ changes in a step is labelled with crossings between its state before and after the step. A step with more than one crossing is flagged MULTI.

## Arms, on shared noise
Each arm runs 50 trials from its settled start in letter 0. Trial k in every arm sees the same Brownian path, and in D, DG, DX, U and S the same disorder draw ξ, η.
- **D, the disordered array:** starts on its own ground. Write pump, hold, erase pump.
- **U, the diffusive-equivalent array:** the same schedule and D's stiffness draw, with τ = 0.8 on every bond.
- **DG:** D's draw, starting on D's ground, with no pumps.
- **DX:** D's draw, starting on D's X0, with no pumps.
- **C, the clean array (a reading):** the same schedule, with J = 1 and τ = 0.94 on every bond.
- **S, the stress array (a reading):** the same schedule, with twice D's stiffness spread.

## Seeds
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- Trial k's noise takes its own generator, numpy.random.default_rng(seed("trial:" + str(k))). Fine step j uses standard normals 144j to 144j + 143 of that generator's stream, one per site, and all six arms use those draws.
- Trial k's disorder takes numpy.random.default_rng(seed("disorder:" + str(k))), as above.
- Letter 0's test batch is drawn from numpy.random.default_rng(seed("check:grad")).
- No other seed is used. No registry seed is used, and 20261255–20261259 stay spent. The pilot's and the static readings' seeds came from other strings, and v1's from v1's hash. None is reused.

## Quenches and classes
**Quenches:**
- q0 at t = 120, the write pump's end;
- q1 to q10 at t = 120 + 1,200·m, for m = 1 to 10. q10 falls at t = 12,120, where the erase pump starts;
- qE at t = 12,240, the erase pump's end.

**How each quench runs.** It relaxes a copy with SHAPE_LIB's relax, at A0, under that row's own junctions. Nothing is released. The noisy run continues from the unquenched state. The quench's own crossings are labelled and logged separately from the run's.

**Classes.** Each quenched copy is classed by its set, in A0, against that row's own rests from letter 0. Unclassified is checked first, and a quench that is Unclassified gets no other class.
1. **X0:** set [9, 10, 141, 142], with E within 1e-9 of the row's own X0 rest.
2. **Ground:** set [], with E within 1e-9 of the row's own ground.
3. **Other:** anything else, reported with its set and E.
4. **Unclassified:** the quench hits its cap, or ends at index ≥ 1 or with a second zero mode.

## Score (named before the run)
The thresholds come from the question: each stage of a working cell is claimed to work every time. They are not taken from the pilot's counts. C and S are readings and are not scored.

**Exclusions.**
- A D trial whose draw fails letter 0 (its ground or X0 does not rest as named, or its T = 0 check lands otherwise) is left out of every D count and reported.
- In the write pair and the erase pair, a trial that is Unclassified at the scored quench, or marked unusable, in either arm is left out of that pair's counts and reported. The trials left are that pair's scored trials.
- In the hold, U's state never removes a trial from D's test. A trial whose U draw fails letter 0, or in which U is not X0 at q0, is left out of h only, and reported.

**The write, scored on the pair (D, DG) at q0.**
- w counts trials where D is X0 and DG is not, and w′ counts the reverse. n_w = w + w′.
- **The write is confirmed** if D is X0 at q0 in every scored trial, and w > w′ with a tail P(X ≥ w), X ~ Binomial(n_w, 1/2), below 0.01.

**The hold, scored as one paired test on (D, U).**
- **D's part.** D must be X0 at every quench from q1 to q10 in every trial where D is X0 at q0, whether or not that trial is in h's count. A trial leaves D's part only for D's own reasons: D is Unclassified at one of those quenches, or D is marked unusable.
- **h** counts the trials in D's part in which U was X0 at q0 and is not X0 at q10. A trial in which U is not X0 at q0, is Unclassified at q10, or is marked unusable is left out of h only, and reported.
- **The hold is confirmed** if D's part holds and h is at least 7.
- Because D keeps its bit in every trial of its part, no trial counts the other way. The paired tail is 2^-h, and h ≥ 7 puts it at 1/128 or below.

**The erase, scored on the pair (D, DX) at qE.**
- e counts trials where D is on the Ground and DX is not, and e′ counts the reverse. n_e = e + e′.
- **The erase is confirmed** if D is on the Ground at qE in every scored trial, and e > e′ with a tail P(X ≥ e), X ~ Binomial(n_e, 1/2), below 0.01.

**Verdicts:**
- **PASS:** the write, the hold and the erase are all confirmed, and no more than 5 trials are left out of the write pair, the erase pair or D's part of the hold, letter 0's exclusions included.
- **FAIL:**
  - a scored D trial misses a stage, each judged in its own pair:
    - in the write pair, it is not X0 at q0;
    - in D's part of the hold, it is not X0 at some quench from q1 to q10;
    - in the erase pair, it is not on the Ground at qE;
  - or the write or erase pair has n ≥ 10 and its control matches or beats its arm (w′ ≥ w, or e′ ≥ e).
- **INCONCLUSIVE:** anything else, when nothing has failed. That includes h below 7, where the hold test has too little power, and more than 5 trials left out of the write pair, the erase pair or D's part of the hold.
- **Successor, named now.** This design has no successor. After PASS, what comes next is a decision, not a file named here. After FAIL or INCONCLUSIVE, no next file is named.

## Letter 0: inputs and checks
Expected hashes:
```
drawing_card_v2.py                    9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SHAPE_LIB.py                          1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                    235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
PREDICTION_restore_noise.md           52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755
PREDICTION_tau_cell.md                8b4262709a0f20309f387d862e681990223e81cdfb1f15f466492a0841fb0494
PREDICTION_uniform_array.md (v1)      edc54bebb00c74fd68c259970ee23092e6ff3a7b0b1772d3c3134d76534a8407
STATIC_uniform_tau.out                8b792443331ec6036c88a78e47dfee55efc0de90eaa54ffb0cdd7beeff82a429
STATIC_uniform_disorder.out           11503c9977d8e270e565c3ba7d79f31dd7eb23dede06211f36a70f3a0e732e24
STATIC_centre_scan.out                fa363f9ae5cb731436d4c45ff10534a0e80f21ba955f731480bd8a9d0bf0bdd7
UNIFORM_KERNEL_CHECK.out              b7a7bc6e72a171e7a2abb3f749cd22ecf2a30a89c061f3670f235a06b58f391e
PILOT_uniform_array.out               e17c31f874f175d03519df0ed418ca736129b5a6727363debeab3395a1cf982f
GROUND_chiralA_H05.npy                file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                      buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)                   file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                                      buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
```
- **Hashes.** All of these are checked before anything runs. The desk also prints the hashes of its own τ-cell outcome file (expected 7dea26b43ce27fabb89bef9bb272ac6c104a311a803bfaa918b6bc206f4d84d5) and its v1 outcome file (expected 483ed657f3e56fbcd1c06ac8adcc97043084d5e836cb57efab850c41e0ece91a). SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **Settled starts.** Load the two arrays and relax each at the plain setting, then under each row's own junctions. Every start must hold its set at index 0 with one zero mode.
  - C must match within 1e-9: ground -1138.056800749073 with set []; X0 -1133.989965055457 with set [9, 10, 141, 142].
  - D, U and S: print every trial's ground and X0 energy to 12 decimals. A D trial that fails is left out as above; a U trial is left out of h only; an S trial is reported.
- **The draws.** Print the first three ξ and η of trial 0, each arm's clip count, and for every D and S trial the four centre junctions' J and τ (bonds 18, 20, 21 and 285).
- **Batched gradient and χ.**
  - The test batch is, for each of C, D, U and S, the trial-0 ground and X0 starts, each with four displaced copies: per-site normal displacements with standard deviation 0.1, from the check:grad generator.
  - The settings are A0, and the write and erase settings at a = π/2, π and 3π/2, each under that row's own junctions.
  - On every row, the batched gradient matches SHAPE_LIB's grad to 1e-9, and the batched χ equals SHAPE_LIB's chi exactly.
- **T = 0 check.**
  - Run all six arms with the noise off, as one batch, through the write pump, a hold of 1,200 units and the erase pump. In this check only, the hold is 1,200 units. Quench at the write's end, at the hold's end and at the erase's end.
  - The named result, for C and for every D, U and S trial: X0 after the write, with the write's labels netting to H(9,0) k=-1 and H(10,0) k=+1; X0 after the hold, with no labels; and the Ground after the erase, with the erase's labels netting to H(9,0) k=+1 and H(10,0) k=-1. No other bond is labelled in any phase. DG is on the Ground and DX is X0 at every quench, with no labels.
  - **The pair's two labels may fall at any steps of their pump:** in one MULTI step, in consecutive steps, or apart. Only the classes and the nets are matched. The steps of the two labels, and the gap between them, are readings.
  - **The file stops** if C misses, if a DG or DX row misses in a trial still in D's counts, or if more than 5 D trials are left out by letter 0 in all. A D, U or S trial that lands otherwise is handled as under Exclusions and Settled starts.
  - Crossing times are readings only. At this desk, C wrote at step 14097 (t 70.485) and erased at step 274014 (t 1370.070), each pair in one MULTI step. In v1's T = 0 check, the disordered rows' pairs fell up to 618 steps apart, and more than one step apart in every trial but one.
- **Seeds.** Print seed("trial:0"), seed("trial:1"), seed("disorder:0") and seed("check:grad"), and the first three normals of trial 0's noise stream.
- **A0 counter, scoped.**
  - Count every call made for χ, for sets and for crossing detection, and check that each one passes A0. Calls made for the gradient, the energy or the Hessian at a drive setting are not counted.
  - Print the count. The number of bad calls must be 0.
- **The script's SHA-256** is printed.

## Letter 1: the run
- All six arms, 50 trials each, run through the full schedule with the twelve quenches.
- Every χ change is labelled. At every quench, the χ-sum must hold for the run and, separately, for the quench: the χ change equals the sum of the labelled crossings' windings.
- A trial whose χ-sum fails is marked unusable and reported. It is not dropped.
- The scoped A0 counter runs throughout. Its bad count must be 0 at the end.

## Letter 2: code checks
- **Shared noise.** Trial k's first fine draw is identical across the six arms. Print it for k = 0 and 1.
- **Replay.** Rerun the write pump of arm D from the seeds, in the same batch shape as the run: the same rows, in the same order. Trial 0's unquenched state at q0 must match bit for bit; print its buffer hash.
- **Noise slots.** The run keeps the dt-step increments that trials 0 and 1 used over the first 5,000 dt steps.
  - Rebuild those increments from fresh generators seeded as above, drawing one fine step at a time: fine step j takes normals 144j to 144j + 143, each fine increment is sqrt(2T·dt_f)·ξ, and each dt step adds the sum of two.
  - They must equal the increments the run used, exactly, however the run drew them. Print the largest difference.
- **Draw replay.** Rebuild trial 0's and trial 49's J and τ for D, U and S from fresh disorder generators. They must equal the run's exactly.
- **dt reading (a reading, not a check).** Re-integrate trials 0–4 of D through q1 at dt_f on the same paths. Report their classes at q0 and q1 beside the dt = 0.005 ones. No per-trial tolerance is declared.

## Letter 3: score and priors
- The score above.

**Priors (no weight; each scored hit or miss):**
- **The same bit.** In every trial where D and DX are both X0 at q0, they have the same class at every quench from q1 to q10.
- **The junctions write nothing.** DG is on the Ground at every quench in every trial.
- **Nothing reaches a centre junction in the hold.** No label falls on bonds 18, 20, 21 or 285 during D's hold or DX's run, in any trial.
- **The pumps act through the wire pair.**
  - In every D and U pump that changes the set, the net labels sit on bonds 18 and 20 only.
  - A pump on an array already on the Ground changes no set, and leaves either no net label or one full turn of site (10,0): H(9,0) +1, H(10,0) -1, V(10,0) -1 and V(10,11) +1.
- **U's losses go to the ground.** No U quench is Other.
- **U's own write lands.** U is X0 at q0 in every trial whose U draw passes letter 0.
- **The clean array works.** C is X0 at every quench from q0 to q10 and on the Ground at qE, in every trial.
- **The stress array writes.** S is X0 at q0 in every trial whose S draw passes letter 0.

**Readings, not scored:**
- the class counts per arm at every quench;
- the trial lists behind w, h and e, and the trials left out of each count, with the reason;
- for each D, U or S trial that loses the bit, the first quench at which it was not X0, the net labels on bonds 18, 20, 21 and 285 since the quench before, and its four centre junctions' J and τ;
- for each D and S trial that loses the bit, the lowest validated climb of its own draw, from SHAPE_LIB's search with 12 modes, run after the score is printed;
- for each D, U, C and S trial, the first pump step at which its set was X0's;
- the labels per arm, counted by bond, sign and phase (write, hold or erase), with run and quench labels kept apart;
- every label on a centre junction in D, DG, DX, C or S, with its time, in the session log, and per arm the count of those that fall outside the pumps.

## What each answer means (named before the run)
- **PASS.** At T = 0.05, at site (10,0), on frustrated XY and chiral A, with every junction of transparency type, a stiffness spread of 0.05 and a transmission spread of 0.03 around 0.94, no parking term and a 120-unit ramp:
  - the array writes X0 from the ground;
  - it keeps the bit through 12,000 units in every trial where it was written, while the same stiffness draw at τ = 0.8 loses it;
  - and it erases the bit.

  Within that scope, an array built from one kind of high-transmission junction, with a declared stiffness spread and the measured transmission spread, writes, holds and erases under noise. Read is not part of this file. C and S say how the clean array and twice the stiffness spread fared, as readings.
- **FAIL, a stage misses.** At this noise, disorder and ramp, the named stage does not work every time. The missed trials' classes, labels, centre junctions and static climbs show what happened instead.
- **FAIL, a control matches its arm.** Given letter 0's T = 0 check, that would point to a fault in the run before it pointed to the physics.
- **INCONCLUSIVE.** Either the diffusive-equivalent array lost too few trials for the hold test to decide, or too many trials were left out. Both are reported.
- **Either way,** the counts and the eight priors are reported.

## Not this file
- No rate, lifetime, Arrhenius factor, survival curve or temperature scale, from any count or any time. No barrier is named.
- No other site, temperature, transparency, spread, ramp, trial count or hold length. Nothing is retuned after the hash.
- No defects (weak junctions), no capacitance and no inertia. No parking term on any bond. No σ. No sign-flipped (C-image) starts. No line 8. 308a1c02 stays unstepped.
- No read is added. The "No readout" rule stands: the pumps write and erase without reading the bit.
- Records and CANDIDATE.npy are not loaded.

Nothing is written until the hash is printed.
