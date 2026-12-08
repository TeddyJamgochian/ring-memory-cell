# PREDICTION — cycle_10 nonzero neighbor

One clock. No Newton. No detectors.
Print the SHA-256 of this file before the first step(). Do not edit it after that line.
Ghost stays paused. The dual write stays filed. The residual is closed for practical purposes.
Ternary stays unclaimed. The open-then-lock writer is not this file.
No other drawing. No other σ. No other pump.

## Prior

Sheet-retention prediction A0B518B32AF80D62E4FCD9C5BA5D46E38D07FAE7081E37B490AB382AAD6BE967 stays filed.
Sheet-retention outcome 313A310D67EDAED83B715105CF1DBAA6801A87C00F38457A7BD48E923A22852F stays filed.
Seeds through 20261134 are used. This clock uses seed 20261135.
The integrator is the write-one integrator. It is not modified.
The write pump is the write-one pump: P = 4 on nodes 30–39, H4 at the −1 targets, for 20 time.
The filed clock step is DT = 0.01. σ = 0.30. K = 1. The noise term is σ √DT · N(0, 1).
Every sheet coupling stays 1. No bridge adapts. No detector is attached.

## Drawing

40 nodes. 43 edges. No ears. No scratch ring.
H1, nodes 0–9: (0,1) (1,2) (2,3) (3,4) (4,5) (5,6) (6,7) (7,8) (8,9) (9,0)
H2, nodes 10–19: (10,11) (11,12) (12,13) (13,14) (14,15) (15,16) (16,17) (17,18) (18,19) (19,10)
H3, nodes 20–29: (20,21) (21,22) (22,23) (23,24) (24,25) (25,26) (26,27) (27,28) (28,29) (29,20)
H4, nodes 30–39: (30,31) (31,32) (32,33) (33,34) (34,35) (35,36) (36,37) (37,38) (38,39) (39,30)
Bridge A (0,10), Bridge B (10,20), Bridge C (20,30).
Winding is the HEX-2 wrap: sum of successive differences after (x + π) mod 2π − π, divided by 2π, then np.rint.
+1 is a +36° step along label order. −1 is a −36° step along label order.
The +1 targets are 0°, 36°, 72°, 108°, 144°, 180°, 216°, 252°, 288°, 324°.
The −1 targets are 0°, 324°, 288°, 252°, 216°, 180°, 144°, 108°, 72°, 36°.

## Two arms

Two arms. They share θ(0) on nodes 30–39 and they share every noise draw.
Arm 0 holds H1, H2, and H3 at −1.
Arm 1 holds H1, H2, and H3 at +1.
The hold is the initial seat on nodes 0–29. It is not a pump.
One uniform draw, shape (500, 40), is the shared θ(0).
Arm 0 then sets nodes 0–29 to the −1 targets, three copies.
Arm 1 then sets nodes 0–29 to the +1 targets, three copies.
Nodes 30–39 stay the shared uniform draw.

## Reset and write

500 trials. K = 1. P = 4. DT = 0.01. σ = 0.30.
Steps k = 1 through 2000 have no pump. After step 2000 the time is t = 20. That state is reset-off.
Steps k = 2001 through 4000 pump nodes 30–39 to the −1 targets. Nodes 0–29 stay unpumped.
After step 4000 the time is t = 40. That state is pump-off.
The first checkpoint after pump-off is the state after step 6000, which is t = 60.
The sit ends after step 200000, which is t = 2000.
Do not integrate past t = 2000.

The force on edge (a, b) adds sin(θ_b − θ_a) to a and subtracts it from b.
While the write pump is on, each masked node i also receives P sin(target_i − θ_i).
θ ← θ + F · DT + σ √DT · N(0, 1). Do not wrap θ.
One standard_normal draw of shape (500, 40) is added to both arms on that step.

numpy.random.default_rng(20261135) is constructed only after the bench passes and only after the file check passes.
The first draw is the shared θ(0). Each later draw is that step's noise, in step order.

## Edges

An edge is a wrapped successive difference along label order, including the closing edge.
The largest edge of a ring is the maximum of the absolute values of its ten edges.
A quarter turn is π/2.
The largest edge exceeds a quarter turn when it is greater than π/2.
An edge equal to π/2 does not exceed it.

## Bench

The bench uses numpy.random.default_rng(0). It does not use seed 20261135.
The H4 −1 seat has winding −1. An H1 +1 seat has winding +1.
The −1 seat's largest edge does not exceed a quarter turn.
One 40-vector from that generator is scored two ways.
The loop adds sin(θ_b − θ_a) on a and subtracts it on b, over the 43 edges.
The matrix form uses the same edges. Column a is +1 and column b is −1.
The maximum absolute difference is below 1e−9, or the clock stops before the seed is opened.
On that same vector, with the write mask applied, nodes 0–29 receive no pump force and nodes 30–39 receive P sin(target − θ).
The maximum absolute difference of that pump force is below 1e−9, or the clock stops before the seed is opened.
The capture map is {round(t / DT): t for t in (20, 40, 60, 2000)}.
It equals {2000: 20, 4000: 40, 6000: 60, 200000: 2000}, or the clock stops before the seed is opened.

## File check

Before the seed is opened, the desk prediction and the Downloads prediction have the same SHA-256, the CR count is 0, and lab/c10_fourth_ring_nonzero.npz is absent.
If any of those fails, the seed is not opened.

## Harness

HARNESS_API = 1.
The integrator advances both arms together. run_trial reads the captured windings and the reset-off edges. It does not take a second step.
The integrator is not modified.

```python
HARNESS_API = 1

def run_trial(arm, trial, streams, ctx):
    window = ctx["read"]["window"]  # fail loudly if omitted
    if window != "integer":
        raise ValueError(window)
    dt = float(arm["params"]["dt"])
    times = [float(t) for t in ctx["checkpoints"]]
    capture = {round(t / dt): t for t in times}
    return {
        "readout": readout,
        "checkpoints": windings_at,
        "read_angle": None,
        "read_halves": None,
        "extra": {
            "write_settling": write_settling,
            "neighbor_change": neighbor_change,
            "storage_loss": storage_loss,
            "failed_reset": failed_reset,
        },
    }
```

The sealed window is the string integer. A missing window raises KeyError. Any other window raises ValueError.
The sealed checkpoints are 20, 40, 60, and 2000.
readout is the four windings at t = 60.
checkpoints maps 40, 60, and 2000 to those four windings, in ring order H1, H2, H3, H4.
write_settling is true when the H4 winding at t = 60 differs from the H4 winding at t = 40.
neighbor_change is true when any of H1, H2, and H3 at t = 60 differs from its winding at t = 40.
storage_loss is true when any of the four windings at t = 2000 differs from that ring's winding at t = 60.
failed_reset is true when any ring's largest edge at t = 20 exceeds a quarter turn.
A failed reset is counted in the failed-reset count.
A failed reset is excluded from the write-settling count, the neighbor-change count, and the storage-loss count.
Equality with a pump target is not the test.

## Letter

Each arm reports four counts, in this order: write-settling, neighbor-change, storage-loss, failed-reset.
Arm 0 is reported before arm 1.
There is no band.

## Recorded

For each arm, the four counts of rings whose largest edge at reset-off exceeds a quarter turn, in order H1, H2, H3, H4.
For each arm, among trials that are not failed resets, the three counts of H1, H2, and H3 whose t = 60 winding differs from pump-off.
For each arm, among trials that are not failed resets, the four counts of rings whose t = 2000 winding differs from t = 60.
Those counts are not the letter.

## Not this letter

Do not add a third arm. Do not retune σ, P, K, DT, the mask, or the seed.
Do not edit the integrator. Do not attach a detector. Do not pump nodes 0–29.
Do not edit the write-one files. Do not edit the sheet-retention files. Do not edit the filed dual write.
Do not open the open-then-lock writer.
Ghost stays paused. Ternary stays unclaimed.

## Protocol

Print the SHA-256 of this file before the first step(). Do not edit it after that line.
Keep the unwrapped arrays at reset-off, at pump-off, at t = 60, and at t = 2000. Hash the outcome.
