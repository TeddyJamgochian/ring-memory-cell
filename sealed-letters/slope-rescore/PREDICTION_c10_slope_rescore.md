# Rescore of the cycle_10 slope letter

No new dynamics. No seed.
Array lab/c10_fourth_ring_slope.npz
SHA-256 of that array, printed before this file was hashed:
4FB6811BA47380445FFF75A7F133D85127E8B2C6A12F8349386209F107D2E0E9

Already computed before sealing, October 18:

All 238 forbidden later changes were returns from 0 to the ring's own stored sign (177 on H1–H3 to +1, 61 on H4 to −1). No ring read the opposite sign or ±2.

Also read before this file, from the outcome, and not tallied in full:
At σ = 0.33, trial 88, ring 0 leaves home at t = 381 and is home at t = 382. Trial 378, ring 1 leaves home at t = 989 and is home at t = 991.
At σ = 0.33, first-slip times in the opening rows of the outcome were read, including a slip at t = 138. The number of first slips at t ≤ 160 was not counted. The individual first-slip times at σ = 0.36 were not read.
Claim 2 and claim 5 are already observed in part. They are not a blind seal.

Definitions, for each included ring-trial at each σ, using the winding at every integer checkpoint from 60 to 2000:

Home: the winding at t = 60.
Departure: a checkpoint away from home whose previous checkpoint was at home.
Return: a checkpoint at home whose previous checkpoint was away.
Dwell: the number of checkpoints from a departure to the return that ends it.
Committed departure: a departure with no return within the next 10 checkpoints. Departures after t = 1990 are not scored. Time at risk runs from t = 60 to the first committed departure, or to t = 1990.

Sealed claims:

1. Already observed, not sealed. Counted October 18, before this file was written: all 238 forbidden later changes were returns from 0 to the ring's own stored sign (177 on H1–H3 to +1, 61 on H4 to −1). No ring read the opposite sign or ±2.
2. Fast. Already observed in part, not a blind seal. Two dwells were read before this file, of 1 checkpoint and of 2 checkpoints. Every return comes within 10 checkpoints of its departure. Any slower return is FAIL.
3. Fail toward zero, committed. Follows from claim 2 and the observation above. Reported, not counted as separate evidence. Every committed departure goes from home to 0, and no ring changes winding again after its first committed departure. Any exception is FAIL.
4. Slope. Refit ln(rate) = a − b/T on committed departures, with the same Poisson regression and offsets. PASS if |b − 0.661356| ≤ 0.010, FAIL if the difference is over 0.020, INCONCLUSIVE between.
5. No burst after the switch. Already observed in part, not a blind seal. A first slip at t = 138 at σ = 0.33 was read before this file. The count was not made. At σ = 0.33 and 0.36 together, first slips at t ≤ 160 number 13 or fewer. PASS at 13 or fewer, FAIL at 18 or more, INCONCLUSIVE between.
6. The sheet's own Eyring–Kramers rate.
Setup: relax the stored state (H4 at −1, H1–H3 at +1) without noise until the largest force is under 10^(−12). For each ring and each of its 10 edges, build a saddle: put that ring at the bare-ring saddle (that edge at 157.5°, the other nine at 22.5°), turned so its bridge node keeps its phase, with everything else as relaxed.
Prediction: each ring meets the bridges at one node, so (a) all 40 saddles are exact critical points, each with exactly one negative eigenvalue and a barrier of 0.699134 K, and (b) each ring's ν = Σ over its 10 saddles of (|λ₋|/2π)·√(det′ H_min / |det′ H_saddle|) lies between 1.05 and 1.21. A bare ring gives 1.206.
Terms: H is the Hessian of the whole sheet's energy, with the bridges as wired in this letter. λ₋ is the negative eigenvalue at the saddle. det′ is the product of the nonzero eigenvalues.
Verdict: PASS if every saddle's largest force is under 10^(−9), every barrier is within 10^(−6) of 0.699134, and every ν is inside the band. Otherwise FAIL, with the numbers.

Report only, no claim:

Per σ: returns, re-slips, returns per first slip, a histogram of every return's dwell, and the rings that returned and never departed again.
Per σ: the measured rate divided by ν·exp(−0.699134/T), with ν from claim 6 and an exact 95% interval.
Per σ: first slips at t ≤ 160, and a Kolmogorov–Smirnov test of the first-slip times against a constant rate.
The integrator's time step and scheme, and the bridges as wired in this letter: which nodes, which weights.
Whether the rings in the failed-reset list are numbered from 0 or 1, and each ring's reset target.
