# PREDICTION — cycle_10 write one ring

One clock. No Newton.
Print the SHA-256 of this file before the first step(). Do not edit it after that line.
Ghost stays paused. The dual write stays filed. The residual is closed for practical purposes.
Ternary stays unclaimed. The open-then-lock writer is not this file.
No other drawing. No other σ. No other pump.

## Prior

Neighbor-rule prediction 9578E895A100F269491ADCE328621F513B58FC08855859EB7ABF4F907878C3FA stays filed.
Neighbor-rule outcome 469968C388E016C057BC76BA79083D047BB8E512C4E0A7A9459A048656AEE291 stays filed.
Seeds through 20261132 are used. This clock uses seed 20261133.
The integrator is the neighbor-rule integrator. It is not modified.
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

## One ring

One arm. The written ring is H4. The unwritten rings are H1, H2, and H3.
The mask is 1 on nodes 30–39 and 0 on nodes 0–29.
H4 is pumped to the −1 targets:
0°, 324°, 288°, 252°, 216°, 180°, 144°, 108°, 72°, 36°.
Nodes 0–29 receive no pump.

## Pump

500 trials. θ(0) uniform on [0, 2π), shape (500, 40).
K = 1. P = 4. DT = 0.01. σ = 0.30.
Pump is on for steps k = 1 through 2000. Step k advances t from (k − 1) · DT to k · DT.
At k = 2000 the state is at t = 20 and the pump has been on for that step.
From k = 2001 the pump is off.
Pump-off is the state after step k = 2000, which is t = 20.
Readout is the state after step k = 4000, which is t = 40.
The sit ends after step k = 200000, which is t = 2000.
Do not integrate past t = 2000.

The force on edge (a, b) adds sin(θ_b − θ_a) to a and subtracts it from b.
While the pump is on, each masked node i also receives P sin(target_i − θ_i).
θ ← θ + F · DT + σ √DT · N(0, 1). Do not wrap θ.
One standard_normal draw of shape (500, 40) is the noise on that step.

numpy.random.default_rng(20261133) is constructed only after the bench passes and only after the file check passes.
The first draw is θ(0). Each later draw is that step's noise, in step order.

## Bench

The bench uses numpy.random.default_rng(0). It does not use seed 20261133.
The H4 −1 seat has winding −1.
An H1 +1 seat has winding +1.
One 40-vector from that generator is scored two ways.
The loop adds sin(θ_b − θ_a) on a and subtracts it on b, over the 43 edges.
The matrix form uses the same edges. Column a is +1 and column b is −1.
The maximum absolute difference is below 1e−9, or the clock stops before the seed is opened.
On that same vector, with the pump mask applied, nodes 0–29 receive no pump force and nodes 30–39 receive P sin(target − θ).
The maximum absolute difference of that pump force is below 1e−9, or the clock stops before the seed is opened.
The capture map is {round(t / DT): t for t in (20, 40, 2000)}. It equals {2000: 20, 4000: 40, 200000: 2000}, or the clock stops before the seed is opened.

## File check

Before the seed is opened, the desk prediction and the Downloads prediction have the same SHA-256, the CR count is 0, and lab/c10_fourth_ring_writeone.npz is absent.
If any of those fails, the seed is not opened.

## Harness

HARNESS_API = 1.
The integrator advances the one arm. run_trial reads the captured windings. It does not take a second step.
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
    # windings_at[capture[k]] is the four windings after step k.
    return {
        "readout": readout,
        "checkpoints": windings_at,
        "read_angle": None,
        "read_halves": None,
        "extra": {"written_changed": written_changed, "unwritten_hold": unwritten_hold},
    }
```

The sealed window is the string integer. A missing window raises KeyError. Any other window raises ValueError.
The sealed checkpoints are 20, 40, and 2000.
readout is the four windings at t = 40.
checkpoints maps 20, 40, and 2000 to those four windings, in ring order H1, H2, H3, H4.
The written ring changes when the H4 winding at t = 2000 differs from the H4 winding at t = 20.
The three unwritten rings do not change when each of H1, H2, and H3 at t = 2000 equals its winding at t = 20.
extra["written_changed"] and extra["unwritten_hold"] are those two booleans.
Equality with −1 is not the test.

## Letter

The letter is the number of trials in which the written ring changes and the three unwritten rings do not.
That number is the count of trials where both booleans are true.
There is no band.

## Recorded

The same two booleans with t = 40 in place of t = 2000, and the count of trials where both are true.
The number of trials at t = 2000 in which all three unwritten rings remain at their pump-off windings.
The four counts of rings whose t = 2000 winding differs from the pump-off winding, in order H1, H2, H3, H4.
Those counts are not the letter.

## Not this letter

Do not pump a second ring. Do not retune σ, P, K, DT, the mask, or the seed.
Do not edit the integrator.
Do not open a detector, a gate, or the mismatch stage.
Do not edit the neighbor-rule files. Do not edit the filed dual write. Do not edit the selective write.
Do not open the open-then-lock writer.
Ghost stays paused. Ternary stays unclaimed.

## Protocol

Print the SHA-256 of this file before the first step(). Do not edit it after that line.
Keep the unwrapped arrays at pump-off, at readout, and at t = 2000. Hash the outcome.
