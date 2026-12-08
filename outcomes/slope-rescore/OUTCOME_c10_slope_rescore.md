# Outcome: cycle_10 slope rescore

SHA-256 of the rescore file, printed before the count:
018B419965A19D2A4CC05D1D1D907EB571C75F985CB105CA6277D1581A8A6F6A
4452 bytes. That file was not edited after the print.
The array is lab/c10_fourth_ring_slope.npz, SHA-256 4FB6811BA47380445FFF75A7F133D85127E8B2C6A12F8349386209F107D2E0E9.
No new dynamics. No seed. Inclusion is the slope letter's inclusion: 494 trials, 6 failed resets, 0 unsettled writes.

## Already observed

The 238 forbidden later changes are reconfirmed from the array. 51, 71, and 55 are on H1, H2, and H3, each from 0 to +1. 61 are on H4, from 0 to −1. No ring reads the opposite sign. No checkpoint reads ±2.
Claim 2 and claim 5 were partly read on October 18. They are not a blind seal.

## Counts

σ = 0.33. Returns 2. Re-slips 0. Returns per first slip 2/18. Dwell histogram: 1 checkpoint on 1 return, 2 checkpoints on 1 return. Rings that returned and did not depart again: 2.
σ = 0.36. Returns 6. Re-slips 4. Returns per first slip 6/104. Dwell histogram: 1 checkpoint on 6 returns. Rings that returned and did not depart again: 2.
σ = 0.39. Returns 24. Re-slips 11. Returns per first slip 24/401. Dwell histogram: 1 checkpoint on 24 returns. Rings that returned and did not depart again: 13.
σ = 0.42. Returns 70. Re-slips 48. Returns per first slip 70/1069. Dwell histogram: 1 checkpoint on 62 returns, 2 on 6, 3 on 2. Rings that returned and did not depart again: 22.
σ = 0.45. Returns 136. Re-slips 115. Returns per first slip 136/1726. Dwell histogram: 1 checkpoint on 127 returns, 2 on 9. Rings that returned and did not depart again: 21.

A ring that returned and did not depart again has at least one return and no departure after its last return.

## Claims

Slower returns: 0. The fast sentence, as written, is PASS. It is not a blind seal.
Committed departures that do not go from home to 0: 0. Rings that change winding after the first committed departure: 0. These counts are reported. They are not separate evidence.
Committed departures and ring-time at risk: 16/3794711, 102/3717320, 387/3444441, 1041/2721844, 1703/1684005.
a = −0.390169199365759. b = 0.659316413350570.
The closed 95% interval for b is 0.635463493312361 to 0.683169333388779.
Residuals, observed count minus fitted mean, in sweep order: 1.841829405805210, 6.061407182799812, −13.450693730859030, −3.619693642815719, 9.167150784590604.
|b − 0.661356| = 0.002039586649430.
The slope sentence is PASS.
First slips at t ≤ 160: 2, 5, 13, 61, 195. At σ = 0.33 and 0.36 together the count is 7.
The burst sentence, as written, is PASS. It is not a blind seal.

The stored seat already has largest force 2.220446049250313×10^(−16). The relaxation stops there.
All 40 saddles have largest force at most 1.443289932012704×10^(−15), exactly one negative eigenvalue, and a barrier within 3.163408229812×10^(−7) of 0.699134.
ν, in ring order H1, H2, H3, H4: 1.148652534560492, 1.118039787435950, 1.118039787435937, 1.148652534560478.
Each ν lies between 1.05 and 1.21. The bare-ring value of the same prefactor is 1.205952831922255.
The Eyring–Kramers sentence is PASS.

## Report only

The measured rate below is the committed-departure count divided by the ring-time at risk. ν in the quotient is the unweighted mean of the four ring values, 1.133346160998214. The interval is the closed equitailed Garwood interval on that count, divided by the ring-time and by ν·exp(−0.699134/T).

σ = 0.33. Rate / prediction = 1.402451793307795. Interval 0.801622376412206 to 2.277493848513217.
σ = 0.36. Rate / prediction = 1.173968340258882. Interval 0.957230882985352 to 1.425117466014669.
σ = 0.39. Rate / prediction = 0.974395056125870. Interval 0.879721834353734 to 1.076480096912376.
σ = 0.42. Rate / prediction = 0.934850925708862. Interval 0.878917112172849 to 0.993411071970973.
σ = 0.45. Rate / prediction = 0.889864510567433. Interval 0.848098158791680 to 0.933155582613808.

Kolmogorov–Smirnov test of the first-slip waiting times against the constant rate measured on this array. The reference distribution is that rate, conditional on a slip by t = 2000. The p-value is the asymptotic Kolmogorov value with that rate held fixed.

σ = 0.33. D = 0.253043820317659. p = 0.199295223245159.
σ = 0.36. D = 0.075303811360355. p = 0.597048858284688.
σ = 0.39. D = 0.047700252909276. p = 0.321147158233871.
σ = 0.42. D = 0.040235861948140. p = 0.062778381000871.
σ = 0.45. D = 0.016933537942787. p = 0.705390228153218.

The integrator step is DT = 0.01. The scheme is θ ← θ + F·DT + σ √DT · N(0, 1). θ is not wrapped. F is the sheet force.
The bridges are (0, 10), (10, 20), and (20, 30). Each weight is 1. Every sheet coupling is 1.
The failed-reset list is numbered from 0. Ring 0 is H1, ring 1 is H2, ring 2 is H3, and ring 3 is H4. Their reset targets are +1, +1, +1, and −1.

## Reading

The blind sentences are the slope sentence, PASS, and the Eyring–Kramers sentence, PASS.
The fast sentence and the burst sentence are PASS on the counts above, and they are not blind seals.
The committed fail-toward-zero count is reported and is not separate evidence.
The filed dual write stays filed. Ghost stays paused. The residual is closed for practical purposes.
Ternary stays unclaimed. The open-then-lock writer stays unopened.
No new seed is used. The next unused seed is 20261139.
