"""pattern_lines runner, draft 3.

New code: the additive model, the one-widening bisection, joint held-if-any,
EMPTY/WRITTEN fates, NON-MONOTONE flags, priors A-V, the overshoot, and the
6-hour cap. An anchor is a pattern and its own line. A shared start is copied
so a later name cannot inherit the first name's line.
Reused from the sealed erase_spec runner where the rule is the same: thread pin,
seal print, shift, relax wrapper, chi check, one turn, anisotropic Setting,
g sample on 400001 points, buffer hash, and the unmodified library-check launch.
Extra imports the letter's sentence does not name: sys, subprocess, time,
datetime, and traceback. They launch the check and write the log.
"""
import os

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

import datetime
import hashlib
import math
import subprocess
import sys
import time
import traceback

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TAU = r"C:\Users\Georg\wren-local\lab\tau_point"
ERASE = r"C:\Users\Georg\wren-local\lab\erase_spec"
LETTER = os.path.join(HERE, "PREDICTION_pattern_lines.md")
MARKS = os.path.join(HERE, "MARKS_pattern_lines.md")
OUTCOME = os.path.join(HERE, "OUTCOME_pattern_lines.md")
SESSION = os.path.join(HERE, "SESSION_pattern_lines.md")
EXPECT_LETTER = "a911323b0c945eb7613f7a514919e7c5ce5bfe021003693a1616db59f3ad991d"
EXPECT_MARKS = "9b98d8aadbedfe23eb39413102d19aacd43225394cce039e0dcc710f975d9661"
PRIORS = "ABCDEFGHIJKLMNOPQRSTUV"
EXPECT_G = 1.6666666666648284
GROUND_E = -1112.453238188528
N = 12
NB = 288
RATIO = 0.817
TAU0 = 0.96
TP = 2 * math.pi
CAP_S = 6 * 3600
RUNGS = [k / 10 for k in range(1, 63)] + [TP]
CELLS = tuple(sorted((x, y) for x in (2, 6, 10) for y in (0, 4, 8)))
FILES = {
    "SHAPE_LIB.py": (TAU, "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75"),
    "SHAPE_LIB_CHECK.py": (TAU, "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77"),
    "PLAIN_FFXY_PROBE.py": (TAU, "f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a"),
    "PARKED_2x2.npy": (TAU, "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857"),
    "drawing_card_v2.py": (TAU, "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332"),
    "OUTCOME_erase_spec.md": (ERASE, "b12e864e0c9164230efeda3b227e79ae3bd9cdd999aab194c619ebbb6ff23377"),
    "desk_outcome_breakdown_erase_spec.zip": (HERE, "49211a813c4d9dbe5e2617c47d13821a3ef4bd393079a11e3bb4706ac1459fd7"),
    "desk_pattern_sweep_erase.zip": (HERE, "f6776f25e471f37d739012100f4437befa2251e60b7e9c43977eb1a83def0bf9"),
    "PATTERN_SWEEP.py": (HERE, "799c32a0c25c4c34dcdfdd8a9cbffd3ee7bdbd16d2818231339215cd29bf946b"),
    "MODEL_REF.py": (HERE, "830502ec413d77db811338a5b5c40ae971a4e85ab07803204d87a824e9fc51e0"),
    "MODEL_REF.out": (HERE, "faa155aab9bb97fc280b4d8f336ad811078830b3d7e1f7a97cbca47265040a7e"),
    "PL_ANCHORS.py": (HERE, "97d9082347f1faa8a389bec79264f7a77804d705d47b1ee62a6929f0b8f72366"),
    "PL_ANCHORS.out": (HERE, "73dc81734755793f66a23f92489e6fbd7a0a7b7f7b146f686930ad738ebca3f3"),
    "desk_repeat_erase.zip": (HERE, "27113dc157924cf4b155f73be495023e953b21fe130186793ed8b85413accbdf"),
    "desk_dial.zip": (HERE, "94bcc3c05584bc76a76a00381dbe12ba44c1834beb395e7b4180604f779e0444"),
    "desk_followup_overshoot.zip": (HERE, "cbc5ed0ea52e46d1cade433a20670e79a17161cbe7c925168b81db7a79ec70ed"),
    "desk_overshoot20.zip": (HERE, "b9111f6068b5019312ca52a84d6b7bcc7a72f8a85ffc6553bc351e37f790c837"),
    "GROUND_chiralA_H05.npy": (TAU, "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e"),
    "PARKED_3x2_t060.npy": (TAU, "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d"),
}
BUFFERS = {
    "GROUND_chiralA_H05.npy": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "PARKED_3x2_t060.npy": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
READINGS = """## Readings declared before the run

1. A usable chi-sum is the erase_spec rule: each step's chi change equals that step's labels at WIND.
2. g(0.96) is the maximum of sin(theta) over sqrt(1 - 0.96 sin(theta/2)^2) on 400001 points from 0 to pi.
3. An overshoot release names the pass, up or down, when the same t occurs twice. The final 2pi and the Return are named as such.
4. The runner imports subprocess, time, datetime, sys, and traceback so it can launch the library check and write the log. The letter's import sentence does not name them.
"""
ROW_U = {(0, 4): -134, (0, 8): -152, (4, 4): 120, (4, 8): 129, (8, 4): -59, (8, 8): -82}
COL_U = {(0, 8): -729, (0, 4): 223, (4, 8): 120, (4, 4): -59, (8, 8): 120, (8, 4): -59}
LINES = {
    "column 6": ("col", 6, -1),
    "column 10": ("col", 10, -1),
    "row 0": ("row", 0, +1),
    "row 8": ("row", 8, +1),
}
GEOM = {
    "row 0": ((2, +1), (10, +1), (18, +1)),
    "row 8": ((194, +1), (202, +1), (210, +1)),
    "column 6": ((12, -1), (108, -1), (204, -1)),
    "column 10": ((20, -1), (116, -1), (212, -1)),
}
LAB = {
    "C1": "H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1",
    "C8": "H(5,0) +1, H(6,0) -1, H(5,8) +1, H(6,8) -1",
    "C9": "H(9,0) +1, H(10,0) -1, H(9,4) +1, H(10,4) -1, H(9,8) +1, H(10,8) -1",
    "R1": "H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1",
    "R6": "H(1,8) +1, H(2,8) -1, H(5,8) +1, H(6,8) -1, H(9,8) +1, H(10,8) -1",
}
# name, line, crossing, empty, full, expect projection or None, anchor or None
# anchor is (start E, end E, label key, desk start buf, desk end buf)
ITEMS = [
    ("C1", "column 6", ((2, 0),), (), False, "0.97778"),
    ("C2", "column 6", ((2, 0), (10, 4), (10, 8)), (), False, "0.97660"),
    ("C3", "column 6", ((2, 0), (2, 4), (2, 8)), (), False, "0.98018"),
    ("C4", "column 6", ((10, 0), (10, 4), (10, 8)), (), False, "0.98612"),
    ("C5", "column 6", ((10, 0), (2, 4), (2, 8)), (), False, "0.98970"),
    ("C6", "column 6", ((2, 4),), (), False, "0.98627"),
    ("C7", "column 6", ((2, 0), (10, 0), (2, 4)), (), False, "0.98121"),
    ("C8", "column 6", ((2, 0),), ((6, 4),), False, "0.97778"),
    ("C9", "column 10", ((6, 4), (2, 8), (2, 0)), (), False, "0.97660"),
    ("C10", "column 6", ((10, 0), (2, 4), (10, 4), (2, 8), (10, 8)), (), False, "0.98852"),
    ("C11", "column 6", ((2, 8),), (), False, "0.98627"),
    ("R1", "row 0", ((6, 8),), (), False, "0.98358"),
    ("R2", "row 0", ((10, 8),), (), False, "0.98639"),
    ("R3", "row 0", ((2, 8),), (), False, "0.98428"),
    ("R4", "row 0", ((6, 4), (10, 8), (2, 8)), (), False, "0.98423"),
    ("R5", "row 0", ((6, 8), (2, 4), (10, 4)), (), False, "0.98419"),
    ("R6", "row 8", ((2, 0), (6, 4), (10, 4)), (), False, "0.98423"),
    ("R7", "row 0", ((6, 8), (2, 4), (2, 8), (10, 4), (10, 8)), (), False, "0.98466"),
    ("R8", "row 0", ((6, 4), (6, 8), (2, 8)), (), False, "0.98142"),
]
ITEM_TARGET = {
    "C1": (6, 0), "C2": (6, 0), "C3": (6, 0), "C4": (6, 0), "C5": (6, 0),
    "C6": (6, 0), "C7": (6, 0), "C8": (6, 0), "C9": (10, 4), "C10": (6, 0),
    "C11": (6, 0), "R1": (6, 0), "R2": (6, 0), "R3": (6, 0), "R4": (6, 0),
    "R5": (6, 0), "R6": (2, 8), "R7": (6, 0), "R8": (6, 0),
}
ANCHORS = [
    ("C1", -997.297443523835, -1007.825226825364, "C1", "e36d4d5659365f3e", "87eb7bb2f0b94b3a"),
    ("C2", -990.310737492025, -1000.529369327257, "C1", "02adf6152644ccab", "798db1e79aeed401"),
    ("C3", -990.608123794710, -1000.826398916577, "C1", "def8740e25ca3945", "88f1174f313567fa"),
    ("C4", -990.608123794709, -1000.826398916578, "C1", "de70aaa6d8b0f280", "2bc934502c25f592"),
    ("C5", -990.310737492025, -1000.529369327257, "C1", "15ddf4aae481ed71", "02397f624ee670d5"),
    ("C6", -997.297443523835, -1007.825226825365, "C1", "a22dee1743f63dd9", "b97234b4fec1650a"),
    ("C7", -990.543066842496, -1000.761938761056, "C1", "6a447d2593331216", "412e202757069be3"),
    ("C8", -1000.761938761056, -1007.825226825365, "C8", "cbb06f9a883d5c4c", "d5c831bdd6c4f754"),
    ("C9", -990.310737492025, -1000.529369327257, "C9", "75a0bc251b1e5abe", "4d3661966214e62e"),
    ("C10", -983.982157595419, -993.891709871298, "C1", "ac7dce8087606b93", "a2617aece13770cc"),
    ("C11", -997.297443523835, -1007.825226825365, "C1", "a8cd7a54c6c04bf0", "581cedd614946ed2"),
    ("R1", -997.465555196385, -1007.825226825365, "R1", "05d261c0faca26f8", "52d1836cfeb54142"),
    ("R2", -997.465555196385, -1007.825226825365, "R1", "9c536b07fe781673", "2ae31f2e82b551ee"),
    ("R3", -997.465555196385, -1007.825226825365, "R1", "66928fde32f12980", "a792daec05b6b3e0"),
    ("R4", -990.395025223964, -1000.613013636274, "R1", "1aa222075a81190d", "f773034e0d77babf"),
    ("R5", -990.395025223964, -1000.613013636274, "R1", "8c255148a6627e71", "7d569604b3ce20ec"),
    ("R6", -990.395025223964, -1000.613013636274, "R6", "b075ec24fb767f7f", "98c81c154b0495f6"),
    ("R7", -983.982157595419, -994.059601595651, "R1", "c121f43890dbc602", "f3ed596d28122f04"),
    ("R8", -990.543066842496, -1000.761938761056, "R1", "41284408ffb692e2", "97c9c7f9452ed572"),
    ("R-low", -987.233428656443, -997.382022010195, "R1", "962160a159912d61", "7ce2d2cfe6d2bbe4"),
    ("T-none", -1000.826398916578, -1011.508626095871, "C1", "e609a76f521d17df", "9a4c592cdb2cdbbc"),
    ("T-full", -980.853194417774, -990.608123794710, "C1", "e726075e267f8a40", "138abf0c0b57c921"),
    ("T-W", -990.310737492026, -1000.529369327257, "C1", "6404c75c42164558", "1fbd43ad3e9fd375"),
    ("RP-full", -980.853194417774, -990.860128312507, "R1", "e726075e267f8a40", "6be5e6143538880b"),
    ("RP-none", -1001.078421414984, -1011.508626095871, "R1", "a6054a61edd768ef", "916e238290f2974a"),
]
EXTRA = {
    "R-low": ("row 0", ((2, 4), (2, 8), (6, 4), (6, 8)), (), False),
    "T-none": ("column 6", (), (), False),
    "T-full": ("column 6", (), (), True),
    "T-W": ("column 6", ((2, 0), (2, 8), (10, 4)), (), False),
    "RP-full": ("row 0", (), (), True),
    "RP-none": ("row 0", (), (), False),
}
# name, pattern, line, targets, bracket, singles (target, text)
SWEEPS = [
    ("T-none", "T-none", "column 6", ((6, 0), (6, 4), (6, 8)), (0.960, 0.980), (((6, 0), "0.98507"), ((6, 4), "0.98507"), ((6, 8), "0.98507"))),
    ("T-full", "T-full", "column 6", ((6, 0), (6, 4), (6, 8)), (0.960, 0.980), (((6, 0), "0.98123"), ((6, 4), "0.98123"), ((6, 8), "0.98123"))),
    ("T-C3", "C3", "column 6", ((6, 0), (6, 4), (6, 8)), (0.960, 0.980), (((6, 0), "0.98018"), ((6, 4), "0.98018"), ((6, 8), "0.98018"))),
    ("T-C2", "C2", "column 6", ((6, 0), (6, 4), (6, 8)), (0.960, 0.980), (((6, 0), "0.97660"), ((6, 4), "0.98791"), ((6, 8), "0.98791"))),
    ("T-C4", "C4", "column 6", ((6, 0), (6, 4), (6, 8)), (0.960, 0.980), (((6, 0), "0.98612"), ((6, 4), "0.98612"), ((6, 8), "0.98612"))),
    ("T-W", "T-W", "column 6", ((6, 0), (6, 4), (6, 8)), (0.960, 0.980), (((6, 0), "0.97839"), ((6, 4), "0.98970"), ((6, 8), "0.97839"))),
    ("P-none", "T-none", "column 6", ((6, 0), (6, 8)), (0.965, 0.985), (((6, 0), "0.98507"), ((6, 8), "0.98507"))),
    ("P-full", "T-full", "column 6", ((6, 0), (6, 8)), (0.965, 0.985), (((6, 0), "0.98123"), ((6, 8), "0.98123"))),
    ("P-C3", "C3", "column 6", ((6, 0), (6, 8)), (0.965, 0.985), (((6, 0), "0.98018"), ((6, 8), "0.98018"))),
    ("P-C2", "C2", "column 6", ((6, 0), (6, 8)), (0.965, 0.985), (((6, 0), "0.97660"), ((6, 8), "0.98791"))),
    ("P-W", "T-W", "column 6", ((6, 0), (6, 8)), (0.965, 0.985), (((6, 0), "0.97839"), ((6, 8), "0.97839"))),
    ("RP-full", "RP-full", "row 0", ((2, 0), (6, 0)), (0.983, 0.998), (((2, 0), "0.98332"), ((6, 0), "0.98332"))),
    ("RP-none", "RP-none", "row 0", ((2, 0), (6, 0)), (0.983, 0.998), (((2, 0), "0.98510"), ((6, 0), "0.98510"))),
    ("RP-low", "R-low", "row 0", ((2, 0), (6, 0)), (0.975, 0.995), (((2, 0), "0.98473"), ((6, 0), "0.98083"))),
    ("RT-full", "RP-full", "row 0", ((2, 0), (6, 0), (10, 0)), (0.983, 0.998), (((2, 0), "0.98332"), ((6, 0), "0.98332"), ((10, 0), "0.98332"))),
]
VECTORS = [
    ("V1", "row", (6, 0), (), "0.98510"),
    ("V2", "row", (6, 0), "off", "0.98332"),
    ("V3", "col", (6, 0), (), "0.98507"),
    ("V4", "col", (6, 0), "off", "0.98123"),
    ("V5", "row", (6, 0), ((6, 4), (6, 8)), "0.98224"),
    ("V6", "col", (6, 0), ((10, 0),), "0.98730"),
]
COLUMN_ITEMS = ["C%d" % i for i in range(1, 12)]
ROW_ITEMS = ["R%d" % i for i in range(1, 9)]
OVER_ANCHORS = (
    "C1", "C2", "C3", "C4", "C6", "C7", "C8", "C11",
    "R1", "R3", "R4", "R5", "R7", "R8", "R-low", "T-none", "T-full", "RP-full",
)
OVER_SINGLES = (
    ("OC1", "C1", (6, 0)),
    ("OC2", "C2", (6, 0)),
    ("OC3", "C3", (6, 0)),
    ("OC4", "C4", (6, 0)),
    ("OC6", "C6", (6, 0)),
    ("OC7", "C7", (6, 0)),
    ("OC8", "C8", (6, 0)),
    ("OC11", "C11", (6, 0)),
    ("OR1", "R1", (6, 0)),
    ("OR3", "R3", (6, 0)),
    ("OR4", "R4", (6, 0)),
    ("OR5", "R5", (6, 0)),
    ("OR7", "R7", (6, 0)),
    ("OR8", "R8", (6, 0)),
    ("OR-low", "R-low", (6, 0)),
)
OVER_SWEEPS = (
    ("OS-col", "T-full", "column 6", ((6, 0),), (0.988, 0.994)),
    ("OS-row", "RP-full", "row 0", ((6, 0),), (0.992, 0.998)),
    ("OT-full", "T-full", "column 6", ((6, 0), (6, 4), (6, 8)), (0.982, 0.990)),
    ("OP-full", "T-full", "column 6", ((6, 0), (6, 8)), (0.980, 0.996)),
    ("ORP-full", "RP-full", "row 0", ((2, 0), (6, 0)), (0.990, 0.998)),
    ("OT-none", "T-none", "column 6", ((6, 0), (6, 4), (6, 8)), (0.986, 0.996)),
    ("OT-C3", "C3", "column 6", ((6, 0), (6, 4), (6, 8)), (0.975, 0.995)),
    ("OT-C2", "C2", "column 6", ((6, 0), (6, 4), (6, 8)), (0.975, 0.995)),
)
OVER_FIRST = ("OS-col", "OS-row", "OT-full", "OP-full", "ORP-full")
OVER_LAST = ("OT-none", "OT-C3", "OT-C2")
DESK_V = {"OS-col": 0.99122, "OS-row": 0.99509, "OT-full": 0.98572}
BASE_SWEEP = {"col": 0.98130, "row": 0.98339}
OS_VALUE = {"col": 0.99122, "row": 0.99509}
FULL_MODEL = {"col": 0.98123, "row": 0.98332}
DESK_REPEAT = {
    "T-none": 0.97499,
    "T-full": 0.96919,
    "P-none": 0.98055,
    "P-full": 0.97586,
    "R-low": 0.98067,
}
OVER_EXPECT = {
    "OC1": ("0.98777", "0.98903"),
    "OC2": ("0.98659", "0.98828"),
    "OC3": ("0.99017", "0.99055"),
    "OC4": ("0.99611", "0.99432"),
    "OC6": ("0.99626", "0.99442"),
    "OC7": ("0.99120", "0.99121"),
    "OC8": ("0.98777", "0.98903"),
    "OC11": ("0.99626", "0.99442"),
    "OR1": ("0.99535", "0.99522"),
    "OR3": ("0.99605", "0.99556"),
    "OR4": ("0.99600", "0.99553"),
    "OR5": ("0.99596", "0.99552"),
    "OR7": ("0.99643", "0.99575"),
    "OR8": ("0.99319", "0.99416"),
    "OR-low": ("0.99260", "0.99387"),
}


def gprime(tau):
    s = math.sqrt(1.0 - tau)
    return 1.0 / ((1.0 + s) ** 2 * s)


def r_text(one, over):
    return "%.3f" % (gprime(one) / gprime(over))


R_COL = r_text(0.98130, 0.99122)
R_ROW = r_text(0.98339, 0.99509)
R_TRIP = r_text(0.96919, 0.98572)
R_USED = {"col": float(R_COL), "row": float(R_ROW)}

L = None
SESS = None
HASH = None
MARKS_HASH = None
IN_FINISH = False
T0 = None
STATE = {
    "stop": None, "runs": 0, "verdict": None, "library": None, "script": None,
    "g096": None, "replay_ok": True, "marks": None, "patterns": {}, "items": {},
    "sweeps": {}, "rlow": None, "probes": [], "letter2": [], "cap": False,
    "over_items": {}, "over_sweeps": {}, "anchor_end": {}, "max_release": None,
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
    return len(raw), raw.count(b"\r"), raw.count(b"\n")


def stop(msg):
    STATE["stop"] = msg
    emit("STOP %s" % msg)
    if os.environ.get("PL_MODE") == "selftest":
        raise SystemExit(1)
    finish(1)


def require(ok, msg):
    if not ok:
        emit("REQUIRE FAIL %s" % msg)
        stop(msg)


def cap_check(where):
    if T0 is not None and time.time() - T0 >= CAP_S:
        STATE["cap"] = True
        stop("cap at %s runs %d" % (where, STATE["runs"]))


def H(x, y):
    return 2 * ((x % N) + N * (y % N))


def F(x, y):
    return (x % N) + N * (y % N)


def face_set(cell):
    x, y = cell
    return frozenset((F(x - 1, y), F(x, y), F(x - 1, y - 1), F(x, y - 1)))


def line_kind(line):
    return "row" if LINES[line][0] == "row" else "col"


def line_cells(line):
    kind, k, _sign = LINES[line]
    if kind == "row":
        return [(x, k) for x in (2, 6, 10)]
    return [(k, y) for y in (0, 4, 8)]


def slip(line, cell):
    x, y = cell
    return H(x, y) if LINES[line][0] == "row" else H(x - 1, y)


def drive_bonds(line):
    sign = LINES[line][2]
    bonds = []
    for x, y in line_cells(line):
        bond = H(x - 1, y) if LINES[line][0] == "row" else H(x, y)
        bonds.append((bond, sign))
    return bonds


def stored_cells(line, crossing, empty, full):
    if full:
        return CELLS
    base = [c for c in line_cells(line) if c not in empty]
    return tuple(sorted(set(base) | set(crossing)))


def spec_of(name):
    for row in ITEMS:
        if row[0] == name:
            return row[1], row[2], row[3], row[4]
    return EXTRA[name]


def off_line(line, stored):
    kind = line_kind(line)
    x0, y0 = stored[0] if False else (None, None)
    out = []
    for cell in stored:
        if kind == "row" and cell[1] == LINES[line][1]:
            continue
        if kind == "col" and cell[0] == LINES[line][1]:
            continue
        out.append(cell)
    return tuple(out)


def units(kind, target, stored):
    x, y = target
    if kind == "row":
        acc = 98510
        for sx, sy in stored:
            along = (sy - y) % 12
            if along == 0:
                continue
            acc += ROW_U[((sx - x) % 12, along)]
        return acc
    acc = 98507
    for sx, sy in stored:
        side = (sx - x) % 12
        if side == 0:
            continue
        acc += COL_U[((sy - y) % 12, side)]
    return acc


def proj_text(kind, target, stored):
    u = units(kind, target, stored)
    sign = "-" if u < 0 else ""
    u = abs(int(u))
    return "%s%d.%05d" % (sign, u // 100000, u % 100000)


def vector_stored(kind, target, stored):
    if stored != "off":
        return stored
    if kind == "row":
        return tuple(c for c in CELLS if c[1] != target[1])
    return tuple(c for c in CELLS if c[0] != target[0])


def overshoot_steps():
    steps = []
    for k in range(1, 21):
        steps.append((TP + k / 10.0, "up", k))
    for k in range(19, 0, -1):
        steps.append((TP + k / 10.0, "down", k))
    steps.append((TP, "2pi", None))
    steps.append((None, "Return", None))
    return steps


def item_proj(name):
    if name == "R-low":
        return "0.98083"
    for row in ITEMS:
        if row[0] == name:
            return row[5]
    return None


def over_texts(kind, item_text):
    shift = float(item_text) - FULL_MODEL[kind]
    over = OS_VALUE[kind] + shift
    comp = OS_VALUE[kind] + R_USED[kind] * shift
    return "%.5f" % over, "%.5f" % comp


def model_errors():
    errs = []
    for name, kind, target, stored, expect in VECTORS:
        got = proj_text(kind, target, vector_stored(kind, target, stored))
        if got != expect:
            errs.append("%s %s != %s" % (name, got, expect))
    for name, line, crossing, empty, full, expect in ITEMS:
        got = proj_text(line_kind(line), ITEM_TARGET[name], crossing)
        if got != expect:
            errs.append("%s %s != %s" % (name, got, expect))
    line, crossing, empty, full = EXTRA["R-low"]
    got = proj_text("row", (6, 0), crossing)
    if got != "0.98083":
        errs.append("R-low %s" % got)
    specs = {row[0]: row for row in ITEMS}
    specs.update({k: (k,) + v + ("",) for k, v in EXTRA.items()})
    for name, pattern, line, targets, _br, singles in SWEEPS:
        _n, pline, crossing, empty, full, _e = specs[pattern][:6] if False else (None, None, None, None, None, None)
        pline, crossing, empty, full = spec_of(pattern)
        cells = stored_cells(pline, crossing, empty, full)
        for target, expect in singles:
            got = proj_text(line_kind(line), target, cells)
            if got != expect:
                errs.append("%s %s %s != %s" % (name, target, got, expect))
    if R_COL != "0.634" or R_ROW != "0.489" or R_TRIP != "0.617":
        errs.append("r %s %s %s" % (R_COL, R_ROW, R_TRIP))
    ot_none = "%.5f" % (0.98572 + (0.97499 - 0.96919))
    if ot_none != "0.99152":
        errs.append("OT-none %s" % ot_none)
    if len(overshoot_steps()) != 41:
        errs.append("overshoot steps %d" % len(overshoot_steps()))
    if spec_of("RP-full")[0] != "row 0" or spec_of("T-full")[0] != "column 6":
        errs.append("anchor lines")
    for line, geom in GEOM.items():
        if tuple(drive_bonds(line)) != geom:
            errs.append("drive %s" % line)
    for oc_name, src, _target in OVER_SINGLES:
        kind = line_kind(spec_of(src)[0])
        got = over_texts(kind, item_proj(src))
        if got != OVER_EXPECT[oc_name]:
            errs.append("%s %s != %s" % (oc_name, got, OVER_EXPECT[oc_name]))
    return errs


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
    rec = {"capped": capped, "usable": ok, "ph": None, "E": None, "set": None,
           "index": None, "zero": None, "labels": None, "buf": None}
    if capped or q is None:
        return None, rec
    index, zero, _ev = L.index_zero(q, setting)
    faces = tuple(int(x) for x in L.dset(q))
    rec.update({
        "ph": q, "E": float(L.energy(q, L.A0, setting)), "set": faces,
        "index": int(index), "zero": int(zero), "labels": labels_of(lab),
        "buf": phase_buf(q), "usable": ok, "capped": False,
    })
    return q, rec


def formed(rec, expect):
    return (not rec["capped"]) and rec["set"] == tuple(expect) and rec["index"] == 0 and rec["zero"] == 1


def face_union(cells):
    acc = set()
    for cell in cells:
        acc |= face_set(cell)
    return tuple(sorted(acc))


def g_of():
    th = np.linspace(0, np.pi, 400001)
    return float(np.max(np.sin(th) / np.sqrt(1.0 - TAU0 * np.sin(th / 2.0) ** 2)))


def build_sum(cells, g, x):
    acc = np.array(g, copy=True)
    for cell in cells:
        acc = acc + (shift(x, cell[0] - 10, cell[1] - 0) - shift(g, cell[0] - 10, cell[1] - 0))
    return acc


def turn(start, setting, line):
    bonds = drive_bonds(line)
    ph = start.copy()
    events = []
    net = np.zeros(NB, dtype=int)
    usable = True
    for t in list(RUNGS) + [None]:
        amp = L.A0.copy()
        if t is not None:
            for bond, sign in bonds:
                amp[bond] += sign * t
        q, lab, capped, ok = do_relax(ph, amp, setting)
        if capped or q is None:
            return None, net, " | ".join(events) or "none", True, False
        if not ok:
            usable = False
        net = net + lab
        if lab.any():
            events.append("%s: %s" % (tag_of(t), L.fmt(L.as_dict(lab))))
        ph = q
    return ph, net, " | ".join(events) or "none", False, usable


def fates_of(line, stored, start_faces, end_faces):
    start = set(start_faces)
    end = set(end_faces)
    on = set(line_cells(line))
    stored_set = set(stored)
    nine = set()
    for cell in CELLS:
        nine |= face_set(cell)
    fates = {}
    for cell in CELLS:
        faces = face_set(cell)
        kept = tuple(sorted(faces & end))
        if cell in on:
            if cell in stored_set:
                fates[cell] = "ERASED" if not kept else "NOT ERASED"
            else:
                fates[cell] = "EMPTY" if not kept else "WRITTEN"
        else:
            before = tuple(sorted(faces & start))
            fates[cell] = "KEPT" if kept == before else "CHANGED"
    stray = tuple(sorted(f for f in end_faces if f not in start and f not in nine))
    return fates, stray


def pass_rule(line, stored, targets, fates, stray, index, zero, capped, usable):
    other = []
    target_set = set(targets)
    stored_set = set(stored)
    on = set(line_cells(line))
    for cell in CELLS:
        fate = fates[cell]
        if cell in on and cell in stored_set:
            if cell in target_set and fate == "NOT ERASED":
                continue
            if fate != "ERASED":
                other.append("(%d,%d) %s" % (cell[0], cell[1], fate))
        elif cell in on and fate != "EMPTY":
            other.append("(%d,%d) %s" % (cell[0], cell[1], fate))
        elif cell not in on and fate != "KEPT":
            other.append("(%d,%d) %s" % (cell[0], cell[1], fate))
    if stray:
        other.append("stray %s" % (stray,))
    if index != 0:
        other.append("index %s" % index)
    if zero != 1:
        other.append("zero %s" % zero)
    if capped:
        other.append("cap")
    if not usable:
        other.append("chi")
    return len(other) == 0, other


def k_bad(probe):
    bad = []
    if probe["failed"]:
        bad.append("start")
        return bad
    for cell, fate in probe["fates"].items():
        if cell not in set(line_cells(probe["line"])):
            if fate != "KEPT":
                bad.append("off (%d,%d)" % cell)
        elif cell not in set(probe["stored"]) and fate == "WRITTEN":
            bad.append("written (%d,%d)" % cell)
    if probe["stray"]:
        bad.append("stray")
    if probe["index"] != 0 or probe["zero"] != 1:
        bad.append("spectrum")
    if probe["capped"]:
        bad.append("cap")
    if not probe["usable"]:
        bad.append("chi")
    return bad


def fate_word(p, cell):
    word = p["fates"][cell]
    kind = p.get("whole", {}).get(cell)
    if kind:
        return "%s %s" % (word, kind)
    return word


def emit_probe(p):
    status = "START-FAILED" if p["failed"] else ("held" if p["held"] else "slipped")
    call = p["call"] or "-"
    agree = "-"
    if p["call"] and not p["failed"]:
        agree = "yes" if p["target_fate"] == p["call"] else "no"
    emit("PROBE %s %s level %.6f %s call %s agree %s pass %s other %s stray %s index %s zero %s E %s buf %s" % (
        p["name"], p["tag"], p["level"], status, call, agree, p["passed"],
        ",".join(p["other"]) or "none", p["stray"] or "none", p["index"], p["zero"],
        "-" if p["E"] is None else "%.12f" % p["E"], p["buf"] or "-"))
    if p["fates"]:
        emit("FATES %s %s" % (p["name"], " ".join("(%d,%d)=%s" % (c[0], c[1], fate_word(p, c)) for c in CELLS)))
    else:
        emit("FATES %s none" % p["name"])
    emit("CROSS %s %s" % (p["name"], p["cross"]))
    if p.get("overshoot") and p.get("release"):
        rel, rung, pass_name = p["release"]
        emit("RELEASE %s %.6f rung %s pass %s" % (p["name"], rel, rung, pass_name))


def guard_probe(name, line, targets, level):
    bonds = drive_bonds(line)
    emit("DRIVE %s %s %s" % (name, line, " ".join("%d %+d" % (b, s) for b, s in bonds)))
    require(tuple(bonds) == GEOM[line], "letter1 drive %s" % name)
    tau = np.full(NB, TAU0)
    want = []
    for cell in targets:
        bond = slip(line, cell)
        tau[bond] = float(level)
        want.append(bond)
    want = sorted(set(want))
    raised = [(i, float(tau[i])) for i in range(NB) if float(tau[i]) != TAU0]
    expect = [(b, float(level)) for b in want] if float(level) != TAU0 else []
    assigned = all(float(tau[b]) == float(level) for b in want)
    emit("RAISED %s %s" % (name, " ".join("%d %.6f" % (i, v) for i, v in raised) or "none"))
    require(assigned and raised == expect and len(want) == len(tuple(targets)), "letter1 raised %s" % name)
    return tau


def note_release(value, rung, pass_name, name):
    cur = STATE["max_release"]
    if cur is None or value > cur[0]:
        STATE["max_release"] = (value, rung, pass_name, name)


def drive_overshoot(start, setting, line, name):
    bonds = drive_bonds(line)
    ph = start.copy()
    events = []
    net = np.zeros(NB, dtype=int)
    usable = True
    crossed = False
    best = None
    for t, pass_name, k in overshoot_steps():
        amp = L.A0.copy()
        if t is not None:
            for bond, sign in bonds:
                amp[bond] += sign * t
        e0 = float(L.energy(ph, amp, setting))
        q, lab, capped, ok = do_relax(ph, amp, setting)
        if capped or q is None:
            return None, net, " | ".join(events) or "none", True, usable, crossed, best
        e1 = float(L.energy(q, amp, setting))
        rel = e0 - e1
        rung = pass_name if k is None else "2pi+%d/10" % k
        if best is None or rel > best[0]:
            best = (rel, rung, pass_name)
        note_release(rel, rung, pass_name, name)
        if not ok:
            usable = False
        if lab.any():
            crossed = True
            label = rung if k is None else "%s %s" % (rung, pass_name)
            events.append("%s: %s" % (label, L.fmt(L.as_dict(lab))))
        net = net + lab
        ph = q
    return ph, net, " | ".join(events) or "none", False, usable, crossed, best


def run_probe(name, tag, pattern, line, targets, level, call, overshoot=False, scope="one"):
    cap_check(name)
    tau = guard_probe(name, line, targets, level)
    setting = make_setting("%s %.5f" % (name, level), tau)
    q, rec = settle(pattern["ph"], setting)
    base = {
        "name": name, "tag": tag, "line": line, "level": float(level), "call": call,
        "targets": tuple(targets), "stored": pattern["cells"], "failed": False,
        "held": None, "target_fate": None, "fates": {}, "passed": False, "other": [],
        "stray": (), "index": None, "zero": None, "E": None, "cross": "not turned",
        "buf": None, "labels": None, "set": None, "usable": False, "capped": True,
        "start_set": rec["set"], "start_index": rec["index"], "start_zero": rec["zero"],
        "scope": scope, "overshoot": overshoot, "whole": {}, "release": None,
    }
    if not formed(rec, pattern["expect"]):
        base["failed"] = True
        base["capped"] = rec["capped"]
        emit_probe(base)
        STATE["probes"].append(base)
        return base
    ph, net, cross, capped, usable = turn(q, setting, line)
    if capped or ph is None:
        base.update({"capped": True, "usable": False, "cross": cross, "failed": True})
        emit_probe(base)
        STATE["probes"].append(base)
        return base
    if overshoot:
        ph2, net2, cross2, capped2, usable2, _crossed, best = drive_overshoot(ph, setting, line, name)
        if capped2 or ph2 is None:
            base.update({"capped": True, "usable": False, "cross": cross2, "failed": True, "release": best})
            emit_probe(base)
            STATE["probes"].append(base)
            return base
        ph = ph2
        net = net + net2
        cross = cross + " || " + cross2
        usable = usable and usable2
        base["release"] = best
    index, zero, _ev = L.index_zero(ph, setting)
    end = tuple(int(x) for x in L.dset(ph))
    fates, stray = fates_of(line, pattern["cells"], pattern["expect"], end)
    held_cells = [c for c in targets if fates[c] == "NOT ERASED"]
    whole = {}
    if overshoot:
        end_set = set(end)
        for cell in targets:
            if fates[cell] == "NOT ERASED":
                faces = face_set(cell)
                whole[cell] = "WHOLE" if (faces & end_set) == faces else "PARTIAL"
    passed, other = pass_rule(line, pattern["cells"], targets, fates, stray, int(index), int(zero), False, usable)
    base.update({
        "failed": False, "held": bool(held_cells), "fates": fates, "passed": passed,
        "other": other, "stray": stray, "index": int(index), "zero": int(zero),
        "E": float(L.energy(ph, L.A0, setting)), "cross": cross, "buf": phase_buf(ph),
        "labels": labels_of(net), "set": end, "usable": usable, "capped": False,
        "target_fate": fates[targets[0]] if len(targets) == 1 else None,
        "whole": whole,
    })
    emit_probe(base)
    STATE["probes"].append(base)
    return base


def bisect(name, pattern, line, targets, bracket, scored, overshoot=False, scope="one"):
    probes = list(scored)
    seen = {p["level"]: p for p in scored}

    def one(level):
        if level in seen:
            emit("REUSE %s level %.6f" % (name, level))
            return seen[level]
        p = run_probe(name, "bisect", pattern, line, targets, level, None, overshoot=overshoot, scope=scope)
        seen[level] = p
        probes.append(p)
        return p

    def fresh(level):
        p = run_probe(name, "bisect", pattern, line, targets, level, None, overshoot=overshoot, scope=scope)
        probes.append(p)
        seen[level] = p
        return p

    lo, hi = float(bracket[0]), float(bracket[1])
    a = one(lo)
    if a["failed"]:
        return {"name": name, "ending": "START-FAILED", "lo": None, "hi": None, "mid": None, "probes": probes, "flags": []}
    b = one(hi)
    if b["failed"]:
        return {"name": name, "ending": "START-FAILED", "lo": None, "hi": None, "mid": None, "probes": probes, "flags": []}
    if not ((not a["held"]) and b["held"]):
        lo, hi = 0.960, 0.998
        a = fresh(lo)
        b = fresh(hi)
        if a["failed"] or b["failed"]:
            ending = "START-FAILED"
        elif (not a["held"]) and (not b["held"]):
            ending = "NO-FLIP-HIGH"
        elif a["held"] and b["held"]:
            ending = "NO-FLIP-LOW"
        elif a["held"] and (not b["held"]):
            ending = "REVERSED"
        else:
            ending = None
        if ending:
            return {"name": name, "ending": ending, "lo": lo, "hi": hi, "mid": None, "probes": probes, "flags": []}
    while hi - lo > 0.0001:
        mid = (lo + hi) / 2.0
        m = one(mid)
        if m["failed"]:
            return {"name": name, "ending": "START-FAILED", "lo": lo, "hi": hi, "mid": None, "probes": probes, "flags": []}
        if m["held"]:
            hi = mid
        else:
            lo = mid
    flags = []
    seen_flags = set()
    for p in probes:
        why = None
        if p["failed"]:
            why = "START-FAILED"
        elif p["level"] <= lo and p["held"]:
            why = "held at or below"
        elif p["level"] >= hi and not p["held"]:
            why = "slipped at or above"
        if why is None:
            continue
        key = (round(p["level"], 10), why)
        if key in seen_flags:
            continue
        seen_flags.add(key)
        flags.append((p["level"], why))
    ending = {"name": name, "ending": "LINE", "lo": lo, "hi": hi, "mid": (lo + hi) / 2.0, "probes": probes, "flags": flags}
    emit("BISECT %s LINE lo %.6f hi %.6f mid %.6f flags %d" % (name, lo, hi, ending["mid"], len(flags)))
    for level, why in flags:
        emit("NON-MONOTONE %s level %.6f %s" % (name, level, why))
    return ending


def emit_end(ed):
    if ed["ending"] != "LINE":
        emit("BISECT %s %s" % (ed["name"], ed["ending"]))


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


def code_check():
    errs = model_errors()
    for err in errs:
        emit("MODEL %s" % err)
    require(not errs, "model")
    emit("MODEL PASS vectors 6 projections 20 sweeps %d" % len(SWEEPS))


def settings_check(ground):
    iso = L.Setting("iso tau 0.96", J=np.ones(NB), tau=np.full(NB, TAU0))
    ref = L.setting("tau", 0.96, "all")
    for field in ("J", "w", "tau", "beta"):
        require(np.array_equal(getattr(iso, field), getattr(ref, field)), "iso " + field)
    q, rec = settle(ground, iso)
    require(q is not None and abs(rec["E"] - GROUND_E) <= 1e-9 and rec["set"] == (), "iso ground")
    emit("SETTINGS iso PASS E %.12f" % rec["E"])
    gval = g_of()
    STATE["g096"] = gval
    require(abs(gval - EXPECT_G) <= 1e-9, "g")
    emit("G096 %.16f" % gval)
    clean = make_setting("clean", np.full(NB, TAU0))
    require(clean.J[18] == 1 and clean.J[20] == 1 and clean.J[21] == RATIO and clean.J[285] == RATIO, "clean J")
    emit("J bonds 18 %.3f 20 %.3f 21 %.3f 285 %.3f" % (clean.J[18], clean.J[20], clean.J[21], clean.J[285]))
    return clean


def build_bases(parked, ground, setting):
    p3, _rp = settle(parked, setting)
    require(p3 is not None, "P3")
    g, rec_g = settle(ground, setting)
    require(formed(rec_g, ()), "G form")
    emit("BASE G E %.12f buf %s" % (rec_g["E"], rec_g["buf"]))
    at = L.A0.copy()
    at[16] = L.A0[16] + np.pi
    xt, lab_t, cap_t, _ok = do_relax(p3, at, setting)
    require(not cap_t and xt is not None, "X tilt")
    x, rec_x = settle(xt, setting)
    require(x is not None, "X")
    emit("BASE X tilt %s labels %s E %.12f" % (labels_of(lab_t), rec_x["labels"], rec_x["E"]))
    return g, x


def get_pattern(name, setting, g, x, cache):
    line, crossing, empty, full = spec_of(name)
    if name in cache:
        return cache[name]
    cells = stored_cells(line, crossing, empty, full)
    key = cells
    # The cache keeps the settled phase by stored cells. A later name copies
    # that phase and keeps the line from its own table row.
    if key in cache:
        src = cache[key]
        built = {
            "name": name, "line": line, "cells": src["cells"], "ph": src["ph"],
            "expect": src["expect"], "rec": src["rec"],
        }
        cache[name] = built
        emit("PATTERN %s borrowed line %s" % (name, line))
        return built
    acc = build_sum(cells, g, x)
    ph, rec = settle(acc, setting)
    require(ph is not None and formed(rec, face_union(cells)), "pattern %s" % name)
    built = {"name": name, "line": line, "cells": cells, "ph": ph, "expect": face_union(cells), "rec": rec}
    cache[key] = built
    cache[name] = built
    emit("PATTERN %s cells %s E %.12f buf %s" % (name, " ".join("(%d,%d)" % c for c in cells), rec["E"], rec["buf"]))
    return built


def emit_drive(name, line):
    bonds = drive_bonds(line)
    emit("DRIVE %s %s %s" % (name, line, " ".join("%d %+d" % (b, s) for b, s in bonds)))
    return bonds


def run_anchor(row, setting, g, x, cache):
    name, start_e, end_e, lab_key, sb, eb = row
    cap_check("anchor " + name)
    line = spec_of(name)[0]
    built = get_pattern(name, setting, g, x, cache)
    require(built["line"] == line, "anchor line %s" % name)
    bonds = emit_drive(name, line)
    require(tuple(bonds) == GEOM[line], "letter0 drive %s" % name)
    require(abs(built["rec"]["E"] - start_e) <= 1e-9, "anchor start %s" % name)
    same_s = built["rec"]["buf"].startswith(sb)
    emit("ANCHOR START %s E %.12f buf %s desk %s %s" % (name, built["rec"]["E"], built["rec"]["buf"], sb, "same" if same_s else "differs"))
    ph, net, cross, capped, usable = turn(built["ph"], setting, line)
    require(not capped and ph is not None, "anchor turn %s" % name)
    index, zero, _ev = L.index_zero(ph, setting)
    end = tuple(int(v) for v in L.dset(ph))
    fates, stray = fates_of(line, built["cells"], built["expect"], end)
    passed, other = pass_rule(line, built["cells"], (), fates, stray, int(index), int(zero), False, usable)
    energy = float(L.energy(ph, L.A0, setting))
    labels = labels_of(net)
    buf = phase_buf(ph)
    require(passed, "anchor pass %s %s" % (name, other))
    require(abs(energy - end_e) <= 1e-9, "anchor end %s" % name)
    require(labels == LAB[lab_key], "anchor labels %s %s" % (name, labels))
    same_e = buf.startswith(eb)
    emit("ANCHOR END %s E %.12f labels %s buf %s desk %s %s" % (name, energy, labels, buf, eb, "same" if same_e else "differs"))
    emit("ANCHOR CROSS %s %s" % (name, cross))
    STATE["anchor_end"][name] = {"ph": ph.copy(), "E": energy, "set": end, "line": line, "table_E": end_e}
    return built


def run_over_anchor(name, setting):
    cap_check("overshoot anchor " + name)
    saved = STATE["anchor_end"][name]
    line = saved["line"]
    bonds = emit_drive("over " + name, line)
    require(tuple(bonds) == GEOM[line], "letter0 drive over %s" % name)
    ph, _net, cross, capped, _usable, crossed, best = drive_overshoot(saved["ph"], setting, line, "anchor " + name)
    require(not capped and ph is not None, "overshoot turn %s" % name)
    require(not crossed, "overshoot cross %s" % name)
    index, zero, _ev = L.index_zero(ph, setting)
    end = tuple(int(v) for v in L.dset(ph))
    energy = float(L.energy(ph, L.A0, setting))
    require(end == saved["set"], "overshoot set %s" % name)
    require(int(index) == 0 and int(zero) == 1, "overshoot spectrum %s" % name)
    require(abs(energy - saved["table_E"]) <= 1e-9, "overshoot end %s" % name)
    if best is None:
        emit("ANCHOR RELEASE %s none" % name)
    else:
        emit("ANCHOR RELEASE %s %.6f rung %s pass %s E %.12f" % (name, best[0], best[1], best[2], energy))
    emit("ANCHOR OVER %s cross %s" % (name, cross))


def scored_pair(name, pattern, line, target, text, delta=0.0004, overshoot=False, scope="one"):
    proj = float(text)
    low = run_probe(name, "scored-low", pattern, line, (target,), proj - delta, "ERASED", overshoot=overshoot, scope=scope)
    high = run_probe(name, "scored-high", pattern, line, (target,), proj + delta, "NOT ERASED", overshoot=overshoot, scope=scope)
    return low, high


def called_ok(p):
    return (not p["failed"]) and p["target_fate"] == p["call"]


def rank_of(ed):
    if ed["ending"] == "LINE":
        return (1, ed["mid"])
    if ed["ending"] == "NO-FLIP-HIGH":
        return (2, None)
    if ed["ending"] == "NO-FLIP-LOW":
        return (0, None)
    return None


def compare(a, b):
    ra, rb = rank_of(a), rank_of(b)
    if ra is None or rb is None:
        return "na"
    if ra[0] != rb[0]:
        return "below" if ra[0] < rb[0] else "above"
    if ra[0] != 1:
        return "tie"
    if ra[1] == rb[1]:
        return "tie"
    return "below" if ra[1] < rb[1] else "above"


def below_number(ed, num):
    if ed["ending"] == "LINE":
        return ed["mid"] < num
    if ed["ending"] == "NO-FLIP-LOW":
        return True
    if ed["ending"] == "NO-FLIP-HIGH":
        return False
    return None


def above_number(ed, num):
    if ed["ending"] == "NO-FLIP-HIGH":
        return True
    if ed["ending"] == "LINE":
        return ed["mid"] > num
    if ed["ending"] == "NO-FLIP-LOW":
        return False
    return None


def fmt_end(ed):
    if ed["ending"] == "LINE":
        return "LINE %.6f" % ed["mid"]
    return ed["ending"]


def one_end(src):
    if src == "R-low":
        return STATE.get("rlow")
    item = STATE["items"].get(src)
    if not item:
        return None
    return item.get("end")


def band_status(ends, floor):
    hard = False
    soft = False
    bits = []
    for ed in ends:
        if ed["ending"] == "LINE" and ed["mid"] < floor:
            hard = True
            bits.append("%s %.6f" % (ed["name"], ed["mid"]))
        elif ed["ending"] == "NO-FLIP-LOW":
            hard = True
            bits.append(ed["name"])
        elif ed["ending"] in ("REVERSED", "START-FAILED"):
            soft = True
            bits.append("%s %s" % (ed["name"], ed["ending"]))
    if hard:
        return "miss", " ".join(bits) or "none"
    if soft:
        return "na", " ".join(bits) or "none"
    return "hold", " ".join(bits) or "none"


def t_bad(probe):
    bad = list(k_bad(probe))
    for cell, kind in probe.get("whole", {}).items():
        if kind == "PARTIAL":
            bad.append("partial (%d,%d)" % cell)
    return bad


def lowest_of(ends):
    ranked = []
    for ed in ends:
        if ed is None:
            continue
        rank = rank_of(ed)
        if rank is None:
            continue
        second = -1.0 if rank[1] is None else rank[1]
        ranked.append((rank[0], second, ed))
    if not ranked:
        return "none"
    ranked.sort(key=lambda row: (row[0], row[1]))
    best = ranked[0]
    ties = [row for row in ranked if (row[0], row[1]) == (best[0], best[1])]
    if len(ties) > 1:
        return "TIE " + " ".join(row[2]["name"] for row in ties)
    return "%s %s" % (best[2]["name"], fmt_end(best[2]))


def score_over():
    lines = []
    over_items = STATE["over_items"]
    over_sweeps = STATE["over_sweeps"]
    sweeps = STATE["sweeps"]
    n_bad = []
    n_ready = True
    for oc_name, _src, _target in OVER_SINGLES:
        rec = over_items.get(oc_name)
        if not rec or len(rec.get("scored", ())) != 2:
            n_ready = False
            n_bad.append("%s missing" % oc_name)
            continue
        for probe in rec["scored"]:
            if not called_ok(probe):
                n_bad.append("%s %s" % (oc_name, probe["tag"]))
    if n_ready:
        lines.append("N %s %s" % ("hold" if not n_bad else "miss", " ".join(n_bad) or "none"))
    else:
        lines.append("N na %s" % (" ".join(n_bad) or "missing"))

    o_diffs = []
    q_diffs = []
    unread = []
    for oc_name, src, _target in OVER_SINGLES:
        kind = line_kind(spec_of(src)[0])
        os_name = "OS-col" if kind == "col" else "OS-row"
        one = one_end(src)
        over = over_items.get(oc_name, {}).get("end") if oc_name in over_items else None
        os_ed = over_sweeps.get(os_name)
        if one is None or over is None or os_ed is None:
            unread.append("%s missing" % oc_name)
            continue
        if os_ed["ending"] != "LINE" or one["ending"] != "LINE" or over["ending"] != "LINE":
            unread.append("%s not LINE" % oc_name)
            continue
        one_shift = one["mid"] - BASE_SWEEP[kind]
        over_shift = over["mid"] - os_ed["mid"]
        o_diffs.append((oc_name, over_shift - one_shift))
        q_diffs.append((oc_name, over_shift - R_USED[kind] * one_shift))
    def shift_line(letter, diffs):
        shown = " ".join("%s %+.6f" % pair for pair in diffs)
        if unread:
            shown = (shown + " unread " + " ".join(unread)).strip()
        if len(diffs) < 8:
            return "%s na %s" % (letter, shown or "none")
        bad = [name for name, diff in diffs if abs(diff) > 0.0010]
        return "%s %s %s" % (letter, "hold" if not bad else "miss", shown or "none")

    lines.append(shift_line("O", o_diffs))
    pair_names = (("OT-none", "T-none"), ("OT-C3", "T-C3"), ("OT-C2", "T-C2"))
    eight = [over_sweeps.get(name) for name, _one in pair_names]
    eight.append(over_sweeps.get("OT-full"))
    eight.extend(sweeps.get(name) for _over, name in pair_names)
    eight.append(sweeps.get("T-full"))
    if any(ed is None or ed["ending"] != "LINE" for ed in eight):
        bits = ["missing" if ed is None else "%s %s" % (ed["name"], ed["ending"]) for ed in eight]
        lines.append("P na %s" % " ".join(bits))
    else:
        ot_full = over_sweeps["OT-full"]["mid"]
        t_full = sweeps["T-full"]["mid"]
        shown = []
        bad = False
        for oname, tname in pair_names:
            diff = (over_sweeps[oname]["mid"] - ot_full) - (sweeps[tname]["mid"] - t_full)
            shown.append("%s %+.6f" % (oname, diff))
            if abs(diff) > 0.0015:
                bad = True
        lines.append("P %s %s" % ("miss" if bad else "hold", " ".join(shown)))
    lines.append(shift_line("Q", q_diffs))

    r_ends = [over_sweeps.get(name) for name in ("OT-full", "OP-full", "OS-col")]
    if any(ed is None for ed in r_ends):
        lines.append("R na missing")
    else:
        left = compare(r_ends[0], r_ends[1])
        right = compare(r_ends[1], r_ends[2])
        if left in ("na", "tie") or right in ("na", "tie"):
            lines.append("R na %s %s" % (left, right))
        elif left == "below" and right == "below":
            lines.append("R hold %s %s" % (left, right))
        else:
            lines.append("R miss %s %s" % (left, right))

    os_row = over_sweeps.get("OS-row")
    orp = over_sweeps.get("ORP-full")
    if os_row is None or orp is None:
        lines.append("S na missing")
    elif os_row["ending"] != "LINE" or orp["ending"] in ("REVERSED", "START-FAILED"):
        lines.append("S na %s %s" % (fmt_end(os_row), fmt_end(orp)))
    elif orp["ending"] == "NO-FLIP-HIGH" or (orp["ending"] == "LINE" and orp["mid"] > os_row["mid"] + 0.0005):
        gap = ""
        if orp["ending"] == "LINE":
            gap = " gap %+.6f" % (orp["mid"] - os_row["mid"])
        lines.append("S hold %s%s" % (fmt_end(orp), gap))
    else:
        lines.append("S miss %s vs %s" % (fmt_end(orp), fmt_end(os_row)))

    t_list = []
    saw_over = False
    for probe in STATE["probes"]:
        if probe.get("scope") != "over" or probe.get("tag") == "replay":
            continue
        saw_over = True
        bad = t_bad(probe)
        if bad:
            t_list.append("%s %s %s" % (probe["name"], probe["tag"], ",".join(bad)))
    if not saw_over:
        lines.append("T na none")
    else:
        lines.append("T %s %s" % ("hold" if not t_list else "miss", " ".join(t_list) or "none"))

    u_ends = []
    u_missing = False
    for name, _pat, _line, _targets, _bracket in OVER_SWEEPS:
        ed = over_sweeps.get(name)
        if ed is None:
            u_missing = True
        else:
            u_ends.append(ed)
    for oc_name, _src, _target in OVER_SINGLES:
        rec = over_items.get(oc_name)
        if not rec or not rec.get("end"):
            u_missing = True
        else:
            u_ends.append(rec["end"])
    if u_missing:
        status, note = band_status(u_ends, 0.978) if u_ends else ("na", "none")
        if status == "miss":
            lines.append("U miss %s missing" % note)
        else:
            lines.append("U na missing %s" % note)
    else:
        status, note = band_status(u_ends, 0.978)
        lines.append("U %s %s" % (status, note))

    v_na = False
    v_miss = False
    v_bits = []
    v_ready = True
    for name, desk in (("OS-col", 0.99122), ("OS-row", 0.99509), ("OT-full", 0.98572)):
        ed = over_sweeps.get(name)
        if ed is None:
            v_ready = False
            v_bits.append("%s missing" % name)
            continue
        if ed["ending"] in ("REVERSED", "START-FAILED"):
            v_na = True
            v_bits.append("%s %s" % (name, ed["ending"]))
        elif ed["ending"] != "LINE" or abs(ed["mid"] - desk) > 0.0003:
            v_miss = True
            v_bits.append("%s %s" % (name, fmt_end(ed)))
        else:
            v_bits.append("%s diff %+.6f" % (name, ed["mid"] - desk))
    if (not v_ready) or v_na:
        lines.append("V na %s" % " ".join(v_bits))
    elif v_miss:
        lines.append("V miss %s" % " ".join(v_bits))
    else:
        lines.append("V hold %s" % " ".join(v_bits))
    return lines


def score_reports():
    lines = []
    items = STATE["items"]
    sweeps = STATE["sweeps"]
    over_items = STATE["over_items"]
    over_sweeps = STATE["over_sweeps"]
    one_singles = [items[row[0]]["end"] for row in ITEMS if row[0] in items]
    one_joints = [sweeps[row[0]] for row in SWEEPS if row[0] in sweeps]
    over_singles = []
    for oc_name, _src, _target in OVER_SINGLES:
        rec = over_items.get(oc_name)
        if rec and rec.get("end"):
            over_singles.append(rec["end"])
    for name in ("OS-col", "OS-row"):
        if name in over_sweeps:
            over_singles.append(over_sweeps[name])
    joint_names = ("OT-full", "OP-full", "ORP-full", "OT-none", "OT-C3", "OT-C2")
    over_joints = [over_sweeps[name] for name in joint_names if name in over_sweeps]
    lines.append("LOW one-turn single %s" % lowest_of(one_singles))
    lines.append("LOW one-turn joint %s" % lowest_of(one_joints))
    lines.append("LOW overshoot single %s" % lowest_of(over_singles))
    lines.append("LOW overshoot joint %s" % lowest_of(over_joints))
    for name, desk in DESK_REPEAT.items():
        ed = STATE.get("rlow") if name == "R-low" else sweeps.get(name)
        got = "missing" if ed is None else fmt_end(ed)
        lines.append("REPEAT %s desk %.5f this %s" % (name, desk, got))
    for oc_name, _src, _target in OVER_SINGLES:
        rec = over_items.get(oc_name)
        if not rec:
            lines.append("OVER %s missing" % oc_name)
            continue
        calls = " ".join(
            "%s %s" % (probe["tag"], "FAIL" if not called_ok(probe) else probe["target_fate"])
            for probe in rec["scored"])
        extra = ""
        if rec["end"]["ending"] == "LINE":
            extra = " over %+.6f comp %+.6f" % (
                rec["end"]["mid"] - float(rec["proj"]), rec["end"]["mid"] - float(rec["comp"]))
        lines.append("OVER %s proj %s comp %s scored %s end %s%s" % (
            oc_name, rec["proj"], rec["comp"], calls, fmt_end(rec["end"]), extra))
    for name, desk in DESK_V.items():
        ed = over_sweeps.get(name)
        if ed is None:
            lines.append("DESK %s missing %.5f" % (name, desk))
        elif ed["ending"] == "LINE":
            lines.append("DESK %s %s desk %.5f diff %+.6f" % (name, fmt_end(ed), desk, ed["mid"] - desk))
        else:
            lines.append("DESK %s %s desk %.5f" % (name, fmt_end(ed), desk))
    grid = (("OS-col", None, 0.98130), ("OP-full", "P-full", 0.97586), ("OT-full", "T-full", 0.96919))
    for oname, one_name, desk in grid:
        oed = over_sweeps.get(oname)
        otxt = "missing" if oed is None else fmt_end(oed)
        if one_name is None:
            lines.append("GRID %s over %s one-turn desk %.5f" % (oname, otxt, desk))
            continue
        one = sweeps.get(one_name)
        ttxt = "missing" if one is None else fmt_end(one)
        lines.append("GRID %s over %s one-turn %s desk %.5f" % (oname, otxt, ttxt, desk))
    for oc_name, src, _target in OVER_SINGLES:
        kind = line_kind(spec_of(src)[0])
        one = one_end(src)
        over = over_items.get(oc_name, {}).get("end") if oc_name in over_items else None
        os_ed = over_sweeps.get("OS-col" if kind == "col" else "OS-row")
        ready = (
            one is not None and over is not None and os_ed is not None
            and one["ending"] == "LINE" and over["ending"] == "LINE" and os_ed["ending"] == "LINE")
        if not ready:
            lines.append("SHIFT %s unread" % oc_name)
            continue
        lines.append("SHIFT %s one %+.6f over %+.6f" % (
            oc_name, one["mid"] - BASE_SWEEP[kind], over["mid"] - os_ed["mid"]))
    for oname, tname in (("OT-none", "T-none"), ("OT-C3", "T-C3"), ("OT-C2", "T-C2")):
        ends = (over_sweeps.get(oname), sweeps.get(tname), sweeps.get("T-full"), over_sweeps.get("OT-full"))
        if any(ed is None or ed["ending"] != "LINE" for ed in ends):
            lines.append("TRIPLE %s unread r %s" % (oname, R_TRIP))
            continue
        one_shift = ends[1]["mid"] - ends[2]["mid"]
        over_shift = ends[0]["mid"] - ends[3]["mid"]
        lines.append("TRIPLE %s one %+.6f over %+.6f comp %+.6f r %s" % (
            oname, one_shift, over_shift, float(R_TRIP) * one_shift, R_TRIP))
    partials = []
    for probe in STATE["probes"]:
        for cell, kind in probe.get("whole", {}).items():
            if kind == "PARTIAL":
                partials.append("%s %s (%d,%d)" % (probe["name"], probe["tag"], cell[0], cell[1]))
    lines.append("PARTIAL %s" % (" ".join(partials) or "none"))
    rel = STATE["max_release"]
    if rel is None:
        lines.append("RELEASE none")
    else:
        lines.append("RELEASE max %.6f rung %s pass %s name %s" % rel)
    return lines


def score_lines():
    items = STATE["items"]
    sweeps = STATE["sweeps"]
    lines = []
    def hold_from(ok):
        if ok is None:
            return "na"
        return "hold" if ok else "miss"

    a_bad = []
    for name, _line, _c, _e, _f, _exp in ITEMS:
        for p in items[name]["scored"]:
            if not called_ok(p):
                a_bad.append("%s %s" % (name, p["tag"]))
    b_bad = [s for s in a_bad if s.split()[0] in COLUMN_ITEMS]
    c_bad = [s for s in a_bad if s.split()[0] in ROW_ITEMS]
    lines.append("A %s %s" % (hold_from(not a_bad), " ".join(a_bad) or "none"))
    lines.append("B %s %s" % (hold_from(not b_bad), " ".join(b_bad) or "none"))
    lines.append("C %s %s" % (hold_from(not c_bad), " ".join(c_bad) or "none"))

    d_na = False
    d_bad = []
    c2 = items["C2"]["end"]
    rel = below_number(c2, 0.97989)
    if rel is None:
        d_na = True
    elif not rel:
        d_bad.append("C2 not below 0.97989")
    for name, _line, _c, _e, _f, _exp in ITEMS:
        if name in ("C2", "C9"):
            continue
        cmp_ = compare(c2, items[name]["end"])
        if cmp_ == "na" or cmp_ == "tie":
            d_na = True
            d_bad.append("%s %s" % (name, cmp_))
        elif cmp_ != "below":
            d_bad.append(name)
    lines.append("D %s %s" % ("na" if d_na else hold_from(not d_bad), " ".join(d_bad) or "none"))

    wrote = []
    for p in items["C8"]["end"]["probes"]:
        if (not p["failed"]) and p["fates"].get((6, 4)) == "WRITTEN":
            wrote.append(p["tag"])
    e_ends = (items["C8"]["end"], items["C1"]["end"])
    if wrote:
        e_st, e_note = "miss", "written " + " ".join(wrote)
    elif any(ed["ending"] != "LINE" for ed in e_ends):
        e_st, e_note = "na", " ".join(fmt_end(ed) for ed in e_ends)
    else:
        gap = abs(e_ends[0]["mid"] - e_ends[1]["mid"])
        e_st, e_note = hold_from(gap <= 0.0002), "%.6f" % gap
    lines.append("E %s %s" % (e_st, e_note))

    four = [items[n]["end"] for n in ("C9", "C2", "R6", "R4")]
    if any(ed["ending"] != "LINE" for ed in four):
        f_st, f_note = "na", " ".join(fmt_end(ed) for ed in four)
    else:
        g1 = abs(four[0]["mid"] - four[1]["mid"])
        g2 = abs(four[2]["mid"] - four[3]["mid"])
        f_st, f_note = hold_from(g1 <= 0.0002 and g2 <= 0.0002), "%.6f %.6f" % (g1, g2)
    lines.append("F %s %s" % (f_st, f_note))

    for letter, left, right in (("G", "T-C3", "T-full"), ("H", "T-C2", "T-full"), ("I", "P-C3", "P-full"), ("M", "P-W", "P-C3")):
        cmp_ = compare(sweeps[left], sweeps[right])
        if cmp_ == "na" or cmp_ == "tie":
            st = "na"
        else:
            st = hold_from(cmp_ == "below")
        lines.append("%s %s %s %s vs %s" % (letter, st, cmp_, fmt_end(sweeps[left]), fmt_end(sweeps[right])))

    jrel = above_number(sweeps["RP-full"], 0.98389)
    if jrel is None:
        j_st = "na"
    else:
        j_st = hold_from(jrel)
    if sweeps["RP-full"]["ending"] == "LINE":
        gap = sweeps["RP-full"]["mid"] - 0.98339
        j_note = "gap %+.6f" % gap
    else:
        j_note = fmt_end(sweeps["RP-full"])
    lines.append("J %s %s" % (j_st, j_note))

    k_list = []
    for p in STATE["probes"]:
        if p.get("tag") == "replay" or p.get("scope", "one") != "one":
            continue
        bad = k_bad(p)
        if bad:
            k_list.append("%s %s %s" % (p["name"], p["tag"], ",".join(bad)))
    lines.append("K %s %s" % (hold_from(not k_list), " ".join(k_list) or "none"))

    l_na = False
    l_bad = []
    ends = [items[n]["end"] for n, *_r in ITEMS] + [STATE["rlow"]] + [sweeps[n] for n, *_r in SWEEPS]
    for ed in ends:
        if ed["ending"] == "LINE" and ed["mid"] < 0.965:
            l_bad.append("%s %.6f" % (ed["name"], ed["mid"]))
        elif ed["ending"] == "NO-FLIP-LOW":
            l_bad.append(ed["name"])
        elif ed["ending"] in ("REVERSED", "START-FAILED"):
            l_na = True
            l_bad.append(ed["name"] + " " + ed["ending"])
    lines.append("L %s %s" % ("na" if l_na and not any("0." in s or s.endswith("LOW") for s in l_bad) else ("na" if l_na and not l_bad else hold_from(not l_bad) if not l_na else ("miss" if any(ed["ending"] in ("LINE", "NO-FLIP-LOW") and ((ed["ending"] == "NO-FLIP-LOW") or ed["mid"] < 0.965) for ed in ends) else "na")), " ".join(l_bad) or "none"))
    # The L line above is hard to read. Rebuild it cleanly.
    lines.pop()
    hard = False
    soft = False
    l_bits = []
    for ed in ends:
        if ed["ending"] == "LINE" and ed["mid"] < 0.965:
            hard = True
            l_bits.append("%s %.6f" % (ed["name"], ed["mid"]))
        elif ed["ending"] == "NO-FLIP-LOW":
            hard = True
            l_bits.append(ed["name"])
        elif ed["ending"] in ("REVERSED", "START-FAILED"):
            soft = True
            l_bits.append("%s %s" % (ed["name"], ed["ending"]))
    if hard:
        l_st = "miss"
    elif soft:
        l_st = "na"
    else:
        l_st = "hold"
    lines.append("L %s %s" % (l_st, " ".join(l_bits) or "none"))
    lines.extend(score_over())

    for name, _line, _c, _e, _f, exp in ITEMS:
        ed = items[name]["end"]
        calls = " ".join("%s %s" % (p["tag"], "FAIL" if not called_ok(p) else p["target_fate"]) for p in items[name]["scored"])
        diff = ""
        if ed["ending"] == "LINE":
            diff = " diff %+.6f" % (ed["mid"] - float(exp))
        lines.append("ITEM %s proj %s scored %s end %s%s flags %d" % (name, exp, calls, fmt_end(ed), diff, len(ed["flags"])))
    lines.append("REPEAT R-low %s" % fmt_end(STATE["rlow"]))
    for name, _p, _line, _t, _b, singles in SWEEPS:
        lines.append("SWEEP %s %s singles %s" % (name, fmt_end(sweeps[name]), " ".join("%s:%s" % (c, v) for c, v in singles)))
    lines.append("RP-FULL %s" % j_note)
    mono = [p for ed in ends if ed["ending"] == "LINE" for p in ed["flags"]]
    lines.append("NON-MONOTONE %d" % len(mono))
    failed = [p for p in STATE["probes"] if p["failed"] and p["tag"] != "replay"]
    lines.append("START-FAILED %d" % len(failed))
    others = [p for p in STATE["probes"] if p["tag"] != "replay" and not p["failed"] and p["other"]]
    lines.append("PASS-OTHER %d" % len(others))
    for p in others:
        lines.append("PASS-OTHER %s %s %s" % (p["name"], p["tag"], ",".join(p["other"])))
    lines.extend(score_reports())
    return lines


def parse_marks(text):
    for line in text.splitlines():
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) == len(PRIORS) and parts and all(p in ("T", "F") for p in parts):
            return dict(zip(PRIORS, parts))
    return None


def write_preamble():
    body = "\n".join([
        "# OUTCOME — pattern_lines",
        "",
        READINGS.rstrip(),
        "",
        "Seal %s" % HASH,
        "Marks %s" % MARKS_HASH,
        "",
    ]) + "\n"
    open(OUTCOME, "wb").write(body.encode("utf-8"))


def named_meanings():
    text = open(LETTER, "r", encoding="utf-8").read()
    start = text.index("## What each answer means")
    stop_at = text.index("## Not this file")
    return text[start:stop_at].rstrip()


def write_outcome(stamp, wall):
    if STATE["items"]:
        try:
            letter3 = score_lines()
        except Exception:
            letter3 = ["SCORE FAIL", traceback.format_exc()]
            STATE["verdict"] = "INCONCLUSIVE"
    else:
        letter3 = []
    if STATE["stop"] or not STATE["replay_ok"] or STATE["cap"]:
        STATE["verdict"] = "INCONCLUSIVE"
    elif STATE["verdict"] is None and letter3:
        STATE["verdict"] = "READ"
    if STATE["verdict"] is None:
        STATE["verdict"] = "INCONCLUSIVE"
    marks = STATE["marks"] or {}
    judged = []
    for line in letter3:
        if len(line) > 1 and line[0] in PRIORS and line[1] == " ":
            letter = line[0]
            status = line.split()[1]
            mark = marks.get(letter, "")
            if status == "na":
                judged.append("PRIOR %s not scorable mark %s" % (letter, mark or "blank"))
            elif mark == "":
                judged.append("PRIOR %s unmarked %s" % (letter, status))
            elif (mark == "T" and status == "hold") or (mark == "F" and status == "miss"):
                judged.append("PRIOR %s mark %s hit %s" % (letter, mark, status))
            else:
                judged.append("PRIOR %s mark %s miss %s" % (letter, mark, status))
    lines = ["# OUTCOME — pattern_lines", "", READINGS.rstrip(), "",
             "Seal %s" % HASH, "Marks %s" % MARKS_HASH, "Verdict %s" % STATE["verdict"],
             "Wall %.3f s" % wall, "ET %s" % stamp, "Relaxations %d" % STATE["runs"]]
    if STATE["stop"]:
        lines.append("Stop %s" % STATE["stop"])
    lines.append("Python %s" % sys.version.split()[0])
    lines.append("NumPy %s" % np.__version__)
    lines.append("Threads %s" % " ".join("%s=%s" % (k, os.environ.get(k)) for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")))
    lines.append("Library %s" % (STATE["library"] or "-"))
    lines.append("Script %s" % (STATE["script"] or "-"))
    lines.append("g %.16f" % (STATE["g096"] or float("nan")))
    lines.append("")
    lines.append("## Letter 3")
    lines.extend(letter3)
    lines.extend(judged)
    for row in STATE["letter2"]:
        lines.append(row)
    lines.append("")
    try:
        lines.append(named_meanings())
    except Exception:
        lines.append("MEANINGS unread")
    lines.append("")
    lines.append("Nothing here is a device result.")
    body = "\n".join(lines) + "\n"
    raw = body.encode("utf-8")
    open(OUTCOME, "wb").write(raw)
    digest = hashlib.sha256(raw).hexdigest()
    n, cr, lf = counts(raw)
    emit("OUTCOME %s bytes %d CR %d LF %d" % (digest, n, cr, lf))


def finish(code):
    global IN_FINISH, SESS
    if IN_FINISH:
        raise SystemExit(code)
    IN_FINISH = True
    wall = time.time() - T0 if T0 else 0.0
    stamp = et_now()
    try:
        write_outcome(stamp, wall)
    except Exception:
        emit("OUTCOME FAIL")
        emit(traceback.format_exc())
    emit("WALL %.3f s" % wall)
    emit("ET %s" % stamp)
    if code == 0 and not STATE["stop"]:
        emit("DONE")
    if SESS is not None:
        SESS.close()
        SESS = None
    if os.path.exists(SESSION):
        digest, raw = sha_path(SESSION)
        n, cr, lf = counts(raw)
        print("SESSION %s bytes %d CR %d LF %d" % (digest, n, cr, lf), flush=True)
    raise SystemExit(code)


def pace(label, mark):
    dt = time.time() - mark
    emit("PACE %s wall %.3f s runs %d" % (label, dt, STATE["runs"]))
    return time.time()


def run():
    global HASH, MARKS_HASH, SESS, T0
    if os.path.exists(OUTCOME) or os.path.exists(SESSION):
        print("REFUSE outcome or session exists", flush=True)
        raise SystemExit(2)
    T0 = time.time()
    digest, raw = sha_path(LETTER)
    n, cr, lf = counts(raw)
    HASH = digest
    print("SEAL %s bytes %d CR %d LF %d" % (digest, n, cr, lf), flush=True)
    digest, raw = sha_path(MARKS)
    n, cr, lf = counts(raw)
    MARKS_HASH = digest
    print("MARKS %s bytes %d CR %d LF %d" % (digest, n, cr, lf), flush=True)
    SESS = open(SESSION, "w", encoding="utf-8", newline="\n")
    emit("SEAL %s" % HASH)
    emit("MARKS %s" % MARKS_HASH)
    require(HASH == EXPECT_LETTER, "letter hash")
    require(MARKS_HASH == EXPECT_MARKS and n == 3546 and cr == 0 and lf == 46, "marks hash")
    write_preamble()
    emit("READINGS written")
    STATE["marks"] = parse_marks(open(MARKS, "r", encoding="utf-8").read())
    require(STATE["marks"] is not None, "marks parse")
    emit("MARK ROW %s" % " ".join("%s=%s" % (k, STATE["marks"][k]) for k in PRIORS))
    got, raw = sha_path(os.path.abspath(__file__))
    STATE["script"] = got
    emit("SCRIPT %s" % got)
    emit("THREADS %s" % " ".join("%s=%s" % (k, os.environ.get(k)) for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")))
    arrays = check_files()
    load_library()
    code_check()
    library_check()
    clean = settings_check(arrays["GROUND_chiralA_H05.npy"])
    g, x = build_bases(arrays["PARKED_3x2_t060.npy"], arrays["GROUND_chiralA_H05.npy"], clean)
    cache = {}
    STATE["patterns_live"] = cache
    mark = time.time()
    for row in ANCHORS:
        run_anchor(row, clean, g, x, cache)
    for name in OVER_ANCHORS:
        run_over_anchor(name, clean)
    mark = pace("anchors", mark)
    emit("LETTER0 PASS")
    for name, line, crossing, empty, full, expect in ITEMS:
        cap_check(name)
        pattern = get_pattern(name, clean, g, x, cache)
        low, high = scored_pair(name, pattern, line, ITEM_TARGET[name], expect)
        ed = bisect(name, pattern, line, (ITEM_TARGET[name],), (float(expect) - 0.006, float(expect) + 0.006), [low, high])
        if ed["ending"] != "LINE":
            emit_end(ed)
        STATE["items"][name] = {"scored": [low, high], "end": ed}
    mark = pace("partA", mark)
    rline, rcross, rempty, rfull = spec_of("R-low")
    rpat = get_pattern("R-low", clean, g, x, cache)
    STATE["rlow"] = bisect("R-low", rpat, "row 0", ((6, 0),), (0.97483, 0.98683), [])
    if STATE["rlow"]["ending"] != "LINE":
        emit_end(STATE["rlow"])
    for name, pattern, line, targets, bracket, _singles in SWEEPS:
        cap_check(name)
        pat = get_pattern(pattern, clean, g, x, cache)
        ed = bisect(name, pat, line, targets, bracket, [])
        if ed["ending"] != "LINE":
            emit_end(ed)
        STATE["sweeps"][name] = ed
    mark = pace("sweeps", mark)
    by_name = {row[0]: row for row in OVER_SWEEPS}
    for name in OVER_FIRST:
        _name, pattern, line, targets, bracket = by_name[name]
        cap_check(name)
        pat = get_pattern(pattern, clean, g, x, cache)
        ed = bisect(name, pat, line, targets, bracket, [], overshoot=True, scope="over")
        if ed["ending"] != "LINE":
            emit_end(ed)
        STATE["over_sweeps"][name] = ed
    for oc_name, src, target in OVER_SINGLES:
        cap_check(oc_name)
        line = spec_of(src)[0]
        kind = line_kind(line)
        proj, comp = over_texts(kind, item_proj(src))
        pat = get_pattern(src, clean, g, x, cache)
        low, high = scored_pair(oc_name, pat, line, target, proj, delta=0.0010, overshoot=True, scope="over")
        if called_ok(low) and called_ok(high):
            bracket = (low["level"], high["level"])
        else:
            level = float(proj)
            bracket = (level - 0.006, min(level + 0.006, 0.998))
        ed = bisect(oc_name, pat, line, (target,), bracket, [low, high], overshoot=True, scope="over")
        if ed["ending"] != "LINE":
            emit_end(ed)
        STATE["over_items"][oc_name] = {"scored": [low, high], "end": ed, "proj": proj, "comp": comp, "src": src}
    for name in OVER_LAST:
        _name, pattern, line, targets, bracket = by_name[name]
        cap_check(name)
        pat = get_pattern(pattern, clean, g, x, cache)
        ed = bisect(name, pat, line, targets, bracket, [], overshoot=True, scope="over")
        if ed["ending"] != "LINE":
            emit_end(ed)
        STATE["over_sweeps"][name] = ed
    mark = pace("partD", mark)
    letter2()
    pace("end", mark)
    finish(0)


def snapshot(p):
    return (p["fates"], p.get("whole"), p["set"], p["labels"], p["cross"])


def replay_one(name, old, level, tag, pattern_name, line, target, do_over):
    fresh = run_probe(
        name, "replay", STATE["patterns_live"][pattern_name], line, (target,), level, old["call"],
        overshoot=do_over, scope="replay")
    same = snapshot(fresh) == snapshot(old)
    buf_same = fresh["buf"] == old["buf"]
    emit("REPLAY %s %s %s buf %s" % (name, tag, "MATCH" if same else "DIFFER", "same" if buf_same else "differs"))
    if not same:
        STATE["replay_ok"] = False
        STATE["letter2"].append("REPLAY %s %s DIFFER" % (name, tag))
    else:
        STATE["letter2"].append("REPLAY %s %s MATCH buf %s" % (name, tag, "same" if buf_same else "differs"))


def letter2():
    emit("LETTER2 BEGIN")
    for name in ("C2", "R4"):
        item = STATE["items"][name]
        line = spec_of(name)[0]
        target = ITEM_TARGET[name]
        for old, tag in ((item["scored"][0], "low"), (item["scored"][1], "high")):
            replay_one(name, old, old["level"], tag, name, line, target, False)
    oc2 = STATE["over_items"]["OC2"]
    for old, tag in ((oc2["scored"][0], "low"), (oc2["scored"][1], "high")):
        replay_one("OC2", old, old["level"], tag, "C2", "column 6", (6, 0), True)
    errs = model_errors()
    if errs:
        STATE["replay_ok"] = False
        for err in errs:
            emit("RECOMPUTE %s" % err)
            STATE["letter2"].append("RECOMPUTE %s" % err)
    else:
        emit("RECOMPUTE MATCH")
        STATE["letter2"].append("RECOMPUTE MATCH")
    emit("LETTER2 %s" % ("PASS" if STATE["replay_ok"] else "DIFFER"))


def selftest():
    if os.path.exists(OUTCOME) or os.path.exists(SESSION):
        print("SELFTEST FAIL outcome or session exists")
        raise SystemExit(1)
    errs = model_errors()
    try:
        rows = score_over()
        if [row[0] for row in rows] != list("NOPQRSTUV"):
            errs.append("prior order %s" % "".join(row[0] for row in rows))
        for row in rows:
            if not (len(row) > 1 and row[0] in PRIORS and row[1] == " "):
                errs.append("prior shape %s" % row[:20])
        for row in score_reports():
            if len(row) > 1 and row[0] in PRIORS and row[1] == " ":
                errs.append("report judged %s" % row[:20])
    except Exception as ex:
        errs.append("score %s" % ex)
    # The real bisect needs the library. Check the halving count only.
    lo, hi = 0.974, 0.986
    n = 0
    while hi - lo > 0.0001:
        mid = (lo + hi) / 2.0
        if mid >= 0.980:
            hi = mid
        else:
            lo = mid
        n += 1
    if not (hi - lo <= 0.0001 and n == 7 and lo < 0.980 <= hi):
        errs.append("halve %d %.6f %.6f" % (n, lo, hi))
    lo, hi = 0.960, 0.980
    n = 0
    while hi - lo > 0.0001:
        mid = (lo + hi) / 2.0
        hi = mid
        n += 1
    if n != 8:
        errs.append("triple halve %d" % n)
    if os.path.exists(OUTCOME) or os.path.exists(SESSION):
        errs.append("selftest wrote")
    print("SELFTEST", "PASS" if not errs else "FAIL", "bad", len(errs))
    for err in errs:
        print(err)
    raise SystemExit(0 if not errs else 1)


if __name__ == "__main__":
    if os.environ.get("PL_MODE") == "selftest":
        selftest()
    try:
        run()
    except SystemExit:
        raise
    except Exception:
        emit("STOP exception")
        emit(traceback.format_exc())
        if T0 is None:
            T0 = time.time()
        finish(1)
