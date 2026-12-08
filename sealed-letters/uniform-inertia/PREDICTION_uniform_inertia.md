# PREDICTION — the uniform array with inertia: write, hold and erase with junction disorder and capacitance

Ready for sealing. Grok hashes this file before the script's first step(), and that hash is both the seal and the root of every seed.

**Where this comes from.**
- Drafted Nov 6 at the user's request while v2 ran, and finished after v2's PASS. It is the second half of gate 2 in the positioning doc: disorder, then capacitance. Its priors were written at this desk, at the user's request.
- **v2's outcome: PASS** (the desk's OUTCOME_uniform_array_v2.md, feb2809b…96a3). v2's design stands.
- **Two changes from v2.**
  - **The cell's dynamics** gain a capacitance term, so every site follows the underdamped resistively and capacitively shunted junction equation, with a declared β_c.
  - **The control U** moves from τ = 0.8 to τ = 0.7. With inertia, τ = 0.8 loses its bit too seldom for the hold test to be sure of its power. This touches only the control, not the cell under test.
  - Everything else is v2's: the τ = 0.94 array, the 0.05 stiffness and 0.03 transmission spreads, the six arms, the write, the 12,000-unit hold, the erase, 50 trials at T = 0.05, the classes, the score, the corrected pair-matching window and the stop rule.
- **What the capacitance brings with it:** an Overshoot class, a short T = 0 inertia check at the top of letter 0, an inertial-step check and an equipartition check, and fresh seed names.
- **Desk work at this desk,** used only for the choice of β_c and of U's τ, as letter-0 anchors and as background for the priors: INERTIA_T0_CHECK.out, PILOT_uniform_inertia.out, PILOT_U_power.out, STATIC_U_tau.out, PILOT_U_tau.out and PILOT_write_crossings.out. Nothing in them is cited as a finding.

T = 0.05. The clock is running.

## Standing block
- This letter is written, saved and hashed before the script's first step(). The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No trial, arm or quench is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- This letter changes no standing-block item. Line 8 stays unstarted. 308a1c02 stays unstepped.
- Results are counts of trials in each class, per arm and per quench. No rate, lifetime, Arrhenius factor, survival curve or temperature scale is fitted or named, from any count or time.
- No barrier is named. Junctions are described by the bonds they sit on, their stiffness and their transparency, not by a height.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used for an energy.
- Records are not loaded.

## Code: what the script uses
**From the library.** The script imports one project file, SHAPE_LIB.py (1d412410…de75), checked by hash before anything runs, and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From it the script uses:
- the Setting class, built with per-bond arrays as Setting(name, J=J_b, tau=τ_b), and energy, grad, hess, index_zero, chi, dset, crossings, relax and search;
- relax for the quenches: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000;
- crossings for every label: each bond's crossing of ±π in the A0 frame, with lifting up through π as +1.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in full in the script header:**
- **The batched gradient kernel** of v2's build prompt, unchanged, checked at this desk on 250 rows (UNIFORM_KERNEL_CHECK.out). It must equal SHAPE_LIB's gradient on every row to 1e-9, and its χ must equal SHAPE_LIB's exactly (letter 0).
- **The inertial step** below.
- **The disorder draws,** the pumps and the schedule, as in v2.
- **The bookkeeping:** the shared noise, the quenches, the classes and the score, with the exact binomial tail computed by math.comb.
- **The scoped A0 counter.**

## Question
At T = 0.05, on v2's uniform array with junction disorder, give every site a capacitance so the dynamics become β_c φ̈ + φ̇ = -∇E + noise, with β_c = 2. Does the disordered array do all three of these?
- Write X0 from the ground at site (10,0).
- Keep the bit through a 12,000-unit hold in every trial, while the same stiffness draw with τ = 0.7 on every bond loses it.
- Erase it.

**What came before, used here only for the priors:**
- **v2,** the same design without inertia and with U at τ = 0.8 (OUTCOME_uniform_array_v2.md): PASS.
  - Write: w 50, w′ 0. Hold: D's part all 50, h 32. Erase: e 50, e′ 0. No trial was left out, and nothing was Other or Unclassified.
  - U lost the bit in 32 of 50 by q10: 12 through the wire pair and 20 through the vertical pair, and every loss went to the ground.
  - C kept X0 through q10 in 50 of 50. S lost it in 3 of 50 (trials 35, 47 and 30, first missed at q2, q3 and q6), each through a pair channel. Their draws' lowest static climbs were 0.365287531, 0.432763640 and 0.467358327.
  - All eight priors hit. In its T = 0 check, the disordered rows' pairs fell up to 729 steps apart, C's in one step.
- **The T = 0 write with inertia,** at this desk (INERTIA_T0_CHECK.out). With β_c = 0.1, 0.5, 1, 2, 3, 5 and 10, the clean array and four D-like, two U-like and two S-like draws all wrote, held and erased with the named classes and nets. In every pump each pair bond crossed π once, and no face reached |χ| = 3.
- **A pilot with inertia,** at this desk with its own seeds, 10 trials per arm to t = 2,520, at β_c = 2 (PILOT_uniform_inertia.out). The clean array, the 0.05 draw, the 0.10 draw and the 0.05 draw at τ = 0.8 were X0 at t = 120, 1,320 and 2,520 in 10 of 10, with no net label after the write and no Overshoot.
- **Crossings in a noisy write** (PILOT_write_crossings.out, 50 draws at D's spreads, the write pump only, on the same noise with and without inertia). Every write landed X0 either way. Without inertia, each pair bond crossed π about 145 times on average; at β_c = 2, between 1 and 11 times, 5.3 on average. No write crossed exactly once either way.
- **The power of the hold test, and the move to τ = 0.7.** All counts are on the 0.05 stiffness draw, with inertia at β_c = 2 unless stated.
  - **τ = 0.8, the earlier pilots** (PILOT_uniform_inertia.out, PILOT_U_power.out): it lost the bit in 2 of 20 trials by t = 2,520, and the 10 run on lost no more by t = 6,120. Without inertia, the same draws lost 4 of 10 by t = 6,120.
  - **The control pilot** (PILOT_U_tau.out, 20 trials per arm to t = 6,120, on shared noise and draws). Every arm wrote in 20 of 20. By t = 6,120, τ = 0.8 had lost the bit in 5 of 20, τ = 0.75 in 13 and τ = 0.7 in 18. The cell under test, D, kept it in 20 of 20.
  - At τ = 0.8's frequency in the earlier pilots, 50 trials would often give fewer than 7 losses. At τ = 0.7's, the hold test has room to spare.

## Scope
- **Chiral A only, at site (10,0) only.**
- **T = 0.05,** as in the earlier letters. The hop letters' σ = 0.05 is a different object and is not used.
- **The junctions, as in v2.** Every bond b has the energy J_b·U(θ_b; τ_b), with U(θ; τ) = -(4/τ) sqrt(1 - τ sin^2(θ/2)) and θ_b = φ_HD - φ_TL - A_b. There is no parking term on any bond, and A = A0 except where a pump runs.
- **The dynamics.** Every site obeys β_c φ̈ + φ̇ = -∇E(φ; A(t), J, τ) + sqrt(2T) ξ(t). This is the underdamped resistively and capacitively shunted junction equation in these units.
  - The damping is 1 per site, as in every earlier letter, so time keeps its unit, and β_c = 0 would give v2's dynamics back.
  - The capacitance is per site, to ground, and the same at every site. No capacitance between islands is modelled.
  - The damping also acts per site, to ground, not through the junctions' own shunts. Real arrays damp mainly through those shunts, so this model's β_c maps only roughly onto a junction's Stewart–McCumber parameter.
- **β_c = 2.** No measured β_c for Al/InAs junctions or arrays was found. The value is an estimate from published numbers, taken near the top of that estimate. It uses a junction's Stewart–McCumber parameter, β_c = 2π I_c R² C / Φ0, as the per-site value:
  - Lateral proximity junctions have an extremely small capacitance and are overdamped; their hysteresis comes from electron heating (Courtois et al., arXiv 0805.4524).
  - In an ungated Al/InAs chain, each cell has about 80 aF to ground, a junction capacitance the authors call vanishingly small, a Josephson inductance of 1.8 nH (so I_c ≈ 0.18 µA), and an R_N they estimate at 0.1–1.5 kΩ (Oh et al., arXiv 2601.10023). That gives β_c between about 0.0004 and 0.1.
  - In a top-gated square array of 1 µm islands under 40 nm of HfO2, with a single-island critical current near 0.5 µA (Bøttcher et al., arXiv 2212.08651), the gate capacitance is about 3.3–4.4 fF per island for a dielectric constant of 15–20. That constant is an assumption: the paper does not give it, and an earlier paper on the same platform uses an effective value near 15 (arXiv 1711.01451). With I_cR_N up to 275 µV, the top of the chain's estimate, β_c reaches about 1.5–2.
  - So β_c = 2 is near the top of those estimates. An ungated planar array would sit near 0.1 or below, where inertia changes little.
- **Why τ = 0.94, the spreads and no defects:** as in v2, unchanged.
- **Why U has τ = 0.7 (v2's U had 0.8).** With inertia, τ = 0.8 lost the bit too seldom for the hold test to be sure of its power; τ = 0.7 wrote in 20 of 20 and lost the bit in 18 of 20 by t = 6,120 (PILOT_U_tau.out).
  - At τ = 0.7 on every bond, the ground and X0 both rest at index 0 with one zero mode. The lowest validated climb from X0 is 0.371625009, below the unlocked card's 0.427165109 (STATIC_U_tau.out).
  - With inertia at β_c = 2, its T = 0 write, hold and erase land as named, on the clean array and on three 0.05 stiffness draws.
  - U is no longer the diffusive-equivalent array of v2. It is a lower-transmission control, below that equivalent (τ ≈ 0.80).
- **Step margins.** With λ_max ≤ 12 as in v2, the inertial step has dt/β_c = 0.0025 and dt·sqrt(λ_max/β_c) ≤ 0.0123. Both are far inside the semi-implicit Euler's stable range, which ends at 2.
- **One ramp,** T_ramp = 120, as in the earlier letters.

## The disorder draws
- Trial k, for k = 0 to 49, takes its own generator, numpy.random.default_rng(seed("inertia-draw:" + str(k))). It draws ξ = standard_normal(288) and then η = standard_normal(288), in that order, indexed by bond.
- **D, DG and DX:** J_b = 1 + 0.05 ξ_b, clipped to [0.5, 1.5]; τ_b = 0.94 + 0.03 η_b, clipped to [0.80, 0.99].
- **S:** J_b = 1 + 0.10 ξ_b, clipped to [0.5, 1.5]; τ_b as for D.
- **U:** J_b as for D; τ_b = 0.70 on every bond.
- **C:** J_b = 1 and τ_b = 0.94 on every bond.
- The draws are hardware: fixed for the whole trial, the same in every phase. The number of clipped values is printed per arm. About 5% of transmissions clip at 0.99.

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
- β_c φ̈ + φ̇ = -∇E(φ; A(t), J, τ) + sqrt(2T) ξ(t), with β_c = 2, T = 0.05 and dt = 0.005.
- **The inertial step,** semi-implicit Euler, for each dt step n:
  - v ← v + (dt/β_c)·(-v - ∇E(φ; A_n, J, τ)) + x_n/β_c;
  - φ ← φ + dt·v.
- x_n is v2's increment: the sum of two consecutive fine increments sqrt(2T·dt_f)·ξ at dt_f = 0.0025, drawn exactly as in v2.
- Every row starts at rest, v = 0, on its settled start.
- χ, sets and crossings use A0 at every step. A row whose χ changes in a step is labelled with crossings between its positions before and after the step. A step with more than one crossing is flagged MULTI.

## Arms, on shared noise
Each arm runs 50 trials from its settled start in letter 0. Trial k in every arm sees the same Brownian path, and in D, DG, DX, U and S the same disorder draw ξ, η.
- **D, the disordered array:** starts on its own ground. Write pump, hold, erase pump.
- **U, the lower-transmission control:** the same schedule and D's stiffness draw, with τ = 0.7 on every bond.
- **DG:** D's draw, starting on D's ground, with no pumps.
- **DX:** D's draw, starting on D's X0, with no pumps.
- **C, the clean array (a reading):** the same schedule, with J = 1 and τ = 0.94 on every bond.
- **S, the stress array (a reading):** the same schedule, with twice D's stiffness spread.

## Seeds
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- **The seeds, by exact label.** None of these labels appears in any earlier letter.
  - Trial k's noise, for k = 0 to 49: "inertia-noise:0", "inertia-noise:1", …, "inertia-noise:49". Trial k takes numpy.random.default_rng(seed("inertia-noise:" + str(k))). Fine step j uses standard normals 144j to 144j + 143 of that stream, one per site, and all six arms use those draws.
  - Trial k's junction draw, for k = 0 to 49: "inertia-draw:0", "inertia-draw:1", …, "inertia-draw:49", used as in The disorder draws.
  - Letter 0's test batch: "inertia-check:grad".
- **Use only these seeds; no other seed may be used.** No registry seed is used, and 20261255–20261259 stay spent. The seeds of v1, v2, the pilots and the static readings are not reused.

## Quenches and classes
**Quenches:**
- q0 at t = 120, the write pump's end;
- q1 to q10 at t = 120 + 1,200·m, for m = 1 to 10. q10 falls at t = 12,120, where the erase pump starts;
- qE at t = 12,240, the erase pump's end.

**How each quench runs.** It relaxes a copy of the positions with SHAPE_LIB's relax, at A0, under that row's own junctions. The velocities are not part of the quench. Nothing is released. The noisy run continues from the unquenched positions and velocities. The quench's own crossings are labelled and logged separately from the run's.

**Classes.** Each quenched copy is classed against that row's own rests from letter 0. Unclassified is checked first and Overshoot second; a quench in either gets no other class.
1. **Unclassified:** the quench hits its cap, or ends at index ≥ 1 or with a second zero mode.
2. **Overshoot:** the quenched copy has a face with |χ| ≥ 3 (a double vortex), or the run's net labels on bond 18 or on bond 20 since the previous quench reach 2 or more in size, so that the pair slipped twice the same way. For q0, "since the previous quench" means since t = 0.
3. **X0:** set [9, 10, 141, 142], with E within 1e-9 of the row's own X0 rest.
4. **Ground:** set [], with E within 1e-9 of the row's own ground.
5. **Other:** anything else, reported with its set and E.

## Score (named before the run)
The thresholds come from the question: each stage of a working cell is claimed to work every time. They are not taken from any pilot's counts. C and S are readings and are not scored. The score is v2's, word for word, with one addition: **an Overshoot is a miss wherever D must be X0 or on the Ground.**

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
PREDICTION_uniform_array_v2.md        78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9
UNIFORM_KERNEL_CHECK.out              b7a7bc6e72a171e7a2abb3f749cd22ecf2a30a89c061f3670f235a06b58f391e
INERTIA_T0_CHECK.out                  7eeff67b16a54f7bae75b580b4e4075e31d36b3f885164864d83d8040a8c1261
PILOT_uniform_inertia.out             4ad51153635e53249b4b0275bad9a4068b62fc616caabb86a5e3845b50deab38
PILOT_U_power.out                     a1d663507661bf8817b33cec2c66d65b0e46a86044cca0d93de7dc0604cf58b3
STATIC_U_tau.out                      92a5b6de3d88aea163e5e07acd15be0fe9b8cdbbe392751fe5c3d257cb3aef3b
PILOT_U_tau.out                       85e4b0a01f21980b1d32bbaff796d8f7660b9914beaab77a77fb216e04596db2
PILOT_write_crossings.out             31e7db1ef75da748a1f83e6f2cd502874f4d71a8de1a82e0bdb452cf987c9fea
GROUND_chiralA_H05.npy                file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                      buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)                   file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                                      buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
```
- **Hashes.** All of these are checked before anything runs. The desk also prints the hash of its own v2 outcome file (expected feb2809b04dd9c50dee5a53e440ea09e1ebec42f019054247a5d4df0f37896a3). SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **The inertia check, first (T = 0, short).** Before any other check runs, settle C's start as under Settled starts, then run C alone with the noise off, from rest, under the inertial step at β_c = 2: the write pump, 120 units at A0, and the erase pump. Quench at each of the three ends.
  - The named result: X0 after the write and after the hold, and the Ground after the erase. The write's labels net to H(9,0) k=-1 and H(10,0) k=+1, and the erase's to H(9,0) k=+1 and H(10,0) k=-1, at any steps of their pump. No other bond is labelled, and no quench is an Overshoot.
  - **If C misses, the file stops here.**
  - Print the steps of the four pair labels and C's largest |v| in each phase.
- **Settled starts.** Load the two arrays and relax each at the plain setting, then under each row's own junctions. Every start must hold its set at index 0 with one zero mode, and every row starts at rest.
  - C must match within 1e-9: ground -1138.056800749073 with set []; X0 -1133.989965055457 with set [9, 10, 141, 142].
  - D, U and S: print every trial's ground and X0 energy to 12 decimals. A D trial that fails is left out as above; a U trial is left out of h only; an S trial is reported.
- **The draws.** Print the first three ξ and η of trial 0, each arm's clip count, and for every D and S trial the four centre junctions' J and τ (bonds 18, 20, 21 and 285).
- **Batched gradient and χ.**
  - The test batch is, for each of C, D, U and S, the trial-0 ground and X0 starts, each with four displaced copies: per-site normal displacements with standard deviation 0.1, from the inertia-check:grad generator.
  - The settings are A0, and the write and erase settings at a = π/2, π and 3π/2, each under that row's own junctions.
  - On every row, the batched gradient matches SHAPE_LIB's grad to 1e-9, and the batched χ equals SHAPE_LIB's chi exactly.
- **The inertial step.** On the same test batch, with velocities drawn from the same generator (standard deviation 0.1), one batched inertial step with the noise off must equal the same step written row by row with SHAPE_LIB's grad, to 1e-12, in both v and φ.
- **T = 0 check,** v2's, under the inertial step.
  - Run all six arms with the noise off, from rest, as one batch, through the write pump, a hold of 1,200 units and the erase pump. In this check only, the hold is 1,200 units. Quench at the write's end, at the hold's end and at the erase's end.
  - The named result, for C and for every D, U and S trial: X0 after the write, with the write's labels netting to H(9,0) k=-1 and H(10,0) k=+1; X0 after the hold, with no labels; and the Ground after the erase, with the erase's labels netting to H(9,0) k=+1 and H(10,0) k=-1. No other bond is labelled in any phase, and no quench is an Overshoot. DG is on the Ground and DX is X0 at every quench, with no labels.
  - **The pair's two labels may fall at any steps of their pump:** in one MULTI step, in consecutive steps, or apart. Only the classes and the nets are matched. The steps of the two labels, and the gap between them, are readings.
  - **The file stops** if C misses, if a DG or DX row misses in a trial still in D's counts, or if more than 5 D trials are left out by letter 0 in all. A D, U or S trial that lands otherwise is handled as under Exclusions and Settled starts.
  - Crossing times are readings only.
- **Seeds.** Print seed("inertia-noise:0"), seed("inertia-noise:1"), seed("inertia-draw:0") and seed("inertia-check:grad"), and the first three normals of trial 0's noise stream.
- **A0 counter, scoped.**
  - Count every call made for χ, for sets and for crossing detection, and check that each one passes A0. Calls made for the gradient, the energy or the Hessian at a drive setting are not counted.
  - Print the count, even if letter 0 stops. The number of bad calls must be 0.
- **The script's SHA-256** is printed.

## Letter 1: the run
- All six arms, 50 trials each, run from rest through the full schedule with the twelve quenches.
- Every χ change is labelled. At every quench, the χ-sum must hold for the run and, separately, for the quench: the χ change equals the sum of the labelled crossings' windings.
- A trial whose χ-sum fails is marked unusable and reported. It is not dropped.
- The scoped A0 counter runs throughout. Its bad count must be 0 at the end.

## Letter 2: code checks
- **Shared noise.** Trial k's first fine draw is identical across the six arms. Print it for k = 0 and 1.
- **Replay.** Rerun the write pump of arm D from the seeds, in the same batch shape as the run: the same rows, in the same order. Trial 0's unquenched positions and velocities at q0 must match bit for bit; print their buffer hashes.
- **Noise slots.** The run keeps the dt-step increments that trials 0 and 1 used over the first 5,000 dt steps.
  - Rebuild those increments from fresh generators seeded as above, drawing one fine step at a time: fine step j takes normals 144j to 144j + 143, each fine increment is sqrt(2T·dt_f)·ξ, and each dt step adds the sum of two.
  - They must equal the increments the run used, exactly, however the run drew them. Print the largest difference.
- **Draw replay.** Rebuild trial 0's and trial 49's J and τ for D, U and S from fresh disorder generators. They must equal the run's exactly.
- **Equipartition.** At every quench from q1 to q10, take the mean of β_c·v² over every site of DG's 50 rows, using the unquenched velocities. The mean of those ten values must lie within 2% of T. Print all ten and their mean.
- **dt reading (a reading, not a check).** Re-integrate trials 0–4 of D through q1 at dt_f on the same paths, with the inertial step at dt_f. Report their classes at q0 and q1 beside the dt = 0.005 ones. No per-trial tolerance is declared.

## Letter 3: score and priors
- The score above.

**Priors (no weight; each scored hit or miss):**
- **The same bit.** In every trial where D and DX are both X0 at q0, they have the same class at every quench from q1 to q10.
- **The junctions write nothing.** DG is on the Ground at every quench in every trial.
- **Nothing reaches a centre junction in the hold.** No label falls on bonds 18, 20, 21 or 285 during D's hold or DX's run, in any trial.
- **The pumps act through the wire pair.**
  - In every D and U pump that changes the set, the net labels sit on bonds 18 and 20 only.
  - A pump on an array already on the Ground changes no set, and leaves either no net label or one full turn of site (10,0): H(9,0) +1, H(10,0) -1, V(10,0) -1 and V(10,11) +1.
- **No Overshoot anywhere.** No quench in any arm is an Overshoot.
- **Inertia carries the pumps through.** In every D write and erase, each pair bond crosses π fewer than 20 times.
- **U's own write lands.** U is X0 at q0 in every trial whose U draw passes letter 0.
- **U loses widely.** U is not X0 at q10 in at least 40 of the trials in which it was X0 at q0.
- **U's losses go to the ground.** No U quench is Other or Overshoot.
- **The clean array works.** C is X0 at every quench from q0 to q10 and on the Ground at qE, in every trial.
- **The stress array writes.** S is X0 at q0 in every trial whose S draw passes letter 0.
- **Inertia does not make the stress array worse.** S is X0 at q10 in at least 47 of the trials in which it was X0 at q0.
- **The step size does not matter.** Trials 0–4 of D have the same classes at q0 and q1 at dt and at dt_f.

**Readings, not scored:**
- the class counts per arm at every quench, Overshoot included;
- the trial lists behind w, h and e, and the trials left out of each count, with the reason;
- for each D, U or S trial that loses the bit, the first quench at which it was not X0, its class there, the net labels on bonds 18, 20, 21 and 285 since the quench before, and its four centre junctions' J and τ;
- for each D and S trial that loses the bit, the lowest validated climb of its own draw, from SHAPE_LIB's search with 12 modes, run after the score is printed;
- for each D, U, C and S trial, the first pump step at which its set was X0's;
- for each pump in D, U, C and S, the number of crossings of each pair bond. At T = 0 each crossed once; under noise a bond also crosses back and forth near π, so a count above one is not by itself an overshoot;
- the labels per arm, counted by bond, sign and phase (write, hold or erase), with run and quench labels kept apart;
- every label on a centre junction in D, DG, DX, C or S, with its time, in the session log, and per arm the count of those that fall outside the pumps.

## What each answer means (named before the run)
- **PASS.** At T = 0.05, at site (10,0), on frustrated XY and chiral A, with every junction of transparency type, a stiffness spread of 0.05 and a transmission spread of 0.03 around 0.94, a capacitance per site giving β_c = 2, no parking term and a 120-unit ramp:
  - the array writes X0 from the ground;
  - it keeps the bit through 12,000 units in every trial where it was written, while the same stiffness draw at τ = 0.7 loses it;
  - and it erases the bit.

  Within that scope, a per-site inertia of β_c = 2, near the top of the published estimates, does not break the cell in this model. Read is not part of this file. C and S say how the clean array and twice the stiffness spread fared, as readings.
- **FAIL, a stage misses.** At this noise, disorder, capacitance and ramp, the named stage does not work every time. The missed trials' classes, labels, centre junctions and static climbs show what happened instead. A miss that is an Overshoot means inertia carried the phase past the named landing.
- **FAIL, a control matches its arm.** Given letter 0's T = 0 checks, that would point to a fault in the run before it pointed to the physics.
- **INCONCLUSIVE.** Either the τ = 0.7 control lost too few trials for the hold test to decide, or too many trials were left out. Both are reported.
- **Either way,** the counts and the priors are reported.

## Not this file
- No rate, lifetime, Arrhenius factor, survival curve or temperature scale, from any count or any time. No barrier is named.
- No other site, temperature, transparency, spread, β_c, damping, ramp, trial count or hold length. Nothing is retuned after the hash.
- No capacitance between islands and no damping through the junctions' shunts. No quantum phase fluctuations: the capacitance enters only classically.
- No defects (weak junctions). No parking term on any bond. No σ. No sign-flipped (C-image) starts. No line 8. 308a1c02 stays unstepped.
- No read is added. The "No readout" rule stands: the pumps write and erase without reading the bit.
- Records and CANDIDATE.npy are not loaded.

Nothing is written until the hash is printed.
