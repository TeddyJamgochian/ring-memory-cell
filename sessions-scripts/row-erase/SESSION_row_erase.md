SEAL 77ebbf97b50ae086e360de77311aaaa454cab372a51d329c67c548b865b70d42 bytes 24310 CR 0 LF 209
SCRIPT 2294794556879f2ce404ec9c0747ff82b1b8a068252885530721940e0b93b256 bytes 55850 CR 0 LF 1506
Python 3.12.10
NumPy 2.5.3
PROMPT 2da7a63058bfe5dccf17320bf41e2d815f753b5cc7f03cee3af7eefb09eb6a54 bytes 9918 CR 0 LF 66
NOTE < 0.1 sorts below every finite collapse level for the median, minimum, and maximum. An even median that straddles < 0.1 and a number is reported as that pair.
NOTE the shared prefix is used. A bisection upper end of 1.0 is the start and is not a knob relaxation. A return-buffer mismatch is a replay miss. The weakest-Ic bond is the lowest index on a tie.
G 0.94 1.6064915440790137
HASH drawing_card_v2.py PASS
HASH SHAPE_LIB.py PASS
HASH SHAPE_LIB_CHECK.py PASS
HASH CRITERIA_plain_ffxy.md PASS
HASH PREDICTION_uniform_array_v2.md PASS
HASH PREDICTION_pi_margin.md PASS
HASH OUTCOME_pi_margin.md PASS
HASH run_pi_margin.py PASS
HASH CELL_P3_CHECK.py PASS
HASH ROW_KNOB_CHECK.py PASS
HASH ROW_KNOB_CHECK.out PASS
HASH ROW_COLLATERAL_CHECK.py PASS
HASH ROW_COLLATERAL_CHECK.out PASS
HASH TWO_BIT_RULE_CHECK.py PASS
HASH TWO_BIT_RULE_CHECK.out PASS
HASH GROUND_chiralA_H05.npy PASS
HASH PARKED_3x2_t060.npy PASS
BUFFER GROUND_chiralA_H05.npy PASS
BUFFER PARKED_3x2_t060.npy PASS
BOND 0 H(0,0) head 1 tail 0
BOND 2 H(1,0) head 2 tail 1
BOND 4 H(2,0) head 3 tail 2
BOND 6 H(3,0) head 4 tail 3
BOND 8 H(4,0) head 5 tail 4
BOND 10 H(5,0) head 6 tail 5
BOND 12 H(6,0) head 7 tail 6
BOND 14 H(7,0) head 8 tail 7
BOND 16 H(8,0) head 9 tail 8
BOND 18 H(9,0) head 10 tail 9
BOND 20 H(10,0) head 11 tail 10
BOND 22 H(11,0) head 0 tail 11
BONDV 1 V(0,0) 265 V(0,11)
BONDV 3 V(1,0) 267 V(1,11)
BONDV 5 V(2,0) 269 V(2,11)
BONDV 7 V(3,0) 271 V(3,11)
BONDV 9 V(4,0) 273 V(4,11)
BONDV 11 V(5,0) 275 V(5,11)
BONDV 13 V(6,0) 277 V(6,11)
BONDV 15 V(7,0) 279 V(7,11)
BONDV 17 V(8,0) 281 V(8,11)
BONDV 19 V(9,0) 283 V(9,11)
BONDV 21 V(10,0) 285 V(10,11)
BONDV 23 V(11,0) 287 V(11,11)
BONDS PASS
SHAPE_LIB.py           1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
SHAPE_LIB_CHECK.py     235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77
PLAIN_FFXY_PROBE.py    f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a
drawing_card_v2.py     9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
GROUND_chiralA_H05.npy 5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e
PARKED_2x2.npy         2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857
Python 3.12.10, NumPy 2.5.3

(1) cosine and card settings against the probe
  plain        grad gap 0.0e+00, energy gap 0.0e+00, hessian gap 0.0e+00 PASS
  card         grad gap 0.0e+00, energy gap 0.0e+00, hessian gap 0.0e+00 PASS
  card w=2     grad gap 0.0e+00, energy gap 0.0e+00, hessian gap 0.0e+00 PASS
  plain J=2    grad gap 0.0e+00, energy gap 0.0e+00, hessian gap 0.0e+00 PASS

(2) the new shapes
  tau=0.5   U''(0) 1.000000   pi cost 2.343146 (cosine 2; ratio 1.1716)
  tau=0.5 centre grad vs differences 1.9e-08, hessian vs differences 2.6e-09 PASS
  tau=0.5 all    grad vs differences 2.8e-07, hessian vs differences 2.3e-09 PASS
  tau=0.9   U''(0) 1.000000   pi cost 3.038988 (cosine 2; ratio 1.5195)
  tau=0.9 centre grad vs differences 2.2e-08, hessian vs differences 3.0e-09 PASS
  tau=0.9 all    grad vs differences 1.5e-07, hessian vs differences 4.8e-09 PASS
  tau=0.99  U''(0) 1.000000   pi cost 3.636364 (cosine 2; ratio 1.8182)
  tau=0.99 centre grad vs differences 2.0e-08, hessian vs differences 2.9e-09 PASS
  tau=0.99 all   grad vs differences 9.8e-08, hessian vs differences 3.5e-09 PASS
  beta=0.1   U''(0) 1.000000   pi cost 2.800000 (cosine 2; ratio 1.4000)
  beta=0.1 centre grad vs differences 1.6e-08, hessian vs differences 3.2e-09 PASS
  beta=0.1 all   grad vs differences 1.7e-08, hessian vs differences 3.2e-09 PASS
  beta=0.2   U''(0) 1.000000   pi cost 3.600000 (cosine 2; ratio 1.8000)
  beta=0.2 centre grad vs differences 1.8e-08, hessian vs differences 2.0e-09 PASS
  beta=0.2 all   grad vs differences 5.4e-08, hessian vs differences 6.0e-09 PASS

(3) this morning's anchors
  plain ground E -203.646752981726 (record -203.646752981726)            PASS
  plain X0 rest E -200.455810878647 (record -200.455810878647)           PASS
    step 13862 t 69.310 write H(9,0) k=-1, H(10,0) k=+1 (MULTI) -> set [9, 10, 141, 142]
    step 274257 t 1371.285 erase H(9,0) k=+1, H(10,0) k=-1 (MULTI) -> set []
  card T = 0 check: write step 13862, erase step 274257, MULTI, sealed labels PASS
  plain        lowest climb +0.000410304 (record 0.000410304), saddle -200.455400574837 found True PASS
  card         lowest climb +0.427165109 (record 0.427165109), saddle -200.028618745400 found True PASS
  card w=2     lowest climb +0.979138996 (record 0.979138996), saddle -199.476618779028 found True PASS
  plain J=2    lowest climb +0.134195442 (record 0.134195442), saddle -201.221300310068 found True PASS
  identity: J = 1.5 pair saddle -200.455400574837 (plain J = 1 value -200.455400574837) PASS

(4) the pump at every wire site, card ground, 120 ramp, then a quench
  site  0: set [0, 11, 132, 143]      expected [0, 11, 132, 143]      labels H(0,0) +1, H(11,0) -1; chi failures 0 PASS
  site  1: set [0, 1, 132, 133]       expected [0, 1, 132, 133]       labels H(0,0) +1, H(1,0) -1; chi failures 0 PASS
  site  2: set [1, 2, 133, 134]       expected [1, 2, 133, 134]       labels H(1,0) -1, H(2,0) +1; chi failures 0 PASS
  site  3: set [2, 3, 134, 135]       expected [2, 3, 134, 135]       labels H(2,0) +1, H(3,0) -1; chi failures 0 PASS
  site  4: set [3, 4, 135, 136]       expected [3, 4, 135, 136]       labels H(3,0) -1, H(4,0) +1; chi failures 0 PASS
  site  5: set [4, 5, 136, 137]       expected [4, 5, 136, 137]       labels H(4,0) +1, H(5,0) -1; chi failures 0 PASS
  site  6: set [5, 6, 137, 138]       expected [5, 6, 137, 138]       labels H(5,0) -1, H(6,0) +1; chi failures 0 PASS
  site  7: set [6, 7, 138, 139]       expected [6, 7, 138, 139]       labels H(6,0) +1, H(7,0) -1; chi failures 0 PASS
  site  8: set [7, 8, 139, 140]       expected [7, 8, 139, 140]       labels H(7,0) -1, H(8,0) +1; chi failures 0 PASS
  site  9: set [8, 9, 140, 141]       expected [8, 9, 140, 141]       labels H(8,0) +1, H(9,0) -1; chi failures 0 PASS
  site 10: set [9, 10, 141, 142]      expected [9, 10, 141, 142]      labels H(9,0) -1, H(10,0) +1; chi failures 0 PASS
  site 11: set [10, 11, 142, 143]     expected [10, 11, 142, 143]     labels H(10,0) +1, H(11,0) -1; chi failures 0 PASS

(5) the new tools on known answers
  lm_critical from a nudged plain saddle: max|g| 5.7e-11, E -200.455400574837 PASS
  profile X0 -> plain saddle: highest E -200.455400574837, force sign changes at points [1, 32] (line length 0.2088) PASS
  low_mode plain X0     lambda 0.038502983 (record 0.038502983); weight on the centre five sites 0.991 PASS
  low_mode plain ground lambda 0.189468691 (record 0.189468691); weight on the centre five sites 0.012 PASS
  compliance and margin run (ground, bond 18): compliance 0.702196; margin sweep returned (0.2, None, []) PASS

ALL PASS   wall 296 s
LIBRARY ALL PASS
LIBRARY SECONDS 296.466
START clean P3 PASS E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START clean ground PASS E -1138.056800749073 set [] index 0 zero 1 labels none
KNOB1 own -1138.056800749073 knob -1138.056800749073 gap 0.000e+00
START clean X0 PASS E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 labels none
X0 E -1133.989965055457 beside -1133.989965055457
START clean X0-line2 PASS E -1133.989965055457 set [21, 22, 33, 34] index 0 zero 1 labels none
START clean X0-line4 PASS E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 labels none
START clean X0-line10 PASS E -1133.989965055457 set [117, 118, 129, 130] index 0 zero 1 labels none
START clean P3-line2 PASS E -1132.725561290245 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START clean two-bit PASS E -1130.098700406819 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
seed rowerase:0 7672056371533983707
seed rowerase:49 11029256648467650781
XI0 0.22348862182191914 1.2469588921625394 0.461934270215667
ETA0 -2.1754835701375232 -1.328323134511234 -0.19825972531409533
CLIP 688
BATCH MEANS knobJ 0.99797849561233098 knobT 0.93988035957386695 trioJ 0.99226911622476111 trioT 0.93781432532495157 J16 0.98810867123710466 T16 0.93733514098307114 J18 0.99302293008285913 T18 0.94223128868845374 J20 0.99567574735431963 T20 0.93387654630332917 Jall 0.99989416830973255 Tall 0.93950064375104503
RUN clean P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140613 labels none
RUN clean P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140613 labels none
RUN clean P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140613 labels none
RUN clean P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140613 labels none
RUN clean P3 0.5 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN clean P3 0.40000000000000002 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN clean P3 0.29999999999999999 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN clean P3 0.20000000000000001 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN clean P3 0.10000000000000001 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN clean P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140613 labels none
RUN clean P3-bisect 0.52500000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140613 labels none
RUN clean P3-bisect 0.51249999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140613 labels none
RUN clean P3-bisect 0.50624999999999998 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN clean P3-bisect 0.50937499999999991 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN clean P3-bisect 0.51093749999999993 class Right bottom [9, 10, 141, 142] E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 labels H(8,0) -1
RUN clean P3-bisect 0.51171875 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140613 labels none
COLLAPSE clean P3 level 0.51132812499999991 lo 0.51093749999999993 hi 0.51171875 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED clean P3 0.51093749999999993 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN clean ground 0.90000000000000002 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean ground 0.80000000000000004 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean ground 0.69999999999999996 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean ground 0.59999999999999998 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean ground 0.5 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean ground 0.40000000000000002 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean ground 0.29999999999999999 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean ground 0.20000000000000001 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean ground 0.10000000000000001 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0 0.5 class Kept bottom [9, 10, 141, 142] E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0 0.40000000000000002 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(9,0) +1, H(10,0) -1
RUN clean X0 0.29999999999999999 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(9,0) +1, H(10,0) -1
RUN clean X0 0.20000000000000001 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(9,0) +1, H(10,0) -1
RUN clean X0 0.10000000000000001 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(9,0) +1, H(10,0) -1
RUN clean X0-bisect 0.45000000000000001 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(9,0) +1, H(10,0) -1
RUN clean X0-bisect 0.47499999999999998 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(9,0) +1, H(10,0) -1
RUN clean X0-bisect 0.48749999999999999 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(9,0) +1, H(10,0) -1
RUN clean X0-bisect 0.49375000000000002 class Kept bottom [9, 10, 141, 142] E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-bisect 0.49062499999999998 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(9,0) +1, H(10,0) -1
RUN clean X0-bisect 0.4921875 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(9,0) +1, H(10,0) -1
RUN clean X0-bisect 0.49296875000000001 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels H(9,0) +1, H(10,0) -1
COLLAPSE clean X0 level 0.49335937500000004 lo 0.49296875000000001 hi 0.49375000000000002 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN clean X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1133.989965055457 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1133.989965055457 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1133.989965055457 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1133.989965055457 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1133.989965055457 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1133.989965055457 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1133.989965055457 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1133.989965055457 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1133.989965055457 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.725561290245 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.725561290245 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.725561290245 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.725561290245 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.725561290245 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.725561290245 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.725561290245 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.725561290245 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.725561290245 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.098700406819 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238961702046 labels none
RUN clean two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.098700406819 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238961702046 labels none
RUN clean two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.098700406819 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238961702046 labels none
RUN clean two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.098700406819 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238961702046 labels none
RUN clean two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.098700406819 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238961702046 labels none
RUN clean two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels H(9,0) +1, H(10,0) -1
RUN clean two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels H(9,0) +1, H(10,0) -1
RUN clean two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels H(9,0) +1, H(10,0) -1
RUN clean two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels H(9,0) +1, H(10,0) -1
RUN clean X0-line2 0.90000000000000002 class Kept bottom [21, 22, 33, 34] E -1133.989965055457 set [21, 22, 33, 34] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line2 0.80000000000000004 class Kept bottom [21, 22, 33, 34] E -1133.989965055457 set [21, 22, 33, 34] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line2 0.69999999999999996 class Kept bottom [21, 22, 33, 34] E -1133.989965055457 set [21, 22, 33, 34] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line2 0.59999999999999998 class Kept bottom [21, 22, 33, 34] E -1133.989965055457 set [21, 22, 33, 34] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line2 0.5 class Kept bottom [21, 22, 33, 34] E -1133.989965055457 set [21, 22, 33, 34] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line2 0.40000000000000002 class Kept bottom [21, 22, 33, 34] E -1133.989965055457 set [21, 22, 33, 34] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line2 0.29999999999999999 class Kept bottom [21, 22, 33, 34] E -1133.989965055457 set [21, 22, 33, 34] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line2 0.20000000000000001 class Kept bottom [21, 22, 33, 34] E -1133.989965055457 set [21, 22, 33, 34] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line2 0.10000000000000001 class Kept bottom [21, 22, 33, 34] E -1133.989965055457 set [21, 22, 33, 34] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line4 0.90000000000000002 class Kept bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line4 0.80000000000000004 class Kept bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line4 0.69999999999999996 class Kept bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line4 0.59999999999999998 class Kept bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line4 0.5 class Kept bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line4 0.40000000000000002 class Kept bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line4 0.29999999999999999 class Kept bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line4 0.20000000000000001 class Kept bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean X0-line4 0.10000000000000001 class Kept bottom [45, 46, 57, 58] E -1133.989965055457 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean rowV-ground 0.90000000000000002 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean rowV-ground 0.80000000000000004 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean rowV-ground 0.69999999999999996 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean rowV-ground 0.59999999999999998 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean rowV-ground 0.5 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean rowV-ground 0.40000000000000002 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean rowV-ground 0.29999999999999999 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean rowV-ground 0.20000000000000001 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean rowV-ground 0.10000000000000001 class Kept bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels none
RUN clean rowV-X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean rowV-X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean rowV-X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean rowV-X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 labels none
RUN clean rowV-X0 0.5 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels V(10,0) +1, V(10,11) -1
RUN clean rowV-X0 0.40000000000000002 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels V(10,0) +1, V(10,11) -1
RUN clean rowV-X0 0.29999999999999999 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels V(10,0) +1, V(10,11) -1
RUN clean rowV-X0 0.20000000000000001 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels V(10,0) +1, V(10,11) -1
RUN clean rowV-X0 0.10000000000000001 class Empty bottom [] E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 labels V(10,0) +1, V(10,11) -1
RUN clean rowV-P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean rowV-P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean rowV-P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean rowV-P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean rowV-P3 0.5 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean rowV-P3 0.40000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean rowV-P3 0.29999999999999999 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean rowV-P3 0.20000000000000001 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140643 labels none
RUN clean rowV-P3 0.10000000000000001 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140643 labels none
REPRO rowH ground PASS
REPRO rowH X0 PASS
REPRO rowH P3 PASS
REPRO rowH X0-line2 PASS
REPRO rowH X0-line4 PASS
REPRO rowH X0-line10 PASS
REPRO rowH P3-line2 PASS
REPRO rowH two-bit PASS
REPRO rowV ground PASS
REPRO rowV X0 PASS
REPRO rowV P3 PASS
PACE clean runs 685 seconds 101.959 per 0.149
LETTER0 PASS
LETTER1 CLEAN
REPRINT P3 0.9:K | 0.8:K | 0.7:K | 0.6:K | 0.5:Empty [] H(8,0) -1, H(9,0) +1, H(10,0) -1 | 0.4:Empty [] H(8,0) -1, H(9,0) +1, H(10,0) -1 | 0.3:Empty [] H(8,0) -1, H(9,0) +1, H(10,0) -1 | 0.2:Empty [] H(8,0) -1, H(9,0) +1, H(10,0) -1 | 0.1:Empty [] H(8,0) -1, H(9,0) +1, H(10,0) -1
REPRINT ground 0.9:K | 0.8:K | 0.7:K | 0.6:K | 0.5:K | 0.4:K | 0.3:K | 0.2:K | 0.1:K
REPRINT X0 0.9:K | 0.8:K | 0.7:K | 0.6:K | 0.5:K | 0.4:Empty [] H(9,0) +1, H(10,0) -1 | 0.3:Empty [] H(9,0) +1, H(10,0) -1 | 0.2:Empty [] H(9,0) +1, H(10,0) -1 | 0.1:Empty [] H(9,0) +1, H(10,0) -1
REPRINT X0-line10 0.9:K | 0.8:K | 0.7:K | 0.6:K | 0.5:K | 0.4:K | 0.3:K | 0.2:K | 0.1:K
REPRINT P3-line2 0.9:K | 0.8:K | 0.7:K | 0.6:K | 0.5:K | 0.4:K | 0.3:K | 0.2:K | 0.1:K
REPRINT two-bit 0.9:K | 0.8:K | 0.7:K | 0.6:K | 0.5:K | 0.4:Line 4 [45, 46, 57, 58] H(9,0) +1, H(10,0) -1 | 0.3:Line 4 [45, 46, 57, 58] H(9,0) +1, H(10,0) -1 | 0.2:Line 4 [45, 46, 57, 58] H(9,0) +1, H(10,0) -1 | 0.1:Line 4 [45, 46, 57, 58] H(9,0) +1, H(10,0) -1
REPRINT X0-line2 0.9:K | 0.8:K | 0.7:K | 0.6:K | 0.5:K | 0.4:K | 0.3:K | 0.2:K | 0.1:K
REPRINT X0-line4 0.9:K | 0.8:K | 0.7:K | 0.6:K | 0.5:K | 0.4:K | 0.3:K | 0.2:K | 0.1:K
REPRINT rowV-ground 0.9:K | 0.8:K | 0.7:K | 0.6:K | 0.5:K | 0.4:K | 0.3:K | 0.2:K | 0.1:K
REPRINT rowV-X0 0.9:K | 0.8:K | 0.7:K | 0.6:K | 0.5:Empty [] V(10,0) +1, V(10,11) -1 | 0.4:Empty [] V(10,0) +1, V(10,11) -1 | 0.3:Empty [] V(10,0) +1, V(10,11) -1 | 0.2:Empty [] V(10,0) +1, V(10,11) -1 | 0.1:Empty [] V(10,0) +1, V(10,11) -1
REPRINT rowV-P3 0.9:K | 0.8:K | 0.7:K | 0.6:K | 0.5:K | 0.4:K | 0.3:K | 0.2:K | 0.1:K
ROW FLUSH clean
DRAW RELAX 0
START draw P3 PASS E -1133.510052408478 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1138.742878663766 set [] index 0 zero 1 labels none
START draw X0 PASS E -1134.716654244013 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1134.832472146928 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1133.669332545348 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1131.152419658137 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-0 J16 1.014077847979731 T16 0.96908174261135982 Ic16 1.7248629056547329 J18 0.99128525098590603 T18 0.91302630985999189 Ic18 1.5310453052370889 J20 0.92900147047874959 T20 0.94945499389754939 Ic20 1.5169573128865179 weak 6 H(3,0) Ic 1.4829767942083496
RUN draw-0 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.510052408478 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237978495202 labels none
RUN draw-0 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.510052408478 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237978495202 labels none
RUN draw-0 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.510052408478 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237978495202 labels none
RUN draw-0 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.510052408478 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237978495202 labels none
RUN draw-0 P3 0.5 class Left bottom [8, 9, 140, 141] E -1134.762703424615 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237870981808 labels H(10,0) -1
RUN draw-0 P3 0.40000000000000002 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-0 P3 0.29999999999999999 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-0 P3 0.20000000000000001 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-0 P3 0.10000000000000001 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-0 P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.510052408478 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237978495202 labels none
RUN draw-0 P3-bisect 0.52500000000000002 class Left bottom [8, 9, 140, 141] E -1134.762703424615 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237870981808 labels H(10,0) -1
RUN draw-0 P3-bisect 0.53750000000000009 class Left bottom [8, 9, 140, 141] E -1134.762703424615 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237870981808 labels H(10,0) -1
RUN draw-0 P3-bisect 0.54375000000000007 class Left bottom [8, 9, 140, 141] E -1134.762703424615 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237870981808 labels H(10,0) -1
RUN draw-0 P3-bisect 0.546875 class Left bottom [8, 9, 140, 141] E -1134.762703424615 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237870981808 labels H(10,0) -1
RUN draw-0 P3-bisect 0.54843750000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.510052408478 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237978495202 labels none
RUN draw-0 P3-bisect 0.54765624999999996 class Left bottom [8, 9, 140, 141] E -1134.762703424615 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237870981808 labels H(10,0) -1
COLLAPSE draw-0 P3 level 0.54804687500000004 lo 0.54765624999999996 hi 0.54843750000000002 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-0 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-0 P3 0.52500000000000002 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-0 P3 0.53750000000000009 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-0 P3 0.54375000000000007 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-0 P3 0.546875 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-0 P3 0.54765624999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-0 ground 0.90000000000000002 class Kept bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels none
RUN draw-0 ground 0.80000000000000004 class Kept bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels none
RUN draw-0 ground 0.69999999999999996 class Kept bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels none
RUN draw-0 ground 0.59999999999999998 class Kept bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels none
RUN draw-0 ground 0.5 class Kept bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels none
RUN draw-0 ground 0.40000000000000002 class Kept bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels none
RUN draw-0 ground 0.29999999999999999 class Kept bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels none
RUN draw-0 ground 0.20000000000000001 class Kept bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels none
RUN draw-0 ground 0.10000000000000001 class Kept bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels none
RUN draw-0 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1134.716654244013 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238179626194 labels none
RUN draw-0 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1134.716654244013 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238179626194 labels none
RUN draw-0 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1134.716654244013 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238179626194 labels none
RUN draw-0 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1134.716654244013 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238179626194 labels none
RUN draw-0 X0 0.5 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(9,0) +1, H(10,0) -1
RUN draw-0 X0 0.40000000000000002 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(9,0) +1, H(10,0) -1
RUN draw-0 X0 0.29999999999999999 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(9,0) +1, H(10,0) -1
RUN draw-0 X0 0.20000000000000001 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(9,0) +1, H(10,0) -1
RUN draw-0 X0 0.10000000000000001 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(9,0) +1, H(10,0) -1
RUN draw-0 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1134.716654244013 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238179626194 labels none
RUN draw-0 X0-bisect 0.52500000000000002 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(9,0) +1, H(10,0) -1
RUN draw-0 X0-bisect 0.53750000000000009 class Kept bottom [9, 10, 141, 142] E -1134.716654244013 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238179626194 labels none
RUN draw-0 X0-bisect 0.53125 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(9,0) +1, H(10,0) -1
RUN draw-0 X0-bisect 0.53437500000000004 class Kept bottom [9, 10, 141, 142] E -1134.716654244013 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238179626194 labels none
RUN draw-0 X0-bisect 0.53281250000000002 class Empty bottom [] E -1138.742878663766 set [] index 0 zero 1 lambda1 0.240207361960 labels H(9,0) +1, H(10,0) -1
RUN draw-0 X0-bisect 0.53359375000000009 class Kept bottom [9, 10, 141, 142] E -1134.716654244013 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238179626194 labels none
COLLAPSE draw-0 X0 level 0.533203125 lo 0.53281250000000002 hi 0.53359375000000009 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-0 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1134.832472146928 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238569751233 labels none
RUN draw-0 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1134.832472146928 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238569751233 labels none
RUN draw-0 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1134.832472146928 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238569751233 labels none
RUN draw-0 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1134.832472146928 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238569751233 labels none
RUN draw-0 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1134.832472146928 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238569751233 labels none
RUN draw-0 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1134.832472146928 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238569751233 labels none
RUN draw-0 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1134.832472146928 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238569751233 labels none
RUN draw-0 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1134.832472146928 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238569751233 labels none
RUN draw-0 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1134.832472146928 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238569751233 labels none
RUN draw-0 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.669332545348 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238282897954 labels none
RUN draw-0 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.669332545348 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238282897954 labels none
RUN draw-0 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.669332545348 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238282897954 labels none
RUN draw-0 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.669332545348 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238282897954 labels none
RUN draw-0 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.669332545348 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238282897954 labels none
RUN draw-0 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.669332545348 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238282897954 labels none
RUN draw-0 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.669332545348 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238282897954 labels none
RUN draw-0 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.669332545348 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238282897954 labels none
RUN draw-0 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.669332545348 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238282897954 labels none
RUN draw-0 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.152419658137 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236675499110 labels none
RUN draw-0 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.152419658137 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236675499110 labels none
RUN draw-0 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.152419658137 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236675499110 labels none
RUN draw-0 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.152419658137 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236675499110 labels none
RUN draw-0 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1135.016217919321 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238759282178 labels H(9,0) +1, H(10,0) -1
RUN draw-0 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1135.016217919321 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238759282178 labels H(9,0) +1, H(10,0) -1
RUN draw-0 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1135.016217919321 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238759282178 labels H(9,0) +1, H(10,0) -1
RUN draw-0 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1135.016217919321 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238759282178 labels H(9,0) +1, H(10,0) -1
RUN draw-0 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1135.016217919321 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238759282178 labels H(9,0) +1, H(10,0) -1
LANDING draw-0 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-0 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 0
DRAW RELAX 1
START draw P3 PASS E -1127.956777816690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1133.331431151756 set [] index 0 zero 1 labels none
START draw X0 PASS E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1129.505961546926 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1127.875662089920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1125.638141821400 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-1 J16 1.0020470690918888 T16 0.95741240722224874 Ic16 1.6612632105083791 J18 1.0091766939764035 T18 0.90400037700253721 Ic18 1.540918263598827 J20 0.94943750525786086 T20 0.96420463134440182 Ic20 1.5967712540963752 weak 10 H(5,0) Ic 1.4757148250936467
RUN draw-1 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.956777816690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237230412493 labels none
RUN draw-1 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.956777816690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237230412493 labels none
RUN draw-1 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.956777816690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237230412493 labels none
RUN draw-1 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.956777816690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237230412493 labels none
RUN draw-1 P3 0.5 class Empty bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-1 P3 0.40000000000000002 class Empty bottom [] E -1133.331431151757 set [] index 0 zero 1 lambda1 0.239941216984 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-1 P3 0.29999999999999999 class Empty bottom [] E -1133.331431151757 set [] index 0 zero 1 lambda1 0.239941216984 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-1 P3 0.20000000000000001 class Empty bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-1 P3 0.10000000000000001 class Empty bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-1 P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.956777816690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237230412493 labels none
RUN draw-1 P3-bisect 0.52500000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.956777816690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237230412493 labels none
RUN draw-1 P3-bisect 0.51249999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.956777816690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237230412493 labels none
RUN draw-1 P3-bisect 0.50624999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.956777816690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237230412493 labels none
RUN draw-1 P3-bisect 0.50312500000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.956777816690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237230412493 labels none
RUN draw-1 P3-bisect 0.50156250000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.956777816690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237230412493 labels none
RUN draw-1 P3-bisect 0.50078124999999996 class Empty bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
COLLAPSE draw-1 P3 level 0.50117187500000004 lo 0.50078124999999996 hi 0.50156250000000002 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-1 ground 0.90000000000000002 class Kept bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels none
RUN draw-1 ground 0.80000000000000004 class Kept bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels none
RUN draw-1 ground 0.69999999999999996 class Kept bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels none
RUN draw-1 ground 0.59999999999999998 class Kept bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels none
RUN draw-1 ground 0.5 class Kept bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels none
RUN draw-1 ground 0.40000000000000002 class Kept bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels none
RUN draw-1 ground 0.29999999999999999 class Kept bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels none
RUN draw-1 ground 0.20000000000000001 class Kept bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels none
RUN draw-1 ground 0.10000000000000001 class Kept bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels none
RUN draw-1 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238023131976 labels none
RUN draw-1 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238023131976 labels none
RUN draw-1 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238023131976 labels none
RUN draw-1 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238023131976 labels none
RUN draw-1 X0 0.5 class Empty bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels H(9,0) +1, H(10,0) -1
RUN draw-1 X0 0.40000000000000002 class Empty bottom [] E -1133.331431151757 set [] index 0 zero 1 lambda1 0.239941216984 labels H(9,0) +1, H(10,0) -1
RUN draw-1 X0 0.29999999999999999 class Empty bottom [] E -1133.331431151757 set [] index 0 zero 1 lambda1 0.239941216984 labels H(9,0) +1, H(10,0) -1
RUN draw-1 X0 0.20000000000000001 class Empty bottom [] E -1133.331431151757 set [] index 0 zero 1 lambda1 0.239941216984 labels H(9,0) +1, H(10,0) -1
RUN draw-1 X0 0.10000000000000001 class Empty bottom [] E -1133.331431151756 set [] index 0 zero 1 lambda1 0.239941216984 labels H(9,0) +1, H(10,0) -1
RUN draw-1 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238023131976 labels none
RUN draw-1 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238023131976 labels none
RUN draw-1 X0-bisect 0.51249999999999996 class Kept bottom [9, 10, 141, 142] E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238023131976 labels none
RUN draw-1 X0-bisect 0.50624999999999998 class Kept bottom [9, 10, 141, 142] E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238023131976 labels none
RUN draw-1 X0-bisect 0.50312500000000004 class Kept bottom [9, 10, 141, 142] E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238023131976 labels none
RUN draw-1 X0-bisect 0.50156250000000002 class Kept bottom [9, 10, 141, 142] E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238023131976 labels none
RUN draw-1 X0-bisect 0.50078124999999996 class Kept bottom [9, 10, 141, 142] E -1129.462482173506 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238023131976 labels none
COLLAPSE draw-1 X0 level 0.50039062499999998 lo 0.5 hi 0.50078124999999996 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-1 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1129.505961546926 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237303350324 labels none
RUN draw-1 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1129.505961546926 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237303350324 labels none
RUN draw-1 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1129.505961546926 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237303350324 labels none
RUN draw-1 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1129.505961546926 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237303350324 labels none
RUN draw-1 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1129.505961546926 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237303350324 labels none
RUN draw-1 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1129.505961546926 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237303350324 labels none
RUN draw-1 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1129.505961546926 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237303350324 labels none
RUN draw-1 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1129.505961546926 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237303350324 labels none
RUN draw-1 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1129.505961546926 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237303350324 labels none
RUN draw-1 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1127.875662089920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238328966448 labels none
RUN draw-1 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1127.875662089920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238328966448 labels none
RUN draw-1 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1127.875662089920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238328966448 labels none
RUN draw-1 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1127.875662089920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238328966448 labels none
RUN draw-1 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1127.875662089920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238328966448 labels none
RUN draw-1 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1127.875662089920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238328966448 labels none
RUN draw-1 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1127.875662089920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238328966448 labels none
RUN draw-1 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1127.875662089920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238328966448 labels none
RUN draw-1 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1127.875662089920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238328966448 labels none
RUN draw-1 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.638141821400 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235701383269 labels none
RUN draw-1 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.638141821400 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235701383269 labels none
RUN draw-1 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.638141821400 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235701383269 labels none
RUN draw-1 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.638141821400 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235701383269 labels none
RUN draw-1 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.638141821400 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235701383269 labels none
RUN draw-1 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1129.347216546725 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237753548896 labels H(9,0) +1, H(10,0) -1
RUN draw-1 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1129.347216546725 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237753548896 labels H(9,0) +1, H(10,0) -1
RUN draw-1 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1129.347216546725 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237753548896 labels H(9,0) +1, H(10,0) -1
RUN draw-1 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1129.347216546725 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237753548896 labels H(9,0) +1, H(10,0) -1
LANDING draw-1 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-1 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 1
DRAW RELAX 2
START draw P3 PASS E -1133.752866206184 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1139.018375927938 set [] index 0 zero 1 labels none
START draw X0 PASS E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1135.153521094276 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1133.596639452004 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1131.403665400370 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-2 J16 1.0135518884732977 T16 0.94554419265708078 Ic16 1.6435652106097476 J18 1.0207172060856682 T18 0.98451961545726197 Ic18 1.8155440679817267 J20 0.99305581819119304 T20 0.95402647502355298 Ic20 1.6354480598432024 weak 2 H(1,0) Ic 1.4968368347256149
RUN draw-2 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.752866206184 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238560211966 labels none
RUN draw-2 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.752866206184 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238560211966 labels none
RUN draw-2 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.752866206184 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238560211966 labels none
RUN draw-2 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.752866206184 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238560211966 labels none
RUN draw-2 P3 0.5 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.752866206184 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238560211966 labels none
RUN draw-2 P3 0.40000000000000002 class Right bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels H(8,0) -1
RUN draw-2 P3 0.29999999999999999 class Empty bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-2 P3 0.20000000000000001 class Empty bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-2 P3 0.10000000000000001 class Empty bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-2 P3-bisect 0.45000000000000001 class Right bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels H(8,0) -1
RUN draw-2 P3-bisect 0.47499999999999998 class Right bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels H(8,0) -1
RUN draw-2 P3-bisect 0.48749999999999999 class Right bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels H(8,0) -1
RUN draw-2 P3-bisect 0.49375000000000002 class Right bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels H(8,0) -1
RUN draw-2 P3-bisect 0.49687500000000001 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.752866206184 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238560211966 labels none
RUN draw-2 P3-bisect 0.49531250000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.752866206184 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238560211966 labels none
RUN draw-2 P3-bisect 0.49453125000000003 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.752866206184 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238560211966 labels none
COLLAPSE draw-2 P3 level 0.494140625 lo 0.49375000000000002 hi 0.49453125000000003 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-2 P3 0.40000000000000002 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-2 P3 0.45000000000000001 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-2 P3 0.47499999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-2 P3 0.48749999999999999 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-2 P3 0.49375000000000002 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-2 ground 0.90000000000000002 class Kept bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels none
RUN draw-2 ground 0.80000000000000004 class Kept bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels none
RUN draw-2 ground 0.69999999999999996 class Kept bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels none
RUN draw-2 ground 0.59999999999999998 class Kept bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels none
RUN draw-2 ground 0.5 class Kept bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels none
RUN draw-2 ground 0.40000000000000002 class Kept bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels none
RUN draw-2 ground 0.29999999999999999 class Kept bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels none
RUN draw-2 ground 0.20000000000000001 class Kept bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels none
RUN draw-2 ground 0.10000000000000001 class Kept bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels none
RUN draw-2 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels none
RUN draw-2 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels none
RUN draw-2 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels none
RUN draw-2 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels none
RUN draw-2 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels none
RUN draw-2 X0 0.40000000000000002 class Kept bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels none
RUN draw-2 X0 0.29999999999999999 class Empty bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels H(9,0) +1, H(10,0) -1
RUN draw-2 X0 0.20000000000000001 class Empty bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels H(9,0) +1, H(10,0) -1
RUN draw-2 X0 0.10000000000000001 class Empty bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels H(9,0) +1, H(10,0) -1
RUN draw-2 X0-bisect 0.34999999999999998 class Empty bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels H(9,0) +1, H(10,0) -1
RUN draw-2 X0-bisect 0.375 class Empty bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels H(9,0) +1, H(10,0) -1
RUN draw-2 X0-bisect 0.38750000000000001 class Empty bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels H(9,0) +1, H(10,0) -1
RUN draw-2 X0-bisect 0.39375000000000004 class Empty bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels H(9,0) +1, H(10,0) -1
RUN draw-2 X0-bisect 0.39687500000000003 class Empty bottom [] E -1139.018375927938 set [] index 0 zero 1 lambda1 0.241227275339 labels H(9,0) +1, H(10,0) -1
RUN draw-2 X0-bisect 0.3984375 class Kept bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels none
RUN draw-2 X0-bisect 0.39765625000000004 class Kept bottom [9, 10, 141, 142] E -1135.067926611711 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239515378422 labels none
COLLAPSE draw-2 X0 level 0.39726562500000007 lo 0.39687500000000003 hi 0.39765625000000004 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-2 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1135.153521094276 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238932556382 labels none
RUN draw-2 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1135.153521094276 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238932556382 labels none
RUN draw-2 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1135.153521094276 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238932556382 labels none
RUN draw-2 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1135.153521094276 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238932556382 labels none
RUN draw-2 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1135.153521094276 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238932556382 labels none
RUN draw-2 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1135.153521094276 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238932556382 labels none
RUN draw-2 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1135.153521094276 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238932556382 labels none
RUN draw-2 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1135.153521094276 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238932556382 labels none
RUN draw-2 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1135.153521094276 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238932556382 labels none
RUN draw-2 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.596639452004 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237559579021 labels none
RUN draw-2 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.596639452004 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237559579021 labels none
RUN draw-2 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.596639452004 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237559579021 labels none
RUN draw-2 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.596639452004 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237559579021 labels none
RUN draw-2 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.596639452004 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237559579021 labels none
RUN draw-2 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.596639452004 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237559579021 labels none
RUN draw-2 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.596639452004 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237559579021 labels none
RUN draw-2 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.596639452004 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237559579021 labels none
RUN draw-2 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.596639452004 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237559579021 labels none
RUN draw-2 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.403665400370 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237302788017 labels none
RUN draw-2 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.403665400370 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237302788017 labels none
RUN draw-2 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.403665400370 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237302788017 labels none
RUN draw-2 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.403665400370 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237302788017 labels none
RUN draw-2 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.403665400370 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237302788017 labels none
RUN draw-2 two-bit 0.40000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.403665400370 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237302788017 labels none
RUN draw-2 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1135.193016936937 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238835382468 labels H(9,0) +1, H(10,0) -1
RUN draw-2 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1135.193016936937 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238835382468 labels H(9,0) +1, H(10,0) -1
RUN draw-2 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1135.193016936937 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238835382468 labels H(9,0) +1, H(10,0) -1
LANDING draw-2 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Kept 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-2 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Kept 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 2
DRAW RELAX 3
START draw P3 PASS E -1132.482250503066 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1137.839494574589 set [] index 0 zero 1 labels none
START draw X0 PASS E -1133.779935989482 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1133.897927058671 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1132.496179656523 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1129.869058975401 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-3 J16 1.0217490478280224 T16 0.93887082253556975 Ic16 1.6384119553795424 J18 0.99891409066519188 T18 0.9345152638007701 Ic18 1.5907543679550644 J20 0.99686388366127043 T20 0.96479992475825871 Ic20 1.6787634828184996 weak 6 H(3,0) Ic 1.4961125134568842
RUN draw-3 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.482250503066 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238353836865 labels none
RUN draw-3 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.482250503066 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238353836865 labels none
RUN draw-3 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.482250503066 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238353836865 labels none
RUN draw-3 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.482250503066 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238353836865 labels none
RUN draw-3 P3 0.5 class Right bottom [9, 10, 141, 142] E -1133.779935989482 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238520338524 labels H(8,0) -1
RUN draw-3 P3 0.40000000000000002 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-3 P3 0.29999999999999999 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-3 P3 0.20000000000000001 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-3 P3 0.10000000000000001 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-3 P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.482250503066 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238353836865 labels none
RUN draw-3 P3-bisect 0.52500000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.482250503066 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238353836865 labels none
RUN draw-3 P3-bisect 0.51249999999999996 class Right bottom [9, 10, 141, 142] E -1133.779935989482 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238520338524 labels H(8,0) -1
RUN draw-3 P3-bisect 0.51875000000000004 class Right bottom [9, 10, 141, 142] E -1133.779935989482 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238520338524 labels H(8,0) -1
RUN draw-3 P3-bisect 0.52187500000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.482250503066 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238353836865 labels none
RUN draw-3 P3-bisect 0.52031250000000007 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.482250503066 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238353836865 labels none
RUN draw-3 P3-bisect 0.51953125 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.482250503066 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238353836865 labels none
COLLAPSE draw-3 P3 level 0.51914062500000002 lo 0.51875000000000004 hi 0.51953125 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-3 P3 0.5 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-3 P3 0.51249999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-3 P3 0.51875000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-3 ground 0.90000000000000002 class Kept bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels none
RUN draw-3 ground 0.80000000000000004 class Kept bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels none
RUN draw-3 ground 0.69999999999999996 class Kept bottom [] E -1137.839494574588 set [] index 0 zero 1 lambda1 0.240756262034 labels none
RUN draw-3 ground 0.59999999999999998 class Kept bottom [] E -1137.839494574588 set [] index 0 zero 1 lambda1 0.240756262034 labels none
RUN draw-3 ground 0.5 class Kept bottom [] E -1137.839494574588 set [] index 0 zero 1 lambda1 0.240756262034 labels none
RUN draw-3 ground 0.40000000000000002 class Kept bottom [] E -1137.839494574588 set [] index 0 zero 1 lambda1 0.240756262034 labels none
RUN draw-3 ground 0.29999999999999999 class Kept bottom [] E -1137.839494574588 set [] index 0 zero 1 lambda1 0.240756262034 labels none
RUN draw-3 ground 0.20000000000000001 class Kept bottom [] E -1137.839494574588 set [] index 0 zero 1 lambda1 0.240756262034 labels none
RUN draw-3 ground 0.10000000000000001 class Kept bottom [] E -1137.839494574588 set [] index 0 zero 1 lambda1 0.240756262034 labels none
RUN draw-3 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1133.779935989482 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238520338524 labels none
RUN draw-3 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1133.779935989482 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238520338524 labels none
RUN draw-3 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1133.779935989482 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238520338524 labels none
RUN draw-3 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1133.779935989482 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238520338524 labels none
RUN draw-3 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1133.779935989482 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238520338524 labels none
RUN draw-3 X0 0.40000000000000002 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(9,0) +1, H(10,0) -1
RUN draw-3 X0 0.29999999999999999 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(9,0) +1, H(10,0) -1
RUN draw-3 X0 0.20000000000000001 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(9,0) +1, H(10,0) -1
RUN draw-3 X0 0.10000000000000001 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(9,0) +1, H(10,0) -1
RUN draw-3 X0-bisect 0.45000000000000001 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(9,0) +1, H(10,0) -1
RUN draw-3 X0-bisect 0.47499999999999998 class Kept bottom [9, 10, 141, 142] E -1133.779935989482 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238520338524 labels none
RUN draw-3 X0-bisect 0.46250000000000002 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(9,0) +1, H(10,0) -1
RUN draw-3 X0-bisect 0.46875 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(9,0) +1, H(10,0) -1
RUN draw-3 X0-bisect 0.47187499999999999 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(9,0) +1, H(10,0) -1
RUN draw-3 X0-bisect 0.47343749999999996 class Empty bottom [] E -1137.839494574589 set [] index 0 zero 1 lambda1 0.240756262034 labels H(9,0) +1, H(10,0) -1
RUN draw-3 X0-bisect 0.47421874999999997 class Kept bottom [9, 10, 141, 142] E -1133.779935989482 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238520338524 labels none
COLLAPSE draw-3 X0 level 0.47382812499999993 lo 0.47343749999999996 hi 0.47421874999999997 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-3 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1133.897927058671 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239421438406 labels none
RUN draw-3 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1133.897927058671 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239421438406 labels none
RUN draw-3 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1133.897927058671 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239421438406 labels none
RUN draw-3 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1133.897927058671 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239421438406 labels none
RUN draw-3 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1133.897927058671 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239421438406 labels none
RUN draw-3 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1133.897927058671 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239421438406 labels none
RUN draw-3 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1133.897927058671 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239421438406 labels none
RUN draw-3 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1133.897927058671 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239421438406 labels none
RUN draw-3 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1133.897927058671 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239421438406 labels none
RUN draw-3 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.496179656523 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238342549867 labels none
RUN draw-3 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.496179656523 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238342549867 labels none
RUN draw-3 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.496179656523 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238342549867 labels none
RUN draw-3 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.496179656523 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238342549867 labels none
RUN draw-3 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.496179656523 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238342549867 labels none
RUN draw-3 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.496179656523 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238342549867 labels none
RUN draw-3 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.496179656523 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238342549867 labels none
RUN draw-3 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.496179656523 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238342549867 labels none
RUN draw-3 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.496179656523 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238342549867 labels none
RUN draw-3 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.869058975401 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237008555728 labels none
RUN draw-3 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.869058975401 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237008555728 labels none
RUN draw-3 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.869058975401 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237008555728 labels none
RUN draw-3 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.869058975401 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237008555728 labels none
RUN draw-3 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.869058975401 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237008555728 labels none
RUN draw-3 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1133.763364097108 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238907361492 labels H(9,0) +1, H(10,0) -1
RUN draw-3 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1133.763364097108 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238907361492 labels H(9,0) +1, H(10,0) -1
RUN draw-3 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1133.763364097108 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238907361492 labels H(9,0) +1, H(10,0) -1
RUN draw-3 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1133.763364097108 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238907361492 labels H(9,0) +1, H(10,0) -1
LANDING draw-3 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-3 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 3
DRAW RELAX 4
START draw P3 PASS E -1129.183835739009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1134.524937538399 set [] index 0 zero 1 labels none
START draw X0 PASS E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1130.470628271053 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1129.311859980903 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1126.709089754971 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-4 J16 0.95754442171362786 T16 0.90614919240312908 Ic16 1.4659836052768602 J18 0.97396738618614975 T18 0.93818896223664183 Ic18 1.5600723129706779 J20 0.96307491097811182 T20 0.9650996648665946 Ic20 1.6229552959607478 weak 0 H(0,0) Ic 1.3927541741755121
RUN draw-4 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.183835739008 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238699939440 labels none
RUN draw-4 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.183835739008 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238699939440 labels none
RUN draw-4 P3 0.69999999999999996 class Right bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels H(8,0) -1
RUN draw-4 P3 0.59999999999999998 class Right bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels H(8,0) -1
RUN draw-4 P3 0.5 class Right bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels H(8,0) -1
RUN draw-4 P3 0.40000000000000002 class Empty bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-4 P3 0.29999999999999999 class Empty bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-4 P3 0.20000000000000001 class Empty bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-4 P3 0.10000000000000001 class Empty bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-4 P3-bisect 0.75 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.183835739009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238699939440 labels none
RUN draw-4 P3-bisect 0.72499999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.183835739008 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238699939440 labels none
RUN draw-4 P3-bisect 0.71249999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.183835739009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238699939440 labels none
RUN draw-4 P3-bisect 0.70624999999999993 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.183835739008 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238699939440 labels none
RUN draw-4 P3-bisect 0.703125 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.183835739009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238699939440 labels none
RUN draw-4 P3-bisect 0.70156249999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.183835739009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238699939440 labels none
RUN draw-4 P3-bisect 0.70078124999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.183835739008 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238699939440 labels none
COLLAPSE draw-4 P3 level 0.70039062499999993 lo 0.69999999999999996 hi 0.70078124999999991 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-4 P3 0.69999999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-4 P3 0.59999999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-4 P3 0.5 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-4 ground 0.90000000000000002 class Kept bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels none
RUN draw-4 ground 0.80000000000000004 class Kept bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels none
RUN draw-4 ground 0.69999999999999996 class Kept bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels none
RUN draw-4 ground 0.59999999999999998 class Kept bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels none
RUN draw-4 ground 0.5 class Kept bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels none
RUN draw-4 ground 0.40000000000000002 class Kept bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels none
RUN draw-4 ground 0.29999999999999999 class Kept bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels none
RUN draw-4 ground 0.20000000000000001 class Kept bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels none
RUN draw-4 ground 0.10000000000000001 class Kept bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels none
RUN draw-4 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels none
RUN draw-4 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels none
RUN draw-4 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels none
RUN draw-4 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels none
RUN draw-4 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels none
RUN draw-4 X0 0.40000000000000002 class Empty bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels H(9,0) +1, H(10,0) -1
RUN draw-4 X0 0.29999999999999999 class Empty bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels H(9,0) +1, H(10,0) -1
RUN draw-4 X0 0.20000000000000001 class Empty bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels H(9,0) +1, H(10,0) -1
RUN draw-4 X0 0.10000000000000001 class Empty bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels H(9,0) +1, H(10,0) -1
RUN draw-4 X0-bisect 0.45000000000000001 class Empty bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels H(9,0) +1, H(10,0) -1
RUN draw-4 X0-bisect 0.47499999999999998 class Empty bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels H(9,0) +1, H(10,0) -1
RUN draw-4 X0-bisect 0.48749999999999999 class Kept bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels none
RUN draw-4 X0-bisect 0.48124999999999996 class Kept bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels none
RUN draw-4 X0-bisect 0.47812499999999997 class Kept bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels none
RUN draw-4 X0-bisect 0.4765625 class Kept bottom [9, 10, 141, 142] E -1130.582434470769 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239237279078 labels none
RUN draw-4 X0-bisect 0.47578124999999999 class Empty bottom [] E -1134.524937538399 set [] index 0 zero 1 lambda1 0.240586640012 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-4 X0 level 0.47617187500000002 lo 0.47578124999999999 hi 0.4765625 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-4 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1130.470628271053 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239166770610 labels none
RUN draw-4 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1130.470628271053 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239166770610 labels none
RUN draw-4 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1130.470628271053 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239166770610 labels none
RUN draw-4 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1130.470628271053 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239166770610 labels none
RUN draw-4 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1130.470628271053 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239166770610 labels none
RUN draw-4 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1130.470628271053 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239166770610 labels none
RUN draw-4 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1130.470628271053 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239166770610 labels none
RUN draw-4 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1130.470628271053 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239166770610 labels none
RUN draw-4 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1130.470628271053 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239166770610 labels none
RUN draw-4 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.311859980903 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238536731434 labels none
RUN draw-4 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.311859980903 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238536731434 labels none
RUN draw-4 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.311859980903 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238536731434 labels none
RUN draw-4 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.311859980903 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238536731434 labels none
RUN draw-4 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.311859980903 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238536731434 labels none
RUN draw-4 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.311859980903 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238536731434 labels none
RUN draw-4 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.311859980903 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238536731434 labels none
RUN draw-4 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.311859980903 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238536731434 labels none
RUN draw-4 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.311859980903 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238536731434 labels none
RUN draw-4 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.709089754971 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237747941112 labels none
RUN draw-4 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.709089754971 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237747941112 labels none
RUN draw-4 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.709089754971 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237747941112 labels none
RUN draw-4 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.709089754971 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237747941112 labels none
RUN draw-4 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.709089754971 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237747941112 labels none
RUN draw-4 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1130.490348869302 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239067611164 labels H(9,0) +1, H(10,0) -1
RUN draw-4 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1130.490348869302 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239067611164 labels H(9,0) +1, H(10,0) -1
RUN draw-4 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1130.490348869302 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239067611164 labels H(9,0) +1, H(10,0) -1
RUN draw-4 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1130.490348869302 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239067611164 labels H(9,0) +1, H(10,0) -1
LANDING draw-4 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-4 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 4
DRAW RELAX 5
START draw P3 PASS E -1132.836627684593 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1138.225411007111 set [] index 0 zero 1 labels none
START draw X0 PASS E -1134.158113485922 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1134.152196028361 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1132.692946919404 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1130.280172774399 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-5 J16 0.99436710911790172 T16 0.86412712366296396 Ic16 1.4531057909651801 J18 1.0156618325310771 T18 0.95707562922203537 Ic18 1.6826988035573827 J20 1.046503214675232 T20 0.91941392935831545 Ic20 1.6302236588537176 weak 16 H(8,0) Ic 1.4531057909651801
RUN draw-5 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.836627684593 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235755203804 labels none
RUN draw-5 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.836627684593 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235755203804 labels none
RUN draw-5 P3 0.69999999999999996 class Right bottom [9, 10, 141, 142] E -1134.158113485922 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels H(8,0) -1
RUN draw-5 P3 0.59999999999999998 class Right bottom [9, 10, 141, 142] E -1134.158113485922 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels H(8,0) -1
RUN draw-5 P3 0.5 class Right bottom [9, 10, 141, 142] E -1134.158113485922 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels H(8,0) -1
RUN draw-5 P3 0.40000000000000002 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-5 P3 0.29999999999999999 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-5 P3 0.20000000000000001 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-5 P3 0.10000000000000001 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-5 P3-bisect 0.75 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.836627684593 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235755203804 labels none
RUN draw-5 P3-bisect 0.72499999999999998 class Right bottom [9, 10, 141, 142] E -1134.158113485922 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels H(8,0) -1
RUN draw-5 P3-bisect 0.73750000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.836627684593 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235755203804 labels none
RUN draw-5 P3-bisect 0.73124999999999996 class Right bottom [9, 10, 141, 142] E -1134.158113485922 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels H(8,0) -1
RUN draw-5 P3-bisect 0.734375 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.836627684593 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235755203804 labels none
RUN draw-5 P3-bisect 0.73281249999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.836627684593 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235755203804 labels none
RUN draw-5 P3-bisect 0.73203124999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.836627684593 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235755203804 labels none
COLLAPSE draw-5 P3 level 0.73164062499999993 lo 0.73124999999999996 hi 0.73203124999999991 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-5 P3 0.69999999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-5 P3 0.59999999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-5 P3 0.5 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-5 P3 0.72499999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-5 P3 0.73124999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-5 ground 0.90000000000000002 class Kept bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels none
RUN draw-5 ground 0.80000000000000004 class Kept bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels none
RUN draw-5 ground 0.69999999999999996 class Kept bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels none
RUN draw-5 ground 0.59999999999999998 class Kept bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels none
RUN draw-5 ground 0.5 class Kept bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels none
RUN draw-5 ground 0.40000000000000002 class Kept bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels none
RUN draw-5 ground 0.29999999999999999 class Kept bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels none
RUN draw-5 ground 0.20000000000000001 class Kept bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels none
RUN draw-5 ground 0.10000000000000001 class Kept bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels none
RUN draw-5 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1134.158113485922 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels none
RUN draw-5 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1134.158113485921 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels none
RUN draw-5 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1134.158113485922 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels none
RUN draw-5 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1134.158113485922 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels none
RUN draw-5 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1134.158113485921 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels none
RUN draw-5 X0 0.40000000000000002 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(9,0) +1, H(10,0) -1
RUN draw-5 X0 0.29999999999999999 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(9,0) +1, H(10,0) -1
RUN draw-5 X0 0.20000000000000001 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(9,0) +1, H(10,0) -1
RUN draw-5 X0 0.10000000000000001 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(9,0) +1, H(10,0) -1
RUN draw-5 X0-bisect 0.45000000000000001 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(9,0) +1, H(10,0) -1
RUN draw-5 X0-bisect 0.47499999999999998 class Kept bottom [9, 10, 141, 142] E -1134.158113485922 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels none
RUN draw-5 X0-bisect 0.46250000000000002 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(9,0) +1, H(10,0) -1
RUN draw-5 X0-bisect 0.46875 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(9,0) +1, H(10,0) -1
RUN draw-5 X0-bisect 0.47187499999999999 class Kept bottom [9, 10, 141, 142] E -1134.158113485922 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238574837646 labels none
RUN draw-5 X0-bisect 0.47031250000000002 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(9,0) +1, H(10,0) -1
RUN draw-5 X0-bisect 0.47109374999999998 class Empty bottom [] E -1138.225411007111 set [] index 0 zero 1 lambda1 0.240549701829 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-5 X0 level 0.47148437499999996 lo 0.47109374999999998 hi 0.47187499999999999 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-5 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1134.152196028361 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239355734260 labels none
RUN draw-5 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1134.152196028361 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239355734260 labels none
RUN draw-5 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1134.152196028361 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239355734260 labels none
RUN draw-5 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1134.152196028361 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239355734260 labels none
RUN draw-5 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1134.152196028361 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239355734260 labels none
RUN draw-5 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1134.152196028361 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239355734260 labels none
RUN draw-5 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1134.152196028361 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239355734260 labels none
RUN draw-5 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1134.152196028361 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239355734260 labels none
RUN draw-5 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1134.152196028361 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239355734260 labels none
RUN draw-5 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.692946919404 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238294788652 labels none
RUN draw-5 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.692946919404 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238294788652 labels none
RUN draw-5 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.692946919404 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238294788652 labels none
RUN draw-5 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.692946919404 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238294788652 labels none
RUN draw-5 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.692946919404 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238294788652 labels none
RUN draw-5 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.692946919404 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238294788652 labels none
RUN draw-5 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.692946919404 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238294788652 labels none
RUN draw-5 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.692946919404 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238294788652 labels none
RUN draw-5 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.692946919404 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238294788652 labels none
RUN draw-5 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.280172774399 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237728323739 labels none
RUN draw-5 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.280172774399 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237728323739 labels none
RUN draw-5 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.280172774399 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237728323739 labels none
RUN draw-5 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.280172774399 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237728323739 labels none
RUN draw-5 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.280172774399 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237728323739 labels none
RUN draw-5 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1134.166065317241 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239671734485 labels H(9,0) +1, H(10,0) -1
RUN draw-5 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1134.166065317241 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239671734485 labels H(9,0) +1, H(10,0) -1
RUN draw-5 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1134.166065317241 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239671734485 labels H(9,0) +1, H(10,0) -1
RUN draw-5 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1134.166065317241 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239671734485 labels H(9,0) +1, H(10,0) -1
LANDING draw-5 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-5 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 5
DRAW RELAX 6
START draw P3 PASS E -1133.753788375947 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1138.832681816650 set [] index 0 zero 1 labels none
START draw X0 PASS E -1134.975293617240 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1134.830798098333 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1133.475797917280 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1131.068738025271 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-6 J16 0.95453945934702933 T16 0.97608488103708246 Ic16 1.6533901668098465 J18 1.0554160289514465 T18 0.94301795692453005 Ic18 1.7040578994740936 J20 0.90122285051442108 T20 0.95263434089816612 Ic20 1.4802822163346507 weak 20 H(10,0) Ic 1.4802822163346507
RUN draw-6 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.753788375947 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239667704621 labels none
RUN draw-6 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.753788375947 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239667704621 labels none
RUN draw-6 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.753788375947 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239667704621 labels none
RUN draw-6 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.753788375947 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239667704621 labels none
RUN draw-6 P3 0.5 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.753788375947 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239667704621 labels none
RUN draw-6 P3 0.40000000000000002 class Empty bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-6 P3 0.29999999999999999 class Empty bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-6 P3 0.20000000000000001 class Empty bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-6 P3 0.10000000000000001 class Empty bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-6 P3-bisect 0.45000000000000001 class Left bottom [8, 9, 140, 141] E -1134.775274522362 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239643369422 labels H(10,0) -1
RUN draw-6 P3-bisect 0.47499999999999998 class Left bottom [8, 9, 140, 141] E -1134.775274522362 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239643369422 labels H(10,0) -1
RUN draw-6 P3-bisect 0.48749999999999999 class Left bottom [8, 9, 140, 141] E -1134.775274522362 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239643369422 labels H(10,0) -1
RUN draw-6 P3-bisect 0.49375000000000002 class Left bottom [8, 9, 140, 141] E -1134.775274522362 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239643369422 labels H(10,0) -1
RUN draw-6 P3-bisect 0.49687500000000001 class Left bottom [8, 9, 140, 141] E -1134.775274522362 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239643369422 labels H(10,0) -1
RUN draw-6 P3-bisect 0.49843749999999998 class Left bottom [8, 9, 140, 141] E -1134.775274522362 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239643369422 labels H(10,0) -1
RUN draw-6 P3-bisect 0.49921874999999999 class Left bottom [8, 9, 140, 141] E -1134.775274522362 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239643369422 labels H(10,0) -1
COLLAPSE draw-6 P3 level 0.49960937500000002 lo 0.49921874999999999 hi 0.5 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-6 P3 0.45000000000000001 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-6 P3 0.47499999999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-6 P3 0.48749999999999999 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-6 P3 0.49375000000000002 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-6 P3 0.49687500000000001 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-6 P3 0.49843749999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-6 P3 0.49921874999999999 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-6 ground 0.90000000000000002 class Kept bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels none
RUN draw-6 ground 0.80000000000000004 class Kept bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels none
RUN draw-6 ground 0.69999999999999996 class Kept bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels none
RUN draw-6 ground 0.59999999999999998 class Kept bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels none
RUN draw-6 ground 0.5 class Kept bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels none
RUN draw-6 ground 0.40000000000000002 class Kept bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels none
RUN draw-6 ground 0.29999999999999999 class Kept bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels none
RUN draw-6 ground 0.20000000000000001 class Kept bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels none
RUN draw-6 ground 0.10000000000000001 class Kept bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels none
RUN draw-6 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1134.975293617240 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239914983281 labels none
RUN draw-6 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1134.975293617240 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239914983281 labels none
RUN draw-6 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1134.975293617240 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239914983281 labels none
RUN draw-6 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1134.975293617240 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239914983281 labels none
RUN draw-6 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1134.975293617240 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239914983281 labels none
RUN draw-6 X0 0.40000000000000002 class Empty bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels H(9,0) +1, H(10,0) -1
RUN draw-6 X0 0.29999999999999999 class Empty bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels H(9,0) +1, H(10,0) -1
RUN draw-6 X0 0.20000000000000001 class Empty bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels H(9,0) +1, H(10,0) -1
RUN draw-6 X0 0.10000000000000001 class Empty bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels H(9,0) +1, H(10,0) -1
RUN draw-6 X0-bisect 0.45000000000000001 class Empty bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels H(9,0) +1, H(10,0) -1
RUN draw-6 X0-bisect 0.47499999999999998 class Kept bottom [9, 10, 141, 142] E -1134.975293617240 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239914983281 labels none
RUN draw-6 X0-bisect 0.46250000000000002 class Kept bottom [9, 10, 141, 142] E -1134.975293617240 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239914983281 labels none
RUN draw-6 X0-bisect 0.45625000000000004 class Empty bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels H(9,0) +1, H(10,0) -1
RUN draw-6 X0-bisect 0.45937500000000003 class Kept bottom [9, 10, 141, 142] E -1134.975293617240 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239914983281 labels none
RUN draw-6 X0-bisect 0.45781250000000007 class Empty bottom [] E -1138.832681816650 set [] index 0 zero 1 lambda1 0.241548520368 labels H(9,0) +1, H(10,0) -1
RUN draw-6 X0-bisect 0.45859375000000002 class Kept bottom [9, 10, 141, 142] E -1134.975293617240 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239914983281 labels none
COLLAPSE draw-6 X0 level 0.45820312500000004 lo 0.45781250000000007 hi 0.45859375000000002 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-6 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1134.830798098333 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239872839578 labels none
RUN draw-6 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1134.830798098333 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239872839578 labels none
RUN draw-6 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1134.830798098333 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239872839578 labels none
RUN draw-6 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1134.830798098333 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239872839578 labels none
RUN draw-6 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1134.830798098333 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239872839578 labels none
RUN draw-6 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1134.830798098333 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239872839578 labels none
RUN draw-6 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1134.830798098333 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239872839578 labels none
RUN draw-6 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1134.830798098333 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239872839578 labels none
RUN draw-6 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1134.830798098333 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239872839578 labels none
RUN draw-6 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.475797917280 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240463569821 labels none
RUN draw-6 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.475797917280 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240463569821 labels none
RUN draw-6 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.475797917280 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240463569821 labels none
RUN draw-6 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.475797917280 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240463569821 labels none
RUN draw-6 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.475797917280 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240463569821 labels none
RUN draw-6 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.475797917280 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240463569821 labels none
RUN draw-6 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.475797917280 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240463569821 labels none
RUN draw-6 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.475797917280 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240463569821 labels none
RUN draw-6 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.475797917280 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240463569821 labels none
RUN draw-6 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.068738025271 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237600137385 labels none
RUN draw-6 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.068738025271 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237600137385 labels none
RUN draw-6 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.068738025271 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237600137385 labels none
RUN draw-6 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.068738025271 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237600137385 labels none
RUN draw-6 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.068738025271 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237600137385 labels none
RUN draw-6 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1134.754291501562 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239100743497 labels H(9,0) +1, H(10,0) -1
RUN draw-6 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1134.754291501562 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239100743497 labels H(9,0) +1, H(10,0) -1
RUN draw-6 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1134.754291501562 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239100743497 labels H(9,0) +1, H(10,0) -1
RUN draw-6 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1134.754291501562 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239100743497 labels H(9,0) +1, H(10,0) -1
LANDING draw-6 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-6 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 6
DRAW RELAX 7
START draw P3 PASS E -1136.381348071903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1141.467886004473 set [] index 0 zero 1 labels none
START draw X0 PASS E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1137.167048543309 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1136.302080477620 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1133.717076941775 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-7 J16 0.93529011136753359 T16 0.92668042080192325 Ic16 1.4719985220968117 J18 0.93675656432447296 T18 0.97488003992321282 Ic18 1.6171988011402922 J20 0.97404061899556704 T20 0.91685289445670726 Ic20 1.5120717287565226 weak 16 H(8,0) Ic 1.4719985220968117
RUN draw-7 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.381348071903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238765578714 labels none
RUN draw-7 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.381348071903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238765578714 labels none
RUN draw-7 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.381348071903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238765578714 labels none
RUN draw-7 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.381348071903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238765578714 labels none
RUN draw-7 P3 0.5 class Empty bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-7 P3 0.40000000000000002 class Empty bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-7 P3 0.29999999999999999 class Empty bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-7 P3 0.20000000000000001 class Empty bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-7 P3 0.10000000000000001 class Empty bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-7 P3-bisect 0.55000000000000004 class Right bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels H(8,0) -1
RUN draw-7 P3-bisect 0.57499999999999996 class Right bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels H(8,0) -1
RUN draw-7 P3-bisect 0.58749999999999991 class Right bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels H(8,0) -1
RUN draw-7 P3-bisect 0.59375 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.381348071903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238765578714 labels none
RUN draw-7 P3-bisect 0.59062499999999996 class Right bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels H(8,0) -1
RUN draw-7 P3-bisect 0.59218749999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.381348071903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238765578714 labels none
RUN draw-7 P3-bisect 0.59140624999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.381348071903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238765578714 labels none
COLLAPSE draw-7 P3 level 0.59101562499999993 lo 0.59062499999999996 hi 0.59140624999999991 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-7 P3 0.55000000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-7 P3 0.57499999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-7 P3 0.58749999999999991 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-7 P3 0.59062499999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-7 ground 0.90000000000000002 class Kept bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels none
RUN draw-7 ground 0.80000000000000004 class Kept bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels none
RUN draw-7 ground 0.69999999999999996 class Kept bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels none
RUN draw-7 ground 0.59999999999999998 class Kept bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels none
RUN draw-7 ground 0.5 class Kept bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels none
RUN draw-7 ground 0.40000000000000002 class Kept bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels none
RUN draw-7 ground 0.29999999999999999 class Kept bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels none
RUN draw-7 ground 0.20000000000000001 class Kept bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels none
RUN draw-7 ground 0.10000000000000001 class Kept bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels none
RUN draw-7 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels none
RUN draw-7 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels none
RUN draw-7 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels none
RUN draw-7 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels none
RUN draw-7 X0 0.5 class Empty bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels H(9,0) +1, H(10,0) -1
RUN draw-7 X0 0.40000000000000002 class Empty bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels H(9,0) +1, H(10,0) -1
RUN draw-7 X0 0.29999999999999999 class Empty bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels H(9,0) +1, H(10,0) -1
RUN draw-7 X0 0.20000000000000001 class Empty bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels H(9,0) +1, H(10,0) -1
RUN draw-7 X0 0.10000000000000001 class Empty bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels H(9,0) +1, H(10,0) -1
RUN draw-7 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels none
RUN draw-7 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels none
RUN draw-7 X0-bisect 0.51249999999999996 class Kept bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels none
RUN draw-7 X0-bisect 0.50624999999999998 class Kept bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels none
RUN draw-7 X0-bisect 0.50312500000000004 class Empty bottom [] E -1141.467886004473 set [] index 0 zero 1 lambda1 0.242478299389 labels H(9,0) +1, H(10,0) -1
RUN draw-7 X0-bisect 0.50468749999999996 class Kept bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels none
RUN draw-7 X0-bisect 0.50390625 class Kept bottom [9, 10, 141, 142] E -1137.581349802512 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241138136144 labels none
COLLAPSE draw-7 X0 level 0.50351562500000002 lo 0.50312500000000004 hi 0.50390625 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-7 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1137.167048543309 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240873074880 labels none
RUN draw-7 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1137.167048543309 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240873074880 labels none
RUN draw-7 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1137.167048543309 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240873074880 labels none
RUN draw-7 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1137.167048543309 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240873074880 labels none
RUN draw-7 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1137.167048543309 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240873074880 labels none
RUN draw-7 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1137.167048543309 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240873074880 labels none
RUN draw-7 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1137.167048543309 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240873074880 labels none
RUN draw-7 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1137.167048543309 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240873074880 labels none
RUN draw-7 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1137.167048543309 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240873074880 labels none
RUN draw-7 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.302080477620 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238704769393 labels none
RUN draw-7 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.302080477620 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238704769393 labels none
RUN draw-7 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.302080477620 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238704769393 labels none
RUN draw-7 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.302080477620 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238704769393 labels none
RUN draw-7 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.302080477620 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238704769393 labels none
RUN draw-7 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.302080477620 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238704769393 labels none
RUN draw-7 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.302080477620 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238704769393 labels none
RUN draw-7 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.302080477620 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238704769393 labels none
RUN draw-7 P3-line2 0.10000000000000001 class Other bottom [9, 20, 21, 22, 32, 33, 34, 141] E -1134.286787926423 set [9, 10, 20, 21, 22, 32, 33, 34, 141, 142] index 0 zero 1 lambda1 0.234634953650 labels H(9,0) -1, H(10,0) +1
RUN draw-7 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.717076941775 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238951938817 labels none
RUN draw-7 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.717076941775 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238951938817 labels none
RUN draw-7 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.717076941775 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238951938817 labels none
RUN draw-7 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.717076941775 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238951938817 labels none
RUN draw-7 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.717076941775 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238951938817 labels none
RUN draw-7 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1137.422894985049 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240220946858 labels H(9,0) +1, H(10,0) -1
RUN draw-7 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1137.422894985049 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240220946858 labels H(9,0) +1, H(10,0) -1
RUN draw-7 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.422894985049 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240220946858 labels H(9,0) +1, H(10,0) -1
RUN draw-7 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.422894985049 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240220946858 labels H(9,0) +1, H(10,0) -1
LANDING draw-7 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-7 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 7
DRAW RELAX 8
START draw P3 PASS E -1134.876510550691 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1140.496172677501 set [] index 0 zero 1 labels none
START draw X0 PASS E -1136.331608807930 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1136.315389438892 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1135.099345385865 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1132.391833842927 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-8 J16 1.0928680141173923 T16 0.96121250705541184 Ic16 1.8260950058990491 J18 0.95169735721346949 T18 0.90110719499376368 Ic18 1.4480295751612386 J20 1.0926610337364713 T20 0.92418058089536737 Ic20 1.7135033342763211 weak 18 H(9,0) Ic 1.4480295751612386
RUN draw-8 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.876510550691 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239610902718 labels none
RUN draw-8 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.876510550691 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239610902718 labels none
RUN draw-8 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.876510550691 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239610902718 labels none
RUN draw-8 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.876510550691 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239610902718 labels none
RUN draw-8 P3 0.5 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-8 P3 0.40000000000000002 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-8 P3 0.29999999999999999 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-8 P3 0.20000000000000001 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-8 P3 0.10000000000000001 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-8 P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.876510550691 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239610902718 labels none
RUN draw-8 P3-bisect 0.52500000000000002 class Left bottom [8, 9, 140, 141] E -1136.363720514889 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240116117942 labels H(10,0) -1
RUN draw-8 P3-bisect 0.53750000000000009 class Left bottom [8, 9, 140, 141] E -1136.363720514889 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240116117942 labels H(10,0) -1
RUN draw-8 P3-bisect 0.54375000000000007 class Left bottom [8, 9, 140, 141] E -1136.363720514889 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240116117942 labels H(10,0) -1
RUN draw-8 P3-bisect 0.546875 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.876510550691 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239610902718 labels none
RUN draw-8 P3-bisect 0.54531250000000009 class Left bottom [8, 9, 140, 141] E -1136.363720514889 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240116117942 labels H(10,0) -1
RUN draw-8 P3-bisect 0.54609375000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.876510550691 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239610902718 labels none
COLLAPSE draw-8 P3 level 0.54570312500000007 lo 0.54531250000000009 hi 0.54609375000000004 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-8 P3 0.52500000000000002 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-8 P3 0.53750000000000009 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-8 P3 0.54375000000000007 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-8 P3 0.54531250000000009 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-8 ground 0.90000000000000002 class Kept bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels none
RUN draw-8 ground 0.80000000000000004 class Kept bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels none
RUN draw-8 ground 0.69999999999999996 class Kept bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels none
RUN draw-8 ground 0.59999999999999998 class Kept bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels none
RUN draw-8 ground 0.5 class Kept bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels none
RUN draw-8 ground 0.40000000000000002 class Kept bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels none
RUN draw-8 ground 0.29999999999999999 class Kept bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels none
RUN draw-8 ground 0.20000000000000001 class Kept bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels none
RUN draw-8 ground 0.10000000000000001 class Kept bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels none
RUN draw-8 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1136.331608807929 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239491780769 labels none
RUN draw-8 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1136.331608807930 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239491780769 labels none
RUN draw-8 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1136.331608807929 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239491780769 labels none
RUN draw-8 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1136.331608807930 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239491780769 labels none
RUN draw-8 X0 0.5 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(9,0) +1, H(10,0) -1
RUN draw-8 X0 0.40000000000000002 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(9,0) +1, H(10,0) -1
RUN draw-8 X0 0.29999999999999999 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(9,0) +1, H(10,0) -1
RUN draw-8 X0 0.20000000000000001 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(9,0) +1, H(10,0) -1
RUN draw-8 X0 0.10000000000000001 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(9,0) +1, H(10,0) -1
RUN draw-8 X0-bisect 0.55000000000000004 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(9,0) +1, H(10,0) -1
RUN draw-8 X0-bisect 0.57499999999999996 class Kept bottom [9, 10, 141, 142] E -1136.331608807930 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239491780769 labels none
RUN draw-8 X0-bisect 0.5625 class Kept bottom [9, 10, 141, 142] E -1136.331608807930 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239491780769 labels none
RUN draw-8 X0-bisect 0.55625000000000002 class Kept bottom [9, 10, 141, 142] E -1136.331608807930 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239491780769 labels none
RUN draw-8 X0-bisect 0.55312500000000009 class Kept bottom [9, 10, 141, 142] E -1136.331608807930 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239491780769 labels none
RUN draw-8 X0-bisect 0.55156250000000007 class Empty bottom [] E -1140.496172677501 set [] index 0 zero 1 lambda1 0.241946047735 labels H(9,0) +1, H(10,0) -1
RUN draw-8 X0-bisect 0.55234375000000013 class Kept bottom [9, 10, 141, 142] E -1136.331608807929 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239491780769 labels none
COLLAPSE draw-8 X0 level 0.55195312500000004 lo 0.55156250000000007 hi 0.55234375000000013 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-8 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1136.315389438892 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240805819255 labels none
RUN draw-8 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1136.315389438892 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240805819255 labels none
RUN draw-8 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1136.315389438892 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240805819255 labels none
RUN draw-8 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1136.315389438892 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240805819255 labels none
RUN draw-8 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1136.315389438892 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240805819255 labels none
RUN draw-8 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1136.315389438892 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240805819255 labels none
RUN draw-8 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1136.315389438892 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240805819255 labels none
RUN draw-8 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1136.315389438892 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240805819255 labels none
RUN draw-8 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1136.315389438892 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240805819255 labels none
RUN draw-8 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.099345385865 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236740520191 labels none
RUN draw-8 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.099345385865 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236740520191 labels none
RUN draw-8 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.099345385865 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236740520191 labels none
RUN draw-8 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.099345385865 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236740520191 labels none
RUN draw-8 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.099345385865 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236740520191 labels none
RUN draw-8 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.099345385865 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236740520191 labels none
RUN draw-8 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.099345385865 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236740520191 labels none
RUN draw-8 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.099345385865 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236740520191 labels none
RUN draw-8 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.099345385865 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236740520191 labels none
RUN draw-8 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.391833842927 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238018759491 labels none
RUN draw-8 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.391833842927 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238018759491 labels none
RUN draw-8 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.391833842926 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238018759491 labels none
RUN draw-8 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.391833842926 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238018759491 labels none
RUN draw-8 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1136.375510490952 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240421588269 labels H(9,0) +1, H(10,0) -1
RUN draw-8 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1136.375510490952 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240421588269 labels H(9,0) +1, H(10,0) -1
RUN draw-8 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1136.375510490952 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240421588269 labels H(9,0) +1, H(10,0) -1
RUN draw-8 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1136.375510490952 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240421588269 labels H(9,0) +1, H(10,0) -1
RUN draw-8 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1136.375510490952 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240421588269 labels H(9,0) +1, H(10,0) -1
LANDING draw-8 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-8 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 8
DRAW RELAX 9
START draw P3 PASS E -1139.504999942955 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1144.746355739542 set [] index 0 zero 1 labels none
START draw X0 PASS E -1140.644997266664 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1140.806737677181 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1139.698588459228 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1136.826559993934 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-9 J16 0.96342110388901914 T16 0.98999999999999999 Ic16 1.7516747343430379 J18 0.99842549181090823 T18 0.95454949615300877 Ic18 1.6459490651678803 J20 1.0118833323184184 T20 0.89656413611342867 Ic20 1.5312836827480336 weak 8 H(4,0) Ic 1.5117908167561565
RUN draw-9 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.504999942955 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239442768168 labels none
RUN draw-9 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.504999942955 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239442768168 labels none
RUN draw-9 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.504999942955 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239442768168 labels none
RUN draw-9 P3 0.59999999999999998 class Left bottom [8, 9, 140, 141] E -1140.779196385165 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240917401587 labels H(10,0) -1
RUN draw-9 P3 0.5 class Left bottom [8, 9, 140, 141] E -1140.779196385165 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240917401587 labels H(10,0) -1
RUN draw-9 P3 0.40000000000000002 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-9 P3 0.29999999999999999 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-9 P3 0.20000000000000001 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-9 P3 0.10000000000000001 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-9 P3-bisect 0.64999999999999991 class Left bottom [8, 9, 140, 141] E -1140.779196385165 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240917401587 labels H(10,0) -1
RUN draw-9 P3-bisect 0.67499999999999993 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.504999942955 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239442768168 labels none
RUN draw-9 P3-bisect 0.66249999999999987 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.504999942955 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239442768168 labels none
RUN draw-9 P3-bisect 0.65624999999999989 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.504999942955 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239442768168 labels none
RUN draw-9 P3-bisect 0.65312499999999996 class Left bottom [8, 9, 140, 141] E -1140.779196385165 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240917401587 labels H(10,0) -1
RUN draw-9 P3-bisect 0.65468749999999987 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.504999942955 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239442768168 labels none
RUN draw-9 P3-bisect 0.65390624999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.504999942955 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239442768168 labels none
COLLAPSE draw-9 P3 level 0.65351562499999993 lo 0.65312499999999996 hi 0.65390624999999991 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-9 P3 0.59999999999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-9 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-9 P3 0.64999999999999991 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-9 P3 0.65312499999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-9 ground 0.90000000000000002 class Kept bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels none
RUN draw-9 ground 0.80000000000000004 class Kept bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels none
RUN draw-9 ground 0.69999999999999996 class Kept bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels none
RUN draw-9 ground 0.59999999999999998 class Kept bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels none
RUN draw-9 ground 0.5 class Kept bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels none
RUN draw-9 ground 0.40000000000000002 class Kept bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels none
RUN draw-9 ground 0.29999999999999999 class Kept bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels none
RUN draw-9 ground 0.20000000000000001 class Kept bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels none
RUN draw-9 ground 0.10000000000000001 class Kept bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels none
RUN draw-9 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1140.644997266664 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241118912945 labels none
RUN draw-9 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1140.644997266664 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241118912945 labels none
RUN draw-9 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1140.644997266664 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241118912945 labels none
RUN draw-9 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1140.644997266664 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241118912945 labels none
RUN draw-9 X0 0.5 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(9,0) +1, H(10,0) -1
RUN draw-9 X0 0.40000000000000002 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(9,0) +1, H(10,0) -1
RUN draw-9 X0 0.29999999999999999 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(9,0) +1, H(10,0) -1
RUN draw-9 X0 0.20000000000000001 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(9,0) +1, H(10,0) -1
RUN draw-9 X0 0.10000000000000001 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(9,0) +1, H(10,0) -1
RUN draw-9 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1140.644997266664 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241118912945 labels none
RUN draw-9 X0-bisect 0.52500000000000002 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(9,0) +1, H(10,0) -1
RUN draw-9 X0-bisect 0.53750000000000009 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(9,0) +1, H(10,0) -1
RUN draw-9 X0-bisect 0.54375000000000007 class Kept bottom [9, 10, 141, 142] E -1140.644997266664 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241118912945 labels none
RUN draw-9 X0-bisect 0.54062500000000013 class Kept bottom [9, 10, 141, 142] E -1140.644997266664 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241118912945 labels none
RUN draw-9 X0-bisect 0.53906250000000011 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(9,0) +1, H(10,0) -1
RUN draw-9 X0-bisect 0.53984375000000018 class Empty bottom [] E -1144.746355739542 set [] index 0 zero 1 lambda1 0.241811332352 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-9 X0 level 0.54023437500000016 lo 0.53984375000000018 hi 0.54062500000000013 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-9 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1140.806737677181 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239918148113 labels none
RUN draw-9 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1140.806737677181 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239918148113 labels none
RUN draw-9 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1140.806737677181 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239918148113 labels none
RUN draw-9 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1140.806737677181 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239918148113 labels none
RUN draw-9 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1140.806737677181 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239918148113 labels none
RUN draw-9 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1140.806737677181 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239918148113 labels none
RUN draw-9 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1140.806737677181 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239918148113 labels none
RUN draw-9 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1140.806737677181 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239918148113 labels none
RUN draw-9 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1140.806737677181 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239918148113 labels none
RUN draw-9 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.698588459228 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238204909575 labels none
RUN draw-9 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.698588459228 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238204909575 labels none
RUN draw-9 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.698588459228 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238204909575 labels none
RUN draw-9 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.698588459228 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238204909575 labels none
RUN draw-9 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.698588459228 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238204909575 labels none
RUN draw-9 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.698588459228 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238204909575 labels none
RUN draw-9 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.698588459228 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238204909575 labels none
RUN draw-9 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.698588459228 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238204909575 labels none
RUN draw-9 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.698588459228 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238204909575 labels none
RUN draw-9 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.826559993934 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239015513810 labels none
RUN draw-9 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.826559993934 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239015513810 labels none
RUN draw-9 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.826559993934 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239015513810 labels none
RUN draw-9 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.826559993934 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239015513810 labels none
RUN draw-9 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1140.728648031653 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240154126896 labels H(9,0) +1, H(10,0) -1
RUN draw-9 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1140.728648031653 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240154126896 labels H(9,0) +1, H(10,0) -1
RUN draw-9 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1140.728648031653 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240154126896 labels H(9,0) +1, H(10,0) -1
RUN draw-9 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1140.728648031653 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240154126896 labels H(9,0) +1, H(10,0) -1
RUN draw-9 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1140.728648031653 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240154126896 labels H(9,0) +1, H(10,0) -1
LANDING draw-9 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-9 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 9
PACE draw9 runs 4171 seconds 911.646 per 0.219
DRAW RELAX 10
START draw P3 PASS E -1138.490676632248 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1143.720257843388 set [] index 0 zero 1 labels none
START draw X0 PASS E -1139.754791968810 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1139.756061253618 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1138.468233699920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1135.925657760908 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-10 J16 1.0330389228211043 T16 0.96068666069800313 Ic16 1.7242087704154745 J18 1.0361907265468084 T18 0.98999999999999999 Ic18 1.8839831391753343 J20 1.0015000115021313 T20 0.90679044151138222 Ic20 1.5345103290614499 weak 20 H(10,0) Ic 1.5345103290614499
RUN draw-10 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.490676632248 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238541705554 labels none
RUN draw-10 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.490676632248 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238541705554 labels none
RUN draw-10 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.490676632248 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238541705554 labels none
RUN draw-10 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.490676632248 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238541705554 labels none
RUN draw-10 P3 0.5 class Left bottom [8, 9, 140, 141] E -1139.592675977679 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240829486010 labels H(10,0) -1
RUN draw-10 P3 0.40000000000000002 class Left bottom [8, 9, 140, 141] E -1139.592675977679 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240829486010 labels H(10,0) -1
RUN draw-10 P3 0.29999999999999999 class Empty bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-10 P3 0.20000000000000001 class Empty bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-10 P3 0.10000000000000001 class Empty bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-10 P3-bisect 0.55000000000000004 class Left bottom [8, 9, 140, 141] E -1139.592675977679 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240829486010 labels H(10,0) -1
RUN draw-10 P3-bisect 0.57499999999999996 class Left bottom [8, 9, 140, 141] E -1139.592675977679 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240829486010 labels H(10,0) -1
RUN draw-10 P3-bisect 0.58749999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.490676632248 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238541705554 labels none
RUN draw-10 P3-bisect 0.58124999999999993 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.490676632248 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238541705554 labels none
RUN draw-10 P3-bisect 0.578125 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.490676632248 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238541705554 labels none
RUN draw-10 P3-bisect 0.57656249999999998 class Left bottom [8, 9, 140, 141] E -1139.592675977679 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240829486010 labels H(10,0) -1
RUN draw-10 P3-bisect 0.57734375000000004 class Left bottom [8, 9, 140, 141] E -1139.592675977679 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240829486010 labels H(10,0) -1
COLLAPSE draw-10 P3 level 0.57773437500000002 lo 0.57734375000000004 hi 0.578125 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-10 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-10 P3 0.40000000000000002 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-10 P3 0.55000000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-10 P3 0.57499999999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-10 P3 0.57656249999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-10 P3 0.57734375000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-10 ground 0.90000000000000002 class Kept bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels none
RUN draw-10 ground 0.80000000000000004 class Kept bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels none
RUN draw-10 ground 0.69999999999999996 class Kept bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels none
RUN draw-10 ground 0.59999999999999998 class Kept bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels none
RUN draw-10 ground 0.5 class Kept bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels none
RUN draw-10 ground 0.40000000000000002 class Kept bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels none
RUN draw-10 ground 0.29999999999999999 class Kept bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels none
RUN draw-10 ground 0.20000000000000001 class Kept bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels none
RUN draw-10 ground 0.10000000000000001 class Kept bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels none
RUN draw-10 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1139.754791968810 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240624717960 labels none
RUN draw-10 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1139.754791968810 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240624717960 labels none
RUN draw-10 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1139.754791968810 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240624717960 labels none
RUN draw-10 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1139.754791968810 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240624717960 labels none
RUN draw-10 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1139.754791968810 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240624717960 labels none
RUN draw-10 X0 0.40000000000000002 class Empty bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels H(9,0) +1, H(10,0) -1
RUN draw-10 X0 0.29999999999999999 class Empty bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels H(9,0) +1, H(10,0) -1
RUN draw-10 X0 0.20000000000000001 class Empty bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels H(9,0) +1, H(10,0) -1
RUN draw-10 X0 0.10000000000000001 class Empty bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels H(9,0) +1, H(10,0) -1
RUN draw-10 X0-bisect 0.45000000000000001 class Empty bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels H(9,0) +1, H(10,0) -1
RUN draw-10 X0-bisect 0.47499999999999998 class Kept bottom [9, 10, 141, 142] E -1139.754791968810 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240624717960 labels none
RUN draw-10 X0-bisect 0.46250000000000002 class Kept bottom [9, 10, 141, 142] E -1139.754791968810 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240624717960 labels none
RUN draw-10 X0-bisect 0.45625000000000004 class Kept bottom [9, 10, 141, 142] E -1139.754791968810 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240624717960 labels none
RUN draw-10 X0-bisect 0.453125 class Kept bottom [9, 10, 141, 142] E -1139.754791968810 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240624717960 labels none
RUN draw-10 X0-bisect 0.45156249999999998 class Empty bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels H(9,0) +1, H(10,0) -1
RUN draw-10 X0-bisect 0.45234374999999999 class Empty bottom [] E -1143.720257843388 set [] index 0 zero 1 lambda1 0.242257083931 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-10 X0 level 0.45273437500000002 lo 0.45234374999999999 hi 0.453125 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-10 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1139.756061253618 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239843976917 labels none
RUN draw-10 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1139.756061253618 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239843976917 labels none
RUN draw-10 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1139.756061253618 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239843976917 labels none
RUN draw-10 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1139.756061253618 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239843976917 labels none
RUN draw-10 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1139.756061253618 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239843976917 labels none
RUN draw-10 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1139.756061253618 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239843976917 labels none
RUN draw-10 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1139.756061253618 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239843976917 labels none
RUN draw-10 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1139.756061253618 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239843976917 labels none
RUN draw-10 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1139.756061253618 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239843976917 labels none
RUN draw-10 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.468233699920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238881464888 labels none
RUN draw-10 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.468233699920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238881464888 labels none
RUN draw-10 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.468233699920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238881464888 labels none
RUN draw-10 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.468233699920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238881464888 labels none
RUN draw-10 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.468233699920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238881464888 labels none
RUN draw-10 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.468233699920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238881464888 labels none
RUN draw-10 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.468233699920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238881464888 labels none
RUN draw-10 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.468233699920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238881464888 labels none
RUN draw-10 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.468233699920 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238881464888 labels none
RUN draw-10 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.925657760908 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238329167847 labels none
RUN draw-10 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.925657760908 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238329167847 labels none
RUN draw-10 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.925657760908 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238329167847 labels none
RUN draw-10 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.925657760908 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238329167847 labels none
RUN draw-10 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.925657760908 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238329167847 labels none
RUN draw-10 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1139.714648638117 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240265177563 labels H(9,0) +1, H(10,0) -1
RUN draw-10 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1139.714648638117 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240265177563 labels H(9,0) +1, H(10,0) -1
RUN draw-10 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1139.714648638117 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240265177563 labels H(9,0) +1, H(10,0) -1
RUN draw-10 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1139.714648638117 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240265177563 labels H(9,0) +1, H(10,0) -1
LANDING draw-10 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-10 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 10
DRAW RELAX 11
START draw P3 PASS E -1140.109307422915 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1145.333190887391 set [] index 0 zero 1 labels none
START draw X0 PASS E -1141.414557417125 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1141.530550090842 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1139.827845974848 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1137.341472387493 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-11 J16 1.0253165380236504 T16 0.95407952541850616 Ic16 1.6887498128553542 J18 0.99951844695923553 T18 0.96431915419137881 Ic18 1.6814260375945733 J20 0.90186844711814196 T20 0.96529775133654561 Ic20 1.5204915281904441 weak 20 H(10,0) Ic 1.5204915281904441
RUN draw-11 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.109307422915 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239481382619 labels none
RUN draw-11 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.109307422915 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239481382619 labels none
RUN draw-11 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.109307422915 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239481382619 labels none
RUN draw-11 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.109307422915 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239481382619 labels none
RUN draw-11 P3 0.5 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.109307422915 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239481382619 labels none
RUN draw-11 P3 0.40000000000000002 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-11 P3 0.29999999999999999 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-11 P3 0.20000000000000001 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-11 P3 0.10000000000000001 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-11 P3-bisect 0.45000000000000001 class Left bottom [8, 9, 140, 141] E -1141.287470190156 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240777559833 labels H(10,0) -1
RUN draw-11 P3-bisect 0.47499999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.109307422915 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239481382619 labels none
RUN draw-11 P3-bisect 0.46250000000000002 class Left bottom [8, 9, 140, 141] E -1141.287470190156 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240777559833 labels H(10,0) -1
RUN draw-11 P3-bisect 0.46875 class Left bottom [8, 9, 140, 141] E -1141.287470190156 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240777559833 labels H(10,0) -1
RUN draw-11 P3-bisect 0.47187499999999999 class Left bottom [8, 9, 140, 141] E -1141.287470190156 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240777559833 labels H(10,0) -1
RUN draw-11 P3-bisect 0.47343749999999996 class Left bottom [8, 9, 140, 141] E -1141.287470190156 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240777559833 labels H(10,0) -1
RUN draw-11 P3-bisect 0.47421874999999997 class Left bottom [8, 9, 140, 141] E -1141.287470190156 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240777559833 labels H(10,0) -1
COLLAPSE draw-11 P3 level 0.474609375 lo 0.47421874999999997 hi 0.47499999999999998 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-11 P3 0.45000000000000001 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-11 P3 0.46250000000000002 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-11 P3 0.46875 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-11 P3 0.47187499999999999 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-11 P3 0.47343749999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-11 P3 0.47421874999999997 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-11 ground 0.90000000000000002 class Kept bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels none
RUN draw-11 ground 0.80000000000000004 class Kept bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels none
RUN draw-11 ground 0.69999999999999996 class Kept bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels none
RUN draw-11 ground 0.59999999999999998 class Kept bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels none
RUN draw-11 ground 0.5 class Kept bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels none
RUN draw-11 ground 0.40000000000000002 class Kept bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels none
RUN draw-11 ground 0.29999999999999999 class Kept bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels none
RUN draw-11 ground 0.20000000000000001 class Kept bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels none
RUN draw-11 ground 0.10000000000000001 class Kept bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels none
RUN draw-11 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1141.414557417125 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240655899972 labels none
RUN draw-11 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1141.414557417125 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240655899972 labels none
RUN draw-11 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1141.414557417125 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240655899972 labels none
RUN draw-11 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1141.414557417125 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240655899972 labels none
RUN draw-11 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1141.414557417125 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240655899972 labels none
RUN draw-11 X0 0.40000000000000002 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(9,0) +1, H(10,0) -1
RUN draw-11 X0 0.29999999999999999 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(9,0) +1, H(10,0) -1
RUN draw-11 X0 0.20000000000000001 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(9,0) +1, H(10,0) -1
RUN draw-11 X0 0.10000000000000001 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(9,0) +1, H(10,0) -1
RUN draw-11 X0-bisect 0.45000000000000001 class Kept bottom [9, 10, 141, 142] E -1141.414557417125 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240655899972 labels none
RUN draw-11 X0-bisect 0.42500000000000004 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(9,0) +1, H(10,0) -1
RUN draw-11 X0-bisect 0.4375 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(9,0) +1, H(10,0) -1
RUN draw-11 X0-bisect 0.44374999999999998 class Kept bottom [9, 10, 141, 142] E -1141.414557417125 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240655899972 labels none
RUN draw-11 X0-bisect 0.44062499999999999 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(9,0) +1, H(10,0) -1
RUN draw-11 X0-bisect 0.44218749999999996 class Empty bottom [] E -1145.333190887391 set [] index 0 zero 1 lambda1 0.241728232053 labels H(9,0) +1, H(10,0) -1
RUN draw-11 X0-bisect 0.44296874999999997 class Kept bottom [9, 10, 141, 142] E -1141.414557417125 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240655899972 labels none
COLLAPSE draw-11 X0 level 0.44257812499999993 lo 0.44218749999999996 hi 0.44296874999999997 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-11 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1141.530550090842 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240068528377 labels none
RUN draw-11 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1141.530550090842 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240068528377 labels none
RUN draw-11 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1141.530550090842 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240068528377 labels none
RUN draw-11 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1141.530550090842 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240068528377 labels none
RUN draw-11 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1141.530550090842 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240068528377 labels none
RUN draw-11 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1141.530550090842 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240068528377 labels none
RUN draw-11 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1141.530550090842 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240068528377 labels none
RUN draw-11 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1141.530550090842 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240068528377 labels none
RUN draw-11 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1141.530550090842 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240068528377 labels none
RUN draw-11 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.827845974848 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239507409256 labels none
RUN draw-11 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.827845974848 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239507409256 labels none
RUN draw-11 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.827845974848 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239507409256 labels none
RUN draw-11 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.827845974848 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239507409256 labels none
RUN draw-11 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.827845974848 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239507409256 labels none
RUN draw-11 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.827845974848 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239507409256 labels none
RUN draw-11 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.827845974848 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239507409256 labels none
RUN draw-11 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.827845974848 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239507409256 labels none
RUN draw-11 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.827845974848 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239507409256 labels none
RUN draw-11 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.341472387493 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238728924344 labels none
RUN draw-11 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.341472387493 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238728924344 labels none
RUN draw-11 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.341472387493 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238728924344 labels none
RUN draw-11 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.341472387493 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238728924344 labels none
RUN draw-11 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.341472387493 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238728924344 labels none
RUN draw-11 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1141.086437820439 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239844500660 labels H(9,0) +1, H(10,0) -1
RUN draw-11 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1141.086437820439 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239844500660 labels H(9,0) +1, H(10,0) -1
RUN draw-11 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1141.086437820439 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239844500660 labels H(9,0) +1, H(10,0) -1
RUN draw-11 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1141.086437820439 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239844500660 labels H(9,0) +1, H(10,0) -1
LANDING draw-11 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-11 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 11
DRAW RELAX 12
START draw P3 PASS E -1128.806816350397 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1134.361203383149 set [] index 0 zero 1 labels none
START draw X0 PASS E -1130.268388268132 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1130.264760368443 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1129.026840762086 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1126.430644000807 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-12 J16 1.1154265360323155 T16 0.91976884462252673 Ic16 1.7384385370498963 J18 0.91816106875763437 T18 0.96730906828190422 Ic18 1.5551425149249556 J20 1.0300941306380182 T20 0.94767521310149372 Ic20 1.6766590181854195 weak 12 H(6,0) Ic 1.4172028561207508
RUN draw-12 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.806816350397 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237101117751 labels none
RUN draw-12 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.806816350397 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237101117751 labels none
RUN draw-12 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.806816350397 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237101117751 labels none
RUN draw-12 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.806816350397 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237101117751 labels none
RUN draw-12 P3 0.5 class Right bottom [9, 10, 141, 142] E -1130.268388268131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237983335910 labels H(8,0) -1
RUN draw-12 P3 0.40000000000000002 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-12 P3 0.29999999999999999 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-12 P3 0.20000000000000001 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-12 P3 0.10000000000000001 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-12 P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.806816350397 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237101117751 labels none
RUN draw-12 P3-bisect 0.52500000000000002 class Right bottom [9, 10, 141, 142] E -1130.268388268131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237983335910 labels H(8,0) -1
RUN draw-12 P3-bisect 0.53750000000000009 class Right bottom [9, 10, 141, 142] E -1130.268388268131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237983335910 labels H(8,0) -1
RUN draw-12 P3-bisect 0.54375000000000007 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.806816350397 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237101117751 labels none
RUN draw-12 P3-bisect 0.54062500000000013 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.806816350397 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237101117751 labels none
RUN draw-12 P3-bisect 0.53906250000000011 class Right bottom [9, 10, 141, 142] E -1130.268388268131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237983335910 labels H(8,0) -1
RUN draw-12 P3-bisect 0.53984375000000018 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.806816350397 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237101117751 labels none
COLLAPSE draw-12 P3 level 0.53945312500000009 lo 0.53906250000000011 hi 0.53984375000000018 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-12 P3 0.5 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-12 P3 0.52500000000000002 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-12 P3 0.53750000000000009 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-12 P3 0.53906250000000011 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-12 ground 0.90000000000000002 class Kept bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels none
RUN draw-12 ground 0.80000000000000004 class Kept bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels none
RUN draw-12 ground 0.69999999999999996 class Kept bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels none
RUN draw-12 ground 0.59999999999999998 class Kept bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels none
RUN draw-12 ground 0.5 class Kept bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels none
RUN draw-12 ground 0.40000000000000002 class Kept bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels none
RUN draw-12 ground 0.29999999999999999 class Kept bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels none
RUN draw-12 ground 0.20000000000000001 class Kept bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels none
RUN draw-12 ground 0.10000000000000001 class Kept bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels none
RUN draw-12 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1130.268388268131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237983335910 labels none
RUN draw-12 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1130.268388268131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237983335910 labels none
RUN draw-12 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1130.268388268131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237983335910 labels none
RUN draw-12 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1130.268388268131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237983335910 labels none
RUN draw-12 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1130.268388268131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237983335910 labels none
RUN draw-12 X0 0.40000000000000002 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(9,0) +1, H(10,0) -1
RUN draw-12 X0 0.29999999999999999 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(9,0) +1, H(10,0) -1
RUN draw-12 X0 0.20000000000000001 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(9,0) +1, H(10,0) -1
RUN draw-12 X0 0.10000000000000001 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(9,0) +1, H(10,0) -1
RUN draw-12 X0-bisect 0.45000000000000001 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(9,0) +1, H(10,0) -1
RUN draw-12 X0-bisect 0.47499999999999998 class Kept bottom [9, 10, 141, 142] E -1130.268388268131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237983335910 labels none
RUN draw-12 X0-bisect 0.46250000000000002 class Kept bottom [9, 10, 141, 142] E -1130.268388268131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237983335910 labels none
RUN draw-12 X0-bisect 0.45625000000000004 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(9,0) +1, H(10,0) -1
RUN draw-12 X0-bisect 0.45937500000000003 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(9,0) +1, H(10,0) -1
RUN draw-12 X0-bisect 0.4609375 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(9,0) +1, H(10,0) -1
RUN draw-12 X0-bisect 0.46171875000000001 class Empty bottom [] E -1134.361203383149 set [] index 0 zero 1 lambda1 0.239885845134 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-12 X0 level 0.46210937500000004 lo 0.46171875000000001 hi 0.46250000000000002 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-12 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1130.264760368443 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238137805166 labels none
RUN draw-12 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1130.264760368443 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238137805166 labels none
RUN draw-12 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1130.264760368443 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238137805166 labels none
RUN draw-12 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1130.264760368443 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238137805166 labels none
RUN draw-12 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1130.264760368443 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238137805166 labels none
RUN draw-12 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1130.264760368443 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238137805166 labels none
RUN draw-12 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1130.264760368443 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238137805166 labels none
RUN draw-12 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1130.264760368443 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238137805166 labels none
RUN draw-12 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1130.264760368443 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238137805166 labels none
RUN draw-12 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.026840762086 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237791482307 labels none
RUN draw-12 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.026840762086 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237791482307 labels none
RUN draw-12 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.026840762086 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237791482307 labels none
RUN draw-12 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.026840762086 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237791482307 labels none
RUN draw-12 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.026840762086 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237791482307 labels none
RUN draw-12 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.026840762086 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237791482307 labels none
RUN draw-12 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.026840762086 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237791482307 labels none
RUN draw-12 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.026840762086 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237791482307 labels none
RUN draw-12 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.026840762086 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237791482307 labels none
RUN draw-12 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.430644000807 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235407893270 labels none
RUN draw-12 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.430644000807 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235407893270 labels none
RUN draw-12 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.430644000807 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235407893270 labels none
RUN draw-12 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.430644000807 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235407893270 labels none
RUN draw-12 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.430644000807 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235407893270 labels none
RUN draw-12 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1130.351276795048 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237447361669 labels H(9,0) +1, H(10,0) -1
RUN draw-12 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1130.351276795048 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237447361669 labels H(9,0) +1, H(10,0) -1
RUN draw-12 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1130.351276795048 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237447361669 labels H(9,0) +1, H(10,0) -1
RUN draw-12 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1130.351276795048 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237447361669 labels H(9,0) +1, H(10,0) -1
LANDING draw-12 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-12 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 12
DRAW RELAX 13
START draw P3 PASS E -1128.465385353073 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1133.548506385774 set [] index 0 zero 1 labels none
START draw X0 PASS E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1129.630364549653 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1128.303804224138 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1125.767716204866 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-13 J16 1.0124371299089228 T16 0.93687033732709812 Ic16 1.618273147651806 J18 1.0443653389136847 T18 0.98729996308807477 Ic18 1.8771826315156896 J20 1.00103310639132 T20 0.93941464208432801 Ic20 1.6066129945322651 weak 6 H(3,0) Ic 1.4288651204222238
RUN draw-13 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.465385353073 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238014569913 labels none
RUN draw-13 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.465385353073 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238014569913 labels none
RUN draw-13 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.465385353073 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238014569913 labels none
RUN draw-13 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.465385353073 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238014569913 labels none
RUN draw-13 P3 0.5 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.465385353073 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238014569913 labels none
RUN draw-13 P3 0.40000000000000002 class Empty bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-13 P3 0.29999999999999999 class Empty bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-13 P3 0.20000000000000001 class Empty bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-13 P3 0.10000000000000001 class Empty bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-13 P3-bisect 0.45000000000000001 class Right bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels H(8,0) -1
RUN draw-13 P3-bisect 0.47499999999999998 class Right bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels H(8,0) -1
RUN draw-13 P3-bisect 0.48749999999999999 class Right bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels H(8,0) -1
RUN draw-13 P3-bisect 0.49375000000000002 class Right bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels H(8,0) -1
RUN draw-13 P3-bisect 0.49687500000000001 class Kept bottom [8, 9, 10, 140, 141, 142] E -1128.465385353073 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238014569913 labels none
RUN draw-13 P3-bisect 0.49531250000000004 class Right bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels H(8,0) -1
RUN draw-13 P3-bisect 0.49609375 class Right bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels H(8,0) -1
COLLAPSE draw-13 P3 level 0.49648437499999998 lo 0.49609375 hi 0.49687500000000001 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-13 P3 0.45000000000000001 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-13 P3 0.47499999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-13 P3 0.48749999999999999 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-13 P3 0.49375000000000002 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-13 P3 0.49531250000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-13 P3 0.49609375 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-13 ground 0.90000000000000002 class Kept bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels none
RUN draw-13 ground 0.80000000000000004 class Kept bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels none
RUN draw-13 ground 0.69999999999999996 class Kept bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels none
RUN draw-13 ground 0.59999999999999998 class Kept bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels none
RUN draw-13 ground 0.5 class Kept bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels none
RUN draw-13 ground 0.40000000000000002 class Kept bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels none
RUN draw-13 ground 0.29999999999999999 class Kept bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels none
RUN draw-13 ground 0.20000000000000001 class Kept bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels none
RUN draw-13 ground 0.10000000000000001 class Kept bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels none
RUN draw-13 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels none
RUN draw-13 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels none
RUN draw-13 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels none
RUN draw-13 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels none
RUN draw-13 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels none
RUN draw-13 X0 0.40000000000000002 class Empty bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels H(9,0) +1, H(10,0) -1
RUN draw-13 X0 0.29999999999999999 class Empty bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels H(9,0) +1, H(10,0) -1
RUN draw-13 X0 0.20000000000000001 class Empty bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels H(9,0) +1, H(10,0) -1
RUN draw-13 X0 0.10000000000000001 class Empty bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels H(9,0) +1, H(10,0) -1
RUN draw-13 X0-bisect 0.45000000000000001 class Kept bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels none
RUN draw-13 X0-bisect 0.42500000000000004 class Kept bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels none
RUN draw-13 X0-bisect 0.41250000000000003 class Kept bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels none
RUN draw-13 X0-bisect 0.40625 class Kept bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels none
RUN draw-13 X0-bisect 0.40312500000000001 class Empty bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels H(9,0) +1, H(10,0) -1
RUN draw-13 X0-bisect 0.40468749999999998 class Kept bottom [9, 10, 141, 142] E -1129.641714099154 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239094420290 labels none
RUN draw-13 X0-bisect 0.40390625000000002 class Empty bottom [] E -1133.548506385774 set [] index 0 zero 1 lambda1 0.240719558723 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-13 X0 level 0.404296875 lo 0.40390625000000002 hi 0.40468749999999998 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-13 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1129.630364549653 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238437467494 labels none
RUN draw-13 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1129.630364549653 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238437467494 labels none
RUN draw-13 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1129.630364549653 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238437467494 labels none
RUN draw-13 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1129.630364549653 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238437467494 labels none
RUN draw-13 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1129.630364549653 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238437467494 labels none
RUN draw-13 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1129.630364549653 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238437467494 labels none
RUN draw-13 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1129.630364549653 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238437467494 labels none
RUN draw-13 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1129.630364549653 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238437467494 labels none
RUN draw-13 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1129.630364549653 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238437467494 labels none
RUN draw-13 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.303804224138 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238064736425 labels none
RUN draw-13 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.303804224138 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238064736425 labels none
RUN draw-13 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.303804224138 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238064736425 labels none
RUN draw-13 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.303804224138 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238064736425 labels none
RUN draw-13 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.303804224138 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238064736425 labels none
RUN draw-13 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.303804224138 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238064736425 labels none
RUN draw-13 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.303804224138 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238064736425 labels none
RUN draw-13 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.303804224138 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238064736425 labels none
RUN draw-13 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.303804224138 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238064736425 labels none
RUN draw-13 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.767716204866 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237155837800 labels none
RUN draw-13 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.767716204866 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237155837799 labels none
RUN draw-13 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.767716204866 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237155837799 labels none
RUN draw-13 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.767716204866 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237155837799 labels none
RUN draw-13 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.767716204866 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237155837799 labels none
RUN draw-13 two-bit 0.40000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.767716204866 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237155837799 labels none
RUN draw-13 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1129.488582136440 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238841324070 labels H(9,0) +1, H(10,0) -1
RUN draw-13 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1129.488582136440 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238841324070 labels H(9,0) +1, H(10,0) -1
RUN draw-13 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1129.488582136440 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238841324070 labels H(9,0) +1, H(10,0) -1
LANDING draw-13 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-13 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Kept 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 13
DRAW RELAX 14
START draw P3 PASS E -1135.689081114784 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1141.191783955021 set [] index 0 zero 1 labels none
START draw X0 PASS E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1137.150153699188 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1135.892807406438 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1132.930100474058 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-14 J16 0.97157613894632011 T16 0.902533376033681 Ic16 1.4808394554946009 J18 1.0143805177844873 T18 0.93025588791099234 Ic18 1.60491678683169 J20 1.0227135623943917 T20 0.9454496824825589 Ic20 1.6581495581025671 weak 16 H(8,0) Ic 1.4808394554946009
RUN draw-14 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.689081114785 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237957414765 labels none
RUN draw-14 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.689081114784 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237957414765 labels none
RUN draw-14 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.689081114784 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237957414765 labels none
RUN draw-14 P3 0.59999999999999998 class Right bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels H(8,0) -1
RUN draw-14 P3 0.5 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-14 P3 0.40000000000000002 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-14 P3 0.29999999999999999 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-14 P3 0.20000000000000001 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-14 P3 0.10000000000000001 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-14 P3-bisect 0.64999999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.689081114784 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237957414765 labels none
RUN draw-14 P3-bisect 0.625 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.689081114784 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237957414765 labels none
RUN draw-14 P3-bisect 0.61250000000000004 class Right bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels H(8,0) -1
RUN draw-14 P3-bisect 0.61875000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.689081114784 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237957414765 labels none
RUN draw-14 P3-bisect 0.61562500000000009 class Right bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels H(8,0) -1
RUN draw-14 P3-bisect 0.6171875 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.689081114784 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237957414765 labels none
RUN draw-14 P3-bisect 0.61640625000000004 class Right bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels H(8,0) -1
COLLAPSE draw-14 P3 level 0.61679687500000002 lo 0.61640625000000004 hi 0.6171875 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-14 P3 0.59999999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-14 P3 0.61250000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-14 P3 0.61562500000000009 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-14 P3 0.61640625000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-14 ground 0.90000000000000002 class Kept bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels none
RUN draw-14 ground 0.80000000000000004 class Kept bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels none
RUN draw-14 ground 0.69999999999999996 class Kept bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels none
RUN draw-14 ground 0.59999999999999998 class Kept bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels none
RUN draw-14 ground 0.5 class Kept bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels none
RUN draw-14 ground 0.40000000000000002 class Kept bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels none
RUN draw-14 ground 0.29999999999999999 class Kept bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels none
RUN draw-14 ground 0.20000000000000001 class Kept bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels none
RUN draw-14 ground 0.10000000000000001 class Kept bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels none
RUN draw-14 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels none
RUN draw-14 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels none
RUN draw-14 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels none
RUN draw-14 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels none
RUN draw-14 X0 0.5 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(9,0) +1, H(10,0) -1
RUN draw-14 X0 0.40000000000000002 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(9,0) +1, H(10,0) -1
RUN draw-14 X0 0.29999999999999999 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(9,0) +1, H(10,0) -1
RUN draw-14 X0 0.20000000000000001 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(9,0) +1, H(10,0) -1
RUN draw-14 X0 0.10000000000000001 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(9,0) +1, H(10,0) -1
RUN draw-14 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels none
RUN draw-14 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels none
RUN draw-14 X0-bisect 0.51249999999999996 class Kept bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels none
RUN draw-14 X0-bisect 0.50624999999999998 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(9,0) +1, H(10,0) -1
RUN draw-14 X0-bisect 0.50937499999999991 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(9,0) +1, H(10,0) -1
RUN draw-14 X0-bisect 0.51093749999999993 class Kept bottom [9, 10, 141, 142] E -1136.817517701976 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239530572544 labels none
RUN draw-14 X0-bisect 0.51015624999999987 class Empty bottom [] E -1141.191783955021 set [] index 0 zero 1 lambda1 0.241546410076 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-14 X0 level 0.51054687499999996 lo 0.51015624999999987 hi 0.51093749999999993 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-14 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1137.150153699188 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239905002694 labels none
RUN draw-14 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1137.150153699188 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239905002694 labels none
RUN draw-14 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1137.150153699188 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239905002694 labels none
RUN draw-14 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1137.150153699188 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239905002694 labels none
RUN draw-14 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1137.150153699188 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239905002694 labels none
RUN draw-14 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1137.150153699188 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239905002694 labels none
RUN draw-14 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1137.150153699188 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239905002694 labels none
RUN draw-14 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1137.150153699188 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239905002694 labels none
RUN draw-14 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1137.150153699188 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239905002694 labels none
RUN draw-14 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892807406437 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237749132729 labels none
RUN draw-14 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892807406438 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237749132729 labels none
RUN draw-14 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892807406438 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237749132729 labels none
RUN draw-14 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892807406438 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237749132729 labels none
RUN draw-14 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892807406438 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237749132729 labels none
RUN draw-14 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892807406438 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237749132729 labels none
RUN draw-14 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892807406438 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237749132729 labels none
RUN draw-14 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892807406438 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237749132729 labels none
RUN draw-14 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892807406438 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237749132729 labels none
RUN draw-14 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.930100474058 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237009669127 labels none
RUN draw-14 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.930100474058 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237009669127 labels none
RUN draw-14 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.930100474058 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237009669127 labels none
RUN draw-14 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.930100474058 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237009669127 labels none
RUN draw-14 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.930100474058 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237009669127 labels none
RUN draw-14 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1137.111012713328 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239446166523 labels H(9,0) +1, H(10,0) -1
RUN draw-14 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1137.111012713328 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239446166523 labels H(9,0) +1, H(10,0) -1
RUN draw-14 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.111012713328 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239446166523 labels H(9,0) +1, H(10,0) -1
RUN draw-14 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.111012713328 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239446166523 labels H(9,0) +1, H(10,0) -1
LANDING draw-14 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-14 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 14
DRAW RELAX 15
START draw P3 PASS E -1129.388185396156 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1134.834690311495 set [] index 0 zero 1 labels none
START draw X0 PASS E -1130.679913966294 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1130.670683908779 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1129.439905353329 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1126.877896871625 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-15 J16 1.0220832181469395 T16 0.91699800452394287 Ic16 1.5869617068724728 J18 0.98315838693682167 T18 0.93640330310763664 Ic18 1.5703099552693232 J20 1.0183961850258405 T20 0.87668822781782552 Ic20 1.5074423067636502 weak 8 H(4,0) Ic 1.4045721850885864
RUN draw-15 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.388185396156 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237770312031 labels none
RUN draw-15 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.388185396156 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237770312031 labels none
RUN draw-15 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.388185396156 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237770312031 labels none
RUN draw-15 P3 0.59999999999999998 class Left bottom [8, 9, 140, 141] E -1130.660375665675 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239824524181 labels H(10,0) -1
RUN draw-15 P3 0.5 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-15 P3 0.40000000000000002 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-15 P3 0.29999999999999999 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-15 P3 0.20000000000000001 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-15 P3 0.10000000000000001 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-15 P3-bisect 0.64999999999999991 class Left bottom [8, 9, 140, 141] E -1130.660375665675 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239824524181 labels H(10,0) -1
RUN draw-15 P3-bisect 0.67499999999999993 class Left bottom [8, 9, 140, 141] E -1130.660375665675 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239824524181 labels H(10,0) -1
RUN draw-15 P3-bisect 0.6875 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.388185396156 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237770312031 labels none
RUN draw-15 P3-bisect 0.68124999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.388185396156 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237770312031 labels none
RUN draw-15 P3-bisect 0.67812499999999987 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.388185396156 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237770312031 labels none
RUN draw-15 P3-bisect 0.67656249999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.388185396156 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237770312031 labels none
RUN draw-15 P3-bisect 0.67578125 class Left bottom [8, 9, 140, 141] E -1130.660375665675 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239824524181 labels H(10,0) -1
COLLAPSE draw-15 P3 level 0.67617187499999998 lo 0.67578125 hi 0.67656249999999996 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-15 P3 0.59999999999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-15 P3 0.64999999999999991 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-15 P3 0.67499999999999993 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-15 P3 0.67578125 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-15 ground 0.90000000000000002 class Kept bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels none
RUN draw-15 ground 0.80000000000000004 class Kept bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels none
RUN draw-15 ground 0.69999999999999996 class Kept bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels none
RUN draw-15 ground 0.59999999999999998 class Kept bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels none
RUN draw-15 ground 0.5 class Kept bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels none
RUN draw-15 ground 0.40000000000000002 class Kept bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels none
RUN draw-15 ground 0.29999999999999999 class Kept bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels none
RUN draw-15 ground 0.20000000000000001 class Kept bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels none
RUN draw-15 ground 0.10000000000000001 class Kept bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels none
RUN draw-15 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1130.679913966294 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240126895373 labels none
RUN draw-15 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1130.679913966294 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240126895373 labels none
RUN draw-15 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1130.679913966294 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240126895373 labels none
RUN draw-15 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1130.679913966294 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240126895373 labels none
RUN draw-15 X0 0.5 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(9,0) +1, H(10,0) -1
RUN draw-15 X0 0.40000000000000002 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(9,0) +1, H(10,0) -1
RUN draw-15 X0 0.29999999999999999 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(9,0) +1, H(10,0) -1
RUN draw-15 X0 0.20000000000000001 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(9,0) +1, H(10,0) -1
RUN draw-15 X0 0.10000000000000001 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(9,0) +1, H(10,0) -1
RUN draw-15 X0-bisect 0.55000000000000004 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(9,0) +1, H(10,0) -1
RUN draw-15 X0-bisect 0.57499999999999996 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(9,0) +1, H(10,0) -1
RUN draw-15 X0-bisect 0.58749999999999991 class Kept bottom [9, 10, 141, 142] E -1130.679913966294 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240126895373 labels none
RUN draw-15 X0-bisect 0.58124999999999993 class Kept bottom [9, 10, 141, 142] E -1130.679913966294 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240126895373 labels none
RUN draw-15 X0-bisect 0.578125 class Kept bottom [9, 10, 141, 142] E -1130.679913966294 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240126895373 labels none
RUN draw-15 X0-bisect 0.57656249999999998 class Kept bottom [9, 10, 141, 142] E -1130.679913966294 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240126895373 labels none
RUN draw-15 X0-bisect 0.57578124999999991 class Empty bottom [] E -1134.834690311495 set [] index 0 zero 1 lambda1 0.241195204846 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-15 X0 level 0.576171875 lo 0.57578124999999991 hi 0.57656249999999998 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-15 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1130.670683908779 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239485962451 labels none
RUN draw-15 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1130.670683908779 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239485962451 labels none
RUN draw-15 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1130.670683908779 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239485962451 labels none
RUN draw-15 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1130.670683908779 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239485962451 labels none
RUN draw-15 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1130.670683908779 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239485962451 labels none
RUN draw-15 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1130.670683908779 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239485962451 labels none
RUN draw-15 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1130.670683908779 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239485962451 labels none
RUN draw-15 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1130.670683908779 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239485962451 labels none
RUN draw-15 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1130.670683908779 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239485962451 labels none
RUN draw-15 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.439905353329 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238991600832 labels none
RUN draw-15 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.439905353329 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238991600832 labels none
RUN draw-15 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.439905353329 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238991600832 labels none
RUN draw-15 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.439905353329 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238991600832 labels none
RUN draw-15 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.439905353329 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238991600832 labels none
RUN draw-15 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.439905353329 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238991600832 labels none
RUN draw-15 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.439905353329 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238991600832 labels none
RUN draw-15 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.439905353329 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238991600832 labels none
RUN draw-15 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.439905353329 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238991600832 labels none
RUN draw-15 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.877896871625 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238407787800 labels none
RUN draw-15 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.877896871625 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238407787800 labels none
RUN draw-15 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.877896871625 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238407787800 labels none
RUN draw-15 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.877896871625 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238407787800 labels none
RUN draw-15 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1130.866620432739 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239547861735 labels H(9,0) +1, H(10,0) -1
RUN draw-15 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1130.866620432739 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239547861735 labels H(9,0) +1, H(10,0) -1
RUN draw-15 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1130.866620432739 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239547861735 labels H(9,0) +1, H(10,0) -1
RUN draw-15 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1130.866620432739 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239547861735 labels H(9,0) +1, H(10,0) -1
RUN draw-15 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1130.866620432739 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239547861735 labels H(9,0) +1, H(10,0) -1
LANDING draw-15 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-15 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 15
DRAW RELAX 16
START draw P3 PASS E -1133.394255732040 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1138.768362860435 set [] index 0 zero 1 labels none
START draw X0 PASS E -1134.580545108818 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1134.666232987134 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1133.318800640591 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1130.811889560724 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-16 J16 0.9666398356987963 T16 0.97363878245391655 Ic16 1.6632346063190639 J18 1.0726829217574061 T18 0.93472362187853186 Ic18 1.7087843817331554 J20 1.0059658695146636 T20 0.91008445635797341 Ic20 1.5478074311251195 weak 10 H(5,0) Ic 1.5063329062454118
RUN draw-16 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.394255732040 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237945764873 labels none
RUN draw-16 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.394255732040 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237945764873 labels none
RUN draw-16 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.394255732040 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237945764873 labels none
RUN draw-16 P3 0.59999999999999998 class Left bottom [8, 9, 140, 141] E -1134.707915921992 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238491226698 labels H(10,0) -1
RUN draw-16 P3 0.5 class Left bottom [8, 9, 140, 141] E -1134.707915921992 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238491226698 labels H(10,0) -1
RUN draw-16 P3 0.40000000000000002 class Empty bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-16 P3 0.29999999999999999 class Empty bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-16 P3 0.20000000000000001 class Empty bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-16 P3 0.10000000000000001 class Empty bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-16 P3-bisect 0.64999999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.394255732040 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237945764873 labels none
RUN draw-16 P3-bisect 0.625 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.394255732040 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237945764873 labels none
RUN draw-16 P3-bisect 0.61250000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.394255732040 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237945764873 labels none
RUN draw-16 P3-bisect 0.60624999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.394255732040 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237945764873 labels none
RUN draw-16 P3-bisect 0.60312499999999991 class Left bottom [8, 9, 140, 141] E -1134.707915921992 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238491226698 labels H(10,0) -1
RUN draw-16 P3-bisect 0.60468749999999993 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.394255732040 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237945764873 labels none
RUN draw-16 P3-bisect 0.60390624999999987 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.394255732040 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237945764873 labels none
COLLAPSE draw-16 P3 level 0.60351562499999989 lo 0.60312499999999991 hi 0.60390624999999987 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-16 P3 0.59999999999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-16 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-16 P3 0.60312499999999991 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-16 ground 0.90000000000000002 class Kept bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels none
RUN draw-16 ground 0.80000000000000004 class Kept bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels none
RUN draw-16 ground 0.69999999999999996 class Kept bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels none
RUN draw-16 ground 0.59999999999999998 class Kept bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels none
RUN draw-16 ground 0.5 class Kept bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels none
RUN draw-16 ground 0.40000000000000002 class Kept bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels none
RUN draw-16 ground 0.29999999999999999 class Kept bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels none
RUN draw-16 ground 0.20000000000000001 class Kept bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels none
RUN draw-16 ground 0.10000000000000001 class Kept bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels none
RUN draw-16 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1134.580545108817 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239117222556 labels none
RUN draw-16 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1134.580545108817 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239117222556 labels none
RUN draw-16 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1134.580545108817 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239117222556 labels none
RUN draw-16 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1134.580545108817 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239117222556 labels none
RUN draw-16 X0 0.5 class Empty bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels H(9,0) +1, H(10,0) -1
RUN draw-16 X0 0.40000000000000002 class Empty bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels H(9,0) +1, H(10,0) -1
RUN draw-16 X0 0.29999999999999999 class Empty bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels H(9,0) +1, H(10,0) -1
RUN draw-16 X0 0.20000000000000001 class Empty bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels H(9,0) +1, H(10,0) -1
RUN draw-16 X0 0.10000000000000001 class Empty bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels H(9,0) +1, H(10,0) -1
RUN draw-16 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1134.580545108818 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239117222556 labels none
RUN draw-16 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1134.580545108817 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239117222556 labels none
RUN draw-16 X0-bisect 0.51249999999999996 class Kept bottom [9, 10, 141, 142] E -1134.580545108817 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239117222556 labels none
RUN draw-16 X0-bisect 0.50624999999999998 class Empty bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels H(9,0) +1, H(10,0) -1
RUN draw-16 X0-bisect 0.50937499999999991 class Empty bottom [] E -1138.768362860435 set [] index 0 zero 1 lambda1 0.241009468098 labels H(9,0) +1, H(10,0) -1
RUN draw-16 X0-bisect 0.51093749999999993 class Kept bottom [9, 10, 141, 142] E -1134.580545108817 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239117222556 labels none
RUN draw-16 X0-bisect 0.51015624999999987 class Kept bottom [9, 10, 141, 142] E -1134.580545108817 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239117222556 labels none
COLLAPSE draw-16 X0 level 0.50976562499999989 lo 0.50937499999999991 hi 0.51015624999999987 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-16 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1134.666232987134 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240079437319 labels none
RUN draw-16 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1134.666232987134 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240079437319 labels none
RUN draw-16 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1134.666232987134 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240079437319 labels none
RUN draw-16 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1134.666232987134 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240079437319 labels none
RUN draw-16 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1134.666232987134 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240079437319 labels none
RUN draw-16 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1134.666232987134 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240079437319 labels none
RUN draw-16 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1134.666232987134 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240079437319 labels none
RUN draw-16 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1134.666232987134 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240079437319 labels none
RUN draw-16 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1134.666232987134 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240079437319 labels none
RUN draw-16 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.318800640591 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237907339788 labels none
RUN draw-16 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.318800640591 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237907339788 labels none
RUN draw-16 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.318800640591 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237907339788 labels none
RUN draw-16 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.318800640591 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237907339788 labels none
RUN draw-16 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.318800640591 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237907339788 labels none
RUN draw-16 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.318800640591 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237907339788 labels none
RUN draw-16 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.318800640591 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237907339788 labels none
RUN draw-16 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.318800640591 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237907339788 labels none
RUN draw-16 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.318800640591 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237907339788 labels none
RUN draw-16 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.811889560723 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238374874971 labels none
RUN draw-16 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.811889560724 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238374874971 labels none
RUN draw-16 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.811889560723 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238374874971 labels none
RUN draw-16 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.811889560723 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238374874971 labels none
RUN draw-16 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.811889560723 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238374874971 labels none
RUN draw-16 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1134.832557811450 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240084156704 labels H(9,0) +1, H(10,0) -1
RUN draw-16 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1134.832557811450 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240084156704 labels H(9,0) +1, H(10,0) -1
RUN draw-16 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1134.832557811450 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240084156704 labels H(9,0) +1, H(10,0) -1
RUN draw-16 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1134.832557811450 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240084156704 labels H(9,0) +1, H(10,0) -1
LANDING draw-16 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-16 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 16
DRAW RELAX 17
START draw P3 PASS E -1134.123863654448 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1139.367909703815 set [] index 0 zero 1 labels none
START draw X0 PASS E -1135.303714200988 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1135.259927475971 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1134.037378559256 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1131.359905993513 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-17 J16 1.0154776048319358 T16 0.97035834287889067 Ic16 1.7326492707306484 J18 0.99903586790991616 T18 0.95202972497212257 Ic18 1.6390787765276775 J20 1.014979502088009 T20 0.88785398950642602 Ic20 1.5207028604283761 weak 14 H(7,0) Ic 1.3969932698151706
RUN draw-17 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.123863654448 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239258426799 labels none
RUN draw-17 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.123863654448 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239258426799 labels none
RUN draw-17 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.123863654448 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239258426799 labels none
RUN draw-17 P3 0.59999999999999998 class Left bottom [8, 9, 140, 141] E -1135.272406996952 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240815931903 labels H(10,0) -1
RUN draw-17 P3 0.5 class Left bottom [8, 9, 140, 141] E -1135.272406996952 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240815931903 labels H(10,0) -1
RUN draw-17 P3 0.40000000000000002 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-17 P3 0.29999999999999999 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-17 P3 0.20000000000000001 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-17 P3 0.10000000000000001 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-17 P3-bisect 0.64999999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.123863654448 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239258426799 labels none
RUN draw-17 P3-bisect 0.625 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.123863654448 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239258426799 labels none
RUN draw-17 P3-bisect 0.61250000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.123863654448 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239258426799 labels none
RUN draw-17 P3-bisect 0.60624999999999996 class Left bottom [8, 9, 140, 141] E -1135.272406996952 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240815931903 labels H(10,0) -1
RUN draw-17 P3-bisect 0.609375 class Left bottom [8, 9, 140, 141] E -1135.272406996952 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240815931903 labels H(10,0) -1
RUN draw-17 P3-bisect 0.61093750000000002 class Left bottom [8, 9, 140, 141] E -1135.272406996952 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240815931903 labels H(10,0) -1
RUN draw-17 P3-bisect 0.61171875000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.123863654448 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239258426799 labels none
COLLAPSE draw-17 P3 level 0.611328125 lo 0.61093750000000002 hi 0.61171875000000009 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-17 P3 0.59999999999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-17 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-17 P3 0.60624999999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-17 P3 0.609375 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-17 P3 0.61093750000000002 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-17 ground 0.90000000000000002 class Kept bottom [] E -1139.367909703815 set [] index 0 zero 1 lambda1 0.242572391181 labels none
RUN draw-17 ground 0.80000000000000004 class Kept bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels none
RUN draw-17 ground 0.69999999999999996 class Kept bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels none
RUN draw-17 ground 0.59999999999999998 class Kept bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels none
RUN draw-17 ground 0.5 class Kept bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels none
RUN draw-17 ground 0.40000000000000002 class Kept bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels none
RUN draw-17 ground 0.29999999999999999 class Kept bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels none
RUN draw-17 ground 0.20000000000000001 class Kept bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels none
RUN draw-17 ground 0.10000000000000001 class Kept bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels none
RUN draw-17 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1135.303714200988 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241174312108 labels none
RUN draw-17 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1135.303714200988 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241174312108 labels none
RUN draw-17 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1135.303714200988 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241174312108 labels none
RUN draw-17 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1135.303714200988 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241174312108 labels none
RUN draw-17 X0 0.5 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(9,0) +1, H(10,0) -1
RUN draw-17 X0 0.40000000000000002 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(9,0) +1, H(10,0) -1
RUN draw-17 X0 0.29999999999999999 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(9,0) +1, H(10,0) -1
RUN draw-17 X0 0.20000000000000001 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(9,0) +1, H(10,0) -1
RUN draw-17 X0 0.10000000000000001 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(9,0) +1, H(10,0) -1
RUN draw-17 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1135.303714200988 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241174312108 labels none
RUN draw-17 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1135.303714200988 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241174312108 labels none
RUN draw-17 X0-bisect 0.51249999999999996 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(9,0) +1, H(10,0) -1
RUN draw-17 X0-bisect 0.51875000000000004 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(9,0) +1, H(10,0) -1
RUN draw-17 X0-bisect 0.52187500000000009 class Empty bottom [] E -1139.367909703816 set [] index 0 zero 1 lambda1 0.242572391181 labels H(9,0) +1, H(10,0) -1
RUN draw-17 X0-bisect 0.5234375 class Kept bottom [9, 10, 141, 142] E -1135.303714200988 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241174312108 labels none
RUN draw-17 X0-bisect 0.52265625000000004 class Kept bottom [9, 10, 141, 142] E -1135.303714200988 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241174312108 labels none
COLLAPSE draw-17 X0 level 0.52226562500000007 lo 0.52187500000000009 hi 0.52265625000000004 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-17 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1135.259927475971 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241346035377 labels none
RUN draw-17 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1135.259927475971 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241346035377 labels none
RUN draw-17 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1135.259927475971 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241346035377 labels none
RUN draw-17 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1135.259927475971 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241346035377 labels none
RUN draw-17 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1135.259927475971 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241346035377 labels none
RUN draw-17 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1135.259927475971 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241346035377 labels none
RUN draw-17 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1135.259927475971 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241346035377 labels none
RUN draw-17 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1135.259927475971 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241346035377 labels none
RUN draw-17 X0-line10 0.10000000000000001 class Kept bottom [9, 10, 117, 118, 129, 130, 141, 142] E -1135.259927475971 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241346035377 labels none
RUN draw-17 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.037378559256 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236027405629 labels none
RUN draw-17 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.037378559256 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236027405629 labels none
RUN draw-17 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.037378559256 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236027405629 labels none
RUN draw-17 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.037378559256 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236027405629 labels none
RUN draw-17 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.037378559256 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236027405629 labels none
RUN draw-17 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.037378559256 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236027405629 labels none
RUN draw-17 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.037378559256 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236027405629 labels none
RUN draw-17 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.037378559256 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236027405629 labels none
RUN draw-17 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.037378559256 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236027405629 labels none
RUN draw-17 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.359905993514 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239091717073 labels none
RUN draw-17 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.359905993513 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239091717073 labels none
RUN draw-17 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.359905993513 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239091717073 labels none
RUN draw-17 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.359905993513 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239091717073 labels none
RUN draw-17 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1135.235578768896 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241231569007 labels H(9,0) +1, H(10,0) -1
RUN draw-17 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1135.235578768896 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241231569007 labels H(9,0) +1, H(10,0) -1
RUN draw-17 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1135.235578768896 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241231569007 labels H(9,0) +1, H(10,0) -1
RUN draw-17 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1135.235578768896 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241231569007 labels H(9,0) +1, H(10,0) -1
RUN draw-17 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1135.235578768896 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241231569007 labels H(9,0) +1, H(10,0) -1
LANDING draw-17 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-17 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 17
DRAW RELAX 18
START draw P3 PASS E -1140.540689131203 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1145.771810653118 set [] index 0 zero 1 labels none
START draw X0 PASS E -1141.772324721117 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1141.781857008741 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1140.254003238377 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1137.782487515394 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-18 J16 0.97840973492402183 T16 0.98472293006501133 Ic16 1.7415616726043264 J18 1.0509240681381899 T18 0.93407864915284766 Ic18 1.6724452505749101 J20 0.99656513284055881 T20 0.90476316558889935 Ic20 1.5230958065139841 weak 14 H(7,0) Ic 1.4801571638694291
RUN draw-18 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.540689131203 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241353984769 labels none
RUN draw-18 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.540689131203 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241353984769 labels none
RUN draw-18 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.540689131203 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241353984769 labels none
RUN draw-18 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.540689131203 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241353984769 labels none
RUN draw-18 P3 0.5 class Left bottom [8, 9, 140, 141] E -1141.607850680262 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241538169577 labels H(10,0) -1
RUN draw-18 P3 0.40000000000000002 class Empty bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-18 P3 0.29999999999999999 class Empty bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-18 P3 0.20000000000000001 class Empty bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-18 P3 0.10000000000000001 class Empty bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-18 P3-bisect 0.55000000000000004 class Left bottom [8, 9, 140, 141] E -1141.607850680262 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241538169577 labels H(10,0) -1
RUN draw-18 P3-bisect 0.57499999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.540689131203 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241353984769 labels none
RUN draw-18 P3-bisect 0.5625 class Left bottom [8, 9, 140, 141] E -1141.607850680262 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241538169577 labels H(10,0) -1
RUN draw-18 P3-bisect 0.56874999999999998 class Left bottom [8, 9, 140, 141] E -1141.607850680262 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241538169577 labels H(10,0) -1
RUN draw-18 P3-bisect 0.57187499999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.540689131203 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241353984769 labels none
RUN draw-18 P3-bisect 0.5703125 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.540689131203 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241353984769 labels none
RUN draw-18 P3-bisect 0.56953125000000004 class Left bottom [8, 9, 140, 141] E -1141.607850680262 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241538169577 labels H(10,0) -1
COLLAPSE draw-18 P3 level 0.56992187500000002 lo 0.56953125000000004 hi 0.5703125 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-18 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-18 P3 0.55000000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-18 P3 0.5625 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-18 P3 0.56874999999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-18 P3 0.56953125000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-18 ground 0.90000000000000002 class Kept bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels none
RUN draw-18 ground 0.80000000000000004 class Kept bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels none
RUN draw-18 ground 0.69999999999999996 class Kept bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels none
RUN draw-18 ground 0.59999999999999998 class Kept bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels none
RUN draw-18 ground 0.5 class Kept bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels none
RUN draw-18 ground 0.40000000000000002 class Kept bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels none
RUN draw-18 ground 0.29999999999999999 class Kept bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels none
RUN draw-18 ground 0.20000000000000001 class Kept bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels none
RUN draw-18 ground 0.10000000000000001 class Kept bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels none
RUN draw-18 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1141.772324721117 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241506203992 labels none
RUN draw-18 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1141.772324721117 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241506203992 labels none
RUN draw-18 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1141.772324721117 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241506203992 labels none
RUN draw-18 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1141.772324721117 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241506203992 labels none
RUN draw-18 X0 0.5 class Empty bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels H(9,0) +1, H(10,0) -1
RUN draw-18 X0 0.40000000000000002 class Empty bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels H(9,0) +1, H(10,0) -1
RUN draw-18 X0 0.29999999999999999 class Empty bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels H(9,0) +1, H(10,0) -1
RUN draw-18 X0 0.20000000000000001 class Empty bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels H(9,0) +1, H(10,0) -1
RUN draw-18 X0 0.10000000000000001 class Empty bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels H(9,0) +1, H(10,0) -1
RUN draw-18 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1141.772324721117 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241506203992 labels none
RUN draw-18 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1141.772324721117 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241506203992 labels none
RUN draw-18 X0-bisect 0.51249999999999996 class Kept bottom [9, 10, 141, 142] E -1141.772324721117 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241506203992 labels none
RUN draw-18 X0-bisect 0.50624999999999998 class Kept bottom [9, 10, 141, 142] E -1141.772324721117 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241506203992 labels none
RUN draw-18 X0-bisect 0.50312500000000004 class Empty bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels H(9,0) +1, H(10,0) -1
RUN draw-18 X0-bisect 0.50468749999999996 class Empty bottom [] E -1145.771810653118 set [] index 0 zero 1 lambda1 0.242459241464 labels H(9,0) +1, H(10,0) -1
RUN draw-18 X0-bisect 0.50546874999999991 class Kept bottom [9, 10, 141, 142] E -1141.772324721117 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241506203992 labels none
COLLAPSE draw-18 X0 level 0.50507812499999993 lo 0.50468749999999996 hi 0.50546874999999991 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-18 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1141.781857008741 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240452679413 labels none
RUN draw-18 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1141.781857008741 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240452679413 labels none
RUN draw-18 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1141.781857008741 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240452679413 labels none
RUN draw-18 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1141.781857008741 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240452679413 labels none
RUN draw-18 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1141.781857008741 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240452679413 labels none
RUN draw-18 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1141.781857008741 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240452679413 labels none
RUN draw-18 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1141.781857008741 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240452679413 labels none
RUN draw-18 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1141.781857008741 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240452679413 labels none
RUN draw-18 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1141.781857008741 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240452679413 labels none
RUN draw-18 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.254003238377 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240308589632 labels none
RUN draw-18 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.254003238377 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240308589632 labels none
RUN draw-18 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.254003238377 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240308589632 labels none
RUN draw-18 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.254003238377 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240308589632 labels none
RUN draw-18 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.254003238377 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240308589632 labels none
RUN draw-18 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.254003238377 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240308589632 labels none
RUN draw-18 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.254003238377 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240308589632 labels none
RUN draw-18 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.254003238377 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240308589632 labels none
RUN draw-18 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.254003238377 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240308589632 labels none
RUN draw-18 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.782487515394 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239869446599 labels none
RUN draw-18 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.782487515394 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239869446599 labels none
RUN draw-18 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.782487515394 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239869446599 labels none
RUN draw-18 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.782487515394 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239869446599 labels none
RUN draw-18 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.782487515394 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239869446599 labels none
RUN draw-18 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1141.594116557917 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240584442478 labels H(9,0) +1, H(10,0) -1
RUN draw-18 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1141.594116557917 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240584442478 labels H(9,0) +1, H(10,0) -1
RUN draw-18 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1141.594116557917 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240584442478 labels H(9,0) +1, H(10,0) -1
RUN draw-18 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1141.594116557917 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240584442478 labels H(9,0) +1, H(10,0) -1
LANDING draw-18 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-18 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 18
DRAW RELAX 19
START draw P3 PASS E -1133.867538270055 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1139.209064097177 set [] index 0 zero 1 labels none
START draw X0 PASS E -1135.263209016204 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1135.144862458382 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1133.863480232741 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1131.505582150361 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-19 J16 1.0081623710253731 T16 0.97651538805525773 Ic16 1.7483894770558603 J18 0.92199704317820952 T18 0.89608268820378312 Ic18 1.3944698745568014 J20 0.97593278984081722 T20 0.92975389545161213 Ic20 1.5429281779023971 weak 8 H(4,0) Ic 1.3712755142805215
RUN draw-19 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.867538270055 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236401906579 labels none
RUN draw-19 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.867538270055 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236401906579 labels none
RUN draw-19 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.867538270055 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236401906579 labels none
RUN draw-19 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.867538270055 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236401906579 labels none
RUN draw-19 P3 0.5 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-19 P3 0.40000000000000002 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-19 P3 0.29999999999999999 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-19 P3 0.20000000000000001 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-19 P3 0.10000000000000001 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-19 P3-bisect 0.55000000000000004 class Left bottom [8, 9, 140, 141] E -1135.213261019202 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.236900321518 labels H(10,0) -1
RUN draw-19 P3-bisect 0.57499999999999996 class Left bottom [8, 9, 140, 141] E -1135.213261019202 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.236900321518 labels H(10,0) -1
RUN draw-19 P3-bisect 0.58749999999999991 class Left bottom [8, 9, 140, 141] E -1135.213261019202 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.236900321518 labels H(10,0) -1
RUN draw-19 P3-bisect 0.59375 class Left bottom [8, 9, 140, 141] E -1135.213261019202 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.236900321518 labels H(10,0) -1
RUN draw-19 P3-bisect 0.59687500000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.867538270055 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236401906579 labels none
RUN draw-19 P3-bisect 0.59531250000000002 class Left bottom [8, 9, 140, 141] E -1135.213261019202 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.236900321518 labels H(10,0) -1
RUN draw-19 P3-bisect 0.59609375000000009 class Left bottom [8, 9, 140, 141] E -1135.213261019202 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.236900321518 labels H(10,0) -1
COLLAPSE draw-19 P3 level 0.59648437500000007 lo 0.59609375000000009 hi 0.59687500000000004 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-19 P3 0.55000000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-19 P3 0.57499999999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-19 P3 0.58749999999999991 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-19 P3 0.59375 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-19 P3 0.59531250000000002 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-19 P3 0.59609375000000009 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-19 ground 0.90000000000000002 class Kept bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels none
RUN draw-19 ground 0.80000000000000004 class Kept bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels none
RUN draw-19 ground 0.69999999999999996 class Kept bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels none
RUN draw-19 ground 0.59999999999999998 class Kept bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels none
RUN draw-19 ground 0.5 class Kept bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels none
RUN draw-19 ground 0.40000000000000002 class Kept bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels none
RUN draw-19 ground 0.29999999999999999 class Kept bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels none
RUN draw-19 ground 0.20000000000000001 class Kept bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels none
RUN draw-19 ground 0.10000000000000001 class Kept bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels none
RUN draw-19 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1135.263209016204 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236743730363 labels none
RUN draw-19 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1135.263209016204 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236743730363 labels none
RUN draw-19 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1135.263209016204 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236743730363 labels none
RUN draw-19 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1135.263209016204 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236743730363 labels none
RUN draw-19 X0 0.5 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(9,0) +1, H(10,0) -1
RUN draw-19 X0 0.40000000000000002 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(9,0) +1, H(10,0) -1
RUN draw-19 X0 0.29999999999999999 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(9,0) +1, H(10,0) -1
RUN draw-19 X0 0.20000000000000001 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(9,0) +1, H(10,0) -1
RUN draw-19 X0 0.10000000000000001 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(9,0) +1, H(10,0) -1
RUN draw-19 X0-bisect 0.55000000000000004 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(9,0) +1, H(10,0) -1
RUN draw-19 X0-bisect 0.57499999999999996 class Empty bottom [] E -1139.209064097177 set [] index 0 zero 1 lambda1 0.238965742721 labels H(9,0) +1, H(10,0) -1
RUN draw-19 X0-bisect 0.58749999999999991 class Kept bottom [9, 10, 141, 142] E -1135.263209016204 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236743730363 labels none
RUN draw-19 X0-bisect 0.58124999999999993 class Kept bottom [9, 10, 141, 142] E -1135.263209016204 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236743730363 labels none
RUN draw-19 X0-bisect 0.578125 class Kept bottom [9, 10, 141, 142] E -1135.263209016204 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236743730363 labels none
RUN draw-19 X0-bisect 0.57656249999999998 class Kept bottom [9, 10, 141, 142] E -1135.263209016204 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236743730363 labels none
RUN draw-19 X0-bisect 0.57578124999999991 class Kept bottom [9, 10, 141, 142] E -1135.263209016204 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236743730363 labels none
COLLAPSE draw-19 X0 level 0.57539062499999993 lo 0.57499999999999996 hi 0.57578124999999991 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-19 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1135.144862458382 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237526616673 labels none
RUN draw-19 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1135.144862458382 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237526616673 labels none
RUN draw-19 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1135.144862458382 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237526616673 labels none
RUN draw-19 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1135.144862458382 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237526616673 labels none
RUN draw-19 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1135.144862458382 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237526616673 labels none
RUN draw-19 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1135.144862458382 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237526616673 labels none
RUN draw-19 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1135.144862458382 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237526616673 labels none
RUN draw-19 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1135.144862458382 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237526616673 labels none
RUN draw-19 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1135.144862458382 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237526616673 labels none
RUN draw-19 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.863480232741 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237635335285 labels none
RUN draw-19 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.863480232742 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237635335285 labels none
RUN draw-19 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.863480232742 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237635335285 labels none
RUN draw-19 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.863480232742 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237635335285 labels none
RUN draw-19 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.863480232742 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237635335285 labels none
RUN draw-19 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.863480232742 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237635335285 labels none
RUN draw-19 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.863480232742 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237635335285 labels none
RUN draw-19 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.863480232742 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237635335285 labels none
RUN draw-19 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.863480232742 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237635335285 labels none
RUN draw-19 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.505582150361 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.234812415912 labels none
RUN draw-19 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.505582150361 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.234812415912 labels none
RUN draw-19 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.505582150362 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.234812415912 labels none
RUN draw-19 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.505582150361 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.234812415912 labels none
RUN draw-19 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1135.281276044200 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.236999077741 labels H(9,0) +1, H(10,0) -1
RUN draw-19 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1135.281276044200 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.236999077741 labels H(9,0) +1, H(10,0) -1
RUN draw-19 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1135.281276044200 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.236999077741 labels H(9,0) +1, H(10,0) -1
RUN draw-19 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1135.281276044200 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.236999077741 labels H(9,0) +1, H(10,0) -1
RUN draw-19 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1135.281276044200 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.236999077741 labels H(9,0) +1, H(10,0) -1
LANDING draw-19 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-19 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 19
DRAW RELAX 20
START draw P3 PASS E -1133.031852472746 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1138.165359024649 set [] index 0 zero 1 labels none
START draw X0 PASS E -1134.103434324314 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1134.081098796685 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1132.875496371832 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1130.192217457363 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-20 J16 0.8706655528453513 T16 0.94524968545438737 Ic16 1.4111412068428317 J18 0.96533621113629631 T18 0.87631955711486531 Ic18 1.4283477831148743 J20 0.98267875813152306 T20 0.9135495951593986 Ic20 1.5187946756861344 weak 16 H(8,0) Ic 1.4111412068428317
RUN draw-20 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.031852472746 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236888404286 labels none
RUN draw-20 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.031852472746 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236888404286 labels none
RUN draw-20 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.031852472746 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236888404286 labels none
RUN draw-20 P3 0.59999999999999998 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-20 P3 0.5 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-20 P3 0.40000000000000002 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-20 P3 0.29999999999999999 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-20 P3 0.20000000000000001 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-20 P3 0.10000000000000001 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-20 P3-bisect 0.64999999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.031852472746 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236888404286 labels none
RUN draw-20 P3-bisect 0.625 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.031852472746 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236888404286 labels none
RUN draw-20 P3-bisect 0.61250000000000004 class Left bottom [8, 9, 140, 141] E -1134.352412325564 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238837405850 labels H(10,0) -1
RUN draw-20 P3-bisect 0.61875000000000002 class Left bottom [8, 9, 140, 141] E -1134.352412325564 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238837405850 labels H(10,0) -1
RUN draw-20 P3-bisect 0.62187499999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.031852472746 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236888404286 labels none
RUN draw-20 P3-bisect 0.62031250000000004 class Left bottom [8, 9, 140, 141] E -1134.352412325564 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238837405850 labels H(10,0) -1
RUN draw-20 P3-bisect 0.62109375 class Left bottom [8, 9, 140, 141] E -1134.352412325564 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238837405850 labels H(10,0) -1
COLLAPSE draw-20 P3 level 0.62148437499999998 lo 0.62109375 hi 0.62187499999999996 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-20 P3 0.61250000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-20 P3 0.61875000000000002 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-20 P3 0.62031250000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-20 P3 0.62109375 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-20 ground 0.90000000000000002 class Kept bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels none
RUN draw-20 ground 0.80000000000000004 class Kept bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels none
RUN draw-20 ground 0.69999999999999996 class Kept bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels none
RUN draw-20 ground 0.59999999999999998 class Kept bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels none
RUN draw-20 ground 0.5 class Kept bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels none
RUN draw-20 ground 0.40000000000000002 class Kept bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels none
RUN draw-20 ground 0.29999999999999999 class Kept bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels none
RUN draw-20 ground 0.20000000000000001 class Kept bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels none
RUN draw-20 ground 0.10000000000000001 class Kept bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels none
RUN draw-20 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1134.103434324314 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238452326268 labels none
RUN draw-20 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1134.103434324314 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238452326268 labels none
RUN draw-20 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1134.103434324314 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238452326268 labels none
RUN draw-20 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1134.103434324314 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238452326268 labels none
RUN draw-20 X0 0.5 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(9,0) +1, H(10,0) -1
RUN draw-20 X0 0.40000000000000002 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(9,0) +1, H(10,0) -1
RUN draw-20 X0 0.29999999999999999 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(9,0) +1, H(10,0) -1
RUN draw-20 X0 0.20000000000000001 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(9,0) +1, H(10,0) -1
RUN draw-20 X0 0.10000000000000001 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(9,0) +1, H(10,0) -1
RUN draw-20 X0-bisect 0.55000000000000004 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(9,0) +1, H(10,0) -1
RUN draw-20 X0-bisect 0.57499999999999996 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(9,0) +1, H(10,0) -1
RUN draw-20 X0-bisect 0.58749999999999991 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(9,0) +1, H(10,0) -1
RUN draw-20 X0-bisect 0.59375 class Kept bottom [9, 10, 141, 142] E -1134.103434324314 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238452326268 labels none
RUN draw-20 X0-bisect 0.59062499999999996 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(9,0) +1, H(10,0) -1
RUN draw-20 X0-bisect 0.59218749999999998 class Kept bottom [9, 10, 141, 142] E -1134.103434324314 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238452326268 labels none
RUN draw-20 X0-bisect 0.59140624999999991 class Empty bottom [] E -1138.165359024649 set [] index 0 zero 1 lambda1 0.241039343318 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-20 X0 level 0.591796875 lo 0.59140624999999991 hi 0.59218749999999998 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-20 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1134.081098796685 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238761754525 labels none
RUN draw-20 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1134.081098796685 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238761754525 labels none
RUN draw-20 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1134.081098796685 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238761754525 labels none
RUN draw-20 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1134.081098796685 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238761754525 labels none
RUN draw-20 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1134.081098796685 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238761754525 labels none
RUN draw-20 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1134.081098796685 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238761754525 labels none
RUN draw-20 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1134.081098796685 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238761754525 labels none
RUN draw-20 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1134.081098796685 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238761754525 labels none
RUN draw-20 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1134.081098796685 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238761754525 labels none
RUN draw-20 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.875496371832 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237374032390 labels none
RUN draw-20 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.875496371832 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237374032390 labels none
RUN draw-20 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.875496371832 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237374032390 labels none
RUN draw-20 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.875496371832 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237374032390 labels none
RUN draw-20 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.875496371832 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237374032390 labels none
RUN draw-20 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.875496371832 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237374032390 labels none
RUN draw-20 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.875496371832 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237374032390 labels none
RUN draw-20 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.875496371832 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237374032390 labels none
RUN draw-20 P3-line2 0.10000000000000001 class Kept bottom [9, 20, 21, 22, 32, 33, 34, 141] E -1132.875496371832 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237374032390 labels none
RUN draw-20 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.192217457363 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236342606642 labels none
RUN draw-20 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.192217457362 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236342606642 labels none
RUN draw-20 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.192217457362 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236342606642 labels none
RUN draw-20 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1130.192217457362 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236342606642 labels none
RUN draw-20 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1134.086661313336 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239172264886 labels H(9,0) +1, H(10,0) -1
RUN draw-20 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1134.086661313336 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239172264886 labels H(9,0) +1, H(10,0) -1
RUN draw-20 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1134.086661313336 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239172264886 labels H(9,0) +1, H(10,0) -1
RUN draw-20 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1134.086661313336 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239172264886 labels H(9,0) +1, H(10,0) -1
RUN draw-20 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1134.086661313336 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239172264886 labels H(9,0) +1, H(10,0) -1
LANDING draw-20 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-20 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 20
DRAW RELAX 21
START draw P3 PASS E -1131.785959322291 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1137.249027902949 set [] index 0 zero 1 labels none
START draw X0 PASS E -1133.110198559269 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1132.865850108495 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1131.890232128467 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1129.217897222353 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-21 J16 0.96413073961767659 T16 0.97617104248077247 Ic16 1.6704069265522969 J18 0.97233469306095222 T18 0.9437895775989853 Ic18 1.5719741617848382 J20 0.99940903566570194 T20 0.94561396784310503 Ic20 1.6208278406593615 weak 12 H(6,0) Ic 1.4979367955755227
RUN draw-21 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.785959322290 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238866635946 labels none
RUN draw-21 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.785959322290 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238866635946 labels none
RUN draw-21 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.785959322290 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238866635946 labels none
RUN draw-21 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.785959322290 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238866635946 labels none
RUN draw-21 P3 0.5 class Left bottom [8, 9, 140, 141] E -1133.183605150307 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239861068242 labels H(10,0) -1
RUN draw-21 P3 0.40000000000000002 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-21 P3 0.29999999999999999 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-21 P3 0.20000000000000001 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-21 P3 0.10000000000000001 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-21 P3-bisect 0.55000000000000004 class Left bottom [8, 9, 140, 141] E -1133.183605150307 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239861068242 labels H(10,0) -1
RUN draw-21 P3-bisect 0.57499999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.785959322290 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238866635946 labels none
RUN draw-21 P3-bisect 0.5625 class Left bottom [8, 9, 140, 141] E -1133.183605150307 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239861068242 labels H(10,0) -1
RUN draw-21 P3-bisect 0.56874999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.785959322290 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238866635946 labels none
RUN draw-21 P3-bisect 0.56562500000000004 class Left bottom [8, 9, 140, 141] E -1133.183605150307 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239861068242 labels H(10,0) -1
RUN draw-21 P3-bisect 0.56718749999999996 class Left bottom [8, 9, 140, 141] E -1133.183605150307 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239861068242 labels H(10,0) -1
RUN draw-21 P3-bisect 0.56796874999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.785959322290 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238866635946 labels none
COLLAPSE draw-21 P3 level 0.56757812499999993 lo 0.56718749999999996 hi 0.56796874999999991 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-21 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-21 P3 0.55000000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-21 P3 0.5625 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-21 P3 0.56562500000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-21 P3 0.56718749999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-21 ground 0.90000000000000002 class Kept bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels none
RUN draw-21 ground 0.80000000000000004 class Kept bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels none
RUN draw-21 ground 0.69999999999999996 class Kept bottom [] E -1137.249027902949 set [] index 0 zero 1 lambda1 0.241808395292 labels none
RUN draw-21 ground 0.59999999999999998 class Kept bottom [] E -1137.249027902949 set [] index 0 zero 1 lambda1 0.241808395292 labels none
RUN draw-21 ground 0.5 class Kept bottom [] E -1137.249027902949 set [] index 0 zero 1 lambda1 0.241808395292 labels none
RUN draw-21 ground 0.40000000000000002 class Kept bottom [] E -1137.249027902949 set [] index 0 zero 1 lambda1 0.241808395292 labels none
RUN draw-21 ground 0.29999999999999999 class Kept bottom [] E -1137.249027902949 set [] index 0 zero 1 lambda1 0.241808395292 labels none
RUN draw-21 ground 0.20000000000000001 class Kept bottom [] E -1137.249027902949 set [] index 0 zero 1 lambda1 0.241808395292 labels none
RUN draw-21 ground 0.10000000000000001 class Kept bottom [] E -1137.249027902949 set [] index 0 zero 1 lambda1 0.241808395292 labels none
RUN draw-21 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1133.110198559269 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239848380968 labels none
RUN draw-21 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1133.110198559269 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239848380968 labels none
RUN draw-21 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1133.110198559269 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239848380968 labels none
RUN draw-21 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1133.110198559269 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239848380968 labels none
RUN draw-21 X0 0.5 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(9,0) +1, H(10,0) -1
RUN draw-21 X0 0.40000000000000002 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(9,0) +1, H(10,0) -1
RUN draw-21 X0 0.29999999999999999 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(9,0) +1, H(10,0) -1
RUN draw-21 X0 0.20000000000000001 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(9,0) +1, H(10,0) -1
RUN draw-21 X0 0.10000000000000001 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(9,0) +1, H(10,0) -1
RUN draw-21 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1133.110198559269 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239848380968 labels none
RUN draw-21 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1133.110198559269 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239848380968 labels none
RUN draw-21 X0-bisect 0.51249999999999996 class Kept bottom [9, 10, 141, 142] E -1133.110198559269 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239848380968 labels none
RUN draw-21 X0-bisect 0.50624999999999998 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(9,0) +1, H(10,0) -1
RUN draw-21 X0-bisect 0.50937499999999991 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(9,0) +1, H(10,0) -1
RUN draw-21 X0-bisect 0.51093749999999993 class Kept bottom [9, 10, 141, 142] E -1133.110198559269 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239848380968 labels none
RUN draw-21 X0-bisect 0.51015624999999987 class Empty bottom [] E -1137.249027902948 set [] index 0 zero 1 lambda1 0.241808395292 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-21 X0 level 0.51054687499999996 lo 0.51015624999999987 hi 0.51093749999999993 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-21 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1132.865850108495 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239859327085 labels none
RUN draw-21 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1132.865850108495 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239859327085 labels none
RUN draw-21 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1132.865850108495 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239859327085 labels none
RUN draw-21 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1132.865850108495 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239859327085 labels none
RUN draw-21 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1132.865850108495 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239859327085 labels none
RUN draw-21 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1132.865850108495 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239859327085 labels none
RUN draw-21 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1132.865850108495 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239859327085 labels none
RUN draw-21 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1132.865850108495 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239859327085 labels none
RUN draw-21 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1132.865850108495 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239859327085 labels none
RUN draw-21 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.890232128467 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238323038145 labels none
RUN draw-21 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.890232128467 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238323038145 labels none
RUN draw-21 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.890232128467 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238323038145 labels none
RUN draw-21 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.890232128467 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238323038145 labels none
RUN draw-21 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.890232128467 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238323038145 labels none
RUN draw-21 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.890232128467 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238323038145 labels none
RUN draw-21 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.890232128467 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238323038145 labels none
RUN draw-21 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.890232128467 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238323038145 labels none
RUN draw-21 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.890232128467 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238323038145 labels none
RUN draw-21 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.217897222354 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237460979927 labels none
RUN draw-21 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.217897222353 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237460979927 labels none
RUN draw-21 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.217897222353 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237460979927 labels none
RUN draw-21 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.217897222353 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237460979927 labels none
RUN draw-21 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.217897222353 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237460979927 labels none
RUN draw-21 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1133.196142556388 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239551734937 labels H(9,0) +1, H(10,0) -1
RUN draw-21 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1133.196142556388 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239551734937 labels H(9,0) +1, H(10,0) -1
RUN draw-21 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1133.196142556388 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239551734937 labels H(9,0) +1, H(10,0) -1
RUN draw-21 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1133.196142556388 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239551734937 labels H(9,0) +1, H(10,0) -1
LANDING draw-21 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-21 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 21
DRAW RELAX 22
START draw P3 PASS E -1138.487353795008 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1143.689614791902 set [] index 0 zero 1 labels none
START draw X0 PASS E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1139.764039656390 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1138.244007428952 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1135.795225067583 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-22 J16 0.94364954251022204 T16 0.93545900607179389 Ic16 1.5049641522970754 J18 0.96721746637509121 T18 0.96756437923490379 Ic18 1.6392142226103259 J20 1.0471407788531626 T20 0.95574612213106358 Ic20 1.7302877471457272 weak 8 H(4,0) Ic 1.4882063407727222
RUN draw-22 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.487353795008 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238884419378 labels none
RUN draw-22 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.487353795009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238884419378 labels none
RUN draw-22 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.487353795009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238884419378 labels none
RUN draw-22 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.487353795009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238884419378 labels none
RUN draw-22 P3 0.5 class Right bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels H(8,0) -1
RUN draw-22 P3 0.40000000000000002 class Empty bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-22 P3 0.29999999999999999 class Empty bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-22 P3 0.20000000000000001 class Empty bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-22 P3 0.10000000000000001 class Empty bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-22 P3-bisect 0.55000000000000004 class Right bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels H(8,0) -1
RUN draw-22 P3-bisect 0.57499999999999996 class Right bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels H(8,0) -1
RUN draw-22 P3-bisect 0.58749999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.487353795009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238884419378 labels none
RUN draw-22 P3-bisect 0.58124999999999993 class Right bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels H(8,0) -1
RUN draw-22 P3-bisect 0.58437499999999987 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.487353795009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238884419378 labels none
RUN draw-22 P3-bisect 0.58281249999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.487353795009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238884419378 labels none
RUN draw-22 P3-bisect 0.58203125 class Right bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels H(8,0) -1
COLLAPSE draw-22 P3 level 0.58242187499999998 lo 0.58203125 hi 0.58281249999999996 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-22 P3 0.5 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-22 P3 0.55000000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-22 P3 0.57499999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-22 P3 0.58124999999999993 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-22 P3 0.58203125 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-22 ground 0.90000000000000002 class Kept bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels none
RUN draw-22 ground 0.80000000000000004 class Kept bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels none
RUN draw-22 ground 0.69999999999999996 class Kept bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels none
RUN draw-22 ground 0.59999999999999998 class Kept bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels none
RUN draw-22 ground 0.5 class Kept bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels none
RUN draw-22 ground 0.40000000000000002 class Kept bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels none
RUN draw-22 ground 0.29999999999999999 class Kept bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels none
RUN draw-22 ground 0.20000000000000001 class Kept bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels none
RUN draw-22 ground 0.10000000000000001 class Kept bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels none
RUN draw-22 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels none
RUN draw-22 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels none
RUN draw-22 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels none
RUN draw-22 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels none
RUN draw-22 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels none
RUN draw-22 X0 0.40000000000000002 class Empty bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels H(9,0) +1, H(10,0) -1
RUN draw-22 X0 0.29999999999999999 class Empty bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels H(9,0) +1, H(10,0) -1
RUN draw-22 X0 0.20000000000000001 class Empty bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels H(9,0) +1, H(10,0) -1
RUN draw-22 X0 0.10000000000000001 class Empty bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels H(9,0) +1, H(10,0) -1
RUN draw-22 X0-bisect 0.45000000000000001 class Kept bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels none
RUN draw-22 X0-bisect 0.42500000000000004 class Kept bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels none
RUN draw-22 X0-bisect 0.41250000000000003 class Empty bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels H(9,0) +1, H(10,0) -1
RUN draw-22 X0-bisect 0.41875000000000007 class Empty bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels H(9,0) +1, H(10,0) -1
RUN draw-22 X0-bisect 0.42187500000000006 class Empty bottom [] E -1143.689614791902 set [] index 0 zero 1 lambda1 0.242599323892 labels H(9,0) +1, H(10,0) -1
RUN draw-22 X0-bisect 0.42343750000000002 class Kept bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels none
RUN draw-22 X0-bisect 0.42265625000000007 class Kept bottom [9, 10, 141, 142] E -1139.720809189603 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241546028135 labels none
COLLAPSE draw-22 X0 level 0.42226562500000009 lo 0.42187500000000006 hi 0.42265625000000007 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-22 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1139.764039656390 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241421714659 labels none
RUN draw-22 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1139.764039656390 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241421714659 labels none
RUN draw-22 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1139.764039656390 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241421714659 labels none
RUN draw-22 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1139.764039656390 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241421714659 labels none
RUN draw-22 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1139.764039656390 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241421714659 labels none
RUN draw-22 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1139.764039656390 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241421714659 labels none
RUN draw-22 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1139.764039656390 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241421714659 labels none
RUN draw-22 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1139.764039656390 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241421714659 labels none
RUN draw-22 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1139.764039656390 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241421714659 labels none
RUN draw-22 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.244007428951 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238998426013 labels none
RUN draw-22 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.244007428952 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238998426013 labels none
RUN draw-22 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.244007428952 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238998426013 labels none
RUN draw-22 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.244007428952 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238998426013 labels none
RUN draw-22 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.244007428952 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238998426013 labels none
RUN draw-22 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.244007428952 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238998426013 labels none
RUN draw-22 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.244007428952 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238998426013 labels none
RUN draw-22 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.244007428952 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238998426013 labels none
RUN draw-22 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.244007428952 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238998426013 labels none
RUN draw-22 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.795225067583 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239500083045 labels none
RUN draw-22 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.795225067583 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239500083045 labels none
RUN draw-22 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.795225067583 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239500083045 labels none
RUN draw-22 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.795225067583 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239500083045 labels none
RUN draw-22 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.795225067583 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239500083045 labels none
RUN draw-22 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1139.599426106820 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241075467488 labels H(9,0) +1, H(10,0) -1
RUN draw-22 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1139.599426106820 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241075467488 labels H(9,0) +1, H(10,0) -1
RUN draw-22 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1139.599426106820 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241075467488 labels H(9,0) +1, H(10,0) -1
RUN draw-22 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1139.599426106820 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241075467488 labels H(9,0) +1, H(10,0) -1
LANDING draw-22 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-22 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 22
DRAW RELAX 23
START draw P3 PASS E -1136.074495646564 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1141.303494157539 set [] index 0 zero 1 labels none
START draw X0 PASS E -1137.289299412163 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1137.339300378042 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1135.781369385240 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1133.395149192076 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-23 J16 0.99822957725721395 T16 0.95631853030863734 Ic16 1.6513294449722309 J18 1.0016663902115204 T18 0.94475047745578267 Ic18 1.6220632855452599 J20 1.0048273942240638 T20 0.91667167015120288 Ic20 1.5594840387925359 weak 12 H(6,0) Ic 1.5111997529223693
RUN draw-23 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.074495646564 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238319943818 labels none
RUN draw-23 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.074495646564 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238319943818 labels none
RUN draw-23 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.074495646564 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238319943818 labels none
RUN draw-23 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.074495646564 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238319943818 labels none
RUN draw-23 P3 0.5 class Left bottom [8, 9, 140, 141] E -1137.373671887451 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238247181157 labels H(10,0) -1
RUN draw-23 P3 0.40000000000000002 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-23 P3 0.29999999999999999 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-23 P3 0.20000000000000001 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-23 P3 0.10000000000000001 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-23 P3-bisect 0.55000000000000004 class Left bottom [8, 9, 140, 141] E -1137.373671887451 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238247181157 labels H(10,0) -1
RUN draw-23 P3-bisect 0.57499999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.074495646564 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238319943818 labels none
RUN draw-23 P3-bisect 0.5625 class Left bottom [8, 9, 140, 141] E -1137.373671887451 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238247181157 labels H(10,0) -1
RUN draw-23 P3-bisect 0.56874999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.074495646564 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238319943818 labels none
RUN draw-23 P3-bisect 0.56562500000000004 class Left bottom [8, 9, 140, 141] E -1137.373671887451 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238247181157 labels H(10,0) -1
RUN draw-23 P3-bisect 0.56718749999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.074495646564 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238319943818 labels none
RUN draw-23 P3-bisect 0.56640625 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.074495646564 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238319943818 labels none
COLLAPSE draw-23 P3 level 0.56601562500000002 lo 0.56562500000000004 hi 0.56640625 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-23 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-23 P3 0.55000000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-23 P3 0.5625 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-23 P3 0.56562500000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-23 ground 0.90000000000000002 class Kept bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels none
RUN draw-23 ground 0.80000000000000004 class Kept bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels none
RUN draw-23 ground 0.69999999999999996 class Kept bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels none
RUN draw-23 ground 0.59999999999999998 class Kept bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels none
RUN draw-23 ground 0.5 class Kept bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels none
RUN draw-23 ground 0.40000000000000002 class Kept bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels none
RUN draw-23 ground 0.29999999999999999 class Kept bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels none
RUN draw-23 ground 0.20000000000000001 class Kept bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels none
RUN draw-23 ground 0.10000000000000001 class Kept bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels none
RUN draw-23 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1137.289299412163 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237937791949 labels none
RUN draw-23 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1137.289299412163 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237937791949 labels none
RUN draw-23 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1137.289299412163 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237937791949 labels none
RUN draw-23 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1137.289299412163 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237937791949 labels none
RUN draw-23 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1137.289299412163 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237937791949 labels none
RUN draw-23 X0 0.40000000000000002 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(9,0) +1, H(10,0) -1
RUN draw-23 X0 0.29999999999999999 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(9,0) +1, H(10,0) -1
RUN draw-23 X0 0.20000000000000001 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(9,0) +1, H(10,0) -1
RUN draw-23 X0 0.10000000000000001 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(9,0) +1, H(10,0) -1
RUN draw-23 X0-bisect 0.45000000000000001 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(9,0) +1, H(10,0) -1
RUN draw-23 X0-bisect 0.47499999999999998 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(9,0) +1, H(10,0) -1
RUN draw-23 X0-bisect 0.48749999999999999 class Kept bottom [9, 10, 141, 142] E -1137.289299412163 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237937791949 labels none
RUN draw-23 X0-bisect 0.48124999999999996 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(9,0) +1, H(10,0) -1
RUN draw-23 X0-bisect 0.484375 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(9,0) +1, H(10,0) -1
RUN draw-23 X0-bisect 0.48593750000000002 class Empty bottom [] E -1141.303494157539 set [] index 0 zero 1 lambda1 0.240488558487 labels H(9,0) +1, H(10,0) -1
RUN draw-23 X0-bisect 0.48671874999999998 class Kept bottom [9, 10, 141, 142] E -1137.289299412163 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237937791949 labels none
COLLAPSE draw-23 X0 level 0.486328125 lo 0.48593750000000002 hi 0.48671874999999998 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-23 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1137.339300378042 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239507594569 labels none
RUN draw-23 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1137.339300378042 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239507594569 labels none
RUN draw-23 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1137.339300378042 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239507594569 labels none
RUN draw-23 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1137.339300378042 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239507594569 labels none
RUN draw-23 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1137.339300378042 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239507594569 labels none
RUN draw-23 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1137.339300378042 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239507594569 labels none
RUN draw-23 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1137.339300378042 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239507594569 labels none
RUN draw-23 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1137.339300378042 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239507594569 labels none
RUN draw-23 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1137.339300378042 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239507594569 labels none
RUN draw-23 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.781369385240 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238349734225 labels none
RUN draw-23 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.781369385240 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238349734225 labels none
RUN draw-23 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.781369385240 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238349734225 labels none
RUN draw-23 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.781369385240 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238349734225 labels none
RUN draw-23 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.781369385240 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238349734225 labels none
RUN draw-23 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.781369385240 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238349734225 labels none
RUN draw-23 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.781369385240 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238349734225 labels none
RUN draw-23 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.781369385240 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238349734225 labels none
RUN draw-23 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.781369385240 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238349734225 labels none
RUN draw-23 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.395149192076 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237046195726 labels none
RUN draw-23 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.395149192076 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237046195726 labels none
RUN draw-23 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.395149192076 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237046195726 labels none
RUN draw-23 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.395149192076 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237046195726 labels none
RUN draw-23 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.395149192076 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237046195726 labels none
RUN draw-23 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1137.240393076207 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239512771204 labels H(9,0) +1, H(10,0) -1
RUN draw-23 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1137.240393076207 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239512771204 labels H(9,0) +1, H(10,0) -1
RUN draw-23 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.240393076207 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239512771204 labels H(9,0) +1, H(10,0) -1
RUN draw-23 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.240393076207 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239512771204 labels H(9,0) +1, H(10,0) -1
LANDING draw-23 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-23 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 23
DRAW RELAX 24
START draw P3 PASS E -1137.448302631903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1142.783595223860 set [] index 0 zero 1 labels none
START draw X0 PASS E -1138.655860218801 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1138.778240064376 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1137.453362932686 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1134.728096873586 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-24 J16 1.0234369317470047 T16 0.95397975147148195 Ic16 1.6853310714660097 J18 0.99660630810519135 T18 0.92870961696439003 Ic18 1.5731716983310464 J20 0.91844449688798624 T20 0.95564091827247311 Ic20 1.5173176776332311 weak 14 H(7,0) Ic 1.4360422744769812
RUN draw-24 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.448302631903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238817085748 labels none
RUN draw-24 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.448302631903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238817085748 labels none
RUN draw-24 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.448302631903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238817085748 labels none
RUN draw-24 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.448302631903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238817085748 labels none
RUN draw-24 P3 0.5 class Left bottom [8, 9, 140, 141] E -1138.726193604879 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239685546103 labels H(10,0) -1
RUN draw-24 P3 0.40000000000000002 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-24 P3 0.29999999999999999 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-24 P3 0.20000000000000001 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-24 P3 0.10000000000000001 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-24 P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.448302631903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238817085748 labels none
RUN draw-24 P3-bisect 0.52500000000000002 class Left bottom [8, 9, 140, 141] E -1138.726193604879 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239685546103 labels H(10,0) -1
RUN draw-24 P3-bisect 0.53750000000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.448302631903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238817085748 labels none
RUN draw-24 P3-bisect 0.53125 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.448302631903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238817085748 labels none
RUN draw-24 P3-bisect 0.52812499999999996 class Left bottom [8, 9, 140, 141] E -1138.726193604879 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239685546103 labels H(10,0) -1
RUN draw-24 P3-bisect 0.52968749999999998 class Left bottom [8, 9, 140, 141] E -1138.726193604879 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239685546103 labels H(10,0) -1
RUN draw-24 P3-bisect 0.53046875000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.448302631903 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238817085748 labels none
COLLAPSE draw-24 P3 level 0.53007812499999996 lo 0.52968749999999998 hi 0.53046875000000004 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-24 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-24 P3 0.52500000000000002 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-24 P3 0.52812499999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-24 P3 0.52968749999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-24 ground 0.90000000000000002 class Kept bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels none
RUN draw-24 ground 0.80000000000000004 class Kept bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels none
RUN draw-24 ground 0.69999999999999996 class Kept bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels none
RUN draw-24 ground 0.59999999999999998 class Kept bottom [] E -1142.783595223859 set [] index 0 zero 1 lambda1 0.241647756675 labels none
RUN draw-24 ground 0.5 class Kept bottom [] E -1142.783595223859 set [] index 0 zero 1 lambda1 0.241647756675 labels none
RUN draw-24 ground 0.40000000000000002 class Kept bottom [] E -1142.783595223859 set [] index 0 zero 1 lambda1 0.241647756675 labels none
RUN draw-24 ground 0.29999999999999999 class Kept bottom [] E -1142.783595223859 set [] index 0 zero 1 lambda1 0.241647756675 labels none
RUN draw-24 ground 0.20000000000000001 class Kept bottom [] E -1142.783595223859 set [] index 0 zero 1 lambda1 0.241647756675 labels none
RUN draw-24 ground 0.10000000000000001 class Kept bottom [] E -1142.783595223859 set [] index 0 zero 1 lambda1 0.241647756675 labels none
RUN draw-24 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1138.655860218801 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240211098917 labels none
RUN draw-24 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1138.655860218801 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240211098917 labels none
RUN draw-24 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1138.655860218801 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240211098917 labels none
RUN draw-24 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1138.655860218801 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240211098917 labels none
RUN draw-24 X0 0.5 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(9,0) +1, H(10,0) -1
RUN draw-24 X0 0.40000000000000002 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(9,0) +1, H(10,0) -1
RUN draw-24 X0 0.29999999999999999 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(9,0) +1, H(10,0) -1
RUN draw-24 X0 0.20000000000000001 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(9,0) +1, H(10,0) -1
RUN draw-24 X0 0.10000000000000001 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(9,0) +1, H(10,0) -1
RUN draw-24 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1138.655860218801 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240211098917 labels none
RUN draw-24 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1138.655860218801 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240211098917 labels none
RUN draw-24 X0-bisect 0.51249999999999996 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(9,0) +1, H(10,0) -1
RUN draw-24 X0-bisect 0.51875000000000004 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(9,0) +1, H(10,0) -1
RUN draw-24 X0-bisect 0.52187500000000009 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(9,0) +1, H(10,0) -1
RUN draw-24 X0-bisect 0.5234375 class Empty bottom [] E -1142.783595223860 set [] index 0 zero 1 lambda1 0.241647756675 labels H(9,0) +1, H(10,0) -1
RUN draw-24 X0-bisect 0.52421874999999996 class Kept bottom [9, 10, 141, 142] E -1138.655860218801 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240211098917 labels none
COLLAPSE draw-24 X0 level 0.52382812499999998 lo 0.5234375 hi 0.52421874999999996 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-24 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1138.778240064376 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240357544481 labels none
RUN draw-24 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1138.778240064376 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240357544481 labels none
RUN draw-24 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1138.778240064376 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240357544481 labels none
RUN draw-24 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1138.778240064376 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240357544481 labels none
RUN draw-24 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1138.778240064376 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240357544481 labels none
RUN draw-24 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1138.778240064376 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240357544481 labels none
RUN draw-24 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1138.778240064376 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240357544481 labels none
RUN draw-24 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1138.778240064376 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240357544481 labels none
RUN draw-24 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1138.778240064376 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240357544481 labels none
RUN draw-24 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.453362932686 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236755186559 labels none
RUN draw-24 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.453362932686 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236755186559 labels none
RUN draw-24 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.453362932686 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236755186559 labels none
RUN draw-24 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.453362932686 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236755186559 labels none
RUN draw-24 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.453362932686 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236755186559 labels none
RUN draw-24 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.453362932686 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236755186559 labels none
RUN draw-24 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.453362932686 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236755186559 labels none
RUN draw-24 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.453362932686 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236755186559 labels none
RUN draw-24 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.453362932686 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.236755186559 labels none
RUN draw-24 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.728096873586 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238070959061 labels none
RUN draw-24 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.728096873586 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238070959061 labels none
RUN draw-24 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.728096873586 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238070959061 labels none
RUN draw-24 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.728096873586 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238070959061 labels none
RUN draw-24 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1138.667343388032 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239967639446 labels H(9,0) +1, H(10,0) -1
RUN draw-24 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1138.667343388032 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239967639446 labels H(9,0) +1, H(10,0) -1
RUN draw-24 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1138.667343388032 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239967639446 labels H(9,0) +1, H(10,0) -1
RUN draw-24 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1138.667343388032 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239967639446 labels H(9,0) +1, H(10,0) -1
RUN draw-24 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1138.667343388032 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239967639446 labels H(9,0) +1, H(10,0) -1
LANDING draw-24 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-24 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 24
DRAW RELAX 25
START draw P3 PASS E -1135.673020700190 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1140.872712144963 set [] index 0 zero 1 labels none
START draw X0 PASS E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1136.837759681343 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1135.708928371891 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1133.206035929026 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-25 J16 0.93231384377434057 T16 0.94764462129089422 Ic16 1.5174218709996692 J18 0.98405026278385832 T18 0.97088539372114935 Ic18 1.6812318831401714 J20 0.96432172407235861 T20 0.97775639031307693 Ic20 1.6783321026780602 weak 4 H(2,0) Ic 1.378321097615848
RUN draw-25 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.673020700190 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239076209442 labels none
RUN draw-25 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.673020700190 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239076209442 labels none
RUN draw-25 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.673020700190 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239076209442 labels none
RUN draw-25 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.673020700190 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239076209442 labels none
RUN draw-25 P3 0.5 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.673020700190 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239076209442 labels none
RUN draw-25 P3 0.40000000000000002 class Empty bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-25 P3 0.29999999999999999 class Empty bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-25 P3 0.20000000000000001 class Empty bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-25 P3 0.10000000000000001 class Empty bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-25 P3-bisect 0.45000000000000001 class Right bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels H(8,0) -1
RUN draw-25 P3-bisect 0.47499999999999998 class Right bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels H(8,0) -1
RUN draw-25 P3-bisect 0.48749999999999999 class Right bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels H(8,0) -1
RUN draw-25 P3-bisect 0.49375000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.673020700190 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239076209442 labels none
RUN draw-25 P3-bisect 0.49062499999999998 class Right bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels H(8,0) -1
RUN draw-25 P3-bisect 0.4921875 class Right bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels H(8,0) -1
RUN draw-25 P3-bisect 0.49296875000000001 class Right bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels H(8,0) -1
COLLAPSE draw-25 P3 level 0.49335937500000004 lo 0.49296875000000001 hi 0.49375000000000002 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-25 P3 0.45000000000000001 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-25 P3 0.47499999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-25 P3 0.48749999999999999 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-25 P3 0.49062499999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-25 P3 0.4921875 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-25 P3 0.49296875000000001 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-25 ground 0.90000000000000002 class Kept bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels none
RUN draw-25 ground 0.80000000000000004 class Kept bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels none
RUN draw-25 ground 0.69999999999999996 class Kept bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels none
RUN draw-25 ground 0.59999999999999998 class Kept bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels none
RUN draw-25 ground 0.5 class Kept bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels none
RUN draw-25 ground 0.40000000000000002 class Kept bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels none
RUN draw-25 ground 0.29999999999999999 class Kept bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels none
RUN draw-25 ground 0.20000000000000001 class Kept bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels none
RUN draw-25 ground 0.10000000000000001 class Kept bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels none
RUN draw-25 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels none
RUN draw-25 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels none
RUN draw-25 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels none
RUN draw-25 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels none
RUN draw-25 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels none
RUN draw-25 X0 0.40000000000000002 class Empty bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels H(9,0) +1, H(10,0) -1
RUN draw-25 X0 0.29999999999999999 class Empty bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels H(9,0) +1, H(10,0) -1
RUN draw-25 X0 0.20000000000000001 class Empty bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels H(9,0) +1, H(10,0) -1
RUN draw-25 X0 0.10000000000000001 class Empty bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels H(9,0) +1, H(10,0) -1
RUN draw-25 X0-bisect 0.45000000000000001 class Kept bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels none
RUN draw-25 X0-bisect 0.42500000000000004 class Empty bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels H(9,0) +1, H(10,0) -1
RUN draw-25 X0-bisect 0.4375 class Kept bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels none
RUN draw-25 X0-bisect 0.43125000000000002 class Kept bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels none
RUN draw-25 X0-bisect 0.42812500000000003 class Kept bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels none
RUN draw-25 X0-bisect 0.42656250000000007 class Empty bottom [] E -1140.872712144964 set [] index 0 zero 1 lambda1 0.241745507027 labels H(9,0) +1, H(10,0) -1
RUN draw-25 X0-bisect 0.42734375000000002 class Kept bottom [9, 10, 141, 142] E -1136.760505378183 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239861412363 labels none
COLLAPSE draw-25 X0 level 0.42695312500000004 lo 0.42656250000000007 hi 0.42734375000000002 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-25 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1136.837759681342 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239164368123 labels none
RUN draw-25 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1136.837759681342 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239164368123 labels none
RUN draw-25 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1136.837759681342 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239164368123 labels none
RUN draw-25 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1136.837759681342 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239164368123 labels none
RUN draw-25 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1136.837759681342 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239164368123 labels none
RUN draw-25 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1136.837759681342 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239164368123 labels none
RUN draw-25 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1136.837759681342 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239164368123 labels none
RUN draw-25 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1136.837759681342 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239164368123 labels none
RUN draw-25 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1136.837759681342 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239164368123 labels none
RUN draw-25 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.708928371891 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239311556975 labels none
RUN draw-25 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.708928371891 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239311556975 labels none
RUN draw-25 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.708928371891 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239311556975 labels none
RUN draw-25 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.708928371891 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239311556975 labels none
RUN draw-25 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.708928371891 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239311556975 labels none
RUN draw-25 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.708928371891 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239311556975 labels none
RUN draw-25 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.708928371891 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239311556975 labels none
RUN draw-25 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.708928371891 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239311556975 labels none
RUN draw-25 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.708928371891 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239311556975 labels none
RUN draw-25 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.206035929026 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238054864126 labels none
RUN draw-25 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.206035929026 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238054864126 labels none
RUN draw-25 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.206035929026 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238054864126 labels none
RUN draw-25 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.206035929026 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238054864126 labels none
RUN draw-25 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.206035929026 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238054864126 labels none
RUN draw-25 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1137.134828236604 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240062648830 labels H(9,0) +1, H(10,0) -1
RUN draw-25 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1137.134828236604 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240062648830 labels H(9,0) +1, H(10,0) -1
RUN draw-25 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.134828236604 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240062648830 labels H(9,0) +1, H(10,0) -1
RUN draw-25 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.134828236604 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240062648830 labels H(9,0) +1, H(10,0) -1
LANDING draw-25 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-25 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 25
DRAW RELAX 26
START draw P3 PASS E -1135.499035259794 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1140.777889398845 set [] index 0 zero 1 labels none
START draw X0 PASS E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1136.637075154271 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1135.507145919512 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1132.897269615926 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-26 J16 1.0157573548411623 T16 0.92074446399943866 Ic16 1.5852339461370772 J18 0.99016526934985893 T18 0.95329818398421584 Ic18 1.6284193076453146 J20 1.0158120088565632 T20 0.89697794655633412 Ic20 1.5379783559809972 weak 12 H(6,0) Ic 1.3962002056107921
RUN draw-26 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.499035259794 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238964567918 labels none
RUN draw-26 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.499035259794 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238964567918 labels none
RUN draw-26 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.499035259794 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238964567918 labels none
RUN draw-26 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.499035259794 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238964567918 labels none
RUN draw-26 P3 0.5 class Empty bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-26 P3 0.40000000000000002 class Empty bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-26 P3 0.29999999999999999 class Empty bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-26 P3 0.20000000000000001 class Empty bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-26 P3 0.10000000000000001 class Empty bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-26 P3-bisect 0.55000000000000004 class Right bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels H(8,0) -1
RUN draw-26 P3-bisect 0.57499999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.499035259794 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238964567918 labels none
RUN draw-26 P3-bisect 0.5625 class Right bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels H(8,0) -1
RUN draw-26 P3-bisect 0.56874999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.499035259794 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238964567918 labels none
RUN draw-26 P3-bisect 0.56562500000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.499035259794 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238964567918 labels none
RUN draw-26 P3-bisect 0.56406250000000002 class Right bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels H(8,0) -1
RUN draw-26 P3-bisect 0.56484375000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.499035259794 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238964567918 labels none
COLLAPSE draw-26 P3 level 0.564453125 lo 0.56406250000000002 hi 0.56484375000000009 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-26 P3 0.55000000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-26 P3 0.5625 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-26 P3 0.56406250000000002 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-26 ground 0.90000000000000002 class Kept bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels none
RUN draw-26 ground 0.80000000000000004 class Kept bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels none
RUN draw-26 ground 0.69999999999999996 class Kept bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels none
RUN draw-26 ground 0.59999999999999998 class Kept bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels none
RUN draw-26 ground 0.5 class Kept bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels none
RUN draw-26 ground 0.40000000000000002 class Kept bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels none
RUN draw-26 ground 0.29999999999999999 class Kept bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels none
RUN draw-26 ground 0.20000000000000001 class Kept bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels none
RUN draw-26 ground 0.10000000000000001 class Kept bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels none
RUN draw-26 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels none
RUN draw-26 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels none
RUN draw-26 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels none
RUN draw-26 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels none
RUN draw-26 X0 0.5 class Empty bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels H(9,0) +1, H(10,0) -1
RUN draw-26 X0 0.40000000000000002 class Empty bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels H(9,0) +1, H(10,0) -1
RUN draw-26 X0 0.29999999999999999 class Empty bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels H(9,0) +1, H(10,0) -1
RUN draw-26 X0 0.20000000000000001 class Empty bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels H(9,0) +1, H(10,0) -1
RUN draw-26 X0 0.10000000000000001 class Empty bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels H(9,0) +1, H(10,0) -1
RUN draw-26 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels none
RUN draw-26 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels none
RUN draw-26 X0-bisect 0.51249999999999996 class Kept bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels none
RUN draw-26 X0-bisect 0.50624999999999998 class Empty bottom [] E -1140.777889398845 set [] index 0 zero 1 lambda1 0.241123733570 labels H(9,0) +1, H(10,0) -1
RUN draw-26 X0-bisect 0.50937499999999991 class Kept bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels none
RUN draw-26 X0-bisect 0.5078125 class Kept bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels none
RUN draw-26 X0-bisect 0.50703125000000004 class Kept bottom [9, 10, 141, 142] E -1136.782058071650 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239421508225 labels none
COLLAPSE draw-26 X0 level 0.50664062499999996 lo 0.50624999999999998 hi 0.50703125000000004 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-26 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1136.637075154271 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239334247374 labels none
RUN draw-26 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1136.637075154271 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239334247374 labels none
RUN draw-26 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1136.637075154271 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239334247374 labels none
RUN draw-26 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1136.637075154271 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239334247374 labels none
RUN draw-26 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1136.637075154271 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239334247374 labels none
RUN draw-26 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1136.637075154271 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239334247374 labels none
RUN draw-26 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1136.637075154271 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239334247374 labels none
RUN draw-26 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1136.637075154271 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239334247374 labels none
RUN draw-26 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1136.637075154271 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239334247374 labels none
RUN draw-26 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.507145919512 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239230612243 labels none
RUN draw-26 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.507145919512 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239230612243 labels none
RUN draw-26 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.507145919512 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239230612243 labels none
RUN draw-26 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.507145919512 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239230612243 labels none
RUN draw-26 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.507145919512 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239230612243 labels none
RUN draw-26 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.507145919512 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239230612243 labels none
RUN draw-26 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.507145919512 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239230612243 labels none
RUN draw-26 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.507145919512 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239230612243 labels none
RUN draw-26 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.507145919512 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239230612243 labels none
RUN draw-26 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.897269615926 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237659769978 labels none
RUN draw-26 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.897269615926 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237659769978 labels none
RUN draw-26 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.897269615926 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237659769978 labels none
RUN draw-26 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.897269615926 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237659769978 labels none
RUN draw-26 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.897269615926 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237659769978 labels none
RUN draw-26 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1136.721361588521 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239181562433 labels H(9,0) +1, H(10,0) -1
RUN draw-26 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1136.721361588521 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239181562433 labels H(9,0) +1, H(10,0) -1
RUN draw-26 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1136.721361588521 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239181562433 labels H(9,0) +1, H(10,0) -1
RUN draw-26 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1136.721361588521 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239181562433 labels H(9,0) +1, H(10,0) -1
LANDING draw-26 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-26 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 26
DRAW RELAX 27
START draw P3 PASS E -1136.904658008429 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1142.235530417478 set [] index 0 zero 1 labels none
START draw X0 PASS E -1138.156753169809 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1138.111620873714 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1136.976359450363 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1134.325980919194 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-27 J16 0.95707411115978958 T16 0.9640964144402403 Ic16 1.6092278442517556 J18 1.0067869704426251 T18 0.94670490555577513 Ic18 1.635911762984539 J20 0.96712342292896836 T20 0.94997995846745931 Ic20 1.5807169573545194 weak 8 H(4,0) Ic 1.5063140257165524
RUN draw-27 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.904658008429 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237633585636 labels none
RUN draw-27 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.904658008429 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237633585636 labels none
RUN draw-27 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.904658008429 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237633585636 labels none
RUN draw-27 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.904658008429 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237633585636 labels none
RUN draw-27 P3 0.5 class Left bottom [8, 9, 140, 141] E -1138.212784875652 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239404126578 labels H(10,0) -1
RUN draw-27 P3 0.40000000000000002 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-27 P3 0.29999999999999999 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-27 P3 0.20000000000000001 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-27 P3 0.10000000000000001 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-27 P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.904658008429 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237633585636 labels none
RUN draw-27 P3-bisect 0.52500000000000002 class Left bottom [8, 9, 140, 141] E -1138.212784875652 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239404126578 labels H(10,0) -1
RUN draw-27 P3-bisect 0.53750000000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.904658008429 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237633585636 labels none
RUN draw-27 P3-bisect 0.53125 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.904658008429 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237633585636 labels none
RUN draw-27 P3-bisect 0.52812499999999996 class Left bottom [8, 9, 140, 141] E -1138.212784875652 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239404126578 labels H(10,0) -1
RUN draw-27 P3-bisect 0.52968749999999998 class Left bottom [8, 9, 140, 141] E -1138.212784875652 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239404126578 labels H(10,0) -1
RUN draw-27 P3-bisect 0.53046875000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.904658008429 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237633585636 labels none
COLLAPSE draw-27 P3 level 0.53007812499999996 lo 0.52968749999999998 hi 0.53046875000000004 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-27 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-27 P3 0.52500000000000002 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-27 P3 0.52812499999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-27 P3 0.52968749999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-27 ground 0.90000000000000002 class Kept bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels none
RUN draw-27 ground 0.80000000000000004 class Kept bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels none
RUN draw-27 ground 0.69999999999999996 class Kept bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels none
RUN draw-27 ground 0.59999999999999998 class Kept bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels none
RUN draw-27 ground 0.5 class Kept bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels none
RUN draw-27 ground 0.40000000000000002 class Kept bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels none
RUN draw-27 ground 0.29999999999999999 class Kept bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels none
RUN draw-27 ground 0.20000000000000001 class Kept bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels none
RUN draw-27 ground 0.10000000000000001 class Kept bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels none
RUN draw-27 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1138.156753169809 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238827669102 labels none
RUN draw-27 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1138.156753169809 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238827669102 labels none
RUN draw-27 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1138.156753169809 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238827669102 labels none
RUN draw-27 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1138.156753169809 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238827669102 labels none
RUN draw-27 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1138.156753169809 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238827669102 labels none
RUN draw-27 X0 0.40000000000000002 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(9,0) +1, H(10,0) -1
RUN draw-27 X0 0.29999999999999999 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(9,0) +1, H(10,0) -1
RUN draw-27 X0 0.20000000000000001 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(9,0) +1, H(10,0) -1
RUN draw-27 X0 0.10000000000000001 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(9,0) +1, H(10,0) -1
RUN draw-27 X0-bisect 0.45000000000000001 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(9,0) +1, H(10,0) -1
RUN draw-27 X0-bisect 0.47499999999999998 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(9,0) +1, H(10,0) -1
RUN draw-27 X0-bisect 0.48749999999999999 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(9,0) +1, H(10,0) -1
RUN draw-27 X0-bisect 0.49375000000000002 class Kept bottom [9, 10, 141, 142] E -1138.156753169809 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238827669102 labels none
RUN draw-27 X0-bisect 0.49062499999999998 class Kept bottom [9, 10, 141, 142] E -1138.156753169809 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238827669102 labels none
RUN draw-27 X0-bisect 0.48906249999999996 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(9,0) +1, H(10,0) -1
RUN draw-27 X0-bisect 0.48984374999999997 class Empty bottom [] E -1142.235530417478 set [] index 0 zero 1 lambda1 0.240405831663 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-27 X0 level 0.490234375 lo 0.48984374999999997 hi 0.49062499999999998 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-27 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1138.111620873714 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238812988646 labels none
RUN draw-27 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1138.111620873714 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238812988646 labels none
RUN draw-27 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1138.111620873714 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238812988646 labels none
RUN draw-27 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1138.111620873714 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238812988646 labels none
RUN draw-27 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1138.111620873714 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238812988646 labels none
RUN draw-27 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1138.111620873714 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238812988646 labels none
RUN draw-27 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1138.111620873714 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238812988646 labels none
RUN draw-27 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1138.111620873714 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238812988646 labels none
RUN draw-27 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1138.111620873714 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238812988646 labels none
RUN draw-27 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.976359450363 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237029507687 labels none
RUN draw-27 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.976359450363 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237029507687 labels none
RUN draw-27 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.976359450363 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237029507687 labels none
RUN draw-27 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.976359450363 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237029507687 labels none
RUN draw-27 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.976359450363 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237029507687 labels none
RUN draw-27 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.976359450363 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237029507687 labels none
RUN draw-27 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.976359450363 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237029507687 labels none
RUN draw-27 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.976359450363 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237029507687 labels none
RUN draw-27 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.976359450363 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237029507687 labels none
RUN draw-27 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.325980919194 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236603993624 labels none
RUN draw-27 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.325980919194 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236603993624 labels none
RUN draw-27 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.325980919194 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236603993624 labels none
RUN draw-27 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.325980919194 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236603993624 labels none
RUN draw-27 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.325980919194 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236603993624 labels none
RUN draw-27 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1138.224662839923 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238533369581 labels H(9,0) +1, H(10,0) -1
RUN draw-27 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1138.224662839923 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238533369581 labels H(9,0) +1, H(10,0) -1
RUN draw-27 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1138.224662839923 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238533369581 labels H(9,0) +1, H(10,0) -1
RUN draw-27 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1138.224662839923 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238533369581 labels H(9,0) +1, H(10,0) -1
LANDING draw-27 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-27 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 27
DRAW RELAX 28
START draw P3 PASS E -1138.275729852147 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1143.556694872829 set [] index 0 zero 1 labels none
START draw X0 PASS E -1139.482963037491 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1139.525134476466 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1138.191704052201 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1135.666907356978 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-28 J16 0.97424550046768366 T16 0.91100920192322443 Ic16 1.5007864962570301 J18 0.98727631852467812 T18 0.93288394420836163 Ic18 1.568265701430422 J20 1.006082247244348 T20 0.91615408573841506 Ic20 1.5603477262842032 weak 22 H(11,0) Ic 1.4912548057080957
RUN draw-28 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.275729852147 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.233981197932 labels none
RUN draw-28 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.275729852147 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.233981197932 labels none
RUN draw-28 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.275729852147 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.233981197932 labels none
RUN draw-28 P3 0.59999999999999998 class Right bottom [9, 10, 141, 142] E -1139.482963037491 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235599847034 labels H(8,0) -1
RUN draw-28 P3 0.5 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-28 P3 0.40000000000000002 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-28 P3 0.29999999999999999 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-28 P3 0.20000000000000001 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-28 P3 0.10000000000000001 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-28 P3-bisect 0.64999999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.275729852147 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.233981197932 labels none
RUN draw-28 P3-bisect 0.625 class Right bottom [9, 10, 141, 142] E -1139.482963037491 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235599847034 labels H(8,0) -1
RUN draw-28 P3-bisect 0.63749999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.275729852147 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.233981197932 labels none
RUN draw-28 P3-bisect 0.63124999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.275729852147 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.233981197932 labels none
RUN draw-28 P3-bisect 0.62812500000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.275729852147 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.233981197932 labels none
RUN draw-28 P3-bisect 0.62656250000000002 class Right bottom [9, 10, 141, 142] E -1139.482963037491 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235599847034 labels H(8,0) -1
RUN draw-28 P3-bisect 0.62734375000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.275729852147 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.233981197932 labels none
COLLAPSE draw-28 P3 level 0.626953125 lo 0.62656250000000002 hi 0.62734375000000009 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-28 P3 0.59999999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-28 P3 0.625 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-28 P3 0.62656250000000002 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-28 ground 0.90000000000000002 class Kept bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels none
RUN draw-28 ground 0.80000000000000004 class Kept bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels none
RUN draw-28 ground 0.69999999999999996 class Kept bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels none
RUN draw-28 ground 0.59999999999999998 class Kept bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels none
RUN draw-28 ground 0.5 class Kept bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels none
RUN draw-28 ground 0.40000000000000002 class Kept bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels none
RUN draw-28 ground 0.29999999999999999 class Kept bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels none
RUN draw-28 ground 0.20000000000000001 class Kept bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels none
RUN draw-28 ground 0.10000000000000001 class Kept bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels none
RUN draw-28 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1139.482963037490 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235599847034 labels none
RUN draw-28 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1139.482963037491 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235599847034 labels none
RUN draw-28 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1139.482963037491 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235599847034 labels none
RUN draw-28 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1139.482963037491 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235599847034 labels none
RUN draw-28 X0 0.5 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(9,0) +1, H(10,0) -1
RUN draw-28 X0 0.40000000000000002 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(9,0) +1, H(10,0) -1
RUN draw-28 X0 0.29999999999999999 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(9,0) +1, H(10,0) -1
RUN draw-28 X0 0.20000000000000001 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(9,0) +1, H(10,0) -1
RUN draw-28 X0 0.10000000000000001 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(9,0) +1, H(10,0) -1
RUN draw-28 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1139.482963037491 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235599847034 labels none
RUN draw-28 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1139.482963037491 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235599847034 labels none
RUN draw-28 X0-bisect 0.51249999999999996 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(9,0) +1, H(10,0) -1
RUN draw-28 X0-bisect 0.51875000000000004 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(9,0) +1, H(10,0) -1
RUN draw-28 X0-bisect 0.52187500000000009 class Empty bottom [] E -1143.556694872829 set [] index 0 zero 1 lambda1 0.237902363154 labels H(9,0) +1, H(10,0) -1
RUN draw-28 X0-bisect 0.5234375 class Kept bottom [9, 10, 141, 142] E -1139.482963037491 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235599847034 labels none
RUN draw-28 X0-bisect 0.52265625000000004 class Kept bottom [9, 10, 141, 142] E -1139.482963037491 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235599847034 labels none
COLLAPSE draw-28 X0 level 0.52226562500000007 lo 0.52187500000000009 hi 0.52265625000000004 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-28 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1139.525134476466 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.235995347120 labels none
RUN draw-28 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1139.525134476466 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.235995347120 labels none
RUN draw-28 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1139.525134476466 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.235995347120 labels none
RUN draw-28 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1139.525134476466 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.235995347120 labels none
RUN draw-28 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1139.525134476466 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.235995347120 labels none
RUN draw-28 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1139.525134476466 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.235995347120 labels none
RUN draw-28 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1139.525134476466 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.235995347120 labels none
RUN draw-28 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1139.525134476466 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.235995347120 labels none
RUN draw-28 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1139.525134476466 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.235995347120 labels none
RUN draw-28 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.191704052201 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.234026738471 labels none
RUN draw-28 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.191704052201 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.234026738471 labels none
RUN draw-28 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.191704052201 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.234026738471 labels none
RUN draw-28 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.191704052201 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.234026738471 labels none
RUN draw-28 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.191704052201 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.234026738471 labels none
RUN draw-28 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.191704052201 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.234026738471 labels none
RUN draw-28 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.191704052201 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.234026738471 labels none
RUN draw-28 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.191704052201 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.234026738471 labels none
RUN draw-28 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.191704052201 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.234026738471 labels none
RUN draw-28 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.666907356978 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.233232820704 labels none
RUN draw-28 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.666907356978 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.233232820704 labels none
RUN draw-28 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.666907356978 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.233232820704 labels none
RUN draw-28 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.666907356978 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.233232820704 labels none
RUN draw-28 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1139.568443747100 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.235722280457 labels H(9,0) +1, H(10,0) -1
RUN draw-28 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1139.568443747100 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.235722280457 labels H(9,0) +1, H(10,0) -1
RUN draw-28 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1139.568443747100 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.235722280457 labels H(9,0) +1, H(10,0) -1
RUN draw-28 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1139.568443747100 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.235722280457 labels H(9,0) +1, H(10,0) -1
RUN draw-28 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1139.568443747100 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.235722280457 labels H(9,0) +1, H(10,0) -1
LANDING draw-28 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-28 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 28
DRAW RELAX 29
START draw P3 PASS E -1136.187001912874 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1141.665502369110 set [] index 0 zero 1 labels none
START draw X0 PASS E -1137.339535676401 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1137.482190007332 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1136.124918413677 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1133.524709522724 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-29 J16 0.96319159098148799 T16 0.95235592268338753 Ic16 1.5812380731871205 J18 1.0391837317423374 T18 0.95005826452953424 Ic18 1.698739210519626 J20 1.0594919662867364 T20 0.95647444500629064 Ic20 1.7532146365634445 weak 12 H(6,0) Ic 1.4417995319158921
RUN draw-29 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.187001912874 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239110223106 labels none
RUN draw-29 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.187001912874 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239110223106 labels none
RUN draw-29 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.187001912874 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239110223106 labels none
RUN draw-29 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.187001912874 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239110223106 labels none
RUN draw-29 P3 0.5 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.187001912874 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239110223106 labels none
RUN draw-29 P3 0.40000000000000002 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-29 P3 0.29999999999999999 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-29 P3 0.20000000000000001 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-29 P3 0.10000000000000001 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-29 P3-bisect 0.45000000000000001 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-29 P3-bisect 0.47499999999999998 class Right bottom [9, 10, 141, 142] E -1137.339535676402 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels H(8,0) -1
RUN draw-29 P3-bisect 0.48749999999999999 class Right bottom [9, 10, 141, 142] E -1137.339535676402 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels H(8,0) -1
RUN draw-29 P3-bisect 0.49375000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.187001912874 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239110223106 labels none
RUN draw-29 P3-bisect 0.49062499999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.187001912874 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239110223106 labels none
RUN draw-29 P3-bisect 0.48906249999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.187001912874 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239110223106 labels none
RUN draw-29 P3-bisect 0.48828125 class Right bottom [9, 10, 141, 142] E -1137.339535676402 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels H(8,0) -1
COLLAPSE draw-29 P3 level 0.48867187499999998 lo 0.48828125 hi 0.48906249999999996 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-29 P3 0.47499999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-29 P3 0.48749999999999999 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-29 P3 0.48828125 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-29 ground 0.90000000000000002 class Kept bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels none
RUN draw-29 ground 0.80000000000000004 class Kept bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels none
RUN draw-29 ground 0.69999999999999996 class Kept bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels none
RUN draw-29 ground 0.59999999999999998 class Kept bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels none
RUN draw-29 ground 0.5 class Kept bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels none
RUN draw-29 ground 0.40000000000000002 class Kept bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels none
RUN draw-29 ground 0.29999999999999999 class Kept bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels none
RUN draw-29 ground 0.20000000000000001 class Kept bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels none
RUN draw-29 ground 0.10000000000000001 class Kept bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels none
RUN draw-29 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1137.339535676402 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels none
RUN draw-29 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1137.339535676402 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels none
RUN draw-29 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1137.339535676402 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels none
RUN draw-29 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1137.339535676402 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels none
RUN draw-29 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1137.339535676402 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels none
RUN draw-29 X0 0.40000000000000002 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(9,0) +1, H(10,0) -1
RUN draw-29 X0 0.29999999999999999 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(9,0) +1, H(10,0) -1
RUN draw-29 X0 0.20000000000000001 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(9,0) +1, H(10,0) -1
RUN draw-29 X0 0.10000000000000001 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(9,0) +1, H(10,0) -1
RUN draw-29 X0-bisect 0.45000000000000001 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(9,0) +1, H(10,0) -1
RUN draw-29 X0-bisect 0.47499999999999998 class Kept bottom [9, 10, 141, 142] E -1137.339535676402 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels none
RUN draw-29 X0-bisect 0.46250000000000002 class Kept bottom [9, 10, 141, 142] E -1137.339535676401 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels none
RUN draw-29 X0-bisect 0.45625000000000004 class Kept bottom [9, 10, 141, 142] E -1137.339535676402 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels none
RUN draw-29 X0-bisect 0.453125 class Kept bottom [9, 10, 141, 142] E -1137.339535676402 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240377079002 labels none
RUN draw-29 X0-bisect 0.45156249999999998 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(9,0) +1, H(10,0) -1
RUN draw-29 X0-bisect 0.45234374999999999 class Empty bottom [] E -1141.665502369110 set [] index 0 zero 1 lambda1 0.241954279420 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-29 X0 level 0.45273437500000002 lo 0.45234374999999999 hi 0.453125 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-29 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1137.482190007332 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239908262356 labels none
RUN draw-29 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1137.482190007332 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239908262356 labels none
RUN draw-29 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1137.482190007332 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239908262356 labels none
RUN draw-29 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1137.482190007332 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239908262356 labels none
RUN draw-29 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1137.482190007332 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239908262356 labels none
RUN draw-29 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1137.482190007332 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239908262356 labels none
RUN draw-29 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1137.482190007332 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239908262356 labels none
RUN draw-29 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1137.482190007332 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239908262356 labels none
RUN draw-29 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1137.482190007332 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239908262356 labels none
RUN draw-29 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.124918413677 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239567044700 labels none
RUN draw-29 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.124918413677 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239567044700 labels none
RUN draw-29 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.124918413677 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239567044700 labels none
RUN draw-29 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.124918413677 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239567044700 labels none
RUN draw-29 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.124918413677 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239567044700 labels none
RUN draw-29 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.124918413677 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239567044700 labels none
RUN draw-29 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.124918413677 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239567044700 labels none
RUN draw-29 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.124918413677 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239567044700 labels none
RUN draw-29 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.124918413677 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239567044700 labels none
RUN draw-29 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.524709522724 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238527926745 labels none
RUN draw-29 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.524709522724 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238527926745 labels none
RUN draw-29 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.524709522724 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238527926745 labels none
RUN draw-29 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.524709522724 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238527926745 labels none
RUN draw-29 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.524709522724 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238527926745 labels none
RUN draw-29 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1137.662368030948 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240643225944 labels H(9,0) +1, H(10,0) -1
RUN draw-29 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1137.662368030948 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240643225944 labels H(9,0) +1, H(10,0) -1
RUN draw-29 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.662368030948 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240643225944 labels H(9,0) +1, H(10,0) -1
RUN draw-29 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.662368030948 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240643225944 labels H(9,0) +1, H(10,0) -1
LANDING draw-29 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-29 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 29
DRAW RELAX 30
START draw P3 PASS E -1139.383288880493 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1144.932593219682 set [] index 0 zero 1 labels none
START draw X0 PASS E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1140.842098938546 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1139.570748063782 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1136.703409810994 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-30 J16 0.97347026482870702 T16 0.9225442073197766 Ic16 1.5230596216487555 J18 1.0634405991383273 T18 0.94198567348419937 Ic18 1.714035748042156 J20 1.0723607596496068 T20 0.95571246990837599 Ic20 1.7718439915852677 weak 0 H(0,0) Ic 1.4578136063004168
RUN draw-30 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.383288880493 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239899678392 labels none
RUN draw-30 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.383288880493 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239899678392 labels none
RUN draw-30 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.383288880493 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239899678392 labels none
RUN draw-30 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.383288880493 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239899678392 labels none
RUN draw-30 P3 0.5 class Right bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels H(8,0) -1
RUN draw-30 P3 0.40000000000000002 class Empty bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-30 P3 0.29999999999999999 class Empty bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-30 P3 0.20000000000000001 class Empty bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-30 P3 0.10000000000000001 class Empty bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-30 P3-bisect 0.55000000000000004 class Right bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels H(8,0) -1
RUN draw-30 P3-bisect 0.57499999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.383288880493 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239899678392 labels none
RUN draw-30 P3-bisect 0.5625 class Right bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels H(8,0) -1
RUN draw-30 P3-bisect 0.56874999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.383288880493 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239899678392 labels none
RUN draw-30 P3-bisect 0.56562500000000004 class Right bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels H(8,0) -1
RUN draw-30 P3-bisect 0.56718749999999996 class Right bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels H(8,0) -1
RUN draw-30 P3-bisect 0.56796874999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.383288880493 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239899678392 labels none
COLLAPSE draw-30 P3 level 0.56757812499999993 lo 0.56718749999999996 hi 0.56796874999999991 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-30 P3 0.5 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-30 P3 0.55000000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-30 P3 0.5625 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-30 P3 0.56562500000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-30 P3 0.56718749999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-30 ground 0.90000000000000002 class Kept bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels none
RUN draw-30 ground 0.80000000000000004 class Kept bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels none
RUN draw-30 ground 0.69999999999999996 class Kept bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels none
RUN draw-30 ground 0.59999999999999998 class Kept bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels none
RUN draw-30 ground 0.5 class Kept bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels none
RUN draw-30 ground 0.40000000000000002 class Kept bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels none
RUN draw-30 ground 0.29999999999999999 class Kept bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels none
RUN draw-30 ground 0.20000000000000001 class Kept bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels none
RUN draw-30 ground 0.10000000000000001 class Kept bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels none
RUN draw-30 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels none
RUN draw-30 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels none
RUN draw-30 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels none
RUN draw-30 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels none
RUN draw-30 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels none
RUN draw-30 X0 0.40000000000000002 class Empty bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels H(9,0) +1, H(10,0) -1
RUN draw-30 X0 0.29999999999999999 class Empty bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels H(9,0) +1, H(10,0) -1
RUN draw-30 X0 0.20000000000000001 class Empty bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels H(9,0) +1, H(10,0) -1
RUN draw-30 X0 0.10000000000000001 class Empty bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels H(9,0) +1, H(10,0) -1
RUN draw-30 X0-bisect 0.45000000000000001 class Empty bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels H(9,0) +1, H(10,0) -1
RUN draw-30 X0-bisect 0.47499999999999998 class Kept bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels none
RUN draw-30 X0-bisect 0.46250000000000002 class Kept bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels none
RUN draw-30 X0-bisect 0.45625000000000004 class Empty bottom [] E -1144.932593219683 set [] index 0 zero 1 lambda1 0.242165843052 labels H(9,0) +1, H(10,0) -1
RUN draw-30 X0-bisect 0.45937500000000003 class Kept bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels none
RUN draw-30 X0-bisect 0.45781250000000007 class Kept bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels none
RUN draw-30 X0-bisect 0.45703125000000006 class Kept bottom [9, 10, 141, 142] E -1140.547278328248 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239911641182 labels none
COLLAPSE draw-30 X0 level 0.45664062500000002 lo 0.45625000000000004 hi 0.45703125000000006 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-30 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1140.842098938546 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239200716072 labels none
RUN draw-30 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1140.842098938546 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239200716072 labels none
RUN draw-30 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1140.842098938546 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239200716072 labels none
RUN draw-30 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1140.842098938546 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239200716072 labels none
RUN draw-30 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1140.842098938546 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239200716072 labels none
RUN draw-30 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1140.842098938546 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239200716072 labels none
RUN draw-30 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1140.842098938546 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239200716072 labels none
RUN draw-30 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1140.842098938546 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239200716072 labels none
RUN draw-30 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1140.842098938546 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239200716072 labels none
RUN draw-30 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.570748063783 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239711117785 labels none
RUN draw-30 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.570748063782 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239711117785 labels none
RUN draw-30 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.570748063782 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239711117785 labels none
RUN draw-30 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.570748063782 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239711117785 labels none
RUN draw-30 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.570748063782 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239711117785 labels none
RUN draw-30 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.570748063782 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239711117785 labels none
RUN draw-30 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.570748063782 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239711117785 labels none
RUN draw-30 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.570748063782 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239711117785 labels none
RUN draw-30 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.570748063782 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239711117785 labels none
RUN draw-30 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.703409810994 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237872404311 labels none
RUN draw-30 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.703409810994 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237872404311 labels none
RUN draw-30 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.703409810994 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237872404311 labels none
RUN draw-30 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.703409810994 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237872404311 labels none
RUN draw-30 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.703409810994 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237872404311 labels none
RUN draw-30 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1140.897943120413 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240008168752 labels H(9,0) +1, H(10,0) -1
RUN draw-30 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1140.897943120413 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240008168752 labels H(9,0) +1, H(10,0) -1
RUN draw-30 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1140.897943120413 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240008168752 labels H(9,0) +1, H(10,0) -1
RUN draw-30 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1140.897943120413 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240008168752 labels H(9,0) +1, H(10,0) -1
LANDING draw-30 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-30 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 30
DRAW RELAX 31
START draw P3 PASS E -1138.609873376748 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1143.966955590810 set [] index 0 zero 1 labels none
START draw X0 PASS E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1140.086808477403 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1138.625681080411 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1136.055178618114 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-31 J16 0.92907382662002691 T16 0.9440212213253879 Ic16 1.5026282826431077 J18 0.98692680620583884 T18 0.92841926589232671 Ic18 1.5572247357749787 J20 1.0914047877064739 T20 0.90439150347686459 Ic20 1.6672770989026469 weak 16 H(8,0) Ic 1.5026282826431077
RUN draw-31 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.609873376748 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238215333303 labels none
RUN draw-31 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.609873376748 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238215333303 labels none
RUN draw-31 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.609873376748 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238215333303 labels none
RUN draw-31 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.609873376748 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238215333303 labels none
RUN draw-31 P3 0.5 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-31 P3 0.40000000000000002 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-31 P3 0.29999999999999999 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-31 P3 0.20000000000000001 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-31 P3 0.10000000000000001 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-31 P3-bisect 0.55000000000000004 class Right bottom [9, 10, 141, 142] E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240438628852 labels H(8,0) -1
RUN draw-31 P3-bisect 0.57499999999999996 class Right bottom [9, 10, 141, 142] E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240438628852 labels H(8,0) -1
RUN draw-31 P3-bisect 0.58749999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.609873376748 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238215333303 labels none
RUN draw-31 P3-bisect 0.58124999999999993 class Right bottom [9, 10, 141, 142] E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240438628852 labels H(8,0) -1
RUN draw-31 P3-bisect 0.58437499999999987 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.609873376748 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238215333303 labels none
RUN draw-31 P3-bisect 0.58281249999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.609873376748 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238215333303 labels none
RUN draw-31 P3-bisect 0.58203125 class Kept bottom [8, 9, 10, 140, 141, 142] E -1138.609873376748 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238215333303 labels none
COLLAPSE draw-31 P3 level 0.58164062499999991 lo 0.58124999999999993 hi 0.58203125 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-31 P3 0.55000000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-31 P3 0.57499999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-31 P3 0.58124999999999993 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-31 ground 0.90000000000000002 class Kept bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels none
RUN draw-31 ground 0.80000000000000004 class Kept bottom [] E -1143.966955590809 set [] index 0 zero 1 lambda1 0.241476733752 labels none
RUN draw-31 ground 0.69999999999999996 class Kept bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels none
RUN draw-31 ground 0.59999999999999998 class Kept bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels none
RUN draw-31 ground 0.5 class Kept bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels none
RUN draw-31 ground 0.40000000000000002 class Kept bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels none
RUN draw-31 ground 0.29999999999999999 class Kept bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels none
RUN draw-31 ground 0.20000000000000001 class Kept bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels none
RUN draw-31 ground 0.10000000000000001 class Kept bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels none
RUN draw-31 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240438628852 labels none
RUN draw-31 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240438628852 labels none
RUN draw-31 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240438628852 labels none
RUN draw-31 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240438628852 labels none
RUN draw-31 X0 0.5 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(9,0) +1, H(10,0) -1
RUN draw-31 X0 0.40000000000000002 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(9,0) +1, H(10,0) -1
RUN draw-31 X0 0.29999999999999999 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(9,0) +1, H(10,0) -1
RUN draw-31 X0 0.20000000000000001 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(9,0) +1, H(10,0) -1
RUN draw-31 X0 0.10000000000000001 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(9,0) +1, H(10,0) -1
RUN draw-31 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240438628852 labels none
RUN draw-31 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240438628852 labels none
RUN draw-31 X0-bisect 0.51249999999999996 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(9,0) +1, H(10,0) -1
RUN draw-31 X0-bisect 0.51875000000000004 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(9,0) +1, H(10,0) -1
RUN draw-31 X0-bisect 0.52187500000000009 class Kept bottom [9, 10, 141, 142] E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240438628852 labels none
RUN draw-31 X0-bisect 0.52031250000000007 class Kept bottom [9, 10, 141, 142] E -1139.885747156221 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240438628852 labels none
RUN draw-31 X0-bisect 0.51953125 class Empty bottom [] E -1143.966955590810 set [] index 0 zero 1 lambda1 0.241476733752 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-31 X0 level 0.51992187500000009 lo 0.51953125 hi 0.52031250000000007 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-31 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1140.086808477403 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240578227752 labels none
RUN draw-31 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1140.086808477403 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240578227752 labels none
RUN draw-31 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1140.086808477403 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240578227752 labels none
RUN draw-31 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1140.086808477403 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240578227752 labels none
RUN draw-31 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1140.086808477403 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240578227752 labels none
RUN draw-31 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1140.086808477403 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240578227752 labels none
RUN draw-31 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1140.086808477403 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240578227752 labels none
RUN draw-31 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1140.086808477403 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240578227752 labels none
RUN draw-31 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1140.086808477403 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240578227752 labels none
RUN draw-31 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.625681080411 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238827305100 labels none
RUN draw-31 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.625681080411 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238827305100 labels none
RUN draw-31 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.625681080411 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238827305100 labels none
RUN draw-31 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.625681080411 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238827305100 labels none
RUN draw-31 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.625681080411 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238827305100 labels none
RUN draw-31 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.625681080411 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238827305100 labels none
RUN draw-31 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.625681080411 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238827305100 labels none
RUN draw-31 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.625681080411 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238827305100 labels none
RUN draw-31 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1138.625681080411 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238827305100 labels none
RUN draw-31 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.055178618114 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238198819395 labels none
RUN draw-31 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.055178618114 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238198819395 labels none
RUN draw-31 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.055178618114 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238198819395 labels none
RUN draw-31 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1136.055178618114 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238198819395 labels none
RUN draw-31 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1139.956441290577 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240177590136 labels H(9,0) +1, H(10,0) -1
RUN draw-31 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1139.956441290578 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240177590136 labels H(9,0) +1, H(10,0) -1
RUN draw-31 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1139.956441290578 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240177590136 labels H(9,0) +1, H(10,0) -1
RUN draw-31 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1139.956441290578 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240177590136 labels H(9,0) +1, H(10,0) -1
RUN draw-31 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1139.956441290578 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240177590136 labels H(9,0) +1, H(10,0) -1
LANDING draw-31 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-31 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 31
DRAW RELAX 32
START draw P3 PASS E -1133.636628827477 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1139.065504160318 set [] index 0 zero 1 labels none
START draw X0 PASS E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1135.006592275273 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1133.897010862780 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1131.204896821650 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-32 J16 1.0453382958449362 T16 0.90644718632858912 Ic16 1.6009910071447593 J18 1.0010597333287861 T18 0.94389774456094455 Ic18 1.6187125848375148 J20 1.0693326370724132 T20 0.95009756141851476 Ic20 1.7481488578560205 weak 22 H(11,0) Ic 1.3381556655031472
RUN draw-32 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.636628827477 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237403097479 labels none
RUN draw-32 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.636628827477 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237403097479 labels none
RUN draw-32 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.636628827477 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237403097479 labels none
RUN draw-32 P3 0.59999999999999998 class Right bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels H(8,0) -1
RUN draw-32 P3 0.5 class Right bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels H(8,0) -1
RUN draw-32 P3 0.40000000000000002 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-32 P3 0.29999999999999999 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-32 P3 0.20000000000000001 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-32 P3 0.10000000000000001 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-32 P3-bisect 0.64999999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.636628827477 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237403097479 labels none
RUN draw-32 P3-bisect 0.625 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.636628827477 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237403097479 labels none
RUN draw-32 P3-bisect 0.61250000000000004 class Right bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels H(8,0) -1
RUN draw-32 P3-bisect 0.61875000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.636628827477 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237403097479 labels none
RUN draw-32 P3-bisect 0.61562500000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1133.636628827477 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237403097479 labels none
RUN draw-32 P3-bisect 0.61406250000000007 class Right bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels H(8,0) -1
RUN draw-32 P3-bisect 0.61484375000000013 class Right bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels H(8,0) -1
COLLAPSE draw-32 P3 level 0.61523437500000011 lo 0.61484375000000013 hi 0.61562500000000009 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-32 P3 0.59999999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-32 P3 0.5 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-32 P3 0.61250000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-32 P3 0.61406250000000007 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-32 P3 0.61484375000000013 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-32 ground 0.90000000000000002 class Kept bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels none
RUN draw-32 ground 0.80000000000000004 class Kept bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels none
RUN draw-32 ground 0.69999999999999996 class Kept bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels none
RUN draw-32 ground 0.59999999999999998 class Kept bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels none
RUN draw-32 ground 0.5 class Kept bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels none
RUN draw-32 ground 0.40000000000000002 class Kept bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels none
RUN draw-32 ground 0.29999999999999999 class Kept bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels none
RUN draw-32 ground 0.20000000000000001 class Kept bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels none
RUN draw-32 ground 0.10000000000000001 class Kept bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels none
RUN draw-32 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels none
RUN draw-32 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels none
RUN draw-32 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels none
RUN draw-32 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels none
RUN draw-32 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels none
RUN draw-32 X0 0.40000000000000002 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(9,0) +1, H(10,0) -1
RUN draw-32 X0 0.29999999999999999 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(9,0) +1, H(10,0) -1
RUN draw-32 X0 0.20000000000000001 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(9,0) +1, H(10,0) -1
RUN draw-32 X0 0.10000000000000001 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(9,0) +1, H(10,0) -1
RUN draw-32 X0-bisect 0.45000000000000001 class Kept bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels none
RUN draw-32 X0-bisect 0.42500000000000004 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(9,0) +1, H(10,0) -1
RUN draw-32 X0-bisect 0.4375 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(9,0) +1, H(10,0) -1
RUN draw-32 X0-bisect 0.44374999999999998 class Kept bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels none
RUN draw-32 X0-bisect 0.44062499999999999 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(9,0) +1, H(10,0) -1
RUN draw-32 X0-bisect 0.44218749999999996 class Empty bottom [] E -1139.065504160318 set [] index 0 zero 1 lambda1 0.241406665876 labels H(9,0) +1, H(10,0) -1
RUN draw-32 X0-bisect 0.44296874999999997 class Kept bottom [9, 10, 141, 142] E -1135.078510362823 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239724541831 labels none
COLLAPSE draw-32 X0 level 0.44257812499999993 lo 0.44218749999999996 hi 0.44296874999999997 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-32 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1135.006592275273 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240328447370 labels none
RUN draw-32 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1135.006592275272 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240328447370 labels none
RUN draw-32 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1135.006592275272 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240328447370 labels none
RUN draw-32 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1135.006592275272 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240328447370 labels none
RUN draw-32 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1135.006592275272 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240328447370 labels none
RUN draw-32 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1135.006592275272 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240328447370 labels none
RUN draw-32 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1135.006592275272 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240328447370 labels none
RUN draw-32 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1135.006592275272 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240328447370 labels none
RUN draw-32 X0-line10 0.10000000000000001 class Other bottom [9, 10, 117, 118, 129, 130, 141, 142] E -1133.477844694741 set [9, 10, 117, 118, 129, 130, 141, 142] index 0 zero 1 lambda1 0.238402472371 labels H(9,0) -1, H(10,0) +1
RUN draw-32 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.897010862780 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239535675447 labels none
RUN draw-32 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.897010862780 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239535675447 labels none
RUN draw-32 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.897010862780 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239535675447 labels none
RUN draw-32 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.897010862780 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239535675447 labels none
RUN draw-32 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.897010862780 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239535675447 labels none
RUN draw-32 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.897010862780 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239535675447 labels none
RUN draw-32 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.897010862780 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239535675447 labels none
RUN draw-32 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.897010862780 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239535675447 labels none
RUN draw-32 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1133.897010862780 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239535675447 labels none
RUN draw-32 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.204896821650 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238649640275 labels none
RUN draw-32 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.204896821650 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238649640275 labels none
RUN draw-32 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.204896821650 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238649640275 labels none
RUN draw-32 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.204896821650 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238649640275 labels none
RUN draw-32 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1131.204896821650 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238649640275 labels none
RUN draw-32 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1135.015911053163 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240246868961 labels H(9,0) +1, H(10,0) -1
RUN draw-32 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1135.015911053163 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240246868961 labels H(9,0) +1, H(10,0) -1
RUN draw-32 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1135.015911053163 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240246868961 labels H(9,0) +1, H(10,0) -1
RUN draw-32 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1135.015911053163 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240246868961 labels H(9,0) +1, H(10,0) -1
LANDING draw-32 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-32 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 32
DRAW RELAX 33
START draw P3 PASS E -1127.961611591579 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1133.203940338107 set [] index 0 zero 1 labels none
START draw X0 PASS E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1129.030698622896 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1128.006506181297 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1125.427409413715 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-33 J16 0.910212048158206 T16 0.9722184039860795 Ic16 1.5603481916514992 J18 1.0295239433091778 T18 0.96938782042847216 Ic18 1.7524358167688592 J20 1.0834230981640947 T20 0.98783372994686369 Ic20 1.9515848000139191 weak 2 H(1,0) Ic 1.3789121479994293
RUN draw-33 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.961611591578 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237560527078 labels none
RUN draw-33 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.961611591578 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237560527078 labels none
RUN draw-33 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.961611591578 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237560527078 labels none
RUN draw-33 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.961611591578 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237560527078 labels none
RUN draw-33 P3 0.5 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.961611591578 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237560527078 labels none
RUN draw-33 P3 0.40000000000000002 class Right bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels H(8,0) -1
RUN draw-33 P3 0.29999999999999999 class Empty bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-33 P3 0.20000000000000001 class Empty bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-33 P3 0.10000000000000001 class Empty bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-33 P3-bisect 0.45000000000000001 class Right bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels H(8,0) -1
RUN draw-33 P3-bisect 0.47499999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.961611591578 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237560527078 labels none
RUN draw-33 P3-bisect 0.46250000000000002 class Right bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels H(8,0) -1
RUN draw-33 P3-bisect 0.46875 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.961611591578 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237560527078 labels none
RUN draw-33 P3-bisect 0.46562500000000001 class Right bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels H(8,0) -1
RUN draw-33 P3-bisect 0.46718749999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.961611591578 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237560527078 labels none
RUN draw-33 P3-bisect 0.46640625000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1127.961611591578 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237560527078 labels none
COLLAPSE draw-33 P3 level 0.46601562500000004 lo 0.46562500000000001 hi 0.46640625000000002 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-33 P3 0.40000000000000002 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-33 P3 0.45000000000000001 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-33 P3 0.46250000000000002 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-33 P3 0.46562500000000001 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-33 ground 0.90000000000000002 class Kept bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels none
RUN draw-33 ground 0.80000000000000004 class Kept bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels none
RUN draw-33 ground 0.69999999999999996 class Kept bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels none
RUN draw-33 ground 0.59999999999999998 class Kept bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels none
RUN draw-33 ground 0.5 class Kept bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels none
RUN draw-33 ground 0.40000000000000002 class Kept bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels none
RUN draw-33 ground 0.29999999999999999 class Kept bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels none
RUN draw-33 ground 0.20000000000000001 class Kept bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels none
RUN draw-33 ground 0.10000000000000001 class Kept bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels none
RUN draw-33 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels none
RUN draw-33 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels none
RUN draw-33 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels none
RUN draw-33 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels none
RUN draw-33 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels none
RUN draw-33 X0 0.40000000000000002 class Kept bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels none
RUN draw-33 X0 0.29999999999999999 class Empty bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels H(9,0) +1, H(10,0) -1
RUN draw-33 X0 0.20000000000000001 class Empty bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels H(9,0) +1, H(10,0) -1
RUN draw-33 X0 0.10000000000000001 class Empty bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels H(9,0) +1, H(10,0) -1
RUN draw-33 X0-bisect 0.34999999999999998 class Kept bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels none
RUN draw-33 X0-bisect 0.32499999999999996 class Empty bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels H(9,0) +1, H(10,0) -1
RUN draw-33 X0-bisect 0.33749999999999997 class Empty bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels H(9,0) +1, H(10,0) -1
RUN draw-33 X0-bisect 0.34375 class Empty bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels H(9,0) +1, H(10,0) -1
RUN draw-33 X0-bisect 0.34687499999999999 class Kept bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels none
RUN draw-33 X0-bisect 0.34531250000000002 class Empty bottom [] E -1133.203940338107 set [] index 0 zero 1 lambda1 0.239508648306 labels H(9,0) +1, H(10,0) -1
RUN draw-33 X0-bisect 0.34609374999999998 class Kept bottom [9, 10, 141, 142] E -1129.198164959092 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237938834106 labels none
COLLAPSE draw-33 X0 level 0.345703125 lo 0.34531250000000002 hi 0.34609374999999998 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-33 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1129.030698622896 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237548888163 labels none
RUN draw-33 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1129.030698622896 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237548888163 labels none
RUN draw-33 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1129.030698622896 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237548888163 labels none
RUN draw-33 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1129.030698622896 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237548888163 labels none
RUN draw-33 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1129.030698622896 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237548888163 labels none
RUN draw-33 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1129.030698622896 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237548888163 labels none
RUN draw-33 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1129.030698622896 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237548888163 labels none
RUN draw-33 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1129.030698622896 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237548888163 labels none
RUN draw-33 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1129.030698622896 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237548888163 labels none
RUN draw-33 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.006506181297 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238430197566 labels none
RUN draw-33 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.006506181297 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238430197566 labels none
RUN draw-33 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.006506181297 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238430197566 labels none
RUN draw-33 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.006506181297 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238430197566 labels none
RUN draw-33 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.006506181297 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238430197566 labels none
RUN draw-33 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.006506181297 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238430197566 labels none
RUN draw-33 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.006506181297 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238430197566 labels none
RUN draw-33 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.006506181297 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238430197566 labels none
RUN draw-33 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1128.006506181297 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238430197566 labels none
RUN draw-33 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.427409413715 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236179332673 labels none
RUN draw-33 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.427409413715 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236179332673 labels none
RUN draw-33 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.427409413715 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236179332673 labels none
RUN draw-33 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.427409413715 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236179332673 labels none
RUN draw-33 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.427409413715 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236179332673 labels none
RUN draw-33 two-bit 0.40000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1125.427409413715 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236179332673 labels none
RUN draw-33 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1129.273505689910 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237658767991 labels H(9,0) +1, H(10,0) -1
RUN draw-33 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1129.273505689910 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237658767991 labels H(9,0) +1, H(10,0) -1
RUN draw-33 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1129.273505689910 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237658767991 labels H(9,0) +1, H(10,0) -1
LANDING draw-33 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Kept 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-33 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Kept 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 33
DRAW RELAX 34
START draw P3 PASS E -1126.305805065042 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1131.397946051392 set [] index 0 zero 1 labels none
START draw X0 PASS E -1127.544696876308 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1127.326459318160 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1126.186848680550 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1123.736515604849 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-34 J16 0.9572130412325871 T16 0.93205879461712782 Ic16 1.5185959431621985 J18 0.97979568359566593 T18 0.95868709267933383 Ic18 1.6285742557067979 J20 0.93366998784285127 T20 0.93164519274259538 Ic20 1.4803152265163189 weak 10 H(5,0) Ic 1.4349665480544318
RUN draw-34 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.305805065042 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237336947326 labels none
RUN draw-34 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.305805065042 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237336947326 labels none
RUN draw-34 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.305805065042 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237336947326 labels none
RUN draw-34 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.305805065042 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237336947326 labels none
RUN draw-34 P3 0.5 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-34 P3 0.40000000000000002 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-34 P3 0.29999999999999999 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-34 P3 0.20000000000000001 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-34 P3 0.10000000000000001 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-34 P3-bisect 0.55000000000000004 class Left bottom [8, 9, 140, 141] E -1127.436661219221 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239517850275 labels H(10,0) -1
RUN draw-34 P3-bisect 0.57499999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.305805065042 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237336947326 labels none
RUN draw-34 P3-bisect 0.5625 class Left bottom [8, 9, 140, 141] E -1127.436661219221 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239517850275 labels H(10,0) -1
RUN draw-34 P3-bisect 0.56874999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.305805065042 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237336947326 labels none
RUN draw-34 P3-bisect 0.56562500000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.305805065042 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237336947326 labels none
RUN draw-34 P3-bisect 0.56406250000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.305805065042 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237336947326 labels none
RUN draw-34 P3-bisect 0.56328124999999996 class Left bottom [8, 9, 140, 141] E -1127.436661219221 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239517850275 labels H(10,0) -1
COLLAPSE draw-34 P3 level 0.56367187500000004 lo 0.56328124999999996 hi 0.56406250000000002 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-34 P3 0.55000000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-34 P3 0.5625 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-34 P3 0.56328124999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-34 ground 0.90000000000000002 class Kept bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels none
RUN draw-34 ground 0.80000000000000004 class Kept bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels none
RUN draw-34 ground 0.69999999999999996 class Kept bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels none
RUN draw-34 ground 0.59999999999999998 class Kept bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels none
RUN draw-34 ground 0.5 class Kept bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels none
RUN draw-34 ground 0.40000000000000002 class Kept bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels none
RUN draw-34 ground 0.29999999999999999 class Kept bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels none
RUN draw-34 ground 0.20000000000000001 class Kept bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels none
RUN draw-34 ground 0.10000000000000001 class Kept bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels none
RUN draw-34 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1127.544696876308 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239301707040 labels none
RUN draw-34 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1127.544696876308 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239301707040 labels none
RUN draw-34 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1127.544696876308 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239301707040 labels none
RUN draw-34 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1127.544696876308 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239301707040 labels none
RUN draw-34 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1127.544696876308 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239301707040 labels none
RUN draw-34 X0 0.40000000000000002 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(9,0) +1, H(10,0) -1
RUN draw-34 X0 0.29999999999999999 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(9,0) +1, H(10,0) -1
RUN draw-34 X0 0.20000000000000001 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(9,0) +1, H(10,0) -1
RUN draw-34 X0 0.10000000000000001 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(9,0) +1, H(10,0) -1
RUN draw-34 X0-bisect 0.45000000000000001 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(9,0) +1, H(10,0) -1
RUN draw-34 X0-bisect 0.47499999999999998 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(9,0) +1, H(10,0) -1
RUN draw-34 X0-bisect 0.48749999999999999 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(9,0) +1, H(10,0) -1
RUN draw-34 X0-bisect 0.49375000000000002 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(9,0) +1, H(10,0) -1
RUN draw-34 X0-bisect 0.49687500000000001 class Kept bottom [9, 10, 141, 142] E -1127.544696876308 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239301707040 labels none
RUN draw-34 X0-bisect 0.49531250000000004 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(9,0) +1, H(10,0) -1
RUN draw-34 X0-bisect 0.49609375 class Empty bottom [] E -1131.397946051392 set [] index 0 zero 1 lambda1 0.241262012391 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-34 X0 level 0.49648437499999998 lo 0.49609375 hi 0.49687500000000001 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-34 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1127.326459318160 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238944799826 labels none
RUN draw-34 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1127.326459318160 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238944799826 labels none
RUN draw-34 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1127.326459318160 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238944799826 labels none
RUN draw-34 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1127.326459318160 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238944799826 labels none
RUN draw-34 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1127.326459318160 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238944799826 labels none
RUN draw-34 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1127.326459318160 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238944799826 labels none
RUN draw-34 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1127.326459318160 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238944799826 labels none
RUN draw-34 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1127.326459318160 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238944799826 labels none
RUN draw-34 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1127.326459318160 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238944799826 labels none
RUN draw-34 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.186848680550 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238423590914 labels none
RUN draw-34 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.186848680550 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238423590914 labels none
RUN draw-34 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.186848680550 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238423590914 labels none
RUN draw-34 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.186848680550 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238423590914 labels none
RUN draw-34 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.186848680550 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238423590914 labels none
RUN draw-34 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.186848680550 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238423590914 labels none
RUN draw-34 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.186848680550 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238423590914 labels none
RUN draw-34 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.186848680550 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238423590914 labels none
RUN draw-34 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.186848680550 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238423590914 labels none
RUN draw-34 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1123.736515604848 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237483973840 labels none
RUN draw-34 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1123.736515604849 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237483973840 labels none
RUN draw-34 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1123.736515604848 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237483973840 labels none
RUN draw-34 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1123.736515604848 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237483973840 labels none
RUN draw-34 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1123.736515604848 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237483973840 labels none
RUN draw-34 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1127.406188686993 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239857107322 labels H(9,0) +1, H(10,0) -1
RUN draw-34 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1127.406188686993 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239857107322 labels H(9,0) +1, H(10,0) -1
RUN draw-34 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1127.406188686993 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239857107322 labels H(9,0) +1, H(10,0) -1
RUN draw-34 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1127.406188686993 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239857107322 labels H(9,0) +1, H(10,0) -1
LANDING draw-34 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-34 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 34
DRAW RELAX 35
START draw P3 PASS E -1131.499373451846 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1136.726463781546 set [] index 0 zero 1 labels none
START draw X0 PASS E -1132.759775037471 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1132.688376014001 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1131.179162886799 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1129.013495985986 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-35 J16 0.97447462481110569 T16 0.91756427275969432 Ic16 1.5141983375073147 J18 0.94366453944027762 T18 0.93738515632203245 Ic18 1.5095860041517255 J20 0.98173289222311477 T20 0.90171932953191636 Ic20 1.494837876087854 weak 20 H(10,0) Ic 1.494837876087854
RUN draw-35 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.499373451846 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237661454632 labels none
RUN draw-35 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.499373451846 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237661454632 labels none
RUN draw-35 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.499373451846 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237661454632 labels none
RUN draw-35 P3 0.59999999999999998 class Left bottom [8, 9, 140, 141] E -1132.764126321836 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239012101114 labels H(10,0) -1
RUN draw-35 P3 0.5 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-35 P3 0.40000000000000002 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-35 P3 0.29999999999999999 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-35 P3 0.20000000000000001 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-35 P3 0.10000000000000001 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-35 P3-bisect 0.64999999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.499373451846 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237661454632 labels none
RUN draw-35 P3-bisect 0.625 class Left bottom [8, 9, 140, 141] E -1132.764126321836 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239012101114 labels H(10,0) -1
RUN draw-35 P3-bisect 0.63749999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.499373451846 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237661454632 labels none
RUN draw-35 P3-bisect 0.63124999999999998 class Left bottom [8, 9, 140, 141] E -1132.764126321836 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239012101114 labels H(10,0) -1
RUN draw-35 P3-bisect 0.63437499999999991 class Left bottom [8, 9, 140, 141] E -1132.764126321836 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239012101114 labels H(10,0) -1
RUN draw-35 P3-bisect 0.63593749999999993 class Left bottom [8, 9, 140, 141] E -1132.764126321836 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239012101114 labels H(10,0) -1
RUN draw-35 P3-bisect 0.63671875 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.499373451846 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237661454632 labels none
COLLAPSE draw-35 P3 level 0.63632812499999991 lo 0.63593749999999993 hi 0.63671875 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-35 P3 0.59999999999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-35 P3 0.625 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-35 P3 0.63124999999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-35 P3 0.63437499999999991 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-35 P3 0.63593749999999993 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-35 ground 0.90000000000000002 class Kept bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels none
RUN draw-35 ground 0.80000000000000004 class Kept bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels none
RUN draw-35 ground 0.69999999999999996 class Kept bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels none
RUN draw-35 ground 0.59999999999999998 class Kept bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels none
RUN draw-35 ground 0.5 class Kept bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels none
RUN draw-35 ground 0.40000000000000002 class Kept bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels none
RUN draw-35 ground 0.29999999999999999 class Kept bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels none
RUN draw-35 ground 0.20000000000000001 class Kept bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels none
RUN draw-35 ground 0.10000000000000001 class Kept bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels none
RUN draw-35 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1132.759775037471 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238759741324 labels none
RUN draw-35 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1132.759775037471 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238759741324 labels none
RUN draw-35 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1132.759775037471 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238759741324 labels none
RUN draw-35 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1132.759775037471 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238759741324 labels none
RUN draw-35 X0 0.5 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(9,0) +1, H(10,0) -1
RUN draw-35 X0 0.40000000000000002 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(9,0) +1, H(10,0) -1
RUN draw-35 X0 0.29999999999999999 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(9,0) +1, H(10,0) -1
RUN draw-35 X0 0.20000000000000001 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(9,0) +1, H(10,0) -1
RUN draw-35 X0 0.10000000000000001 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(9,0) +1, H(10,0) -1
RUN draw-35 X0-bisect 0.55000000000000004 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(9,0) +1, H(10,0) -1
RUN draw-35 X0-bisect 0.57499999999999996 class Kept bottom [9, 10, 141, 142] E -1132.759775037471 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238759741324 labels none
RUN draw-35 X0-bisect 0.5625 class Kept bottom [9, 10, 141, 142] E -1132.759775037471 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238759741324 labels none
RUN draw-35 X0-bisect 0.55625000000000002 class Kept bottom [9, 10, 141, 142] E -1132.759775037471 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238759741324 labels none
RUN draw-35 X0-bisect 0.55312500000000009 class Empty bottom [] E -1136.726463781546 set [] index 0 zero 1 lambda1 0.240621818125 labels H(9,0) +1, H(10,0) -1
RUN draw-35 X0-bisect 0.5546875 class Kept bottom [9, 10, 141, 142] E -1132.759775037471 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238759741324 labels none
RUN draw-35 X0-bisect 0.55390625000000004 class Kept bottom [9, 10, 141, 142] E -1132.759775037471 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238759741324 labels none
COLLAPSE draw-35 X0 level 0.55351562500000007 lo 0.55312500000000009 hi 0.55390625000000004 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-35 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1132.688376014001 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239804882955 labels none
RUN draw-35 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1132.688376014001 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239804882955 labels none
RUN draw-35 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1132.688376014001 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239804882955 labels none
RUN draw-35 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1132.688376014001 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239804882955 labels none
RUN draw-35 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1132.688376014001 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239804882955 labels none
RUN draw-35 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1132.688376014001 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239804882955 labels none
RUN draw-35 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1132.688376014001 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239804882955 labels none
RUN draw-35 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1132.688376014001 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239804882955 labels none
RUN draw-35 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1132.688376014001 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239804882955 labels none
RUN draw-35 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.179162886799 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238407090727 labels none
RUN draw-35 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.179162886799 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238407090727 labels none
RUN draw-35 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.179162886799 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238407090727 labels none
RUN draw-35 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.179162886799 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238407090727 labels none
RUN draw-35 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.179162886799 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238407090727 labels none
RUN draw-35 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.179162886799 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238407090727 labels none
RUN draw-35 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.179162886799 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238407090727 labels none
RUN draw-35 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.179162886799 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238407090727 labels none
RUN draw-35 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1131.179162886799 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238407090727 labels none
RUN draw-35 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.013495985986 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237620952271 labels none
RUN draw-35 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.013495985986 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237620952271 labels none
RUN draw-35 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.013495985986 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237620952271 labels none
RUN draw-35 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.013495985986 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237620952271 labels none
RUN draw-35 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1132.818436806455 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239573833128 labels H(9,0) +1, H(10,0) -1
RUN draw-35 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1132.818436806455 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239573833128 labels H(9,0) +1, H(10,0) -1
RUN draw-35 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1132.818436806455 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239573833128 labels H(9,0) +1, H(10,0) -1
RUN draw-35 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1132.818436806455 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239573833128 labels H(9,0) +1, H(10,0) -1
RUN draw-35 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1132.818436806455 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239573833128 labels H(9,0) +1, H(10,0) -1
LANDING draw-35 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-35 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 35
DRAW RELAX 36
START draw P3 PASS E -1140.612929571085 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1145.869896198839 set [] index 0 zero 1 labels none
START draw X0 PASS E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1141.683654217794 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1140.682674235378 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1137.987094552277 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-36 J16 0.92531269160222518 T16 0.87101522861636227 Ic16 1.3616104719883817 J18 0.89905788947476228 T18 0.98107839561130272 Ic18 1.5806835523056937 J20 1.0033062110472053 T20 0.8995091617686608 Ic20 1.5236203526881744 weak 16 H(8,0) Ic 1.3616104719883817
RUN draw-36 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.612929571085 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.228424229249 labels none
RUN draw-36 P3 0.80000000000000004 class Right bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels H(8,0) -1
RUN draw-36 P3 0.69999999999999996 class Right bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels H(8,0) -1
RUN draw-36 P3 0.59999999999999998 class Right bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels H(8,0) -1
RUN draw-36 P3 0.5 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-36 P3 0.40000000000000002 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-36 P3 0.29999999999999999 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-36 P3 0.20000000000000001 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-36 P3 0.10000000000000001 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-36 P3-bisect 0.85000000000000009 class Right bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels H(8,0) -1
RUN draw-36 P3-bisect 0.875 class Right bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels H(8,0) -1
RUN draw-36 P3-bisect 0.88749999999999996 class Right bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels H(8,0) -1
RUN draw-36 P3-bisect 0.89375000000000004 class Right bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels H(8,0) -1
RUN draw-36 P3-bisect 0.89687500000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.612929571085 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.228424229249 labels none
RUN draw-36 P3-bisect 0.89531250000000007 class Right bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels H(8,0) -1
RUN draw-36 P3-bisect 0.89609375000000013 class Kept bottom [8, 9, 10, 140, 141, 142] E -1140.612929571085 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.228424229249 labels none
COLLAPSE draw-36 P3 level 0.89570312500000004 lo 0.89531250000000007 hi 0.89609375000000013 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-36 P3 0.80000000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-36 P3 0.69999999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-36 P3 0.59999999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-36 P3 0.85000000000000009 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-36 P3 0.875 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-36 P3 0.88749999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-36 P3 0.89375000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-36 P3 0.89531250000000007 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-36 ground 0.90000000000000002 class Kept bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels none
RUN draw-36 ground 0.80000000000000004 class Kept bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels none
RUN draw-36 ground 0.69999999999999996 class Kept bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels none
RUN draw-36 ground 0.59999999999999998 class Kept bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels none
RUN draw-36 ground 0.5 class Kept bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels none
RUN draw-36 ground 0.40000000000000002 class Kept bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels none
RUN draw-36 ground 0.29999999999999999 class Kept bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels none
RUN draw-36 ground 0.20000000000000001 class Kept bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels none
RUN draw-36 ground 0.10000000000000001 class Kept bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels none
RUN draw-36 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels none
RUN draw-36 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels none
RUN draw-36 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels none
RUN draw-36 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels none
RUN draw-36 X0 0.5 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(9,0) +1, H(10,0) -1
RUN draw-36 X0 0.40000000000000002 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(9,0) +1, H(10,0) -1
RUN draw-36 X0 0.29999999999999999 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(9,0) +1, H(10,0) -1
RUN draw-36 X0 0.20000000000000001 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(9,0) +1, H(10,0) -1
RUN draw-36 X0 0.10000000000000001 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(9,0) +1, H(10,0) -1
RUN draw-36 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels none
RUN draw-36 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1142.016555466526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239854341977 labels none
RUN draw-36 X0-bisect 0.51249999999999996 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(9,0) +1, H(10,0) -1
RUN draw-36 X0-bisect 0.51875000000000004 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(9,0) +1, H(10,0) -1
RUN draw-36 X0-bisect 0.52187500000000009 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(9,0) +1, H(10,0) -1
RUN draw-36 X0-bisect 0.5234375 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(9,0) +1, H(10,0) -1
RUN draw-36 X0-bisect 0.52421874999999996 class Empty bottom [] E -1145.869896198839 set [] index 0 zero 1 lambda1 0.241122301111 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-36 X0 level 0.52460937500000004 lo 0.52421874999999996 hi 0.52500000000000002 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-36 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1141.683654217794 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239210851611 labels none
RUN draw-36 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1141.683654217794 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239210851611 labels none
RUN draw-36 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1141.683654217794 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239210851611 labels none
RUN draw-36 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1141.683654217794 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239210851611 labels none
RUN draw-36 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1141.683654217794 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239210851611 labels none
RUN draw-36 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1141.683654217794 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239210851611 labels none
RUN draw-36 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1141.683654217794 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239210851611 labels none
RUN draw-36 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1141.683654217794 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239210851611 labels none
RUN draw-36 X0-line10 0.10000000000000001 class Other bottom [9, 10, 117, 118, 129, 130, 141, 142] E -1140.166049887074 set [9, 10, 117, 118, 129, 130, 141, 142] index 0 zero 1 lambda1 0.239508929798 labels H(9,0) -1, H(10,0) +1
RUN draw-36 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.682674235378 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237867937893 labels none
RUN draw-36 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.682674235378 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237867937893 labels none
RUN draw-36 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.682674235378 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237867937893 labels none
RUN draw-36 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.682674235378 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237867937893 labels none
RUN draw-36 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.682674235378 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237867937893 labels none
RUN draw-36 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.682674235378 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237867937893 labels none
RUN draw-36 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.682674235378 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237867937893 labels none
RUN draw-36 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.682674235378 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237867937893 labels none
RUN draw-36 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1140.682674235378 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237867937893 labels none
RUN draw-36 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.987094552277 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237566437591 labels none
RUN draw-36 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.987094552277 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237566437591 labels none
RUN draw-36 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.987094552277 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237566437591 labels none
RUN draw-36 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.987094552277 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237566437591 labels none
RUN draw-36 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1141.695002300065 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238719440912 labels H(9,0) +1, H(10,0) -1
RUN draw-36 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1141.695002300065 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238719440912 labels H(9,0) +1, H(10,0) -1
RUN draw-36 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1141.695002300065 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238719440912 labels H(9,0) +1, H(10,0) -1
RUN draw-36 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1141.695002300065 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238719440912 labels H(9,0) +1, H(10,0) -1
RUN draw-36 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1141.695002300065 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238719440912 labels H(9,0) +1, H(10,0) -1
LANDING draw-36 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-36 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 36
DRAW RELAX 37
START draw P3 PASS E -1126.919513824131 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1132.164479361045 set [] index 0 zero 1 labels none
START draw X0 PASS E -1128.221110063379 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1128.248123642587 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1126.585736102912 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1124.347327766477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-37 J16 1.0178566210472508 T16 0.91066481568567603 Ic16 1.5672715683125178 J18 1.0124050436284331 T18 0.93693392106943962 Ic18 1.6183855595727745 J20 0.99423771143570183 T20 0.94424682192890186 Ic20 1.6086412638247751 weak 0 H(0,0) Ic 1.4644569582548745
RUN draw-37 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.919513824131 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238264834640 labels none
RUN draw-37 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.919513824131 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238264834640 labels none
RUN draw-37 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.919513824131 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238264834640 labels none
RUN draw-37 P3 0.59999999999999998 class Right bottom [9, 10, 141, 142] E -1128.221110063379 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239141896858 labels H(8,0) -1
RUN draw-37 P3 0.5 class Right bottom [9, 10, 141, 142] E -1128.221110063379 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239141896858 labels H(8,0) -1
RUN draw-37 P3 0.40000000000000002 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-37 P3 0.29999999999999999 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-37 P3 0.20000000000000001 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-37 P3 0.10000000000000001 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-37 P3-bisect 0.64999999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.919513824131 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238264834640 labels none
RUN draw-37 P3-bisect 0.625 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.919513824131 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238264834640 labels none
RUN draw-37 P3-bisect 0.61250000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.919513824131 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238264834640 labels none
RUN draw-37 P3-bisect 0.60624999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.919513824131 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238264834640 labels none
RUN draw-37 P3-bisect 0.60312499999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.919513824131 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238264834640 labels none
RUN draw-37 P3-bisect 0.6015625 class Right bottom [9, 10, 141, 142] E -1128.221110063379 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239141896858 labels H(8,0) -1
RUN draw-37 P3-bisect 0.60234374999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1126.919513824131 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238264834640 labels none
COLLAPSE draw-37 P3 level 0.60195312499999998 lo 0.6015625 hi 0.60234374999999996 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-37 P3 0.59999999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-37 P3 0.5 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-37 P3 0.6015625 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-37 ground 0.90000000000000002 class Kept bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels none
RUN draw-37 ground 0.80000000000000004 class Kept bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels none
RUN draw-37 ground 0.69999999999999996 class Kept bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels none
RUN draw-37 ground 0.59999999999999998 class Kept bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels none
RUN draw-37 ground 0.5 class Kept bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels none
RUN draw-37 ground 0.40000000000000002 class Kept bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels none
RUN draw-37 ground 0.29999999999999999 class Kept bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels none
RUN draw-37 ground 0.20000000000000001 class Kept bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels none
RUN draw-37 ground 0.10000000000000001 class Kept bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels none
RUN draw-37 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1128.221110063379 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239141896858 labels none
RUN draw-37 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1128.221110063379 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239141896858 labels none
RUN draw-37 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1128.221110063379 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239141896858 labels none
RUN draw-37 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1128.221110063379 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239141896858 labels none
RUN draw-37 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1128.221110063379 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239141896858 labels none
RUN draw-37 X0 0.40000000000000002 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(9,0) +1, H(10,0) -1
RUN draw-37 X0 0.29999999999999999 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(9,0) +1, H(10,0) -1
RUN draw-37 X0 0.20000000000000001 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(9,0) +1, H(10,0) -1
RUN draw-37 X0 0.10000000000000001 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(9,0) +1, H(10,0) -1
RUN draw-37 X0-bisect 0.45000000000000001 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(9,0) +1, H(10,0) -1
RUN draw-37 X0-bisect 0.47499999999999998 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(9,0) +1, H(10,0) -1
RUN draw-37 X0-bisect 0.48749999999999999 class Kept bottom [9, 10, 141, 142] E -1128.221110063379 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239141896858 labels none
RUN draw-37 X0-bisect 0.48124999999999996 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(9,0) +1, H(10,0) -1
RUN draw-37 X0-bisect 0.484375 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(9,0) +1, H(10,0) -1
RUN draw-37 X0-bisect 0.48593750000000002 class Empty bottom [] E -1132.164479361045 set [] index 0 zero 1 lambda1 0.240274180162 labels H(9,0) +1, H(10,0) -1
RUN draw-37 X0-bisect 0.48671874999999998 class Kept bottom [9, 10, 141, 142] E -1128.221110063379 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239141896858 labels none
COLLAPSE draw-37 X0 level 0.486328125 lo 0.48593750000000002 hi 0.48671874999999998 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-37 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1128.248123642587 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238139393936 labels none
RUN draw-37 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1128.248123642587 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238139393936 labels none
RUN draw-37 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1128.248123642587 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238139393936 labels none
RUN draw-37 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1128.248123642587 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238139393936 labels none
RUN draw-37 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1128.248123642587 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238139393936 labels none
RUN draw-37 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1128.248123642587 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238139393936 labels none
RUN draw-37 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1128.248123642587 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238139393936 labels none
RUN draw-37 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1128.248123642587 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238139393936 labels none
RUN draw-37 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1128.248123642587 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238139393936 labels none
RUN draw-37 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.585736102912 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238330857998 labels none
RUN draw-37 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.585736102912 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238330857998 labels none
RUN draw-37 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.585736102912 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238330857998 labels none
RUN draw-37 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.585736102912 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238330857998 labels none
RUN draw-37 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.585736102912 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238330857998 labels none
RUN draw-37 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.585736102912 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238330857998 labels none
RUN draw-37 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.585736102912 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238330857998 labels none
RUN draw-37 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1126.585736102912 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238330857998 labels none
RUN draw-37 P3-line2 0.10000000000000001 class Kept bottom [9, 20, 21, 22, 32, 33, 34, 141] E -1126.585736102912 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238330857998 labels none
RUN draw-37 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1124.347327766477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237432685529 labels none
RUN draw-37 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1124.347327766477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237432685529 labels none
RUN draw-37 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1124.347327766477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237432685529 labels none
RUN draw-37 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1124.347327766477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237432685529 labels none
RUN draw-37 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1124.347327766477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237432685529 labels none
RUN draw-37 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1128.119978925846 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238575132164 labels H(9,0) +1, H(10,0) -1
RUN draw-37 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1128.119978925846 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238575132164 labels H(9,0) +1, H(10,0) -1
RUN draw-37 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1128.119978925846 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238575132164 labels H(9,0) +1, H(10,0) -1
RUN draw-37 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1128.119978925846 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238575132164 labels H(9,0) +1, H(10,0) -1
LANDING draw-37 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-37 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 37
DRAW RELAX 38
START draw P3 PASS E -1129.167591721817 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1134.295008750707 set [] index 0 zero 1 labels none
START draw X0 PASS E -1130.356554347345 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1130.314815354223 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1129.038030468876 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1126.591777116466 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-38 J16 0.95488108771334612 T16 0.9045361569539665 Ic16 1.4589783662983113 J18 0.99213572208394141 T18 0.88778261603756492 Ic18 1.4863583072714874 J20 0.98538926160723583 T20 0.90985797105930155 Ic20 1.5157075954389951 weak 6 H(3,0) Ic 1.4175552855728275
RUN draw-38 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.167591721817 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237578136351 labels none
RUN draw-38 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.167591721817 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237578136351 labels none
RUN draw-38 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.167591721817 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237578136351 labels none
RUN draw-38 P3 0.59999999999999998 class Right bottom [9, 10, 141, 142] E -1130.356554347345 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240066633762 labels H(8,0) -1
RUN draw-38 P3 0.5 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-38 P3 0.40000000000000002 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-38 P3 0.29999999999999999 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-38 P3 0.20000000000000001 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-38 P3 0.10000000000000001 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-38 P3-bisect 0.64999999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.167591721817 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237578136351 labels none
RUN draw-38 P3-bisect 0.625 class Right bottom [9, 10, 141, 142] E -1130.356554347345 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240066633762 labels H(8,0) -1
RUN draw-38 P3-bisect 0.63749999999999996 class Right bottom [9, 10, 141, 142] E -1130.356554347345 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240066633762 labels H(8,0) -1
RUN draw-38 P3-bisect 0.64374999999999993 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.167591721817 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237578136351 labels none
RUN draw-38 P3-bisect 0.640625 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.167591721817 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237578136351 labels none
RUN draw-38 P3-bisect 0.63906249999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1129.167591721817 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237578136351 labels none
RUN draw-38 P3-bisect 0.63828124999999991 class Right bottom [9, 10, 141, 142] E -1130.356554347345 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240066633762 labels H(8,0) -1
COLLAPSE draw-38 P3 level 0.638671875 lo 0.63828124999999991 hi 0.63906249999999998 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-38 P3 0.59999999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-38 P3 0.625 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-38 P3 0.63749999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-38 P3 0.63828124999999991 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-38 ground 0.90000000000000002 class Kept bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels none
RUN draw-38 ground 0.80000000000000004 class Kept bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels none
RUN draw-38 ground 0.69999999999999996 class Kept bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels none
RUN draw-38 ground 0.59999999999999998 class Kept bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels none
RUN draw-38 ground 0.5 class Kept bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels none
RUN draw-38 ground 0.40000000000000002 class Kept bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels none
RUN draw-38 ground 0.29999999999999999 class Kept bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels none
RUN draw-38 ground 0.20000000000000001 class Kept bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels none
RUN draw-38 ground 0.10000000000000001 class Kept bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels none
RUN draw-38 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1130.356554347345 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240066633762 labels none
RUN draw-38 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1130.356554347345 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240066633762 labels none
RUN draw-38 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1130.356554347345 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240066633762 labels none
RUN draw-38 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1130.356554347345 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240066633762 labels none
RUN draw-38 X0 0.5 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(9,0) +1, H(10,0) -1
RUN draw-38 X0 0.40000000000000002 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(9,0) +1, H(10,0) -1
RUN draw-38 X0 0.29999999999999999 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(9,0) +1, H(10,0) -1
RUN draw-38 X0 0.20000000000000001 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(9,0) +1, H(10,0) -1
RUN draw-38 X0 0.10000000000000001 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(9,0) +1, H(10,0) -1
RUN draw-38 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1130.356554347345 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240066633762 labels none
RUN draw-38 X0-bisect 0.52500000000000002 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(9,0) +1, H(10,0) -1
RUN draw-38 X0-bisect 0.53750000000000009 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(9,0) +1, H(10,0) -1
RUN draw-38 X0-bisect 0.54375000000000007 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(9,0) +1, H(10,0) -1
RUN draw-38 X0-bisect 0.546875 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(9,0) +1, H(10,0) -1
RUN draw-38 X0-bisect 0.54843750000000002 class Empty bottom [] E -1134.295008750707 set [] index 0 zero 1 lambda1 0.241516929044 labels H(9,0) +1, H(10,0) -1
RUN draw-38 X0-bisect 0.54921875000000009 class Kept bottom [9, 10, 141, 142] E -1130.356554347345 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240066633762 labels none
COLLAPSE draw-38 X0 level 0.548828125 lo 0.54843750000000002 hi 0.54921875000000009 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-38 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1130.314815354223 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239249684951 labels none
RUN draw-38 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1130.314815354223 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239249684951 labels none
RUN draw-38 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1130.314815354223 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239249684951 labels none
RUN draw-38 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1130.314815354223 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239249684951 labels none
RUN draw-38 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1130.314815354223 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239249684951 labels none
RUN draw-38 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1130.314815354223 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239249684951 labels none
RUN draw-38 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1130.314815354223 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239249684951 labels none
RUN draw-38 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1130.314815354223 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239249684951 labels none
RUN draw-38 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1130.314815354223 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239249684951 labels none
RUN draw-38 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.038030468876 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237877258959 labels none
RUN draw-38 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.038030468876 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237877258959 labels none
RUN draw-38 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.038030468876 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237877258959 labels none
RUN draw-38 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.038030468876 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237877258959 labels none
RUN draw-38 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.038030468876 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237877258959 labels none
RUN draw-38 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.038030468876 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237877258959 labels none
RUN draw-38 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.038030468876 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237877258959 labels none
RUN draw-38 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1129.038030468876 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237877258959 labels none
RUN draw-38 P3-line2 0.10000000000000001 class Kept bottom [9, 20, 21, 22, 32, 33, 34, 141] E -1129.038030468876 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237877258959 labels none
RUN draw-38 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.591777116466 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237908673770 labels none
RUN draw-38 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.591777116466 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237908673770 labels none
RUN draw-38 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.591777116466 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237908673770 labels none
RUN draw-38 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1126.591777116466 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237908673770 labels none
RUN draw-38 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1130.361150173805 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239214617144 labels H(9,0) +1, H(10,0) -1
RUN draw-38 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1130.361150173805 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239214617144 labels H(9,0) +1, H(10,0) -1
RUN draw-38 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1130.361150173805 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239214617144 labels H(9,0) +1, H(10,0) -1
RUN draw-38 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1130.361150173805 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239214617144 labels H(9,0) +1, H(10,0) -1
RUN draw-38 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1130.361150173805 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239214617144 labels H(9,0) +1, H(10,0) -1
LANDING draw-38 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-38 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 38
DRAW RELAX 39
START draw P3 PASS E -1132.591393382181 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1137.697635129342 set [] index 0 zero 1 labels none
START draw X0 PASS E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1133.532233406558 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1132.295048464641 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1129.785017926356 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-39 J16 0.96932650285679434 T16 0.91517659740982393 Ic16 1.5013832723299587 J18 0.97714006371023865 T18 0.98999999999999999 Ic18 1.776618297654337 J20 0.95591778810068118 T20 0.92798498802443474 Ic20 1.507333415645925 weak 14 H(7,0) Ic 1.4977121475278528
RUN draw-39 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.591393382181 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239377526031 labels none
RUN draw-39 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.591393382181 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239377526031 labels none
RUN draw-39 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.591393382181 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239377526031 labels none
RUN draw-39 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.591393382181 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239377526031 labels none
RUN draw-39 P3 0.5 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-39 P3 0.40000000000000002 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-39 P3 0.29999999999999999 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-39 P3 0.20000000000000001 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-39 P3 0.10000000000000001 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-39 P3-bisect 0.55000000000000004 class Right bottom [9, 10, 141, 142] E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239388096675 labels H(8,0) -1
RUN draw-39 P3-bisect 0.57499999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.591393382181 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239377526031 labels none
RUN draw-39 P3-bisect 0.5625 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.591393382181 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239377526031 labels none
RUN draw-39 P3-bisect 0.55625000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.591393382181 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239377526031 labels none
RUN draw-39 P3-bisect 0.55312500000000009 class Right bottom [9, 10, 141, 142] E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239388096675 labels H(8,0) -1
RUN draw-39 P3-bisect 0.5546875 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.591393382181 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239377526031 labels none
RUN draw-39 P3-bisect 0.55390625000000004 class Right bottom [9, 10, 141, 142] E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239388096675 labels H(8,0) -1
COLLAPSE draw-39 P3 level 0.55429687500000002 lo 0.55390625000000004 hi 0.5546875 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-39 P3 0.55000000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-39 P3 0.55312500000000009 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-39 P3 0.55390625000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-39 ground 0.90000000000000002 class Kept bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels none
RUN draw-39 ground 0.80000000000000004 class Kept bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels none
RUN draw-39 ground 0.69999999999999996 class Kept bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels none
RUN draw-39 ground 0.59999999999999998 class Kept bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels none
RUN draw-39 ground 0.5 class Kept bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels none
RUN draw-39 ground 0.40000000000000002 class Kept bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels none
RUN draw-39 ground 0.29999999999999999 class Kept bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels none
RUN draw-39 ground 0.20000000000000001 class Kept bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels none
RUN draw-39 ground 0.10000000000000001 class Kept bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels none
RUN draw-39 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239388096675 labels none
RUN draw-39 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239388096675 labels none
RUN draw-39 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239388096675 labels none
RUN draw-39 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239388096675 labels none
RUN draw-39 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239388096675 labels none
RUN draw-39 X0 0.40000000000000002 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(9,0) +1, H(10,0) -1
RUN draw-39 X0 0.29999999999999999 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(9,0) +1, H(10,0) -1
RUN draw-39 X0 0.20000000000000001 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(9,0) +1, H(10,0) -1
RUN draw-39 X0 0.10000000000000001 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(9,0) +1, H(10,0) -1
RUN draw-39 X0-bisect 0.45000000000000001 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(9,0) +1, H(10,0) -1
RUN draw-39 X0-bisect 0.47499999999999998 class Kept bottom [9, 10, 141, 142] E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239388096675 labels none
RUN draw-39 X0-bisect 0.46250000000000002 class Kept bottom [9, 10, 141, 142] E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239388096675 labels none
RUN draw-39 X0-bisect 0.45625000000000004 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(9,0) +1, H(10,0) -1
RUN draw-39 X0-bisect 0.45937500000000003 class Kept bottom [9, 10, 141, 142] E -1133.721655211385 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239388096675 labels none
RUN draw-39 X0-bisect 0.45781250000000007 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(9,0) +1, H(10,0) -1
RUN draw-39 X0-bisect 0.45859375000000002 class Empty bottom [] E -1137.697635129342 set [] index 0 zero 1 lambda1 0.241563427591 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-39 X0 level 0.458984375 lo 0.45859375000000002 hi 0.45937500000000003 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-39 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1133.532233406558 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240261598152 labels none
RUN draw-39 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1133.532233406558 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240261598152 labels none
RUN draw-39 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1133.532233406558 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240261598152 labels none
RUN draw-39 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1133.532233406558 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240261598152 labels none
RUN draw-39 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1133.532233406558 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240261598152 labels none
RUN draw-39 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1133.532233406558 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240261598152 labels none
RUN draw-39 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1133.532233406558 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240261598152 labels none
RUN draw-39 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1133.532233406558 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240261598152 labels none
RUN draw-39 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1133.532233406558 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240261598152 labels none
RUN draw-39 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.295048464640 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239783631123 labels none
RUN draw-39 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.295048464640 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239783631123 labels none
RUN draw-39 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.295048464640 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239783631123 labels none
RUN draw-39 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.295048464640 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239783631123 labels none
RUN draw-39 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.295048464640 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239783631123 labels none
RUN draw-39 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.295048464640 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239783631123 labels none
RUN draw-39 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.295048464640 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239783631123 labels none
RUN draw-39 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.295048464640 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239783631123 labels none
RUN draw-39 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.295048464640 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239783631123 labels none
RUN draw-39 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.785017926356 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238496825140 labels none
RUN draw-39 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.785017926356 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238496825140 labels none
RUN draw-39 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.785017926356 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238496825140 labels none
RUN draw-39 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.785017926356 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238496825140 labels none
RUN draw-39 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.785017926356 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238496825140 labels none
RUN draw-39 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1133.602222099810 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240659605690 labels H(9,0) +1, H(10,0) -1
RUN draw-39 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1133.602222099810 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240659605690 labels H(9,0) +1, H(10,0) -1
RUN draw-39 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1133.602222099810 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240659605690 labels H(9,0) +1, H(10,0) -1
RUN draw-39 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1133.602222099810 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240659605690 labels H(9,0) +1, H(10,0) -1
LANDING draw-39 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-39 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 39
DRAW RELAX 40
START draw P3 PASS E -1139.721482742898 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1144.994374158098 set [] index 0 zero 1 labels none
START draw X0 PASS E -1140.985446190223 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1141.035473363125 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1139.862606002305 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1137.268766362447 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-40 J16 1.029718349443921 T16 0.88840549385121936 Ic16 1.54373892007422 J18 1.0236328688587617 T18 0.92904176729374333 Ic18 1.6166284648042089 J20 1.0201115775995644 T20 0.94402208867811022 Ic20 1.649869726309918 weak 2 H(1,0) Ic 1.4922432855974679
RUN draw-40 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.721482742898 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238630827382 labels none
RUN draw-40 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.721482742898 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238630827382 labels none
RUN draw-40 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.721482742898 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238630827382 labels none
RUN draw-40 P3 0.59999999999999998 class Right bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels H(8,0) -1
RUN draw-40 P3 0.5 class Right bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels H(8,0) -1
RUN draw-40 P3 0.40000000000000002 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-40 P3 0.29999999999999999 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-40 P3 0.20000000000000001 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-40 P3 0.10000000000000001 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-40 P3-bisect 0.64999999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.721482742898 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238630827382 labels none
RUN draw-40 P3-bisect 0.625 class Right bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels H(8,0) -1
RUN draw-40 P3-bisect 0.63749999999999996 class Right bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels H(8,0) -1
RUN draw-40 P3-bisect 0.64374999999999993 class Right bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels H(8,0) -1
RUN draw-40 P3-bisect 0.64687499999999987 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.721482742898 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238630827382 labels none
RUN draw-40 P3-bisect 0.64531249999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.721482742898 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238630827382 labels none
RUN draw-40 P3-bisect 0.64453125 class Kept bottom [8, 9, 10, 140, 141, 142] E -1139.721482742898 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238630827382 labels none
COLLAPSE draw-40 P3 level 0.64414062499999991 lo 0.64374999999999993 hi 0.64453125 first class Right set [9, 10, 141, 142] labels H(8,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-40 P3 0.59999999999999998 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-40 P3 0.5 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-40 P3 0.625 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-40 P3 0.63749999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-40 P3 0.64374999999999993 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-40 ground 0.90000000000000002 class Kept bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels none
RUN draw-40 ground 0.80000000000000004 class Kept bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels none
RUN draw-40 ground 0.69999999999999996 class Kept bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels none
RUN draw-40 ground 0.59999999999999998 class Kept bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels none
RUN draw-40 ground 0.5 class Kept bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels none
RUN draw-40 ground 0.40000000000000002 class Kept bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels none
RUN draw-40 ground 0.29999999999999999 class Kept bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels none
RUN draw-40 ground 0.20000000000000001 class Kept bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels none
RUN draw-40 ground 0.10000000000000001 class Kept bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels none
RUN draw-40 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels none
RUN draw-40 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels none
RUN draw-40 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels none
RUN draw-40 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels none
RUN draw-40 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels none
RUN draw-40 X0 0.40000000000000002 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(9,0) +1, H(10,0) -1
RUN draw-40 X0 0.29999999999999999 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(9,0) +1, H(10,0) -1
RUN draw-40 X0 0.20000000000000001 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(9,0) +1, H(10,0) -1
RUN draw-40 X0 0.10000000000000001 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(9,0) +1, H(10,0) -1
RUN draw-40 X0-bisect 0.45000000000000001 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(9,0) +1, H(10,0) -1
RUN draw-40 X0-bisect 0.47499999999999998 class Kept bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels none
RUN draw-40 X0-bisect 0.46250000000000002 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(9,0) +1, H(10,0) -1
RUN draw-40 X0-bisect 0.46875 class Kept bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels none
RUN draw-40 X0-bisect 0.46562500000000001 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(9,0) +1, H(10,0) -1
RUN draw-40 X0-bisect 0.46718749999999998 class Kept bottom [9, 10, 141, 142] E -1140.985446190224 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238886823321 labels none
RUN draw-40 X0-bisect 0.46640625000000002 class Empty bottom [] E -1144.994374158098 set [] index 0 zero 1 lambda1 0.239727127222 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-40 X0 level 0.466796875 lo 0.46640625000000002 hi 0.46718749999999998 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-40 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1141.035473363125 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237769928741 labels none
RUN draw-40 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1141.035473363125 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237769928741 labels none
RUN draw-40 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1141.035473363125 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237769928741 labels none
RUN draw-40 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1141.035473363125 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237769928741 labels none
RUN draw-40 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1141.035473363125 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237769928741 labels none
RUN draw-40 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1141.035473363125 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237769928741 labels none
RUN draw-40 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1141.035473363125 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237769928741 labels none
RUN draw-40 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1141.035473363125 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237769928741 labels none
RUN draw-40 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1141.035473363125 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.237769928741 labels none
RUN draw-40 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.862606002305 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237702508056 labels none
RUN draw-40 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.862606002305 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237702508056 labels none
RUN draw-40 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.862606002305 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237702508056 labels none
RUN draw-40 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.862606002305 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237702508056 labels none
RUN draw-40 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.862606002305 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237702508056 labels none
RUN draw-40 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.862606002305 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237702508056 labels none
RUN draw-40 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.862606002305 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237702508056 labels none
RUN draw-40 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.862606002305 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237702508056 labels none
RUN draw-40 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1139.862606002305 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237702508056 labels none
RUN draw-40 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.268766362447 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236507759897 labels none
RUN draw-40 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.268766362447 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236507759897 labels none
RUN draw-40 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.268766362447 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236507759897 labels none
RUN draw-40 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.268766362447 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236507759897 labels none
RUN draw-40 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1137.268766362447 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236507759897 labels none
RUN draw-40 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1141.111324839755 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237048717716 labels H(9,0) +1, H(10,0) -1
RUN draw-40 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1141.111324839755 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237048717716 labels H(9,0) +1, H(10,0) -1
RUN draw-40 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1141.111324839755 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237048717716 labels H(9,0) +1, H(10,0) -1
RUN draw-40 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1141.111324839755 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237048717716 labels H(9,0) +1, H(10,0) -1
LANDING draw-40 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-40 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 40
DRAW RELAX 41
START draw P3 PASS E -1145.643147702920 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1150.951757263406 set [] index 0 zero 1 labels none
START draw X0 PASS E -1147.024190151428 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1146.770702982611 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1145.658052236186 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1143.213558081731 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-41 J16 0.98637149829335902 T16 0.96643934705607892 Ic16 1.6673007256238401 J18 0.93563964441312331 T18 0.92319265259486416 Ic18 1.4652091854970828 J20 0.9662259293085359 T20 0.94894575633998524 Ic20 1.5762868995834103 weak 2 H(1,0) Ic 1.4459082552163209
RUN draw-41 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1145.643147702920 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240244447549 labels none
RUN draw-41 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1145.643147702920 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240244447549 labels none
RUN draw-41 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1145.643147702920 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240244447549 labels none
RUN draw-41 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1145.643147702920 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240244447549 labels none
RUN draw-41 P3 0.5 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-41 P3 0.40000000000000002 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-41 P3 0.29999999999999999 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-41 P3 0.20000000000000001 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-41 P3 0.10000000000000001 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-41 P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1145.643147702920 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240244447549 labels none
RUN draw-41 P3-bisect 0.52500000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1145.643147702920 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240244447549 labels none
RUN draw-41 P3-bisect 0.51249999999999996 class Left bottom [8, 9, 140, 141] E -1146.911146245449 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241441052455 labels H(10,0) -1
RUN draw-41 P3-bisect 0.51875000000000004 class Left bottom [8, 9, 140, 141] E -1146.911146245449 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241441052455 labels H(10,0) -1
RUN draw-41 P3-bisect 0.52187500000000009 class Left bottom [8, 9, 140, 141] E -1146.911146245449 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241441052455 labels H(10,0) -1
RUN draw-41 P3-bisect 0.5234375 class Kept bottom [8, 9, 10, 140, 141, 142] E -1145.643147702920 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240244447549 labels none
RUN draw-41 P3-bisect 0.52265625000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1145.643147702920 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240244447549 labels none
COLLAPSE draw-41 P3 level 0.52226562500000007 lo 0.52187500000000009 hi 0.52265625000000004 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-41 P3 0.51249999999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-41 P3 0.51875000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-41 P3 0.52187500000000009 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-41 ground 0.90000000000000002 class Kept bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels none
RUN draw-41 ground 0.80000000000000004 class Kept bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels none
RUN draw-41 ground 0.69999999999999996 class Kept bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels none
RUN draw-41 ground 0.59999999999999998 class Kept bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels none
RUN draw-41 ground 0.5 class Kept bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels none
RUN draw-41 ground 0.40000000000000002 class Kept bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels none
RUN draw-41 ground 0.29999999999999999 class Kept bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels none
RUN draw-41 ground 0.20000000000000001 class Kept bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels none
RUN draw-41 ground 0.10000000000000001 class Kept bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels none
RUN draw-41 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1147.024190151428 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241630669150 labels none
RUN draw-41 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1147.024190151428 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241630669150 labels none
RUN draw-41 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1147.024190151428 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241630669150 labels none
RUN draw-41 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1147.024190151428 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241630669150 labels none
RUN draw-41 X0 0.5 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(9,0) +1, H(10,0) -1
RUN draw-41 X0 0.40000000000000002 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(9,0) +1, H(10,0) -1
RUN draw-41 X0 0.29999999999999999 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(9,0) +1, H(10,0) -1
RUN draw-41 X0 0.20000000000000001 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(9,0) +1, H(10,0) -1
RUN draw-41 X0 0.10000000000000001 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(9,0) +1, H(10,0) -1
RUN draw-41 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1147.024190151428 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241630669150 labels none
RUN draw-41 X0-bisect 0.52500000000000002 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(9,0) +1, H(10,0) -1
RUN draw-41 X0-bisect 0.53750000000000009 class Kept bottom [9, 10, 141, 142] E -1147.024190151428 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241630669150 labels none
RUN draw-41 X0-bisect 0.53125 class Kept bottom [9, 10, 141, 142] E -1147.024190151428 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241630669150 labels none
RUN draw-41 X0-bisect 0.52812499999999996 class Kept bottom [9, 10, 141, 142] E -1147.024190151428 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241630669150 labels none
RUN draw-41 X0-bisect 0.52656250000000004 class Empty bottom [] E -1150.951757263406 set [] index 0 zero 1 lambda1 0.243123702556 labels H(9,0) +1, H(10,0) -1
RUN draw-41 X0-bisect 0.52734375 class Kept bottom [9, 10, 141, 142] E -1147.024190151428 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241630669150 labels none
COLLAPSE draw-41 X0 level 0.52695312500000002 lo 0.52656250000000004 hi 0.52734375 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-41 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1146.770702982612 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241673772336 labels none
RUN draw-41 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1146.770702982611 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241673772336 labels none
RUN draw-41 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1146.770702982611 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241673772336 labels none
RUN draw-41 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1146.770702982611 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241673772336 labels none
RUN draw-41 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1146.770702982611 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241673772336 labels none
RUN draw-41 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1146.770702982611 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241673772336 labels none
RUN draw-41 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1146.770702982611 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241673772336 labels none
RUN draw-41 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1146.770702982611 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241673772336 labels none
RUN draw-41 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1146.770702982611 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.241673772336 labels none
RUN draw-41 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1145.658052236186 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238831562624 labels none
RUN draw-41 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1145.658052236186 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238831562624 labels none
RUN draw-41 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1145.658052236186 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238831562624 labels none
RUN draw-41 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1145.658052236186 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238831562624 labels none
RUN draw-41 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1145.658052236186 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238831562624 labels none
RUN draw-41 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1145.658052236186 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238831562624 labels none
RUN draw-41 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1145.658052236186 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238831562624 labels none
RUN draw-41 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1145.658052236186 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238831562624 labels none
RUN draw-41 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1145.658052236186 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238831562624 labels none
RUN draw-41 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1143.213558081731 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.240078336285 labels none
RUN draw-41 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1143.213558081731 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.240078336285 labels none
RUN draw-41 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1143.213558081731 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.240078336285 labels none
RUN draw-41 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1143.213558081731 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.240078336285 labels none
RUN draw-41 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1146.958033870367 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241902215778 labels H(9,0) +1, H(10,0) -1
RUN draw-41 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1146.958033870367 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241902215778 labels H(9,0) +1, H(10,0) -1
RUN draw-41 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1146.958033870367 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241902215778 labels H(9,0) +1, H(10,0) -1
RUN draw-41 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1146.958033870367 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241902215778 labels H(9,0) +1, H(10,0) -1
RUN draw-41 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1146.958033870367 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.241902215778 labels H(9,0) +1, H(10,0) -1
LANDING draw-41 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-41 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 41
DRAW RELAX 42
START draw P3 PASS E -1134.796860146014 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1140.084887297916 set [] index 0 zero 1 labels none
START draw X0 PASS E -1136.056501987890 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1135.956092418865 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1134.949664127869 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1132.265961458396 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-42 J16 0.96566847279107537 T16 0.9282965446717546 Ic16 1.5234067024533264 J18 1.0256479100578593 T18 0.94757860589308551 Ic18 1.6691352957773429 J20 0.9822371443394593 T20 0.91941673230355025 Ic20 1.5301170281108327 weak 4 H(2,0) Ic 1.4891038403477319
RUN draw-42 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.796860146014 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237003649255 labels none
RUN draw-42 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.796860146014 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237003649255 labels none
RUN draw-42 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.796860146014 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237003649255 labels none
RUN draw-42 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.796860146014 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237003649255 labels none
RUN draw-42 P3 0.5 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-42 P3 0.40000000000000002 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-42 P3 0.29999999999999999 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-42 P3 0.20000000000000001 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-42 P3 0.10000000000000001 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-42 P3-bisect 0.55000000000000004 class Left bottom [8, 9, 140, 141] E -1136.029463023794 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238955516654 labels H(10,0) -1
RUN draw-42 P3-bisect 0.57499999999999996 class Left bottom [8, 9, 140, 141] E -1136.029463023794 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238955516654 labels H(10,0) -1
RUN draw-42 P3-bisect 0.58749999999999991 class Left bottom [8, 9, 140, 141] E -1136.029463023794 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238955516654 labels H(10,0) -1
RUN draw-42 P3-bisect 0.59375 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.796860146014 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237003649255 labels none
RUN draw-42 P3-bisect 0.59062499999999996 class Left bottom [8, 9, 140, 141] E -1136.029463023794 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238955516654 labels H(10,0) -1
RUN draw-42 P3-bisect 0.59218749999999998 class Left bottom [8, 9, 140, 141] E -1136.029463023794 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238955516654 labels H(10,0) -1
RUN draw-42 P3-bisect 0.59296875000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1134.796860146014 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237003649255 labels none
COLLAPSE draw-42 P3 level 0.59257812499999996 lo 0.59218749999999998 hi 0.59296875000000004 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-42 P3 0.55000000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-42 P3 0.57499999999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-42 P3 0.58749999999999991 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-42 P3 0.59062499999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-42 P3 0.59218749999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-42 ground 0.90000000000000002 class Kept bottom [] E -1140.084887297917 set [] index 0 zero 1 lambda1 0.240833723180 labels none
RUN draw-42 ground 0.80000000000000004 class Kept bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels none
RUN draw-42 ground 0.69999999999999996 class Kept bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels none
RUN draw-42 ground 0.59999999999999998 class Kept bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels none
RUN draw-42 ground 0.5 class Kept bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels none
RUN draw-42 ground 0.40000000000000002 class Kept bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels none
RUN draw-42 ground 0.29999999999999999 class Kept bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels none
RUN draw-42 ground 0.20000000000000001 class Kept bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels none
RUN draw-42 ground 0.10000000000000001 class Kept bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels none
RUN draw-42 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1136.056501987890 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239317840624 labels none
RUN draw-42 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1136.056501987890 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239317840624 labels none
RUN draw-42 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1136.056501987890 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239317840624 labels none
RUN draw-42 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1136.056501987890 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239317840624 labels none
RUN draw-42 X0 0.5 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(9,0) +1, H(10,0) -1
RUN draw-42 X0 0.40000000000000002 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(9,0) +1, H(10,0) -1
RUN draw-42 X0 0.29999999999999999 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(9,0) +1, H(10,0) -1
RUN draw-42 X0 0.20000000000000001 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(9,0) +1, H(10,0) -1
RUN draw-42 X0 0.10000000000000001 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(9,0) +1, H(10,0) -1
RUN draw-42 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1136.056501987890 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239317840624 labels none
RUN draw-42 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1136.056501987890 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239317840624 labels none
RUN draw-42 X0-bisect 0.51249999999999996 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(9,0) +1, H(10,0) -1
RUN draw-42 X0-bisect 0.51875000000000004 class Kept bottom [9, 10, 141, 142] E -1136.056501987890 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239317840624 labels none
RUN draw-42 X0-bisect 0.515625 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(9,0) +1, H(10,0) -1
RUN draw-42 X0-bisect 0.51718750000000002 class Kept bottom [9, 10, 141, 142] E -1136.056501987890 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239317840624 labels none
RUN draw-42 X0-bisect 0.51640624999999996 class Empty bottom [] E -1140.084887297916 set [] index 0 zero 1 lambda1 0.240833723180 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-42 X0 level 0.51679687500000004 lo 0.51640624999999996 hi 0.51718750000000002 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-42 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1135.956092418865 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239431409508 labels none
RUN draw-42 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1135.956092418865 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239431409508 labels none
RUN draw-42 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1135.956092418865 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239431409508 labels none
RUN draw-42 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1135.956092418865 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239431409508 labels none
RUN draw-42 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1135.956092418865 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239431409508 labels none
RUN draw-42 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1135.956092418865 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239431409508 labels none
RUN draw-42 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1135.956092418865 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239431409508 labels none
RUN draw-42 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1135.956092418865 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239431409508 labels none
RUN draw-42 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1135.956092418865 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239431409508 labels none
RUN draw-42 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.949664127869 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237982814577 labels none
RUN draw-42 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.949664127869 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237982814577 labels none
RUN draw-42 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.949664127869 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237982814577 labels none
RUN draw-42 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.949664127869 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237982814577 labels none
RUN draw-42 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.949664127869 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237982814577 labels none
RUN draw-42 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.949664127869 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237982814577 labels none
RUN draw-42 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.949664127869 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237982814577 labels none
RUN draw-42 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.949664127869 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237982814577 labels none
RUN draw-42 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.949664127869 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237982814577 labels none
RUN draw-42 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.265961458396 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237089908450 labels none
RUN draw-42 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.265961458396 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237089908450 labels none
RUN draw-42 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.265961458396 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237089908450 labels none
RUN draw-42 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.265961458396 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237089908450 labels none
RUN draw-42 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1136.115360169624 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239031914082 labels H(9,0) +1, H(10,0) -1
RUN draw-42 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1136.115360169624 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239031914082 labels H(9,0) +1, H(10,0) -1
RUN draw-42 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1136.115360169624 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239031914082 labels H(9,0) +1, H(10,0) -1
RUN draw-42 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1136.115360169624 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239031914082 labels H(9,0) +1, H(10,0) -1
RUN draw-42 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1136.115360169624 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239031914082 labels H(9,0) +1, H(10,0) -1
LANDING draw-42 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-42 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 42
DRAW RELAX 43
START draw P3 PASS E -1135.680669597604 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1140.904971431763 set [] index 0 zero 1 labels none
START draw X0 PASS E -1136.745642836213 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1136.767459939012 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1135.892091726949 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1132.798142271467 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-43 J16 0.96895354826197588 T16 0.98999999999999999 Ic16 1.7617337241120465 J18 0.98308255587670179 T18 0.95318882806261507 Ic18 1.616435016004413 J20 1.0393097332711569 T20 0.92444312235310389 Ic20 1.630448201908264 weak 14 H(7,0) Ic 1.3625347954860771
RUN draw-43 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.680669597604 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240052600229 labels none
RUN draw-43 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.680669597604 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240052600229 labels none
RUN draw-43 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.680669597604 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240052600229 labels none
RUN draw-43 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.680669597604 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240052600229 labels none
RUN draw-43 P3 0.5 class Left bottom [8, 9, 140, 141] E -1137.014195947618 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240427478278 labels H(10,0) -1
RUN draw-43 P3 0.40000000000000002 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-43 P3 0.29999999999999999 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-43 P3 0.20000000000000001 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-43 P3 0.10000000000000001 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-43 P3-bisect 0.55000000000000004 class Left bottom [8, 9, 140, 141] E -1137.014195947618 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240427478279 labels H(10,0) -1
RUN draw-43 P3-bisect 0.57499999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.680669597604 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240052600229 labels none
RUN draw-43 P3-bisect 0.5625 class Left bottom [8, 9, 140, 141] E -1137.014195947618 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240427478279 labels H(10,0) -1
RUN draw-43 P3-bisect 0.56874999999999998 class Left bottom [8, 9, 140, 141] E -1137.014195947618 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240427478279 labels H(10,0) -1
RUN draw-43 P3-bisect 0.57187499999999991 class Left bottom [8, 9, 140, 141] E -1137.014195947618 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240427478278 labels H(10,0) -1
RUN draw-43 P3-bisect 0.57343749999999993 class Left bottom [8, 9, 140, 141] E -1137.014195947618 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240427478278 labels H(10,0) -1
RUN draw-43 P3-bisect 0.57421875 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.680669597604 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240052600229 labels none
COLLAPSE draw-43 P3 level 0.57382812499999991 lo 0.57343749999999993 hi 0.57421875 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-43 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-43 P3 0.55000000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-43 P3 0.5625 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-43 P3 0.56874999999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-43 P3 0.57187499999999991 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-43 P3 0.57343749999999993 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-43 ground 0.90000000000000002 class Kept bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels none
RUN draw-43 ground 0.80000000000000004 class Kept bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels none
RUN draw-43 ground 0.69999999999999996 class Kept bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels none
RUN draw-43 ground 0.59999999999999998 class Kept bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels none
RUN draw-43 ground 0.5 class Kept bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels none
RUN draw-43 ground 0.40000000000000002 class Kept bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels none
RUN draw-43 ground 0.29999999999999999 class Kept bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels none
RUN draw-43 ground 0.20000000000000001 class Kept bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels none
RUN draw-43 ground 0.10000000000000001 class Kept bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels none
RUN draw-43 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1136.745642836213 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240759907562 labels none
RUN draw-43 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1136.745642836213 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240759907562 labels none
RUN draw-43 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1136.745642836213 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240759907562 labels none
RUN draw-43 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1136.745642836213 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240759907562 labels none
RUN draw-43 X0 0.5 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(9,0) +1, H(10,0) -1
RUN draw-43 X0 0.40000000000000002 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(9,0) +1, H(10,0) -1
RUN draw-43 X0 0.29999999999999999 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(9,0) +1, H(10,0) -1
RUN draw-43 X0 0.20000000000000001 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(9,0) +1, H(10,0) -1
RUN draw-43 X0 0.10000000000000001 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(9,0) +1, H(10,0) -1
RUN draw-43 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1136.745642836213 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240759907562 labels none
RUN draw-43 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1136.745642836213 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240759907562 labels none
RUN draw-43 X0-bisect 0.51249999999999996 class Kept bottom [9, 10, 141, 142] E -1136.745642836213 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240759907562 labels none
RUN draw-43 X0-bisect 0.50624999999999998 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(9,0) +1, H(10,0) -1
RUN draw-43 X0-bisect 0.50937499999999991 class Kept bottom [9, 10, 141, 142] E -1136.745642836213 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240759907562 labels none
RUN draw-43 X0-bisect 0.5078125 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(9,0) +1, H(10,0) -1
RUN draw-43 X0-bisect 0.50859374999999996 class Empty bottom [] E -1140.904971431763 set [] index 0 zero 1 lambda1 0.241595556164 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-43 X0 level 0.50898437499999993 lo 0.50859374999999996 hi 0.50937499999999991 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-43 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1136.767459939011 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240050214958 labels none
RUN draw-43 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1136.767459939012 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240050214958 labels none
RUN draw-43 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1136.767459939012 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240050214958 labels none
RUN draw-43 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1136.767459939012 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240050214958 labels none
RUN draw-43 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1136.767459939012 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240050214958 labels none
RUN draw-43 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1136.767459939012 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240050214958 labels none
RUN draw-43 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1136.767459939012 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240050214958 labels none
RUN draw-43 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1136.767459939012 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240050214958 labels none
RUN draw-43 X0-line10 0.10000000000000001 class Kept bottom [10, 117, 118, 129, 130, 142] E -1136.767459939012 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240050214958 labels none
RUN draw-43 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892091726949 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239639077419 labels none
RUN draw-43 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892091726949 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239639077419 labels none
RUN draw-43 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892091726949 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239639077419 labels none
RUN draw-43 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892091726949 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239639077419 labels none
RUN draw-43 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892091726949 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239639077419 labels none
RUN draw-43 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892091726949 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239639077419 labels none
RUN draw-43 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892091726949 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239639077419 labels none
RUN draw-43 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892091726949 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239639077419 labels none
RUN draw-43 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1135.892091726949 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.239639077419 labels none
RUN draw-43 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.798142271467 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239207263798 labels none
RUN draw-43 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.798142271467 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239207263798 labels none
RUN draw-43 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.798142271467 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239207263798 labels none
RUN draw-43 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.798142271467 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239207263798 labels none
RUN draw-43 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.798142271467 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.239207263798 labels none
RUN draw-43 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1136.757014212514 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239768426689 labels H(9,0) +1, H(10,0) -1
RUN draw-43 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1136.757014212514 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239768426689 labels H(9,0) +1, H(10,0) -1
RUN draw-43 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1136.757014212514 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239768426689 labels H(9,0) +1, H(10,0) -1
RUN draw-43 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1136.757014212514 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239768426689 labels H(9,0) +1, H(10,0) -1
LANDING draw-43 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-43 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 43
DRAW RELAX 44
START draw P3 PASS E -1137.617113658945 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1142.931473329021 set [] index 0 zero 1 labels none
START draw X0 PASS E -1139.033817781767 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1138.885728336413 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1137.751616882728 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1135.201846390551 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-44 J16 1.062095348969641 T16 0.93884304007066854 Ic16 1.7030320167144457 J18 0.96455343483512168 T18 0.93179699894388301 Ic18 1.529632554907401 J20 0.97385949896175505 T20 0.93932376008159435 Ic20 1.5627691450415346 weak 18 H(9,0) Ic 1.529632554907401
RUN draw-44 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.617113658945 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237389392417 labels none
RUN draw-44 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.617113658945 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237389392417 labels none
RUN draw-44 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.617113658945 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237389392417 labels none
RUN draw-44 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.617113658945 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237389392417 labels none
RUN draw-44 P3 0.5 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-44 P3 0.40000000000000002 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-44 P3 0.29999999999999999 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-44 P3 0.20000000000000001 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-44 P3 0.10000000000000001 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-44 P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.617113658945 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237389392417 labels none
RUN draw-44 P3-bisect 0.52500000000000002 class Right bottom [9, 10, 141, 142] E -1139.033817781767 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238514177653 labels H(8,0) -1
RUN draw-44 P3-bisect 0.53750000000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.617113658945 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237389392417 labels none
RUN draw-44 P3-bisect 0.53125 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.617113658945 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237389392417 labels none
RUN draw-44 P3-bisect 0.52812499999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.617113658945 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237389392417 labels none
RUN draw-44 P3-bisect 0.52656250000000004 class Right bottom [9, 10, 141, 142] E -1139.033817781767 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238514177653 labels H(8,0) -1
RUN draw-44 P3-bisect 0.52734375 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.617113658945 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237389392417 labels none
COLLAPSE draw-44 P3 level 0.52695312500000002 lo 0.52656250000000004 hi 0.52734375 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-44 P3 0.52500000000000002 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-44 P3 0.52656250000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-44 ground 0.90000000000000002 class Kept bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels none
RUN draw-44 ground 0.80000000000000004 class Kept bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels none
RUN draw-44 ground 0.69999999999999996 class Kept bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels none
RUN draw-44 ground 0.59999999999999998 class Kept bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels none
RUN draw-44 ground 0.5 class Kept bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels none
RUN draw-44 ground 0.40000000000000002 class Kept bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels none
RUN draw-44 ground 0.29999999999999999 class Kept bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels none
RUN draw-44 ground 0.20000000000000001 class Kept bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels none
RUN draw-44 ground 0.10000000000000001 class Kept bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels none
RUN draw-44 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1139.033817781767 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238514177653 labels none
RUN draw-44 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1139.033817781767 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238514177653 labels none
RUN draw-44 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1139.033817781767 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238514177653 labels none
RUN draw-44 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1139.033817781767 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238514177653 labels none
RUN draw-44 X0 0.5 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(9,0) +1, H(10,0) -1
RUN draw-44 X0 0.40000000000000002 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(9,0) +1, H(10,0) -1
RUN draw-44 X0 0.29999999999999999 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(9,0) +1, H(10,0) -1
RUN draw-44 X0 0.20000000000000001 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(9,0) +1, H(10,0) -1
RUN draw-44 X0 0.10000000000000001 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(9,0) +1, H(10,0) -1
RUN draw-44 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1139.033817781767 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238514177653 labels none
RUN draw-44 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1139.033817781767 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238514177653 labels none
RUN draw-44 X0-bisect 0.51249999999999996 class Kept bottom [9, 10, 141, 142] E -1139.033817781767 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238514177653 labels none
RUN draw-44 X0-bisect 0.50624999999999998 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(9,0) +1, H(10,0) -1
RUN draw-44 X0-bisect 0.50937499999999991 class Kept bottom [9, 10, 141, 142] E -1139.033817781767 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238514177653 labels none
RUN draw-44 X0-bisect 0.5078125 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(9,0) +1, H(10,0) -1
RUN draw-44 X0-bisect 0.50859374999999996 class Empty bottom [] E -1142.931473329021 set [] index 0 zero 1 lambda1 0.240510197560 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-44 X0 level 0.50898437499999993 lo 0.50859374999999996 hi 0.50937499999999991 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-44 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1138.885728336413 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238508092452 labels none
RUN draw-44 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1138.885728336413 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238508092452 labels none
RUN draw-44 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1138.885728336413 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238508092452 labels none
RUN draw-44 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1138.885728336413 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238508092452 labels none
RUN draw-44 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1138.885728336413 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238508092452 labels none
RUN draw-44 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1138.885728336413 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238508092452 labels none
RUN draw-44 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1138.885728336413 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238508092452 labels none
RUN draw-44 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1138.885728336413 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238508092452 labels none
RUN draw-44 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1138.885728336413 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238508092452 labels none
RUN draw-44 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.751616882728 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.231396816159 labels none
RUN draw-44 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.751616882728 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.231396816159 labels none
RUN draw-44 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.751616882728 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.231396816159 labels none
RUN draw-44 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.751616882728 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.231396816159 labels none
RUN draw-44 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.751616882728 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.231396816159 labels none
RUN draw-44 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.751616882728 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.231396816159 labels none
RUN draw-44 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.751616882728 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.231396816159 labels none
RUN draw-44 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.751616882728 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.231396816159 labels none
RUN draw-44 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.751616882728 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.231396816159 labels none
RUN draw-44 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.201846390551 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235563149630 labels none
RUN draw-44 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.201846390552 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235563149630 labels none
RUN draw-44 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.201846390551 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235563149630 labels none
RUN draw-44 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.201846390551 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235563149630 labels none
RUN draw-44 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1135.201846390552 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235563149630 labels none
RUN draw-44 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1138.927503558796 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237818617430 labels H(9,0) +1, H(10,0) -1
RUN draw-44 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1138.927503558796 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237818617430 labels H(9,0) +1, H(10,0) -1
RUN draw-44 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1138.927503558796 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237818617430 labels H(9,0) +1, H(10,0) -1
RUN draw-44 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1138.927503558796 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237818617430 labels H(9,0) +1, H(10,0) -1
LANDING draw-44 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-44 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 44
DRAW RELAX 45
START draw P3 PASS E -1135.250525877310 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1140.304487037825 set [] index 0 zero 1 labels none
START draw X0 PASS E -1136.277873888236 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1136.244837317524 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1134.940430721006 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1132.360362852477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-45 J16 0.99156891134903968 T16 0.8776410032384514 Ic16 1.4692102634226121 J18 1.0069390989573872 T18 0.97709115960539294 Ic18 1.7491349614544354 J20 0.96210948782191452 T20 0.91950912456946077 Ic20 1.4989524632206874 weak 14 H(7,0) Ic 1.4311804215254702
RUN draw-45 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.250525877310 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236424008654 labels none
RUN draw-45 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.250525877310 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236424008654 labels none
RUN draw-45 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.250525877310 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236424008654 labels none
RUN draw-45 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.250525877310 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236424008654 labels none
RUN draw-45 P3 0.5 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-45 P3 0.40000000000000002 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-45 P3 0.29999999999999999 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-45 P3 0.20000000000000001 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-45 P3 0.10000000000000001 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-45 P3-bisect 0.55000000000000004 class Left bottom [8, 9, 140, 141] E -1136.470116055516 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239341821794 labels H(10,0) -1
RUN draw-45 P3-bisect 0.57499999999999996 class Left bottom [8, 9, 140, 141] E -1136.470116055516 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239341821794 labels H(10,0) -1
RUN draw-45 P3-bisect 0.58749999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.250525877310 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236424008654 labels none
RUN draw-45 P3-bisect 0.58124999999999993 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.250525877310 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236424008654 labels none
RUN draw-45 P3-bisect 0.578125 class Left bottom [8, 9, 140, 141] E -1136.470116055516 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239341821794 labels H(10,0) -1
RUN draw-45 P3-bisect 0.57968749999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.250525877310 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236424008654 labels none
RUN draw-45 P3-bisect 0.57890624999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1135.250525877310 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236424008654 labels none
COLLAPSE draw-45 P3 level 0.57851562499999998 lo 0.578125 hi 0.57890624999999996 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-45 P3 0.55000000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-45 P3 0.57499999999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-45 P3 0.578125 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-45 ground 0.90000000000000002 class Kept bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels none
RUN draw-45 ground 0.80000000000000004 class Kept bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels none
RUN draw-45 ground 0.69999999999999996 class Kept bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels none
RUN draw-45 ground 0.59999999999999998 class Kept bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels none
RUN draw-45 ground 0.5 class Kept bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels none
RUN draw-45 ground 0.40000000000000002 class Kept bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels none
RUN draw-45 ground 0.29999999999999999 class Kept bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels none
RUN draw-45 ground 0.20000000000000001 class Kept bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels none
RUN draw-45 ground 0.10000000000000001 class Kept bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels none
RUN draw-45 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1136.277873888236 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238570611503 labels none
RUN draw-45 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1136.277873888236 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238570611503 labels none
RUN draw-45 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1136.277873888236 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238570611503 labels none
RUN draw-45 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1136.277873888236 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238570611503 labels none
RUN draw-45 X0 0.5 class Kept bottom [9, 10, 141, 142] E -1136.277873888236 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238570611503 labels none
RUN draw-45 X0 0.40000000000000002 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(9,0) +1, H(10,0) -1
RUN draw-45 X0 0.29999999999999999 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(9,0) +1, H(10,0) -1
RUN draw-45 X0 0.20000000000000001 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(9,0) +1, H(10,0) -1
RUN draw-45 X0 0.10000000000000001 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(9,0) +1, H(10,0) -1
RUN draw-45 X0-bisect 0.45000000000000001 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(9,0) +1, H(10,0) -1
RUN draw-45 X0-bisect 0.47499999999999998 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(9,0) +1, H(10,0) -1
RUN draw-45 X0-bisect 0.48749999999999999 class Kept bottom [9, 10, 141, 142] E -1136.277873888236 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238570611503 labels none
RUN draw-45 X0-bisect 0.48124999999999996 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(9,0) +1, H(10,0) -1
RUN draw-45 X0-bisect 0.484375 class Kept bottom [9, 10, 141, 142] E -1136.277873888236 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238570611503 labels none
RUN draw-45 X0-bisect 0.48281249999999998 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(9,0) +1, H(10,0) -1
RUN draw-45 X0-bisect 0.48359374999999999 class Empty bottom [] E -1140.304487037825 set [] index 0 zero 1 lambda1 0.240585928724 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-45 X0 level 0.48398437500000002 lo 0.48359374999999999 hi 0.484375 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-45 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1136.244837317524 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238786261084 labels none
RUN draw-45 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1136.244837317524 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238786261084 labels none
RUN draw-45 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1136.244837317524 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238786261084 labels none
RUN draw-45 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1136.244837317524 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238786261084 labels none
RUN draw-45 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1136.244837317524 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238786261084 labels none
RUN draw-45 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1136.244837317524 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238786261084 labels none
RUN draw-45 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1136.244837317524 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238786261084 labels none
RUN draw-45 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1136.244837317524 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238786261084 labels none
RUN draw-45 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1136.244837317524 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238786261084 labels none
RUN draw-45 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.940430721006 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.235690876928 labels none
RUN draw-45 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.940430721006 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.235690876928 labels none
RUN draw-45 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.940430721006 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.235690876928 labels none
RUN draw-45 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.940430721006 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.235690876928 labels none
RUN draw-45 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.940430721006 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.235690876928 labels none
RUN draw-45 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.940430721006 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.235690876928 labels none
RUN draw-45 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.940430721006 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.235690876928 labels none
RUN draw-45 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.940430721006 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.235690876928 labels none
RUN draw-45 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1134.940430721006 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.235690876928 labels none
RUN draw-45 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.360362852477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236117881769 labels none
RUN draw-45 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.360362852477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236117881769 labels none
RUN draw-45 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.360362852477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236117881769 labels none
RUN draw-45 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.360362852477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236117881769 labels none
RUN draw-45 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1132.360362852477 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.236117881769 labels none
RUN draw-45 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1136.203754262302 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238510195801 labels H(9,0) +1, H(10,0) -1
RUN draw-45 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1136.203754262302 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238510195801 labels H(9,0) +1, H(10,0) -1
RUN draw-45 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1136.203754262302 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238510195801 labels H(9,0) +1, H(10,0) -1
RUN draw-45 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1136.203754262302 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.238510195801 labels H(9,0) +1, H(10,0) -1
LANDING draw-45 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-45 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 45
DRAW RELAX 46
START draw P3 PASS E -1136.507611827087 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1141.705692240923 set [] index 0 zero 1 labels none
START draw X0 PASS E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1137.685925290489 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1136.389544770502 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1133.393184013622 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-46 J16 1.0352470954994935 T16 0.86665635743103919 Ic16 1.5166650192556914 J18 1.0383768928626465 T18 0.87506785354204886 Ic18 1.5344064451834796 J20 1.0152640800850372 T20 0.95984219805207083 Ic20 1.6915512431843669 weak 8 H(4,0) Ic 1.475299350912211
RUN draw-46 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.507611827087 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238607262617 labels none
RUN draw-46 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.507611827087 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238607262617 labels none
RUN draw-46 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.507611827087 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238607262617 labels none
RUN draw-46 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.507611827087 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238607262617 labels none
RUN draw-46 P3 0.5 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-46 P3 0.40000000000000002 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-46 P3 0.29999999999999999 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-46 P3 0.20000000000000001 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-46 P3 0.10000000000000001 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-46 P3-bisect 0.55000000000000004 class Right bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels H(8,0) -1
RUN draw-46 P3-bisect 0.57499999999999996 class Right bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels H(8,0) -1
RUN draw-46 P3-bisect 0.58749999999999991 class Right bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels H(8,0) -1
RUN draw-46 P3-bisect 0.59375 class Right bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels H(8,0) -1
RUN draw-46 P3-bisect 0.59687500000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.507611827087 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238607262617 labels none
RUN draw-46 P3-bisect 0.59531250000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1136.507611827087 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238607262617 labels none
RUN draw-46 P3-bisect 0.59453124999999996 class Right bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels H(8,0) -1
COLLAPSE draw-46 P3 level 0.59492187500000004 lo 0.59453124999999996 hi 0.59531250000000002 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Right set [9, 10, 141, 142] labels H(8,0) -1 unresolved no
SHED draw-46 P3 0.55000000000000004 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-46 P3 0.57499999999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-46 P3 0.58749999999999991 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-46 P3 0.59375 class Right set [9, 10, 141, 142] labels H(8,0) -1
SHED draw-46 P3 0.59453124999999996 class Right set [9, 10, 141, 142] labels H(8,0) -1
RUN draw-46 ground 0.90000000000000002 class Kept bottom [] E -1141.705692240923 set [] index 0 zero 1 lambda1 0.241075301597 labels none
RUN draw-46 ground 0.80000000000000004 class Kept bottom [] E -1141.705692240923 set [] index 0 zero 1 lambda1 0.241075301597 labels none
RUN draw-46 ground 0.69999999999999996 class Kept bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels none
RUN draw-46 ground 0.59999999999999998 class Kept bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels none
RUN draw-46 ground 0.5 class Kept bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels none
RUN draw-46 ground 0.40000000000000002 class Kept bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels none
RUN draw-46 ground 0.29999999999999999 class Kept bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels none
RUN draw-46 ground 0.20000000000000001 class Kept bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels none
RUN draw-46 ground 0.10000000000000001 class Kept bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels none
RUN draw-46 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels none
RUN draw-46 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels none
RUN draw-46 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels none
RUN draw-46 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels none
RUN draw-46 X0 0.5 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(9,0) +1, H(10,0) -1
RUN draw-46 X0 0.40000000000000002 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(9,0) +1, H(10,0) -1
RUN draw-46 X0 0.29999999999999999 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(9,0) +1, H(10,0) -1
RUN draw-46 X0 0.20000000000000001 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(9,0) +1, H(10,0) -1
RUN draw-46 X0 0.10000000000000001 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(9,0) +1, H(10,0) -1
RUN draw-46 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels none
RUN draw-46 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels none
RUN draw-46 X0-bisect 0.51249999999999996 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(9,0) +1, H(10,0) -1
RUN draw-46 X0-bisect 0.51875000000000004 class Kept bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels none
RUN draw-46 X0-bisect 0.515625 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(9,0) +1, H(10,0) -1
RUN draw-46 X0-bisect 0.51718750000000002 class Kept bottom [9, 10, 141, 142] E -1137.510151775738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239715173827 labels none
RUN draw-46 X0-bisect 0.51640624999999996 class Empty bottom [] E -1141.705692240924 set [] index 0 zero 1 lambda1 0.241075301597 labels H(9,0) +1, H(10,0) -1
COLLAPSE draw-46 X0 level 0.51679687500000004 lo 0.51640624999999996 hi 0.51718750000000002 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-46 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1137.685925290489 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239675128437 labels none
RUN draw-46 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1137.685925290489 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239675128437 labels none
RUN draw-46 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1137.685925290489 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239675128437 labels none
RUN draw-46 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1137.685925290489 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239675128437 labels none
RUN draw-46 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1137.685925290489 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239675128437 labels none
RUN draw-46 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1137.685925290489 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239675128437 labels none
RUN draw-46 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1137.685925290489 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239675128437 labels none
RUN draw-46 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1137.685925290489 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239675128437 labels none
RUN draw-46 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1137.685925290489 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239675128437 labels none
RUN draw-46 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.389544770502 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238867025152 labels none
RUN draw-46 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.389544770502 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238867025152 labels none
RUN draw-46 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.389544770502 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238867025152 labels none
RUN draw-46 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.389544770502 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238867025152 labels none
RUN draw-46 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.389544770502 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238867025152 labels none
RUN draw-46 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.389544770502 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238867025152 labels none
RUN draw-46 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.389544770502 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238867025152 labels none
RUN draw-46 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.389544770502 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238867025152 labels none
RUN draw-46 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1136.389544770502 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238867025152 labels none
RUN draw-46 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.393184013622 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238863119985 labels none
RUN draw-46 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.393184013622 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238863119985 labels none
RUN draw-46 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.393184013622 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238863119985 labels none
RUN draw-46 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1133.393184013622 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238863119985 labels none
RUN draw-46 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1137.403426795652 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239281814824 labels H(9,0) +1, H(10,0) -1
RUN draw-46 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1137.403426795652 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239281814824 labels H(9,0) +1, H(10,0) -1
RUN draw-46 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1137.403426795652 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239281814824 labels H(9,0) +1, H(10,0) -1
RUN draw-46 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.403426795652 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239281814824 labels H(9,0) +1, H(10,0) -1
RUN draw-46 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1137.403426795652 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.239281814824 labels H(9,0) +1, H(10,0) -1
LANDING draw-46 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-46 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 46
DRAW RELAX 47
START draw P3 PASS E -1137.466455291897 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1142.653561564547 set [] index 0 zero 1 labels none
START draw X0 PASS E -1138.676231352433 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1138.686326633307 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1137.223759254065 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1134.894829565933 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-47 J16 1.0370529443633478 T16 0.91294359396844271 Ic16 1.6015603432060299 J18 0.90248604179022429 T18 0.9336441928238205 Ic18 1.4352556646303791 J20 0.94417632761576309 T20 0.92663075925480665 Ic20 1.4858768128693658 weak 22 H(11,0) Ic 1.4070194322642375
RUN draw-47 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.466455291897 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238533046167 labels none
RUN draw-47 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.466455291897 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238533046167 labels none
RUN draw-47 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.466455291897 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238533046167 labels none
RUN draw-47 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.466455291897 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238533046167 labels none
RUN draw-47 P3 0.5 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-47 P3 0.40000000000000002 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-47 P3 0.29999999999999999 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-47 P3 0.20000000000000001 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-47 P3 0.10000000000000001 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-47 P3-bisect 0.55000000000000004 class Left bottom [8, 9, 140, 141] E -1138.755959032358 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240750782297 labels H(10,0) -1
RUN draw-47 P3-bisect 0.57499999999999996 class Left bottom [8, 9, 140, 141] E -1138.755959032358 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240750782297 labels H(10,0) -1
RUN draw-47 P3-bisect 0.58749999999999991 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.466455291897 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238533046167 labels none
RUN draw-47 P3-bisect 0.58124999999999993 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.466455291897 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238533046167 labels none
RUN draw-47 P3-bisect 0.578125 class Kept bottom [8, 9, 10, 140, 141, 142] E -1137.466455291897 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238533046167 labels none
RUN draw-47 P3-bisect 0.57656249999999998 class Left bottom [8, 9, 140, 141] E -1138.755959032358 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240750782297 labels H(10,0) -1
RUN draw-47 P3-bisect 0.57734375000000004 class Left bottom [8, 9, 140, 141] E -1138.755959032358 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240750782297 labels H(10,0) -1
COLLAPSE draw-47 P3 level 0.57773437500000002 lo 0.57734375000000004 hi 0.578125 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-47 P3 0.55000000000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-47 P3 0.57499999999999996 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-47 P3 0.57656249999999998 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-47 P3 0.57734375000000004 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-47 ground 0.90000000000000002 class Kept bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels none
RUN draw-47 ground 0.80000000000000004 class Kept bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels none
RUN draw-47 ground 0.69999999999999996 class Kept bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels none
RUN draw-47 ground 0.59999999999999998 class Kept bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels none
RUN draw-47 ground 0.5 class Kept bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels none
RUN draw-47 ground 0.40000000000000002 class Kept bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels none
RUN draw-47 ground 0.29999999999999999 class Kept bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels none
RUN draw-47 ground 0.20000000000000001 class Kept bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels none
RUN draw-47 ground 0.10000000000000001 class Kept bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels none
RUN draw-47 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1138.676231352433 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240015586526 labels none
RUN draw-47 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1138.676231352433 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240015586526 labels none
RUN draw-47 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1138.676231352433 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240015586526 labels none
RUN draw-47 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1138.676231352433 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240015586526 labels none
RUN draw-47 X0 0.5 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(9,0) +1, H(10,0) -1
RUN draw-47 X0 0.40000000000000002 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(9,0) +1, H(10,0) -1
RUN draw-47 X0 0.29999999999999999 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(9,0) +1, H(10,0) -1
RUN draw-47 X0 0.20000000000000001 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(9,0) +1, H(10,0) -1
RUN draw-47 X0 0.10000000000000001 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(9,0) +1, H(10,0) -1
RUN draw-47 X0-bisect 0.55000000000000004 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(9,0) +1, H(10,0) -1
RUN draw-47 X0-bisect 0.57499999999999996 class Kept bottom [9, 10, 141, 142] E -1138.676231352433 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240015586526 labels none
RUN draw-47 X0-bisect 0.5625 class Kept bottom [9, 10, 141, 142] E -1138.676231352433 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240015586526 labels none
RUN draw-47 X0-bisect 0.55625000000000002 class Kept bottom [9, 10, 141, 142] E -1138.676231352433 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240015586526 labels none
RUN draw-47 X0-bisect 0.55312500000000009 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(9,0) +1, H(10,0) -1
RUN draw-47 X0-bisect 0.5546875 class Empty bottom [] E -1142.653561564547 set [] index 0 zero 1 lambda1 0.242582586272 labels H(9,0) +1, H(10,0) -1
RUN draw-47 X0-bisect 0.55546874999999996 class Kept bottom [9, 10, 141, 142] E -1138.676231352433 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240015586526 labels none
COLLAPSE draw-47 X0 level 0.55507812499999998 lo 0.5546875 hi 0.55546874999999996 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-47 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1138.686326633307 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240675906019 labels none
RUN draw-47 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1138.686326633307 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240675906019 labels none
RUN draw-47 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1138.686326633307 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240675906019 labels none
RUN draw-47 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1138.686326633307 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240675906019 labels none
RUN draw-47 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1138.686326633307 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240675906019 labels none
RUN draw-47 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1138.686326633307 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240675906019 labels none
RUN draw-47 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1138.686326633307 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240675906019 labels none
RUN draw-47 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1138.686326633307 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240675906019 labels none
RUN draw-47 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1138.686326633307 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.240675906019 labels none
RUN draw-47 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.223759254065 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240144437163 labels none
RUN draw-47 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.223759254065 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240144437163 labels none
RUN draw-47 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.223759254065 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240144437163 labels none
RUN draw-47 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.223759254065 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240144437163 labels none
RUN draw-47 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.223759254065 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240144437163 labels none
RUN draw-47 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.223759254065 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240144437163 labels none
RUN draw-47 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.223759254065 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240144437163 labels none
RUN draw-47 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.223759254065 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240144437163 labels none
RUN draw-47 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1137.223759254065 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.240144437163 labels none
RUN draw-47 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.894829565933 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237660015934 labels none
RUN draw-47 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.894829565932 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237660015934 labels none
RUN draw-47 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.894829565932 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237660015934 labels none
RUN draw-47 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1134.894829565932 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.237660015934 labels none
RUN draw-47 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1138.722825753123 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240322249532 labels H(9,0) +1, H(10,0) -1
RUN draw-47 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1138.722825753123 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240322249532 labels H(9,0) +1, H(10,0) -1
RUN draw-47 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1138.722825753123 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240322249532 labels H(9,0) +1, H(10,0) -1
RUN draw-47 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1138.722825753123 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240322249532 labels H(9,0) +1, H(10,0) -1
RUN draw-47 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1138.722825753123 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240322249532 labels H(9,0) +1, H(10,0) -1
LANDING draw-47 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-47 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 47
DRAW RELAX 48
START draw P3 PASS E -1131.037098052999 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1136.373185962098 set [] index 0 zero 1 labels none
START draw X0 PASS E -1132.394443831128 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1132.390572892918 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1130.946134220346 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1128.590053455897 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-48 J16 0.93672509555192462 T16 0.95796585575736992 Ic16 1.5547016750455571 J18 0.92029468853113316 T18 0.93426431275632738 Ic18 1.4649828404461447 J20 0.93500768757453057 T20 0.95932051963962917 Ic20 1.5561525575551478 weak 18 H(9,0) Ic 1.4649828404461447
RUN draw-48 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.037098052999 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237879717057 labels none
RUN draw-48 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.037098052999 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237879717057 labels none
RUN draw-48 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.037098052999 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237879717057 labels none
RUN draw-48 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.037098052999 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237879717057 labels none
RUN draw-48 P3 0.5 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-48 P3 0.40000000000000002 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-48 P3 0.29999999999999999 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-48 P3 0.20000000000000001 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-48 P3 0.10000000000000001 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-48 P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.037098052999 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237879717057 labels none
RUN draw-48 P3-bisect 0.52500000000000002 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-48 P3-bisect 0.53750000000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1131.037098052999 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237879717057 labels none
RUN draw-48 P3-bisect 0.53125 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-48 P3-bisect 0.53437500000000004 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-48 P3-bisect 0.53593750000000007 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-48 P3-bisect 0.53671875000000013 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
COLLAPSE draw-48 P3 level 0.53710937500000011 lo 0.53671875000000013 hi 0.53750000000000009 first class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(8,0) -1, H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-48 ground 0.90000000000000002 class Kept bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels none
RUN draw-48 ground 0.80000000000000004 class Kept bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels none
RUN draw-48 ground 0.69999999999999996 class Kept bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels none
RUN draw-48 ground 0.59999999999999998 class Kept bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels none
RUN draw-48 ground 0.5 class Kept bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels none
RUN draw-48 ground 0.40000000000000002 class Kept bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels none
RUN draw-48 ground 0.29999999999999999 class Kept bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels none
RUN draw-48 ground 0.20000000000000001 class Kept bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels none
RUN draw-48 ground 0.10000000000000001 class Kept bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels none
RUN draw-48 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1132.394443831128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238631548750 labels none
RUN draw-48 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1132.394443831128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238631548750 labels none
RUN draw-48 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1132.394443831128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238631548750 labels none
RUN draw-48 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1132.394443831128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238631548750 labels none
RUN draw-48 X0 0.5 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(9,0) +1, H(10,0) -1
RUN draw-48 X0 0.40000000000000002 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(9,0) +1, H(10,0) -1
RUN draw-48 X0 0.29999999999999999 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(9,0) +1, H(10,0) -1
RUN draw-48 X0 0.20000000000000001 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(9,0) +1, H(10,0) -1
RUN draw-48 X0 0.10000000000000001 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(9,0) +1, H(10,0) -1
RUN draw-48 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1132.394443831128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238631548750 labels none
RUN draw-48 X0-bisect 0.52500000000000002 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(9,0) +1, H(10,0) -1
RUN draw-48 X0-bisect 0.53750000000000009 class Kept bottom [9, 10, 141, 142] E -1132.394443831128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238631548750 labels none
RUN draw-48 X0-bisect 0.53125 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(9,0) +1, H(10,0) -1
RUN draw-48 X0-bisect 0.53437500000000004 class Kept bottom [9, 10, 141, 142] E -1132.394443831128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238631548750 labels none
RUN draw-48 X0-bisect 0.53281250000000002 class Empty bottom [] E -1136.373185962098 set [] index 0 zero 1 lambda1 0.240832640049 labels H(9,0) +1, H(10,0) -1
RUN draw-48 X0-bisect 0.53359375000000009 class Kept bottom [9, 10, 141, 142] E -1132.394443831128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238631548750 labels none
COLLAPSE draw-48 X0 level 0.533203125 lo 0.53281250000000002 hi 0.53359375000000009 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-48 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1132.390572892918 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238866789094 labels none
RUN draw-48 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1132.390572892918 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238866789094 labels none
RUN draw-48 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1132.390572892918 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238866789094 labels none
RUN draw-48 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1132.390572892918 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238866789094 labels none
RUN draw-48 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1132.390572892918 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238866789094 labels none
RUN draw-48 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1132.390572892918 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238866789094 labels none
RUN draw-48 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1132.390572892918 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238866789094 labels none
RUN draw-48 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1132.390572892918 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238866789094 labels none
RUN draw-48 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1132.390572892918 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.238866789094 labels none
RUN draw-48 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1130.946134220346 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237524021465 labels none
RUN draw-48 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1130.946134220346 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237524021465 labels none
RUN draw-48 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1130.946134220346 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237524021465 labels none
RUN draw-48 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1130.946134220346 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237524021465 labels none
RUN draw-48 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1130.946134220346 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237524021465 labels none
RUN draw-48 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1130.946134220346 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237524021465 labels none
RUN draw-48 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1130.946134220346 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237524021465 labels none
RUN draw-48 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1130.946134220346 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237524021465 labels none
RUN draw-48 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1130.946134220346 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.237524021465 labels none
RUN draw-48 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1128.590053455897 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235530445415 labels none
RUN draw-48 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1128.590053455897 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235530445415 labels none
RUN draw-48 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1128.590053455897 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235530445415 labels none
RUN draw-48 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1128.590053455897 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.235530445415 labels none
RUN draw-48 two-bit 0.5 class Line 4 bottom [45, 46, 57, 58] E -1132.383411835376 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237836143009 labels H(9,0) +1, H(10,0) -1
RUN draw-48 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1132.383411835376 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237836143009 labels H(9,0) +1, H(10,0) -1
RUN draw-48 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1132.383411835376 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237836143009 labels H(9,0) +1, H(10,0) -1
RUN draw-48 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1132.383411835376 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237836143009 labels H(9,0) +1, H(10,0) -1
RUN draw-48 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1132.383411835376 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.237836143009 labels H(9,0) +1, H(10,0) -1
LANDING draw-48 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-48 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Line 4 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 48
DRAW RELAX 49
START draw P3 PASS E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1137.557948023833 set [] index 0 zero 1 labels none
START draw X0 PASS E -1133.509437213408 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1133.481746914135 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1132.231537703653 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1129.722528854294 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
WIRE draw-49 J16 0.99415444412952203 T16 0.94895480591818737 Ic16 1.6218755655363175 J18 1.0622874326990466 T18 0.91879317009231076 Ic18 1.6534066728220929 J20 0.98258555697628314 T20 0.93380638759750856 Ic20 1.5630322989721812 weak 8 H(4,0) Ic 1.4414911281569769
RUN draw-49 P3 0.90000000000000002 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239232147440 labels none
RUN draw-49 P3 0.80000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239232147440 labels none
RUN draw-49 P3 0.69999999999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239232147440 labels none
RUN draw-49 P3 0.59999999999999998 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239232147440 labels none
RUN draw-49 P3 0.5 class Left bottom [8, 9, 140, 141] E -1133.481635576405 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239876007091 labels H(10,0) -1
RUN draw-49 P3 0.40000000000000002 class Empty bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-49 P3 0.29999999999999999 class Empty bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-49 P3 0.20000000000000001 class Empty bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-49 P3 0.10000000000000001 class Empty bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels H(8,0) -1, H(9,0) +1, H(10,0) -1
RUN draw-49 P3-bisect 0.55000000000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239232147440 labels none
RUN draw-49 P3-bisect 0.52500000000000002 class Left bottom [8, 9, 140, 141] E -1133.481635576405 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239876007091 labels H(10,0) -1
RUN draw-49 P3-bisect 0.53750000000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239232147440 labels none
RUN draw-49 P3-bisect 0.53125 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239232147440 labels none
RUN draw-49 P3-bisect 0.52812499999999996 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239232147440 labels none
RUN draw-49 P3-bisect 0.52656250000000004 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239232147440 labels none
RUN draw-49 P3-bisect 0.52578125000000009 class Kept bottom [8, 9, 10, 140, 141, 142] E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239232147440 labels none
COLLAPSE draw-49 P3 level 0.525390625 lo 0.52500000000000002 hi 0.52578125000000009 first class Left set [8, 9, 140, 141] labels H(10,0) -1 lower class Left set [8, 9, 140, 141] labels H(10,0) -1 unresolved no
SHED draw-49 P3 0.5 class Left set [8, 9, 140, 141] labels H(10,0) -1
SHED draw-49 P3 0.52500000000000002 class Left set [8, 9, 140, 141] labels H(10,0) -1
RUN draw-49 ground 0.90000000000000002 class Kept bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels none
RUN draw-49 ground 0.80000000000000004 class Kept bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels none
RUN draw-49 ground 0.69999999999999996 class Kept bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels none
RUN draw-49 ground 0.59999999999999998 class Kept bottom [] E -1137.557948023832 set [] index 0 zero 1 lambda1 0.242051346392 labels none
RUN draw-49 ground 0.5 class Kept bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels none
RUN draw-49 ground 0.40000000000000002 class Kept bottom [] E -1137.557948023832 set [] index 0 zero 1 lambda1 0.242051346392 labels none
RUN draw-49 ground 0.29999999999999999 class Kept bottom [] E -1137.557948023832 set [] index 0 zero 1 lambda1 0.242051346392 labels none
RUN draw-49 ground 0.20000000000000001 class Kept bottom [] E -1137.557948023832 set [] index 0 zero 1 lambda1 0.242051346392 labels none
RUN draw-49 ground 0.10000000000000001 class Kept bottom [] E -1137.557948023832 set [] index 0 zero 1 lambda1 0.242051346392 labels none
RUN draw-49 X0 0.90000000000000002 class Kept bottom [9, 10, 141, 142] E -1133.509437213408 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240086453386 labels none
RUN draw-49 X0 0.80000000000000004 class Kept bottom [9, 10, 141, 142] E -1133.509437213408 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240086453386 labels none
RUN draw-49 X0 0.69999999999999996 class Kept bottom [9, 10, 141, 142] E -1133.509437213408 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240086453386 labels none
RUN draw-49 X0 0.59999999999999998 class Kept bottom [9, 10, 141, 142] E -1133.509437213408 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240086453386 labels none
RUN draw-49 X0 0.5 class Empty bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels H(9,0) +1, H(10,0) -1
RUN draw-49 X0 0.40000000000000002 class Empty bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels H(9,0) +1, H(10,0) -1
RUN draw-49 X0 0.29999999999999999 class Empty bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels H(9,0) +1, H(10,0) -1
RUN draw-49 X0 0.20000000000000001 class Empty bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels H(9,0) +1, H(10,0) -1
RUN draw-49 X0 0.10000000000000001 class Empty bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels H(9,0) +1, H(10,0) -1
RUN draw-49 X0-bisect 0.55000000000000004 class Kept bottom [9, 10, 141, 142] E -1133.509437213408 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240086453386 labels none
RUN draw-49 X0-bisect 0.52500000000000002 class Kept bottom [9, 10, 141, 142] E -1133.509437213408 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240086453386 labels none
RUN draw-49 X0-bisect 0.51249999999999996 class Kept bottom [9, 10, 141, 142] E -1133.509437213408 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240086453386 labels none
RUN draw-49 X0-bisect 0.50624999999999998 class Empty bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels H(9,0) +1, H(10,0) -1
RUN draw-49 X0-bisect 0.50937499999999991 class Kept bottom [9, 10, 141, 142] E -1133.509437213408 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240086453386 labels none
RUN draw-49 X0-bisect 0.5078125 class Empty bottom [] E -1137.557948023833 set [] index 0 zero 1 lambda1 0.242051346392 labels H(9,0) +1, H(10,0) -1
RUN draw-49 X0-bisect 0.50859374999999996 class Kept bottom [9, 10, 141, 142] E -1133.509437213408 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240086453386 labels none
COLLAPSE draw-49 X0 level 0.50820312499999998 lo 0.5078125 hi 0.50859374999999996 first class Empty set [] labels H(9,0) +1, H(10,0) -1 lower class Empty set [] labels H(9,0) +1, H(10,0) -1 unresolved no
RUN draw-49 X0-line10 0.90000000000000002 class Kept bottom [117, 118, 129, 130] E -1133.481746914135 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239745036401 labels none
RUN draw-49 X0-line10 0.80000000000000004 class Kept bottom [117, 118, 129, 130] E -1133.481746914135 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239745036401 labels none
RUN draw-49 X0-line10 0.69999999999999996 class Kept bottom [117, 118, 129, 130] E -1133.481746914135 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239745036401 labels none
RUN draw-49 X0-line10 0.59999999999999998 class Kept bottom [117, 118, 129, 130] E -1133.481746914135 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239745036401 labels none
RUN draw-49 X0-line10 0.5 class Kept bottom [117, 118, 129, 130] E -1133.481746914135 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239745036401 labels none
RUN draw-49 X0-line10 0.40000000000000002 class Kept bottom [117, 118, 129, 130] E -1133.481746914135 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239745036401 labels none
RUN draw-49 X0-line10 0.29999999999999999 class Kept bottom [117, 118, 129, 130] E -1133.481746914135 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239745036401 labels none
RUN draw-49 X0-line10 0.20000000000000001 class Kept bottom [117, 118, 129, 130] E -1133.481746914135 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239745036401 labels none
RUN draw-49 X0-line10 0.10000000000000001 class Kept bottom [117, 118, 129, 130] E -1133.481746914135 set [117, 118, 129, 130] index 0 zero 1 lambda1 0.239745036401 labels none
RUN draw-49 P3-line2 0.90000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.231537703653 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238639298254 labels none
RUN draw-49 P3-line2 0.80000000000000004 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.231537703653 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238639298254 labels none
RUN draw-49 P3-line2 0.69999999999999996 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.231537703653 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238639298254 labels none
RUN draw-49 P3-line2 0.59999999999999998 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.231537703653 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238639298254 labels none
RUN draw-49 P3-line2 0.5 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.231537703653 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238639298254 labels none
RUN draw-49 P3-line2 0.40000000000000002 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.231537703653 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238639298254 labels none
RUN draw-49 P3-line2 0.29999999999999999 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.231537703653 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238639298254 labels none
RUN draw-49 P3-line2 0.20000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.231537703653 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238639298254 labels none
RUN draw-49 P3-line2 0.10000000000000001 class Kept bottom [20, 21, 22, 32, 33, 34] E -1132.231537703653 set [20, 21, 22, 32, 33, 34] index 0 zero 1 lambda1 0.238639298254 labels none
RUN draw-49 two-bit 0.90000000000000002 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.722528854294 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238332964604 labels none
RUN draw-49 two-bit 0.80000000000000004 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.722528854294 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238332964604 labels none
RUN draw-49 two-bit 0.69999999999999996 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.722528854294 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238332964604 labels none
RUN draw-49 two-bit 0.59999999999999998 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.722528854294 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238332964604 labels none
RUN draw-49 two-bit 0.5 class Kept bottom [9, 10, 45, 46, 57, 58, 141, 142] E -1129.722528854294 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 lambda1 0.238332964604 labels none
RUN draw-49 two-bit 0.40000000000000002 class Line 4 bottom [45, 46, 57, 58] E -1133.605962339452 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240552047073 labels H(9,0) +1, H(10,0) -1
RUN draw-49 two-bit 0.29999999999999999 class Line 4 bottom [45, 46, 57, 58] E -1133.605962339452 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240552047073 labels H(9,0) +1, H(10,0) -1
RUN draw-49 two-bit 0.20000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1133.605962339452 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240552047073 labels H(9,0) +1, H(10,0) -1
RUN draw-49 two-bit 0.10000000000000001 class Line 4 bottom [45, 46, 57, 58] E -1133.605962339452 set [45, 46, 57, 58] index 0 zero 1 lambda1 0.240552047073 labels H(9,0) +1, H(10,0) -1
LANDING draw-49 X0 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Empty 0.4:Empty 0.3:Empty 0.2:Empty 0.1:Empty
LANDING draw-49 two-bit 0.9:Kept 0.8:Kept 0.7:Kept 0.6:Kept 0.5:Kept 0.4:Line 4 0.3:Line 4 0.2:Line 4 0.1:Line 4
ROW FLUSH 49
PACE letter1 runs 20834 seconds 4323.464 per 0.208
REPLAY DRAW 0 Jtau MATCH
START draw P3 PASS E -1133.510052408478 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1138.742878663766 set [] index 0 zero 1 labels none
START draw X0 PASS E -1134.716654244013 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1134.832472146928 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1133.669332545348 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1131.152419658137 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
REPLAY START 0 P3 MATCH buf b9e486ba660a0c18b65f94493339a0cca4e064ba5c073a1f9624a64605a6c858 old b9e486ba660a0c18b65f94493339a0cca4e064ba5c073a1f9624a64605a6c858
REPLAY START 0 ground MATCH buf e2a0090865407eb8cabb72583d6b8f742d8645b89d9e696dc4025709222c41d9 old e2a0090865407eb8cabb72583d6b8f742d8645b89d9e696dc4025709222c41d9
REPLAY START 0 X0 MATCH buf 729dd002391f49ffab6e95365a3fb6bb5bb5705657e14992356aa0193a88dfe0 old 729dd002391f49ffab6e95365a3fb6bb5bb5705657e14992356aa0193a88dfe0
REPLAY START 0 X0-line10 MATCH buf a1cca8bd2069430e83047e9d5cf3385f0e12413e1120dcde277c772d1f00d709 old a1cca8bd2069430e83047e9d5cf3385f0e12413e1120dcde277c772d1f00d709
REPLAY START 0 P3-line2 MATCH buf 19fc4d68154930e0fbb959428a7576d44aef8ec90b60f00db15c587766ec7d61 old 19fc4d68154930e0fbb959428a7576d44aef8ec90b60f00db15c587766ec7d61
REPLAY START 0 two-bit MATCH buf 92060b32e83e0db16678ef4bf4a586f66676d8a6794559d540aab2577431d029 old 92060b32e83e0db16678ef4bf4a586f66676d8a6794559d540aab2577431d029
REPLAY lam 0.53281250000000002 MATCH buf d1492d814bf7d7b6b04944b787bcf73c04be37b3e07aedd004b983a900079fe4 old d1492d814bf7d7b6b04944b787bcf73c04be37b3e07aedd004b983a900079fe4
REPLAY lam 0.53359375000000009 MATCH buf 5e0779904c5836bc588f39575ee785d79e62c6455b4a3b25b5ffaa902eda1c0d old 5e0779904c5836bc588f39575ee785d79e62c6455b4a3b25b5ffaa902eda1c0d
REPLAY lam 0.10000000000000001 MATCH buf 8e5eda3856ad30d58bb747846ddddf005ee333b42075ccf362966adcd7a06dd8 old 8e5eda3856ad30d58bb747846ddddf005ee333b42075ccf362966adcd7a06dd8
REPLAY lam 0.10000000000000001 MATCH buf 1e06e569e9d5bf13ede155cbe3733646050bd066cda77db438e218049c173abe old 1e06e569e9d5bf13ede155cbe3733646050bd066cda77db438e218049c173abe
REPLAY lam 0.10000000000000001 MATCH buf db7f939fda21b5b97ef8930e61506576a4551c6ca0ec21f89185f486a44c528e old db7f939fda21b5b97ef8930e61506576a4551c6ca0ec21f89185f486a44c528e
REPLAY DRAW 49 Jtau MATCH
START draw P3 PASS E -1132.338555149543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none
START draw ground PASS E -1137.557948023833 set [] index 0 zero 1 labels none
START draw X0 PASS E -1133.509437213408 set [9, 10, 141, 142] index 0 zero 1 labels none
START draw X0-line10 PASS E -1133.481746914135 set [117, 118, 129, 130] index 0 zero 1 labels none
START draw P3-line2 PASS E -1132.231537703653 set [20, 21, 22, 32, 33, 34] index 0 zero 1 labels none
START draw two-bit PASS E -1129.722528854294 set [9, 10, 45, 46, 57, 58, 141, 142] index 0 zero 1 labels none
REPLAY START 49 P3 MATCH buf efe6a74ffa4d0783bcf97497e144e33f2111644e4c866d3dc943a82163def7d8 old efe6a74ffa4d0783bcf97497e144e33f2111644e4c866d3dc943a82163def7d8
REPLAY START 49 ground MATCH buf 7f4c7c0475002ca759dfcb8ecb751772315d137f1e1839feb592bf34f246f660 old 7f4c7c0475002ca759dfcb8ecb751772315d137f1e1839feb592bf34f246f660
REPLAY START 49 X0 MATCH buf f8d2487895ff89f80f46a17f130f0483fda709b939ba90e57eacadb759178ab7 old f8d2487895ff89f80f46a17f130f0483fda709b939ba90e57eacadb759178ab7
REPLAY START 49 X0-line10 MATCH buf ba007724622e8feeb57ab69c45a8e70c06a42b003ede1a756eec51b74f5425a2 old ba007724622e8feeb57ab69c45a8e70c06a42b003ede1a756eec51b74f5425a2
REPLAY START 49 P3-line2 MATCH buf 20036ef65876814b4f6a575d6093a82ff9b62b09b78604c64b492c511d4c0e63 old 20036ef65876814b4f6a575d6093a82ff9b62b09b78604c64b492c511d4c0e63
REPLAY START 49 two-bit MATCH buf 29bd74ba5d8967b32d1a4c951b1d6c0835e5f9af7ef85977f84bbd677dd4b881 old 29bd74ba5d8967b32d1a4c951b1d6c0835e5f9af7ef85977f84bbd677dd4b881
REPLAY lam 0.5078125 MATCH buf a6af8c82bb5208d9964df07a789ebdc5461f101a775792caa1f3fd3e26b8a83a old a6af8c82bb5208d9964df07a789ebdc5461f101a775792caa1f3fd3e26b8a83a
REPLAY lam 0.50859374999999996 MATCH buf b2ba67e9f5441e5ea2fcafbc3a4629e2c05ac726e9ccabe359e604d6c77a8bc9 old b2ba67e9f5441e5ea2fcafbc3a4629e2c05ac726e9ccabe359e604d6c77a8bc9
REPLAY lam 0.10000000000000001 MATCH buf d17e039f00b632dd6788e11237ee1c9b13e764417c6f64203778e368e59cd844 old d17e039f00b632dd6788e11237ee1c9b13e764417c6f64203778e368e59cd844
REPLAY lam 0.10000000000000001 MATCH buf 2f8a22d3f19f7c338dc01c01d07ad7ed4bdda6b55724b9a9b0579bddcf8ce0cc old 2f8a22d3f19f7c338dc01c01d07ad7ed4bdda6b55724b9a9b0579bddcf8ce0cc
REPLAY lam 0.10000000000000001 MATCH buf d3b6e2a7531c6d84a35b76d020ef68369cec0b334c6d5ac7ed2ea86456b3cddf old d3b6e2a7531c6d84a35b76d020ef68369cec0b334c6d5ac7ed2ea86456b3cddf
SCORED 50
P3 EXCLUDE 0.9 0:Kept 1:Kept 2:Kept 3:Kept 4:Kept 5:Kept 6:Kept 7:Kept 8:Kept 9:Kept 10:Kept 11:Kept 12:Kept 13:Kept 14:Kept 15:Kept 16:Kept 17:Kept 18:Kept 19:Kept 20:Kept 21:Kept 22:Kept 23:Kept 24:Kept 25:Kept 26:Kept 27:Kept 28:Kept 29:Kept 30:Kept 31:Kept 32:Kept 33:Kept 34:Kept 35:Kept 36:Kept 37:Kept 38:Kept 39:Kept 40:Kept 41:Kept 42:Kept 43:Kept 44:Kept 45:Kept 46:Kept 47:Kept 48:Kept 49:Kept
ROW EXCLUDE 0.9 0:P3 Kept 0:X0 Kept 0:two Kept 1:P3 Kept 1:X0 Kept 1:two Kept 2:P3 Kept 2:X0 Kept 2:two Kept 3:P3 Kept 3:X0 Kept 3:two Kept 4:P3 Kept 4:X0 Kept 4:two Kept 5:P3 Kept 5:X0 Kept 5:two Kept 6:P3 Kept 6:X0 Kept 6:two Kept 7:P3 Kept 7:X0 Kept 7:two Kept 8:P3 Kept 8:X0 Kept 8:two Kept 9:P3 Kept 9:X0 Kept 9:two Kept 10:P3 Kept 10:X0 Kept 10:two Kept 11:P3 Kept 11:X0 Kept 11:two Kept 12:P3 Kept 12:X0 Kept 12:two Kept 13:P3 Kept 13:X0 Kept 13:two Kept 14:P3 Kept 14:X0 Kept 14:two Kept 15:P3 Kept 15:X0 Kept 15:two Kept 16:P3 Kept 16:X0 Kept 16:two Kept 17:P3 Kept 17:X0 Kept 17:two Kept 18:P3 Kept 18:X0 Kept 18:two Kept 19:P3 Kept 19:X0 Kept 19:two Kept 20:P3 Kept 20:X0 Kept 20:two Kept 21:P3 Kept 21:X0 Kept 21:two Kept 22:P3 Kept 22:X0 Kept 22:two Kept 23:P3 Kept 23:X0 Kept 23:two Kept 24:P3 Kept 24:X0 Kept 24:two Kept 25:P3 Kept 25:X0 Kept 25:two Kept 26:P3 Kept 26:X0 Kept 26:two Kept 27:P3 Kept 27:X0 Kept 27:two Kept 28:P3 Kept 28:X0 Kept 28:two Kept 29:P3 Kept 29:X0 Kept 29:two Kept 30:P3 Kept 30:X0 Kept 30:two Kept 31:P3 Kept 31:X0 Kept 31:two Kept 32:P3 Kept 32:X0 Kept 32:two Kept 33:P3 Kept 33:X0 Kept 33:two Kept 34:P3 Kept 34:X0 Kept 34:two Kept 35:P3 Kept 35:X0 Kept 35:two Kept 36:P3 Kept 36:X0 Kept 36:two Kept 37:P3 Kept 37:X0 Kept 37:two Kept 38:P3 Kept 38:X0 Kept 38:two Kept 39:P3 Kept 39:X0 Kept 39:two Kept 40:P3 Kept 40:X0 Kept 40:two Kept 41:P3 Kept 41:X0 Kept 41:two Kept 42:P3 Kept 42:X0 Kept 42:two Kept 43:P3 Kept 43:X0 Kept 43:two Kept 44:P3 Kept 44:X0 Kept 44:two Kept 45:P3 Kept 45:X0 Kept 45:two Kept 46:P3 Kept 46:X0 Kept 46:two Kept 47:P3 Kept 47:X0 Kept 47:two Kept 48:P3 Kept 48:X0 Kept 48:two Kept 49:P3 Kept 49:X0 Kept 49:two Kept
P3 EXCLUDE 0.8 0:Kept 1:Kept 2:Kept 3:Kept 4:Kept 5:Kept 6:Kept 7:Kept 8:Kept 9:Kept 10:Kept 11:Kept 12:Kept 13:Kept 14:Kept 15:Kept 16:Kept 17:Kept 18:Kept 19:Kept 20:Kept 21:Kept 22:Kept 23:Kept 24:Kept 25:Kept 26:Kept 27:Kept 28:Kept 29:Kept 30:Kept 31:Kept 32:Kept 33:Kept 34:Kept 35:Kept 36:Right 37:Kept 38:Kept 39:Kept 40:Kept 41:Kept 42:Kept 43:Kept 44:Kept 45:Kept 46:Kept 47:Kept 48:Kept 49:Kept
ROW EXCLUDE 0.8 0:P3 Kept 0:X0 Kept 0:two Kept 1:P3 Kept 1:X0 Kept 1:two Kept 2:P3 Kept 2:X0 Kept 2:two Kept 3:P3 Kept 3:X0 Kept 3:two Kept 4:P3 Kept 4:X0 Kept 4:two Kept 5:P3 Kept 5:X0 Kept 5:two Kept 6:P3 Kept 6:X0 Kept 6:two Kept 7:P3 Kept 7:X0 Kept 7:two Kept 8:P3 Kept 8:X0 Kept 8:two Kept 9:P3 Kept 9:X0 Kept 9:two Kept 10:P3 Kept 10:X0 Kept 10:two Kept 11:P3 Kept 11:X0 Kept 11:two Kept 12:P3 Kept 12:X0 Kept 12:two Kept 13:P3 Kept 13:X0 Kept 13:two Kept 14:P3 Kept 14:X0 Kept 14:two Kept 15:P3 Kept 15:X0 Kept 15:two Kept 16:P3 Kept 16:X0 Kept 16:two Kept 17:P3 Kept 17:X0 Kept 17:two Kept 18:P3 Kept 18:X0 Kept 18:two Kept 19:P3 Kept 19:X0 Kept 19:two Kept 20:P3 Kept 20:X0 Kept 20:two Kept 21:P3 Kept 21:X0 Kept 21:two Kept 22:P3 Kept 22:X0 Kept 22:two Kept 23:P3 Kept 23:X0 Kept 23:two Kept 24:P3 Kept 24:X0 Kept 24:two Kept 25:P3 Kept 25:X0 Kept 25:two Kept 26:P3 Kept 26:X0 Kept 26:two Kept 27:P3 Kept 27:X0 Kept 27:two Kept 28:P3 Kept 28:X0 Kept 28:two Kept 29:P3 Kept 29:X0 Kept 29:two Kept 30:P3 Kept 30:X0 Kept 30:two Kept 31:P3 Kept 31:X0 Kept 31:two Kept 32:P3 Kept 32:X0 Kept 32:two Kept 33:P3 Kept 33:X0 Kept 33:two Kept 34:P3 Kept 34:X0 Kept 34:two Kept 35:P3 Kept 35:X0 Kept 35:two Kept 36:P3 Right 36:X0 Kept 36:two Kept 37:P3 Kept 37:X0 Kept 37:two Kept 38:P3 Kept 38:X0 Kept 38:two Kept 39:P3 Kept 39:X0 Kept 39:two Kept 40:P3 Kept 40:X0 Kept 40:two Kept 41:P3 Kept 41:X0 Kept 41:two Kept 42:P3 Kept 42:X0 Kept 42:two Kept 43:P3 Kept 43:X0 Kept 43:two Kept 44:P3 Kept 44:X0 Kept 44:two Kept 45:P3 Kept 45:X0 Kept 45:two Kept 46:P3 Kept 46:X0 Kept 46:two Kept 47:P3 Kept 47:X0 Kept 47:two Kept 48:P3 Kept 48:X0 Kept 48:two Kept 49:P3 Kept 49:X0 Kept 49:two Kept
P3 EXCLUDE 0.7 0:Kept 1:Kept 2:Kept 3:Kept 4:Right 5:Right 6:Kept 7:Kept 8:Kept 9:Kept 10:Kept 11:Kept 12:Kept 13:Kept 14:Kept 15:Kept 16:Kept 17:Kept 18:Kept 19:Kept 20:Kept 21:Kept 22:Kept 23:Kept 24:Kept 25:Kept 26:Kept 27:Kept 28:Kept 29:Kept 30:Kept 31:Kept 32:Kept 33:Kept 34:Kept 35:Kept 36:Right 37:Kept 38:Kept 39:Kept 40:Kept 41:Kept 42:Kept 43:Kept 44:Kept 45:Kept 46:Kept 47:Kept 48:Kept 49:Kept
ROW EXCLUDE 0.7 0:P3 Kept 0:X0 Kept 0:two Kept 1:P3 Kept 1:X0 Kept 1:two Kept 2:P3 Kept 2:X0 Kept 2:two Kept 3:P3 Kept 3:X0 Kept 3:two Kept 4:P3 Right 4:X0 Kept 4:two Kept 5:P3 Right 5:X0 Kept 5:two Kept 6:P3 Kept 6:X0 Kept 6:two Kept 7:P3 Kept 7:X0 Kept 7:two Kept 8:P3 Kept 8:X0 Kept 8:two Kept 9:P3 Kept 9:X0 Kept 9:two Kept 10:P3 Kept 10:X0 Kept 10:two Kept 11:P3 Kept 11:X0 Kept 11:two Kept 12:P3 Kept 12:X0 Kept 12:two Kept 13:P3 Kept 13:X0 Kept 13:two Kept 14:P3 Kept 14:X0 Kept 14:two Kept 15:P3 Kept 15:X0 Kept 15:two Kept 16:P3 Kept 16:X0 Kept 16:two Kept 17:P3 Kept 17:X0 Kept 17:two Kept 18:P3 Kept 18:X0 Kept 18:two Kept 19:P3 Kept 19:X0 Kept 19:two Kept 20:P3 Kept 20:X0 Kept 20:two Kept 21:P3 Kept 21:X0 Kept 21:two Kept 22:P3 Kept 22:X0 Kept 22:two Kept 23:P3 Kept 23:X0 Kept 23:two Kept 24:P3 Kept 24:X0 Kept 24:two Kept 25:P3 Kept 25:X0 Kept 25:two Kept 26:P3 Kept 26:X0 Kept 26:two Kept 27:P3 Kept 27:X0 Kept 27:two Kept 28:P3 Kept 28:X0 Kept 28:two Kept 29:P3 Kept 29:X0 Kept 29:two Kept 30:P3 Kept 30:X0 Kept 30:two Kept 31:P3 Kept 31:X0 Kept 31:two Kept 32:P3 Kept 32:X0 Kept 32:two Kept 33:P3 Kept 33:X0 Kept 33:two Kept 34:P3 Kept 34:X0 Kept 34:two Kept 35:P3 Kept 35:X0 Kept 35:two Kept 36:P3 Right 36:X0 Kept 36:two Kept 37:P3 Kept 37:X0 Kept 37:two Kept 38:P3 Kept 38:X0 Kept 38:two Kept 39:P3 Kept 39:X0 Kept 39:two Kept 40:P3 Kept 40:X0 Kept 40:two Kept 41:P3 Kept 41:X0 Kept 41:two Kept 42:P3 Kept 42:X0 Kept 42:two Kept 43:P3 Kept 43:X0 Kept 43:two Kept 44:P3 Kept 44:X0 Kept 44:two Kept 45:P3 Kept 45:X0 Kept 45:two Kept 46:P3 Kept 46:X0 Kept 46:two Kept 47:P3 Kept 47:X0 Kept 47:two Kept 48:P3 Kept 48:X0 Kept 48:two Kept 49:P3 Kept 49:X0 Kept 49:two Kept
P3 EXCLUDE 0.6 0:Kept 1:Kept 2:Kept 3:Kept 4:Right 5:Right 6:Kept 7:Kept 8:Kept 9:Left 10:Kept 11:Kept 12:Kept 13:Kept 14:Right 15:Left 16:Left 17:Left 18:Kept 19:Kept 21:Kept 22:Kept 23:Kept 24:Kept 25:Kept 26:Kept 27:Kept 28:Right 29:Kept 30:Kept 31:Kept 32:Right 33:Kept 34:Kept 35:Left 36:Right 37:Right 38:Right 39:Kept 40:Right 41:Kept 42:Kept 43:Kept 44:Kept 45:Kept 46:Kept 47:Kept 48:Kept 49:Kept
ROW EXCLUDE 0.6 0:P3 Kept 0:X0 Kept 0:two Kept 1:P3 Kept 1:X0 Kept 1:two Kept 2:P3 Kept 2:X0 Kept 2:two Kept 3:P3 Kept 3:X0 Kept 3:two Kept 4:P3 Right 4:X0 Kept 4:two Kept 5:P3 Right 5:X0 Kept 5:two Kept 6:P3 Kept 6:X0 Kept 6:two Kept 7:P3 Kept 7:X0 Kept 7:two Kept 8:P3 Kept 8:X0 Kept 8:two Kept 9:P3 Left 9:X0 Kept 9:two Kept 10:P3 Kept 10:X0 Kept 10:two Kept 11:P3 Kept 11:X0 Kept 11:two Kept 12:P3 Kept 12:X0 Kept 12:two Kept 13:P3 Kept 13:X0 Kept 13:two Kept 14:P3 Right 14:X0 Kept 14:two Kept 15:P3 Left 15:X0 Kept 15:two Kept 16:P3 Left 16:X0 Kept 16:two Kept 17:P3 Left 17:X0 Kept 17:two Kept 18:P3 Kept 18:X0 Kept 18:two Kept 19:P3 Kept 19:X0 Kept 19:two Kept 20:X0 Kept 20:two Kept 21:P3 Kept 21:X0 Kept 21:two Kept 22:P3 Kept 22:X0 Kept 22:two Kept 23:P3 Kept 23:X0 Kept 23:two Kept 24:P3 Kept 24:X0 Kept 24:two Kept 25:P3 Kept 25:X0 Kept 25:two Kept 26:P3 Kept 26:X0 Kept 26:two Kept 27:P3 Kept 27:X0 Kept 27:two Kept 28:P3 Right 28:X0 Kept 28:two Kept 29:P3 Kept 29:X0 Kept 29:two Kept 30:P3 Kept 30:X0 Kept 30:two Kept 31:P3 Kept 31:X0 Kept 31:two Kept 32:P3 Right 32:X0 Kept 32:two Kept 33:P3 Kept 33:X0 Kept 33:two Kept 34:P3 Kept 34:X0 Kept 34:two Kept 35:P3 Left 35:X0 Kept 35:two Kept 36:P3 Right 36:X0 Kept 36:two Kept 37:P3 Right 37:X0 Kept 37:two Kept 38:P3 Right 38:X0 Kept 38:two Kept 39:P3 Kept 39:X0 Kept 39:two Kept 40:P3 Right 40:X0 Kept 40:two Kept 41:P3 Kept 41:X0 Kept 41:two Kept 42:P3 Kept 42:X0 Kept 42:two Kept 43:P3 Kept 43:X0 Kept 43:two Kept 44:P3 Kept 44:X0 Kept 44:two Kept 45:P3 Kept 45:X0 Kept 45:two Kept 46:P3 Kept 46:X0 Kept 46:two Kept 47:P3 Kept 47:X0 Kept 47:two Kept 48:P3 Kept 48:X0 Kept 48:two Kept 49:P3 Kept 49:X0 Kept 49:two Kept
P3 EXCLUDE 0.5 0:Left 2:Kept 3:Right 4:Right 5:Right 6:Kept 9:Left 10:Left 11:Kept 12:Right 13:Kept 16:Left 17:Left 18:Left 21:Left 22:Right 23:Left 24:Left 25:Kept 27:Left 29:Kept 30:Right 32:Right 33:Kept 37:Right 40:Right 43:Left 49:Left
ROW EXCLUDE 0.5 0:P3 Left 1:two Kept 2:P3 Kept 2:X0 Kept 2:two Kept 3:P3 Right 3:X0 Kept 3:two Kept 4:P3 Right 4:X0 Kept 4:two Kept 5:P3 Right 5:X0 Kept 5:two Kept 6:P3 Kept 6:X0 Kept 6:two Kept 7:two Kept 9:P3 Left 10:P3 Left 10:X0 Kept 10:two Kept 11:P3 Kept 11:X0 Kept 11:two Kept 12:P3 Right 12:X0 Kept 12:two Kept 13:P3 Kept 13:X0 Kept 13:two Kept 14:two Kept 16:P3 Left 16:two Kept 17:P3 Left 18:P3 Left 18:two Kept 21:P3 Left 21:two Kept 22:P3 Right 22:X0 Kept 22:two Kept 23:P3 Left 23:X0 Kept 23:two Kept 24:P3 Left 25:P3 Kept 25:X0 Kept 25:two Kept 26:two Kept 27:P3 Left 27:X0 Kept 27:two Kept 29:P3 Kept 29:X0 Kept 29:two Kept 30:P3 Right 30:X0 Kept 30:two Kept 32:P3 Right 32:X0 Kept 32:two Kept 33:P3 Kept 33:X0 Kept 33:two Kept 34:X0 Kept 34:two Kept 37:P3 Right 37:X0 Kept 37:two Kept 39:X0 Kept 39:two Kept 40:P3 Right 40:X0 Kept 40:two Kept 43:P3 Left 43:two Kept 44:two Kept 45:X0 Kept 45:two Kept 49:P3 Left 49:two Kept
P3 EXCLUDE 0.4 2:Right 10:Left 33:Right
ROW EXCLUDE 0.4 2:P3 Right 2:X0 Kept 2:two Kept 10:P3 Left 13:two Kept 33:P3 Right 33:X0 Kept 33:two Kept
P3 LEVEL 0.3
ROW LEVEL 0.3
P3 LEVEL 0.2
ROW LEVEL 0.2
P3 LEVEL 0.1
ROW EXCLUDE 0.1 7:P3-line2 Other 32:X0-line10 Other 36:X0-line10 Other
STAT X0 n 50 lt 0 med 0.505859375 min 0.345703125 max 0.591796875
STAT P3 n 50 lt 0 med 0.57187499999999991 min 0.46601562500000004 max 0.89570312500000004
LIST A none
LIST C none
LIST D none
E X0 Ic -0.67676865952802978 J -0.32294318832350238 scorable
E P3 Ic -0.39844406663270532 J 0.22076019938659111 scorable
RHO X0 block tau -0.74160704504806674
RHO X0 block J -0.32294318832350238
RHO X0 block Ic -0.67676865952802978
RHO X0 row tau -0.037894434203932688
RHO X0 row J -0.061716537328331433
RHO X0 row Ic -0.10153210888100596
RHO P3 block tau -0.78785987190263507
RHO P3 block J 0.22076019938659111
RHO P3 block Ic -0.39844406663270532
RHO P3 row tau -0.19881384064835483
RHO P3 row J 0.030878574767365257
RHO P3 row Ic -0.11679112571420265
AGREE 0 of 50
RHO X0 P3 0.44943442769806946
PRIOR Tom A HIT
PRIOR Tom B HIT
PRIOR Tom C HIT
PRIOR Tom D HIT
PRIOR Tom E HIT
PRIOR Tom F HIT
FILE READ
SEAL RECHECK 77ebbf97b50ae086e360de77311aaaa454cab372a51d329c67c548b865b70d42 PASS
WALL 4756.716 s
ET 2026-11-23 17:06:28 -05:00
OUTCOME f889fe4174c7905671fb6fccd8199249a4a4efa04181f9f3bbeb2b3b7f9b85d3 bytes 85260 CR 0 LF 598
DONE
