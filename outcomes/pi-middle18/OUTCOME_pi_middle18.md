# OUTCOME — pi read at the middle bond

Prediction `cf4a3b0638b853362ad38311dc691b8fb065208b71f3547d30554ac9eb4dc3e9`.
Script `c6b671e3eb3399ad606a652fde993366b2b7097f675345637ca54ed42b1bc639`.
Python 3.12.10. NumPy 2.5.3.
Seconds 7.9.

## Letter 0

Letter 0 HOLD.
- prediction hash: HOLD
- seal: HOLD
- card bytes: HOLD
- SAME bytes: HOLD
- card file: HOLD
- SAME file: HOLD
- restore script: HOLD
- restore outcome: HOLD
- WIRE_SYM.out: HOLD
- ground file: HOLD
- X0 file: HOLD
- P3 file: HOLD
- run_parkedB2.py: HOLD
- run_parkedB2.py lines 155-171: HOLD
- pi-tilt prediction: HOLD
- pi-tilt script: HOLD
- pi-tilt outcome: HOLD
- self-test: HOLD
- maps: HOLD
- S map: HOLD
- C map: HOLD
- Q map: HOLD
- A0 on bonds 16 and 20: HOLD
- faces of 16: HOLD
- faces of 20: HOLD
- faces of 18: HOLD
- wind 16: HOLD
- wind 18: HOLD
- wind 20: HOLD
- ground buffer: HOLD
- X0 buffer: HOLD
- P3 buffer: HOLD
- e1 map: HOLD
- S carries 20 to 18: HOLD
- (e, 1, 0, -1) carries 16 to 18: HOLD
- loaded P3 parked: HOLD
- loaded P3 open: HOLD
- loaded P3 closed: HOLD
- loaded ground parked: HOLD
- loaded ground open: HOLD
- loaded ground closed: HOLD
- settled P3: HOLD
- settled C(P3): HOLD
- stabiliser names: HOLD
- stabiliser count: HOLD
- bond 18 (e, 0, 0, +1): HOLD
- bond 18 (mx, 7, 0, -1): HOLD
- bond 18 (my, 0, 0, +1): HOLD
- bond 18 (r180, 7, 0, -1): HOLD
- A0 calls: HOLD
- control: HOLD
- A0 calls after control: HOLD

- wind(16, 1) cells [8, 140]
- wind(18, 1) cells [9, 141]
- wind(20, 1) cells [10, 142]
- S carries bond 16 to bond 14, sign -1, cells [7, 139]
- S carries bond 18 to bond 16, sign -1, cells [8, 140]
- S carries bond 20 to bond 18, sign -1, cells [9, 141]
- (e, 1, 0, -1) carries bond 16 to bond 18, sign -1, cells [9, 141]
- (e, 1, 0, -1) carries bond 18 to bond 20, sign -1, cells [10, 142]
- (e, 1, 0, -1) carries bond 20 to bond 22, sign -1, cells [11, 143]
- A passed to chi, dset and crossing detection equals A0: HOLD (calls 42, bad 0)

Settled parked readings:

- P3 E -199.673205267194 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lam 1.839937e-01 max|g| 9.952181e-10 steps 80
- C(P3) E -199.673205267194 set [8, 9, 10, 140, 141, 142] index 0 zero 1 lam 1.839937e-01 max|g| 9.952181e-10 steps 0

Control, P3 under bond 16:

- category: Erases
- open steps 3408 E -201.902857341462 set [9, 10, 141, 142] angle +170.042663
  - crossings: bond 16 label -1 target X0
- closed steps 0 E -201.902857341462 set [9, 10, 141, 142] angle +170.042663
  - crossings: none
- parked steps 20278 E -200.455783854094 set [9, 10, 141, 142] angle +78.681835
  - crossings: none

## Letter 1

Letter 1 HOLD.

### P3 bond 18

- category: Erases to ground
- final E: -203.646752981719
- chi set: []
- lowest nonzero eigenvalue: 1.894687e-01
- step count: open 3743, closed 0, parked 3490 (sum 7233)
- on cut: open no, closed no
- open landing set: []
- open bond angle: -141.847810 deg, side negative
- crossings:
  - open: bond 16 label -1 target other [9, 141]; bond 20 label -1 target other [9, 141]; bond 18 label +1 target ground
  - closed: none
  - parked: none
- A0 face angles:
  - open face 9: 18 -141.847810 deg, 21 -10.082964 deg, 42 +17.986263 deg, 19 +10.082964 deg
  - open face 141: 282 +17.986263 deg, 285 +10.082964 deg, 18 -141.847810 deg, 283 -10.082964 deg
  - closed face 9: 18 -141.847810 deg, 21 -10.082964 deg, 42 +17.986263 deg, 19 +10.082964 deg
  - closed face 141: 282 +17.986263 deg, 285 +10.082964 deg, 18 -141.847810 deg, 283 -10.082964 deg
  - parked face 9: 18 -45.000000 deg, 21 -45.000000 deg, 42 +45.000000 deg, 19 +45.000000 deg
  - parked face 141: 282 +45.000000 deg, 285 +45.000000 deg, 18 -45.000000 deg, 283 -45.000000 deg
- symmetry residual, deg:
  - open: (e, 0, 0, +1) 0.000e+00, (mx, 7, 0, -1) 8.142e-13, (my, 0, 0, +1) 1.018e-12, (r180, 7, 0, -1) 2.086e-12
  - closed: (e, 0, 0, +1) 0.000e+00, (mx, 7, 0, -1) 8.142e-13, (my, 0, 0, +1) 1.018e-12, (r180, 7, 0, -1) 2.086e-12
  - parked: (e, 0, 0, +1) 0.000e+00, (mx, 7, 0, -1) 6.107e-13, (my, 0, 0, +1) 1.018e-12, (r180, 7, 0, -1) 2.239e-12

### C(P3) bond 18

- category: Erases to ground
- final E: -203.646752981719
- chi set: []
- lowest nonzero eigenvalue: 1.894687e-01
- step count: open 3743, closed 0, parked 3490 (sum 7233)
- on cut: open no, closed no
- open landing set: []
- open bond angle: +141.847810 deg, side positive
- crossings:
  - open: bond 16 label +1 target other [9, 141]; bond 20 label +1 target other [9, 141]; bond 18 label -1 target C(ground)
  - closed: none
  - parked: none
- A0 face angles:
  - open face 9: 18 +141.847810 deg, 21 +10.082964 deg, 42 -17.986263 deg, 19 -10.082964 deg
  - open face 141: 282 -17.986263 deg, 285 -10.082964 deg, 18 +141.847810 deg, 283 +10.082964 deg
  - closed face 9: 18 +141.847810 deg, 21 +10.082964 deg, 42 -17.986263 deg, 19 -10.082964 deg
  - closed face 141: 282 -17.986263 deg, 285 -10.082964 deg, 18 +141.847810 deg, 283 +10.082964 deg
  - parked face 9: 18 +45.000000 deg, 21 +45.000000 deg, 42 -45.000000 deg, 19 -45.000000 deg
  - parked face 141: 282 -45.000000 deg, 285 -45.000000 deg, 18 +45.000000 deg, 283 +45.000000 deg
- symmetry residual, deg:
  - open: (e, 0, 0, +1) 0.000e+00, (mx, 7, 0, -1) 8.142e-13, (my, 0, 0, +1) 1.018e-12, (r180, 7, 0, -1) 2.112e-12
  - closed: (e, 0, 0, +1) 0.000e+00, (mx, 7, 0, -1) 8.142e-13, (my, 0, 0, +1) 1.018e-12, (r180, 7, 0, -1) 2.112e-12
  - parked: (e, 0, 0, +1) 0.000e+00, (mx, 7, 0, -1) 4.071e-13, (my, 0, 0, +1) 1.018e-12, (r180, 7, 0, -1) 2.086e-12

## Letter 2

Letter 2 HOLD.
- settled P3 and the bond-18 settings: HOLD
  - steps: no relax
- C P3 bond 18 vs C(P3) bond 18: HOLD
  - steps: open base C 3743 original 3743; C plus None original minus None; C minus None original plus None; closed base C 0 original 0; C plus None original minus None; C minus None original plus None; parked base C 3490 original 3490; C plus None original minus None; C minus None original plus None

## Letter 3

Letter 3 MISS.

Hits 0. Misses 2. Excluded 0.
- open: [], miss
- final: Erases to ground, miss

## Verdict

The file does not hold.
