"""triple_backgrounds runner.

New code: the class table and its hash, the dial's k_b and D_x, and Spearman
with average ranks. Reused from the sealed pattern_lines runner where the rule
is the same: thread pin, seal print, shift, relax wrapper, one turn, the
overshoot, the anisotropic Setting, g on 400001 points, buffer hash, the
one-widening bisection, and the unmodified library-check launch.

os sets the four thread counts. TB_MODE selects the selftest so it cannot
collide with PL_MODE. subprocess, time, datetime, sys, and traceback launch
the library check and write the log.
"""
import os

_THREAD_KEYS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")
for _key in _THREAD_KEYS:
    os.environ[_key] = "1"
THREADS = " ".join("%s=%s" % (key, os.environ[key]) for key in _THREAD_KEYS)

import datetime
import hashlib
import math
import subprocess
import sys
import time
import traceback

import numpy as np

_HERE_TEXT = __file__
_SEP = "\\" if "\\" in _HERE_TEXT else "/"
HERE = _HERE_TEXT.rsplit(_SEP, 1)[0]
TAU = r"C:\Users\Georg\wren-local\lab\tau_point"


def join(name):
    return HERE + _SEP + name


def exists(path):
    try:
        handle = open(path, "rb")
    except FileNotFoundError:
        return False
    handle.close()
    return True


LETTER = join("PREDICTION_triple_backgrounds.md")
MARKS = join("MARKS_triple_backgrounds.md")
OUTCOME = join("OUTCOME_triple_backgrounds.md")
SESSION = join("SESSION_triple_backgrounds.md")
EXPECT_LETTER = "3d5538fe34a23bdc826a630c187e606ad997acaaaeb87f384dde7c777d6c0c25"
EXPECT_MARKS = "b101fca74b83eedf5843264eef26ce4b035f919e8620c635fcf52d0425f06ce0"
EXPECT_TABLE = "a70f27e36ecf6fbb2a97edad7f85dda7188c3c15d1168f7f211d9361f4850610"
LETTER_COUNTS = (45341, 0, 529)
MARKS_COUNTS = (2222, 0, 30)
PRIORS = "ABCDEFGHIJK"
EXPECT_G = 1.6666666666648284
GROUND_ISO = -1112.453238188528
GROUND_ANISO = -1011.508626095871
B06_E = -993.742385165063
N = 12
NB = 288
RATIO = 0.817
TAU0 = 0.96
TP = 2 * math.pi
CAP_START = 6 * 3600 - 600
LINE = ((6, 0), (6, 4), (6, 8))
TARGETS = LINE
BG = ((2, 0), (2, 4), (2, 8), (10, 0), (10, 4), (10, 8))
CELLS = tuple(sorted(LINE + BG))
LINE_SET = set(LINE)
BG_SET = set(BG)
LAB = "H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1"
SLIP_OF = {(6, 0): 10, (6, 4): 106, (6, 8): 202}
SLIP_BONDS = (10, 106, 202)
KB_BONDS = (10, 106, 202, 12, 108, 204)
DRIVE = ((12, -1), (108, -1), (204, -1))
B06_SET = (1, 2, 5, 6, 41, 42, 45, 46, 53, 54, 57, 58, 89, 90, 101, 102, 133, 134, 137, 138)
KB_GROUND = {10: 1.741657373, 106: 1.741657373, 202: 1.741657373, 12: 1.741657373, 108: 1.741657373, 204: 1.741657373}
KB_B06 = {10: 1.501697084, 106: 1.466960987, 202: 1.470858523, 12: 1.466960987, 108: 1.501697084, 204: 1.470858523}
MAPS = ("id", "y+4", "y+8", "-y", "4-y", "8-y")
PL_CODES = frozenset(("000000", "111000", "101010", "100011", "000111", "111111"))
FILES = {
    "SHAPE_LIB.py": "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75",
    "SHAPE_LIB_CHECK.py": "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77",
    "PLAIN_FFXY_PROBE.py": "f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a",
    "PARKED_2x2.npy": "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857",
    "drawing_card_v2.py": "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    "OUTCOME_pattern_lines.md": "130b8a71bca8ce2950b71ffd55cc876c87afd84b9695bc2284ff96931e061442",
    "PATTERN_SWEEP.py": "799c32a0c25c4c34dcdfdd8a9cbffd3ee7bdbd16d2818231339215cd29bf946b",
    "TB_REF.py": "cd36a582f65eb30a61937b4d83f7867e03ec9d68bc583ae002d710505b1d1d78",
    "TB_REF.out": "06fab72b441b926170adfb2e304e333f294be41b469b5d92db77d881117a3c80",
    "TB_ANCHORS.py": "4a8bc019b627a089b718c184f3ad1fdfb71d34e69dbcad18fcabe238a0a8544d",
    "TB_ANCHORS.out": "8e11df43698b1637a36b7680045e7f185dbc0a9c084b57b4704404827dc7ca0c",
    "TB_KB.py": "4fa9d05676dc7fa92375569e649b2eb2c0d84301bf3b8eafb732aac1630e37da",
    "TB_KB.out": "c4ffde2b0e1ddadb4fef21a7fb3963bc4a080d895b36654ef4ff0a917bb9e9da",
    "desk_repeat_erase.zip": "27113dc157924cf4b155f73be495023e953b21fe130186793ed8b85413accbdf",
    "desk_dial.zip": "94bcc3c05584bc76a76a00381dbe12ba44c1834beb395e7b4180604f779e0444",
    "desk_followup_overshoot.zip": "cbc5ed0ea52e46d1cade433a20670e79a17161cbe7c925168b81db7a79ec70ed",
    "desk_overshoot20.zip": "b9111f6068b5019312ca52a84d6b7bcc7a72f8a85ffc6553bc351e37f790c837",
    "GROUND_chiralA_H05.npy": "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    "PARKED_3x2_t060.npy": "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d",
}
BUFFERS = {
    "GROUND_chiralA_H05.npy": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "PARKED_3x2_t060.npy": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
MEMBERS = {
    "B01": ("000000",),
    "B02": ("100000", "010000", "001000"),
    "B03": ("000100", "000010", "000001"),
    "B04": ("110000", "101000", "011000"),
    "B05": ("100100", "010010", "001001"),
    "B06": ("100010", "100001", "010100", "010001", "001100", "001010"),
    "B07": ("000110", "000101", "000011"),
    "B08": ("111000",),
    "B09": ("110100", "110010", "101100", "101001", "011010", "011001"),
    "B10": ("110001", "101010", "011100"),
    "B11": ("100110", "100101", "010110", "010011", "001101", "001011"),
    "B12": ("100011", "010101", "001110"),
    "B13": ("000111",),
    "B14": ("111100", "111010", "111001"),
    "B15": ("110110", "101101", "011011"),
    "B16": ("110101", "110011", "101110", "101011", "011110", "011101"),
    "B17": ("100111", "010111", "001111"),
    "B18": ("111110", "111101", "111011"),
    "B19": ("110111", "101111", "011111"),
    "B20": ("111111",),
}
REPS = (
    ("B01", "000000"), ("B02", "100000"), ("B03", "000100"), ("B04", "110000"),
    ("B05", "100100"), ("B06", "100010"), ("B07", "000110"), ("B08", "111000"),
    ("B09", "110100"), ("B10", "101010"), ("B11", "100110"), ("B12", "100011"),
    ("B13", "000111"), ("B14", "111100"), ("B15", "110110"), ("B16", "110101"),
    ("B17", "100111"), ("B18", "111110"), ("B19", "110111"), ("B20", "111111"),
)
COPIES = (
    ("K1", "B06", "-y", "100001"),
    ("K2", "B09", "-y", "101100"),
    ("K3", "B11", "-y", "100101"),
    ("K4", "B16", "-y", "101110"),
    ("K5", "B02", "y+4", "010000"),
    ("K6", "B12", "y+4", "010101"),
)
ANCHORS = (
    ("B01", "000000", -1000.826398916578, -1011.508626095871, -1011.508626095871),
    ("B02", "100000", -997.297443523835, -1007.825226825364, -1007.825226825365),
    ("B03", "000100", -997.297443523835, -1007.825226825365, -1007.825226825365),
    ("B04", "110000", -993.891709871298, -1004.264829775886, -1004.264829775886),
    ("B05", "100100", -993.975028274442, -1004.348591596557, -1004.348591596557),
    ("B06", "100010", -993.742385165063, -1004.115695277297, -1004.115695277296),
    ("B07", "000110", -993.891709871298, -1004.264829775886, -1004.264829775886),
    ("B08", "111000", -990.608123794710, -1000.826398916577, -1000.826398916578),
    ("B09", "110100", -990.543066842496, -1000.761938761056, -1000.761938761056),
    ("B10", "101010", -990.310737492026, -1000.529369327257, -1000.529369327257),
    ("B11", "100110", -990.543066842497, -1000.761938761056, -1000.761938761056),
    ("B12", "100011", -990.310737492025, -1000.529369327257, -1000.529369327258),
    ("B13", "000111", -990.608123794709, -1000.826398916578, -1000.826398916578),
    ("B14", "111100", -987.233428656443, -997.297443523835, -997.297443523835),
    ("B15", "110110", -987.317613370306, -997.382022010194, -997.382022010194),
    ("B16", "110101", -987.085403446365, -997.149582776401, -997.149582776401),
    ("B17", "100111", -987.233428656442, -997.297443523835, -997.297443523835),
    ("B18", "111110", -983.982157595419, -993.891709871298, -993.891709871299),
    ("B19", "110111", -983.982157595420, -993.891709871298, -993.891709871298),
    ("B20", "111111", -980.853194417774, -990.608123794710, -990.608123794709),
    ("K1", "100001", -993.742385165063, -1004.115695277297, -1004.115695277297),
    ("K2", "101100", -990.543066842496, -1000.761938761056, -1000.761938761057),
    ("K3", "100101", -990.543066842497, -1000.761938761056, -1000.761938761056),
    ("K4", "101110", -987.085403446367, -997.149582776401, -997.149582776401),
    ("K5", "010000", -997.297443523835, -1007.825226825365, -1007.825226825365),
    ("K6", "010101", -990.310737492026, -1000.529369327257, -1000.529369327257),
)
REPEATS = (
    ("A", "B01", 0.989711), ("A", "B08", 0.985977), ("A", "B12", 0.989336), ("A", "B20", 0.985719),
    ("C", "B01", 0.974961), ("C", "B08", 0.967539), ("C", "B10", 0.971445),
    ("C", "B12", 0.974961), ("C", "B13", 0.976289), ("C", "B20", 0.969180),
)
READINGS = """## Readings declared before the run

1. A widened bracket probes both ends again, including 0.960 when that end was already probed.
2. Inside one bisection, a halving that lands on a level already probed there reuses it. Parts A through D do not reuse each other's probes.
3. The pass rule is the letter's list. It does not add a chi-sum check.
4. Every overshoot release names its pass, up, down, 2\u03c0, or Return, along with its rung.
5. A Letter 2 buffer mismatch is printed and does not by itself fail the replay. Fates, set, net labels, and crossings must match, and B20's k_b must match to 1e-9.
6. If a Spearman rank list has no spread, \u03c1 is undefined and that statement is not scorable.
7. If the k_b sum is 0, that value is reported as +\u221e and the probe is not stopped.
"""
REP_NAMES = tuple(name for name, _code in REPS)
COPY_NAMES = tuple(name for name, _src, _mp, _code in COPIES)
CODE_OF = dict((row[0], row[1]) for row in ANCHORS)

L = None
SESS = None
HASH = None
MARKS_HASH = None
IN_FINISH = False
T0 = None
STATE = {
    "stop": None, "runs": 0, "verdict": None, "library": None, "script": None,
    "g096": None, "replay_ok": True, "marks": None, "patterns": {}, "probes": [],
    "letter2": [], "cap": False, "part_b_done": False, "parts_done": set(),
    "ends": {"A": {}, "C": {}, "D": {}}, "dials": {}, "max_release": None,
    "anchor_end": {}, "clean": None,
}


def reset_measure():
    STATE["stop"] = None
    STATE["probes"] = []
    STATE["ends"] = {"A": {}, "C": {}, "D": {}}
    STATE["dials"] = {}
    STATE["parts_done"] = set()
    STATE["part_b_done"] = False
    STATE["replay_ok"] = True
    STATE["cap"] = False
    STATE["letter2"] = []
    STATE["max_release"] = None


def et_now():
    dt = datetime.datetime.now().astimezone()
    zone = dt.strftime("%z")
    if len(zone) == 5:
        zone = zone[:3] + ":" + zone[3:]
    return dt.strftime("%Y-%m-%d %H:%M:%S ") + zone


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
    if os.environ.get("TB_MODE") == "selftest":
        raise SystemExit(1)
    finish(1)


def require(ok, msg):
    if not ok:
        emit("REQUIRE FAIL %s" % msg)
        stop(msg)


def letter1_open():
    if STATE["cap"]:
        return False
    if T0 is not None and time.time() - T0 >= CAP_START:
        STATE["cap"] = True
        emit("STOP cap at runs %d" % STATE["runs"])
        return False
    return True


def H(x, y):
    return 2 * ((x % N) + N * (y % N))


def F(x, y):
    return (x % N) + N * (y % N)


def face_set(cell):
    x, y = cell
    return frozenset((F(x - 1, y), F(x, y), F(x - 1, y - 1), F(x, y - 1)))


def face_union(cells):
    acc = set()
    for cell in cells:
        acc |= face_set(cell)
    return tuple(sorted(acc))


def decode(code):
    return tuple(cell for cell, bit in zip(BG, code) if bit == "1")


def encode(cells):
    have = set(cells)
    return "".join("1" if cell in have else "0" for cell in BG)


def y_image(y, kind):
    y = y % N
    if kind == "id":
        return y
    if kind == "y+4":
        return (y + 4) % N
    if kind == "y+8":
        return (y + 8) % N
    if kind == "-y":
        return (-y) % N
    if kind == "4-y":
        return (4 - y) % N
    if kind == "8-y":
        return (8 - y) % N
    raise ValueError(kind)


def image_code(code, kind):
    out = []
    for x, y in decode(code):
        cell = (x, y_image(y, kind))
        if cell not in BG_SET:
            raise ValueError("image left the six %s %s" % (code, kind))
        out.append(cell)
    return encode(out)


def orbit_of(code):
    return frozenset(image_code(code, kind) for kind in MAPS)


def choose_rep(members):
    hit = sorted(code for code in members if code in PL_CODES)
    if len(hit) > 1:
        return None
    if len(hit) == 1:
        return hit[0]
    return max(members)


def table_blob():
    lines = ["%s %s" % (name, code) for name, code in REPS]
    lines.extend("%s %s %s" % (src, mp, code) for _name, src, mp, code in COPIES)
    return "\n".join(lines)


def stored_of(code):
    return tuple(sorted(set(LINE + decode(code))))


def table_errors():
    errs = []
    try:
        drive = tuple((H(x, y), -1) for x, y in LINE)
        slips = tuple(H(x - 1, y) for x, y in LINE)
        if drive != DRIVE:
            errs.append("drive %s" % (drive,))
        if slips != SLIP_BONDS:
            errs.append("slip %s" % (slips,))
        if face_set((6, 0)) != frozenset((5, 6, 137, 138)):
            errs.append("faces 6,0")
        if face_union(stored_of("100010")) != B06_SET:
            errs.append("b06 set")
        if len(overshoot_steps()) != 41:
            errs.append("overshoot steps")
        orbits = {}
        for code in (format(i, "06b") for i in range(64)):
            orbits.setdefault(orbit_of(code), []).append(code)
        if len(orbits) != 20:
            errs.append("orbits %d" % len(orbits))
        fixed = 0
        for kind in MAPS:
            fixed += sum(1 for i in range(64) if image_code(format(i, "06b"), kind) == format(i, "06b"))
        if fixed != 120:
            errs.append("burnside %d" % fixed)
        seen = set()
        covered = []
        for name, _code in REPS:
            members = MEMBERS[name]
            if len(members) != len(set(members)):
                errs.append("dup %s" % name)
            key = frozenset(members)
            if key not in orbits:
                errs.append("orbit %s" % name)
            elif key in seen:
                errs.append("repeat orbit %s" % name)
            else:
                seen.add(key)
            covered.extend(members)
            got = choose_rep(members)
            want = dict(REPS)[name]
            if got != want or want not in members:
                errs.append("rep %s %s" % (name, got))
        if len(covered) != 64 or len(set(covered)) != 64:
            errs.append("cover %d" % len(set(covered)))
        sizes = sorted(len(MEMBERS[name]) for name, _code in REPS)
        if sizes != [1, 1, 1, 1] + [3] * 12 + [6] * 4:
            errs.append("sizes %s" % sizes)
        rep_code = dict(REPS)
        for name, src, mp, code in COPIES:
            if image_code(rep_code[src], mp) != code:
                errs.append("copy %s" % name)
            if code not in MEMBERS[src]:
                errs.append("copy orbit %s" % name)
        blob = table_blob()
        if blob.count("\n") != 25 or blob.endswith("\n"):
            errs.append("blob shape")
        if hashlib.sha256(blob.encode("ascii")).hexdigest() != EXPECT_TABLE:
            errs.append("table hash")
        names = [row[0] for row in ANCHORS]
        codes = [row[1] for row in ANCHORS]
        if names != list(REP_NAMES) + list(COPY_NAMES):
            errs.append("anchor names")
        if codes != [code for _name, code in REPS] + [code for _n, _s, _m, code in COPIES]:
            errs.append("anchor codes")
        if len(ANCHORS) != 26:
            errs.append("anchor count")
    except Exception as ex:
        errs.append("table %s" % ex)
    return errs


def overshoot_steps():
    steps = []
    for k in range(1, 21):
        steps.append((TP + k / 10.0, "up", k))
    for k in range(19, 0, -1):
        steps.append((TP + k / 10.0, "down", k))
    steps.append((TP, "2pi", None))
    steps.append((None, "Return", None))
    return steps


def labels_of(net):
    if net is None or L is None:
        return None
    return L.fmt(L.as_dict(net))


def phase_buf(ph):
    return hashlib.sha256(np.ascontiguousarray(ph, dtype=np.float64).tobytes()).hexdigest()


def shift(ph, dx, dy):
    out = np.empty_like(ph)
    for site in range(N * N):
        x, y = site % N, site // N
        out[((x + dx) % N) + N * ((y + dy) % N)] = ph[site]
    return out


def do_relax(ph, amp, setting):
    STATE["runs"] += 1
    try:
        phase, lab, _n = L.relax(ph, amp, setting)
    except RuntimeError as ex:
        if "relax cap" not in str(ex):
            raise
        return None, None, True
    return phase, lab, False


def make_setting(name, tau):
    jay = np.ones(NB)
    jay[1::2] = RATIO
    return L.Setting(name, J=jay, tau=np.array(tau, dtype=float, copy=True))


def settle(ph, setting):
    phase, lab, capped = do_relax(ph, L.A0, setting)
    rec = {"capped": capped, "ph": None, "E": None, "set": None, "index": None, "zero": None, "labels": None, "buf": None}
    if capped or phase is None:
        return None, rec
    index, zero, _ev = L.index_zero(phase, setting)
    faces = tuple(int(x) for x in L.dset(phase))
    rec.update({
        "ph": phase, "E": float(L.energy(phase, L.A0, setting)), "set": faces,
        "index": int(index), "zero": int(zero), "labels": labels_of(lab),
        "buf": phase_buf(phase), "capped": False,
    })
    return phase, rec


def formed(rec, expect):
    return (not rec["capped"]) and rec["set"] == tuple(expect) and rec["index"] == 0 and rec["zero"] == 1


def g_of():
    theta = np.linspace(0.0, np.pi, 400001)
    return float(np.max(np.sin(theta) / np.sqrt(1.0 - TAU0 * np.sin(theta / 2.0) ** 2)))


def build_sum(cells, ground, tilt):
    acc = np.array(ground, copy=True)
    for cell in cells:
        acc = acc + (shift(tilt, cell[0] - 10, cell[1] - 0) - shift(ground, cell[0] - 10, cell[1] - 0))
    return acc


def fates_of(start_faces, end_faces):
    start = set(start_faces)
    end = set(end_faces)
    nine = set()
    for cell in CELLS:
        nine |= face_set(cell)
    fates = {}
    for cell in CELLS:
        faces = face_set(cell)
        kept = tuple(sorted(faces & end))
        if cell in LINE_SET:
            fates[cell] = "ERASED" if not kept else "NOT ERASED"
        else:
            before = tuple(sorted(faces & start))
            fates[cell] = "KEPT" if kept == before else "CHANGED"
    stray = tuple(sorted(face for face in end_faces if face not in start and face not in nine))
    return fates, stray


def pass_rule(fates, stray, index, zero, capped, held_ok):
    other = []
    for cell in CELLS:
        fate = fates[cell]
        if cell in LINE_SET:
            if held_ok and fate == "NOT ERASED":
                continue
            if fate != "ERASED":
                other.append("(%d,%d) %s" % (cell[0], cell[1], fate))
        elif fate != "KEPT":
            other.append("(%d,%d) %s" % (cell[0], cell[1], fate))
    if stray:
        other.append("stray %s" % (stray,))
    if index != 0:
        other.append("index %s" % index)
    if zero != 1:
        other.append("zero %s" % zero)
    if capped:
        other.append("cap")
    return len(other) == 0, other


def fmt_k(value):
    if value is None:
        return "-"
    if math.isinf(value):
        return "+inf"
    return "%.12f" % value


def stiffness(ph, amp, setting):
    ev, vec = np.linalg.eigh(L.hess(ph, amp, setting))
    out = {}
    for bond in KB_BONDS:
        column = np.asarray(L.Bm[bond], dtype=float).reshape(-1)
        if column.shape[0] != vec.shape[0]:
            stop("kb shape")
        acc = 0.0
        for i in range(ev.shape[0]):
            lam = float(ev[i])
            if lam > 1e-9:
                dot = float(np.dot(vec[:, i], column))
                acc += (dot * dot) / lam
        out[bond] = math.inf if acc == 0.0 else (1.0 / acc)
    return out


def dx_of(k62, k2pi):
    if math.isinf(k62) or math.isinf(k2pi):
        fall = float("nan")
    else:
        fall = (k62 - k2pi) / (TP - 6.2)
    if math.isinf(k2pi) or not (fall > 0.0):
        return math.inf
    return k2pi / fall


def make_dial(stuck, kb, slope):
    dx = {}
    dk = {}
    for cell in stuck:
        bond = SLIP_OF[cell]
        dx[cell] = dx_of(kb["6.2"][bond], kb["2pi"][bond])
        dk[cell] = kb["Return"][bond]
    dial = None
    dial_min = None
    if stuck:
        vals = [dx[cell] for cell in stuck]
        dial = max(vals)
        dial_min = min(vals)
    return {"stuck": list(stuck), "dx": dx, "dk": dk, "dial": dial, "dial_min": dial_min, "slope": slope, "kb": kb}


def note_release(value, rung, pass_name, name):
    cur = STATE["max_release"]
    if cur is None or value > cur[0]:
        STATE["max_release"] = (value, rung, pass_name, name)


def do_turn(start, setting, dial):
    ph = start.copy()
    events = []
    net = np.zeros(NB, dtype=int)
    snaps = {}
    slope = False
    steps = [(k / 10.0, k) for k in range(1, 63)] + [(TP, None), (None, None)]
    for t, k in steps:
        amp = L.A0.copy()
        if t is not None:
            for bond, sign in DRIVE:
                amp[bond] += sign * t
        phase, lab, capped = do_relax(ph, amp, setting)
        if t is None:
            rung = "Return"
        elif k is None:
            rung = "2pi"
        else:
            rung = "%.1f" % t
        if capped:
            return {"ph": None, "net": net, "cross": " | ".join(events) or "none", "capped": True, "rung": rung, "snaps": snaps, "slope": slope}
        if dial and (k == 62 or rung in ("2pi", "Return")):
            snaps["6.2" if k == 62 else rung] = (phase.copy(), amp.copy())
        if rung == "2pi" and lab.any():
            slope = True
        if lab.any():
            events.append("%s: %s" % (rung, L.fmt(L.as_dict(lab))))
        net = net + lab
        ph = phase
    return {"ph": ph, "net": net, "cross": " | ".join(events) or "none", "capped": False, "rung": None, "snaps": snaps, "slope": slope}


def do_overshoot(start, setting, name):
    ph = start.copy()
    events = []
    net = np.zeros(NB, dtype=int)
    best = None
    crossed = False
    for t, pass_name, k in overshoot_steps():
        amp = L.A0.copy()
        if t is not None:
            for bond, sign in DRIVE:
                amp[bond] += sign * t
        e0 = float(L.energy(ph, amp, setting))
        phase, lab, capped = do_relax(ph, amp, setting)
        rung = pass_name if k is None else "2pi+%d/10" % k
        if capped:
            return {"ph": None, "net": net, "cross": " | ".join(events) or "none", "capped": True, "rung": rung, "release": best, "crossed": crossed}
        e1 = float(L.energy(phase, amp, setting))
        rel = e0 - e1
        if best is None or rel > best[0]:
            best = (rel, rung, pass_name)
        note_release(rel, rung, pass_name, name)
        if lab.any():
            crossed = True
            label = rung if k is None else "%s %s" % (rung, pass_name)
            events.append("%s: %s" % (label, L.fmt(L.as_dict(lab))))
        net = net + lab
        ph = phase
    return {"ph": ph, "net": net, "cross": " | ".join(events) or "none", "capped": False, "rung": None, "release": best, "crossed": crossed}


def fate_word(probe, cell):
    word = probe["fates"][cell]
    kind = probe.get("whole", {}).get(cell)
    if kind:
        return "%s %s" % (word, kind)
    return word


def emit_dial(name, dial):
    stuck = " ".join("(%d,%d)" % cell for cell in dial["stuck"]) or "none"
    emit("STUCK %s %s slope %s" % (name, stuck, "yes" if dial["slope"] else "no"))
    for rung in ("6.2", "2pi", "Return"):
        text = " ".join("%d %s" % (bond, fmt_k(dial["kb"][rung][bond])) for bond in KB_BONDS)
        emit("KB %s %s %s" % (name, rung, text))
    mark = " SLOPE-CROSSED" if dial["slope"] else ""
    for cell in dial["stuck"]:
        emit("DX %s (%d,%d) %s Dk %s%s" % (name, cell[0], cell[1], fmt_k(dial["dx"][cell]), fmt_k(dial["dk"][cell]), mark))
    if dial["dial"] is None:
        emit("DIAL %s not-read" % name)
    else:
        emit("DIAL %s max %s min %s" % (name, fmt_k(dial["dial"]), fmt_k(dial["dial_min"])))


def emit_probe(probe):
    if probe["status"] == "ok":
        status = "held" if probe["held"] else "slipped"
    else:
        status = probe["status"]
    emit("PROBE %s %s level %.6f %s pass %s other %s stray %s index %s zero %s E %s buf %s" % (
        probe["name"], probe["scope"], probe["level"], status, probe["passed"],
        ",".join(probe["other"]) or "none", probe["stray"] or "none", probe["index"], probe["zero"],
        "-" if probe["E"] is None else "%.12f" % probe["E"], probe["buf"] or "-"))
    if probe["fates"]:
        emit("FATES %s %s" % (probe["name"], " ".join("(%d,%d)=%s" % (cell[0], cell[1], fate_word(probe, cell)) for cell in CELLS)))
    else:
        emit("FATES %s none" % probe["name"])
    emit("CROSS %s %s" % (probe["name"], probe["cross"]))
    if probe["overshoot"] and probe["release"]:
        rel, rung, pass_name = probe["release"]
        emit("RELEASE %s %.6f rung %s pass %s" % (probe["name"], rel, rung, pass_name))
    if probe["status"] == "START-FAILED":
        energy = "-" if probe["start_E"] is None else "%.12f" % probe["start_E"]
        emit("START %s set %s E %s index %s zero %s" % (probe["name"], probe["start_set"], energy, probe["start_index"], probe["start_zero"]))
    if probe["status"] == "CAP-HIT":
        emit("CAP %s rung %s set unavailable E unavailable" % (probe["name"], probe["cap_rung"]))
    if probe["dial"]:
        emit_dial(probe["name"], probe["dial"])


def emit_drive(name):
    emit("DRIVE %s column 6 %s" % (name, " ".join("%d %+d" % (bond, sign) for bond, sign in DRIVE)))
    return DRIVE


def emit_raised(name, tau):
    raised = [(i, float(tau[i])) for i in range(NB) if float(tau[i]) != TAU0]
    emit("RAISED %s %s" % (name, " ".join("%d %.6f" % (i, value) for i, value in raised) or "none"))
    return raised


def guard_probe(name, level):
    bonds = emit_drive(name)
    require(tuple(bonds) == DRIVE, "letter1 drive %s" % name)
    tau = np.full(NB, TAU0)
    clean = abs(float(level) - TAU0) <= 1e-12
    if not clean:
        for bond in SLIP_BONDS:
            tau[bond] = float(level)
    raised = emit_raised(name, tau)
    if clean:
        require(raised == [], "letter1 raised %s" % name)
    else:
        expect = [(bond, float(tau[bond])) for bond in SLIP_BONDS]
        require(raised == expect, "letter1 raised %s" % name)
    return tau


def run_probe(name, scope, pattern, level, overshoot, dial):
    if scope != "replay" and not letter1_open():
        return None
    tau = guard_probe(name, level)
    setting = make_setting("%s %.6f" % (name, float(level)), tau)
    _phase, rec = settle(pattern["ph"], setting)
    probe = {
        "name": name, "scope": scope, "level": float(level), "status": "ok", "held": None,
        "fates": {}, "passed": False, "other": [], "stray": (), "index": None, "zero": None,
        "E": None, "cross": "not turned", "buf": None, "labels": None, "set": None,
        "overshoot": overshoot, "whole": {}, "release": None, "start_ok": False,
        "start_set": rec["set"], "start_E": rec["E"], "start_index": rec["index"],
        "start_zero": rec["zero"], "cap_rung": None, "dial": None, "kb": None, "stuck": [],
    }
    if rec["capped"]:
        probe["status"] = "CAP-HIT"
        probe["cap_rung"] = "start"
        emit_probe(probe)
        STATE["probes"].append(probe)
        return probe
    if not formed(rec, pattern["expect"]):
        probe["status"] = "START-FAILED"
        emit_probe(probe)
        STATE["probes"].append(probe)
        return probe
    probe["start_ok"] = True
    turned = do_turn(rec["ph"], setting, dial)
    if turned["capped"]:
        probe["status"] = "CAP-HIT"
        probe["cap_rung"] = turned["rung"]
        probe["cross"] = turned["cross"]
        emit_probe(probe)
        STATE["probes"].append(probe)
        return probe
    ph = turned["ph"]
    net = turned["net"]
    cross = turned["cross"]
    if dial:
        require(set(turned["snaps"]) >= set(("6.2", "2pi", "Return")), "dial snaps %s" % name)
        turn_set = tuple(int(x) for x in L.dset(ph))
        turn_fates, _stray = fates_of(pattern["expect"], turn_set)
        stuck = [cell for cell in TARGETS if turn_fates[cell] == "NOT ERASED"]
        kb = {}
        for key in ("6.2", "2pi", "Return"):
            sph, samp = turned["snaps"][key]
            kb[key] = stiffness(sph, samp, setting)
        probe["kb"] = kb
        probe["stuck"] = stuck
        probe["dial"] = make_dial(stuck, kb, turned["slope"])
    if overshoot:
        over = do_overshoot(ph, setting, name)
        probe["release"] = over["release"]
        if over["capped"]:
            probe["status"] = "CAP-HIT"
            probe["cap_rung"] = over["rung"]
            probe["cross"] = cross + " || " + over["cross"]
            emit_probe(probe)
            STATE["probes"].append(probe)
            return probe
        ph = over["ph"]
        net = net + over["net"]
        cross = cross + " || " + over["cross"]
    index, zero, _ev = L.index_zero(ph, setting)
    end = tuple(int(x) for x in L.dset(ph))
    fates, stray = fates_of(pattern["expect"], end)
    held_cells = [cell for cell in TARGETS if fates[cell] == "NOT ERASED"]
    whole = {}
    if overshoot:
        end_set = set(end)
        for cell in TARGETS:
            if fates[cell] == "NOT ERASED":
                faces = face_set(cell)
                whole[cell] = "WHOLE" if faces <= end_set else "PARTIAL"
    passed, other = pass_rule(fates, stray, int(index), int(zero), False, True)
    probe.update({
        "status": "ok", "held": bool(held_cells), "fates": fates, "passed": passed,
        "other": other, "stray": stray, "index": int(index), "zero": int(zero),
        "E": float(L.energy(ph, L.A0, setting)), "cross": cross, "buf": phase_buf(ph),
        "labels": labels_of(net), "set": end, "whole": whole,
    })
    emit_probe(probe)
    STATE["probes"].append(probe)
    return probe


def lowest_held(probes):
    held = [probe for probe in probes if probe["status"] == "ok" and probe["held"]]
    if not held:
        return None
    return min(held, key=lambda probe: probe["level"])


def monotone_flags(probes, lo, hi):
    flags = []
    seen = set()
    for probe in probes:
        why = None
        if probe["status"] != "ok":
            why = probe["status"]
        elif probe["level"] <= lo and probe["held"]:
            why = "held at or below"
        elif probe["level"] >= hi and not probe["held"]:
            why = "slipped at or above"
        if why is None:
            continue
        key = (round(probe["level"], 10), why)
        if key in seen:
            continue
        seen.add(key)
        flags.append((probe["level"], why))
    return flags


def close_bisect(name, ending, lo, hi, mid, probes):
    flags = []
    if ending == "LINE":
        flags = monotone_flags(probes, lo, hi)
        emit("BISECT %s LINE lo %.6f hi %.6f mid %.6f flags %d" % (name, lo, hi, mid, len(flags)))
        for level, why in flags:
            emit("NON-MONOTONE %s level %.6f %s" % (name, level, why))
    else:
        emit("BISECT %s %s" % (name, ending))
    held = lowest_held(probes)
    if held is None:
        text = "none"
    else:
        cells = " ".join("(%d,%d)" % cell for cell in TARGETS if held["fates"].get(cell) == "NOT ERASED") or "none"
        text = "level %.6f %s" % (held["level"], cells)
    emit("HELD-AT %s %s" % (name, text))
    return {"name": name, "ending": ending, "lo": lo, "hi": hi, "mid": mid, "probes": probes, "flags": flags, "held_targets": text}


def bisect(name, pattern, bracket, overshoot, scope):
    probes = []
    seen = {}

    def one(level, fresh):
        if (not fresh) and level in seen:
            emit("REUSE %s level %.6f" % (name, level))
            return seen[level]
        probe = run_probe(name, scope, pattern, level, overshoot, False)
        if probe is None:
            return None
        seen[level] = probe
        probes.append(probe)
        return probe

    lo, hi = float(bracket[0]), float(bracket[1])
    low = one(lo, False)
    if low is None:
        return None
    if low["status"] != "ok":
        return close_bisect(name, low["status"], None, None, None, probes)
    high = one(hi, False)
    if high is None:
        return None
    if high["status"] != "ok":
        return close_bisect(name, high["status"], None, None, None, probes)
    if not ((not low["held"]) and high["held"]):
        lo, hi = 0.960, 0.998
        low = one(lo, True)
        if low is None:
            return None
        high = one(hi, True)
        if high is None:
            return None
        if low["status"] != "ok" or high["status"] != "ok":
            status = low["status"] if low["status"] != "ok" else high["status"]
            return close_bisect(name, status, lo, hi, None, probes)
        if (not low["held"]) and (not high["held"]):
            return close_bisect(name, "NO-FLIP-HIGH", lo, hi, None, probes)
        if low["held"] and high["held"]:
            return close_bisect(name, "NO-FLIP-LOW", lo, hi, None, probes)
        if low["held"] and (not high["held"]):
            return close_bisect(name, "REVERSED", lo, hi, None, probes)
    while hi - lo > 0.0001:
        mid = (lo + hi) / 2.0
        probe = one(mid, False)
        if probe is None:
            return None
        if probe["status"] != "ok":
            return close_bisect(name, probe["status"], lo, hi, None, probes)
        if probe["held"]:
            hi = mid
        else:
            lo = mid
    return close_bisect(name, "LINE", lo, hi, (lo + hi) / 2.0, probes)


def check_files():
    arrays = {}
    for name, expect in FILES.items():
        path = join(name)
        if not exists(path):
            emit("HASH %s FAIL missing" % name)
            stop("hash %s" % name)
        got, _raw = sha_path(path)
        if got != expect:
            emit("HASH %s FAIL %s" % (name, got))
            stop("hash %s" % name)
        emit("HASH %s PASS" % name)
    for name, expect in BUFFERS.items():
        arr = np.load(join(name))
        got = hashlib.sha256(np.ascontiguousarray(arr).tobytes()).hexdigest()
        if got != expect:
            emit("BUFFER %s FAIL" % name)
            stop("buffer %s" % name)
        emit("BUFFER %s PASS" % name)
        arrays[name] = np.array(arr, dtype=float, copy=True)
    return arrays


def library_check():
    # The check resolves its files from its own directory. CRITERIA_plain_ffxy.md
    # lives beside the tau_point copy. That copy's hash is the letter's hash.
    proc = subprocess.Popen(
        [sys.executable, "-u", TAU + _SEP + "SHAPE_LIB_CHECK.py"],
        cwd=TAU, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
        errors="replace")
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
    got, _raw = sha_path(join("SHAPE_LIB.py"))
    require(got == FILES["SHAPE_LIB.py"], "library import hash")
    sys.path.insert(0, HERE)
    import SHAPE_LIB as lib
    L = lib


def code_check():
    errs = table_errors()
    for err in errs:
        emit("CODE %s" % err)
    require(not errs, "code check")
    emit("CODE PASS classes 20 hash %s" % EXPECT_TABLE)


def settings_check(ground):
    iso = L.Setting("iso tau 0.96", J=np.ones(NB), tau=np.full(NB, TAU0))
    ref = L.setting("tau", 0.96, "all")
    for field in ("J", "w", "tau", "beta"):
        require(np.array_equal(getattr(iso, field), getattr(ref, field)), "iso " + field)
    _phase, rec = settle(ground, iso)
    require(rec["ph"] is not None and abs(rec["E"] - GROUND_ISO) <= 1e-9 and rec["set"] == (), "iso ground")
    emit("SETTINGS iso PASS E %.12f" % rec["E"])
    gval = g_of()
    STATE["g096"] = gval
    require(abs(gval - EXPECT_G) <= 1e-9, "g")
    emit("G096 %.16f" % gval)
    clean = make_setting("clean", np.full(NB, TAU0))
    require(float(clean.J[18]) == 1.0 and float(clean.J[20]) == 1.0, "clean H")
    require(float(clean.J[21]) == RATIO and float(clean.J[285]) == RATIO, "clean V")
    emit("J bonds 18 %.3f 20 %.3f 21 %.3f 285 %.3f" % (clean.J[18], clean.J[20], clean.J[21], clean.J[285]))
    return clean


def build_bases(parked, ground, setting):
    p3, _rec = settle(parked, setting)
    require(p3 is not None, "P3")
    g, rec_g = settle(ground, setting)
    require(formed(rec_g, ()), "G form")
    emit("BASE G E %.12f buf %s" % (rec_g["E"], rec_g["buf"]))
    at = L.A0.copy()
    at[16] = L.A0[16] + np.pi
    xt, _lab, capped = do_relax(p3, at, setting)
    require(not capped and xt is not None, "X tilt")
    x, rec_x = settle(xt, setting)
    require(x is not None, "X")
    emit("BASE X labels %s E %.12f" % (rec_x["labels"], rec_x["E"]))
    return g, rec_g, x


def stiffness_check(ground_ph, ground_rec, b06, clean):
    require(abs(ground_rec["E"] - GROUND_ANISO) <= 1e-9 and ground_rec["set"] == () and ground_rec["index"] == 0 and ground_rec["zero"] == 1, "ground rest")
    got = stiffness(ground_ph, L.A0, clean)
    for bond, expect in KB_GROUND.items():
        require((not math.isinf(got[bond])) and abs(got[bond] - expect) <= 1e-9, "kb ground %d" % bond)
    emit("KB GROUND " + " ".join("%d %.9f" % (bond, got[bond]) for bond in KB_BONDS))
    require(abs(b06["rec"]["E"] - B06_E) <= 1e-9, "b06 E")
    require(b06["rec"]["set"] == B06_SET and b06["rec"]["index"] == 0 and b06["rec"]["zero"] == 1, "b06 rest")
    got = stiffness(b06["ph"], L.A0, clean)
    for bond, expect in KB_B06.items():
        require((not math.isinf(got[bond])) and abs(got[bond] - expect) <= 1e-9, "kb b06 %d" % bond)
    emit("KB B06 " + " ".join("%d %.9f" % (bond, got[bond]) for bond in KB_BONDS))
    emit("KB PASS")


def get_pattern(name, setting, ground, tilt, cache):
    if name in cache:
        src = cache[name]
        return {"name": name, "cells": src["cells"], "ph": src["ph"].copy(), "expect": src["expect"], "rec": src["rec"]}
    cells = stored_of(CODE_OF[name])
    if cells in cache:
        src = cache[cells]
        built = {"name": name, "cells": src["cells"], "ph": src["ph"].copy(), "expect": src["expect"], "rec": src["rec"]}
        cache[name] = built
        emit("PATTERN %s borrowed" % name)
        return built
    acc = build_sum(cells, ground, tilt)
    ph, rec = settle(acc, setting)
    require(ph is not None and formed(rec, face_union(cells)), "pattern %s" % name)
    built = {"name": name, "cells": cells, "ph": ph.copy(), "expect": face_union(cells), "rec": rec}
    cache[cells] = built
    cache[name] = built
    emit("PATTERN %s cells %s E %.12f buf %s" % (name, " ".join("(%d,%d)" % cell for cell in cells), rec["E"], rec["buf"]))
    return built


def run_anchor(row, setting, ground, tilt, cache):
    name, _code, start_e, turn_e, over_e = row
    built = get_pattern(name, setting, ground, tilt, cache)
    STATE["patterns"][name] = built
    bonds = emit_drive(name)
    require(tuple(bonds) == DRIVE, "letter0 drive %s" % name)
    raised = emit_raised(name, setting.tau)
    require(raised == [], "letter0 raised %s" % name)
    require(abs(built["rec"]["E"] - start_e) <= 1e-9, "anchor start %s" % name)
    emit("ANCHOR START %s E %.12f buf %s" % (name, built["rec"]["E"], built["rec"]["buf"]))
    turned = do_turn(built["ph"], setting, False)
    require(not turned["capped"] and turned["ph"] is not None, "anchor turn %s" % name)
    ph = turned["ph"]
    index, zero, _ev = L.index_zero(ph, setting)
    end = tuple(int(v) for v in L.dset(ph))
    fates, stray = fates_of(built["expect"], end)
    passed, other = pass_rule(fates, stray, int(index), int(zero), False, False)
    energy = float(L.energy(ph, L.A0, setting))
    labels = labels_of(turned["net"])
    buf = phase_buf(ph)
    require(passed and all(fates[cell] == "ERASED" for cell in TARGETS), "anchor pass %s %s" % (name, other))
    require(abs(energy - turn_e) <= 1e-9, "anchor end %s" % name)
    require(labels == LAB, "anchor labels %s %s" % (name, labels))
    emit("ANCHOR END %s E %.12f labels %s buf %s" % (name, energy, labels, buf))
    emit("ANCHOR CROSS %s %s" % (name, turned["cross"]))
    STATE["anchor_end"][name] = {"ph": ph.copy(), "set": end, "table": over_e, "line": name}
    bonds = emit_drive("over " + name)
    require(tuple(bonds) == DRIVE, "letter0 drive over %s" % name)
    raised = emit_raised("over " + name, setting.tau)
    require(raised == [], "letter0 raised over %s" % name)
    over = do_overshoot(ph, setting, "anchor " + name)
    require(not over["capped"] and over["ph"] is not None, "overshoot turn %s" % name)
    require(not over["crossed"], "overshoot cross %s" % name)
    index, zero, _ev = L.index_zero(over["ph"], setting)
    end2 = tuple(int(v) for v in L.dset(over["ph"]))
    energy2 = float(L.energy(over["ph"], L.A0, setting))
    require(end2 == end, "overshoot set %s" % name)
    require(int(index) == 0 and int(zero) == 1, "overshoot spectrum %s" % name)
    require(abs(energy2 - over_e) <= 1e-9, "overshoot end %s" % name)
    if over["release"] is None:
        emit("ANCHOR RELEASE %s none" % name)
    else:
        rel, rung, pass_name = over["release"]
        emit("ANCHOR RELEASE %s %.6f rung %s pass %s E %.12f buf %s" % (name, rel, rung, pass_name, energy2, phase_buf(over["ph"])))
    emit("ANCHOR OVER %s cross %s" % (name, over["cross"]))


def run_bisect_part(part, names, bracket, overshoot):
    mark = time.time()
    done = True
    for name in names:
        if not letter1_open():
            done = False
            emit("CAP cut before %s %s" % (part, name))
            break
        ending = bisect(name, STATE["patterns"][name], bracket, overshoot, part)
        if ending is None:
            done = False
            emit("CAP cut during %s %s" % (part, name))
            break
        STATE["ends"][part][name] = ending
    if done:
        STATE["parts_done"].add(part)
    pace(part, mark)


def run_part_b():
    mark = time.time()
    done = True
    for name in REP_NAMES:
        if not letter1_open():
            done = False
            emit("CAP cut before B %s" % name)
            break
        probe = run_probe(name, "B", STATE["patterns"][name], 0.980, True, True)
        if probe is None:
            done = False
            emit("CAP cut during B %s" % name)
            break
        STATE["dials"][name] = probe["dial"]
    if done:
        STATE["parts_done"].add("B")
        STATE["part_b_done"] = True
    pace("B", mark)


def pace(label, mark):
    emit("PACE %s wall %.3f s runs %d" % (label, time.time() - mark, STATE["runs"]))
    return time.time()


def find_probe(name, scope, level):
    for probe in STATE["probes"]:
        if probe["name"] == name and probe["scope"] == scope and abs(probe["level"] - level) < 1e-12:
            return probe
    return None


def kb_match(old, fresh):
    if not old or not fresh:
        return False
    for rung in ("6.2", "2pi", "Return"):
        if rung not in old or rung not in fresh:
            return False
        for bond in KB_BONDS:
            left = old[rung][bond]
            right = fresh[rung][bond]
            if math.isinf(left) or math.isinf(right):
                if not (math.isinf(left) and math.isinf(right)):
                    return False
            elif abs(left - right) > 1e-9:
                return False
    return True


def replay_match(old, fresh):
    return (old["status"] == fresh["status"] and old["fates"] == fresh["fates"] and old["set"] == fresh["set"]
            and old["labels"] == fresh["labels"] and old["cross"] == fresh["cross"] and old["whole"] == fresh["whole"])


def letter2():
    emit("LETTER2 BEGIN")
    b12 = find_probe("B12", "A", 0.978)
    b20 = find_probe("B20", "B", 0.980)
    if b12 is None:
        emit("REPLAY B12 Part A 0.978 not run")
        STATE["letter2"].append("REPLAY B12 not run")
    else:
        fresh = run_probe("B12", "replay", STATE["patterns"]["B12"], 0.978, True, False)
        same = fresh is not None and replay_match(b12, fresh)
        buf_same = fresh is not None and fresh["buf"] == b12["buf"]
        emit("REPLAY B12 %s buf %s" % ("MATCH" if same else "DIFFER", "same" if buf_same else "differs"))
        if not same:
            STATE["replay_ok"] = False
            STATE["letter2"].append("REPLAY B12 DIFFER")
        else:
            STATE["letter2"].append("REPLAY B12 MATCH buf %s" % ("same" if buf_same else "differs"))
    if b20 is None:
        emit("REPLAY B20 Part B 0.980 not run")
        STATE["letter2"].append("REPLAY B20 not run")
    else:
        fresh = run_probe("B20", "replay", STATE["patterns"]["B20"], 0.980, True, True)
        same = fresh is not None and replay_match(b20, fresh)
        kb_ok = fresh is not None and kb_match(b20.get("kb"), fresh.get("kb"))
        buf_same = fresh is not None and fresh["buf"] == b20["buf"]
        emit("REPLAY B20 %s kb %s buf %s" % ("MATCH" if same else "DIFFER", "MATCH" if kb_ok else "DIFFER", "same" if buf_same else "differs"))
        if not (same and kb_ok):
            STATE["replay_ok"] = False
            STATE["letter2"].append("REPLAY B20 DIFFER")
        else:
            STATE["letter2"].append("REPLAY B20 MATCH buf %s" % ("same" if buf_same else "differs"))
    errs = table_errors()
    if errs:
        STATE["replay_ok"] = False
        for err in errs:
            emit("RECOMPUTE %s" % err)
            STATE["letter2"].append("RECOMPUTE %s" % err)
    else:
        emit("RECOMPUTE MATCH")
        STATE["letter2"].append("RECOMPUTE MATCH")
    emit("LETTER2 %s" % ("PASS" if STATE["replay_ok"] else "DIFFER"))


def average_ranks(vals):
    def key(i):
        value = vals[i]
        if math.isinf(value):
            return (1, 0.0)
        return (0, value)
    order = sorted(range(len(vals)), key=key)
    ranks = [0.0] * len(vals)
    i = 0
    while i < len(vals):
        j = i + 1
        left = vals[order[i]]
        while j < len(vals):
            right = vals[order[j]]
            if (math.isinf(left) and math.isinf(right)) or left == right:
                j += 1
                continue
            break
        avg = 0.5 * ((i + 1) + j)
        for k in range(i, j):
            ranks[order[k]] = avg
        i = j
    return ranks


def pearson(xs, ys):
    n = float(len(xs))
    mx = sum(xs) / n
    my = sum(ys) / n
    vx = sum((x - mx) ** 2 for x in xs)
    vy = sum((y - my) ** 2 for y in ys)
    if vx == 0.0 or vy == 0.0:
        return None
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return cov / math.sqrt(vx * vy)


def spearman(xs, ys):
    if len(xs) != len(ys) or len(xs) < 2:
        return None
    return pearson(average_ranks(list(xs)), average_ranks(list(ys)))


def end_of(part, name):
    return STATE["ends"].get(part, {}).get(name)


def fmt_end(ed):
    if ed is None:
        return "not-measured"
    if ed["ending"] == "LINE":
        return "LINE %.6f" % ed["mid"]
    return ed["ending"]


def rank_key(ed):
    if ed is None:
        return None
    if ed["ending"] == "LINE":
        return (1, ed["mid"])
    if ed["ending"] == "NO-FLIP-HIGH":
        return (2, 0.0)
    if ed["ending"] == "NO-FLIP-LOW":
        return (0, 0.0)
    return None


def compare(a, b):
    ra, rb = rank_key(a), rank_key(b)
    if ra is None or rb is None:
        return "na"
    if ra[0] != rb[0]:
        return "below" if ra[0] < rb[0] else "above"
    if ra[0] != 1:
        return "tie"
    if ra[1] == rb[1]:
        return "tie"
    return "below" if ra[1] < rb[1] else "above"


def blocked(ed):
    return ed is None or ed["ending"] in ("REVERSED", "START-FAILED", "CAP-HIT")


def shift_value(ed, base):
    if ed is None or base is None or ed["ending"] != "LINE" or base["ending"] != "LINE":
        return None
    return ed["mid"] - base["mid"]


def mono_suffix(eds):
    names = [ed["name"] for ed in eds if ed and ed.get("flags")]
    if not names:
        return ""
    return " NON-MONOTONE " + " ".join(names)


def probes_of(scope):
    return [probe for probe in STATE["probes"] if probe["scope"] == scope]


def score_reports():
    lines = []
    b20a = end_of("A", "B20")
    b20c = end_of("C", "B20")
    for name in REP_NAMES:
        one = end_of("C", name)
        over = end_of("A", name)
        s1 = shift_value(one, b20c)
        s2 = shift_value(over, b20a)
        ratio = ""
        if s1 is not None and s2 is not None and abs(s1) >= 0.002:
            ratio = " ratio %.6f" % (s2 / s1)
        flags = ""
        if over and over.get("flags"):
            flags += " overshoot-flag"
        if one and one.get("flags"):
            flags += " one-turn-flag"
        lines.append("REP %s overshoot %s shift %s one-turn %s shift %s%s%s" % (
            name, fmt_end(over), "na" if s2 is None else "%+.6f" % s2,
            fmt_end(one), "na" if s1 is None else "%+.6f" % s1, ratio, flags))
        dial = STATE["dials"].get(name)
        if not dial:
            lines.append("DIALREP %s not-read" % name)
        else:
            stuck = " ".join("(%d,%d)" % cell for cell in dial["stuck"]) or "none"
            lines.append("DIALREP %s stuck %s dial %s min %s slope %s" % (
                name, stuck, fmt_k(dial["dial"]), fmt_k(dial["dial_min"]), "yes" if dial["slope"] else "no"))
            for cell in dial["stuck"]:
                lines.append("DXREP %s (%d,%d) %s Dk %s%s" % (
                    name, cell[0], cell[1], fmt_k(dial["dx"][cell]), fmt_k(dial["dk"][cell]),
                    " SLOPE-CROSSED" if dial["slope"] else ""))
            for rung in ("6.2", "2pi", "Return"):
                lines.append("KBREP %s %s %s" % (name, rung, " ".join("%d %s" % (bond, fmt_k(dial["kb"][rung][bond])) for bond in KB_BONDS)))
    for name, src, _mp, _code in COPIES:
        copy = end_of("D", name)
        rep = end_of("A", src)
        diff = shift_value(copy, rep)
        lines.append("COPY %s %s beside %s %s diff %s" % (name, fmt_end(copy), src, fmt_end(rep), "na" if diff is None else "%+.6f" % diff))
    ranked = sorted(((name, end_of("A", name)) for name in REP_NAMES), key=lambda item: (
        4 if item[1] is None else {"NO-FLIP-LOW": 0, "LINE": 1, "NO-FLIP-HIGH": 2}.get(item[1]["ending"], 3),
        0.0 if item[1] is None or item[1]["ending"] != "LINE" else item[1]["mid"],
        item[0]))
    for i, (name, ed) in enumerate(ranked, 1):
        lines.append("SORTED %d %s %s" % (i, name, fmt_end(ed)))
    lines.append("LOW5 " + " ".join(name for name, _ed in ranked[:5]))
    for part, name, value in REPEATS:
        ed = end_of(part, name)
        if ed is None or ed["ending"] != "LINE":
            lines.append("REPEAT %s %s %s pattern %.6f" % (part, name, fmt_end(ed), value))
        else:
            lines.append("REPEAT %s %s LINE %.6f pattern %.6f diff %+.6f" % (part, name, ed["mid"], value, ed["mid"] - value))
    for part in ("A", "C", "D"):
        for name in (REP_NAMES if part != "D" else COPY_NAMES):
            ed = end_of(part, name)
            if ed:
                for level, why in ed["flags"]:
                    lines.append("FLAG NON-MONOTONE %s %s level %.6f %s" % (part, name, level, why))
    for probe in STATE["probes"]:
        if probe["scope"] not in ("A", "B", "C", "D"):
            continue
        if probe["status"] != "ok":
            lines.append("FLAG %s %s %s level %.6f rung %s" % (probe["status"], probe["scope"], probe["name"], probe["level"], probe["cap_rung"] or "-"))
        for cell, kind in probe.get("whole", {}).items():
            if kind == "PARTIAL":
                lines.append("FLAG PARTIAL %s %s (%d,%d)" % (probe["scope"], probe["name"], cell[0], cell[1]))
        if probe["stray"]:
            lines.append("FLAG STRAY %s %s %s" % (probe["scope"], probe["name"], probe["stray"]))
        if probe["status"] == "ok" and probe["other"]:
            lines.append("FLAG PASS-OTHER %s %s %s" % (probe["scope"], probe["name"], ",".join(probe["other"])))
    if STATE["max_release"] is None:
        lines.append("RELEASEMAX none")
    else:
        rel, rung, pass_name, name = STATE["max_release"]
        lines.append("RELEASEMAX %.6f rung %s pass %s probe %s" % (rel, rung, pass_name, name))
    lines.extend(rho_readings())
    return lines


def rho_readings():
    lines = []
    if "A" not in STATE["parts_done"] or "B" not in STATE["parts_done"]:
        lines.append("RHOREAD min-overshoot unfinished")
        lines.append("RHOREAD dial-oneturn unfinished")
        return lines
    mins = []
    overs = []
    ones = []
    dials = []
    for name in REP_NAMES:
        dial = STATE["dials"].get(name)
        over = end_of("A", name)
        one = end_of("C", name)
        if dial and dial["dial_min"] is not None and over and over["ending"] == "LINE":
            mins.append(dial["dial_min"])
            overs.append(over["mid"])
        if dial and dial["dial"] is not None and one and one["ending"] == "LINE":
            dials.append(dial["dial"])
            ones.append(one["mid"])
    for label, xs, ys in (("min-overshoot", mins, overs), ("dial-oneturn", dials, ones)):
        rho = spearman(xs, ys)
        if rho is None:
            lines.append("RHOREAD %s undefined n %d" % (label, len(xs)))
        else:
            lines.append("RHOREAD %s %.6f n %d" % (label, rho, len(xs)))
    return lines


def prior_a():
    if not set(("A", "B", "C", "D")) <= STATE["parts_done"]:
        return "A na unfinished"
    exceptions = []
    for probe in STATE["probes"]:
        if probe["scope"] not in ("A", "B", "C", "D"):
            continue
        reasons = []
        if probe["status"] != "ok":
            reasons.append(probe["status"])
        else:
            if not probe["start_ok"]:
                reasons.append("start")
            for cell in CELLS:
                if cell not in LINE_SET and probe["fates"].get(cell) != "KEPT":
                    reasons.append("crossing (%d,%d)" % cell)
            if probe["stray"]:
                reasons.append("stray")
            if probe["index"] != 0 or probe["zero"] != 1:
                reasons.append("spectrum")
            if probe["status"] == "CAP-HIT":
                reasons.append("cap")
            for cell, kind in probe.get("whole", {}).items():
                if kind == "PARTIAL":
                    reasons.append("partial (%d,%d)" % cell)
        if reasons:
            exceptions.append("%s %s %.6f %s" % (probe["scope"], probe["name"], probe["level"], ",".join(reasons)))
    if exceptions:
        return "A miss exceptions %d %s" % (len(exceptions), " | ".join(exceptions))
    return "A hold exceptions 0"


def prior_b():
    if "A" not in STATE["parts_done"] or "C" not in STATE["parts_done"]:
        return "B na unfinished"
    eds = []
    soft = False
    hard = False
    bits = []
    for part, name, value in REPEATS:
        ed = end_of(part, name)
        eds.append(ed)
        if blocked(ed):
            soft = True
            bits.append("%s %s %s" % (part, name, fmt_end(ed)))
        elif abs(ed["mid"] - value) > 0.0003:
            hard = True
            bits.append("%s %s %.6f" % (part, name, ed["mid"]))
    note = mono_suffix(eds)
    if soft:
        return "B na %s%s" % (" ".join(bits) or "none", note)
    if hard:
        return "B miss %s%s" % (" ".join(bits) or "none", note)
    return "B hold%s" % note


def prior_c():
    if "A" not in STATE["parts_done"] or "D" not in STATE["parts_done"]:
        return "C na unfinished"
    eds = []
    hard = False
    soft = False
    bits = []
    for name, src, _mp, _code in COPIES:
        copy = end_of("D", name)
        rep = end_of("A", src)
        eds.extend((copy, rep))
        pair = (copy["ending"] if copy else "missing", rep["ending"] if rep else "missing")
        noflip = ("NO-FLIP-HIGH", "NO-FLIP-LOW")
        if copy and rep and copy["ending"] == "LINE" and rep["ending"] == "LINE":
            diff = abs(copy["mid"] - rep["mid"])
            if diff > 0.0002:
                hard = True
                bits.append("%s %.6f" % (name, diff))
        elif pair[0] == "LINE" and pair[1] in noflip or pair[1] == "LINE" and pair[0] in noflip:
            hard = True
            bits.append("%s %s %s" % (name, pair[0], pair[1]))
        elif pair[0] in noflip and pair[1] in noflip and pair[0] != pair[1]:
            hard = True
            bits.append("%s %s %s" % (name, pair[0], pair[1]))
        elif not (copy and rep and copy["ending"] == "LINE" and rep["ending"] == "LINE"):
            soft = True
            bits.append("%s %s %s" % (name, pair[0], pair[1]))
    note = mono_suffix(eds)
    if hard:
        return "C miss %s%s" % (" ".join(bits), note)
    if soft:
        return "C na %s%s" % (" ".join(bits), note)
    return "C hold%s" % note


def prior_d():
    if "A" not in STATE["parts_done"]:
        return "D na unfinished"
    b20 = end_of("A", "B20")
    eds = [end_of("A", name) for name in REP_NAMES]
    note = mono_suffix(eds)
    if b20 is None or b20["ending"] != "LINE":
        return "D na B20 %s%s" % (fmt_end(b20), note)
    thr = b20["mid"] - 0.0005
    hard = False
    soft = False
    bits = []
    for name in REP_NAMES:
        if name == "B20":
            continue
        ed = end_of("A", name)
        if ed and ed["ending"] == "LINE" and ed["mid"] < thr:
            hard = True
            bits.append("%s %.6f" % (name, ed["mid"]))
        elif ed and ed["ending"] == "NO-FLIP-LOW":
            hard = True
            bits.append(name)
        elif ed and (ed["ending"] == "NO-FLIP-HIGH" or (ed["ending"] == "LINE" and ed["mid"] >= thr)):
            continue
        else:
            soft = True
            bits.append("%s %s" % (name, fmt_end(ed)))
    if hard:
        return "D miss %s%s" % (" ".join(bits), note)
    if soft:
        return "D na %s%s" % (" ".join(bits), note)
    return "D hold %.6f%s" % (thr, note)


def prior_e():
    if "A" not in STATE["parts_done"]:
        return "E na unfinished"
    b20 = end_of("A", "B20")
    eds = [end_of("A", name) for name in REP_NAMES]
    note = mono_suffix(eds)
    rels = []
    for name in REP_NAMES:
        if name == "B20":
            continue
        rels.append((name, compare(b20, end_of("A", name))))
    if any(rel == "na" for _name, rel in rels) or any(rel == "tie" for _name, rel in rels):
        return "E na %s%s" % (" ".join("%s %s" % item for item in rels), note)
    if any(rel != "below" for _name, rel in rels):
        return "E miss %s%s" % (" ".join("%s %s" % item for item in rels if item[1] != "below"), note)
    return "E hold%s" % note


def prior_floor(letter, parts, names_of, floor):
    if not set(parts) <= STATE["parts_done"]:
        return "%s na unfinished" % letter
    eds = []
    for part in parts:
        for name in names_of(part):
            eds.append(end_of(part, name))
    note = mono_suffix(eds)
    hard = False
    soft = False
    bits = []
    for ed in eds:
        if ed and ed["ending"] == "LINE" and ed["mid"] >= floor:
            continue
        if ed and ed["ending"] == "NO-FLIP-HIGH":
            continue
        if ed and ed["ending"] == "LINE" and ed["mid"] < floor:
            hard = True
            bits.append("%s %.6f" % (ed["name"], ed["mid"]))
        elif ed and ed["ending"] == "NO-FLIP-LOW":
            hard = True
            bits.append(ed["name"])
        else:
            soft = True
            bits.append("%s %s" % (ed["name"] if ed else "?", fmt_end(ed)))
    if hard:
        return "%s miss %s%s" % (letter, " ".join(bits), note)
    if soft:
        return "%s na %s%s" % (letter, " ".join(bits), note)
    return "%s hold%s" % (letter, note)


def prior_h():
    if "A" not in STATE["parts_done"] or "C" not in STATE["parts_done"]:
        return "H na unfinished"
    xs = []
    ys = []
    eds = []
    for name in REP_NAMES:
        one = end_of("C", name)
        over = end_of("A", name)
        eds.extend((one, over))
        if one and over and one["ending"] == "LINE" and over["ending"] == "LINE":
            xs.append(one["mid"])
            ys.append(over["mid"])
    note = mono_suffix(eds)
    if len(xs) < 16:
        return "H na n %d%s" % (len(xs), note)
    rho = spearman(xs, ys)
    if rho is None:
        return "H na spread n %d%s" % (len(xs), note)
    if rho >= 0.8:
        return "H hold %.6f n %d%s" % (rho, len(xs), note)
    return "H miss %.6f n %d%s" % (rho, len(xs), note)


def prior_i():
    if "A" not in STATE["parts_done"] or "C" not in STATE["parts_done"]:
        return "I na unfinished"
    b20a = end_of("A", "B20")
    b20c = end_of("C", "B20")
    eds = [end_of(part, name) for part in ("A", "C") for name in REP_NAMES]
    note = mono_suffix(eds)
    if b20a is None or b20c is None or b20a["ending"] != "LINE" or b20c["ending"] != "LINE":
        return "I na B20%s" % note
    ratios = []
    for name in REP_NAMES:
        if name == "B20":
            continue
        s1 = shift_value(end_of("C", name), b20c)
        s2 = shift_value(end_of("A", name), b20a)
        if s1 is None or s2 is None or s1 < 0.002:
            continue
        ratios.append((name, s2 / s1))
    if len(ratios) < 3:
        return "I na n %d%s" % (len(ratios), note)
    bad = ["%s %.6f" % (name, ratio) for name, ratio in ratios if ratio < 0.45 or ratio > 0.85]
    if bad:
        return "I miss %s%s" % (" ".join(bad), note)
    return "I hold n %d%s" % (len(ratios), note)


def prior_j():
    if "A" not in STATE["parts_done"] or "B" not in STATE["parts_done"]:
        return "J na unfinished"
    xs = []
    ys = []
    slopes = []
    eds = []
    for name in REP_NAMES:
        dial = STATE["dials"].get(name)
        over = end_of("A", name)
        eds.append(over)
        if not dial or dial["dial"] is None or over is None or over["ending"] != "LINE":
            continue
        xs.append(dial["dial"])
        ys.append(over["mid"])
        if dial["slope"]:
            slopes.append(name)
    note = mono_suffix(eds)
    slope = (" SLOPE-CROSSED " + " ".join(slopes)) if slopes else ""
    if len(xs) < 8:
        return "J na n %d%s%s" % (len(xs), note, slope)
    rho = spearman(xs, ys)
    if rho is None:
        return "J na spread n %d%s%s" % (len(xs), note, slope)
    if rho <= -0.8:
        return "J hold %.6f n %d%s%s" % (rho, len(xs), note, slope)
    return "J miss %.6f n %d%s%s" % (rho, len(xs), note, slope)


def prior_k():
    if "B" not in STATE["parts_done"]:
        return "K na unfinished"
    probes = probes_of("B")
    if len(probes) != 20:
        return "K na probes %d" % len(probes)
    soft = []
    hard = []
    for probe in probes:
        if probe["status"] in ("START-FAILED", "CAP-HIT"):
            soft.append("%s %s" % (probe["name"], probe["status"]))
            continue
        stuck = probe.get("stuck") or []
        not_erased = [cell for cell in TARGETS if probe["fates"].get(cell) == "NOT ERASED"]
        if not stuck or not_erased:
            hard.append("%s stuck %d open %d" % (probe["name"], len(stuck), len(not_erased)))
    if soft:
        return "K na %s" % " ".join(soft)
    if hard:
        return "K miss %s" % " ".join(hard)
    return "K hold"


def score_letter3():
    lines = score_reports()
    lines.append(prior_a())
    lines.append(prior_b())
    lines.append(prior_c())
    lines.append(prior_d())
    lines.append(prior_e())
    lines.append(prior_floor("F", ("A", "D"), lambda part: COPY_NAMES if part == "D" else REP_NAMES, 0.980))
    lines.append(prior_floor("G", ("C",), lambda _part: REP_NAMES, 0.965))
    lines.append(prior_h())
    lines.append(prior_i())
    lines.append(prior_j())
    lines.append(prior_k())
    return lines


def parse_marks(text):
    found = None
    for line in text.splitlines():
        parts = [part.strip() for part in line.strip().strip("|").split("|")]
        if len(parts) == len(PRIORS) and parts and all(part in ("T", "F") for part in parts):
            found = dict(zip(PRIORS, parts))
    return found


def write_preamble():
    body = "\n".join([
        "# OUTCOME — triple_backgrounds",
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


def decide_verdict():
    if STATE["stop"] or not STATE["replay_ok"]:
        return "INCONCLUSIVE"
    if STATE["cap"] and not STATE["part_b_done"]:
        return "INCONCLUSIVE"
    return "READ"


def write_outcome(stamp, wall):
    try:
        letter3 = score_letter3()
    except Exception:
        letter3 = ["SCORE FAIL", traceback.format_exc()]
        STATE["verdict"] = "INCONCLUSIVE"
    if STATE["verdict"] is None:
        STATE["verdict"] = decide_verdict()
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
    lines = ["# OUTCOME — triple_backgrounds", "", READINGS.rstrip(), "",
             "Seal %s" % HASH, "Marks %s" % MARKS_HASH, "Verdict %s" % STATE["verdict"],
             "Wall %.3f s" % wall, "ET %s" % stamp, "Relaxations %d" % STATE["runs"]]
    if STATE["stop"]:
        lines.append("Stop %s" % STATE["stop"])
    if STATE["cap"]:
        lines.append("Cap part B finished %s" % ("yes" if STATE["part_b_done"] else "no"))
    lines.append("Python %s" % sys.version.split()[0])
    lines.append("NumPy %s" % np.__version__)
    lines.append("Threads %s" % THREADS)
    lines.append("Library %s" % (STATE["library"] or "-"))
    lines.append("Script %s" % (STATE["script"] or "-"))
    lines.append("g %s" % ("-" if STATE["g096"] is None else "%.16f" % STATE["g096"]))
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
    if exists(SESSION):
        digest, raw = sha_path(SESSION)
        n, cr, lf = counts(raw)
        print("SESSION %s bytes %d CR %d LF %d" % (digest, n, cr, lf), flush=True)
    raise SystemExit(code)


def run():
    global HASH, MARKS_HASH, SESS, T0
    if exists(OUTCOME) or exists(SESSION):
        print("REFUSE outcome or session exists", flush=True)
        raise SystemExit(2)
    T0 = time.time()
    digest, raw = sha_path(LETTER)
    n, cr, lf = counts(raw)
    HASH = digest
    print("SEAL %s bytes %d CR %d LF %d" % (digest, n, cr, lf), flush=True)
    mdigest, mraw = sha_path(MARKS)
    mn, mcr, mlf = counts(mraw)
    MARKS_HASH = mdigest
    print("MARKS %s bytes %d CR %d LF %d" % (mdigest, mn, mcr, mlf), flush=True)
    SESS = open(SESSION, "w", encoding="utf-8", newline="\n")
    emit("SEAL %s" % HASH)
    emit("MARKS %s" % MARKS_HASH)
    require(HASH == EXPECT_LETTER and (n, cr, lf) == LETTER_COUNTS, "letter hash")
    require(MARKS_HASH == EXPECT_MARKS and (mn, mcr, mlf) == MARKS_COUNTS, "marks hash")
    write_preamble()
    emit("READINGS written")
    emit("ORDER code check before the library check")
    STATE["marks"] = parse_marks(open(MARKS, "r", encoding="utf-8").read())
    require(STATE["marks"] is not None and len(STATE["marks"]) == 11, "marks parse")
    emit("MARK ROW %s" % " ".join("%s=%s" % (key, STATE["marks"][key]) for key in PRIORS))
    got, _raw = sha_path(__file__)
    STATE["script"] = got
    emit("PYTHON %s" % sys.version.split()[0])
    emit("NUMPY %s" % np.__version__)
    emit("THREADS %s" % THREADS)
    arrays = check_files()
    code_check()
    load_library()
    library_check()
    clean = settings_check(arrays["GROUND_chiralA_H05.npy"])
    STATE["clean"] = clean
    ground, ground_rec, tilt = build_bases(arrays["PARKED_3x2_t060.npy"], arrays["GROUND_chiralA_H05.npy"], clean)
    cache = {}
    b06 = get_pattern("B06", clean, ground, tilt, cache)
    stiffness_check(ground, ground_rec, b06, clean)
    mark = time.time()
    for row in ANCHORS:
        run_anchor(row, clean, ground, tilt, cache)
    mark = pace("anchors", mark)
    emit("SCRIPT %s" % STATE["script"])
    emit("LETTER0 PASS")
    run_bisect_part("A", REP_NAMES, (0.978, 0.996), True)
    run_part_b()
    run_bisect_part("C", REP_NAMES, (0.960, 0.985), False)
    run_bisect_part("D", COPY_NAMES, (0.978, 0.996), True)
    letter2()
    pace("end", mark)
    finish(0)


def judged_lines(rows):
    return [line for line in rows if len(line) > 1 and line[0] in PRIORS and line[1] == " "]


def selftest():
    if exists(OUTCOME) or exists(SESSION):
        print("SELFTEST FAIL outcome or session exists")
        raise SystemExit(1)
    errs = table_errors()
    digest, raw = sha_path(LETTER)
    if digest != EXPECT_LETTER or counts(raw) != LETTER_COUNTS:
        errs.append("letter hash")
    digest, raw = sha_path(MARKS)
    if digest != EXPECT_MARKS or counts(raw) != MARKS_COUNTS:
        errs.append("marks hash")
    marks = parse_marks(open(MARKS, "r", encoding="utf-8").read())
    if marks is None or "".join(marks[k] for k in PRIORS) != "TTTTTTTTFTT":
        errs.append("marks row")
    rho = spearman([1.0, 2.0, 3.0], [3.0, 2.0, 1.0])
    if rho is None or abs(rho + 1.0) > 1e-12:
        errs.append("spearman %s" % rho)
    if spearman([1.0, 1.0, 1.0], [4.0, 5.0, 6.0]) is not None:
        errs.append("spearman spread")
    if dx_of(2.0, 2.0) != math.inf or dx_of(1.0, 2.0) != math.inf:
        errs.append("dx inf")
    if abs(dx_of(3.0, 1.0) - (1.0 / ((3.0 - 1.0) / (TP - 6.2)))) > 1e-12:
        errs.append("dx finite")
    lo, hi = 0.978, 0.996
    n = 0
    while hi - lo > 0.0001:
        hi = (lo + hi) / 2.0
        n += 1
    if n != 8 or not (hi - lo <= 0.0001):
        errs.append("halve A %d" % n)
    lo, hi = 0.960, 0.985
    n = 0
    while hi - lo > 0.0001:
        hi = (lo + hi) / 2.0
        n += 1
    if n != 8:
        errs.append("halve C %d" % n)
    reset_measure()
    try:
        rows = score_letter3()
        judged = judged_lines(rows)
        if [line[0] for line in judged] != list(PRIORS):
            errs.append("empty order %s" % "".join(line[0] for line in judged))
        for line in judged:
            if line.split()[1] != "na":
                errs.append("empty status %s" % line[:40])
        for line in rows:
            if line not in judged and len(line) > 1 and line[0] in PRIORS and line[1] == " ":
                errs.append("report judged %s" % line[:40])
    except Exception as ex:
        errs.append("empty score %s" % ex)
    reset_measure()
    STATE["parts_done"] = set(("A", "B", "C", "D"))
    STATE["part_b_done"] = True
    for name in REP_NAMES:
        STATE["ends"]["A"][name] = {"name": name, "ending": "LINE", "lo": 0.98995, "hi": 0.99005, "mid": 0.990, "flags": [], "held_targets": "none"}
        STATE["ends"]["C"][name] = {"name": name, "ending": "LINE", "lo": 0.96995, "hi": 0.97005, "mid": 0.970, "flags": [], "held_targets": "none"}
        STATE["dials"][name] = {"stuck": [(6, 0)], "dx": {(6, 0): 1.0}, "dk": {(6, 0): 1.0}, "dial": 1.0, "dial_min": 1.0, "slope": False,
                                "kb": {rung: dict((bond, 1.0) for bond in KB_BONDS) for rung in ("6.2", "2pi", "Return")}}
    for name, src, _mp, _code in COPIES:
        STATE["ends"]["D"][name] = {"name": name, "ending": "LINE", "lo": 0.98995, "hi": 0.99005, "mid": 0.990, "flags": [], "held_targets": "none"}
    try:
        rows = score_letter3()
        judged = dict((line[0], line) for line in judged_lines(rows))
        if [line[0] for line in judged_lines(rows)] != list(PRIORS):
            errs.append("constant order")
        if not judged.get("H", "").startswith("H na") or "spread" not in judged.get("H", ""):
            errs.append("constant H %s" % judged.get("H"))
        if not judged.get("J", "").startswith("J na") or "spread" not in judged.get("J", ""):
            errs.append("constant J %s" % judged.get("J"))
    except Exception as ex:
        errs.append("constant score %s" % ex)
    if exists(OUTCOME) or exists(SESSION):
        errs.append("selftest wrote")
    print("SELFTEST", "PASS" if not errs else "FAIL", "bad", len(errs))
    for err in errs:
        print(err)
    raise SystemExit(0 if not errs else 1)


if __name__ == "__main__":
    if os.environ.get("TB_MODE") == "selftest":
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
