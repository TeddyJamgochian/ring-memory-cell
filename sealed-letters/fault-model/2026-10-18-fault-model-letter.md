# DRAFT letter: ternary weights under winding-slip faults vs. analog drift faults
Drafted by Pip, 2026-10-18 (revised 10:58 AM ET: drift exponent and +/-2 band confirmed by Georg; r from archive), for Georg Ernest's ring/winding-number project. Not sealed. Fault seed 20261142 is closed until this text is hashed. (20261139 belongs to the sigma = 0.36 clock.)

## Status
This is an analogy test. It does not claim ring sheets and PCM cells are physically equivalent. It asks one question: does a frozen ternary model degrade less under the measured winding-slip fault law than under an analog drift fault law, at equal corruption?

## Shared transformer (identical in both arms)
- 2-layer decoder-only transformer, d_model 64, 4 heads, MLP 256. Weights ternary {-1, 0, +1} with one per-matrix scale (absmean quantization, trained with a straight-through estimator). Embeddings, norms and scales are full precision and fault-free.
- Task: sort 8 tokens drawn from a vocabulary of 16. Fixed held-out test set of 10,000 sequences.
- Trained once with seed 20261140 before sealing. The checkpoint SHA-256 is 941C72C8C8A770BD549B52C8468F10B4D66AAF6F07D828536CB0FCD2B93549D6 and its clean test accuracy is 0.9883. If clean accuracy is below 95%, the letter is void and gets rewritten. No retraining after sealing.

## Fault law W (winding slips, from sheet measurements)
Time is in units of tau = lambda1 * t, where lambda1 = 3e-7 per ring per unit time (slope fit taken to sigma = 0.30).
- A weight at +1 or -1 slips to 0 at rate 1 per unit tau.
- After-zero rule: each slip is permanent except with probability q, when the weight returns to its original sign (applied at the slip; returns last 1-3 checkpoints, negligible on the tau scale).
  Observed returns (archive, sigma 0.33-0.45, observed inputs, not sealed): pool 38/553 = 228/3318 = 0.06871609403254973 of first slips returned at least once (238 returns on 228 rings; 10 returned twice). By sigma: 2/18, 5/104, 24/401, 67/1069, 130/1726. sigma = 0.45 supplies 1726 of the 3318 first slips.
  End-of-window count (rescore: rings that returned and did not depart again before t = 2000): 60/3318 = 2 + 2 + 13 + 22 + 21; falls as sigma rises because returns are often followed by another slip.
  A returned weight is again subject to slips at rate 1 per unit tau, with the same rule.
  q used in the scored arm: 38/553 (option (b) scores the bounce). Report-only arms: q = 60/3318 (end-of-window count) and q = 0.
  Either way, never to the opposite sign.
- A weight that is 0 by design stays 0. (Leaving 0 costs 57.98 T on a bare ring. The 238 events were all post-slip returns.)
- Faults are independent per weight, with no neighbor coupling (measured neighbor changes: 0).

## Fault law A (analog drift)
- Each weight is stored as an analog value w0 in {-1, 0, +1}. Read value: w(tau) = w0 * (1 + tau/tau0)^(-nu_i) + eta, with tau0 = 0.001. The margin factor (1 + tau/0.001)^(-0.05) at tau = 0.01, 0.03, 0.1, 0.3 is derived from that formula (0.887014, 0.842232, 0.793933, 0.751747; rounds to 0.89, 0.84, 0.79, 0.75); it is not an archive value, with nu_i ~ Normal(0.05, 0.02) per weight, fixed at write time, and read noise eta ~ Normal(0, s) drawn fresh at each read.
- The read value is re-quantized to ternary at thresholds of +/-0.5, so the model sees the same weight format in both arms.
- Pip chose nu and its spread as design values, not citations. s is calibrated so that at tau = 0.1 the expected share of weights currently read wrong (any read != w0, all weights including designed zeros) matches law W's share currently wrong at tau = 0.1. Bounced-back weights count as right. Delta therefore compares error placement at equal corruption: W puts errors only on nonzero weights and only toward 0; A also turns designed zeros into +/-1 and can flip signs. Misreads in A are mostly from eta; drift only shrinks the margin. Georg's point: eta misreads of +/-1 weights also fall to 0, so the two arms differ mainly in A's zeros-to-+/-1 errors and its rare sign flips. Secondary report: split A-arm errors into to-0, zero-to-+/-1, and sign flips. s is fitted on a separate calibration seed (20261141) before sealing and written here: s = 0.20108807208020057.

## The one legal difference
Only the fault law changes. Same checkpoint, test set, readout, horizons, draw count, and seed stream. Draws are paired by weight index: draw k of W and draw k of A share the substream for seed 20261142 + k.

## Procedure
- Horizons tau in {0.01, 0.03, 0.1, 0.3}. 50 fault draws per law per horizon. Each draw is scored on the full test set.
- Log every weight transition in arm W, to check the law was implemented as written.

## Score
Primary: Delta = mean accuracy(W) - mean accuracy(A) at tau = 0.1, with a 95% CI from the paired difference over the 50 draws.
Secondary (reported, not scored): the accuracy-vs-tau curves for both arms, and the share of A-arm errors that are sign flips.

## Prediction (Pip's)
W degrades less than A at matched corruption, because W only ever moves weights toward 0 and back to the original sign, with no sign flips.

## Bands
- PASS: the 95% CI of Delta lies entirely above +2.0 percentage points.
- FAIL: the 95% CI of Delta lies entirely below -2.0 percentage points.
- INCONCLUSIVE: anything else, including a CI that lies entirely inside [-2, +2] (reported as "no material difference").
- Implementation check: if any logged W transition breaks the law (+/-1 to the opposite sign, or a designed 0 leaving 0), the run is void regardless of Delta.

## Seeds
20261140 trains the checkpoint (before hashing). 20261141 calibrates s (before hashing). 20261142 is the fault draws, closed until hashed. One seed per role, never reused.

## Already computed before hashing
Sequence-exact clean accuracy is 0.9883 (9883 of 10000). Ternary weights N = 98304, nonzero 64625 (positive 32307, negative 32318), designed zeros 33679. On seed 20261141, law W's expected share currently read wrong at tau = 0.1 is 0.05845825145780916. s = 0.20108807208020057 was solved so law A's expected share matches that value. The margin factors are 0.887014, 0.842232, 0.793933, and 0.751747.

## Before hashing, fill in
1. Checkpoint SHA-256 941C72C8C8A770BD549B52C8468F10B4D66AAF6F07D828536CB0FCD2B93549D6 and clean accuracy 0.9883 (seed 20261140).
2. q per sigma from the rescore, if available (else 0.0181 as written).
3. s from calibration seed 20261141 is 0.20108807208020057.
Then hash this file. Only after that does 20261142 open.
