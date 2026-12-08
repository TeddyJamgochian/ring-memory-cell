# PREDICTION — the uniform array under noise with a flux read: write, read, hold, read, erase, read

Ready for sealing. Grok hashes this file before the script's first step(), and that hash is both the seal and the root of every seed.

**Where this comes from.**
- **Base.** The sealed v2 letter (PREDICTION_uniform_array_v2.md, 78664457…4bc9) passed on Nov 6: write, hold and erase 50 of 50 each, with the τ = 0.8 control losing the bit in 32 of 50. The desk's outcome is feb2809b…96a3. The inertia letter (ee391a89…0417; outcome 2a475e71…7559) passed again with β_c = 2. v2's letter said: "Read is not part of this file."
- **The exploration.** An unsealed read exploration on v2's array ran on Nov 7.
  - Its numbers were fixed and hashed before any run: CRITERIA_read_explore.md, af6fb3fe…8a1e.
  - Its report is READ_EXPLORE_REPORT.md, 8b3c871c…97f3.
  - Of eleven probes, only the flux read of one centre face passed all four numbers.
  - A review of that report agreed with this design and with fixing the call at zero in advance. Its two limits are carried under Scope, What each answer means and Not this file: in hardware the detector, not the cell, is the limit, and a pickup must be one face in size. The report's rule that no read runs during a pump is kept as written.
- **Desk checks for this letter.** Nothing in them is cited as a finding. Their numbers are letter-0 anchors and priors only.
  - STATIC_read_flux.out: the read's quantity at rest in every arm, and one read at T = 0 at four back-actions.
  - PILOT_read.out: this design at 10 trials per arm.
- **One change from v2:** the read is added. The junctions, draws, dynamics, noise, pumps, hold, arms and v2's score are as in v2. This file's new hash gives new seeds, so new draws and new noise.

T = 0.05. The clock is running.

## Standing block
- This letter is written, saved and hashed before the script's first step(). The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No trial, arm, quench or read is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- This letter changes no standing-block item. Line 8 stays unstarted. 308a1c02 stays unstepped.
- Results are counts of trials, quenches and reads in each class, per arm. No rate, lifetime, Arrhenius factor, survival curve, temperature scale or error probability is fitted or named, from any count, time or signal.
- No barrier is named. Junctions are described by the bonds they sit on, their stiffness and their transparency, not by a height.
- Energies and read signals are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- Records are not loaded.

## Code: what the script uses
**From the library.** As in v2. The script imports one project file, SHAPE_LIB.py (1d412410…de75), checked by hash before anything runs and used unchanged. SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS. From it the script uses:
- the Setting class, built with per-bond arrays as Setting(name, J=J_b, tau=τ_b), and energy, grad, hess, index_zero, chi, dset, crossings, relax and search;
- relax for the quenches: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000;
- crossings for every label: each bond's crossing of ±π in the A0 frame, with lifting up through π as +1.

**Imports.** numpy, hashlib and math, with versions printed. SciPy is not imported.

**New code, declared and listed in full in the script header:**
- **v2's code, unchanged:** the batched step kernel, the disorder draws, the pumps, the noisy integrator, the bookkeeping and the scoped A0 counter.
- **The read** below: its drive on face 10's four bonds, its quantity m_10, its signal and its call. It is checked in letter 0 against a row-by-row reference.
- **The read schedule and the added quenches** below.
- **The read's score** below.

## Question
At T = 0.05, on v2's array, a flux read of face 10 is added. It is observed only. Its call is fixed now: a signal below zero reads X0, a signal above zero reads the ground. Do all of these hold?
- **After the write,** the read says X0.
- **Through the hold,** read ten times, D's bit is read as X0 every time, and U's lost bits are read as the ground.
- **After the erase,** the read says the ground.
- **On held bits,** 50 reads in a row change nothing.
- **Agreement:** every scored read in every arm agrees with the quenched state.
- **v2's three stages** still pass with the reads in place.

**What came before, used here only for the priors:**
- **The exploration** (B5 in its report: face 10, δ = 0.3, 20 draws per state at v2's spreads, 50 reads each):
  - 0 of 2,000 reads fell on the wrong side of zero;
  - X0 reads ran from −0.817 to −0.693, and ground reads from +0.656 to +0.711;
  - all 20 draws kept their state in both states;
  - with inertia (β_c = 2), the same: 0 of 2,000, and all kept.
- **At rest** (STATIC_read_flux.out, 50 draws per arm), m_10 at A0 flips sign in every draw of every arm:

  | Arm | X0 | Ground |
  |---|---|---|
  | C | −0.6971 | +0.7615 |
  | D | −0.772 to −0.648 | +0.719 to +0.816 |
  | U (τ = 0.8) | −0.729 to −0.595 | +0.709 to +0.806 |
  | S | −0.839 to −0.569 | +0.671 to +0.868 |

- **One read at T = 0** (the same file), from rest, on C, four D draws, two U draws and two S draws:
  - at δ = 0.3, every rest came back to itself, X0 and ground alike;
  - at δ = 1.0, one U draw's X0 went to the ground;
  - at δ = 2.0, one D draw's X0 and the other U draw's X0 went to the ground;
  - at δ = 3.0, three more X0 rests went to the ground (two D, one S), while C's, one D's and one S's held;
  - no ground start moved at any δ up to 3.
- **The pilot** (PILOT_read.out: this design at 10 trials per arm, on its own seeds):
  - 1,699 reads were scored, and none fell on the wrong side of zero.
  - One U read straddled a loss and was not scored: trial 1's R1, X0 at its start and the ground at its end, with signal −0.554.
  - D was X0 at every quench through q10 and on the ground at qE and rE, in 10 of 10. C did the same.
  - DG and DX kept their states at every quench, through the 50-read train.
  - U lost the bit in 6 of 10 by q10, all to the ground. S lost it in 1 of 10, between q5 and p6, by the vertical pair.
  - The only labels during reads fell in U's straddling read.

  | Arm | Scored X0 reads | Scored ground reads |
  |---|---|---|
  | D | 110, from −0.781 to −0.683 | 10, from +0.650 to +0.706 |
  | U | 67, from −0.721 to −0.579 | 52, from +0.641 to +0.696 |
  | DG | none | 610, from +0.647 to +0.709 |
  | DX | 610, from −0.786 to −0.646 | none |
  | C | 110, from −0.768 to −0.734 | 10, from +0.688 to +0.690 |
  | S | 105, from −0.783 to −0.585 | 15, from +0.606 to +0.719 |

## Scope
- **As in v2:**
  - chiral A at site (10,0) only, at T = 0.05;
  - the junctions J_b·U(θ_b; τ_b), with θ_b = φ_HD − φ_TL − A_b;
  - τ = 0.94 with v2's spreads;
  - U at τ = 0.8, C clean and S at twice the stiffness spread;
  - no defects and no parking term;
  - one ramp, T_ramp = 120.
- **The read is new.**
  - Face 10 only, with back-action δ = 0.3 and the call fixed at zero. No threshold is fitted.
  - Face 10 is the face the exploration tested in a read. It is bounded by H(10,0), V(10,0), V(11,0) and H(10,1). Two of those, H(10,0) and V(10,0), are centre junctions, and H(10,0) is a pump bond.
- **Why δ = 0.3.** Any real pickup couples back to the cell. 0.3 is the larger of the two back-actions the exploration tried, and it passed there with and without inertia. At T = 0 it moved no rest in the desk's check. δ = 1.0 moved one U draw's X0 there.
- **Why no read runs during a pump.** The read's back-action lands on H(10,0), a pump bond. A read during a pump would add to the pump's own drive on that bond.
- **Why U keeps τ = 0.8.** It is v2's control, so v2's hold test keeps its power. U's losses also give the read real changes of state to call.
- **Euler margin.** The read shifts A only, so a junction's largest curvature is still J_b ≤ 1.5. The margin is v2's: dt·λ_max ≤ 0.06, a margin of 33.
- **What the model leaves out, and this file does not test:**
  - **The detector.** The read is the model's own current, read perfectly. In the exploration, one read's spread within a draw was about 0.005 against a contrast of 1.44. Detector noise, coupling inductance and bandwidth are not modelled, so in hardware the detector, not the cell, decides whether this read works.
  - **The pickup's size.** The four centre faces carry a checkerboard of currents that cancel in sum. In the exploration, their sum ran from −0.005 to +0.004 in X0 and −0.044 to +0.055 on the ground, against about 0.7 for one face. A loop over the whole bit would read near zero in both states. A real pickup must resolve one face, or be a gradiometer matched to the checkerboard, which has not been run.

## The disorder draws
As in v2:
- Trial k, for k = 0 to 49, takes its own generator, numpy.random.default_rng(seed("disorder:" + str(k))). It draws ξ = standard_normal(288) and then η = standard_normal(288), in that order, indexed by bond.
- **D, DG and DX:** J_b = 1 + 0.05 ξ_b, clipped to [0.5, 1.5]; τ_b = 0.94 + 0.03 η_b, clipped to [0.80, 0.99].
- **S:** J_b = 1 + 0.10 ξ_b, clipped to [0.5, 1.5]; τ_b as for D.
- **U:** J_b as for D; τ_b = 0.80 on every bond.
- **C:** J_b = 1 and τ_b = 0.94 on every bond.
- The draws are hardware: fixed for the whole trial, the same in every phase. The number of clipped values is printed per arm.

## The read
**One read is 4,400 steps (22 units).** Its steps are numbered i = 0 to 4,399, and its drive level is:

| Steps | Part | s_i |
|---|---|---|
| i < 2,000 | baseline, 10 units | 0 |
| 2,000 ≤ i < 2,200 | ramp up, 1 unit | (i − 2,000)/200 |
| 2,200 ≤ i < 4,200 | hold, 10 units | 1 |
| 4,200 ≤ i < 4,400 | ramp down, 1 unit | 1 − (i − 4,200)/200 |

- **The drive.** At step i, face 10's four bonds take A_b = A0_b + (δ/4)·FM[b,10]·s_i, with δ = 0.3:
  - bond 20, H(10,0), FM = +1;
  - bond 21, V(10,0), FM = −1;
  - bond 23, V(11,0), FM = +1;
  - bond 44, H(10,1), FM = −1.

  Every other bond stays at A0. The step after a read's last step is at A0.
- **The quantity.** After step i, on the state that step produced and under that step's A:
  - m_10 = (1/4) Σ_b FM[b,10]·J_b·U′(θ_b; τ_b), over face 10's four bonds;
  - θ_b = φ_HD − φ_TL − A_b;
  - U′(θ; τ) = sin θ / sqrt(1 − τ sin²(θ/2)).
- **The signal** is the mean of m_10 over the hold, steps i = 2,200 to 4,199.
- **The call, fixed now.** A signal below 0 reads X0. A signal above 0 reads Ground. A signal of exactly 0 is a miss.
- **Observed only.** No pump, quench, schedule or score input depends on any read's signal during the run. The pumps still write and erase without reading the bit.
- This is the exploration's B5 read exactly: the same face, δ, durations, quantity and signal (READ_EXPLORE_DYNAMIC.py, d9b58d58…3f14). Its call at zero is new, fixed here in advance in place of a fitted threshold.

## The schedule
The write pump and the erase pump are as in v2.

| Phase | Time | D, U, C and S | DG and DX |
|---|---|---|---|
| write | 0 to 120 | write pump | A0 |
| read R0 | 120 to 142 | read | read 1 of the train |
| train | 142 to 1,220 | A0 | reads 2 to 50, back to back |
| hold | 1,220 to 12,120 | A0, with reads R1 to R10 | A0, with reads R1 to R10 |
| erase | 12,120 to 12,240 | erase pump | A0 |
| read RE | 12,240 to 12,262 | read | read |

- **R1 to R10.** Read R_m (m = 1 to 10) takes the 22 units that end at v2's quench q_m: t = 98 + 1,200m to 120 + 1,200m, which is steps 19,600 + 240,000m to 23,999 + 240,000m.
- **The train.** In DG and DX, read j (j = 1 to 50) takes steps 24,000 + 4,400(j − 1) to 28,399 + 4,400(j − 1).
- **R0 and RE.** R0 takes steps 24,000 to 28,399, and RE steps 2,448,000 to 2,452,399.
- **No read overlaps a pump.** R0 starts when the write pump ends, R10 ends when the erase pump starts, and RE starts when the erase pump ends.
- **The run ends at t = 12,262,** step 2,452,400: 22 units after v2's.
- No arm's junctions change at any time.

## Dynamics
As in v2:
- dφ = −∇E(φ; A(t), J, τ) dt + sqrt(2T dt) ξ, integrated by Euler–Maruyama with every site free.
- T = 0.05 and dt = 0.005.
- Increments are drawn at dt_f = 0.0025. Each fine increment is sqrt(2T·dt_f)·ξ, and each dt step adds the sum of two consecutive fine increments.
- χ, sets and crossings use A0 at every step, during pumps and reads alike. A row whose χ changes in a step is labelled with crossings between its state before and after the step. A step with more than one crossing is flagged MULTI.

## Arms, on shared noise
Each arm runs 50 trials from its settled start in letter 0. Trial k in every arm sees the same Brownian path, and in D, DG, DX, U and S the same disorder draw ξ, η.

| Arm | Draw | Start | Schedule |
|---|---|---|---|
| **D**, the disordered array | its own | its ground | write, R0, hold with R1–R10, erase, RE |
| **U**, the diffusive-equivalent array | D's stiffness, τ = 0.8 on every bond | its ground | as D |
| **DG** | D's | D's ground | no pumps; the train, R1–R10 and RE |
| **DX** | D's | D's X0 | as DG |
| **C**, the clean array (a reading in v2's score) | J = 1, τ = 0.94 | its ground | as D |
| **S**, the stress array (a reading in v2's score) | twice D's stiffness spread | its ground | as D |

## Seeds
As in v2:
- HASH is this file's SHA-256, in lowercase hex.
- seed(label) = int(sha256(HASH + ":" + label).hexdigest()[:16], 16).
- **Noise.** Trial k takes its own generator, numpy.random.default_rng(seed("trial:" + str(k))). Fine step j uses standard normals 144j to 144j + 143 of that generator's stream, one per site, and all six arms use those draws.
- **Disorder.** Trial k takes numpy.random.default_rng(seed("disorder:" + str(k))), as above.
- **Test batch.** Letter 0's test batch is drawn from numpy.random.default_rng(seed("check:grad")).
- **The read draws no random numbers.**
- **No other seed is used.**
  - No registry seed is used, and 20261255–20261259 stay spent.
  - The exploration's "read-explore:" labels and the desk checks' READ_PILOT string are not reused, nor any earlier letter's hash.

## Quenches and classes
**Quenches,** in steps (the quench follows the step with n + 1 equal to):

| Quench | n + 1 | t | Where |
|---|---|---|---|
| q0 | 24,000 | 120 | the write pump's end; R0's start |
| r0 | 28,400 | 142 | R0's end |
| rT | 244,000 | 1,220 | the train's end in DG and DX (taken in every arm) |
| p_m (m = 1 to 10) | 19,600 + 240,000m | 98 + 1,200m | R_m's start |
| q_m (m = 1 to 10) | 24,000 + 240,000m | 120 + 1,200m | R_m's end, as v2's q1 to q10 |
| qE | 2,448,000 | 12,240 | the erase pump's end; RE's start |
| rE | 2,452,400 | 12,262 | RE's end |

That is 25 quenches per row. Each read has a quench at its start and at its end:
- R0 has q0 and r0;
- R_m has p_m and q_m;
- RE has qE and rE;
- the train in DG and DX, as one block, has q0 and rT.

**How each quench runs.** As in v2. It relaxes a copy with SHAPE_LIB's relax, at A0, under that row's own junctions. Nothing is released, and the noisy run continues from the unquenched state. The quench's own crossings are labelled and logged separately from the run's.

**Classes.** As in v2. Each quenched copy is classed by its set, in A0, against that row's own rests from letter 0. Unclassified is checked first, and a quench that is Unclassified gets no other class.
1. **X0:** set [9, 10, 141, 142], with E within 1e-9 of the row's own X0 rest.
2. **Ground:** set [], with E within 1e-9 of the row's own ground.
3. **Other:** anything else, reported with its set and E.
4. **Unclassified:** the quench hits its cap, or ends at index ≥ 1 or with a second zero mode.

## Score (named before the run)
The thresholds come from the question: each stage of a working cell, and each read, is claimed to work every time. They are not taken from the exploration's or the pilot's counts.

### Part 1: v2's score, unchanged
Copied from PREDICTION_uniform_array_v2.md's Score, with nothing changed. C and S are readings in Part 1 and are not scored there. The added quenches (r0, rT, p1 to p10, rE) do not enter Part 1. In the exclusions below, a T = 0 check that "lands otherwise" means its classes or nets; a T = 0 read that miscalls counts in Part 2 only.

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

**Part 1's verdict, as v2's:**
- **Part 1 passes** if the write, the hold and the erase are all confirmed, and no more than 5 trials are left out of the write pair, the erase pair or D's part of the hold, letter 0's exclusions included.
- **Part 1 fails** if either of these happens:
  - a scored D trial misses a stage, each judged in its own pair: in the write pair, it is not X0 at q0; in D's part of the hold, it is not X0 at some quench from q1 to q10; in the erase pair, it is not on the Ground at qE;
  - the write or erase pair has n ≥ 10 and its control matches or beats its arm (w′ ≥ w, or e′ ≥ e).
- **Part 1 is inconclusive** otherwise: h below 7, or more than 5 trials left out.

### Part 2: the read
**Which reads are scored.**
- A read is **scored** if its start and end quenches have the same class, X0 or Ground. That class is the read's class.
- A train read in DG or DX is scored if q0 and rT have the same class, X0 or Ground, and that class is its class.
- A read **straddles a change** if its start and end quenches are both classed (X0, Ground or Other) and their classes differ. It is not scored for agreement, and it is reported with its signal and both classes.
- A read with an Unclassified quench at either end, or with Other at both ends, is not scored, and is reported.

**Which trials are left out.** Only these, each reported:
- a trial whose starts fail to rest as named in letter 0, from that arm's read score; a D draw that fails is left out of D, DG and DX;
- in a trial marked unusable, the reads that end at or after the quench where it was marked.

Nothing else leaves the read score. In particular, a read failure found in letter 0 is never a reason to leave a trial out.

**Letter 0's reads count.**
- Each trial whose static read check fails counts as one miss.
- Each T = 0 read that miscalls counts as one miss.
- Each T = 0 read in D, DG or DX that straddles a change counts as a straddle there.

**The three tests.**
- **Agreement.** In every arm, every scored read's call matches its class. A miss is a scored read whose call does not, or a miss counted from letter 0.
- **The read leaves the bit alone.** In D, DG and DX, in every trial still in their read scores, no read straddles a change. In U, C and S, straddles are readings.
- **Enough reads.** At least 1,000 scored reads of class X0 and 1,000 of class Ground, across all arms.

**The read is confirmed** if agreement holds with no miss, no read straddles a change in D, DG or DX, and there are enough reads.

### Verdicts
- **PASS:** Part 1 passes, and the read is confirmed.
- **FAIL:** any of these:
  - Part 1 fails;
  - a read misses, in any arm, letter 0's included;
  - a read straddles a change in D, DG or DX, in a trial still in their read scores, letter 0's included.
- **INCONCLUSIVE:** anything else, when nothing has failed. That includes Part 1 inconclusive, and fewer than 1,000 scored reads of either class.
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
CRITERIA_read_explore.md              af6fb3fe53409137876ef704adfa4394ed2305a4b3ab8abfeba0d337a23b8a1e
READ_EXPLORE_REPORT.md                8b3c871cfe0ac27926ebec6bbf412502e981f51d329c22f96201aa8283a697f3
READ_EXPLORE_DYNAMIC.py               d9b58d5817ff6bc2048eb40222470dcb1ba42c2b087f9c7a52885af2cd2f3f14
READ_EXPLORE_DYNAMIC_B.out            25d6ba916e45fb3d04a7764b190c7561d361cddead0773ddaefd4cd713040db6
READ_EXPLORE_DYNAMIC_B5_inertia.out   99dddb3d5cdd47d2d6676722b5dbf6dc66e5c423596e3701d3aa4eedfb86cf6d
STATIC_read_flux.out                  377062ad891bf942318785edd9f600fc3a65827a3ece020b2775d9d953db0909
PILOT_read.out                        d1ec9ac4a51dcd9bfbbd1e9a627d0eea719fbd55e35f1a251d792f910ef8b1aa
GROUND_chiralA_H05.npy                file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                      buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)                   file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                                      buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
```
- **Hashes.** All of these are checked before anything runs. The desk also prints the hash of its own v2 outcome file (reported as feb2809b…96a3). SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **Settled starts.** As in v2. Load the two arrays and relax each at the plain setting, then under each row's own junctions. Every start must hold its set at index 0 with one zero mode.
  - C must match within 1e-9: ground −1138.056800749073 with set []; X0 −1133.989965055457 with set [9, 10, 141, 142].
  - D, U and S: print every trial's ground and X0 energy to 12 decimals. A D trial that fails is left out as in v2; a U trial is left out of h only; an S trial is reported. A trial whose starts fail to rest is also left out of its arm's read score; a D trial, of DG's and DX's too.
- **Static read check.** On every settled start, compute m_10 at A0 and print it to 12 decimals.
  - C must match within 1e-9: X0 −0.697102275793 and ground +0.761457536224.
  - In every D, U and S trial, X0's m_10 must be below 0 and the ground's above 0. A trial that fails is reported and counts as one miss in Part 2. It is not left out, and the file goes on.
- **The draws.** As in v2. Print the first three ξ and η of trial 0, each arm's clip count, and for every D and S trial the four centre junctions' J and τ (bonds 18, 20, 21 and 285).
- **Batched gradient, χ and m_10.**
  - The test batch is v2's: for each of C, D, U and S, the trial-0 ground and X0 starts, each with four displaced copies. The displacements are per-site normals with standard deviation 0.1, from the check:grad generator.
  - **Gradient settings:**
    - v2's: A0, and the write and erase settings at a = π/2, π and 3π/2;
    - added: the read's full drive, s = 1 with δ = 0.3 on face 10's four bonds;
    - each under that row's own junctions.
  - On every row, the batched gradient matches SHAPE_LIB's grad to 1e-9, and the batched χ equals SHAPE_LIB's chi exactly.
  - On every row, at A0 and at the read's full drive, the batched m_10 matches a row-by-row reference to 1e-9. The reference sums the four bonds one at a time, in Python floats, from the definition above.
- **T = 0 check.**
  - **What runs.** All six arms with the noise off, as one batch, through this schedule:
    - the write pump (DG and DX at A0);
    - R0, and in DG and DX the 50-read train;
    - a hold to t = 1,320, with R1 at t = 1,298 to 1,320;
    - the erase pump from t = 1,320 to 1,440 (DG and DX at A0);
    - RE from t = 1,440 to 1,462.

    Quench at q0 (120), r0 (142), rT (1,220), p1 (1,298), q1 (1,320), qE (1,440) and rE (1,462). In this check only, the hold ends at t = 1,320.
  - **The named result, for C and for every D, U and S trial:**
    - X0 at q0 and r0, with the write's labels netting to H(9,0) k=−1 and H(10,0) k=+1;
    - X0 at p1 and q1, with no labels in the hold or its reads;
    - the Ground at qE and rE, with the erase's labels netting to H(9,0) k=+1 and H(10,0) k=−1;
    - no other bond labelled in any phase;
    - every read calling its class: X0 for R0 and R1, Ground for RE.
  - **For DG and DX:** DG is on the Ground and DX is X0 at every quench, with no labels. Every read, the train's 50 included, calls DG's reads Ground and DX's reads X0.
  - The pair's two labels may fall at any steps of their pump, as in v2. Only the classes and the nets are matched. The steps of the labels, and every T = 0 read's signal, are readings.
  - **The file stops** if any of these happens:
    - C misses, in its classes, its nets or any of its reads;
    - a DG or DX row's class misses, in a trial still in D's counts;
    - more than 5 D trials are left out by letter 0 in all.
  - **Otherwise the file goes on.**
    - A D, U or S trial whose classes or nets land otherwise is handled as under Part 1's exclusions.
    - Every other T = 0 read that miscalls, in any arm, counts as a miss in Part 2.
    - Every T = 0 read that straddles a change in D, DG or DX counts as a straddle there.
    - None of these leaves a trial out of the read score.
- **Seeds.** Print seed("trial:0"), seed("trial:1"), seed("disorder:0") and seed("check:grad"), and the first three normals of trial 0's noise stream.
- **A0 counter, scoped.**
  - Count every call made for χ, for sets and for crossing detection, and check that each one passes A0, during reads as during pumps. Calls made for the gradient, the energy, the Hessian or m_10 at a drive setting are not counted.
  - Print the count. The number of bad calls must be 0.
- **The script's SHA-256** is printed.

## Letter 1: the run
- All six arms, 50 trials each, run through the full schedule with the 25 quenches and every read.
- Every χ change is labelled. At every quench, the χ-sum must hold for the run and, separately, for the quench: the χ change equals the sum of the labelled crossings' windings.
- A trial whose χ-sum fails is marked unusable and reported. It is not dropped.
- The scoped A0 counter runs throughout. Its bad count must be 0 at the end.
- The log is flushed after every quench, so that a stop leaves usable data.

## Letter 2: code checks
- **Shared noise.** Trial k's first fine draw is identical across the six arms. Print it for k = 0 and 1.
- **Replay.** Rerun arm D's write pump and R0 from the seeds, in the same batch shape as the run: the same rows, in the same order.
  - Trial 0's unquenched state at q0 and at r0 must match the run bit for bit. Print both buffer hashes.
  - Trial 0's R0 signal must equal the run's exactly.
- **Noise slots.** As in v2. The run keeps the dt-step increments that trials 0 and 1 used over the first 5,000 dt steps.
  - Rebuild those increments from fresh generators seeded as above, drawing one fine step at a time.
  - They must equal the increments the run used, exactly. Print the largest difference.
- **Draw replay.** As in v2. Rebuild trial 0's and trial 49's J and τ for D, U and S from fresh disorder generators. They must equal the run's exactly.
- **dt reading** (a reading, not a check).
  - Re-integrate trials 0–4 of D through q1 at dt_f on the same paths, with every read kept at its length in time units: 8,800 fine steps a read, the hold's 4,000 fine steps averaged.
  - Report their classes at q0, r0, p1 and q1, and their R0 and R1 signals, beside the dt = 0.005 ones. No per-trial tolerance is declared.

## Letter 3: score and priors
- The score above: Part 1, then Part 2, then the verdict.

**Priors (no weight; each scored hit or miss):**
- **Clear of zero on v2's array.** Every scored read in D, DG, DX and C is at least 0.6 from zero.
- **Clear of zero in the controls.** Every scored read in U and S is at least 0.5 from zero.
- **The same bit.** In every trial where D and DX are both X0 at q0, they have the same class at every quench from r0 to q10.
- **The junctions and the read write nothing.** DG is on the Ground at every quench in every trial.
- **No label in a read.** No run label falls on any bond during any read's 4,400 steps in D, DG, DX, C or S, in any trial.
- **Nothing reaches a centre junction in the hold.** No run label falls on bonds 18, 20, 21 or 285 during D's hold (its reads included) or DX's run (its train included), in any trial.
- **The pumps act through the wire pair.**
  - In every D and U pump that changes the set, the net labels sit on bonds 18 and 20 only.
  - A pump on an array already on the Ground changes no set, and leaves either no net label or one full turn of site (10,0): H(9,0) +1, H(10,0) −1, V(10,0) −1 and V(10,11) +1.
- **U's losses go to the ground.** No U quench is Other.
- **U's own write lands.** U is X0 at q0 in every trial whose U draw passes letter 0.
- **U loses widely.** h is at least 20.
- **The clean array works.** C is X0 at every quench from q0 to q10, and on the Ground at qE and rE, in every trial.
- **The stress array writes.** S is X0 at q0 in every trial whose S draw passes letter 0.

**Readings, not scored:**
- **Every read:** its arm, trial, name, signal to 12 decimals, call, and start and end classes, in the session log.
- **Per arm and class:**
  - the count of scored reads;
  - the signal range;
  - the scored read nearest zero, with its trial and name.
- **Every read that straddles a change:** its arm, trial, name, signal and both classes. For U, the losses that fall inside a read, and those that fall between reads.
- **Every unscored read,** with the reason.
- **The train in DG and DX:** each trial's first and last train signals.
- **Labels during reads,** per arm and bond, with run and quench labels kept apart.
- **v2's readings, unchanged:**
  - the class counts per arm at every quench, the added quenches included;
  - the trial lists behind w, h and e, and the trials left out of each count, with the reason;
  - for each D, U or S loss, the first quench at which it was not X0, the net labels on bonds 18, 20, 21 and 285 since the quench before, and its four centre junctions' J and τ;
  - for each D and S loss, the lowest validated climb of its own draw, from SHAPE_LIB's search with 12 modes, run after the score is printed;
  - for each D, U, C and S trial, the first pump step at which its set was X0's;
  - the labels per arm, counted by bond, sign and phase (write, hold, erase or read), with run and quench labels kept apart;
  - every label on a centre junction in D, DG, DX, C or S, with its time, in the session log, and per arm the count of those that fall outside the pumps.

## What each answer means (named before the run)
- **PASS.** At T = 0.05, at site (10,0), on frustrated XY and chiral A, on v2's uniform array with its spreads:
  - the flux read of face 10, at back-action 0.3 with its call fixed at zero, reported the state in every scored read in every arm;
  - it moved no bit in D, DG or DX, through 50 reads in a row on held bits and ten reads through D's hold;
  - and the array wrote, held and erased as in v2, with the reads in place.

  **The limits stay with it.** The read is the model's own current, read perfectly. A pass says the cell gives a one-face pickup a clear sign to read at this noise. It does not say that a real detector can read it: that depends on detector noise and coupling, which this file leaves out. A pickup larger than one face would read near zero in both states.
- **FAIL, a read misses.** At this noise and disorder, the call at zero is wrong for some state. The missed read's signal, classes, arm and trial show where.
- **FAIL, a read straddles a change in D, DG or DX.** The read's back-action, together with the noise, moved a bit that holds without it. The read's signal, the classes and the labels show how.
- **FAIL in Part 1.** As in v2: at this noise, disorder and ramp, with the reads in place, the named stage does not work every time.
- **INCONCLUSIVE.** As in v2, or too few scored reads. Both are reported.
- **Either way,** the counts, the reads and the priors are reported.

## Not this file
- **No conversions.** No rate, lifetime, Arrhenius factor, survival curve, temperature scale or error probability, from any count, time or signal. No barrier is named.
- **Nothing else varied.** No other site, temperature, transparency, spread, ramp, trial count or hold length. Nothing is retuned after the hash.
- **No other read.**
  - No other face, back-action, read length, threshold or read schedule.
  - No read during a pump.
  - No feedback: nothing in the run depends on a read.
- **No detector model.** No detector noise, coupling inductance, bandwidth or pickup larger than one face, and no gradiometer.
- **No other physics.** No defects (weak junctions), no capacitance and no inertia. No parking term on any bond. No σ. No sign-flipped (C-image) starts.
- **Untouched.** No line 8. 308a1c02 stays unstepped.
- **The "No readout" rule** stands for the pumps: they write and erase without reading the bit. The read is added only to be observed.
- Records and CANDIDATE.npy are not loaded.

Nothing is written until the hash is printed.
