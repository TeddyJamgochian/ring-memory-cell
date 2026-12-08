# PREDICTION — π-tilt read

Draft for check. Not sealed. Not hashed.

T = 0. No clock. No cycle. Hash before the first step(). Every outcome category below is named before the script prints.

## Standing block
- This letter is written, saved and hashed before the script's first step(). The hash is printed and logged before any result.
- Nothing named here is changed, retuned or reinterpreted after the hash. A mistake found later is reported as a mistake in this letter, and a corrected letter gets a new file and a new hash.
- Every outcome is reported. No start is dropped or rerun without being reported.
- Each letter (0 to 3) runs only if the one before it read as named.
- No rate, lifetime, Arrhenius factor, temperature or survival probability is named or computed.
- No barrier is named.
- Energies are reported to 12 decimals. No tolerance tighter than 1e-9 is used.
- The card stays on np.sum.
- Records are not loaded.
- 308a1c02 stays unstepped.
- The clock and line 8 stay unstarted.

## Copy, don't import
- The script imports no code from other project files. Every function it uses from the card, SAME.py, run_parkedB2.py or the restore-cycle script is copied into the script, word for word, before hashing.
- Each copied block names its source file, its line range, and that source file's SHA-256 as listed in letter 0.
- The relax, crossing detection and labelling, and the χ-sum check are copied from the restore-cycle script (c6a7b4a3…1d62) unchanged, except that all χ, set and crossing computations use A0 in every phase. No other change is allowed.
- The nudge is rebuilt from the full Hessian with the uniform direction projected out. This is a declared change to the copied code. The resulting nudge is equivariant under all 2304 maps.
- The script's own SHA-256 is printed in letter 0. Standard libraries (numpy, hashlib) are imported normally, with versions printed. SciPy is not imported.

## Question

What does a π tilt on one bond do to that bond's faces, and does the effect depend on the state (ground, X0, S(X0), P3, and their C images)?

A C-invariant restorer cannot be built from the gated tilt used in the restore cycle: C sends A[b] to −A[b]. The only tilt values C leaves unchanged are 0 and π. On bonds 16 and 20, A0 = 0, and −π ≡ π (mod 2π), so a π tilt is C-invariant on these bonds.

## Algebra
- The π tilt flips bond 16's coupling: −cos(θ − π) = +cos θ. Bond 16 now prefers θ = π in A0, its old cut.
- With the gate closed, its parking term penalises θ near 0 instead.
- Tilted bond angles in A0:
  | Start  | Bond 16               | Bond 20               |
  | ------ | --------------------- | --------------------- |
  | ground | +45.0°                | +45.0°                |
  | X0     | +78.7° (missing edge) | −89.4° (core)         |
  | S(X0)  | −89.4° (core)         | +78.7° (missing edge) |
  | P3     | −129.7°               | −129.7°               |
- The tilt pushes each start toward the cut from its own side. The tilted bond is X0's missing edge only under bond 16, and S(X0)'s only under bond 20. In the other case it belongs to the core.
- The read asks whether the tilted bond crosses, and which side the return falls to.
- A acts when w = 0. The card's energy is Σ −cos(raw) + H_PARK·w·f16(raw), with raw = φ_j − φ_i − A. w multiplies only the parking term. With A[16] = π and w[16] = 0, the ground's energy moves from −203.646753 to −202.232539. The open setting is the tilt without bond 16's charge.
- Report the A0 angles of the four bonds of each of the tilted bond's two faces at the end of each phase. For bond 16 the faces are 8 and 140; for bond 20 they are 10 and 142.

## Scope
- T = 0, parked base setting (A = A0 on every bond, w = 1 on all 288 bonds, H = 0.5), as in the restore-cycle letter.
- Settings per bond: A[b] = A0[b] + π with gate open (w[b] = 0) and with gate closed (w[b] = 1). All other bonds remain at A0 and w = 1.
- Sequence: open → closed → parked.
- Bonds 16 and 20, the latter as the Q check.
- Chiral A starts are scored. C starts are a reading only, but must match by C symmetry because a π tilt is C-invariant.
- This is a read. The file holds if letters 0 to 3 read as named; the physical answer is whichever category each start falls into.
- An untilted control (w[b] = 0 with A = A0) is not run.

## Starts
Built from the shipped arrays:
- ground, X0, P3 loaded and settled with the copied relax, exactly as the restore-cycle letter 0.
- S(X0) built by applying S to settled X0, then settled.
- C(ground), C(X0), C(P3), C(S(X0)) built by applying C with SAME.py to the settled originals, then settled.

Each is read before the π phase: E, χ set (computed with A0), index, zero modes, max |g| on every site.

## The relax
Copied from the restore-cycle script, with the declared changes above:
- Fixed-step descent at 0.025, every site free, stop at |g| < 1e-9 on every site, cap 4,000,000 steps.
- Every χ change logged and none refused.
- Crossings found and labelled exactly as in that script; every χ change must be a sum of single-bond windings D.wind(b,k). All χ, set and crossing computations use A0.
- Nudge: fires when a relax converges to index ≥ 1 or a second zero mode. Moves the state ±0.05 along the unit-length lowest eigenvector. Each sign is relaxed with the same relax. If both signs land on the same rest, the run continues from it. If they land on different rests, the start stops, both are reported, and it is classified Unclassified (nudge stop). If the lowest eigenvalue is degenerate (within 1e-9), the eigenvector is undefined and the nudge is not equivariant; stop that start as unclassified.
- Cap hit: reported as found, unclassified.
- After the closed phase, each start is relaxed back to the parked setting (A = A0, w = 1 on all bonds). The final parked rest is classified.
- On-the-cut flag: if the tilted bond ends the open phase or the closed phase within 1e-4 deg of ±180°, report it. Do not score the side the return falls to.

## Outcome categories (named before the run)
Applied in this order to the final parked rest in A0. For C starts, sets are measured against C(ground): the cells where χ differs from C(ground)'s χ. The restore target is C(P3). Writes means C(ground) winds.
1. **Unclassified.** Cap or nudge stop.
2. **On-cut.** Tilted bond ended the closed phase within 1e-4 deg of ±180°. Not scored against predictions.
3. **No change.** Final parked set equals the start set, E within 1e-9 of the start, and every bond angle within 1e-4 deg of the start.
4. **Restores.** Final set is P3's (or C(P3)'s), E within 1e-9 of that rest, and every bond angle within 1e-4 deg of that rest, starting from X0 or S(X0) (or their C images).
5. **Moves.** Final set is the start's set shifted by a nonzero lattice vector.
6. **Erases.** Final set is a strict subset of the start's set.
7. **Writes.** The ground (or C(ground)) winds.
8. **Other rest.** Final parked set is any other set, or a different rest with the same set.

State-dependent means bits and the ground fall into different categories. A restore under this setting on chiral A means the same setting restores on both chiralities; that is letter 2's job.

For each start and setting the report gives: category (of the final parked rest), final E and χ set (A0), number of steps, every crossing with bond, sign and target state, lowest nonzero eigenvalue at the final rest, the A0 angles of the four bonds of each of the tilted bond's two faces at the end of each phase, and the on-the-cut flag (open and closed).

## Letter 0: inputs
Expected hashes:
```
drawing_card_v2.py         9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
SAME.py                    93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b
run_parkedB2.py            84308424d596abcfa2632900a01c548d9f8210d52d8d9d405a3a96fba297e39e
restore-cycle script       c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
OUTCOME_restore_cycle.md   387e9569e5b16a8434dcb94ea257d917c8a1d0a6bd323537c231ff4b8cb17919
WIRE_SYM.out               591231dac80bb75f16f03b50e39fd2c47781a981ff5c215e44e9165e1967c314
GROUND_chiralA_H05.npy     file   5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
                           buffer 0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a
PARKED_2x2.npy (X0)        file   2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
                           buffer 7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025
PARKED_3x2_t060.npy (P3)   file   6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d
                           buffer 624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c
```
Expected settled values (parked):
```
start      E (settled, parked)      set
ground     -203.646752981719        []
X0         -200.455783854094        [9, 10, 141, 142]
S(X0)      -200.455783854094        [8, 9, 140, 141]
P3         -199.673205267194        [8, 9, 10, 140, 141, 142]
C(ground)  -203.646752981719        []                           (sets against C(ground))
C(X0)      -200.455783854094        [9, 10, 141, 142]
C(S(X0))   -200.455783854094        [8, 9, 140, 141]
C(P3)      -199.673205267194        [8, 9, 10, 140, 141, 142]
```
- Hashes checked against the list above before anything runs.
- The card's self-test passes. SAME.py keeps 2304 maps and rejects 0.
- Settled starts match the expected E and set above to 1e-9.
- Script hash printed.
- Print the cells touched by D.wind(16,1), D.wind(18,1) and D.wind(20,1).
- Check that the A passed to chi, dset and crossing detection equals A0 exactly. Log the result.

## Letter 1: the read
- Each start is relaxed through open → closed → parked under each bond and classified.
- Every χ change is a sum of the detected single-bond windings, computed with A0.

## Letter 2: code checks
- C start results must match their originals with χ flipped: rests (E within 1e-9, angles within 1e-4 deg under the map), crossings (bond and label), and category. Step counts must be identical. Any mismatch is a code failure.
- Note: the Hessian is unchanged under C (cos and f16'' even), so the nudge vector v is the same in both runs. C maps φ + δv to −φ − δv. Compare the C run's +δ result with the original's −δ result. Under Q the eigenvector's sign is arbitrary, so compare the two nudged results as a pair.
- Q pairs: bond 20 on ground, S(X0), X0 and P3 against Q of bond 16 on ground, X0, S(X0) and P3. On the C side, bond 20 on C(S(X0)) against Q of bond 16 on C(X0), and likewise for the rest.
- Compare rests (E within 1e-9, angles within 1e-4 deg under the map), crossings (bond and label), and category. Report step counts; do not require them identical under Q.

## Letter 3: predictions
Priors (no weight). Each is scored hit or miss. A miss is reported as a miss. On-cut starts are excluded from scoring.
- Bond 16: ground no change; X0 restores or moves; S(X0) no change or erases; P3 no change or erases.
- Bond 20: ground no change; S(X0) restores or moves; X0 no change or erases; P3 no change or erases.

The file can fail on the physics.

Nothing is written until the hash is printed.
