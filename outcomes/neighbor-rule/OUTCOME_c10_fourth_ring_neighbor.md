# Outcome: cycle_10 neighbor rule

SHA-256 printed before the first step():
9578E895A100F269491ADCE328621F513B58FC08855859EB7ABF4F907878C3FA
6412 bytes. The prediction was not edited after that print.

Seed 20261132. σ = 0.30. P = 4. Pump length 20. Readout at t = 40. Free evolution to t = 2000. 500 trials.
Two arms share θ(0) and share every noise draw.
Arm 0 is the same sign, targets (+1, +1, +1, +1).
Arm 1 is alternating, targets (+1, −1, +1, −1).
Array lab/c10_fourth_ring_neighbor.npz. theta_read and theta_2000 have shape (2, 500, 40).

## Letter

The same-sign slip count is 3. The rate is 3/2000 = 0.0015.
The alternating slip count is 1. The rate is 1/2000 = 0.0005.
The difference, alternating minus same-sign, is (1 − 3)/2000 = −0.001.
The alternating slip count is not strictly greater than the same-sign slip count.
The alternating pattern does not slip more.

## Recorded

Per-ring slip counts, in order H1, H2, H3, H4.
Same sign: 0, 1, 1, 1.
Alternating: 0, 0, 1, 0.
Readout equals the target tuple on 500 trials in each arm.
At t = 2000 the windings equal that trial's readout on 497 same-sign trials and on 499 alternating trials.

Same-sign slips: trial 356 on H2, +1 to 0. Trial 487 on H4, +1 to 0. Trial 498 on H3, +1 to 0.
Alternating slip: trial 498 on H3, +1 to 0.

## Reading

Both patterns are at their target windings at readout on 500 trials.
From readout to t = 2000 the same-sign arm slips on 3 ring-trials and the alternating arm slips on 1.
The alternating pattern does not slip more.
The filed dual write stays filed. Ghost stays paused. The residual is closed for practical purposes.
Ternary stays unclaimed. The open-then-lock writer stays unopened.
Seed 20261132 is used. The next unused seed is 20261133.
