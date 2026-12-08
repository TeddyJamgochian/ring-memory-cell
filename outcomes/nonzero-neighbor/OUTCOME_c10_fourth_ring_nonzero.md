# Outcome: cycle_10 nonzero neighbor

SHA-256 printed before the first step():
A28989ACF5824505A53A3D76473C571642C9E8C4E0F9189EC23C22BFDE0E3B6D
7696 bytes. The prediction was not edited after that print.

Seed 20261135. σ = 0.30. P = 4. Two arms share the H4 initial draw and share every noise draw.
Arm 0 holds H1, H2, and H3 at −1. Arm 1 holds them at +1. The hold is the initial seat. Nodes 0–29 are not pumped.
The write pump is on nodes 30–39 from t = 20 to t = 40. Reset-off is t = 20. Pump-off is t = 40. The first checkpoint after pump-off is t = 60. Free evolution to t = 2000. 500 trials. No detectors.
The integrator is the write-one integrator.
Array lab/c10_fourth_ring_nonzero.npz. The saved states have shape (2, 500, 40).

## Letter

Arm 0, neighbors held at −1: write-settling 0, neighbor-change 0, storage-loss 2, failed-reset 5.
Arm 1, neighbors held at +1: write-settling 0, neighbor-change 0, storage-loss 1, failed-reset 4.

## Recorded

Rings whose largest edge at reset-off exceeds a quarter turn, in order H1, H2, H3, H4.
Arm 0: 1, 1, 1, 2. The trials are 217 on H1, 488 on H2, 86 on H3, and 364 and 492 on H4.
Arm 1: 1, 1, 0, 2. The trials are 498 on H1, 52 on H2, and 364 and 492 on H4.

Among trials that are not failed resets, H1, H2, and H3 differ from pump-off at t = 60 in 0, 0, 0 trials on each arm.

Among those same trials, rings whose t = 2000 winding differs from t = 60, in order H1, H2, H3, H4.
Arm 0: 0, 1, 0, 1. Trial 351 takes H2 from −1 to 0. Trial 416 takes H4 from −1 to 0.
Arm 1: 0, 0, 0, 1. Trial 416 takes H4 from −1 to 0. The t = 60 row on that trial is (+1, +1, +1, −1).

## Reading

On both holds, the write-settling count is 0 and the neighbor-change count is 0.
The storage-loss counts are 2 and 1. The failed-reset counts are 5 and 4.
The filed dual write stays filed. Ghost stays paused. The residual is closed for practical purposes.
Ternary stays unclaimed. The open-then-lock writer stays unopened.
Seed 20261135 is used. The next unused seed is 20261136.
