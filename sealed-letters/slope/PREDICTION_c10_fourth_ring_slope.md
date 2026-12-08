# PREDICTION — cycle_10 σ slope

One clock. No Newton. No detectors.
Print the SHA-256 of this file before the first step(). Do not edit it after that line.
Ghost stays paused. The dual write stays filed. The residual is closed for practical purposes.
Ternary stays unclaimed. The open-then-lock writer is not this file.
No other drawing. No other pump. No σ other than the values named below.

## Prior

Step 8 prediction AC9D43DB67558BD01D40DEFDD1410F1DCB22B28FAA83893EFCF10F0DF3A3C779 stays filed.
Step 8 outcome F40D6D983596372D373282CD1436F1D335E8C8CF78847E25365688D9AD3A5222 stays filed.
The sheet, the targets, the hold, the pump, and the schedule through t = 60 are that letter's conditions, on arm 1 only.
Seeds through 20261137 are used. This clock uses seed 20261138.
Seed 20261134 is the sheet-retention clock and is not reused.
Seed 20261136 is the failed-reset clock and is not reused.
The integrator is the step 8 integrator. It is not modified.
The filed clock step is DT = 0.01. K = 1. The noise term is σ √DT · N(0, 1).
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

## One arm

One arm. It is arm 1 of the step 8 clock.
H1, H2, and H3 are held at +1. H4 is written to −1.
The hold is the initial seat on nodes 0–29. It is not a pump.
The targets are +1, +1, +1, −1.
H4 is the only −1 ring.
One uniform draw, shape (500, 40), is θ(0).
Nodes 0–29 are then set to the +1 targets, three copies.
Nodes 30–39 stay the uniform draw.

## Schedule

500 trials. K = 1. P = 4. DT = 0.01.
The reset and the write run at σ = 0.30.
Steps k = 1 through 2000 have no pump. After step 2000 the time is t = 20. That state is reset-off.
Steps k = 2001 through 4000 pump nodes 30–39 to the −1 targets. Nodes 0–29 stay unpumped.
After step 4000 the time is t = 40. That state is pump-off.
The state after step 6000 is t = 60.
At t = 60 the state is copied once for each sweep value. The noise scale then becomes that sweep value.
The sweep values are σ = 0.33, 0.36, 0.39, 0.42, 0.45, in that order.
T = σ²/2. The five temperatures are 0.05445, 0.0648, 0.07605, 0.0882, 0.10125.
The sit ends after step 200000, which is t = 2000.
Do not integrate past t = 2000.
The trial is continued from its t = 60 state. It is not rerun from θ(0) at the sweep σ.

The force on edge (a, b) adds sin(θ_b − θ_a) to a and subtracts it from b.
While the write pump is on, each masked node i also receives P sin(target_i − θ_i).
θ ← θ + F · DT + σ √DT · N(0, 1). Do not wrap θ.
A winding read is not fed back into the step.
One standard_normal draw of shape (500, 40) is used at each step. Through t = 60 it is scaled by 0.30. After t = 60 the same draw is scaled by each sweep value.

numpy.random.default_rng(20261138) is constructed only after the bench passes and only after the file check passes.
The first draw is θ(0). Each later draw is that step's noise, in step order. The five sweep values do not draw again.

## Checkpoints

The checkpoint times are the integers 60, 61, 62, and so on, through 2000.
There are 1941 checkpoints. The first is t = 60. The last is t = 2000.

## Who enters

An edge is a wrapped successive difference along label order, including the closing edge.
The largest edge of a ring is the maximum of the absolute values of its ten edges.
A quarter turn is π/2. A ring exceeds it when the largest edge is greater than π/2. Equality does not exceed it.
A trial fails the reset when any ring exceeds a quarter turn at reset-off.
The write has not settled by t = 60 when the H4 winding at t = 60 differs from the H4 winding at t = 40.
A trial is included when every ring is at its target at t = 60, the trial does not fail the reset, and the write has settled.
The path through t = 60 is shared, so the failed-reset count, the unsettled-write count, and the included count are the same at every σ. They are still reported at each σ.
For each ring that exceeds a quarter turn, the letter reports the trial, the ring, and that ring's winding at reset-off.

## Slips

A first slip is a ring of an included trial whose winding at some checkpoint after t = 60 differs from its winding at t = 60.
The time of the first slip is the earliest such checkpoint.
The time at risk of that ring is the first-slip time minus 60. A ring that never slips has time at risk 1940.
The total ring-time at risk is the sum of those times over the four rings and the included trials.
The rate is the first-slip count divided by the total ring-time at risk.
Each ring counts at most once in the first-slip count.
A later change is a checkpoint after that ring's first slip at which its winding differs from its winding at the previous checkpoint.
The 95% interval is the closed equitailed Garwood interval on the first-slip count n, divided by the ring-time at risk E.
For n = 0 the count bounds are 0 and half of the χ² quantile at probability 0.975 on 2 degrees of freedom.
For n ≥ 1 the lower count bound is half of the χ² quantile at probability 0.025 on 2n degrees of freedom, and the upper count bound is half of the χ² quantile at probability 0.975 on 2n + 2 degrees of freedom.
The rate interval is those count bounds divided by E. The interval is closed.
Take the χ² quantiles from scipy.stats.chi2 when that import succeeds. Otherwise use a regularized-gamma quantile.
Before a bound is used, the χ² quantile at probability 0.975 on 1 degree of freedom must match 5.023886187 within 1e−6.
Before the seed is opened, the χ² quantile at probability 0.975 on 2 degrees of freedom must match −2 ln(0.025) within 1e−9, and the quantile at probability 0.025 on 2 degrees of freedom must match −2 ln(0.975) within 1e−9.
If the included count is 0, the rate is not formed.

## Fit

The fit is a Poisson regression of the five first-slip counts on 1/T, with offset log(E): ln(rate) = a − b/T.
The mean count at a σ is E exp(a − b/T).
The coefficients are fit by Newton on the Poisson log-likelihood, which is the same update as Poisson IRLS.
The start is a = −5 and b = 0.699.
If the sum of the five first-slip counts is 0, the fit is not formed.
If the iteration does not converge within 50 steps, the fit is not formed.
The 95% interval for b is the Wald interval. Its half-width is the standard normal quantile at probability 0.975 times the standard error from the inverse observed information.
Before the seed is opened, that normal quantile must match 1.95996398454 within 1e−8.
The residual at a σ is the observed first-slip count minus the fitted mean.

A fixed bench runs before the seed. Take T = 0.05, 0.08, 0.10, exposure 1000, 2000, 1500, a = −2, and b = 0.5.
Set each count equal to its mean. One Newton step from that (a, b) must move by less than 1e−8.
From the start a = −5, b = 0.699, the same bench must recover a and b within 1e−6.
If either check fails, the seed is not opened.

## Sealed predictions

The door. b = 0.699. This is ΔE = 10 cos 36° − 8 cos 22.5° = 0.699134 in coupling units, the same door filed as 15.536304081 T at σ = 0.30.
PASS if |b − 0.699| ≤ 0.070.
FAIL if |b − 0.699| > 0.140.
Otherwise INCONCLUSIVE.
If the fit is not formed, the door sentence is withheld.

Fail toward zero. A change is conforming when it goes from +1 to 0 or from −1 to 0.
Every other change, among first slips and later changes on included trials, is a forbidden event.
The predicted forbidden count is 0. Any single forbidden event is a FAIL. A count of 0 is a PASS.
The barriers put 0 → ±1 at no more than 6.4 × 10^(−9) of the ±1 → 0 rate, even at σ = 0.45. That sentence is not a second fit.

Each ring's share of the first slips at each σ is reported as a ratio of counts. It carries no claim.
When the first-slip total is 0, the share is not formed.

## Bench

The bench uses numpy.random.default_rng(0). It does not use seed 20261138.
The H4 −1 seat has winding −1. An H1 +1 seat has winding +1.
The −1 seat's largest edge does not exceed a quarter turn.
The force loop and the matrix form agree below 1e−9.
The write mask gives nodes 0–29 no pump force, and nodes 30–39 receive P sin(target − θ), below 1e−9.
The state capture through t = 60 equals {2000: 20, 4000: 40, 6000: 60}.
The checkpoint list has length 1941, begins at 60, ends at 2000, and steps by 1.
The χ² checks, the normal-quantile check, and the fit bench pass, or the seed is not opened.

## File check

Before the seed is opened, the desk prediction and the Downloads prediction have the same SHA-256, the CR count is 0, and lab/c10_fourth_ring_slope.npz is absent.
If any of those fails, the seed is not opened.

## Harness

HARNESS_API = 1.
The integrator advances the shared reset and write, then the five sweep states. run_trial reads the captured windings. It does not take a second step.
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
        "extra": extra,
    }
```

The sealed window is the string integer. A missing window raises KeyError. Any other window raises ValueError.
The sealed checkpoints are the integers 60 through 2000.
readout is None.
checkpoints maps each of those times to the four windings, in ring order H1, H2, H3, H4.
extra carries failed_reset, write_unsettled, included, slips, and later.
slips lists each first slip: ring, winding at t = 60, winding at the first slip, and that time.
later lists each later change: ring, winding before, winding after, and that time.
An excluded trial has empty slips and later lists.

## Letter

For each σ, in sweep order, the letter reports the included count, the failed-reset count, the unsettled-write count, the first-slip count of each ring, the total first-slip count, the ring-time at risk, the rate, and the closed 95% interval.
The failed-reset rows are the shared rows: trial, ring, and winding at reset-off.
For every first slip: trial, ring, winding before, winding after, and time.
For every later change: trial, ring, winding before, winding after, and time.
Then a, b, the 95% interval for b, and the residual at each σ.
Then the door sentence, if the fit is formed.
Then the forbidden count and its PASS or FAIL.
Then each ring's share of the first slips, as a ratio of counts, with no claim.

## Not this letter

Do not add arm 0. Do not add a σ. Do not retune P, K, DT, the mask, or the seed.
Do not edit the integrator. Do not attach a detector. Do not pump nodes 0–29.
Do not edit the step 8 files. Do not edit the filed dual write.
Do not open the open-then-lock writer.
Ghost stays paused. Ternary stays unclaimed.

## Protocol

Print the SHA-256 of this file before the first step(). Do not edit it after that line.
Keep the unwrapped reset-off, pump-off, and t = 60 states, and the t = 2000 state of each sweep value.
Keep the winding at every checkpoint. Hash the outcome.
