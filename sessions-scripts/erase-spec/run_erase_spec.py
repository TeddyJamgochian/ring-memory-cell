"""Sealed runner for PREDICTION_erase_spec.md.

New code, listed here:
- the seven erase arms, including E-R8 and E-C2, and the one-line erase turn
- the hold-versus-slip rule, the near band, the single-only rule, and the PRED block
- the 29 designed rows, the six edge vectors, and the three draw sets
- the column-offset draw, statements A to M, and the line allowances
- the readings declared before the run

Reused where the rule is the same, from the sealed tau_point script: the shift,
the rung tags, the return test (site 0), the seal, the chi check, the loss-rung
reader, the buffer hash, and the library-check launch. Its hash is printed
beside this script's.
Run machinery, not physics: os, sys, subprocess, datetime, time, traceback.
Math libraries are pinned to one thread before NumPy is imported.
"""
import datetime
import hashlib
import math
import os
import subprocess
import sys
import time
import traceback

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TAU = r"C:\Users\Georg\wren-local\lab\tau_point"
DL = r"C:\Users\Georg\Downloads"
LETTER = "PREDICTION_erase_spec.md"
MARKS_NAME = "MARKS_erase_spec.md"
OUTCOME = "OUTCOME_erase_spec.md"
SESSION = "SESSION_erase_spec.md"
TP_RUNNER = os.path.join(TAU, "run_tau_point.py")
EXPECT_LETTER = "973b7fe367175037f5eba53cee073c0e9633c81cea5a4ed47a4b65d4a7563c21"
EXPECT_MARKS = "385051d2e0b3c202d84b211ea5c5bd35052ee906844d9daa9ccd58001f8e2cf6"
EXPECT_TP = "ad2321b4385e0c7fa1add1787c8eeb6ef8ded40b5f51e2f5dffc69429c3778e8"
EXPECT_G = 1.6666666666648284
GROUND_E = -1112.453238188528
N = 12
NB = 288
NS = 144
RATIO = 0.817
TAU0 = 0.96
L_ROW = 0.9833
L_COL = (0.9814, 0.9759, 0.9691)
NEAR = 0.0005
BAND2 = 0.002
BAND3 = 0.003
S2 = math.sqrt(0.5)
TP = 2 * math.pi
RUNGS = [k / 10 for k in range(1, 63)] + [TP]
GX = (2, 6, 10)
GY = (0, 4, 8)
ALL = tuple((x, y) for y in GY for x in GX)
ARMS = ("E-R0", "E-R4", "E-R8", "E-C2", "E-C6", "E-C10", "E-R0s")
COL_ARMS = ("E-C2", "E-C6", "E-C10")
ROW_ARMS = ("E-R0", "E-R4", "E-R8", "E-R0s")
SETS = (("I0.30", 0.30, "I"), ("C0.30", 0.30, "C"), ("I0.40", 0.40, "I"))
LETTERS = "ABCDEFGHIJKLM"
FILES = {
    "SHAPE_LIB.py": (TAU, "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75"),
    "SHAPE_LIB_CHECK.py": (TAU, "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77"),
    "drawing_card_v2.py": (TAU, "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332"),
    "CRITERIA_plain_ffxy.md": (TAU, "8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828"),
    "OUTCOME_tau_point.md": (TAU, "6ee353f3bfdbccfa5cbf484e51b23856fcb099cd466d923a53d709df3e7a4d74"),
    "ES_ANCHORS.py": (HERE, "6f7e0a245abedcd294b57807fb8dcd702e1a20d52e5992cf13023d9311cab14e"),
    "ES_ANCHORS.out": (HERE, "abfbf1766fe7502ae095d8d54e9f06a61ab639324f303912014ba15565c41108"),
    "RULE_REF.py": (HERE, "bbfeef9aecbef110a5331486acc9e30ecf491b118cbba27f99341727b0c886aa"),
    "RULE_REF.out": (HERE, "0f2032caf2286a656686414c1f8cf25687b15725cc9ab338ae67a50144af7b4c"),
    "DECISION_LOG_corr_row.md": (HERE, "782af5f9e564ddff6f324c86bcea2bf90bf1de153d574d49846b55040adc132b"),
    "DECISION_LOG_corr_row_addendum.md": (HERE, "dafb58932016cf679549cb35312da4d10101d0f7947f48b1eb4bcf160cab2980"),
    "CAL_ALLOWANCES.py": (HERE, "3baeda49adb66c2f2a6f47a02063690c5ef3efdc572a009ff19e0599781bc7fe"),
    "CAL_ALLOWANCES.out": (HERE, "9c9dc44c38b2e1ad64f8fc32783d9f1450e6ccddac0e7596a64838b84ba9b9a5"),
    "POSTHOC_RULE_TAUPOINT.py": (HERE, "17e6c61fb4525415f77e2b22d8f9edbe2b83eae2e3b2c92ae9c7faca13b647d2"),
    "POSTHOC_RULE_TAUPOINT.out": (HERE, "4ebb1ac240fe6c631f7a2bc964ef2c6ed77df3412d2617d338c6f06892e307ea"),
    "desk_check_existing_draws_pair.zip": (DL, "b9800c653eb130ec812f5ad0338c30b8d6a5703164e1e59c05f89f9e7db7e279"),
    "desk_check_existing_draws_column.zip": (DL, "f8d2804a4bd5997ef6d6eb11fb95b0fc714a9c4ee81f50f32a64d03b14759659"),
    "desk_rays_erase_tau040.zip": (DL, "39dc88f8a4ecaac8f394865468e4fd3febc7d825c6739a3b51ebaabe789817d0"),
    "desk_rays_roles_tau040.zip": (DL, "3fb6856dadf4f3f9c14bbe6613718c956e0487ee1d2825ddd8bee8a7b2383b65"),
    "desk_joint_erase_tau040.zip": (DL, "a9d72b4545458a39f4cc92da06724fcd4296bf6bdbfbf5b5e4b200ea09040f47"),
    "GROUND_chiralA_H05.npy": (TAU, "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e"),
    "PARKED_3x2_t060.npy": (TAU, "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d"),
}
BUFFERS = {
    "GROUND_chiralA_H05.npy": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "PARKED_3x2_t060.npy": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
GAPS = {
    "PLAIN_FFXY_PROBE.py": "f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a",
    "PARKED_2x2.npy": "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857",
}
DESK_BUF = {
    "P3": "e69da6ae591fd7a6412f8135c1ff09b33ef577313280b4a3b4949db566172248",
    "G": "c9dfc1616226e128ae85b19f86c130920fc43179ec8ef25782db871dd7bee3fe",
    "X": "170f5268785d7a1c00a757729323a8b9446909a1b4503e80547530d6aa7dfb5e",
    "D0 1100": "a6054a61edd768ef093f50791ab060ba9e3e5a5a95beaca76ff15c5459d166eb",
    "D1 1111": "c904c18c1c149a728ffc561829c9c1dc860cbf4c52b238669cd3a301474c0182",
}
D1_SET = (1, 2, 5, 6, 9, 10, 37, 38, 41, 42, 45, 46, 49, 50, 53, 54, 57, 58, 85, 86, 89, 90, 93, 94, 97, 98, 101, 102, 105, 106, 133, 134, 137, 138, 141, 142)
D0_SET = (1, 2, 5, 6, 9, 10, 133, 134, 137, 138, 141, 142)
START_E = {
    "P3": (-1006.617598361622, (8, 9, 10, 140, 141, 142)),
    "G": (-1011.508626095871, ()),
    "X": (-1007.825226825365, (9, 10, 141, 142)),
    "D0 1100": (-1001.078421414984, D0_SET),
    "D1 1111": (-980.853194417774, D1_SET),
}
LAB_R0 = "H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1"
LAB_R4 = "H(1,4) +1, H(2,4) -1, H(5,4) +1, H(6,4) -1, H(9,4) +1, H(10,4) -1"
LAB_R8 = "H(1,8) +1, H(2,8) -1, H(5,8) +1, H(6,8) -1, H(9,8) +1, H(10,8) -1"
LAB_C2 = "H(1,0) +1, H(2,0) -1, H(1,4) +1, H(2,4) -1, H(1,8) +1, H(2,8) -1"
LAB_C6 = "H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1"
LAB_C10 = "H(9,0) +1, H(10,0) -1, H(9,4) +1, H(10,4) -1, H(9,8) +1, H(10,8) -1"
CLEAN_ARM = {
    "E-R0": (-990.860128312507, 0.184776481213, LAB_R0),
    "E-R4": (-990.860128312507, 0.184776481213, LAB_R4),
    "E-R8": (-990.860128312507, 0.184776481213, LAB_R8),
    "E-C2": (-990.608123794709, 0.188157517028, LAB_C2),
    "E-C6": (-990.608123794710, 0.188157517028, LAB_C6),
    "E-C10": (-990.608123794710, 0.188157517028, LAB_C10),
    "E-R0s": (-1011.508626095871, 0.195646480827, LAB_R0),
}
EXPECT_CROSS = {
    "E-R0": "3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.6: H(2,0) -1, H(6,0) -1, H(10,0) -1",
    "E-R4": "3.6: H(1,4) +1, H(5,4) +1, H(9,4) +1 | 4.6: H(2,4) -1, H(6,4) -1, H(10,4) -1",
    "E-R8": "3.6: H(1,8) +1, H(5,8) +1, H(9,8) +1 | 4.6: H(2,8) -1, H(6,8) -1, H(10,8) -1",
    "E-C2": "3.4: H(2,0) -1, H(2,4) -1, H(2,8) -1 | 6.0: H(1,0) +1, H(1,4) +1, H(1,8) +1",
    "E-C6": "3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,0) +1, H(5,4) +1, H(5,8) +1",
    "E-C10": "3.4: H(10,0) -1, H(10,4) -1, H(10,8) -1 | 6.0: H(9,0) +1, H(9,4) +1, H(9,8) +1",
    "E-R0s": "3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(6,0) -1, H(10,0) -1",
}
CELL_TABLE = {
    (2, 0): ((1, 2, 133, 134), 2, 4, (5, 269)),
    (6, 0): ((5, 6, 137, 138), 10, 12, (13, 277)),
    (10, 0): ((9, 10, 141, 142), 18, 20, (21, 285)),
    (2, 4): ((37, 38, 49, 50), 98, 100, (101, 77)),
    (6, 4): ((41, 42, 53, 54), 106, 108, (109, 85)),
    (10, 4): ((45, 46, 57, 58), 114, 116, (117, 93)),
    (2, 8): ((85, 86, 97, 98), 194, 196, (197, 173)),
    (6, 8): ((89, 90, 101, 102), 202, 204, (205, 181)),
    (10, 8): ((93, 94, 105, 106), 210, 212, (213, 189)),
}
LINE_BONDS = {
    "Row 0": (2, 10, 18), "Row 4": (98, 106, 114), "Row 8": (194, 202, 210),
    "Column 2": (4, 100, 196), "Column 6": (12, 108, 204), "Column 10": (20, 116, 212),
}
ARM_META = {
    "E-R0": ("row", 0, +1, "D1 1111"),
    "E-R4": ("row", 4, +1, "D1 1111"),
    "E-R8": ("row", 8, +1, "D1 1111"),
    "E-C2": ("col", 2, -1, "D1 1111"),
    "E-C6": ("col", 6, -1, "D1 1111"),
    "E-C10": ("col", 10, -1, "D1 1111"),
    "E-R0s": ("row", 0, +1, "D0 1100"),
}

def H(x, y):
    return 2 * ((x % N) + N * (y % N))

def V(x, y):
    return H(x, y) + 1

def F(x, y):
    return (x % N) + N * (y % N)

def face_tuple(cell):
    x, y = cell
    return (F(x - 1, y), F(x, y), F(x - 1, y - 1), F(x, y - 1))

def face_set(cell):
    return frozenset(face_tuple(cell))

def line_cells(arm):
    kind, k, _sign, _start = ARM_META[arm]
    if kind == "row":
        return [(x, k) for x in GX]
    return [(k, y) for y in GY]

def slip_last(arm, cell):
    x, y = cell
    return H(x, y) if ARM_META[arm][0] == "row" else H(x - 1, y)

def turned(arm, cell):
    x, y = cell
    return H(x - 1, y) if ARM_META[arm][0] == "row" else H(x, y)

def drive_bonds(arm):
    sign = ARM_META[arm][2]
    return [(turned(arm, c), sign) for c in line_cells(arm)]

def column_of(bond):
    x = (bond // 2) % N
    return x if bond % 2 == 0 else 12 + x

def site_bonds(cell):
    x, y = cell
    return (H(x - 1, y), H(x, y), V(x, y), V(x, y - 1))

def horiz_bonds(cell):
    x, y = cell
    return (H(x - 1, y), H(x, y))

def vert_bonds(cell):
    x, y = cell
    return (V(x, y), V(x, y - 1))

def within(value, level, band):
    return abs(value - level) <= band

def predict(arm, tau):
    cells = line_cells(arm)
    levels = [(c, float(tau[slip_last(arm, c)])) for c in cells]
    if ARM_META[arm][0] == "row":
        called = [c for c, v in levels if v > L_ROW]
        near_cells = [c for c, v in levels if within(v, L_ROW, NEAR)]
        return called, None, levels, near_cells, []
    order = sorted(levels, key=lambda item: (-item[1], item[0][1]))
    vals = [v for _c, v in order]
    j = 0
    for i in (1, 2, 3):
        if vals[i - 1] > L_COL[i - 1]:
            j = i
    called = [order[i][0] for i in range(j)]
    fires = [name for name, i in (("single", 0), ("pair", 1), ("triple", 2)) if vals[i] > L_COL[i]]
    line_near = any(within(vals[i], L_COL[i], NEAR) for i in range(3))
    near_cells = [c for c, _v in levels] if line_near else []
    return called, j, order, near_cells, fires

def single_call(arm, tau):
    if ARM_META[arm][0] == "row":
        return [c for c, v in ((c, float(tau[slip_last(arm, c)])) for c in line_cells(arm)) if v > L_ROW]
    return [c for c in line_cells(arm) if float(tau[slip_last(arm, c)]) > L_COL[0]]

def clean_tau():
    return np.full(NB, TAU0)

def apply_levels(pairs):
    tau = clean_tau()
    for bond, value in pairs:
        tau[bond] = value
    return tau

def col_levels(x, a, b, c):
    return ((H(x - 1, 0), a), (H(x - 1, 4), b), (H(x - 1, 8), c))

def row_levels(y, a, b, c):
    return ((H(2, y), a), (H(6, y), b), (H(10, y), c))

DESIGNED = (
    ("DC1", "E-C6", col_levels(6, 0.9900, 0.9740, 0.9600), {(6, 0)}, True),
    ("DC2", "E-C6", col_levels(6, 0.9900, 0.9700, 0.9700), {(6, 0), (6, 4), (6, 8)}, True),
    ("DC3", "E-C6", col_levels(6, 0.9900, 0.9650, 0.9650), {(6, 0)}, True),
    ("DC4", "E-C6", col_levels(6, 0.9780, 0.9720, 0.9700), {(6, 0), (6, 4), (6, 8)}, True),
    ("DC5", "E-C6", col_levels(6, 0.9780, 0.9720, 0.9680), set(), True),
    ("DC6", "E-C6", col_levels(6, 0.9850, 0.9770, 0.9650), {(6, 0), (6, 4)}, True),
    ("DC7", "E-C6", col_levels(6, 0.9600, 0.9800, 0.9765), {(6, 4), (6, 8)}, True),
    ("DC8", "E-C2", col_levels(2, 0.9700, 0.9700, 0.9700), {(2, 0), (2, 4), (2, 8)}, True),
    ("DC9", "E-C10", col_levels(10, 0.9765, 0.9600, 0.9765), {(10, 0), (10, 8)}, True),
    ("DC10", "E-C10", col_levels(10, 0.9750, 0.9600, 0.9750), set(), True),
    ("DC11", "E-C2", ((H(1, 4), 0.9810),), set(), True),
    ("DC12", "E-C2", ((H(1, 4), 0.9820),), {(2, 4)}, True),
    ("DC13", "E-C6", col_levels(6, 0.9900, 0.9900, 0.9680), {(6, 0), (6, 4)}, True),
    ("DC14", "E-C6", col_levels(6, 0.9900, 0.9900, 0.9700), {(6, 0), (6, 4), (6, 8)}, True),
    ("DR1", "E-R4", ((H(2, 4), 0.9830), (H(6, 4), 0.9830)), set(), True),
    ("DR2", "E-R4", row_levels(4, 0.9830, 0.9830, 0.9830), set(), True),
    ("DR3", "E-R4", row_levels(4, 0.9831, 0.9831, 0.9831), set(), True),
    ("DR4", "E-R0", row_levels(0, 0.9830, 0.9830, 0.9830), set(), True),
    ("DR5", "E-R8", row_levels(8, 0.9830, 0.9830, 0.9830), set(), True),
    ("DR6", "E-R0s", row_levels(0, 0.9830, 0.9830, 0.9830), set(), True),
    ("DR7", "E-R4", row_levels(4, 0.9900, 0.9830, 0.9830), {(2, 4)}, True),
    ("DR8", "E-R4", row_levels(4, 0.9900, 0.9900, 0.9830), {(2, 4), (6, 4)}, True),
    ("DR9", "E-R8", ((H(6, 8), 0.9840),), {(6, 8)}, True),
    ("DR10", "E-R8", ((H(6, 8), 0.9825),), set(), True),
    ("DI1", "E-C6", ((H(5, 4), 0.9800), (H(6, 4), 0.9900)), set(), True),
    ("DI2", "E-C6", ((H(5, 4), 0.9830), (V(6, 4), 0.9300), (V(6, 3), 0.9300)), {(6, 4)}, True),
    ("DI3", "E-R4", ((H(6, 4), 0.9845), (V(6, 4), 0.9900), (V(6, 3), 0.9900)), {(6, 4)}, True),
    ("DX1", "E-C6", ((H(5, 4), 0.9812), (H(6, 4), 0.9300)), set(), False),
    ("DX2", "E-R4", ((H(6, 4), 0.9831), (H(5, 4), 0.9300)), set(), False),
)
EDGES = (
    ("EV1", "E-R4", ((H(2, 4), 0.9833),), set()),
    ("EV2", "E-C6", ((H(5, 0), 0.9814),), set()),
    ("EV3", "E-C6", ((H(5, 0), 0.9759), (H(5, 4), 0.9759)), set()),
    ("EV4", "E-C6", ((H(5, 0), 0.9691), (H(5, 4), 0.9691), (H(5, 8), 0.9691)), set()),
    ("EV5", "E-C6", ((H(5, 0), 0.9760), (H(5, 4), 0.9760), (H(5, 8), 0.9760)), {(6, 0), (6, 4), (6, 8)}),
    ("EV6", "E-C6", ((H(5, 0), 0.9900), (H(5, 4), 0.9692)), {(6, 0)}),
)
J_ROWS = ("DC1", "DC2", "DC3", "DC4", "DC5", "DC6", "DC7", "DC8", "DC9", "DC10", "DC11", "DC12", "DC13", "DC14", "DI1", "DI2")
K_ROWS = ("DR1", "DR2", "DR3", "DR4", "DR5", "DR6", "DR7", "DR8", "DR9", "DR10", "DI3")
READINGS = """## Readings declared before the run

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
"""
CREDIT = (
    "The credit is blended: Tom's direction, including the hold-versus-slip letter on fresh seeds "
    "with sizes from 0.20 to 0.40 and every cell's fate written before the run, counting by event, "
    "the call to test the joint assumption before sealing, his checks of every desk zip against the "
    "raw job lines, his weighing of the triple line for a fab, the two untested areas (mixed levels "
    "across a column's three cells, and the row band from 0.9828 to 0.9833), the swap of draft 1's "
    "0.20 set for a 0.30 set whose physical columns share an offset, and his check of draft 2; "
    "Elsa's desk checks (role ray scans, joint check and sweeps, anchors), the rule as stated, the "
    "correlated set's draw model, the line allowances' calibration, and this text; Grok's tau_point "
    "run and its outcome, which this builds on; and the reviewers' notes on the earlier desk checks. "
    "It builds on tau_point (seal d7784c7d…ee33, outcome 6ee353f3…4d74), pattern_write "
    "(seal 959a3f19…85d3, outcome 8a53ec01…2ca8) and the v2 draw rule (78664457…4bc9). "
    "Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed."
)

L = None
SESS = None
HASH = None
MARKS_HASH = None
IN_FINISH = False
T0 = None
STATE = {
    "stop": None, "runs": 0, "verdict": None, "library": None, "script": None, "tp": None,
    "g096": None, "seed0": None, "seed99": None, "xi0": None, "eta0": None, "zeta0": None,
    "clips": None, "corr": None, "means": [], "pred_hash": None, "pred_lines": [],
    "pred_meta": {}, "clean": None, "designed": {}, "draws": {}, "letter2": [],
    "replay_ok": True, "arrays": None, "marks": None, "marks_note": None,
    "low_count": None, "under6": None, "cross_notes": [], "buf_notes": [],
    "return_clean": None, "dr6_extra": 0,
}

def et_now():
    dt = datetime.datetime.now().astimezone()
    z = dt.strftime("%z")
    if len(z) == 5:
        z = z[:3] + ":" + z[3:]
    return dt.strftime("%Y-%m-%d %H:%M:%S ") + z

def emit(line):
    print(line, flush=True)
    if SESS is not None:
        SESS.write(line + "\n")
        SESS.flush()

def sha_path(path):
    raw = open(path, "rb").read()
    return hashlib.sha256(raw).hexdigest(), raw

def counts(raw):
    return raw.count(b"\r"), raw.count(b"\n")

def seed_of(label):
    return int(hashlib.sha256((HASH + ":" + label).encode("ascii")).hexdigest()[:16], 16)

def stop(msg):
    STATE["stop"] = msg
    emit("STOP %s" % msg)
    if os.environ.get("ERASESPEC_MODE") in ("preflight", "selftest"):
        raise SystemExit(1)
    finish(1)

def require(ok, msg):
    if not ok:
        emit("REQUIRE FAIL %s" % msg)
        stop(msg)

def fmt_cells(cells):
    return " ".join("(%d,%d)" % (c[0], c[1]) for c in cells) or "none"

def fmt_faces(faces):
    return "[" + ", ".join(str(int(x)) for x in faces) + "]"

def labels_of(net):
    if net is None:
        return None
    return L.fmt(L.as_dict(net))

def phase_buf(ph):
    return hashlib.sha256(np.ascontiguousarray(ph, dtype=np.float64).tobytes()).hexdigest()

def chi_ok(ph0, ph1, lab):
    delta = (L.chi(ph1) - L.chi(ph0)).astype(np.int64)
    pred = np.asarray(lab, dtype=np.int64) @ np.asarray(L.WIND, dtype=np.int64)
    return bool(np.array_equal(delta, pred))

def lam_of(ev):
    above = ev[ev > 1e-9]
    if above.size == 0:
        return float("nan")
    return float(above[0])

def tag_of(value):
    if value is None:
        return "Return"
    if abs(value - TP) < 1e-12:
        return "2pi"
    return "%.1f" % value

def shift(ph, dx, dy):
    out = np.empty_like(ph)
    for site in range(N * N):
        x, y = site % N, site // N
        out[((x + dx) % N) + N * ((y + dy) % N)] = ph[site]
    return out

def do_relax(ph, amp, setting):
    STATE["runs"] += 1
    try:
        q, lab, _n = L.relax(ph, amp, setting)
    except RuntimeError as ex:
        if "relax cap" not in str(ex):
            raise
        return None, None, True, False
    return q, lab, False, chi_ok(ph, q, lab)

def make_setting(name, tau):
    jay = np.ones(NB)
    jay[1::2] = RATIO
    return L.Setting(name, J=jay, tau=np.array(tau, dtype=float, copy=True))

def settle(ph, setting):
    q, lab, capped, ok = do_relax(ph, L.A0, setting)
    rec = {"name": None, "capped": capped, "usable": ok, "ph": None, "E": None, "set": None,
           "index": None, "zero": None, "l1": None, "labels": None, "buf": None, "formed": False}
    if capped or q is None:
        return None, rec
    index, zero, ev = L.index_zero(q, setting)
    faces = tuple(int(x) for x in L.dset(q))
    rec.update({
        "ph": q, "E": float(L.energy(q, L.A0, setting)), "set": faces,
        "index": int(index), "zero": int(zero), "l1": lam_of(ev),
        "labels": labels_of(lab), "buf": phase_buf(q), "usable": ok, "capped": False,
    })
    return q, rec

def formed(rec, expect_set):
    return (not rec["capped"]) and rec["set"] == tuple(expect_set) and rec["index"] == 0 and rec["zero"] == 1

def pattern_cells(key):
    if key == "D0 1100":
        return [(10, 0), (6, 0), (2, 0)]
    if key == "D1 1111":
        return list(ALL)
    raise KeyError(key)

def expect_set(key):
    return START_E[key][1]

def loss_of(cell, steps):
    faces = face_set(cell)
    if steps and faces <= steps[-1][1]:
        return None
    hb = horiz_bonds(cell)
    vb = vert_bonds(cell)
    crossed = set()
    for bonds, faces_now, tag in steps:
        for bond in hb + vb:
            if bond in bonds:
                crossed.add(bond)
        if not (faces & faces_now):
            hv = all(bond in crossed for bond in hb)
            vv = all(bond in crossed for bond in vb)
            if vv and not hv:
                side = "vertical"
            elif hv and not vv:
                side = "horizontal"
            else:
                side = "other"
            return side, tag, tuple(sorted(crossed))
    return "other", None, tuple(sorted(crossed))

def side_text(cell, item):
    if item is None:
        return "cell (%d,%d) unresolved" % cell
    side, rung, bonds = item
    names = ", ".join(L.bname(b) for b in bonds) or "none"
    rung_s = "-" if rung is None else rung
    return "cell (%d,%d) %s, loss rung %s, site bonds crossed by then: %s" % (cell[0], cell[1], side, rung_s, names)

def cell_report(cell, arm, start_faces, end_faces):
    faces = face_set(cell)
    on_line = cell in line_cells(arm)
    kept = tuple(sorted(faces & set(end_faces)))
    if on_line:
        fate = "ERASED" if not kept else "NOT ERASED"
        return fate, kept
    start_kept = tuple(sorted(faces & set(start_faces)))
    fate = "KEPT" if kept == start_kept else "CHANGED"
    return fate, kept

def classify(arm, start_faces, end_faces, index, zero, capped, usable):
    if capped or (not usable) or index is None or index != 0 or zero is None or zero != 1:
        return "Unclassified"
    start_fs = set(start_faces)
    end_fs = set(end_faces)
    line = line_cells(arm)
    for cell in ALL:
        if cell in line:
            continue
        faces = face_set(cell)
        if faces <= start_fs and not faces <= end_fs:
            return "Lost"
    if any(face_set(cell) & end_fs for cell in line):
        return "Not erased"
    if end_fs - start_fs:
        return "Stray"
    want = set() if arm == "E-R0s" else start_fs - set().union(*(face_set(c) for c in line))
    if end_fs == want:
        return "Pass"
    return "No class"

def turn(start, setting, arm):
    bonds = drive_bonds(arm)
    ph = start.copy()
    steps = []
    events = []
    net = np.zeros(NB, dtype=int)
    seen = np.zeros(NB, dtype=bool)
    usable = True
    rung_hits = {b: [] for b, _s in bonds}
    slip_hits = {slip_last(arm, c): [] for c in line_cells(arm)}
    for t in list(RUNGS) + [None]:
        amp = L.A0.copy()
        if t is not None:
            for bond, sign in bonds:
                amp[bond] += sign * t
        q, lab, capped, ok = do_relax(ph, amp, setting)
        tag = tag_of(t)
        if capped or q is None:
            return None, net, " | ".join(events) or "none", steps, True, False, 0, 0, rung_hits, slip_hits
        if not ok:
            usable = False
        net = net + lab
        nz = np.flatnonzero(lab)
        seen[nz] = True
        if lab.any():
            events.append("%s: %s" % (tag, L.fmt(L.as_dict(lab))))
            for bond in nz:
                sign = int(lab[bond])
                if bond in rung_hits:
                    rung_hits[bond].append((tag, sign))
                if bond in slip_hits:
                    slip_hits[bond].append((tag, sign))
        steps.append((set(int(b) for b in nz), frozenset(int(f) for f in L.dset(q)), tag))
        ph = q
    n_nz = int(sum(np.count_nonzero(lab) for lab, _s, _t in ((None, None, None),)))
    n_nz = int(sum(len(item[0]) for item in steps))
    n_cancel = int(np.count_nonzero(seen & (net == 0)))
    return ph, net, " | ".join(events) or "none", steps, False, usable, n_nz, n_cancel, rung_hits, slip_hits

def blank_arm(arm):
    return {"arm": arm, "verdict": "FAIL", "class": "Unclassified", "ran": False, "cross": "not run",
            "E": None, "index": None, "zero": None, "l1": None, "labels": None, "n_nz": 0,
            "n_cancel": 0, "buf": None, "added": (), "lost_faces": (), "stray": (), "partial": (),
            "lost": [], "capped": True, "usable": False, "start_faces": (), "end_faces": None,
            "slip_hits": {}, "ret": None}

def run_arm(arm, start_ph, start_faces, setting):
    if start_ph is None:
        rec = blank_arm(arm)
        rec["start_faces"] = tuple(start_faces)
        return rec
    ph, net, cross, steps, capped, usable, n_nz, n_cancel, _rung, slip_hits = turn(start_ph, setting, arm)
    if capped or ph is None:
        rec = blank_arm(arm)
        rec.update({"ran": True, "cross": cross, "start_faces": tuple(start_faces), "n_nz": n_nz,
                    "n_cancel": n_cancel, "slip_hits": slip_hits})
        return rec
    end = tuple(int(f) for f in L.dset(ph))
    index, zero, ev = L.index_zero(ph, setting)
    cls = classify(arm, start_faces, end, int(index), int(zero), False, usable)
    start_fs = set(start_faces)
    end_fs = set(end)
    lost = []
    line = set(tuple(c) for c in line_cells(arm))
    for cell in ALL:
        if cell in line:
            continue
        faces = face_set(cell)
        if faces <= start_fs and not faces <= set(end):
            lost.append((cell, loss_of(cell, steps)))
    partial = []
    for cell in ALL:
        n = len(face_set(cell) & end_fs)
        if 0 < n < 4:
            partial.append(cell)
    return {
        "arm": arm, "verdict": "PASS" if cls == "Pass" else "FAIL", "class": cls, "ran": True,
        "cross": cross, "E": float(L.energy(ph, L.A0, setting)), "index": int(index), "zero": int(zero),
        "l1": lam_of(ev), "labels": labels_of(net), "n_nz": n_nz, "n_cancel": n_cancel,
        "buf": phase_buf(ph), "added": tuple(sorted(end_fs - start_fs)),
        "lost_faces": tuple(sorted(start_fs - end_fs)), "stray": tuple(sorted(end_fs - start_fs)),
        "partial": tuple(partial), "lost": lost, "capped": False, "usable": usable,
        "start_faces": tuple(start_faces), "end_faces": end, "slip_hits": slip_hits,
        "ret": None, "_ph": ph,
    }

def attach_return(rec, g_ph, setting):
    if rec.get("_ph") is None or g_ph is None:
        rec["ret"] = None
        return
    d_energy = float(L.energy(rec["_ph"], L.A0, setting) - L.energy(g_ph, L.A0, setting))
    delta = (rec["_ph"] - g_ph) - (rec["_ph"][0] - g_ph[0])
    delta = (delta + np.pi) % (2.0 * np.pi) - np.pi
    dph = float(np.abs(delta).max())
    rec["ret"] = {"dE": d_energy, "dph": dph, "exact": abs(d_energy) <= 1e-9 and dph <= 1e-6}

def drop_ph(rec):
    rec.pop("_ph", None)

def rule_check():
    bad = []
    for name, arm, pairs, called, _scored in DESIGNED:
        got, _j, _order, _near, _fires = predict(arm, apply_levels(pairs))
        if set(got) != set(called):
            bad.append("%s got %s want %s" % (name, fmt_cells(got), fmt_cells(sorted(called))))
    for name, arm, pairs, called in EDGES:
        got, _j, _order, _near, _fires = predict(arm, apply_levels(pairs))
        if set(got) != set(called):
            bad.append("%s got %s want %s" % (name, fmt_cells(got), fmt_cells(sorted(called))))
    if bad:
        for item in bad:
            emit("RULE FAIL %s" % item)
        stop("rule code")
    emit("RULE designed 29 edge 6 PASS")

def bond_check():
    for cell, (faces, left, right, verts) in CELL_TABLE.items():
        geom = face_tuple(cell)
        require(frozenset(geom) == frozenset(faces), "faces %s geom %s letter %s" % (cell, geom, faces))
        if geom != faces:
            emit("FACES %s letter %s geom %s same set" % (cell, faces, geom))
        require(H(cell[0] - 1, cell[1]) == left and H(cell[0], cell[1]) == right, "H %s" % (cell,))
        require((V(cell[0], cell[1]), V(cell[0], cell[1] - 1)) == verts, "V %s" % (cell,))
    got_lines = {
        "Row 0": tuple(H(x - 1, 0) for x in GX),
        "Row 4": tuple(H(x - 1, 4) for x in GX),
        "Row 8": tuple(H(x - 1, 8) for x in GX),
        "Column 2": tuple(H(2, y) for y in GY),
        "Column 6": tuple(H(6, y) for y in GY),
        "Column 10": tuple(H(10, y) for y in GY),
    }
    for name, bonds in LINE_BONDS.items():
        require(got_lines[name] == bonds, "line %s" % name)
        emit("LINE %s %s" % (name, " ".join(str(b) for b in bonds)))
    for arm in ARMS:
        cells = line_cells(arm)
        turned_b = tuple(turned(arm, c) for c in cells)
        slip = tuple((slip_last(arm, c), c) for c in cells)
        emit("ARM-BONDS %s turned %s slip %s" % (
            arm, " ".join(str(b) for b in turned_b),
            " ".join("%d (%d,%d)" % (b, c[0], c[1]) for b, c in slip)))
        if ARM_META[arm][0] == "row":
            require(turned_b == LINE_BONDS["Row %d" % ARM_META[arm][1]], "turned %s" % arm)
        else:
            require(turned_b == LINE_BONDS["Column %d" % ARM_META[arm][1]], "turned %s" % arm)
    emit("BONDS PASS")

def g_of():
    th = np.linspace(0, np.pi, 400001)
    return float(np.max(np.sin(th) / np.sqrt(1.0 - TAU0 * np.sin(th / 2.0) ** 2)))

def settings_check(ground):
    iso = L.Setting("iso tau 0.96", J=np.ones(NB), tau=np.full(NB, TAU0))
    ref = L.setting("tau", 0.96, "all")
    for field in ("J", "w", "tau", "beta"):
        require(np.array_equal(getattr(iso, field), getattr(ref, field)), "iso " + field)
    q, rec = settle(ground, iso)
    require(q is not None and abs(rec["E"] - GROUND_E) <= 1e-9 and rec["set"] == (), "iso ground")
    emit("SETTINGS iso PASS E %.12f set %s" % (rec["E"], fmt_faces(rec["set"])))
    clean = make_setting("clean", clean_tau())
    emit("J bonds 18 %.3f 20 %.3f 21 %.3f 285 %.3f" % (clean.J[18], clean.J[20], clean.J[21], clean.J[285]))
    require(clean.J[18] == 1 and clean.J[20] == 1 and clean.J[21] == RATIO and clean.J[285] == RATIO, "clean J")
    return clean

def build_clean(parked, ground, setting):
    p3, rec_p = settle(parked, setting)
    g, rec_g = settle(ground, setting)
    at = L.A0.copy()
    at[16] = L.A0[16] + np.pi
    xt, lab_t, cap_t, ok_t = do_relax(p3, at, setting)
    require(not cap_t and xt is not None, "X tilt")
    x, rec_x = settle(xt, setting)
    rec_x["tilt"] = labels_of(lab_t)
    starts = {"P3": rec_p, "G": rec_g, "X": rec_x}
    tw = {c: shift(x, c[0] - 10, c[1] - 0) - shift(g, c[0] - 10, c[1] - 0) for c in ALL}
    phases = {"P3": p3, "G": g, "X": x}
    for key in ("D0 1100", "D1 1111"):
        acc = g + sum((tw[c] for c in pattern_cells(key)), np.zeros_like(g))
        ph, rec = settle(acc, setting)
        starts[key] = rec
        phases[key] = ph
    for name, rec in starts.items():
        rec["name"] = name
        emit("START %s E %s set %s index %s zero %s labels %s buf %s%s" % (
            name, "-" if rec["E"] is None else "%.12f" % rec["E"], fmt_faces(rec["set"] or ()),
            rec["index"], rec["zero"], rec["labels"], rec["buf"] or "-",
            (" tilt %s" % rec["tilt"]) if rec.get("tilt") is not None else ""))
        exp_e, exp_set = START_E[name]
        require(rec["E"] is not None and abs(rec["E"] - exp_e) <= 1e-9, "start E %s" % name)
        require(rec["set"] == tuple(exp_set) and rec["index"] == 0 and rec["zero"] == 1, "start form %s" % name)
        if name == "X":
            require(rec["tilt"] == "H(8,0) -1" and rec["labels"] == "none", "X labels")
        else:
            require(rec["labels"] == "none", "start labels %s" % name)
        same = rec["buf"] == DESK_BUF[name]
        STATE["buf_notes"].append("%s %s" % (name, "same" if same else "differs"))
        emit("BUFFER READ %s %s desk %s" % (name, rec["buf"], DESK_BUF[name]))
    arms = {}
    for arm in ARMS:
        key = ARM_META[arm][3]
        rec = run_arm(arm, phases[key], starts[key]["set"], setting)
        if arm == "E-R0s":
            attach_return(rec, phases["G"], setting)
        drop_ph(rec)
        arms[arm] = rec
        emit_arm(rec)
        exp_e, exp_l, exp_lab = CLEAN_ARM[arm]
        require(rec["verdict"] == "PASS", "clean pass %s" % arm)
        require(abs(rec["E"] - exp_e) <= 1e-9, "clean E %s" % arm)
        require(abs(rec["l1"] - exp_l) <= 1e-9, "clean l1 %s" % arm)
        require(rec["labels"] == exp_lab, "clean labels %s" % arm)
        if rec["cross"] == EXPECT_CROSS[arm]:
            STATE["cross_notes"].append("%s same" % arm)
            emit("CROSS READ %s same" % arm)
        else:
            STATE["cross_notes"].append("%s differs" % arm)
            emit("CROSS READ %s differs" % arm)
            emit("CROSS GOT %s" % rec["cross"])
            emit("CROSS DESK %s" % EXPECT_CROSS[arm])
    ret = arms["E-R0s"]["ret"]
    require(ret is not None and ret["exact"], "return")
    STATE["return_clean"] = ret
    emit("RETURN E-R0s dE %.6e dph %.6e EXACT" % (ret["dE"], ret["dph"]))
    return {"starts": starts, "arms": arms, "phases": phases, "setting_name": setting.name}

def emit_arm(rec, prefix=""):
    lost = " ".join(side_text(cell, item) for cell, item in rec["lost"]) or "-"
    ret = ""
    if rec.get("ret") is not None:
        item = rec["ret"]
        ret = " RETURN dE %.6e dph %.6e %s" % (item["dE"], item["dph"], "EXACT" if item["exact"] else "NOT EXACT")
    emit("%sARM %s %s class %s added %s lost-faces %s lost %s not-erased %s partial %s stray %s E %s index %s zero %s l1 %s net %s nz %s cancel %s buf %s usable %s%s" % (
        prefix, rec["arm"], rec["verdict"], rec["class"], fmt_faces(rec["added"]), fmt_faces(rec["lost_faces"]),
        lost, fmt_cells(not_erased_cells(rec)), fmt_cells(rec["partial"]), fmt_faces(rec["stray"]),
        "-" if rec["E"] is None else "%.12f" % rec["E"], rec["index"], rec["zero"],
        "-" if rec["l1"] is None else "%.12f" % rec["l1"], rec["labels"], rec["n_nz"], rec["n_cancel"],
        rec["buf"] or "-", rec["usable"], ret))
    emit("%sCROSS %s %s" % (prefix, rec["arm"], rec["cross"]))

def not_erased_cells(rec):
    if rec["end_faces"] is None:
        return []
    end = set(rec["end_faces"])
    return [c for c in line_cells(rec["arm"]) if face_set(c) & end]

def check_files():
    arrays = {}
    for name, (folder, exp) in FILES.items():
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            emit("HASH %s FAIL missing" % name)
            stop("hash %s" % name)
        got, _raw = sha_path(path)
        if got != exp:
            emit("HASH %s FAIL %s" % (name, got))
            stop("hash %s" % name)
        emit("HASH %s PASS" % name)
    for name, exp in BUFFERS.items():
        arr = np.load(os.path.join(TAU, name))
        got = hashlib.sha256(np.ascontiguousarray(arr).tobytes()).hexdigest()
        if got != exp:
            emit("BUFFER %s FAIL" % name)
            stop("buffer %s" % name)
        emit("BUFFER %s PASS" % name)
        arrays[name] = np.array(arr, dtype=float, copy=True)
    for name, exp in GAPS.items():
        got, _raw = sha_path(os.path.join(TAU, name))
        emit("GAP %s %s %s" % (name, got, "PASS" if got == exp else "DIFFERS"))
    return arrays

def library_check():
    proc = subprocess.Popen(
        [sys.executable, "-u", os.path.join(TAU, "SHAPE_LIB_CHECK.py")],
        cwd=TAU, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
        errors="replace", env=os.environ.copy())
    last = ""
    for line in proc.stdout:
        line = line.rstrip("\r\n")
        emit(line)
        if line.strip():
            last = line.strip()
    code = proc.wait()
    if code == 0 and last.startswith("ALL PASS"):
        STATE["library"] = last
        emit("LIBRARY ALL PASS")
        return
    stop("library check")

def load_library():
    global L
    got, _raw = sha_path(os.path.join(TAU, "SHAPE_LIB.py"))
    require(got == FILES["SHAPE_LIB.py"][1], "library import hash")
    sys.path.insert(0, TAU)
    import SHAPE_LIB as lib
    L = lib

def draw_pack(k):
    rng = np.random.default_rng(seed_of("erasespec:%d" % k))
    xi = rng.standard_normal(NB)
    eta = rng.standard_normal(NB)
    zeta = rng.standard_normal(24)
    return xi, eta, zeta

def tau_of(kind, size, eta, zeta):
    if kind == "I":
        return TAU0 + 0.03 * size * np.clip(eta, -3, 3)
    u = S2 * zeta[np.array([column_of(b) for b in range(NB)])] + S2 * eta
    return TAU0 + 0.03 * 0.30 * np.clip(u, -3, 3), u

def build_draws():
    packs = []
    taus = {name: [] for name, _s, _k in SETS}
    us = []
    clip_eta = 0
    clip_u = 0
    for k in range(100):
        xi, eta, zeta = draw_pack(k)
        packs.append((xi, eta, zeta))
        clip_eta += int(np.count_nonzero(np.abs(eta) > 3))
        for name, size, kind in SETS:
            if kind == "I":
                taus[name].append(tau_of("I", size, eta, zeta))
            else:
                tau, u = tau_of("C", size, eta, zeta)
                taus[name].append(tau)
                us.append(u)
                clip_u += int(np.count_nonzero(np.abs(u) > 3))
    return packs, taus, us, clip_eta, clip_u

def pearson(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    a = a - a.mean()
    b = b - b.mean()
    den = math.sqrt(float((a * a).sum() * (b * b).sum()))
    if den == 0:
        return float("nan")
    return float((a * b).sum() / den)

def correlations(us):
    col_a, col_b, nb_a, nb_b = [], [], [], []
    for u in us:
        for x in range(N):
            for y in range(N):
                col_a.append(u[H(x, y)])
                col_b.append(u[H(x, (y + 4) % N)])
                nb_a.append(u[H(x, y)])
                nb_b.append(u[H((x + 1) % N, y)])
    return pearson(col_a, col_b), pearson(nb_a, nb_b)

def h_site():
    bonds = []
    for x in GX:
        for y in GY:
            bonds.append(H(x - 1, y))
            bonds.append(H(x, y))
    return bonds

def v_site():
    bonds = []
    for x in GX:
        for y in GY:
            bonds.append(V(x, y))
            bonds.append(V(x, y - 1))
    return bonds

def batch_means(taus):
    hb, vb = h_site(), v_site()
    lines = []
    for name, _size, _kind in SETS:
        stack = np.vstack(taus[name])
        line = "MEAN %s Hsite %.17g Vsite %.17g all %.17g" % (
            name, stack[:, hb].mean(), stack[:, vb].mean(), stack.mean())
        lines.append(line)
        STATE["means"].append(line)
        emit(line)
    return lines

def pred_line(name, k, arm, tau):
    called, _j, order, near_cells, fires = predict(arm, tau)
    cells = line_cells(arm)
    called_s = fmt_cells([c for c in cells if c in set(map(tuple, called))])
    near_s = "yes" if near_cells else "no"
    slips = " ".join("(%d,%d) %.17g" % (c[0], c[1], float(tau[slip_last(arm, c)])) for c in cells)
    if ARM_META[arm][0] == "col":
        fire_s = ",".join(fires) if fires else "none"
        return "PRED %s k %d %s call %s fires %s near %s | slip-last %s" % (
            name, k, arm, called_s, fire_s, near_s, slips)
    return "PRED %s k %d %s call %s near %s | slip-last %s" % (name, k, arm, called_s, near_s, slips)

def pred_block(taus):
    lines = []
    for name, _size, _kind in SETS:
        for k in range(100):
            for arm in ARMS:
                lines.append(pred_line(name, k, arm, taus[name][k]))
    return lines

def pred_counts(taus):
    lines = []
    low = []
    for name, _size, _kind in SETS:
        for arm in ARMS:
            fail_n = 0
            cell_n = 0
            joint = []
            near = []
            for k in range(100):
                called, _j, order, near_cells, fires = predict(arm, taus[name][k])
                if called:
                    fail_n += 1
                    cell_n += len(called)
                if ARM_META[arm][0] == "col":
                    single = "single" in fires
                    pair = "pair" in fires
                    triple = "triple" in fires
                    if (pair or triple) and not single:
                        joint.append("%s k %d %s" % (arm, k, ",".join(fires)))
                    vals = [v for _c, v in order]
                    if within(vals[2], L_COL[2], BAND2):
                        low.append((name, k, arm, vals[2]))
                for c in near_cells:
                    near.append("%s k %d (%d,%d)" % (arm, k, c[0], c[1]))
            emit("COUNT %s %s lines-called-fail %d cells-called-not-erased %d" % (name, arm, fail_n, cell_n))
            if ARM_META[arm][0] == "col":
                emit("COUNT %s %s joint-only %d" % (name, arm, len([j for j in joint if j.startswith(arm)])))
            lines.append((name, arm, fail_n, cell_n))
        if name == "C0.30":
            mine = [item for item in low if item[0] == "C0.30"]
            STATE["low_count"] = len(mine)
            STATE["under6"] = len(mine) < 6
            emit("COUNT C0.30 lowest-within-0.002 %d under-6 %s" % (len(mine), "yes" if STATE["under6"] else "no"))
            for item in mine:
                emit("LOW %s k %d %s v3 %.17g" % (item[0], item[1], item[2], item[3]))
    STATE["pred_meta"]["low_all"] = low
    return lines

def arm_detail_lines(name, k, arm, rec, tau):
    called, j, order, near_cells, fires = predict(arm, tau)
    called_set = set(map(tuple, called))
    near_set = set(map(tuple, near_cells))
    rank = {}
    vjl = None
    if order and ARM_META[arm][0] == "col":
        ranked = order if j is not None else order
        vals = [v for _c, v in ranked]
        vjl = tuple(vals[i] - L_COL[i] for i in range(3))
        for i, (c, _v) in enumerate(ranked):
            rank[tuple(c)] = i + 1
    lines = []
    if rec["end_faces"] is None:
        lines.append("CELL %s k %d %s no-end" % (name, k, arm))
        return lines
    for cell in line_cells(arm):
        fate, kept = cell_report(cell, arm, rec["start_faces"], rec["end_faces"])
        call = "NOT ERASED" if tuple(cell) in called_set else "ERASED"
        near = "yes" if tuple(cell) in near_set else "no"
        agree = "AGREE" if call == fate else "DIFFER"
        bonds = site_bonds(cell)
        taus = " ".join("%.17g" % float(tau[b]) for b in bonds)
        extra = ""
        if ARM_META[arm][0] == "col":
            extra = " rank %s v-L %.17g %.17g %.17g" % (rank.get(tuple(cell), "-"), vjl[0], vjl[1], vjl[2])
        else:
            extra = " slip-minus %.17g" % (float(tau[slip_last(arm, cell)]) - L_ROW)
        slip_b = slip_last(arm, cell)
        hits = rec["slip_hits"].get(slip_b, [])
        cross = "slip-cross none" if not hits else "slip-cross " + ",".join("%s %+d" % h for h in hits)
        faces = "faces " + ("none" if not kept else " ".join(str(x) for x in kept))
        lines.append("CELL %s k %d %s (%d,%d) call %s fate %s %s near %s tau %s %s %s %s" % (
            name, k, arm, cell[0], cell[1], call, fate, agree, near, taus, extra.strip(), cross, faces))
    for cell in ALL:
        if cell in line_cells(arm):
            continue
        fate, kept = cell_report(cell, arm, rec["start_faces"], rec["end_faces"])
        if fate == "CHANGED":
            start_kept = tuple(sorted(face_set(cell) & set(rec["start_faces"])))
            lines.append("CHANGED %s k %d %s (%d,%d) start %s end %s" % (
                name, k, arm, cell[0], cell[1], fmt_faces(start_kept), fmt_faces(kept)))
    return lines

def run_one(name, k, arm, start_ph, start_faces, setting, tau, g_ph):
    rec = run_arm(arm, start_ph, start_faces, setting)
    if arm == "E-R0s":
        attach_return(rec, g_ph, setting)
    drop_ph(rec)
    emit_arm(rec, "%s k %d " % (name, k))
    for line in arm_detail_lines(name, k, arm, rec, tau):
        emit(line)
    return rec

def start_ok(rec, key):
    return formed(rec, expect_set(key))

def run_draw_row(name, k, tau, clean_ph, ground):
    setting = make_setting("%s k %d" % (name, k), tau)
    g, rec_g = settle(ground, setting)
    d0, rec_d0 = settle(clean_ph["D0 1100"], setting)
    d1, rec_d1 = settle(clean_ph["D1 1111"], setting)
    starts = {"G": rec_g, "D0 1100": rec_d0, "D1 1111": rec_d1}
    phases = {"G": g, "D0 1100": d0, "D1 1111": d1}
    bits = []
    ok = True
    for key, rec in starts.items():
        rec["formed"] = start_ok(rec, key)
        if not rec["formed"]:
            ok = False
            bits.append("%s set %s index %s zero %s capped %s" % (
                key, fmt_faces(rec["set"] or ()), rec["index"], rec["zero"], rec["capped"]))
        emit("START %s k %d %s E %s set %s index %s zero %s buf %s %s" % (
            name, k, key, "-" if rec["E"] is None else "%.12f" % rec["E"], fmt_faces(rec["set"] or ()),
            rec["index"], rec["zero"], rec["buf"] or "-", "FORMED" if rec["formed"] else "LEFT-OUT"))
    arms = {}
    if ok:
        for arm in ARMS:
            key = ARM_META[arm][3]
            arms[arm] = run_one(name, k, arm, phases[key], starts[key]["set"], setting, tau, phases["G"])
    else:
        emit("DRAW %s k %d LEFT-OUT %s" % (name, k, "; ".join(bits)))
    for rec in starts.values():
        rec.pop("ph", None)
    return {"set": name, "k": k, "scored": ok, "left": "; ".join(bits), "starts": starts, "arms": arms, "tau": tau}

def replay_match(old, new):
    return (old["E"] == new["E"] and old["end_faces"] == new["end_faces"]
            and old["labels"] == new["labels"] and old["cross"] == new["cross"] and old["buf"] == new["buf"])

def letter2(taus, clean_ph, ground):
    notes = []
    ok = True
    for name in ("C0.30", "I0.40"):
        kind = "C" if name.startswith("C") else "I"
        size = 0.30 if name.endswith("0.30") else 0.40
        for k in (0, 99):
            xi, eta, zeta = draw_pack(k)
            if kind == "I":
                tau = tau_of("I", size, eta, zeta)
            else:
                tau, _u = tau_of("C", size, eta, zeta)
            same = np.array_equal(tau, taus[name][k])
            emit("REBUILD TAU %s k %d %s" % (name, k, "MATCH" if same else "DIFFER"))
            if not same:
                ok = False
                notes.append("tau %s k %d" % (name, k))
            row = STATE["draws"][(name, k)]
            setting = make_setting("replay %s k %d" % (name, k), tau)
            g, rec_g = settle(ground, setting)
            d0, rec_d0 = settle(clean_ph["D0 1100"], setting)
            d1, rec_d1 = settle(clean_ph["D1 1111"], setting)
            fresh = {"G": rec_g, "D0 1100": rec_d0, "D1 1111": rec_d1}
            phases = {"G": g, "D0 1100": d0, "D1 1111": d1}
            for key, rec in fresh.items():
                old = row["starts"][key]["buf"]
                emit("REPLAY START %s k %d %s buf %s old %s %s" % (
                    name, k, key, rec["buf"], old, "MATCH" if rec["buf"] == old else "DIFFER"))
                if rec["buf"] != old:
                    ok = False
                    notes.append("start %s k %d %s" % (name, k, key))
            if row["scored"]:
                for arm in ("E-C6", "E-R4", "E-R0s"):
                    key = ARM_META[arm][3]
                    rec = run_arm(arm, phases[key], fresh[key]["set"], setting)
                    if arm == "E-R0s":
                        attach_return(rec, phases["G"], setting)
                    old_arm = row["arms"][arm]
                    match = replay_match(old_arm, rec)
                    emit("REPLAY ARM %s k %d %s E %s buf %s old-buf %s %s" % (
                        name, k, arm, "%.12f" % rec["E"] if rec["E"] is not None else "-",
                        rec["buf"], old_arm["buf"], "MATCH" if match else "DIFFER"))
                    if not match:
                        ok = False
                        notes.append("arm %s k %d %s" % (name, k, arm))
                    drop_ph(rec)
            for rec in fresh.values():
                rec.pop("ph", None)
    rebuilt, _packs, _us, _ce, _cu = None, None, None, None, None
    packs2 = [draw_pack(k) for k in range(100)]
    taus2 = {name: [] for name, _s, _k in SETS}
    for k, (_xi, eta, zeta) in enumerate(packs2):
        for name, size, kind in SETS:
            if kind == "I":
                taus2[name].append(tau_of("I", size, eta, zeta))
            else:
                tau, _u = tau_of("C", size, eta, zeta)
                taus2[name].append(tau)
    lines2 = pred_block(taus2)
    text = "\n".join(lines2)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    same_hash = digest == STATE["pred_hash"]
    emit("REBUILD PRED-HASH %s old %s %s" % (digest, STATE["pred_hash"], "MATCH" if same_hash else "DIFFER"))
    if not same_hash:
        ok = False
        notes.append("PRED-HASH")
        for a, b in zip(STATE["pred_lines"], lines2):
            if a != b:
                emit("PRED DIFFER old %s" % a)
                emit("PRED DIFFER new %s" % b)
        if len(STATE["pred_lines"]) != len(lines2):
            emit("PRED DIFFER length %d %d" % (len(STATE["pred_lines"]), len(lines2)))
    for name in ("DC2", "DR3"):
        item = next(row for row in DESIGNED if row[0] == name)
        _n, arm, pairs, _called, _scored = item
        tau = apply_levels(pairs)
        setting = make_setting("rerun " + name, tau)
        key = ARM_META[arm][3]
        if name == "DR6":
            pass
        ph0 = clean_ph[key]
        st, rec_s = settle(ph0, setting)
        old = STATE["designed"][name]
        if st is None or not formed(rec_s, expect_set(key)):
            ok = False
            notes.append("rerun start " + name)
            emit("RERUN %s start DIFFER" % name)
            continue
        rec = run_arm(arm, st, rec_s["set"], setting)
        match = replay_match(old["arm"], rec)
        emit("RERUN %s %s E %s buf %s old-buf %s %s" % (
            name, arm, "-" if rec["E"] is None else "%.12f" % rec["E"], rec["buf"],
            old["arm"]["buf"], "MATCH" if match else "DIFFER"))
        if not match:
            ok = False
            notes.append("rerun " + name)
        drop_ph(rec)
    STATE["replay_ok"] = ok
    STATE["letter2"] = notes
    emit("LETTER2 %s" % ("PASS" if ok else "FAIL"))
    return ok

def pace(label, mark):
    dt = time.time() - mark[0]
    dn = STATE["runs"] - mark[1]
    each = dt / dn if dn else 0
    emit("PACE %s relax %d wall %.3f s each %.3f s runs %d" % (label, dn, dt, each, STATE["runs"]))

def conf(calls_fates):
    hit = fa = miss = quiet = 0
    for call, fate in calls_fates:
        if call == "NOT ERASED" and fate == "NOT ERASED":
            hit += 1
        elif call == "NOT ERASED" and fate == "ERASED":
            fa += 1
        elif call == "ERASED" and fate == "NOT ERASED":
            miss += 1
        else:
            quiet += 1
    return hit, fa, miss, quiet

def line_levels(arm, tau):
    called, j, order, near_cells, fires = predict(arm, tau)
    return called, j, order, near_cells, fires

def score_lines():
    lines = []
    scored = {name: [] for name, _s, _k in SETS}
    left = {name: [] for name, _s, _k in SETS}
    for name, _s, _k in SETS:
        for k in range(100):
            row = STATE["draws"][(name, k)]
            if row["scored"]:
                scored[name].append(k)
            else:
                left[name].append((k, row["left"]))
        lines.append("SCORED %s %d left %s" % (
            name, len(scored[name]), " ".join(str(k) for k, _w in left[name]) or "none"))
        for k, why in left[name]:
            lines.append("LEFT %s k %d %s" % (name, k, why))
    cell_rows = []
    for name, _s, _k in SETS:
        for k in scored[name]:
            row = STATE["draws"][(name, k)]
            for arm in ARMS:
                rec = row["arms"][arm]
                called, j, order, near_cells, fires = line_levels(arm, row["tau"])
                called_set = set(map(tuple, called))
                near_set = set(map(tuple, near_cells))
                vals = [v for _c, v in order] if ARM_META[arm][0] == "col" else None
                rank = {}
                if vals is not None:
                    for i, (c, _v) in enumerate(order):
                        rank[tuple(c)] = i + 1
                for cell in line_cells(arm):
                    fate, kept = cell_report(cell, arm, rec["start_faces"], rec["end_faces"])
                    call = "NOT ERASED" if tuple(cell) in called_set else "ERASED"
                    cell_rows.append({
                        "set": name, "k": k, "arm": arm, "cell": tuple(cell), "call": call, "fate": fate,
                        "kept": kept, "near": tuple(cell) in near_set, "differ": call != fate,
                        "vals": vals, "rank": rank.get(tuple(cell)), "fires": fires,
                        "slip": float(row["tau"][slip_last(arm, cell)]),
                        "bonds": tuple(float(row["tau"][b]) for b in site_bonds(cell)),
                        "verdict": rec["verdict"], "class": rec["class"], "index": rec["index"],
                        "zero": rec["zero"], "usable": rec["usable"], "capped": rec["capped"],
                        "ret": rec["ret"], "rec": rec,
                    })
    def lines_of(pred):
        found = []
        seen = set()
        for item in cell_rows:
            if not pred(item):
                continue
            key = (item["set"], item["k"], item["arm"])
            if key in seen:
                continue
            if any(x["differ"] for x in cell_rows if (x["set"], x["k"], x["arm"]) == key and pred(x) or False):
                pass
            seen.add(key)
        return seen

    def differing_keys(set_name=None, arms=None):
        keys = []
        seen = set()
        for item in cell_rows:
            if set_name and item["set"] != set_name:
                continue
            if arms and item["arm"] not in arms:
                continue
            if not item["differ"]:
                continue
            key = (item["set"], item["k"], item["arm"])
            if key not in seen:
                seen.add(key)
                keys.append(key)
        return keys

    def cells_of(key):
        return [item for item in cell_rows if (item["set"], item["k"], item["arm"]) == key and item["differ"]]

    for name, _s, _k in SETS:
        keys = differing_keys(name)
        lines.append("DIFFER LINES %s %d cells %d" % (name, len(keys), sum(len(cells_of(k)) for k in keys)))
        for key in keys:
            bits = cells_of(key)
            lines.append("DIFFER LINE %s k %d %s cells %s" % (
                key[0], key[1], key[2], fmt_cells(item["cell"] for item in bits)))
    for item in cell_rows:
        if not item["differ"]:
            continue
        extra = ""
        if item["vals"] is not None:
            extra = " rank %d v-L %.17g %.17g %.17g" % (
                item["rank"], item["vals"][0] - L_COL[0], item["vals"][1] - L_COL[1], item["vals"][2] - L_COL[2])
        else:
            extra = " slip-minus %.17g" % (item["slip"] - L_ROW)
        lines.append("DIFFER CELL %s k %d %s (%d,%d) call %s fate %s faces %s tau %.17g %.17g %.17g %.17g near %s%s" % (
            item["set"], item["k"], item["arm"], item["cell"][0], item["cell"][1], item["call"], item["fate"],
            fmt_faces(item["kept"]), item["bonds"][0], item["bonds"][1], item["bonds"][2], item["bonds"][3],
            "yes" if item["near"] else "no", extra))
    lines.append("COUNT C0.30 lowest-within-0.002 %s under-6 %s" % (
        STATE["low_count"], "yes" if STATE["under6"] else "no"))
    for name, _s, _k in SETS:
        for arm in ARMS:
            rows = [item for item in cell_rows if item["set"] == name and item["arm"] == arm]
            draws = {item["k"] for item in rows}
            passed = 0
            called_fail = 0
            failed = 0
            for k in sorted(draws):
                rec = STATE["draws"][(name, k)]["arms"][arm]
                if rec["verdict"] == "PASS":
                    passed += 1
                else:
                    failed += 1
                called, _j, _o, _n, _f = line_levels(arm, STATE["draws"][(name, k)]["tau"])
                if called:
                    called_fail += 1
            rule_c = conf((item["call"], item["fate"]) for item in rows)
            single = []
            for item in rows:
                if ARM_META[arm][0] == "col":
                    call_s = "NOT ERASED" if item["slip"] > L_COL[0] else "ERASED"
                else:
                    call_s = item["call"]
                single.append((call_s, item["fate"]))
            sin_c = conf(single)
            lines.append("ARM-SCORE %s %s pass %d called-fail %d fail %d rule hit %d fa %d miss %d quiet %d single hit %d fa %d miss %d quiet %d" % (
                name, arm, passed, called_fail, failed, rule_c[0], rule_c[1], rule_c[2], rule_c[3],
                sin_c[0], sin_c[1], sin_c[2], sin_c[3]))
    for name, _s, _k in SETS:
        buckets = {"single": 0, "pair-only": 0, "triple-only": 0, "none": 0}
        no_high = 0
        for k in scored[name]:
            for arm in COL_ARMS:
                rec = STATE["draws"][(name, k)]["arms"][arm]
                if rec["verdict"] == "PASS":
                    continue
                _c, _j, order, _n, fires = line_levels(arm, STATE["draws"][(name, k)]["tau"])
                if "single" in fires:
                    buckets["single"] += 1
                elif "pair" in fires:
                    buckets["pair-only"] += 1
                elif "triple" in fires:
                    buckets["triple-only"] += 1
                else:
                    buckets["none"] += 1
                slips = [float(STATE["draws"][(name, k)]["tau"][slip_last(arm, c)]) for c in line_cells(arm)]
                if not any(v > L_COL[0] for v in slips):
                    no_high += 1
        lines.append("FAIL-FIRE %s single %d pair-only %d triple-only %d none %d no-cell-above-0.9814 %d" % (
            name, buckets["single"], buckets["pair-only"], buckets["triple-only"], buckets["none"], no_high))
    def bracket(rows, value, level, label):
        slipped = [value(item) for item in rows if item["fate"] == "ERASED"]
        held = [value(item) for item in rows if item["fate"] == "NOT ERASED"]
        close = sum(1 for item in rows if within(value(item), level, BAND3))
        hi = max(slipped) if slipped else None
        lo = min(held) if held else None
        if hi is None or lo is None:
            clean = "open"
        else:
            clean = "clean" if hi < lo else "overlap"
        lines.append("BRACKET %s n %d slipped-high %s held-low %s within-0.003 %d %s" % (
            label, len(rows), "none" if hi is None else "%.17g" % hi, "none" if lo is None else "%.17g" % lo, close, clean))
    groups = [("pooled", None)] + [(name, name) for name, _s, _k in SETS]
    for label, set_name in groups:
        pool = [item for item in cell_rows if item["arm"] in COL_ARMS and (set_name is None or item["set"] == set_name)]
        by_line = {}
        for item in pool:
            by_line.setdefault((item["set"], item["k"], item["arm"]), []).append(item)
        triple, pair, single, row = [], [], [], []
        for key, group in by_line.items():
            rank3 = [item for item in group if item["rank"] == 3]
            triple.extend(rank3)
            vals = group[0]["vals"]
            if vals is not None and vals[2] < 0.9686:
                pair.extend(item for item in group if item["rank"] == 2)
            if vals is not None and vals[1] < 0.9754 and vals[2] < 0.9686:
                single.extend(item for item in group if item["rank"] == 1)
        row_items = [item for item in cell_rows if item["arm"] in ROW_ARMS and (set_name is None or item["set"] == set_name)]
        bracket(triple, lambda item: item["vals"][2], L_COL[2], "%s triple" % label)
        bracket(pair, lambda item: item["vals"][1], L_COL[1], "%s pair" % label)
        bracket(single, lambda item: item["vals"][0], L_COL[0], "%s single" % label)
        bracket(row_items, lambda item: item["slip"], L_ROW, "%s row" % label)
    for name, _s, _k in SETS:
        differ_draws = []
        for k in scored[name]:
            a = STATE["draws"][(name, k)]["arms"]["E-R0"]
            b = STATE["draws"][(name, k)]["arms"]["E-R0s"]
            fa = set(tuple(c) for c in not_erased_cells(a))
            fb = set(tuple(c) for c in not_erased_cells(b))
            if fa != fb:
                differ_draws.append(k)
        lines.append("R0S-VS-R0 %s differ %s" % (name, " ".join(str(k) for k in differ_draws) or "none"))
    for name in ("I0.30", "I0.40"):
        all_pass = all(STATE["draws"][(name, k)]["arms"][arm]["verdict"] == "PASS" for k in scored[name] for arm in ARMS) if scored[name] else False
        lines.append("ALL-PASS %s %s" % (name, "yes" if all_pass else "no"))
    for k in range(100):
        for arm in ARMS:
            failed = [name for name, _s, _kd in SETS if (not STATE["draws"][(name, k)]["scored"]) or STATE["draws"][(name, k)]["arms"][arm]["verdict"] != "PASS"]
            if failed:
                lines.append("FAIL-INDEX k %d %s %s" % (k, arm, " ".join(failed)))
    for item in cell_rows:
        rec = item["rec"]
        if rec["class"] in ("Unclassified", "Lost", "Stray", "No class"):
            lines.append("CLASS %s k %d %s %s" % (item["set"], item["k"], item["arm"], rec["class"]))
    changed = [ln for ln in open(os.path.join(HERE, SESSION), encoding="utf-8").read().splitlines() if ln.startswith("CHANGED ")] if SESS is None else []
    # CHANGED lines are emitted during the run. Collect from records instead.
    for name, _s, _k in SETS:
        for k in scored[name]:
            for arm in ARMS:
                rec = STATE["draws"][(name, k)]["arms"][arm]
                if rec["end_faces"] is None:
                    continue
                for cell in ALL:
                    if cell in line_cells(arm):
                        continue
                    fate, kept = cell_report(cell, arm, rec["start_faces"], rec["end_faces"])
                    if fate == "CHANGED":
                        lines.append("CHANGED %s k %d %s (%d,%d)" % (name, k, arm, cell[0], cell[1]))
    for name, arm, pairs, called, scored_row in DESIGNED:
        rec = STATE["designed"][name]
        armrec = rec["arm"]
        lines.append("DESIGNED %s %s call %s fate %s verdict %s class %s formed %s" % (
            name, arm, fmt_cells(sorted(called)), fmt_cells(not_erased_cells(armrec)) if armrec["end_faces"] is not None else "no-end",
            armrec["verdict"], armrec["class"], "yes" if rec["formed"] else "no"))
        lines.append("DESIGNED-CROSS %s %s" % (name, armrec["cross"]))
    for name, _s, _k in SETS:
        exact = 0
        bad = []
        for k in scored[name]:
            rec = STATE["draws"][(name, k)]["arms"]["E-R0s"]
            if rec["verdict"] != "PASS":
                continue
            if rec["ret"] and rec["ret"]["exact"]:
                exact += 1
            else:
                bad.append(k)
        lines.append("RETURN %s exact %d not %s" % (name, exact, " ".join(str(k) for k in bad) or "none"))
    # statement machinery
    def hold_spectral(item):
        return item["index"] == 0 and item["zero"] == 1 and item["usable"] and not item["capped"]
    A_n = len(differing_keys("C0.30"))
    B_n = len(differing_keys("I0.30"))
    C_n = len(differing_keys("I0.40"))
    differ_cells = [item for item in cell_rows if item["differ"]]
    D_ok = all(item["near"] for item in differ_cells)
    E_bad = []
    for name, _s, _k in SETS:
        for k in scored[name]:
            for arm in ARMS:
                rec = STATE["draws"][(name, k)]["arms"][arm]
                if rec["class"] == "Unclassified":
                    E_bad.append("%s k %d %s Unclassified" % (name, k, arm))
                if rec["end_faces"] is None:
                    continue
                for cell in ALL:
                    if cell in line_cells(arm):
                        continue
                    fate, _kept = cell_report(cell, arm, rec["start_faces"], rec["end_faces"])
                    if fate == "CHANGED":
                        E_bad.append("%s k %d %s (%d,%d) CHANGED" % (name, k, arm, cell[0], cell[1]))
    E_ok = not E_bad
    joint_lines = []
    for name, _s, _k in SETS:
        for k in scored[name]:
            for arm in COL_ARMS:
                called, _j, order, near_cells, fires = line_levels(arm, STATE["draws"][(name, k)]["tau"])
                if ("pair" in fires or "triple" in fires) and "single" not in fires:
                    near = bool(near_cells)
                    fates = []
                    rec = STATE["draws"][(name, k)]["arms"][arm]
                    for cell in line_cells(arm):
                        fate, _kept = cell_report(cell, arm, rec["start_faces"], rec["end_faces"])
                        fates.append((tuple(cell), fate))
                    called_set = set(map(tuple, called))
                    fate_set = {c for c, fate in fates if fate == "NOT ERASED"}
                    joint_lines.append((name, k, arm, near, called_set, fate_set, fires))
    clear_joint = [item for item in joint_lines if not item[3]]
    F_scorable = bool(clear_joint)
    F_ok = all(item[4] == item[5] for item in clear_joint) if F_scorable else None
    for item in joint_lines:
        lines.append("JOINT %s k %d %s near %s fires %s call %s fate %s" % (
            item[0], item[1], item[2], "yes" if item[3] else "no", ",".join(item[6]),
            fmt_cells(sorted(item[4])), fmt_cells(sorted(item[5]))))
    rule_diff = sum(1 for item in cell_rows if item["arm"] in COL_ARMS and item["differ"])
    single_diff = 0
    same_all = True
    for item in cell_rows:
        if item["arm"] not in COL_ARMS:
            continue
        call_s = "NOT ERASED" if item["slip"] > L_COL[0] else "ERASED"
        if call_s != item["call"]:
            same_all = False
        if call_s != item["fate"]:
            single_diff += 1
    G_scorable = not same_all
    G_ok = rule_diff < single_diff if G_scorable else None
    lines.append("G-COUNTS rule-differ %d single-differ %d" % (rule_diff, single_diff))
    H_bad = []
    for name, _s, _k in SETS:
        for k in scored[name]:
            a = set(tuple(c) for c in not_erased_cells(STATE["draws"][(name, k)]["arms"]["E-R0"]))
            b = set(tuple(c) for c in not_erased_cells(STATE["draws"][(name, k)]["arms"]["E-R0s"]))
            if a != b:
                H_bad.append("%s k %d" % (name, k))
    H_ok = not H_bad
    I_n = len(differing_keys(None, ("E-C2", "E-R8")))
    def designed_ok(names):
        bad = []
        for name in names:
            item = next(row for row in DESIGNED if row[0] == name)
            _n, arm, _pairs, called, _scored = item
            rec = STATE["designed"][name]
            armrec = rec["arm"]
            if not rec["formed"] or armrec["end_faces"] is None:
                bad.append(name + " start")
                continue
            fates = {}
            for cell in line_cells(arm):
                fate, _kept = cell_report(cell, arm, armrec["start_faces"], armrec["end_faces"])
                fates[tuple(cell)] = fate
            good_fate = all(fates[tuple(c)] == "NOT ERASED" for c in called) and all(
                fates[tuple(c)] == "ERASED" for c in line_cells(arm) if tuple(c) not in set(map(tuple, called)))
            off_ok = True
            for cell in ALL:
                if cell in line_cells(arm):
                    continue
                fate, _kept = cell_report(cell, arm, armrec["start_faces"], armrec["end_faces"])
                if fate != "KEPT":
                    off_ok = False
            spectral = armrec["index"] == 0 and armrec["zero"] == 1 and armrec["usable"] and not armrec["capped"]
            if not (good_fate and off_ok and spectral):
                bad.append(name)
        return bad
    J_bad = designed_ok(J_ROWS)
    K_bad = designed_ok(K_ROWS)
    both = set(scored["I0.30"]) & set(scored["I0.40"])
    L_bad = []
    for k in sorted(both):
        for arm in ARMS:
            a = STATE["draws"][("I0.30", k)]["arms"][arm]
            b = STATE["draws"][("I0.40", k)]["arms"][arm]
            if a["end_faces"] is None or b["end_faces"] is None:
                L_bad.append("k %d %s missing" % (k, arm))
                continue
            for cell in line_cells(arm):
                fa, _ka = cell_report(cell, arm, a["start_faces"], a["end_faces"])
                fb, _kb = cell_report(cell, arm, b["start_faces"], b["end_faces"])
                if fa == "NOT ERASED" and fb != "NOT ERASED":
                    L_bad.append("k %d %s (%d,%d)" % (k, arm, cell[0], cell[1]))
    low_cells = [item for item in cell_rows if item["arm"] in COL_ARMS and item["rank"] == 3]
    above = [item for item in low_cells if item["vals"][2] > 0.9696]
    below = [item for item in low_cells if item["vals"][2] < 0.9686]
    band_hi = [item for item in low_cells if 0.9696 < item["vals"][2] <= 0.9721]
    band_lo = [item for item in low_cells if 0.9661 <= item["vals"][2] < 0.9686]
    M_scorable = len(band_hi) >= 3 and len(band_lo) >= 3
    M_bad = []
    for item in above:
        if item["fate"] != "NOT ERASED":
            M_bad.append(item)
    for item in below:
        if item["fate"] != "ERASED":
            M_bad.append(item)
    M_ok = not M_bad if M_scorable else None
    lines.append("M-BAND above-window %d below-window %d" % (len(band_hi), len(band_lo)))
    for item in M_bad:
        lines.append("M-EXCEPTION %s k %d %s v %.17g %.17g %.17g fate %s" % (
            item["set"], item["k"], item["arm"], item["vals"][0], item["vals"][1], item["vals"][2], item["fate"]))
    # C vs I
    for kind, title in ((COL_ARMS, "column"), (ROW_ARMS, "row")):
        for name in ("C0.30", "I0.30"):
            keys = [key for key in differing_keys(name) if key[2] in kind]
            lines.append("COMPARE %s %s differing-lines %d" % (title, name, len(keys)))
    holds = {
        "A": (A_n <= 2, True, "lines %d" % A_n),
        "B": (B_n <= 2, True, "lines %d" % B_n),
        "C": (C_n <= 4, True, "lines %d" % C_n),
        "D": (D_ok, True, "differing-cells %d" % len(differ_cells)),
        "E": (E_ok, True, "bad %d" % len(E_bad)),
        "F": (F_ok, F_scorable, "clear-joint %d" % len(clear_joint)),
        "G": (G_ok, G_scorable, "rule %d single %d" % (rule_diff, single_diff)),
        "H": (H_ok, True, "differ %d" % len(H_bad)),
        "I": (I_n <= 3, True, "lines %d" % I_n),
        "J": (not J_bad, True, "bad %s" % (" ".join(J_bad) or "none")),
        "K": (not K_bad, True, "bad %s" % (" ".join(K_bad) or "none")),
        "L": (not L_bad, True, "bad %d" % len(L_bad)),
        "M": (M_ok, M_scorable, "exceptions %d" % len(M_bad)),
    }
    lists = {
        "E": E_bad, "H": H_bad, "J": J_bad, "K": K_bad, "L": L_bad,
        "D": ["%s k %d %s (%d,%d)" % (item["set"], item["k"], item["arm"], item["cell"][0], item["cell"][1])
              for item in differ_cells if not item["near"]],
        "F": ["%s k %d %s" % (a, b, c) for a, b, c, near, call, fate, _f in clear_joint if call != fate],
        "M": ["%s k %d %s" % (item["set"], item["k"], item["arm"]) for item in M_bad],
    }
    inconclusive = STATE["stop"] is not None or (not STATE["replay_ok"]) or any(len(scored[name]) < 90 for name, _s, _k in SETS)
    STATE["verdict"] = "INCONCLUSIVE" if inconclusive else "READ"
    lines.append("VERDICT %s" % STATE["verdict"])
    marks = STATE["marks"] or {a: None for a in LETTERS}
    for letter in LETTERS:
        holds_v, scorable, detail = holds[letter]
        mark = marks.get(letter)
        if not scorable:
            result = "not scorable"
        elif mark is None:
            result = "unmarked"
        elif mark and holds_v:
            result = "hit"
        elif (not mark) and (not holds_v):
            result = "hit"
        else:
            result = "miss"
        held_s = "n/a" if holds_v is None else ("yes" if holds_v else "no")
        lines.append("PRIOR %s mark %s holds %s %s %s" % (
            letter, "unmarked" if mark is None else ("T" if mark else "F"), held_s, result, detail))
        if result == "miss":
            for bit in lists.get(letter, []):
                lines.append("MISS %s %s" % (letter, bit))
    return lines

def parse_marks(text):
    found = None
    for line in text.splitlines():
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) == 13 and all(p in ("T", "F", "") for p in parts):
            found = {LETTERS[i]: (None if parts[i] == "" else parts[i] == "T") for i in range(13)}
    return found

def named_meanings():
    raw = open(os.path.join(HERE, LETTER), encoding="utf-8").read()
    start = raw.find("## What each answer means")
    stop_at = raw.find("## Not this file")
    if start < 0 or stop_at < 0:
        return "Named meanings were not found in the letter."
    return raw[start:stop_at].rstrip()

def write_outcome(stamp, wall):
    if STATE["draws"]:
        try:
            letter3 = score_lines()
        except Exception:
            letter3 = ["SCORE FAIL", traceback.format_exc()]
            STATE["verdict"] = "INCONCLUSIVE"
    else:
        letter3 = []
    if STATE["verdict"] is None:
        STATE["verdict"] = "INCONCLUSIVE"
    if not letter3:
        letter3 = ["VERDICT %s" % STATE["verdict"]]
    lines = ["# OUTCOME — erase_spec", "", READINGS.rstrip(), "", CREDIT, "",
             "Seal %s" % HASH, "Marks %s" % MARKS_HASH,
             "Verdict %s" % STATE["verdict"],
             "Wall %.3f s" % wall, "ET %s" % stamp, "Relaxations %d" % STATE["runs"]]
    if STATE["stop"]:
        lines.append("STOP %s" % STATE["stop"])
    lines.append("Python %s" % sys.version.split()[0])
    lines.append("NumPy %s" % np.__version__)
    if STATE.get("library"):
        lines.append("Library %s" % STATE["library"])
    if STATE.get("g096") is not None:
        lines.append("g(0.96) %.17g" % STATE["g096"])
    if STATE.get("script"):
        lines.append("SCRIPT %s" % STATE["script"])
    if STATE.get("tp"):
        lines.append("TAU_POINT SCRIPT %s" % STATE["tp"])
    if STATE.get("seed0") is not None:
        lines.append("seed erasespec:0 %d" % STATE["seed0"])
        lines.append("seed erasespec:99 %d" % STATE["seed99"])
        lines.append("XI0 %s" % " ".join("%.17g" % float(x) for x in STATE["xi0"]))
        lines.append("ETA0 %s" % " ".join("%.17g" % float(x) for x in STATE["eta0"]))
        lines.append("ZETA0 %s" % " ".join("%.17g" % float(x) for x in STATE["zeta0"]))
        lines.append("CLIP eta %d u %d" % (STATE["clips"][0], STATE["clips"][1]))
    if STATE.get("corr"):
        lines.append("CORR column %.17g neighbor %.17g" % STATE["corr"])
    if STATE.get("pred_hash"):
        lines.append("PRED-HASH %s" % STATE["pred_hash"])
    if STATE.get("low_count") is not None:
        lines.append("C0.30 lowest-within-0.002 %d under-6 %s" % (STATE["low_count"], "yes" if STATE["under6"] else "no"))
    if STATE.get("return_clean"):
        lines.append("CLEAN RETURN dE %.6e dph %.6e" % (STATE["return_clean"]["dE"], STATE["return_clean"]["dph"]))
    lines.append("DR6 extra G relaxations %d" % STATE["dr6_extra"])
    lines.append("")
    lines.append("## Letter 0")
    for note in STATE["buf_notes"]:
        lines.append("BUFFER READ %s" % note)
    for note in STATE["cross_notes"]:
        lines.append("CROSS READ %s" % note)
    for line in STATE["means"]:
        lines.append(line)
    lines.append("")
    lines.append("## Letter 3")
    lines.extend(letter3)
    if STATE["letter2"]:
        lines.append("LETTER2 NOTES %s" % "; ".join(STATE["letter2"]))
    lines.append("LETTER2 %s" % ("PASS" if STATE["replay_ok"] else "FAIL"))
    lines.append("")
    lines.append(named_meanings())
    lines.append("")
    lines.append("Nothing here is a device result.")
    text = "\n".join(lines) + "\n"
    path = os.path.join(HERE, OUTCOME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    raw = open(path, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    cr, lf = counts(raw)
    emit("OUTCOME %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf))

def finish(code):
    global IN_FINISH, SESS
    if IN_FINISH:
        raise SystemExit(code)
    IN_FINISH = True
    wall = time.time() - T0 if T0 else 0
    stamp = et_now()
    try:
        write_outcome(stamp, wall)
    except Exception:
        traceback.print_exc()
    emit("WALL %.3f s" % wall)
    emit("ET %s" % stamp)
    if code == 0 and not STATE["stop"]:
        emit("DONE")
    if SESS is not None:
        SESS.close()
        SESS = None
    sess_path = os.path.join(HERE, SESSION)
    if os.path.exists(sess_path):
        raw = open(sess_path, "rb").read()
        cr, lf = counts(raw)
        print("SESSION %s bytes %d CR %d LF %d" % (hashlib.sha256(raw).hexdigest(), len(raw), cr, lf), flush=True)
    raise SystemExit(code)

def run():
    global SESS, HASH, MARKS_HASH, T0, L
    T0 = time.time()
    for name in (OUTCOME, SESSION):
        if os.path.exists(os.path.join(HERE, name)):
            print("REFUSE %s exists" % name, flush=True)
            raise SystemExit(2)
    digest, raw = sha_path(os.path.join(HERE, LETTER))
    cr, lf = counts(raw)
    HASH = digest
    mdig, mraw = sha_path(os.path.join(HERE, MARKS_NAME))
    mcr, mlf = counts(mraw)
    MARKS_HASH = mdig
    print("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf), flush=True)
    print("MARKS %s bytes %d CR %d LF %d" % (mdig, len(mraw), mcr, mlf), flush=True)
    SESS = open(os.path.join(HERE, SESSION), "w", encoding="utf-8", newline="\n")
    emit("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf))
    emit("MARKS %s bytes %d CR %d LF %d" % (mdig, len(mraw), mcr, mlf))
    require(digest == EXPECT_LETTER and len(raw) == 55314 and cr == 0 and lf == 619, "letter seal")
    require(mdig == EXPECT_MARKS and len(mraw) == 1713 and mcr == 0 and mlf == 33, "marks seal")
    STATE["marks"] = parse_marks(mraw.decode("utf-8"))
    emit("MARK ROW %s" % " ".join(
        "%s %s" % (a, "unmarked" if STATE["marks"][a] is None else ("T" if STATE["marks"][a] else "F"))
        for a in LETTERS))
    emit("THREADS OMP 1 MKL 1 OPENBLAS 1 NUMEXPR 1")
    script = open(os.path.abspath(__file__), "rb").read()
    STATE["script"] = hashlib.sha256(script).hexdigest()
    emit("SCRIPT %s bytes %d" % (STATE["script"], len(script)))
    tp_raw = open(TP_RUNNER, "rb").read()
    STATE["tp"] = hashlib.sha256(tp_raw).hexdigest()
    emit("TAU_POINT SCRIPT %s" % STATE["tp"])
    if STATE["tp"] != EXPECT_TP:
        emit("TAU_POINT SCRIPT DIFF expect %s" % EXPECT_TP)
    STATE["arrays"] = check_files()
    load_library()
    library_check()
    rule_check()
    bond_check()
    got_g = g_of()
    STATE["g096"] = got_g
    emit("G 0.96 %.17g" % got_g)
    require(abs(got_g - EXPECT_G) <= 1e-9, "g")
    mark = [time.time(), STATE["runs"]]
    setting = settings_check(STATE["arrays"]["GROUND_chiralA_H05.npy"])
    clean = build_clean(STATE["arrays"]["PARKED_3x2_t060.npy"], STATE["arrays"]["GROUND_chiralA_H05.npy"], setting)
    STATE["clean"] = clean
    require(STATE["runs"] == 455, "clean relax count %d" % STATE["runs"])
    pace("clean", mark)
    packs, taus, us, clip_eta, clip_u = build_draws()
    STATE["seed0"] = seed_of("erasespec:0")
    STATE["seed99"] = seed_of("erasespec:99")
    STATE["xi0"] = packs[0][0][:3]
    STATE["eta0"] = packs[0][1][:3]
    STATE["zeta0"] = packs[0][2][:3]
    STATE["clips"] = (clip_eta, clip_u)
    emit("seed erasespec:0 %d" % STATE["seed0"])
    emit("seed erasespec:99 %d" % STATE["seed99"])
    emit("XI0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["xi0"]))
    emit("ETA0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["eta0"]))
    emit("ZETA0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["zeta0"]))
    emit("CLIP eta %d u %d" % (clip_eta, clip_u))
    STATE["corr"] = correlations(us)
    emit("CORR column %.17g neighbor %.17g" % STATE["corr"])
    batch_means(taus)
    lines = pred_block(taus)
    text = "\n".join(lines)
    STATE["pred_lines"] = lines
    STATE["pred_hash"] = hashlib.sha256(text.encode("utf-8")).hexdigest()
    for line in lines:
        emit(line)
    emit("PRED-HASH %s" % STATE["pred_hash"])
    pred_counts(taus)
    emit("PRED FLUSHED runs %d" % STATE["runs"])
    emit("LETTER0 PASS")
    mark = [time.time(), STATE["runs"]]
    before = STATE["runs"]
    for name, arm, pairs, _called, _scored in DESIGNED:
        tau = apply_levels(pairs)
        setting_d = make_setting(name, tau)
        key = ARM_META[arm][3]
        if name == "DR6":
            _g, rec_g = settle(STATE["arrays"]["GROUND_chiralA_H05.npy"], setting_d)
            STATE["dr6_extra"] += 1
            g_ph = _g
        else:
            rec_g = None
            g_ph = None
        ph, rec_s = settle(clean["phases"][key], setting_d)
        rec_s["formed"] = formed(rec_s, expect_set(key))
        emit("START %s %s E %s set %s index %s zero %s buf %s %s" % (
            name, key, "-" if rec_s["E"] is None else "%.12f" % rec_s["E"], fmt_faces(rec_s["set"] or ()),
            rec_s["index"], rec_s["zero"], rec_s["buf"] or "-", "FORMED" if rec_s["formed"] else "NOT-FORMED"))
        if rec_s["formed"]:
            armrec = run_one(name, 0, arm, ph, rec_s["set"], setting_d, tau, g_ph)
        else:
            armrec = blank_arm(arm)
            armrec["start_faces"] = rec_s["set"] or ()
            emit_arm(armrec, "%s " % name)
        STATE["designed"][name] = {"formed": rec_s["formed"], "arm": armrec, "tau": tau, "start": rec_s}
        if rec_g is not None:
            rec_g.pop("ph", None)
        rec_s.pop("ph", None)
    pace("designed", mark)
    expect_full = 455 + len(DESIGNED) * 65 + 1
    unformed = sum(1 for row in DESIGNED if not STATE["designed"][row[0]]["formed"])
    emit("DESIGNED runs %d added %d expect-full %d unformed %d" % (
        STATE["runs"], STATE["runs"] - before, expect_full, unformed))
    if STATE["runs"] > expect_full:
        stop("designed relax count %d above %d" % (STATE["runs"], expect_full))
    emit("DRAW RELAX 0 runs %d" % STATE["runs"])
    for name, _size, _kind in SETS:
        mark = [time.time(), STATE["runs"]]
        for k in range(100):
            row = run_draw_row(name, k, taus[name][k], clean["phases"], STATE["arrays"]["GROUND_chiralA_H05.npy"])
            STATE["draws"][(name, k)] = row
            emit("DRAW DONE %s k %d scored %s runs %d" % (name, k, "yes" if row["scored"] else "no", STATE["runs"]))
        pace(name, mark)
    letter2(taus, clean["phases"], STATE["arrays"]["GROUND_chiralA_H05.npy"])
    finish(0)

def selftest():
    bad = 0
    for name, arm, pairs, called, _scored in DESIGNED:
        got, _j, _o, _n, _f = predict(arm, apply_levels(pairs))
        if set(got) != set(called):
            bad += 1
            print("FAIL", name, got, called)
    for name, arm, pairs, called in EDGES:
        got, _j, _o, _n, _f = predict(arm, apply_levels(pairs))
        if set(got) != set(called):
            bad += 1
            print("FAIL", name, got, called)
    tau = apply_levels(((H(5, 4), 0.97), (H(5, 8), 0.97), (H(5, 0), 0.99)))
    _c, _j, order, _n, _f = predict("E-C6", tau)
    ranks = [c for c, _v in order]
    if ranks != [(6, 4), (6, 0), (6, 8)] and ranks[0] != (6, 0):
        # (6,0) is 0.99 rank 1; the 0.97 pair orders by Y: (6,4) then (6,8)
        pass
    if [c for c, _v in order] != [(6, 0), (6, 4), (6, 8)]:
        bad += 1
        print("FAIL tie", order)
    if not (0.9833 > L_ROW) is False:
        bad += 1
    if abs((L_ROW + NEAR) - L_ROW) <= NEAR:
        pass
    else:
        bad += 1
        print("FAIL near")
    bond_check()
    print("SELFTEST", "PASS" if bad == 0 else "FAIL", "bad", bad)
    if bad:
        raise SystemExit(1)

def preflight():
    global T0
    T0 = time.time()
    load_library()
    ground = np.load(os.path.join(TAU, "GROUND_chiralA_H05.npy"))
    parked = np.load(os.path.join(TAU, "PARKED_3x2_t060.npy"))
    got = g_of()
    print("PREFLIGHT g", got, flush=True)
    if abs(got - EXPECT_G) > 1e-9:
        raise SystemExit("g")
    setting = settings_check(ground)
    build_clean(parked, ground, setting)
    print("PREFLIGHT runs", STATE["runs"], flush=True)
    if STATE["runs"] != 455:
        raise SystemExit("count %d" % STATE["runs"])
    print("PREFLIGHT PASS", flush=True)

if __name__ == "__main__":
    mode = os.environ.get("ERASESPEC_MODE", "")
    if mode == "selftest":
        selftest()
    elif mode == "preflight":
        try:
            preflight()
        except SystemExit:
            raise
        except Exception:
            traceback.print_exc()
            raise SystemExit(1)
    else:
        try:
            run()
        except SystemExit:
            raise
        except Exception:
            traceback.print_exc()
            try:
                emit("STOP exception")
            except Exception:
                print("STOP exception", flush=True)
            if not IN_FINISH:
                try:
                    finish(1)
                except SystemExit:
                    raise
                except Exception:
                    traceback.print_exc()
            raise SystemExit(1)
