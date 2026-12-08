# OUTCOME — erase_spec

## Readings declared before the run

These readings were declared before the seal. This run uses them.

1. "Within" 0.0005, 0.002, and 0.003 includes the endpoint: the absolute difference is <= the band. Fate comparisons stay strict >.
2. Equal slip-last values are ordered by increasing Y when a rank is reported. A tie does not put one of two equal cells in the called set and the other out.
3. The return test subtracts the phase at site 0 and wraps the difference into (-pi, pi].
4. A cancel is a bond with a nonzero label on some rung and a zero net. The lost-cell side, loss rung, and bonds are the reader copied from the sealed tau_point script.
5. A PRED line uses the letter's example fields. Each tau is printed with %.17g. PRED-HASH is the SHA-256 of those lines joined by a newline, with no trailing newline.
6. Statement E is scored by the reading fixed in the letter: no run is Unclassified, and no off-line cell is CHANGED. A stray face outside the nine cells is reported as Stray.
7. A designed row whose start does not rest fails J or K. Designed rows have no left-out list.
8. A Letter 0 stop ends the file INCONCLUSIVE, and the draws do not start.
9. The settings check and the clean row run once.
10. Letter 2 recomputes the whole PRED block. The flag's word "part" is not the text this run follows.
11. DR6 relaxes G under its own Setting so the return test has that row's G. That is one relaxation past the table's one start.
12. Table gaps. These files sit beside the library. The check opens them. The letter's hash table does not list them. PLAIN_FFXY_PROBE.py f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a. PARKED_2x2.npy 2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857.

The credit is blended: Tom's direction, including the hold-versus-slip letter on fresh seeds with sizes from 0.20 to 0.40 and every cell's fate written before the run, counting by event, the call to test the joint assumption before sealing, his checks of every desk zip against the raw job lines, his weighing of the triple line for a fab, the two untested areas (mixed levels across a column's three cells, and the row band from 0.9828 to 0.9833), the swap of draft 1's 0.20 set for a 0.30 set whose physical columns share an offset, and his check of draft 2; Elsa's desk checks (role ray scans, joint check and sweeps, anchors), the rule as stated, the correlated set's draw model, the line allowances' calibration, and this text; Grok's tau_point run and its outcome, which this builds on; and the reviewers' notes on the earlier desk checks. It builds on tau_point (seal d7784c7d…ee33, outcome 6ee353f3…4d74), pattern_write (seal 959a3f19…85d3, outcome 8a53ec01…2ca8) and the v2 draw rule (78664457…4bc9). Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.

Seal 973b7fe367175037f5eba53cee073c0e9633c81cea5a4ed47a4b65d4a7563c21
Marks 385051d2e0b3c202d84b211ea5c5bd35052ee906844d9daa9ccd58001f8e2cf6
Verdict READ
Wall 26614.659 s
ET 2026-12-01 00:34:03 -05:00
Relaxations 138551
Python 3.12.10
NumPy 2.5.3
Library ALL PASS   wall 231 s
g(0.96) 1.6666666666648284
SCRIPT 45bad250cc4109af808e7a95c35098839bff31c67da5eab547ac8f897bdf3726
TAU_POINT SCRIPT ad2321b4385e0c7fa1add1787c8eeb6ef8ded40b5f51e2f5dffc69429c3778e8
seed erasespec:0 14589891644168668280
seed erasespec:99 11848173696241417587
XI0 -0.10795456316291692 -0.039440458803884797 -0.31443119326593222
ETA0 -1.4732014314360937 0.86953002101320864 0.58036092037893949
ZETA0 0.24315241258685943 -0.69272583662731846 0.58299485348285296
CLIP eta 66 u 73
CORR column 0.50089984028089385 neighbor 0.0094975998279415545
PRED-HASH 4dd5064fb9de92cd81e693bf20a485a8c6f30e9e208f83270895ea595598b8d3
C0.30 lowest-within-0.002 13 under-6 no
CLEAN RETURN dE -1.136868e-13 dph 1.264493e-09
DR6 extra G relaxations 1

## Letter 0
BUFFER READ P3 differs
BUFFER READ G differs
BUFFER READ X differs
BUFFER READ D0 1100 same
BUFFER READ D1 1111 differs
CROSS READ E-R0 same
CROSS READ E-R4 same
CROSS READ E-R8 same
CROSS READ E-C2 same
CROSS READ E-C6 same
CROSS READ E-C10 same
CROSS READ E-R0s same
MEAN I0.30 Hsite 0.9603313383012192 Vsite 0.95975102203968476 all 0.95999705893428189
MEAN C0.30 Hsite 0.96017299509732534 Vsite 0.95977821492370874 all 0.96001326274087007
MEAN I0.40 Hsite 0.96044178440162564 Vsite 0.95966802938624651 all 0.95999607857904246

## Letter 3
SCORED I0.30 100 left none
SCORED C0.30 100 left none
SCORED I0.40 100 left none
DIFFER LINES I0.30 1 cells 1
DIFFER LINE I0.30 k 67 E-R0s cells (6,0)
DIFFER LINES C0.30 2 cells 4
DIFFER LINE C0.30 k 68 E-R0s cells (2,0)
DIFFER LINE C0.30 k 88 E-C6 cells (6,0) (6,4) (6,8)
DIFFER LINES I0.40 10 cells 12
DIFFER LINE I0.40 k 2 E-R0s cells (6,0)
DIFFER LINE I0.40 k 6 E-R0s cells (10,0)
DIFFER LINE I0.40 k 40 E-R0 cells (2,0)
DIFFER LINE I0.40 k 40 E-R0s cells (2,0)
DIFFER LINE I0.40 k 45 E-R0s cells (10,0)
DIFFER LINE I0.40 k 56 E-C6 cells (6,0) (6,4) (6,8)
DIFFER LINE I0.40 k 58 E-R0s cells (10,0)
DIFFER LINE I0.40 k 70 E-R0s cells (2,0)
DIFFER LINE I0.40 k 79 E-R0s cells (10,0)
DIFFER LINE I0.40 k 95 E-R0s cells (10,0)
DIFFER CELL I0.30 k 67 E-R0s (6,0) call NOT ERASED fate ERASED faces [] tau 0.96483983349369296 0.98449132505907933 0.95904253991998689 0.96208732834894606 near no slip-minus 0.0011913250590793734
DIFFER CELL C0.30 k 68 E-R0s (2,0) call NOT ERASED fate ERASED faces [] tau 0.96453530655794972 0.98468209145838081 0.95425579229378288 0.96238855891663333 near no slip-minus 0.001382091458380863
DIFFER CELL C0.30 k 88 E-C6 (6,0) call ERASED fate NOT ERASED faces [5, 137] tau 0.96861446617311842 0.95534296613710523 0.94981432773240382 0.94978181635497638 near yes rank 3 v-L -0.0010345047814759312 -0.003864202414944673 -0.00048553382688154567
DIFFER CELL C0.30 k 88 E-C6 (6,4) call ERASED fate NOT ERASED faces [41, 53] tau 0.98036549521852412 0.96171924010310261 0.94563159307861444 0.95463900903723253 near yes rank 1 v-L -0.0010345047814759312 -0.003864202414944673 -0.00048553382688154567
DIFFER CELL C0.30 k 88 E-C6 (6,8) call ERASED fate NOT ERASED faces [89, 101] tau 0.97203579758505532 0.94889840449531693 0.95482725239580213 0.9442023831775106 near yes rank 2 v-L -0.0010345047814759312 -0.003864202414944673 -0.00048553382688154567
DIFFER CELL I0.40 k 2 E-R0s (6,0) call NOT ERASED fate ERASED faces [] tau 0.97024885016884899 0.98389079699297188 0.97013141903282563 0.94801831950699134 near no slip-minus 0.00059079699297193145
DIFFER CELL I0.40 k 6 E-R0s (10,0) call NOT ERASED fate ERASED faces [] tau 0.98345659165099553 0.9848494046894225 0.94260695051159515 0.94965474288480312 near no slip-minus 0.0015494046894225511
DIFFER CELL I0.40 k 40 E-R0 (2,0) call NOT ERASED fate ERASED faces [] tau 0.96099951923594795 0.98386915216097537 0.95783859394251281 0.97166307390972906 near no slip-minus 0.00056915216097541688
DIFFER CELL I0.40 k 40 E-R0s (2,0) call NOT ERASED fate ERASED faces [] tau 0.96099951923594795 0.98386915216097537 0.95783859394251281 0.97166307390972906 near no slip-minus 0.00056915216097541688
DIFFER CELL I0.40 k 45 E-R0s (10,0) call NOT ERASED fate ERASED faces [] tau 0.96235290589718392 0.98378845173064167 0.94910947277324076 0.99041013799346045 near yes slip-minus 0.00048845173064171465
DIFFER CELL I0.40 k 56 E-C6 (6,0) call ERASED fate NOT ERASED faces [5, 137] tau 0.97288507954120396 0.94103415530347168 0.96938088730508509 0.98823609199737339 near yes rank 2 v-L -0.000912368353677806 -0.0030149204587960332 -0.0004648257863560934
DIFFER CELL I0.40 k 56 E-C6 (6,4) call ERASED fate NOT ERASED faces [41, 53] tau 0.96863517421364387 0.94988465432746283 0.95858048054834666 0.95339314333247416 near yes rank 3 v-L -0.000912368353677806 -0.0030149204587960332 -0.0004648257863560934
DIFFER CELL I0.40 k 56 E-C6 (6,8) call ERASED fate NOT ERASED faces [89, 101] tau 0.98048763164632224 0.98551011695268098 0.9294155739002542 0.97008232378181303 near yes rank 1 v-L -0.000912368353677806 -0.0030149204587960332 -0.0004648257863560934
DIFFER CELL I0.40 k 58 E-R0s (10,0) call NOT ERASED fate ERASED faces [] tau 0.95639116894679221 0.98343252529216563 0.95414236888265302 0.9407774074687818 near yes slip-minus 0.00013252529216567499
DIFFER CELL I0.40 k 70 E-R0s (2,0) call NOT ERASED fate ERASED faces [] tau 0.95132410357892561 0.9845449734699494 0.94613615443492582 0.94556737543309333 near no slip-minus 0.0012449734699494508
DIFFER CELL I0.40 k 79 E-R0s (10,0) call NOT ERASED fate ERASED faces [] tau 0.95220125601627281 0.98374963083248779 0.96179714013745077 0.95205771407912154 near yes slip-minus 0.00044963083248783509
DIFFER CELL I0.40 k 95 E-R0s (10,0) call NOT ERASED fate ERASED faces [] tau 0.95120278793774027 0.98388485897873024 0.95565745942892943 0.9516468450504838 near no slip-minus 0.00058485897873028492
COUNT C0.30 lowest-within-0.002 13 under-6 no
ARM-SCORE I0.30 E-R0 pass 98 called-fail 2 fail 2 rule hit 2 fa 0 miss 0 quiet 298 single hit 2 fa 0 miss 0 quiet 298
ARM-SCORE I0.30 E-R4 pass 100 called-fail 0 fail 0 rule hit 0 fa 0 miss 0 quiet 300 single hit 0 fa 0 miss 0 quiet 300
ARM-SCORE I0.30 E-R8 pass 99 called-fail 1 fail 1 rule hit 1 fa 0 miss 0 quiet 299 single hit 1 fa 0 miss 0 quiet 299
ARM-SCORE I0.30 E-C2 pass 96 called-fail 4 fail 4 rule hit 4 fa 0 miss 0 quiet 296 single hit 4 fa 0 miss 0 quiet 296
ARM-SCORE I0.30 E-C6 pass 97 called-fail 3 fail 3 rule hit 6 fa 0 miss 0 quiet 294 single hit 1 fa 0 miss 5 quiet 294
ARM-SCORE I0.30 E-C10 pass 99 called-fail 1 fail 1 rule hit 1 fa 0 miss 0 quiet 299 single hit 1 fa 0 miss 0 quiet 299
ARM-SCORE I0.30 E-R0s pass 99 called-fail 2 fail 1 rule hit 1 fa 1 miss 0 quiet 298 single hit 1 fa 1 miss 0 quiet 298
ARM-SCORE C0.30 E-R0 pass 99 called-fail 1 fail 1 rule hit 1 fa 0 miss 0 quiet 299 single hit 1 fa 0 miss 0 quiet 299
ARM-SCORE C0.30 E-R4 pass 100 called-fail 0 fail 0 rule hit 0 fa 0 miss 0 quiet 300 single hit 0 fa 0 miss 0 quiet 300
ARM-SCORE C0.30 E-R8 pass 98 called-fail 2 fail 2 rule hit 2 fa 0 miss 0 quiet 298 single hit 2 fa 0 miss 0 quiet 298
ARM-SCORE C0.30 E-C2 pass 92 called-fail 8 fail 8 rule hit 17 fa 0 miss 0 quiet 283 single hit 5 fa 0 miss 12 quiet 283
ARM-SCORE C0.30 E-C6 pass 91 called-fail 8 fail 9 rule hit 22 fa 0 miss 3 quiet 275 single hit 3 fa 0 miss 22 quiet 275
ARM-SCORE C0.30 E-C10 pass 98 called-fail 2 fail 2 rule hit 5 fa 0 miss 0 quiet 295 single hit 2 fa 0 miss 3 quiet 295
ARM-SCORE C0.30 E-R0s pass 100 called-fail 1 fail 0 rule hit 0 fa 1 miss 0 quiet 299 single hit 0 fa 1 miss 0 quiet 299
ARM-SCORE I0.40 E-R0 pass 88 called-fail 12 fail 12 rule hit 12 fa 1 miss 0 quiet 287 single hit 12 fa 1 miss 0 quiet 287
ARM-SCORE I0.40 E-R4 pass 91 called-fail 9 fail 9 rule hit 9 fa 0 miss 0 quiet 291 single hit 9 fa 0 miss 0 quiet 291
ARM-SCORE I0.40 E-R8 pass 89 called-fail 11 fail 11 rule hit 11 fa 0 miss 0 quiet 289 single hit 11 fa 0 miss 0 quiet 289
ARM-SCORE I0.40 E-C2 pass 85 called-fail 15 fail 15 rule hit 21 fa 0 miss 0 quiet 279 single hit 14 fa 0 miss 7 quiet 279
ARM-SCORE I0.40 E-C6 pass 83 called-fail 16 fail 17 rule hit 22 fa 0 miss 3 quiet 275 single hit 17 fa 0 miss 8 quiet 275
ARM-SCORE I0.40 E-C10 pass 90 called-fail 10 fail 10 rule hit 12 fa 0 miss 0 quiet 288 single hit 10 fa 0 miss 2 quiet 288
ARM-SCORE I0.40 E-R0s pass 95 called-fail 12 fail 5 rule hit 5 fa 8 miss 0 quiet 287 single hit 5 fa 8 miss 0 quiet 287
FAIL-FIRE I0.30 single 6 pair-only 1 triple-only 1 none 0 no-cell-above-0.9814 2
FAIL-FIRE C0.30 single 10 pair-only 3 triple-only 5 none 1 no-cell-above-0.9814 9
FAIL-FIRE I0.40 single 40 pair-only 1 triple-only 0 none 1 no-cell-above-0.9814 2
BRACKET pooled triple n 900 slipped-high 0.96869671549151237 held-low 0.96861446617311842 within-0.003 33 overlap
BRACKET pooled pair n 882 slipped-high 0.97589636402966617 held-low 0.97623482581928489 within-0.003 31 clean
BRACKET pooled single n 865 slipped-high 0.98119706925036798 held-low 0.98140452773147446 within-0.003 58 clean
BRACKET pooled row n 3600 slipped-high 0.9848494046894225 held-low 0.98343252529216563 within-0.003 76 overlap
BRACKET I0.30 triple n 300 slipped-high 0.9682608594627673 held-low 0.97061974217662161 within-0.003 4 clean
BRACKET I0.30 pair n 299 slipped-high 0.97436472949288744 held-low 0.9784228474391935 within-0.003 6 clean
BRACKET I0.30 single n 298 slipped-high 0.98087489454849408 held-low 0.98179545310852367 within-0.003 14 clean
BRACKET I0.30 row n 1200 slipped-high 0.98449132505907933 held-low 0.98449132505907933 within-0.003 9 overlap
BRACKET C0.30 triple n 300 slipped-high 0.96869671549151237 held-low 0.96861446617311842 within-0.003 25 overlap
BRACKET C0.30 pair n 286 slipped-high 0.97589636402966617 held-low 0.97623482581928489 within-0.003 12 clean
BRACKET C0.30 single n 280 slipped-high 0.98092787439111473 held-low 0.98253596433098966 within-0.003 8 clean
BRACKET C0.30 row n 1200 slipped-high 0.98468209145838081 held-low 0.98397117132574174 within-0.003 12 overlap
BRACKET I0.40 triple n 300 slipped-high 0.96825071048642131 held-low 0.96863517421364387 within-0.003 4 clean
BRACKET I0.40 pair n 297 slipped-high 0.9751702011371205 held-low 0.97654610416149024 within-0.003 13 clean
BRACKET I0.40 single n 287 slipped-high 0.98119706925036798 held-low 0.98140452773147446 within-0.003 36 clean
BRACKET I0.40 row n 1200 slipped-high 0.9848494046894225 held-low 0.98343252529216563 within-0.003 55 overlap
R0S-VS-R0 I0.30 differ 67
R0S-VS-R0 C0.30 differ 68
R0S-VS-R0 I0.40 differ 2 6 45 58 70 79 95
ALL-PASS I0.30 no
ALL-PASS I0.40 no
FAIL-INDEX k 2 E-R0 I0.40
FAIL-INDEX k 3 E-C2 I0.40
FAIL-INDEX k 3 E-C6 I0.40
FAIL-INDEX k 5 E-R4 I0.40
FAIL-INDEX k 5 E-R8 I0.40
FAIL-INDEX k 5 E-C2 I0.30 C0.30 I0.40
FAIL-INDEX k 6 E-R0 I0.40
FAIL-INDEX k 6 E-C10 I0.40
FAIL-INDEX k 8 E-C2 C0.30
FAIL-INDEX k 8 E-C10 I0.40
FAIL-INDEX k 9 E-R4 I0.40
FAIL-INDEX k 10 E-R4 I0.40
FAIL-INDEX k 11 E-C10 C0.30 I0.40
FAIL-INDEX k 12 E-R8 I0.40
FAIL-INDEX k 13 E-R4 I0.40
FAIL-INDEX k 15 E-R4 I0.40
FAIL-INDEX k 15 E-C6 C0.30
FAIL-INDEX k 19 E-C6 I0.40
FAIL-INDEX k 21 E-C6 I0.40
FAIL-INDEX k 22 E-R4 I0.40
FAIL-INDEX k 25 E-R4 I0.40
FAIL-INDEX k 26 E-C6 I0.40
FAIL-INDEX k 28 E-R8 I0.40
FAIL-INDEX k 29 E-C2 I0.40
FAIL-INDEX k 30 E-C6 C0.30
FAIL-INDEX k 30 E-C10 I0.40
FAIL-INDEX k 31 E-C2 I0.40
FAIL-INDEX k 31 E-C6 I0.40
FAIL-INDEX k 32 E-C2 I0.40
FAIL-INDEX k 33 E-R4 I0.40
FAIL-INDEX k 33 E-C6 I0.30 C0.30 I0.40
FAIL-INDEX k 33 E-C10 I0.30 I0.40
FAIL-INDEX k 35 E-R8 C0.30 I0.40
FAIL-INDEX k 35 E-C2 I0.40
FAIL-INDEX k 37 E-C6 C0.30 I0.40
FAIL-INDEX k 39 E-R0 I0.30 I0.40
FAIL-INDEX k 39 E-R8 I0.30 I0.40
FAIL-INDEX k 39 E-R0s I0.30 I0.40
FAIL-INDEX k 40 E-R0 I0.40
FAIL-INDEX k 40 E-R0s I0.40
FAIL-INDEX k 41 E-C2 C0.30 I0.40
FAIL-INDEX k 45 E-R0 I0.40
FAIL-INDEX k 46 E-R8 I0.40
FAIL-INDEX k 49 E-C6 I0.40
FAIL-INDEX k 49 E-C10 C0.30 I0.40
FAIL-INDEX k 51 E-C6 I0.30 I0.40
FAIL-INDEX k 52 E-R0 I0.40
FAIL-INDEX k 52 E-C2 I0.30 C0.30 I0.40
FAIL-INDEX k 52 E-R0s I0.40
FAIL-INDEX k 55 E-C6 C0.30
FAIL-INDEX k 56 E-R8 I0.40
FAIL-INDEX k 56 E-C6 I0.40
FAIL-INDEX k 57 E-C6 I0.30 I0.40
FAIL-INDEX k 58 E-R0 I0.40
FAIL-INDEX k 58 E-C2 C0.30
FAIL-INDEX k 59 E-R8 I0.40
FAIL-INDEX k 60 E-C2 C0.30
FAIL-INDEX k 60 E-C6 C0.30
FAIL-INDEX k 61 E-C10 I0.40
FAIL-INDEX k 62 E-R8 C0.30 I0.40
FAIL-INDEX k 63 E-R4 I0.40
FAIL-INDEX k 63 E-C10 I0.40
FAIL-INDEX k 64 E-C6 I0.40
FAIL-INDEX k 66 E-C2 I0.40
FAIL-INDEX k 66 E-C6 I0.40
FAIL-INDEX k 67 E-R0 I0.30 I0.40
FAIL-INDEX k 67 E-R0s I0.40
FAIL-INDEX k 68 E-R0 C0.30
FAIL-INDEX k 70 E-R0 I0.40
FAIL-INDEX k 70 E-C2 C0.30
FAIL-INDEX k 74 E-C6 I0.40
FAIL-INDEX k 76 E-C6 I0.40
FAIL-INDEX k 77 E-R8 I0.40
FAIL-INDEX k 77 E-C6 C0.30
FAIL-INDEX k 78 E-R8 I0.40
FAIL-INDEX k 79 E-R0 I0.40
FAIL-INDEX k 81 E-C2 I0.40
FAIL-INDEX k 81 E-C6 C0.30
FAIL-INDEX k 84 E-C2 I0.40
FAIL-INDEX k 86 E-C10 I0.40
FAIL-INDEX k 88 E-C6 C0.30
FAIL-INDEX k 90 E-C2 C0.30 I0.40
FAIL-INDEX k 90 E-C6 I0.40
FAIL-INDEX k 91 E-C2 I0.30 I0.40
FAIL-INDEX k 92 E-C6 I0.40
FAIL-INDEX k 93 E-C2 I0.40
FAIL-INDEX k 93 E-C10 I0.40
FAIL-INDEX k 94 E-R0 I0.40
FAIL-INDEX k 94 E-R0s I0.40
FAIL-INDEX k 95 E-R0 I0.40
FAIL-INDEX k 99 E-C2 I0.30 I0.40
DESIGNED DC1 E-C6 call (6,0) fate (6,0) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DC1 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,8) +1 | 2pi: H(5,4) +1
DESIGNED DC2 E-C6 call (6,0) (6,4) (6,8) fate (6,0) (6,4) (6,8) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DC2 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DESIGNED DC3 E-C6 call (6,0) fate (6,0) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DC3 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.2: H(5,4) +1, H(5,8) +1
DESIGNED DC4 E-C6 call (6,0) (6,4) (6,8) fate (6,0) (6,4) (6,8) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DC4 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DESIGNED DC5 E-C6 call none fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DC5 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,0) +1, H(5,4) +1, H(5,8) +1
DESIGNED DC6 E-C6 call (6,0) (6,4) fate (6,0) (6,4) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DC6 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.2: H(5,8) +1
DESIGNED DC7 E-C6 call (6,4) (6,8) fate (6,4) (6,8) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DC7 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,0) +1
DESIGNED DC8 E-C2 call (2,0) (2,4) (2,8) fate (2,0) (2,4) (2,8) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DC8 3.4: H(2,0) -1, H(2,4) -1, H(2,8) -1
DESIGNED DC9 E-C10 call (10,0) (10,8) fate (10,0) (10,8) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DC9 3.4: H(10,0) -1, H(10,4) -1, H(10,8) -1 | 6.0: H(9,4) +1
DESIGNED DC10 E-C10 call none fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DC10 3.4: H(10,0) -1, H(10,4) -1, H(10,8) -1 | 6.0: H(9,4) +1 | 2pi: H(9,0) +1, H(9,8) +1
DESIGNED DC11 E-C2 call none fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DC11 3.4: H(2,0) -1, H(2,4) -1, H(2,8) -1 | 6.0: H(1,0) +1, H(1,8) +1 | 2pi: H(1,4) +1
DESIGNED DC12 E-C2 call (2,4) fate (2,4) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DC12 3.4: H(2,0) -1, H(2,4) -1, H(2,8) -1 | 6.0: H(1,0) +1, H(1,8) +1
DESIGNED DC13 E-C6 call (6,0) (6,4) fate (6,0) (6,4) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DC13 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 2pi: H(5,8) +1
DESIGNED DC14 E-C6 call (6,0) (6,4) (6,8) fate (6,0) (6,4) (6,8) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DC14 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1
DESIGNED DR1 E-R4 call none fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DR1 3.6: H(1,4) +1, H(5,4) +1, H(9,4) +1 | 4.5: H(10,4) -1 | 5.8: H(2,4) -1, H(6,4) -1
DESIGNED DR2 E-R4 call none fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DR2 3.6: H(1,4) +1, H(5,4) +1, H(9,4) +1 | 5.3: H(2,4) -1, H(6,4) -1, H(10,4) -1
DESIGNED DR3 E-R4 call none fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DR3 3.6: H(1,4) +1, H(5,4) +1, H(9,4) +1 | 5.3: H(2,4) -1, H(6,4) -1, H(10,4) -1
DESIGNED DR4 E-R0 call none fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DR4 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 5.3: H(2,0) -1, H(6,0) -1, H(10,0) -1
DESIGNED DR5 E-R8 call none fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DR5 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 5.3: H(2,8) -1, H(6,8) -1, H(10,8) -1
DESIGNED DR6 E-R0s call none fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DR6 3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 5.2: H(2,0) -1, H(6,0) -1, H(10,0) -1
DESIGNED DR7 E-R4 call (2,4) fate (2,4) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DR7 3.6: H(1,4) +1, H(5,4) +1, H(9,4) +1 | 5.3: H(6,4) -1, H(10,4) -1
DESIGNED DR8 E-R4 call (2,4) (6,4) fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DR8 3.6: H(1,4) +1, H(5,4) +1, H(9,4) +1 | 5.2: H(10,4) -1 | 6.2: H(2,4) -1, H(6,4) -1
DESIGNED DR9 E-R8 call (6,8) fate (6,8) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DR9 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(2,8) -1 | 5.0: H(10,8) -1
DESIGNED DR10 E-R8 call none fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DR10 3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.5: H(2,8) -1 | 5.0: H(10,8) -1 | 2pi: H(6,8) -1
DESIGNED DI1 E-C6 call none fate none verdict PASS class Pass formed yes
DESIGNED-CROSS DI1 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,0) +1, H(5,8) +1 | 6.2: H(5,4) +1
DESIGNED DI2 E-C6 call (6,4) fate (6,4) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DI2 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,0) +1, H(5,8) +1
DESIGNED DI3 E-R4 call (6,4) fate (6,4) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DI3 3.6: H(1,4) +1, H(5,4) +1, H(9,4) +1 | 4.5: H(2,4) -1 | 5.0: H(10,4) -1
DESIGNED DX1 E-C6 call none fate (6,4) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DX1 3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,0) +1, H(5,8) +1
DESIGNED DX2 E-R4 call none fate (6,4) verdict FAIL class Not erased formed yes
DESIGNED-CROSS DX2 3.6: H(1,4) +1, H(5,4) +1, H(9,4) +1 | 4.5: H(10,4) -1 | 5.0: H(2,4) -1
RETURN I0.30 exact 99 not none
RETURN C0.30 exact 100 not none
RETURN I0.40 exact 95 not none
JOINT I0.30 k 33 E-C6 near no fires pair call (6,0) (6,4) fate (6,0) (6,4)
JOINT I0.30 k 51 E-C6 near no fires triple call (6,0) (6,4) (6,8) fate (6,0) (6,4) (6,8)
JOINT C0.30 k 8 E-C2 near no fires triple call (2,0) (2,4) (2,8) fate (2,0) (2,4) (2,8)
JOINT C0.30 k 15 E-C6 near no fires triple call (6,0) (6,4) (6,8) fate (6,0) (6,4) (6,8)
JOINT C0.30 k 30 E-C6 near no fires pair,triple call (6,0) (6,4) (6,8) fate (6,0) (6,4) (6,8)
JOINT C0.30 k 33 E-C6 near no fires pair call (6,0) (6,4) fate (6,0) (6,4)
JOINT C0.30 k 41 E-C2 near yes fires pair call (2,0) (2,4) fate (2,0) (2,4)
JOINT C0.30 k 60 E-C6 near no fires triple call (6,0) (6,4) (6,8) fate (6,0) (6,4) (6,8)
JOINT C0.30 k 81 E-C6 near no fires triple call (6,0) (6,4) (6,8) fate (6,0) (6,4) (6,8)
JOINT C0.30 k 90 E-C2 near no fires triple call (2,0) (2,4) (2,8) fate (2,0) (2,4) (2,8)
JOINT I0.40 k 41 E-C2 near no fires pair call (2,0) (2,4) fate (2,0) (2,4)
G-COUNTS rule-differ 6 single-differ 59
M-BAND above-window 10 below-window 19
COMPARE column C0.30 differing-lines 1
COMPARE column I0.30 differing-lines 0
COMPARE row C0.30 differing-lines 1
COMPARE row I0.30 differing-lines 1
VERDICT READ
PRIOR A mark F holds yes miss lines 2
PRIOR B mark F holds yes miss lines 1
PRIOR C mark T holds no miss lines 10
PRIOR D mark T holds no miss differing-cells 17
MISS D I0.30 k 67 E-R0s (6,0)
MISS D C0.30 k 68 E-R0s (2,0)
MISS D I0.40 k 2 E-R0s (6,0)
MISS D I0.40 k 6 E-R0s (10,0)
MISS D I0.40 k 40 E-R0 (2,0)
MISS D I0.40 k 40 E-R0s (2,0)
MISS D I0.40 k 70 E-R0s (2,0)
MISS D I0.40 k 95 E-R0s (10,0)
PRIOR E mark T holds yes hit bad 0
PRIOR F mark T holds yes hit clear-joint 10
PRIOR G mark T holds yes hit rule 6 single 59
PRIOR H mark T holds no miss differ 9
MISS H I0.30 k 67
MISS H C0.30 k 68
MISS H I0.40 k 2
MISS H I0.40 k 6
MISS H I0.40 k 45
MISS H I0.40 k 58
MISS H I0.40 k 70
MISS H I0.40 k 79
MISS H I0.40 k 95
PRIOR I mark T holds yes hit lines 0
PRIOR J mark T holds yes hit bad none
PRIOR K mark T holds no miss bad DR8
MISS K DR8
PRIOR L mark T holds yes hit bad 0
PRIOR M mark T holds yes hit exceptions 0
LETTER2 PASS

## What each answer means (named before the run)
- **A, B and C holding.** On fresh τ-only draws to size 0.40, with the junctions either independent or sharing a column offset, the line erase at point B ends as the rule calls, within line counts that the desk scans' measurement width alone would rarely exceed (CAL_ALLOWANCES.out). A miss on A, B or C says the spec is off by more than the scans could resolve, or is missing a part; D, F and M say which.
  - **Missing:** the differing cells say where. Each one's v_j − L_j or τ − 0.9833 says whether it sits at a line or far from one.
  - If A misses while B and C hold, the shared offset added the errors. The rank of each differing cell says whether the triple line was involved.
- **D holding.** The rule's only errors are within 0.0005 of a line, where the scans' step and the turned junction's shift already leave room.
  - **Missing:** a cell more than 0.0005 from every line went the other way. Something the rule leaves out moved it: another junction of the cell or line, another line's cells, or the stored pattern.
- **E holding.** Turning one line in the erase sense never touched a cell off that line, in any set.
- **F holding.** The pair and triple lines found on E-C6's clean row hold on fresh draws, with unequal levels and on all three columns, wherever a line is decided clearly (more than 0.0005 from every line).
  - **Missing:** the joint lines sit somewhere else on spread draws. The listed lines say whether they sit higher or lower.
- **G holding.** The counting part of the spec is needed: without it, more column cells would be called wrong.
  - **Not scorable:** the draws never put two or three column cells between the lines, so the joint part was not tested by the draws. J still tests it on the designed rows.
- **H holding.** Within this letter, the row erase does not depend on whether the rest of the grid is stored. Only two patterns are compared: D1 1111 and D0 1100.
- **I holding.** The new lines, column 2 and row 8, follow the rule as the old lines do. The full grid is symmetric under a shift by four sites, so a miss here would point at something the shift does not carry.
- **J holding.** Mixed levels in a column follow the counting rule:
  - a stiff top cell does not pull a second cell at 0.9740 into holding (DC1);
  - one stiff cell plus two cells between the triple and pair lines hold together (DC2), and they do not when the two are under the triple line (DC3);
  - an unequal triple holds or slips on its lowest cell's side of the triple line (DC4 and DC5);
  - unequal pairs, columns 2 and 10, and the single line on column 2 behave as on column 6;
  - the turned junction and the verticals do not move a call made 0.0014 or more from the line (DI1, DI2).

  **Missing:** the rows that fail say which part of the counting rule is wrong. If DC1 fails, a stiff top cell pulls the pair line lower than the 0.97562 seen with the top cell at 0.9810.
- **K holding.** The row band 0.9828 to 0.9831 shows no joint effect: pairs and triples there, on all three rows and with only row 0 stored, all erase. Stiff cells do not pull cells in the band into holding (DR7, DR8), and row 8's single line sits where row 0's and row 4's do (DR9, DR10).
  - Above 0.98312 a single cell can already fail (the scans' bracket runs to 0.98344), so the designed rows probe the band only up to 0.9831. The rest of it is the single line's own uncertainty, and it lies inside the near band.
  - **Missing:** rows have a joint effect too, in a band the joint check did not reach.
- **L holding.** More spread never turns a cell that held back into one that slips.
- **M holding.** The draws place the triple line within 0.0005 of 0.9691, for lowest cells next to every mix of levels the three sets produced, most of them from C 0.30. By the plain map's arithmetic, that is the line a fab meets first at tight spread.
  - **Missing:** the exceptions say which side.
    - Lowest cells that held below 0.9686 put the line lower, or show it moving with the other two cells' levels; DC13 and DC14 bear on this.
    - Lowest cells that slipped above 0.9696 put it higher.
- **C 0.30's correlation of 0.5** is a design choice, made to put many lines near the triple line. It is not a claim about any process's correlation.
- **If C 0.30's PRED count of lowest cells within 0.002 of 0.9691 is under 6,** the set put fewer lines near the triple line than designed, and M rests mostly on I 0.30 and I 0.40. Letter 3 says so, whatever M reads.
- **DX1 and DX2 (readings).** How far a weak turned junction (0.93) moves each line. A NOT ERASED fate in either says that, at that level, the spec's one-junction form errs on the side of calling a cell erased.
- **For a fab.** These answers place the lines, count where each one bound on these draws, and say whether one junction per cell is enough to call a cell's fate. The triple line sits 0.0091 above the nominal τ. Whether a process can hold it, and what any answer means for a built device, is Tom's reading after the run. Nothing here is a device result.

Nothing here is a device result.
