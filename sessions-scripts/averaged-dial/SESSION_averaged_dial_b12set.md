SEAL e148016a6a4bfe327b87bbd93324bd4cb2b66b67d6f1714fe3addc1b4c9a0c62
MARKS cf6ee7b5774ca035b960d9f6212dd8f434ec4878e8e4fda6af54af4a3dc7b819
MARK ROW A=T B=F C=T D=T E=F F=T G=T H=F I=T J=F K=T L=T
SCRIPT 5d3798678816429646853c147f00cfb31a12d017f18bd91acc47fbe4f6997542
PYTHON 3.12.10
NUMPY 2.5.3
THREADS OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
TABLE 73a3ef2990f28abc9a4ad4fb1550874504b7bb4595a39542f09cc9ef43a73256
HASH SHAPE_LIB.py PASS
HASH SHAPE_LIB_CHECK.py PASS
HASH PLAIN_FFXY_PROBE.py PASS
HASH PARKED_2x2.npy PASS
HASH drawing_card_v2.py PASS
HASH GROUND_chiralA_H05.npy PASS
HASH PARKED_3x2_t060.npy PASS
HASH OUTCOME_triple_backgrounds.md PASS
HASH AD_REF.py PASS
HASH AD_REF.out PASS
HASH AD_ANCHORS.py PASS
HASH AD_ANCHORS.out PASS
BUFFER GROUND_chiralA_H05.npy PASS
BUFFER PARKED_3x2_t060.npy PASS
CODE PASS hash 73a3ef2990f28abc9a4ad4fb1550874504b7bb4595a39542f09cc9ef43a73256
ANCHORTABLE PASS rows 25
SCORER PASS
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

ALL PASS   wall 233 s
LIBRARY ALL PASS
SETTINGS iso PASS E -1112.453238188528
G096 1.6666666666648284
J bonds 18 1.000 20 1.000 21 0.817 285 0.817
BASE G E -1011.508626095871 buf 806606fd1528989388f051cfd1ea36dce71f99e1a033b40ca9ce98a79277c639
BASE X labels none E -1007.825226825365
PATTERN TB06 triple 100010 cells (2,0) (6,0) (6,4) (6,8) (10,4) E -993.742385165062 buf 629dbf0d7e5ef17b8b303267e852f064841a7c6a17a7112ad1d26886b007bd78
KB GROUND 10 1.741657373 106 1.741657373 202 1.741657373 12 1.741657373 108 1.741657373 204 1.741657373
KB B06 10 1.501697084 106 1.466960987 202 1.470858523 12 1.466960987 108 1.501697084 204 1.470858523
KB PASS
PATTERN B12 triple 100011 cells (2,0) (6,0) (6,4) (6,8) (10,4) (10,8) E -990.310737492025 buf 02adf6152644ccab3c708d77d765cdf006adc75e636ecce69203e388fcecd529
DRIVE B12 column 6 12 -1 108 -1 204 -1
RAISED B12 10 0.980000 106 0.980000 202 0.980000
PROBE B12 letter0 level 0.980000 held pass True other none stray none index 0 zero 1 E -988.138177575398 buf ff6982548dc87ad3de45d3d4bad55c3923dbebddde0f179742774af35247d936
FATES B12 (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS B12 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1
STUCK B12 (6,0) (6,4) (6,8) slope no CONTAMINATED
KB B12 6.2 10 0.931129802612 106 0.505625737785 202 0.505625737785 12 1.422773231447 108 1.251265583998 204 1.251265583998
KB B12 2pi 10 0.902053951796 106 0.386072744130 202 0.386072744129 12 1.397839367287 108 1.153751314402 204 1.153751314402
KB B12 Return 10 0.902053951796 106 0.386072744130 202 0.386072744129 12 1.397839367287 108 1.153751314402 204 1.153751314402
DX B12 (6,0) 2.580754576971 Dk 0.902053951796 K2pi 0.902053951796 fall 0.029075850816
DX B12 (6,4) 0.268630494580 Dk 0.386072744130 K2pi 0.386072744130 fall 0.119552993655
DX B12 (6,8) 0.268630494577 Dk 0.386072744129 K2pi 0.386072744129 fall 0.119552993656
REQUIRE FAIL b12 end set
STOP b12 end set
OUTCOME aa91aa81997a350f1ac0b6c5ceef4b7aa6da219cef508917492ffee10aafed5d bytes 11040 CR 0 LF 235
WALL 247.458 s
ET 2026-12-03 04:26:08 -05:00
VERDICT INCONCLUSIVE
FAILED
