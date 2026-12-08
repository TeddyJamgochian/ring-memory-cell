"""Sealed runner for PREDICTION_pattern_write.md.

New code, as the letter lists it:
- the row Settings and the scaled draws
- the shift and the pattern starts
- the drives and the turn, in both senses and skewed either way
- the thirteen arms and their classes
- g, the per-junction numbers and the side of each loss
- partial cells, and the return test with its partners
- the batch means and the score

Reused where the rule is the same: CW_PW_ANCHORS.py for the shift, the drives,
the rung schedule and the return shift; the sealed split_write runner for the
seal, the chi check, the loss-rung rule and the score machinery.
Run machinery, not physics: os, sys, subprocess, datetime, time, traceback, inspect.
"""
import datetime
import hashlib
import inspect
import math
import os
import subprocess
import sys
import time
import traceback

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LETTER = "PREDICTION_pattern_write.md"
PROMPT = "FOR_GROK_pattern_write.md"
OUTCOME = "OUTCOME_pattern_write.md"
SESSION = "SESSION_pattern_write.md"
SPLIT_RUNNER = r"C:\Users\Georg\wren-local\lab\split_write\run_split_write.py"
EXPECT_LETTER = "959a3f1986208eaf6ec872961da922d722b101b1f6cf14a76a978fde0bcb85d3"
EXPECT_PROMPT = "cea0a2cd414c9077a6483e2f075cd7e5c992732bb73ae03c102378fc63bfe923"
EXPECT_G = 1.6064915440790137
GROUND_E = -1138.056800749073
N = 12
NB = 288
MAIN = 795
SIZES = (0.05, 0.1, 0.15, 0.25, 0.5)
SIZE_KEY = (5, 10, 15, 25, 50)
RATIOS = {795: 0.795, 782: 0.782, 783: 0.783, 805: 0.805, 806: 0.806}
ORDER = ["LW1", "LW2", "HW1", "HW2", "DW1", "DW2", "E-R0", "E-C10", "E-R4", "E-C6", "E-R0s", "SKEW-R", "SKEW-C"]
EDGE_ARMS = {782: ["LW1", "LW2", "DW1"], 783: ["LW1", "LW2", "DW1"], 805: ["HW1", "HW2"], 806: ["HW1", "HW2"]}
WRITE = ("LW1", "LW2", "HW1", "HW2", "DW1", "DW2")
ERASE = ("E-R0", "E-C10", "E-R4", "E-C6", "E-R0s")
MISSED_ARMS = ("LW1", "HW1", "DW1", "DW2", "SKEW-C")
LOW_EDGE = ("LW1", "LW2", "DW1")
HIGH_EDGE = ("HW1", "HW2")
JUST_LEFT = {"LW1": (10, 0), "DW1": (10, 0), "LW2": (2, 0), "HW1": (2, 0), "HW2": (2, 0), "DW2": (6, 4)}
MARKS = {k: True for k in "ABCDEFGHIJ"}
T_CELL = (10, 0)
MATES = ((6, 0), (2, 0), (10, 4), (10, 8))
DIAG = ((2, 4), (6, 4), (2, 8), (6, 8))
ALL_CELLS = (T_CELL,) + MATES + DIAG
LINE_BONDS = (2, 10, 18, 98, 106, 114, 4, 100, 196, 12, 108, 204, 20, 116, 212)
FILES = {
    "drawing_card_v2.py": "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    "SHAPE_LIB.py": "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75",
    "SHAPE_LIB_CHECK.py": "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77",
    "CRITERIA_plain_ffxy.md": "8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828",
    "PREDICTION_uniform_array_v2.md": "78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9",
    "PREDICTION_split_write.md": "77aba00c1aa10373554a1a41616b660b7d8ba9b4a6a7de92c68483a89c3654bb",
    "OUTCOME_split_write.md": "d044afb28d569564727e68776d41600edd310582e6f68bbcb1f2fbcb47f915a8",
    "CW_PW_ANCHORS.py": "a839049e05ab19b727ef5b29c97c56085f2e5870f6b5663729f2063feb7a4402",
    "CW_PW_ANCHORS.out": "b6bd96f4c1988fd8ef69497cddd72e9f133e5104dce992c77d06c764530b8de4",
    "CW_EDGE_SCAN.py": "310f83ecf03ad0d91ddda7ee2cc228b6a10d08890a30060e445d0ff69649e5a3",
    "CW_EDGE_SCAN.out": "fe0f4ef0870ec73a221b0df40aa2d05fa51b20e825d38b47dbd8a43541abbac7",
    "CW_PATTERN_SURVEY.py": "58033753f16f9b5b45c5044e74fc2c5f1cf2bf8b433aa8898f9191f01ece7f91",
    "CW_PATTERN_SURVEY.out": "833055098110087e9fca745a03f332b64434a7edce771064d148b8c57a976d01",
    "CW_PATTERN_SURVEY2.py": "932755d72057baeca4dc5f478a120e2a7f3ba125ea99b6eaa06d5cc51fa2b653",
    "CW_PATTERN_SURVEY2.out": "246ea644667e0af938ca34f5e19709de9977199b96e4499456b43c12785035ed",
    "CW_ERASE_WINDOW.out": "596eab4b7590d548c8e43f388d507b85a4e66a5357011f80892816d863f0ffec",
    "CW_SKEW_CHECK.py": "86d84b019aa09017083d5bf122663d08743ec8b54bce3c2fef3a0dcb71d8b1f9",
    "CW_SKEW_CHECK.out": "aeecefbcfc893b48e28fd5f0ab2e5e6a81246b0d2e437d28341f8628346938d6",
    "CW_SIDE_RULE_CHECK.py": "68c3be1d04f667b19ea391d4a54159a0d9461940d273a757ad9f0e874af75762",
    "CW_SIDE_RULE_CHECK.out": "768d0604d730fc8b959267702cd45abb297b4b7fb535a42a7e26f5b769623996",
    "CW_RETURN_CHECK.py": "e94edcd33fa3ab2f419428f7e24d245f78a968a27b408f28c42320e8252868db",
    "CW_RETURN_CHECK.out": "010ddbed119bc3768210288d5e08f575a6669eb9a40381bed5cf621d87692af7",
    "CW_CYCLE_CHECK.py": "26cccd9a68bbb3d82da5dcb0145ad9835757904da54c35844ef3a4ad346ad2c1",
    "CW_CYCLE_CHECK.out": "cc29586b703c9727414df2ce52ba1a089c242c6463e9aadc04286d6132a76fcc",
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
    "D1 1000": (5, 6, 9, 10, 37, 38, 41, 42, 49, 50, 53, 54, 85, 86, 89, 90, 97, 98, 101, 102, 137, 138, 141, 142),
    "D1 0100": (1, 2, 9, 10, 37, 38, 41, 42, 49, 50, 53, 54, 85, 86, 89, 90, 97, 98, 101, 102, 133, 134, 141, 142),
    "D1 1111": (1, 2, 5, 6, 9, 10, 37, 38, 41, 42, 45, 46, 49, 50, 53, 54, 57, 58, 85, 86, 89, 90, 93, 94, 97, 98, 101, 102, 105, 106, 133, 134, 137, 138, 141, 142),
}
START_E = {
    (795, "P3"): -1017.682232502248, (795, "G"): -1022.481441756397, (795, "X"): -1018.876128961566,
    (795, "D0 1000"): -1015.478772492410, (795, "D0 1100"): -1012.289362594310,
    (795, "D0 0111"): -1008.559544123128, (795, "D0 1111"): -1005.320141748689,
    (795, "D1 1000"): -1001.729468534833, (795, "D1 0100"): -1001.729468534834, (795, "D1 1111"): -992.481410891118,
    (782, "P3"): -1010.469943830565, (782, "G"): -1015.233546984868, (782, "X"): -1011.660934975386,
    (782, "D0 1000"): -1008.298525662104, (782, "D0 1100"): -1005.146440044606, (782, "D1 1000"): -994.672959412957,
    (783, "P3"): -1011.024341978754, (783, "G"): -1015.790692207172, (783, "X"): -1012.215548057409,
    (783, "D0 1000"): -1008.850433226647, (783, "D0 1100"): -1005.695458219165, (783, "D1 1000"): -995.215271959290,
    (805, "P3"): -1023.237596748706, (805, "G"): -1028.064039821819, (805, "X"): -1024.433887558110,
    (805, "D0 0111"): -1014.048912067587, (805, "D0 1111"): -1010.780625398667,
    (806, "P3"): -1023.793484927478, (806, "G"): -1028.622643975893, (806, "X"): -1024.990022574412,
    (806, "D0 0111"): -1014.598257543857, (806, "D0 1111"): -1011.327099544446,
}
ARM_E = {
    (795, "LW1"): -1012.289362594310, (795, "LW2"): -1012.289362594310,
    (795, "HW1"): -1005.320141748689, (795, "HW2"): -1005.320141748689,
    (795, "DW1"): -998.717512778555, (795, "DW2"): -998.579478456250,
    (795, "E-R0"): -1002.289534679144, (795, "E-C10"): -1002.006991675266,
    (795, "E-R4"): -1002.289534679144, (795, "E-C6"): -1002.006991675265,
    (795, "E-R0s"): -1022.481441756397, (795, "SKEW-R"): -1012.289362594310, (795, "SKEW-C"): -1012.289362594310,
    (782, "LW1"): -1008.298525662104, (782, "LW2"): -1008.298525662104, (782, "DW1"): -994.942651016719,
    (783, "LW1"): -1005.695458219165, (783, "LW2"): -1005.695458219165, (783, "DW1"): -992.231783705163,
    (805, "HW1"): -1010.780625398668, (805, "HW2"): -1010.780625398667,
    (806, "HW1"): -1014.598257543857, (806, "HW2"): -1014.598257543857,
}
NETS = {
    "LW1": ((2, -1), (4, 1)),
    "LW2": ((10, -1), (12, 1), (13, 1), (277, -1)),
    "HW1": ((10, -1), (12, 1)),
    "HW2": ((10, -1), (12, 1), (13, 1), (277, -1)),
    "DW1": ((2, -1), (4, 1)),
    "DW2": ((114, -1), (116, 1)),
    "E-R0": ((2, 1), (4, -1), (10, 1), (12, -1), (18, 1), (20, -1)),
    "E-C10": ((18, 1), (20, -1), (114, 1), (116, -1), (210, 1), (212, -1)),
    "E-R4": ((98, 1), (100, -1), (106, 1), (108, -1), (114, 1), (116, -1)),
    "E-C6": ((10, 1), (12, -1), (106, 1), (108, -1), (202, 1), (204, -1)),
    "E-R0s": ((2, 1), (4, -1), (10, 1), (12, -1), (18, 1), (20, -1)),
    "SKEW-R": ((2, -1), (4, 1), (5, 1), (269, -1)),
    "SKEW-C": ((2, -1), (4, 1)),
}
FAIL_NET = {
    (782, "LW1"): ((2, -1), (4, 1), (21, 1), (285, -1)),
    (782, "LW2"): ((5, 1), (10, -1), (12, 1), (13, 1), (269, -1), (277, -1)),
    (782, "DW1"): ((2, -1), (4, 1), (21, 1), (285, -1)),
    (806, "HW1"): ((2, 1), (4, -1), (10, -1), (12, 1)),
    (806, "HW2"): ((2, 1), (4, -1), (10, -1), (12, 1), (13, 1), (277, -1)),
}
FAIL_END = {
    (782, "LW1"): (1, 2, 5, 6, 133, 134, 137, 138),
    (782, "LW2"): (5, 6, 9, 10, 137, 138, 141, 142),
    (782, "DW1"): (1, 2, 5, 6, 37, 38, 41, 42, 49, 50, 53, 54, 85, 86, 89, 90, 97, 98, 101, 102, 133, 134, 137, 138),
    (806, "HW1"): (5, 6, 9, 10, 45, 46, 57, 58, 93, 94, 105, 106, 137, 138, 141, 142),
    (806, "HW2"): (5, 6, 9, 10, 45, 46, 57, 58, 93, 94, 105, 106, 137, 138, 141, 142),
}
FAIL_SIDE = {
    (782, "LW1"): "cell (10,0) vertical, loss rung 2.1, site bonds crossed by then: V(10,0), V(10,11)",
    (782, "LW2"): "cell (2,0) vertical, loss rung 2.1, site bonds crossed by then: V(2,0), V(2,11)",
    (782, "DW1"): "cell (10,0) vertical, loss rung 2.0, site bonds crossed by then: V(10,0), V(10,11)",
    (806, "HW1"): "cell (2,0) horizontal, loss rung 2.0, site bonds crossed by then: H(1,0), H(2,0)",
    (806, "HW2"): "cell (2,0) horizontal, loss rung 2.0, site bonds crossed by then: H(1,0), H(2,0)",
}
EXPECT_CROSS = {
    (795, "LW1"): "1.8: H(5,0) +1 | 2.1: H(9,0) +1 | 2.8: H(9,0) -1 | 2.9: H(5,0) -1 | 3.5: H(1,0) -1 | 3.7: H(2,0) +1 | 4.6: H(2,4) +1, H(2,8) +1 | 6.0: H(2,4) -1, H(2,8) -1",
    (795, "LW2"): "1.0: V(6,0) +1, V(6,11) -1 | 1.8: H(9,0) +1 | 2.1: H(1,0) +1 | 2.8: H(1,0) -1 | 2.9: H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | 4.6: H(6,4) +1, H(6,8) +1 | 6.0: H(6,4) -1, H(6,8) -1",
    (795, "HW1"): "1.8: H(9,0) +1 | 2.1: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | 4.5: H(6,4) +1, H(6,8) +1 | 6.1: H(6,4) -1, H(6,8) -1",
    (795, "HW2"): "1.0: V(6,0) +1, V(6,11) -1 | 1.8: H(9,0) +1 | 2.1: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | 4.5: H(6,4) +1, H(6,8) +1 | 6.1: H(6,4) -1, H(6,8) -1",
    (795, "DW1"): "1.7: H(5,0) +1 | 2.0: H(9,0) +1, H(2,4) -1, H(2,8) -1 | 2.9: H(5,0) -1, H(9,0) -1 | 3.0: H(2,4) +1, H(2,8) +1 | 3.4: H(1,0) -1 | 3.8: H(2,0) +1",
    (795, "DW2"): "1.8: H(1,4) +1 | 2.0: H(10,0) -1 | 2.1: H(5,4) +1 | 2.9: H(10,0) +1, H(1,4) -1, H(5,4) -1 | 3.4: H(9,4) -1 | 3.7: H(10,4) +1 | 4.6: H(10,8) +1 | 6.0: H(10,8) -1",
    (795, "E-R0"): "3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.3: H(2,0) -1, H(6,0) -1, H(10,0) -1",
    (795, "E-C10"): "3.4: H(10,0) -1, H(10,4) -1, H(10,8) -1 | 5.6: H(9,0) +1, H(9,4) +1, H(9,8) +1",
    (795, "E-R4"): "3.6: H(1,4) +1, H(5,4) +1, H(9,4) +1 | 4.3: H(2,4) -1, H(6,4) -1, H(10,4) -1",
    (795, "E-C6"): "3.4: H(6,0) -1, H(6,4) -1, H(6,8) -1 | 5.6: H(5,0) +1, H(5,4) +1, H(5,8) +1",
    (795, "E-R0s"): "3.6: H(1,0) +1, H(5,0) +1, H(9,0) +1 | 4.3: H(2,0) -1, H(6,0) -1, H(10,0) -1",
    (795, "SKEW-R"): "1.5|0.5: V(2,0) +1, V(2,11) -1 | 1.7|0.7: H(5,0) +1 | 2.1|1.1: H(9,0) +1 | 2.9|1.9: H(9,0) -1 | 3.0|2.0: H(5,0) -1 | 3.7|2.7: H(1,0) -1 | 4.4|3.4: H(2,0) +1 | 5.6|4.6: H(2,4) +1, H(2,8) +1 | 2pi|6.0: H(2,4) -1, H(2,8) -1",
    (795, "SKEW-C"): "1.8|2.8: H(5,0) +1 | 2.2|3.2: H(9,0) +1 | 2.8|3.8: H(9,0) -1 | 2.9|3.9: H(2,0) +1, H(5,0) -1 | 3.3|4.3: H(1,0) -1 | 3.6|4.6: H(2,4) +1, H(2,8) +1 | 5.0|6.0: H(2,4) -1, H(2,8) -1",
    (782, "LW1"): "1.8: H(5,0) +1 | 2.1: V(10,0) +1, V(10,11) -1 | 3.0: H(5,0) -1 | 3.5: H(2,0) +1 | 3.7: H(1,0) -1 | 4.4: H(9,0) -1 | 4.6: H(2,4) +1, H(2,8) +1 | 6.1: H(9,0) +1, H(2,4) -1, H(2,8) -1",
    (782, "LW2"): "1.0: V(6,0) +1, V(6,11) -1 | 1.8: H(9,0) +1 | 2.1: V(2,0) +1, V(2,11) -1 | 3.0: H(9,0) -1 | 3.5: H(6,0) +1 | 3.7: H(5,0) -1 | 4.4: H(1,0) -1 | 4.6: H(6,4) +1, H(6,8) +1 | 6.1: H(1,0) +1, H(6,4) -1, H(6,8) -1",
    (782, "DW1"): "1.8: H(5,0) +1 | 2.0: V(10,0) +1, H(2,4) -1, H(2,8) -1, V(10,11) -1 | 2.9: H(2,4) +1, H(2,8) +1 | 3.0: H(5,0) -1 | 3.6: H(1,0) -1, H(2,0) +1 | 4.5: H(9,0) -1 | 6.0: H(9,0) +1",
    (783, "LW1"): "1.8: H(5,0) +1 | 2.2: H(9,0) +1 | 2.8: H(9,0) -1 | 2.9: H(5,0) -1 | 3.5: H(1,0) -1 | 3.7: H(2,0) +1 | 4.6: H(2,4) +1, H(2,8) +1 | 6.0: H(2,4) -1, H(2,8) -1",
    (783, "LW2"): "1.0: V(6,0) +1, V(6,11) -1 | 1.8: H(9,0) +1 | 2.2: H(1,0) +1 | 2.8: H(1,0) -1 | 2.9: H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | 4.6: H(6,4) +1, H(6,8) +1 | 6.0: H(6,4) -1, H(6,8) -1",
    (783, "DW1"): "1.8: H(5,0) +1 | 2.0: H(2,4) -1, H(2,8) -1 | 2.1: H(9,0) +1 | 2.9: H(5,0) -1, H(9,0) -1 | 3.0: H(2,4) +1, H(2,8) +1 | 3.4: H(1,0) -1 | 3.8: H(2,0) +1",
    (805, "HW1"): "1.8: H(9,0) +1 | 2.0: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | 4.5: H(6,4) +1, H(6,8) +1 | 6.1: H(6,4) -1, H(6,8) -1",
    (805, "HW2"): "1.0: V(6,0) +1, V(6,11) -1 | 1.8: H(9,0) +1 | 2.0: H(1,0) +1 | 2.9: H(1,0) -1, H(9,0) -1 | 3.5: H(5,0) -1 | 3.7: H(6,0) +1 | 4.5: H(6,4) +1, H(6,8) +1 | 6.1: H(6,4) -1, H(6,8) -1",
    (806, "HW1"): "1.7: H(9,0) +1 | 2.0: H(1,0) +1, H(2,0) -1 | 3.0: H(9,0) -1 | 3.6: H(6,0) +1 | 3.7: H(5,0) -1 | 4.5: H(1,0) -1, H(6,4) +1, H(6,8) +1 | 6.1: H(1,0) +1, H(6,4) -1, H(6,8) -1",
    (806, "HW2"): "1.0: V(6,0) +1, V(6,11) -1 | 1.7: H(9,0) +1 | 2.0: H(1,0) +1, H(2,0) -1 | 3.0: H(9,0) -1 | 3.6: H(6,0) +1 | 3.7: H(5,0) -1 | 4.5: H(1,0) -1, H(6,4) +1, H(6,8) +1 | 6.1: H(1,0) +1, H(6,4) -1, H(6,8) -1",
}
ARMS = {
    "LW1": ("1000", "D0", "W2", 0.0), "LW2": ("1100", "D0", "W6", 0.0),
    "HW1": ("0111", "D0", "W6", 0.0), "HW2": ("1111", "D0", "W6", 0.0),
    "DW1": ("1000", "D1", "W2", 0.0), "DW2": ("0100", "D1", "W104", 0.0),
    "E-R0": ("1111", "D1", "ER0", 0.0), "E-C10": ("1111", "D1", "EC10", 0.0),
    "E-R4": ("1111", "D1", "ER4", 0.0), "E-C6": ("1111", "D1", "EC6", 0.0),
    "E-R0s": ("1100", "D0", "ER0", 0.0), "SKEW-R": ("1100", "D0", "W2", 1.0), "SKEW-C": ("1000", "D0", "W2", -1.0),
}
PARTNER = {"LW1": ("1100", "D0"), "SKEW-C": ("1100", "D0"), "HW1": ("1111", "D0"), "LW2": "own", "HW2": "own", "SKEW-R": "own", "E-R0s": "G"}
TH = np.linspace(0.0, math.pi, 400001)
TP = 2.0 * math.pi
RUNGS = [k / 10.0 for k in range(1, 63)] + [TP]
G_CACHE = {}
L = None
SESS = None
HASH = None
IN_FINISH = False
STATE = {
    "stop": None, "runs": 0, "verdict": None, "replay_ok": True, "replay_notes": [],
    "clean": {}, "draws": {}, "score": None, "library": None, "seed0": None, "seed29": None,
    "xi0": None, "eta0": None, "clips": {}, "clean_ph": None,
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


def clip_count(raw, lo, hi):
    return int(np.count_nonzero(raw < lo) + np.count_nonzero(raw > hi))


def scaled_draw(size, xi, eta):
    raw_j = 1.0 + 0.05 * size * xi
    raw_t = 0.94 + 0.03 * size * eta
    clips = clip_count(raw_j, 0.5, 1.5) + clip_count(raw_t, 0.80, 0.99)
    jay = np.clip(raw_j, 0.5, 1.5).astype(float)
    tau = np.clip(raw_t, 0.80, 0.99).astype(float)
    jay = jay.copy()
    jay[1::2] *= 0.795
    return jay, tau, clips


def self_test():
    assert abs(g_of(0.94) - EXPECT_G) <= 1e-9
    assert len(RUNGS) == 63 and abs(RUNGS[-1] - TP) < 1e-15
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
    assert pass_faces("E-R0s") == ()
    assert pass_faces("DW1") == (1, 2, 5, 6, 9, 10, 37, 38, 41, 42, 49, 50, 53, 54, 85, 86, 89, 90, 97, 98, 101, 102, 133, 134, 137, 138, 141, 142)
    start = SETS["D0 1000"]
    wanted = pass_faces("LW1")
    assert classify_arm("LW1", start, start, 0, 1, False, True) == "Missed"
    lost = tuple(x for x in wanted if x != 9)
    assert classify_arm("LW1", start, lost, 0, 1, False, True) == "Lost"
    assert classify_arm("LW1", start, wanted, 1, 1, False, True) == "Unclassified"
    assert classify_arm("LW1", start, wanted, 0, 2, False, True) == "Unclassified"
    assert classify_arm("LW1", start, wanted, 0, 1, False, False) == "Unclassified"
    assert classify_arm("LW1", start, wanted, 0, 0, False, True) == "No class"
    assert classify_arm("LW1", start, wanted, 0, 1, False, True) == "Pass"
    erase_end = (1,)
    assert classify_arm("E-R0s", SETS["D0 1100"], erase_end, 0, 1, False, True) == "Not erased"
    stray_end = tuple(sorted(set(SETS["D0 1100"]) | {7}))
    assert classify_arm("LW2", SETS["D0 1100"], stray_end, 0, 1, False, True) == "Stray"
    faces = face_set((2, 0))
    steps = [({5}, faces, "1.0"), ({269}, frozenset(), "2.1"), ({4}, frozenset(), "3.0")]
    side, rung, bonds = loss_of((2, 0), steps)
    assert side == "vertical" and rung == "2.1" and 4 not in bonds and bonds == (5, 269)
    steps_h = [({2, 4}, frozenset(), "2.0")]
    side, rung, bonds = loss_of((2, 0), steps_h)
    assert side == "horizontal" and rung == "2.0" and bonds == (2, 4)
    steps_o = [({2, 5}, frozenset(), "2.0")]
    assert loss_of((2, 0), steps_o)[0] == "other"
    raw = np.array([0.5, 1.5, 0.49, 1.51])
    assert clip_count(raw, 0.5, 1.5) == 2
    for fn in (drive_turn,):
        for name in inspect.signature(fn).parameters:
            assert name not in ("set", "do_bisect", "drive_turn")
    emit("SELFTEST PASS")
    raise SystemExit(0)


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


def clean_arrays(ratio):
    jay = np.ones(NB)
    jay[1::2] = ratio
    tau = np.full(NB, 0.94)
    return jay, tau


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


def expected_net(key, arm):
    if (key, arm) in FAIL_NET:
        return FAIL_NET[(key, arm)]
    return NETS[arm]


def check_arm(key, rec):
    arm = rec["arm"]
    require(rec["class"] == ("Lost" if (key, arm) in FAIL_END else "Pass"), "class %s %d" % (arm, key))
    require(near(rec["E"], ARM_E[(key, arm)]), "energy %s %d %.12f" % (arm, key, rec["E"] if rec["E"] is not None else float("nan")))
    require(rec["labels"] == expected_net(key, arm), "net %s %d %s" % (arm, key, fmt_labels(rec["labels"])))
    require(rec["index"] == 0 and rec["zero"] == 1, "index %s %d" % (arm, key))
    require(not rec["stray"] and not rec["partial"], "faces %s %d" % (arm, key))
    require(rec["missed"] is None, "missed %s %d" % (arm, key))
    if (key, arm) in FAIL_END:
        require(rec["end"] == FAIL_END[(key, arm)], "end %s %d" % (arm, key))
        got = [side_text(cell, item) for cell, item in rec["lost"]]
        require(got == [FAIL_SIDE[(key, arm)]], "side %s %d %s" % (arm, key, got))
    else:
        require(rec["end"] == pass_faces(arm), "pass set %s %d" % (arm, key))
        require(not rec["lost"], "lost %s %d" % (arm, key))
    desk = EXPECT_CROSS[(key, arm)]
    if rec["cross"] == desk:
        emit("CROSS SAME %s %d" % (arm, key))
    else:
        emit("CROSS DIFF %s %d" % (arm, key))
        emit("CROSS GOT %s" % rec["cross"])
        emit("CROSS DESK %s" % desk)
    if rec["verdict"] == "PASS" and rec["ret"] and rec["ret"]["dE"] is not None:
        require(rec["ret"]["exact"], "return %s %d" % (arm, key))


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


def build_clean(key, ratio, parked, ground):
    jay, tau = clean_arrays(ratio)
    setting = make_setting("clean %.3f" % ratio, jay, tau)
    p3, rec_p3 = settle(parked, setting)
    gee, rec_g = settle(ground, setting)
    tilt = L.A0.copy()
    tilt[16] = L.A0[16] + np.pi
    tilted, lab_t, cap_t, ok_t = do_relax(p3, tilt, setting)
    require(not cap_t and ok_t, "tilt %d" % key)
    ex, rec_x = settle(tilted, setting)
    rec_x["tilt"] = labels_of(lab_t)
    require(rec_p3["set"] == P3_SET and rec_p3["index"] == 0 and rec_p3["zero"] == 1 and rec_p3["labels"] == (), "P3 %d" % key)
    require(rec_g["set"] == () and rec_g["index"] == 0 and rec_g["zero"] == 1 and rec_g["labels"] == (), "G %d" % key)
    require(rec_x["set"] == X_SET and rec_x["index"] == 0 and rec_x["zero"] == 1 and rec_x["labels"] == (), "X %d" % key)
    require(rec_x["tilt"] == ((16, -1),), "tilt labels %d" % key)
    require(near(rec_p3["E"], START_E[(key, "P3")]) and near(rec_g["E"], START_E[(key, "G")]) and near(rec_x["E"], START_E[(key, "X")]), "start E %d" % key)
    tw = {}
    for cell in ALL_CELLS:
        dx, dy = cell[0] - 10, cell[1]
        tw[cell] = shift(ex, dx, dy) - shift(gee, dx, dy)
    return setting, gee, ex, tw, {"P3": rec_p3, "G": rec_g, "X": rec_x}


def make_pattern(gee, tw, pat, mode, setting):
    cells = pattern_cells(pat, mode)
    base = gee.copy()
    for cell in cells:
        base = base + tw[cell]
    return settle(base, setting)


def run_clean_row(key, parked, ground):
    ratio = RATIOS[key]
    arms = ORDER if key == MAIN else EDGE_ARMS[key]
    setting, gee, ex, tw, basics = build_clean(key, ratio, parked, ground)
    starts = {"G": gee, "X": ex}
    records = [basics["P3"], basics["G"], basics["X"]]
    named = {}
    for pat, mode in needed_patterns(arms):
        ph, rec = make_pattern(gee, tw, pat, mode, setting)
        name = pattern_key(pat, mode)
        starts[name] = ph
        named[name] = rec
        require(rec["set"] == SETS[name] and rec["index"] == 0 and rec["zero"] == 1 and rec["labels"] == (), "pattern %s %d" % (name, key))
        require(near(rec["E"], START_E[(key, name)]), "pattern E %s %d" % (name, key))
    metrics = cell_metrics(setting.J, setting.tau)
    for cell, item in metrics.items():
        require(abs(item["vL"] - ratio) <= 1e-9 and abs(item["vR"] - ratio) <= 1e-9, "junction %s %d" % (cell, key))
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
    if key == MAIN:
        phases = {name: np.array(ph, copy=True) for name, ph in starts.items() if name != "X"}
    return {"key": key, "ratio": ratio, "basics": records, "patterns": named, "arms": arm_recs, "metrics": metrics, "phases": phases}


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


def run_draw(size_i, k, jay, tau, clean_ph, ground):
    setting = make_setting("draw s %.2f k %d" % (SIZES[size_i], k), jay, tau)
    gph, rec_g = settle(ground, setting)
    reasons = []
    why = why_start("G", rec_g, ())
    if why:
        reasons.append(why)
    phases = {}
    records = {"G": rec_g}
    if gph is not None:
        phases["G"] = gph
    for name, src in clean_ph.items():
        if name == "G":
            continue
        ph, rec = settle(src, setting)
        records[name] = rec
        why = why_start(name, rec, SETS[name])
        if why:
            reasons.append(why)
        if ph is not None:
            phases[name] = ph
    arms = []
    for arm in ORDER:
        pat, mode = ARMS[arm][:2]
        own = phases.get(pattern_key(pat, mode))
        rec = run_arm(arm, own, setting, True)
        attach_return(rec, phases, own, setting)
        rec["_ph"] = None
        arms.append(rec)
    keep = k in (0, 29) and size_i in (0, 4)
    saved = {}
    bufs = {}
    if keep:
        for name, ph in phases.items():
            saved[name] = np.array(ph, copy=True)
            bufs[name] = phase_buf(ph)
        for name, rec in records.items():
            bufs[name] = rec["buf"]
    return {
        "size_i": size_i, "k": k, "scored": not reasons, "left": reasons, "starts": records,
        "arms": arms, "metrics": cell_metrics(jay, tau), "_J": np.array(jay, copy=True),
        "_tau": np.array(tau, copy=True), "start_ph": saved, "start_bufs": bufs,
    }


def arm_match(old, new):
    return old["E"] == new["E"] and old["end"] == new["end"] and old["labels"] == new["labels"] and old["cross"] == new["cross"]


def letter2(ground):
    spec = {"LW1": "D0 1000", "HW1": "D0 0111", "E-R0": "D1 1111"}
    for size_i in (0, 4):
        for k in (0, 29):
            row = STATE["draws"][(size_i, k)]
            rng = np.random.default_rng(seed_of("patternwrite:%d" % k))
            xi = rng.standard_normal(NB)
            eta = rng.standard_normal(NB)
            jay, tau, _clips = scaled_draw(SIZES[size_i], xi, eta)
            ok_j = np.array_equal(jay, row["_J"]) and np.array_equal(tau, row["_tau"])
            say = "REPLAY %s J tau s %.2f k %d" % ("MATCH" if ok_j else "MISMATCH", SIZES[size_i], k)
            STATE["replay_notes"].append(say)
            emit(say)
            if not ok_j:
                STATE["replay_ok"] = False
            setting = make_setting("replay", row["_J"], row["_tau"])
            rebuilt = {}
            src = dict(STATE["clean_ph"])
            src["G"] = ground
            for name, origin in src.items():
                if name == "X":
                    continue
                _ph, rec = settle(origin, setting)
                rebuilt[name] = rec
                old = row["start_bufs"].get(name)
                match = old == rec["buf"]
                say = "REPLAY %s start %s s %.2f k %d %s vs %s" % ("MATCH" if match else "MISMATCH", name, SIZES[size_i], k, old, rec["buf"])
                STATE["replay_notes"].append(say)
                emit(say)
                if not match:
                    STATE["replay_ok"] = False
            if row["scored"]:
                for arm, name in spec.items():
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
                    say = "REPLAY BUF %s s %.2f k %d %s %s" % (arm, SIZES[size_i], k, old["buf"], new["buf"])
                    STATE["replay_notes"].append(say)
                    emit(say)
                    say = "REPLAY %s arm %s s %.2f k %d" % ("MATCH" if match else "MISMATCH", arm, SIZES[size_i], k)
                    STATE["replay_notes"].append(say)
                    emit(say)
                    if not match:
                        STATE["replay_ok"] = False
                    new["_ph"] = None
            else:
                rec = rebuilt["G"]
                old = row["starts"]["G"]
                match = (not old["capped"]) and (not rec["capped"]) and old["E"] == rec["E"] and old["set"] == rec["set"] and old["labels"] == rec["labels"] and old["buf"] == rec["buf"]
                say = "REPLAY %s G s %.2f k %d" % ("MATCH" if match else "MISMATCH", SIZES[size_i], k)
                STATE["replay_notes"].append(say)
                emit(say)
                if not match:
                    STATE["replay_ok"] = False


def half_selected(arm):
    _pat, _mode, drive, _lead = ARMS[arm]
    _row, _col, kind, target = DRIVES[drive]
    if kind != "write":
        return []
    tx, ty = target
    found = []
    for cell in ALL_CELLS:
        if cell == target:
            continue
        on_row = cell[1] == ty and cell[0] in (2, 6, 10)
        on_col = cell[0] == tx and cell[1] in (0, 4, 8)
        if on_row or on_col:
            found.append((cell, "vL" if on_row else "vR"))
    return found


def score_rows():
    summary = []
    failed = []
    losses = []
    returns_bad = []
    kept = {i: [] for i in range(5)}
    lost_ranges = {i: {"vertical": [], "horizontal": [], "other": []} for i in range(5)}
    arm_side = {arm: {"vertical": 0, "horizontal": 0, "other": 0} for arm in WRITE}
    for size_i, size in enumerate(SIZES):
        rows = [STATE["draws"][(size_i, k)] for k in range(30)]
        scored = [row for row in rows if row["scored"]]
        counts = {}
        for arm in ORDER:
            counts[arm] = sum(1 for row in scored if any(rec["arm"] == arm and rec["class"] == "Pass" for rec in row["arms"]))
        write_n = sum(1 for row in scored if all(any(rec["arm"] == arm and rec["class"] == "Pass" for rec in row["arms"]) for arm in WRITE))
        line_n = sum(1 for row in scored if all(any(rec["arm"] == arm and rec["class"] == "Pass" for rec in row["arms"]) for arm in ERASE))
        summary.append({"size": size, "n": len(scored), "left": [(row["k"], row["left"]) for row in rows if not row["scored"]],
                        "counts": counts, "write": write_n, "line": line_n})
        for row in scored:
            by = {rec["arm"]: rec for rec in row["arms"]}
            for rec in row["arms"]:
                if rec["class"] != "Pass":
                    failed.append((size, row["k"], rec))
                if rec["ret"] and rec["ret"]["dE"] is not None and not rec["ret"]["exact"]:
                    returns_bad.append((size, row["k"], rec))
                for cell, item in rec["lost"]:
                    losses.append((size, row["k"], rec["arm"], cell, item, row["metrics"][cell]))
            for arm in WRITE:
                rec = by[arm]
                end_fs = frozenset(rec["end"] or ())
                start_name = pattern_key(ARMS[arm][0], ARMS[arm][1])
                start_fs = frozenset(row["starts"][start_name]["set"] or ())
                lost_here = {cell: item for cell, item in rec["lost"]}
                for cell, which in half_selected(arm):
                    faces = face_set(cell)
                    if not faces <= start_fs:
                        continue
                    number = row["metrics"][cell][which]
                    if faces <= end_fs:
                        kept[size_i].append(number)
                    elif cell in lost_here:
                        lost_ranges[size_i][lost_here[cell][0]].append(number)
    def holds_count(field, size):
        return next(item[field] for item in summary if item["size"] == size)
    a_holds = holds_count("write", 0.05) == next(item["n"] for item in summary if item["size"] == 0.05) and next(item["n"] for item in summary if item["size"] == 0.05) > 0
    # A holds when every scored draw passes. An empty scored set does not hold.
    a_n = next(item["n"] for item in summary if item["size"] == 0.05)
    a_holds = a_n > 0 and holds_count("write", 0.05) == a_n
    b_n = next(item["n"] for item in summary if item["size"] == 0.1)
    b_holds = b_n > 0 and holds_count("write", 0.1) == b_n
    c_n = next(item["n"] for item in summary if item["size"] == 0.25)
    c_count = holds_count("write", 0.25)
    c_holds = c_n > 0 and c_count * 2 >= c_n
    d_detail = []
    d_holds = True
    for item in summary:
        lw = item["counts"]["LW1"]
        dw = item["counts"]["DW1"]
        if dw < lw:
            d_holds = False
        size_i = SIZES.index(item["size"])
        split = []
        for k in range(30):
            row = STATE["draws"][(size_i, k)]
            if not row["scored"]:
                continue
            passed = {rec["arm"]: rec["class"] == "Pass" for rec in row["arms"]}
            if passed["LW1"] != passed["DW1"]:
                split.append("k %d %s" % (k, "LW1" if passed["LW1"] else "DW1"))
        d_detail.append((item["size"], lw, dw, split))
    e_holds = all(item["n"] > 0 and item["line"] == item["n"] for item in summary)
    f_failed = [(size, k, rec) for size, k, rec in failed if size in (0.05, 0.1) and rec["arm"] in WRITE]
    f_scorable = len(f_failed) > 0
    def f_ok(rec):
        cells = [cell for cell, _item in rec["lost"]]
        return cells == [JUST_LEFT[rec["arm"]]]
    f_holds = f_scorable and all(f_ok(rec) for _s, _k, rec in f_failed)
    g_bad = [(size, k, rec) for size, k, rec in ((s, k, r) for s, k, r in failed) if False]
    g_bad = []
    for size_i, size in enumerate(SIZES):
        if size >= 0.5:
            continue
        for k in range(30):
            row = STATE["draws"][(size_i, k)]
            if not row["scored"]:
                continue
            for rec in row["arms"]:
                if rec["arm"] in WRITE and (rec["stray"] or rec["partial"]):
                    g_bad.append((size, k, rec))
    g_holds = not g_bad
    writes = [item["write"] for item in summary]
    h_holds = writes[0] >= writes[1] >= writes[2] >= writes[3] >= writes[4]
    low_v = low_h = high_v = high_h = 0
    for size, k, arm, cell, item, _m in losses:
        if arm in arm_side:
            arm_side[arm][item[0]] += 1
        if arm in LOW_EDGE:
            if item[0] == "vertical":
                low_v += 1
            elif item[0] == "horizontal":
                low_h += 1
        elif arm in HIGH_EDGE:
            if item[0] == "vertical":
                high_v += 1
            elif item[0] == "horizontal":
                high_h += 1
    i_scorable = (low_v + low_h) > 0 and (high_v + high_h) > 0
    i_holds = i_scorable and low_v > low_h and high_h > high_v
    fail_counts = {arm: 0 for arm in WRITE}
    for size, k, rec in failed:
        if rec["arm"] in fail_counts:
            fail_counts[rec["arm"]] += 1
    j_scorable = sum(fail_counts.values()) > 0
    j_holds = j_scorable and all(fail_counts["DW2"] <= fail_counts[arm] for arm in WRITE if arm != "DW2")
    statements = {
        "A": (a_holds, True, []), "B": (b_holds, True, []), "C": (c_holds, True, [c_count, c_n]),
        "D": (d_holds, True, d_detail), "E": (e_holds, True, []),
        "F": (f_holds, f_scorable, f_failed), "G": (g_holds, True, g_bad), "H": (h_holds, True, writes),
        "I": (i_holds, i_scorable, [low_v, low_h, high_v, high_h]), "J": (j_holds, j_scorable, fail_counts),
    }
    words = {}
    for key, (holds, scorable, _detail) in statements.items():
        if not scorable:
            words[key] = "NOT SCORABLE"
        elif holds:
            words[key] = "HIT"
        else:
            words[key] = "MISS"
    full_write = [item["size"] for item in summary if item["n"] > 0 and item["write"] == item["n"]]
    full_line = [item["size"] for item in summary if item["n"] > 0 and item["line"] == item["n"]]
    n_ok = all(item["n"] >= 20 for item in summary)
    verdict = "READ" if STATE["replay_ok"] and n_ok and not STATE["stop"] else "INCONCLUSIVE"
    STATE["score"] = {
        "summary": summary, "failed": failed, "losses": losses, "returns_bad": returns_bad,
        "words": words, "statements": statements, "kept": kept, "lost_ranges": lost_ranges,
        "largest_write": max(full_write) if full_write else None,
        "largest_line": max(full_line) if full_line else None,
        "verdict": verdict, "low": (low_v, low_h), "high": (high_v, high_h), "fail_counts": fail_counts,
        "arm_side": arm_side, "d_detail": d_detail,
    }
    STATE["verdict"] = verdict


def emit_row(row, title):
    emit("ROW %s" % title)
    if row.get("left"):
        emit("LEFT OUT %s" % "; ".join(row["left"]))
    for name in ("P3", "G", "X"):
        if name not in row.get("basics_map", {}):
            continue
    return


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


def emit_clean(row):
    lines = ["ROW clean %.3f" % row["ratio"]]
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
    lines = ["ROW draw s %.2f k %d" % (SIZES[row["size_i"]], row["k"])]
    if row["left"]:
        lines.append("LEFT OUT %s" % "; ".join(row["left"]))
    for name in ("G",) + tuple(pattern_key(pat, mode) for mode in ("D0", "D1") for pat in ("1000", "1100", "0111", "1111", "0100")):
        if name in row["starts"]:
            lines.append(format_start(name, row["starts"][name]))
    for rec in row["arms"]:
        lines.extend(format_arm(rec))
    lines.extend(metric_lines(row["metrics"]))
    row["lines"] = lines
    for line in lines:
        emit(line)


def rng_span(values):
    if not values:
        return "none"
    return "%.17g %.17g" % (min(values), max(values))


def write_outcome(stamp, wall):
    score = STATE["score"] or {}
    lines = ["# OUTCOME — pattern write", "",
             "Tom asked for three things in this letter: the survey's verdict recorded as written; at least one set of patterns with the diagonal cells full; and the reversed turns tested, with the line erase staying in the design.",
             "Drafted by Elsa on Nov 24 at Tom's request, and revised the same day after the review of draft 1. The credit is blended: Tom's direction and coaching, the three changes above and the decisions on draft 1; Elsa's design and desk checks; Fable's notes on the survey; and the review of draft 1, which found the fault in I's not-scorable rule. It builds on split_write (seal 77aba00c…54bb, outcome d044afb2…15a8) and the v2 draw rule (78664457…4bc9).",
             "", "Seal %s" % HASH, "Verdict %s" % (STATE["verdict"] or "INCONCLUSIVE"), "Wall %.3f s" % wall, "ET %s" % stamp,
             "Relaxations %d" % STATE["runs"]]
    if STATE.get("resume_note"):
        lines.append(STATE["resume_note"])
    if STATE["stop"]:
        lines.append("STOP %s" % STATE["stop"])
    lines.append("Python %s" % sys.version.split()[0])
    lines.append("NumPy %s" % np.__version__)
    if STATE.get("library"):
        lines.append("Library %s" % STATE["library"])
    if STATE.get("g094") is not None:
        lines.append("g(0.94) %.16f" % STATE["g094"])
    if STATE.get("seed0") is not None:
        lines.append("seed patternwrite:0 %d" % STATE["seed0"])
        lines.append("seed patternwrite:29 %d" % STATE["seed29"])
        lines.append("XI0 %s" % " ".join("%.16g" % float(x) for x in STATE["xi0"]))
        lines.append("ETA0 %s" % " ".join("%.16g" % float(x) for x in STATE["eta0"]))
        lines.append("CLIP %s" % " ".join("s %.2f %d" % (size, STATE["clips"][size]) for size in SIZES))
    lines.append("")
    lines.append("## Letter 1 rows")
    for key in (795, 782, 783, 805, 806):
        row = STATE["clean"].get(key)
        if row and row.get("lines"):
            lines.extend(row["lines"])
    for size_i in range(5):
        for k in range(30):
            row = STATE["draws"].get((size_i, k))
            if row and row.get("lines"):
                lines.extend(row["lines"])
    if STATE["replay_notes"]:
        lines.append("")
        lines.append("## Letter 2")
        lines.extend(STATE["replay_notes"])
    if score:
        lines.append("## Letter 3")
        for item in score["summary"]:
            count_text = " ".join("%s %d" % (arm, item["counts"][arm]) for arm in ORDER)
            left = ", ".join("k %d %s" % (k, "; ".join(why)) for k, why in item["left"]) or "none"
            lines.append("GROUP s %.2f n %d write %d line %d %s" % (item["size"], item["n"], item["write"], item["line"], count_text))
            lines.append("LEFT %s" % left)
        lines.append("LARGEST write %s" % score["largest_write"])
        lines.append("LARGEST line %s" % score["largest_line"])
        lines.append("I low vertical %d horizontal %d high vertical %d horizontal %d" % (score["low"] + score["high"]))
        lines.append("J %s" % " ".join("%s %d" % (arm, score["fail_counts"][arm]) for arm in WRITE))
        lines.append("C count %s" % score["statements"]["C"][2])
        lines.append("H counts %s" % score["statements"]["H"][2])
        for size, lw, dw, split in score["d_detail"]:
            lines.append("D s %.2f LW1 %d DW1 %d disagree %s" % (size, lw, dw, ", ".join(split) or "none"))
        for arm in WRITE:
            item = score["arm_side"][arm]
            lines.append("I ARM %s vertical %d horizontal %d other %d" % (arm, item["vertical"], item["horizontal"], item["other"]))
        for key in "ABCDEFGHIJ":
            lines.append("Tom %s %s" % (key, score["words"][key]))
        for size, k, rec in score["failed"]:
            lines.append("FAIL s %.2f k %d %s class %s added %s lost-faces %s lost %s missed %s not-erased %s stray %s partial %s net %s" % (
                size, k, rec["arm"], rec["class"], fmt_faces(rec["added"]), fmt_faces(rec["lost_faces"]),
                fmt_cells([cell for cell, _i in rec["lost"]]),
                fmt_cells([rec["missed"]]) if rec["missed"] else "-",
                fmt_cells(rec["not_erased"]), fmt_faces(rec["stray"]), fmt_cells(rec["partial"]),
                fmt_labels(rec["labels"])))
            lines.append("CROSS %s" % rec["cross"])
        for size, k, arm, cell, item, metrics in score["losses"]:
            bonds = " ".join("%d J %.17g T %.17g Ic %.17g" % bond for bond in metrics["bonds"])
            lines.append("LOSS s %.2f k %d %s %s vL %.17g vR %.17g %s" % (
                size, k, arm, side_text(cell, item), metrics["vL"], metrics["vR"], bonds))
        for size_i, size in enumerate(SIZES):
            lines.append("RANGE s %.2f kept %s lost-vertical %s lost-horizontal %s lost-other %s" % (
                size, rng_span(score["kept"][size_i]), rng_span(score["lost_ranges"][size_i]["vertical"]),
                rng_span(score["lost_ranges"][size_i]["horizontal"]), rng_span(score["lost_ranges"][size_i]["other"])))
            exact = 0
            partnered = 0
            for k in range(30):
                row = STATE["draws"][(size_i, k)]
                if not row["scored"]:
                    continue
                for rec in row["arms"]:
                    if rec["ret"] and rec["ret"]["dE"] is not None:
                        partnered += 1
                        if rec["ret"]["exact"]:
                            exact += 1
            lines.append("RETURN s %.2f exact %d partnered %d" % (size, exact, partnered))
        for size, k, rec in score["returns_bad"]:
            lines.append("NOT EXACT s %.2f k %d %s dE %.3e dph %.3e" % (size, k, rec["arm"], rec["ret"]["dE"], rec["ret"]["dph"]))
        for k in range(30):
            got = [SIZES[size_i] for size_i in range(5) if STATE["draws"][(size_i, k)]["scored"] and all(
                any(rec["arm"] == arm and rec["class"] == "Pass" for rec in STATE["draws"][(size_i, k)]["arms"]) for arm in WRITE)]
            lines.append("INDEX k %d %s" % (k, " ".join("%.2f" % s for s in got) or "none"))
        skew_lines = []
        for size_i, size in enumerate(SIZES):
            both = sr = sc = 0
            for k in range(30):
                row = STATE["draws"][(size_i, k)]
                if not row["scored"]:
                    continue
                by = {rec["arm"]: rec["class"] == "Pass" for rec in row["arms"]}
                if by["SKEW-R"] and by["SKEW-C"]:
                    both += 1
                elif by["SKEW-R"]:
                    sr += 1
                elif by["SKEW-C"]:
                    sc += 1
            skew_lines.append("SKEW s %.2f both %d row-only %d column-only %d" % (size, both, sr, sc))
        lines.extend(skew_lines)
    lines.append("")
    lines.append("## Named meanings")
    lines.append("A, B or C holding: at that size of spread, on this model at Jv/Jh = 0.795, each of the six two-line writes lands its cell and leaves every other stored cell as it was. That holds on the patterns where the clean margin is least, and on two with the diagonal cells full.")
    lines.append("D holding: filling the diagonal cells did not cost the low-edge write a draw at any size tested.")
    lines.append("E holding: each of the four lines, turned alone the other way, cleared its own line and nothing else on every draw through size 0.5, with every cell of the grid stored. Row 0's line did the same with only its own row stored.")
    lines.append("F holding: at small spread the write fails only where the clean edges say it fails, the cell just left of the written one.")
    lines.append("G holding: below size 0.5, a write gains or loses whole cells only.")
    lines.append("H: whether more spread only ever costs passes.")
    lines.append("I holding: the side of each loss follows its pattern's clean edge. I missing: the side does not follow the clean edge, so the clean margin alone does not say how a pattern fails under spread.")
    lines.append("J holding: the write with the widest clean margin also failed least often under spread.")
    lines.append("SKEW-R and SKEW-C are readings. They ask whether a 1.0 rad lead, which passes on the clean row in both orders, still passes under spread, in each order.")
    lines.append("By the rule set before the survey, the layout as first stated is finished. These answers say only how the narrower reading fares under spread. The narrower reading was chosen after the survey's result.")
    lines.append("The largest size at which every scored draw passes each part is the tolerance this design asks for, read as a count. A miss names the draws. What any answer means for a built device is Tom's reading. Nothing here is a device result.")
    text = "\n".join(lines) + "\n"
    path = os.path.join(HERE, OUTCOME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    raw = open(path, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    cr, lf = counts(raw)
    emit("OUTCOME %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf))
    return digest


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
        cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8")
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


def settings_check(ground):
    iso = make_setting("iso", np.ones(NB), np.full(NB, 0.94))
    ref = L.setting("tau", 0.94, "all")
    for field in ("J", "w", "tau", "beta"):
        require(np.array_equal(getattr(iso, field), getattr(ref, field)), "control " + field)
    _ph, rec = settle(ground, iso)
    require(near(rec["E"], GROUND_E), "ground E")
    emit("SETTINGS PASS ground %.12f" % rec["E"])
    jay, _tau = clean_arrays(0.795)
    emit("J bonds 18 %.3f 20 %.3f 21 %.3f 285 %.3f" % (jay[18], jay[20], jay[21], jay[285]))
    require(jay[18] == 1 and jay[20] == 1 and abs(jay[21] - 0.795) < 1e-15 and abs(jay[285] - 0.795) < 1e-15, "main J")


def pace(label, mark):
    now = time.time()
    runs = STATE["runs"]
    dt = now - mark[0]
    n = runs - mark[1]
    emit("PACE %s runs %d %.3f s %.3f s each" % (label, n, dt, dt / n if n else 0.0))
    mark[0] = now
    mark[1] = runs


def run():
    global L, SESS, HASH, T0
    T0 = time.time()
    for name in (OUTCOME, SESSION):
        if os.path.exists(os.path.join(HERE, name)):
            print("REFUSE %s exists" % name, flush=True)
            raise SystemExit(2)
    digest, raw = sha_file(LETTER)
    cr, lf = counts(raw)
    HASH = digest
    emit("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf))
    SESS = open(os.path.join(HERE, SESSION), "w", encoding="utf-8", newline="\n")
    emit("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf))
    require(digest == EXPECT_LETTER and len(raw) == 52862 and cr == 0 and lf == 484, "letter seal")
    script = open(os.path.abspath(__file__), "rb").read()
    scr, sc, sl = hashlib.sha256(script).hexdigest(), len(script), counts(script)
    emit("SCRIPT %s bytes %d CR %d LF %d" % (scr, sc, sl[0], sl[1]))
    split_raw = open(SPLIT_RUNNER, "rb").read()
    emit("SPLIT_RUNNER %s bytes %d" % (hashlib.sha256(split_raw).hexdigest(), len(split_raw)))
    prompt, praw = sha_file(PROMPT)
    emit("PROMPT %s bytes %d CR %d LF %d" % (prompt, len(praw), counts(praw)[0], counts(praw)[1]))
    require(prompt == EXPECT_PROMPT, "prompt hash")
    emit("NOTE ten priors are Tom's A-J, each marked true. No other block was given.")
    emit("NOTE a draw whose start fails is left out of the score. An arm runs when its start phase exists.")
    emit("NOTE SKEW-R and SKEW-C are readings and are scored nowhere.")
    emit("NOTE return partners are fixed. DW1, DW2, E-R0, E-C10, E-R4 and E-C6 have no partner.")
    emit("NOTE crossings are a reading. A difference is reported and does not stop the file.")
    got_g = g_of(0.94)
    STATE["g094"] = got_g
    emit("G 0.94 %.16f" % got_g)
    require(abs(got_g - EXPECT_G) <= 1e-9, "g")
    arrays = check_files()
    sys.path.insert(0, HERE)
    import SHAPE_LIB as lib
    L = lib
    bond_check()
    library_check()
    mark = [time.time(), STATE["runs"]]
    settings_check(arrays["GROUND_chiralA_H05.npy"])
    parked = arrays["PARKED_3x2_t060.npy"]
    ground = arrays["GROUND_chiralA_H05.npy"]
    for key in (795, 782, 783, 805, 806):
        row = run_clean_row(key, parked, ground)
        STATE["clean"][key] = row
        if key == MAIN:
            STATE["clean_ph"] = row["phases"]
        emit_clean(row)
    pace("clean", mark)
    packs = []
    for k in range(30):
        rng = np.random.default_rng(seed_of("patternwrite:%d" % k))
        packs.append((rng.standard_normal(NB), rng.standard_normal(NB)))
    STATE["seed0"] = seed_of("patternwrite:0")
    STATE["seed29"] = seed_of("patternwrite:29")
    STATE["xi0"] = packs[0][0][:3].copy()
    STATE["eta0"] = packs[0][1][:3].copy()
    emit("seed patternwrite:0 %d" % STATE["seed0"])
    emit("seed patternwrite:29 %d" % STATE["seed29"])
    emit("XI0 %.16g %.16g %.16g" % tuple(float(x) for x in packs[0][0][:3]))
    emit("ETA0 %.16g %.16g %.16g" % tuple(float(x) for x in packs[0][1][:3]))
    batch = []
    prepared = []
    for size_i, size in enumerate(SIZES):
        clips = 0
        jays = []
        taus = []
        for xi, eta in packs:
            jay, tau, nclip = scaled_draw(size, xi, eta)
            clips += nclip
            jays.append(jay)
            taus.append(tau)
        prepared.append((jays, taus))
        STATE["clips"][size] = clips
        batch.append("s %.2f clip %d" % (size, clips))
        stack_j = np.vstack(jays)
        stack_t = np.vstack(taus)
        emit("MEAN s %.2f lineJ %.17g lineT %.17g vertJ %.17g vertT %.17g allJ %.17g allT %.17g" % (
            size, stack_j[:, LINE_BONDS].mean(), stack_t[:, LINE_BONDS].mean(),
            stack_j[:, [b for c in ALL_CELLS for b in vert_bonds(c)]].mean(),
            stack_t[:, [b for c in ALL_CELLS for b in vert_bonds(c)]].mean(),
            stack_j.mean(), stack_t.mean()))
    emit("BATCH MEANS " + " ".join(batch))
    emit("LETTER0 PASS")
    emit("DRAW RELAX 0")
    for size_i, size in enumerate(SIZES):
        jays, taus = prepared[size_i]
        mark = [time.time(), STATE["runs"]]
        for k in range(30):
            row = run_draw(size_i, k, jays[k], taus[k], STATE["clean_ph"], ground)
            STATE["draws"][(size_i, k)] = row
            emit_draw(row)
        pace("size %.2f" % size, mark)
    letter2(ground)
    score_rows()
    finish(0)


if __name__ == "__main__":
    if os.environ.get("PATTERN_WRITE_SELFTEST") == "1":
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
