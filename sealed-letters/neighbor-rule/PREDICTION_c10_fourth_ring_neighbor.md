# PREDICTION — cycle_10 neighbor rule

One clock. No Newton.
Print the SHA-256 of this file before the first step(). Do not edit it after that line.
Ghost stays paused. The dual write stays filed. The residual is closed for practical purposes.
Ternary stays unclaimed. The open-then-lock writer is not this file.
No other drawing. No other σ. No other pump.

## Prior

Paired-definition prediction 0757CDA941D57BB12A982C86037C1E8F3FD5C1C1A7D44CF520CD215B36089EE8 stays filed.
Paired-definition outcome DBC71CA52E77454BDB02779BE58F349E3062CA4BB0D474E911C6494D4A18713A stays filed.
That letter did not start a clock. This clock is the next measurement.
Seeds through 20261131 are used. This clock uses seed 20261132.
The filed pump is P sin(target_i − θ_i) with P = 4. This clock does not retune P.
The filed clock step is DT = 0.01. σ = 0.30. K = 1. The noise term is σ √DT · N(0, 1).
Every sheet coupling stays 1. No bridge adapts.

## Drawing

40 nodes. 43 edges. No ears. No scratch ring.
H1, nodes 0–9: (0,1) (1,2) (2,3) (3,4) (4,5) (5,6) (6,7) (7,8) (8,9) (9,0)
H2, nodes 10–19: (10,11) (11,12) (12,13) (13,14) (14,15) (15,16) (16,17) (17,18) (18,19) (19,10)
H3, nodes 20–29: (20,21) (21,22) (22,23) (23,24) (24,25) (25,26) (26,27) (27,28) (28,29) (29,20)
H4, nodes 30–39: (30,31) (31,32) (32,33) (33,34) (34,35) (35,36) (36,37) (37,38) (38,39) (39,30)
Bridge A (0,10), Bridge B (10,20), Bridge C (20,30).
Winding is the HEX-2 wrap: sum of successive differences after (x + π) mod 2π − π, divided by 2π, then np.rint.
+1 is a +36° step along label order. −1 is a −36° step along label order.

## Two conditions

Two arms. The arms share θ(0) and share every noise draw. The arms differ by the target pattern.

Arm 0 is the same sign. All four rings are pumped to the +1 targets:
0°, 36°, 72°, 108°, 144°, 180°, 216°, 252°, 288°, 324°.
The target integers are (+1, +1, +1, +1).

Arm 1 is alternating signs. H1 and H3 use the +1 targets.
H2 and H4 use the −1 targets:
0°, 324°, 288°, 252°, 216°, 180°, 144°, 108°, 72°, 36°.
The target integers are (+1, −1, +1, −1).

No other pattern is run.

## Pump

500 trials. θ(0) uniform on [0, 2π), shape (500, 40), copied to both arms.
The mask is every node. K = 1. P = 4. DT = 0.01. σ = 0.30.
Pump is on for steps k = 1 through 2000. Step k advances t from (k − 1) · DT to k · DT.
At k = 2000 the state is at t = 20 and the pump has been on for that step.
From k = 2001 the pump is off.
Readout is the state after step k = 4000, which is t = 40.
The sit ends after step k = 200000, which is t = 2000.
Do not integrate past t = 2000.

The force on edge (a, b) adds sin(θ_b − θ_a) to a and subtracts it from b.
While the pump is on, each node i also receives P sin(target_i − θ_i).
θ ← θ + F · DT + σ √DT · N(0, 1). Do not wrap θ.
One standard_normal draw of shape (500, 40) is added to both arms on that step.

numpy.random.default_rng(20261132) is constructed only after the bench passes and only after the file check passes.
The first draw is θ(0). Each later draw is that step's noise, in step order.

## Bench

The bench uses numpy.random.default_rng(0). It does not use seed 20261132.
The same-sign seat has windings (+1, +1, +1, +1).
The alternating seat has windings (+1, −1, +1, −1).
One 40-vector from that generator is scored two ways.
The loop adds sin(θ_b − θ_a) on a and subtracts it on b, over the 43 edges.
The matrix form uses the same edges. Column a is +1 and column b is −1.
The maximum absolute difference is below 1e−9, or the clock stops before the seed is opened.
The capture map is {round(t / DT): t for t in (40, 2000)}. It equals {4000: 40, 200000: 2000}, or the clock stops before the seed is opened.

## File check

Before the seed is opened, the desk prediction and the Downloads prediction have the same SHA-256, the CR count is 0, and lab/c10_fourth_ring_neighbor.npz is absent.
If any of those fails, the seed is not opened.

## Harness

HARNESS_API = 1.
The integrator advances both arms together. run_trial reads the captured windings. It does not take a second step.

```python
HARNESS_API = 1

def run_trial(arm, trial, streams, ctx):
    window = ctx["read"]["window"]  # fail loudly if omitted
    if window != "integer":
        raise ValueError(window)
    dt = float(arm["params"]["dt"])
    times = [float(t) for t in ctx["checkpoints"]]
    capture = {round(t / dt): t for t in times}
    # windings_at[capture[k]] is the four windings after step k.
    return {
        "readout": readout,
        "checkpoints": windings_at,
        "read_angle": None,
        "read_halves": None,
        "extra": {"slips": slips},
    }
```

The sealed window is the string integer. A missing window raises KeyError. Any other window raises ValueError.
The sealed checkpoints are 40 and 2000.
readout is the four windings at t = 40.
checkpoints maps 40 and 2000 to those four windings.
A ring slips when its winding at t = 2000 differs from its winding at t = 40.
extra["slips"] is the four booleans, in ring order H1, H2, H3, H4.
The slip count of an arm is the number of true slip booleans over 500 trials and 4 rings.

## Letter

The denominator is 2000 ring-trials on each arm.
The same-sign rate is the arm-0 slip count divided by 2000.
The alternating rate is the arm-1 slip count divided by 2000.
The difference is the alternating rate minus the same-sign rate.
The letter reports those two rates and that difference.
The alternating pattern slips more when the arm-1 slip count is strictly greater than the arm-0 slip count.
Equal counts mean the alternating pattern does not slip more.
There is no other cut.

## Recorded

Per-ring slip counts on each arm.
The number of trials whose readout windings equal that arm's target integers.
The number of trials whose t = 2000 windings equal that trial's readout windings.
Those counts are not a cut.

## Not this letter

Do not add a third pattern. Do not retune σ, P, K, DT, the mask, or the seed.
Do not open a detector, a gate, or the mismatch stage.
Do not edit the paired-definition files. Do not edit the filed dual write.
Do not open the open-then-lock writer.
Ghost stays paused. Ternary stays unclaimed.

## Protocol

Print the SHA-256 of this file before the first step(). Do not edit it after that line.
Keep the unwrapped arrays at readout and at t = 2000. Hash the outcome.
