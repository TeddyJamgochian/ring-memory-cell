# PREDICTION: triple_backgrounds, column 6's triple line on every background, under the overshoot

**Sealed copy (from draft 3, credits split back out for Claude and Pip).** No statement's text, table, bracket, threshold, hash or flag changed from draft 3, so Tom's locked marks (b101fca7…06ce0) stand, and Tom confirmed his C = T mark under the tightened edge-case rule. His marks are in MARKS_triple_backgrounds.md, which is hashed with the seal.

**Credit is blended.**
- **Tom's direction:**
  - the call for this letter;
  - the three tracks (speed, this search, writes with the map), run together;
  - the go on Dec 1, and the calls for the seal.
- **Claude (separate reviewer):**
  - moving the speed check up, beside this search;
  - the check that the shared level sits inside every window;
  - the correction that one interaction ((2,0) without its column-2 partners) lies behind both pattern_lines misses;
  - verifying draft 1 from its own code: the symmetry table and its hash, five anchors and the stiffness vector.
- **Pip:**
  - the audits of pattern_lines' drafts and the verification of its packages;
  - the audits of drafts 1 and 2 (independent symmetry verification, anchors, verifier, the three pre-seal fixes and polish folded into draft 3) and the diff-check of draft 3.
- **Elsa:**
  - proposing the search over all 64 backgrounds, with the dial read at one shared level and scored as a ranking;
  - the overshoot and dial desk work;
  - the re-score of pattern_lines;
  - this draft, TB_REF and the anchors.
- **Grok:** pattern_lines' run, whose outcome this letter builds on.

**What it builds on.**
- pattern_lines:
  - seal a911323b…f3ad991d, marks 9b98d8aa…5d9661, script cba7cb2d…af86d7;
  - outcome 130b8a71…1e061442 (READ). The runner and two separate re-scores agree on all 22 statements;
  - re-score: RESCORE.py 333a8a32…3753, RESCORE.out 1baa5f0c…f900.
- The overshoot and dial desk work, all on the full grid:
  - desk_repeat_erase.zip, 27113dc1…cbdf;
  - desk_dial.zip, 94bcc3c0…0444;
  - desk_followup_overshoot.zip, cbc5ed0e…70ed;
  - desk_overshoot20.zip, b9111f60…c837.
- **This letter's desk files:**
  - TB_REF.py and .out: the backgrounds, their symmetry classes and the copies. No relaxation.
  - TB_ANCHORS.py and .out: clean anchors at τ 0.96. No junction is raised.

Grok hashes this file before the script's first relaxation, and that hash is the seal. This letter draws nothing, so there are no seeds.

## Where this comes from
All of this is on the clean row (point B, τ 0.96, Jv/Jh 0.817, T = 0).

- **pattern_lines (READ).** Under the overshoot (one turn, then 2π + 2.0 and back), the full-grid triple was the lowest line measured:

  | Background | One turn | Overshoot |
  |---|---|---|
  | full grid (T-full, OT-full) | 0.969180 | 0.985719 |
  | column 2 (T-C3, OT-C3) | 0.967539 | 0.985977 |
  | C2's (T-C2, OT-C2) | 0.974961 | 0.989336 |
  | nothing else (T-none, OT-none) | 0.974961 | 0.989711 |

  - Under one turn, column 2's background was below the full grid. Under the overshoot it sits just above it. One-turn rankings did not carry over (P missed).
  - The full grid is lowest of the four triples tried, but only four were tried.
  - Under the overshoot, shifts that raise a line kept 0.54–0.70 of their one-turn size (singles) and 0.63–0.69 (triples). Shifts that lower one kept 0.42 or less.
  - No target was left half-on under the overshoot, on any pattern tried (T held).
- **The dial (desk_dial.zip).** D_x is read at the end of turn 1 on a cell left half-on. It is the stuck junction's stiffness divided by its fall per radian over the last rung: the twist left until the stiffness reaches zero.
  - Across three full-grid lines, it ordered the extra twist each needed with Spearman ρ 0.990 over 33 reachable levels.
  - It has never been tried across backgrounds.
  - It reads only the stuck junction, so the turned junction's back-out is outside what it sees.
- **This letter's anchors** (TB_ANCHORS.py and .out). Every background here rests on the clean row, and column 6 erases cleanly with every junction at τ 0.96, after one turn and after the overshoot. No junction is moved in them, so they say nothing about where any line sits.
- **The desk has not probed any background here** at any raised level since pattern_lines. A desk speed check (log f0fbb8e7…acb7; desk_speed.zip, c0332299…2205, verified by Pip) ran alongside. It used only the full grid and the column-6-only background, both already measured in pattern_lines, and it read no dial.

## Standing
- This file and MARKS_triple_backgrounds.md are written, saved and hashed before the script's first relaxation.
- Nothing named here is changed after the seal. Every outcome is reported, including any that makes a statement fail, and any mistake found in this letter after the seal is reported, not fixed.
- No rate, lifetime, error rate or temperature scale is named, and no barrier is named. The letter reports counts and levels.
- Energies are printed to 12 decimals, and no tolerance is tighter than 1e-9.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.
- What any answer means for a built device is Tom's reading. Nothing here is a device result.

## Run conditions
- **Threads.** Before NumPy is imported, OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS and NUMEXPR_NUM_THREADS are set to 1.
- **Awake.** The machine is held awake for the whole run.
- **The wall-time cap is 6 hours.** At 5 hours 50 minutes, Letter 1 stops starting probes, which keeps the last 10 minutes for Letter 2 and the outcome file. If Letter 1 stops this way, the cap was reached: the outcome reports how far it got, and the file is INCONCLUSIVE only if Part B had not finished (Letter 3).

## Code
- **The script.** A new script, run_triple_backgrounds.py, imports numpy, hashlib, math and os (os only to set the thread counts), and SHAPE_LIB as L after checking its full hash. To launch the library check and write the log, it may also import subprocess, time, datetime, sys and traceback, and uses them for nothing else. That is the exception pattern_lines' runner declared (its reading 4). Nothing else is imported.
- **Reuse.** Code from the sealed pattern_lines script (cba7cb2d…af86d7) may be reused where the rule is the same. New code is listed in the header.
- **Relaxations.** Every relaxation is SHAPE_LIB's relax under the stated Setting: step 0.025, every site free, stopping at max|grad| < 1e-9, cap 4,000,000. dset and labels use A0. A relaxation that reaches the cap raises an exception, caught as Probes, fates and the bisection says.
- **The stiffness** k_b (Part B) uses numpy's eigh on SHAPE_LIB's hess. It is the only new numerical code.

## Question
Under the overshoot, is the full grid the lowest of column 6's triple lines across all 64 backgrounds of the six crossing cells? Three more questions ride along:
- Do the one-turn triple lines rank the backgrounds the same way?
- Do shifts that raise a line keep the same share of their size as they did on the singles?
- Does the dial, read on one probe per background at a shared level, rank the overshoot lines?

## Geometry
- **Cells, faces and bonds** are as in pattern_lines.
  - Sites and faces are x + 12y. H(x,y) is bond 2(x + 12y), and V(x,y) is that bond + 1.
  - Cell (X,Y) has faces F(X−1,Y), F(X,Y), F(X−1,Y−1) and F(X,Y−1), with X in {2, 6, 10} and Y in {0, 4, 8}.
- **The only line turned is column 6,** colline(6, −1): bonds 12, 108 and 204, by −t.
- **The targets** are always all three line cells, (6,0), (6,4) and (6,8), and they are always stored.
  - Their slip-last junctions are H(5,0), H(5,4) and H(5,8): bonds 10, 106 and 202.
  - Their turned junctions are the drive bonds: 12, 108 and 204.

## The backgrounds
**A background** is any subset of the six crossing cells: (2,0), (2,4), (2,8), (10,0), (10,4) and (10,8). That gives 64.
- **Its code** is six bits, in that order: 1 means stored. For example, 100011 is (2,0), (10,4) and (10,8): C2's background in pattern_lines.
- **Symmetry.** The triple, its drive and its targets are unchanged by the column's symmetries, all mod 12: y → y + 4 and y → y + 8 (rotations), and y → −y, 4 − y and 8 − y (mirrors).
- **The 64 backgrounds fall into 20 classes** under those six maps. Four classes have one member, twelve have three, and four have six. Burnside's count agrees: (64 + 4 + 4 + 16 + 16 + 16) / 6 = 20.
- **One representative per class is run.**
  - It is pattern_lines' background where a class has one.
  - Otherwise, it is the member with the largest code.
- **Six copies test the symmetry:**
  - a mirror copy (y → −y) of each six-member class;
  - a rotation copy (y → y + 4) of two three-member classes.

**The representatives** (TB_REF.out lists every member). The model singles are pattern_lines' sealed column model for each target, given as a reading only. The model failed its own test (A and B), so nothing is projected from it here.

| Id | Code | Background | Class size | pattern_lines | Model singles (6,0), (6,4), (6,8) |
|---|---|---|---|---|---|
| B01 | 000000 | nothing | 1 | none | 0.98507, 0.98507, 0.98507 |
| B02 | 100000 | (2,0) | 3 | | 0.97778, 0.98627, 0.98627 |
| B03 | 000100 | (10,0) | 3 | | 0.98730, 0.98448, 0.98448 |
| B04 | 110000 | (2,0), (2,4) | 3 | | 0.97898, 0.97898, 0.98747 |
| B05 | 100100 | (2,0), (10,0) | 3 | | 0.98001, 0.98568, 0.98568 |
| B06 | 100010 | (2,0), (10,4) | 6 | | 0.97719, 0.98850, 0.98568 |
| B07 | 000110 | (10,0), (10,4) | 3 | | 0.98671, 0.98671, 0.98389 |
| B08 | 111000 | column 2 | 1 | C3 | 0.98018, 0.98018, 0.98018 |
| B09 | 110100 | (2,0), (2,4), (10,0) | 6 | | 0.98121, 0.97839, 0.98688 |
| B10 | 101010 | (2,0), (2,8), (10,4) | 3 | W | 0.97839, 0.98970, 0.97839 |
| B11 | 100110 | (2,0), (10,0), (10,4) | 6 | | 0.97942, 0.98791, 0.98509 |
| B12 | 100011 | (2,0), (10,4), (10,8) | 3 | C2 | 0.97660, 0.98791, 0.98791 |
| B13 | 000111 | column 10 | 1 | C4 | 0.98612, 0.98612, 0.98612 |
| B14 | 111100 | column 2, (10,0) | 3 | | 0.98241, 0.97959, 0.97959 |
| B15 | 110110 | (2,0), (2,4), (10,0), (10,4) | 3 | | 0.98062, 0.98062, 0.98629 |
| B16 | 110101 | (2,0), (2,4), (10,0), (10,8) | 6 | | 0.98062, 0.97780, 0.98911 |
| B17 | 100111 | (2,0), column 10 | 3 | | 0.97883, 0.98732, 0.98732 |
| B18 | 111110 | column 2, (10,0), (10,4) | 3 | | 0.98182, 0.98182, 0.97900 |
| B19 | 110111 | (2,0), (2,4), column 10 | 3 | | 0.98003, 0.98003, 0.98852 |
| B20 | 111111 | full grid | 1 | full | 0.98123, 0.98123, 0.98123 |

**The copies:**

| Id | Copy of | Map | Code | Background |
|---|---|---|---|---|
| K1 | B06 | y → −y | 100001 | (2,0), (10,8) |
| K2 | B09 | y → −y | 101100 | (2,0), (2,8), (10,0) |
| K3 | B11 | y → −y | 100101 | (2,0), (10,0), (10,8) |
| K4 | B16 | y → −y | 101110 | (2,0), (2,8), (10,0), (10,4) |
| K5 | B02 | y → y + 4 | 010000 | (2,4) |
| K6 | B12 | y → y + 4 | 010101 | (2,4), (10,0), (10,8) |

**The table hash.** Join these lines with "\n" and no newline at the end:
- the 20 lines "Bnn CODE", in id order (for example "B01 000000");
- then the six lines "Bnn MAP CODE", one per copy in K order, using the copied representative's id (for example "B06 -y 100001", "B02 y+4 010000").

Its SHA-256 is a70f27e36ecf6fbb2a97edad7f85dda7188c3c15d1168f7f211d9361f4850610.

## Settings, turns, starts
- **Settings.** Every Setting is Setting(name, J, τ):
  - J = 1 on horizontal bonds and 0.817 on vertical bonds;
  - τ = 0.96 on every bond except those a probe sets;
  - w and β at the library's defaults.
- **One turn** is pattern_lines' own. Relax at t = k/10 for k = 1 to 62, then at t = 2π, with A = A0 and bonds 12, 108 and 204 each moved by −t. Each relaxation starts from the previous end. Then the Return at A0: 64 relaxations.
- **The overshoot** is pattern_lines' own: one turn, then a ramp past 2π and back, 41 relaxations after the turn's 64.
  - Relax at t = 2π + k/10 for k = 1 to 20, then for k = 19 down to 1, then at t = 2π, then the Return at A0.
  - At every t, the three drive bonds are moved by −t, and each relaxation starts from the previous end.
  - The drive is not wrapped.
- **Clean starts.** These are built as in pattern_lines. A background's start is G + Σ (shift(X) − shift(G)), summed over its stored cells (the three line cells and the background's) in increasing (x, y) order, then relaxed under the clean Setting. It must rest as the union of its cells' faces, at index 0 with one zero mode.
- **A probe's start** is that clean start relaxed under the probe's Setting. If it does not rest with the background's set, at index 0 with one zero mode:
  - the probe is START-FAILED and is reported with what the start became;
  - it is neither held nor slipped, and its line is not turned.

## Probes, fates and the bisection
- **A probe** sets all three targets' slip-last junctions (bonds 10, 106 and 202) to the probe's level and relaxes the start under that Setting. Then:
  - a one-turn probe (Part C) turns the line once;
  - an overshoot probe (Parts A, B and D) turns it once and then overshoots it.

  Fates are read at the end.
- **The line and target check, before every probe.** Each probe prints:
  - its line's three drive bonds, with their signs;
  - every bond whose τ is not 0.96, with its value.

  The file stops in Letter 1 if:
  - the drive bonds are not 12, 108 and 204, each by −t; or
  - the raised bonds are not exactly 10, 106 and 202 at the probe's level (none at 0.960).
- **Fates,** read from the end set:
  - a target is ERASED if none of its faces remain, and NOT ERASED otherwise;
  - a crossing cell is KEPT if its faces are exactly those in the start, and CHANGED otherwise;
  - a NOT ERASED target after the overshoot is WHOLE if all four of its faces are present, and PARTIAL otherwise.
- **A stray face** is a face in the end set that is in neither the start set nor any of the nine cells.
- **The pass rule:**
  - every target erased except any that held;
  - every crossing cell kept;
  - no stray face;
  - the end at index 0 with one zero mode;
  - no relax cap hit.
- **A probe holds** if any target ends NOT ERASED, and slips otherwise.
- **A relaxation that reaches its cap.** The script catches SHAPE_LIB's exception and ends that probe there. The probe is recorded as CAP-HIT, with its rung and the set and E it had reached. It is neither held nor slipped, and it counts against A.
- **What each probe records:**
  - every fate, and whether the end matches the pass rule;
  - crossings by rung, the end E and its buffer hash;
  - for an overshoot probe, the largest single release in the overshoot, E(previous end, new A) − E(new end, new A), and its rung.
- **The bisection:**
  1. Probe both ends of the bracket. The lower end must slip and the upper end must hold.
  2. If they don't, widen once to [0.960, 0.998] and probe both ends again.
  3. Halve, keeping the lower end slipping and the upper end holding, until the bracket is 0.0001 wide or less.
- **Brackets:**
  - overshoot lines (Parts A and D): [0.978, 0.996];
  - one-turn lines (Part C): [0.960, 0.985].
- **A bisection ends in one of six ways:**
  - **LINE:** a bracket was found. Both ends and the midpoint are reported, to 6 decimals.
  - **NO-FLIP-HIGH:** after widening, the line slipped even at 0.998, so it is above 0.998.
  - **NO-FLIP-LOW:** after widening, the line held even at 0.960. The level 0.960 is the clean anchor's Setting, so this contradicts the anchor, and it is reported as such.
  - **REVERSED:** after widening, it held at 0.960 and slipped at 0.998.
  - **START-FAILED:** a probe's start did not rest. The bisection stops at that probe.
  - **CAP-HIT:** a probe's relaxation reached the cap. The bisection stops at that probe.
- **NON-MONOTONE.** When a bisection is done, every probe in it is checked against its final bracket. Levels at or below the lower end must have slipped, and levels at or above the upper end must have held. Any probe that does not is flagged NON-MONOTONE and listed. A flag does not change a score; it is reported beside every statement that reads the line.
- **Which target held.** For every bisection, report which targets held at the lowest held probe.

## Part A: the overshoot triple lines (scored)
For each representative, B01 to B20 in table order, bisect the overshoot triple line from [0.978, 0.996].

## Part B: the dial (scored through J and K)
For each representative, B01 to B20, run one overshoot probe at 0.980: all three slip-last junctions at 0.980, one turn, then the overshoot. Its fates are reported like any probe's. It also records the following.
- **Stiffness.** At the relaxed state of three points in turn 1 (rung 6.2, rung 2π, and the Return), compute k_b for each target's slip-last junction (bonds 10, 106 and 202) and turned junction (bonds 12, 108 and 204):
  - k_b = 1 / Σ (v_i · e_b)² / λ_i, summed over the eigenpairs (λ_i, v_i) of L.hess(ph, A, S) with λ_i > 1e-9;
  - A is that rung's field, S is the probe's own Setting (bonds 10, 106 and 202 at 0.980), and e_b is row b of L.Bm, the bond's incidence vector.
- **Stuck.** A target is stuck if it is NOT ERASED at the end of turn 1, after the turn's Return. That is read from the set there, before the overshoot begins.
- **D_x,** for each stuck target, from its slip-last junction: D_x = k_b(2π) / [(k_b(6.2) − k_b(2π)) / (2π − 6.2)]. It is +∞ if the bracketed fall is 0 or less.
- **A slip inside the slope.** If the relaxation at rung 2π has any crossing label, a bond slipped between rung 6.2 and rung 2π. The probe is flagged SLOPE-CROSSED, and its D_x values are reported with the flag. A flag does not change J's population; it is reported beside J.
- **The background's dial** is the largest D_x among its stuck targets, with +∞ counting as largest.
  - If no target is stuck, the dial is not read.
  - The triple holds if any target holds, so the binding target is the one with the most twist left. The desk's dial run took the minimum because its triple's three cells were identical. That minimum is reported here as a reading.
- **Also reported, as readings:**
  - every k_b above;
  - each stuck target's D_k (k_b at the Return);
  - the turned junctions' k_b, which bear on the back-out side the dial cannot see.

## Part C: the one-turn triple lines (readings, scored through G, H and I)
For each representative, B01 to B20, bisect the one-turn triple line from [0.960, 0.985].

## Part D: the copies (scored through C)
For each copy, K1 to K6, bisect the overshoot triple line from [0.978, 0.996].

## Comparing lines
- **Ranking.** A LINE ranks by its midpoint. NO-FLIP-HIGH ranks above every LINE, and NO-FLIP-LOW ranks below every LINE.
- **"Below"** means ranking strictly lower.
- **Ties.** Equal midpoints, or two no-flips in the same direction, are a TIE. A statement that needs that order reads not scorable, and the tie is reported.
- **Anything else** that a comparison needs makes it not scorable: REVERSED, START-FAILED, CAP-HIT, or a line not measured. Wherever a rule below names START-FAILED, CAP-HIT is read the same way.
- **Spearman ρ** is Pearson's correlation of the two lists' ranks, with tied values given their average rank. +∞ dials tie with each other above every finite dial. The tie rule above does not apply to H or J: their ties take average ranks.

## Letter 0: inputs and checks
**Expected hashes:**
```
SHAPE_LIB.py                        1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py                  235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
PLAIN_FFXY_PROBE.py                 f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a
PARKED_2x2.npy                      2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
drawing_card_v2.py                  9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
OUTCOME_pattern_lines.md            130b8a71bca8ce2950b71ffd55cc876c87afd84b9695bc2284ff96931e061442
PATTERN_SWEEP.py                    799c32a0c25c4c34dcdfdd8a9cbffd3ee7bdbd16d2818231339215cd29bf946b
TB_REF.py                           cd36a582f65eb30a61937b4d83f7867e03ec9d68bc583ae002d710505b1d1d78
TB_REF.out                          06fab72b441b926170adfb2e304e333f294be41b469b5d92db77d881117a3c80
TB_ANCHORS.py                       4a8bc019b627a089b718c184f3ad1fdfb71d34e69dbcad18fcabe238a0a8544d
TB_ANCHORS.out                      8e11df43698b1637a36b7680045e7f185dbc0a9c084b57b4704404827dc7ca0c
TB_KB.py                            4fa9d05676dc7fa92375569e649b2eb2c0d84301bf3b8eafb732aac1630e37da
TB_KB.out                           c4ffde2b0e1ddadb4fef21a7fb3963bc4a080d895b36654ef4ff0a917bb9e9da
desk_repeat_erase.zip               27113dc157924cf4b155f73be495023e953b21fe130186793ed8b85413accbdf
desk_dial.zip                       94bcc3c05584bc76a76a00381dbe12ba44c1834beb395e7b4180604f779e0444
desk_followup_overshoot.zip         cbc5ed0ea52e46d1cade433a20670e79a17161cbe7c925168b81db7a79ec70ed
desk_overshoot20.zip                b9111f6068b5019312ca52a84d6b7bcc7a72f8a85ffc6553bc351e37f790c837
GROUND_chiralA_H05.npy (ground)     file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                                    buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_3x2_t060.npy (P3)            file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                                    buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
- **The hash checks.** Before anything runs, every file in the table is checked against its full hash. GROUND_chiralA_H05.npy and PARKED_3x2_t060.npy are also checked against their buffer hashes, as loaded. Any miss stops the file, and these are the only hash checks that can stop it.
- **Read at run time:**
  - SHAPE_LIB.py, imported;
  - the two start arrays, loaded;
  - the files the library check opens: SHAPE_LIB_CHECK.py, PLAIN_FFXY_PROBE.py, PARKED_2x2.npy and drawing_card_v2.py.
- **Provenance only.** Nothing is read from these at run time: OUTCOME_pattern_lines.md, PATTERN_SWEEP.py, TB_REF.py and .out, TB_ANCHORS.py and .out, TB_KB.py and .out, and the four desk zips.
- **The library check.** SHAPE_LIB_CHECK.py, run unmodified, must end with ALL PASS.
- **The code check comes first.** Before the script relaxes anything, it must reproduce the following. Any mismatch stops the file.
  - 64 backgrounds in 20 classes of sizes 1, 1, 1, 1, twelve 3s and four 6s;
  - every representative's code, and every class's members as TB_REF.out lists them;
  - every copy's code;
  - the table hash a70f27e3…4850610.
- **Settings and g.** An isotropic Setting with J = 1 and τ = 0.96 on every bond must equal setting('tau', 0.96, 'all') in J, w, τ and β. Its relaxed ground must be [] with E −1112.453238188528, and g(0.96) must be 1.6666666666648284, each within 1e-9. g(τ) is the largest value of sin θ / sqrt(1 − τ sin²(θ/2)) on 400,001 evenly spaced θ from 0 to π, both ends included, as pattern_lines' runner computed it (its reading 2).
- **The stiffness check (asserted).** Under the clean Setting at A0, k_b of bonds 10, 106, 202, 12, 108 and 204 must match TB_KB.out to 1e-9 on two static states. On the relaxed ground (nothing stored), all six are equal by symmetry. On B06's clean start they differ, so the check also catches reading the wrong bond.

| Bond | Ground | B06's clean start |
|---|---|---|
| 10 | 1.741657373 | 1.501697084 |
| 106 | 1.741657373 | 1.466960987 |
| 202 | 1.741657373 | 1.470858523 |
| 12 | 1.741657373 | 1.466960987 |
| 108 | 1.741657373 | 1.501697084 |
| 204 | 1.741657373 | 1.470858523 |

- **The clean anchors (asserted).** An anchor is a background and column 6 together.
  - Before its energy check, every anchor prints its three drive bonds with their signs, and every bond whose τ is not 0.96. The file stops if the drive bonds are not 12, 108 and 204, each by −t, or if that second list is not empty.
  - Each start must rest as its set, at index 0 with one zero mode.
  - Column 6, turned once with every junction clean, must pass the pass rule with every target erased.
  - Carried on through the overshoot, still clean, the end must keep the one-turn end's set, at index 0 with one zero mode, with no crossing in the overshoot.
  - Start E, one-turn end E and overshoot end E must each be within 1e-9 of the table, and the one-turn net labels must match exactly.
  - Crossings, buffer hashes and the largest overshoot release are printed beside TB_ANCHORS.out. On the desk the largest release is at most 0.0077.

| Anchor | Code | Start E | One-turn end E | Overshoot end E |
|---|---|---|---|---|
| B01 | 000000 | −1000.826398916578 | −1011.508626095871 | −1011.508626095871 |
| B02 | 100000 | −997.297443523835 | −1007.825226825364 | −1007.825226825365 |
| B03 | 000100 | −997.297443523835 | −1007.825226825365 | −1007.825226825365 |
| B04 | 110000 | −993.891709871298 | −1004.264829775886 | −1004.264829775886 |
| B05 | 100100 | −993.975028274442 | −1004.348591596557 | −1004.348591596557 |
| B06 | 100010 | −993.742385165063 | −1004.115695277297 | −1004.115695277296 |
| B07 | 000110 | −993.891709871298 | −1004.264829775886 | −1004.264829775886 |
| B08 | 111000 | −990.608123794710 | −1000.826398916577 | −1000.826398916578 |
| B09 | 110100 | −990.543066842496 | −1000.761938761056 | −1000.761938761056 |
| B10 | 101010 | −990.310737492026 | −1000.529369327257 | −1000.529369327257 |
| B11 | 100110 | −990.543066842497 | −1000.761938761056 | −1000.761938761056 |
| B12 | 100011 | −990.310737492025 | −1000.529369327257 | −1000.529369327258 |
| B13 | 000111 | −990.608123794709 | −1000.826398916578 | −1000.826398916578 |
| B14 | 111100 | −987.233428656443 | −997.297443523835 | −997.297443523835 |
| B15 | 110110 | −987.317613370306 | −997.382022010194 | −997.382022010194 |
| B16 | 110101 | −987.085403446365 | −997.149582776401 | −997.149582776401 |
| B17 | 100111 | −987.233428656442 | −997.297443523835 | −997.297443523835 |
| B18 | 111110 | −983.982157595419 | −993.891709871298 | −993.891709871299 |
| B19 | 110111 | −983.982157595420 | −993.891709871298 | −993.891709871298 |
| B20 | 111111 | −980.853194417774 | −990.608123794710 | −990.608123794709 |
| K1 | 100001 | −993.742385165063 | −1004.115695277297 | −1004.115695277297 |
| K2 | 101100 | −990.543066842496 | −1000.761938761056 | −1000.761938761057 |
| K3 | 100101 | −990.543066842497 | −1000.761938761056 | −1000.761938761056 |
| K4 | 101110 | −987.085403446367 | −997.149582776401 | −997.149582776401 |
| K5 | 010000 | −997.297443523835 | −1007.825226825365 | −1007.825226825365 |
| K6 | 010101 | −990.310737492026 | −1000.529369327257 | −1000.529369327257 |

Every anchor's one-turn net labels are H(5,0) +1, H(6,0) −1, H(5,4) +1, H(6,4) −1, H(5,8) +1, H(6,8) −1.

**The script's SHA-256** is printed.

## Letter 1
Run in this order, flushing after each probe:
1. Part A, B01 to B20;
2. Part B, B01 to B20;
3. Part C, B01 to B20;
4. Part D, K1 to K6.

If the cap is reached, Part D is lost first, then Part C. Parts A and B carry the main question.

For every probe, report:
- its drive bonds and raised bonds, from the line and target check;
- the level, held, slipped or START-FAILED, and every fate;
- whether the end matches the pass rule;
- stray faces, index, zero modes and E;
- the crossings by rung and the buffer hash;
- for an overshoot probe, also WHOLE or PARTIAL for any target that held, and the largest single release in the overshoot with its rung.

For every bisection, report its ending, its NON-MONOTONE flags and which targets held at its lowest held probe.

## Letter 2: code checks
- **Replay.** Rerun B20's Part B probe and B12's Part A probe at 0.978. Each replay first passes the same line and target check as a Letter 1 probe.
  - Every fate, set, net label and crossing must match exactly.
  - For B20's probe, every k_b must match to 1e-9.
  - Buffer hashes are printed from both runs.
  - A probe that did not run before the cap is not replayed, and that is reported.
- **Recompute.** Recompute the class table, the copies and the table hash. They must match the printed ones.

## Letter 3: score and priors
**The file is INCONCLUSIVE** if any of these happened:
- Letter 0 stopped;
- Letter 1 stopped on a line or target check;
- Letter 2 does not match;
- the cap was reached (Letter 1 stopped at 5 hours 50 minutes) before Part B finished.

Otherwise it is READ. If the cap cut Part C or Part D, the statements that need them read not scorable.

**Reported:**
- per representative:
  - the one-turn and overshoot endings, and each line's shift from B20's;
  - for representatives whose one-turn shift is 0.002 or more in size, the overshoot shift over the one-turn shift;
  - the dial probe: its fates, the stuck targets, every k_b, each stuck target's D_x and D_k, and the background's dial;
- per copy: its ending beside its representative's, with the difference;
- the 20 overshoot lines sorted, with the lowest five named;
- the repeats beside pattern_lines' values (B):
  - overshoot: B01 0.989711, B08 0.985977, B12 0.989336, B20 0.985719;
  - one turn: B01 0.974961, B08 0.967539, B10 0.971445, B12 0.974961, B13 0.976289, B20 0.969180;
- every NON-MONOTONE flag, START-FAILED probe, PARTIAL target and stray face, and every probe whose end did not match the pass rule for a reason other than its targets;
- the largest single release in any overshoot, with its rung, pass and probe;
- Spearman ρ for the dial's minimum-over-stuck variant against the overshoot lines, and for the dial against the one-turn lines, both as readings.

**Priors (no weight; each scored hit or miss).** Tom's marks are in MARKS_triple_backgrounds.md. A statement marked true is a hit if it holds, and one marked false is a hit if it does not. A statement that is not scorable is reported as such, and one left unmarked is reported unmarked.
- **A.** Every probe in Parts A to D:
  - starts from a start that rests with its background's set;
  - changes no crossing cell and leaves no stray face;
  - ends at index 0 with one zero mode and no cap hit;
  - after an overshoot, leaves no target PARTIAL.
- **B.** The run reproduces pattern_lines' triple lines: each of the ten repeats listed under Reported is within 0.0003 of pattern_lines' value.
- **C.** Each copy's overshoot line is within 0.0002 of its representative's.
- **D.** No representative's overshoot line is below B20's (the full grid) by more than 0.0005.
- **E.** B20's overshoot line is the lowest of the 20, strictly.
- **F.** Every overshoot line in Parts A and D is at or above 0.980.
- **G.** Every one-turn line in Part C is at or above 0.965.
- **H.** The one-turn lines rank the backgrounds as the overshoot lines do: Spearman ρ between the 20 one-turn lines and the 20 overshoot lines is 0.8 or more.
- **I.** Shifts that raise the line keep a middling share of their size. For every representative whose one-turn line is above B20's by 0.002 or more, its overshoot line's shift from B20's is between 0.45 and 0.85 of its one-turn shift.
- **J.** The dial ranks the overshoot lines: Spearman ρ between the dial and the overshoot line is −0.8 or less, over the representatives whose dial is read and whose overshoot line is a LINE.
- **K.** 0.980 sits inside every background's window. Every representative's Part B probe has at least one target stuck at the end of turn 1, and ends with every target ERASED after the overshoot.

**How each is read, fixed before the seal:**
- **A** holds over every probe in Parts A to D. Any exception, CAP-HIT included, makes A not hold, and every exception is listed.
- **B** holds if all ten repeats end as LINEs within 0.0003 of their values. Any other ending makes B not hold, except REVERSED or START-FAILED, which make it not scorable.
- **C** holds if every copy and its representative end as LINEs whose midpoints differ by 0.0002 or less.
  - If a copy and its representative end one as a LINE and the other as a no-flip, or as no-flips in opposite directions, C does not hold.
  - Otherwise, any of the twelve that is not a LINE makes C not scorable.
- **D** holds if B20 ends as a LINE and every other representative ranks above B20's midpoint minus 0.0005: a LINE with a midpoint at or above it, or NO-FLIP-HIGH.
  - A LINE below it, or NO-FLIP-LOW, makes D not hold.
  - Otherwise, any REVERSED or START-FAILED ending makes D not scorable, as does B20 not being a LINE.
- **E** holds if B20 ranks strictly below every other representative, under Comparing lines. A tie with B20 for lowest, including two exactly equal midpoints, reads not scorable.
- **F** holds if every bisection in Parts A and D ends as a LINE with a midpoint of 0.980 or more, or as NO-FLIP-HIGH.
  - A LINE below 0.980, or NO-FLIP-LOW, makes F not hold.
  - Otherwise, any REVERSED or START-FAILED ending makes F not scorable.
- **G** is read as F is, over Part C, with 0.965 in place of 0.980.
- **H** is computed over the representatives whose one-turn and overshoot lines are both LINEs, using midpoints. It reads not scorable if fewer than 16 qualify. Ties take average ranks, so a tie never makes H not scorable.
- **I.**
  - It reads only representatives whose one-turn and overshoot lines are both LINEs, along with B20's two lines.
  - It holds if every representative with a one-turn shift of +0.002 or more has a ratio from 0.45 to 0.85.
  - It reads not scorable if fewer than three qualify, or if either of B20's lines is not a LINE.
- **J** is computed over the representatives whose dial is read (finite or +∞) and whose overshoot line is a LINE. It reads not scorable if fewer than eight qualify. Ties, +∞ dials included, take average ranks, so a tie never makes J not scorable.
- **K** holds over all 20 Part B probes. A probe with no stuck target, or with a target NOT ERASED at its end, makes K not hold. A START-FAILED Part B probe makes K not scorable.

## What each answer means (named before the run)
- **A holding.** The overshoot erases column 6 cleanly on every background tried, and no background leaves a target half-on.
- **B holding.** The run reproduces pattern_lines, so its lines and shifts share pattern_lines' base.
- **C holding.** The column's symmetries hold to the bisection's step, so the 20 representatives stand for all 64 backgrounds.
- **D holding.** Under the overshoot, the full grid is the column triple's worst background to within 0.0005, across all 64.
  - The column triple's erase spec under the overshoot is then one number: B20's line. That was 0.98572 in pattern_lines, about 0.0257 above the nominal τ.
  - **Missing:** pairs and singles on these backgrounds; row 0's triple; other lines; writes; speed; fab spread.
- **E holding.** The full grid is the worst background outright, not only within 0.0005.
- **F holding.** No background brings the overshoot triple line within 0.020 of the nominal τ.
- **G holding.** No background brings the one-turn triple line within 0.005 of the nominal τ. This keeps the one-turn record; the method is the overshoot.
- **H holding.** One-turn probes rank the backgrounds well enough to screen for the overshoot's worst case. They cost 65 relaxations against 106.
- **I holding.** On the triple, a shift that raises the line keeps 0.45 to 0.85 of its size under the overshoot, as the singles' raising shifts did (0.54 to 0.70). A static map that raises column lines would lean on that half of the lopsided shrink.
  - **Missing:** the lowering half. On the triple, almost every background lies above the full grid, so lowering shifts are too few and too small to score here.
- **J holding.** One probe per background, at a shared level, ranks the overshoot lines. The dial can then screen later searches (other lines, writes, the map) before any full bisection.
  - **Not holding** would mean the turned junction's side matters too much to leave out. The turned junctions' k_b, reported here, is where to look next.
- **K holding.** 0.980 sits above every one-turn triple line and below every overshoot one, so a single shared level serves the whole set.
- **For a fab.** A static trim cannot cancel a shift that changes with the stored data. If D holds, the overshoot leaves the column triple one worst case to meet. Whether a process can hold that margin, and what any answer means for a built device, is Tom's reading. Nothing here is a device result.

## Not this file
- **Column 6's triple only.** There are no singles or pairs on these backgrounds, no row lines and no other columns.
- **Erase only.** No writes, and no quiet map.
- **One overshoot length,** 2.0 rad, and a quasi-static drive. Speed is the desk speed check's question, not this file's.
- **No draws and no spread,** except the junctions a probe sets, which are all three targets' slip-last junctions at one level.
- **No J spread, no noise, no inertia, T = 0.**
- **One point and one grid:** (0.817, 0.96), the 3×3 cell grid on the 12×12 torus.
- Records and CANDIDATE.npy are not loaded. Line 8 stays unstarted. 308a1c02 stays unstepped.

## Flagged for the desk's read-through
- **F1. Backgrounds.** Codes read (2,0), (2,4), (2,8), (10,0), (10,4), (10,8) left to right, with 1 meaning stored. The line's three cells are always stored and are not part of the code.
- **F2. Symmetry.** The six maps act on y only, mod 12. A class's representative is pattern_lines' background if it has one, and otherwise its member with the largest code.
- **F3. Copies.** Four mirror copies test y → −y, and two rotation copies test y → y + 4. pattern_lines' F held exactly for two translations, and C6 matched C11 (a mirror) to the printed digit.
- **F4. Starts.** Twists are summed in increasing (x, y) order. Buffers are a reading: a start built in another order differs in its last bits, while its energy matches to 1e-12.
- **F5. Probes.** All three targets are set to the same level, and a probe holds if any target holds. Only the targets' fates decide it.
- **F6. Brackets.**
  - Overshoot [0.978, 0.996]: the four triples measured so far sit from 0.9857 to 0.9897.
  - One turn [0.960, 0.985]: the six measured so far sit from 0.9675 to 0.9763.
  - One widening at most, to [0.960, 0.998].
- **F7. The dial.**
  - k_b uses L.hess at each rung's own field A.
  - Eigenvalues at or below 1e-9 are left out, which removes the zero mode.
  - D_x uses rungs 6.2 and 2π, as the desk's dial run did.
  - The background's dial is the largest D_x over its stuck targets, where the desk took the minimum on identical cells.
- **F8. Stuck** is read after turn 1's Return, from the set there, before the overshoot begins.
- **F9. Spearman** uses average ranks for ties, and +∞ dials rank above every finite one.
- **F10. Shifts** are measured from this run's B20 lines, not pattern_lines'. B compares the repeats with pattern_lines separately.
- **F11. Pace.** About 45,600 relaxations:
  - Part A, 20 bisections at about 10 probes, at 106 relaxations each;
  - Part B, 20 probes at 106;
  - Part C, 20 bisections at about 10 probes, at 65 each;
  - Part D, 6 bisections at about 10 probes, at 106 each;
  - 26 anchors at 105 each, the replays and the library check.

  **Time.** At pattern_lines' average pace (9,481 s for 49,443 relaxations, about 0.19 s each), that is about 2.4 hours. Probes near a flip relax more slowly and widenings are extra, so allow up to about 4 hours. The cap is 6 hours.
- **F12. Order.** Parts A and B first, so the cap would cost the copies first and then the one-turn lines.
- **F13. The line and target check** runs before every probe. It is the only guard against a leftover line or a leftover raised bond.
- **F14. Repeats.** B01, B08, B12 and B20 repeat pattern_lines' overshoot triples, and B01, B08, B10, B12, B13 and B20 its one-turn triples. They are in the 20 because their classes need a representative anyway.
- **F15. The cap.** Letter 1 stops starting probes at 5 hours 50 minutes, keeping the last 10 minutes for Letter 2 and the outcome file. The file is INCONCLUSIVE only if Part B had not finished. Otherwise, statements that need an unfinished part read not scorable.
- **F16. CAP-HIT.** A relaxation that reaches SHAPE_LIB's cap raises an exception. It is caught, and the probe is CAP-HIT: neither held nor slipped. Its bisection ends there, CAP-HIT is read as START-FAILED wherever a rule names that, and it counts against A.
- **F17. Imports and g.** The script may import subprocess, time, datetime, sys and traceback, only to launch the library check and write the log. g(τ) is the grid maximum on 400,001 points from 0 to π. Both are as pattern_lines' runner declared them (its readings 4 and 2).
- **F18. Stiffness.** The code check uses two static states at A0. On the ground the six bonds are equal by symmetry; on B06's clean start they differ. In Part B, k_b uses the probe's own Setting, and a crossing at the rung-2π relaxation flags the probe SLOPE-CROSSED.

## Choices for Tom
1. **Symmetry instead of all 64.** That is 20 representatives and 6 copies. Running all 64 would roughly triple Part A, and with the rest it would not fit under the cap. C tests the symmetry that this rests on.
2. **Scope.** Overshoot lines and the dial come first, then one-turn lines, then copies.
   - Cut Part C to save about 13,000 relaxations; B (which needs six one-turn repeats), G, H and I would then read not scorable.
   - Cut Part D to save about 6,400; C would read not scorable.
3. **The shared level** is 0.980, inside the four measured triples' windows with room on both sides (one-turn lines up to 0.9763, overshoot lines from 0.9857). K tests it on all 20.
4. **The dial's aggregate** is the largest D_x over stuck targets. The minimum is reported as a reading. Either could be the scored one.
5. **Thresholds:**
   - D: 0.0005;
   - F: 0.980;
   - G: 0.965;
   - H: 0.8;
   - I: 0.45 to 0.85, at shifts of 0.002 or more;
   - J: −0.8;
   - B: 0.0003;
   - C: 0.0002.
6. **Where it runs.** It could run at the desk under a hashed log instead of going to Grok. Either way, the backgrounds stay blind until it runs: the desk has not probed any of them above τ 0.96 since pattern_lines.
7. **Not included:** singles and pairs on these backgrounds, and row 0's triple. Each would be its own search, screened by the dial if J holds.

## Changes from draft 1 (Dec 1)
1. **Credits only.** Draft 2's credit edit over-corrected; draft 3 replaces it (below).
2. **Unchanged:** every statement, table, bracket, threshold, hash and flag. The marks file's statements and the runner's prompt were draft 1's.

## Changes from draft 2 (Pip's audit of drafts 1 and 2, Dec 1)
1. **The cap and the verdict agree.** Run conditions, Letter 3 and the prompt all now say INCONCLUSIVE only if Part B had not finished. Letter 1 stops starting probes at 5 hours 50 minutes, keeping 10 minutes for Letter 2 and the outcome file.
2. **Tolerance.** Letter 2's k_b replay matches to 1e-9, not 1e-12, in line with the standing rule.
3. **Imports and g.** The import exception for the library check (subprocess, time, datetime, sys and traceback) and the grid definition of g(τ) are written in, as pattern_lines' runner declared them.
4. **Polish:**
   - anchors print their raised bonds, and that list must be empty;
   - Letter 2's replays pass the Letter 1 line check;
   - a relaxation cap is caught and recorded (CAP-HIT, a sixth bisection ending);
   - k_b uses the probe's own Setting, and a crossing inside the 6.2-to-2π slope is flagged;
   - a second stiffness vector, on B06's clean start (TB_KB.py and .out), where the six values differ;
   - edge cases are spelled out for A, C, E, H and J. One reading changes: in C, a LINE beside a no-flip now makes C not hold, where draft 2 read it not scorable;
   - Choices item 2 notes that cutting Part C also leaves B not scorable;
   - flags F15 to F18.
5. **Credits (corrected for the seal).** Claude (separate reviewer) and Pip are kept separate: moving the speed check up, the window check, the (2,0) correction and draft 1's independent code check sit under Claude; pattern_lines' audits/verifications and drafts 1–3 audits/fixes sit under Pip; the three tracks sit under Tom's direction; the search stays with Elsa.
6. **Unchanged:** the text of statements A to K, and every table, bracket, threshold and hash of draft 2, apart from the stiffness table and the two TB_KB lines in the hash table. Tom's marks (b101fca7…06ce0) stand, and Tom confirmed C = T under the tightened edge-case rule.

## Still open
- **Marks:** Tom's marks are locked in MARKS_triple_backgrounds.md (b101fca7…06ce0).
- **Grok's read-through** and seal of this bundle.
- **The speed check** is done (desk_speed.zip, c0332299…2205, with ERRATA_speed.md). D compares backgrounds under one quasi-static protocol, so speed does not touch it. The triple's spec number would carry a speed allowance separately: none at the speed check's n = 300 drive or slower, and 0.0022 at its fastest.
- **Writes, with the quiet map alongside,** are the third track.
