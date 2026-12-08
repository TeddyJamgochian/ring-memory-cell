"""Sealed runner for PREDICTION_tau_point.md.

New code, listed here:
- the two row Settings, the clip at three standard deviations, and the two scaled draws
- MW1 and MW2, the edge-row arm lists, and the tau-only row running first
- the Stray check on the tau 0.972 rows
- the three per-cell rules and the score of A to L

Reused where the rule is the same: the sealed pattern_write runner for the shift,
the drives, the rung schedule, the return test, the seal, the chi check and the
loss-rung rule. Its hash is printed beside this script's.
Run machinery, not physics: os, sys, subprocess, datetime, time, traceback, inspect, ctypes.
Math libraries are pinned to one thread before NumPy is imported.
"""
import ctypes
import datetime
import hashlib
import inspect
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
LETTER = "PREDICTION_tau_point.md"
PROMPT = "FOR_GROK_tau_point.md"
OUTCOME = "OUTCOME_tau_point.md"
SESSION = "SESSION_tau_point.md"
PW_RUNNER = r"C:\Users\Georg\wren-local\lab\pattern_write\run_pattern_write.py"
EXPECT_LETTER = "d7784c7d4acb72e4da64f9133acbd004cec08056639d53f635d485a2d09fee33"
EXPECT_PROMPT = "4ddca4173cd752d8625b4b269120ae2f28aa89bd46e50aa80f07d4ca17a73277"
EXPECT_PW = "c608ff71d7772f4f68d9d8d6c15d434dbf7a7ac6f039d80e7518ae4100dddd7b"
EXPECT_G = 1.6666666666648284
GROUND_E = -1138.056800749073
N = 12
NB = 288
RATIO = 0.817
TAU0 = 0.96
ORDER = ["LW1", "LW2", "HW1", "HW2", "DW1", "DW2", "MW1", "MW2", "E-R0", "E-C10", "E-R4", "E-C6", "E-R0s", "SKEW-R", "SKEW-C"]
DRAW_ORDER = ["LW1", "LW2", "HW1", "HW2", "DW1", "DW2", "MW1", "MW2", "E-R0", "E-C10", "E-R4", "E-C6", "E-R0s"]
ROWS = (
    ("main", 0.817, 0.96, ORDER),
    ("r758", 0.758, 0.96, ["DW1"]),
    ("r759", 0.759, 0.96, ["DW1"]),
    ("r874", 0.874, 0.96, ["LW1", "LW2"]),
    ("r875", 0.875, 0.96, ["LW1", "LW2"]),
    ("t944", 0.817, 0.944, ["MW1", "MW2"]),
    ("t945", 0.817, 0.945, ["MW1", "MW2"]),
    ("t971", 0.817, 0.971, ["HW1", "HW2"]),
    ("t972", 0.817, 0.972, ["HW1", "HW2"]),
)
TAU_SIZES = (0.05, 0.1, 0.2, 0.4)
J_SIZES = (0.25, 0.5, 0.75, 1.0)
WRITE = ("LW1", "LW2", "HW1", "HW2", "DW1", "DW2", "MW1", "MW2")
SIX = ("LW1", "LW2", "HW1", "HW2", "DW1", "DW2")
ERASE = ("E-R0", "E-C10", "E-R4", "E-C6", "E-R0s")
MISSED_ARMS = ("LW1", "HW1", "DW1", "DW2", "MW1", "MW2", "SKEW-C")
MARKS = {"A": True, "B": True, "C": True, "D": True, "E": False, "F": True, "G": True, "H": True, "I": False, "J": True, "K": True, "L": False}
T_CELL = (10, 0)
MATES = ((6, 0), (2, 0), (10, 4), (10, 8))
DIAG = ((2, 4), (6, 4), (2, 8), (6, 8))
ALL_CELLS = (T_CELL,) + MATES + DIAG
LINE_BONDS = (2, 10, 18, 98, 106, 114, 4, 100, 196, 12, 108, 204, 20, 116, 212)
PATTERN_NAMES = ("D0 1000", "D0 1100", "D0 0111", "D0 1111", "D0 0101", "D0 1101", "D0 0110", "D0 1110", "D1 1000", "D1 0100", "D1 1111")
FILES = {
    "drawing_card_v2.py": "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    "SHAPE_LIB.py": "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75",
    "SHAPE_LIB_CHECK.py": "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77",
    "CRITERIA_plain_ffxy.md": "8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828",
    "PREDICTION_uniform_array_v2.md": "78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9",
    "PREDICTION_split_write.md": "77aba00c1aa10373554a1a41616b660b7d8ba9b4a6a7de92c68483a89c3654bb",
    "OUTCOME_split_write.md": "d044afb28d569564727e68776d41600edd310582e6f68bbcb1f2fbcb47f915a8",
    "PREDICTION_pattern_write.md": "959a3f1986208eaf6ec872961da922d722b101b1f6cf14a76a978fde0bcb85d3",
    "OUTCOME_pattern_write.md": "8a53ec01a6e74c11ffc0c779fd8ab66de9a83e7430b53c763e127047b3842ca8",
    "CW_PW_ANCHORS.py": "a839049e05ab19b727ef5b29c97c56085f2e5870f6b5663729f2063feb7a4402",
    "CW_PW_ANCHORS.out": "b6bd96f4c1988fd8ef69497cddd72e9f133e5104dce992c77d06c764530b8de4",
    "CW_EDGE_SCAN.py": "310f83ecf03ad0d91ddda7ee2cc228b6a10d08890a30060e445d0ff69649e5a3",
    "CW_EDGE_SCAN.out": "fe0f4ef0870ec73a221b0df40aa2d05fa51b20e825d38b47dbd8a43541abbac7",
    "DESK_RESULTS_tau_point.md": "fe9830769f2a76621115ed348054c9bb48fff1639071515a99fafd5f25a53806",
    "CW_WIN_LIB.py": "9b33a0ba1f7a294e9b88739fd6fe6bb9ce0bef01769748373433728d7746a276",
    "CW_TS_ANCHORS.py": "116186aebc4ce4f3426b97f7bef5f9cdf0e872a06e12f5c20e1aae0497145117",
    "CW_TS_ANCHORS_ALL.out": "8bf6a5202b0c254e5e3f1b27ff0051529f27c6a7243b23b3d9b6e585586e1cb6",
    "CW_TAU_WINDOW.py": "22c3557e5ff854468e765c105e176d887602cf016bacebb700479e6977269b04",
    "CW_TAU_WINDOW.out": "246a4210e92e196dc0432860dc2771218231c00e30f21685a97dafbb1740bf9c",
    "CW_TAU_VERIFY.py": "bcf278b77e1529c1e7b79c97d16bf003f8c1e7542afe93aa5849d57c44119332",
    "CW_TAU_VERIFY.out": "dda89b9b8abf18e8f4262fe38269620adbf98bf258c9dee9602c5db7a331ef1f",
    "CW_TAU_ERASE.py": "f6125342780137de9263b2926dfa7535b864abfdb91383446638da4022a04f04",
    "CW_TAU_ERASE.out": "6e7481decb1eb538aa66475e88cf81aa813a2123830a9c646524df2f91e02a2f",
    "CW_TAU_EDGE_CASES.py": "de8e09f28575e9bbc987d130963ffa5d9dd6e434691e973628c4ccdc502c2ebc",
    "CW_TAU_EDGE_CASES.out": "b1f483445a421667c065ee68149090ddb52626374ebf209696272375754b8215",
    "CW_CELL_WINDOW.py": "105a1fac59f3c06502345e3502338e9cc9de5a2c86f2422ba3060f2c8bdbab2b",
    "CW_CELL_WINDOW.out": "1ada4273a31b420cd651cd9c124e251599f654c9074799972fef1c992ec288f0",
    "CW_CELL_WINDOW_MW.py": "0989f6640c6b373e08e37b2c3f200fee4892cded99d0d64085970f8ab2f3857a",
    "CW_CELL_WINDOW_MW.out": "db59e8681235f09d9b2500145e488010776f532711eaf3d8d86398f6d6147f99",
    "pw_analysis/rows.py": "1129fd7adba67bc6cec42dc2c714b1b91d7fe7241b914e98d5ea96cbb159d456",
    "pw_analysis/role_rule.py": "a1a11dd6aacebcbb52b5d92eb72f99b3662b481b409d4e499cfa883d25301831",
    "pw_analysis/PW_ROLE_RULE.out": "ba5373e99c248fae8efe0a6c3820b30cc8f0c8b2c5810946599d387c6032b791",
    "pw_analysis/sides.py": "1e0c1aa4e9fc6a398eb9c9609e50af40e75ab7be96ca8f9b98fc5b7926d64ddd",
    "pw_analysis/PW_SIDES.out": "fb248217a2b6115e169f8452a84a983afdb7647d727cabd0b21edbbf05c12a3a",
    "pw_analysis/roles.py": "b35e3c12771f531f02a66a4c5fd1907e6b3557489024a7885cafcf610c1bd765",
    "pw_analysis/PW_ROLES.out": "0db3ab6c495f4aaff9f29ea46ed8597547eb758f318309bfd7a55a01b7c1b174",
    "pw_analysis/tau_check.py": "8d1a481b09e767ed3d0b89657a7fc1305fc1a54f48cb77f405cce2b20b57dc4c",
    "pw_analysis/PW_TAU_CHECK.out": "363e8e7f80155befc4bb872f9557b597ba296d1c22f987b90b0790a7a0e1e2e9",
    "GROUND_chiralA_H05.npy": "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    "PARKED_3x2_t060.npy": "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d",
    "PLAIN_FFXY_PROBE.py": "f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a",
    "PARKED_2x2.npy": "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857",
}
BUFFERS = {
    "GROUND_chiralA_H05.npy": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "PARKED_3x2_t060.npy": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
P3_SET = (8, 9, 10, 140, 141, 142)
X_SET = (9, 10, 141, 142)
SETS = {
    "P3": P3_SET, "G": (), "X": X_SET,
    "D0 1000": (5, 6, 9, 10, 137, 138, 141, 142),
    "D0 1100": (1, 2, 5, 6, 9, 10, 133, 134, 137, 138, 141, 142),
    "D0 0111": (1, 2, 9, 10, 45, 46, 57, 58, 93, 94, 105, 106, 133, 134, 141, 142),
    "D0 1111": (1, 2, 5, 6, 9, 10, 45, 46, 57, 58, 93, 94, 105, 106, 133, 134, 137, 138, 141, 142),
    "D0 0101": (1, 2, 9, 10, 93, 94, 105, 106, 133, 134, 141, 142),
    "D0 1101": (1, 2, 5, 6, 9, 10, 93, 94, 105, 106, 133, 134, 137, 138, 141, 142),
    "D0 0110": (1, 2, 9, 10, 45, 46, 57, 58, 133, 134, 141, 142),
    "D0 1110": (1, 2, 5, 6, 9, 10, 45, 46, 57, 58, 133, 134, 137, 138, 141, 142),
    "D1 1000": (5, 6, 9, 10, 37, 38, 41, 42, 49, 50, 53, 54, 85, 86, 89, 90, 97, 98, 101, 102, 137, 138, 141, 142),
    "D1 0100": (1, 2, 9, 10, 37, 38, 41, 42, 49, 50, 53, 54, 85, 86, 89, 90, 97, 98, 101, 102, 133, 134, 141, 142),
    "D1 1111": (1, 2, 5, 6, 9, 10, 37, 38, 41, 42, 45, 46, 49, 50, 53, 54, 57, 58, 85, 86, 89, 90, 93, 94, 97, 98, 101, 102, 105, 106, 133, 134, 137, 138, 141, 142),
}
START_E = {('main', 'D0 0101'): -1000.761938761056,
 ('main', 'D0 0110'): -1000.761938761056,
 ('main', 'D0 0111'): -997.297443523834,
 ('main', 'D0 1000'): -1004.348591596557,
 ('main', 'D0 1100'): -1001.078421414984,
 ('main', 'D0 1101'): -997.465555196385,
 ('main', 'D0 1110'): -997.465555196385,
 ('main', 'D0 1111'): -993.975028274442,
 ('main', 'D1 0100'): -990.310737492026,
 ('main', 'D1 1000'): -990.310737492025,
 ('main', 'D1 1111'): -980.853194417774,
 ('main', 'G'): -1011.508626095871,
 ('main', 'P3'): -1006.617598361622,
 ('main', 'X'): -1007.825226825365,
 ('r758', 'D1 1000'): -959.041492744415,
 ('r758', 'G'): -979.372772044076,
 ('r758', 'P3'): -974.645306479418,
 ('r758', 'X'): -975.837446186172,
 ('r759', 'D1 1000'): -959.569073274184,
 ('r759', 'G'): -979.915562627957,
 ('r759', 'P3'): -975.185286601548,
 ('r759', 'X'): -976.377648936953,
 ('r874', 'D0 1000'): -1035.318045277142,
 ('r874', 'D0 1100'): -1031.893889856204,
 ('r874', 'G'): -1042.757128186946,
 ('r874', 'P3'): -1037.712352641824,
 ('r874', 'X'): -1038.938921445979,
 ('r875', 'D0 1000'): -1035.863171209573,
 ('r875', 'D0 1100'): -1032.43639143746,
 ('r875', 'G'): -1043.30701103031,
 ('r875', 'P3'): -1038.259574941156,
 ('r875', 'X'): -1039.486506295863,
 ('t944', 'D0 0101'): -1019.346961103882,
 ('t944', 'D0 0110'): -1019.346961103882,
 ('t944', 'D0 1101'): -1016.066030667475,
 ('t944', 'D0 1110'): -1016.066030667475,
 ('t944', 'G'): -1030.040211438439,
 ('t944', 'P3'): -1025.174881731636,
 ('t944', 'X'): -1026.375864592629,
 ('t945', 'D0 0101'): -1018.167081643083,
 ('t945', 'D0 0110'): -1018.167081643083,
 ('t945', 'D0 1101'): -1014.885188486301,
 ('t945', 'D0 1110'): -1014.885188486301,
 ('t945', 'G'): -1028.863660124929,
 ('t945', 'P3'): -1023.996731993638,
 ('t945', 'X'): -1025.19812686532,
 ('t971', 'D0 0111'): -984.86266986539,
 ('t971', 'D0 1111'): -981.529245880689,
 ('t971', 'G'): -999.121321289868,
 ('t971', 'P3'): -994.212472288709,
 ('t971', 'X'): -995.424735334118,
 ('t972', 'D0 0111'): -983.746082060779,
 ('t972', 'D0 1111'): -980.411654521013,
 ('t972', 'G'): -998.00906061874,
 ('t972', 'P3'): -993.098585225206,
 ('t972', 'X'): -994.311272236373}
ARM_E = {('main', 'DW1'): -987.233428656442,
 ('main', 'DW2'): -987.085403446366,
 ('main', 'E-C10'): -990.60812379471,
 ('main', 'E-C6'): -990.60812379471,
 ('main', 'E-R0'): -990.860128312507,
 ('main', 'E-R0s'): -1011.508626095871,
 ('main', 'E-R4'): -990.860128312507,
 ('main', 'HW1'): -993.975028274442,
 ('main', 'HW2'): -993.975028274442,
 ('main', 'LW1'): -1001.078421414984,
 ('main', 'LW2'): -1001.078421414984,
 ('main', 'MW1'): -997.465555196385,
 ('main', 'MW2'): -997.465555196385,
 ('main', 'SKEW-C'): -1001.078421414984,
 ('main', 'SKEW-R'): -1001.078421414984,
 ('r758', 'DW1'): -959.30327572787,
 ('r759', 'DW1'): -956.628962711435,
 ('r874', 'LW1'): -1031.893889856204,
 ('r874', 'LW2'): -1031.893889856204,
 ('r875', 'LW1'): -1035.863171209573,
 ('r875', 'LW2'): -1035.863171209574,
 ('t944', 'MW1'): -1019.346961103882,
 ('t944', 'MW2'): -1019.346961103882,
 ('t945', 'MW1'): -1014.885188486301,
 ('t945', 'MW2'): -1014.8851884863,
 ('t971', 'HW1'): -981.529245880689,
 ('t971', 'HW2'): -981.529245880689,
 ('t972', 'HW1'): -972.661762422712,
 ('t972', 'HW2'): -972.661762422712}
EXPECT_CROSS = {('main', 'DW1'): '1.8: H(5,0) +1 | 2.0: H(9,0) +1, H(2,4) -1, H(2,8) -1 | 2.9: H(5,0) -1, H(9,0) -1 | 3.0: H(2,4) +1, '
                  'H(2,8) +1 | 3.4: H(1,0) -1 | 3.8: H(2,0) +1',
 ('main', 'DW2'): '1.8: H(1,4) +1 | 2.0: H(10,0) -1 | 2.1: H(5,4) +1 | 2.9: H(10,0) +1, H(1,4) -1, H(5,4) -1 | 3.5: '
                  'H(9,4) -1 | 3.7: H(10,4) +1 | 4.6: H(10,8) +1 | 6.1: H(10,8) -1',
 ('main', 'E-C10'): '3.4: H(10,0) -1, H(10,4) -1, H(10,8) -1 | 6.0: H(9,0) +1, H(9,4) +1, H(9,8) +1',
 ('main', 'E-C6'): '3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 6.0: H(5,0) +1, H(5,4) +1, H(5,8) +1',
 ('main', 'E-R0'): '3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.6: H(2,0) -1, H(6,0) -1, H(10,0) -1',
 ('main', 'E-R0s'): '3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.5: H(2,0) -1, H(6,0) -1, H(10,0) -1',
 ('main', 'E-R4'): '3.6: H(1,4) +1, H(5,4) +1, H(9,4) +1 | 4.6: H(2,4) -1, H(6,4) -1, H(10,4) -1',
 ('main', 'HW1'): '1.8: H(9,0) +1 | 2.1: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | '
                  '4.5: H(6,4) +1, H(6,8) +1 | 6.2: H(6,4) -1, H(6,8) -1',
 ('main', 'HW2'): '1.2: V(6,0) +1, V(6,11) -1 | 1.8: H(9,0) +1 | 2.1: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: '
                  'H(5,0) -1 | 3.7: H(6,0) +1 | 4.5: H(6,4) +1, H(6,8) +1 | 6.2: H(6,4) -1, H(6,8) -1',
 ('main', 'LW1'): '1.8: H(5,0) +1 | 2.1: H(9,0) +1 | 2.8: H(9,0) -1 | 2.9: H(5,0) -1 | 3.5: H(1,0) -1 | 3.7: H(2,0) +1 '
                  '| 4.6: H(2,4) +1, H(2,8) +1 | 6.1: H(2,4) -1, H(2,8) -1',
 ('main', 'LW2'): '1.2: V(6,0) +1, V(6,11) -1 | 1.8: H(9,0) +1 | 2.1: H(1,0) +1 | 2.8: H(1,0) -1 | 2.9: H(9,0) -1 | '
                  '3.5: H(5,0) -1 | 3.7: H(6,0) +1 | 4.6: H(6,4) +1, H(6,8) +1 | 6.1: H(6,4) -1, H(6,8) -1',
 ('main', 'MW1'): '1.8: H(9,0) +1 | 2.1: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | '
                  '4.5: H(6,8) +1 | 4.7: H(6,4) +1 | 6.1: H(6,4) -1 | 6.2: H(6,8) -1',
 ('main', 'MW2'): '1.8: H(9,0) +1 | 2.1: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | '
                  '4.5: H(6,4) +1 | 4.7: H(6,8) +1 | 6.1: H(6,8) -1 | 6.2: H(6,4) -1',
 ('main', 'SKEW-C'): '1.9|2.9: H(5,0) +1 | 2.2|3.2: H(9,0) +1 | 2.8|3.8: H(9,0) -1 | 2.9|3.9: H(2,0) +1, H(5,0) -1 | '
                     '3.3|4.3: H(1,0) -1 | 3.6|4.6: H(2,4) +1, H(2,8) +1 | 5.1|6.1: H(2,4) -1, H(2,8) -1',
 ('main', 'SKEW-R'): '1.8|0.8: V(2,0) +1, H(5,0) +1, V(2,11) -1 | 2.1|1.1: H(9,0) +1 | 2.9|1.9: H(9,0) -1 | 3.0|2.0: '
                     'H(5,0) -1 | 3.7|2.7: H(1,0) -1 | 4.4|3.4: H(2,0) +1 | 5.6|4.6: H(2,4) +1, H(2,8) +1 | 2pi|6.1: '
                     'H(2,4) -1, H(2,8) -1',
 ('r758', 'DW1'): '2.0: H(5,0) +1 | 2.3: V(10,0) +1, H(2,4) -1, H(2,8) -1, V(10,11) -1 | 2.9: H(2,4) +1, H(2,8) +1 | '
                  '3.0: H(5,0) -1 | 3.6: H(1,0) -1, H(2,0) +1 | 4.5: H(9,0) -1 | 6.2: H(9,0) +1',
 ('r759', 'DW1'): '2.0: H(5,0) +1 | 2.2: H(2,4) -1, H(2,8) -1 | 2.3: H(9,0) +1 | 2.9: H(5,0) -1, H(9,0) -1, H(2,4) +1, '
                  'H(2,8) +1 | 3.4: H(1,0) -1 | 3.8: H(2,0) +1',
 ('r874', 'LW1'): '1.6: H(5,0) +1 | 2.0: H(9,0) +1 | 2.9: H(9,0) -1 | 3.0: H(5,0) -1 | 3.6: H(1,0) -1 | 3.7: H(2,0) +1 '
                  '| 4.7: H(2,4) +1, H(2,8) +1 | 6.1: H(2,4) -1, H(2,8) -1',
 ('r874', 'LW2'): '1.4: V(6,0) +1, V(6,11) -1 | 1.6: H(9,0) +1 | 2.0: H(1,0) +1 | 2.9: H(1,0) -1 | 3.0: H(9,0) -1 | '
                  '3.6: H(5,0) -1 | 3.7: H(6,0) +1 | 4.7: H(6,4) +1, H(6,8) +1 | 6.1: H(6,4) -1, H(6,8) -1',
 ('r875', 'LW1'): '1.6: H(5,0) +1 | 1.9: H(9,0) +1, H(10,0) -1 | 3.1: H(5,0) -1 | 3.5: H(2,0) +1 | 3.8: H(1,0) -1 | '
                  '4.5: H(9,0) -1 | 4.6: H(2,4) +1, H(2,8) +1 | 6.1: H(9,0) +1, H(2,4) -1, H(2,8) -1',
 ('r875', 'LW2'): '1.4: V(6,0) +1, V(6,11) -1 | 1.6: H(9,0) +1 | 1.9: H(1,0) +1, H(2,0) -1 | 3.1: H(9,0) -1 | 3.5: '
                  'H(6,0) +1 | 3.8: H(5,0) -1 | 4.5: H(1,0) -1 | 4.6: H(6,4) +1, H(6,8) +1 | 6.1: H(1,0) +1, H(6,4) '
                  '-1, H(6,8) -1',
 ('t944', 'MW1'): '1.7: H(9,0) +1 | 2.0: H(1,0) +1, H(2,0) -1 | 3.0: H(9,0) -1 | 3.5: H(6,0) +1 | 3.8: H(5,0) -1 | '
                  '4.5: H(1,0) -1, H(6,8) +1 | 4.6: H(6,4) +1 | 6.0: H(1,0) +1, H(6,4) -1 | 6.1: H(6,8) -1',
 ('t944', 'MW2'): '1.7: H(9,0) +1 | 2.0: H(1,0) +1, H(2,0) -1 | 3.0: H(9,0) -1 | 3.5: H(6,0) +1 | 3.8: H(5,0) -1 | '
                  '4.5: H(1,0) -1, H(6,4) +1 | 4.6: H(6,8) +1 | 6.0: H(1,0) +1, H(6,8) -1 | 6.1: H(6,4) -1',
 ('t945', 'MW1'): '1.7: H(9,0) +1 | 2.0: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | '
                  '4.5: H(6,8) +1 | 4.7: H(6,4) +1 | 6.0: H(6,4) -1 | 6.1: H(6,8) -1',
 ('t945', 'MW2'): '1.7: H(9,0) +1 | 2.0: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | '
                  '4.5: H(6,4) +1 | 4.7: H(6,8) +1 | 6.0: H(6,8) -1 | 6.1: H(6,4) -1',
 ('t971', 'HW1'): '1.9: H(9,0) +1 | 2.2: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | '
                  '4.5: H(6,4) +1, H(6,8) +1 | 2pi: H(6,4) -1, H(6,8) -1',
 ('t971', 'HW2'): '1.3: V(6,0) +1, V(6,11) -1 | 1.9: H(9,0) +1 | 2.2: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: '
                  'H(5,0) -1 | 3.7: H(6,0) +1 | 4.5: H(6,4) +1, H(6,8) +1 | 2pi: H(6,4) -1, H(6,8) -1',
 ('t972', 'HW1'): '1.9: H(9,0) +1 | 2.2: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | '
                  '4.5: H(6,4) +1, H(6,8) +1',
 ('t972', 'HW2'): '1.3: V(6,0) +1, V(6,11) -1 | 1.9: H(9,0) +1 | 2.2: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: '
                  'H(5,0) -1 | 3.7: H(6,0) +1 | 4.5: H(6,4) +1, H(6,8) +1'}

NETS = {
    "LW1": ((2, -1), (4, 1)),
    "LW2": ((10, -1), (12, 1), (13, 1), (277, -1)),
    "HW1": ((10, -1), (12, 1)),
    "HW2": ((10, -1), (12, 1), (13, 1), (277, -1)),
    "DW1": ((2, -1), (4, 1)),
    "DW2": ((114, -1), (116, 1)),
    "MW1": ((10, -1), (12, 1)),
    "MW2": ((10, -1), (12, 1)),
    "E-R0": ((2, 1), (4, -1), (10, 1), (12, -1), (18, 1), (20, -1)),
    "E-C10": ((18, 1), (20, -1), (114, 1), (116, -1), (210, 1), (212, -1)),
    "E-R4": ((98, 1), (100, -1), (106, 1), (108, -1), (114, 1), (116, -1)),
    "E-C6": ((10, 1), (12, -1), (106, 1), (108, -1), (202, 1), (204, -1)),
    "E-R0s": ((2, 1), (4, -1), (10, 1), (12, -1), (18, 1), (20, -1)),
    "SKEW-R": ((2, -1), (4, 1), (5, 1), (269, -1)),
    "SKEW-C": ((2, -1), (4, 1)),
}
FAIL_CLASS = {
    ("r758", "DW1"): "Lost", ("r875", "LW1"): "Lost", ("r875", "LW2"): "Lost",
    ("t944", "MW1"): "Lost", ("t944", "MW2"): "Lost",
    ("t972", "HW1"): "Stray", ("t972", "HW2"): "Stray",
}
FAIL_NET = {
    ("r758", "DW1"): ((2, -1), (4, 1), (21, 1), (285, -1)),
    ("r875", "LW1"): ((2, -1), (4, 1), (18, 1), (20, -1)),
    ("r875", "LW2"): ((2, 1), (4, -1), (10, -1), (12, 1), (13, 1), (277, -1)),
    ("t944", "MW1"): ((2, 1), (4, -1), (10, -1), (12, 1)),
    ("t944", "MW2"): ((2, 1), (4, -1), (10, -1), (12, 1)),
    ("t972", "HW1"): ((10, -1), (12, 1), (108, 1), (204, 1)),
    ("t972", "HW2"): ((10, -1), (12, 1), (13, 1), (108, 1), (204, 1), (277, -1)),
}
FAIL_END = {
    ("r758", "DW1"): (1, 2, 5, 6, 37, 38, 41, 42, 49, 50, 53, 54, 85, 86, 89, 90, 97, 98, 101, 102, 133, 134, 137, 138),
    ("r875", "LW1"): (1, 2, 5, 6, 133, 134, 137, 138),
    ("r875", "LW2"): (5, 6, 9, 10, 137, 138, 141, 142),
    ("t944", "MW1"): (5, 6, 9, 10, 93, 94, 105, 106, 137, 138, 141, 142),
    ("t944", "MW2"): (5, 6, 9, 10, 45, 46, 57, 58, 137, 138, 141, 142),
    ("t972", "HW1"): (1, 2, 5, 6, 9, 10, 42, 45, 46, 54, 57, 58, 90, 93, 94, 102, 105, 106, 133, 134, 137, 138, 141, 142),
    ("t972", "HW2"): (1, 2, 5, 6, 9, 10, 42, 45, 46, 54, 57, 58, 90, 93, 94, 102, 105, 106, 133, 134, 137, 138, 141, 142),
}
FAIL_SIDE = {
    ("r758", "DW1"): "cell (10,0) vertical, loss rung 2.3, site bonds crossed by then: V(10,0), V(10,11)",
    ("r875", "LW1"): "cell (10,0) horizontal, loss rung 1.9, site bonds crossed by then: H(9,0), H(10,0)",
    ("r875", "LW2"): "cell (2,0) horizontal, loss rung 1.9, site bonds crossed by then: H(1,0), H(2,0)",
    ("t944", "MW1"): "cell (2,0) horizontal, loss rung 2.0, site bonds crossed by then: H(1,0), H(2,0)",
    ("t944", "MW2"): "cell (2,0) horizontal, loss rung 2.0, site bonds crossed by then: H(1,0), H(2,0)",
}
FAIL_STRAY = {
    ("t972", "HW1"): (42, 54, 90, 102),
    ("t972", "HW2"): (42, 54, 90, 102),
}
FAIL_PARTIAL = {
    ("t972", "HW1"): ((6, 4), (6, 8)),
    ("t972", "HW2"): ((6, 4), (6, 8)),
}
ARMS = {
    "LW1": ("1000", "D0", "W2", 0.0), "LW2": ("1100", "D0", "W6", 0.0),
    "HW1": ("0111", "D0", "W6", 0.0), "HW2": ("1111", "D0", "W6", 0.0),
    "DW1": ("1000", "D1", "W2", 0.0), "DW2": ("0100", "D1", "W104", 0.0),
    "MW1": ("0101", "D0", "W6", 0.0), "MW2": ("0110", "D0", "W6", 0.0),
    "E-R0": ("1111", "D1", "ER0", 0.0), "E-C10": ("1111", "D1", "EC10", 0.0),
    "E-R4": ("1111", "D1", "ER4", 0.0), "E-C6": ("1111", "D1", "EC6", 0.0),
    "E-R0s": ("1100", "D0", "ER0", 0.0), "SKEW-R": ("1100", "D0", "W2", 1.0), "SKEW-C": ("1000", "D0", "W2", -1.0),
}
PARTNER = {
    "LW1": ("1100", "D0"), "SKEW-C": ("1100", "D0"), "HW1": ("1111", "D0"),
    "MW1": ("1101", "D0"), "MW2": ("1110", "D0"),
    "LW2": "own", "HW2": "own", "SKEW-R": "own", "E-R0s": "G",
}
EXPOSED = (
    ("LW1", (10, 0), "jl", "vL", "vR"), ("LW1", (6, 0), "jr", "vL", "vR"),
    ("LW2", (2, 0), "jl", "vL", "vR"), ("LW2", (10, 0), "jr", "vL", "vR"),
    ("HW1", (2, 0), "jl_hw", "vL", "vR"), ("HW1", (10, 0), "jr", "vL", "vR"),
    ("HW2", (2, 0), "jl_hw", "vL", "vR"), ("HW2", (10, 0), "jr", "vL", "vR"),
    ("DW1", (10, 0), "jl", "vL", "vR"), ("DW1", (6, 0), "jr", "vL", "vR"),
    ("DW1", (2, 4), "col", "vR", "vL"), ("DW1", (2, 8), "col", "vR", "vL"),
    ("DW2", (6, 4), "jl", "vL", "vR"), ("DW2", (2, 4), "jr", "vL", "vR"),
    ("DW2", (10, 0), "col", "vR", "vL"),
    ("MW1", (2, 0), "jl_mw", "vL", "vR"), ("MW1", (10, 0), "jr", "vL", "vR"),
    ("MW2", (2, 0), "jl_mw", "vL", "vR"), ("MW2", (10, 0), "jr", "vL", "vR"),
)
EDGES = {
    "jl": {"common": (0.7585, 0.8745), "J": (0.7331, 0.8729), "T": (0.7316, 0.8440)},
    "jl_hw": {"common": (0.7585, 0.8745), "J": (0.7305, 0.8851), "T": (0.7288, None)},
    "jl_mw": {"common": (0.7585, 0.8745), "J": (0.7322, 0.8787), "T": (0.7302, None)},
    "jr": {"common": (0.7585, 0.8745), "J": (0.7420, 0.9061), "T": (0.7406, 0.8584)},
    "col": {"common": (0.7585, 0.8745), "J": (0.7244, 0.8947), "T": (0.7241, 0.8537)},
}
TH = np.linspace(0.0, math.pi, 400001)
TP = 2.0 * math.pi
RUNGS = [k / 10.0 for k in range(1, 63)] + [TP]
G_CACHE = {}
L = None
SESS = None
HASH = None
IN_FINISH = False
T0 = None
STATE = {
    "stop": None, "runs": 0, "verdict": None, "replay_ok": True, "replay_notes": [],
    "clean": {}, "draws": {}, "score": None, "library": None, "seed0": None, "seed19": None,
    "xi0": None, "eta0": None, "clips": {}, "clean_ph": None, "means": [], "g096": None,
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


def sha_file(name):
    raw = open(os.path.join(HERE, name), "rb").read()
    return hashlib.sha256(raw).hexdigest(), raw


def counts(raw):
    return raw.count(b"\r"), raw.count(b"\n")


def seed_of(label):
    return int(hashlib.sha256((HASH + ":" + label).encode("ascii")).hexdigest()[:16], 16)


def g_of(tau):
    key = float(tau)
    got = G_CACHE.get(key)
    if got is None:
        got = float(np.max(np.sin(TH) / np.sqrt(1.0 - key * np.sin(TH / 2.0) ** 2)))
        G_CACHE[key] = got
    return got


def F(x, y):
    return (x % N) + N * (y % N)


def H(x, y):
    return 2 * F(x, y)


def V(x, y):
    return H(x, y) + 1


def face_tuple(cell):
    x, y = cell
    return (F(x - 1, y), F(x, y), F(x - 1, y - 1), F(x, y - 1))


def face_set(cell):
    return frozenset(face_tuple(cell))


def pattern_cells(pat, mode):
    cells = [T_CELL]
    for mate, bit in zip(MATES, pat):
        if bit == "1":
            cells.append(mate)
    if mode == "D1":
        cells.extend(DIAG)
    return cells


def pattern_key(pat, mode):
    return mode + " " + pat


def union_faces(cells):
    acc = []
    for cell in cells:
        acc.extend(face_tuple(cell))
    return tuple(sorted(acc))


def row_line(y, sign):
    return [(H(x - 1, y), sign) for x in (2, 6, 10)]


def col_line(x, sign):
    return [(H(x, y), sign) for y in (0, 4, 8)]


DRIVES = {
    "W2": (row_line(0, -1), col_line(2, +1), "write", (2, 0)),
    "W6": (row_line(0, -1), col_line(6, +1), "write", (6, 0)),
    "W104": (row_line(4, -1), col_line(10, +1), "write", (10, 4)),
    "ER0": (row_line(0, +1), [], "erase", ((2, 0), (6, 0), (10, 0))),
    "EC10": ([], col_line(10, -1), "erase", ((10, 0), (10, 4), (10, 8))),
    "ER4": (row_line(4, +1), [], "erase", ((2, 4), (6, 4), (10, 4))),
    "EC6": ([], col_line(6, -1), "erase", ((6, 0), (6, 4), (6, 8))),
}


def pass_faces(arm):
    pat, mode, drive, _lead = ARMS[arm]
    start = union_faces(pattern_cells(pat, mode))
    _row, _col, kind, target = DRIVES[drive]
    if kind == "write":
        return tuple(sorted(set(start) | set(face_tuple(target))))
    if arm == "E-R0s":
        return ()
    drop = []
    for cell in target:
        drop.extend(face_tuple(cell))
    return tuple(sorted(set(start) - set(drop)))


def rung_pairs(lead):
    n = int(round(abs(lead) / 0.1))
    fast = RUNGS + [TP] * n
    slow = [0.0] * n + RUNGS
    if lead >= 0:
        return list(zip(fast, slow))
    return list(zip(slow, fast))


def tag_of(value):
    if value is None:
        return "Return"
    if abs(value - TP) < 1e-12:
        return "2pi"
    return "%.1f" % value


def site_bonds(cell):
    x, y = cell
    return (H(x - 1, y), H(x, y), V(x, y), V(x, y - 1))


def horiz_bonds(cell):
    x, y = cell
    return (H(x - 1, y), H(x, y))


def vert_bonds(cell):
    x, y = cell
    return (V(x, y), V(x, y - 1))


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


def classify_arm(arm, start_faces, end_faces, index, zero, capped, usable):
    if capped or (not usable) or index is None or index >= 1 or zero is None or zero >= 2:
        return "Unclassified"
    wanted = frozenset(pass_faces(arm))
    start_fs = frozenset(start_faces)
    end_fs = frozenset(end_faces)
    if (start_fs & wanted) - end_fs:
        return "Lost"
    _pat, _mode, drive, _lead = ARMS[arm]
    _row, _col, kind, target = DRIVES[drive]
    if arm in MISSED_ARMS and not face_set(target) <= end_fs:
        return "Missed"
    if kind == "erase":
        for cell in target:
            if face_set(cell) & end_fs:
                return "Not erased"
    extra = set(end_faces) - set(start_faces)
    if kind == "write":
        extra -= set(face_tuple(target))
    if extra:
        return "Stray"
    if end_fs == wanted and index == 0 and zero == 1:
        return "Pass"
    return "No class"


def stray_of(arm, start_faces, end_faces):
    _pat, _mode, drive, _lead = ARMS[arm]
    _row, _col, kind, target = DRIVES[drive]
    extra = set(end_faces) - set(start_faces)
    if kind == "write":
        extra -= set(face_tuple(target))
    return tuple(sorted(extra))


def partial_cells(end_faces):
    end_fs = frozenset(end_faces)
    found = []
    for cell in ALL_CELLS:
        n = len(face_set(cell) & end_fs)
        if 0 < n < 4:
            found.append(cell)
    return tuple(found)


def shift(ph, dx, dy):
    out = np.empty_like(ph)
    for site in range(N * N):
        x, y = site % N, site // N
        out[((x + dx) % N) + N * ((y + dy) % N)] = ph[site]
    return out


def local_bname(bond):
    site = bond // 2
    x, y = site % N, site // N
    kind = "H" if bond % 2 == 0 else "V"
    return "%s(%d,%d)" % (kind, x, y)


def card_ends():
    tl = np.empty(NB, dtype=int)
    hd = np.empty(NB, dtype=int)
    for y in range(N):
        for x in range(N):
            bond = 2 * (x + N * y)
            tl[bond] = F(x, y)
            hd[bond] = F(x + 1, y)
            tl[bond + 1] = F(x, y)
            hd[bond + 1] = F(x, y + 1)
    return tl, hd


def labels_of(net):
    return tuple((int(b), int(net[b])) for b in np.flatnonzero(net))


def fmt_labels(pairs):
    if not pairs:
        return "none"
    return L.fmt({b: k for b, k in pairs})


def fmt_faces(faces):
    return "[" + ", ".join(str(int(x)) for x in faces) + "]"


def fmt_cells(cells):
    return " ".join("(%d,%d)" % cell for cell in cells) or "-"


def phase_buf(ph):
    return hashlib.sha256(np.ascontiguousarray(ph).tobytes()).hexdigest()


def chi_step(ph0, ph1, lab):
    delta = (L.chi(ph1) - L.chi(ph0)).astype(np.int64)
    pred = np.asarray(lab, dtype=np.int64) @ np.asarray(L.WIND, dtype=np.int64)
    return bool(np.array_equal(delta, pred))


def lam_of(ev):
    above = ev[ev > 1e-9]
    return float(above[0]) if above.size else float("nan")


def do_relax(ph, amp, setting):
    STATE["runs"] += 1
    try:
        q, lab, _n = L.relax(ph, amp, setting)
    except RuntimeError as ex:
        if "relax cap" not in str(ex):
            raise
        return None, None, True, False
    return q, lab, False, chi_step(ph, q, lab)


def make_setting(name, jay, tau):
    return L.Setting(name, J=np.array(jay, dtype=float, copy=True), tau=np.array(tau, dtype=float, copy=True))


def settle(ph, setting):
    q, lab, capped, ok = do_relax(ph, L.A0, setting)
    if capped or q is None:
        return None, {"capped": True, "chi_ok": False, "E": None, "set": None, "index": None, "zero": None, "labels": None, "buf": None, "l1": None}
    index, zero, ev = L.index_zero(q, setting)
    return q, {
        "capped": False, "chi_ok": ok, "E": float(L.energy(q, L.A0, setting)),
        "set": tuple(int(x) for x in L.dset(q)), "index": int(index), "zero": int(zero),
        "labels": labels_of(lab), "buf": phase_buf(q), "l1": lam_of(ev), "_ph": q,
    }


def drive_turn(start, setting, row_part, col_part, lead):
    pairs = rung_pairs(lead)
    ph = start.copy()
    steps = []
    events = []
    net = np.zeros(NB, dtype=int)
    seen = np.zeros(NB, dtype=bool)
    n_nz = 0
    usable = True
    skew = lead != 0.0
    schedule = list(pairs) + [(None, None)]
    for ta, tb in schedule:
        amp = L.A0.copy()
        if ta is not None:
            for bond, sign in row_part:
                amp[bond] += sign * ta
            for bond, sign in col_part:
                amp[bond] += sign * tb
        q, lab, capped, ok = do_relax(ph, amp, setting)
        if skew and ta is not None:
            tag = "%s|%s" % (tag_of(ta), tag_of(tb))
        else:
            tag = tag_of(ta)
        if capped or q is None:
            return None, net, " | ".join(events) or "none", steps, True, False, n_nz, 0
        if not ok:
            usable = False
        net = net + lab
        nz = np.flatnonzero(lab)
        n_nz += int(nz.size)
        seen[nz] = True
        if lab.any():
            events.append("%s: %s" % (tag, L.fmt(L.as_dict(lab))))
        steps.append((set(int(b) for b in nz), frozenset(int(f) for f in L.dset(q)), tag))
        ph = q
    n_cancel = int(np.count_nonzero(seen & (net == 0)))
    return ph, net, " | ".join(events) or "none", steps, False, usable, n_nz, n_cancel


def cell_metrics(jay, tau):
    out = {}
    for cell in ALL_CELLS:
        bonds = []
        ics = []
        for bond in site_bonds(cell):
            ic = float(jay[bond] * g_of(tau[bond]))
            bonds.append((bond, float(jay[bond]), float(tau[bond]), ic))
            ics.append(ic)
        vbar = 0.5 * (ics[2] + ics[3])
        out[cell] = {"bonds": bonds, "vL": vbar / ics[0], "vR": vbar / ics[1]}
    return out


def side_text(cell, item):
    side, rung, bonds = item
    names = ", ".join(L.bname(b) for b in bonds) or "none"
    rung_s = "-" if rung is None else rung
    return "cell (%d,%d) %s, loss rung %s, site bonds crossed by then: %s" % (cell[0], cell[1], side, rung_s, names)


def run_arm(arm, start_ph, setting, want_sides):
    if start_ph is None:
        return {"arm": arm, "verdict": "FAIL", "class": "Unclassified", "ran": False, "cross": "not run",
                "added": (), "lost_faces": (), "lost": [], "missed": None, "not_erased": (), "partial": (),
                "stray": (), "E": None, "index": None, "zero": None, "l1": None, "labels": None,
                "n_nz": 0, "n_cancel": 0, "buf": None, "ret": None, "end": None, "capped": True, "usable": False}
    pat, mode, drive, lead = ARMS[arm]
    row_part, col_part, kind, target = DRIVES[drive]
    ph, net, cross, steps, capped, usable, n_nz, n_cancel = drive_turn(start_ph, setting, row_part, col_part, lead)
    start_faces = tuple(int(f) for f in L.dset(start_ph))
    if capped or ph is None:
        return {"arm": arm, "verdict": "FAIL", "class": "Unclassified", "ran": True, "cross": cross,
                "added": (), "lost_faces": (), "lost": [], "missed": None, "not_erased": (), "partial": (),
                "stray": (), "E": None, "index": None, "zero": None, "l1": None, "labels": None,
                "n_nz": n_nz, "n_cancel": n_cancel, "buf": None, "ret": None, "end": None,
                "capped": True, "usable": False, "_ph": None}
    end = tuple(int(f) for f in L.dset(ph))
    index, zero, ev = L.index_zero(ph, setting)
    cls = classify_arm(arm, start_faces, end, int(index), int(zero), False, usable)
    start_fs = frozenset(start_faces)
    end_fs = frozenset(end)
    wanted = frozenset(pass_faces(arm))
    lost = []
    if want_sides or True:
        for cell in ALL_CELLS:
            faces = face_set(cell)
            if faces <= start_fs and faces <= wanted and not faces <= end_fs:
                item = loss_of(cell, steps)
                if item is not None:
                    lost.append((cell, item))
    missed = None
    if arm in MISSED_ARMS and not face_set(target) <= end_fs:
        missed = target
    not_erased = ()
    if kind == "erase":
        not_erased = tuple(cell for cell in target if face_set(cell) & end_fs)
    return {
        "arm": arm, "verdict": "PASS" if cls == "Pass" else "FAIL", "class": cls, "ran": True,
        "cross": cross, "added": tuple(sorted(end_fs - start_fs)), "lost_faces": tuple(sorted(start_fs - end_fs)),
        "lost": lost, "missed": missed, "not_erased": not_erased, "partial": partial_cells(end),
        "stray": stray_of(arm, start_faces, end), "E": float(L.energy(ph, L.A0, setting)),
        "index": int(index), "zero": int(zero), "l1": lam_of(ev), "labels": labels_of(net),
        "n_nz": n_nz, "n_cancel": n_cancel, "buf": phase_buf(ph), "ret": None, "end": end,
        "capped": False, "usable": usable, "_ph": ph,
    }


def partner_phase(arm, starts, own):
    pr = PARTNER.get(arm)
    if pr is None:
        return None, None
    if pr == "own":
        return own, "own start"
    if pr == "G":
        return starts["G"], "G"
    pat, mode = pr
    return starts[pattern_key(pat, mode)], "%s %s start" % (mode, pat)


def attach_return(rec, starts, own, setting):
    if rec["verdict"] != "PASS" or rec.get("_ph") is None:
        rec["ret"] = None
        return
    ref, name = partner_phase(rec["arm"], starts, own)
    if ref is None:
        rec["ret"] = {"partner": None, "dE": None, "dph": None, "exact": None, "note": "no partner"}
        return
    d_energy = float(L.energy(rec["_ph"], L.A0, setting) - L.energy(ref, L.A0, setting))
    delta = (rec["_ph"] - ref) - (rec["_ph"][0] - ref[0])
    delta = (delta + np.pi) % (2.0 * np.pi) - np.pi
    dph = float(np.abs(delta).max())
    rec["ret"] = {"partner": name, "dE": d_energy, "dph": dph, "exact": abs(d_energy) <= 1e-9 and dph <= 1e-6, "note": None}


def near(got, exp):
    return got is not None and abs(got - exp) <= 1e-9


def require(ok, msg):
    if not ok:
        emit("REQUIRE FAIL %s" % msg)
        stop(msg)


def stop(msg):
    STATE["stop"] = msg
    emit("STOP %s" % msg)
    finish(1)


def needed_patterns(arms):
    need = []
    for arm in arms:
        pat, mode = ARMS[arm][:2]
        key = (pat, mode)
        if key not in need:
            need.append(key)
        pr = PARTNER.get(arm)
        if pr not in (None, "own", "G") and pr not in need:
            need.append(pr)
    return need


def make_pattern(gee, tw, pat, mode, setting):
    cells = pattern_cells(pat, mode)
    base = gee.copy()
    for cell in cells:
        base = base + tw[cell]
    return settle(base, setting)


def why_start(name, rec, expect):
    if rec["capped"]:
        return "%s capped" % name
    if not rec["chi_ok"]:
        return "%s chi" % name
    bits = []
    if rec["set"] != expect:
        bits.append("set %s" % fmt_faces(rec["set"]))
    if rec["index"] != 0:
        bits.append("index %s" % rec["index"])
    if rec["zero"] != 1:
        bits.append("zero %s" % rec["zero"])
    if not bits:
        return None
    return "%s became %s labels %s" % (name, ", ".join(bits), fmt_labels(rec["labels"]))


def arm_match(old, new):
    return old["E"] == new["E"] and old["end"] == new["end"] and old["labels"] == new["labels"] and old["cross"] == new["cross"]


def format_start(name, rec):
    tilt = ""
    if rec.get("tilt") is not None:
        tilt = " tilt %s" % fmt_labels(rec["tilt"])
    return "START %s %s E %s set %s index %s zero %s labels %s buf %s%s" % (
        name, "FAIL" if rec.get("capped") or rec.get("set") is None else "ok",
        "-" if rec["E"] is None else "%.12f" % rec["E"], fmt_faces(rec["set"] or ()),
        rec["index"], rec["zero"], fmt_labels(rec["labels"]), rec["buf"] or "-", tilt)


def format_arm(rec):
    lost = " ".join(side_text(cell, item) for cell, item in rec["lost"]) or "-"
    ret = ""
    if rec["ret"] is not None:
        item = rec["ret"]
        if item["dE"] is None:
            ret = " RETURN no partner"
        else:
            ret = " RETURN vs %s dE %.3e (%.16e) dph %.3e (%.16e) %s" % (
                item["partner"], item["dE"], item["dE"], item["dph"], item["dph"], "EXACT" if item["exact"] else "NOT EXACT")
    lines = ["ARM %s %s class %s added %s lost-faces %s lost %s missed %s not-erased %s partial %s stray %s E %s index %s zero %s l1 %s net %s nz %s cancel %s buf %s%s" % (
        rec["arm"], rec["verdict"], rec["class"], fmt_faces(rec["added"]), fmt_faces(rec["lost_faces"]), lost,
        fmt_cells([rec["missed"]]) if rec["missed"] else "-", fmt_cells(rec["not_erased"]), fmt_cells(rec["partial"]),
        fmt_faces(rec["stray"]), "-" if rec["E"] is None else "%.12f" % rec["E"], rec["index"], rec["zero"],
        "-" if rec["l1"] is None else "%.12f" % rec["l1"], fmt_labels(rec["labels"]), rec["n_nz"], rec["n_cancel"],
        rec["buf"] or "-", ret)]
    lines.append("CROSS %s %s" % (rec["arm"], rec["cross"]))
    return lines


def metric_lines(metrics):
    bits = []
    for cell in ALL_CELLS:
        item = metrics[cell]
        bond_txt = " ".join("%d J %.17g T %.17g Ic %.17g" % bond for bond in item["bonds"])
        bits.append("CELL (%d,%d) vL %.17g vR %.17g %s" % (cell[0], cell[1], item["vL"], item["vR"], bond_txt))
    return bits


def rng_span(values):
    if not values:
        return "none"
    return "%.17g %.17g" % (min(values), max(values))


def finish(code):
    global IN_FINISH, SESS
    if IN_FINISH:
        raise SystemExit(code)
    IN_FINISH = True
    wall = time.time() - T0
    stamp = et_now()
    if STATE["score"] is None and code == 0:
        score_rows()
    if code == 0 and STATE["verdict"] is None:
        score_rows()
    write_outcome(stamp, wall)
    emit("SEAL RECHECK %s %s" % (HASH, "PASS" if sha_file(LETTER)[0] == HASH else "FAIL"))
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


def check_files():
    arrays = {}
    for name, exp in FILES.items():
        path = os.path.join(HERE, name)
        if not os.path.exists(path):
            emit("HASH %s FAIL missing" % name)
            stop("hash %s" % name)
        got, _raw = sha_file(name)
        if got != exp:
            emit("HASH %s FAIL" % name)
            stop("hash %s" % name)
        emit("HASH %s PASS" % name)
    for name, exp in BUFFERS.items():
        arr = np.load(os.path.join(HERE, name))
        got = hashlib.sha256(np.ascontiguousarray(arr).tobytes()).hexdigest()
        if got != exp:
            emit("BUFFER %s FAIL" % name)
            stop("buffer %s" % name)
        emit("BUFFER %s PASS" % name)
        arrays[name] = np.array(arr, dtype=float, copy=True)
    return arrays


def library_check():
    proc = subprocess.Popen(
        [sys.executable, "-u", os.path.join(HERE, "SHAPE_LIB_CHECK.py")],
        cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
        env=os.environ.copy())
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


def bond_check():
    tl, hd = card_ends()
    require(np.array_equal(tl, np.asarray(L.TL)) and np.array_equal(hd, np.asarray(L.HD)), "bond ends")
    for bond in range(NB):
        require(L.bname(bond) == local_bname(bond), "bond name %d" % bond)
    want = []
    for cell in ALL_CELLS:
        x, y = cell
        want.append((H(x - 1, y), "H(%d,%d)" % ((x - 1) % N, y % N)))
        want.append((H(x, y), "H(%d,%d)" % (x % N, y % N)))
        want.append((V(x, y), "V(%d,%d)" % (x % N, y % N)))
        want.append((V(x, y - 1), "V(%d,%d)" % (x % N, (y - 1) % N)))
    for bond in LINE_BONDS:
        want.append((bond, local_bname(bond)))
    seen = set()
    for bond, name in want:
        if bond in seen:
            continue
        seen.add(bond)
        require(L.bname(bond) == name and int(L.TL[bond]) == tl[bond] and int(L.HD[bond]) == hd[bond], "table %d" % bond)
        emit("BOND %d %s tail %d head %d" % (bond, name, int(L.TL[bond]), int(L.HD[bond])))
    emit("BOND CHECK PASS")


def pace(label, mark):
    now = time.time()
    runs = STATE["runs"]
    dt = now - mark[0]
    n = runs - mark[1]
    emit("PACE %s runs %d %.3f s %.3f s each" % (label, n, dt, dt / n if n else 0.0))
    mark[0] = now
    mark[1] = runs


VERT_SITE = tuple(sorted({b for cell in ALL_CELLS for b in vert_bonds(cell)}))
RULES = ("common", "ic", "axis")
REPLAY_ARMS = {"LW1": "D0 1000", "HW1": "D0 0111", "MW1": "D0 0101", "E-R0": "D1 1111"}
ROLE_NAME = {"jl": "just left", "jl_hw": "just left", "jl_mw": "just left", "jr": "just right", "col": "column"}


def self_test():
    assert abs(g_of(0.96) - EXPECT_G) <= 1e-9
    assert len(RUNGS) == 63 and abs(RUNGS[-1] - TP) < 1e-15
    assert len(VERT_SITE) == 18
    pairs = rung_pairs(1.0)
    assert len(pairs) == 73
    assert abs(pairs[0][0] - 0.1) < 1e-15 and pairs[0][1] == 0.0
    assert abs(pairs[10][0] - 1.1) < 1e-15 and abs(pairs[10][1] - 0.1) < 1e-15
    assert abs(pairs[-1][0] - TP) < 1e-15 and abs(pairs[-1][1] - TP) < 1e-15
    back = rung_pairs(-1.0)
    assert back[0][0] == 0.0 and abs(back[0][1] - 0.1) < 1e-15
    assert tag_of(None) == "Return" and tag_of(TP) == "2pi" and tag_of(0.0) == "0.0"
    for key, seq in SETS.items():
        if key in ("P3", "G", "X"):
            continue
        mode, pat = key.split()
        assert union_faces(pattern_cells(pat, mode)) == seq
    assert pass_faces("LW1") == SETS["D0 1100"]
    assert pass_faces("HW1") == SETS["D0 1111"]
    assert pass_faces("MW1") == SETS["D0 1101"]
    assert pass_faces("MW2") == SETS["D0 1110"]
    assert pass_faces("E-R0s") == ()
    assert "MW1" in DRAW_ORDER and "SKEW-R" not in DRAW_ORDER
    start = SETS["D0 1000"]
    wanted = pass_faces("LW1")
    assert classify_arm("LW1", start, start, 0, 1, False, True) == "Missed"
    lost = tuple(x for x in wanted if x != 9)
    assert classify_arm("LW1", start, lost, 0, 1, False, True) == "Lost"
    assert classify_arm("LW1", start, wanted, 0, 1, False, True) == "Pass"
    mw_start = SETS["D0 0101"]
    mw_miss = tuple(x for x in pass_faces("MW1") if x not in face_set((6, 0)))
    assert classify_arm("MW1", mw_start, mw_miss, 0, 1, False, True) == "Missed"
    stray_end = FAIL_END[("t972", "HW1")]
    assert classify_arm("HW1", SETS["D0 0111"], stray_end, 0, 1, False, True) == "Stray"
    assert stray_of("HW1", SETS["D0 0111"], stray_end) == FAIL_STRAY[("t972", "HW1")]
    assert partial_cells(stray_end) == FAIL_PARTIAL[("t972", "HW1")]
    geo = []
    for arm in WRITE:
        pat, mode, drive, _lead = ARMS[arm]
        _row, _col, kind, target = DRIVES[drive]
        assert kind == "write"
        for cell in pattern_cells(pat, mode):
            if cell == target:
                continue
            on_row = cell[1] == target[1] and cell[0] in (2, 6, 10)
            on_col = cell[0] == target[0] and cell[1] in (0, 4, 8)
            if on_row or on_col:
                geo.append((arm, cell))
    assert len(EXPOSED) == 19 and len(geo) == 19
    assert set((arm, cell) for arm, cell, _e, _t, _u in EXPOSED) == set(geo)
    for arm, cell, edge, tw, uw in EXPOSED:
        _pat, _mode, drive, _lead = ARMS[arm]
        _row, _col, _kind, target = DRIVES[drive]
        on_row = cell[1] == target[1]
        if on_row:
            assert (tw, uw) == ("vL", "vR")
        else:
            assert (tw, uw) == ("vR", "vL")
        if edge == "jl_hw":
            assert arm in ("HW1", "HW2")
        elif edge == "jl_mw":
            assert arm in ("MW1", "MW2")
    z = np.zeros(NB)
    z[0] = 10.0
    z[1] = -10.0
    jay, tau, nclip = j_draw(1.0, z)
    assert nclip == 2
    assert abs(jay[0] - (1.0 + 0.05 * 3.0)) < 1e-12
    assert abs(jay[1] - (1.0 + 0.05 * (-3.0)) * RATIO) < 1e-12
    assert np.all(tau == TAU0)
    jay, tau, nclip = t_draw(0.4, z)
    assert nclip == 2
    assert abs(tau[0] - 0.996) < 1e-12 and abs(tau[1] - 0.924) < 1e-12
    assert abs(jay[0] - 1.0) < 1e-15 and abs(jay[1] - RATIO) < 1e-15
    assert e_read(0.05, 0.0, 1.0, 0.5) == (True, True)
    assert e_read(0.4, 0.2, 0.25, 0.25) == (False, False)
    assert e_read(0.05, 0.4, 0.25, 1.0) == (False, True)
    assert e_read("none", 0.4, "none", 1.0) == (False, False)
    assert f_read([("T", 3, 1, 4), ("J", 1, 0, 1)]) == (True, True)
    assert f_read([("T", 0, 0, 0), ("J", 0, 0, 0)]) == (False, False)
    assert f_read([("T", 1, 2, 3)]) == (False, True)
    assert gh_read(0, 0, 0) == (False, False)
    assert gh_read(0, 0, 1) == (False, True)
    assert gh_read(1, 2, 0) == (True, True)
    assert i_read(1, 2, 1, 4) == (True, True)
    assert i_read(1, 2, 1, 2) == (False, True)
    assert i_read(0, 0, 1, 2) == (False, False)
    assert l_holds([[(0.05, False), (0.1, None), (0.2, True)]]) is False
    assert l_holds([[(0.05, False), (0.1, False)]]) is True
    assert l_holds([[(0.05, None), (0.2, True)]]) is True
    assert l_holds([[(0.05, True), (0.2, False)]]) is True
    assert star_f([{"size": 0.05, "n": 0, "write": 0}, {"size": 0.1, "n": 20, "write": 20}], "write") == (0.0, "none")
    assert star_f([{"size": 0.05, "n": 20, "write": 20}, {"size": 0.1, "n": 20, "write": 19}], "write") == (0.05, 0.1)
    for fn in (drive_turn,):
        for name in inspect.signature(fn).parameters:
            assert name not in ("set", "do_bisect", "drive_turn")
    emit("SELFTEST PASS")
    raise SystemExit(0)


def clean_arrays(ratio, tau):
    jay = np.ones(NB)
    jay[1::2] = ratio
    return jay, np.full(NB, tau)


def clip3(raw):
    return np.clip(raw, -3.0, 3.0)


def clip_n(raw):
    return int(np.count_nonzero(np.abs(raw) > 3.0))


def j_draw(size, xi):
    jay = 1.0 + 0.05 * size * clip3(xi)
    jay = np.array(jay, dtype=float, copy=True)
    jay[1::2] *= RATIO
    return jay, np.full(NB, TAU0), clip_n(xi)


def t_draw(size, eta):
    jay, _tau = clean_arrays(RATIO, TAU0)
    tau = TAU0 + 0.03 * size * clip3(eta)
    return jay, np.array(tau, dtype=float, copy=True), clip_n(eta)


def expected_net(key, arm):
    if (key, arm) in FAIL_NET:
        return FAIL_NET[(key, arm)]
    return NETS[arm]


def check_arm(key, rec):
    arm = rec["arm"]
    kind = FAIL_CLASS.get((key, arm), "Pass")
    require(rec["class"] == kind, "class %s %s %s" % (arm, key, rec["class"]))
    got_e = rec["E"] if rec["E"] is not None else float("nan")
    require(near(rec["E"], ARM_E[(key, arm)]), "energy %s %s %.12f" % (arm, key, got_e))
    require(rec["labels"] == expected_net(key, arm), "net %s %s %s" % (arm, key, fmt_labels(rec["labels"])))
    require(rec["index"] == 0 and rec["zero"] == 1, "index %s %s" % (arm, key))
    require(rec["missed"] is None, "missed %s %s" % (arm, key))
    if kind == "Lost":
        require(rec["end"] == FAIL_END[(key, arm)], "end %s %s" % (arm, key))
        got = [side_text(cell, item) for cell, item in rec["lost"]]
        require(got == [FAIL_SIDE[(key, arm)]], "side %s %s %s" % (arm, key, got))
        require(not rec["stray"] and not rec["partial"], "faces %s %s" % (arm, key))
    elif kind == "Stray":
        require(rec["end"] == FAIL_END[(key, arm)], "end %s %s" % (arm, key))
        require(rec["stray"] == FAIL_STRAY[(key, arm)], "stray %s %s" % (arm, key))
        require(rec["partial"] == FAIL_PARTIAL[(key, arm)], "partial %s %s" % (arm, key))
        require(not rec["lost"], "lost %s %s" % (arm, key))
    else:
        require(not rec["stray"] and not rec["partial"], "faces %s %s" % (arm, key))
        require(rec["end"] == pass_faces(arm), "pass set %s %s" % (arm, key))
        require(not rec["lost"], "lost %s %s" % (arm, key))
    desk = EXPECT_CROSS[(key, arm)]
    if rec["cross"] == desk:
        emit("CROSS SAME %s %s" % (arm, key))
    else:
        emit("CROSS DIFF %s %s" % (arm, key))
        emit("CROSS GOT %s" % rec["cross"])
        emit("CROSS DESK %s" % desk)
    if rec["verdict"] == "PASS" and rec["ret"] and rec["ret"]["dE"] is not None:
        require(rec["ret"]["exact"], "return %s %s" % (arm, key))


def build_clean(key, ratio, tau, parked, ground):
    jay, tau_arr = clean_arrays(ratio, tau)
    setting = make_setting("clean %.3f %.3f" % (tau, ratio), jay, tau_arr)
    p3, rec_p3 = settle(parked, setting)
    gee, rec_g = settle(ground, setting)
    tilt = L.A0.copy()
    tilt[16] = L.A0[16] + np.pi
    tilted, lab_t, cap_t, ok_t = do_relax(p3, tilt, setting)
    require(not cap_t and ok_t, "tilt %s" % key)
    ex, rec_x = settle(tilted, setting)
    rec_x["tilt"] = labels_of(lab_t)
    require(rec_p3["set"] == P3_SET and rec_p3["index"] == 0 and rec_p3["zero"] == 1 and rec_p3["labels"] == (), "P3 %s" % key)
    require(rec_g["set"] == () and rec_g["index"] == 0 and rec_g["zero"] == 1 and rec_g["labels"] == (), "G %s" % key)
    require(rec_x["set"] == X_SET and rec_x["index"] == 0 and rec_x["zero"] == 1 and rec_x["labels"] == (), "X %s" % key)
    require(rec_x["tilt"] == ((16, -1),), "tilt labels %s" % key)
    require(near(rec_p3["E"], START_E[(key, "P3")]) and near(rec_g["E"], START_E[(key, "G")]) and near(rec_x["E"], START_E[(key, "X")]), "start E %s" % key)
    tw = {}
    for cell in ALL_CELLS:
        dx, dy = cell[0] - 10, cell[1]
        tw[cell] = shift(ex, dx, dy) - shift(gee, dx, dy)
    return setting, gee, ex, tw, {"P3": rec_p3, "G": rec_g, "X": rec_x}


def run_clean_row(key, ratio, tau, arms, parked, ground):
    setting, gee, ex, tw, basics = build_clean(key, ratio, tau, parked, ground)
    starts = {"G": gee, "X": ex}
    records = [basics["P3"], basics["G"], basics["X"]]
    named = {}
    for pat, mode in needed_patterns(arms):
        ph, rec = make_pattern(gee, tw, pat, mode, setting)
        name = pattern_key(pat, mode)
        starts[name] = ph
        named[name] = rec
        require(rec["set"] == SETS[name] and rec["index"] == 0 and rec["zero"] == 1 and rec["labels"] == (), "pattern %s %s" % (name, key))
        require(near(rec["E"], START_E[(key, name)]), "pattern E %s %s" % (name, key))
    metrics = cell_metrics(setting.J, setting.tau)
    for cell, item in metrics.items():
        require(abs(item["vL"] - ratio) <= 1e-9 and abs(item["vR"] - ratio) <= 1e-9, "junction %s %s" % (cell, key))
    arm_recs = []
    for arm in arms:
        pat, mode = ARMS[arm][:2]
        own = starts[pattern_key(pat, mode)]
        rec = run_arm(arm, own, setting, True)
        attach_return(rec, starts, own, setting)
        check_arm(key, rec)
        rec["_ph"] = None
        arm_recs.append(rec)
    phases = None
    if key == "main":
        phases = {name: np.array(ph, copy=True) for name, ph in starts.items() if name != "X" and ph is not None}
        require(set(PATTERN_NAMES) <= set(phases), "clean phases")
    return {"key": key, "ratio": ratio, "tau": tau, "basics": records, "patterns": named, "arms": arm_recs, "metrics": metrics, "phases": phases}


def run_draw(row_name, size_i, size, k, jay, tau, clean_ph, ground):
    emit("DRAW %s s %.2f k %d" % (row_name, size, k))
    setting = make_setting("draw %s s %.2f k %d" % (row_name, size, k), jay, tau)
    gph, rec_g = settle(ground, setting)
    reasons = []
    why = why_start("G", rec_g, ())
    if why:
        reasons.append(why)
    phases = {}
    records = {"G": rec_g}
    if gph is not None:
        phases["G"] = gph
    for name in PATTERN_NAMES:
        ph, rec = settle(clean_ph[name], setting)
        records[name] = rec
        why = why_start(name, rec, SETS[name])
        if why:
            reasons.append(why)
        if ph is not None:
            phases[name] = ph
    arms = []
    for arm in DRAW_ORDER:
        pat, mode = ARMS[arm][:2]
        own = phases.get(pattern_key(pat, mode))
        rec = run_arm(arm, own, setting, True)
        attach_return(rec, phases, own, setting)
        rec["_ph"] = None
        arms.append(rec)
    keep = k in (0, 19) and ((row_name == "T" and size in (0.05, 0.4)) or (row_name == "J" and size in (0.25, 1.0)))
    saved = {}
    bufs = {}
    if keep:
        for name, ph in phases.items():
            saved[name] = np.array(ph, copy=True)
            bufs[name] = phase_buf(ph)
        for name, rec in records.items():
            bufs[name] = rec["buf"]
    for rec in records.values():
        rec["_ph"] = None
    return {
        "row": row_name, "size_i": size_i, "size": size, "k": k, "scored": not reasons, "left": reasons,
        "starts": records, "arms": arms, "metrics": cell_metrics(jay, tau),
        "_J": np.array(jay, copy=True), "_tau": np.array(tau, copy=True), "start_ph": saved, "start_bufs": bufs,
    }


def letter2(ground):
    jobs = (("T", TAU_SIZES, (0.05, 0.4), t_draw), ("J", J_SIZES, (0.25, 1.0), j_draw))
    for row_name, sizes, keep_sizes, draw_fn in jobs:
        for size_i, size in enumerate(sizes):
            if size not in keep_sizes:
                continue
            for k in (0, 19):
                row = STATE["draws"][(row_name, size_i, k)]
                rng = np.random.default_rng(seed_of("taupoint:%d" % k))
                xi = rng.standard_normal(NB)
                eta = rng.standard_normal(NB)
                raw = eta if row_name == "T" else xi
                jay, tau, _nclip = draw_fn(size, raw)
                ok_j = np.array_equal(jay, row["_J"]) and np.array_equal(tau, row["_tau"])
                say = "REPLAY %s J tau %s s %.2f k %d" % ("MATCH" if ok_j else "MISMATCH", row_name, size, k)
                STATE["replay_notes"].append(say)
                emit(say)
                if not ok_j:
                    STATE["replay_ok"] = False
                setting = make_setting("replay", row["_J"], row["_tau"])
                rebuilt = {}
                src = {name: STATE["clean_ph"][name] for name in PATTERN_NAMES}
                src["G"] = ground
                for name in ("G",) + PATTERN_NAMES:
                    _ph, rec = settle(src[name], setting)
                    rebuilt[name] = rec
                    old = row["start_bufs"].get(name)
                    match = old == rec["buf"]
                    say = "REPLAY %s start %s %s s %.2f k %d %s vs %s" % ("MATCH" if match else "MISMATCH", name, row_name, size, k, old, rec["buf"])
                    STATE["replay_notes"].append(say)
                    emit(say)
                    if not match:
                        STATE["replay_ok"] = False
                if row["scored"]:
                    for arm, name in REPLAY_ARMS.items():
                        old = next(item for item in row["arms"] if item["arm"] == arm)
                        start = row["start_ph"].get(name)
                        if start is None:
                            say = "REPLAY MISMATCH arm %s missing start" % arm
                            STATE["replay_notes"].append(say)
                            emit(say)
                            STATE["replay_ok"] = False
                            continue
                        new = run_arm(arm, start, setting, False)
                        match = arm_match(old, new)
                        say = "REPLAY BUF %s %s s %.2f k %d %s %s" % (arm, row_name, size, k, old["buf"], new["buf"])
                        STATE["replay_notes"].append(say)
                        emit(say)
                        say = "REPLAY %s arm %s %s s %.2f k %d" % ("MATCH" if match else "MISMATCH", arm, row_name, size, k)
                        STATE["replay_notes"].append(say)
                        emit(say)
                        if not match:
                            STATE["replay_ok"] = False
                        new["_ph"] = None
                else:
                    rec = rebuilt["G"]
                    old = row["starts"]["G"]
                    match = (not old["capped"]) and (not rec["capped"]) and old["E"] == rec["E"] and old["set"] == rec["set"] and old["labels"] == rec["labels"] and old["buf"] == rec["buf"]
                    say = "REPLAY %s G %s s %.2f k %d" % ("MATCH" if match else "MISMATCH", row_name, size, k)
                    STATE["replay_notes"].append(say)
                    emit(say)
                    if not match:
                        STATE["replay_ok"] = False


def as_num(value):
    if value == "none":
        return float("inf")
    return float(value)


def e_read(f_t, s_t, f_j, s_j):
    does_not = as_num(f_j) <= as_num(s_t)
    holds = as_num(f_t) <= as_num(s_j)
    if does_not:
        return False, True
    if holds:
        return True, True
    return False, False


def f_read(rows):
    losers = [row for row in rows if row[3] > 0]
    if not losers:
        return False, False
    return all(flagged > unflagged for _name, flagged, unflagged, _lost in losers), True


def gh_read(ic_err, common_err, exposed_lost):
    if ic_err == 0 and common_err == 0 and exposed_lost == 0:
        return False, False
    return ic_err < common_err, True


def i_read(num_t, den_t, num_j, den_j):
    if den_t == 0 or den_j == 0:
        return False, False
    return num_t * den_j > num_j * den_t, True


def l_holds(series_list):
    for series in series_list:
        scored = [(size, ok) for size, ok in series if ok is not None]
        for i, (size_a, ok_a) in enumerate(scored):
            for size_b, ok_b in scored[i + 1:]:
                if (not ok_a) and ok_b and size_b > size_a:
                    return False
    return True


def star_f(items, field):
    s_star = 0.0
    extended = False
    for item in items:
        if item["n"] == 0:
            break
        if item[field] == item["n"]:
            s_star = item["size"]
            extended = True
        else:
            break
    if not extended:
        s_star = 0.0
    first = "none"
    for item in items:
        if item["n"] == 0:
            continue
        if item[field] < item["n"]:
            first = item["size"]
            break
    return s_star, first


def blank_bucket():
    return {"flagged_lost": 0, "other_side": 0, "flagged_survived": 0, "lost_unflagged": 0}


def edge_pair(edge, rule, row_name):
    table = EDGES[edge]
    if rule == "common":
        return table["common"]
    if rule == "ic":
        return table["J"]
    return table["T"] if row_name == "T" else table["J"]


def flag_of(tee, you, pair):
    t_low, u_high = pair
    if tee < t_low:
        return "vertical"
    if u_high is not None and you > u_high:
        return "horizontal"
    return None


def add_flag(bucket, flag, lost, loss_side):
    if flag and lost:
        bucket["flagged_lost"] += 1
        if loss_side != flag:
            bucket["other_side"] += 1
    elif flag and not lost:
        bucket["flagged_survived"] += 1
    elif lost and not flag:
        bucket["lost_unflagged"] += 1


def err_of(bucket):
    return bucket["flagged_survived"] + bucket["lost_unflagged"]


def write_ok(row):
    by = {rec["arm"]: rec["class"] == "Pass" for rec in row["arms"]}
    return all(by[arm] for arm in WRITE)


def line_ok(row):
    by = {rec["arm"]: rec["class"] == "Pass" for rec in row["arms"]}
    return all(by[arm] for arm in ERASE)


def six_ok(row):
    by = {rec["arm"]: rec["class"] == "Pass" for rec in row["arms"]}
    return all(by[arm] for arm in SIX)


def arm_pass(row, arm):
    return any(rec["arm"] == arm and rec["class"] == "Pass" for rec in row["arms"])


def score_rows():
    exposed = {}
    for arm, cell, edge, tw, uw in EXPOSED:
        exposed.setdefault(arm, []).append((cell, edge, tw, uw))
    exposed_key = {(arm, cell) for arm, cell, _e, _t, _u in EXPOSED}
    rows_out = {}
    failed = []
    losses = []
    returns_bad = []
    nonexposed = []
    for row_name, sizes in (("T", TAU_SIZES), ("J", J_SIZES)):
        summary = []
        rules = {size: {rule: blank_bucket() for rule in RULES} for size in sizes}
        kept = {size: {"t": [], "u": []} for size in sizes}
        lost_r = {size: {"vertical": {"t": [], "u": []}, "horizontal": {"t": [], "u": []}, "other": {"t": [], "u": []}} for size in sizes}
        role_lost = {"just left": 0, "just right": 0, "column": 0}
        horiz = {"n": 0, "ic_miss": 0, "axis_miss": 0, "mw": {"common": 0, "ic": 0, "axis": 0, "n": 0}}
        for size_i, size in enumerate(sizes):
            draws = [STATE["draws"][(row_name, size_i, k)] for k in range(20)]
            scored = [row for row in draws if row["scored"]]
            counts = {arm: sum(1 for row in scored if arm_pass(row, arm)) for arm in DRAW_ORDER}
            item = {
                "size": size, "n": len(scored),
                "left": [(row["k"], row["left"]) for row in draws if not row["scored"]],
                "counts": counts,
                "write": sum(1 for row in scored if write_ok(row)),
                "six": sum(1 for row in scored if six_ok(row)),
                "line": sum(1 for row in scored if line_ok(row)),
            }
            summary.append(item)
            for row in scored:
                by = {rec["arm"]: rec for rec in row["arms"]}
                for rec in row["arms"]:
                    if rec["class"] != "Pass":
                        failed.append((row_name, size, row["k"], rec))
                    if rec["ret"] and rec["ret"]["dE"] is not None and not rec["ret"]["exact"]:
                        returns_bad.append((row_name, size, row["k"], rec))
                    for cell, loss_item in rec["lost"]:
                        losses.append((row_name, size, row["k"], rec["arm"], cell, loss_item, row["metrics"][cell]))
                        if rec["arm"] in WRITE and (rec["arm"], cell) not in exposed_key:
                            nonexposed.append((row_name, size, row["k"], rec["arm"], cell))
                for arm in WRITE:
                    rec = by[arm]
                    start_name = pattern_key(ARMS[arm][0], ARMS[arm][1])
                    start_fs = frozenset(row["starts"][start_name]["set"] or ())
                    lost_here = {cell: loss_item for cell, loss_item in rec["lost"]}
                    for cell, edge, tw, uw in exposed.get(arm, []):
                        if not face_set(cell) <= start_fs:
                            continue
                        metrics = row["metrics"][cell]
                        tee = metrics[tw]
                        you = metrics[uw]
                        lost = cell in lost_here
                        loss_side = lost_here[cell][0] if lost else None
                        if lost:
                            role_lost[ROLE_NAME[edge]] += 1
                        else:
                            kept[size]["t"].append(tee)
                            kept[size]["u"].append(you)
                        if lost:
                            lost_r[size][loss_side]["t"].append(tee)
                            lost_r[size][loss_side]["u"].append(you)
                        flags = {}
                        for rule in RULES:
                            flag = flag_of(tee, you, edge_pair(edge, rule, row_name))
                            flags[rule] = flag
                            add_flag(rules[size][rule], flag, lost, loss_side)
                        if lost and loss_side == "horizontal":
                            horiz["n"] += 1
                            if flags["ic"] != "horizontal":
                                horiz["ic_miss"] += 1
                            if flags["axis"] != "horizontal":
                                horiz["axis_miss"] += 1
                            if arm in ("MW1", "MW2") and row_name == "T":
                                horiz["mw"]["n"] += 1
                                for rule in RULES:
                                    if flags[rule] == "horizontal":
                                        horiz["mw"][rule] += 1
        summed = {rule: blank_bucket() for rule in RULES}
        for size in sizes:
            for rule in RULES:
                for field, value in rules[size][rule].items():
                    summed[rule][field] += value
        rows_out[row_name] = {
            "summary": summary, "rules": rules, "summed": summed, "kept": kept, "lost_r": lost_r,
            "role_lost": role_lost, "horiz": horiz,
            "write_star": star_f(summary, "write"), "line_star": star_f(summary, "line"),
            "exposed_lost": sum(role_lost.values()),
        }
    t_row = rows_out["T"]
    j_row = rows_out["J"]
    e_holds, e_ok = e_read(t_row["write_star"][1], t_row["write_star"][0], j_row["write_star"][1], j_row["write_star"][0])
    f_holds, f_ok = f_read([
        ("T", t_row["summed"]["axis"]["flagged_lost"], t_row["summed"]["axis"]["lost_unflagged"], t_row["exposed_lost"]),
        ("J", j_row["summed"]["axis"]["flagged_lost"], j_row["summed"]["axis"]["lost_unflagged"], j_row["exposed_lost"]),
    ])
    g_holds, g_ok = gh_read(err_of(j_row["summed"]["ic"]), err_of(j_row["summed"]["common"]), j_row["exposed_lost"])
    h_holds, h_ok = gh_read(err_of(t_row["summed"]["ic"]), err_of(t_row["summed"]["common"]), t_row["exposed_lost"])
    i_holds, i_ok = i_read(t_row["horiz"]["ic_miss"], t_row["horiz"]["n"], j_row["horiz"]["ic_miss"], j_row["horiz"]["n"])

    def size_holds(row_name, size, field):
        item = next(one for one in rows_out[row_name]["summary"] if one["size"] == size)
        return item["n"] > 0 and item[field] == item["n"], True

    a_holds, a_ok = size_holds("J", 0.25, "write")
    b_holds, b_ok = size_holds("J", 0.5, "write")
    c_holds, c_ok = size_holds("T", 0.05, "write")
    d_holds, d_ok = size_holds("T", 0.1, "write")
    j_holds = True
    for row_name in ("T", "J"):
        for item in rows_out[row_name]["summary"]:
            if item["n"] == 0 or item["line"] != item["n"]:
                j_holds = False
    k_bad = []
    for row_name, size, k, arm, cell, _item, _metrics in losses:
        if arm not in WRITE:
            continue
        _pat, _mode, drive, _lead = ARMS[arm]
        _row, _col, _kind, target = DRIVES[drive]
        if cell[1] != target[1] and cell[0] != target[0]:
            k_bad.append((row_name, size, k, arm, cell))
    k_holds = not k_bad
    l_bad = []
    for row_name, sizes in (("T", TAU_SIZES), ("J", J_SIZES)):
        for k in range(20):
            series = []
            for size_i, size in enumerate(sizes):
                row = STATE["draws"][(row_name, size_i, k)]
                if not row["scored"]:
                    series.append((size, None))
                else:
                    series.append((size, write_ok(row)))
            if not l_holds([series]):
                l_bad.append((row_name, k, [(size, ok) for size, ok in series if ok is not None]))
    l_holds_now = not l_bad
    statements = {
        "A": (a_holds, a_ok), "B": (b_holds, b_ok), "C": (c_holds, c_ok), "D": (d_holds, d_ok),
        "E": (e_holds, e_ok), "F": (f_holds, f_ok), "G": (g_holds, g_ok), "H": (h_holds, h_ok),
        "I": (i_holds, i_ok), "J": (j_holds, True), "K": (k_holds, True), "L": (l_holds_now, True),
    }
    words = {}
    for key, (holds, scorable) in statements.items():
        if not scorable:
            words[key] = "NOT SCORABLE"
        elif holds == MARKS[key]:
            words[key] = "HIT"
        else:
            words[key] = "MISS"
    n_ok = all(item["n"] >= 14 for row_name in ("T", "J") for item in rows_out[row_name]["summary"])
    verdict = "READ" if STATE["replay_ok"] and n_ok and not STATE["stop"] else "INCONCLUSIVE"
    STATE["score"] = {
        "rows": rows_out, "failed": failed, "losses": losses, "returns_bad": returns_bad,
        "nonexposed": nonexposed, "k_bad": k_bad, "l_bad": l_bad, "words": words,
        "statements": statements, "verdict": verdict,
    }
    STATE["verdict"] = verdict


def emit_clean(row):
    lines = ["ROW clean tau %.3f ratio %.3f" % (row["tau"], row["ratio"])]
    lines.append(format_start("P3", row["basics"][0]))
    lines.append(format_start("G", row["basics"][1]))
    lines.append(format_start("X", row["basics"][2]))
    for name, rec in row["patterns"].items():
        lines.append(format_start(name, rec))
    for rec in row["arms"]:
        lines.extend(format_arm(rec))
    lines.extend(metric_lines(row["metrics"]))
    row["lines"] = lines
    for line in lines:
        emit(line)


def emit_draw(row):
    lines = ["ROW draw %s s %.2f k %d" % (row["row"], row["size"], row["k"])]
    if row["left"]:
        lines.append("LEFT OUT %s" % "; ".join(row["left"]))
    for name in ("G",) + PATTERN_NAMES:
        if name in row["starts"]:
            lines.append(format_start(name, row["starts"][name]))
    for rec in row["arms"]:
        lines.extend(format_arm(rec))
    lines.extend(metric_lines(row["metrics"]))
    row["lines"] = lines
    for line in lines:
        emit(line)


def bucket_text(bucket):
    return "flagged-lost %d other-side %d flagged-survived %d lost-unflagged %d errors %d" % (
        bucket["flagged_lost"], bucket["other_side"], bucket["flagged_survived"], bucket["lost_unflagged"], err_of(bucket))


def write_outcome(stamp, wall):
    score = STATE["score"] or {}
    lines = ["# OUTCOME — tau point", "",
             "The credit is blended: Tom's direction and coaching, including the choice to test the window under spread before trusting it, and his decisions on draft 3 (τ-only first, 20 draws, the skew arms, and the clip); Elsa's τ scan, desk checks, role mapping, the choice of the point and the single-cell run on MW1 and MW2; the reviewers' notes on the window scan (the count, the 41 losses inside the window, the role question, the τ margin, the τ-shift estimate and the clip); and Pip's draft. It builds on pattern_write (seal 959a3f19…85d3, outcome 8a53ec01…2ca8), split_write (seal 77aba00c…54bb, outcome d044afb2…15a8) and the v2 draw rule (78664457…4bc9). Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.",
             "", "Seal %s" % HASH, "Verdict %s" % (STATE["verdict"] or "INCONCLUSIVE"), "Wall %.3f s" % wall, "ET %s" % stamp,
             "Relaxations %d" % STATE["runs"]]
    if STATE["stop"]:
        lines.append("STOP %s" % STATE["stop"])
    lines.append("Python %s" % sys.version.split()[0])
    lines.append("NumPy %s" % np.__version__)
    if STATE.get("library"):
        lines.append("Library %s" % STATE["library"])
    if STATE.get("g096") is not None:
        lines.append("g(0.96) %.16f" % STATE["g096"])
    if STATE.get("script_hash"):
        lines.append("SCRIPT %s" % STATE["script_hash"])
    if STATE.get("pw_hash"):
        lines.append("PW_RUNNER %s" % STATE["pw_hash"])
    if STATE.get("seed0") is not None:
        lines.append("seed taupoint:0 %d" % STATE["seed0"])
        lines.append("seed taupoint:19 %d" % STATE["seed19"])
        lines.append("XI0 %s" % " ".join("%.16g" % float(x) for x in STATE["xi0"]))
        lines.append("ETA0 %s" % " ".join("%.16g" % float(x) for x in STATE["eta0"]))
        lines.append("CLIP T %d" % STATE["clips"]["T"])
        lines.append("CLIP J %d" % STATE["clips"]["J"])
        lines.append("CLIP row total is the sum over the 20 draws. It does not depend on size.")
    lines.append("")
    lines.append("## Letter 1 rows")
    for key, _ratio, _tau, _arms in ROWS:
        row = STATE["clean"].get(key)
        if row and row.get("lines"):
            lines.extend(row["lines"])
    lines.extend(STATE.get("means") or [])
    for row_name, sizes in (("T", TAU_SIZES), ("J", J_SIZES)):
        for size_i in range(len(sizes)):
            for k in range(20):
                row = STATE["draws"].get((row_name, size_i, k))
                if row and row.get("lines"):
                    lines.extend(row["lines"])
    if STATE["replay_notes"]:
        lines.append("")
        lines.append("## Letter 2")
        lines.extend(STATE["replay_notes"])
    if score:
        lines.append("")
        lines.append("## Letter 3")
        for row_name in ("T", "J"):
            block = score["rows"][row_name]
            for item in block["summary"]:
                count_text = " ".join("%s %d" % (arm, item["counts"][arm]) for arm in DRAW_ORDER)
                left = ", ".join("k %d %s" % (k, "; ".join(why)) for k, why in item["left"]) or "none"
                lines.append("GROUP %s s %.2f n %d write %d six %d line %d %s" % (
                    row_name, item["size"], item["n"], item["write"], item["six"], item["line"], count_text))
                lines.append("LEFT %s %s" % (row_name, left))
            lines.append("STAR %s write s* %s f %s" % (row_name, block["write_star"][0], block["write_star"][1]))
            lines.append("STAR %s line s* %s f %s" % (row_name, block["line_star"][0], block["line_star"][1]))
            lines.append("ROLE %s %s" % (row_name, " ".join("%s %d" % (name, block["role_lost"][name]) for name in ("just left", "just right", "column"))))
            lines.append("HORIZ %s n %d ic-not-horizontal %d axis-not-horizontal %d" % (
                row_name, block["horiz"]["n"], block["horiz"]["ic_miss"], block["horiz"]["axis_miss"]))
            if row_name == "T":
                mw = block["horiz"]["mw"]
                lines.append("MW HORIZ T n %d common-flagged-horizontal %d ic-flagged-horizontal %d axis-flagged-horizontal %d" % (
                    mw["n"], mw["common"], mw["ic"], mw["axis"]))
            for item in block["summary"]:
                for rule in RULES:
                    lines.append("RULE %s s %.2f %s %s" % (row_name, item["size"], rule, bucket_text(block["rules"][item["size"]][rule])))
            for rule in RULES:
                lines.append("RULE %s sum %s %s" % (row_name, rule, bucket_text(block["summed"][rule])))
            for item in block["summary"]:
                size = item["size"]
                kept = block["kept"][size]
                lines.append("RANGE %s s %.2f kept-t %s kept-u %s" % (row_name, size, rng_span(kept["t"]), rng_span(kept["u"])))
                for side in ("vertical", "horizontal", "other"):
                    side_item = block["lost_r"][size][side]
                    lines.append("RANGE %s s %.2f lost-%s t %s u %s" % (row_name, size, side, rng_span(side_item["t"]), rng_span(side_item["u"])))
        pw = "pattern_write six-arm write passes were 30, 28, 16, 7, 1 of 30 at sizes 0.05, 0.10, 0.15, 0.25, 0.50 (outcome 8a53ec01a6e74c11ffc0c779fd8ab66de9a83e7430b53c763e127047b3842ca8). Power cut during draw s 0.10 k 22, before that row was written. Kept 52 finished draws, through s 0.10 k 21. That unfinished draw was run once from its start. Letter 0 and the kept draws were not run again. Every replay check matched. Seeds patternwrite:0 through patternwrite:29 are fixed, so the rerun is the same draw and does not change the scored READ result."
        lines.append(pw)
        for row_name in ("T", "J"):
            six_text = " ".join("%.2f %d" % (item["size"], item["six"]) for item in score["rows"][row_name]["summary"])
            lines.append("SIX %s %s" % (row_name, six_text))
        for key in "ABCDEFGHIJKL":
            lines.append("Tom %s %s" % (key, score["words"][key]))
        for row_name, size, k, rec in score["failed"]:
            lines.append("FAIL %s s %.2f k %d %s class %s added %s lost-faces %s lost %s missed %s not-erased %s stray %s partial %s net %s" % (
                row_name, size, k, rec["arm"], rec["class"], fmt_faces(rec["added"]), fmt_faces(rec["lost_faces"]),
                fmt_cells([cell for cell, _i in rec["lost"]]),
                fmt_cells([rec["missed"]]) if rec["missed"] else "-",
                fmt_cells(rec["not_erased"]), fmt_faces(rec["stray"]), fmt_cells(rec["partial"]),
                fmt_labels(rec["labels"])))
            lines.append("CROSS %s" % rec["cross"])
        for row_name, size, k, arm, cell, item, metrics in score["losses"]:
            role = "none"
            for exp_arm, exp_cell, edge, _tw, _uw in EXPOSED:
                if exp_arm == arm and exp_cell == cell:
                    role = ROLE_NAME[edge]
            bonds = " ".join("%d J %.17g T %.17g Ic %.17g" % bond for bond in metrics["bonds"])
            lines.append("LOSS %s s %.2f k %d %s role %s %s vL %.17g vR %.17g %s" % (
                row_name, size, k, arm, role, side_text(cell, item), metrics["vL"], metrics["vR"], bonds))
        for row_name, size, k, arm, cell in score["nonexposed"]:
            lines.append("LOSS OFF EXPOSED %s s %.2f k %d %s (%d,%d)" % (row_name, size, k, arm, cell[0], cell[1]))
        for row_name, size, k, rec in score["returns_bad"]:
            lines.append("NOT EXACT %s s %.2f k %d %s dE %.3e dph %.3e" % (row_name, size, k, rec["arm"], rec["ret"]["dE"], rec["ret"]["dph"]))
        for row_name, sizes in (("T", TAU_SIZES), ("J", J_SIZES)):
            exact = 0
            partnered = 0
            for size_i in range(len(sizes)):
                for k in range(20):
                    row = STATE["draws"][(row_name, size_i, k)]
                    if not row["scored"]:
                        continue
                    for rec in row["arms"]:
                        if rec["ret"] and rec["ret"]["dE"] is not None:
                            partnered += 1
                            if rec["ret"]["exact"]:
                                exact += 1
            lines.append("RETURN %s exact %d partnered %d" % (row_name, exact, partnered))
        for row_name, sizes in (("T", TAU_SIZES), ("J", J_SIZES)):
            for k in range(20):
                got = []
                for size_i, size in enumerate(sizes):
                    row = STATE["draws"][(row_name, size_i, k)]
                    if row["scored"] and write_ok(row):
                        got.append(size)
                lines.append("INDEX %s k %d %s" % (row_name, k, " ".join("%.2f" % s for s in got) or "none"))
        for row_name, k, series in score["l_bad"]:
            lines.append("L DRAW %s k %d %s" % (row_name, k, " ".join("%s %.2f" % ("pass" if ok else "fail", size) for size, ok in series)))
        for row_name, size, k, arm, cell in score["k_bad"]:
            lines.append("K OFF %s s %.2f k %d %s (%d,%d)" % (row_name, size, k, arm, cell[0], cell[1]))
        for row_name, sizes in (("T", TAU_SIZES), ("J", J_SIZES)):
            for arm in WRITE:
                bad = []
                for k in range(20):
                    series = []
                    for size_i, size in enumerate(sizes):
                        row = STATE["draws"][(row_name, size_i, k)]
                        if not row["scored"]:
                            series.append((size, None))
                        else:
                            series.append((size, arm_pass(row, arm)))
                    if not l_holds([series]):
                        bad.append(k)
                lines.append("READING ARM %s %s fail-then-pass %s" % (row_name, arm, " ".join(str(k) for k in bad) or "none"))
    lines.append("")
    lines.append("## Named meanings")
    lines.append("A or B holding. At that size of spread in J alone, at (0.96, 0.817), each of the eight two-line writes lands its cell and leaves every other stored cell as it was. Missing: at that size, some write costs a stored cell, misses or adds faces; the classes and cells say which.")
    lines.append("C or D holding. The same, under spread in τ alone. Missing: spread in τ alone already breaks a write at that size; the arms say whether it is the lower τ edge (MW1, MW2) or another.")
    lines.append("E holding. In v2's units, the write tolerates less spread in τ than in J at this point. What that means for a real junction process depends on that process's own spreads, which is Tom's reading. Missing: the J-only row failed at a size at or below where the τ-only row still passed. Not scorable: the thresholds fall between the same rungs of the two ladders, and this letter cannot order them.")
    lines.append("F holding. Most losses can be told in advance from the lost cell's own numbers, read by its role. Missing: in some row, more losses came from cells the rule did not flag than from cells it did. The lower τ edge is a case of that: it is collective, and the by-axis rule never flags MW's cell just left as horizontal.")
    lines.append("G or H holding. In that row, the per-role edges predict losses with fewer total errors than one common window. Missing: one common window did as well or better there.")
    lines.append("I holding. In the τ-only row, critical current alone misses a larger share of horizontal-side losses than in the J-only row. The by-axis counts are reported beside I but do not decide it. Missing: critical current did as well under τ spread as under J spread.")
    lines.append("J holding. With every cell stored, each line turned alone the other way cleared its line and nothing else on every draw of both rows. Missing: an erase failed.")
    lines.append("K holding. Under either spread, a write only ever cost cells on its own two lines.")
    lines.append("L holding. In each row, more spread never turned a failing draw into a passing one for the write as a whole.")
    lines.append("None of these answers moves the design point after the seal. If the point fails here, a new point is a new letter.")
    lines.append("The largest size at which every scored draw passes each part is the tolerance this design asks for, read as a count. Every one of 20 draws passing does not show that no draw at that size could fail. Whether a real process meets either tolerance, and what any answer means for a built device, is Tom's reading after the run. Nothing here is a device result.")
    text = "\n".join(lines) + "\n"
    path = os.path.join(HERE, OUTCOME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    raw = open(path, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    count_text = counts(raw)
    emit("OUTCOME %s bytes %d CR %d LF %d" % (digest, len(raw), count_text[0], count_text[1]))
    return digest


def settings_check(ground):
    iso = make_setting("iso", np.ones(NB), np.full(NB, 0.94))
    ref = L.setting("tau", 0.94, "all")
    for field in ("J", "w", "tau", "beta"):
        require(np.array_equal(getattr(iso, field), getattr(ref, field)), "control " + field)
    _ph, rec = settle(ground, iso)
    require(near(rec["E"], GROUND_E), "ground E")
    emit("SETTINGS PASS ground %.12f" % rec["E"])
    jay, tau = clean_arrays(RATIO, TAU0)
    emit("J bonds 18 %.3f 20 %.3f 21 %.3f 285 %.3f" % (jay[18], jay[20], jay[21], jay[285]))
    emit("T bonds 18 %.3f 20 %.3f 21 %.3f 285 %.3f" % (tau[18], tau[20], tau[21], tau[285]))
    require(jay[18] == 1 and jay[20] == 1 and abs(jay[21] - RATIO) < 1e-15 and abs(jay[285] - RATIO) < 1e-15, "main J")
    require(np.all(tau[np.array([18, 20, 21, 285])] == TAU0), "main tau")


def pin_affinity():
    kernel = ctypes.windll.kernel32
    kernel.GetCurrentProcess.restype = ctypes.c_void_p
    kernel.SetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    kernel.SetProcessAffinityMask.restype = ctypes.c_int
    ok = kernel.SetProcessAffinityMask(kernel.GetCurrentProcess(), 1)
    if not ok:
        emit("AFFINITY FAIL")
        stop("affinity")
    emit("AFFINITY 1")


def emit_mean(row_name, size, jays, taus):
    stack_j = np.vstack(jays)
    stack_t = np.vstack(taus)
    line = "MEAN %s s %.2f lineJ %.17g lineT %.17g vertJ %.17g vertT %.17g allJ %.17g allT %.17g" % (
        row_name, size, stack_j[:, LINE_BONDS].mean(), stack_t[:, LINE_BONDS].mean(),
        stack_j[:, VERT_SITE].mean(), stack_t[:, VERT_SITE].mean(), stack_j.mean(), stack_t.mean())
    STATE["means"].append(line)
    emit(line)


def run():
    global L, SESS, HASH, T0
    T0 = time.time()
    for name in (OUTCOME, SESSION):
        if os.path.exists(os.path.join(HERE, name)):
            print("REFUSE %s exists" % name, flush=True)
            raise SystemExit(2)
    digest, raw = sha_file(LETTER)
    count_text = counts(raw)
    HASH = digest
    print("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), count_text[0], count_text[1]), flush=True)
    SESS = open(os.path.join(HERE, SESSION), "w", encoding="utf-8", newline="\n")
    emit("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), count_text[0], count_text[1]))
    require(digest == EXPECT_LETTER and len(raw) == 72761 and count_text[0] == 0 and count_text[1] == 668, "letter seal")
    pin_affinity()
    script = open(os.path.abspath(__file__), "rb").read()
    scr = hashlib.sha256(script).hexdigest()
    sl = counts(script)
    STATE["script_hash"] = scr
    emit("SCRIPT %s bytes %d CR %d LF %d" % (scr, len(script), sl[0], sl[1]))
    pw_raw = open(PW_RUNNER, "rb").read()
    pw_hash = hashlib.sha256(pw_raw).hexdigest()
    STATE["pw_hash"] = pw_hash
    emit("PW_RUNNER %s bytes %d" % (pw_hash, len(pw_raw)))
    if pw_hash != EXPECT_PW:
        emit("PW_RUNNER DIFF expect %s" % EXPECT_PW)
    prompt, praw = sha_file(PROMPT)
    emit("PROMPT %s bytes %d CR %d LF %d" % (prompt, len(praw), counts(praw)[0], counts(praw)[1]))
    require(prompt == EXPECT_PROMPT, "prompt hash")
    emit("NOTE marks A B C D true, E false, F G H true, I false, J K true, L false.")
    emit("NOTE a draw whose twelve starts do not all form is left out of the score.")
    emit("NOTE SKEW-R and SKEW-C run on the clean main row only and are scored nowhere.")
    emit("NOTE return partners are fixed. DW1, DW2, E-R0, E-C10, E-R4 and E-C6 have no partner.")
    emit("NOTE crossings are a reading. A difference is reported and does not stop the file.")
    emit("NOTE the tau-only row runs before the J-only row. Seeds are taupoint:0 through taupoint:19.")
    got_g = g_of(0.96)
    STATE["g096"] = got_g
    emit("G 0.96 %.16f" % got_g)
    require(abs(got_g - EXPECT_G) <= 1e-9, "g")
    arrays = check_files()
    sys.path.insert(0, HERE)
    import SHAPE_LIB as lib
    L = lib
    bond_check()
    emit("THREADS OMP 1 MKL 1 OPENBLAS 1 NUMEXPR 1")
    library_check()
    mark = [time.time(), STATE["runs"]]
    settings_check(arrays["GROUND_chiralA_H05.npy"])
    parked = arrays["PARKED_3x2_t060.npy"]
    ground = arrays["GROUND_chiralA_H05.npy"]
    for key, ratio, tau, arms in ROWS:
        row = run_clean_row(key, ratio, tau, arms, parked, ground)
        STATE["clean"][key] = row
        if key == "main":
            STATE["clean_ph"] = row["phases"]
        emit_clean(row)
    pace("clean", mark)
    packs = []
    for k in range(20):
        rng = np.random.default_rng(seed_of("taupoint:%d" % k))
        packs.append((rng.standard_normal(NB), rng.standard_normal(NB)))
    STATE["seed0"] = seed_of("taupoint:0")
    STATE["seed19"] = seed_of("taupoint:19")
    STATE["xi0"] = packs[0][0][:3].copy()
    STATE["eta0"] = packs[0][1][:3].copy()
    emit("seed taupoint:0 %d" % STATE["seed0"])
    emit("seed taupoint:19 %d" % STATE["seed19"])
    emit("XI0 %.16g %.16g %.16g" % tuple(float(x) for x in packs[0][0][:3]))
    emit("ETA0 %.16g %.16g %.16g" % tuple(float(x) for x in packs[0][1][:3]))
    clip_t = 0
    clip_j = 0
    for k, (xi, eta) in enumerate(packs):
        nt = clip_n(eta)
        nj = clip_n(xi)
        clip_t += nt
        clip_j += nj
        emit("CLIP k %d T %d J %d" % (k, nt, nj))
    STATE["clips"] = {"T": clip_t, "J": clip_j}
    prepared = {"T": [], "J": []}
    for size_i, size in enumerate(TAU_SIZES):
        jays = []
        taus = []
        for _xi, eta in packs:
            jay, tau, _nclip = t_draw(size, eta)
            jays.append(jay)
            taus.append(tau)
        prepared["T"].append((jays, taus))
        emit_mean("T", size, jays, taus)
    for size_i, size in enumerate(J_SIZES):
        jays = []
        taus = []
        for xi, _eta in packs:
            jay, tau, _nclip = j_draw(size, xi)
            jays.append(jay)
            taus.append(tau)
        prepared["J"].append((jays, taus))
        emit_mean("J", size, jays, taus)
    emit("BATCH MEANS T clip %d J clip %d" % (clip_t, clip_j))
    emit("LETTER0 PASS")
    emit("DRAW RELAX 0")
    for row_name, sizes in (("T", TAU_SIZES), ("J", J_SIZES)):
        for size_i, size in enumerate(sizes):
            jays, taus = prepared[row_name][size_i]
            mark = [time.time(), STATE["runs"]]
            for k in range(20):
                row = run_draw(row_name, size_i, size, k, jays[k], taus[k], STATE["clean_ph"], ground)
                STATE["draws"][(row_name, size_i, k)] = row
                emit_draw(row)
            pace("size %s %.2f" % (row_name, size), mark)
    letter2(ground)
    score_rows()
    finish(0)


if __name__ == "__main__":
    if os.environ.get("TAU_POINT_SELFTEST") == "1":
        self_test()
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
