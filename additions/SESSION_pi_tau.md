SEAL 84daa3d5905eca9f0c809ba716ae5eca910211c7978abae380ada9ff5d094175 bytes 14028 CR 0 LF 177
SCRIPT 8b0b541d9348bc19e18904e35e8738b0982ddc2b16d0a39c339dd4c8f68b899c bytes 22777 CR 0 LF 658
Python 3.12.10
NumPy 2.5.3
HASH drawing_card_v2.py PASS
HASH SHAPE_LIB.py PASS
HASH SHAPE_LIB_CHECK.py PASS
HASH CRITERIA_plain_ffxy.md PASS
HASH PREDICTION_uniform_array_v2.md PASS
HASH PREDICTION_P3_tau.md PASS
HASH OUTCOME_P3_tau.md PASS
HASH GROUND_chiralA_H05.npy PASS
HASH PARKED_2x2.npy PASS
HASH PARKED_3x2_t060.npy PASS
BUFFER GROUND_chiralA_H05.npy PASS
BUFFER PARKED_2x2.npy PASS
BUFFER PARKED_3x2_t060.npy PASS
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

ALL PASS   wall 248 s
LIBRARY ALL PASS
A0 b 16 0.0
A0 b 18 0.0
A0 b 20 0.0
BOND 16 H(8,0) head 9 tail 8
BOND 18 H(9,0) head 10 tail 9
BOND 20 H(10,0) head 11 tail 10
SETTLE clean ground E -1138.056800749073 set [] index 0 zero 1 labels none PASS
SETTLE clean X0 E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE clean P3 E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
NOTILT ground E -1138.056800749073 set [] labels none PASS
NOTILT X0 E -1133.989965055457 set [9, 10, 141, 142] labels none PASS
NOTILT P3 E -1132.725561290245 set [8, 9, 10, 140, 141, 142] labels none PASS
INDEX CHECK index 0/0 zero 1/1 lambda1 0.240024140613/0.240024140613 PASS
CHI SET A0 [8, 9, 10, 140, 141, 142]
CHI SET tilt18 [8, 9, 10, 140, 141, 142]
DSET [8, 9, 10, 140, 141, 142]
CHI A0 MATCH PASS
seed disorder:0 13936653076914140778
seed disorder:49 3160011040615975098
XI0 -0.88957151291280312 0.44243967790314614 -0.77539921194737693
ETA0 0.9751517079030283 -0.78938164072887496 0.66275340439143071
CLIP 678
LETTER0 PASS
LETTER1 clean
RUN clean ground b 16 tilt E -1138.096970928477 set [] index 0 zero 1 lambda1 0.242890440448 angle 136.312389 labels none return E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 angle 45.000000 labels none class No change
RUN clean ground b 18 tilt E -1138.096970928477 set [] index 0 zero 1 lambda1 0.242890440448 angle -136.312389 labels none return E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 angle -45.000000 labels none class No change
RUN clean ground b 20 tilt E -1138.096970928477 set [] index 0 zero 1 lambda1 0.242890440448 angle 136.312389 labels none return E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 angle 45.000000 labels none class No change
RUN clean X0 b 16 tilt E -1135.641966391619 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241347480285 angle 167.490864 labels none return E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 angle 77.611272 labels none class No change
RUN clean X0 b 18 tilt E -1136.138634560220 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237979341005 angle 178.999664 labels none return E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264663 angle 86.858296 labels none class No change
RUN clean X0 b 20 tilt E -1136.138634560220 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237979341005 angle -178.999664 labels none return E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264663 angle -86.858296 labels none class No change
RUN clean P3 b 16 tilt E -1135.641966391619 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241347480290 angle 167.490864 labels H(8,0) -1 return E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241227264662 angle 77.611272 labels none class Sheds
RUN clean P3 b 18 tilt E -1138.096970928477 set [] index 0 zero 1 lambda1 0.242890440448 angle -136.312389 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 angle -45.000000 labels none class Erases to ground
RUN clean P3 b 20 tilt E -1135.641966391619 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241347480290 angle 167.490864 labels H(10,0) -1 return E -1133.989965055457 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241227264662 angle 77.611272 labels none class Sheds
ROW END clean
LETTER1 draw 0
SETTLE draw 0 ground E -1139.032035540142 set [] index 0 zero 1 labels none PASS
SETTLE draw 0 X0 E -1134.958842713257 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 0 P3 E -1133.722241410092 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-0 ground b 16 tilt E -1139.042870521698 set [] index 0 zero 1 lambda1 0.241816812296 angle 136.046437 labels none return E -1139.032035540142 set [] index 0 zero 1 lambda1 0.241594350830 angle 44.127537 labels none class No change
RUN draw-0 ground b 18 tilt E -1139.047171521960 set [] index 0 zero 1 lambda1 0.241668686792 angle -135.525181 labels none return E -1139.032035540142 set [] index 0 zero 1 lambda1 0.241594350830 angle -44.804771 labels none class No change
RUN draw-0 ground b 20 tilt E -1139.130763363498 set [] index 0 zero 1 lambda1 0.241851243315 angle 137.924205 labels none return E -1139.032035540142 set [] index 0 zero 1 lambda1 0.241594350830 angle 45.524288 labels none class No change
RUN draw-0 X0 b 16 tilt E -1136.641253535995 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240063634107 angle 167.981997 labels none return E -1134.958842713257 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239584349080 angle 77.142199 labels none class No change
RUN draw-0 X0 b 18 tilt E -1137.132046438179 set [10, 142] index 0 zero 1 lambda1 0.232940475386 angle -179.692191 labels H(9,0) +1 return E -1139.032035540142 set [] index 0 zero 1 lambda1 0.241594350830 angle -44.804771 labels H(10,0) -1 class Erases to ground
RUN draw-0 X0 b 20 tilt E -1137.162274668363 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.233144863713 angle -179.955555 labels none return E -1134.958842713257 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239584349080 angle -86.518746 labels none class No change
RUN draw-0 P3 b 16 tilt E -1136.641253535995 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240063634106 angle 167.981997 labels H(8,0) -1 return E -1134.958842713257 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239584349080 angle 77.142199 labels none class Sheds
RUN draw-0 P3 b 18 tilt E -1137.080045364780 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239656735347 angle 176.065404 labels H(10,0) -1 return E -1135.082877411737 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239108538840 angle 84.207743 labels none class Sheds
RUN draw-0 P3 b 20 tilt E -1136.722537832342 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239823390850 angle 166.863832 labels H(10,0) -1 return E -1135.082877411737 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239108538840 angle 76.072728 labels none class Sheds
ROW END draw-0
LETTER1 draw 1
SETTLE draw 1 ground E -1143.729229320901 set [] index 0 zero 1 labels none PASS
SETTLE draw 1 X0 E -1139.650907155488 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 1 P3 E -1138.355202547399 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-1 ground b 16 tilt E -1143.689721508153 set [] index 0 zero 1 lambda1 0.239987585213 angle 134.633693 labels none return E -1143.729229320901 set [] index 0 zero 1 lambda1 0.240316513785 angle 43.529834 labels none class No change
RUN draw-1 ground b 18 tilt E -1143.788031984629 set [] index 0 zero 1 lambda1 0.239971019169 angle -137.269540 labels none return E -1143.729229320901 set [] index 0 zero 1 lambda1 0.240316513786 angle -44.716932 labels none class No change
RUN draw-1 ground b 20 tilt E -1143.723954621287 set [] index 0 zero 1 lambda1 0.240095643403 angle 135.223853 labels none return E -1143.729229320901 set [] index 0 zero 1 lambda1 0.240316513785 angle 44.292807 labels none class No change
RUN draw-1 X0 b 16 tilt E -1141.259289226389 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240106071605 angle 167.035069 labels none return E -1139.650907155488 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239305753575 angle 76.968824 labels none class No change
RUN draw-1 X0 b 18 tilt E -1141.855801516526 set [10, 142] index 0 zero 1 lambda1 0.195478669029 angle -177.515476 labels H(9,0) +1 return E -1143.729229320901 set [] index 0 zero 1 lambda1 0.240316513785 angle -44.716932 labels H(10,0) -1 class Erases to ground
RUN draw-1 X0 b 20 tilt E -1141.752432139332 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237910656211 angle -178.439359 labels none return E -1139.650907155488 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239305753576 angle -87.893521 labels none class No change
RUN draw-1 P3 b 16 tilt E -1141.259289226389 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240106071607 angle 167.035069 labels H(8,0) -1 return E -1139.650907155488 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239305753575 angle 76.968824 labels none class Sheds
RUN draw-1 P3 b 18 tilt E -1141.743065565416 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.236248154835 angle 177.919058 labels H(10,0) -1 return E -1139.641932373765 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238864053870 angle 83.635577 labels none class Sheds
RUN draw-1 P3 b 20 tilt E -1141.237262666377 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238609941903 angle 166.805815 labels H(10,0) -1 return E -1139.641932373765 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238864053870 angle 77.808079 labels none class Sheds
ROW END draw-1
LETTER1 draw 2
SETTLE draw 2 ground E -1140.006950635848 set [] index 0 zero 1 labels none PASS
SETTLE draw 2 X0 E -1136.060163624332 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 2 P3 E -1134.706501631955 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-2 ground b 16 tilt E -1140.139405544559 set [] index 0 zero 1 lambda1 0.240588541364 angle 138.306655 labels none return E -1140.006950635848 set [] index 0 zero 1 lambda1 0.240919937024 angle 46.600927 labels none class No change
RUN draw-2 ground b 18 tilt E -1140.016421057047 set [] index 0 zero 1 lambda1 0.240408765800 angle -133.124677 labels none return E -1140.006950635848 set [] index 0 zero 1 lambda1 0.240919937018 angle -47.080520 labels none class No change
RUN draw-2 ground b 20 tilt E -1140.083906711847 set [] index 0 zero 1 lambda1 0.240436575963 angle 138.336179 labels none return E -1140.006950635848 set [] index 0 zero 1 lambda1 0.240919937024 angle 44.332403 labels none class No change
RUN draw-2 X0 b 16 tilt E -1137.652712013738 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239390042028 angle 166.522614 labels none return E -1136.060163624332 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238601811806 angle 76.363404 labels none class No change
RUN draw-2 X0 b 18 tilt E -1138.018521113864 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235434516124 angle 178.075554 labels none return E -1136.060163624332 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238601811806 angle 91.270228 labels none class No change
RUN draw-2 X0 b 20 tilt E -1138.309270184589 set [9, 141] index 0 zero 1 lambda1 0.233223973020 angle 178.983970 labels H(10,0) -1 return E -1140.006950635848 set [] index 0 zero 1 lambda1 0.240919937018 angle 44.332403 labels H(9,0) +1 class Erases to ground
RUN draw-2 P3 b 16 tilt E -1137.652712013737 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239390042038 angle 166.522614 labels H(8,0) -1 return E -1136.060163624332 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238601811806 angle 76.363404 labels none class Sheds
RUN draw-2 P3 b 18 tilt E -1140.016421057047 set [] index 0 zero 1 lambda1 0.240408765800 angle -133.124677 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1140.006950635848 set [] index 0 zero 1 lambda1 0.240919937018 angle -47.080520 labels none class Erases to ground
RUN draw-2 P3 b 20 tilt E -1137.664072712970 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239647489528 angle 167.333443 labels H(10,0) -1 return E -1136.034038820854 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238646209029 angle 74.639514 labels none class Sheds
ROW END draw-2
LETTER1 draw 3
SETTLE draw 3 ground E -1147.653438521816 set [] index 0 zero 1 labels none PASS
SETTLE draw 3 X0 E -1143.631239175349 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 3 P3 E -1142.209943272479 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-3 ground b 16 tilt E -1147.766538719695 set [] index 0 zero 1 lambda1 0.241614572957 angle 138.324146 labels none return E -1147.653438521816 set [] index 0 zero 1 lambda1 0.241881499775 angle 45.623061 labels none class No change
RUN draw-3 ground b 18 tilt E -1147.626644341457 set [] index 0 zero 1 lambda1 0.241577206287 angle -132.370792 labels none return E -1147.653438521816 set [] index 0 zero 1 lambda1 0.241881499773 angle -46.235698 labels none class No change
RUN draw-3 ground b 20 tilt E -1147.776499089100 set [] index 0 zero 1 lambda1 0.241540710348 angle 138.336499 labels none return E -1147.653438521816 set [] index 0 zero 1 lambda1 0.241881499776 angle 46.103709 labels none class No change
RUN draw-3 X0 b 16 tilt E -1145.265222489636 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240131839919 angle 166.574400 labels none return E -1143.631239175349 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240034817331 angle 74.957655 labels none class No change
RUN draw-3 X0 b 18 tilt E -1145.665145523084 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238223819669 angle 178.585911 labels none return E -1143.631239175349 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240034817331 angle 93.320379 labels none class No change
RUN draw-3 X0 b 20 tilt E -1145.897346145404 set [9, 141] index 0 zero 1 lambda1 0.225703200246 angle 178.190855 labels H(10,0) -1 return E -1147.653438521816 set [] index 0 zero 1 lambda1 0.241881499774 angle 46.103709 labels H(9,0) +1 class Erases to ground
RUN draw-3 P3 b 16 tilt E -1145.265222489636 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240131839922 angle 166.574401 labels H(8,0) -1 return E -1143.631239175349 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240034817331 angle 74.957655 labels none class Sheds
RUN draw-3 P3 b 18 tilt E -1145.665145523084 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238223819697 angle 178.585911 labels H(8,0) -1 return E -1143.631239175349 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240034817331 angle 93.320379 labels none class Sheds
RUN draw-3 P3 b 20 tilt E -1145.188008131046 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241104647233 angle 167.311311 labels H(10,0) -1 return E -1143.531883000248 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240475125034 angle 76.216585 labels none class Sheds
ROW END draw-3
LETTER1 draw 4
SETTLE draw 4 ground E -1138.406078305797 set [] index 0 zero 1 labels none PASS
SETTLE draw 4 X0 E -1134.546479043212 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 4 P3 E -1133.260424300840 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-4 ground b 16 tilt E -1138.432878337137 set [] index 0 zero 1 lambda1 0.240745229556 angle 136.269031 labels none return E -1138.406078305797 set [] index 0 zero 1 lambda1 0.241077975590 angle 44.544150 labels none class No change
RUN draw-4 ground b 18 tilt E -1138.417734474048 set [] index 0 zero 1 lambda1 0.240930364566 angle -135.937565 labels none return E -1138.406078305797 set [] index 0 zero 1 lambda1 0.241077975590 angle -44.267517 labels none class No change
RUN draw-4 ground b 20 tilt E -1138.428575822301 set [] index 0 zero 1 lambda1 0.240778511101 angle 135.058563 labels none return E -1138.406078305797 set [] index 0 zero 1 lambda1 0.241077975589 angle 45.661603 labels none class No change
RUN draw-4 X0 b 16 tilt E -1136.111852840805 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239689898308 angle 167.015228 labels none return E -1134.546479043212 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239019070658 angle 76.091737 labels none class No change
RUN draw-4 X0 b 18 tilt E -1136.547442166264 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237563020289 angle 178.027338 labels none return E -1134.546479043212 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239019070657 angle 85.614589 labels none class No change
RUN draw-4 X0 b 20 tilt E -1136.596381879577 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.232468617988 angle -179.581198 labels none return E -1134.546479043212 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239019070658 angle -87.439707 labels none class No change
RUN draw-4 P3 b 16 tilt E -1136.111852840805 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239689898311 angle 167.015228 labels H(8,0) -1 return E -1134.546479043212 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239019070658 angle 76.091737 labels none class Sheds
RUN draw-4 P3 b 18 tilt E -1136.466033814208 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239126172476 angle 177.776120 labels H(10,0) -1 return E -1134.443674451909 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239126040757 angle 86.665260 labels none class Sheds
RUN draw-4 P3 b 20 tilt E -1136.051559514720 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239668910222 angle 167.558743 labels H(10,0) -1 return E -1134.443674451909 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239126040757 angle 79.695717 labels none class Sheds
ROW END draw-4
LETTER1 draw 5
SETTLE draw 5 ground E -1137.541397531683 set [] index 0 zero 1 labels none PASS
SETTLE draw 5 X0 E -1133.514335023961 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 5 P3 E -1132.255428356748 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-5 ground b 16 tilt E -1137.496835422503 set [] index 0 zero 1 lambda1 0.241010129420 angle 134.603579 labels none return E -1137.541397531682 set [] index 0 zero 1 lambda1 0.240517295859 angle 43.425364 labels none class No change
RUN draw-5 ground b 18 tilt E -1137.564959072904 set [] index 0 zero 1 lambda1 0.241060990640 angle -138.789217 labels none return E -1137.541397531682 set [] index 0 zero 1 lambda1 0.240517295859 angle -41.781186 labels none class No change
RUN draw-5 ground b 20 tilt E -1137.546723046077 set [] index 0 zero 1 lambda1 0.240932355806 angle 134.850329 labels none return E -1137.541397531682 set [] index 0 zero 1 lambda1 0.240517295858 angle 45.098699 labels none class No change
RUN draw-5 X0 b 16 tilt E -1135.172253639282 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238994027942 angle 167.500098 labels none return E -1133.514335023961 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238244564405 angle 77.922403 labels none class No change
RUN draw-5 X0 b 18 tilt E -1135.731468720277 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237610116492 angle 178.645653 labels none return E -1133.514335023962 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238244564404 angle 79.837253 labels none class No change
RUN draw-5 X0 b 20 tilt E -1135.475677591070 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239495244971 angle -175.136817 labels none return E -1133.514335023961 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238244564406 angle -84.320211 labels none class No change
RUN draw-5 P3 b 16 tilt E -1135.172253639282 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238994027940 angle 167.500098 labels H(8,0) -1 return E -1133.514335023961 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238244564405 angle 77.922403 labels none class Sheds
RUN draw-5 P3 b 18 tilt E -1137.564959072904 set [] index 0 zero 1 lambda1 0.241060990640 angle -138.789217 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1137.541397531682 set [] index 0 zero 1 lambda1 0.240517295859 angle -41.781186 labels none class Erases to ground
RUN draw-5 P3 b 20 tilt E -1135.063619503353 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239003100529 angle 169.185228 labels H(10,0) -1 return E -1133.321948595844 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238304549098 angle 81.265792 labels none class Sheds
ROW END draw-5
LETTER1 draw 6
SETTLE draw 6 ground E -1141.699494509138 set [] index 0 zero 1 labels none PASS
SETTLE draw 6 X0 E -1137.428609445526 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 6 P3 E -1136.094963837873 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-6 ground b 16 tilt E -1141.783452931979 set [] index 0 zero 1 lambda1 0.241269568335 angle 135.794806 labels none return E -1141.699494509137 set [] index 0 zero 1 lambda1 0.241534962784 angle 47.332418 labels none class No change
RUN draw-6 ground b 18 tilt E -1141.731189167891 set [] index 0 zero 1 lambda1 0.241262871305 angle -135.695554 labels none return E -1141.699494509137 set [] index 0 zero 1 lambda1 0.241534962785 angle -45.257337 labels none class No change
RUN draw-6 ground b 20 tilt E -1141.623387979694 set [] index 0 zero 1 lambda1 0.241239633248 angle 136.271458 labels none return E -1141.699494509137 set [] index 0 zero 1 lambda1 0.241534962783 angle 40.725785 labels none class No change
RUN draw-6 X0 b 16 tilt E -1139.033393126293 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240083961451 angle 166.337509 labels none return E -1137.428609445526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240459452684 angle 79.034767 labels none class No change
RUN draw-6 X0 b 18 tilt E -1139.519556290546 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237379866395 angle 177.753931 labels none return E -1137.428609445526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240459452684 angle 85.820550 labels none class No change
RUN draw-6 X0 b 20 tilt E -1139.698808947595 set [9, 141] index 0 zero 1 lambda1 0.239902592518 angle 179.652256 labels H(10,0) -1 return E -1141.699494509137 set [] index 0 zero 1 lambda1 0.241534962784 angle 40.725785 labels H(9,0) +1 class Erases to ground
RUN draw-6 P3 b 16 tilt E -1139.033393126293 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240083961454 angle 166.337509 labels H(8,0) -1 return E -1137.428609445526 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240459452684 angle 79.034767 labels none class Sheds
RUN draw-6 P3 b 18 tilt E -1139.781922894711 set [8, 140] index 0 zero 1 lambda1 0.239722849438 angle -179.997584 labels H(9,0) +1, H(10,0) -1 return E -1141.699494509137 set [] index 0 zero 1 lambda1 0.241534962784 angle -45.257337 labels H(8,0) -1 class Erases to ground
RUN draw-6 P3 b 20 tilt E -1139.148586305824 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240486233536 angle 166.734937 labels H(10,0) -1 return E -1137.540837320697 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240624229845 angle 72.133813 labels none class Sheds
ROW END draw-6
LETTER1 draw 7
SETTLE draw 7 ground E -1137.080243095430 set [] index 0 zero 1 labels none PASS
SETTLE draw 7 X0 E -1132.959382910532 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 7 P3 E -1131.685190225738 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-7 ground b 16 tilt E -1137.177857716872 set [] index 0 zero 1 lambda1 0.239611233306 angle 139.434925 labels none return E -1137.080243095430 set [] index 0 zero 1 lambda1 0.239167836255 angle 43.840142 labels none class No change
RUN draw-7 ground b 18 tilt E -1137.103219848832 set [] index 0 zero 1 lambda1 0.239503068103 angle -135.802638 labels none return E -1137.080243095430 set [] index 0 zero 1 lambda1 0.239167836256 angle -44.876504 labels none class No change
RUN draw-7 ground b 20 tilt E -1137.078625695834 set [] index 0 zero 1 lambda1 0.239694243236 angle 135.604259 labels none return E -1137.080243095430 set [] index 0 zero 1 lambda1 0.239167836255 angle 44.169469 labels none class No change
RUN draw-7 X0 b 16 tilt E -1134.689515883390 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238031454298 angle 168.471413 labels none return E -1132.959382910532 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237231925145 angle 74.218139 labels none class No change
RUN draw-7 X0 b 18 tilt E -1135.163621837188 set [10, 142] index 0 zero 1 lambda1 0.237043361978 angle -179.914954 labels H(9,0) +1 return E -1137.080243095430 set [] index 0 zero 1 lambda1 0.239167836255 angle -44.876504 labels H(10,0) -1 class Erases to ground
RUN draw-7 X0 b 20 tilt E -1135.074658725737 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236054180875 angle -179.890124 labels none return E -1132.959382910532 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237231925145 angle -87.076684 labels none class No change
RUN draw-7 P3 b 16 tilt E -1134.689515883390 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238031454297 angle 168.471414 labels H(8,0) -1 return E -1132.959382910532 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237231925145 angle 74.218139 labels none class Sheds
RUN draw-7 P3 b 18 tilt E -1135.101713858905 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239087749065 angle 178.978672 labels H(10,0) -1 return E -1132.928523001018 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237717165804 angle 88.683328 labels none class Sheds
RUN draw-7 P3 b 20 tilt E -1134.531419210309 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238182985623 angle 167.356626 labels H(10,0) -1 return E -1132.928523001018 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237717165804 angle 77.398824 labels none class Sheds
ROW END draw-7
LETTER1 draw 8
SETTLE draw 8 ground E -1139.432980265737 set [] index 0 zero 1 labels none PASS
SETTLE draw 8 X0 E -1135.402041179903 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 8 P3 E -1133.902931749523 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-8 ground b 16 tilt E -1139.481534072459 set [] index 0 zero 1 lambda1 0.239688065443 angle 137.547544 labels none return E -1139.432980265737 set [] index 0 zero 1 lambda1 0.239623970425 angle 44.021388 labels none class No change
RUN draw-8 ground b 18 tilt E -1139.454883607277 set [] index 0 zero 1 lambda1 0.239594568111 angle -133.695774 labels none return E -1139.432980265737 set [] index 0 zero 1 lambda1 0.239623970425 angle -46.975818 labels none class No change
RUN draw-8 ground b 20 tilt E -1139.501910041444 set [] index 0 zero 1 lambda1 0.239658421040 angle 138.097924 labels none return E -1139.432980265737 set [] index 0 zero 1 lambda1 0.239623970425 angle 44.235251 labels none class No change
RUN draw-8 X0 b 16 tilt E -1136.961438398562 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238664307462 angle 165.808116 labels none return E -1135.402041179903 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238451394750 angle 73.066677 labels none class No change
RUN draw-8 X0 b 18 tilt E -1137.413087829705 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239213952160 angle 177.558599 labels none return E -1135.402041179903 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238451394750 angle 90.842872 labels none class No change
RUN draw-8 X0 b 20 tilt E -1137.658765770418 set [9, 141] index 0 zero 1 lambda1 0.235966752273 angle 179.188683 labels H(10,0) -1 return E -1139.432980265737 set [] index 0 zero 1 lambda1 0.239623970425 angle 44.235251 labels H(9,0) +1 class Erases to ground
RUN draw-8 P3 b 16 tilt E -1136.961438398562 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238664307464 angle 165.808116 labels H(8,0) -1 return E -1135.402041179903 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238451394750 angle 73.066677 labels none class Sheds
RUN draw-8 P3 b 18 tilt E -1137.338216772288 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239098078687 angle 178.082323 labels H(10,0) -1 return E -1135.295726661817 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238189094401 angle 91.773759 labels none class Sheds
RUN draw-8 P3 b 20 tilt E -1136.913506176000 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238524909605 angle 166.858034 labels H(10,0) -1 return E -1135.295726661817 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238189094401 angle 74.049312 labels none class Sheds
ROW END draw-8
LETTER1 draw 9
SETTLE draw 9 ground E -1139.330551952582 set [] index 0 zero 1 labels none PASS
SETTLE draw 9 X0 E -1135.119572353495 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 9 P3 E -1133.905745054879 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-9 ground b 16 tilt E -1139.290886542707 set [] index 0 zero 1 lambda1 0.241751407661 angle 136.104328 labels none return E -1139.330551952582 set [] index 0 zero 1 lambda1 0.242011636319 angle 42.144557 labels none class No change
RUN draw-9 ground b 18 tilt E -1139.380357132185 set [] index 0 zero 1 lambda1 0.241555209290 angle -136.266596 labels none return E -1139.330551952582 set [] index 0 zero 1 lambda1 0.242011636319 angle -45.446285 labels none class No change
RUN draw-9 ground b 20 tilt E -1139.377068497629 set [] index 0 zero 1 lambda1 0.241821051684 angle 134.702673 labels none return E -1139.330551952582 set [] index 0 zero 1 lambda1 0.242011636320 angle 46.959892 labels none class No change
RUN draw-9 X0 b 16 tilt E -1136.777381608656 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239769556888 angle 168.294750 labels none return E -1135.119572353495 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239805562473 angle 75.444198 labels none class No change
RUN draw-9 X0 b 18 tilt E -1137.405480453498 set [10, 142] index 0 zero 1 lambda1 0.233183298381 angle -177.707108 labels H(9,0) +1 return E -1139.330551952582 set [] index 0 zero 1 lambda1 0.242011636320 angle -45.446285 labels H(10,0) -1 class Erases to ground
RUN draw-9 X0 b 20 tilt E -1137.300788559574 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239575008877 angle -179.947806 labels none return E -1135.119572353495 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239805562468 angle -93.534371 labels none class No change
RUN draw-9 P3 b 16 tilt E -1136.777381608656 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239769556900 angle 168.294750 labels H(8,0) -1 return E -1135.119572353495 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239805562473 angle 75.444198 labels none class Sheds
RUN draw-9 P3 b 18 tilt E -1137.341549930654 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240375099177 angle 176.439800 labels H(10,0) -1 return E -1135.333470088598 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240602292416 angle 83.790033 labels none class Sheds
RUN draw-9 P3 b 20 tilt E -1136.843878029609 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240969237442 angle 164.853870 labels H(10,0) -1 return E -1135.333470088598 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240602292416 angle 78.476874 labels none class Sheds
ROW END draw-9
LETTER1 draw 10
SETTLE draw 10 ground E -1140.990324654106 set [] index 0 zero 1 labels none PASS
SETTLE draw 10 X0 E -1137.103224818981 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 10 P3 E -1135.662344914937 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-10 ground b 16 tilt E -1141.028634038533 set [] index 0 zero 1 lambda1 0.241717602762 angle 136.377101 labels none return E -1140.990324654106 set [] index 0 zero 1 lambda1 0.241865151959 angle 44.831537 labels none class No change
RUN draw-10 ground b 18 tilt E -1141.047124171189 set [] index 0 zero 1 lambda1 0.241750877652 angle -136.118040 labels none return E -1140.990324654106 set [] index 0 zero 1 lambda1 0.241865151960 angle -45.883482 labels none class No change
RUN draw-10 ground b 20 tilt E -1141.044949483281 set [] index 0 zero 1 lambda1 0.241862673356 angle 135.891089 labels none return E -1140.990324654106 set [] index 0 zero 1 lambda1 0.241865151959 angle 46.057125 labels none class No change
RUN draw-10 X0 b 16 tilt E -1138.685579807699 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240797503771 angle 165.942007 labels none return E -1137.103224818981 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240500577852 angle 75.518765 labels none class No change
RUN draw-10 X0 b 18 tilt E -1139.203336183340 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238002259404 angle 178.511610 labels none return E -1137.103224818981 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240500577852 angle 86.850077 labels none class No change
RUN draw-10 X0 b 20 tilt E -1139.132503984274 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238185747569 angle -177.600706 labels none return E -1137.103224818981 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240500577850 angle -86.505866 labels none class No change
RUN draw-10 P3 b 16 tilt E -1138.685579807699 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240797503771 angle 165.942007 labels H(8,0) -1 return E -1137.103224818981 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240500577852 angle 75.518765 labels none class Sheds
RUN draw-10 P3 b 18 tilt E -1141.047124171189 set [] index 0 zero 1 lambda1 0.241750877652 angle -136.118040 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1140.990324654107 set [] index 0 zero 1 lambda1 0.241865151960 angle -45.883482 labels none class Erases to ground
RUN draw-10 P3 b 20 tilt E -1138.445992349458 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240616257133 angle 168.493624 labels H(10,0) -1 return E -1136.775349108153 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240279056318 angle 80.293296 labels none class Sheds
ROW END draw-10
LETTER1 draw 11
SETTLE draw 11 ground E -1139.758766676112 set [] index 0 zero 1 labels none PASS
SETTLE draw 11 X0 E -1135.800083396549 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 11 P3 E -1134.469970887205 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-11 ground b 16 tilt E -1139.812148201742 set [] index 0 zero 1 lambda1 0.240936789938 angle 137.094918 labels none return E -1139.758766676112 set [] index 0 zero 1 lambda1 0.241012904269 angle 44.641067 labels none class No change
RUN draw-11 ground b 18 tilt E -1139.831830583162 set [] index 0 zero 1 lambda1 0.240933074668 angle -135.886372 labels none return E -1139.758766676112 set [] index 0 zero 1 lambda1 0.241012904269 angle -46.887336 labels none class No change
RUN draw-11 ground b 20 tilt E -1139.803465094938 set [] index 0 zero 1 lambda1 0.240946812261 angle 134.519011 labels none return E -1139.758766676112 set [] index 0 zero 1 lambda1 0.241012904269 angle 47.130521 labels none class No change
RUN draw-11 X0 b 16 tilt E -1137.445297154677 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239983157897 angle 167.221801 labels none return E -1135.800083396549 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239633620615 angle 75.859722 labels none class No change
RUN draw-11 X0 b 18 tilt E -1137.950903042004 set [10, 142] index 0 zero 1 lambda1 0.229671742664 angle -178.778228 labels H(9,0) +1 return E -1139.758766676112 set [] index 0 zero 1 lambda1 0.241012904269 angle -46.887336 labels H(10,0) -1 class Erases to ground
RUN draw-11 X0 b 20 tilt E -1137.900257548062 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238113404676 angle -179.069517 labels none return E -1135.800083396549 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239633620605 angle -92.489629 labels none class No change
RUN draw-11 P3 b 16 tilt E -1137.445297154677 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239983157910 angle 167.221801 labels H(8,0) -1 return E -1135.800083396549 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239633620615 angle 75.859722 labels none class Sheds
RUN draw-11 P3 b 18 tilt E -1137.770381016141 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238145089517 angle 177.540794 labels H(10,0) -1 return E -1135.733958653248 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239669415359 angle 87.838375 labels none class Sheds
RUN draw-11 P3 b 20 tilt E -1137.299499999880 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240034041031 angle 166.295968 labels H(10,0) -1 return E -1135.733958653248 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239669415359 angle 80.759577 labels none class Sheds
ROW END draw-11
LETTER1 draw 12
SETTLE draw 12 ground E -1129.738069546773 set [] index 0 zero 1 labels none PASS
SETTLE draw 12 X0 E -1125.882372336137 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 12 P3 E -1124.517762834428 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-12 ground b 16 tilt E -1129.768024760542 set [] index 0 zero 1 lambda1 0.238891736384 angle 135.719457 labels none return E -1129.738069546773 set [] index 0 zero 1 lambda1 0.239106513827 angle 45.232093 labels none class No change
RUN draw-12 ground b 18 tilt E -1129.801464932243 set [] index 0 zero 1 lambda1 0.238717442958 angle -136.303259 labels none return E -1129.738069546773 set [] index 0 zero 1 lambda1 0.239106513828 angle -45.957815 labels none class No change
RUN draw-12 ground b 20 tilt E -1129.880090807730 set [] index 0 zero 1 lambda1 0.238743231201 angle 139.264406 labels none return E -1129.738069546773 set [] index 0 zero 1 lambda1 0.239106513826 angle 45.721669 labels none class No change
RUN draw-12 X0 b 16 tilt E -1127.423780918416 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237206266010 angle 166.091628 labels none return E -1125.882372336137 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237440964495 angle 76.594597 labels none class No change
RUN draw-12 X0 b 18 tilt E -1127.954010044401 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.234072508544 angle 177.318473 labels none return E -1125.882372336137 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237440964494 angle 86.394719 labels none class No change
RUN draw-12 X0 b 20 tilt E -1128.021088291703 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235891128767 angle -177.465342 labels none return E -1125.882372336137 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237440964496 angle -83.501437 labels none class No change
RUN draw-12 P3 b 16 tilt E -1127.423780918416 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237206266013 angle 166.091628 labels H(8,0) -1 return E -1125.882372336137 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237440964495 angle 76.594597 labels none class Sheds
RUN draw-12 P3 b 18 tilt E -1127.824224226935 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238129496945 angle 179.799986 labels H(10,0) -1 return E -1125.604803362407 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237862347024 angle 90.145095 labels none class Sheds
RUN draw-12 P3 b 20 tilt E -1127.420911897975 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238925806057 angle 169.845681 labels H(10,0) -1 return E -1125.604803362407 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237862347023 angle 78.247265 labels none class Sheds
ROW END draw-12
LETTER1 draw 13
SETTLE draw 13 ground E -1134.611208880582 set [] index 0 zero 1 labels none PASS
SETTLE draw 13 X0 E -1130.476349104128 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 13 P3 E -1129.121415199388 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-13 ground b 16 tilt E -1134.679217348787 set [] index 0 zero 1 lambda1 0.241665708904 angle 137.016201 labels none return E -1134.611208880582 set [] index 0 zero 1 lambda1 0.241970478254 angle 45.395696 labels none class No change
RUN draw-13 ground b 18 tilt E -1134.577382748749 set [] index 0 zero 1 lambda1 0.241807045579 angle -133.456033 labels none return E -1134.611208880582 set [] index 0 zero 1 lambda1 0.241970478255 angle -44.917762 labels none class No change
RUN draw-13 ground b 20 tilt E -1134.736290423868 set [] index 0 zero 1 lambda1 0.241565986715 angle 139.511859 labels none return E -1134.611208880582 set [] index 0 zero 1 lambda1 0.241970478252 angle 44.662181 labels none class No change
RUN draw-13 X0 b 16 tilt E -1132.097512386632 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240454607326 angle 166.728468 labels none return E -1130.476349104128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240434050015 angle 76.479656 labels none class No change
RUN draw-13 X0 b 18 tilt E -1132.508005117909 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239652776891 angle 177.043337 labels none return E -1130.476349104128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240434050013 angle 89.707841 labels none class No change
RUN draw-13 X0 b 20 tilt E -1132.821906170255 set [9, 141] index 0 zero 1 lambda1 0.232276151634 angle 179.147807 labels H(10,0) -1 return E -1134.611208880582 set [] index 0 zero 1 lambda1 0.241970478255 angle 44.662181 labels H(9,0) +1 class Erases to ground
RUN draw-13 P3 b 16 tilt E -1132.097512386632 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240454607325 angle 166.728468 labels H(8,0) -1 return E -1130.476349104128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240434050015 angle 76.479656 labels none class Sheds
RUN draw-13 P3 b 18 tilt E -1132.508005117909 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239652776896 angle 177.043337 labels H(8,0) -1 return E -1130.476349104128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240434050013 angle 89.707841 labels none class Sheds
RUN draw-13 P3 b 20 tilt E -1132.224608035404 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240743593095 angle 167.892877 labels H(10,0) -1 return E -1130.487069914930 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240796359100 angle 73.901070 labels none class Sheds
ROW END draw-13
LETTER1 draw 14
SETTLE draw 14 ground E -1137.146382987456 set [] index 0 zero 1 labels none PASS
SETTLE draw 14 X0 E -1133.110956887469 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 14 P3 E -1131.864424941861 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-14 ground b 16 tilt E -1137.124392505339 set [] index 0 zero 1 lambda1 0.240349207158 angle 136.296903 labels none return E -1137.146382987456 set [] index 0 zero 1 lambda1 0.239945860299 angle 42.622369 labels none class No change
RUN draw-14 ground b 18 tilt E -1137.211708650970 set [] index 0 zero 1 lambda1 0.240205871179 angle -136.071651 labels none return E -1137.146382987456 set [] index 0 zero 1 lambda1 0.239945860299 angle -46.369357 labels none class No change
RUN draw-14 ground b 20 tilt E -1137.203924746985 set [] index 0 zero 1 lambda1 0.240362833774 angle 135.284501 labels none return E -1137.146382987456 set [] index 0 zero 1 lambda1 0.239945860299 angle 46.888388 labels none class No change
RUN draw-14 X0 b 16 tilt E -1134.744880792434 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239046657178 angle 167.999723 labels none return E -1133.110956887469 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238471416416 angle 74.802852 labels none class No change
RUN draw-14 X0 b 18 tilt E -1137.211708650970 set [] index 0 zero 1 lambda1 0.240205871179 angle -136.071651 labels H(9,0) +1, H(10,0) -1 return E -1137.146382987456 set [] index 0 zero 1 lambda1 0.239945860299 angle -46.369357 labels none class Erases to ground
RUN draw-14 X0 b 20 tilt E -1137.203924746985 set [] index 0 zero 1 lambda1 0.240362833774 angle 135.284501 labels H(9,0) +1, H(10,0) -1 return E -1137.146382987456 set [] index 0 zero 1 lambda1 0.239945860299 angle 46.888388 labels none class Erases to ground
RUN draw-14 P3 b 16 tilt E -1134.744880792434 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239046657178 angle 167.999723 labels H(8,0) -1 return E -1133.110956887469 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238471416416 angle 74.802852 labels none class Sheds
RUN draw-14 P3 b 18 tilt E -1135.138257082453 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239708169863 angle 175.352303 labels H(10,0) -1 return E -1133.214648105055 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237919568423 angle 85.674074 labels none class Sheds
RUN draw-14 P3 b 20 tilt E -1134.706777480748 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238635493672 angle 165.236115 labels H(10,0) -1 return E -1133.214648105056 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237919568423 angle 78.692913 labels none class Sheds
ROW END draw-14
LETTER1 draw 15
SETTLE draw 15 ground E -1140.505298330722 set [] index 0 zero 1 labels none PASS
SETTLE draw 15 X0 E -1136.571454075164 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 15 P3 E -1135.285751482184 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-15 ground b 16 tilt E -1140.600269214670 set [] index 0 zero 1 lambda1 0.241797148626 angle 137.374059 labels none return E -1140.505298330722 set [] index 0 zero 1 lambda1 0.241950815229 angle 46.020814 labels none class No change
RUN draw-15 ground b 18 tilt E -1140.540873747345 set [] index 0 zero 1 lambda1 0.241842388502 angle -135.416834 labels none return E -1140.505298330722 set [] index 0 zero 1 lambda1 0.241950815230 angle -45.827494 labels none class No change
RUN draw-15 ground b 20 tilt E -1140.563583746753 set [] index 0 zero 1 lambda1 0.241861544081 angle 136.184927 labels none return E -1140.505298330722 set [] index 0 zero 1 lambda1 0.241950815230 angle 45.870086 labels none class No change
RUN draw-15 X0 b 16 tilt E -1138.229771188794 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240925768226 angle 167.175743 labels none return E -1136.571454075165 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240659572896 angle 78.120288 labels none class No change
RUN draw-15 X0 b 18 tilt E -1138.626019365668 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239752807691 angle 178.069647 labels none return E -1136.571454075164 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240659572896 angle 87.618919 labels none class No change
RUN draw-15 X0 b 20 tilt E -1138.678193733085 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239387268734 angle -178.215056 labels none return E -1136.571454075165 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240659572896 angle -87.580455 labels none class No change
RUN draw-15 P3 b 16 tilt E -1138.229771188793 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240925768226 angle 167.175743 labels H(8,0) -1 return E -1136.571454075165 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240659572896 angle 78.120288 labels none class Sheds
RUN draw-15 P3 b 18 tilt E -1138.626019365668 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239752807729 angle 178.069647 labels H(8,0) -1 return E -1136.571454075164 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240659572896 angle 87.618919 labels none class Sheds
RUN draw-15 P3 b 20 tilt E -1138.138631196732 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239777190839 angle 167.971675 labels H(10,0) -1 return E -1136.475695078907 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240471087258 angle 79.016263 labels none class Sheds
ROW END draw-15
LETTER1 draw 16
SETTLE draw 16 ground E -1134.701527678388 set [] index 0 zero 1 labels none PASS
SETTLE draw 16 X0 E -1130.661498191476 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 16 P3 E -1129.424657173654 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-16 ground b 16 tilt E -1134.649073622252 set [] index 0 zero 1 lambda1 0.240375257464 angle 133.324977 labels none return E -1134.701527678388 set [] index 0 zero 1 lambda1 0.240693680886 angle 44.231019 labels none class No change
RUN draw-16 ground b 18 tilt E -1134.779623584565 set [] index 0 zero 1 lambda1 0.240285898143 angle -138.271343 labels none return E -1134.701527678388 set [] index 0 zero 1 lambda1 0.240693680887 angle -44.340065 labels none class No change
RUN draw-16 ground b 20 tilt E -1134.722591618263 set [] index 0 zero 1 lambda1 0.240317408214 angle 137.077840 labels none return E -1134.701527678388 set [] index 0 zero 1 lambda1 0.240693680884 angle 43.433658 labels none class No change
RUN draw-16 X0 b 16 tilt E -1132.220257937715 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239251065478 angle 166.778308 labels none return E -1130.661498191476 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239003714088 angle 79.324998 labels none class No change
RUN draw-16 X0 b 18 tilt E -1132.725738791667 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237600328906 angle 175.842418 labels none return E -1130.661498191476 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239003714087 angle 81.490827 labels none class No change
RUN draw-16 X0 b 20 tilt E -1132.848657608502 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237447541965 angle -177.960312 labels none return E -1130.661498191476 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239003714092 angle -83.264382 labels none class No change
RUN draw-16 P3 b 16 tilt E -1132.220257937715 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239251065479 angle 166.778308 labels H(8,0) -1 return E -1130.661498191476 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239003714088 angle 79.324998 labels none class Sheds
RUN draw-16 P3 b 18 tilt E -1132.725738791667 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237600328920 angle 175.842418 labels H(8,0) -1 return E -1130.661498191476 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239003714087 angle 81.490827 labels none class Sheds
RUN draw-16 P3 b 20 tilt E -1132.434838300003 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240672259154 angle 168.383132 labels H(10,0) -1 return E -1130.689192362303 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239227017222 angle 75.844291 labels none class Sheds
ROW END draw-16
LETTER1 draw 17
SETTLE draw 17 ground E -1140.605565895209 set [] index 0 zero 1 labels none PASS
SETTLE draw 17 X0 E -1136.429921499217 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 17 P3 E -1134.918847441079 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-17 ground b 16 tilt E -1140.619375422081 set [] index 0 zero 1 lambda1 0.241521028024 angle 136.084949 labels none return E -1140.605565895209 set [] index 0 zero 1 lambda1 0.241976389342 angle 44.203452 labels none class No change
RUN draw-17 ground b 18 tilt E -1140.662285487905 set [] index 0 zero 1 lambda1 0.241664645826 angle -134.439859 labels none return E -1140.605565895209 set [] index 0 zero 1 lambda1 0.241976389345 angle -47.687175 labels none class No change
RUN draw-17 ground b 20 tilt E -1140.627236953617 set [] index 0 zero 1 lambda1 0.241705344578 angle 137.879586 labels none return E -1140.605565895209 set [] index 0 zero 1 lambda1 0.241976389341 angle 42.620940 labels none class No change
RUN draw-17 X0 b 16 tilt E -1137.911848323676 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241055868291 angle 164.810057 labels none return E -1136.429921499217 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240324793000 angle 74.104624 labels none class No change
RUN draw-17 X0 b 18 tilt E -1138.448948444729 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239621044131 angle 177.401142 labels none return E -1136.429921499217 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240324793000 angle 89.138614 labels none class No change
RUN draw-17 X0 b 20 tilt E -1138.789489141256 set [9, 141] index 0 zero 1 lambda1 0.239318219708 angle 179.253277 labels H(10,0) -1 return E -1140.605565895209 set [] index 0 zero 1 lambda1 0.241976389345 angle 42.620939 labels H(9,0) +1 class Erases to ground
RUN draw-17 P3 b 16 tilt E -1137.911848323676 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241055868291 angle 164.810057 labels H(8,0) -1 return E -1136.429921499217 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240324793000 angle 74.104624 labels none class Sheds
RUN draw-17 P3 b 18 tilt E -1138.448948444729 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239621044175 angle 177.401142 labels H(8,0) -1 return E -1136.429921499217 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240324793000 angle 89.138614 labels none class Sheds
RUN draw-17 P3 b 20 tilt E -1138.037446809632 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239455761916 angle 166.479499 labels H(10,0) -1 return E -1136.410791473552 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239737299472 angle 72.191048 labels none class Sheds
ROW END draw-17
LETTER1 draw 18
SETTLE draw 18 ground E -1142.173149985116 set [] index 0 zero 1 labels none PASS
SETTLE draw 18 X0 E -1138.177288259123 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 18 P3 E -1136.773504971958 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-18 ground b 16 tilt E -1142.260360925877 set [] index 0 zero 1 lambda1 0.241891914020 angle 137.026646 labels none return E -1142.173149985116 set [] index 0 zero 1 lambda1 0.242342488984 angle 46.189133 labels none class No change
RUN draw-18 ground b 18 tilt E -1142.216440086610 set [] index 0 zero 1 lambda1 0.242052308132 angle -133.792171 labels none return E -1142.173149985116 set [] index 0 zero 1 lambda1 0.242342488978 angle -47.893287 labels none class No change
RUN draw-18 ground b 20 tilt E -1142.284061816025 set [] index 0 zero 1 lambda1 0.241735999310 angle 138.379837 labels none return E -1142.173149985116 set [] index 0 zero 1 lambda1 0.242342488985 angle 45.594259 labels none class No change
RUN draw-18 X0 b 16 tilt E -1139.737331713846 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240638747646 angle 165.893776 labels none return E -1138.177288259123 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239838103141 angle 76.356855 labels none class No change
RUN draw-18 X0 b 18 tilt E -1140.198489642708 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238831817877 angle 178.292899 labels none return E -1138.177288259123 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239838103142 angle 93.847539 labels none class No change
RUN draw-18 X0 b 20 tilt E -1140.496998317175 set [9, 141] index 0 zero 1 lambda1 0.213912108909 angle 176.509829 labels H(10,0) -1 return E -1142.173149985116 set [] index 0 zero 1 lambda1 0.242342488979 angle 45.594258 labels H(9,0) +1 class Erases to ground
RUN draw-18 P3 b 16 tilt E -1139.737331713846 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240638747651 angle 165.893776 labels H(8,0) -1 return E -1138.177288259123 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239838103141 angle 76.356855 labels none class Sheds
RUN draw-18 P3 b 18 tilt E -1140.198489642707 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238831817905 angle 178.292900 labels H(8,0) -1 return E -1138.177288259123 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239838103142 angle 93.847539 labels none class Sheds
RUN draw-18 P3 b 20 tilt E -1139.739830207418 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240559445600 angle 167.191193 labels H(10,0) -1 return E -1138.109571405603 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239818154076 angle 75.328013 labels none class Sheds
ROW END draw-18
LETTER1 draw 19
SETTLE draw 19 ground E -1137.271191008695 set [] index 0 zero 1 labels none PASS
SETTLE draw 19 X0 E -1133.261160671923 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 19 P3 E -1131.947171429972 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-19 ground b 16 tilt E -1137.271320085555 set [] index 0 zero 1 lambda1 0.240336201816 angle 135.809021 labels none return E -1137.271191008695 set [] index 0 zero 1 lambda1 0.240711008748 angle 43.955429 labels none class No change
RUN draw-19 ground b 18 tilt E -1137.324793632797 set [] index 0 zero 1 lambda1 0.240443807439 angle -137.356966 labels none return E -1137.271191008695 set [] index 0 zero 1 lambda1 0.240711008746 angle -44.366229 labels none class No change
RUN draw-19 ground b 20 tilt E -1137.264108547098 set [] index 0 zero 1 lambda1 0.240456504907 angle 134.767458 labels none return E -1137.271191008695 set [] index 0 zero 1 lambda1 0.240711008748 angle 44.702288 labels none class No change
RUN draw-19 X0 b 16 tilt E -1134.853883391881 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240274966852 angle 166.924390 labels none return E -1133.261160671923 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239843662885 angle 76.301337 labels none class No change
RUN draw-19 X0 b 18 tilt E -1135.392915050919 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239779002843 angle 177.534732 labels none return E -1133.261160671923 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239843662885 angle 83.402613 labels none class No change
RUN draw-19 X0 b 20 tilt E -1135.263384563559 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238990835102 angle -176.444224 labels none return E -1133.261160671923 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239843662882 angle -85.318839 labels none class No change
RUN draw-19 P3 b 16 tilt E -1134.853883391882 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240274966851 angle 166.924390 labels H(8,0) -1 return E -1133.261160671923 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239843662885 angle 76.301337 labels none class Sheds
RUN draw-19 P3 b 18 tilt E -1135.392915050919 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239779002846 angle 177.534732 labels H(8,0) -1 return E -1133.261160671923 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239843662885 angle 83.402613 labels none class Sheds
RUN draw-19 P3 b 20 tilt E -1134.771687541353 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238943977755 angle 167.938189 labels H(10,0) -1 return E -1133.126832475459 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239253456352 angle 79.127448 labels none class Sheds
ROW END draw-19
LETTER1 draw 20
SETTLE draw 20 ground E -1138.069253306995 set [] index 0 zero 1 labels none PASS
SETTLE draw 20 X0 E -1134.176322010578 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 20 P3 E -1132.819385368623 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-20 ground b 16 tilt E -1137.990543922756 set [] index 0 zero 1 lambda1 0.240879209954 angle 133.543624 labels none return E -1138.069253306995 set [] index 0 zero 1 lambda1 0.240883737248 angle 43.038828 labels none class No change
RUN draw-20 ground b 18 tilt E -1138.266461820889 set [] index 0 zero 1 lambda1 0.240941865308 angle -140.316592 labels none return E -1138.069253306995 set [] index 0 zero 1 lambda1 0.240883737249 angle -46.670748 labels none class No change
RUN draw-20 ground b 20 tilt E -1138.001175376208 set [] index 0 zero 1 lambda1 0.240989746526 angle 132.108601 labels none return E -1138.069253306995 set [] index 0 zero 1 lambda1 0.240883737249 angle 44.707937 labels none class No change
RUN draw-20 X0 b 16 tilt E -1135.709616484707 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239938461113 angle 165.886217 labels none return E -1134.176322010578 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239633672139 angle 77.094818 labels none class No change
RUN draw-20 X0 b 18 tilt E -1136.308474524684 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239236981618 angle 177.163826 labels none return E -1134.176322010578 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239633672139 angle 82.720521 labels none class No change
RUN draw-20 X0 b 20 tilt E -1136.163811307203 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240568002862 angle -177.476464 labels none return E -1134.176322010578 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239633672139 angle -89.777770 labels none class No change
RUN draw-20 P3 b 16 tilt E -1135.709616484707 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239938461112 angle 165.886217 labels H(8,0) -1 return E -1134.176322010578 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239633672139 angle 77.094818 labels none class Sheds
RUN draw-20 P3 b 18 tilt E -1136.308474524684 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239236981630 angle 177.163826 labels H(8,0) -1 return E -1134.176322010578 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239633672139 angle 82.720521 labels none class Sheds
RUN draw-20 P3 b 20 tilt E -1135.567056078104 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239707830226 angle 166.958236 labels H(10,0) -1 return E -1134.014140038098 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239061139665 angle 80.612339 labels none class Sheds
ROW END draw-20
LETTER1 draw 21
SETTLE draw 21 ground E -1139.874923125851 set [] index 0 zero 1 labels none PASS
SETTLE draw 21 X0 E -1135.793520306413 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 21 P3 E -1134.552003319990 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-21 ground b 16 tilt E -1139.909975599491 set [] index 0 zero 1 lambda1 0.241997498789 angle 135.918488 labels none return E -1139.874923125851 set [] index 0 zero 1 lambda1 0.242292650959 angle 45.190579 labels none class No change
RUN draw-21 ground b 18 tilt E -1139.947772697638 set [] index 0 zero 1 lambda1 0.241719678617 angle -136.771266 labels none return E -1139.874923125851 set [] index 0 zero 1 lambda1 0.242292650962 angle -45.865926 labels none class No change
RUN draw-21 ground b 20 tilt E -1139.854142880658 set [] index 0 zero 1 lambda1 0.242053240501 angle 135.589300 labels none return E -1139.874923125851 set [] index 0 zero 1 lambda1 0.242292650959 angle 43.328274 labels none class No change
RUN draw-21 X0 b 16 tilt E -1137.441656728812 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240693049447 angle 167.417362 labels none return E -1135.793520306413 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240338984107 angle 78.662921 labels none class No change
RUN draw-21 X0 b 18 tilt E -1137.928930128348 set [10, 142] index 0 zero 1 lambda1 0.215906982028 angle -178.775560 labels H(9,0) +1 return E -1139.874923125851 set [] index 0 zero 1 lambda1 0.242292650960 angle -45.865926 labels H(10,0) -1 class Erases to ground
RUN draw-21 X0 b 20 tilt E -1137.947661470654 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239660207846 angle -178.931718 labels none return E -1135.793520306413 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240338984106 angle -87.551268 labels none class No change
RUN draw-21 P3 b 16 tilt E -1137.441656728812 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240693049460 angle 167.417362 labels H(8,0) -1 return E -1135.793520306413 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240338984107 angle 78.662921 labels none class Sheds
RUN draw-21 P3 b 18 tilt E -1139.947772697638 set [] index 0 zero 1 lambda1 0.241719678617 angle -136.771266 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1139.874923125851 set [] index 0 zero 1 lambda1 0.242292650962 angle -45.865926 labels none class Erases to ground
RUN draw-21 P3 b 20 tilt E -1137.486320000174 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240004138934 angle 166.282296 labels H(10,0) -1 return E -1135.920606618947 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240201222398 angle 75.657933 labels none class Sheds
ROW END draw-21
LETTER1 draw 22
SETTLE draw 22 ground E -1139.133184307827 set [] index 0 zero 1 labels none PASS
SETTLE draw 22 X0 E -1135.171327529959 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 22 P3 E -1133.924852169827 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-22 ground b 16 tilt E -1139.199920288366 set [] index 0 zero 1 lambda1 0.241374313768 angle 134.436259 labels none return E -1139.133184307827 set [] index 0 zero 1 lambda1 0.241693164397 angle 48.202347 labels none class No change
RUN draw-22 ground b 18 tilt E -1139.286981400104 set [] index 0 zero 1 lambda1 0.241470521205 angle -137.562779 labels none return E -1139.133184307827 set [] index 0 zero 1 lambda1 0.241693164399 angle -48.348487 labels none class No change
RUN draw-22 ground b 20 tilt E -1139.179722002871 set [] index 0 zero 1 lambda1 0.241303534191 angle 136.234239 labels none return E -1139.133184307827 set [] index 0 zero 1 lambda1 0.241693164396 angle 45.350202 labels none class No change
RUN draw-22 X0 b 16 tilt E -1136.705597872405 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240130695383 angle 165.890886 labels none return E -1135.171327529959 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240401244779 angle 81.927469 labels none class No change
RUN draw-22 X0 b 18 tilt E -1137.258860971717 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239031469024 angle 177.332285 labels none return E -1135.171327529959 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240401244778 angle 88.282239 labels none class No change
RUN draw-22 X0 b 20 tilt E -1137.381039038635 set [9, 141] index 0 zero 1 lambda1 0.237597358711 angle 179.517450 labels H(10,0) -1 return E -1139.133184307827 set [] index 0 zero 1 lambda1 0.241693164398 angle 45.350202 labels H(9,0) +1 class Erases to ground
RUN draw-22 P3 b 16 tilt E -1136.705597872405 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240130695384 angle 165.890887 labels H(8,0) -1 return E -1135.171327529959 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240401244779 angle 81.927469 labels none class Sheds
RUN draw-22 P3 b 18 tilt E -1137.258860971717 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239031469032 angle 177.332285 labels H(8,0) -1 return E -1135.171327529959 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240401244778 angle 88.282239 labels none class Sheds
RUN draw-22 P3 b 20 tilt E -1136.782728574582 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239182405706 angle 168.184432 labels H(10,0) -1 return E -1135.110462284336 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240182613664 angle 78.242632 labels none class Sheds
ROW END draw-22
LETTER1 draw 23
SETTLE draw 23 ground E -1142.649009429010 set [] index 0 zero 1 labels none PASS
SETTLE draw 23 X0 E -1138.535897818039 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 23 P3 E -1137.142911599454 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-23 ground b 16 tilt E -1142.717498053469 set [] index 0 zero 1 lambda1 0.240948944668 angle 137.043291 labels none return E -1142.649009429010 set [] index 0 zero 1 lambda1 0.240543134260 angle 45.383352 labels none class No change
RUN draw-23 ground b 18 tilt E -1142.663525233146 set [] index 0 zero 1 lambda1 0.240931183843 angle -133.753477 labels none return E -1142.649009429010 set [] index 0 zero 1 lambda1 0.240543134260 angle -46.629364 labels none class No change
RUN draw-23 ground b 20 tilt E -1142.750345840088 set [] index 0 zero 1 lambda1 0.240926209050 angle 138.208028 labels none return E -1142.649009429010 set [] index 0 zero 1 lambda1 0.240543134260 angle 45.427257 labels none class No change
RUN draw-23 X0 b 16 tilt E -1140.139346069287 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239399575704 angle 166.454256 labels none return E -1138.535897818039 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238708752756 angle 75.688897 labels none class No change
RUN draw-23 X0 b 18 tilt E -1140.661225972266 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237412810650 angle 179.597955 labels none return E -1138.535897818039 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238708752756 angle 95.002203 labels none class No change
RUN draw-23 X0 b 20 tilt E -1142.750345840088 set [] index 0 zero 1 lambda1 0.240926209050 angle 138.208028 labels H(9,0) +1, H(10,0) -1 return E -1142.649009429010 set [] index 0 zero 1 lambda1 0.240543134260 angle 45.427257 labels none class Erases to ground
RUN draw-23 P3 b 16 tilt E -1140.139346069287 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239399575704 angle 166.454257 labels H(8,0) -1 return E -1138.535897818039 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238708752756 angle 75.688897 labels none class Sheds
RUN draw-23 P3 b 18 tilt E -1142.663525233146 set [] index 0 zero 1 lambda1 0.240931183843 angle -133.753477 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1142.649009429010 set [] index 0 zero 1 lambda1 0.240543134260 angle -46.629364 labels none class Erases to ground
RUN draw-23 P3 b 20 tilt E -1140.136356553126 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239091474714 angle 166.801068 labels H(10,0) -1 return E -1138.522737924191 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238423262255 angle 74.900894 labels none class Sheds
ROW END draw-23
LETTER1 draw 24
SETTLE draw 24 ground E -1143.541052109139 set [] index 0 zero 1 labels none PASS
SETTLE draw 24 X0 E -1139.563654107720 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 24 P3 E -1138.293924226533 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-24 ground b 16 tilt E -1143.639703710842 set [] index 0 zero 1 lambda1 0.241770388005 angle 136.493281 labels none return E -1143.541052109139 set [] index 0 zero 1 lambda1 0.241994416793 angle 47.207861 labels none class No change
RUN draw-24 ground b 18 tilt E -1143.594264326614 set [] index 0 zero 1 lambda1 0.241680713922 angle -135.524700 labels none return E -1143.541052109139 set [] index 0 zero 1 lambda1 0.241994416794 angle -46.405824 labels none class No change
RUN draw-24 ground b 20 tilt E -1143.610944718009 set [] index 0 zero 1 lambda1 0.241785439079 angle 136.928001 labels none return E -1143.541052109139 set [] index 0 zero 1 lambda1 0.241994416794 angle 45.519024 labels none class No change
RUN draw-24 X0 b 16 tilt E -1141.190309915190 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240720039825 angle 166.999250 labels none return E -1139.563654107720 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240743956266 angle 79.180344 labels none class No change
RUN draw-24 X0 b 18 tilt E -1141.659695277882 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.234217433944 angle 179.652638 labels none return E -1139.563654107720 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240743956266 angle 88.763931 labels none class No change
RUN draw-24 X0 b 20 tilt E -1141.765401607463 set [9, 141] index 0 zero 1 lambda1 0.233948931899 angle 179.233901 labels H(10,0) -1 return E -1143.541052109139 set [] index 0 zero 1 lambda1 0.241994416795 angle 45.519024 labels H(9,0) +1 class Erases to ground
RUN draw-24 P3 b 16 tilt E -1141.190309915190 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240720039826 angle 166.999251 labels H(8,0) -1 return E -1139.563654107720 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240743956266 angle 79.180344 labels none class Sheds
RUN draw-24 P3 b 18 tilt E -1143.594264326614 set [] index 0 zero 1 lambda1 0.241680713922 angle -135.524700 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1143.541052109139 set [] index 0 zero 1 lambda1 0.241994416794 angle -46.405824 labels none class Erases to ground
RUN draw-24 P3 b 20 tilt E -1141.198943325105 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240663029366 angle 167.885182 labels H(10,0) -1 return E -1139.518747037465 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240944493151 angle 78.191310 labels none class Sheds
ROW END draw-24
LETTER1 draw 25
SETTLE draw 25 ground E -1146.045525533190 set [] index 0 zero 1 labels none PASS
SETTLE draw 25 X0 E -1141.851725365529 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 25 P3 E -1140.620487598539 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-25 ground b 16 tilt E -1146.079872318800 set [] index 0 zero 1 lambda1 0.242782335681 angle 137.393065 labels none return E -1146.045525533190 set [] index 0 zero 1 lambda1 0.243456053359 angle 43.638456 labels none class No change
RUN draw-25 ground b 18 tilt E -1146.056338240468 set [] index 0 zero 1 lambda1 0.243059738251 angle -135.565591 labels none return E -1146.045525533190 set [] index 0 zero 1 lambda1 0.243456053358 angle -44.612508 labels none class No change
RUN draw-25 ground b 20 tilt E -1146.143672458966 set [] index 0 zero 1 lambda1 0.242943190456 angle 137.453466 labels none return E -1146.045525533190 set [] index 0 zero 1 lambda1 0.243456053360 angle 46.116059 labels none class No change
RUN draw-25 X0 b 16 tilt E -1143.594294649128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241810284740 angle 168.536924 labels none return E -1141.851725365529 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240887277242 angle 76.182246 labels none class No change
RUN draw-25 X0 b 18 tilt E -1144.116823996364 set [10, 142] index 0 zero 1 lambda1 0.239824931726 angle -179.628813 labels H(9,0) +1 return E -1146.045525533190 set [] index 0 zero 1 lambda1 0.243456053360 angle -44.612508 labels H(10,0) -1 class Erases to ground
RUN draw-25 X0 b 20 tilt E -1144.090030582420 set [9, 141] index 0 zero 1 lambda1 0.220962310942 angle 178.300321 labels H(10,0) -1 return E -1146.045525533190 set [] index 0 zero 1 lambda1 0.243456053358 angle 46.116059 labels H(9,0) +1 class Erases to ground
RUN draw-25 P3 b 16 tilt E -1143.594294649128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241810284743 angle 168.536924 labels H(8,0) -1 return E -1141.851725365529 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240887277242 angle 76.182246 labels none class Sheds
RUN draw-25 P3 b 18 tilt E -1146.056338240468 set [] index 0 zero 1 lambda1 0.243059738251 angle -135.565591 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1146.045525533190 set [] index 0 zero 1 lambda1 0.243456053358 angle -44.612508 labels none class Erases to ground
RUN draw-25 P3 b 20 tilt E -1143.581722897324 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.242010109630 angle 167.101670 labels H(10,0) -1 return E -1141.941816852959 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241163589322 angle 76.877640 labels none class Sheds
ROW END draw-25
LETTER1 draw 26
SETTLE draw 26 ground E -1136.379989227383 set [] index 0 zero 1 labels none PASS
SETTLE draw 26 X0 E -1132.207648631870 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 26 P3 E -1130.933476216966 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-26 ground b 16 tilt E -1136.422601848293 set [] index 0 zero 1 lambda1 0.241016156061 angle 136.974665 labels none return E -1136.379989227383 set [] index 0 zero 1 lambda1 0.241020519885 angle 44.388510 labels none class No change
RUN draw-26 ground b 18 tilt E -1136.385928521915 set [] index 0 zero 1 lambda1 0.241028964019 angle -135.340354 labels none return E -1136.379989227383 set [] index 0 zero 1 lambda1 0.241020519885 angle -44.633396 labels none class No change
RUN draw-26 ground b 20 tilt E -1136.373876132398 set [] index 0 zero 1 lambda1 0.240975943007 angle 136.004205 labels none return E -1136.379989227383 set [] index 0 zero 1 lambda1 0.241020519885 angle 43.501940 labels none class No change
RUN draw-26 X0 b 16 tilt E -1133.896309604514 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240001405018 angle 167.834598 labels none return E -1132.207648631870 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239608889491 angle 76.409417 labels none class No change
RUN draw-26 X0 b 18 tilt E -1134.310606842178 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235999364368 angle 179.469564 labels none return E -1132.207648631870 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239608889491 angle 86.726750 labels none class No change
RUN draw-26 X0 b 20 tilt E -1134.425811178422 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238753148102 angle -179.880822 labels none return E -1132.207648631870 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239608889491 angle -87.137851 labels none class No change
RUN draw-26 P3 b 16 tilt E -1133.896309604514 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240001405018 angle 167.834599 labels H(8,0) -1 return E -1132.207648631870 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239608889491 angle 76.409417 labels none class Sheds
RUN draw-26 P3 b 18 tilt E -1134.384911945862 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240541390192 angle 176.434915 labels H(10,0) -1 return E -1132.384642493487 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239636227662 angle 84.868094 labels none class Sheds
RUN draw-26 P3 b 20 tilt E -1133.956631255828 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239987200132 angle 165.886124 labels H(10,0) -1 return E -1132.384642493487 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239636227662 angle 74.761547 labels none class Sheds
ROW END draw-26
LETTER1 draw 27
SETTLE draw 27 ground E -1142.114112714499 set [] index 0 zero 1 labels none PASS
SETTLE draw 27 X0 E -1137.899012206135 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 27 P3 E -1136.500092821585 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-27 ground b 16 tilt E -1142.104850070321 set [] index 0 zero 1 lambda1 0.241673767742 angle 136.215243 labels none return E -1142.114112714500 set [] index 0 zero 1 lambda1 0.241946443071 angle 43.218463 labels none class No change
RUN draw-27 ground b 18 tilt E -1142.183206203470 set [] index 0 zero 1 lambda1 0.241664908104 angle -136.203681 labels none return E -1142.114112714500 set [] index 0 zero 1 lambda1 0.241946443071 angle -46.204959 labels none class No change
RUN draw-27 ground b 20 tilt E -1142.129445129662 set [] index 0 zero 1 lambda1 0.241550180017 angle 135.915845 labels none return E -1142.114112714499 set [] index 0 zero 1 lambda1 0.241946443072 angle 44.358054 labels none class No change
RUN draw-27 X0 b 16 tilt E -1139.548327737735 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240267859964 angle 166.940591 labels none return E -1137.899012206135 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240145595701 angle 74.722724 labels none class No change
RUN draw-27 X0 b 18 tilt E -1140.076303343387 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237673852155 angle 178.859601 labels none return E -1137.899012206134 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240145595701 angle 87.615153 labels none class No change
RUN draw-27 X0 b 20 tilt E -1140.142597057434 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239063084412 angle -179.855988 labels none return E -1137.899012206134 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240145595700 angle -87.605021 labels none class No change
RUN draw-27 P3 b 16 tilt E -1139.548327737735 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240267859968 angle 166.940591 labels H(8,0) -1 return E -1137.899012206135 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240145595701 angle 74.722724 labels none class Sheds
RUN draw-27 P3 b 18 tilt E -1140.044362023107 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241717758280 angle 176.346615 labels H(10,0) -1 return E -1137.953057075518 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240733585164 angle 86.757521 labels none class Sheds
RUN draw-27 P3 b 20 tilt E -1139.552208808658 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.242293789267 angle 165.955301 labels H(10,0) -1 return E -1137.953057075518 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240733585164 angle 75.535721 labels none class Sheds
ROW END draw-27
LETTER1 draw 28
SETTLE draw 28 ground E -1144.403223629005 set [] index 0 zero 1 labels none PASS
SETTLE draw 28 X0 E -1140.294622739890 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 28 P3 E -1139.184810242664 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-28 ground b 16 tilt E -1144.420286029509 set [] index 0 zero 1 lambda1 0.242075791123 angle 134.602999 labels none return E -1144.403223629006 set [] index 0 zero 1 lambda1 0.241656076897 angle 45.871833 labels none class No change
RUN draw-28 ground b 18 tilt E -1144.405779783043 set [] index 0 zero 1 lambda1 0.242023801271 angle -137.870664 labels none return E -1144.403223629006 set [] index 0 zero 1 lambda1 0.241656076897 angle -41.970441 labels none class No change
RUN draw-28 ground b 20 tilt E -1144.495627747785 set [] index 0 zero 1 lambda1 0.241981787874 angle 136.666041 labels none return E -1144.403223629006 set [] index 0 zero 1 lambda1 0.241656076898 angle 46.650537 labels none class No change
RUN draw-28 X0 b 16 tilt E -1141.981352889213 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240002099047 angle 168.491829 labels none return E -1140.294622739889 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239260852042 angle 81.249220 labels none class No change
RUN draw-28 X0 b 18 tilt E -1142.569841930063 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236111282726 angle 179.910385 labels none return E -1140.294622739889 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239260852042 angle 82.847227 labels none class No change
RUN draw-28 X0 b 20 tilt E -1142.375600482108 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236833237290 angle -176.918297 labels none return E -1140.294622739889 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239260852043 angle -85.349053 labels none class No change
RUN draw-28 P3 b 16 tilt E -1141.981352889213 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240002099046 angle 168.491829 labels H(8,0) -1 return E -1140.294622739889 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239260852042 angle 81.249220 labels none class Sheds
RUN draw-28 P3 b 18 tilt E -1142.550324311726 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239701705879 angle 179.961288 labels H(10,0) -1 return E -1140.242731697267 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239688106186 angle 83.971054 labels none class Sheds
RUN draw-28 P3 b 20 tilt E -1142.051761957490 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240225758533 angle 169.547991 labels H(10,0) -1 return E -1140.242731697267 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239688106187 angle 81.672442 labels none class Sheds
ROW END draw-28
LETTER1 draw 29
SETTLE draw 29 ground E -1148.804210561528 set [] index 0 zero 1 labels none PASS
SETTLE draw 29 X0 E -1144.913807147475 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 29 P3 E -1143.682633321816 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-29 ground b 16 tilt E -1148.766391356910 set [] index 0 zero 1 lambda1 0.242970504931 angle 133.336065 labels none return E -1148.804210561528 set [] index 0 zero 1 lambda1 0.243007209099 angle 44.819631 labels none class No change
RUN draw-29 ground b 18 tilt E -1148.943469027860 set [] index 0 zero 1 lambda1 0.242964348932 angle -138.681827 labels none return E -1148.804210561528 set [] index 0 zero 1 lambda1 0.243007209099 angle -46.474327 labels none class No change
RUN draw-29 ground b 20 tilt E -1148.807852679965 set [] index 0 zero 1 lambda1 0.242931690164 angle 133.207227 labels none return E -1148.804210561528 set [] index 0 zero 1 lambda1 0.243007209099 angle 46.720053 labels none class No change
RUN draw-29 X0 b 16 tilt E -1146.479216484846 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241984377226 angle 166.833232 labels none return E -1144.913807147475 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241772717663 angle 79.562931 labels none class No change
RUN draw-29 X0 b 18 tilt E -1147.103499490691 set [10, 142] index 0 zero 1 lambda1 0.213001925060 angle -177.953443 labels H(9,0) +1 return E -1148.804210561528 set [] index 0 zero 1 lambda1 0.243007209099 angle -46.474326 labels H(10,0) -1 class Erases to ground
RUN draw-29 X0 b 20 tilt E -1146.952705702096 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239047922156 angle -179.250573 labels none return E -1144.913807147475 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241772717662 angle -93.165540 labels none class No change
RUN draw-29 P3 b 16 tilt E -1146.479216484846 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241984377229 angle 166.833232 labels H(8,0) -1 return E -1144.913807147475 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241772717663 angle 79.562931 labels none class Sheds
RUN draw-29 P3 b 18 tilt E -1146.950864503136 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238872259067 angle 178.124937 labels H(10,0) -1 return E -1144.879742418818 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241030932535 angle 84.170697 labels none class Sheds
RUN draw-29 P3 b 20 tilt E -1146.419647512175 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241710335734 angle 166.514701 labels H(10,0) -1 return E -1144.879742418818 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241030932535 angle 81.905308 labels none class Sheds
ROW END draw-29
LETTER1 draw 30
SETTLE draw 30 ground E -1139.532516063808 set [] index 0 zero 1 labels none PASS
SETTLE draw 30 X0 E -1135.260597414553 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 30 P3 E -1133.976877450657 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-30 ground b 16 tilt E -1139.526598783512 set [] index 0 zero 1 lambda1 0.241596617919 angle 135.703616 labels none return E -1139.532516063808 set [] index 0 zero 1 lambda1 0.241538660955 angle 43.786990 labels none class No change
RUN draw-30 ground b 18 tilt E -1139.541953786590 set [] index 0 zero 1 lambda1 0.241528442424 angle -136.158139 labels none return E -1139.532516063809 set [] index 0 zero 1 lambda1 0.241538660955 angle -43.954352 labels none class No change
RUN draw-30 ground b 20 tilt E -1139.509282649234 set [] index 0 zero 1 lambda1 0.241633142429 angle 136.462957 labels none return E -1139.532516063808 set [] index 0 zero 1 lambda1 0.241538660955 angle 42.390281 labels none class No change
RUN draw-30 X0 b 16 tilt E -1136.949316941069 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240511326127 angle 167.676235 labels none return E -1135.260597414554 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240077588341 angle 76.997662 labels none class No change
RUN draw-30 X0 b 18 tilt E -1137.452456805062 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237320620695 angle 179.300578 labels none return E -1135.260597414554 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240077588341 angle 85.187723 labels none class No change
RUN draw-30 X0 b 20 tilt E -1137.441772966611 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240553531981 angle -178.475060 labels none return E -1135.260597414553 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240077588341 angle -84.591184 labels none class No change
RUN draw-30 P3 b 16 tilt E -1136.949316941069 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240511326129 angle 167.676235 labels H(8,0) -1 return E -1135.260597414554 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240077588341 angle 76.997662 labels none class Sheds
RUN draw-30 P3 b 18 tilt E -1137.515085948983 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238736946278 angle 177.408849 labels H(10,0) -1 return E -1135.408477435357 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239957145046 angle 83.478530 labels none class Sheds
RUN draw-30 P3 b 20 tilt E -1137.005136469725 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240487623746 angle 166.472797 labels H(10,0) -1 return E -1135.408477435357 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239957145046 angle 73.569298 labels none class Sheds
ROW END draw-30
LETTER1 draw 31
SETTLE draw 31 ground E -1152.038397491162 set [] index 0 zero 1 labels none PASS
SETTLE draw 31 X0 E -1147.954641776310 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 31 P3 E -1146.482988673561 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-31 ground b 16 tilt E -1152.043155880121 set [] index 0 zero 1 lambda1 0.243248178298 angle 137.307707 labels none return E -1152.038397491162 set [] index 0 zero 1 lambda1 0.243591528507 angle 42.616716 labels none class No change
RUN draw-31 ground b 18 tilt E -1152.006336341086 set [] index 0 zero 1 lambda1 0.243289220917 angle -134.065295 labels none return E -1152.038397491162 set [] index 0 zero 1 lambda1 0.243591528508 angle -44.372718 labels none class No change
RUN draw-31 ground b 20 tilt E -1152.117449412941 set [] index 0 zero 1 lambda1 0.243012775639 angle 137.514511 labels none return E -1152.038397491162 set [] index 0 zero 1 lambda1 0.243591528507 angle 45.286667 labels none class No change
RUN draw-31 X0 b 16 tilt E -1149.553427101346 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241776303604 angle 166.433699 labels none return E -1147.954641776310 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241459999924 angle 72.407859 labels none class No change
RUN draw-31 X0 b 18 tilt E -1150.085958744214 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240255691531 angle 179.016076 labels none return E -1147.954641776310 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241459999923 angle 89.346997 labels none class No change
RUN draw-31 X0 b 20 tilt E -1150.094675997274 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.234240384631 angle -179.689219 labels none return E -1147.954641776310 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241459999929 angle -84.759116 labels none class No change
RUN draw-31 P3 b 16 tilt E -1149.553427101346 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241776303604 angle 166.433700 labels H(8,0) -1 return E -1147.954641776310 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241459999924 angle 72.407859 labels none class Sheds
RUN draw-31 P3 b 18 tilt E -1149.860766019571 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240730389684 angle 178.345481 labels H(10,0) -1 return E -1147.756265653122 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241758717762 angle 88.993141 labels none class Sheds
RUN draw-31 P3 b 20 tilt E -1149.400712062026 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.242169393710 angle 167.567643 labels H(10,0) -1 return E -1147.756265653122 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241758717762 angle 76.471852 labels none class Sheds
ROW END draw-31
LETTER1 draw 32
SETTLE draw 32 ground E -1147.675476503122 set [] index 0 zero 1 labels none PASS
SETTLE draw 32 X0 E -1143.625219545124 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 32 P3 E -1142.324886832307 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-32 ground b 16 tilt E -1147.661947120396 set [] index 0 zero 1 lambda1 0.242478248898 angle 135.378917 labels none return E -1147.675476503122 set [] index 0 zero 1 lambda1 0.242759389579 angle 43.849969 labels none class No change
RUN draw-32 ground b 18 tilt E -1147.732668453946 set [] index 0 zero 1 lambda1 0.242236894835 angle -137.791145 labels none return E -1147.675476503122 set [] index 0 zero 1 lambda1 0.242759389580 angle -44.074861 labels none class No change
RUN draw-32 ground b 20 tilt E -1147.670266717199 set [] index 0 zero 1 lambda1 0.242351031428 angle 134.846107 labels none return E -1147.675476503122 set [] index 0 zero 1 lambda1 0.242759389579 angle 44.701604 labels none class No change
RUN draw-32 X0 b 16 tilt E -1145.293869978236 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240631886615 angle 167.426618 labels none return E -1143.625219545124 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240692788705 angle 76.982918 labels none class No change
RUN draw-32 X0 b 18 tilt E -1145.825844503131 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.231407735790 angle 179.777491 labels none return E -1143.625219545124 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240692788706 angle 83.988907 labels none class No change
RUN draw-32 X0 b 20 tilt E -1145.702293421601 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238172058262 angle -177.755093 labels none return E -1143.625219545124 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240692788702 angle -87.181605 labels none class No change
RUN draw-32 P3 b 16 tilt E -1145.293869978236 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240631886624 angle 167.426619 labels H(8,0) -1 return E -1143.625219545124 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240692788705 angle 76.982918 labels none class Sheds
RUN draw-32 P3 b 18 tilt E -1145.692951169863 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240283927855 angle 177.322305 labels H(10,0) -1 return E -1143.558745956095 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241089350535 angle 83.024232 labels none class Sheds
RUN draw-32 P3 b 20 tilt E -1145.212240218674 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.242360142645 angle 167.490107 labels H(10,0) -1 return E -1143.558745956094 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241089350535 angle 79.162539 labels none class Sheds
ROW END draw-32
LETTER1 draw 33
SETTLE draw 33 ground E -1146.991583226837 set [] index 0 zero 1 labels none PASS
SETTLE draw 33 X0 E -1142.797129472722 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 33 P3 E -1141.489074572622 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-33 ground b 16 tilt E -1146.992975423757 set [] index 0 zero 1 lambda1 0.242235011221 angle 138.235739 labels none return E -1146.991583226837 set [] index 0 zero 1 lambda1 0.242258353379 angle 41.601376 labels none class No change
RUN draw-33 ground b 18 tilt E -1146.863286795254 set [] index 0 zero 1 lambda1 0.242368545924 angle -133.563035 labels none return E -1146.991583226837 set [] index 0 zero 1 lambda1 0.242258353380 angle -41.218207 labels none class No change
RUN draw-33 ground b 20 tilt E -1147.120174003212 set [] index 0 zero 1 lambda1 0.242361259018 angle 139.963394 labels none return E -1146.991583226837 set [] index 0 zero 1 lambda1 0.242258353379 angle 44.281029 labels none class No change
RUN draw-33 X0 b 16 tilt E -1144.520264861123 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240351813542 angle 168.397557 labels none return E -1142.797129472722 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239607141920 angle 72.682856 labels none class No change
RUN draw-33 X0 b 18 tilt E -1144.927181883721 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241648613850 angle 177.647107 labels none return E -1142.797129472722 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239607141919 angle 86.409184 labels none class No change
RUN draw-33 X0 b 20 tilt E -1147.120174003212 set [] index 0 zero 1 lambda1 0.242361259019 angle 139.963394 labels H(9,0) +1, H(10,0) -1 return E -1146.991583226837 set [] index 0 zero 1 lambda1 0.242258353379 angle 44.281029 labels none class Erases to ground
RUN draw-33 P3 b 16 tilt E -1144.520264861123 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240351813542 angle 168.397557 labels H(8,0) -1 return E -1142.797129472722 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239607141920 angle 72.682856 labels none class Sheds
RUN draw-33 P3 b 18 tilt E -1144.927181883721 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241648613851 angle 177.647107 labels H(8,0) -1 return E -1142.797129472722 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239607141919 angle 86.409184 labels none class Sheds
RUN draw-33 P3 b 20 tilt E -1144.581891509321 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240147953022 angle 168.231518 labels H(10,0) -1 return E -1142.829455888814 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239131829201 angle 73.300948 labels none class Sheds
ROW END draw-33
LETTER1 draw 34
SETTLE draw 34 ground E -1139.668066346050 set [] index 0 zero 1 labels none PASS
SETTLE draw 34 X0 E -1135.676112503281 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 34 P3 E -1134.240820808297 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-34 ground b 16 tilt E -1139.633072864025 set [] index 0 zero 1 lambda1 0.240899080376 angle 134.077367 labels none return E -1139.668066346050 set [] index 0 zero 1 lambda1 0.240729506227 angle 44.258603 labels none class No change
RUN draw-34 ground b 18 tilt E -1139.784641427858 set [] index 0 zero 1 lambda1 0.240925022022 angle -137.973965 labels none return E -1139.668066346050 set [] index 0 zero 1 lambda1 0.240729506227 angle -46.154586 labels none class No change
RUN draw-34 ground b 20 tilt E -1139.659030022751 set [] index 0 zero 1 lambda1 0.240900739421 angle 135.995260 labels none return E -1139.668066346050 set [] index 0 zero 1 lambda1 0.240729506227 angle 43.411145 labels none class No change
RUN draw-34 X0 b 16 tilt E -1137.155429828542 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239489696516 angle 165.070915 labels none return E -1135.676112503281 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238833423662 angle 76.176718 labels none class No change
RUN draw-34 X0 b 18 tilt E -1137.687496186137 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240398461565 angle 175.206370 labels none return E -1135.676112503281 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238833423662 angle 82.400315 labels none class No change
RUN draw-34 X0 b 20 tilt E -1137.849102936750 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240056301356 angle -178.350715 labels none return E -1135.676112503281 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238833423662 angle -84.292238 labels none class No change
RUN draw-34 P3 b 16 tilt E -1137.155429828542 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239489696515 angle 165.070916 labels H(8,0) -1 return E -1135.676112503281 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238833423662 angle 76.176718 labels none class Sheds
RUN draw-34 P3 b 18 tilt E -1137.687496186137 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240398461564 angle 175.206370 labels H(8,0) -1 return E -1135.676112503281 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238833423662 angle 82.400315 labels none class Sheds
RUN draw-34 P3 b 20 tilt E -1137.215352773587 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239774209992 angle 167.919391 labels H(10,0) -1 return E -1135.515424032038 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239421679570 angle 76.407471 labels none class Sheds
ROW END draw-34
LETTER1 draw 35
SETTLE draw 35 ground E -1141.945286611877 set [] index 0 zero 1 labels none PASS
SETTLE draw 35 X0 E -1138.003834029152 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 35 P3 E -1136.615861407736 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-35 ground b 16 tilt E -1141.977497995887 set [] index 0 zero 1 lambda1 0.241923839474 angle 137.208115 labels none return E -1141.945286611877 set [] index 0 zero 1 lambda1 0.242266968154 angle 43.702554 labels none class No change
RUN draw-35 ground b 18 tilt E -1141.977956174286 set [] index 0 zero 1 lambda1 0.241952584508 angle -135.629060 labels none return E -1141.945286611877 set [] index 0 zero 1 lambda1 0.242266968151 angle -45.394168 labels none class No change
RUN draw-35 ground b 20 tilt E -1142.013414377451 set [] index 0 zero 1 lambda1 0.241722525807 angle 137.686536 labels none return E -1141.945286611877 set [] index 0 zero 1 lambda1 0.242266968156 angle 44.682754 labels none class No change
RUN draw-35 X0 b 16 tilt E -1139.658554702701 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240637981305 angle 167.008033 labels none return E -1138.003834029152 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240383275912 angle 74.783871 labels none class No change
RUN draw-35 X0 b 18 tilt E -1140.058691127759 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239774526230 angle 176.810001 labels none return E -1138.003834029152 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240383275912 angle 86.739543 labels none class No change
RUN draw-35 X0 b 20 tilt E -1140.104691880260 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237167810691 angle -178.388315 labels none return E -1138.003834029152 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240383275912 angle -83.199490 labels none class No change
RUN draw-35 P3 b 16 tilt E -1139.658554702701 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240637981304 angle 167.008033 labels H(8,0) -1 return E -1138.003834029152 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240383275912 angle 74.783871 labels none class Sheds
RUN draw-35 P3 b 18 tilt E -1140.058691127759 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239774526234 angle 176.810001 labels H(8,0) -1 return E -1138.003834029152 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240383275912 angle 86.739543 labels none class Sheds
RUN draw-35 P3 b 20 tilt E -1139.532436678104 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241117962447 angle 167.837029 labels H(10,0) -1 return E -1137.878217351969 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240306953356 angle 75.818535 labels none class Sheds
ROW END draw-35
LETTER1 draw 36
SETTLE draw 36 ground E -1142.358229797647 set [] index 0 zero 1 labels none PASS
SETTLE draw 36 X0 E -1138.390449892391 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 36 P3 E -1136.946429829153 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-36 ground b 16 tilt E -1142.299281201303 set [] index 0 zero 1 lambda1 0.242137131123 angle 135.266314 labels none return E -1142.358229797647 set [] index 0 zero 1 lambda1 0.242249825886 angle 42.287928 labels none class No change
RUN draw-36 ground b 18 tilt E -1142.438034276393 set [] index 0 zero 1 lambda1 0.242111739792 angle -137.661138 labels none return E -1142.358229797647 set [] index 0 zero 1 lambda1 0.242249825885 angle -45.091149 labels none class No change
RUN draw-36 ground b 20 tilt E -1142.396964894324 set [] index 0 zero 1 lambda1 0.242170042396 angle 136.021435 labels none return E -1142.358229797647 set [] index 0 zero 1 lambda1 0.242249825886 angle 45.231357 labels none class No change
RUN draw-36 X0 b 16 tilt E -1139.989723078502 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241134750738 angle 166.140924 labels none return E -1138.390449892391 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240601227192 angle 74.715342 labels none class No change
RUN draw-36 X0 b 18 tilt E -1140.462369252133 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240364472422 angle 176.309377 labels none return E -1138.390449892390 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240601227191 angle 83.681038 labels none class No change
RUN draw-36 X0 b 20 tilt E -1140.529007996643 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235988358406 angle -178.726852 labels none return E -1138.390449892390 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240601227191 angle -85.325276 labels none class No change
RUN draw-36 P3 b 16 tilt E -1139.989723078502 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241134750738 angle 166.140924 labels H(8,0) -1 return E -1138.390449892391 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240601227192 angle 74.715342 labels none class Sheds
RUN draw-36 P3 b 18 tilt E -1140.462369252133 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240364472425 angle 176.309377 labels H(8,0) -1 return E -1138.390449892390 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240601227191 angle 83.681038 labels none class Sheds
RUN draw-36 P3 b 20 tilt E -1139.895010563263 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241138956181 angle 167.662124 labels H(10,0) -1 return E -1138.210310261224 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240746338251 angle 77.893075 labels none class Sheds
ROW END draw-36
LETTER1 draw 37
SETTLE draw 37 ground E -1142.856914993768 set [] index 0 zero 1 labels none PASS
SETTLE draw 37 X0 E -1138.724818403128 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 37 P3 E -1137.535315631872 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-37 ground b 16 tilt E -1142.875433516264 set [] index 0 zero 1 lambda1 0.241672116570 angle 135.401549 labels none return E -1142.856914993768 set [] index 0 zero 1 lambda1 0.241433146280 angle 45.104263 labels none class No change
RUN draw-37 ground b 18 tilt E -1142.900548978827 set [] index 0 zero 1 lambda1 0.241534934043 angle -135.759101 labels none return E -1142.856914993768 set [] index 0 zero 1 lambda1 0.241433146279 angle -45.768271 labels none class No change
RUN draw-37 ground b 20 tilt E -1142.941678179891 set [] index 0 zero 1 lambda1 0.241589924109 angle 137.001801 labels none return E -1142.856914993768 set [] index 0 zero 1 lambda1 0.241433146280 angle 46.003350 labels none class No change
RUN draw-37 X0 b 16 tilt E -1140.345150931396 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240301952514 angle 167.703239 labels none return E -1138.724818403128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239904616498 angle 78.869087 labels none class No change
RUN draw-37 X0 b 18 tilt E -1140.918932955263 set [10, 142] index 0 zero 1 lambda1 0.231622017206 angle -178.878663 labels H(9,0) +1 return E -1142.856914993768 set [] index 0 zero 1 lambda1 0.241433146280 angle -45.768270 labels H(10,0) -1 class Erases to ground
RUN draw-37 X0 b 20 tilt E -1140.978622711846 set [9, 141] index 0 zero 1 lambda1 0.238427005149 angle 179.932635 labels H(10,0) -1 return E -1142.856914993768 set [] index 0 zero 1 lambda1 0.241433146279 angle 46.003349 labels H(9,0) +1 class Erases to ground
RUN draw-37 P3 b 16 tilt E -1140.345150931396 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240301952517 angle 167.703239 labels H(8,0) -1 return E -1138.724818403128 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239904616498 angle 78.869087 labels none class Sheds
RUN draw-37 P3 b 18 tilt E -1142.900548978827 set [] index 0 zero 1 lambda1 0.241534934043 angle -135.759101 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1142.856914993768 set [] index 0 zero 1 lambda1 0.241433146279 angle -45.768271 labels none class Erases to ground
RUN draw-37 P3 b 20 tilt E -1140.516367551549 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240210574807 angle 166.828311 labels H(10,0) -1 return E -1138.872674081325 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239615633648 angle 77.458018 labels none class Sheds
ROW END draw-37
LETTER1 draw 38
SETTLE draw 38 ground E -1140.414127838317 set [] index 0 zero 1 labels none PASS
SETTLE draw 38 X0 E -1136.445095466543 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 38 P3 E -1135.243767263074 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-38 ground b 16 tilt E -1140.493269974163 set [] index 0 zero 1 lambda1 0.240810527006 angle 137.293369 labels none return E -1140.414127838317 set [] index 0 zero 1 lambda1 0.241438668972 angle 45.645904 labels none class No change
RUN draw-38 ground b 18 tilt E -1140.469549781202 set [] index 0 zero 1 lambda1 0.240974143494 angle -135.330844 labels none return E -1140.414127838317 set [] index 0 zero 1 lambda1 0.241438668972 angle -46.850851 labels none class No change
RUN draw-38 ground b 20 tilt E -1140.461965005550 set [] index 0 zero 1 lambda1 0.241043180763 angle 136.429453 labels none return E -1140.414127838317 set [] index 0 zero 1 lambda1 0.241438668972 angle 45.256687 labels none class No change
RUN draw-38 X0 b 16 tilt E -1138.076246962805 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240611227374 angle 167.823935 labels none return E -1136.445095466543 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239319350313 angle 77.871330 labels none class No change
RUN draw-38 X0 b 18 tilt E -1140.469549781202 set [] index 0 zero 1 lambda1 0.240974143494 angle -135.330844 labels H(9,0) +1, H(10,0) -1 return E -1140.414127838317 set [] index 0 zero 1 lambda1 0.241438668972 angle -46.850851 labels none class Erases to ground
RUN draw-38 X0 b 20 tilt E -1138.670450260327 set [9, 141] index 0 zero 1 lambda1 0.232551038507 angle 178.187835 labels H(10,0) -1 return E -1140.414127838317 set [] index 0 zero 1 lambda1 0.241438668972 angle 45.256687 labels H(9,0) +1 class Erases to ground
RUN draw-38 P3 b 16 tilt E -1138.076246962805 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240611227384 angle 167.823935 labels H(8,0) -1 return E -1136.445095466543 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239319350313 angle 77.871330 labels none class Sheds
RUN draw-38 P3 b 18 tilt E -1140.469549781202 set [] index 0 zero 1 lambda1 0.240974143494 angle -135.330844 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1140.414127838317 set [] index 0 zero 1 lambda1 0.241438668972 angle -46.850851 labels none class Erases to ground
RUN draw-38 P3 b 20 tilt E -1138.138546475123 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239110532228 angle 166.347052 labels H(10,0) -1 return E -1136.575778116848 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238919630368 angle 76.963829 labels none class Sheds
ROW END draw-38
LETTER1 draw 39
SETTLE draw 39 ground E -1143.907844317485 set [] index 0 zero 1 labels none PASS
SETTLE draw 39 X0 E -1139.786303227806 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 39 P3 E -1138.485220432388 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-39 ground b 16 tilt E -1143.941016222258 set [] index 0 zero 1 lambda1 0.242840518053 angle 136.429526 labels none return E -1143.907844317485 set [] index 0 zero 1 lambda1 0.243168473683 angle 44.585264 labels none class No change
RUN draw-39 ground b 18 tilt E -1143.889218580868 set [] index 0 zero 1 lambda1 0.242862515122 angle -136.035424 labels none return E -1143.907844317485 set [] index 0 zero 1 lambda1 0.243168473682 angle -43.013246 labels none class No change
RUN draw-39 ground b 20 tilt E -1143.926068163379 set [] index 0 zero 1 lambda1 0.242919376391 angle 137.257699 labels none return E -1143.907844317485 set [] index 0 zero 1 lambda1 0.243168473683 angle 43.173824 labels none class No change
RUN draw-39 X0 b 16 tilt E -1141.435908770054 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241626253180 angle 167.343847 labels none return E -1139.786303227806 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240792802701 angle 76.725047 labels none class No change
RUN draw-39 X0 b 18 tilt E -1141.889088853111 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239626067053 angle 177.454739 labels none return E -1139.786303227806 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240792802700 angle 83.287459 labels none class No change
RUN draw-39 X0 b 20 tilt E -1141.929834965673 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238584059305 angle -177.974047 labels none return E -1139.786303227806 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240792802700 angle -82.089175 labels none class No change
RUN draw-39 P3 b 16 tilt E -1141.435908770054 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241626253181 angle 167.343847 labels H(8,0) -1 return E -1139.786303227806 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240792802701 angle 76.725047 labels none class Sheds
RUN draw-39 P3 b 18 tilt E -1141.889088853111 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239626067081 angle 177.454739 labels H(8,0) -1 return E -1139.786303227806 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240792802700 angle 83.287459 labels none class Sheds
RUN draw-39 P3 b 20 tilt E -1141.464992909910 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241460854787 angle 168.338529 labels H(10,0) -1 return E -1139.740766601315 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.241405753515 angle 75.602469 labels none class Sheds
ROW END draw-39
LETTER1 draw 40
SETTLE draw 40 ground E -1136.019841624734 set [] index 0 zero 1 labels none PASS
SETTLE draw 40 X0 E -1131.990277577624 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 40 P3 E -1130.935025078584 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-40 ground b 16 tilt E -1136.018722177571 set [] index 0 zero 1 lambda1 0.239777066097 angle 134.571176 labels none return E -1136.019841624734 set [] index 0 zero 1 lambda1 0.240055529185 angle 45.149431 labels none class No change
RUN draw-40 ground b 18 tilt E -1136.062580800428 set [] index 0 zero 1 lambda1 0.239386238765 angle -138.574218 labels none return E -1136.019841624734 set [] index 0 zero 1 lambda1 0.240055529186 angle -42.747283 labels none class No change
RUN draw-40 ground b 20 tilt E -1136.112399397194 set [] index 0 zero 1 lambda1 0.239804140634 angle 136.409976 labels none return E -1136.019841624735 set [] index 0 zero 1 lambda1 0.240055529185 angle 47.024532 labels none class No change
RUN draw-40 X0 b 16 tilt E -1133.683924712841 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238053621448 angle 168.937096 labels none return E -1131.990277577624 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237863408603 angle 81.574364 labels none class No change
RUN draw-40 X0 b 18 tilt E -1134.306992948737 set [10, 142] index 0 zero 1 lambda1 0.224625840561 angle -178.488695 labels H(9,0) +1 return E -1136.019841624734 set [] index 0 zero 1 lambda1 0.240055529186 angle -42.747283 labels H(10,0) -1 class Erases to ground
RUN draw-40 X0 b 20 tilt E -1134.024614489868 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236790187970 angle -176.052137 labels none return E -1131.990277577624 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237863408598 angle -87.591821 labels none class No change
RUN draw-40 P3 b 16 tilt E -1133.683924712841 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238053621463 angle 168.937096 labels H(8,0) -1 return E -1131.990277577624 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237863408603 angle 81.574364 labels none class Sheds
RUN draw-40 P3 b 18 tilt E -1136.062580800428 set [] index 0 zero 1 lambda1 0.239386238765 angle -138.574218 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1136.019841624734 set [] index 0 zero 1 lambda1 0.240055529186 angle -42.747283 labels none class Erases to ground
RUN draw-40 P3 b 20 tilt E -1133.734978047463 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239218514896 angle 169.517718 labels H(10,0) -1 return E -1131.962382521481 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238084846926 angle 82.636927 labels none class Sheds
ROW END draw-40
LETTER1 draw 41
SETTLE draw 41 ground E -1137.638904403241 set [] index 0 zero 1 labels none PASS
SETTLE draw 41 X0 E -1133.599717216479 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 41 P3 E -1132.436454176108 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-41 ground b 16 tilt E -1137.565781459470 set [] index 0 zero 1 lambda1 0.240609257218 angle 133.560328 labels none return E -1137.638904403242 set [] index 0 zero 1 lambda1 0.240266541594 angle 43.231182 labels none class No change
RUN draw-41 ground b 18 tilt E -1137.744017815407 set [] index 0 zero 1 lambda1 0.240614214998 angle -139.563025 labels none return E -1137.638904403241 set [] index 0 zero 1 lambda1 0.240266541594 angle -43.981073 labels none class No change
RUN draw-41 ground b 20 tilt E -1137.612454462534 set [] index 0 zero 1 lambda1 0.240544899927 angle 133.488642 labels none return E -1137.638904403241 set [] index 0 zero 1 lambda1 0.240266541594 angle 45.125352 labels none class No change
RUN draw-41 X0 b 16 tilt E -1135.235907733257 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238943615951 angle 167.824423 labels none return E -1133.599717216479 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238232109574 angle 79.751487 labels none class No change
RUN draw-41 X0 b 18 tilt E -1135.854284922174 set [10, 142] index 0 zero 1 lambda1 0.226680043723 angle -178.812196 labels H(9,0) +1 return E -1137.638904403241 set [] index 0 zero 1 lambda1 0.240266541594 angle -43.981073 labels H(10,0) -1 class Erases to ground
RUN draw-41 X0 b 20 tilt E -1135.605546945071 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239926340438 angle -176.957030 labels none return E -1133.599717216479 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238232109575 angle -89.366804 labels none class No change
RUN draw-41 P3 b 16 tilt E -1135.235907733257 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238943615950 angle 167.824423 labels H(8,0) -1 return E -1133.599717216479 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238232109574 angle 79.751487 labels none class Sheds
RUN draw-41 P3 b 18 tilt E -1137.744017815407 set [] index 0 zero 1 lambda1 0.240614214998 angle -139.563025 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1137.638904403241 set [] index 0 zero 1 lambda1 0.240266541594 angle -43.981073 labels none class Erases to ground
RUN draw-41 P3 b 20 tilt E -1135.217435811357 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238875425986 angle 167.181583 labels H(10,0) -1 return E -1133.626668696729 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238122274744 angle 80.593700 labels none class Sheds
ROW END draw-41
LETTER1 draw 42
SETTLE draw 42 ground E -1139.871064273040 set [] index 0 zero 1 labels none PASS
SETTLE draw 42 X0 E -1135.747423197296 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 42 P3 E -1134.343900479661 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-42 ground b 16 tilt E -1139.833004287242 set [] index 0 zero 1 lambda1 0.242248463383 angle 134.470531 labels none return E -1139.871064273040 set [] index 0 zero 1 lambda1 0.241670615843 angle 43.792201 labels none class No change
RUN draw-42 ground b 18 tilt E -1139.850610515950 set [] index 0 zero 1 lambda1 0.242119066823 angle -137.580590 labels none return E -1139.871064273040 set [] index 0 zero 1 lambda1 0.241670615843 angle -41.468418 labels none class No change
RUN draw-42 ground b 20 tilt E -1139.833299814234 set [] index 0 zero 1 lambda1 0.242060904432 angle 136.359851 labels none return E -1139.871064273040 set [] index 0 zero 1 lambda1 0.241670615843 angle 42.040049 labels none class No change
RUN draw-42 X0 b 16 tilt E -1137.341501558641 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240123892259 angle 166.057053 labels none return E -1135.747423197296 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239354151414 angle 76.729019 labels none class No change
RUN draw-42 X0 b 18 tilt E -1137.886573443960 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239410023318 angle 176.742119 labels none return E -1135.747423197296 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239354151413 angle 79.320365 labels none class No change
RUN draw-42 X0 b 20 tilt E -1137.790605085112 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239693911162 angle -175.858998 labels none return E -1135.747423197296 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239354151414 angle -80.002205 labels none class No change
RUN draw-42 P3 b 16 tilt E -1137.341501558641 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240123892259 angle 166.057053 labels H(8,0) -1 return E -1135.747423197296 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239354151414 angle 76.729019 labels none class Sheds
RUN draw-42 P3 b 18 tilt E -1137.886573443961 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239410023345 angle 176.742119 labels H(8,0) -1 return E -1135.747423197296 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239354151413 angle 79.320365 labels none class Sheds
RUN draw-42 P3 b 20 tilt E -1137.256310617525 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240053492458 angle 169.665485 labels H(10,0) -1 return E -1135.462591595949 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239222397433 angle 76.692005 labels none class Sheds
ROW END draw-42
LETTER1 draw 43
SETTLE draw 43 ground E -1134.380212226331 set [] index 0 zero 1 labels none PASS
SETTLE draw 43 X0 E -1130.480263169841 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 43 P3 E -1129.162870557523 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-43 ground b 16 tilt E -1134.414036864473 set [] index 0 zero 1 lambda1 0.241709225964 angle 135.727750 labels none return E -1134.380212226331 set [] index 0 zero 1 lambda1 0.241712724705 angle 45.388692 labels none class No change
RUN draw-43 ground b 18 tilt E -1134.424610697591 set [] index 0 zero 1 lambda1 0.241590489293 angle -136.561584 labels none return E -1134.380212226331 set [] index 0 zero 1 lambda1 0.241712724705 angle -44.960954 labels none class No change
RUN draw-43 ground b 20 tilt E -1134.414442438087 set [] index 0 zero 1 lambda1 0.241767603954 angle 134.890510 labels none return E -1134.380212226331 set [] index 0 zero 1 lambda1 0.241712724705 angle 46.270729 labels none class No change
RUN draw-43 X0 b 16 tilt E -1132.060195675887 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240213306751 angle 166.536678 labels none return E -1130.480263169841 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239642908466 angle 77.551777 labels none class No change
RUN draw-43 X0 b 18 tilt E -1132.612527144361 set [10, 142] index 0 zero 1 lambda1 0.225857370705 angle -178.949768 labels H(9,0) +1 return E -1134.380212226331 set [] index 0 zero 1 lambda1 0.241712724705 angle -44.960954 labels H(10,0) -1 class Erases to ground
RUN draw-43 X0 b 20 tilt E -1132.499491579317 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236798272112 angle -178.077671 labels none return E -1130.480263169841 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239642908466 angle -88.295678 labels none class No change
RUN draw-43 P3 b 16 tilt E -1132.060195675887 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240213306763 angle 166.536678 labels H(8,0) -1 return E -1130.480263169841 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239642908466 angle 77.551777 labels none class Sheds
RUN draw-43 P3 b 18 tilt E -1134.424610697591 set [] index 0 zero 1 lambda1 0.241590489293 angle -136.561584 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1134.380212226331 set [] index 0 zero 1 lambda1 0.241712724705 angle -44.960954 labels none class Erases to ground
RUN draw-43 P3 b 20 tilt E -1131.909004834660 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240613797060 angle 168.223976 labels H(10,0) -1 return E -1130.260149822928 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239792641244 angle 81.743621 labels none class Sheds
ROW END draw-43
LETTER1 draw 44
SETTLE draw 44 ground E -1136.866823950103 set [] index 0 zero 1 labels none PASS
SETTLE draw 44 X0 E -1132.796437710104 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 44 P3 E -1131.457845920740 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-44 ground b 16 tilt E -1136.847803104672 set [] index 0 zero 1 lambda1 0.241028037415 angle 136.155604 labels none return E -1136.866823950103 set [] index 0 zero 1 lambda1 0.240553001887 angle 42.858058 labels none class No change
RUN draw-44 ground b 18 tilt E -1136.905899443318 set [] index 0 zero 1 lambda1 0.240963246034 angle -136.874747 labels none return E -1136.866823950103 set [] index 0 zero 1 lambda1 0.240553001887 angle -44.354982 labels none class No change
RUN draw-44 ground b 20 tilt E -1136.914977672041 set [] index 0 zero 1 lambda1 0.240827185896 angle 136.725321 labels none return E -1136.866823950103 set [] index 0 zero 1 lambda1 0.240553001887 angle 44.829821 labels none class No change
RUN draw-44 X0 b 16 tilt E -1134.475131883587 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239350221369 angle 167.412004 labels none return E -1132.796437710105 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238928327685 angle 75.423294 labels none class No change
RUN draw-44 X0 b 18 tilt E -1134.950575128407 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236940442468 angle 178.772772 labels none return E -1132.796437710104 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238928327686 angle 85.502773 labels none class No change
RUN draw-44 X0 b 20 tilt E -1134.958516583338 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237109049648 angle -178.275290 labels none return E -1132.796437710104 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238928327685 angle -86.487942 labels none class No change
RUN draw-44 P3 b 16 tilt E -1134.475131883587 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239350221368 angle 167.412005 labels H(8,0) -1 return E -1132.796437710105 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238928327685 angle 75.423294 labels none class Sheds
RUN draw-44 P3 b 18 tilt E -1136.905899443318 set [] index 0 zero 1 lambda1 0.240963246034 angle -136.874747 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1136.866823950103 set [] index 0 zero 1 lambda1 0.240553001887 angle -44.354982 labels none class Erases to ground
RUN draw-44 P3 b 20 tilt E -1134.443531605806 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238775934297 angle 167.209992 labels H(10,0) -1 return E -1132.782971207553 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237787649344 angle 76.755594 labels none class Sheds
ROW END draw-44
LETTER1 draw 45
SETTLE draw 45 ground E -1135.762381050573 set [] index 0 zero 1 labels none PASS
SETTLE draw 45 X0 E -1131.813852376688 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 45 P3 E -1130.456025142309 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-45 ground b 16 tilt E -1135.848050156561 set [] index 0 zero 1 lambda1 0.241489261984 angle 138.698925 labels none return E -1135.762381050573 set [] index 0 zero 1 lambda1 0.241240296273 angle 44.136529 labels none class No change
RUN draw-45 ground b 18 tilt E -1135.756511072966 set [] index 0 zero 1 lambda1 0.241476321467 angle -133.415918 labels none return E -1135.762381050573 set [] index 0 zero 1 lambda1 0.241240296273 angle -46.105399 labels none class No change
RUN draw-45 ground b 20 tilt E -1135.848651901887 set [] index 0 zero 1 lambda1 0.241527492114 angle 135.984288 labels none return E -1135.762381050573 set [] index 0 zero 1 lambda1 0.241240296272 angle 47.369065 labels none class No change
RUN draw-45 X0 b 16 tilt E -1133.490815472472 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240189118955 angle 167.428103 labels none return E -1131.813852376688 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239540863474 angle 74.459158 labels none class No change
RUN draw-45 X0 b 18 tilt E -1133.886766897736 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240035894755 angle 179.148685 labels none return E -1131.813852376688 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239540863473 angle 91.440491 labels none class No change
RUN draw-45 X0 b 20 tilt E -1133.875378685116 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.241026807791 angle -178.327674 labels none return E -1131.813852376688 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239540863474 angle -88.856145 labels none class No change
RUN draw-45 P3 b 16 tilt E -1133.490815472472 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240189118955 angle 167.428103 labels H(8,0) -1 return E -1131.813852376688 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239540863474 angle 74.459158 labels none class Sheds
RUN draw-45 P3 b 18 tilt E -1133.886766897736 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240035894759 angle 179.148685 labels H(8,0) -1 return E -1131.813852376688 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239540863473 angle 91.440491 labels none class Sheds
RUN draw-45 P3 b 20 tilt E -1133.279730254261 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.240272987013 angle 166.804102 labels H(10,0) -1 return E -1131.703763913752 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239857226706 angle 79.431810 labels none class Sheds
ROW END draw-45
LETTER1 draw 46
SETTLE draw 46 ground E -1140.297962850153 set [] index 0 zero 1 labels none PASS
SETTLE draw 46 X0 E -1136.314083736303 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 46 P3 E -1135.138059421761 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-46 ground b 16 tilt E -1140.352959357862 set [] index 0 zero 1 lambda1 0.239277019251 angle 136.478251 labels none return E -1140.297962850153 set [] index 0 zero 1 lambda1 0.239772905481 angle 45.509029 labels none class No change
RUN draw-46 ground b 18 tilt E -1140.326152635330 set [] index 0 zero 1 lambda1 0.239221152812 angle -135.785839 labels none return E -1140.297962850153 set [] index 0 zero 1 lambda1 0.239772905481 angle -45.119363 labels none class No change
RUN draw-46 ground b 20 tilt E -1140.349334695789 set [] index 0 zero 1 lambda1 0.239391910891 angle 136.232595 labels none return E -1140.297962850153 set [] index 0 zero 1 lambda1 0.239772905481 angle 45.544935 labels none class No change
RUN draw-46 X0 b 16 tilt E -1137.948160423332 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239134193741 angle 167.959852 labels none return E -1136.314083736303 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237603985691 angle 78.709147 labels none class No change
RUN draw-46 X0 b 18 tilt E -1138.390125726675 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236210378761 angle 179.128402 labels none return E -1136.314083736303 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237603985692 angle 87.769394 labels none class No change
RUN draw-46 X0 b 20 tilt E -1138.463698843364 set [9, 141] index 0 zero 1 lambda1 0.228407996548 angle 179.023889 labels H(10,0) -1 return E -1140.297962850153 set [] index 0 zero 1 lambda1 0.239772905481 angle 45.544935 labels H(9,0) +1 class Erases to ground
RUN draw-46 P3 b 16 tilt E -1137.948160423332 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239134193745 angle 167.959853 labels H(8,0) -1 return E -1136.314083736303 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237603985691 angle 78.709147 labels none class Sheds
RUN draw-46 P3 b 18 tilt E -1140.326152635330 set [] index 0 zero 1 lambda1 0.239221152812 angle -135.785839 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1140.297962850153 set [] index 0 zero 1 lambda1 0.239772905481 angle -45.119363 labels none class Erases to ground
RUN draw-46 P3 b 20 tilt E -1138.010298412210 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238310900042 angle 166.999970 labels H(10,0) -1 return E -1136.414822733615 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.237392004006 angle 77.555094 labels none class Sheds
ROW END draw-46
LETTER1 draw 47
SETTLE draw 47 ground E -1144.021360602476 set [] index 0 zero 1 labels none PASS
SETTLE draw 47 X0 E -1139.891523613835 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 47 P3 E -1138.691317169068 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-47 ground b 16 tilt E -1143.961619209630 set [] index 0 zero 1 lambda1 0.238318580209 angle 132.631977 labels none return E -1144.021360602476 set [] index 0 zero 1 lambda1 0.238062489952 angle 44.577497 labels none class No change
RUN draw-47 ground b 18 tilt E -1144.092311425093 set [] index 0 zero 1 lambda1 0.238368038900 angle -138.617254 labels none return E -1144.021360602476 set [] index 0 zero 1 lambda1 0.238062489951 angle -43.690309 labels none class No change
RUN draw-47 ground b 20 tilt E -1143.991174227286 set [] index 0 zero 1 lambda1 0.238137892525 angle 133.968666 labels none return E -1144.021360602476 set [] index 0 zero 1 lambda1 0.238062489951 angle 44.560167 labels none class No change
RUN draw-47 X0 b 16 tilt E -1141.479156295205 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236961060708 angle 167.142484 labels none return E -1139.891523613834 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236523767798 angle 80.407547 labels none class No change
RUN draw-47 X0 b 18 tilt E -1142.112463713496 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235684666585 angle 179.863976 labels none return E -1139.891523613834 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236523767797 angle 83.201863 labels none class No change
RUN draw-47 X0 b 20 tilt E -1141.989931551005 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237820901880 angle -178.264719 labels none return E -1139.891523613835 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236523767798 angle -88.794612 labels none class No change
RUN draw-47 P3 b 16 tilt E -1141.479156295205 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236961060707 angle 167.142484 labels H(8,0) -1 return E -1139.891523613834 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.236523767798 angle 80.407547 labels none class Sheds
RUN draw-47 P3 b 18 tilt E -1144.092311425093 set [] index 0 zero 1 lambda1 0.238368038900 angle -138.617254 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1144.021360602476 set [] index 0 zero 1 lambda1 0.238062489951 angle -43.690309 labels none class Erases to ground
RUN draw-47 P3 b 20 tilt E -1141.567946406391 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.236850649442 angle 166.983678 labels H(10,0) -1 return E -1139.954094433720 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.236327797642 angle 79.088041 labels none class Sheds
ROW END draw-47
LETTER1 draw 48
SETTLE draw 48 ground E -1139.069702128425 set [] index 0 zero 1 labels none PASS
SETTLE draw 48 X0 E -1135.030162476853 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 48 P3 E -1133.765465094543 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-48 ground b 16 tilt E -1139.117824138176 set [] index 0 zero 1 lambda1 0.241111811827 angle 137.211570 labels none return E -1139.069702128425 set [] index 0 zero 1 lambda1 0.241677738383 angle 44.367869 labels none class No change
RUN draw-48 ground b 18 tilt E -1139.062990309066 set [] index 0 zero 1 lambda1 0.241483515417 angle -135.981633 labels none return E -1139.069702128425 set [] index 0 zero 1 lambda1 0.241677738384 angle -43.517988 labels none class No change
RUN draw-48 ground b 20 tilt E -1139.172421186695 set [] index 0 zero 1 lambda1 0.241155017094 angle 138.537543 labels none return E -1139.069702128425 set [] index 0 zero 1 lambda1 0.241677738385 angle 45.036338 labels none class No change
RUN draw-48 X0 b 16 tilt E -1136.729975991847 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239809815713 angle 167.978368 labels none return E -1135.030162476853 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240038474515 angle 76.496471 labels none class No change
RUN draw-48 X0 b 18 tilt E -1137.182476513592 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.237845005902 angle 178.448136 labels none return E -1135.030162476853 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240038474514 angle 85.802116 labels none class No change
RUN draw-48 X0 b 20 tilt E -1137.171841499911 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.233141078542 angle -178.634265 labels none return E -1135.030162476853 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240038474515 angle -82.825817 labels none class No change
RUN draw-48 P3 b 16 tilt E -1136.729975991847 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239809815711 angle 167.978368 labels H(8,0) -1 return E -1135.030162476853 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240038474515 angle 76.496471 labels none class Sheds
RUN draw-48 P3 b 18 tilt E -1139.062990309066 set [] index 0 zero 1 lambda1 0.241483515417 angle -135.981633 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1139.069702128425 set [] index 0 zero 1 lambda1 0.241677738384 angle -43.517988 labels none class Erases to ground
RUN draw-48 P3 b 20 tilt E -1136.692092172992 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239652970479 angle 169.036731 labels H(10,0) -1 return E -1134.931196028316 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239975541059 angle 77.112133 labels none class Sheds
ROW END draw-48
LETTER1 draw 49
SETTLE draw 49 ground E -1134.648971840740 set [] index 0 zero 1 labels none PASS
SETTLE draw 49 X0 E -1130.517122790694 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
SETTLE draw 49 P3 E -1129.324857834270 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
RUN draw-49 ground b 16 tilt E -1134.696571635070 set [] index 0 zero 1 lambda1 0.240978616210 angle 134.582602 labels none return E -1134.648971840740 set [] index 0 zero 1 lambda1 0.240874111181 angle 47.182129 labels none class No change
RUN draw-49 ground b 18 tilt E -1134.650989980310 set [] index 0 zero 1 lambda1 0.241003493917 angle -137.138824 labels none return E -1134.648971840740 set [] index 0 zero 1 lambda1 0.240874111180 angle -42.674983 labels none class No change
RUN draw-49 ground b 20 tilt E -1134.642027971658 set [] index 0 zero 1 lambda1 0.241072126799 angle 136.624214 labels none return E -1134.648971840740 set [] index 0 zero 1 lambda1 0.240874111181 angle 42.861163 labels none class No change
RUN draw-49 X0 b 16 tilt E -1132.143819014273 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239216081657 angle 167.336764 labels none return E -1130.517122790694 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238516235872 angle 81.440847 labels none class No change
RUN draw-49 X0 b 18 tilt E -1132.680496345337 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240120819234 angle 178.059544 labels none return E -1130.517122790694 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238516235871 angle 83.057291 labels none class No change
RUN draw-49 X0 b 20 tilt E -1132.607509664047 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.235328612343 angle -178.297972 labels none return E -1130.517122790694 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238516235871 angle -82.219603 labels none class No change
RUN draw-49 P3 b 16 tilt E -1132.143819014273 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.239216081657 angle 167.336764 labels H(8,0) -1 return E -1130.517122790694 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238516235872 angle 81.440847 labels none class Sheds
RUN draw-49 P3 b 18 tilt E -1132.680496345337 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.240120819250 angle 178.059544 labels H(8,0) -1 return E -1130.517122790694 set [9, 10, 141, 142] index 0 zero 1 lambda1 0.238516235871 angle 83.057291 labels none class Sheds
RUN draw-49 P3 b 20 tilt E -1132.192131717818 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.239503154871 angle 168.953365 labels H(10,0) -1 return E -1130.483069689005 set [8, 9, 140, 141] index 0 zero 1 lambda1 0.238789524136 angle 76.263585 labels none class Sheds
ROW END draw-49
LETTER2
RUN replay P3 b 18 tilt E -1138.096970928477 set [] index 0 zero 1 lambda1 0.242890440448 angle -136.312389 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 return E -1138.056800749073 set [] index 0 zero 1 lambda1 0.243348208381 angle -45.000000 labels none class Erases to ground
REPLAY MATCH
REPLAY HASH run b935e2cd1967951ff3c2048f6fddded0485a69b24358ea817e187f5841be1687
REPLAY HASH replay b935e2cd1967951ff3c2048f6fddded0485a69b24358ea817e187f5841be1687
DRAW REPLAY 0 MATCH
DRAW REPLAY 49 MATCH
LETTER2 PASS
LETTER3
ANSWER Erases to ground
FILE READ
PRIOR Ground stays HIT bonds 
PRIOR X0's edge MISS b 20 class No change set [9, 10, 141, 142]
PRIOR P3's side bonds HIT
PRIOR The middle set HIT b16 [9, 10, 141, 142] b18 [] b20 [8, 9, 140, 141]
PRIOR Draws stay with the clean class MISS X0 b 18 clean No change counted 50 differ 14; X0 b 20 clean No change counted 50 differ 16; P3 b 18 clean Erases to ground counted 50 differ 33
PRIOR Off the cut HIT cells 
WALL 485.830 s
ET 2026-11-07 17:16:43 -05:00
DONE
