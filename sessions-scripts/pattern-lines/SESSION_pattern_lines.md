SEAL a911323b0c945eb7613f7a514919e7c5ce5bfe021003693a1616db59f3ad991d
MARKS 9b98d8aadbedfe23eb39413102d19aacd43225394cce039e0dcc710f975d9661
READINGS written
MARK ROW A=T B=T C=T D=F E=T F=T G=T H=T I=T J=T K=F L=F M=T N=T O=T P=T Q=T R=T S=T T=T U=T V=T
SCRIPT cba7cb2dd599d9bfed4b84f035357730ee1984d7978370037c907425b3af86d7
THREADS OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
HASH SHAPE_LIB.py PASS
HASH SHAPE_LIB_CHECK.py PASS
HASH PLAIN_FFXY_PROBE.py PASS
HASH PARKED_2x2.npy PASS
HASH drawing_card_v2.py PASS
HASH OUTCOME_erase_spec.md PASS
HASH desk_outcome_breakdown_erase_spec.zip PASS
HASH desk_pattern_sweep_erase.zip PASS
HASH PATTERN_SWEEP.py PASS
HASH MODEL_REF.py PASS
HASH MODEL_REF.out PASS
HASH PL_ANCHORS.py PASS
HASH PL_ANCHORS.out PASS
HASH desk_repeat_erase.zip PASS
HASH desk_dial.zip PASS
HASH desk_followup_overshoot.zip PASS
HASH desk_overshoot20.zip PASS
HASH GROUND_chiralA_H05.npy PASS
HASH PARKED_3x2_t060.npy PASS
BUFFER GROUND_chiralA_H05.npy PASS
BUFFER PARKED_3x2_t060.npy PASS
MODEL PASS vectors 6 projections 20 sweeps 15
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
BASE X tilt H(8,0) -1 labels none E -1007.825226825365
PATTERN C1 cells (2,0) (6,0) (6,4) (6,8) E -997.297443523835 buf e36d4d5659365f3e387572471013d4d2536a2547cc13ff9d92e78516fb5441de
DRIVE C1 column 6 12 -1 108 -1 204 -1
ANCHOR START C1 E -997.297443523835 buf e36d4d5659365f3e387572471013d4d2536a2547cc13ff9d92e78516fb5441de desk e36d4d5659365f3e same
ANCHOR END C1 E -1007.825226825364 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf e369c3399ef4f01f4af4ecce3fdd76bffacaf2e122f358f3b106cf839f537aa7 desk 87eb7bb2f0b94b3a differs
ANCHOR CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,0) +1, H(5,4) +1, H(5,8) +1
PATTERN C2 cells (2,0) (6,0) (6,4) (6,8) (10,4) (10,8) E -990.310737492025 buf 02adf6152644ccab3c708d77d765cdf006adc75e636ecce69203e388fcecd529
DRIVE C2 column 6 12 -1 108 -1 204 -1
ANCHOR START C2 E -990.310737492025 buf 02adf6152644ccab3c708d77d765cdf006adc75e636ecce69203e388fcecd529 desk 02adf6152644ccab same
ANCHOR END C2 E -1000.529369327258 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf 9811f48c96a7f3a43ea3926b5f165e5a81b23cfe8d72bc3b0b2777f3701dfda6 desk 798db1e79aeed401 differs
ANCHOR CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 | 5.7: H(5,0) +1
PATTERN C3 cells (2,0) (2,4) (2,8) (6,0) (6,4) (6,8) E -990.608123794710 buf def8740e25ca394598de2f5e3f0b5dde8336af6621e58f6d2a0e857515f3a751
DRIVE C3 column 6 12 -1 108 -1 204 -1
ANCHOR START C3 E -990.608123794710 buf def8740e25ca394598de2f5e3f0b5dde8336af6621e58f6d2a0e857515f3a751 desk def8740e25ca3945 same
ANCHOR END C3 E -1000.826398916577 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf 88f1174f313567fa61fa8ea77c54ea0e51401b4b6e8c7cf56d6e96c55b6c46da desk 88f1174f313567fa same
ANCHOR CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,0) +1, H(5,4) +1, H(5,8) +1
PATTERN C4 cells (6,0) (6,4) (6,8) (10,0) (10,4) (10,8) E -990.608123794709 buf de70aaa6d8b0f280ec837988c118bd11d61c208d6991297f57caa2955fdba30c
DRIVE C4 column 6 12 -1 108 -1 204 -1
ANCHOR START C4 E -990.608123794709 buf de70aaa6d8b0f280ec837988c118bd11d61c208d6991297f57caa2955fdba30c desk de70aaa6d8b0f280 same
ANCHOR END C4 E -1000.826398916578 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf 2bc934502c25f592d5f7de8634bed6be16fadc1188efe117508e0e1c6fa406e8 desk 2bc934502c25f592 same
ANCHOR CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,0) +1, H(5,4) +1, H(5,8) +1
PATTERN C5 cells (2,4) (2,8) (6,0) (6,4) (6,8) (10,0) E -990.310737492025 buf 15ddf4aae481ed718f8aafa68e268dd066e9ce1dab418af3738a6558a0173ae3
DRIVE C5 column 6 12 -1 108 -1 204 -1
ANCHOR START C5 E -990.310737492025 buf 15ddf4aae481ed718f8aafa68e268dd066e9ce1dab418af3738a6558a0173ae3 desk 15ddf4aae481ed71 same
ANCHOR END C5 E -1000.529369327257 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf 02397f624ee670d51fc4dd6f3447ab338ceab24d74399b8d1e6a034ca8481567 desk 02397f624ee670d5 same
ANCHOR CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.5: H(5,0) +1 | 5.9: H(5,4) +1, H(5,8) +1
PATTERN C6 cells (2,4) (6,0) (6,4) (6,8) E -997.297443523835 buf a22dee1743f63dd90199e2ef7ed958dcec64ed6ebb2894af32862616319fdeea
DRIVE C6 column 6 12 -1 108 -1 204 -1
ANCHOR START C6 E -997.297443523835 buf a22dee1743f63dd90199e2ef7ed958dcec64ed6ebb2894af32862616319fdeea desk a22dee1743f63dd9 same
ANCHOR END C6 E -1007.825226825365 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf 3d20c47a1119a2c7437ddb862052991f1b95b9eeb99850f8ccfbb6ae4f8a6a0e desk b97234b4fec1650a differs
ANCHOR CROSS C6 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,0) +1, H(5,4) +1, H(5,8) +1
PATTERN C7 cells (2,0) (2,4) (6,0) (6,4) (6,8) (10,0) E -990.543066842496 buf 6a447d25933312168e69dbba06da4836b7953a205e1224d336e0e2b0637d38ad
DRIVE C7 column 6 12 -1 108 -1 204 -1
ANCHOR START C7 E -990.543066842496 buf 6a447d25933312168e69dbba06da4836b7953a205e1224d336e0e2b0637d38ad desk 6a447d2593331216 same
ANCHOR END C7 E -1000.761938761056 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf 412e202757069be36cd95c48ce83c4613f7004bd1ab1b902a594d3c6fc6aaf85 desk 412e202757069be3 same
ANCHOR CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,0) +1, H(5,4) +1, H(5,8) +1
PATTERN C8 cells (2,0) (6,0) (6,8) E -1000.761938761056 buf cbb06f9a883d5c4c4750f795ed372831ed9d8b8edcc4ddcb4599733c3b40094b
DRIVE C8 column 6 12 -1 108 -1 204 -1
ANCHOR START C8 E -1000.761938761056 buf cbb06f9a883d5c4c4750f795ed372831ed9d8b8edcc4ddcb4599733c3b40094b desk cbb06f9a883d5c4c same
ANCHOR END C8 E -1007.825226825365 labels H(5,0) +1, H(6,0) -1, H(5,8) +1, H(6,8) -1 buf d5c831bdd6c4f7548951bc5a547bbab2caf727453dcb53c9114da35e8b70dc41 desk d5c831bdd6c4f754 same
ANCHOR CROSS C8 3.3: H(6,0) -1 | 3.4: H(6,8) -1 | 5.4: H(5,8) +1 | 5.7: H(5,0) +1
PATTERN C9 cells (2,0) (2,8) (6,4) (10,0) (10,4) (10,8) E -990.310737492025 buf 75a0bc251b1e5abe309945218ec75e6d79776539b9a0221d3b4b6ffe966c0cc3
DRIVE C9 column 10 20 -1 116 -1 212 -1
ANCHOR START C9 E -990.310737492025 buf 75a0bc251b1e5abe309945218ec75e6d79776539b9a0221d3b4b6ffe966c0cc3 desk 75a0bc251b1e5abe same
ANCHOR END C9 E -1000.529369327257 labels H(9,0) +1, H(10,0) -1, H(9,4) +1, H(10,4) -1, H(9,8) +1, H(10,8) -1 buf 4d3661966214e62e64b2c5de606d39914fbe17a2f7d3972e98887aa28774f0e3 desk 4d3661966214e62e same
ANCHOR CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1 | 5.7: H(9,4) +1
PATTERN C10 cells (2,4) (2,8) (6,0) (6,4) (6,8) (10,0) (10,4) (10,8) E -983.982157595419 buf ac7dce8087606b936e866d52087a957ca29671aba29b1ae799ea43050705c3d6
DRIVE C10 column 6 12 -1 108 -1 204 -1
ANCHOR START C10 E -983.982157595419 buf ac7dce8087606b936e866d52087a957ca29671aba29b1ae799ea43050705c3d6 desk ac7dce8087606b93 same
ANCHOR END C10 E -993.891709871298 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf a2617aece13770cc46cc40d23c522ca327f1c8b6bd64c2338149b7ff7f3cbdae desk a2617aece13770cc same
ANCHOR CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.6: H(5,0) +1 | 5.8: H(5,4) +1, H(5,8) +1
PATTERN C11 cells (2,8) (6,0) (6,4) (6,8) E -997.297443523835 buf a8cd7a54c6c04bf0909c08ae6d1a7864ebb59af745e1bf7d483a39e4fd79d3cc
DRIVE C11 column 6 12 -1 108 -1 204 -1
ANCHOR START C11 E -997.297443523835 buf a8cd7a54c6c04bf0909c08ae6d1a7864ebb59af745e1bf7d483a39e4fd79d3cc desk a8cd7a54c6c04bf0 same
ANCHOR END C11 E -1007.825226825365 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf 581cedd614946ed2991d56168401fb7ec52008eece5ce581ec8f157afea459ab desk 581cedd614946ed2 same
ANCHOR CROSS C11 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,0) +1, H(5,4) +1, H(5,8) +1
PATTERN R1 cells (2,0) (6,0) (6,8) (10,0) E -997.465555196385 buf 05d261c0faca26f892561b6f89b2a21f29069c34dd5c3a71c2d3ebddde51e7b5
DRIVE R1 row 0 2 +1 10 +1 18 +1
ANCHOR START R1 E -997.465555196385 buf 05d261c0faca26f892561b6f89b2a21f29069c34dd5c3a71c2d3ebddde51e7b5 desk 05d261c0faca26f8 same
ANCHOR END R1 E -1007.825226825365 labels H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1 buf 52d1836cfeb541422efa808f1c2f79d7a06e84b320d90ef9618b80b6159e2b66 desk 52d1836cfeb54142 same
ANCHOR CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 | 5.6: H(6,0) -1
PATTERN R2 cells (2,0) (6,0) (10,0) (10,8) E -997.465555196385 buf 9c536b07fe78167365fd2a416980136dcf0709f38365e62d9886855290ad15b1
DRIVE R2 row 0 2 +1 10 +1 18 +1
ANCHOR START R2 E -997.465555196385 buf 9c536b07fe78167365fd2a416980136dcf0709f38365e62d9886855290ad15b1 desk 9c536b07fe781673 same
ANCHOR END R2 E -1007.825226825365 labels H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1 buf 2ae31f2e82b551eebec53f43fc82adf4a9569b3e10acf38137853fef988dfd50 desk 2ae31f2e82b551ee same
ANCHOR CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(6,0) -1 | 5.0: H(2,0) -1 | 5.6: H(10,0) -1
PATTERN R3 cells (2,0) (2,8) (6,0) (10,0) E -997.465555196385 buf 66928fde32f12980a6ceeb3658b6a438e786da3c6a5359c1c55dc0251bf8938d
DRIVE R3 row 0 2 +1 10 +1 18 +1
ANCHOR START R3 E -997.465555196385 buf 66928fde32f12980a6ceeb3658b6a438e786da3c6a5359c1c55dc0251bf8938d desk 66928fde32f12980 same
ANCHOR END R3 E -1007.825226825365 labels H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1 buf a792daec05b6b3e04482cad177ebc16f54a241888e0d2da4abe223249e37e5b6 desk a792daec05b6b3e0 same
ANCHOR CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(6,0) -1 | 5.6: H(2,0) -1
PATTERN R4 cells (2,0) (2,8) (6,0) (6,4) (10,0) (10,8) E -990.395025223964 buf 1aa222075a81190dae3657598f597e3a8d3548fc38444ca6c4ff82e01de9d438
DRIVE R4 row 0 2 +1 10 +1 18 +1
ANCHOR START R4 E -990.395025223964 buf 1aa222075a81190dae3657598f597e3a8d3548fc38444ca6c4ff82e01de9d438 desk 1aa222075a81190d same
ANCHOR END R4 E -1000.613013636274 labels H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1 buf f773034e0d77babf76f5e48e3553c941b8bde40f8554b88252f31d361434cf55 desk f773034e0d77babf same
ANCHOR CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 | 5.5: H(6,0) -1
PATTERN R5 cells (2,0) (2,4) (6,0) (6,8) (10,0) (10,4) E -990.395025223964 buf 5cc79d28307ba399288208b0d215c6115026bd64f64930b6d4e977bac9a2b62a
DRIVE R5 row 0 2 +1 10 +1 18 +1
ANCHOR START R5 E -990.395025223964 buf 5cc79d28307ba399288208b0d215c6115026bd64f64930b6d4e977bac9a2b62a desk 8c255148a6627e71 differs
ANCHOR END R5 E -1000.613013636274 labels H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1 buf 20e9007760dd53483c1acf82c691ef3b2a0ba56eadf1fd955079067ce9d92e5b desk 7d569604b3ce20ec differs
ANCHOR CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 | 5.5: H(6,0) -1
PATTERN R6 cells (2,0) (2,8) (6,4) (6,8) (10,4) (10,8) E -990.395025223964 buf b075ec24fb767f7f9b527997a135c6ab5d13a496f487b98119510374e0efdc32
DRIVE R6 row 8 194 +1 202 +1 210 +1
ANCHOR START R6 E -990.395025223964 buf b075ec24fb767f7f9b527997a135c6ab5d13a496f487b98119510374e0efdc32 desk b075ec24fb767f7f same
ANCHOR END R6 E -1000.613013636274 labels H(1,8) +1, H(2,8) -1, H(5,8) +1, H(6,8) -1, H(9,8) +1, H(10,8) -1 buf 98c81c154b0495f6dc742d64fc2ce7fa6d82ed1e3616b71eb0324de55f9461e7 desk 98c81c154b0495f6 same
ANCHOR CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(10,8) -1 | 5.0: H(6,8) -1 | 5.5: H(2,8) -1
PATTERN R7 cells (2,0) (2,4) (2,8) (6,0) (6,8) (10,0) (10,4) (10,8) E -983.982157595419 buf c121f43890dbc602e5409ad68efd71caa805c98959869bd14bcf0b854390af18
DRIVE R7 row 0 2 +1 10 +1 18 +1
ANCHOR START R7 E -983.982157595419 buf c121f43890dbc602e5409ad68efd71caa805c98959869bd14bcf0b854390af18 desk c121f43890dbc602 same
ANCHOR END R7 E -994.059601595651 labels H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1 buf f3ed596d28122f04bb9dca5ec3460a0447eec41835d858983c9acd9b55ead37c desk f3ed596d28122f04 same
ANCHOR CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(6,0) -1 | 5.0: H(10,0) -1 | 5.6: H(2,0) -1
PATTERN R8 cells (2,0) (2,8) (6,0) (6,4) (6,8) (10,0) E -990.543066842496 buf 41284408ffb692e2c5d00c59ec757eb67bf9736a5449f96eaaedb11a61a1a225
DRIVE R8 row 0 2 +1 10 +1 18 +1
ANCHOR START R8 E -990.543066842496 buf 41284408ffb692e2c5d00c59ec757eb67bf9736a5449f96eaaedb11a61a1a225 desk 41284408ffb692e2 same
ANCHOR END R8 E -1000.761938761056 labels H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1 buf 97c9c7f9452ed572df78c0e325ad4d724fc1d0ed36f95f3752c77b68073f8e78 desk 97c9c7f9452ed572 same
ANCHOR CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 | 5.7: H(6,0) -1
PATTERN R-low cells (2,0) (2,4) (2,8) (6,0) (6,4) (6,8) (10,0) E -987.233428656443 buf 962160a159912d610778cba9005c39cb1715ffaa408e831b850aa27fee4d664f
DRIVE R-low row 0 2 +1 10 +1 18 +1
ANCHOR START R-low E -987.233428656443 buf 962160a159912d610778cba9005c39cb1715ffaa408e831b850aa27fee4d664f desk 962160a159912d61 same
ANCHOR END R-low E -997.382022010195 labels H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1 buf 7ce2d2cfe6d2bbe4d618a8aed7b682ce359d4721e80c1af53888952fbe58430e desk 7ce2d2cfe6d2bbe4 same
ANCHOR CROSS R-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 | 5.7: H(6,0) -1
PATTERN T-none cells (6,0) (6,4) (6,8) E -1000.826398916578 buf e609a76f521d17df9fb5cf47687709ce13e732af530ff39bb7b83a43f7d51648
DRIVE T-none column 6 12 -1 108 -1 204 -1
ANCHOR START T-none E -1000.826398916578 buf e609a76f521d17df9fb5cf47687709ce13e732af530ff39bb7b83a43f7d51648 desk e609a76f521d17df same
ANCHOR END T-none E -1011.508626095871 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf bde35464ce6db3d7067c9174dce628a919ec27575e32e60a0b9d5703a8f61bed desk 9a4c592cdb2cdbbc differs
ANCHOR CROSS T-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,0) +1, H(5,4) +1, H(5,8) +1
PATTERN T-full cells (2,0) (2,4) (2,8) (6,0) (6,4) (6,8) (10,0) (10,4) (10,8) E -980.853194417774 buf c904c18c1c149a728ffc561829c9c1dc860cbf4c52b238669cd3a301474c0182
DRIVE T-full column 6 12 -1 108 -1 204 -1
ANCHOR START T-full E -980.853194417774 buf c904c18c1c149a728ffc561829c9c1dc860cbf4c52b238669cd3a301474c0182 desk e726075e267f8a40 differs
ANCHOR END T-full E -990.608123794710 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf 138abf0c0b57c9218c695bb3463bb16cb969485ee47451796c3a3778d22d1304 desk 138abf0c0b57c921 same
ANCHOR CROSS T-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,0) +1, H(5,4) +1, H(5,8) +1
PATTERN T-W cells (2,0) (2,8) (6,0) (6,4) (6,8) (10,4) E -990.310737492026 buf 6404c75c4216455817fd92c6a979ef8d72ed2f2b03d795f9987461f6e16af04b
DRIVE T-W column 6 12 -1 108 -1 204 -1
ANCHOR START T-W E -990.310737492026 buf 6404c75c4216455817fd92c6a979ef8d72ed2f2b03d795f9987461f6e16af04b desk 6404c75c42164558 same
ANCHOR END T-W E -1000.529369327257 labels H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1 buf eb42fb3d38207a68a99f2b0471dd146a4e2f335ce2923cc7a1c491c1f5a95655 desk 1fbd43ad3e9fd375 differs
ANCHOR CROSS T-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1 | 5.9: H(5,0) +1, H(5,8) +1
PATTERN RP-full borrowed line row 0
DRIVE RP-full row 0 2 +1 10 +1 18 +1
ANCHOR START RP-full E -980.853194417774 buf c904c18c1c149a728ffc561829c9c1dc860cbf4c52b238669cd3a301474c0182 desk e726075e267f8a40 differs
ANCHOR END RP-full E -990.860128312507 labels H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1 buf 6be5e6143538880b6b13614371e96e57c1a84a9b2c72777100f5c2919d761616 desk 6be5e6143538880b same
ANCHOR CROSS RP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.6: H(2,0) -1, H(6,0) -1, H(10,0) -1
PATTERN RP-none cells (2,0) (6,0) (10,0) E -1001.078421414984 buf a6054a61edd768ef093f50791ab060ba9e3e5a5a95beaca76ff15c5459d166eb
DRIVE RP-none row 0 2 +1 10 +1 18 +1
ANCHOR START RP-none E -1001.078421414984 buf a6054a61edd768ef093f50791ab060ba9e3e5a5a95beaca76ff15c5459d166eb desk a6054a61edd768ef same
ANCHOR END RP-none E -1011.508626095871 labels H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1 buf daef36a8ffa102f26931da1bcc7709f21fa35ba123fd2bc9aac821cc695c1f22 desk 916e238290f2974a differs
ANCHOR CROSS RP-none 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(6,0) -1, H(10,0) -1
DRIVE over C1 column 6 12 -1 108 -1 204 -1
ANCHOR RELEASE C1 0.007653 rung 2pi pass 2pi E -1007.825226825365
ANCHOR OVER C1 cross none
DRIVE over C2 column 6 12 -1 108 -1 204 -1
ANCHOR RELEASE C2 0.007588 rung 2pi pass 2pi E -1000.529369327258
ANCHOR OVER C2 cross none
DRIVE over C3 column 6 12 -1 108 -1 204 -1
ANCHOR RELEASE C3 0.007677 rung 2pi pass 2pi E -1000.826398916578
ANCHOR OVER C3 cross none
DRIVE over C4 column 6 12 -1 108 -1 204 -1
ANCHOR RELEASE C4 0.007547 rung 2pi pass 2pi E -1000.826398916578
ANCHOR OVER C4 cross none
DRIVE over C6 column 6 12 -1 108 -1 204 -1
ANCHOR RELEASE C6 0.007653 rung 2pi pass 2pi E -1007.825226825365
ANCHOR OVER C6 cross none
DRIVE over C7 column 6 12 -1 108 -1 204 -1
ANCHOR RELEASE C7 0.007633 rung 2pi pass 2pi E -1000.761938761056
ANCHOR OVER C7 cross none
DRIVE over C8 column 6 12 -1 108 -1 204 -1
ANCHOR RELEASE C8 0.007653 rung 2pi pass 2pi E -1007.825226825365
ANCHOR OVER C8 cross none
DRIVE over C11 column 6 12 -1 108 -1 204 -1
ANCHOR RELEASE C11 0.007653 rung 2pi pass 2pi E -1007.825226825365
ANCHOR OVER C11 cross none
DRIVE over R1 row 0 2 +1 10 +1 18 +1
ANCHOR RELEASE R1 0.006945 rung 2pi pass 2pi E -1007.825226825365
ANCHOR OVER R1 cross none
DRIVE over R3 row 0 2 +1 10 +1 18 +1
ANCHOR RELEASE R3 0.006945 rung 2pi pass 2pi E -1007.825226825365
ANCHOR OVER R3 cross none
DRIVE over R4 row 0 2 +1 10 +1 18 +1
ANCHOR RELEASE R4 0.006936 rung 2pi pass 2pi E -1000.613013636274
ANCHOR OVER R4 cross none
DRIVE over R5 row 0 2 +1 10 +1 18 +1
ANCHOR RELEASE R5 0.006936 rung 2pi pass 2pi E -1000.613013636274
ANCHOR OVER R5 cross none
DRIVE over R7 row 0 2 +1 10 +1 18 +1
ANCHOR RELEASE R7 0.006927 rung 2pi pass 2pi E -994.059601595651
ANCHOR OVER R7 cross none
DRIVE over R8 row 0 2 +1 10 +1 18 +1
ANCHOR RELEASE R8 0.006936 rung 2pi pass 2pi E -1000.761938761057
ANCHOR OVER R8 cross none
DRIVE over R-low row 0 2 +1 10 +1 18 +1
ANCHOR RELEASE R-low 0.006931 rung 2pi pass 2pi E -997.382022010194
ANCHOR OVER R-low cross none
DRIVE over T-none column 6 12 -1 108 -1 204 -1
ANCHOR RELEASE T-none 0.007642 rung 2pi pass 2pi E -1011.508626095871
ANCHOR OVER T-none cross none
DRIVE over T-full column 6 12 -1 108 -1 204 -1
ANCHOR RELEASE T-full 0.007582 rung 2pi pass 2pi E -990.608123794709
ANCHOR OVER T-full cross none
DRIVE over RP-full row 0 2 +1 10 +1 18 +1
ANCHOR RELEASE RP-full 0.006923 rung 2pi pass 2pi E -990.860128312507
ANCHOR OVER RP-full cross none
PACE anchors wall 431.312 s runs 2367
LETTER0 PASS
DRIVE C1 column 6 12 -1 108 -1 204 -1
RAISED C1 10 0.977380
PROBE C1 scored-low level 0.977380 held call ERASED agree no pass True other none stray none index 0 zero 1 E -1003.793069130077 buf 4d0353a4739cddfe0d7cdc1f3da067c9c4656bcf058d0a0ba318dc66329b80f6
FATES C1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1
DRIVE C1 column 6 12 -1 108 -1 204 -1
RAISED C1 10 0.978180
PROBE C1 scored-high level 0.978180 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -1003.786971887343 buf 47abcc1100bac44e9eefad71f9f0a890f4c233da00e44dc31ba99c8c46b591d3
FATES C1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1
DRIVE C1 column 6 12 -1 108 -1 204 -1
RAISED C1 10 0.971780
PROBE C1 bisect level 0.971780 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.774589219477 buf 1b9bf6be122d4776f937afbeb0aa09a607350177e7fe7355ab0422a8d9a89f98
FATES C1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 6.1: H(5,0) +1
DRIVE C1 column 6 12 -1 108 -1 204 -1
RAISED C1 10 0.983780
PROBE C1 bisect level 0.983780 held call - agree - pass True other none stray none index 0 zero 1 E -1003.746812857518 buf fbcc9e2472a365357b74c489dd1373bfaec5de71907cbc8349b50681753ddcf2
FATES C1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1
DRIVE C1 column 6 12 -1 108 -1 204 -1
RAISED C1 10 0.977780
PROBE C1 bisect level 0.977780 held call - agree - pass True other none stray none index 0 zero 1 E -1003.789999448512 buf 1b5a8a38f6c4e039c91e67ae434ab8cfb2f06297cde6572407f17415dce04215
FATES C1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1
DRIVE C1 column 6 12 -1 108 -1 204 -1
RAISED C1 10 0.974780
PROBE C1 bisect level 0.974780 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.761888434823 buf e0266f0cd71d250090abf71c93def67c3d0742f4fcb8b395c0e4b9957270c4f4
FATES C1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 6.2: H(5,0) +1
DRIVE C1 column 6 12 -1 108 -1 204 -1
RAISED C1 10 0.976280
PROBE C1 bisect level 0.976280 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.755567238908 buf e8a1cf3150b9f1c5d0d8883c167905cdf865635edf2ae62b5ac4d056c5962a2f
FATES C1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C1 column 6 12 -1 108 -1 204 -1
RAISED C1 10 0.977030
PROBE C1 bisect level 0.977030 held call - agree - pass True other none stray none index 0 zero 1 E -1003.795805289632 buf e74ebaea5bd10223cf37fa841ac66fef3764c3260adf068d0dc209c8c00a4ee1
FATES C1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1
DRIVE C1 column 6 12 -1 108 -1 204 -1
RAISED C1 10 0.976655
PROBE C1 bisect level 0.976655 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.753989966044 buf da84ecedd55ffe16ae12c4b9909755ad9448d77888b78e6567c9252054770645
FATES C1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C1 column 6 12 -1 108 -1 204 -1
RAISED C1 10 0.976843
PROBE C1 bisect level 0.976843 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.753201782569 buf d8f61d2efedb4e6964ed9fe7c190704cc321e63e27498fa044957c4cc14d04bb
FATES C1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C1 column 6 12 -1 108 -1 204 -1
RAISED C1 10 0.976936
PROBE C1 bisect level 0.976936 held call - agree - pass True other none stray none index 0 zero 1 E -1003.796551490842 buf b75c11d87300a806336e3430f9f01e05552f88f8b8ed17ea1adfe510e483240f
FATES C1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1
BISECT C1 LINE lo 0.976843 hi 0.976936 mid 0.976889 flags 0
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.976200
PROBE C2 scored-low level 0.976200 held call ERASED agree no pass True other none stray none index 0 zero 1 E -996.564723395076 buf 6b9b62d43b2909c1ce5e39d0c6b058ae6394a0e670fcc06a78d915a6c53fa9f9
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.977000
PROBE C2 scored-high level 0.977000 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.558830499131 buf 171e06bbcefed28d4c572190f4bc0bee77253f3d0a55674914287891fe201b36
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.970600
PROBE C2 bisect level 0.970600 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.483741143752 buf 8e4912e4794d042648f70840936aa9c51fd1d59b69293d4e36adf6bd8ef399fd
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 | 6.1: H(5,0) +1
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.982600
PROBE C2 bisect level 0.982600 held call - agree - pass True other none stray none index 0 zero 1 E -996.519508232207 buf 8cbdd340a5a62c499038de333eddbded2d96d344507790565e6defbf8c4d7b4f
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.976600
PROBE C2 bisect level 0.976600 held call - agree - pass True other none stray none index 0 zero 1 E -996.561763585240 buf 0660a3967e306a6aa0a088bae4cb44cc3f16c9a17665a05349a03475dfde440a
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.973600
PROBE C2 bisect level 0.973600 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.471007412275 buf 77875d8dc51701f0054b3f9637eca0f5aa28294a3519670c3fcfd0ab4d1f5e6e
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.975100
PROBE C2 bisect level 0.975100 held call - agree - pass True other none stray none index 0 zero 1 E -996.573061869627 buf a5e8f6a3a807b38a75ecb01a6b6924e7540bbe25480ce7a7cfe0e951a114b8d4
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.974350
PROBE C2 bisect level 0.974350 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.467836198330 buf 6c983483f4b497908af75d6ba00247f9c89c49bb22f7aad369b88fdcbf80699f
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.974725
PROBE C2 bisect level 0.974725 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.466252416440 buf b112cfd3af1c71a5c2a56f7922d1744eb71808628f007e8dc7c6536917e945e4
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.974913
PROBE C2 bisect level 0.974913 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.465460981152 buf 31ee07ec4d59c0254384e8f0f13b4d1f4b1ca07df6e9941c59dc2ef0fbb9864f
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.975006
PROBE C2 bisect level 0.975006 held call - agree - pass True other none stray none index 0 zero 1 E -996.573796397109 buf 4087f92346f34ffa09fd6efd7147195c5ac7ec9c326472e912a9762e14d97dab
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1
BISECT C2 LINE lo 0.974913 hi 0.975006 mid 0.974959 flags 0
DRIVE C3 column 6 12 -1 108 -1 204 -1
RAISED C3 10 0.979780
PROBE C3 scored-low level 0.979780 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.742088829263 buf 3363e5caf18bb950524b106b6673519908cc6a285ddfcd2c7b6b02116412a2f6
FATES C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C3 column 6 12 -1 108 -1 204 -1
RAISED C3 10 0.980580
PROBE C3 scored-high level 0.980580 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.663981333306 buf 63b87d84a6970e1b7311f4d71a9ea493a686dd9469f7062c0c24ea0e1dab329f
FATES C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1
DRIVE C3 column 6 12 -1 108 -1 204 -1
RAISED C3 10 0.974180
PROBE C3 bisect level 0.974180 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.765611562225 buf c19e019ff9deba004b3d29843bdeb3327ddc48d0fbf4f4ee0b87166f6667e779
FATES C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE C3 column 6 12 -1 108 -1 204 -1
RAISED C3 10 0.986180
PROBE C3 bisect level 0.986180 held call - agree - pass True other none stray none index 0 zero 1 E -996.622335480223 buf aa5072dda78929b49a31e27de6e5ff7af96eb9a165f914dc3df8fcbdfbf7506f
FATES C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1
DRIVE C3 column 6 12 -1 108 -1 204 -1
RAISED C3 10 0.980180
PROBE C3 bisect level 0.980180 held call - agree - pass True other none stray none index 0 zero 1 E -996.667213773458 buf b802f506927c7318c4c769b14735eb6757af5efb3e33ee57360c17ef102d0721
FATES C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1
DRIVE C3 column 6 12 -1 108 -1 204 -1
RAISED C3 10 0.977180
PROBE C3 bisect level 0.977180 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.752976645960 buf 16c5d6d96cc4148e875ec7845a4fd84d2a2c165c9b531b8ed35e84c5d4ab609a
FATES C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 6.2: H(5,0) +1
DRIVE C3 column 6 12 -1 108 -1 204 -1
RAISED C3 10 0.978680
PROBE C3 bisect level 0.978680 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.746688169365 buf 6bda43d75ce38ed59a2266a071b5154404547299bdfe62cdbbe10b409b67038c
FATES C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C3 column 6 12 -1 108 -1 204 -1
RAISED C3 10 0.979430
PROBE C3 bisect level 0.979430 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.743551137616 buf ef50502ce644bd41d532da5786a5b727d2cffb9672c2bb3dab58ba52dd82c172
FATES C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C3 column 6 12 -1 108 -1 204 -1
RAISED C3 10 0.979805
PROBE C3 bisect level 0.979805 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.741984418551 buf dd65c6d188e07d4b9b887b86c49c20f85a53546ca6b92dbba031473fac0e0796
FATES C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C3 column 6 12 -1 108 -1 204 -1
RAISED C3 10 0.979993
PROBE C3 bisect level 0.979993 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.741201507620 buf eb0ec5bfdb60781396adae953c4b6a5884a3831aaed6decc6a8d801bf0338ca5
FATES C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C3 column 6 12 -1 108 -1 204 -1
RAISED C3 10 0.980086
PROBE C3 bisect level 0.980086 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.740810164229 buf 2780227941845e99d867439808091fa13fbed0a9aa289ff2aa07ef45c6956117
FATES C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
BISECT C3 LINE lo 0.980086 hi 0.980180 mid 0.980133 flags 0
DRIVE C4 column 6 12 -1 108 -1 204 -1
RAISED C4 10 0.985720
PROBE C4 scored-low level 0.985720 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.717490246406 buf 6dca1b15672e1903ff7277c24ec262bc9111626b2c825f2e5c3d41bbab6b17b5
FATES C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C4 column 6 12 -1 108 -1 204 -1
RAISED C4 10 0.986520
PROBE C4 scored-high level 0.986520 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.376263167420 buf bb87e711a8c75eff66a0e500d8cde350534592bbfdc83e85351161989b65cc62
FATES C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1
DRIVE C4 column 6 12 -1 108 -1 204 -1
RAISED C4 10 0.980120
PROBE C4 bisect level 0.980120 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.740716928623 buf 0a5b9b8d69211f7a051750fa5d8faa4495a0836a3ad11aa51d1bcb19fcfb19ce
FATES C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 5.9: H(5,0) +1
DRIVE C4 column 6 12 -1 108 -1 204 -1
RAISED C4 10 0.992120
PROBE C4 bisect level 0.992120 held call - agree - pass True other none stray none index 0 zero 1 E -996.332161890771 buf aab6c4d44dc82bf7fe9742fb096803f667b01ad9dd9045e99b69b6852d69ae57
FATES C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1
DRIVE C4 column 6 12 -1 108 -1 204 -1
RAISED C4 10 0.986120
PROBE C4 bisect level 0.986120 held call - agree - pass True other none stray none index 0 zero 1 E -996.379760641556 buf 0157bd2113f59253ac97efa13102fba64ff849be31a018e40270ff89f90f563a
FATES C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1
DRIVE C4 column 6 12 -1 108 -1 204 -1
RAISED C4 10 0.983120
PROBE C4 bisect level 0.983120 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.728241214086 buf 093c4abd521b718b263874d2a2ce6ec68cd0e10ec73c318acd76ac8f4740eb29
FATES C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 6.1: H(5,0) +1
DRIVE C4 column 6 12 -1 108 -1 204 -1
RAISED C4 10 0.984620
PROBE C4 bisect level 0.984620 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.722031815650 buf 86547b9fcf43004289a426ee78aa815b89438a31a578e0ea825236fdd2ff2285
FATES C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 6.2: H(5,0) +1
DRIVE C4 column 6 12 -1 108 -1 204 -1
RAISED C4 10 0.985370
PROBE C4 bisect level 0.985370 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.718934193233 buf 0a1b6352b48f9a90086b1dca54432b57a271a2fa7936a10ae35dbbb294963bd1
FATES C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C4 column 6 12 -1 108 -1 204 -1
RAISED C4 10 0.985745
PROBE C4 bisect level 0.985745 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.717387146515 buf 99ca9ea503c88cb1d11daf2719d785cf6f156e7b82230abb3f9d4ab22685b3a4
FATES C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C4 column 6 12 -1 108 -1 204 -1
RAISED C4 10 0.985933
PROBE C4 bisect level 0.985933 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.716614063691 buf b4d3b10367cbcffad04dcfc31f356633eaaea76489513c1a2c07aa654eb75457
FATES C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C4 column 6 12 -1 108 -1 204 -1
RAISED C4 10 0.986026
PROBE C4 bisect level 0.986026 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.716227632339 buf d33331ccaf45154b81ac098d12444a69deb83799e25f644c3dad4bf136744e0a
FATES C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
BISECT C4 LINE lo 0.986026 hi 0.986120 mid 0.986073 flags 0
DRIVE C5 column 6 12 -1 108 -1 204 -1
RAISED C5 10 0.989300
PROBE C5 scored-low level 0.989300 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.405788934652 buf e0f294686213c15c1ccd61b9b64d289b890047f9df0607c9f2beb9a1a63fd26b
FATES C5 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.5: H(6,0) -1 | 6.2: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C5 column 6 12 -1 108 -1 204 -1
RAISED C5 10 0.990100
PROBE C5 scored-high level 0.990100 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -995.885775556924 buf 9eb5e438459e6449d9c812d04e6c447268780d12cc6c07f27423f8c34bbd1c3c
FATES C5 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.5: H(6,0) -1 | 6.2: H(5,4) +1, H(5,8) +1
DRIVE C5 column 6 12 -1 108 -1 204 -1
RAISED C5 10 0.983700
PROBE C5 bisect level 0.983700 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.428840144730 buf 5de2a29a1455e2814718a38e20f393816746bc755eb0c54b60361f9dc7797e62
FATES C5 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.5: H(6,0) -1 | 6.2: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE C5 column 6 12 -1 108 -1 204 -1
RAISED C5 10 0.995700
PROBE C5 bisect level 0.995700 held call - agree - pass True other none stray none index 0 zero 1 E -995.840166394554 buf f3bcc534e2c04bc75a093aab52f55d630499c187dc14d915bb5e7dd03678681e
FATES C5 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.5: H(6,0) -1 | 6.2: H(5,4) +1, H(5,8) +1
DRIVE C5 column 6 12 -1 108 -1 204 -1
RAISED C5 10 0.989700
PROBE C5 bisect level 0.989700 held call - agree - pass True other none stray none index 0 zero 1 E -995.889360931012 buf 2da5086e600b5147dac18829d74597f70f7dcf795e997e971393e5b29d2dfe2d
FATES C5 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.5: H(6,0) -1 | 6.2: H(5,4) +1, H(5,8) +1
DRIVE C5 column 6 12 -1 108 -1 204 -1
RAISED C5 10 0.986700
PROBE C5 bisect level 0.986700 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.416458789592 buf 8b8d3431c138df9622822c0f6a0a95b54f13018612441aa8783d855e3c2d224b
FATES C5 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.5: H(6,0) -1 | 6.2: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE C5 column 6 12 -1 108 -1 204 -1
RAISED C5 10 0.988200
PROBE C5 bisect level 0.988200 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.410296261914 buf f95fc90502408fb827580d732abe1d8e08f6a8890f7560a6c58a1a100a5f729e
FATES C5 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.5: H(6,0) -1 | 6.2: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE C5 column 6 12 -1 108 -1 204 -1
RAISED C5 10 0.988950
PROBE C5 bisect level 0.988950 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.407221998191 buf 6faefedd3497ccd8779d2459b7f79a09b2a107b0d21fc8a5f7e5172dade38364
FATES C5 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.5: H(6,0) -1 | 6.2: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C5 column 6 12 -1 108 -1 204 -1
RAISED C5 10 0.989325
PROBE C5 bisect level 0.989325 held call - agree - pass True other none stray none index 0 zero 1 E -995.892849337107 buf 97a358647cf5f45d14b70224a73b34512c3a1a4be081c52491f8e2b64907d40b
FATES C5 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.5: H(6,0) -1 | 6.2: H(5,4) +1, H(5,8) +1
DRIVE C5 column 6 12 -1 108 -1 204 -1
RAISED C5 10 0.989138
PROBE C5 bisect level 0.989138 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.406454159641 buf d1e50845fb267e17fb03b03425d080a773fee2eb463f698d1170d3b97b3d910e
FATES C5 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.5: H(6,0) -1 | 6.2: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C5 column 6 12 -1 108 -1 204 -1
RAISED C5 10 0.989231
PROBE C5 bisect level 0.989231 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.406070349360 buf 8fe2025a23dca8244eadaa9951323befde24c09ad3e8d36f5c0bf2ae521c46ff
FATES C5 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C5 3.3: H(6,4) -1, H(6,8) -1 | 3.5: H(6,0) -1 | 6.2: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
BISECT C5 LINE lo 0.989231 hi 0.989325 mid 0.989278 flags 0
DRIVE C6 column 6 12 -1 108 -1 204 -1
RAISED C6 10 0.985870
PROBE C6 scored-low level 0.985870 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1007.715699747899 buf f294567a93063f06775e02d5d81085a63c07805f8f69abbee0e49728f8615d9e
FATES C6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 | 2pi: H(5,0) +1
DRIVE C6 column 6 12 -1 108 -1 204 -1
RAISED C6 10 0.986670
PROBE C6 scored-high level 0.986670 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -1003.368483379570 buf af52c9ab765378a3b9f1e3220478d0637b07b8cf6e58819f707bf582118a69f2
FATES C6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1
DRIVE C6 column 6 12 -1 108 -1 204 -1
RAISED C6 10 0.980270
PROBE C6 bisect level 0.980270 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.738919330480 buf 9a49e60cc44839afea308c048c5c785be6612acc2afafc94b2cee5df4f258105
FATES C6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,0) +1, H(5,4) +1
DRIVE C6 column 6 12 -1 108 -1 204 -1
RAISED C6 10 0.992270
PROBE C6 bisect level 0.992270 held call - agree - pass True other none stray none index 0 zero 1 E -1003.324147991751 buf e958d4e5ff53081f17f131868e0ed22ba07a56b1f87943f3ac8a9b778ab0d96b
FATES C6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1
DRIVE C6 column 6 12 -1 108 -1 204 -1
RAISED C6 10 0.986270
PROBE C6 bisect level 0.986270 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.714051278334 buf 3eae1e86ae9db7eb8840916596934606855af82b1376b8433c5c0ab9a8e3edbf
FATES C6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 | 2pi: H(5,0) +1
DRIVE C6 column 6 12 -1 108 -1 204 -1
RAISED C6 10 0.989270
PROBE C6 bisect level 0.989270 held call - agree - pass True other none stray none index 0 zero 1 E -1003.347184155151 buf ad55a8016b32dacf3cff57482ad052990867ddf23e0c55be030aa42fae69b534
FATES C6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1
DRIVE C6 column 6 12 -1 108 -1 204 -1
RAISED C6 10 0.987770
PROBE C6 bisect level 0.987770 held call - agree - pass True other none stray none index 0 zero 1 E -1003.359238039406 buf f37bbd21569ba5e1f3a49d03975084a9e5d294a1f2416046a0760146d76dd57a
FATES C6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1
DRIVE C6 column 6 12 -1 108 -1 204 -1
RAISED C6 10 0.987020
PROBE C6 bisect level 0.987020 held call - agree - pass True other none stray none index 0 zero 1 E -1003.365486264938 buf 80b6ff82ede48df3ac790d11ff73d42423cd4554b5e6b1db184b10409295bf96
FATES C6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1
DRIVE C6 column 6 12 -1 108 -1 204 -1
RAISED C6 10 0.986645
PROBE C6 bisect level 0.986645 held call - agree - pass True other none stray none index 0 zero 1 E -1003.368700292949 buf 007aa166cdbe6b1fc7b5ef11109819532e0f79c35c373d4e6120b5af088bb54e
FATES C6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1
DRIVE C6 column 6 12 -1 108 -1 204 -1
RAISED C6 10 0.986457
PROBE C6 bisect level 0.986457 held call - agree - pass True other none stray none index 0 zero 1 E -1003.370343852352 buf 1912cdf41d7d86580a9b12bd067ec2ef7a9d83865b2f71741b03f4cb6c51fcf9
FATES C6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1
DRIVE C6 column 6 12 -1 108 -1 204 -1
RAISED C6 10 0.986364
PROBE C6 bisect level 0.986364 held call - agree - pass True other none stray none index 0 zero 1 E -1003.371181162115 buf 73c5b0399d48b5b2a67542f8dad16995d8518db3e4547c0824b9ec32944eaa99
FATES C6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1
BISECT C6 LINE lo 0.986270 hi 0.986364 mid 0.986317 flags 0
DRIVE C7 column 6 12 -1 108 -1 204 -1
RAISED C7 10 0.980810
PROBE C7 scored-low level 0.980810 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.673344507919 buf 16355265cd8e45e6eb85140815c50c499e04f8f0a875e966cac4e361023765d8
FATES C7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1 | 2pi: H(5,0) +1
DRIVE C7 column 6 12 -1 108 -1 204 -1
RAISED C7 10 0.981610
PROBE C7 scored-high level 0.981610 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.538465576912 buf f8dede00a2b9e0f3cf93915661809fa11af8d7e82cd3a4bf36d58525b6e3d658
FATES C7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1
DRIVE C7 column 6 12 -1 108 -1 204 -1
RAISED C7 10 0.975210
PROBE C7 bisect level 0.975210 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.696814293820 buf 40c9beff472a97bb1b1276944ac7a5d46d18cb6a3b11d81c267b1bf3f618b39d
FATES C7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1 | 6.0: H(5,0) +1
DRIVE C7 column 6 12 -1 108 -1 204 -1
RAISED C7 10 0.987210
PROBE C7 bisect level 0.987210 held call - agree - pass True other none stray none index 0 zero 1 E -996.496165120585 buf 3e4ce242f9237d01dcb494285ee722d67fc8277fb6697af87f888d2805bc8878
FATES C7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1
DRIVE C7 column 6 12 -1 108 -1 204 -1
RAISED C7 10 0.981210
PROBE C7 bisect level 0.981210 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.671678323736 buf 9829fcbef110f527e90a7b7bb936d9ef9eab3e32bc8af773025bf159c67b6740
FATES C7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1 | 2pi: H(5,0) +1
DRIVE C7 column 6 12 -1 108 -1 204 -1
RAISED C7 10 0.984210
PROBE C7 bisect level 0.984210 held call - agree - pass True other none stray none index 0 zero 1 E -996.518217431772 buf d3b88b0072019390fde5f8f477c434f6e7fec2141bda3dfc6a8980c1d0920577
FATES C7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1
DRIVE C7 column 6 12 -1 108 -1 204 -1
RAISED C7 10 0.982710
PROBE C7 bisect level 0.982710 held call - agree - pass True other none stray none index 0 zero 1 E -996.529697032042 buf 6824119479f38835836510a3c80e396366da208cb203aeeb223c3ddfb62e7343
FATES C7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1
DRIVE C7 column 6 12 -1 108 -1 204 -1
RAISED C7 10 0.981960
PROBE C7 bisect level 0.981960 held call - agree - pass True other none stray none index 0 zero 1 E -996.535625879819 buf bf10e5dced280b80d2ee933c4d3a7d27d95416a3c097be2945b84b01d83071ba
FATES C7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1
DRIVE C7 column 6 12 -1 108 -1 204 -1
RAISED C7 10 0.981585
PROBE C7 bisect level 0.981585 held call - agree - pass True other none stray none index 0 zero 1 E -996.538671183852 buf 29dc419eb550c67871080c98983d43fe666b2392184c278e802884397dd15fdf
FATES C7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1
DRIVE C7 column 6 12 -1 108 -1 204 -1
RAISED C7 10 0.981397
PROBE C7 bisect level 0.981397 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.670897766440 buf af995b3a90ca9f23dbc91d60283482eb0c7ef9310b7fb2a885ae4cafbee9b409
FATES C7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1 | 2pi: H(5,0) +1
DRIVE C7 column 6 12 -1 108 -1 204 -1
RAISED C7 10 0.981491
PROBE C7 bisect level 0.981491 held call - agree - pass True other none stray none index 0 zero 1 E -996.539446992311 buf dd389f62c7b2c7192b3e8cd8cd4d25ad0dbb7400ea5312c90bdae0fceb67abd0
FATES C7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1
BISECT C7 LINE lo 0.981397 hi 0.981491 mid 0.981444 flags 0
DRIVE C8 column 6 12 -1 108 -1 204 -1
RAISED C8 10 0.977380
PROBE C8 scored-low level 0.977380 held call ERASED agree no pass True other none stray none index 0 zero 1 E -1003.793069130078 buf 0059a53cd413664ec537dad691f2e95f17f6e9aafe03009fa48b2c45fb7a9060
FATES C8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1
DRIVE C8 column 6 12 -1 108 -1 204 -1
RAISED C8 10 0.978180
PROBE C8 scored-high level 0.978180 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -1003.786971887343 buf 0b08c26f3d60e37e87f82497898aefdbf6a4122be076125c4b3192e52905c2d2
FATES C8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1
DRIVE C8 column 6 12 -1 108 -1 204 -1
RAISED C8 10 0.971780
PROBE C8 bisect level 0.971780 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.774589219477 buf ca24e7bfa6af49f0ac599c33f46126819a629d02f1bf35cc76568c153e453228
FATES C8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 | 6.1: H(5,0) +1
DRIVE C8 column 6 12 -1 108 -1 204 -1
RAISED C8 10 0.983780
PROBE C8 bisect level 0.983780 held call - agree - pass True other none stray none index 0 zero 1 E -1003.746812857517 buf 4179d11d4f13767c3eb100b163d354407f1e5832172b06d01c463dc70b332de6
FATES C8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1
DRIVE C8 column 6 12 -1 108 -1 204 -1
RAISED C8 10 0.977780
PROBE C8 bisect level 0.977780 held call - agree - pass True other none stray none index 0 zero 1 E -1003.789999448512 buf 895d27496ec8dbd1414f2c1d99bfc21ba758377b2951807894f9f043d175fc3f
FATES C8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1
DRIVE C8 column 6 12 -1 108 -1 204 -1
RAISED C8 10 0.974780
PROBE C8 bisect level 0.974780 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.761888434823 buf cef9b458aaa61760d434baf54fecbf8b10c20ee19214958306f0e81e43029d49
FATES C8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 | 6.2: H(5,0) +1
DRIVE C8 column 6 12 -1 108 -1 204 -1
RAISED C8 10 0.976280
PROBE C8 bisect level 0.976280 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.755567238908 buf 84651b5368f8bf430e3e45b55238692402b98393793ca8a2124aacacb7258be0
FATES C8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C8 column 6 12 -1 108 -1 204 -1
RAISED C8 10 0.977030
PROBE C8 bisect level 0.977030 held call - agree - pass True other none stray none index 0 zero 1 E -1003.795805289632 buf 13289ff2363fc1729809a700efea3ab7e52cfc4f5d4d4d13f879ae967c74c4a5
FATES C8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1
DRIVE C8 column 6 12 -1 108 -1 204 -1
RAISED C8 10 0.976655
PROBE C8 bisect level 0.976655 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.753989966043 buf fab6fac2fa6bc6999871dbaffe84d05f2a0f09817ebf4d18a621130a693385ec
FATES C8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C8 column 6 12 -1 108 -1 204 -1
RAISED C8 10 0.976843
PROBE C8 bisect level 0.976843 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.753201782569 buf ed7b05b3c19b1d83d0e14514cee5570e0c26a6c8c1ca46bc1f28c463acc02373
FATES C8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C8 column 6 12 -1 108 -1 204 -1
RAISED C8 10 0.976936
PROBE C8 bisect level 0.976936 held call - agree - pass True other none stray none index 0 zero 1 E -1003.796551490842 buf 01b2d5788e4460abd235a8f36e28acb25e7ca43d8a86fd45e0aab98e464e7d29
FATES C8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1
BISECT C8 LINE lo 0.976843 hi 0.976936 mid 0.976889 flags 0
DRIVE C9 column 10 20 -1 116 -1 212 -1
RAISED C9 114 0.976200
PROBE C9 scored-low level 0.976200 held call ERASED agree no pass True other none stray none index 0 zero 1 E -996.564723395076 buf 6ccd01da49aa823da1fc77f5694c634e10272caaa3cdb334460d81521a57fec8
FATES C9 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=KEPT (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=NOT ERASED (10,8)=ERASED
CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1
DRIVE C9 column 10 20 -1 116 -1 212 -1
RAISED C9 114 0.977000
PROBE C9 scored-high level 0.977000 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.558830499131 buf 280721b37d26dedf5f5104b142f191db7ed09d80f689aa7af390d1e20bfdd828
FATES C9 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=KEPT (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=NOT ERASED (10,8)=ERASED
CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1
DRIVE C9 column 10 20 -1 116 -1 212 -1
RAISED C9 114 0.970600
PROBE C9 bisect level 0.970600 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.483741143752 buf 137933f34cc48a3af7930addc0c6cbae564f5a57386742a1d818855011aac0b4
FATES C9 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=KEPT (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=ERASED (10,8)=ERASED
CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1 | 6.1: H(9,4) +1
DRIVE C9 column 10 20 -1 116 -1 212 -1
RAISED C9 114 0.982600
PROBE C9 bisect level 0.982600 held call - agree - pass True other none stray none index 0 zero 1 E -996.519508232207 buf 884639a78adca3545410d712339d4fafafac7383a74282192f55cf4d39fba197
FATES C9 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=KEPT (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=NOT ERASED (10,8)=ERASED
CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1
DRIVE C9 column 10 20 -1 116 -1 212 -1
RAISED C9 114 0.976600
PROBE C9 bisect level 0.976600 held call - agree - pass True other none stray none index 0 zero 1 E -996.561763585240 buf 109df5693176a6ab78a841594d9b8f123ffdb1cf1217a61d0cddf8dee34daaca
FATES C9 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=KEPT (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=NOT ERASED (10,8)=ERASED
CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1
DRIVE C9 column 10 20 -1 116 -1 212 -1
RAISED C9 114 0.973600
PROBE C9 bisect level 0.973600 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.471007412275 buf d5f52719230239c39d4275e16fa348effb62cf3a2300aeae433369f130933c39
FATES C9 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=KEPT (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=ERASED (10,8)=ERASED
CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1 | 2pi: H(9,4) +1
DRIVE C9 column 10 20 -1 116 -1 212 -1
RAISED C9 114 0.975100
PROBE C9 bisect level 0.975100 held call - agree - pass True other none stray none index 0 zero 1 E -996.573061869627 buf 238b3797b961993b7e013ce7210b98899e0a5a764171efd916d44dc1812b0cc0
FATES C9 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=KEPT (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=NOT ERASED (10,8)=ERASED
CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1
DRIVE C9 column 10 20 -1 116 -1 212 -1
RAISED C9 114 0.974350
PROBE C9 bisect level 0.974350 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.467836198330 buf f87bec029fd8e6e4f846681b6b69357c99b50bea6bbb19d0a59785f6eaa09ff3
FATES C9 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=KEPT (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=ERASED (10,8)=ERASED
CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1 | 2pi: H(9,4) +1
DRIVE C9 column 10 20 -1 116 -1 212 -1
RAISED C9 114 0.974725
PROBE C9 bisect level 0.974725 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.466252416440 buf 7e4bbe738481d718393e48578a141ee7a66757dc16d741f513a42228b2d1787d
FATES C9 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=KEPT (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=ERASED (10,8)=ERASED
CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1 | 2pi: H(9,4) +1
DRIVE C9 column 10 20 -1 116 -1 212 -1
RAISED C9 114 0.974913
PROBE C9 bisect level 0.974913 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.465460981151 buf 4ce0fdf6d7991cdb317d3044aea8064b045b41f6efbdcf1b32422449cb7beaa3
FATES C9 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=KEPT (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=ERASED (10,8)=ERASED
CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1 | 2pi: H(9,4) +1
DRIVE C9 column 10 20 -1 116 -1 212 -1
RAISED C9 114 0.975006
PROBE C9 bisect level 0.975006 held call - agree - pass True other none stray none index 0 zero 1 E -996.573796397110 buf 4bcf6772ce6fb383f38fcc6d60554d3a46acfdf9a9d4fce248cb759518e2658f
FATES C9 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=KEPT (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=NOT ERASED (10,8)=ERASED
CROSS C9 3.3: H(10,4) -1 | 3.4: H(10,0) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,8) +1
BISECT C9 LINE lo 0.974913 hi 0.975006 mid 0.974959 flags 0
DRIVE C10 column 6 12 -1 108 -1 204 -1
RAISED C10 10 0.988120
PROBE C10 scored-low level 0.988120 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -993.772952406627 buf 7a82863caaeaf71a02401b1de4864cb7c0000b23959df65e060f44e623166e5e
FATES C10 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C10 column 6 12 -1 108 -1 204 -1
RAISED C10 10 0.988920
PROBE C10 scored-high level 0.988920 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -989.315850581293 buf d55ed4ddbe77c6a7599e9249335befc791ff7d49dfb74651d2058109c382eb8e
FATES C10 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1
DRIVE C10 column 6 12 -1 108 -1 204 -1
RAISED C10 10 0.982520
PROBE C10 bisect level 0.982520 slipped call - agree - pass True other none stray none index 0 zero 1 E -993.796061288954 buf 1f63ae8744e13e61326d4ebeca12c25bf6dcd3a0c33afe944e9dcd18ac135d16
FATES C10 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE C10 column 6 12 -1 108 -1 204 -1
RAISED C10 10 0.994520
PROBE C10 bisect level 0.994520 held call - agree - pass True other none stray none index 0 zero 1 E -989.270808225557 buf 735b6e0b968a90fc3dcd5e1bc1b8ede56710264057c42feda80d17acc98fe0ab
FATES C10 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1
DRIVE C10 column 6 12 -1 108 -1 204 -1
RAISED C10 10 0.988520
PROBE C10 bisect level 0.988520 held call - agree - pass True other none stray none index 0 zero 1 E -989.319394669292 buf d6eb9d0032d06be1d885d2a93632121be8383d847da178e2c152556bd5dc0398
FATES C10 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1
DRIVE C10 column 6 12 -1 108 -1 204 -1
RAISED C10 10 0.985520
PROBE C10 bisect level 0.985520 slipped call - agree - pass True other none stray none index 0 zero 1 E -993.783648921047 buf 3b14b1e048bd2283063ca50ca3d25228e97c9aeb15f0fbcd0adaa488dec8ff70
FATES C10 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE C10 column 6 12 -1 108 -1 204 -1
RAISED C10 10 0.987020
PROBE C10 bisect level 0.987020 slipped call - agree - pass True other none stray none index 0 zero 1 E -993.777470988318 buf bfcbf1f38760adcabf4cc3dc1b1cea1cb839650ac9d04b8c9c56a84b3577878b
FATES C10 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 6.2: H(5,0) +1
DRIVE C10 column 6 12 -1 108 -1 204 -1
RAISED C10 10 0.987770
PROBE C10 bisect level 0.987770 slipped call - agree - pass True other none stray none index 0 zero 1 E -993.774389047221 buf 632a3f1c8c44af4ad1825b6214c5b67b12dd418cae1a9e41b2bed6a0c58cbadf
FATES C10 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C10 column 6 12 -1 108 -1 204 -1
RAISED C10 10 0.988145
PROBE C10 bisect level 0.988145 slipped call - agree - pass True other none stray none index 0 zero 1 E -993.772849828324 buf ffe0e9375cca09aa2f36d2ceb72e4a21ef9d9e63f7752ed1d788142f448cb241
FATES C10 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C10 column 6 12 -1 108 -1 204 -1
RAISED C10 10 0.988333
PROBE C10 bisect level 0.988333 held call - agree - pass True other none stray none index 0 zero 1 E -989.321102490328 buf eaca0d2271bb65ec394862eca9e8235bae4796eaf70b90a31bb8391a1691bfb1
FATES C10 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1
DRIVE C10 column 6 12 -1 108 -1 204 -1
RAISED C10 10 0.988239
PROBE C10 bisect level 0.988239 slipped call - agree - pass True other none stray none index 0 zero 1 E -993.772465205839 buf 8dbb2f8181cfe0b492d295a71722c1c411cccc150f82f9d654ca24e9bce8eed1
FATES C10 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C10 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
BISECT C10 LINE lo 0.988239 hi 0.988333 mid 0.988286 flags 0
DRIVE C11 column 6 12 -1 108 -1 204 -1
RAISED C11 10 0.985870
PROBE C11 scored-low level 0.985870 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1007.715699747899 buf b3cef77ce3bbc1b4644691ebff37990d1230b2a1ac8dfc5da5c1fc116adfabae
FATES C11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C11 column 6 12 -1 108 -1 204 -1
RAISED C11 10 0.986670
PROBE C11 scored-high level 0.986670 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -1003.368483379570 buf f889c5ca7ecdc69a2dca84ed4adf572a7cbf50435e0f4ef3f17e97094e82e73c
FATES C11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1
DRIVE C11 column 6 12 -1 108 -1 204 -1
RAISED C11 10 0.980270
PROBE C11 bisect level 0.980270 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.738919330480 buf 50ab4eb485df7f2472e1ab3267d3e8d6dc3d014a698e62531b1301500c4fecc7
FATES C11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,0) +1, H(5,8) +1
DRIVE C11 column 6 12 -1 108 -1 204 -1
RAISED C11 10 0.992270
PROBE C11 bisect level 0.992270 held call - agree - pass True other none stray none index 0 zero 1 E -1003.324147991751 buf 865dddf3c3a54ec60d5be9d3b1e4fd5e8970a19d98a1af2bf73ac0225608d117
FATES C11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1
DRIVE C11 column 6 12 -1 108 -1 204 -1
RAISED C11 10 0.986270
PROBE C11 bisect level 0.986270 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.714051278334 buf 296dfde79c9235c7369b473503012c57bdca63a1e407b499920a3852edf6ff2e
FATES C11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 | 2pi: H(5,0) +1
DRIVE C11 column 6 12 -1 108 -1 204 -1
RAISED C11 10 0.989270
PROBE C11 bisect level 0.989270 held call - agree - pass True other none stray none index 0 zero 1 E -1003.347184155152 buf 8f0c509131d92c8d9f2ba5cdf2f970cb1650de469a1869148cdff5acdfffea2c
FATES C11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1
DRIVE C11 column 6 12 -1 108 -1 204 -1
RAISED C11 10 0.987770
PROBE C11 bisect level 0.987770 held call - agree - pass True other none stray none index 0 zero 1 E -1003.359238039406 buf 740973ed8895e19fdedeba0ef880b5e08bb22beb0311e726d54f50d7b7cc5f45
FATES C11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1
DRIVE C11 column 6 12 -1 108 -1 204 -1
RAISED C11 10 0.987020
PROBE C11 bisect level 0.987020 held call - agree - pass True other none stray none index 0 zero 1 E -1003.365486264937 buf 906cf102803cc2b94fb3285e33760c7427fc9319364b83860365a4a39945c421
FATES C11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1
DRIVE C11 column 6 12 -1 108 -1 204 -1
RAISED C11 10 0.986645
PROBE C11 bisect level 0.986645 held call - agree - pass True other none stray none index 0 zero 1 E -1003.368700292949 buf 11022b7fba0ce7bf2f5e43d5bf6a935fb60220314a59e05bebaca255a0cb2794
FATES C11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1
DRIVE C11 column 6 12 -1 108 -1 204 -1
RAISED C11 10 0.986457
PROBE C11 bisect level 0.986457 held call - agree - pass True other none stray none index 0 zero 1 E -1003.370343852351 buf d4900bf3b90651437b41abeb35a4b08d8376c4d7ce5a5fe8d1372b6e1bde9115
FATES C11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1
DRIVE C11 column 6 12 -1 108 -1 204 -1
RAISED C11 10 0.986364
PROBE C11 bisect level 0.986364 held call - agree - pass True other none stray none index 0 zero 1 E -1003.371181162114 buf f7fa89df151cfe770e7a61d6043fd7c688cabf8fa4b3ac71acd8d0cc3ccef1c6
FATES C11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1
BISECT C11 LINE lo 0.986270 hi 0.986364 mid 0.986317 flags 0
DRIVE R1 row 0 2 +1 10 +1 18 +1
RAISED R1 12 0.983180
PROBE R1 scored-low level 0.983180 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1007.726797399626 buf 1826a7ffffb29897f181b1135a96f2302c7e517498709c258e699aa936fbb771
FATES R1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R1 row 0 2 +1 10 +1 18 +1
RAISED R1 12 0.983980
PROBE R1 scored-high level 0.983980 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -1003.500349431346 buf d2051ca5a740b578fe66ea8f4a15a00410630add129d6d1a3a09269f5d963d16
FATES R1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R1 row 0 2 +1 10 +1 18 +1
RAISED R1 12 0.977580
PROBE R1 bisect level 0.977580 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.750149930694 buf 237fafba8fda2cf420041618e284ab2af1aca018b31bcf037ab0378234eaf152
FATES R1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 | 6.1: H(6,0) -1
DRIVE R1 row 0 2 +1 10 +1 18 +1
RAISED R1 12 0.989580
PROBE R1 bisect level 0.989580 held call - agree - pass True other none stray none index 0 zero 1 E -1003.457150697958 buf 068873fc5bf72a69d5df3f62bda54233ae9cf5f4bdcc4fb17f6d7c813916524f
FATES R1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R1 row 0 2 +1 10 +1 18 +1
RAISED R1 12 0.983580
PROBE R1 bisect level 0.983580 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.725139516828 buf d4dc0b544f032edfc81f28156234a645e216674acafc9eae17d5917362272817
FATES R1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R1 row 0 2 +1 10 +1 18 +1
RAISED R1 12 0.986580
PROBE R1 bisect level 0.986580 held call - agree - pass True other none stray none index 0 zero 1 E -1003.479633729273 buf dbe03f247150e4dc0875627889b833a9d6ecf7d455f28b086ec92d098c43ba89
FATES R1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R1 row 0 2 +1 10 +1 18 +1
RAISED R1 12 0.985080
PROBE R1 bisect level 0.985080 held call - agree - pass True other none stray none index 0 zero 1 E -1003.491366463728 buf aef669cdd8407c9bb89fae67d368d6bedee402ebab2bb2774a10221e05026ed4
FATES R1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R1 row 0 2 +1 10 +1 18 +1
RAISED R1 12 0.984330
PROBE R1 bisect level 0.984330 held call - agree - pass True other none stray none index 0 zero 1 E -1003.497437895875 buf 5636eeaa7a8e940394380d3d845f4a6c3bf4cb28b9bcddd2a14ad2b664ddd634
FATES R1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R1 row 0 2 +1 10 +1 18 +1
RAISED R1 12 0.983955
PROBE R1 bisect level 0.983955 held call - agree - pass True other none stray none index 0 zero 1 E -1003.500560296110 buf e4c1f56f53097ccd58bcfa755d2d93b3a1ed56388d8325e5c983029533bff600
FATES R1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R1 row 0 2 +1 10 +1 18 +1
RAISED R1 12 0.983767
PROBE R1 bisect level 0.983767 held call - agree - pass True other none stray none index 0 zero 1 E -1003.502161556656 buf 4160b65a542db7e862b5966f7a59df8c74b527838712ae729c0503a28080c402
FATES R1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R1 row 0 2 +1 10 +1 18 +1
RAISED R1 12 0.983674
PROBE R1 bisect level 0.983674 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.724751145197 buf 91fdfc8524f714257f3f9c19bd57e433c195e75ef6f6b4f83dc60b2c5796bcc6
FATES R1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 | 2pi: H(6,0) -1
BISECT R1 LINE lo 0.983674 hi 0.983767 mid 0.983721 flags 0
DRIVE R2 row 0 2 +1 10 +1 18 +1
RAISED R2 12 0.985990
PROBE R2 scored-low level 0.985990 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1007.715205066839 buf d8a9253925755b21b2cf125395edbb762678a68c2c55f0f6a5cfaad937145f00
FATES R2 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R2 row 0 2 +1 10 +1 18 +1
RAISED R2 12 0.986790
PROBE R2 scored-high level 0.986790 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -1003.367448015744 buf 832eb7e41b6e9ecfcb41d8f86d055be180f3aa6dc46608bbaf64baaf36966117
FATES R2 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R2 row 0 2 +1 10 +1 18 +1
RAISED R2 12 0.980390
PROBE R2 bisect level 0.980390 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.738418991703 buf 00ecdf41e26d73616438f311306c5f5d76dd873ba8abd69da1e205eb9ecda862
FATES R2 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 | 6.1: H(6,0) -1
DRIVE R2 row 0 2 +1 10 +1 18 +1
RAISED R2 12 0.992390
PROBE R2 bisect level 0.992390 held call - agree - pass True other none stray none index 0 zero 1 E -1003.323248429376 buf 7f7935db4bee1fff60e01d42f11a38eb87ae753fde77b74adc1ed542bce42e00
FATES R2 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R2 row 0 2 +1 10 +1 18 +1
RAISED R2 12 0.986390
PROBE R2 bisect level 0.986390 held call - agree - pass True other none stray none index 0 zero 1 E -1003.370945167345 buf 8108dd017f9daebdb8fb620036f1ff1ce0b22d0a10037864af12331ed12fcea4
FATES R2 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R2 row 0 2 +1 10 +1 18 +1
RAISED R2 12 0.983390
PROBE R2 bisect level 0.983390 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.725950138518 buf fc3d984906a1069b085eca86d782222f5c94a08c9c0bfb39fd5b78f6510209cb
FATES R2 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 | 6.2: H(6,0) -1
DRIVE R2 row 0 2 +1 10 +1 18 +1
RAISED R2 12 0.984890
PROBE R2 bisect level 0.984890 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.719744147309 buf e2eff76099472eef50ac25fcdc29cea6264f2347e9ab9b7f035043c166031973
FATES R2 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R2 row 0 2 +1 10 +1 18 +1
RAISED R2 12 0.985640
PROBE R2 bisect level 0.985640 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.716648222686 buf 3bbc73b4548d3f66844be89f06481f8142de84f4c3b26c066e29b2fe19e49e72
FATES R2 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R2 row 0 2 +1 10 +1 18 +1
RAISED R2 12 0.986015
PROBE R2 bisect level 0.986015 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.715102023413 buf 252a221eced912d7fb18014db94b631137d49f32d23705b838181aaaaab9e1d6
FATES R2 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R2 row 0 2 +1 10 +1 18 +1
RAISED R2 12 0.986203
PROBE R2 bisect level 0.986203 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.714329363950 buf 27072f46fc7a359cad82cfd09a834f37f53997e0d9e20ce035e17f3b8f611b2c
FATES R2 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R2 row 0 2 +1 10 +1 18 +1
RAISED R2 12 0.986296
PROBE R2 bisect level 0.986296 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.713943144189 buf 80106a2325b5257f83e6aad90b0748f4083cfef1dd8e7bc6fb1d17812d4c03fb
FATES R2 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R2 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 | 2pi: H(6,0) -1
BISECT R2 LINE lo 0.986296 hi 0.986390 mid 0.986343 flags 0
DRIVE R3 row 0 2 +1 10 +1 18 +1
RAISED R3 12 0.983880
PROBE R3 scored-low level 0.983880 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1007.723902719267 buf f1bb27d9b4095131e8661769b4de569201d013f7b3043d6168a5021eb7c89bcf
FATES R3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 | 2pi: H(6,0) -1
DRIVE R3 row 0 2 +1 10 +1 18 +1
RAISED R3 12 0.984680
PROBE R3 scored-high level 0.984680 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -1003.467087237784 buf 578e6ef730ff68784daf7176c75309825e709887df82c6366532b9559a057fd0
FATES R3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1
DRIVE R3 row 0 2 +1 10 +1 18 +1
RAISED R3 12 0.978280
PROBE R3 bisect level 0.978280 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.747220660326 buf df24e9344064a782c5242a6b2a9acc2af2b3cdb9bf576cbaf2916ddc7fcb5208
FATES R3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 | 6.1: H(6,0) -1
DRIVE R3 row 0 2 +1 10 +1 18 +1
RAISED R3 12 0.990280
PROBE R3 bisect level 0.990280 held call - agree - pass True other none stray none index 0 zero 1 E -1003.423509829036 buf 978793e9effe3da5b53281c8ac103d98862ef0a570c3c609a12d38430fa5759d
FATES R3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1
DRIVE R3 row 0 2 +1 10 +1 18 +1
RAISED R3 12 0.984280
PROBE R3 bisect level 0.984280 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.722247285474 buf b2de909d567ba323b659b2007d704c2695681598e31e7eec4caaea477a9cf64c
FATES R3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 | 2pi: H(6,0) -1
DRIVE R3 row 0 2 +1 10 +1 18 +1
RAISED R3 12 0.987280
PROBE R3 bisect level 0.987280 held call - agree - pass True other none stray none index 0 zero 1 E -1003.446165622705 buf a89f499e62638a65109ea3a2c262d62153434b1f341a2068ebe382dd1bb39b1c
FATES R3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1
DRIVE R3 row 0 2 +1 10 +1 18 +1
RAISED R3 12 0.985780
PROBE R3 bisect level 0.985780 held call - agree - pass True other none stray none index 0 zero 1 E -1003.458004390591 buf 29510594364ea344491d4521f7871dfbebcacbaf2f12b8b53c458c95fb5909e2
FATES R3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1
DRIVE R3 row 0 2 +1 10 +1 18 +1
RAISED R3 12 0.985030
PROBE R3 bisect level 0.985030 held call - agree - pass True other none stray none index 0 zero 1 E -1003.464139736658 buf 40ad8a12764c13a9e9c1f9495dca51fc7fe4265ab2d404ac5efcabaad24ca5e3
FATES R3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1
DRIVE R3 row 0 2 +1 10 +1 18 +1
RAISED R3 12 0.984655
PROBE R3 bisect level 0.984655 held call - agree - pass True other none stray none index 0 zero 1 E -1003.467301012186 buf d42036bae2a75114071f674f0cbb761952dc842a8bca2efb3f7d35526aad8dc2
FATES R3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1
DRIVE R3 row 0 2 +1 10 +1 18 +1
RAISED R3 12 0.984468
PROBE R3 bisect level 0.984468 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.721471763070 buf 41b9de28ba7dac51299f2929d8c82fbd1a442ce4551bc8771f31c813795f49c7
FATES R3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 | 2pi: H(6,0) -1
DRIVE R3 row 0 2 +1 10 +1 18 +1
RAISED R3 12 0.984561
PROBE R3 bisect level 0.984561 held call - agree - pass True other none stray none index 0 zero 1 E -1003.468108308713 buf b0ae8362fe74a7edf8bf02bca7d6d5cd170ef54b7f073137e508ad025435a382
FATES R3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1
BISECT R3 LINE lo 0.984468 hi 0.984561 mid 0.984514 flags 0
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.983830
PROBE R4 scored-low level 0.983830 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.511896365053 buf b936aca5d9c63761cd8500b67799da1521f0a713366b54458f95518e95bb43c7
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.984630
PROBE R4 scored-high level 0.984630 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.259462238703 buf 9078236f16dd985489626a302703078f54a989d3f5a0adc0bdeed902b5964016
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.978230
PROBE R4 bisect level 0.978230 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.535216722814 buf e2a7119e1cd5fcda348ce1185d4c50eb360f56ce42d2deb2df6b7d314eea7090
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 | 6.1: H(6,0) -1
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.990230
PROBE R4 bisect level 0.990230 held call - agree - pass True other none stray none index 0 zero 1 E -996.216130715450 buf 13e95598666112f8d904cdb54cdf146115521a40b6561b586d044359c18fcf59
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.984230
PROBE R4 bisect level 0.984230 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.510240760188 buf f8325f37411f64ebac4aefb0f91739d6d62e891b98f9ab2bb92ee0341806efc6
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.987230
PROBE R4 bisect level 0.987230 held call - agree - pass True other none stray none index 0 zero 1 E -996.238691830915 buf 66645ebb04e6ca6b057768b0b74157f8e80b5ca361fb97a735573d14cc35978d
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.985730
PROBE R4 bisect level 0.985730 held call - agree - pass True other none stray none index 0 zero 1 E -996.250462831297 buf 452f5d595b6da3d38f2afd2e64a9df6ce8dae41954da619120676f75618e2486
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.984980
PROBE R4 bisect level 0.984980 held call - agree - pass True other none stray none index 0 zero 1 E -996.256548939728 buf 28f46729aaef6758c9cc025df3a116869ef125387daeb9a73498fedc75b643be
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.984605
PROBE R4 bisect level 0.984605 held call - agree - pass True other none stray none index 0 zero 1 E -996.259672868439 buf d1a7ea7b37e2f1e8b4c82270286c98cec7b9a1c4a86d6ab73cced3bc4ce4692a
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.984417
PROBE R4 bisect level 0.984417 held call - agree - pass True other none stray none index 0 zero 1 E -996.261267494409 buf cfc384895ed5cadcf2e32fdaf87ea3284307cb9bcbde164bc80d10bd0a65a25d
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.984324
PROBE R4 bisect level 0.984324 held call - agree - pass True other none stray none index 0 zero 1 E -996.262078614519 buf 08aed6493126b3177f714789c2a841c39d7c7f8f25aa1164f8da2e04d4d4f5ee
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
BISECT R4 LINE lo 0.984230 hi 0.984324 mid 0.984277 flags 0
DRIVE R5 row 0 2 +1 10 +1 18 +1
RAISED R5 12 0.983790
PROBE R5 scored-low level 0.983790 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.512061999443 buf d3865cb8360defe5993ae3c397bfb6936b2750d59afe15c1a20385189380f76c
FATES R5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R5 row 0 2 +1 10 +1 18 +1
RAISED R5 12 0.984590
PROBE R5 scored-high level 0.984590 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.259799442537 buf b39f6b49f7bfe60aded8d8c07ebee6eed6eeaf6c51a1325e741fe23f1413cba6
FATES R5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R5 row 0 2 +1 10 +1 18 +1
RAISED R5 12 0.978190
PROBE R5 bisect level 0.978190 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.535384255369 buf ec8ca27310dbddc2686673039f6df7657eb5f4f31f36330ea8d1a6cbe88342b0
FATES R5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 | 6.1: H(6,0) -1
DRIVE R5 row 0 2 +1 10 +1 18 +1
RAISED R5 12 0.990190
PROBE R5 bisect level 0.990190 held call - agree - pass True other none stray none index 0 zero 1 E -996.216425104817 buf 7484215dd316ac85fd779619de600647d2f904eda8474a2a3e1dec44ab0aacfc
FATES R5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R5 row 0 2 +1 10 +1 18 +1
RAISED R5 12 0.984190
PROBE R5 bisect level 0.984190 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.510406260233 buf fc4b1e19af7ab8d94cf2aa93a047761e35676a63bc88ab34bb2ce526d141a2d6
FATES R5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R5 row 0 2 +1 10 +1 18 +1
RAISED R5 12 0.987190
PROBE R5 bisect level 0.987190 held call - agree - pass True other none stray none index 0 zero 1 E -996.239000468521 buf 7afcb7737a0e6ead06958b71461219f765de81ffacdf9f75d8ceff091beae811
FATES R5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R5 row 0 2 +1 10 +1 18 +1
RAISED R5 12 0.985690
PROBE R5 bisect level 0.985690 held call - agree - pass True other none stray none index 0 zero 1 E -996.250783258196 buf 9ace77d13d6b3f0f3382b075dce3505d2c20ee96358985699f20e5cb44635d1d
FATES R5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R5 row 0 2 +1 10 +1 18 +1
RAISED R5 12 0.984940
PROBE R5 bisect level 0.984940 held call - agree - pass True other none stray none index 0 zero 1 E -996.256878977686 buf 4a1e3b513fa2a2f9708abcc0fa1c08516216b0f8307373407fa22f0b9910e3e9
FATES R5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R5 row 0 2 +1 10 +1 18 +1
RAISED R5 12 0.984565
PROBE R5 bisect level 0.984565 held call - agree - pass True other none stray none index 0 zero 1 E -996.260010740414 buf 0dfe538413d4c6b8553c35b611daa5fe5a6f864f28bbc1e6480fa26672942770
FATES R5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R5 row 0 2 +1 10 +1 18 +1
RAISED R5 12 0.984377
PROBE R5 bisect level 0.984377 held call - agree - pass True other none stray none index 0 zero 1 E -996.261612018565 buf 737780670ee3e1635c1f3a5068787752921ef3e39dfb999f81b8fc4707e6876a
FATES R5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
DRIVE R5 row 0 2 +1 10 +1 18 +1
RAISED R5 12 0.984284
PROBE R5 bisect level 0.984284 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.510018390644 buf 38a3d3320d52a6c8a7db2087da10dd0fdad1b193de81fe27fa7a7f716be85d04
FATES R5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 | 2pi: H(6,0) -1
BISECT R5 LINE lo 0.984284 hi 0.984377 mid 0.984331 flags 0
DRIVE R6 row 8 194 +1 202 +1 210 +1
RAISED R6 196 0.983830
PROBE R6 scored-low level 0.983830 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.511896365053 buf 21205a88ab9ea7ce7d4da9404974804526de41ec310a01e8eb3c5271c3aa2747
FATES R6 (2,0)=KEPT (2,4)=KEPT (2,8)=ERASED (6,0)=KEPT (6,4)=KEPT (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=ERASED
CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(6,8) -1, H(10,8) -1 | 2pi: H(2,8) -1
DRIVE R6 row 8 194 +1 202 +1 210 +1
RAISED R6 196 0.984630
PROBE R6 scored-high level 0.984630 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.259462238703 buf 8caff7d386e462a380872962e045bb344dfeb16efeb9bcd45a3c9aee8bd2e240
FATES R6 (2,0)=KEPT (2,4)=KEPT (2,8)=NOT ERASED (6,0)=KEPT (6,4)=KEPT (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=ERASED
CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(6,8) -1, H(10,8) -1
DRIVE R6 row 8 194 +1 202 +1 210 +1
RAISED R6 196 0.978230
PROBE R6 bisect level 0.978230 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.535216722814 buf 9a4b6b60c1e8de8a11fd5a9bd61b0e099624cd86db48d439d6f9fcd2d92d283f
FATES R6 (2,0)=KEPT (2,4)=KEPT (2,8)=ERASED (6,0)=KEPT (6,4)=KEPT (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=ERASED
CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(6,8) -1, H(10,8) -1 | 6.1: H(2,8) -1
DRIVE R6 row 8 194 +1 202 +1 210 +1
RAISED R6 196 0.990230
PROBE R6 bisect level 0.990230 held call - agree - pass True other none stray none index 0 zero 1 E -996.216130715450 buf e5b5f64a13d85aa028d2ba8eb2de59c11480a67640fb756f36d2060c776cc66a
FATES R6 (2,0)=KEPT (2,4)=KEPT (2,8)=NOT ERASED (6,0)=KEPT (6,4)=KEPT (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=ERASED
CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(6,8) -1, H(10,8) -1
DRIVE R6 row 8 194 +1 202 +1 210 +1
RAISED R6 196 0.984230
PROBE R6 bisect level 0.984230 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.510240760189 buf 0a4189576d46d368733e00c4f58332cca4c60d310270996daa69d028adf285af
FATES R6 (2,0)=KEPT (2,4)=KEPT (2,8)=ERASED (6,0)=KEPT (6,4)=KEPT (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=ERASED
CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(6,8) -1, H(10,8) -1 | 2pi: H(2,8) -1
DRIVE R6 row 8 194 +1 202 +1 210 +1
RAISED R6 196 0.987230
PROBE R6 bisect level 0.987230 held call - agree - pass True other none stray none index 0 zero 1 E -996.238691830915 buf 104653473c13bbb081a5af004bdcf48446dfe79a21cfddcc1ef34ba8156a29c6
FATES R6 (2,0)=KEPT (2,4)=KEPT (2,8)=NOT ERASED (6,0)=KEPT (6,4)=KEPT (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=ERASED
CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(6,8) -1, H(10,8) -1
DRIVE R6 row 8 194 +1 202 +1 210 +1
RAISED R6 196 0.985730
PROBE R6 bisect level 0.985730 held call - agree - pass True other none stray none index 0 zero 1 E -996.250462831297 buf e8adcdb7994b4f4a77374b3d03d39df53e50f6fd8f4fbbf55f8cf39e3daa2621
FATES R6 (2,0)=KEPT (2,4)=KEPT (2,8)=NOT ERASED (6,0)=KEPT (6,4)=KEPT (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=ERASED
CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(6,8) -1, H(10,8) -1
DRIVE R6 row 8 194 +1 202 +1 210 +1
RAISED R6 196 0.984980
PROBE R6 bisect level 0.984980 held call - agree - pass True other none stray none index 0 zero 1 E -996.256548939728 buf 228d2f6e58c8480ee595e587d42fd346ba4832981b1188cce2044346b3a43ddc
FATES R6 (2,0)=KEPT (2,4)=KEPT (2,8)=NOT ERASED (6,0)=KEPT (6,4)=KEPT (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=ERASED
CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(6,8) -1, H(10,8) -1
DRIVE R6 row 8 194 +1 202 +1 210 +1
RAISED R6 196 0.984605
PROBE R6 bisect level 0.984605 held call - agree - pass True other none stray none index 0 zero 1 E -996.259672868439 buf 5de6f346f68f6094dabe425a4f67d3e1413a5c034eced4a92c6925fe06113b85
FATES R6 (2,0)=KEPT (2,4)=KEPT (2,8)=NOT ERASED (6,0)=KEPT (6,4)=KEPT (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=ERASED
CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(6,8) -1, H(10,8) -1
DRIVE R6 row 8 194 +1 202 +1 210 +1
RAISED R6 196 0.984417
PROBE R6 bisect level 0.984417 held call - agree - pass True other none stray none index 0 zero 1 E -996.261267494409 buf 66f8643c55a15ed639834039ec9285f03b1a4c6f4e6593ba180c3f61d4b4bdbb
FATES R6 (2,0)=KEPT (2,4)=KEPT (2,8)=NOT ERASED (6,0)=KEPT (6,4)=KEPT (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=ERASED
CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(6,8) -1, H(10,8) -1
DRIVE R6 row 8 194 +1 202 +1 210 +1
RAISED R6 196 0.984324
PROBE R6 bisect level 0.984324 held call - agree - pass True other none stray none index 0 zero 1 E -996.262078614519 buf 7feb6fef1e003fe029637c0cf552f5259ba86e1b7db764f1331ba966ab52c4db
FATES R6 (2,0)=KEPT (2,4)=KEPT (2,8)=NOT ERASED (6,0)=KEPT (6,4)=KEPT (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=ERASED
CROSS R6 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(6,8) -1, H(10,8) -1
BISECT R6 LINE lo 0.984230 hi 0.984324 mid 0.984277 flags 0
DRIVE R7 row 0 2 +1 10 +1 18 +1
RAISED R7 12 0.984260
PROBE R7 scored-low level 0.984260 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -993.956709869189 buf 2fa7cfa425031efb238f1d88fbf20ee469d9f8506e7cd13649f54da5a98a8891
FATES R7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1 | 2pi: H(6,0) -1
DRIVE R7 row 0 2 +1 10 +1 18 +1
RAISED R7 12 0.985060
PROBE R7 scored-high level 0.985060 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -989.679664453335 buf cad2ba1ee1e447ed19708f7b4e5c3df684f05cc48754406a9dc2da17f297edc6
FATES R7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1
DRIVE R7 row 0 2 +1 10 +1 18 +1
RAISED R7 12 0.978660
PROBE R7 bisect level 0.978660 slipped call - agree - pass True other none stray none index 0 zero 1 E -993.980008621216 buf 26d38cfa8f08d59b1109b366375fa1910cf50dc91f6f2fa8e5b414caa4fcb89d
FATES R7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1 | 6.1: H(6,0) -1
DRIVE R7 row 0 2 +1 10 +1 18 +1
RAISED R7 12 0.990660
PROBE R7 bisect level 0.990660 held call - agree - pass True other none stray none index 0 zero 1 E -989.635965491004 buf 5e397dc17e2bf18c557a15233a30d36132e4f545cb250ecb59e2f81a09c90c4c
FATES R7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1
DRIVE R7 row 0 2 +1 10 +1 18 +1
RAISED R7 12 0.984660
PROBE R7 bisect level 0.984660 slipped call - agree - pass True other none stray none index 0 zero 1 E -993.955055794282 buf 966e947b2455996a40b366e90ec2807a5b7af597f831bbc0549625b4ae047b4b
FATES R7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1 | 2pi: H(6,0) -1
DRIVE R7 row 0 2 +1 10 +1 18 +1
RAISED R7 12 0.987660
PROBE R7 bisect level 0.987660 held call - agree - pass True other none stray none index 0 zero 1 E -989.658682807911 buf 0f70967ec5cf699f9fbefb22b451f7392b69d3b97dce3c2411ffbc2348aec19c
FATES R7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1
DRIVE R7 row 0 2 +1 10 +1 18 +1
RAISED R7 12 0.986160
PROBE R7 bisect level 0.986160 held call - agree - pass True other none stray none index 0 zero 1 E -989.670556315353 buf f75325dfe01ead04e38a8bdc88fc1a878edadcd0cdae7cb36127c971e94309ac
FATES R7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1
DRIVE R7 row 0 2 +1 10 +1 18 +1
RAISED R7 12 0.985410
PROBE R7 bisect level 0.985410 held call - agree - pass True other none stray none index 0 zero 1 E -989.676709582967 buf de93578158c4b4e07c9aa87250c6aec2200850227fef1ee465866338a70cb18e
FATES R7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1
DRIVE R7 row 0 2 +1 10 +1 18 +1
RAISED R7 12 0.985035
PROBE R7 bisect level 0.985035 held call - agree - pass True other none stray none index 0 zero 1 E -989.679878637887 buf 037240a5b02020d4e113f3d935d45ed3e80b9a1337b105b0d23afbdc4285656d
FATES R7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1
DRIVE R7 row 0 2 +1 10 +1 18 +1
RAISED R7 12 0.984847
PROBE R7 bisect level 0.984847 held call - agree - pass True other none stray none index 0 zero 1 E -989.681506952955 buf 66a18405ce47420db2797dd489c9f4678503111133e2643ef87b22d798e443ab
FATES R7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1
DRIVE R7 row 0 2 +1 10 +1 18 +1
RAISED R7 12 0.984754
PROBE R7 bisect level 0.984754 slipped call - agree - pass True other none stray none index 0 zero 1 E -993.954668314484 buf 9243f3af5f1e47919b5507364f8b0d282b02d618ff646c6d5f68783f2241d454
FATES R7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1 | 2pi: H(6,0) -1
BISECT R7 LINE lo 0.984754 hi 0.984847 mid 0.984801 flags 0
DRIVE R8 row 0 2 +1 10 +1 18 +1
RAISED R8 12 0.981020
PROBE R8 scored-low level 0.981020 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.672467459087 buf 8470b8b8c58339bcc9e4d86285845d25cf9e26c38ca3e1e6fffe294480a33a43
FATES R8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R8 row 0 2 +1 10 +1 18 +1
RAISED R8 12 0.981820
PROBE R8 scored-high level 0.981820 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.540415389644 buf 89fc2e969cc164b37aede41f741ad3aca63d1ede7e3cef382609e9c414e031de
FATES R8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R8 row 0 2 +1 10 +1 18 +1
RAISED R8 12 0.975420
PROBE R8 bisect level 0.975420 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.695927758992 buf ea86c3a0054c1fe96a07e345fa41e89909924310ccf9008b617a4fb4b63c5b7f
FATES R8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 | 6.1: H(6,0) -1
DRIVE R8 row 0 2 +1 10 +1 18 +1
RAISED R8 12 0.987420
PROBE R8 bisect level 0.987420 held call - agree - pass True other none stray none index 0 zero 1 E -996.498261433923 buf dd2640a21d439c53fa323714773ac1716c83eeeb5afe1579d04b6e014ad5219b
FATES R8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R8 row 0 2 +1 10 +1 18 +1
RAISED R8 12 0.981420
PROBE R8 bisect level 0.981420 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.670801945900 buf a556f7ee8ca70b76155ad335325e07097fc951767b3335d7825bc3dacd43c58b
FATES R8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 | 2pi: H(6,0) -1
DRIVE R8 row 0 2 +1 10 +1 18 +1
RAISED R8 12 0.984420
PROBE R8 bisect level 0.984420 held call - agree - pass True other none stray none index 0 zero 1 E -996.520267697339 buf 7c7bac34fd8c01a3fb39b4451f5610e6968cd847341461920bac4a2af0d41b5a
FATES R8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R8 row 0 2 +1 10 +1 18 +1
RAISED R8 12 0.982920
PROBE R8 bisect level 0.982920 held call - agree - pass True other none stray none index 0 zero 1 E -996.531707283536 buf 753c78c174ab01b60d2b5efcfa78b9ed5743b3e9458304edfdf45dbfce6b1247
FATES R8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R8 row 0 2 +1 10 +1 18 +1
RAISED R8 12 0.982170
PROBE R8 bisect level 0.982170 held call - agree - pass True other none stray none index 0 zero 1 E -996.537602161156 buf 60f7d5fe1e2da96b1f17e6d3b04cfa5f112ae367c08bb442c023105a30229c41
FATES R8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R8 row 0 2 +1 10 +1 18 +1
RAISED R8 12 0.981795
PROBE R8 bisect level 0.981795 held call - agree - pass True other none stray none index 0 zero 1 E -996.540618442418 buf 1f7996f7cbf2538c0ef5e2bd173ebad37c0c7f0f3bc5b2c6d8040a5a1559ae97
FATES R8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R8 row 0 2 +1 10 +1 18 +1
RAISED R8 12 0.981607
PROBE R8 bisect level 0.981607 held call - agree - pass True other none stray none index 0 zero 1 E -996.542153279449 buf 1e50d430103ba784deb0800653fb9d186febabbe711dae8e9a7d72ccff406c49
FATES R8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
DRIVE R8 row 0 2 +1 10 +1 18 +1
RAISED R8 12 0.981514
PROBE R8 bisect level 0.981514 held call - agree - pass True other none stray none index 0 zero 1 E -996.542931040210 buf c66a36d2abcfc1791b0710ea2c49cfda32bb01a5e83107be78eaa9bd5f1800fb
FATES R8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1
BISECT R8 LINE lo 0.981420 hi 0.981514 mid 0.981467 flags 0
PACE partA wall 2566.738 s runs 15952
DRIVE R-low row 0 2 +1 10 +1 18 +1
RAISED R-low 12 0.974830
PROBE R-low bisect level 0.974830 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.318493798691 buf 81f736b8998deb00fb501516b116e9d50f643af3091c82b25c65b009ecfeb284
FATES R-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 | 6.1: H(6,0) -1
DRIVE R-low row 0 2 +1 10 +1 18 +1
RAISED R-low 12 0.986830
PROBE R-low bisect level 0.986830 held call - agree - pass True other none stray none index 0 zero 1 E -993.152466014928 buf 9dd32f95b20d36816ed690948673ca8a5f4bf688bd7545c10cef07461b19bd2d
FATES R-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1
DRIVE R-low row 0 2 +1 10 +1 18 +1
RAISED R-low 12 0.980830
PROBE R-low bisect level 0.980830 held call - agree - pass True other none stray none index 0 zero 1 E -993.197383918493 buf c4e7cf13711850d5ac2051982d6eef29945b411089a45a010036c08fefa6d0c3
FATES R-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1
DRIVE R-low row 0 2 +1 10 +1 18 +1
RAISED R-low 12 0.977830
PROBE R-low bisect level 0.977830 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.305876327844 buf 18b8b9d53f48eccefc9d59986cd6b4975dbeb011b7b3778e22f8ff962e3fa3dd
FATES R-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 | 6.2: H(6,0) -1
DRIVE R-low row 0 2 +1 10 +1 18 +1
RAISED R-low 12 0.979330
PROBE R-low bisect level 0.979330 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.299596516143 buf 489f83dde59d9783cb48a42b377e1fe3e780f7a8fb6f2d08090e9e4acf86f1b1
FATES R-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 | 2pi: H(6,0) -1
DRIVE R-low row 0 2 +1 10 +1 18 +1
RAISED R-low 12 0.980080
PROBE R-low bisect level 0.980080 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.296463802490 buf 89792ecc6cefecf554924f8469868140bc52015e6c5a5075b09972ab90c630e6
FATES R-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 | 2pi: H(6,0) -1
DRIVE R-low row 0 2 +1 10 +1 18 +1
RAISED R-low 12 0.980455
PROBE R-low bisect level 0.980455 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.294899238899 buf 9684850454b7c9b3b463d25a057afb008cdbb4efabf4797b44507bf40aa0a95d
FATES R-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 | 2pi: H(6,0) -1
DRIVE R-low row 0 2 +1 10 +1 18 +1
RAISED R-low 12 0.980643
PROBE R-low bisect level 0.980643 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.294117404812 buf 3b8c41f59296f1c8c7c8a792b28249c405d220a3fd2db3a47b58a824e2bb1a53
FATES R-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 | 2pi: H(6,0) -1
DRIVE R-low row 0 2 +1 10 +1 18 +1
RAISED R-low 12 0.980736
PROBE R-low bisect level 0.980736 held call - agree - pass True other none stray none index 0 zero 1 E -993.198152884833 buf 3e45b6f1145e572ec25c2486edc449eddf1f3c8af5a708d59aaead065201316d
FATES R-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1
BISECT R-low LINE lo 0.980643 hi 0.980736 mid 0.980689 flags 0
DRIVE T-none column 6 12 -1 108 -1 204 -1
RAISED T-none none
PROBE T-none bisect level 0.960000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.508626095871 buf bde35464ce6db3d7067c9174dce628a919ec27575e32e60a0b9d5703a8f61bed
FATES T-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-none column 6 12 -1 108 -1 204 -1
RAISED T-none 10 0.980000 106 0.980000 202 0.980000
PROBE T-none bisect level 0.980000 held call - agree - pass True other none stray none index 0 zero 1 E -999.005193102961 buf 6ef3d5bb15186273c764ab46c2552eeebf6e77ce5c52c8d73f26aae6e14d0c03
FATES T-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-none column 6 12 -1 108 -1 204 -1
RAISED T-none 10 0.970000 106 0.970000 202 0.970000
PROBE T-none bisect level 0.970000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.379524761908 buf 5d27ed4d059516fbce9048b2e7eab6f6f3b4ff2bdfa76eff2e41387095bf3f5c
FATES T-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-none column 6 12 -1 108 -1 204 -1
RAISED T-none 10 0.975000 106 0.975000 202 0.975000
PROBE T-none bisect level 0.975000 held call - agree - pass True other none stray none index 0 zero 1 E -999.113481263938 buf 9aa7a2cbe95e69716a4508e9db91a8d7cc91a127fb88798957b47760db0160ba
FATES T-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-none column 6 12 -1 108 -1 204 -1
RAISED T-none 10 0.972500 106 0.972500 202 0.972500
PROBE T-none bisect level 0.972500 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.347663531357 buf 33613110fcedcfc69ff3d4f7d2d63af48b00ddaaac102ae757ea9dc0e02a0249
FATES T-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.2: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-none column 6 12 -1 108 -1 204 -1
RAISED T-none 10 0.973750 106 0.973750 202 0.973750
PROBE T-none bisect level 0.973750 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.331794154432 buf cf8819d2517e0ca0a63e629ab5d2ea8695483b1b0968b679483a5550342d964a
FATES T-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-none column 6 12 -1 108 -1 204 -1
RAISED T-none 10 0.974375 106 0.974375 202 0.974375
PROBE T-none bisect level 0.974375 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.323874706816 buf 3a9069a9500b101be66ffbbb2eae5c6f358489e900b46d0798e7e56c6312cd71
FATES T-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-none column 6 12 -1 108 -1 204 -1
RAISED T-none 10 0.974687 106 0.974687 202 0.974687
PROBE T-none bisect level 0.974687 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.319918784670 buf 95da354af8d676cce58ad117fb524c0f94a0f3068aa26480e24b30406759c5a5
FATES T-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-none column 6 12 -1 108 -1 204 -1
RAISED T-none 10 0.974844 106 0.974844 202 0.974844
PROBE T-none bisect level 0.974844 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.317941772946 buf d1b3a8a399aeee674012926fd9d2543cb644dfa4cb284a26c511f1eca6d9f48f
FATES T-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-none column 6 12 -1 108 -1 204 -1
RAISED T-none 10 0.974922 106 0.974922 202 0.974922
PROBE T-none bisect level 0.974922 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.316953504288 buf aa6746937b3750706e715557a09de93a69dd2f0eb96525a5c8adc1a110c60eba
FATES T-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
BISECT T-none LINE lo 0.974922 hi 0.975000 mid 0.974961 flags 0
DRIVE T-full column 6 12 -1 108 -1 204 -1
RAISED T-full none
PROBE T-full bisect level 0.960000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.608123794710 buf 138abf0c0b57c9218c695bb3463bb16cb969485ee47451796c3a3778d22d1304
FATES T-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-full column 6 12 -1 108 -1 204 -1
RAISED T-full 10 0.980000 106 0.980000 202 0.980000
PROBE T-full bisect level 0.980000 held call - agree - pass True other none stray none index 0 zero 1 E -978.558208724502 buf 66d2c92613b43e1642ed57afbeb2c263459ea44fa5f1895d76cea0b3535ec1a6
FATES T-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-full column 6 12 -1 108 -1 204 -1
RAISED T-full 10 0.970000 106 0.970000 202 0.970000
PROBE T-full bisect level 0.970000 held call - agree - pass True other none stray none index 0 zero 1 E -978.760331889402 buf 8c2fb4b0c6ca5e7b073b1e0afe7ec45ed1e4064e111ca483cf59b5ded21b5374
FATES T-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-full column 6 12 -1 108 -1 204 -1
RAISED T-full 10 0.965000 106 0.965000 202 0.965000
PROBE T-full bisect level 0.965000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.543219436396 buf c9db9999d4bfb5ec75273a39a33e6cd01a3873cc4756cd49d82405cdf192ccb9
FATES T-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.2: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-full column 6 12 -1 108 -1 204 -1
RAISED T-full 10 0.967500 106 0.967500 202 0.967500
PROBE T-full bisect level 0.967500 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.511018298698 buf a926e7baea45746b9a5fa14aaffa5d17f793c4d2456c611fe2f2e46033ab3ab5
FATES T-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-full column 6 12 -1 108 -1 204 -1
RAISED T-full 10 0.968750 106 0.968750 202 0.968750
PROBE T-full bisect level 0.968750 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.494979923363 buf 5d8fe600ea23c07b367ba4b79299b551d430ad36165d87394e220a119d214384
FATES T-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-full column 6 12 -1 108 -1 204 -1
RAISED T-full 10 0.969375 106 0.969375 202 0.969375
PROBE T-full bisect level 0.969375 held call - agree - pass True other none stray none index 0 zero 1 E -978.774020926867 buf a6e038fda853b56eee1b0afe5d498516a16f9c5bd48dddddbe027c23b73d2a4c
FATES T-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-full column 6 12 -1 108 -1 204 -1
RAISED T-full 10 0.969062 106 0.969062 202 0.969062
PROBE T-full bisect level 0.969062 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.490976780862 buf c93ed4780382c04a34f90840fb33a90a826029858a62973ca40eeaff3de7fe56
FATES T-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-full column 6 12 -1 108 -1 204 -1
RAISED T-full 10 0.969219 106 0.969219 202 0.969219
PROBE T-full bisect level 0.969219 held call - agree - pass True other none stray none index 0 zero 1 E -978.777520767289 buf 7fd9cc22360cbef2f40ec15a530470e5f9e37d09a730a1eae4f75e1d2e85eddf
FATES T-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-full column 6 12 -1 108 -1 204 -1
RAISED T-full 10 0.969141 106 0.969141 202 0.969141
PROBE T-full bisect level 0.969141 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.489976397763 buf a975405dbf64c126a626b85210290267999647cb8dcecf6a0cbcc852c71c5561
FATES T-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
BISECT T-full LINE lo 0.969141 hi 0.969219 mid 0.969180 flags 0
DRIVE T-C3 column 6 12 -1 108 -1 204 -1
RAISED T-C3 none
PROBE T-C3 bisect level 0.960000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.826398916577 buf 88f1174f313567fa61fa8ea77c54ea0e51401b4b6e8c7cf56d6e96c55b6c46da
FATES T-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-C3 column 6 12 -1 108 -1 204 -1
RAISED T-C3 10 0.980000 106 0.980000 202 0.980000
PROBE T-C3 bisect level 0.980000 held call - agree - pass True other none stray none index 0 zero 1 E -988.923065966327 buf 71a70daddda4a00a74e1e145288013b215c047c23d7e437cd296b8ca1f9701b4
FATES T-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-C3 column 6 12 -1 108 -1 204 -1
RAISED T-C3 10 0.970000 106 0.970000 202 0.970000
PROBE T-C3 bisect level 0.970000 held call - agree - pass True other none stray none index 0 zero 1 E -989.120848700567 buf 8a2f74db06e3de73fa2f2976bd95f299036cfb2f9581ba7f82fa43982435714d
FATES T-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-C3 column 6 12 -1 108 -1 204 -1
RAISED T-C3 10 0.965000 106 0.965000 202 0.965000
PROBE T-C3 bisect level 0.965000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.761486022674 buf ed8d01de80be9f8c3819b156a4cd1481b1eb59acc9973a037a8519bd165ca5a5
FATES T-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.2: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-C3 column 6 12 -1 108 -1 204 -1
RAISED T-C3 10 0.967500 106 0.967500 202 0.967500
PROBE T-C3 bisect level 0.967500 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.729280617903 buf 054c6822d20ef0e85ceb854b183d0a3469e342e423d0d10b3ee7d5f560ef89bf
FATES T-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-C3 column 6 12 -1 108 -1 204 -1
RAISED T-C3 10 0.968750 106 0.968750 202 0.968750
PROBE T-C3 bisect level 0.968750 held call - agree - pass True other none stray none index 0 zero 1 E -989.147102849153 buf 42e08329897d78766a8537ed41932b3769cb4f0fc168287a90e128970ac4bf5e
FATES T-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-C3 column 6 12 -1 108 -1 204 -1
RAISED T-C3 10 0.968125 106 0.968125 202 0.968125
PROBE T-C3 bisect level 0.968125 held call - agree - pass True other none stray none index 0 zero 1 E -989.160500147955 buf d1618074113e86d40a5b27462aa326ecbc9db8d08d4212868aace1bc07388585
FATES T-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-C3 column 6 12 -1 108 -1 204 -1
RAISED T-C3 10 0.967812 106 0.967812 202 0.967812
PROBE T-C3 bisect level 0.967812 held call - agree - pass True other none stray none index 0 zero 1 E -989.167303138220 buf cd210d341edae1d58013be35e8c5a2b81cbffdd89b72c517f249ec1fe57d0c46
FATES T-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-C3 column 6 12 -1 108 -1 204 -1
RAISED T-C3 10 0.967656 106 0.967656 202 0.967656
PROBE T-C3 bisect level 0.967656 held call - agree - pass True other none stray none index 0 zero 1 E -989.170745444571 buf da23e13db97b81f5da72bf8549c0e6ac0c0ad2f5ad1da6d9c9b7bc6798b51b34
FATES T-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-C3 column 6 12 -1 108 -1 204 -1
RAISED T-C3 10 0.967578 106 0.967578 202 0.967578
PROBE T-C3 bisect level 0.967578 held call - agree - pass True other none stray none index 0 zero 1 E -989.172483544473 buf 691a23dca9ada57b47d304e98cdc73076ec4c41e6cab11039fb2ed6141b5806d
FATES T-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1
BISECT T-C3 LINE lo 0.967500 hi 0.967578 mid 0.967539 flags 0
DRIVE T-C2 column 6 12 -1 108 -1 204 -1
RAISED T-C2 none
PROBE T-C2 bisect level 0.960000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.529369327258 buf 9811f48c96a7f3a43ea3926b5f165e5a81b23cfe8d72bc3b0b2777f3701dfda6
FATES T-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 | 5.7: H(5,0) +1
DRIVE T-C2 column 6 12 -1 108 -1 204 -1
RAISED T-C2 10 0.980000 106 0.980000 202 0.980000
PROBE T-C2 bisect level 0.980000 held call - agree - pass True other none stray none index 0 zero 1 E -988.138177575398 buf ff6982548dc87ad3de45d3d4bad55c3923dbebddde0f179742774af35247d936
FATES T-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1
DRIVE T-C2 column 6 12 -1 108 -1 204 -1
RAISED T-C2 10 0.970000 106 0.970000 202 0.970000
PROBE T-C2 bisect level 0.970000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.400253233243 buf 1fc7e455ecc611919d530da665ea0f45e87f5583b9c70b0f2c6b0ac5144d6136
FATES T-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.9: H(5,4) +1, H(5,8) +1 | 6.1: H(5,0) +1
DRIVE T-C2 column 6 12 -1 108 -1 204 -1
RAISED T-C2 10 0.975000 106 0.975000 202 0.975000
PROBE T-C2 bisect level 0.975000 held call - agree - pass True other none stray none index 0 zero 1 E -996.445393604487 buf bac00b5a94b0880a02db9cd36794ba1caf129aa04a49f8906d567e5b7acee68c
FATES T-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 6.2: H(5,4) +1, H(5,8) +1
DRIVE T-C2 column 6 12 -1 108 -1 204 -1
RAISED T-C2 10 0.972500 106 0.972500 202 0.972500
PROBE T-C2 bisect level 0.972500 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.368388314072 buf 5bfe941ad144c4ecad21745d89766dbd3982026e0a00e9c32ad938669b5e4b43
FATES T-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1, H(5,8) +1 | 6.2: H(5,0) +1
DRIVE T-C2 column 6 12 -1 108 -1 204 -1
RAISED T-C2 10 0.973750 106 0.973750 202 0.973750
PROBE T-C2 bisect level 0.973750 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.352517093047 buf f1a503d271fd7d1ffccaf63a0466f6c9d7fd02e1a57cc175ac0f8f61d93580d8
FATES T-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE T-C2 column 6 12 -1 108 -1 204 -1
RAISED T-C2 10 0.974375 106 0.974375 202 0.974375
PROBE T-C2 bisect level 0.974375 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.344596723434 buf 0d727e714e32319e301ccd2bae7e7bd2bb49052e0faa8eec040aedb31379f418
FATES T-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE T-C2 column 6 12 -1 108 -1 204 -1
RAISED T-C2 10 0.974687 106 0.974687 202 0.974687
PROBE T-C2 bisect level 0.974687 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.340640340301 buf b06d52a35df21a7ad0c1495494c1431954d9405bbe7bd53afc3c83386b485afe
FATES T-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE T-C2 column 6 12 -1 108 -1 204 -1
RAISED T-C2 10 0.974844 106 0.974844 202 0.974844
PROBE T-C2 bisect level 0.974844 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.338663098087 buf 5c8b020cf5d619a62e8f7660ff65eaf997323cac6eb9fbd9181b9f22b3bdd0e2
FATES T-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
DRIVE T-C2 column 6 12 -1 108 -1 204 -1
RAISED T-C2 10 0.974922 106 0.974922 202 0.974922
PROBE T-C2 bisect level 0.974922 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.337674714185 buf c3bbea3484d31994d1934b0e99e61569caaa8027735564fabcb9a2bf6e988cc3
FATES T-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 | 2pi: H(5,0) +1
BISECT T-C2 LINE lo 0.974922 hi 0.975000 mid 0.974961 flags 0
DRIVE T-C4 column 6 12 -1 108 -1 204 -1
RAISED T-C4 none
PROBE T-C4 bisect level 0.960000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.826398916578 buf 2bc934502c25f592d5f7de8634bed6be16fadc1188efe117508e0e1c6fa406e8
FATES T-C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-C4 column 6 12 -1 108 -1 204 -1
RAISED T-C4 10 0.980000 106 0.980000 202 0.980000
PROBE T-C4 bisect level 0.980000 held call - agree - pass True other none stray none index 0 zero 1 E -988.182084836396 buf 0efd56833c003d3705e301218453fa7f45d188ca1c9b3b5108128c9b69318d5e
FATES T-C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-C4 column 6 12 -1 108 -1 204 -1
RAISED T-C4 10 0.970000 106 0.970000 202 0.970000
PROBE T-C4 bisect level 0.970000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.697311879107 buf ceb99b87336534bae16f54441a39ad4c981b7f44ceb8d3239a8a0bb119afab7a
FATES T-C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-C4 column 6 12 -1 108 -1 204 -1
RAISED T-C4 10 0.975000 106 0.975000 202 0.975000
PROBE T-C4 bisect level 0.975000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.633759657105 buf 74550163d258c6d688890883689feb81d0b5755ce3aca1965df47867f14bdf84
FATES T-C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-C4 column 6 12 -1 108 -1 204 -1
RAISED T-C4 10 0.977500 106 0.977500 202 0.977500
PROBE T-C4 bisect level 0.977500 held call - agree - pass True other none stray none index 0 zero 1 E -988.236398077182 buf 506a0c67d568a281a5291b49d40bc1604412400132b771eb4d8e701317600a1f
FATES T-C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-C4 column 6 12 -1 108 -1 204 -1
RAISED T-C4 10 0.976250 106 0.976250 202 0.976250
PROBE T-C4 bisect level 0.976250 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.617973142920 buf 720876d7c3752c232085c996faeb720f189a18608dbb772e447f2c56ef917420
FATES T-C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE T-C4 column 6 12 -1 108 -1 204 -1
RAISED T-C4 10 0.976875 106 0.976875 202 0.976875
PROBE T-C4 bisect level 0.976875 held call - agree - pass True other none stray none index 0 zero 1 E -988.250473901747 buf 8ea6bb26d0ab7f6f9b1f4045e4c2012e90b7f865a733ed017c3699333fe14630
FATES T-C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-C4 column 6 12 -1 108 -1 204 -1
RAISED T-C4 10 0.976562 106 0.976562 202 0.976562
PROBE T-C4 bisect level 0.976562 held call - agree - pass True other none stray none index 0 zero 1 E -988.257644167957 buf c90fe13a2693b7fd3c28eb5ac17ac75cd772ceb6b92ca0eae2e892399d53e6c1
FATES T-C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-C4 column 6 12 -1 108 -1 204 -1
RAISED T-C4 10 0.976406 106 0.976406 202 0.976406
PROBE T-C4 bisect level 0.976406 held call - agree - pass True other none stray none index 0 zero 1 E -988.261280651051 buf d0325780db230e5948ab20c8f8573b5ed4a381962ad1a93ae55a76262b20a520
FATES T-C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DRIVE T-C4 column 6 12 -1 108 -1 204 -1
RAISED T-C4 10 0.976328 106 0.976328 202 0.976328
PROBE T-C4 bisect level 0.976328 held call - agree - pass True other none stray none index 0 zero 1 E -988.263119262771 buf ec246db4369e90de9f56ac9e032fde2902feba7b7fe74338b3c760dbc6e578b4
FATES T-C4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=NOT ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-C4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
BISECT T-C4 LINE lo 0.976250 hi 0.976328 mid 0.976289 flags 0
DRIVE T-W column 6 12 -1 108 -1 204 -1
RAISED T-W none
PROBE T-W bisect level 0.960000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.529369327257 buf eb42fb3d38207a68a99f2b0471dd146a4e2f335ce2923cc7a1c491c1f5a95655
FATES T-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1 | 5.9: H(5,0) +1, H(5,8) +1
DRIVE T-W column 6 12 -1 108 -1 204 -1
RAISED T-W 10 0.980000 106 0.980000 202 0.980000
PROBE T-W bisect level 0.980000 held call - agree - pass True other none stray none index 0 zero 1 E -992.483343104247 buf 677516032fe7d3eea0a6cb2f057f9b56f0e0f70cf45a4d5d920a49f3ad55d845
FATES T-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-W 3.3: H(6,0) -1, H(6,8) -1 | 3.5: H(6,4) -1 | 2pi: H(5,4) +1
DRIVE T-W column 6 12 -1 108 -1 204 -1
RAISED T-W 10 0.970000 106 0.970000 202 0.970000
PROBE T-W bisect level 0.970000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.400229728426 buf e7b6d594c608b588c569a9348075e00f8335a31d3280a439a202f9bf43c92045
FATES T-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.8: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE T-W column 6 12 -1 108 -1 204 -1
RAISED T-W 10 0.975000 106 0.975000 202 0.975000
PROBE T-W bisect level 0.975000 held call - agree - pass True other none stray none index 0 zero 1 E -992.572133571963 buf 27274a37ecdd23d44e3a9f941fe4fa1ab498ddc9d7f45005483be3c4049eb0da
FATES T-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 6.0: H(5,4) +1
DRIVE T-W column 6 12 -1 108 -1 204 -1
RAISED T-W 10 0.972500 106 0.972500 202 0.972500
PROBE T-W bisect level 0.972500 held call - agree - pass True other none stray none index 0 zero 1 E -992.618216244970 buf 4440819dbfdcc7ad290204d66a90f236ca0bf6c4014d346edf85986331e3f463
FATES T-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.9: H(5,4) +1
DRIVE T-W column 6 12 -1 108 -1 204 -1
RAISED T-W 10 0.971250 106 0.971250 202 0.971250
PROBE T-W bisect level 0.971250 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.384273866060 buf 79e5784604c05300a66a1430409c6165e22be8f420091e00cdab511b393296a1
FATES T-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.9: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE T-W column 6 12 -1 108 -1 204 -1
RAISED T-W 10 0.971875 106 0.971875 202 0.971875
PROBE T-W bisect level 0.971875 held call - agree - pass True other none stray none index 0 zero 1 E -992.630056519026 buf cc399e7a23128c0aaa0e478f3654e4bdd0f90a59289695190323d792d87fd25b
FATES T-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.9: H(5,4) +1
DRIVE T-W column 6 12 -1 108 -1 204 -1
RAISED T-W 10 0.971562 106 0.971562 202 0.971562
PROBE T-W bisect level 0.971562 held call - agree - pass True other none stray none index 0 zero 1 E -992.636068626984 buf c26629aa3d932fe916d4b32a3e9cd0598d7edb2ce7857e175f181bd894e3419e
FATES T-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.9: H(5,4) +1
DRIVE T-W column 6 12 -1 108 -1 204 -1
RAISED T-W 10 0.971406 106 0.971406 202 0.971406
PROBE T-W bisect level 0.971406 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.382282264462 buf cedc76fa3e39447d3feee4e0cc2b4c0a00765be442e1368c5a996c6e0a3794ca
FATES T-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.9: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE T-W column 6 12 -1 108 -1 204 -1
RAISED T-W 10 0.971484 106 0.971484 202 0.971484
PROBE T-W bisect level 0.971484 held call - agree - pass True other none stray none index 0 zero 1 E -992.637588467554 buf 6589732622fef4384d563dbcad3e46c84bbf5edfc8f9414e3e50e8c30d22d50c
FATES T-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS T-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.9: H(5,4) +1
BISECT T-W LINE lo 0.971406 hi 0.971484 mid 0.971445 flags 0
DRIVE P-none column 6 12 -1 108 -1 204 -1
RAISED P-none 10 0.965000 202 0.965000
PROBE P-none bisect level 0.965000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.465369746156 buf 155fc15e98ef31f0e2c18f2ea0d269c2ff9b1c123216baf708dd17deebc75942
FATES P-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.8: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE P-none column 6 12 -1 108 -1 204 -1
RAISED P-none 10 0.985000 202 0.985000
PROBE P-none bisect level 0.985000 held call - agree - pass True other none stray none index 0 zero 1 E -1002.912493399996 buf fe2e5244ecb6bffdf9fd04e5b9b4126bec6a52de5eb5f2e8730a12b451c5340f
FATES P-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.8: H(5,4) +1
DRIVE P-none column 6 12 -1 108 -1 204 -1
RAISED P-none 10 0.975000 202 0.975000
PROBE P-none bisect level 0.975000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.380185624374 buf 661d00f109aa4e719d37958ecbc899c866931c7de0199d8095fbc082e8e1bda7
FATES P-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.8: H(5,4) +1 | 6.0: H(5,0) +1, H(5,8) +1
DRIVE P-none column 6 12 -1 108 -1 204 -1
RAISED P-none 10 0.980000 202 0.980000
PROBE P-none bisect level 0.980000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.338244295688 buf 6b0546c6932a5c06fd7363bc6e44955c2a3889c454b2ec4fb079b0dfce1664b4
FATES P-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.8: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE P-none column 6 12 -1 108 -1 204 -1
RAISED P-none 10 0.982500 202 0.982500
PROBE P-none bisect level 0.982500 held call - agree - pass True other none stray none index 0 zero 1 E -1002.949512392331 buf d9e81ac57f01fa8ea771c4555fda0c9b1501d12bec9eb80815d79bc403128a17
FATES P-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.8: H(5,4) +1
DRIVE P-none column 6 12 -1 108 -1 204 -1
RAISED P-none 10 0.981250 202 0.981250
PROBE P-none bisect level 0.981250 held call - agree - pass True other none stray none index 0 zero 1 E -1002.968805576028 buf 20915247b11acbc173adf8b0f8456c79cf66fbd9554bb1f1c1cf141120cd1a3c
FATES P-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.8: H(5,4) +1
DRIVE P-none column 6 12 -1 108 -1 204 -1
RAISED P-none 10 0.980625 202 0.980625
PROBE P-none bisect level 0.980625 held call - agree - pass True other none stray none index 0 zero 1 E -1002.978842656717 buf 0d24b2f69025ce80846beeda950d48c9a85d5cd04b42dcbc6f0c000ac857b918
FATES P-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.8: H(5,4) +1
DRIVE P-none column 6 12 -1 108 -1 204 -1
RAISED P-none 10 0.980312 202 0.980312
PROBE P-none bisect level 0.980312 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.335637141884 buf c9708716b07fd76dc43d60731f4ac5376c2d3aacee1dd29f922529b40cc4628f
FATES P-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.8: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE P-none column 6 12 -1 108 -1 204 -1
RAISED P-none 10 0.980469 202 0.980469
PROBE P-none bisect level 0.980469 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.334334187048 buf 890ca0e428810ee6e217011f02595b1307b05805ed5c7e34a453f90e4170a821
FATES P-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.8: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE P-none column 6 12 -1 108 -1 204 -1
RAISED P-none 10 0.980547 202 0.980547
PROBE P-none bisect level 0.980547 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.333682865060 buf e56d5e1dd3b9edde624cd321ad1dbc56053e31cf0e46e64bf1f56a44658f0535
FATES P-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.8: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
BISECT P-none LINE lo 0.980547 hi 0.980625 mid 0.980586 flags 0
DRIVE P-full column 6 12 -1 108 -1 204 -1
RAISED P-full 10 0.965000 202 0.965000
PROBE P-full bisect level 0.965000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.564854222016 buf 1232efea2c2235582ddcaf97f2e1e4918d633396090d5c583c02a3b5f58d6ccf
FATES P-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE P-full column 6 12 -1 108 -1 204 -1
RAISED P-full 10 0.985000 202 0.985000
PROBE P-full bisect level 0.985000 held call - agree - pass True other none stray none index 0 zero 1 E -982.312299130985 buf df780785694a5214636fcfde5cf0abde9c2cb6cacb37a87fadd6d910be37cb4c
FATES P-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1
DRIVE P-full column 6 12 -1 108 -1 204 -1
RAISED P-full 10 0.975000 202 0.975000
PROBE P-full bisect level 0.975000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.479643662683 buf 90578a799cd7c4a81a4433b21795f5b026a75b9b41254e05496c89be5cd30f76
FATES P-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE P-full column 6 12 -1 108 -1 204 -1
RAISED P-full 10 0.980000 202 0.980000
PROBE P-full bisect level 0.980000 held call - agree - pass True other none stray none index 0 zero 1 E -982.381031157588 buf 6e2ca2173bef963a3b58b411d98b836f84af1aa709c032e7ec7a33d9aca3593c
FATES P-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1
DRIVE P-full column 6 12 -1 108 -1 204 -1
RAISED P-full 10 0.977500 202 0.977500
PROBE P-full bisect level 0.977500 held call - agree - pass True other none stray none index 0 zero 1 E -982.417004466802 buf c10408f38746f0a5339c5804f1d7c75a7225564b453a0a18e7b3e510b83ea941
FATES P-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1
DRIVE P-full column 6 12 -1 108 -1 204 -1
RAISED P-full 10 0.976250 202 0.976250
PROBE P-full bisect level 0.976250 held call - agree - pass True other none stray none index 0 zero 1 E -982.435724631614 buf dccf7680ea06b49323d7ce6b7c7876574a7be41c1b974a622822ef5bcc392902
FATES P-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1
DRIVE P-full column 6 12 -1 108 -1 204 -1
RAISED P-full 10 0.975625 202 0.975625
PROBE P-full bisect level 0.975625 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.474375878378 buf bf99853cf67c409a290612439a95711a8b16a8a0bb013f2df5cf7cf48397a3db
FATES P-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE P-full column 6 12 -1 108 -1 204 -1
RAISED P-full 10 0.975938 202 0.975938
PROBE P-full bisect level 0.975938 held call - agree - pass True other none stray none index 0 zero 1 E -982.440554795597 buf 88ea28e184735d2f6e936bd6fce8fe8625fa15734cdfe15395f38e6e870f7fc0
FATES P-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1
DRIVE P-full column 6 12 -1 108 -1 204 -1
RAISED P-full 10 0.975781 202 0.975781
PROBE P-full bisect level 0.975781 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.473059984438 buf 0049605ecd7eba801d4c685f43f17aa5b6cc73457c0e927b11f238bb92dcaff0
FATES P-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE P-full column 6 12 -1 108 -1 204 -1
RAISED P-full 10 0.975859 202 0.975859
PROBE P-full bisect level 0.975859 held call - agree - pass True other none stray none index 0 zero 1 E -982.441782197290 buf ee0538e517d6e755e490edbd59428bbc42be490e52b29cd53c93183cf8b7ea72
FATES P-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1
BISECT P-full LINE lo 0.975781 hi 0.975859 mid 0.975820 flags 0
DRIVE P-C3 column 6 12 -1 108 -1 204 -1
RAISED P-C3 10 0.965000 202 0.965000
PROBE P-C3 bisect level 0.965000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.783123653446 buf 142e504faf02f652f39db3895307f952c981087c4bf20b5e92c4f5529b8748c4
FATES P-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE P-C3 column 6 12 -1 108 -1 204 -1
RAISED P-C3 10 0.985000 202 0.985000
PROBE P-C3 bisect level 0.985000 held call - agree - pass True other none stray none index 0 zero 1 E -992.628929296561 buf bdbe75c88fbaa1f03b7cf92dba5666f2d5414fac32d69d406c3c6c972ef19da0
FATES P-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1
DRIVE P-C3 column 6 12 -1 108 -1 204 -1
RAISED P-C3 10 0.975000 202 0.975000
PROBE P-C3 bisect level 0.975000 held call - agree - pass True other none stray none index 0 zero 1 E -992.767790541616 buf 0be1e179a34adc45a69dc4e5a8fd16c02611b623ada3a012d8a9dd6b05d26784
FATES P-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1
DRIVE P-C3 column 6 12 -1 108 -1 204 -1
RAISED P-C3 10 0.970000 202 0.970000
PROBE P-C3 bisect level 0.970000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.740293536250 buf 6eceb8213a55605b3f40839b25bf2d35ee7f70976ced2661bd3d85128916d7d6
FATES P-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,0) +1, H(5,4) +1, H(5,8) +1
DRIVE P-C3 column 6 12 -1 108 -1 204 -1
RAISED P-C3 10 0.972500 202 0.972500
PROBE P-C3 bisect level 0.972500 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.719043261822 buf 977c3161624b5e350231fb30aa222da2cddc851c44eee3568e2f96603bd6dd96
FATES P-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1 | 6.2: H(5,0) +1, H(5,8) +1
DRIVE P-C3 column 6 12 -1 108 -1 204 -1
RAISED P-C3 10 0.973750 202 0.973750
PROBE P-C3 bisect level 0.973750 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.708458950478 buf 0466fd9e436080634d264213af239198aa925f488b83ed51bdcbc0d5b8c31dd6
FATES P-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE P-C3 column 6 12 -1 108 -1 204 -1
RAISED P-C3 10 0.974375 202 0.974375
PROBE P-C3 bisect level 0.974375 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.703176955449 buf 86c21bc553d958cd30cc068a511d2d1388281bad97b9596fbe8adc7c55509e66
FATES P-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE P-C3 column 6 12 -1 108 -1 204 -1
RAISED P-C3 10 0.974687 202 0.974687
PROBE P-C3 bisect level 0.974687 held call - agree - pass True other none stray none index 0 zero 1 E -992.772530520579 buf 66321a6e8dcf96db2a667accc6ec4da3a9ff34ed860ab5ab77944d87a2099723
FATES P-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1
DRIVE P-C3 column 6 12 -1 108 -1 204 -1
RAISED P-C3 10 0.974531 202 0.974531
PROBE P-C3 bisect level 0.974531 held call - agree - pass True other none stray none index 0 zero 1 E -992.774933069869 buf 0a7fa2b3301f0140ececaa227bfaa5f9c6cf62dba35f9b35aadcce66bce132af
FATES P-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1
DRIVE P-C3 column 6 12 -1 108 -1 204 -1
RAISED P-C3 10 0.974453 202 0.974453
PROBE P-C3 bisect level 0.974453 held call - agree - pass True other none stray none index 0 zero 1 E -992.776147359996 buf 70ed0a982916c4efdf43601fd1c315229229049b91bb9a561c45247caf93cbd1
FATES P-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1
BISECT P-C3 LINE lo 0.974375 hi 0.974453 mid 0.974414 flags 0
DRIVE P-C2 column 6 12 -1 108 -1 204 -1
RAISED P-C2 10 0.965000 202 0.965000
PROBE P-C2 bisect level 0.965000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.486099728141 buf 73ace5ff404bc4a081dc4c88cf82b43016380be2b9d188c25bc3739db0a4c5d0
FATES P-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 | 5.9: H(5,0) +1
DRIVE P-C2 column 6 12 -1 108 -1 204 -1
RAISED P-C2 10 0.985000 202 0.985000
PROBE P-C2 bisect level 0.985000 held call - agree - pass True other none stray none index 0 zero 1 E -992.174143498349 buf d53d5e6b35ef24e98f81e7ef72bf4fda126f587a3fe1158863cc0440deae4038
FATES P-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1
DRIVE P-C2 column 6 12 -1 108 -1 204 -1
RAISED P-C2 10 0.975000 202 0.975000
PROBE P-C2 bisect level 0.975000 held call - agree - pass True other none stray none index 0 zero 1 E -996.509619650647 buf 8147ca0e382ee68d0182eb3b01d185cc1f76c7fdc4a66755400490db024fa7d8
FATES P-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1 | 5.9: H(5,8) +1
DRIVE P-C2 column 6 12 -1 108 -1 204 -1
RAISED P-C2 10 0.970000 202 0.970000
PROBE P-C2 bisect level 0.970000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.443275274165 buf 4e689bcebebad1f7dc591f3a4014118b6ebefb46366be207f2082795a55d6ba5
FATES P-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 | 6.1: H(5,0) +1
DRIVE P-C2 column 6 12 -1 108 -1 204 -1
RAISED P-C2 10 0.972500 202 0.972500
PROBE P-C2 bisect level 0.972500 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.422027831046 buf e893d39193df87659e96f681433cd8f465337cd25c5f8439c3c6fc7b80292e48
FATES P-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1 | 5.7: H(5,8) +1 | 6.2: H(5,0) +1
DRIVE P-C2 column 6 12 -1 108 -1 204 -1
RAISED P-C2 10 0.973750 202 0.973750
PROBE P-C2 bisect level 0.973750 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.411444935283 buf 71a16ff9ff9738996e3855ef8cbfafda6d94e42e571871f1b803b7bcaa67df56
FATES P-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1 | 5.8: H(5,8) +1 | 2pi: H(5,0) +1
DRIVE P-C2 column 6 12 -1 108 -1 204 -1
RAISED P-C2 10 0.974375 202 0.974375
PROBE P-C2 bisect level 0.974375 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.406163648024 buf 8671f5ee06f0ee5895767feb4f7c26a46f741cb279ed27050b801ed3a13fbf22
FATES P-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1 | 5.8: H(5,8) +1 | 2pi: H(5,0) +1
DRIVE P-C2 column 6 12 -1 108 -1 204 -1
RAISED P-C2 10 0.974687 202 0.974687
PROBE P-C2 bisect level 0.974687 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.403525538850 buf 01312a38845532a03b5655c4f8b8cea54045773f0442c0659e5b8ad8055ef40e
FATES P-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1 | 5.8: H(5,8) +1 | 2pi: H(5,0) +1
DRIVE P-C2 column 6 12 -1 108 -1 204 -1
RAISED P-C2 10 0.974844 202 0.974844
PROBE P-C2 bisect level 0.974844 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.402207117166 buf b0d6cfec7c880e05ea9b155e3b5da0d102bb8ff8b1656d0664a5b376a2faa112
FATES P-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1 | 5.8: H(5,8) +1 | 2pi: H(5,0) +1
DRIVE P-C2 column 6 12 -1 108 -1 204 -1
RAISED P-C2 10 0.974922 202 0.974922
PROBE P-C2 bisect level 0.974922 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.401548064460 buf 61d70ba0962d7929fb26d748dc397c128a645ea8792ad9e59ec806ccf06cf62d
FATES P-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1 | 5.9: H(5,8) +1 | 2pi: H(5,0) +1
BISECT P-C2 LINE lo 0.974922 hi 0.975000 mid 0.974961 flags 0
DRIVE P-W column 6 12 -1 108 -1 204 -1
RAISED P-W 10 0.965000 202 0.965000
PROBE P-W bisect level 0.965000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.486084763845 buf f81bfbe4b40b0811f015561247fb25fe8d69a8ebc4d694711aadd2966a2c5d5f
FATES P-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1 | 6.1: H(5,0) +1, H(5,8) +1
DRIVE P-W column 6 12 -1 108 -1 204 -1
RAISED P-W 10 0.985000 202 0.985000
PROBE P-W bisect level 0.985000 held call - agree - pass True other none stray none index 0 zero 1 E -992.503402891882 buf ff9d15ddad490bb8ff77787403225e212e817d2c57dfaf7691fb7e71bebb105b
FATES P-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1
DRIVE P-W column 6 12 -1 108 -1 204 -1
RAISED P-W 10 0.975000 202 0.975000
PROBE P-W bisect level 0.975000 held call - agree - pass True other none stray none index 0 zero 1 E -992.636375521387 buf c98ada14d07982baf03340c0f8a00002eb3c8f3b62097291fe50e2e140b3501e
FATES P-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1
DRIVE P-W column 6 12 -1 108 -1 204 -1
RAISED P-W 10 0.970000 202 0.970000
PROBE P-W bisect level 0.970000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.443245348538 buf e7477a04e3ebc44318bb24369195b57c75d777e0c321d653b79373d1c1a7757b
FATES P-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE P-W column 6 12 -1 108 -1 204 -1
RAISED P-W 10 0.972500 202 0.972500
PROBE P-W bisect level 0.972500 held call - agree - pass True other none stray none index 0 zero 1 E -992.671887803125 buf e1b3398164594c12fe6a94394da8631c1405066e9c45ea051022cce8cb405815
FATES P-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1
DRIVE P-W column 6 12 -1 108 -1 204 -1
RAISED P-W 10 0.971250 202 0.971250
PROBE P-W bisect level 0.971250 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.432604243482 buf 1f2fff67f5127d5f54e27cc5f1661d22697839932257d29f05917046f631d376
FATES P-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE P-W column 6 12 -1 108 -1 204 -1
RAISED P-W 10 0.971875 202 0.971875
PROBE P-W bisect level 0.971875 held call - agree - pass True other none stray none index 0 zero 1 E -992.681076913835 buf 8c089a4b8fe550b4643608844e6a86c1f9eba024ed39f36d4210358f34bf3ba4
FATES P-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1
DRIVE P-W column 6 12 -1 108 -1 204 -1
RAISED P-W 10 0.971562 202 0.971562
PROBE P-W bisect level 0.971562 held call - agree - pass True other none stray none index 0 zero 1 E -992.685762073121 buf a599e8d38215062a258b3db36aab10da7fbe9a36647aed3c778e7e2079340970
FATES P-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1
DRIVE P-W column 6 12 -1 108 -1 204 -1
RAISED P-W 10 0.971406 202 0.971406
PROBE P-W bisect level 0.971406 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.431276026159 buf aacc834404f2c71f659184c6a8106fa0541d284c92a6b6b794ca17397bb45b37
FATES P-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1 | 2pi: H(5,0) +1, H(5,8) +1
DRIVE P-W column 6 12 -1 108 -1 204 -1
RAISED P-W 10 0.971484 202 0.971484
PROBE P-W bisect level 0.971484 held call - agree - pass True other none stray none index 0 zero 1 E -992.686949996064 buf 885d535a8b71c4e927d1be07ab2dce64b85720f0f35f86b95a81341d6116f75a
FATES P-W (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=NOT ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS P-W 3.3: H(6,0) -1, H(6,8) -1 | 3.4: H(6,4) -1 | 5.5: H(5,4) +1
BISECT P-W LINE lo 0.971406 hi 0.971484 mid 0.971445 flags 0
DRIVE RP-full row 0 2 +1 10 +1 18 +1
RAISED RP-full 4 0.983000 12 0.983000
PROBE RP-full bisect level 0.983000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.664758979652 buf 3982d97e4c748eeb14c85f57fd9f220f4a1564b1309d9e276858a9eaebe71b8c
FATES RP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.8: H(2,0) -1, H(6,0) -1
DRIVE RP-full row 0 2 +1 10 +1 18 +1
RAISED RP-full 4 0.998000 12 0.998000
PROBE RP-full bisect level 0.998000 held call - agree - pass True other none stray none index 0 zero 1 E -981.542776441947 buf be4020a1fea8b8a54763b341693f82baf26a29bdc5cb20a5887e6a79287da601
FATES RP-full (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1
DRIVE RP-full row 0 2 +1 10 +1 18 +1
RAISED RP-full 4 0.990500 12 0.990500
PROBE RP-full bisect level 0.990500 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.603009437447 buf 4c055e261bfae172315c780d715996d5fd74eca5741faf354aa14b9853a0634f
FATES RP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 6.2: H(2,0) -1, H(6,0) -1
DRIVE RP-full row 0 2 +1 10 +1 18 +1
RAISED RP-full 4 0.994250 12 0.994250
PROBE RP-full bisect level 0.994250 held call - agree - pass True other none stray none index 0 zero 1 E -981.605747478454 buf f8552628762a6e30a0bbdfc6333c10baa5a55ea70e24874e708176d0fc3cda0c
FATES RP-full (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1
DRIVE RP-full row 0 2 +1 10 +1 18 +1
RAISED RP-full 4 0.992375 12 0.992375
PROBE RP-full bisect level 0.992375 held call - agree - pass True other none stray none index 0 zero 1 E -981.639890639743 buf 6af52ff888be177cdd93e6b5e512eba9ef681331745a51a0ea399825dc463aba
FATES RP-full (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1
DRIVE RP-full row 0 2 +1 10 +1 18 +1
RAISED RP-full 4 0.991437 12 0.991437
PROBE RP-full bisect level 0.991437 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.595356300197 buf 4ca3fa6b5a4d7fd69e65c7a0d9e3b529b1c11d55a05153cc91b6b46b234895c4
FATES RP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 2pi: H(2,0) -1, H(6,0) -1
DRIVE RP-full row 0 2 +1 10 +1 18 +1
RAISED RP-full 4 0.991906 12 0.991906
PROBE RP-full bisect level 0.991906 held call - agree - pass True other none stray none index 0 zero 1 E -981.649063507891 buf b9a02e5d02cb8012c60de596a590fa84464d6271b0651607c4fb53c32c6c6fa8
FATES RP-full (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1
DRIVE RP-full row 0 2 +1 10 +1 18 +1
RAISED RP-full 4 0.991672 12 0.991672
PROBE RP-full bisect level 0.991672 held call - agree - pass True other none stray none index 0 zero 1 E -986.355045869675 buf f284014ebf794aa98591692b2da75ddbc75450d83523914044fe9c349d08d198
FATES RP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 2pi: H(2,0) -1
DRIVE RP-full row 0 2 +1 10 +1 18 +1
RAISED RP-full 4 0.991555 12 0.991555
PROBE RP-full bisect level 0.991555 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.594400673509 buf 40acdb69f2280d7690280a2a6867e8ebd9f339ce79ea690273b579f6875b8471
FATES RP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 2pi: H(2,0) -1, H(6,0) -1
DRIVE RP-full row 0 2 +1 10 +1 18 +1
RAISED RP-full 4 0.991613 12 0.991613
PROBE RP-full bisect level 0.991613 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.593922944691 buf 479ecf02b9354e8823e15e5bd8e248f52e7328c4a15a2b47bac3d4f67361c4e5
FATES RP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 2pi: H(2,0) -1, H(6,0) -1
BISECT RP-full LINE lo 0.991613 hi 0.991672 mid 0.991643 flags 0
DRIVE RP-none row 0 2 +1 10 +1 18 +1
RAISED RP-none 4 0.983000 12 0.983000
PROBE RP-none bisect level 0.983000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.313283890954 buf 8551d2838a8a7f7e2f0a0c3217d0d81f81beabac620b75dd08ee4e3b48dd056f
FATES RP-none (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-none 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.7: H(2,0) -1, H(6,0) -1
DRIVE RP-none row 0 2 +1 10 +1 18 +1
RAISED RP-none 4 0.998000 12 0.998000
PROBE RP-none bisect level 0.998000 held call - agree - pass True other none stray none index 0 zero 1 E -1002.052425844696 buf e486efabb406b4605d416e97bf02432b689ea63d247ef4017b966871c5d6e5a7
FATES RP-none (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-none 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1
DRIVE RP-none row 0 2 +1 10 +1 18 +1
RAISED RP-none 4 0.990500 12 0.990500
PROBE RP-none bisect level 0.990500 held call - agree - pass True other none stray none index 0 zero 1 E -1006.946602402141 buf c5e9ac1f1b1e5df492efadd4970631373ef882cfef3b4ce034a792261f64aff0
FATES RP-none (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-none 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 6.1: H(6,0) -1
DRIVE RP-none row 0 2 +1 10 +1 18 +1
RAISED RP-none 4 0.986750 12 0.986750
PROBE RP-none bisect level 0.986750 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.282296444328 buf 917bbdf0682a016ac832c330c9affcb16c0874c1fa3d82ddcebd19f8c1fd5436
FATES RP-none (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-none 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.9: H(2,0) -1, H(6,0) -1
DRIVE RP-none row 0 2 +1 10 +1 18 +1
RAISED RP-none 4 0.988625 12 0.988625
PROBE RP-none bisect level 0.988625 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.266890709969 buf d1b82364ce426ca6f99e8e936d64c3345305bb56fce321d06557755c4b0af680
FATES RP-none (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-none 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 6.0: H(2,0) -1, H(6,0) -1
DRIVE RP-none row 0 2 +1 10 +1 18 +1
RAISED RP-none 4 0.989562 12 0.989562
PROBE RP-none bisect level 0.989562 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.259209694150 buf 5f0ff97cce15ad45fcd4267790e51a4e2bc502d532c0e821b4309194520c7d6c
FATES RP-none (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-none 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 6.1: H(2,0) -1, H(6,0) -1
DRIVE RP-none row 0 2 +1 10 +1 18 +1
RAISED RP-none 4 0.990031 12 0.990031
PROBE RP-none bisect level 0.990031 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.255374630976 buf 961806c42f3ff8cc5c04e12d388ff10d930471d29045f3c8d7560109e232d725
FATES RP-none (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-none 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 6.1: H(2,0) -1, H(6,0) -1
DRIVE RP-none row 0 2 +1 10 +1 18 +1
RAISED RP-none 4 0.990266 12 0.990266
PROBE RP-none bisect level 0.990266 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.253458458318 buf 161c4aeb409f0f2d9ff4c626761451b54bba4ed2c2af23f7dfe5267cc50ae98f
FATES RP-none (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-none 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 6.1: H(2,0) -1, H(6,0) -1
DRIVE RP-none row 0 2 +1 10 +1 18 +1
RAISED RP-none 4 0.990383 12 0.990383
PROBE RP-none bisect level 0.990383 held call - agree - pass True other none stray none index 0 zero 1 E -1006.947957843927 buf 1785c54379f8314a2450ce04e03ea0e4a8f7b36abc08344dad45644a9a419028
FATES RP-none (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-none 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 6.1: H(6,0) -1
DRIVE RP-none row 0 2 +1 10 +1 18 +1
RAISED RP-none 4 0.990324 12 0.990324
PROBE RP-none bisect level 0.990324 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.252979556599 buf a4c597db0f538690b0c8d10fc0a1203bb43ab4dd7c49a6668a4457b3ce1f57d5
FATES RP-none (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-none 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 6.1: H(2,0) -1, H(6,0) -1
BISECT RP-none LINE lo 0.990324 hi 0.990383 mid 0.990354 flags 0
DRIVE RP-low row 0 2 +1 10 +1 18 +1
RAISED RP-low 4 0.975000 12 0.975000
PROBE RP-low bisect level 0.975000 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.253555969225 buf 7dc9a28d1e23a3cbcde08e9678d4ca5e675cb960219fe349c6670199db63aae6
FATES RP-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.4: H(2,0) -1 | 6.1: H(6,0) -1
DRIVE RP-low row 0 2 +1 10 +1 18 +1
RAISED RP-low 4 0.995000 12 0.995000
PROBE RP-low bisect level 0.995000 held call - agree - pass True other none stray none index 0 zero 1 E -988.162225219358 buf 5b677914d288948358d124469f0fcedb5c314771d4eacfaf2aea602e7bfff294
FATES RP-low (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-low 3.6: H(5,0) +1, H(9,0) +1 | 3.7: H(1,0) +1 | 4.4: H(10,0) -1
DRIVE RP-low row 0 2 +1 10 +1 18 +1
RAISED RP-low 4 0.985000 12 0.985000
PROBE RP-low bisect level 0.985000 held call - agree - pass True other none stray none index 0 zero 1 E -993.059800686574 buf f2b3cb54a8cd38a746835e85e5c160993e17d66686129bc8e382d531e6b1b552
FATES RP-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-low 3.6: H(5,0) +1, H(9,0) +1 | 3.7: H(1,0) +1 | 4.4: H(10,0) -1 | 5.8: H(2,0) -1
DRIVE RP-low row 0 2 +1 10 +1 18 +1
RAISED RP-low 4 0.980000 12 0.980000
PROBE RP-low bisect level 0.980000 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.211606114605 buf 132e8043e7667156816b77a7770611528126c2408d762ae0240b5a948dbb48c0
FATES RP-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-low 3.6: H(5,0) +1, H(9,0) +1 | 3.7: H(1,0) +1 | 4.4: H(10,0) -1 | 5.6: H(2,0) -1 | 2pi: H(6,0) -1
DRIVE RP-low row 0 2 +1 10 +1 18 +1
RAISED RP-low 4 0.982500 12 0.982500
PROBE RP-low bisect level 0.982500 held call - agree - pass True other none stray none index 0 zero 1 E -993.088768646726 buf 0ce50bad68879e9b18f19bca174eccb0563153ac6d2b74ee8f8b4dfb47635942
FATES RP-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-low 3.6: H(5,0) +1, H(9,0) +1 | 3.7: H(1,0) +1 | 4.4: H(10,0) -1 | 5.7: H(2,0) -1
DRIVE RP-low row 0 2 +1 10 +1 18 +1
RAISED RP-low 4 0.981250 12 0.981250
PROBE RP-low bisect level 0.981250 held call - agree - pass True other none stray none index 0 zero 1 E -993.103677185626 buf 5f844904aa424dfcca0dc36ec0fb252e1a9eaaa3a0afc6c669d646c560df82be
FATES RP-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-low 3.6: H(5,0) +1, H(9,0) +1 | 3.7: H(1,0) +1 | 4.4: H(10,0) -1 | 5.6: H(2,0) -1
DRIVE RP-low row 0 2 +1 10 +1 18 +1
RAISED RP-low 4 0.980625 12 0.980625
PROBE RP-low bisect level 0.980625 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.206392399735 buf 97160cc0022edd7def3e0cb9eea28c128cedffa711b86756cd748c8bc1d8ff82
FATES RP-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-low 3.6: H(5,0) +1, H(9,0) +1 | 3.7: H(1,0) +1 | 4.4: H(10,0) -1 | 5.6: H(2,0) -1 | 2pi: H(6,0) -1
DRIVE RP-low row 0 2 +1 10 +1 18 +1
RAISED RP-low 4 0.980938 12 0.980938
PROBE RP-low bisect level 0.980938 held call - agree - pass True other none stray none index 0 zero 1 E -993.107482109000 buf 07d9378c6ab4d31776de73f1c189129caf7bedb36fc4e697a803e98eb04ec18c
FATES RP-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-low 3.6: H(5,0) +1, H(9,0) +1 | 3.7: H(1,0) +1 | 4.4: H(10,0) -1 | 5.6: H(2,0) -1
DRIVE RP-low row 0 2 +1 10 +1 18 +1
RAISED RP-low 4 0.980781 12 0.980781
PROBE RP-low bisect level 0.980781 held call - agree - pass True other none stray none index 0 zero 1 E -993.109404734012 buf f4283884278129bd158a04402d8518577b432effff55922061c70d467d584cd2
FATES RP-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-low 3.6: H(5,0) +1, H(9,0) +1 | 3.7: H(1,0) +1 | 4.4: H(10,0) -1 | 5.6: H(2,0) -1
DRIVE RP-low row 0 2 +1 10 +1 18 +1
RAISED RP-low 4 0.980703 12 0.980703
PROBE RP-low bisect level 0.980703 held call - agree - pass True other none stray none index 0 zero 1 E -993.110373738765 buf 7fefe2e4eefbe77934b566c78538ba8b80b91363bf0a5727a2f4c98e98893768
FATES RP-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RP-low 3.6: H(5,0) +1, H(9,0) +1 | 3.7: H(1,0) +1 | 4.4: H(10,0) -1 | 5.6: H(2,0) -1
BISECT RP-low LINE lo 0.980625 hi 0.980703 mid 0.980664 flags 0
DRIVE RT-full row 0 2 +1 10 +1 18 +1
RAISED RT-full 4 0.983000 12 0.983000 20 0.983000
PROBE RT-full bisect level 0.983000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.567074277991 buf 8187b853c0b890f3ce06eace8163ef1fc5470b0f04cf3dc71931fa8d5dc7e7f5
FATES RT-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RT-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 5.3: H(2,0) -1, H(6,0) -1, H(10,0) -1
DRIVE RT-full row 0 2 +1 10 +1 18 +1
RAISED RT-full 4 0.998000 12 0.998000 20 0.998000
PROBE RT-full bisect level 0.998000 held call - agree - pass True other none stray none index 0 zero 1 E -976.204970720585 buf e96f577430fea663a36bdd8d772137cedacf33a653adc0e9a849c1b07478978c
FATES RT-full (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=NOT ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RT-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1
DRIVE RT-full row 0 2 +1 10 +1 18 +1
RAISED RT-full 4 0.990500 12 0.990500 20 0.990500
PROBE RT-full bisect level 0.990500 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.474449937970 buf 31fdcdb16249afef46061985c3b8ea3f8b51d4fa24fb4063fd57e6e17f47ad0d
FATES RT-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RT-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 5.7: H(2,0) -1, H(6,0) -1, H(10,0) -1
DRIVE RT-full row 0 2 +1 10 +1 18 +1
RAISED RT-full 4 0.994250 12 0.994250 20 0.994250
PROBE RT-full bisect level 0.994250 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.428660725855 buf 9101a6c932c1faa595e264666971bcfc7292ba124b7a28e8fc506c9894d439a9
FATES RT-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RT-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 6.0: H(2,0) -1, H(6,0) -1, H(10,0) -1
DRIVE RT-full row 0 2 +1 10 +1 18 +1
RAISED RT-full 4 0.996125 12 0.996125 20 0.996125
PROBE RT-full bisect level 0.996125 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.405895136665 buf b4119c6763241b4870abe778f8a063a0a91f099be7343b6b97706e44fb5b73d5
FATES RT-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RT-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 2pi: H(2,0) -1, H(6,0) -1, H(10,0) -1
DRIVE RT-full row 0 2 +1 10 +1 18 +1
RAISED RT-full 4 0.997062 12 0.997062 20 0.997062
PROBE RT-full bisect level 0.997062 held call - agree - pass True other none stray none index 0 zero 1 E -976.235755930884 buf 8a240c7078ca124d189433079bd7f0d37e368656813a24badbd93429620d094b
FATES RT-full (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=NOT ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RT-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1
DRIVE RT-full row 0 2 +1 10 +1 18 +1
RAISED RT-full 4 0.996594 12 0.996594 20 0.996594
PROBE RT-full bisect level 0.996594 held call - agree - pass True other none stray none index 0 zero 1 E -976.252262498150 buf 54b846564c08195fa057a8ef600188fef23fe31824a4fdf6773806ad18e699fb
FATES RT-full (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=NOT ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RT-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1
DRIVE RT-full row 0 2 +1 10 +1 18 +1
RAISED RT-full 4 0.996359 12 0.996359 20 0.996359
PROBE RT-full bisect level 0.996359 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.403055450117 buf 0cc664eb1c157817c5a5405422c20a96cdd6b58534b72158a9941a9519528f10
FATES RT-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RT-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 2pi: H(2,0) -1, H(6,0) -1, H(10,0) -1
DRIVE RT-full row 0 2 +1 10 +1 18 +1
RAISED RT-full 4 0.996477 12 0.996477 20 0.996477
PROBE RT-full bisect level 0.996477 held call - agree - pass True other none stray none index 0 zero 1 E -976.256619420131 buf 57ee6150499dd29495a263b9ce8c855df6b4a82c4c76a4a4b22bd0a0ccbda4b2
FATES RT-full (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=NOT ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RT-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1
DRIVE RT-full row 0 2 +1 10 +1 18 +1
RAISED RT-full 4 0.996418 12 0.996418 20 0.996418
PROBE RT-full bisect level 0.996418 held call - agree - pass True other none stray none index 0 zero 1 E -976.258867524095 buf 6a98f4f64a3d89fb813ab5292074d99b4d218852d25ffd11e944a78072344607
FATES RT-full (2,0)=NOT ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=NOT ERASED (10,4)=KEPT (10,8)=KEPT
CROSS RT-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1
BISECT RT-full LINE lo 0.996359 hi 0.996418 mid 0.996389 flags 0
PACE sweeps wall 1952.849 s runs 26287
DRIVE OS-col column 6 12 -1 108 -1 204 -1
RAISED OS-col 10 0.988000
PROBE OS-col bisect level 0.988000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.489783489324 buf 27f0da4007200a89ebda54dcae9c7e348610fee94ec65e3569cadf6bf3259e8f
FATES OS-col (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OS-col 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1, H(5,8) +1 || 2pi+6/10 up: H(5,0) +1
RELEASE OS-col 4.517812 rung 2pi+6/10 pass up
DRIVE OS-col column 6 12 -1 108 -1 204 -1
RAISED OS-col 10 0.994000
PROBE OS-col bisect level 0.994000 held call - agree - pass True other none stray none index 0 zero 1 E -987.087536922573 buf 30ac8640b840ee8a0f1c6cad4d263de5ba918699c7fe4175f09f5ad21f95105e
FATES OS-col (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OS-col 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OS-col 3.978844 rung 2pi+13/10 pass up
DRIVE OS-col column 6 12 -1 108 -1 204 -1
RAISED OS-col 10 0.991000
PROBE OS-col bisect level 0.991000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.477499949422 buf 1443bf84d7c61b6f02c8b30c724aabf128d2b1f557665208b94da64fc709a9a7
FATES OS-col (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OS-col 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1, H(5,8) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OS-col 4.795672 rung 2pi+11/10 pass up
DRIVE OS-col column 6 12 -1 108 -1 204 -1
RAISED OS-col 10 0.992500
PROBE OS-col bisect level 0.992500 held call - agree - pass True other none stray none index 0 zero 1 E -987.093766902205 buf dc085ba8e23994e36cb1680bbcc475bc09464a24be6bf136646a3a8e54c573b7
FATES OS-col (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OS-col 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OS-col 3.974080 rung 2pi+13/10 pass up
DRIVE OS-col column 6 12 -1 108 -1 204 -1
RAISED OS-col 10 0.991750
PROBE OS-col bisect level 0.991750 held call - agree - pass True other none stray none index 0 zero 1 E -987.096888809136 buf 6d5eea15af793ca98082a0a9c1fd50129ae36096c181d68c54b8fe56a1f58178
FATES OS-col (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OS-col 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OS-col 3.971482 rung 2pi+13/10 pass up
DRIVE OS-col column 6 12 -1 108 -1 204 -1
RAISED OS-col 10 0.991375
PROBE OS-col bisect level 0.991375 held call - agree - pass True other none stray none index 0 zero 1 E -987.098451496449 buf e5166e47874393d606cb30e8d2932b3c6b66436a062b8ed15aa8a8c3cb1d337f
FATES OS-col (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OS-col 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OS-col 3.970155 rung 2pi+13/10 pass up
DRIVE OS-col column 6 12 -1 108 -1 204 -1
RAISED OS-col 10 0.991187
PROBE OS-col bisect level 0.991187 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.476734691587 buf 04ed3e07522b00e0d8b534ac8cba8fc4b6856fa385e0baa3ba103ff91f7fcfb9
FATES OS-col (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OS-col 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1, H(5,8) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OS-col 4.796824 rung 2pi+11/10 pass up
DRIVE OS-col column 6 12 -1 108 -1 204 -1
RAISED OS-col 10 0.991281
PROBE OS-col bisect level 0.991281 held call - agree - pass True other none stray none index 0 zero 1 E -987.098842349107 buf d0b859f17420a8de073d20d0ab37e90daa2c9ed8b19c3532b4fe4ff623481c5b
FATES OS-col (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OS-col 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OS-col 3.969838 rung 2pi+13/10 pass up
BISECT OS-col LINE lo 0.991187 hi 0.991281 mid 0.991234 flags 0
DRIVE OS-row row 0 2 +1 10 +1 18 +1
RAISED OS-row 12 0.992000
PROBE OS-row bisect level 0.992000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.725449852475 buf 8b12e63a68e4b561b260ee4c8e473d7b19ded31c19b04956cf8136e8b6b77409
FATES OS-row (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OS-row 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+6/10 up: H(6,0) -1
RELEASE OS-row 4.758602 rung 2pi+6/10 pass up
DRIVE OS-row row 0 2 +1 10 +1 18 +1
RAISED OS-row 12 0.998000
PROBE OS-row bisect level 0.998000 held call - agree - pass True other none stray none index 0 zero 1 E -987.155029396819 buf ad9de3f8f990b585a9c45e56bd604ac12c8862cbb16ad110f67a74b2e02bdee5
FATES OS-row (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OS-row 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OS-row 3.936292 rung 2pi+12/10 pass up
DRIVE OS-row row 0 2 +1 10 +1 18 +1
RAISED OS-row 12 0.995000
PROBE OS-row bisect level 0.995000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.713267001210 buf b778884d4c46a176fda52f5fcd7309f265b0a07bfdf83eb7541bcf0d455107f1
FATES OS-row (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OS-row 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OS-row 5.143370 rung 2pi+11/10 pass up
DRIVE OS-row row 0 2 +1 10 +1 18 +1
RAISED OS-row 12 0.996500
PROBE OS-row bisect level 0.996500 held call - agree - pass True other none stray none index 0 zero 1 E -987.161217150590 buf a90220a5ac4cd8de827987209a4c5844fb55c305b4b103dc1ff2046a031aa720
FATES OS-row (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OS-row 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OS-row 3.929687 rung 2pi+12/10 pass up
DRIVE OS-row row 0 2 +1 10 +1 18 +1
RAISED OS-row 12 0.995750
PROBE OS-row bisect level 0.995750 held call - agree - pass True other none stray none index 0 zero 1 E -987.164317863696 buf 922c5498ab3002027ee78aae1e4871da54d46588608f8712b062298ef25db94b
FATES OS-row (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OS-row 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OS-row 3.925994 rung 2pi+12/10 pass up
DRIVE OS-row row 0 2 +1 10 +1 18 +1
RAISED OS-row 12 0.995375
PROBE OS-row bisect level 0.995375 held call - agree - pass True other none stray none index 0 zero 1 E -987.165869933800 buf 3d8c2e00d0b80f2111e6b4a1cbeddeda257a23a06803dae29500b0752bea4c8a
FATES OS-row (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OS-row 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OS-row 3.924001 rung 2pi+12/10 pass up
DRIVE OS-row row 0 2 +1 10 +1 18 +1
RAISED OS-row 12 0.995187
PROBE OS-row bisect level 0.995187 held call - agree - pass True other none stray none index 0 zero 1 E -987.166646397803 buf 8a6941fe20a8eec4fdecf3219bb4e312d56ae3b75bd04fb5d4d363c2b8c22269
FATES OS-row (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OS-row 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OS-row 3.922959 rung 2pi+12/10 pass up
DRIVE OS-row row 0 2 +1 10 +1 18 +1
RAISED OS-row 12 0.995094
PROBE OS-row bisect level 0.995094 held call - agree - pass True other none stray none index 0 zero 1 E -987.167034737113 buf 84297c6ac3b353a1a18adaf9f59acfd0b134918c710e4f53eb419717c52bcead
FATES OS-row (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OS-row 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OS-row 3.922439 rung 2pi+12/10 pass up
BISECT OS-row LINE lo 0.995000 hi 0.995094 mid 0.995047 flags 0
DRIVE OT-full column 6 12 -1 108 -1 204 -1
RAISED OT-full 10 0.982000 106 0.982000 202 0.982000
PROBE OT-full bisect level 0.982000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.327478121912 buf db0e81ea98b7b6d5b628941b91745b376356277b301391c5c1b84177b7e384be
FATES OT-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+8/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-full 13.281015 rung 2pi+8/10 pass up
DRIVE OT-full column 6 12 -1 108 -1 204 -1
RAISED OT-full 10 0.990000 106 0.990000 202 0.990000
PROBE OT-full bisect level 0.990000 held call - agree - pass True other none stray none index 0 zero 1 E -980.466023779343 buf 6c49e2913c81d1e3944ec5beedc72b3e552f1c1a8f1e2f8f0d4204239c4b7386
FATES OT-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+14/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-full 12.458136 rung 2pi+14/10 pass up
DRIVE OT-full column 6 12 -1 108 -1 204 -1
RAISED OT-full 10 0.986000 106 0.986000 202 0.986000
PROBE OT-full bisect level 0.986000 held call - agree - pass True other none stray none index 0 zero 1 E -980.516311593394 buf 7587d78e9b8448e625646d36476373a85c10d6b08473bf20f7bf89a035e0bb17
FATES OT-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+14/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-full 12.428275 rung 2pi+14/10 pass up
DRIVE OT-full column 6 12 -1 108 -1 204 -1
RAISED OT-full 10 0.984000 106 0.984000 202 0.984000
PROBE OT-full bisect level 0.984000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.302585830288 buf 9b417b5cc71c6df945f107268623561279c4827dd1ed83d822764e8ef40126d5
FATES OT-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+10/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-full 13.629953 rung 2pi+10/10 pass up
DRIVE OT-full column 6 12 -1 108 -1 204 -1
RAISED OT-full 10 0.985000 106 0.985000 202 0.985000
PROBE OT-full bisect level 0.985000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.290177508955 buf 8662948fabaa99d29a358e7e3d9265f7dc0b0b88da311e1686f7e014b57cb7ec
FATES OT-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+11/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-full 13.797084 rung 2pi+11/10 pass up
DRIVE OT-full column 6 12 -1 108 -1 204 -1
RAISED OT-full 10 0.985500 106 0.985500 202 0.985500
PROBE OT-full bisect level 0.985500 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.283982770826 buf 8b2d8ce5c318bcaa82e4257ad7c56979df7db03cd5a7922bf26658bef05389ae
FATES OT-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+12/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-full 13.950274 rung 2pi+12/10 pass up
DRIVE OT-full column 6 12 -1 108 -1 204 -1
RAISED OT-full 10 0.985750 106 0.985750 202 0.985750
PROBE OT-full bisect level 0.985750 held call - agree - pass True other none stray none index 0 zero 1 E -980.519467864482 buf c1c5d2c1c44d269f9bbc094e5f85cdf89f54a849e1f04b282e21c23a6509f6df
FATES OT-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+14/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-full 12.426321 rung 2pi+14/10 pass up
DRIVE OT-full column 6 12 -1 108 -1 204 -1
RAISED OT-full 10 0.985625 106 0.985625 202 0.985625
PROBE OT-full bisect level 0.985625 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.282435066190 buf fe130cab59d76484bbdddca3793731cec0eaf8b5620f837d15dcc23130b3a3c5
FATES OT-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+12/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-full 13.951986 rung 2pi+12/10 pass up
DRIVE OT-full column 6 12 -1 108 -1 204 -1
RAISED OT-full 10 0.985688 106 0.985688 202 0.985688
PROBE OT-full bisect level 0.985688 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.281661360754 buf 288c3cb6d001da9f5d8b6989821a364761b959f27538d466a945672c512aa4bf
FATES OT-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+12/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-full 13.952819 rung 2pi+12/10 pass up
BISECT OT-full LINE lo 0.985688 hi 0.985750 mid 0.985719 flags 0
DRIVE OP-full column 6 12 -1 108 -1 204 -1
RAISED OP-full 10 0.980000 202 0.980000
PROBE OP-full bisect level 0.980000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.437689119433 buf 4b620c4b8aecdc4e3e4d4a2014e7695c6af396cd23f721bc10e4c1c1cb63dd47
FATES OP-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OP-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 || 2pi+3/10 up: H(5,0) +1, H(5,8) +1
RELEASE OP-full 8.434482 rung 2pi+3/10 pass up
DRIVE OP-full column 6 12 -1 108 -1 204 -1
RAISED OP-full 10 0.996000 202 0.996000
PROBE OP-full bisect level 0.996000 held call - agree - pass True other none stray none index 0 zero 1 E -983.674040854602 buf 3d167087fde5c7455f8c27aa0a8ebe49b4ed48141e97a6a28e124ce757959d09
FATES OP-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OP-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 || 2pi+13/10 up: H(6,0) +1, H(6,8) +1
RELEASE OP-full 7.930474 rung 2pi+13/10 pass up
DRIVE OP-full column 6 12 -1 108 -1 204 -1
RAISED OP-full 10 0.988000 202 0.988000
PROBE OP-full bisect level 0.988000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.371443199118 buf dbc9ffea8495e4737e005cff945d5f9227a27c2de9e53b5e8626f048d177deb6
FATES OP-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OP-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 || 2pi+10/10 up: H(5,0) +1, H(5,8) +1
RELEASE OP-full 9.292003 rung 2pi+10/10 pass up
DRIVE OP-full column 6 12 -1 108 -1 204 -1
RAISED OP-full 10 0.992000 202 0.992000
PROBE OP-full bisect level 0.992000 held call - agree - pass True other none stray none index 0 zero 1 E -983.707193788712 buf 76d044d2ee2bc120bb8b5ed03d23081466194c6815cf75f9c38fe5a539d212fc
FATES OP-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OP-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 || 2pi+13/10 up: H(6,0) +1, H(6,8) +1
RELEASE OP-full 7.906746 rung 2pi+13/10 pass up
DRIVE OP-full column 6 12 -1 108 -1 204 -1
RAISED OP-full 10 0.990000 202 0.990000
PROBE OP-full bisect level 0.990000 held call - agree - pass True other none stray none index 0 zero 1 E -983.723868650064 buf f95b7e8bbbf4d43f4b02f3b0b0b208a24331cfd61f163173fe4a0e8d9cb87100
FATES OP-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OP-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 || 2pi+13/10 up: H(6,0) +1, H(6,8) +1
RELEASE OP-full 7.893114 rung 2pi+13/10 pass up
DRIVE OP-full column 6 12 -1 108 -1 204 -1
RAISED OP-full 10 0.989000 202 0.989000
PROBE OP-full bisect level 0.989000 held call - agree - pass True other none stray none index 0 zero 1 E -983.732230853007 buf 512a960f204c994fd32f2c86515cbfb27a13dd7ba583b0d1a46c6378370d0848
FATES OP-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OP-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 || 2pi+14/10 up: H(6,0) +1, H(6,8) +1
RELEASE OP-full 8.323300 rung 2pi+14/10 pass up
DRIVE OP-full column 6 12 -1 108 -1 204 -1
RAISED OP-full 10 0.988500 202 0.988500
PROBE OP-full bisect level 0.988500 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.367338353893 buf e2ba145c20c8b00c74dda63978b5ab72a2805e4a313c789d39c04a2c63981734
FATES OP-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OP-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 || 2pi+11/10 up: H(5,0) +1, H(5,8) +1
RELEASE OP-full 9.396832 rung 2pi+11/10 pass up
DRIVE OP-full column 6 12 -1 108 -1 204 -1
RAISED OP-full 10 0.988750 202 0.988750
PROBE OP-full bisect level 0.988750 held call - agree - pass True other none stray none index 0 zero 1 E -983.734323992648 buf 57f0af136fbc828b46d6bab4580d7d13adfaf1d4ac2db0a0116e65ac395f18d2
FATES OP-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OP-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 || 2pi+14/10 up: H(6,0) +1, H(6,8) +1
RELEASE OP-full 8.325733 rung 2pi+14/10 pass up
DRIVE OP-full column 6 12 -1 108 -1 204 -1
RAISED OP-full 10 0.988625 202 0.988625
PROBE OP-full bisect level 0.988625 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.366312789919 buf c1f3d560779fb8182d6bd2babaa463ea26de0a0734a77739bfb08d1fd1f0b020
FATES OP-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OP-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 || 2pi+12/10 up: H(5,0) +1, H(5,8) +1
RELEASE OP-full 9.492399 rung 2pi+12/10 pass up
DRIVE OP-full column 6 12 -1 108 -1 204 -1
RAISED OP-full 10 0.988687 202 0.988687
PROBE OP-full bisect level 0.988687 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.365800104964 buf fa2f78217e4e1ac962c557f8be9a20f107be937988636265fc0c320d8ef06676
FATES OP-full (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OP-full 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,4) +1 || 2pi+12/10 up: H(5,0) +1, H(5,8) +1
RELEASE OP-full 9.493058 rung 2pi+12/10 pass up
BISECT OP-full LINE lo 0.988687 hi 0.988750 mid 0.988719 flags 0
DRIVE ORP-full row 0 2 +1 10 +1 18 +1
RAISED ORP-full 4 0.990000 12 0.990000
PROBE ORP-full bisect level 0.990000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.607097025181 buf d6083c1e97b0920bec1b2ec3a0b5de40da4f64e8150fdf64c172134cf6254e3f
FATES ORP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS ORP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 6.2: H(2,0) -1, H(6,0) -1 || none
RELEASE ORP-full 0.006921 rung 2pi pass 2pi
DRIVE ORP-full row 0 2 +1 10 +1 18 +1
RAISED ORP-full 4 0.998000 12 0.998000
PROBE ORP-full bisect level 0.998000 held call - agree - pass True other none stray none index 0 zero 1 E -983.657323872172 buf f3714e1a9a2f361e795b7af6ca02c8091f800e56be5eb71d7139bc29f11965b6
FATES ORP-full (2,0)=NOT ERASED WHOLE (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS ORP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 || 2pi+9/10 up: H(5,0) -1 | 2pi+12/10 up: H(1,0) -1
RELEASE ORP-full 3.858722 rung 2pi+9/10 pass up
DRIVE ORP-full row 0 2 +1 10 +1 18 +1
RAISED ORP-full 4 0.994000 12 0.994000
PROBE ORP-full bisect level 0.994000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.574511231146 buf 8dd2dec4a69849924c07dd7baa0a483f79b96f0e45b60372267411a5c19521f3
FATES ORP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS ORP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 || 2pi+3/10 up: H(2,0) -1, H(6,0) -1
RELEASE ORP-full 9.469449 rung 2pi+3/10 pass up
DRIVE ORP-full row 0 2 +1 10 +1 18 +1
RAISED ORP-full 4 0.996000 12 0.996000
PROBE ORP-full bisect level 0.996000 held call - agree - pass True other none stray none index 0 zero 1 E -987.012261114734 buf d81d1a26598cb1ebeea31c1d08ec2ebdd31b735d69610e75e3b346e90f54a630
FATES ORP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS ORP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 || 2pi+6/10 up: H(2,0) -1 | 2pi+12/10 up: H(5,0) -1
RELEASE ORP-full 5.192094 rung 2pi+6/10 pass up
DRIVE ORP-full row 0 2 +1 10 +1 18 +1
RAISED ORP-full 4 0.995000 12 0.995000
PROBE ORP-full bisect level 0.995000 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.566405635552 buf cb224c510ebb016249bce63f06c9503d3467bcb2767ddf8c1a2f84caff74b09c
FATES ORP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS ORP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 || 2pi+4/10 up: H(2,0) -1 | 2pi+11/10 up: H(6,0) -1
RELEASE ORP-full 5.143333 rung 2pi+11/10 pass up
DRIVE ORP-full row 0 2 +1 10 +1 18 +1
RAISED ORP-full 4 0.995500 12 0.995500
PROBE ORP-full bisect level 0.995500 held call - agree - pass True other none stray none index 0 zero 1 E -987.016352715152 buf 2659b7f659a39ccd3c51ea79c6eba70d154928841c2318d913aa7bf4c8091f04
FATES ORP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS ORP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 || 2pi+5/10 up: H(2,0) -1 | 2pi+12/10 up: H(5,0) -1
RELEASE ORP-full 5.117529 rung 2pi+5/10 pass up
DRIVE ORP-full row 0 2 +1 10 +1 18 +1
RAISED ORP-full 4 0.995250 12 0.995250
PROBE ORP-full bisect level 0.995250 held call - agree - pass True other none stray none index 0 zero 1 E -987.018400037741 buf d18a3596b7592afc83a4d19c306c17a970e5970ad9c5d1b92f7aee31919415dd
FATES ORP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS ORP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 || 2pi+4/10 up: H(2,0) -1 | 2pi+12/10 up: H(5,0) -1
RELEASE ORP-full 5.043739 rung 2pi+4/10 pass up
DRIVE ORP-full row 0 2 +1 10 +1 18 +1
RAISED ORP-full 4 0.995125 12 0.995125
PROBE ORP-full bisect level 0.995125 held call - agree - pass True other none stray none index 0 zero 1 E -987.019424079965 buf b34502661f71c6c81e489255c1332c5fcca0ddef723e81d1fac64c3284dff243
FATES ORP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS ORP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 || 2pi+4/10 up: H(2,0) -1 | 2pi+12/10 up: H(5,0) -1
RELEASE ORP-full 5.042390 rung 2pi+4/10 pass up
DRIVE ORP-full row 0 2 +1 10 +1 18 +1
RAISED ORP-full 4 0.995062 12 0.995062
PROBE ORP-full bisect level 0.995062 slipped call - agree - pass True other none stray none index 0 zero 1 E -990.565899575645 buf 7ba5ee423dd77b604bf6a935971f5895a822955c14fb0582b9616f5cb6389801
FATES ORP-full (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS ORP-full 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 || 2pi+4/10 up: H(2,0) -1 | 2pi+11/10 up: H(6,0) -1
RELEASE ORP-full 5.143787 rung 2pi+11/10 pass up
BISECT ORP-full LINE lo 0.995062 hi 0.995125 mid 0.995094 flags 0
DRIVE OC1 column 6 12 -1 108 -1 204 -1
RAISED OC1 10 0.986770
PROBE OC1 scored-low level 0.986770 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1007.711896771740 buf 73b2a1dae0562159d636b5eb84d00024816b6d7a6c171f0fe3f50d65551dfdcd
FATES OC1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+8/10 up: H(5,0) +1
RELEASE OC1 4.478718 rung 2pi+8/10 pass up
DRIVE OC1 column 6 12 -1 108 -1 204 -1
RAISED OC1 10 0.988770
PROBE OC1 scored-high level 0.988770 slipped call NOT ERASED agree no pass True other none stray none index 0 zero 1 E -1007.703675559454 buf e6731480f11a4da0378d10cdb641b1a8e00445d5370d0d3ee3d4d82d2fb89d5b
FATES OC1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+10/10 up: H(5,0) +1
RELEASE OC1 4.596570 rung 2pi+10/10 pass up
DRIVE OC1 column 6 12 -1 108 -1 204 -1
RAISED OC1 10 0.981770
PROBE OC1 bisect level 0.981770 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.732595960365 buf e30c1a7986b5e8249289498a62d6548b53760d7f779a9753a6db6409edce1fed
FATES OC1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+3/10 up: H(5,0) +1
RELEASE OC1 4.166453 rung 2pi+3/10 pass up
DRIVE OC1 column 6 12 -1 108 -1 204 -1
RAISED OC1 10 0.993770
PROBE OC1 bisect level 0.993770 held call - agree - pass True other none stray none index 0 zero 1 E -1004.204013618900 buf 37523c2bdc14886d516496abf4b07327b56e8480c471c9f4086e73a3f16ef538
FATES OC1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC1 3.971292 rung 2pi+14/10 pass up
DRIVE OC1 column 6 12 -1 108 -1 204 -1
RAISED OC1 10 0.987770
PROBE OC1 bisect level 0.987770 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.707782015021 buf b50cdffb06070053979bd6581dfbd1b31c9f02d921b0ed8af83bbfcb675d677d
FATES OC1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+9/10 up: H(5,0) +1
RELEASE OC1 4.538360 rung 2pi+9/10 pass up
DRIVE OC1 column 6 12 -1 108 -1 204 -1
RAISED OC1 10 0.990770
PROBE OC1 bisect level 0.990770 held call - agree - pass True other none stray none index 0 zero 1 E -1004.216465933887 buf dc2971f5e55874cf9bd8031b0325855bc4e413da4d839ffbf0a14c20a21b46ab
FATES OC1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC1 3.961954 rung 2pi+14/10 pass up
DRIVE OC1 column 6 12 -1 108 -1 204 -1
RAISED OC1 10 0.989270
PROBE OC1 bisect level 0.989270 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.701625436735 buf 2d04b2311d93be9bdb38c5c7aa097b181045a2b1d7f31d01692cf8af9f703839
FATES OC1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OC1 4.650315 rung 2pi+11/10 pass up
DRIVE OC1 column 6 12 -1 108 -1 204 -1
RAISED OC1 10 0.990020
PROBE OC1 bisect level 0.990020 held call - agree - pass True other none stray none index 0 zero 1 E -1004.219590578383 buf f72d89f6bd5476f4c6ad0bad4cf239e416a8342a55943f59b05fa1d47d52a713
FATES OC1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC1 3.959330 rung 2pi+14/10 pass up
DRIVE OC1 column 6 12 -1 108 -1 204 -1
RAISED OC1 10 0.989645
PROBE OC1 bisect level 0.989645 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.700089200588 buf eeb7f1fab332ae1d9639c828d957c645f903d2d211c60aa67747d2147e820819
FATES OC1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+12/10 up: H(5,0) +1
RELEASE OC1 4.701121 rung 2pi+12/10 pass up
DRIVE OC1 column 6 12 -1 108 -1 204 -1
RAISED OC1 10 0.989833
PROBE OC1 bisect level 0.989833 held call - agree - pass True other none stray none index 0 zero 1 E -1004.220372465236 buf 5b6ba23e9d972939b70164de7485f809ec1449ca5a2d06aa967240577130208c
FATES OC1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC1 3.958710 rung 2pi+14/10 pass up
DRIVE OC1 column 6 12 -1 108 -1 204 -1
RAISED OC1 10 0.989739
PROBE OC1 bisect level 0.989739 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.699705322966 buf 9609754c8b273214a563bbfb16a45ebb428fb5315660649119c3016ccad8f1cf
FATES OC1 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC1 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+12/10 up: H(5,0) +1
RELEASE OC1 4.701632 rung 2pi+12/10 pass up
BISECT OC1 LINE lo 0.989739 hi 0.989833 mid 0.989786 flags 0
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.985590
PROBE OC2 scored-low level 0.985590 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.420886866142 buf ef4ba536d849d59afa035397bea2d5e4e5c475611ca87e66fc8fcb0ada81bb95
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+8/10 up: H(5,0) +1
RELEASE OC2 4.417942 rung 2pi+8/10 pass up
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.987590
PROBE OC2 scored-high level 0.987590 slipped call NOT ERASED agree no pass True other none stray none index 0 zero 1 E -1000.412644580529 buf b4081ca8246ed216e8af9e9e4d5798d90c1ba40a96d50ea491a73f5b9db77308
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+10/10 up: H(5,0) +1
RELEASE OC2 4.536815 rung 2pi+10/10 pass up
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.980590
PROBE OC2 bisect level 0.980590 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.441639264788 buf d62ae5ceeb2f25e8fd676eca9e144715baa264c3ff9e8476571bfa8c88d21f40
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+4/10 up: H(5,0) +1
RELEASE OC2 4.164372 rung 2pi+4/10 pass up
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.992590
PROBE OC2 bisect level 0.992590 held call - agree - pass True other none stray none index 0 zero 1 E -996.861272024045 buf 68412b2608c2ef30c61ffda4ce3b0b3be18977e9f02c4fa45009b6d0db9fdd8d
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC2 3.867036 rung 2pi+14/10 pass up
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.986590
PROBE OC2 bisect level 0.986590 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.416761557834 buf 6a06d266e8192da89c1c4ad0fb92c9e89a4ef9883a263f1f9b725fb07806482e
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+9/10 up: H(5,0) +1
RELEASE OC2 4.477961 rung 2pi+9/10 pass up
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.989590
PROBE OC2 bisect level 0.989590 held call - agree - pass True other none stray none index 0 zero 1 E -996.873742182664 buf e36b34983a6c7ae1af77d7ce8f8811732d7815af460d760279afb745b43b46fe
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+15/10 up: H(6,0) +1
RELEASE OC2 4.079434 rung 2pi+15/10 pass up
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.988090
PROBE OC2 bisect level 0.988090 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.410589208099 buf 3f58542354c3b4b2f4401f69dbfeae5acd890fce162ecb25eddb48ec2a15f541
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+10/10 up: H(5,0) +1
RELEASE OC2 4.539386 rung 2pi+10/10 pass up
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.988840
PROBE OC2 bisect level 0.988840 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.407510035871 buf 5cf47e98869f0686bcd58457da5bb233b777d84865f9106301c21ef53581e3c8
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+12/10 up: H(5,0) +1
RELEASE OC2 4.645318 rung 2pi+12/10 pass up
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.989215
PROBE OC2 bisect level 0.989215 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.405972195770 buf a00db104847055cb7379f17a2fa3478aa10ebd9b491042ae16210c56b6f7d9e4
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(5,0) +1
RELEASE OC2 4.694712 rung 2pi+13/10 pass up
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.989402
PROBE OC2 bisect level 0.989402 held call - agree - pass True other none stray none index 0 zero 1 E -996.874524032290 buf c56175d2ac988b72ca9071e5cde5e3ab25d179acc354b14765a6818f244382aa
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+15/10 up: H(6,0) +1
RELEASE OC2 4.079155 rung 2pi+15/10 pass up
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.989309
PROBE OC2 bisect level 0.989309 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.405587917397 buf a7aa08f821b262e39e57ba734cfa5a30b1a6391fc2ad889c2e387977a0320d2d
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(5,0) +1
RELEASE OC2 4.695209 rung 2pi+13/10 pass up
BISECT OC2 LINE lo 0.989309 hi 0.989402 mid 0.989356 flags 0
DRIVE OC3 column 6 12 -1 108 -1 204 -1
RAISED OC3 10 0.989170
PROBE OC3 scored-low level 0.989170 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.703242596108 buf 7d0c48e9505e3735ae6cc794862febec55a90fdbee2f1cef63a508405eb3b83f
FATES OC3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 || 2pi+8/10 up: H(5,0) +1
RELEASE OC3 4.593217 rung 2pi+8/10 pass up
DRIVE OC3 column 6 12 -1 108 -1 204 -1
RAISED OC3 10 0.991170
PROBE OC3 scored-high level 0.991170 slipped call NOT ERASED agree no pass True other none stray none index 0 zero 1 E -1000.695063497048 buf 493d079751ad2f042e392887277383476fac1bdee264423c99f12d8ab5c05399
FATES OC3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OC3 4.761312 rung 2pi+11/10 pass up
DRIVE OC3 column 6 12 -1 108 -1 204 -1
RAISED OC3 10 0.984170
PROBE OC3 bisect level 0.984170 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.723835438421 buf 1ce556b4d8b6ae165b85b60be88c1655ec174a2fbebf6d114c05067ce4fbb615
FATES OC3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 || 2pi+3/10 up: H(5,0) +1
RELEASE OC3 4.280607 rung 2pi+3/10 pass up
DRIVE OC3 column 6 12 -1 108 -1 204 -1
RAISED OC3 10 0.996170
PROBE OC3 bisect level 0.996170 held call - agree - pass True other none stray none index 0 zero 1 E -997.142724567278 buf 46821491ab9ce377de38a43aa119a3e172e3f294216e2575869a5075fbc66462
FATES OC3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC3 4.023196 rung 2pi+14/10 pass up
DRIVE OC3 column 6 12 -1 108 -1 204 -1
RAISED OC3 10 0.990170
PROBE OC3 bisect level 0.990170 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.699148926136 buf 80b2211bdb0d77f5a1f58c41dcbcdf3f90c7428e57a46aa9fdb8575c129b3302
FATES OC3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 || 2pi+9/10 up: H(5,0) +1
RELEASE OC3 4.652718 rung 2pi+9/10 pass up
DRIVE OC3 column 6 12 -1 108 -1 204 -1
RAISED OC3 10 0.993170
PROBE OC3 bisect level 0.993170 held call - agree - pass True other none stray none index 0 zero 1 E -997.155137135221 buf 4b0e49f5b22ca993647396036e12195de345551cfdd97ff559be88f2f44b80df
FATES OC3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC3 4.016608 rung 2pi+14/10 pass up
DRIVE OC3 column 6 12 -1 108 -1 204 -1
RAISED OC3 10 0.991670
PROBE OC3 bisect level 0.991670 held call - agree - pass True other none stray none index 0 zero 1 E -997.161371006227 buf 42684653369f12cd5afc5a2e5b0b43efdeb0b883cc48c43feff9e12782bee622
FATES OC3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC3 4.012016 rung 2pi+14/10 pass up
DRIVE OC3 column 6 12 -1 108 -1 204 -1
RAISED OC3 10 0.990920
PROBE OC3 bisect level 0.990920 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.696084083100 buf cbba80a764fbcf0a9c683fde81211ada28dc2a91ce8641ba38a03fa16e0707da
FATES OC3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OC3 4.759873 rung 2pi+11/10 pass up
DRIVE OC3 column 6 12 -1 108 -1 204 -1
RAISED OC3 10 0.991295
PROBE OC3 bisect level 0.991295 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.694553396607 buf 3b68e3133f556335574a45db0746156db1a8ebb20f1592e735b60e9a710638f3
FATES OC3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 || 2pi+12/10 up: H(5,0) +1
RELEASE OC3 4.810064 rung 2pi+12/10 pass up
DRIVE OC3 column 6 12 -1 108 -1 204 -1
RAISED OC3 10 0.991483
PROBE OC3 bisect level 0.991483 held call - agree - pass True other none stray none index 0 zero 1 E -997.162151539344 buf 198363db0cb6a63038fc995aecb90a37716c94eedb24478b577c7f19a6d62e43
FATES OC3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC3 4.011423 rung 2pi+14/10 pass up
DRIVE OC3 column 6 12 -1 108 -1 204 -1
RAISED OC3 10 0.991389
PROBE OC3 bisect level 0.991389 held call - agree - pass True other none stray none index 0 zero 1 E -997.162541914368 buf fbfb3d758f98fa15f3531bf079a64f7a5680a35248e4017c391a0f36c4dc0e66
FATES OC3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.1: H(5,4) +1, H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC3 4.011139 rung 2pi+14/10 pass up
BISECT OC3 LINE lo 0.991295 hi 0.991389 mid 0.991342 flags 0
DRIVE OC4 column 6 12 -1 108 -1 204 -1
RAISED OC4 10 0.995110
PROBE OC4 scored-low level 0.995110 held call ERASED agree no pass True other none stray none index 0 zero 1 E -997.146501693991 buf cd22a6467417506692beebc9042369a8278575f10c47cdb8c2123d7b83bcacef
FATES OC4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC4 4.017398 rung 2pi+13/10 pass up
DRIVE OC4 column 6 12 -1 108 -1 204 -1
RAISED OC4 10 0.997110
PROBE OC4 scored-high level 0.997110 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -997.138216161580 buf 1ce3749c049943d7f76acdd71db13c22623f14c0ccf8ff6e80dfe5d7f877ab67
FATES OC4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC4 4.022426 rung 2pi+13/10 pass up
DRIVE OC4 column 6 12 -1 108 -1 204 -1
RAISED OC4 10 0.990110
PROBE OC4 bisect level 0.990110 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.699465579090 buf e7960d99dbdc907eac65bd1832829763da4d983641e7c8aa8164752721c5b0ea
FATES OC4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+4/10 up: H(5,0) +1
RELEASE OC4 4.602904 rung 2pi+4/10 pass up
DRIVE OC4 column 6 12 -1 108 -1 204 -1
RAISED OC4 10 0.998000
PROBE OC4 bisect level 0.998000 held call - agree - pass True other none stray none index 0 zero 1 E -997.134539524643 buf 41627ad6ddc85fa808db0bedd204578674a60f28c96c74a4faa55eeea0d51d94
FATES OC4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC4 4.022395 rung 2pi+13/10 pass up
DRIVE OC4 column 6 12 -1 108 -1 204 -1
RAISED OC4 10 0.994055
PROBE OC4 bisect level 0.994055 held call - agree - pass True other none stray none index 0 zero 1 E -997.150885427272 buf c551ac84957705ae702fd0f9464e99f13f2ee15b2f64f2aafb1d07201f50eaeb
FATES OC4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC4 4.013877 rung 2pi+13/10 pass up
DRIVE OC4 column 6 12 -1 108 -1 204 -1
RAISED OC4 10 0.992082
PROBE OC4 bisect level 0.992082 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.691418643850 buf fd658aac1620a22871b810fe80e5bb2cb7cb06529cf848b3586d65be9bad0e28
FATES OC4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+7/10 up: H(5,0) +1
RELEASE OC4 4.783755 rung 2pi+7/10 pass up
DRIVE OC4 column 6 12 -1 108 -1 204 -1
RAISED OC4 10 0.993069
PROBE OC4 bisect level 0.993069 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.687407142332 buf c3ba45e5a215d1439798d63a62a9b17684ee7f5351b639e88bc433fa10e862a3
FATES OC4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+9/10 up: H(5,0) +1
RELEASE OC4 4.895930 rung 2pi+9/10 pass up
DRIVE OC4 column 6 12 -1 108 -1 204 -1
RAISED OC4 10 0.993562
PROBE OC4 bisect level 0.993562 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.685404372705 buf 607fe53e7fb60774c46015a2a036409f1b92b9352596a65ceea80530bd9e3c3a
FATES OC4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+10/10 up: H(5,0) +1
RELEASE OC4 4.949358 rung 2pi+10/10 pass up
DRIVE OC4 column 6 12 -1 108 -1 204 -1
RAISED OC4 10 0.993808
PROBE OC4 bisect level 0.993808 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.684403731881 buf 14cb449fe7d289b15e7807ba65f2767d7e87799d86a12a744bcd2d4651434b49
FATES OC4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OC4 4.998628 rung 2pi+11/10 pass up
DRIVE OC4 column 6 12 -1 108 -1 204 -1
RAISED OC4 10 0.993932
PROBE OC4 bisect level 0.993932 held call - agree - pass True other none stray none index 0 zero 1 E -997.151398278172 buf 0d95d43c7527356c16622758d8a9c18a5949d007a51b31ad2c51216fb485274f
FATES OC4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC4 4.013455 rung 2pi+13/10 pass up
DRIVE OC4 column 6 12 -1 108 -1 204 -1
RAISED OC4 10 0.993870
PROBE OC4 bisect level 0.993870 held call - agree - pass True other none stray none index 0 zero 1 E -997.151654750211 buf fd8b1d55b47ece8b04e8bf86ff8b0e6d1ab68d1a86c73120217d719426301ff1
FATES OC4 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.7: H(5,4) +1, H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC4 4.013249 rung 2pi+13/10 pass up
BISECT OC4 LINE lo 0.993808 hi 0.993870 mid 0.993839 flags 0
DRIVE OC6 column 6 12 -1 108 -1 204 -1
RAISED OC6 10 0.995260
PROBE OC6 scored-low level 0.995260 held call ERASED agree no pass True other none stray none index 0 zero 1 E -1003.964168803644 buf ae600b3c9bb027107a09c675caa94a5d727f2c1712e54c3dc45c412564aaa9c1
FATES OC6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC6 4.079038 rung 2pi+14/10 pass up
DRIVE OC6 column 6 12 -1 108 -1 204 -1
RAISED OC6 10 0.997260
PROBE OC6 scored-high level 0.997260 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -1003.955887852892 buf a0927f0aea125e9373dcad41dba364913108ca19fc390d5d1b59fb849aff5442
FATES OC6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC6 3.868667 rung 2pi+13/10 pass up
DRIVE OC6 column 6 12 -1 108 -1 204 -1
RAISED OC6 10 0.990260
PROBE OC6 bisect level 0.990260 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.697680562439 buf e4acc4c0b3752a3a61b86df8dba73150fd805110d0707719800aa68441935dcd
FATES OC6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 || 2pi+4/10 up: H(5,0) +1
RELEASE OC6 4.611422 rung 2pi+4/10 pass up
DRIVE OC6 column 6 12 -1 108 -1 204 -1
RAISED OC6 10 0.998000
PROBE OC6 bisect level 0.998000 held call - agree - pass True other none stray none index 0 zero 1 E -1003.952832116609 buf 9eee092e3f178d494507751aabbba1dd7ca783f185775c735959a7b7f2c36f3e
FATES OC6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC6 3.871735 rung 2pi+13/10 pass up
DRIVE OC6 column 6 12 -1 108 -1 204 -1
RAISED OC6 10 0.994130
PROBE OC6 bisect level 0.994130 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.681927516817 buf e73ef4a12ea99c7fb67151f820d36940dc165b9fd321ef7da63a683e0eb3b007
FATES OC6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OC6 5.016541 rung 2pi+11/10 pass up
DRIVE OC6 column 6 12 -1 108 -1 204 -1
RAISED OC6 10 0.996065
PROBE OC6 bisect level 0.996065 held call - agree - pass True other none stray none index 0 zero 1 E -1003.960831815656 buf bed7a78f9e281000eccef8206aa63bad4eecd2a7a9ca8d42617c7b94b47de0e8
FATES OC6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC6 3.863376 rung 2pi+13/10 pass up
DRIVE OC6 column 6 12 -1 108 -1 204 -1
RAISED OC6 10 0.995097
PROBE OC6 bisect level 0.995097 held call - agree - pass True other none stray none index 0 zero 1 E -1003.964843058873 buf 86feb609d3438c537063474815bda52fb9d4d64a9beb1beb19911a759711ea10
FATES OC6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC6 4.079110 rung 2pi+14/10 pass up
DRIVE OC6 column 6 12 -1 108 -1 204 -1
RAISED OC6 10 0.994614
PROBE OC6 bisect level 0.994614 held call - agree - pass True other none stray none index 0 zero 1 E -1003.966851538573 buf e7ae3840ff34ba6ccfc87c5a5208f66da7835409f04943f5c475928ba681ae19
FATES OC6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC6 4.078659 rung 2pi+14/10 pass up
DRIVE OC6 column 6 12 -1 108 -1 204 -1
RAISED OC6 10 0.994372
PROBE OC6 bisect level 0.994372 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.680947015503 buf 353f868d8f7b8caac16b6b5cd486dfa125a5d6af89083500b91a42da57350322
FATES OC6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OC6 5.018335 rung 2pi+11/10 pass up
DRIVE OC6 column 6 12 -1 108 -1 204 -1
RAISED OC6 10 0.994493
PROBE OC6 bisect level 0.994493 held call - agree - pass True other none stray none index 0 zero 1 E -1003.967353956684 buf 69be73a0920c7a2fa1b6141da40a41ba1dfcff88ca05739463583670dc3a6b09
FATES OC6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC6 4.078484 rung 2pi+14/10 pass up
DRIVE OC6 column 6 12 -1 108 -1 204 -1
RAISED OC6 10 0.994432
PROBE OC6 bisect level 0.994432 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.680701964567 buf eadfd5c6a097f9841153652b23d81d8c84aa00847c1ef2a160a68886f37db9b9
FATES OC6 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC6 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 6.0: H(5,4) +1 || 2pi+12/10 up: H(5,0) +1
RELEASE OC6 5.065596 rung 2pi+12/10 pass up
BISECT OC6 LINE lo 0.994432 hi 0.994493 mid 0.994463 flags 0
DRIVE OC7 column 6 12 -1 108 -1 204 -1
RAISED OC7 10 0.990200
PROBE OC7 scored-low level 0.990200 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.634585179514 buf fe7a268cb03dc44b71bad9014be28a94beb52f86d5b5cae2889bcec375c4dd43
FATES OC7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1 || 2pi+9/10 up: H(5,0) +1
RELEASE OC7 4.694244 rung 2pi+9/10 pass up
DRIVE OC7 column 6 12 -1 108 -1 204 -1
RAISED OC7 10 0.992200
PROBE OC7 scored-high level 0.992200 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -997.327113117436 buf ccf5d5add8474904bd4b462417e6407b7b638fc9a5052ce7e97a0fe9a66c6e4c
FATES OC7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC7 4.045282 rung 2pi+13/10 pass up
REUSE OC7 level 0.990200
REUSE OC7 level 0.992200
DRIVE OC7 column 6 12 -1 108 -1 204 -1
RAISED OC7 10 0.991200
PROBE OC7 bisect level 0.991200 held call - agree - pass True other none stray none index 0 zero 1 E -997.331280035977 buf 43e2430961fb856b294df2fc7822d409fc826500196b697c48e3087aa1196572
FATES OC7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC7 4.043381 rung 2pi+13/10 pass up
DRIVE OC7 column 6 12 -1 108 -1 204 -1
RAISED OC7 10 0.990700
PROBE OC7 bisect level 0.990700 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.632541875830 buf d8ca997d2b2e4c93456a3a37dedfca303642dfa4780820743a83b22c15cd338f
FATES OC7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1 || 2pi+10/10 up: H(5,0) +1
RELEASE OC7 4.747066 rung 2pi+10/10 pass up
DRIVE OC7 column 6 12 -1 108 -1 204 -1
RAISED OC7 10 0.990950
PROBE OC7 bisect level 0.990950 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.631520995524 buf aeb266b488ace9d1f87542e02fb51b77fd3c352fb8d45650bd0d79d3c4421838
FATES OC7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OC7 4.795876 rung 2pi+11/10 pass up
DRIVE OC7 column 6 12 -1 108 -1 204 -1
RAISED OC7 10 0.991075
PROBE OC7 bisect level 0.991075 held call - agree - pass True other none stray none index 0 zero 1 E -997.331801479429 buf da17f2385a197c590ef596328f60e220d19337a8bd1464fd2b58bf5b4e39fa4c
FATES OC7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC7 4.043118 rung 2pi+13/10 pass up
DRIVE OC7 column 6 12 -1 108 -1 204 -1
RAISED OC7 10 0.991012
PROBE OC7 bisect level 0.991012 held call - agree - pass True other none stray none index 0 zero 1 E -997.332062249432 buf 78a5a263bea83a023ff4e9d79001243460f22c2308a4734f8ebbf81c05d8727a
FATES OC7 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC7 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,8) +1 | 5.9: H(5,4) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC7 4.042990 rung 2pi+13/10 pass up
BISECT OC7 LINE lo 0.990950 hi 0.991012 mid 0.990981 flags 0
DRIVE OC8 column 6 12 -1 108 -1 204 -1
RAISED OC8 10 0.986770
PROBE OC8 scored-low level 0.986770 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1007.711896771740 buf 4c7fe9f50552700270f1c475c528e0494d613a9ec29f604a89595636deebf8ca
FATES OC8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 || 2pi+8/10 up: H(5,0) +1
RELEASE OC8 4.478718 rung 2pi+8/10 pass up
DRIVE OC8 column 6 12 -1 108 -1 204 -1
RAISED OC8 10 0.988770
PROBE OC8 scored-high level 0.988770 slipped call NOT ERASED agree no pass True other none stray none index 0 zero 1 E -1007.703675559453 buf 41604ac1d84be705119835ca5dc0317fe3d0ed334ac0238319ad30914c3b3cf6
FATES OC8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 || 2pi+10/10 up: H(5,0) +1
RELEASE OC8 4.596570 rung 2pi+10/10 pass up
DRIVE OC8 column 6 12 -1 108 -1 204 -1
RAISED OC8 10 0.981770
PROBE OC8 bisect level 0.981770 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.732595960365 buf f59c1e99f5ed9f445e80346d69b5093412775f9284ec88784eb9660e9062ce9b
FATES OC8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 || 2pi+3/10 up: H(5,0) +1
RELEASE OC8 4.166453 rung 2pi+3/10 pass up
DRIVE OC8 column 6 12 -1 108 -1 204 -1
RAISED OC8 10 0.993770
PROBE OC8 bisect level 0.993770 held call - agree - pass True other none stray none index 0 zero 1 E -1004.204013618901 buf 25b7dccfe6dbd6703acbc8852e590ed26e90040f9c9fc405ac18343979dcf2e9
FATES OC8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC8 3.971292 rung 2pi+14/10 pass up
DRIVE OC8 column 6 12 -1 108 -1 204 -1
RAISED OC8 10 0.987770
PROBE OC8 bisect level 0.987770 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.707782015021 buf aea28253c699d572cbae0e02e231722cb1ef7c251c217786d83965dc470c4389
FATES OC8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 || 2pi+9/10 up: H(5,0) +1
RELEASE OC8 4.538360 rung 2pi+9/10 pass up
DRIVE OC8 column 6 12 -1 108 -1 204 -1
RAISED OC8 10 0.990770
PROBE OC8 bisect level 0.990770 held call - agree - pass True other none stray none index 0 zero 1 E -1004.216465933888 buf 6e02a4860f104f34805236f25b209d7c67c5908c2aeafbbc8eaf898ca42ff302
FATES OC8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC8 3.961954 rung 2pi+14/10 pass up
DRIVE OC8 column 6 12 -1 108 -1 204 -1
RAISED OC8 10 0.989270
PROBE OC8 bisect level 0.989270 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.701625436734 buf 439c456d326f9ad5d24bace0f5d6b918b18b4b5b46e866ed5b5069e3c41da2f6
FATES OC8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OC8 4.650315 rung 2pi+11/10 pass up
DRIVE OC8 column 6 12 -1 108 -1 204 -1
RAISED OC8 10 0.990020
PROBE OC8 bisect level 0.990020 held call - agree - pass True other none stray none index 0 zero 1 E -1004.219590578384 buf f9d1bac01d55bd8a8fb7890eeaafe14120be3e335e9346b0b56cd6ed12988c94
FATES OC8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC8 3.959330 rung 2pi+14/10 pass up
DRIVE OC8 column 6 12 -1 108 -1 204 -1
RAISED OC8 10 0.989645
PROBE OC8 bisect level 0.989645 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.700089200587 buf aca3a29da098d541c83bc44a69ad47546013e484e254c59d5d2a4aa20a7fb52e
FATES OC8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 || 2pi+12/10 up: H(5,0) +1
RELEASE OC8 4.701121 rung 2pi+12/10 pass up
DRIVE OC8 column 6 12 -1 108 -1 204 -1
RAISED OC8 10 0.989833
PROBE OC8 bisect level 0.989833 held call - agree - pass True other none stray none index 0 zero 1 E -1004.220372465236 buf 589ab29db6bf29848e82f809551a276f79f035ce09fb04f383f1d2fc2296081e
FATES OC8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC8 3.958710 rung 2pi+14/10 pass up
DRIVE OC8 column 6 12 -1 108 -1 204 -1
RAISED OC8 10 0.989739
PROBE OC8 bisect level 0.989739 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.699705322966 buf 5d4d41eba459d503db87068099dcdf1abbbdf47294f2da53094da7e8f9491488
FATES OC8 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=EMPTY (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC8 3.4: H(6,0) -1, H(6,8) -1 | 5.4: H(5,8) +1 || 2pi+12/10 up: H(5,0) +1
RELEASE OC8 4.701632 rung 2pi+12/10 pass up
BISECT OC8 LINE lo 0.989739 hi 0.989833 mid 0.989786 flags 0
DRIVE OC11 column 6 12 -1 108 -1 204 -1
RAISED OC11 10 0.995260
PROBE OC11 scored-low level 0.995260 held call ERASED agree no pass True other none stray none index 0 zero 1 E -1003.964168803644 buf 64430934510624e34cac0bad015fde10361daffeea6c4026a7f5c4153b69a0cf
FATES OC11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC11 4.079038 rung 2pi+14/10 pass up
DRIVE OC11 column 6 12 -1 108 -1 204 -1
RAISED OC11 10 0.997260
PROBE OC11 scored-high level 0.997260 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -1003.955887852892 buf 5d8f85083dd1fed54977fa508b714142f108d5a717cef80b5d93c913f6074c46
FATES OC11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC11 3.868667 rung 2pi+13/10 pass up
DRIVE OC11 column 6 12 -1 108 -1 204 -1
RAISED OC11 10 0.990260
PROBE OC11 bisect level 0.990260 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.697680562439 buf bba0a16bd04a1393771a7d608da9c2862154746e8b5288c469af12cc37d0f190
FATES OC11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 || 2pi+4/10 up: H(5,0) +1
RELEASE OC11 4.611422 rung 2pi+4/10 pass up
DRIVE OC11 column 6 12 -1 108 -1 204 -1
RAISED OC11 10 0.998000
PROBE OC11 bisect level 0.998000 held call - agree - pass True other none stray none index 0 zero 1 E -1003.952832116609 buf 7cad473bddce3d97d07517c35550b5a984523016b4b6931a3f155f4811613810
FATES OC11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC11 3.871735 rung 2pi+13/10 pass up
DRIVE OC11 column 6 12 -1 108 -1 204 -1
RAISED OC11 10 0.994130
PROBE OC11 bisect level 0.994130 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.681927516817 buf f275bbacd63c40b51db2d3683ad40aa5fbca29d5186c6731a5735429d6213593
FATES OC11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OC11 5.016541 rung 2pi+11/10 pass up
DRIVE OC11 column 6 12 -1 108 -1 204 -1
RAISED OC11 10 0.996065
PROBE OC11 bisect level 0.996065 held call - agree - pass True other none stray none index 0 zero 1 E -1003.960831815656 buf bc8502ea32fef2cd800b77b2b953f27dda25fa7aa292c17ac48a791705d9e654
FATES OC11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 || 2pi+13/10 up: H(6,0) +1
RELEASE OC11 3.863376 rung 2pi+13/10 pass up
DRIVE OC11 column 6 12 -1 108 -1 204 -1
RAISED OC11 10 0.995097
PROBE OC11 bisect level 0.995097 held call - agree - pass True other none stray none index 0 zero 1 E -1003.964843058873 buf be94438acc5d6bea7ef0aae9bcd43a55ef2b8f2afc036f5d66e456a9db3b9a71
FATES OC11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC11 4.079110 rung 2pi+14/10 pass up
DRIVE OC11 column 6 12 -1 108 -1 204 -1
RAISED OC11 10 0.994614
PROBE OC11 bisect level 0.994614 held call - agree - pass True other none stray none index 0 zero 1 E -1003.966851538573 buf f0a83a46ee87c9704e3b5eb8e0afa9221441f9ee5d222b4fbbc31a9923bfbea5
FATES OC11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC11 4.078659 rung 2pi+14/10 pass up
DRIVE OC11 column 6 12 -1 108 -1 204 -1
RAISED OC11 10 0.994372
PROBE OC11 bisect level 0.994372 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.680947015503 buf 48860c6a80b5b9ceb06d26fab5f8fd0d4f90771a58f31073a27060855b5b4294
FATES OC11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 || 2pi+11/10 up: H(5,0) +1
RELEASE OC11 5.018335 rung 2pi+11/10 pass up
DRIVE OC11 column 6 12 -1 108 -1 204 -1
RAISED OC11 10 0.994493
PROBE OC11 bisect level 0.994493 held call - agree - pass True other none stray none index 0 zero 1 E -1003.967353956684 buf 8ed2df258c046b629eea3eb42999bed5ab6177a81994fb53f01d0e01a925f823
FATES OC11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 || 2pi+14/10 up: H(6,0) +1
RELEASE OC11 4.078484 rung 2pi+14/10 pass up
DRIVE OC11 column 6 12 -1 108 -1 204 -1
RAISED OC11 10 0.994432
PROBE OC11 bisect level 0.994432 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.680701964567 buf 3557ce9427bfef6183b717697c9b951f255efd5077be8416cb32adc7089c3ee1
FATES OC11 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC11 3.3: H(6,4) -1, H(6,8) -1 | 3.4: H(6,0) -1 | 5.7: H(5,4) +1 | 6.0: H(5,8) +1 || 2pi+12/10 up: H(5,0) +1
RELEASE OC11 5.065596 rung 2pi+12/10 pass up
BISECT OC11 LINE lo 0.994432 hi 0.994493 mid 0.994463 flags 0
DRIVE OR1 row 0 2 +1 10 +1 18 +1
RAISED OR1 12 0.994350
PROBE OR1 scored-low level 0.994350 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1007.681001467723 buf 5af11c656f35134d8649795520cf2b613bc814b0246f5bfe8b97e21377d7e86b
FATES OR1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+9/10 up: H(6,0) -1
RELEASE OR1 5.013321 rung 2pi+9/10 pass up
DRIVE OR1 row 0 2 +1 10 +1 18 +1
RAISED OR1 12 0.996350
PROBE OR1 scored-high level 0.996350 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -1004.109037756892 buf c88cc297fd3ed78cbf34531a706150dcc224efc0346eb59a42c6b374a09c6b5c
FATES OR1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR1 3.923438 rung 2pi+12/10 pass up
REUSE OR1 level 0.994350
REUSE OR1 level 0.996350
DRIVE OR1 row 0 2 +1 10 +1 18 +1
RAISED OR1 12 0.995350
PROBE OR1 bisect level 0.995350 held call - agree - pass True other none stray none index 0 zero 1 E -1004.113174699498 buf 861baa5184ce8d5b079a75fc6ac0a2245d5e1e2515e461c6089bb4b53d2bd34b
FATES OR1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR1 3.918107 rung 2pi+12/10 pass up
DRIVE OR1 row 0 2 +1 10 +1 18 +1
RAISED OR1 12 0.994850
PROBE OR1 bisect level 0.994850 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.678975513849 buf c566f4d5dcc156453c82d5a4ba558facb8e21633af088859577be0bd2734c90d
FATES OR1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+10/10 up: H(6,0) -1
RELEASE OR1 5.087677 rung 2pi+10/10 pass up
DRIVE OR1 row 0 2 +1 10 +1 18 +1
RAISED OR1 12 0.995100
PROBE OR1 bisect level 0.995100 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.677963298829 buf 026434e9cd36c84d3dcf66f5832bc52810010939696dad9e0b2c3d49b34ae767
FATES OR1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR1 5.156523 rung 2pi+11/10 pass up
DRIVE OR1 row 0 2 +1 10 +1 18 +1
RAISED OR1 12 0.995225
PROBE OR1 bisect level 0.995225 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.677457381630 buf eb539cf9598f35705307478cf2a5aa37b4c77ebdc3d5c3f340183afc0242982b
FATES OR1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR1 5.157477 rung 2pi+11/10 pass up
DRIVE OR1 row 0 2 +1 10 +1 18 +1
RAISED OR1 12 0.995287
PROBE OR1 bisect level 0.995287 held call - agree - pass True other none stray none index 0 zero 1 E -1004.113433528316 buf 4ff59c895805e4ee0113f671a6fd2511d2bf4e5a65737d90aa70ff25102f06a9
FATES OR1 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR1 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR1 3.917750 rung 2pi+12/10 pass up
BISECT OR1 LINE lo 0.995225 hi 0.995287 mid 0.995256 flags 0
DRIVE OR3 row 0 2 +1 10 +1 18 +1
RAISED OR3 12 0.995050
PROBE OR3 scored-low level 0.995050 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1007.678174112061 buf 8904b0e03861af2c3e4c99b3902a4d862fd4b560bf3cdff2876cf18a42822882
FATES OR3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+9/10 up: H(6,0) -1
RELEASE OR3 5.049788 rung 2pi+9/10 pass up
DRIVE OR3 row 0 2 +1 10 +1 18 +1
RAISED OR3 12 0.997050
PROBE OR3 scored-high level 0.997050 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -1003.956977493260 buf cfcbe4fd50292b50d2fbcb78225ed9c5dc93aece59fb2e2b2449320909474dfe
FATES OR3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+13/10 up: H(5,0) -1
RELEASE OR3 4.056101 rung 2pi+13/10 pass up
REUSE OR3 level 0.995050
REUSE OR3 level 0.997050
DRIVE OR3 row 0 2 +1 10 +1 18 +1
RAISED OR3 12 0.996050
PROBE OR3 bisect level 0.996050 held call - agree - pass True other none stray none index 0 zero 1 E -1003.961109679452 buf 26c6f522ff1817e173552812257715d1d3c81e038f86c4d30cf96e296c2fdb76
FATES OR3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+13/10 up: H(5,0) -1
RELEASE OR3 4.052509 rung 2pi+13/10 pass up
DRIVE OR3 row 0 2 +1 10 +1 18 +1
RAISED OR3 12 0.995550
PROBE OR3 bisect level 0.995550 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.676151121005 buf 6c107e4fa2d2b330bb3f664929627608c40a7136600f1a1c625f66990e86fdb6
FATES OR3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+10/10 up: H(6,0) -1
RELEASE OR3 5.125475 rung 2pi+10/10 pass up
DRIVE OR3 row 0 2 +1 10 +1 18 +1
RAISED OR3 12 0.995800
PROBE OR3 bisect level 0.995800 slipped call - agree - pass True other none stray none index 0 zero 1 E -1007.675140385787 buf 6d308b0a9ad8ee0d89f0fdd5d0937dfafe44d6a3e9b35695075fc948f5ff31ea
FATES OR3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR3 5.196057 rung 2pi+11/10 pass up
DRIVE OR3 row 0 2 +1 10 +1 18 +1
RAISED OR3 12 0.995925
PROBE OR3 bisect level 0.995925 held call - agree - pass True other none stray none index 0 zero 1 E -1003.961626773173 buf a8df8990b63631ff8a62fe84f347159af47546221cb51025bd2c040b6dabcec0
FATES OR3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+13/10 up: H(5,0) -1
RELEASE OR3 4.052065 rung 2pi+13/10 pass up
DRIVE OR3 row 0 2 +1 10 +1 18 +1
RAISED OR3 12 0.995862
PROBE OR3 bisect level 0.995862 held call - agree - pass True other none stray none index 0 zero 1 E -1003.961885367628 buf fd3200ce603b1e3db645b8a2c57cae8f4cdbd06c85b0881d9daaf9af004425a3
FATES OR3 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR3 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+13/10 up: H(5,0) -1
RELEASE OR3 4.051896 rung 2pi+13/10 pass up
BISECT OR3 LINE lo 0.995800 hi 0.995862 mid 0.995831 flags 0
DRIVE OR4 row 0 2 +1 10 +1 18 +1
RAISED OR4 12 0.995000
PROBE OR4 scored-low level 0.995000 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.466163056545 buf 33a946cc24e6656bb7d6fa05684aae5da2e5cdc2c7e49177c8e5529ba3448450
FATES OR4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+10/10 up: H(6,0) -1
RELEASE OR4 5.112359 rung 2pi+10/10 pass up
DRIVE OR4 row 0 2 +1 10 +1 18 +1
RAISED OR4 12 0.997000
PROBE OR4 scored-high level 0.997000 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.842316271817 buf f50f2a54a9350c51b66acc485eefd959838cd88a75f8bd3e1a664607447780d0
FATES OR4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR4 3.899659 rung 2pi+12/10 pass up
REUSE OR4 level 0.995000
REUSE OR4 level 0.997000
DRIVE OR4 row 0 2 +1 10 +1 18 +1
RAISED OR4 12 0.996000
PROBE OR4 bisect level 0.996000 held call - agree - pass True other none stray none index 0 zero 1 E -996.846449143603 buf eb8ee9880a848fc0dfd89b5a1235b33807fc89ac9efda7635d672e9231cb523c
FATES OR4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR4 3.894291 rung 2pi+12/10 pass up
DRIVE OR4 row 0 2 +1 10 +1 18 +1
RAISED OR4 12 0.995500
PROBE OR4 bisect level 0.995500 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.464139858672 buf a5d3b3095878712280496a238f00ac04bebc5015029bf282b8a31f96596d684f
FATES OR4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR4 5.183557 rung 2pi+11/10 pass up
DRIVE OR4 row 0 2 +1 10 +1 18 +1
RAISED OR4 12 0.995750
PROBE OR4 bisect level 0.995750 held call - agree - pass True other none stray none index 0 zero 1 E -996.847483629555 buf 64b54799fc85140cc1bc5c256bf5065979a2ba68de70cfec936d0b625690353c
FATES OR4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR4 3.892808 rung 2pi+12/10 pass up
DRIVE OR4 row 0 2 +1 10 +1 18 +1
RAISED OR4 12 0.995625
PROBE OR4 bisect level 0.995625 held call - agree - pass True other none stray none index 0 zero 1 E -996.848001062993 buf 2698c2a2e399ba8b4fae18c61afb0c55834ad295afbb0107966865b6183af44e
FATES OR4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR4 3.892034 rung 2pi+12/10 pass up
DRIVE OR4 row 0 2 +1 10 +1 18 +1
RAISED OR4 12 0.995563
PROBE OR4 bisect level 0.995563 held call - agree - pass True other none stray none index 0 zero 1 E -996.848259827349 buf a1774b40b69df685453703b16a6f13331fe075f3b315a6896c29489d0823438f
FATES OR4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR4 3.891645 rung 2pi+12/10 pass up
BISECT OR4 LINE lo 0.995500 hi 0.995563 mid 0.995531 flags 0
DRIVE OR5 row 0 2 +1 10 +1 18 +1
RAISED OR5 12 0.994960
PROBE OR5 scored-low level 0.994960 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.466325000046 buf eb7ff70b8643f2f16856bb700d344dad27da00954ed141f061044be0f6bf42ea
FATES OR5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+10/10 up: H(6,0) -1
RELEASE OR5 5.112009 rung 2pi+10/10 pass up
DRIVE OR5 row 0 2 +1 10 +1 18 +1
RAISED OR5 12 0.996960
PROBE OR5 scored-high level 0.996960 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.842481431065 buf 707ae046c2e609e17e0085198352da198f80bc0ec5f0b3784ee66b397584f3ae
FATES OR5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR5 3.899457 rung 2pi+12/10 pass up
REUSE OR5 level 0.994960
REUSE OR5 level 0.996960
DRIVE OR5 row 0 2 +1 10 +1 18 +1
RAISED OR5 12 0.995960
PROBE OR5 bisect level 0.995960 held call - agree - pass True other none stray none index 0 zero 1 E -996.846614627236 buf 630cf6b2894c69bb920e0b471af97e1eb391a7edb1fc1d8d56d14274104a4073
FATES OR5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR5 3.894059 rung 2pi+12/10 pass up
DRIVE OR5 row 0 2 +1 10 +1 18 +1
RAISED OR5 12 0.995460
PROBE OR5 bisect level 0.995460 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.464301639857 buf 32f1928bd0b7e36ab318a643290c6a8d65fe92e5a24c1464aa4abf880bea3f6f
FATES OR5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR5 5.183250 rung 2pi+11/10 pass up
DRIVE OR5 row 0 2 +1 10 +1 18 +1
RAISED OR5 12 0.995710
PROBE OR5 bisect level 0.995710 held call - agree - pass True other none stray none index 0 zero 1 E -996.847649194436 buf 59c0cb83c03a3161ee55fef350d29f554d6288421dd61b4dc49336cf661cfa6a
FATES OR5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR5 3.892563 rung 2pi+12/10 pass up
DRIVE OR5 row 0 2 +1 10 +1 18 +1
RAISED OR5 12 0.995585
PROBE OR5 bisect level 0.995585 held call - agree - pass True other none stray none index 0 zero 1 E -996.848166668522 buf 5a313a042995401cd4bccc22636dbbd960ef9e0b8c3868248abf624f19243bf4
FATES OR5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR5 3.891784 rung 2pi+12/10 pass up
DRIVE OR5 row 0 2 +1 10 +1 18 +1
RAISED OR5 12 0.995522
PROBE OR5 bisect level 0.995522 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.464048862458 buf 38c8bd87f0d833ff35592f7a4cb9acbb7fb49621bdd39a1e51ed21750768e522
FATES OR5 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR5 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR5 5.183727 rung 2pi+11/10 pass up
BISECT OR5 LINE lo 0.995522 hi 0.995585 mid 0.995554 flags 0
DRIVE OR7 row 0 2 +1 10 +1 18 +1
RAISED OR7 12 0.995430
PROBE OR7 scored-low level 0.995430 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -993.911018632483 buf c113200913ebe944d243c6ab0b6895803f1fab04b644901e87c69314e544b53b
FATES OR7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1 || 2pi+10/10 up: H(6,0) -1
RELEASE OR7 5.138637 rung 2pi+10/10 pass up
DRIVE OR7 row 0 2 +1 10 +1 18 +1
RAISED OR7 12 0.997430
PROBE OR7 scored-high level 0.997430 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -990.234675553764 buf 2c787eaa5ef36c67c3f06abb3457d645f22fa4bcbc4b6db0384b89689e08ca55
FATES OR7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR7 3.874038 rung 2pi+12/10 pass up
REUSE OR7 level 0.995430
REUSE OR7 level 0.997430
DRIVE OR7 row 0 2 +1 10 +1 18 +1
RAISED OR7 12 0.996430
PROBE OR7 bisect level 0.996430 held call - agree - pass True other none stray none index 0 zero 1 E -990.238806351728 buf bab9482a343bd909a1f972f8381b48c6bb97fd34acf91a4c5e14f45cb3036c78
FATES OR7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR7 3.868517 rung 2pi+12/10 pass up
DRIVE OR7 row 0 2 +1 10 +1 18 +1
RAISED OR7 12 0.995930
PROBE OR7 bisect level 0.995930 held call - agree - pass True other none stray none index 0 zero 1 E -990.240874791035 buf a663a2009cc11d099a056ffc6b29f900200d5cc71b84d3a84c571213da854024
FATES OR7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1 || 2pi+13/10 up: H(5,0) -1
RELEASE OR7 4.105485 rung 2pi+13/10 pass up
DRIVE OR7 row 0 2 +1 10 +1 18 +1
RAISED OR7 12 0.995680
PROBE OR7 bisect level 0.995680 slipped call - agree - pass True other none stray none index 0 zero 1 E -993.910007706318 buf 0f71f722bc47455273a9df18ff6bb33a8a3c87eeaad3281c291996a24eb91d4d
FATES OR7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR7 5.208177 rung 2pi+11/10 pass up
DRIVE OR7 row 0 2 +1 10 +1 18 +1
RAISED OR7 12 0.995805
PROBE OR7 bisect level 0.995805 slipped call - agree - pass True other none stray none index 0 zero 1 E -993.909502433214 buf cf9c72f02e3b507e8f7180f2f98e19dff9f83253e2e726aa07d2b4f41de2ced4
FATES OR7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR7 5.209175 rung 2pi+11/10 pass up
DRIVE OR7 row 0 2 +1 10 +1 18 +1
RAISED OR7 12 0.995868
PROBE OR7 bisect level 0.995868 held call - agree - pass True other none stray none index 0 zero 1 E -990.241133488687 buf 3452c56eb5e6723ab4fedade7b60607c36f8cccfb9ccee597f7a91bf026dd3ea
FATES OR7 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR7 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(10,0) -1 | 5.1: H(2,0) -1 || 2pi+13/10 up: H(5,0) -1
RELEASE OR7 4.105509 rung 2pi+13/10 pass up
BISECT OR7 LINE lo 0.995805 hi 0.995868 mid 0.995836 flags 0
DRIVE OR8 row 0 2 +1 10 +1 18 +1
RAISED OR8 12 0.992190
PROBE OR8 scored-low level 0.992190 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.626461750465 buf 97efe8a16f6148f9cee2a7719ce7f203a79584fe192d1db4fbe0c7202206616d
FATES OR8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+8/10 up: H(6,0) -1
RELEASE OR8 4.840616 rung 2pi+8/10 pass up
DRIVE OR8 row 0 2 +1 10 +1 18 +1
RAISED OR8 12 0.994190
PROBE OR8 scored-high level 0.994190 slipped call NOT ERASED agree no pass True other none stray none index 0 zero 1 E -1000.618333260235 buf c4b867ecd904ed9ef3afa7d65d3351aa9865eeb5f5f215fb679ec2ec85ce1ce5
FATES OR8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR8 5.065515 rung 2pi+11/10 pass up
DRIVE OR8 row 0 2 +1 10 +1 18 +1
RAISED OR8 12 0.987190
PROBE OR8 bisect level 0.987190 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.646926748149 buf f63af132f565b80740c4bfb3312f27a05b99e3a3a7275ba090c5243181bae221
FATES OR8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+4/10 up: H(6,0) -1
RELEASE OR8 4.497083 rung 2pi+4/10 pass up
DRIVE OR8 row 0 2 +1 10 +1 18 +1
RAISED OR8 12 0.998000
PROBE OR8 bisect level 0.998000 held call - agree - pass True other none stray none index 0 zero 1 E -997.135040785799 buf f0058cca4ecbac5411ffcbc0126cf36488c35c112a94db88b9a8d298aa6151ba
FATES OR8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR8 3.939053 rung 2pi+12/10 pass up
DRIVE OR8 row 0 2 +1 10 +1 18 +1
RAISED OR8 12 0.992595
PROBE OR8 bisect level 0.992595 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.624813092123 buf 220a50478294879d511ffbc5e4a4f005ccce0f4bf795115be6b83959dc3e10e7
FATES OR8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+8/10 up: H(6,0) -1
RELEASE OR8 4.843358 rung 2pi+8/10 pass up
DRIVE OR8 row 0 2 +1 10 +1 18 +1
RAISED OR8 12 0.995297
PROBE OR8 bisect level 0.995297 held call - agree - pass True other none stray none index 0 zero 1 E -997.146189442171 buf c46050b9563e71dbd118875b495abe66828be389f6509e484d758e0d69fb1dcc
FATES OR8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR8 3.927894 rung 2pi+12/10 pass up
DRIVE OR8 row 0 2 +1 10 +1 18 +1
RAISED OR8 12 0.993946
PROBE OR8 bisect level 0.993946 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.619322173454 buf 758196611c663b156101918b48109adbee023371645513fb5640bc35dff14b8f
FATES OR8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+10/10 up: H(6,0) -1
RELEASE OR8 4.996765 rung 2pi+10/10 pass up
DRIVE OR8 row 0 2 +1 10 +1 18 +1
RAISED OR8 12 0.994622
PROBE OR8 bisect level 0.994622 held call - agree - pass True other none stray none index 0 zero 1 E -997.148985871381 buf b381419369b17462a3e31ccc893f2102c56922ada9cd8611898093e061529942
FATES OR8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR8 3.924613 rung 2pi+12/10 pass up
DRIVE OR8 row 0 2 +1 10 +1 18 +1
RAISED OR8 12 0.994284
PROBE OR8 bisect level 0.994284 held call - agree - pass True other none stray none index 0 zero 1 E -997.150385480936 buf 830f550932d64fc627ae78e324810ed376667999762250d1231f8227eb58464e
FATES OR8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR8 3.922867 rung 2pi+12/10 pass up
DRIVE OR8 row 0 2 +1 10 +1 18 +1
RAISED OR8 12 0.994115
PROBE OR8 bisect level 0.994115 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.618636855831 buf dbb385af1dd9d58f5ba8aa7d0a82a4b3a95122ab9d6dba3a70ac86a0ab89c387
FATES OR8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR8 5.064986 rung 2pi+11/10 pass up
DRIVE OR8 row 0 2 +1 10 +1 18 +1
RAISED OR8 12 0.994200
PROBE OR8 bisect level 0.994200 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.618294284145 buf 812c2ca69bbc89d2502d3ff3a4df887cea9a95344e9167e4302086dfaa9f79e1
FATES OR8 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR8 3.5: H(9,0) +1 | 3.6: H(1,0) +1, H(5,0) +1 | 4.4: H(2,0) -1 | 5.0: H(10,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR8 5.065581 rung 2pi+11/10 pass up
BISECT OR8 LINE lo 0.994200 hi 0.994284 mid 0.994242 flags 0
DRIVE OR-low row 0 2 +1 10 +1 18 +1
RAISED OR-low 12 0.991600
PROBE OR-low scored-low level 0.991600 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -997.248939396597 buf b85f64979d53aa41a672e57e878614281d96ec962969a1291cf77162f1175f07
FATES OR-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+7/10 up: H(6,0) -1
RELEASE OR-low 4.733907 rung 2pi+7/10 pass up
DRIVE OR-low row 0 2 +1 10 +1 18 +1
RAISED OR-low 12 0.993600
PROBE OR-low scored-high level 0.993600 slipped call NOT ERASED agree no pass True other none stray none index 0 zero 1 E -997.240800644881 buf 8564fbdc97fdf5584768ef5681a7620fd229efda5466dcf25fe2219c0fec5a46
FATES OR-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+10/10 up: H(6,0) -1
RELEASE OR-low 4.968739 rung 2pi+10/10 pass up
DRIVE OR-low row 0 2 +1 10 +1 18 +1
RAISED OR-low 12 0.986600
PROBE OR-low bisect level 0.986600 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.269430305252 buf d672fe61af2f4698814402bc52abce4c99b521ac04f5630eefd6b2ea6ee4d932
FATES OR-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+4/10 up: H(6,0) -1
RELEASE OR-low 4.466163 rung 2pi+4/10 pass up
DRIVE OR-low row 0 2 +1 10 +1 18 +1
RAISED OR-low 12 0.998000
PROBE OR-low bisect level 0.998000 held call - agree - pass True other none stray none index 0 zero 1 E -993.729386290625 buf 0f75b10ff393572535b48cd2b7c28c3152f5fc9946f8e04186e1d8115f60701c
FATES OR-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR-low 3.888985 rung 2pi+12/10 pass up
DRIVE OR-low row 0 2 +1 10 +1 18 +1
RAISED OR-low 12 0.992300
PROBE OR-low bisect level 0.992300 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.246087110244 buf de9003f5043ab6ead9f40684ba01a9ee6a9a2795235e75c6a0b6f7ea61b2a9d6
FATES OR-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+8/10 up: H(6,0) -1
RELEASE OR-low 4.814729 rung 2pi+8/10 pass up
DRIVE OR-low row 0 2 +1 10 +1 18 +1
RAISED OR-low 12 0.995150
PROBE OR-low bisect level 0.995150 held call - agree - pass True other none stray none index 0 zero 1 E -993.741139239852 buf 1ffcd6c521681c899e70c172bd849bbd66c92d9972d971a8810c90f580351a59
FATES OR-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR-low 3.876636 rung 2pi+12/10 pass up
DRIVE OR-low row 0 2 +1 10 +1 18 +1
RAISED OR-low 12 0.993725
PROBE OR-low bisect level 0.993725 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.240293058142 buf 100152aea3b9f01cee9b4f87b3dcf5df0c9c0a08d22b1393a8c08881b48d1f1d
FATES OR-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+10/10 up: H(6,0) -1
RELEASE OR-low 4.969557 rung 2pi+10/10 pass up
DRIVE OR-low row 0 2 +1 10 +1 18 +1
RAISED OR-low 12 0.994437
PROBE OR-low bisect level 0.994437 held call - agree - pass True other none stray none index 0 zero 1 E -993.744087783648 buf 7e5850a9c005f243229ea44836281800d609c624250e8c1f19d6b8fe1af60107
FATES OR-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+12/10 up: H(5,0) -1
RELEASE OR-low 3.872980 rung 2pi+12/10 pass up
DRIVE OR-low row 0 2 +1 10 +1 18 +1
RAISED OR-low 12 0.994081
PROBE OR-low bisect level 0.994081 slipped call - agree - pass True other none stray none index 0 zero 1 E -997.238847134648 buf f2fe4ad6592282579f2e0d916186ad3094e188b007c5d76a59aa8f91b30e02d3
FATES OR-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+11/10 up: H(6,0) -1
RELEASE OR-low 5.039886 rung 2pi+11/10 pass up
DRIVE OR-low row 0 2 +1 10 +1 18 +1
RAISED OR-low 12 0.994259
PROBE OR-low bisect level 0.994259 held call - agree - pass True other none stray none index 0 zero 1 E -993.744825566171 buf d2f868546ef78d016ce67d1f5921bace7fa59a389a050b5d3786c34a7f81e290
FATES OR-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+13/10 up: H(5,0) -1
RELEASE OR-low 4.109160 rung 2pi+13/10 pass up
DRIVE OR-low row 0 2 +1 10 +1 18 +1
RAISED OR-low 12 0.994170
PROBE OR-low bisect level 0.994170 held call - agree - pass True other none stray none index 0 zero 1 E -993.745194554513 buf c66fc43544cacaf8d69454c1ede947c17a5900a4c12f13f887755698b5c0cc2e
FATES OR-low (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS OR-low 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.4: H(10,0) -1 | 5.0: H(2,0) -1 || 2pi+13/10 up: H(5,0) -1
RELEASE OR-low 4.109939 rung 2pi+13/10 pass up
BISECT OR-low LINE lo 0.994081 hi 0.994170 mid 0.994126 flags 0
DRIVE OT-none column 6 12 -1 108 -1 204 -1
RAISED OT-none 10 0.986000 106 0.986000 202 0.986000
PROBE OT-none bisect level 0.986000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.178399691743 buf 46f3b01c108384eb65773cb3c588f021e94555427679cc3ffbc1b28e23bfe8df
FATES OT-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+8/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-none 13.780118 rung 2pi+8/10 pass up
DRIVE OT-none column 6 12 -1 108 -1 204 -1
RAISED OT-none 10 0.996000 106 0.996000 202 0.996000
PROBE OT-none bisect level 0.996000 held call - agree - pass True other none stray none index 0 zero 1 E -1000.363695578917 buf 136d7f76d1eb684eab9302a08a523aae96bd914b6a1384510cda23e10d2b7be7
FATES OT-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-none 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+14/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-none 12.084862 rung 2pi+14/10 pass up
DRIVE OT-none column 6 12 -1 108 -1 204 -1
RAISED OT-none 10 0.991000 106 0.991000 202 0.991000
PROBE OT-none bisect level 0.991000 held call - agree - pass True other none stray none index 0 zero 1 E -1000.425991389773 buf d31205ba29203970a3f9e981b5c096448ac317abdd454f2de59536c9f01f12c8
FATES OT-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+14/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-none 12.035179 rung 2pi+14/10 pass up
DRIVE OT-none column 6 12 -1 108 -1 204 -1
RAISED OT-none 10 0.988500 106 0.988500 202 0.988500
PROBE OT-none bisect level 0.988500 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.147560953099 buf 5c4612854fc948387752fcb76f2b6ecb1a8e44e20cb04ba4fa4127d0f7d9343a
FATES OT-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+11/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-none 14.302722 rung 2pi+11/10 pass up
DRIVE OT-none column 6 12 -1 108 -1 204 -1
RAISED OT-none 10 0.989750 106 0.989750 202 0.989750
PROBE OT-none bisect level 0.989750 held call - agree - pass True other none stray none index 0 zero 1 E -1000.441661588640 buf 26f709f1b62a7597469b0b6a999782b1ad8bb2d534ecf163005a10d80465721b
FATES OT-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+15/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-none 12.691405 rung 2pi+15/10 pass up
DRIVE OT-none column 6 12 -1 108 -1 204 -1
RAISED OT-none 10 0.989125 106 0.989125 202 0.989125
PROBE OT-none bisect level 0.989125 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.139875580220 buf 8fcd057f2d8a391819bc40113d2278bf923236e0459adb0c5dd8a9acf8e37ed2
FATES OT-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+12/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-none 14.463471 rung 2pi+12/10 pass up
DRIVE OT-none column 6 12 -1 108 -1 204 -1
RAISED OT-none 10 0.989437 106 0.989437 202 0.989437
PROBE OT-none bisect level 0.989437 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.136036527879 buf 4ef20ae6dd792bd16eda649083ca31826703fa23144a86930123280d1150d45f
FATES OT-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+12/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-none 14.468485 rung 2pi+12/10 pass up
DRIVE OT-none column 6 12 -1 108 -1 204 -1
RAISED OT-none 10 0.989594 106 0.989594 202 0.989594
PROBE OT-none bisect level 0.989594 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.134117909229 buf a180f883514af1d3df6d50561c880497a87c1d7bf7278fd969d495a15492384f
FATES OT-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+13/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-none 14.613948 rung 2pi+13/10 pass up
DRIVE OT-none column 6 12 -1 108 -1 204 -1
RAISED OT-none 10 0.989672 106 0.989672 202 0.989672
PROBE OT-none bisect level 0.989672 slipped call - agree - pass True other none stray none index 0 zero 1 E -1011.133158826659 buf 0e2d2c942fb2e68a038951d4afd4d4d146c5d926e45451a2778ed77f7cf3b861
FATES OT-none (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-none 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+13/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-none 14.615178 rung 2pi+13/10 pass up
BISECT OT-none LINE lo 0.989672 hi 0.989750 mid 0.989711 flags 0
DRIVE OT-C3 column 6 12 -1 108 -1 204 -1
RAISED OT-C3 10 0.975000 106 0.975000 202 0.975000
PROBE OT-C3 bisect level 0.975000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.633653124086 buf 5a38eb8b1f664d2c58b6b75c9bcef3080782b51d7a6c3606f7bfa63d80b6c9bc
FATES OT-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+4/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-C3 12.375722 rung 2pi+4/10 pass up
DRIVE OT-C3 column 6 12 -1 108 -1 204 -1
RAISED OT-C3 10 0.995000 106 0.995000 202 0.995000
PROBE OT-C3 bisect level 0.995000 held call - agree - pass True other none stray none index 0 zero 1 E -990.159065367887 buf cbda7119eb85aa146b61b08515b953548b7e42dba9066399894b8804d6de6842
FATES OT-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+14/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-C3 11.955612 rung 2pi+14/10 pass up
DRIVE OT-C3 column 6 12 -1 108 -1 204 -1
RAISED OT-C3 10 0.985000 106 0.985000 202 0.985000
PROBE OT-C3 bisect level 0.985000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.508409972151 buf 54dfe5d51891ab73fdcf07300d76e1138169693dee13b863f2d4f0553eaf9a1e
FATES OT-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+11/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-C3 13.687254 rung 2pi+11/10 pass up
DRIVE OT-C3 column 6 12 -1 108 -1 204 -1
RAISED OT-C3 10 0.990000 106 0.990000 202 0.990000
PROBE OT-C3 bisect level 0.990000 held call - agree - pass True other none stray none index 0 zero 1 E -990.221308874370 buf 15f099867408259b63b34535c895e3f994600e39154146d038ab6de7874a0952
FATES OT-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+15/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-C3 12.580038 rung 2pi+15/10 pass up
DRIVE OT-C3 column 6 12 -1 108 -1 204 -1
RAISED OT-C3 10 0.987500 106 0.987500 202 0.987500
PROBE OT-C3 bisect level 0.987500 held call - agree - pass True other none stray none index 0 zero 1 E -990.252662462844 buf da1800ce4607ee155174f58e0f98ef6c4379bf6848b2d3a6aa736d90dc801fb8
FATES OT-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+15/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-C3 12.566534 rung 2pi+15/10 pass up
DRIVE OT-C3 column 6 12 -1 108 -1 204 -1
RAISED OT-C3 10 0.986250 106 0.986250 202 0.986250
PROBE OT-C3 bisect level 0.986250 held call - agree - pass True other none stray none index 0 zero 1 E -990.268397729004 buf 2f2c867810214c12f146172454e39c8841e7dad3aca5b4955713e21673d299a7
FATES OT-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+15/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-C3 12.557792 rung 2pi+15/10 pass up
DRIVE OT-C3 column 6 12 -1 108 -1 204 -1
RAISED OT-C3 10 0.985625 106 0.985625 202 0.985625
PROBE OT-C3 bisect level 0.985625 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.500666463538 buf 6773432d62c48f9226e911403b17cc1cefc1c0af40cc4dd45a5dd9b5b1ae69ea
FATES OT-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+12/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-C3 13.848556 rung 2pi+12/10 pass up
DRIVE OT-C3 column 6 12 -1 108 -1 204 -1
RAISED OT-C3 10 0.985938 106 0.985938 202 0.985938
PROBE OT-C3 bisect level 0.985938 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.496798382223 buf c6a0abab690a10a3aafdbd957692c35ae859b1de23b15bcfacb5ef2a22a48ca3
FATES OT-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+13/10 up: H(5,0) +1, H(5,4) +1, H(5,8) +1
RELEASE OT-C3 13.998223 rung 2pi+13/10 pass up
DRIVE OT-C3 column 6 12 -1 108 -1 204 -1
RAISED OT-C3 10 0.986094 106 0.986094 202 0.986094
PROBE OT-C3 bisect level 0.986094 held call - agree - pass True other none stray none index 0 zero 1 E -990.270367388980 buf 95713fb13dd832e265039f4563902c00d520704e52e6a7964a819991f237d995
FATES OT-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+15/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-C3 12.556702 rung 2pi+15/10 pass up
DRIVE OT-C3 column 6 12 -1 108 -1 204 -1
RAISED OT-C3 10 0.986016 106 0.986016 202 0.986016
PROBE OT-C3 bisect level 0.986016 held call - agree - pass True other none stray none index 0 zero 1 E -990.271352448622 buf 6710611ded8089933c9fb3bbf8781d5179848426225ee4a76fb44fbc06c8f82f
FATES OT-C3 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C3 3.3: H(6,0) -1, H(6,4) -1, H(6,8) -1 || 2pi+15/10 up: H(6,0) +1, H(6,4) +1, H(6,8) +1
RELEASE OT-C3 12.556178 rung 2pi+15/10 pass up
BISECT OT-C3 LINE lo 0.985938 hi 0.986016 mid 0.985977 flags 0
DRIVE OT-C2 column 6 12 -1 108 -1 204 -1
RAISED OT-C2 10 0.975000 106 0.975000 202 0.975000
PROBE OT-C2 bisect level 0.975000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.336686488370 buf 5817652e784f81a46eac3e974e6b3180225393ca46be49e9a51cade36d732a82
FATES OT-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 6.2: H(5,4) +1, H(5,8) +1 || 2pi+1/10 up: H(5,0) +1
RELEASE OT-C2 3.959985 rung 2pi+1/10 pass up
DRIVE OT-C2 column 6 12 -1 108 -1 204 -1
RAISED OT-C2 10 0.995000 106 0.995000 202 0.995000
PROBE OT-C2 bisect level 0.995000 held call - agree - pass True other none stray none index 0 zero 1 E -989.860458295717 buf 3936a5d296f1888c042ebb1d6e6baffe71758f49a5213abeb1a6eb4aaecf5a18
FATES OT-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=NOT ERASED WHOLE (6,8)=NOT ERASED WHOLE (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 || 2pi+13/10 up: H(6,4) +1, H(6,8) +1 | 2pi+14/10 up: H(6,0) +1
RELEASE OT-C2 7.936526 rung 2pi+13/10 pass up
DRIVE OT-C2 column 6 12 -1 108 -1 204 -1
RAISED OT-C2 10 0.985000 106 0.985000 202 0.985000
PROBE OT-C2 bisect level 0.985000 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.211485284358 buf 6cbe924df8f98f07935dc4a15e3b089b9039b9441b5e3e800c8ed4f5d99f9ea3
FATES OT-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 || 2pi+5/10 up: H(5,4) +1, H(5,8) +1 | 2pi+7/10 up: H(5,0) +1
RELEASE OT-C2 8.887532 rung 2pi+5/10 pass up
DRIVE OT-C2 column 6 12 -1 108 -1 204 -1
RAISED OT-C2 10 0.990000 106 0.990000 202 0.990000
PROBE OT-C2 bisect level 0.990000 held call - agree - pass True other none stray none index 0 zero 1 E -996.619079911435 buf cf2670c3a530bcc237eee1a4ba8249c2ec56ec27f09a656973777d3e663f909f
FATES OT-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 || 2pi+11/10 up: H(5,4) +1, H(5,8) +1 | 2pi+15/10 up: H(6,0) +1
RELEASE OT-C2 9.596048 rung 2pi+11/10 pass up
DRIVE OT-C2 column 6 12 -1 108 -1 204 -1
RAISED OT-C2 10 0.987500 106 0.987500 202 0.987500
PROBE OT-C2 bisect level 0.987500 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.180580409116 buf 6e8bca04869fcfba01cc86e903f3205abae489978cfd360a7b37d9611337e5f7
FATES OT-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 || 2pi+7/10 up: H(5,4) +1, H(5,8) +1 | 2pi+10/10 up: H(5,0) +1
RELEASE OT-C2 9.141432 rung 2pi+7/10 pass up
DRIVE OT-C2 column 6 12 -1 108 -1 204 -1
RAISED OT-C2 10 0.988750 106 0.988750 202 0.988750
PROBE OT-C2 bisect level 0.988750 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.165186460539 buf 5c3ffad06f69cefa2f1e58c678e7255e010d4b81850115e97e23f4afa18b7aa8
FATES OT-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 || 2pi+9/10 up: H(5,4) +1, H(5,8) +1 | 2pi+12/10 up: H(5,0) +1
RELEASE OT-C2 9.375429 rung 2pi+9/10 pass up
DRIVE OT-C2 column 6 12 -1 108 -1 204 -1
RAISED OT-C2 10 0.989375 106 0.989375 202 0.989375
PROBE OT-C2 bisect level 0.989375 held call - agree - pass True other none stray none index 0 zero 1 E -996.626798756464 buf f159fd30e27ea8fc4fb35deb2fd6ab41da9eabf4db2ed457e6c70a4d26bd795e
FATES OT-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED WHOLE (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 || 2pi+10/10 up: H(5,4) +1, H(5,8) +1 | 2pi+15/10 up: H(6,0) +1
RELEASE OT-C2 9.487707 rung 2pi+10/10 pass up
DRIVE OT-C2 column 6 12 -1 108 -1 204 -1
RAISED OT-C2 10 0.989062 106 0.989062 202 0.989062
PROBE OT-C2 bisect level 0.989062 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.161344040979 buf 9a2d80fc138b21d99ed1f31afb30859e8c2897d8aff7d044278cab66dcf10c31
FATES OT-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 || 2pi+9/10 up: H(5,4) +1, H(5,8) +1 | 2pi+12/10 up: H(5,0) +1
RELEASE OT-C2 9.378342 rung 2pi+9/10 pass up
DRIVE OT-C2 column 6 12 -1 108 -1 204 -1
RAISED OT-C2 10 0.989219 106 0.989219 202 0.989219
PROBE OT-C2 bisect level 0.989219 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.159423739755 buf 5238181b8a38294e9d4b22d85e26797ee0e817dc8c3931b303e8c7db1a8d4a24
FATES OT-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 || 2pi+9/10 up: H(5,4) +1, H(5,8) +1 | 2pi+13/10 up: H(5,0) +1
RELEASE OT-C2 9.379707 rung 2pi+9/10 pass up
DRIVE OT-C2 column 6 12 -1 108 -1 204 -1
RAISED OT-C2 10 0.989297 106 0.989297 202 0.989297
PROBE OT-C2 bisect level 0.989297 slipped call - agree - pass True other none stray none index 0 zero 1 E -1000.158463816157 buf 6a5782be6214dcfdaa526b78fd86d6f54e30a1bc4870048e17d25d9644a4efee
FATES OT-C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OT-C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 || 2pi+10/10 up: H(5,4) +1, H(5,8) +1 | 2pi+13/10 up: H(5,0) +1
RELEASE OT-C2 9.486830 rung 2pi+10/10 pass up
BISECT OT-C2 LINE lo 0.989297 hi 0.989375 mid 0.989336 flags 0
PACE partD wall 4205.577 s runs 48971
LETTER2 BEGIN
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.976200
PROBE C2 replay level 0.976200 held call ERASED agree no pass True other none stray none index 0 zero 1 E -996.564723395076 buf 6b9b62d43b2909c1ce5e39d0c6b058ae6394a0e670fcc06a78d915a6c53fa9f9
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1
REPLAY C2 low MATCH buf same
DRIVE C2 column 6 12 -1 108 -1 204 -1
RAISED C2 10 0.977000
PROBE C2 replay level 0.977000 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.558830499131 buf 171e06bbcefed28d4c572190f4bc0bee77253f3d0a55674914287891fe201b36
FATES C2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS C2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1
REPLAY C2 high MATCH buf same
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.983830
PROBE R4 replay level 0.983830 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.511896365053 buf b936aca5d9c63761cd8500b67799da1521f0a713366b54458f95518e95bb43c7
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1 | 2pi: H(6,0) -1
REPLAY R4 low MATCH buf same
DRIVE R4 row 0 2 +1 10 +1 18 +1
RAISED R4 12 0.984630
PROBE R4 replay level 0.984630 held call NOT ERASED agree yes pass True other none stray none index 0 zero 1 E -996.259462238703 buf 9078236f16dd985489626a302703078f54a989d3f5a0adc0bdeed902b5964016
FATES R4 (2,0)=ERASED (2,4)=KEPT (2,8)=KEPT (6,0)=NOT ERASED (6,4)=KEPT (6,8)=KEPT (10,0)=ERASED (10,4)=KEPT (10,8)=KEPT
CROSS R4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(10,0) -1
REPLAY R4 high MATCH buf same
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.985590
PROBE OC2 replay level 0.985590 slipped call ERASED agree yes pass True other none stray none index 0 zero 1 E -1000.420886866142 buf ef4ba536d849d59afa035397bea2d5e4e5c475611ca87e66fc8fcb0ada81bb95
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+8/10 up: H(5,0) +1
RELEASE OC2 4.417942 rung 2pi+8/10 pass up
REPLAY OC2 low MATCH buf same
DRIVE OC2 column 6 12 -1 108 -1 204 -1
RAISED OC2 10 0.987590
PROBE OC2 replay level 0.987590 slipped call NOT ERASED agree no pass True other none stray none index 0 zero 1 E -1000.412644580529 buf b4081ca8246ed216e8af9e9e4d5798d90c1ba40a96d50ea491a73f5b9db77308
FATES OC2 (2,0)=KEPT (2,4)=KEPT (2,8)=KEPT (6,0)=ERASED (6,4)=ERASED (6,8)=ERASED (10,0)=KEPT (10,4)=KEPT (10,8)=KEPT
CROSS OC2 3.3: H(6,0) -1 | 3.4: H(6,4) -1, H(6,8) -1 | 5.6: H(5,4) +1, H(5,8) +1 || 2pi+10/10 up: H(5,0) +1
RELEASE OC2 4.536815 rung 2pi+10/10 pass up
REPLAY OC2 high MATCH buf same
RECOMPUTE MATCH
LETTER2 PASS
PACE end wall 90.653 s runs 49443
OUTCOME 130b8a71bca8ce2950b71ffd55cc876c87afd84b9695bc2284ff96931e061442 bytes 12882 CR 0 LF 188
WALL 9481.223 s
ET 2026-12-01 15:17:12 -05:00
DONE
