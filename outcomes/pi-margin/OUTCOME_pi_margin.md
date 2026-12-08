PREDICTION_pi_margin.md
SEAL a8d545cdb1f16572cf996d245a961aad9fc9695e706a2e31b7da89bc5cea8371
SCRIPT 83236da30304fb22d7490b82faa78e02bcea3e8ac0898c0db191a3dae155bf05 bytes 47682 CR 0 LF 1252
LIBRARY 1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75
LIBRARY CHECK ALL PASS   wall 255 s
Python 3.12.10
NumPy 2.5.3
WALL 3903.899 s
RUNS 8232
BATCH MEANS J16 1.0014077071310397 T16 0.94193751759398969 J18 1.0061407158087128 T18 0.94133194173021484 J20 0.99840068909085322 T20 0.93779404646925746 Jall 1.0008767124496538 Tall 0.9389172487843237
BATCH PLACE tau 16 65 18 80 20 182 J 16 128 18 70 20 182
CLIP 671
seed margin:0 2695506042978213118
seed margin:49 13453512448525908597
XI0 -0.9795818509577779 -1.9265246440067794 0.9453463784772488
ETA0 -0.1187903212473295 0.40117308496435916 -0.49196576256579005
SCAN S16 n 50 ge 0 med 0.608984375 min 0.237890625 max 1.1652343749999998 full 0.608984375
RHO S16 tau 0.8945889599729353 n 50
RHO S16 J 0.44185655744094515 n 50
RHO S16 Ic 0.8895238575675064 n 50
SIGN S16 - ge 0 med 2.47421875 min 2.123046875 max 2.713671875 classes Right 50
SIGN S16 + ge 0 med 0.608984375 min 0.237890625 max 1.1652343749999998 classes Right 50
SCAN S18 n 50 ge 0 med 1.7656249999999998 min 0.7839843750000001 max 2.520703125 full 1.7656249999999998
RHO S18 tau 0.12754207787776786 n 50
RHO S18 J -0.10919830011070938 n 50
RHO S18 Ic -0.035198924354067712 n 50
RHO S18 side 0.80842277148803543 n 50
SIGN S18 - ge 0 med 2.3011718749999996 min 2.101953125 max 2.520703125 classes Empty 48 Other 2
SIGN S18 + ge 0 med 1.7656249999999998 min 0.7839843750000001 max 3.0527343749999996 classes Left 28 Right 22
SCAN S20 n 50 ge 0 med 1.1718749999999998 min 0.862890625 max 1.5777343750000004 full 1.1718749999999998
RHO S20 tau 0.89759658120905006 n 50
RHO S20 J 0.46304921968787516 n 50
RHO S20 Ic 0.86237695078031218 n 50
SIGN S20 - ge 37 med 3.063671875 min 2.743359375 max 3.134768858860218 classes >= pi 37 Empty 13
SIGN S20 + ge 0 med 1.1718749999999998 min 0.862890625 max 1.5777343750000004 classes Empty 50
COUNTED 50
P3 FAIL none
CONTROL FAIL S16 none
CONTROL FAIL S18 none
CONTROL FAIL S20 none
S20 LEFT none
ROW clean S16 margin 0.5800781249999999 which + control PASS minus 2.4402343749999997 first Right upper Right seq - plus 0.5800781249999999 first Right upper Right seq 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW clean S18 margin 2.257421875 which + control PASS minus 2.2894531249999996 first Empty upper Empty seq - plus 2.257421875 first Empty upper Left seq -
ROW clean S20 margin 1.1699218749999996 which + control PASS minus >= pi first - upper - seq - plus 1.1699218749999996 first Empty upper Empty seq -
WIRE 0 H(8,0) J 0.97590883476648083 tau 0.93116548037246738 H(9,0) J 0.97038724073452642 tau 0.9274977122752418 H(10,0) J 1.0161172223203296 tau 0.88789020143949904
ROW 0 S16 margin 0.506640625 which + control PASS minus 2.405859375 first Right upper Right seq - plus 0.506640625 first Right upper Right seq 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 0 S18 margin 1.402734375 which + control PASS minus 2.183984375 first Empty upper Empty seq - plus 1.402734375 first Left upper Left seq -
ROW 0 S20 margin 0.925390625 which + control PASS minus 3.099609375 first Empty upper Empty seq - plus 0.925390625 first Empty upper Empty seq -
WIRE 1 H(8,0) J 0.99621495640878555 tau 0.95581891463102953 H(9,0) J 0.96518007482116852 tau 0.88451697131861284 H(10,0) J 0.9384573836687935 tau 0.89477387948547471
ROW 1 S16 margin 0.7066406249999999 which + control PASS minus 2.512109375 first Right upper Right seq - plus 0.7066406249999999 first Right upper Right seq 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 1 S18 margin 1.093359375 which + control PASS minus 2.182421875 first Empty upper Empty seq - plus 1.093359375 first Left upper Left seq -
ROW 1 S20 margin 0.9324218750000001 which + control PASS minus 3.063671875 first Empty upper Empty seq - plus 0.9324218750000001 first Empty upper Empty seq -
WIRE 2 H(8,0) J 1.1210856001199723 tau 0.90178373309968241 H(9,0) J 0.94112927712964334 tau 0.94002871197238747 H(10,0) J 1.050048792582396 tau 0.94288716507231418
ROW 2 S16 margin 0.487890625 which + control PASS minus 2.3097656250000003 first Right upper Right seq - plus 0.487890625 first Right upper Right seq 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 2 S18 margin 1.847265625 which + control PASS minus 2.3410156249999994 first Empty upper Empty seq - plus 1.847265625 first Right upper Right seq -
ROW 2 S20 margin 1.2488281250000002 which + control PASS minus >= pi first - upper - seq - plus 1.2488281250000002 first Empty upper Empty seq -
WIRE 3 H(8,0) J 1.0251477292221032 tau 0.98129961372017749 H(9,0) J 0.91186193691425665 tau 0.92003180122800432 H(10,0) J 1.1231577466092895 tau 0.88720199729471982
ROW 3 S16 margin 0.9660156249999999 which + control PASS minus 2.5738281250000004 first Right upper Right seq - plus 0.9660156249999999 first Right upper Right seq - bal- PASS bal+ PASS
ROW 3 S18 margin 1.880859375 which + control PASS minus 2.300390625 first Empty upper Empty seq - plus 1.880859375 first Left upper Left seq -
ROW 3 S20 margin 1.115234375 which + control PASS minus 3.023046875 first Empty upper Empty seq - plus 1.115234375 first Empty upper Empty seq -
WIRE 4 H(8,0) J 0.98302052632173897 tau 0.90310688943076756 H(9,0) J 1.0077173315805343 tau 0.94377835700128387 H(10,0) J 0.99538641279253603 tau 0.98139264995206343
ROW 4 S16 margin 0.35664062499999993 which + control PASS minus 2.2316406250000003 first Right upper Right seq - plus 0.35664062499999993 first Right upper Right seq 0.4:Right 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ FAIL
ROW 4 S18 margin 1.316015625 which + control PASS minus 2.3191406249999997 first Empty upper Empty seq - plus 1.316015625 first Right upper Right seq -
ROW 4 S20 margin 1.507421875 which + control PASS minus >= pi first - upper - seq - plus 1.507421875 first Empty upper Empty seq -
WIRE 5 H(8,0) J 1.0608605484353999 tau 0.89130615419142256 H(9,0) J 0.9672270433853154 tau 0.866274241392616 H(10,0) J 0.96581579627559433 tau 0.9566183896244479
ROW 5 S16 margin 0.472265625 which + control PASS minus 2.3660156249999997 first Right upper Right seq - plus 0.472265625 first Right upper Right seq 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 5 S18 margin 1.8074218749999997 which + control PASS minus 2.101953125 first Empty upper Empty seq - plus 1.8074218749999997 first Right upper Right seq -
ROW 5 S20 margin 1.138671875 which + control PASS minus 2.743359375 first Empty upper Empty seq - plus 1.138671875 first Empty upper Empty seq -
WIRE 6 H(8,0) J 0.9862623571083734 tau 0.94016100405958747 H(9,0) J 1.0035666617727155 tau 0.954010052878004 H(10,0) J 1.0123777029952614 tau 0.94846894919055391
ROW 6 S16 margin 0.619140625 which + control PASS minus 2.499609375 first Right upper Right seq - plus 0.619140625 first Right upper Right seq 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 6 S18 margin 2.2042968750000003 which + control PASS minus 2.340234374999999 first Empty upper Empty seq - plus 2.2042968750000003 first Right upper Right seq -
ROW 6 S20 margin 1.246484375 which + control PASS minus >= pi first - upper - seq - plus 1.246484375 first Empty upper Empty seq -
WIRE 7 H(8,0) J 0.94733551760562318 tau 0.93655379141852513 H(9,0) J 1.0390013233892161 tau 0.93690971361983455 H(10,0) J 0.98840684221996944 tau 0.90950733113996518
ROW 7 S16 margin 0.516796875 which + control PASS minus 2.400390625 first Right upper Right seq - plus 0.516796875 first Right upper Right seq 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 7 S18 margin 1.4714843750000002 which + control PASS minus 2.270703125 first Empty upper Empty seq - plus 1.4714843750000002 first Left upper Left seq -
ROW 7 S20 margin 0.9949218750000001 which + control PASS minus >= pi first - upper - seq - plus 0.9949218750000001 first Empty upper Empty seq -
WIRE 8 H(8,0) J 0.91949746389140929 tau 0.94001371942848089 H(9,0) J 1.022128273828085 tau 0.96367837052042937 H(10,0) J 0.93232958811995159 tau 0.91276010460000112
ROW 8 S16 margin 0.48945312499999993 which + control PASS minus 2.437109375 first Right upper Right seq - plus 0.48945312499999993 first Right upper Right seq 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 8 S18 margin 1.2667968749999998 which + control PASS minus 2.2128906250000004 first Empty upper Empty seq - plus 1.2667968749999998 first Left upper Left seq -
ROW 8 S20 margin 0.878515625 which + control PASS minus >= pi first - upper - seq - plus 0.878515625 first Empty upper Empty seq 0.9:Empty 1.0:Empty
WIRE 9 H(8,0) J 1.1163001677284528 tau 0.9620216532629875 H(9,0) J 1.0606972470153855 tau 0.94390174256138215 H(10,0) J 0.98626068807714473 tau 0.85223441613606465
ROW 9 S16 margin 0.9613281249999999 which + control PASS minus 2.6378906250000003 first Right upper Right seq - plus 0.9613281249999999 first Right upper Right seq - bal- PASS bal+ PASS
ROW 9 S18 margin 0.7839843750000001 which + control PASS minus 2.3542968749999997 first Empty upper Empty seq - plus 0.7839843750000001 first Left upper Left seq 0.8:Left 0.9:Left 1.0:Left
ROW 9 S20 margin 0.9183593750000001 which + control PASS minus >= pi first - upper - seq - plus 0.9183593750000001 first Empty upper Empty seq -
WIRE 10 H(8,0) J 0.93761661882971381 tau 0.91719831286516496 H(9,0) J 1.0043912001276145 tau 0.96329982084493793 H(10,0) J 0.98247179901225923 tau 0.9128521199739914
ROW 10 S16 margin 0.4105468750000001 which + control PASS minus 2.3636718749999996 first Right upper Right seq - plus 0.4105468750000001 first Right upper Right seq 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 10 S18 margin 1.5050781250000003 which + control PASS minus 2.297265625 first Empty upper Empty seq - plus 1.5050781250000003 first Right upper Right seq -
ROW 10 S20 margin 1.054296875 which + control PASS minus >= pi first - upper - seq - plus 1.054296875 first Empty upper Empty seq -
WIRE 11 H(8,0) J 0.99834074341387857 tau 0.90854329589590577 H(9,0) J 0.99790230203514318 tau 0.97209613762398339 H(10,0) J 1.0655335575001765 tau 0.94098984416485743
ROW 11 S16 margin 0.41132812500000004 which + control PASS minus 2.298828125 first Right upper Right seq - plus 0.41132812500000004 first Right upper Right seq 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 11 S18 margin 1.473046875 which + control PASS minus 2.4425781250000003 first Empty upper Empty seq - plus 1.473046875 first Right upper Right seq -
ROW 11 S20 margin 1.3464843750000002 which + control PASS minus >= pi first - upper - seq - plus 1.3464843750000002 first Empty upper Empty seq -
WIRE 12 H(8,0) J 1.0492910000483153 tau 0.97075218707615474 H(9,0) J 0.94541912519923821 tau 0.91469884133608137 H(10,0) J 1.001373416344691 tau 0.94784673072107206
ROW 12 S16 margin 0.8660156250000001 which + control PASS minus 2.564453125 first Right upper Right seq - plus 0.8660156250000001 first Right upper Right seq 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 12 S18 margin 2.126953125 which + control PASS minus 2.274609375 first Empty upper Empty seq - plus 2.126953125 first Left upper Left seq -
ROW 12 S20 margin 1.1769531249999998 which + control PASS minus 3.055859375 first Empty upper Empty seq - plus 1.1769531249999998 first Empty upper Empty seq -
WIRE 13 H(8,0) J 0.96277108179810911 tau 0.98999999999999999 H(9,0) J 1.0321459249777549 tau 0.94135880431413799 H(10,0) J 0.9839765604935653 tau 0.92993905248603337
ROW 13 S16 margin 0.969140625 which + control PASS minus 2.614453125 first Right upper Right seq - plus 0.969140625 first Right upper Right seq - bal- PASS bal+ PASS
ROW 13 S18 margin 1.966796875 which + control PASS minus 2.329296875 first Empty upper Empty seq - plus 1.966796875 first Left upper Left seq -
ROW 13 S20 margin 1.2214843750000002 which + control PASS minus >= pi first - upper - seq - plus 1.2214843750000002 first Empty upper Empty seq -
WIRE 14 H(8,0) J 0.92712939648177384 tau 0.89576862642047805 H(9,0) J 1.0210802169943929 tau 0.96839963397317297 H(10,0) J 1.0921297356040831 tau 0.96310249779781643
ROW 14 S16 margin 0.237890625 which + control PASS minus 2.123046875 first Right upper Right seq - plus 0.237890625 first Right upper Right seq 0.3:Right 0.4:Right 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ FAIL
ROW 14 S18 margin 0.869140625 which + control PASS minus 2.312890625 first Empty upper Empty seq - plus 0.869140625 first Right upper Right seq 0.9:Right 1.0:Right
ROW 14 S20 margin 1.379296875 which + control PASS minus >= pi first - upper - seq - plus 1.379296875 first Empty upper Empty seq -
WIRE 15 H(8,0) J 0.99790266829167995 tau 0.98999999999999999 H(9,0) J 0.97161660232152836 tau 0.98999999999999999 H(10,0) J 1.0591739140354259 tau 0.96208739246923891
ROW 15 S16 margin 1.009765625 which + control PASS minus 2.599609375 first Right upper Right seq - plus 1.009765625 first Right upper Right seq - bal- PASS bal+ PASS
ROW 15 S18 margin 2.398828125 which - control PASS minus 2.398828125 first Empty upper Empty seq - plus 2.952734375 first Left upper Left seq -
ROW 15 S20 margin 1.3191406250000002 which + control PASS minus >= pi first - upper - seq - plus 1.3191406250000002 first Empty upper Empty seq -
WIRE 16 H(8,0) J 1.007195693819035 tau 0.94635026090745811 H(9,0) J 0.99393195240462706 tau 0.92827683569753094 H(10,0) J 0.95232367733139789 tau 0.92853891395686383
ROW 16 S16 margin 0.619140625 which + control PASS minus 2.4871093749999997 first Right upper Right seq - plus 0.619140625 first Right upper Right seq 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 16 S18 margin 1.7722656249999997 which + control PASS minus 2.2449218749999997 first Empty upper Empty seq - plus 1.7722656249999997 first Left upper Left seq -
ROW 16 S20 margin 1.1066406250000003 which + control PASS minus >= pi first - upper - seq - plus 1.1066406250000003 first Empty upper Empty seq -
WIRE 17 H(8,0) J 0.95424902833538239 tau 0.96957507557068678 H(9,0) J 1.0272886229106846 tau 0.93420974935861678 H(10,0) J 0.92925013380501398 tau 0.93197799044420693
ROW 17 S16 margin 0.751171875 which + control PASS minus 2.530859375 first Right upper Right seq - plus 0.751171875 first Right upper Right seq 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 17 S18 margin 1.476953125 which + control PASS minus 2.2628906250000003 first Empty upper Empty seq - plus 1.476953125 first Left upper Left seq -
ROW 17 S20 margin 1.0300781250000002 which + control PASS minus >= pi first - upper - seq - plus 1.0300781250000002 first Empty upper Empty seq -
WIRE 18 H(8,0) J 1.0739931392563156 tau 0.93933757694307518 H(9,0) J 1.0965224468659249 tau 0.95209179491783869 H(10,0) J 0.9601095649221032 tau 0.94730384500695641
ROW 18 S16 margin 0.6644531249999999 which + control PASS minus 2.516015625 first Right upper Right seq - plus 0.6644531249999999 first Right upper Right seq 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 18 S18 margin 1.9464843749999998 which + control PASS minus 2.3800781250000003 first Empty upper Empty seq - plus 1.9464843749999998 first Left upper Left seq -
ROW 18 S20 margin 1.198828125 which + control PASS minus >= pi first - upper - seq - plus 1.198828125 first Empty upper Empty seq -
WIRE 19 H(8,0) J 1.0227827696431351 tau 0.95856069536997113 H(9,0) J 0.92780871606173299 tau 0.96734361657738333 H(10,0) J 0.99834189060997147 tau 0.94273672543910381
ROW 19 S16 margin 0.7238281249999999 which + control PASS minus 2.4582031250000003 first Right upper Right seq - plus 0.7238281249999999 first Right upper Right seq 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 19 S18 margin 2.298046875 which + control PASS minus 2.3410156249999994 first Empty upper Empty seq - plus 2.298046875 first Left upper Left seq -
ROW 19 S20 margin 1.189453125 which + control PASS minus >= pi first - upper - seq - plus 1.189453125 first Empty upper Empty seq -
WIRE 20 H(8,0) J 0.98108142888011507 tau 0.98999999999999999 H(9,0) J 0.99553062944714166 tau 0.93853078135951629 H(10,0) J 0.96307548939441046 tau 0.92695054219696338
ROW 20 S16 margin 1.019140625 which + control PASS minus 2.6363281250000004 first Right upper Right seq - plus 1.019140625 first Right upper Right seq - bal- PASS bal+ PASS
ROW 20 S18 margin 1.844140625 which + control PASS minus 2.2597656250000004 first Empty upper Empty seq - plus 1.844140625 first Left upper Left seq -
ROW 20 S20 margin 1.1316406250000002 which + control PASS minus >= pi first - upper - seq - plus 1.1316406250000002 first Empty upper Empty seq -
WIRE 21 H(8,0) J 0.95260161204572813 tau 0.94089899548439326 H(9,0) J 0.99445839030314886 tau 0.92524737047191175 H(10,0) J 0.98529103823071196 tau 0.96629470144303231
ROW 21 S16 margin 0.5285156249999999 which + control PASS minus 2.493359375 first Right upper Right seq - plus 0.5285156249999999 first Right upper Right seq 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 21 S18 margin 1.966796875 which + control PASS minus 2.2097656250000006 first Empty upper Empty seq - plus 1.966796875 first Right upper Right seq -
ROW 21 S20 margin 1.273828125 which + control PASS minus 3.1068237947295754 first Empty upper Empty seq - plus 1.273828125 first Empty upper Empty seq -
WIRE 22 H(8,0) J 1.0119540467846029 tau 0.94593827847702816 H(9,0) J 0.86446196032062894 tau 0.96854477588265664 H(10,0) J 0.98251876770846769 tau 0.96538928467112162
ROW 22 S16 margin 0.6152343750000001 which + control PASS minus 2.423828125 first Right upper Right seq - plus 0.6152343750000001 first Right upper Right seq 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 22 S18 margin 2.305859375 which - control PASS minus 2.305859375 first Empty upper Empty seq - plus 2.391015625 first Right upper Right seq -
ROW 22 S20 margin 1.2644531250000002 which + control PASS minus >= pi first - upper - seq - plus 1.2644531250000002 first Empty upper Empty seq -
WIRE 23 H(8,0) J 1.0384576769611349 tau 0.9677398672883778 H(9,0) J 1.050679829429485 tau 0.94651068231710955 H(10,0) J 1.0724774888154511 tau 0.95998415086398547
ROW 23 S16 margin 0.891015625 which + control PASS minus 2.631640625 first Right upper Right seq - plus 0.891015625 first Right upper Right seq 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 23 S18 margin 2.3660156249999997 which - control PASS minus 2.3660156249999997 first Empty upper Empty seq - plus 3.0527343749999996 first Left upper Left seq -
ROW 23 S20 margin 1.351953125 which + control PASS minus >= pi first - upper - seq - plus 1.351953125 first Empty upper Empty seq -
WIRE 24 H(8,0) J 1.0066235664144363 tau 0.94466829892654136 H(9,0) J 0.96957009399179406 tau 0.87059384135895113 H(10,0) J 1.0471185367267868 tau 0.92800650514632776
ROW 24 S16 margin 0.6597656249999998 which + control PASS minus 2.4816406250000003 first Right upper Right seq - plus 0.6597656249999998 first Right upper Right seq 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 24 S18 margin 2.129296875 which + control PASS minus 2.2089843750000004 first Empty upper Empty seq - plus 2.129296875 first Left upper Left seq -
ROW 24 S20 margin 1.1378906249999998 which + control PASS minus 2.9089843749999997 first Empty upper Empty seq - plus 1.1378906249999998 first Empty upper Empty seq -
WIRE 25 H(8,0) J 1.0022010646430191 tau 0.95734370645100741 H(9,0) J 1.0861115746959933 tau 0.93481142590933575 H(10,0) J 0.89000000428881743 tau 0.95343739649182657
ROW 25 S16 margin 0.7042968749999999 which + control PASS minus 2.5113281250000004 first Right upper Right seq - plus 0.7042968749999999 first Right upper Right seq 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 25 S18 margin 1.7917968750000002 which + control PASS minus 2.301953125 first Empty upper Empty seq - plus 1.7917968750000002 first Left upper Left seq -
ROW 25 S20 margin 1.159765625 which + control PASS minus >= pi first - upper - seq - plus 1.159765625 first Empty upper Empty seq -
WIRE 26 H(8,0) J 0.97766158387176405 tau 0.94975031362622309 H(9,0) J 0.97245292041875431 tau 0.97684914128348566 H(10,0) J 1.012689059467496 tau 0.91077911158028801
ROW 26 S16 margin 0.5386718750000001 which + control PASS minus 2.404296875 first Right upper Right seq - plus 0.5386718750000001 first Right upper Right seq 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 26 S18 margin 1.5613281250000002 which + control PASS minus 2.2699218749999996 first Empty upper Empty seq - plus 1.5613281250000002 first Left upper Left seq -
ROW 26 S20 margin 0.9816406249999999 which + control PASS minus 3.1269702363121317 first Empty upper Empty seq - plus 0.9816406249999999 first Empty upper Empty seq -
WIRE 27 H(8,0) J 0.97400283754554773 tau 0.92248284731868657 H(9,0) J 1.046592187542194 tau 0.97156294199381699 H(10,0) J 0.99684367098753546 tau 0.96300679415479995
ROW 27 S16 margin 0.45429687500000004 which + control PASS minus 2.3699218749999997 first Right upper Right seq - plus 0.45429687500000004 first Right upper Right seq 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 27 S18 margin 1.5910156250000003 which + control PASS minus 2.364453125 first Empty upper Empty seq - plus 1.5910156250000003 first Right upper Right seq -
ROW 27 S20 margin 1.304296875 which + control PASS minus >= pi first - upper - seq - plus 1.304296875 first Empty upper Empty seq -
WIRE 28 H(8,0) J 1.0349601309294418 tau 0.96716004918032639 H(9,0) J 1.0154841790404738 tau 0.96314002155311018 H(10,0) J 1.0040857993593497 tau 0.91546717321218263
ROW 28 S16 margin 0.7589843749999999 which + control PASS minus 2.495703125 first Right upper Right seq - plus 0.7589843749999999 first Right upper Right seq 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 28 S18 margin 1.492578125 which + control PASS minus 2.3167968749999996 first Empty upper Empty seq - plus 1.492578125 first Left upper Left seq -
ROW 28 S20 margin 1.0378906250000002 which + control PASS minus >= pi first - upper - seq - plus 1.0378906250000002 first Empty upper Empty seq -
WIRE 29 H(8,0) J 0.94519595051687388 tau 0.94333902400644132 H(9,0) J 1.0580460935764864 tau 0.94468704115848845 H(10,0) J 0.97154239624119398 tau 0.92459024020873659
ROW 29 S16 margin 0.604296875 which + control PASS minus 2.5199218749999996 first Right upper Right seq - plus 0.604296875 first Right upper Right seq 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 29 S18 margin 1.611328125 which + control PASS minus 2.269140625 first Empty upper Empty seq - plus 1.611328125 first Left upper Left seq -
ROW 29 S20 margin 1.027734375 which + control PASS minus >= pi first - upper - seq - plus 1.027734375 first Empty upper Empty seq -
WIRE 30 H(8,0) J 0.93280891788668829 tau 0.94340896319785594 H(9,0) J 0.94668554185590359 tau 0.91224918849142145 H(10,0) J 1.0299513148171591 tau 0.97545974901928389
ROW 30 S16 margin 0.470703125 which + control PASS minus 2.3519531249999996 first Right upper Right seq - plus 0.470703125 first Right upper Right seq 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 30 S18 margin 1.7589843749999998 which + control PASS minus 2.2160156250000003 first Empty upper Empty seq - plus 1.7589843749999998 first Right upper Right seq -
ROW 30 S20 margin 1.3957031249999998 which + control PASS minus 3.1120228764282993 first Empty upper Empty seq - plus 1.3957031249999998 first Empty upper Empty seq -
WIRE 31 H(8,0) J 1.0329674581783634 tau 0.96337792089318375 H(9,0) J 1.0612094451787071 tau 0.89972012764723674 H(10,0) J 0.95712219252471997 tau 0.90270596188344121
ROW 31 S16 margin 0.976171875 which + control PASS minus 2.713671875 first Right upper Right seq - plus 0.976171875 first Right upper Right seq - bal- PASS bal+ PASS
ROW 31 S18 margin 1.218359375 which + control PASS minus 2.3074218749999997 first Empty upper Empty seq - plus 1.218359375 first Left upper Left seq -
ROW 31 S20 margin 0.996484375 which + control PASS minus >= pi first - upper - seq - plus 0.996484375 first Empty upper Empty seq -
WIRE 32 H(8,0) J 0.97806200699905355 tau 0.95083351122629378 H(9,0) J 1.0464966965675329 tau 0.94910724947116998 H(10,0) J 0.97907083710371301 tau 0.92260544894775331
ROW 32 S16 margin 0.616796875 which + control PASS minus 2.4714843749999997 first Right upper Right seq - plus 0.616796875 first Right upper Right seq 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 32 S18 margin 1.8019531250000003 which + control PASS minus 2.3503906249999997 first Empty upper Empty seq - plus 1.8019531250000003 first Left upper Left seq -
ROW 32 S20 margin 1.163671875 which + control PASS minus >= pi first - upper - seq - plus 1.163671875 first Empty upper Empty seq -
WIRE 33 H(8,0) J 1.0231474606155324 tau 0.92671003382006778 H(9,0) J 1.0169395257335005 tau 0.92034265726046027 H(10,0) J 0.90919587311645622 tau 0.93678293866358531
ROW 33 S16 margin 0.610546875 which + control PASS minus 2.485546875 first Right upper Right seq - plus 0.610546875 first Right upper Right seq 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 33 S18 margin 1.6378906249999998 which + control PASS minus 2.282421875 first Empty upper Empty seq - plus 1.6378906249999998 first Left upper Left seq -
ROW 33 S20 margin 1.105859375 which + control PASS minus >= pi first - upper - seq - plus 1.105859375 first Empty upper Empty seq -
WIRE 34 H(8,0) J 1.0105364847953084 tau 0.93253771457930712 H(9,0) J 1.031914746890028 tau 0.9098823278674153 H(10,0) J 1.0344084251902308 tau 0.95859433084199985
ROW 34 S16 margin 0.49726562500000004 which + control PASS minus 2.3636718749999996 first Right upper Right seq - plus 0.49726562500000004 first Right upper Right seq 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 34 S18 margin 1.836328125 which + control PASS minus 2.2550781250000003 first Empty upper Empty seq - plus 1.836328125 first Right upper Right seq -
ROW 34 S20 margin 1.310546875 which + control PASS minus >= pi first - upper - seq - plus 1.310546875 first Empty upper Empty seq -
WIRE 35 H(8,0) J 0.96186898565570522 tau 0.95014103883743417 H(9,0) J 1.0545069653989856 tau 0.98093383060791373 H(10,0) J 1.0076187520965754 tau 0.97274159766241153
ROW 35 S16 margin 0.694921875 which + control PASS minus 2.573046875 first Right upper Right seq - plus 0.694921875 first Right upper Right seq 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 35 S18 margin 2.3207031249999996 which + control PASS minus 2.383203125 first Empty upper Empty seq - plus 2.3207031249999996 first Right upper Right seq -
ROW 35 S20 margin 1.2878906250000002 which + control PASS minus >= pi first - upper - seq - plus 1.2878906250000002 first Empty upper Empty seq -
WIRE 36 H(8,0) J 0.94193121813072622 tau 0.8970647387811429 H(9,0) J 1.0334896733841124 tau 0.91652005535062031 H(10,0) J 1.0530632402143518 tau 0.98999999999999999
ROW 36 S16 margin 0.347265625 which + control PASS minus 2.3097656250000003 first Right upper Right seq - plus 0.347265625 first Right upper Right seq 0.4:Right 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ FAIL
ROW 36 S18 margin 1.2332031250000002 which + control PASS minus 2.2996093749999997 first Other upper Other seq - plus 1.2332031250000002 first Right upper Right seq -
ROW 36 S20 margin 1.5777343750000004 which + control PASS minus >= pi first - upper - seq - plus 1.5777343750000004 first Empty upper Empty seq -
WIRE 37 H(8,0) J 0.94734304469519315 tau 0.97752553746679971 H(9,0) J 1.0004741933092898 tau 0.98774584907162377 H(10,0) J 0.98297458412690208 tau 0.88922980800874618
ROW 37 S16 margin 0.780859375 which + control PASS minus 2.489453125 first Right upper Right seq - plus 0.780859375 first Right upper Right seq 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 37 S18 margin 1.1300781250000003 which + control PASS minus 2.361328125 first Empty upper Empty seq - plus 1.1300781250000003 first Left upper Left seq -
ROW 37 S20 margin 0.9589843749999999 which + control PASS minus >= pi first - upper - seq - plus 0.9589843749999999 first Empty upper Empty seq -
WIRE 38 H(8,0) J 0.98634948411246448 tau 0.93858121326199673 H(9,0) J 0.9995358253480956 tau 0.95014006088084579 H(10,0) J 0.98440426196577158 tau 0.95143971078426071
ROW 38 S16 margin 0.573046875 which + control PASS minus 2.452734375 first Right upper Right seq - plus 0.573046875 first Right upper Right seq 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 38 S18 margin 2.088671875 which + control PASS minus 2.3246093749999996 first Empty upper Empty seq - plus 2.088671875 first Right upper Right seq -
ROW 38 S20 margin 1.1667968749999997 which + control PASS minus 3.134768858860218 first Empty upper Empty seq - plus 1.1667968749999997 first Empty upper Empty seq -
WIRE 39 H(8,0) J 0.96278804595632939 tau 0.90597447376680451 H(9,0) J 0.96602888653053876 tau 0.94444430559106307 H(10,0) J 0.99348650849716569 tau 0.95499568478760655
ROW 39 S16 margin 0.300390625 which + control PASS minus 2.1605468750000005 first Right upper Right seq - plus 0.300390625 first Right upper Right seq 0.4:Right 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ FAIL
ROW 39 S18 margin 1.1339843749999998 which + control PASS minus 2.2316406250000003 first Empty upper Empty seq - plus 1.1339843749999998 first Right upper Right seq -
ROW 39 S20 margin 1.155859375 which + control PASS minus 3.063671875 first Empty upper Empty seq - plus 1.155859375 first Empty upper Empty seq -
WIRE 40 H(8,0) J 0.94395267428339835 tau 0.95019360855157031 H(9,0) J 0.97902956438529398 tau 0.9477437871022304 H(10,0) J 1.0254263433955795 tau 0.96715468508627522
ROW 40 S16 margin 0.46992187500000004 which + control PASS minus 2.3214843749999994 first Right upper Right seq - plus 0.46992187500000004 first Right upper Right seq 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 40 S18 margin 1.7800781250000002 which + control PASS minus 2.267578125 first Empty upper Empty seq - plus 1.7800781250000002 first Right upper Right seq -
ROW 40 S20 margin 1.3277343750000004 which + control PASS minus >= pi first - upper - seq - plus 1.3277343750000004 first Empty upper Empty seq -
WIRE 41 H(8,0) J 1.0980657013557205 tau 0.96934815769758231 H(9,0) J 0.99372393897811628 tau 0.96793133969016587 H(10,0) J 0.91106642434515539 tau 0.93711616359331817
ROW 41 S16 margin 0.9152343750000002 which + control PASS minus 2.5863281250000005 first Right upper Right seq - plus 0.9152343750000002 first Right upper Right seq - bal- PASS bal+ PASS
ROW 41 S18 margin 1.504296875 which + control PASS minus 2.340234374999999 first Empty upper Empty seq - plus 1.504296875 first Left upper Left seq -
ROW 41 S20 margin 1.0847656250000002 which + control PASS minus >= pi first - upper - seq - plus 1.0847656250000002 first Empty upper Empty seq -
WIRE 42 H(8,0) J 0.98317212796580644 tau 0.94689297096253278 H(9,0) J 0.93519190661553009 tau 0.93623693525569285 H(10,0) J 1.055281820907177 tau 0.8801753729366103
ROW 42 S16 margin 0.604296875 which + control PASS minus 2.4628906250000004 first Right upper Right seq - plus 0.604296875 first Right upper Right seq 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 42 S18 margin 1.261328125 which + control PASS minus 2.174609375 first Empty upper Empty seq - plus 1.261328125 first Left upper Left seq -
ROW 42 S20 margin 0.862890625 which + control PASS minus 2.989453125 first Empty upper Empty seq - plus 0.862890625 first Empty upper Empty seq 0.9:Empty 1.0:Empty
WIRE 43 H(8,0) J 1.0560759632042238 tau 0.90578545054335102 H(9,0) J 1.0888832367794188 tau 0.88188076264985416 H(10,0) J 0.92801811250040744 tau 0.9540592583555072
ROW 43 S16 margin 0.5386718750000001 which + control PASS minus 2.4199218749999996 first Right upper Right seq - plus 0.5386718750000001 first Right upper Right seq 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 43 S18 margin 1.9074218749999998 which + control PASS minus 2.258203125 first Empty upper Empty seq - plus 1.9074218749999998 first Right upper Right seq -
ROW 43 S20 margin 1.180078125 which + control PASS minus >= pi first - upper - seq - plus 1.180078125 first Empty upper Empty seq -
WIRE 44 H(8,0) J 1.1218797867200854 tau 0.98999999999999999 H(9,0) J 0.95616927879533309 tau 0.94014160931085156 H(10,0) J 1.0058797387675205 tau 0.93904034019496396
ROW 44 S16 margin 1.1652343749999998 which + control PASS minus 2.686328125 first Right upper Right seq - plus 1.1652343749999998 first Right upper Right seq - bal- PASS bal+ PASS
ROW 44 S18 margin 2.064453125 which + control PASS minus 2.3261718749999996 first Other upper Other seq - plus 2.064453125 first Left upper Left seq -
ROW 44 S20 margin 1.218359375 which + control PASS minus >= pi first - upper - seq - plus 1.218359375 first Empty upper Empty seq -
WIRE 45 H(8,0) J 1.0407411615290232 tau 0.88910364570189493 H(9,0) J 1.1067205194155814 tau 0.95618358993645058 H(10,0) J 0.97846489178055807 tau 0.94192001795419622
ROW 45 S16 margin 0.40351562500000004 which + control PASS minus 2.3457031249999996 first Right upper Right seq - plus 0.40351562500000004 first Right upper Right seq 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 45 S18 margin 1.423828125 which + control PASS minus 2.360546875 first Empty upper Empty seq - plus 1.423828125 first Right upper Right seq -
ROW 45 S20 margin 1.1964843749999998 which + control PASS minus >= pi first - upper - seq - plus 1.1964843749999998 first Empty upper Empty seq -
WIRE 46 H(8,0) J 0.92581537114605172 tau 0.91536124269299446 H(9,0) J 1.0079504299186921 tau 0.92241704334716978 H(10,0) J 1.0260709964355814 tau 0.98999999999999999
ROW 46 S16 margin 0.35039062499999996 which + control PASS minus 2.269140625 first Right upper Right seq - plus 0.35039062499999996 first Right upper Right seq 0.4:Right 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ FAIL
ROW 46 S18 margin 1.255859375 which + control PASS minus 2.2238281250000003 first Empty upper Empty seq - plus 1.255859375 first Right upper Right seq -
ROW 46 S20 margin 1.4597656249999997 which + control PASS minus >= pi first - upper - seq - plus 1.4597656249999997 first Empty upper Empty seq -
WIRE 47 H(8,0) J 1.0778186393788411 tau 0.91298748551084907 H(9,0) J 1.0630802335558511 tau 0.98628488760596944 H(10,0) J 1.0616141860842854 tau 0.94068887200777962
ROW 47 S16 margin 0.607421875 which + control PASS minus 2.476953125 first Right upper Right seq - plus 0.607421875 first Right upper Right seq 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 47 S18 margin 2.1277343749999997 which + control PASS minus 2.4128906249999997 first Empty upper Empty seq - plus 2.1277343749999997 first Right upper Right seq -
ROW 47 S20 margin 1.220703125 which + control PASS minus >= pi first - upper - seq - plus 1.220703125 first Empty upper Empty seq -
WIRE 48 H(8,0) J 1.0386209748016042 tau 0.95177348066677059 H(9,0) J 1.0314918911547 tau 0.96636765032307725 H(10,0) J 1.0299714596291905 tau 0.97624159034731262
ROW 48 S16 margin 0.808984375 which + control PASS minus 2.570703125 first Right upper Right seq - plus 0.808984375 first Right upper Right seq 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 48 S18 margin 2.520703125 which - control PASS minus 2.520703125 first Empty upper Empty seq - plus 2.688671875 first Right upper Right seq -
ROW 48 S20 margin 1.498046875 which + control PASS minus >= pi first - upper - seq - plus 1.498046875 first Empty upper Empty seq -
WIRE 49 H(8,0) J 1.0187941090235269 tau 0.92063632611802249 H(9,0) J 1.0271219114048336 tau 0.93744289634964806 H(10,0) J 1.0082598145039872 tau 0.91373469602329926
ROW 49 S16 margin 0.46210937500000004 which + control PASS minus 2.348828125 first Right upper Right seq - plus 0.46210937500000004 first Right upper Right seq 0.5:Right 0.6:Right 0.7:Right 0.8:Right 0.9:Right 1.0:Right bal- PASS bal+ PASS
ROW 49 S18 margin 1.5558593749999998 which + control PASS minus 2.2042968750000003 first Empty upper Empty seq - plus 1.5558593749999998 first Left upper Left seq -
ROW 49 S20 margin 0.991796875 which + control PASS minus 3.0816406250000004 first Empty upper Empty seq - plus 0.991796875 first Empty upper Empty seq -
LIST B d2 t 0.90178373309968241 m 0.487890625 d4 t 0.90310688943076756 m 0.35664062499999993 d5 t 0.89130615419142256 m 0.472265625 d14 t 0.89576862642047805 m 0.237890625 d36 t 0.8970647387811429 m 0.347265625 d45 t 0.88910364570189493 m 0.40351562500000004
LIST C 
DRAW REPLAY 0 MATCH
REPLAY x 0.50624999999999998 MATCH buf 29d3f2191937d0eac61ae8aec3d04951fa9c657524509791d28e78a284f1ce83 old 29d3f2191937d0eac61ae8aec3d04951fa9c657524509791d28e78a284f1ce83
REPLAY x 0.50703125000000004 MATCH buf 3e8379f6f7674a7753a3d7076f84f17b75153260aa38602002c37e2743a5950c old 3e8379f6f7674a7753a3d7076f84f17b75153260aa38602002c37e2743a5950c
X0 REPLAY 0 MATCH buf 4fc70d19482707661784cf4e50bdb4fffc0103d1a81600c560a0d144cc676faa old 4fc70d19482707661784cf4e50bdb4fffc0103d1a81600c560a0d144cc676faa
DRAW REPLAY 49 MATCH
REPLAY x 0.46171875000000001 MATCH buf 80e2a4080af2eda34b1a2cafd456f6a16bb2e6a00b5231eb74dc2859305f6988 old 80e2a4080af2eda34b1a2cafd456f6a16bb2e6a00b5231eb74dc2859305f6988
REPLAY x 0.46250000000000002 MATCH buf ac0c4d49677182263790f9202555c8be1ffc157949c20de95c8d0479c135c614 old ac0c4d49677182263790f9202555c8be1ffc157949c20de95c8d0479c135c614
X0 REPLAY 49 MATCH buf 33533e1ccbd539cc705f513523301a8be3c3d15f11f9fb761a1f7fb2e45d7945 old 33533e1ccbd539cc705f513523301a8be3c3d15f11f9fb761a1f7fb2e45d7945
RETURN KEPT count 0
PRIOR Tom A MISS
PRIOR Tom B MISS
PRIOR Tom C HIT
PRIOR Tom D MISS
PRIOR Tom E MISS
PRIOR Tom F HIT
PRIOR Fable A HIT
PRIOR Fable B MISS
PRIOR Fable C HIT
PRIOR Fable D MISS
PRIOR Fable F HIT
FILE READ
ET 2026-11-16 08:08:04 -05:00
