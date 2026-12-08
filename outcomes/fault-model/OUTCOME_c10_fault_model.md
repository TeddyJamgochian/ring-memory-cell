# Outcome: ternary weights under winding-slip faults vs. analog drift faults

This is an analogy test. It does not claim ring sheets and PCM cells are physically equivalent. The one legal difference is the fault law.

Letter 2026-10-18-fault-model-letter.md SHA-256 bd398cd93b8c480588313595096074de2e8f8b718de01a38b6fba8ec30a881e9, 6502 bytes, not edited after that hash. Draft 2026-10-18-fault-model-letter-DRAFT.md SHA-256 9c5f38ab4e4147ea93a9464c14e9b32163241e9644fd2caf73f74dc6c1213712, untouched. Checkpoint lab/c10_fault_checkpoint.npz SHA-256 941c72c8c8a770bd549b52c8468f10b4d66aaf6f07d828536cb0fcd2b93549d6. Clean sequence-exact accuracy 0.9883, 9883 of 10000. The float32 greedy sequences on that checkpoint matched the float64 sequences on all 10000, and both fault arms used that float32 forward.

Array lab/c10_fault_draws.npz SHA-256 585f987ca1cbcb5df0e22db6e48250c8143b73f069f0e56c09dec85246137318, 33432 bytes. Draw k uses SeedSequence(20261142 + k).spawn(2). Child 0 is law W and child 1 is law A. k runs from 0 through 49, so the seeds are 20261142 through 20261191. Horizons are 0.01, 0.03, 0.1, 0.3, in that order. One absorption time is drawn per weight per q and reused across horizons. nu_i is drawn once per draw. eta is drawn fresh at each horizon. A read is +1 above 0.5, −1 below −0.5, and 0 at the endpoints and between them. s = 0.20108807208020057. Scored q = 38/553.

A worker process exited before returning any accuracy, on a missing full-precision key. The process that wrote this array repeated the same SeedSequence stream after that exit. No accuracy from the exited process was kept.

Law W logged no designed zero leaving 0 and no nonzero weight moving to the opposite sign. Those counts are 0 on every draw, every horizon, and every q arm. The run is not void.

Primary score at tau = 0.1, q = 38/553. Delta is mean sequence-exact accuracy(W) minus accuracy(A), in percentage points. Mean −1.3335999999999992. Sample standard deviation 4.3671116686582. The 95% interval uses the Student t critical value 2.0095752371291304 on 49 degrees of freedom: −2.574719403831302 to −0.0924805961686963.

Verdict INCONCLUSIVE. The interval is not entirely above +2.0, and it is not entirely below −2.0. It is also not entirely inside [−2, +2].

Mean sequence-exact accuracy, scored q, law W then law A.
- tau = 0.01: 0.9860879999999999, 0.97161
- tau = 0.03: 0.9776599999999999, 0.95402
- tau = 0.1: 0.9014080000000001, 0.9147439999999999
- tau = 0.3: 0.308184, 0.8304739999999999

Law A weight errors, summed over the 50 draws. Columns are to 0, designed-zero to ±1, and sign flips. The sign-flip share is 0 at every horizon.
- tau = 0.01: 95351, 21739, 0. Flip share 0/117090.
- tau = 0.03: 160911, 21590, 0. Flip share 0/182501.
- tau = 0.1: 265980, 21735, 0. Flip share 0/287715.
- tau = 0.3: 388483, 21936, 0. Flip share 0/410419.

Report only, same paired interval at tau = 0.1.
- q = 38/553: Delta −1.3335999999999992, interval −2.574719403831302 to −0.0924805961686963, mean accuracy(W) 0.9014080000000001.
- q = 60/3318: Delta −1.5682000000000005, interval −2.84158025980789 to −0.2948197401921111, mean accuracy(W) 0.8990619999999998.
- q = 0: Delta −2.068199999999999, interval −3.331336351983241 to −0.8050636480167572, mean accuracy(W) 0.894062.

At tau = 0.1 the scored law W set 287179 nonzero weights to 0 across 50 draws, which is 287179/(50 × 98304) of all weights. Law A's errors at that horizon are 287715/4915200. The match was calibrated at this horizon. The other horizons are not matched.
