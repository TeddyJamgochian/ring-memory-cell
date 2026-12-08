SEAL 5b206343263db1347e3ad46ee04504119ae1447ed3df563bca897be30869d354 bytes 13030 CR 0 LF 163
SCRIPT f856684309aa583f0242f7a60699e969598822a19ecb7b69de3e0107ec205d5c bytes 21123 CR 0 LF 606
Python 3.12.10
NumPy 2.5.3
HASH drawing_card_v2.py PASS
HASH SHAPE_LIB.py PASS
HASH SHAPE_LIB_CHECK.py PASS
HASH PREDICTION_restore_noise.md PASS
HASH PREDICTION_uniform_array_v2.md PASS
HASH P3_TAU_DESK_CHECK.out PASS
HASH PLAIN_FFXY_PROBE.py PASS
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

ALL PASS   wall 247 s
LIBRARY ALL PASS
CHECK card ground E -203.646752981719 set [] index 0 zero 1 labels none PASS
CHECK card X0 E -200.455783854094 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
CHECK card P3 E -199.673205267194 set [8, 9, 10, 140, 141, 142] index 0 zero 1 labels none PASS
CHECK tau0.94 ground E -1138.056800749073 set [] index 0 zero 1 labels none PASS
CHECK tau0.94 X0 E -1133.989965055457 set [9, 10, 141, 142] index 0 zero 1 labels none PASS
STEP method w 1 E -199.673205267194 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.183993710270 labels none class P3
STEP method w 0.5 E -199.702310040492 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.183244895394 labels none class P3
STEP method w 0.3 E -199.725191961122 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.179613370689 labels none class P3
STEP method w 0.2 E -199.746208262958 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.108698712097 labels none class P3
STEP method w 0.15 E -203.646752981725 set [] index 0 zero 1 lambda1 0.189468690983 labels H(8,0) -1, H(9,0) +1, H(10,0) -1 class Ground
CONT END method
METHOD w 1 E -199.673205267194 PASS
METHOD w 0.5 E -199.702310040492 PASS
METHOD w 0.3 E -199.725191961122 PASS
METHOD w 0.2 E -199.746208262958 PASS
METHOD w 0.15 E -203.646752981725 class Ground labels H(8,0) -1, H(9,0) +1, H(10,0) -1 PASS
seed disorder:0 14086151863337831467
seed disorder:49 4080604309436652375
XI0 0.39543043868495414 -0.73291377249294687 0.64611571844062687
ETA0 1.1128288911813025 1.808119567563947 0.41235739442012115
CLIP 737
LETTER0 PASS
LETTER1 clean
STEP clean-0.94 w 1 E -1132.724067731618 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240851756259 labels none class P3
STEP clean-0.94 w 0.5 E -1132.724802881336 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240461417666 labels none class P3
STEP clean-0.94 w 0.3 E -1132.725103339849 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240292649415 labels none class P3
STEP clean-0.94 w 0.2 E -1132.725255004354 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240205274850 labels none class P3
STEP clean-0.94 w 0.15 E -1132.725331202890 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240160805324 labels none class P3
STEP clean-0.94 w 0.1 E -1132.725407648548 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240115800375 labels none class P3
STEP clean-0.94 w 0.07 E -1132.725453635494 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240088535916 labels none class P3
STEP clean-0.94 w 0.05 E -1132.725484343573 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240070249188 labels none class P3
STEP clean-0.94 w 0.03 E -1132.725515091915 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240051873286 labels none class P3
STEP clean-0.94 w 0.02 E -1132.725530481231 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240042651669 labels none class P3
STEP clean-0.94 w 0.01 E -1132.725545880668 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240033407485 labels none class P3
STEP clean-0.94 w 0 E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140643 labels none class P3
CONT END clean-0.94
LETTER1 single
SINGLE class P3 E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140613 labels none
CONT END single
LETTER1 tau 0.80
STEP tau-0.80 w 1 E -1347.946333723718 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.228509650599 labels none class P3
STEP tau-0.80 w 0.5 E -1347.948196752809 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.227150833983 labels none class P3
STEP tau-0.80 w 0.3 E -1347.948990827164 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.226468547202 labels none class P3
STEP tau-0.80 w 0.2 E -1347.949399856675 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.226087568848 labels none class P3
STEP tau-0.80 w 0.15 E -1347.949607570600 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.225885588153 labels none class P3
STEP tau-0.80 w 0.1 E -1347.949817501761 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.225675252695 labels none class P3
STEP tau-0.80 w 0.07 E -1347.949944552672 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.225544800836 labels none class P3
STEP tau-0.80 w 0.05 E -1347.950029717683 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.225455979232 labels none class P3
STEP tau-0.80 w 0.03 E -1347.950115259602 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.225365625679 labels none class P3
STEP tau-0.80 w 0.02 E -1347.950158173375 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.225319860780 labels none class P3
STEP tau-0.80 w 0.01 E -1347.950201183158 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.225273696309 labels none class P3
STEP tau-0.80 w 0 E -1347.950244289555 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.225227126505 labels none class P3
CONT END tau-0.80
LETTER1 tau 0.85
STEP tau-0.85 w 1 E -1262.974840796187 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.232761368559 labels none class P3
STEP tau-0.85 w 0.5 E -1262.976178330168 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.231873681333 labels none class P3
STEP tau-0.85 w 0.3 E -1262.976737092738 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.231458241566 labels none class P3
STEP tau-0.85 w 0.2 E -1262.977022056652 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.231234705948 labels none class P3
STEP tau-0.85 w 0.15 E -1262.977165995660 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.231118589881 labels none class P3
STEP tau-0.85 w 0.1 E -1262.977310930978 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.230999406596 labels none class P3
STEP tau-0.85 w 0.07 E -1262.977398378484 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.230926368130 labels none class P3
STEP tau-0.85 w 0.05 E -1262.977456882111 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.230877020091 labels none class P3
STEP tau-0.85 w 0.03 E -1262.977515551489 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.230827136516 labels none class P3
STEP tau-0.85 w 0.02 E -1262.977544948746 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.230801990896 labels none class P3
STEP tau-0.85 w 0.01 E -1262.977574387939 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.230776707753 labels none class P3
STEP tau-0.85 w 0 E -1262.977603869235 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.230751285843 labels none class P3
CONT END tau-0.85
LETTER1 tau 0.90
STEP tau-0.90 w 1 E -1187.410984839635 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237203401561 labels none class P3
STEP tau-0.90 w 0.5 E -1187.411943544081 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236637828863 labels none class P3
STEP tau-0.90 w 0.3 E -1187.412338489622 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236386121073 labels none class P3
STEP tau-0.90 w 0.2 E -1187.412538577692 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236254009171 labels none class P3
STEP tau-0.90 w 0.15 E -1187.412639294492 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236186287063 labels none class P3
STEP tau-0.90 w 0.1 E -1187.412740467333 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236117412423 labels none class P3
STEP tau-0.90 w 0.07 E -1187.412801392345 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236075520802 labels none class P3
STEP tau-0.90 w 0.05 E -1187.412842102016 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236047352377 labels none class P3
STEP tau-0.90 w 0.03 E -1187.412882886530 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236018988832 labels none class P3
STEP tau-0.90 w 0.02 E -1187.412903306974 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236004733188 labels none class P3
STEP tau-0.90 w 0.01 E -1187.412923746273 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235990427918 labels none class P3
STEP tau-0.90 w 0 E -1187.412944204476 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235976072734 labels none class P3
CONT END tau-0.90
LETTER1 tau 0.97
STEP tau-0.97 w 1 E -1094.655077884065 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243399599851 labels none class P3
STEP tau-0.97 w 0.5 E -1094.655681044302 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243334125804 labels none class P3
STEP tau-0.97 w 0.3 E -1094.655926445613 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243208810113 labels none class P3
STEP tau-0.97 w 0.2 E -1094.656050065370 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243144427445 labels none class P3
STEP tau-0.97 w 0.15 E -1094.656112108768 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243111789368 labels none class P3
STEP tau-0.97 w 0.1 E -1094.656174309304 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243078847285 labels none class P3
STEP tau-0.97 w 0.07 E -1094.656211705515 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243058934138 labels none class P3
STEP tau-0.97 w 0.05 E -1094.656236668092 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243045596440 labels none class P3
STEP tau-0.97 w 0.03 E -1094.656261656170 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243032208562 labels none class P3
STEP tau-0.97 w 0.02 E -1094.656274159794 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243025495708 labels none class P3
STEP tau-0.97 w 0.01 E -1094.656286669820 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243018770190 labels none class P3
STEP tau-0.97 w 0 E -1094.656299186257 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.243012031969 labels none class P3
CONT END tau-0.97
LETTER1 tau 0.99
STEP tau-0.99 w 1 E -1070.551065640562 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244980618160 labels none class P3
STEP tau-0.99 w 0.5 E -1070.551594662105 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244984435737 labels none class P3
STEP tau-0.99 w 0.3 E -1070.551809367278 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244986003157 labels none class P3
STEP tau-0.99 w 0.2 E -1070.551917404167 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244986795910 labels none class P3
STEP tau-0.99 w 0.15 E -1070.551971596056 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244987194592 labels none class P3
STEP tau-0.99 w 0.1 E -1070.552025904495 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244987594828 labels none class P3
STEP tau-0.99 w 0.07 E -1070.552058545794 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244987835722 labels none class P3
STEP tau-0.99 w 0.05 E -1070.552080330185 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244987996633 labels none class P3
STEP tau-0.99 w 0.03 E -1070.552102133449 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244988157797 labels none class P3
STEP tau-0.99 w 0.02 E -1070.552113042172 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244988238474 labels none class P3
STEP tau-0.99 w 0.01 E -1070.552123955631 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244988319215 labels none class P3
STEP tau-0.99 w 0 E -1070.552134873831 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.244988400019 labels none class P3
CONT END tau-0.99
LETTER1 draw 0
STEP draw-0 w 1 E -1127.688507504337 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237259327072 labels none class P3
STEP draw-0 w 0.5 E -1127.690145208868 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236113955277 labels none class P3
STEP draw-0 w 0.3 E -1127.690862117260 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235432301316 labels none class P3
STEP draw-0 w 0.2 E -1127.691236847470 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235023481637 labels none class P3
STEP draw-0 w 0.15 E -1127.691428723102 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234797950324 labels none class P3
STEP draw-0 w 0.1 E -1127.691623802239 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234556230899 labels none class P3
STEP draw-0 w 0.07 E -1127.691742454878 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234402642573 labels none class P3
STEP draw-0 w 0.05 E -1127.691822248537 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234296400461 labels none class P3
STEP draw-0 w 0.03 E -1127.691902609354 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234186902329 labels none class P3
STEP draw-0 w 0.02 E -1127.691943006235 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234130881758 labels none class P3
STEP draw-0 w 0.01 E -1127.691983549510 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234073985151 labels none class P3
STEP draw-0 w 0 E -1127.692024240775 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234016190280 labels none class P3
CONT END draw-0
draw-0 kept through w 0
LETTER1 draw 1
STEP draw-1 w 1 E -1136.627671555032 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239606455592 labels none class P3
STEP draw-1 w 0.5 E -1136.628484075984 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239208323117 labels none class P3
STEP draw-1 w 0.3 E -1136.628816852869 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239033149492 labels none class P3
STEP draw-1 w 0.2 E -1136.628984994753 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238941719306 labels none class P3
STEP draw-1 w 0.15 E -1136.629069514522 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238894988095 labels none class P3
STEP draw-1 w 0.1 E -1136.629154337646 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238847556761 labels none class P3
STEP draw-1 w 0.07 E -1136.629205378450 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238818754493 labels none class P3
STEP draw-1 w 0.05 E -1136.629239467302 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238799407426 labels none class P3
STEP draw-1 w 0.03 E -1136.629273605717 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238779942513 labels none class P3
STEP draw-1 w 0.02 E -1136.629290693576 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238770165483 labels none class P3
STEP draw-1 w 0.01 E -1136.629307793904 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238760358532 labels none class P3
STEP draw-1 w 0 E -1136.629324906729 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238750521504 labels none class P3
CONT END draw-1
draw-1 kept through w 0
LETTER1 draw 2
STEP draw-2 w 1 E -1132.302107231478 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238897955912 labels none class P3
STEP draw-2 w 0.5 E -1132.302728264839 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238896361290 labels none class P3
STEP draw-2 w 0.3 E -1132.302981134131 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238894006397 labels none class P3
STEP draw-2 w 0.2 E -1132.303108560472 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238892136842 labels none class P3
STEP draw-2 w 0.15 E -1132.303172525812 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238890962004 labels none class P3
STEP draw-2 w 0.1 E -1132.303236660926 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238889590856 labels none class P3
STEP draw-2 w 0.07 E -1132.303275224011 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238888659904 labels none class P3
STEP draw-2 w 0.05 E -1132.303300967077 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238887988963 labels none class P3
STEP draw-2 w 0.03 E -1132.303326737715 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238887274506 labels none class P3
STEP draw-2 w 0.02 E -1132.303339633398 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238886900011 labels none class P3
STEP draw-2 w 0.01 E -1132.303352536005 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238886513468 labels none class P3
STEP draw-2 w 0 E -1132.303365445547 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238886114455 labels none class P3
CONT END draw-2
draw-2 kept through w 0
LETTER1 draw 3
STEP draw-3 w 1 E -1134.499163548684 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239753320241 labels none class P3
STEP draw-3 w 0.5 E -1134.500600018324 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239045483907 labels none class P3
STEP draw-3 w 0.3 E -1134.501203292483 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238687871753 labels none class P3
STEP draw-3 w 0.2 E -1134.501511862189 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238488808840 labels none class P3
STEP draw-3 w 0.15 E -1134.501667983105 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238383521405 labels none class P3
STEP draw-3 w 0.1 E -1134.501825371097 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238274077973 labels none class P3
STEP draw-3 w 0.07 E -1134.501920426291 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238206305746 labels none class P3
STEP draw-3 w 0.05 E -1134.501984060479 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238160208246 labels none class P3
STEP draw-3 w 0.03 E -1134.502047908643 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238113355060 labels none class P3
STEP draw-3 w 0.02 E -1134.502079913713 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238089638701 labels none class P3
STEP draw-3 w 0.01 E -1134.502111973178 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238065725654 labels none class P3
STEP draw-3 w 0 E -1134.502144087346 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238041613215 labels none class P3
CONT END draw-3
draw-3 kept through w 0
LETTER1 draw 4
STEP draw-4 w 1 E -1133.510958983060 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236734052653 labels none class P3
STEP draw-4 w 0.5 E -1133.511545107141 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236735621847 labels none class P3
STEP draw-4 w 0.3 E -1133.511785217671 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236736165246 labels none class P3
STEP draw-4 w 0.2 E -1133.511906561934 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236736410118 labels none class P3
STEP draw-4 w 0.15 E -1133.511967565405 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236736524491 labels none class P3
STEP draw-4 w 0.1 E -1133.512028793390 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236736632871 labels none class P3
STEP draw-4 w 0.07 E -1133.512065639106 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236736694807 labels none class P3
STEP draw-4 w 0.05 E -1133.512090248681 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236736734736 labels none class P3
STEP draw-4 w 0.03 E -1133.512114895083 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236736773531 labels none class P3
STEP draw-4 w 0.02 E -1133.512127232151 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236736792491 labels none class P3
STEP draw-4 w 0.01 E -1133.512139578495 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236736811152 labels none class P3
STEP draw-4 w 0 E -1133.512151934140 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236736829511 labels none class P3
CONT END draw-4
draw-4 kept through w 0
LETTER1 draw 5
STEP draw-5 w 1 E -1127.729403511189 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237592406131 labels none class P3
STEP draw-5 w 0.5 E -1127.729978701852 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237592585001 labels none class P3
STEP draw-5 w 0.3 E -1127.730213570484 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237590277696 labels none class P3
STEP draw-5 w 0.2 E -1127.730332082889 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237587501071 labels none class P3
STEP draw-5 w 0.15 E -1127.730391614627 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237585286394 labels none class P3
STEP draw-5 w 0.1 E -1127.730451332431 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237582162804 labels none class P3
STEP draw-5 w 0.07 E -1127.730487253180 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237579661570 labels none class P3
STEP draw-5 w 0.05 E -1127.730511238120 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237577644498 labels none class P3
STEP draw-5 w 0.03 E -1127.730535253418 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237575281642 labels none class P3
STEP draw-5 w 0.02 E -1127.730547272488 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237573949209 labels none class P3
STEP draw-5 w 0.01 E -1127.730559299194 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237572503140 labels none class P3
STEP draw-5 w 0 E -1127.730571333549 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237570932687 labels none class P3
CONT END draw-5
draw-5 kept through w 0
LETTER1 draw 6
STEP draw-6 w 1 E -1141.173997094663 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241329597628 labels none class P3
STEP draw-6 w 0.5 E -1141.174542848477 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241329819248 labels none class P3
STEP draw-6 w 0.3 E -1141.174766320398 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241328734371 labels none class P3
STEP draw-6 w 0.2 E -1141.174879231506 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241327694893 labels none class P3
STEP draw-6 w 0.15 E -1141.174935988851 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241326996433 labels none class P3
STEP draw-6 w 0.1 E -1141.174992950569 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241326147577 labels none class P3
STEP draw-6 w 0.07 E -1141.175027226715 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241325553412 labels none class P3
STEP draw-6 w 0.05 E -1141.175050119109 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241325117083 labels none class P3
STEP draw-6 w 0.03 E -1141.175073044995 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241324645414 labels none class P3
STEP draw-6 w 0.02 E -1141.175084520547 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241324395387 labels none class P3
STEP draw-6 w 0.01 E -1141.175096004534 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241324135356 labels none class P3
STEP draw-6 w 0 E -1141.175107496975 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.241323864885 labels none class P3
CONT END draw-6
draw-6 kept through w 0
LETTER1 draw 7
STEP draw-7 w 1 E -1133.140455969862 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238416228061 labels none class P3
STEP draw-7 w 0.5 E -1133.140950639056 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238347170811 labels none class P3
STEP draw-7 w 0.3 E -1133.141152085606 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238317973741 labels none class P3
STEP draw-7 w 0.2 E -1133.141253610390 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238302993256 labels none class P3
STEP draw-7 w 0.15 E -1133.141304577199 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238295401584 labels none class P3
STEP draw-7 w 0.1 E -1133.141355681874 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238287739787 labels none class P3
STEP draw-7 w 0.07 E -1133.141386411359 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238283108220 labels none class P3
STEP draw-7 w 0.05 E -1133.141406925631 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238280005860 labels none class P3
STEP draw-7 w 0.03 E -1133.141427462353 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238276891623 labels none class P3
STEP draw-7 w 0.02 E -1133.141437739157 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238275330005 labels none class P3
STEP draw-7 w 0.01 E -1133.141448021604 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238273765366 labels none class P3
STEP draw-7 w 0 E -1133.141458309705 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238272197685 labels none class P3
CONT END draw-7
draw-7 kept through w 0
LETTER1 draw 8
STEP draw-8 w 1 E -1131.918494298606 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237543639262 labels none class P3
STEP draw-8 w 0.5 E -1131.919350974251 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237469613975 labels none class P3
STEP draw-8 w 0.3 E -1131.919710437824 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237427624591 labels none class P3
STEP draw-8 w 0.2 E -1131.919894184688 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237401791157 labels none class P3
STEP draw-8 w 0.15 E -1131.919987114945 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237387223916 labels none class P3
STEP draw-8 w 0.1 E -1131.920080771587 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237371321840 labels none class P3
STEP draw-8 w 0.07 E -1131.920137321371 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237361050179 labels none class P3
STEP draw-8 w 0.05 E -1131.920175171832 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237353865116 labels none class P3
STEP draw-8 w 0.03 E -1131.920213144133 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237346389617 labels none class P3
STEP draw-8 w 0.02 E -1131.920232176341 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237342537010 labels none class P3
STEP draw-8 w 0.01 E -1131.920251239453 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237338604479 labels none class P3
STEP draw-8 w 0 E -1131.920270333621 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237334589389 labels none class P3
CONT END draw-8
draw-8 kept through w 0
LETTER1 draw 9
STEP draw-9 w 1 E -1128.142897678769 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236589590066 labels none class P3
STEP draw-9 w 0.5 E -1128.143611981600 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236306979334 labels none class P3
STEP draw-9 w 0.3 E -1128.143904170856 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236183847824 labels none class P3
STEP draw-9 w 0.2 E -1128.144051723929 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236119871936 labels none class P3
STEP draw-9 w 0.15 E -1128.144125873616 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236087250267 labels none class P3
STEP draw-9 w 0.1 E -1128.144200275443 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236054193383 labels none class P3
STEP draw-9 w 0.07 E -1128.144245038643 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236034146211 labels none class P3
STEP draw-9 w 0.05 E -1128.144274932003 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236020691300 labels none class P3
STEP draw-9 w 0.03 E -1128.144304866541 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236007163505 labels none class P3
STEP draw-9 w 0.02 E -1128.144319849306 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236000372064 labels none class P3
STEP draw-9 w 0.01 E -1128.144334842430 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235993562146 labels none class P3
STEP draw-9 w 0 E -1128.144349845935 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235986733665 labels none class P3
CONT END draw-9
draw-9 kept through w 0
LETTER1 draw 10
STEP draw-10 w 1 E -1133.837300137951 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239312662649 labels none class P3
STEP draw-10 w 0.5 E -1133.839991255596 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238619939118 labels none class P3
STEP draw-10 w 0.3 E -1133.841157244934 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238145947077 labels none class P3
STEP draw-10 w 0.2 E -1133.841763482595 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237842591885 labels none class P3
STEP draw-10 w 0.15 E -1133.842073000968 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237670858174 labels none class P3
STEP draw-10 w 0.1 E -1133.842387047263 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237484138874 labels none class P3
STEP draw-10 w 0.07 E -1133.842577738186 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237364327181 labels none class P3
STEP draw-10 w 0.05 E -1133.842705839130 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237281000312 labels none class P3
STEP draw-10 w 0.03 E -1133.842834737129 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237194781530 labels none class P3
STEP draw-10 w 0.02 E -1133.842899490058 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237150550416 labels none class P3
STEP draw-10 w 0.01 E -1133.842964448367 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237105550551 labels none class P3
STEP draw-10 w 0 E -1133.843029614174 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237059765519 labels none class P3
CONT END draw-10
draw-10 kept through w 0
LETTER1 draw 11
STEP draw-11 w 1 E -1137.155518637504 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239623051991 labels none class P3
STEP draw-11 w 0.5 E -1137.156494610432 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239114607220 labels none class P3
STEP draw-11 w 0.3 E -1137.156896912606 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238885664656 labels none class P3
STEP draw-11 w 0.2 E -1137.157100798751 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238764763916 labels none class P3
STEP draw-11 w 0.15 E -1137.157203447675 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238702579451 labels none class P3
STEP draw-11 w 0.1 E -1137.157306576022 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238639185569 labels none class P3
STEP draw-11 w 0.07 E -1137.157368685999 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238600551054 labels none class P3
STEP draw-11 w 0.05 E -1137.157410190653 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238574539577 labels none class P3
STEP draw-11 w 0.03 E -1137.157451774238 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238548320587 labels none class P3
STEP draw-11 w 0.02 E -1137.157472595773 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238535132343 labels none class P3
STEP draw-11 w 0.01 E -1137.157493437213 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238521891094 labels none class P3
STEP draw-11 w 0 E -1137.157514298618 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238508596455 labels none class P3
CONT END draw-11
draw-11 kept through w 0
LETTER1 draw 12
STEP draw-12 w 1 E -1130.510110180870 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237556453215 labels none class P3
STEP draw-12 w 0.5 E -1130.510800884519 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237559875956 labels none class P3
STEP draw-12 w 0.3 E -1130.511083411297 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237561184752 labels none class P3
STEP draw-12 w 0.2 E -1130.511226084173 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237561816888 labels none class P3
STEP draw-12 w 0.15 E -1130.511297781391 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237562125894 labels none class P3
STEP draw-12 w 0.1 E -1130.511369722453 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237562429497 labels none class P3
STEP draw-12 w 0.07 E -1130.511413005196 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237562608820 labels none class P3
STEP draw-12 w 0.05 E -1130.511441909913 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237562727101 labels none class P3
STEP draw-12 w 0.03 E -1130.511470854471 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237562844316 labels none class P3
STEP draw-12 w 0.02 E -1130.511485341742 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237562902510 labels none class P3
STEP draw-12 w 0.01 E -1130.511499839037 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237562960421 labels none class P3
STEP draw-12 w 0 E -1130.511514346377 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237563018042 labels none class P3
CONT END draw-12
draw-12 kept through w 0
LETTER1 draw 13
STEP draw-13 w 1 E -1136.669015198437 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239005160474 labels none class P3
STEP draw-13 w 0.5 E -1136.670518911438 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238321014204 labels none class P3
STEP draw-13 w 0.3 E -1136.671153247807 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237978014239 labels none class P3
STEP draw-13 w 0.2 E -1136.671478432563 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237786618233 labels none class P3
STEP draw-13 w 0.15 E -1136.671643158395 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237685165368 labels none class P3
STEP draw-13 w 0.1 E -1136.671809360904 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237579518835 labels none class P3
STEP draw-13 w 0.07 E -1136.671909809218 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237513993511 labels none class P3
STEP draw-13 w 0.05 E -1136.671977083602 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237469376417 labels none class P3
STEP draw-13 w 0.03 E -1136.672044608532 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237423986931 labels none class P3
STEP draw-13 w 0.02 E -1136.672078465904 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237400995409 labels none class P3
STEP draw-13 w 0.01 E -1136.672112387062 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237377802112 labels none class P3
STEP draw-13 w 0 E -1136.672146372398 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237354404020 labels none class P3
CONT END draw-13
draw-13 kept through w 0
LETTER1 draw 14
STEP draw-14 w 1 E -1133.654725626069 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239279658836 labels none class P3
STEP draw-14 w 0.5 E -1133.655070327090 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239201846448 labels none class P3
STEP draw-14 w 0.3 E -1133.655209539314 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239169310328 labels none class P3
STEP draw-14 w 0.2 E -1133.655279437371 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239152710952 labels none class P3
STEP draw-14 w 0.15 E -1133.655314460127 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239144324871 labels none class P3
STEP draw-14 w 0.1 E -1133.655349532320 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239135879757 labels none class P3
STEP draw-14 w 0.07 E -1133.655370599456 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239130783887 labels none class P3
STEP draw-14 w 0.05 E -1133.655384654168 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239127374488 labels none class P3
STEP draw-14 w 0.03 E -1133.655398716859 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239123955279 labels none class P3
STEP draw-14 w 0.02 E -1133.655405751201 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239122241973 labels none class P3
STEP draw-14 w 0.01 E -1133.655412787544 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239120526186 labels none class P3
STEP draw-14 w 0 E -1133.655419825888 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239118807909 labels none class P3
CONT END draw-14
draw-14 kept through w 0
LETTER1 draw 15
STEP draw-15 w 1 E -1127.237708075369 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237708637533 labels none class P3
STEP draw-15 w 0.5 E -1127.239599018288 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237704811915 labels none class P3
STEP draw-15 w 0.3 E -1127.240431746865 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237521718108 labels none class P3
STEP draw-15 w 0.2 E -1127.240868493708 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237167571452 labels none class P3
STEP draw-15 w 0.15 E -1127.241092560678 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236953414031 labels none class P3
STEP draw-15 w 0.1 E -1127.241320692590 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236718498384 labels none class P3
STEP draw-15 w 0.07 E -1127.241459616092 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236567195864 labels none class P3
STEP draw-15 w 0.05 E -1127.241553115630 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236461762971 labels none class P3
STEP draw-15 w 0.03 E -1127.241647341292 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236352497188 labels none class P3
STEP draw-15 w 0.02 E -1127.241694731724 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236296371901 labels none class P3
STEP draw-15 w 0.01 E -1127.241742310138 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236239219773 labels none class P3
STEP draw-15 w 0 E -1127.241790078778 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236181015276 labels none class P3
CONT END draw-15
draw-15 kept through w 0
LETTER1 draw 16
STEP draw-16 w 1 E -1138.880797480183 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239879089810 labels none class P3
STEP draw-16 w 0.5 E -1138.881519606069 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239727222081 labels none class P3
STEP draw-16 w 0.3 E -1138.881815024948 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239660846630 labels none class P3
STEP draw-16 w 0.2 E -1138.881964213786 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239626312409 labels none class P3
STEP draw-16 w 0.15 E -1138.882039186500 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239608691286 labels none class P3
STEP draw-16 w 0.1 E -1138.882114414741 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239590827102 labels none class P3
STEP draw-16 w 0.07 E -1138.882159675400 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239579989637 labels none class P3
STEP draw-16 w 0.05 E -1138.882189901065 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239572714346 labels none class P3
STEP draw-16 w 0.03 E -1138.882220168440 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239565398374 labels none class P3
STEP draw-16 w 0.02 E -1138.882235317820 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239561725016 labels none class P3
STEP draw-16 w 0.01 E -1138.882250477692 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239558041347 labels none class P3
STEP draw-16 w 0 E -1138.882265648075 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239554347320 labels none class P3
CONT END draw-16
draw-16 kept through w 0
LETTER1 draw 17
STEP draw-17 w 1 E -1135.308734832132 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239987224270 labels none class P3
STEP draw-17 w 0.5 E -1135.309596217884 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239953523651 labels none class P3
STEP draw-17 w 0.3 E -1135.309953570041 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239880238797 labels none class P3
STEP draw-17 w 0.2 E -1135.310135250358 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239809660829 labels none class P3
STEP draw-17 w 0.15 E -1135.310226874268 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239766511038 labels none class P3
STEP draw-17 w 0.1 E -1135.310319033991 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239718997385 labels none class P3
STEP draw-17 w 0.07 E -1135.310374591334 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239688607314 labels none class P3
STEP draw-17 w 0.05 E -1135.310411739947 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239667614065 labels none class P3
STEP draw-17 w 0.03 E -1135.310448977681 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239646055774 labels none class P3
STEP draw-17 w 0.02 E -1135.310467630188 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239635069414 labels none class P3
STEP draw-17 w 0.01 E -1135.310486305242 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239623947013 labels none class P3
STEP draw-17 w 0 E -1135.310505002932 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239612689928 labels none class P3
CONT END draw-17
draw-17 kept through w 0
LETTER1 draw 18
STEP draw-18 w 1 E -1136.803933438785 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237843628614 labels none class P3
STEP draw-18 w 0.5 E -1136.805351260269 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237291491577 labels none class P3
STEP draw-18 w 0.3 E -1136.805942116846 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237011048200 labels none class P3
STEP draw-18 w 0.2 E -1136.806243125380 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236854162850 labels none class P3
STEP draw-18 w 0.15 E -1136.806395086981 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236770996864 labels none class P3
STEP draw-18 w 0.1 E -1136.806548045591 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236684438403 labels none class P3
STEP draw-18 w 0.07 E -1136.806640307605 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236630792431 labels none class P3
STEP draw-18 w 0.05 E -1136.806702021198 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236594287643 labels none class P3
STEP draw-18 w 0.03 E -1136.806763900822 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236557173857 labels none class P3
STEP draw-18 w 0.02 E -1136.806794903321 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236538384077 labels none class P3
STEP draw-18 w 0.01 E -1136.806825947840 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236519436576 labels none class P3
STEP draw-18 w 0 E -1136.806857034554 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236500329472 labels none class P3
CONT END draw-18
draw-18 kept through w 0
LETTER1 draw 19
STEP draw-19 w 1 E -1129.854281182391 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239050435112 labels none class P3
STEP draw-19 w 0.5 E -1129.855060444667 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238831346048 labels none class P3
STEP draw-19 w 0.3 E -1129.855382976321 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238719017277 labels none class P3
STEP draw-19 w 0.2 E -1129.855546762717 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238655880878 labels none class P3
STEP draw-19 w 0.15 E -1129.855629310735 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238622342729 labels none class P3
STEP draw-19 w 0.1 E -1129.855712305271 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238587396265 labels none class P3
STEP draw-19 w 0.07 E -1129.855762319541 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238565721154 labels none class P3
STEP draw-19 w 0.05 E -1129.855795754090 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238550966047 labels none class P3
STEP draw-19 w 0.03 E -1129.855829262602 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238535960961 labels none class P3
STEP draw-19 w 0.02 E -1129.855846044758 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238528363053 labels none class P3
STEP draw-19 w 0.01 E -1129.855862845602 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238520700692 labels none class P3
STEP draw-19 w 0 E -1129.855879665200 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238512973213 labels none class P3
CONT END draw-19
draw-19 kept through w 0
LETTER1 draw 20
STEP draw-20 w 1 E -1135.768391714401 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239505513418 labels none class P3
STEP draw-20 w 0.5 E -1135.769743177771 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239517613460 labels none class P3
STEP draw-20 w 0.3 E -1135.770322718778 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239523052238 labels none class P3
STEP draw-20 w 0.2 E -1135.770622271037 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239525922119 labels none class P3
STEP draw-20 w 0.15 E -1135.770774688227 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239527390114 labels none class P3
STEP draw-20 w 0.1 E -1135.770928949778 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239528857313 labels none class P3
STEP draw-20 w 0.07 E -1135.771022419995 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239529680579 labels none class P3
STEP draw-20 w 0.05 E -1135.771085123413 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239530017020 labels none class P3
STEP draw-20 w 0.03 E -1135.771148144257 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239515889480 labels none class P3
STEP draw-20 w 0.02 E -1135.771179775218 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239484509037 labels none class P3
STEP draw-20 w 0.01 E -1135.771211487356 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239451807009 labels none class P3
STEP draw-20 w 0 E -1135.771243281297 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239418605259 labels none class P3
CONT END draw-20
draw-20 kept through w 0
LETTER1 draw 21
STEP draw-21 w 1 E -1131.370184307629 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031719321 labels none class P3
STEP draw-21 w 0.5 E -1131.371047963595 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031951973 labels none class P3
STEP draw-21 w 0.3 E -1131.371403991312 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031902882 labels none class P3
STEP draw-21 w 0.2 E -1131.371584442500 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031839232 labels none class P3
STEP draw-21 w 0.15 E -1131.371675298617 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031796409 labels none class P3
STEP draw-21 w 0.1 E -1131.371766583617 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031745720 labels none class P3
STEP draw-21 w 0.07 E -1131.371821563232 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031711352 labels none class P3
STEP draw-21 w 0.05 E -1131.371858304133 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031686730 labels none class P3
STEP draw-21 w 0.03 E -1131.371895115808 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031660705 labels none class P3
STEP draw-21 w 0.02 E -1131.371913548324 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031647157 labels none class P3
STEP draw-21 w 0.01 E -1131.371931998702 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031633245 labels none class P3
STEP draw-21 w 0 E -1131.371950466997 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238031618967 labels none class P3
CONT END draw-21
draw-21 kept through w 0
LETTER1 draw 22
STEP draw-22 w 1 E -1129.870568355420 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238743447288 labels none class P3
STEP draw-22 w 0.5 E -1129.870875419293 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238609616507 labels none class P3
STEP draw-22 w 0.3 E -1129.870999533106 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238553113794 labels none class P3
STEP draw-22 w 0.2 E -1129.871061873214 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238524181815 labels none class P3
STEP draw-22 w 0.15 E -1129.871093114880 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238509540469 labels none class P3
STEP draw-22 w 0.1 E -1129.871124404602 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238494780164 labels none class P3
STEP draw-22 w 0.07 E -1129.871143201602 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238485866225 labels none class P3
STEP draw-22 w 0.05 E -1129.871155742620 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238479899322 labels none class P3
STEP draw-22 w 0.03 E -1129.871168291403 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238473912877 labels none class P3
STEP draw-22 w 0.02 E -1129.871174568712 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238470912294 labels none class P3
STEP draw-22 w 0.01 E -1129.871180847968 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238467906786 labels none class P3
STEP draw-22 w 0 E -1129.871187129173 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238464896340 labels none class P3
CONT END draw-22
draw-22 kept through w 0
LETTER1 draw 23
STEP draw-23 w 1 E -1138.888200688092 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237574146883 labels none class P3
STEP draw-23 w 0.5 E -1138.889067269793 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237353845190 labels none class P3
STEP draw-23 w 0.3 E -1138.889423894272 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237249453578 labels none class P3
STEP draw-23 w 0.2 E -1138.889604500409 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237192951009 labels none class P3
STEP draw-23 w 0.15 E -1138.889695395469 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237163512492 labels none class P3
STEP draw-23 w 0.1 E -1138.889786692611 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237133235823 labels none class P3
STEP draw-23 w 0.07 E -1138.889841666283 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237114652048 labels none class P3
STEP draw-23 w 0.05 E -1138.889878397588 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237102083638 labels none class P3
STEP draw-23 w 0.03 E -1138.889915195090 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237089368865 labels none class P3
STEP draw-23 w 0.02 E -1138.889933618785 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237082955778 labels none class P3
STEP draw-23 w 0.01 E -1138.889952059174 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237076505115 labels none class P3
STEP draw-23 w 0 E -1138.889970516306 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237070016541 labels none class P3
CONT END draw-23
draw-23 kept through w 0
LETTER1 draw 24
STEP draw-24 w 1 E -1131.251768964498 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238163493248 labels none class P3
STEP draw-24 w 0.5 E -1131.252787408591 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237634703336 labels none class P3
STEP draw-24 w 0.3 E -1131.253207467388 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237393598817 labels none class P3
STEP draw-24 w 0.2 E -1131.253420409452 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237265644085 labels none class P3
STEP draw-24 w 0.15 E -1131.253527632314 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237199674258 labels none class P3
STEP draw-24 w 0.1 E -1131.253635365885 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237132316339 labels none class P3
STEP draw-24 w 0.07 E -1131.253700254218 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237091215495 labels none class P3
STEP draw-24 w 0.05 E -1131.253743617516 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237063522452 labels none class P3
STEP draw-24 w 0.03 E -1131.253787064911 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237035591603 labels none class P3
STEP draw-24 w 0.02 E -1131.253808820298 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237021535955 labels none class P3
STEP draw-24 w 0.01 E -1131.253830596894 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237007419591 labels none class P3
STEP draw-24 w 0 E -1131.253852394761 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236993242079 labels none class P3
CONT END draw-24
draw-24 kept through w 0
LETTER1 draw 25
STEP draw-25 w 1 E -1129.810269150499 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237593633205 labels none class P3
STEP draw-25 w 0.5 E -1129.811908745246 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237040556225 labels none class P3
STEP draw-25 w 0.3 E -1129.812602369101 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236692801998 labels none class P3
STEP draw-25 w 0.2 E -1129.812958473397 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236485551784 labels none class P3
STEP draw-25 w 0.15 E -1129.813139008981 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236372870672 labels none class P3
STEP draw-25 w 0.1 E -1129.813321268137 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236253803564 labels none class P3
STEP draw-25 w 0.07 E -1129.813431473556 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236179168778 labels none class P3
STEP draw-25 w 0.05 E -1129.813505305539 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236128034725 labels none class P3
STEP draw-25 w 0.03 E -1129.813579431274 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236075770113 labels none class P3
STEP draw-25 w 0.02 E -1129.813616605503 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236049205723 labels none class P3
STEP draw-25 w 0.01 E -1129.813653854627 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236022348740 labels none class P3
STEP draw-25 w 0 E -1129.813691179144 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235995195631 labels none class P3
CONT END draw-25
draw-25 kept through w 0
LETTER1 draw 26
STEP draw-26 w 1 E -1129.823249217509 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238153460570 labels none class P3
STEP draw-26 w 0.5 E -1129.823744016771 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238053872839 labels none class P3
STEP draw-26 w 0.3 E -1129.823944925499 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237950925507 labels none class P3
STEP draw-26 w 0.2 E -1129.824046041848 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237896979803 labels none class P3
STEP draw-26 w 0.15 E -1129.824096767978 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237869546793 labels none class P3
STEP draw-26 w 0.1 E -1129.824147607036 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237841826475 labels none class P3
STEP draw-26 w 0.07 E -1129.824178164980 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237825059798 labels none class P3
STEP draw-26 w 0.05 E -1129.824198559752 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237813826720 labels none class P3
STEP draw-26 w 0.03 E -1129.824218972827 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237802549702 labels none class P3
STEP draw-26 w 0.02 E -1129.824229186243 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237796894778 labels none class P3
STEP draw-26 w 0.01 E -1129.824239404253 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237791228937 labels none class P3
STEP draw-26 w 0 E -1129.824249626862 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237785552194 labels none class P3
CONT END draw-26
draw-26 kept through w 0
LETTER1 draw 27
STEP draw-27 w 1 E -1134.891467329642 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237623986348 labels none class P3
STEP draw-27 w 0.5 E -1134.892615506247 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237630615221 labels none class P3
STEP draw-27 w 0.3 E -1134.893089136890 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237632995063 labels none class P3
STEP draw-27 w 0.2 E -1134.893329234892 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237634086877 labels none class P3
STEP draw-27 w 0.15 E -1134.893450129141 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237634601726 labels none class P3
STEP draw-27 w 0.1 E -1134.893571596672 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237635092793 labels none class P3
STEP draw-27 w 0.07 E -1134.893644755498 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237635374928 labels none class P3
STEP draw-27 w 0.05 E -1134.893693645031 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237635557426 labels none class P3
STEP draw-27 w 0.03 E -1134.893742628730 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237635735221 labels none class P3
STEP draw-27 w 0.02 E -1134.893767156047 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237635822291 labels none class P3
STEP draw-27 w 0.01 E -1134.893791707095 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237635908107 labels none class P3
STEP draw-27 w 0 E -1134.893816281937 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237635992642 labels none class P3
CONT END draw-27
draw-27 kept through w 0
LETTER1 draw 28
STEP draw-28 w 1 E -1143.583402513491 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240144701464 labels none class P3
STEP draw-28 w 0.5 E -1143.583928295810 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240150051387 labels none class P3
STEP draw-28 w 0.3 E -1143.584142188987 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240152232651 labels none class P3
STEP draw-28 w 0.2 E -1143.584249932936 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240153330444 labels none class P3
STEP draw-28 w 0.15 E -1143.584304007742 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240153880818 labels none class P3
STEP draw-28 w 0.1 E -1143.584358219136 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240154432025 labels none class P3
STEP draw-28 w 0.07 E -1143.584390811968 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240154763092 labels none class P3
STEP draw-28 w 0.05 E -1143.584412568162 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240154983926 labels none class P3
STEP draw-28 w 0.03 E -1143.584434346546 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240155204846 labels none class P3
STEP draw-28 w 0.02 E -1143.584445244080 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240155315335 labels none class P3
STEP draw-28 w 0.01 E -1143.584456147188 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240155425841 labels none class P3
STEP draw-28 w 0 E -1143.584467055878 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240155536363 labels none class P3
CONT END draw-28
draw-28 kept through w 0
LETTER1 draw 29
STEP draw-29 w 1 E -1132.557832493697 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237689339696 labels none class P3
STEP draw-29 w 0.5 E -1132.559590846190 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237119951132 labels none class P3
STEP draw-29 w 0.3 E -1132.560333626870 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236801043299 labels none class P3
STEP draw-29 w 0.2 E -1132.560714646787 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236617145843 labels none class P3
STEP draw-29 w 0.15 E -1132.560907720359 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236518408796 labels none class P3
STEP draw-29 w 0.1 E -1132.561102568769 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236414837750 labels none class P3
STEP draw-29 w 0.07 E -1132.561220351528 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236350266547 labels none class P3
STEP draw-29 w 0.05 E -1132.561299244688 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236306169542 labels none class P3
STEP draw-29 w 0.03 E -1132.561378439113 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236261210381 labels none class P3
STEP draw-29 w 0.02 E -1132.561418150452 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236238401178 labels none class P3
STEP draw-29 w 0.01 E -1132.561457938501 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236215368741 labels none class P3
STEP draw-29 w 0 E -1132.561497803735 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236192110378 labels none class P3
CONT END draw-29
draw-29 kept through w 0
LETTER1 draw 30
STEP draw-30 w 1 E -1131.404961240987 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238730200371 labels none class P3
STEP draw-30 w 0.5 E -1131.405815763355 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238723791582 labels none class P3
STEP draw-30 w 0.3 E -1131.406166364905 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238701155373 labels none class P3
STEP draw-30 w 0.2 E -1131.406343658835 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238664761615 labels none class P3
STEP draw-30 w 0.15 E -1131.406432817029 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238634746221 labels none class P3
STEP draw-30 w 0.1 E -1131.406522321173 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238597591758 labels none class P3
STEP draw-30 w 0.07 E -1131.406576191355 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238572688031 labels none class P3
STEP draw-30 w 0.05 E -1131.406612175217 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238555242153 labels none class P3
STEP draw-30 w 0.03 E -1131.406648215706 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238537230836 labels none class P3
STEP draw-30 w 0.02 E -1131.406666257268 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238528037261 labels none class P3
STEP draw-30 w 0.01 E -1131.406684313085 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238518729412 labels none class P3
STEP draw-30 w 0 E -1131.406702383191 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238509314501 labels none class P3
CONT END draw-30
draw-30 kept through w 0
LETTER1 draw 31
STEP draw-31 w 1 E -1126.707391916137 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237783980131 labels none class P3
STEP draw-31 w 0.5 E -1126.708071395306 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237595022474 labels none class P3
STEP draw-31 w 0.3 E -1126.708348728962 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237504773163 labels none class P3
STEP draw-31 w 0.2 E -1126.708488636380 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237455760691 labels none class P3
STEP draw-31 w 0.15 E -1126.708558906404 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237430191212 labels none class P3
STEP draw-31 w 0.1 E -1126.708629389728 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237403877039 labels none class P3
STEP draw-31 w 0.07 E -1126.708671782874 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237387719786 labels none class P3
STEP draw-31 w 0.05 E -1126.708700088202 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237376791007 labels none class P3
STEP draw-31 w 0.03 E -1126.708728428253 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237365734372 labels none class P3
STEP draw-31 w 0.02 E -1126.708742611338 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237360157565 labels none class P3
STEP draw-31 w 0.01 E -1126.708756803151 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237354548140 labels none class P3
STEP draw-31 w 0 E -1126.708771003705 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237348905881 labels none class P3
CONT END draw-31
draw-31 kept through w 0
LETTER1 draw 32
STEP draw-32 w 1 E -1132.752734682900 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238990576587 labels none class P3
STEP draw-32 w 0.5 E -1132.753235147017 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238895417693 labels none class P3
STEP draw-32 w 0.3 E -1132.753438605046 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238855304675 labels none class P3
STEP draw-32 w 0.2 E -1132.753541062512 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238834774913 labels none class P3
STEP draw-32 w 0.15 E -1132.753592476508 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238824387581 labels none class P3
STEP draw-32 w 0.1 E -1132.753644015247 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238813916949 labels none class P3
STEP draw-32 w 0.07 E -1132.753674998757 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238807594048 labels none class P3
STEP draw-32 w 0.05 E -1132.753695679669 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238803361721 labels none class P3
STEP draw-32 w 0.03 E -1132.753716380842 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238799115646 labels none class P3
STEP draw-32 w 0.02 E -1132.753726739046 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238796987426 labels none class P3
STEP draw-32 w 0.01 E -1132.753737102339 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238794855736 labels none class P3
STEP draw-32 w 0 E -1132.753747470728 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238792720564 labels none class P3
CONT END draw-32
draw-32 kept through w 0
LETTER1 draw 33
STEP draw-33 w 1 E -1133.610463920828 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239373185382 labels none class P3
STEP draw-33 w 0.5 E -1133.610646157118 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239371035489 labels none class P3
STEP draw-33 w 0.3 E -1133.610719489079 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239370080307 labels none class P3
STEP draw-33 w 0.2 E -1133.610756250229 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239369580098 labels none class P3
STEP draw-33 w 0.15 E -1133.610774654756 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239369324069 labels none class P3
STEP draw-33 w 0.1 E -1133.610793075314 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239369063982 labels none class P3
STEP draw-33 w 0.07 E -1133.610804135362 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239368905948 labels none class P3
STEP draw-33 w 0.05 E -1133.610811511948 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239368799754 labels none class P3
STEP draw-33 w 0.03 E -1133.610818891113 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239368692884 labels none class P3
STEP draw-33 w 0.02 E -1133.610822581664 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239368639193 labels none class P3
STEP draw-33 w 0.01 E -1133.610826272861 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239368585331 labels none class P3
STEP draw-33 w 0 E -1133.610829964705 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239368531298 labels none class P3
CONT END draw-33
draw-33 kept through w 0
LETTER1 draw 34
STEP draw-34 w 1 E -1133.529376839026 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238492533113 labels none class P3
STEP draw-34 w 0.5 E -1133.530858340002 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237915429274 labels none class P3
STEP draw-34 w 0.3 E -1133.531476853336 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237632194748 labels none class P3
STEP draw-34 w 0.2 E -1133.531792242031 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237476030144 labels none class P3
STEP draw-34 w 0.15 E -1133.531951542941 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237393818021 labels none class P3
STEP draw-34 w 0.1 E -1133.532111945135 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237308632558 labels none class P3
STEP draw-34 w 0.07 E -1133.532208724943 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237256018503 labels none class P3
STEP draw-34 w 0.05 E -1133.532273472450 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237220290486 labels none class P3
STEP draw-34 w 0.03 E -1133.532338403940 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237184025651 labels none class P3
STEP draw-34 w 0.02 E -1133.532370939187 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237165687700 labels none class P3
STEP draw-34 w 0.01 E -1133.532403521046 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237147210413 labels none class P3
STEP draw-34 w 0 E -1133.532436149725 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237128592014 labels none class P3
CONT END draw-34
draw-34 kept through w 0
LETTER1 draw 35
STEP draw-35 w 1 E -1137.685388355806 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239321154999 labels none class P3
STEP draw-35 w 0.5 E -1137.686219625023 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239140400422 labels none class P3
STEP draw-35 w 0.3 E -1137.686561497324 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239056136619 labels none class P3
STEP draw-35 w 0.2 E -1137.686734576499 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239010798787 labels none class P3
STEP draw-35 w 0.15 E -1137.686821668278 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238987238403 labels none class P3
STEP draw-35 w 0.1 E -1137.686909134753 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238963044925 labels none class P3
STEP draw-35 w 0.07 E -1137.686961796602 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238948211941 labels none class P3
STEP draw-35 w 0.05 E -1137.686996981009 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238938186871 labels none class P3
STEP draw-35 w 0.03 E -1137.687032227012 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238928050123 labels none class P3
STEP draw-35 w 0.02 E -1137.687049873218 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238922939171 labels none class P3
STEP draw-35 w 0.01 E -1137.687067534952 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238917799452 labels none class P3
STEP draw-35 w 0 E -1137.687085212255 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238912630677 labels none class P3
CONT END draw-35
draw-35 kept through w 0
LETTER1 draw 36
STEP draw-36 w 1 E -1136.690483692427 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237946149144 labels none class P3
STEP draw-36 w 0.5 E -1136.691720476603 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237953728601 labels none class P3
STEP draw-36 w 0.3 E -1136.692241299532 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237957016433 labels none class P3
STEP draw-36 w 0.2 E -1136.692508012165 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237958724402 labels none class P3
STEP draw-36 w 0.15 E -1136.692643034989 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237959595582 labels none class P3
STEP draw-36 w 0.1 E -1136.692779206638 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237960478709 labels none class P3
STEP draw-36 w 0.07 E -1136.692861473476 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237961014475 labels none class P3
STEP draw-36 w 0.05 E -1136.692916557086 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237961374157 labels none class P3
STEP draw-36 w 0.03 E -1136.692971834304 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237961735871 labels none class P3
STEP draw-36 w 0.02 E -1136.692999546164 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237961917497 labels none class P3
STEP draw-36 w 0.01 E -1136.693027307205 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237962099641 labels none class P3
STEP draw-36 w 0 E -1136.693055117694 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237962282305 labels none class P3
CONT END draw-36
draw-36 kept through w 0
LETTER1 draw 37
STEP draw-37 w 1 E -1138.172557481092 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238394471451 labels none class P3
STEP draw-37 w 0.5 E -1138.174916838474 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237041125700 labels none class P3
STEP draw-37 w 0.3 E -1138.175968698065 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.236192511265 labels none class P3
STEP draw-37 w 0.2 E -1138.176524613685 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235652671553 labels none class P3
STEP draw-37 w 0.15 E -1138.176811141639 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235343732307 labels none class P3
STEP draw-37 w 0.1 E -1138.177103884625 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.235003234584 labels none class P3
STEP draw-37 w 0.07 E -1138.177282691618 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234781604955 labels none class P3
STEP draw-37 w 0.05 E -1138.177403275783 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234625808107 labels none class P3
STEP draw-37 w 0.03 E -1138.177525001126 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234463049122 labels none class P3
STEP draw-37 w 0.02 E -1138.177586302325 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234378903834 labels none class P3
STEP draw-37 w 0.01 E -1138.177647901748 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234292825871 labels none class P3
STEP draw-37 w 0 E -1138.177709803942 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.234204744438 labels none class P3
CONT END draw-37
draw-37 kept through w 0
LETTER1 draw 38
STEP draw-38 w 1 E -1133.538923571571 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239414230333 labels none class P3
STEP draw-38 w 0.5 E -1133.539907816939 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239416642652 labels none class P3
STEP draw-38 w 0.3 E -1133.540314545404 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239416932070 labels none class P3
STEP draw-38 w 0.2 E -1133.540520928839 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239416809576 labels none class P3
STEP draw-38 w 0.15 E -1133.540624903259 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239416657114 labels none class P3
STEP draw-38 w 0.1 E -1133.540729410750 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239416430806 labels none class P3
STEP draw-38 w 0.07 E -1133.540792374758 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239416254547 labels none class P3
STEP draw-38 w 0.05 E -1133.540834460088 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239416118312 labels none class P3
STEP draw-38 w 0.03 E -1133.540876633559 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239415965917 labels none class P3
STEP draw-38 w 0.02 E -1133.540897753532 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239415883317 labels none class P3
STEP draw-38 w 0.01 E -1133.540918895762 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239415796254 labels none class P3
STEP draw-38 w 0 E -1133.540940060326 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239415704574 labels none class P3
CONT END draw-38
draw-38 kept through w 0
LETTER1 draw 39
STEP draw-39 w 1 E -1131.630605588910 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238809842578 labels none class P3
STEP draw-39 w 0.5 E -1131.631196167958 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238708093514 labels none class P3
STEP draw-39 w 0.3 E -1131.631438539517 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238652355959 labels none class P3
STEP draw-39 w 0.2 E -1131.631561129303 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238617171637 labels none class P3
STEP draw-39 w 0.15 E -1131.631622785802 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238596885447 labels none class P3
STEP draw-39 w 0.1 E -1131.631684687600 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238574400380 labels none class P3
STEP draw-39 w 0.07 E -1131.631721947779 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238559727425 labels none class P3
STEP draw-39 w 0.05 E -1131.631746837966 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238549415206 labels none class P3
STEP draw-39 w 0.03 E -1131.631771768458 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238538659918 labels none class P3
STEP draw-39 w 0.02 E -1131.631784248886 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238533111622 labels none class P3
STEP draw-39 w 0.01 E -1131.631796739473 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238527447415 labels none class P3
STEP draw-39 w 0 E -1131.631809240245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238521665867 labels none class P3
CONT END draw-39
draw-39 kept through w 0
LETTER1 draw 40
STEP draw-40 w 1 E -1135.330191530287 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238437464814 labels none class P3
STEP draw-40 w 0.5 E -1135.330656234145 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238438386918 labels none class P3
STEP draw-40 w 0.3 E -1135.330844775647 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238438406944 labels none class P3
STEP draw-40 w 0.2 E -1135.330939635062 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238438308091 labels none class P3
STEP draw-40 w 0.15 E -1135.330987214075 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238438226017 labels none class P3
STEP draw-40 w 0.1 E -1135.331034893459 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238438119657 labels none class P3
STEP draw-40 w 0.07 E -1135.331063549532 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238438043296 labels none class P3
STEP draw-40 w 0.05 E -1135.331082673849 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238437986855 labels none class P3
STEP draw-40 w 0.03 E -1135.331101814431 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238437925801 labels none class P3
STEP draw-40 w 0.02 E -1135.331111390833 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238437893493 labels none class P3
STEP draw-40 w 0.01 E -1135.331120971317 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238437859970 labels none class P3
STEP draw-40 w 0 E -1135.331130555887 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238437825208 labels none class P3
CONT END draw-40
draw-40 kept through w 0
LETTER1 draw 41
STEP draw-41 w 1 E -1133.597562115443 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239450912592 labels none class P3
STEP draw-41 w 0.5 E -1133.598376961968 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239457914582 labels none class P3
STEP draw-41 w 0.3 E -1133.598715112069 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239460870294 labels none class P3
STEP draw-41 w 0.2 E -1133.598887049130 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239462379034 labels none class P3
STEP draw-41 w 0.15 E -1133.598973763629 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239463139666 labels none class P3
STEP draw-41 w 0.1 E -1133.599060987810 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239463903269 labels none class P3
STEP draw-41 w 0.07 E -1133.599113570974 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239464362251 labels none class P3
STEP draw-41 w 0.05 E -1133.599148731339 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239464668311 labels none class P3
STEP draw-41 w 0.03 E -1133.599183976396 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239464974228 labels none class P3
STEP draw-41 w 0.02 E -1133.599201630889 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239465127068 labels none class P3
STEP draw-41 w 0.01 E -1133.599219306800 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239465279788 labels none class P3
STEP draw-41 w 0 E -1133.599237004214 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239465432355 labels none class P3
CONT END draw-41
draw-41 kept through w 0
LETTER1 draw 42
STEP draw-42 w 1 E -1128.396308026991 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239411170610 labels none class P3
STEP draw-42 w 0.5 E -1128.397563490175 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239129145349 labels none class P3
STEP draw-42 w 0.3 E -1128.398088434894 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238817400657 labels none class P3
STEP draw-42 w 0.2 E -1128.398356350767 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238644266210 labels none class P3
STEP draw-42 w 0.15 E -1128.398491742475 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238552948146 labels none class P3
STEP draw-42 w 0.1 E -1128.398628120204 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238458259357 labels none class P3
STEP draw-42 w 0.07 E -1128.398710430026 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238399757403 labels none class P3
STEP draw-42 w 0.05 E -1128.398765507845 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238360028168 labels none class P3
STEP draw-42 w 0.03 E -1128.398820751233 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238319702188 labels none class P3
STEP draw-42 w 0.02 E -1128.398848435530 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238299311414 labels none class P3
STEP draw-42 w 0.01 E -1128.398876161841 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238278766588 labels none class P3
STEP draw-42 w 0 E -1128.398903930376 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238258066022 labels none class P3
CONT END draw-42
draw-42 kept through w 0
LETTER1 draw 43
STEP draw-43 w 1 E -1130.119292587771 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239695889975 labels none class P3
STEP draw-43 w 0.5 E -1130.120517886729 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239703978712 labels none class P3
STEP draw-43 w 0.3 E -1130.121026902222 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239707321436 labels none class P3
STEP draw-43 w 0.2 E -1130.121285840597 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239709010698 labels none class P3
STEP draw-43 w 0.15 E -1130.121416465203 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239709858508 labels none class P3
STEP draw-43 w 0.1 E -1130.121547879568 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239710707628 labels none class P3
STEP draw-43 w 0.07 E -1130.121627113603 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239711217379 labels none class P3
STEP draw-43 w 0.05 E -1130.121680098967 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239711557188 labels none class P3
STEP draw-43 w 0.03 E -1130.121733215663 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239711896879 labels none class P3
STEP draw-43 w 0.02 E -1130.121759823586 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239712066650 labels none class P3
STEP draw-43 w 0.01 E -1130.121786464732 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239712236354 labels none class P3
STEP draw-43 w 0 E -1130.121813139236 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239712405975 labels none class P3
CONT END draw-43
draw-43 kept through w 0
LETTER1 draw 44
STEP draw-44 w 1 E -1133.968242420648 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238920269908 labels none class P3
STEP draw-44 w 0.5 E -1133.969061822239 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238462775887 labels none class P3
STEP draw-44 w 0.3 E -1133.969397896667 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238261272457 labels none class P3
STEP draw-44 w 0.2 E -1133.969567814088 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238156068492 labels none class P3
STEP draw-44 w 0.15 E -1133.969653254493 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238102292261 labels none class P3
STEP draw-44 w 0.1 E -1133.969739020629 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238047708229 labels none class P3
STEP draw-44 w 0.07 E -1133.969790638130 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238014561953 labels none class P3
STEP draw-44 w 0.05 E -1133.969825116031 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237992296826 labels none class P3
STEP draw-44 w 0.03 E -1133.969859647191 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237969896082 labels none class P3
STEP draw-44 w 0.02 E -1133.969876932816 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237958644439 labels none class P3
STEP draw-44 w 0.01 E -1133.969894231843 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237947358391 labels none class P3
STEP draw-44 w 0 E -1133.969911544302 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237936037768 labels none class P3
CONT END draw-44
draw-44 kept through w 0
LETTER1 draw 45
STEP draw-45 w 1 E -1134.997162642842 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238455582522 labels none class P3
STEP draw-45 w 0.5 E -1134.997493882195 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238455468831 labels none class P3
STEP draw-45 w 0.3 E -1134.997627763444 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238455156724 labels none class P3
STEP draw-45 w 0.2 E -1134.997695008237 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238454924546 labels none class P3
STEP draw-45 w 0.15 E -1134.997728707499 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238454786644 labels none class P3
STEP draw-45 w 0.1 E -1134.997762458324 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238454632969 labels none class P3
STEP draw-45 w 0.07 E -1134.997782733670 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238454532772 labels none class P3
STEP draw-45 w 0.05 E -1134.997796260955 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238454462502 labels none class P3
STEP draw-45 w 0.03 E -1134.997809796566 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238454389369 labels none class P3
STEP draw-45 w 0.02 E -1134.997816567500 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238454351707 labels none class P3
STEP draw-45 w 0.01 E -1134.997823340522 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238454313300 labels none class P3
STEP draw-45 w 0 E -1134.997830115633 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238454274140 labels none class P3
CONT END draw-45
draw-45 kept through w 0
LETTER1 draw 46
STEP draw-46 w 1 E -1134.658771682509 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238914047984 labels none class P3
STEP draw-46 w 0.5 E -1134.659444258527 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238694836720 labels none class P3
STEP draw-46 w 0.3 E -1134.659719189327 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238590593557 labels none class P3
STEP draw-46 w 0.2 E -1134.659857983144 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238535124102 labels none class P3
STEP draw-46 w 0.15 E -1134.659927719690 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238506537410 labels none class P3
STEP draw-46 w 0.1 E -1134.659997685634 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238477372879 labels none class P3
STEP draw-46 w 0.07 E -1134.660039776260 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238459593083 labels none class P3
STEP draw-46 w 0.05 E -1134.660067883259 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238447621456 labels none class P3
STEP draw-46 w 0.03 E -1134.660096027699 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238435554297 labels none class P3
STEP draw-46 w 0.02 E -1134.660110114005 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238429484672 labels none class P3
STEP draw-46 w 0.01 E -1134.660124209729 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238423390896 labels none class P3
STEP draw-46 w 0 E -1134.660138314887 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238417272875 labels none class P3
CONT END draw-46
draw-46 kept through w 0
LETTER1 draw 47
STEP draw-47 w 1 E -1138.211443076882 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239880416223 labels none class P3
STEP draw-47 w 0.5 E -1138.212104025944 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239883661831 labels none class P3
STEP draw-47 w 0.3 E -1138.212373688464 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239884333539 labels none class P3
STEP draw-47 w 0.2 E -1138.212509701281 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239884412594 labels none class P3
STEP draw-47 w 0.15 E -1138.212578008831 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239884362290 labels none class P3
STEP draw-47 w 0.1 E -1138.212646519400 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239884237952 labels none class P3
STEP draw-47 w 0.07 E -1138.212687723905 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239884122227 labels none class P3
STEP draw-47 w 0.05 E -1138.212715234710 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239884025837 labels none class P3
STEP draw-47 w 0.03 E -1138.212742778554 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239883912707 labels none class P3
STEP draw-47 w 0.02 E -1138.212756562900 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239883849467 labels none class P3
STEP draw-47 w 0.01 E -1138.212770355549 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239883781552 labels none class P3
STEP draw-47 w 0 E -1138.212784156514 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239883708780 labels none class P3
CONT END draw-47
draw-47 kept through w 0
LETTER1 draw 48
STEP draw-48 w 1 E -1138.639617950915 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240337215567 labels none class P3
STEP draw-48 w 0.5 E -1138.640726968438 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239788780490 labels none class P3
STEP draw-48 w 0.3 E -1138.641186166732 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239536749625 labels none class P3
STEP draw-48 w 0.2 E -1138.641419381550 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239402365398 labels none class P3
STEP draw-48 w 0.15 E -1138.641536926647 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239332894757 labels none class P3
STEP draw-48 w 0.1 E -1138.641655110513 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239261825755 labels none class P3
STEP draw-48 w 0.07 E -1138.641726331847 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239218390679 labels none class P3
STEP draw-48 w 0.05 E -1138.641773943772 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239189094398 labels none class P3
STEP draw-48 w 0.03 E -1138.641821661350 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239159521319 labels none class P3
STEP draw-48 w 0.02 E -1138.641845559983 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239144629566 labels none class P3
STEP draw-48 w 0.01 E -1138.641869485298 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239129666905 labels none class P3
STEP draw-48 w 0 E -1138.641893437387 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.239114632751 labels none class P3
CONT END draw-48
draw-48 kept through w 0
LETTER1 draw 49
STEP draw-49 w 1 E -1125.470724202791 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.238207873274 labels none class P3
STEP draw-49 w 0.5 E -1125.471111152951 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237989239180 labels none class P3
STEP draw-49 w 0.3 E -1125.471268385121 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237890790316 labels none class P3
STEP draw-49 w 0.2 E -1125.471347548370 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237839580401 labels none class P3
STEP draw-49 w 0.15 E -1125.471387269306 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237813486771 labels none class P3
STEP draw-49 w 0.1 E -1125.471427084105 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237787067358 labels none class P3
STEP draw-49 w 0.07 E -1125.471451018352 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237771058927 labels none class P3
STEP draw-49 w 0.05 E -1125.471466993522 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237760321110 labels none class P3
STEP draw-49 w 0.03 E -1125.471482983954 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237749530724 labels none class P3
STEP draw-49 w 0.02 E -1125.471490984908 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237744115774 labels none class P3
STEP draw-49 w 0.01 E -1125.471498989696 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237738687627 labels none class P3
STEP draw-49 w 0 E -1125.471506998324 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.237733246263 labels none class P3
CONT END draw-49
draw-49 kept through w 0
LETTER2
STEP replay-0.94 w 1 E -1132.724067731618 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240851756259 labels none class P3
STEP replay-0.94 w 0.5 E -1132.724802881336 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240461417666 labels none class P3
STEP replay-0.94 w 0.3 E -1132.725103339849 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240292649415 labels none class P3
STEP replay-0.94 w 0.2 E -1132.725255004354 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240205274850 labels none class P3
STEP replay-0.94 w 0.15 E -1132.725331202890 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240160805324 labels none class P3
STEP replay-0.94 w 0.1 E -1132.725407648548 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240115800375 labels none class P3
STEP replay-0.94 w 0.07 E -1132.725453635494 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240088535916 labels none class P3
STEP replay-0.94 w 0.05 E -1132.725484343573 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240070249188 labels none class P3
STEP replay-0.94 w 0.03 E -1132.725515091915 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240051873286 labels none class P3
STEP replay-0.94 w 0.02 E -1132.725530481231 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240042651669 labels none class P3
STEP replay-0.94 w 0.01 E -1132.725545880668 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240033407485 labels none class P3
STEP replay-0.94 w 0 E -1132.725561290245 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lambda1 0.240024140643 labels none class P3
CONT END replay-0.94
REPLAY MATCH
REPLAY HASH run 6dc1f4184d84e541df5c52b3d0cf999f89597e4addfc590706e13b01390f3093
REPLAY HASH replay 6dc1f4184d84e541df5c52b3d0cf999f89597e4addfc590706e13b01390f3093
DRAW REPLAY 0 MATCH
DRAW REPLAY 49 MATCH
LETTER2 PASS
LETTER3
SCORE YES
VERDICT YES
PRIOR P3 starts on these junctions HIT
PRIOR The answer is yes on the clean array HIT
PRIOR Higher tau never hurts HIT
PRIOR One relaxation agrees HIT continuation P3 single P3
PRIOR Spreads rarely matter HIT 50 of 50
WALL 336.442 s
ET 2026-11-07 15:54:22 -05:00
DONE
