# PREDICTION — paired definition

One harness letter. No step(). No new seed. No new array.
Print the SHA-256 of this file before any count. Do not edit it after that line.
Ghost stays paused. The dual write stays filed. The residual is closed for practical purposes.
Ternary stays unclaimed. The open-then-lock writer is not this file.
The neighbor-rule clock is not this file.

## Prior

The sealed pair-write arrays are read and not rewritten.
HEX-2 write: lab/hex2_write.npz. Seed 20261019. Prediction hash 321feefb5d63921b236176c58177f12c293e6ca80a37a0663b60d3d4d38dff25.
Cycle_8 dual write: lab/c8_bridge_dual.npz. Seed 20261106. Prediction hash 7e83045b6754abedb3d4c96cae52f5ba01c1a89f7e4c2827f200d4cac8065686.
Cycle_10 dual write: lab/c10_fourth_ring_two2000.npz. Seed 20261115. Prediction hash ba3f94af5149080b5e67eef1f00e37008497c19b5360d02fec69e418f08f76b7.
This letter uses no seed. The next unused seed stays 20261132.

## Definition

One definition. It is fixed here. The count comes after the hash.

The source integer is +1 on every pair in this letter. That is the integer the filed source pump assigned.
A trial is a write on one named pair at one named after-checkpoint when both are true.
The source winding at that after-checkpoint equals +1.
The neighbor winding at that after-checkpoint differs from the neighbor winding at the pump-off checkpoint.

Pump-off is the before checkpoint. It is the first stored state in each array.
The neighbor test is that inequality. Equality with +1 is not the neighbor test. Equality with the neighbor pump target is not the neighbor test.
The source test is equality with +1. Equality with the pump-off source winding is not the source test.

Source lost when the neighbor changed: the source winding at the after-checkpoint differs from +1, and the neighbor winding differs from its pump-off winding. That count is recorded. It is not a write.

The two-band score is not this definition. The four-tuple score is not this definition. Both windings equal to +1 is not this definition.

## Records

Six arms. Each arm is one pair and one after-checkpoint. Each arm has 500 trials.

1. HEX-2. Source H1, columns h1_off and h1. Neighbor H2, columns h2_off and h2. Pump-off is h1_off and h2_off. After is h1 and h2, the stored t_after columns. The integers are used as stored. They are not recomputed. Ears, cyc, wall, ev, and dE are not read.

2. Cycle_8. Source H1, nodes 0–7 in label order, closing to 0. Neighbor H2, nodes 8–15 in label order, closing to 8. Pump-off is theta_off. After is theta_read.

3. Cycle_10, Bridge A. Source H1, nodes 0–9. Neighbor H2, nodes 10–19. Pump-off is theta_off. After is theta_read.

4. Cycle_10, Bridge A. Same rings. Pump-off is theta_off. After is theta_2000.

5. Cycle_10, Bridge C. Source H3, nodes 20–29. Neighbor H4, nodes 30–39. Pump-off is theta_off. After is theta_read.

6. Cycle_10, Bridge C. Same rings. Pump-off is theta_off. After is theta_2000.

Bridge B is not a pair in this letter. No other file is read.

## Winding

Cycle_8 and cycle_10 windings are computed from the stored θ.
The wrap of x is (x + π) mod 2π − π.
The winding is the nearest integer of the sum of the wrapped successive differences along label order, including the closing edge, divided by 2π.
+1 is a +45° step on cycle_8 and a +36° step on cycle_10.

Before any arm is counted, the winding function is checked on four synthetic seats. No stored row is used.
Cycle_8 seat 0°, 45°, 90°, 135°, 180°, 225°, 270°, 315° has winding +1.
Cycle_8 seat 0°, 315°, 270°, 225°, 180°, 135°, 90°, 45° has winding −1.
Cycle_10 seat 0°, 36°, 72°, 108°, 144°, 180°, 216°, 252°, 288°, 324° has winding +1.
Cycle_10 seat 0°, 324°, 288°, 252°, 216°, 180°, 144°, 108°, 72°, 36° has winding −1.
If any of the four checks fails, the letter stops and no write count is taken.

## Harness

HARNESS_API = 1.
This letter re-scores the stored arrays. It does not start a clock and it does not run an integrator.

```python
HARNESS_API = 1

def run_trial(arm, trial, streams, ctx):
    window = ctx["read"]["window"]  # fail loudly if omitted
    if window != "integer":
        raise ValueError(window)
    # Windings come from the sealed row named by arm.
    # streams are not read. No default_rng. No step().
    return {
        "readout": readout,          # (source, neighbor) at the after-checkpoint
        "checkpoints": windings_at,  # pump-off name and after name, each a pair
        "read_angle": None,
        "read_halves": None,
        "extra": {
            "source_still": source_still,
            "neighbor_changed": neighbor_changed,
            "write": write,
            "source_lost": source_lost,
        },
    }
```

ctx["read"]["window"] is required. The sealed window is the string integer. A missing window raises KeyError. Any other window raises ValueError. The window is not a degree cut.
The harness sums extra["write"] over the 500 trials of an arm. That sum is the write count.
The harness sums extra["source_lost"] the same way. That sum is recorded and is not a write.

## Letter

The letter reports the six write counts, in arm order.
There is no band.

## Recorded

The six source_lost counts, in the same order.
The four winding-bench results.

## Not this letter

Do not call step(). Do not write a new array. Do not draw a seed.
Do not retune σ, P, K, DT, a mask, or a target.
Do not edit the three filed predictions, the three filed outcomes, or the three filed arrays.
Do not open the neighbor-rule clock in this file.
Do not open the open-then-lock writer.
Ghost stays paused. Ternary stays unclaimed.

## Protocol

Print the SHA-256 of this file before any count. Do not edit it after that line.
Hash the outcome.
