"""averaged_dial runner. Draft 2, sealed letter e148016a…0c62. The letter is not edited.

New code: the pair class table and its hash, pair fates (empty cell EMPTY/WRITTEN),
the averaged dial (AD1, AD2, AD3, MAX, MIN) and the CLEAN rule, the strata and
the A–L scoring. Reused from the sealed triple_backgrounds runner where the rule
is the same: thread pin, shift, relax wrapper, one turn, the overshoot, the
anisotropic Setting, g on 400001 points, buffer hash, the one-widening bisection,
and the unmodified library-check launch.

os sets the four thread counts and nothing else. subprocess, time, datetime, sys,
and traceback launch the library check and write the log. Nothing else is imported.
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
TRIPLE = r"C:\Users\Georg\wren-local\lab\triple_backgrounds"


def join(name):
    return HERE + _SEP + name


def exists(path):
    try:
        handle = open(path, "rb")
    except FileNotFoundError:
        return False
    handle.close()
    return True


LETTER = join("PREDICTION_averaged_dial_draft2.md")
MARKS = join("MARKS_averaged_dial.md")
OUTCOME = join("OUTCOME_averaged_dial.md")
SESSION = join("SESSION_averaged_dial.md")
TRIPLE_OUTCOME = TRIPLE + _SEP + "OUTCOME_triple_backgrounds.md"
EXPECT_LETTER = "e148016a6a4bfe327b87bbd93324bd4cb2b66b67d6f1714fe3addc1b4c9a0c62"
EXPECT_MARKS = "cf6ee7b5774ca035b960d9f6212dd8f434ec4878e8e4fda6af54af4a3dc7b819"
EXPECT_TABLE = "73a3ef2990f28abc9a4ad4fb1550874504b7bb4595a39542f09cc9ef43a73256"
EXPECT_MARK_ROW = "TFTTFTTFTFTT"
LETTER_COUNTS = (60117, 0, 749)
MARKS_COUNTS = (1026, 0, 33)
PRIORS = "ABCDEFGHIJKL"
EXPECT_G = 1.6666666666648284
GROUND_ISO = -1112.453238188528
GROUND_ANISO = -1011.508626095871
B06_E = -993.742385165063
N = 12
NB = 288
RATIO = 0.817
TAU0 = 0.96
TP = 2 * math.pi
CAP_START = 3 * 3600 - 600
LINE = ((6, 0), (6, 4), (6, 8))
PAIR_TARGETS = ((6, 0), (6, 8))
EMPTY = (6, 4)
BG = ((2, 0), (2, 4), (2, 8), (10, 0), (10, 4), (10, 8))
BG_SET = set(BG)
PAIR_RAISED = (10, 202)
TRIPLE_RAISED = (10, 106, 202)
PAIR_LAB = "H(5,0) +1, H(6,0) -1, H(5,8) +1, H(6,8) -1"
TRIPLE_LAB = "H(5,0) +1, H(6,0) -1, H(5,4) +1, H(6,4) -1, H(5,8) +1, H(6,8) -1"
SLIP_OF = {(6, 0): 10, (6, 4): 106, (6, 8): 202}
KB_BONDS = (10, 106, 202, 12, 108, 204)
DRIVE = ((12, -1), (108, -1), (204, -1))
BOND_MIRROR = {10: 202, 202: 10, 106: 106, 12: 204, 204: 12, 108: 108}
B06_SET = (1, 2, 5, 6, 41, 42, 45, 46, 53, 54, 57, 58, 89, 90, 101, 102, 133, 134, 137, 138)
KB_GROUND = {10: 1.741657373, 106: 1.741657373, 202: 1.741657373, 12: 1.741657373, 108: 1.741657373, 204: 1.741657373}
KB_B06 = {10: 1.501697084, 106: 1.466960987, 202: 1.470858523, 12: 1.466960987, 108: 1.501697084, 204: 1.470858523}
A_LO, A_HI = 0.984, 0.998
C_LO, C_HI = 0.965, 0.990
D_TRIPLE_LO, D_TRIPLE_HI = 0.978, 0.996
DIAL_LEVEL = 0.990
E_LEVEL = 0.985
WIDE_LO, WIDE_HI = 0.960, 0.998
REPEAT_KNOWN = {"P-none": 0.980586, "P-full": 0.975820, "B20": 0.985699}
COPY_OF = (("K1", "P05"), ("K2", "P20"))
MEASURED = ("000000", "111111", "111000", "100011", "101010")
SYM_UNMEASURED = (
    "000010", "000101", "000111", "010000", "010010", "010101",
    "010111", "101000", "101101", "101111", "111010", "111101",
)
SIXTH = ("100001", "110001", "110011")
EXPECT_STRATA = {
    (0, 0): ("P09", "P10"),
    (1, 0): ("P11", "P12"),
    (1, 1): ("P01", "P02", "P05", "P06", "P17", "P18"),
    (2, 1): ("P03", "P04", "P07", "P08", "P19", "P20"),
    (2, 2): ("P13", "P14"),
    (3, 2): ("P15", "P16"),
}
EXPECT_NALL = frozenset((("P02", "P17"), ("P05", "P18"), ("P04", "P19"), ("P07", "P20")))
EXPECT_WORST = (34, 29, 24, 20, 16)
TB_REPS = (
    ("B01", "000000"), ("B02", "100000"), ("B03", "000100"), ("B04", "110000"),
    ("B05", "100100"), ("B06", "100010"), ("B07", "000110"), ("B08", "111000"),
    ("B09", "110100"), ("B10", "101010"), ("B11", "100110"), ("B12", "100011"),
    ("B13", "000111"), ("B14", "111100"), ("B15", "110110"), ("B16", "110101"),
    ("B17", "100111"), ("B18", "111110"), ("B19", "110111"), ("B20", "111111"),
)
B12_DX = {(6, 0): 2.580754576971, (6, 4): 0.268630494580, (6, 8): 0.268630494577}
B12_K2 = {10: 0.902053951796, 106: 0.386072744130, 202: 0.386072744129}
FILES = {
    "SHAPE_LIB.py": (TAU, "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75"),
    "SHAPE_LIB_CHECK.py": (TAU, "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77"),
    "PLAIN_FFXY_PROBE.py": (TAU, "f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a"),
    "PARKED_2x2.npy": (TAU, "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857"),
    "drawing_card_v2.py": (TAU, "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332"),
    "GROUND_chiralA_H05.npy": (TAU, "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e"),
    "PARKED_3x2_t060.npy": (TAU, "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d"),
    "OUTCOME_triple_backgrounds.md": (TRIPLE, "8cc885b4686ea8f82e2c3fe7555b33b6800f6fbd42efae0d4ebda1ddc0117d88"),
    "AD_REF.py": (HERE, "8f60228307936f63685bde49b5a1c1e0b3f118d7d6c9d0bc82196e64c4e7d963"),
    "AD_REF.out": (HERE, "1803ca639340b18f3b6ed1921af3cb69f043925017d30b6c3492d10f0d5c903d"),
    "AD_ANCHORS.py": (HERE, "f5df924652114e09accb9a31fc78d9117291b0aae17eed04d7da35ab1156c5f7"),
    "AD_ANCHORS.out": (HERE, "3bef281574ab989ce2f9da07e4527c2a5ccca71dd499ddfcfbaf72c276ac4df1"),
}
BUFFERS = {
    "GROUND_chiralA_H05.npy": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "PARKED_3x2_t060.npy": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
EXPECT_SCORER = {
    ("dx", "over", "all"): "-0.632", ("dx", "one", "all"): "-0.663",
    ("dx", "over", "nob10"): "-0.782", ("dx", "one", "nob10"): "-0.817",
    ("dk", "over", "all"): "-0.683", ("dk", "one", "all"): "-0.752",
    ("dk", "over", "nob10"): "-0.630", ("dk", "one", "nob10"): "-0.710",
    ("k2", "over", "all"): "-0.668", ("k2", "one", "all"): "-0.736",
    ("k2", "over", "nob10"): "-0.630", ("k2", "one", "nob10"): "-0.710",
    ("max", "over", "all"): "0.006", ("max", "one", "all"): "0.035",
    ("max", "over", "nob10"): "-0.092", ("max", "one", "nob10"): "-0.058",
    ("n2", "over", "all"): "-0.867", ("n2", "one", "all"): "-0.828",
}
BOOT_LABELS = (
    ("overshoot", "N2", "averaged_dial overshoot AD1 minus N2"),
    ("overshoot", "Ns", "averaged_dial overshoot AD1 minus Ns"),
    ("one-turn", "N2", "averaged_dial one-turn AD1 minus N2"),
    ("one-turn", "Ns", "averaged_dial one-turn AD1 minus Ns"),
)

L = None
SESS = None
HASH = None
MARKS_HASH = None
IN_FINISH = False
T0 = None
STATE = {}


def fresh_state():
    return {
        "stop": None, "runs": 0, "verdict": None, "library": None, "script": None,
        "g096": None, "replay_ok": True, "marks": None, "patterns": {}, "probes": [],
        "letter2": [], "cap": False, "parts_done": set(), "ends": {"A": {}, "C": {}, "D": {}},
        "dials": {}, "parte": {}, "max_release": None, "anchor_start": {}, "anchor_table": {},
        "line_stop": False, "clean_setting": None,
    }


STATE.update(fresh_state())


def reset_measure():
    STATE.clear()
    STATE.update(fresh_state())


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
        emit("CAP reached at runs %d; Letter 1 stops starting probes" % STATE["runs"])
        return False
    return True


def save_progress(tag):
    emit("PART %s SAVED" % tag)
    if SESS is not None:
        SESS.flush()
    if exists(SESSION):
        raw = open(SESSION, "rb").read()
        open(join("progress_%s.log" % tag), "wb").write(raw)
        emit("PROGRESS %s bytes %d" % (tag, len(raw)))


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


def code_of_cells(cells):
    have = set(cells)
    return "".join("1" if cell in have else "0" for cell in BG)


def decode(code):
    return tuple(cell for cell, bit in zip(BG, code) if bit == "1")


def mirror_code(code):
    bits = list(code)
    bits[0], bits[2] = bits[2], bits[0]
    bits[3], bits[5] = bits[5], bits[3]
    return "".join(bits)


def counts_of(code):
    bits = [bit == "1" for bit in code]
    n2 = bits[0] + bits[1] + bits[2]
    ns = bits[0] + bits[2]
    n10 = bits[3] + bits[4] + bits[5]
    return n2, ns, n10, n2 + n10


def combinations(items, k):
    items = list(items)
    if k == 0:
        yield ()
        return
    for i in range(len(items)):
        head = items[i]
        for tail in combinations(items[i + 1:], k - 1):
            yield (head,) + tail


def build_reps():
    corners = [(2, 0), (2, 8), (10, 0), (10, 8)]
    middle = [(2, 4), (10, 4)]
    questions = (
        ("Q1", ((2, 0),)),
        ("Q2", ((2, 0), (10, 0), (10, 8))),
        ("Q3", ((10, 0),)),
        ("Q4", ((2, 0), (2, 8), (10, 0))),
        ("Q5", ((2, 0), (10, 0))),
    )
    reps = []
    for _qn, qc in questions:
        base = list(qc)
        for s in ((0, 0), (0, 1), (1, 0), (1, 1)):
            extra = [cell for cell, on in zip(middle, s) if on]
            reps.append(("P%02d" % (len(reps) + 1), code_of_cells(base + extra)))
    return reps, corners


def class_rows():
    classes = []
    seen = set()
    for i in range(63, -1, -1):
        code = format(i, "06b")
        if code in seen:
            continue
        other = mirror_code(code)
        group = tuple(sorted({code, other}, reverse=True))
        seen.add(code)
        seen.add(other)
        classes.append(group)
    return classes


def table_blob(reps):
    copy_lines = ["%s 8-y %s" % (pid, mirror_code(dict(reps)[pid])) for _kid, pid in COPY_OF]
    body = "\n".join("%s %s" % (pid, code) for pid, code in reps)
    return body + "\n" + "\n".join(copy_lines), copy_lines


def strata_of(reps):
    grouped = {}
    for pid, code in reps:
        n2, ns, _n10, _nall = counts_of(code)
        grouped.setdefault((n2, ns), []).append(pid)
    return grouped


def pair_count(grouped):
    return sum(len(members) * (len(members) - 1) // 2 for members in grouped.values())


def table_errors():
    errs = []
    try:
        drive = tuple((H(x, y), -1) for x, y in LINE)
        slips = tuple(H(x - 1, y) for x, y in LINE)
        if drive != DRIVE:
            errs.append("drive %s" % (drive,))
        if slips != (10, 106, 202):
            errs.append("slip %s" % (slips,))
        if face_set((6, 0)) != frozenset((5, 6, 137, 138)):
            errs.append("faces 6,0")
        b06_cells = tuple(sorted(set(LINE + decode("100010"))))
        if face_union(b06_cells) != B06_SET:
            errs.append("b06 set")
        if len(overshoot_steps()) != 41:
            errs.append("overshoot steps")
        classes = class_rows()
        ones = [group for group in classes if len(group) == 1]
        twos = [group for group in classes if len(group) == 2]
        fixed = sum(1 for i in range(64) if mirror_code(format(i, "06b")) == format(i, "06b"))
        if not (len(classes) == 40 and len(ones) == 16 and len(twos) == 24 and fixed == 16):
            errs.append("classes %d %d %d %d" % (len(classes), len(ones), len(twos), fixed))
        if (64 + fixed) // 2 != 40:
            errs.append("burnside")
        reps, _corners = build_reps()
        if len(reps) != 20 or len({code for _pid, code in reps}) != 20:
            errs.append("rep count")
        rep_map = dict(reps)
        for pid, code in reps:
            other = mirror_code(code)
            if not (other != code and code > other):
                errs.append("rep larger %s" % pid)
            if code in MEASURED:
                errs.append("rep measured %s" % pid)
        blob, copy_lines = table_blob(reps)
        if copy_lines != ["P05 8-y 001101", "P20 8-y 011011"]:
            errs.append("copies %s" % copy_lines)
        if blob.endswith("\n") or blob.count("\n") != 21:
            errs.append("blob shape %d" % blob.count("\n"))
        digest = hashlib.sha256(blob.encode("utf-8")).hexdigest()
        if digest != EXPECT_TABLE:
            errs.append("table hash %s" % digest)
        got = strata_of(reps)
        for key, members in EXPECT_STRATA.items():
            if tuple(got.get(key, ())) != members:
                errs.append("stratum %s %s" % (key, got.get(key)))
        if pair_count(got) != 34:
            errs.append("pairs %d" % pair_count(got))
        by_n2 = {}
        by_ns = {}
        for pid, code in reps:
            n2, ns, _n10, _nall = counts_of(code)
            by_n2.setdefault(n2, []).append(pid)
            by_ns.setdefault(ns, []).append(pid)
        if pair_count(by_n2) != 58 or pair_count(by_ns) != 78:
            errs.append("other pairs %d %d" % (pair_count(by_n2), pair_count(by_ns)))
        cnt = {pid: counts_of(code) for pid, code in reps}
        same = []
        for members in got.values():
            for i in range(len(members)):
                for j in range(i + 1, len(members)):
                    a, b = members[i], members[j]
                    if cnt[a][3] == cnt[b][3]:
                        same.append((a, b))
        if frozenset(same) != EXPECT_NALL:
            errs.append("nall %s" % (same,))
        ids = [pid for pid, _code in reps]
        worst = []
        for k in range(5):
            best = None
            for drop in combinations(ids, k):
                dset = set(drop)
                n = 0
                for members in got.values():
                    m = sum(1 for pid in members if pid not in dset)
                    n += m * (m - 1) // 2
                if best is None or n < best:
                    best = n
            worst.append(best)
        if tuple(worst) != EXPECT_WORST:
            errs.append("worst %s" % (worst,))
        measured_reps = []
        for code in MEASURED:
            measured_reps.append(max(code, mirror_code(code)))
        if tuple(measured_reps) != MEASURED:
            errs.append("measured reps")
        rep_codes = {code for _pid, code in reps}
        if any(code in rep_codes for code in SYM_UNMEASURED + SIXTH + MEASURED):
            errs.append("not-run overlap")
        if len(set(SYM_UNMEASURED)) != 12 or any(mirror_code(code) != code for code in SYM_UNMEASURED):
            errs.append("symmetric")
        covered = set(rep_codes) | set(SYM_UNMEASURED) | set(SIXTH) | set(MEASURED)
        class_reps = {group[0] for group in classes}
        if covered != class_reps or len(covered) != 40:
            errs.append("cover %d" % len(covered))
    except Exception as ex:
        errs.append("table %s" % ex)
    return errs


def anchor_ids():
    return ["P%02d" % i for i in range(1, 21)] + ["K1", "K2", "P-none", "P-full", "B20"]


def parse_anchor_block(text, marker):
    start = text.index(marker)
    rows = []
    for line in text[start:].splitlines():
        parts = line.split()
        if len(parts) != 5:
            continue
        name, code, e1, e2, e3 = parts
        if name not in anchor_ids() or len(code) != 6 or any(bit not in "01" for bit in code):
            continue
        rows.append((name, code, e1, e2, e3))
        if len(rows) == 25:
            break
    return rows


def anchor_errors():
    errs = []
    try:
        letter = open(LETTER, "r", encoding="utf-8").read()
        desk = open(join("AD_ANCHORS.out"), "r", encoding="utf-8").read()
        letter_rows = parse_anchor_block(letter, "The anchor table")
        desk_rows = parse_anchor_block(desk, "anchor table (start E")
        if letter_rows != desk_rows:
            errs.append("anchor tables differ %d %d" % (len(letter_rows), len(desk_rows)))
        names = [row[0] for row in letter_rows]
        if names != anchor_ids():
            errs.append("anchor names %s" % names)
        if PAIR_LAB not in desk or TRIPLE_LAB not in desk:
            errs.append("anchor labels missing")
        if "B20    triple" not in desk and "B20    triple  111111" not in desk:
            if "B20    triple" not in desk.replace("  ", " "):
                errs.append("b20 kind")
    except Exception as ex:
        errs.append("anchor parse %s" % ex)
    return errs


def anchor_rows():
    text = open(LETTER, "r", encoding="utf-8").read()
    rows = []
    for name, code, e1, e2, e3 in parse_anchor_block(text, "The anchor table"):
        kind = "triple" if name == "B20" else "pair"
        rows.append((name, kind, code, float(e1), float(e2), float(e3), e1, e2, e3))
    return rows


def H_geometry_ok():
    return H(6, 0) == 12 and H(6, 4) == 108 and H(6, 8) == 204 and H(5, 0) == 10 and H(5, 4) == 106 and H(5, 8) == 202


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


def stored_cells(kind, code):
    base = LINE if kind == "triple" else PAIR_TARGETS
    return tuple(sorted(set(base + decode(code))))


def pattern_fields(kind):
    if kind == "triple":
        return LINE, None, TRIPLE_RAISED, TRIPLE_LAB
    return PAIR_TARGETS, EMPTY, PAIR_RAISED, PAIR_LAB


def fates_of(start_faces, end_faces, targets, empty):
    start = set(start_faces)
    end = set(end_faces)
    nine = set()
    for cell in LINE + BG:
        nine |= face_set(cell)
    fates = {}
    target_set = set(targets)
    for cell in LINE + BG:
        faces = face_set(cell)
        kept = tuple(sorted(faces & end))
        if cell in target_set:
            fates[cell] = "ERASED" if not kept else "NOT ERASED"
        elif empty is not None and cell == empty:
            fates[cell] = "EMPTY" if not kept else "WRITTEN"
        else:
            before = tuple(sorted(faces & start))
            fates[cell] = "KEPT" if kept == before else "CHANGED"
    stray = tuple(sorted(face for face in end if face not in start and face not in nine))
    return fates, stray


def pass_rule(fates, stray, index, zero, capped, held_ok, targets, empty):
    other = []
    for cell in targets:
        fate = fates[cell]
        if held_ok and fate == "NOT ERASED":
            continue
        if fate != "ERASED":
            other.append("(%d,%d) %s" % (cell[0], cell[1], fate))
    if empty is not None and fates[empty] != "EMPTY":
        other.append("(%d,%d) %s" % (empty[0], empty[1], fates[empty]))
    for cell in BG:
        if fates[cell] != "KEPT":
            other.append("(%d,%d) %s" % (cell[0], cell[1], fates[cell]))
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
        return math.inf, None
    diff = k62 - k2pi
    fall = diff / (TP - 6.2)
    if math.isinf(k2pi) or not (fall > 0.0):
        return math.inf, diff
    return k2pi / fall, diff


def mean_of(values):
    if not values:
        return None
    if any(math.isinf(value) for value in values):
        return math.inf
    return sum(values) / float(len(values))


def dial_numbers(kb, targets):
    dx, dk, k2, fall = {}, {}, {}, {}
    for cell in targets:
        bond = SLIP_OF[cell]
        value, diff = dx_of(kb["6.2"][bond], kb["2pi"][bond])
        dx[cell] = value
        dk[cell] = kb["Return"][bond]
        k2[cell] = kb["2pi"][bond]
        fall[cell] = diff
    return dx, dk, k2, fall


def scored_dial(dx, dk, k2, targets):
    dxs = [dx[cell] for cell in targets]
    dks = [dk[cell] for cell in targets]
    k2s = [k2[cell] for cell in targets]
    ad1 = math.inf if any(math.isinf(value) for value in dxs) else sum(dxs) / float(len(dxs))
    finite = [value for value in dxs if not math.isinf(value)]
    return {
        "ad1": ad1,
        "ad2": sum(dks) / float(len(dks)),
        "ad3": sum(k2s) / float(len(k2s)),
        "mx": max(dxs),
        "mn": min(dxs) if finite and len(finite) == len(dxs) else (min(finite) if finite else math.inf),
    }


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


def emit_dial(probe):
    dial = probe["dial"]
    if dial is None:
        return
    stuck = " ".join("(%d,%d)" % cell for cell in dial["stuck"]) or "none"
    emit("STUCK %s %s slope %s %s" % (probe["name"], stuck, "yes" if dial["slope"] else "no", "CLEAN" if dial["clean"] else "CONTAMINATED"))
    for rung in ("6.2", "2pi", "Return"):
        text = " ".join("%d %s" % (bond, fmt_k(dial["kb"][rung][bond])) for bond in KB_BONDS)
        emit("KB %s %s %s" % (probe["name"], rung, text))
    for cell in probe["targets"]:
        if cell not in dial["dx"]:
            continue
        emit("DX %s (%d,%d) %s Dk %s K2pi %s fall %s" % (
            probe["name"], cell[0], cell[1], fmt_k(dial["dx"][cell]), fmt_k(dial["dk"][cell]),
            fmt_k(dial["k2"][cell]), fmt_k(dial["fall"][cell])))
    if dial["clean"] and dial["scored"]:
        scored = dial["scored"]
        emit("AD %s AD1 %s AD2 %s AD3 %s MAX %s MIN %s" % (
            probe["name"], fmt_k(scored["ad1"]), fmt_k(scored["ad2"]), fmt_k(scored["ad3"]),
            fmt_k(scored["mx"]), fmt_k(scored["mn"])))
    elif probe["scope"] in ("B", "E", "replay"):
        emit("AD %s unscored" % probe["name"])


def emit_probe(probe):
    if probe["status"] == "ok":
        status = "held" if probe["held"] else "slipped"
    else:
        status = probe["status"]
    emit("PROBE %s %s level %.6f %s pass %s other %s stray %s index %s zero %s E %s buf %s" % (
        probe["name"], probe["scope"], probe["level"], status, probe["passed"],
        ",".join(probe["other"]) or "none", probe["stray"] or "none", probe["index"], probe["zero"],
        "-" if probe["E"] is None else "%.12f" % probe["E"], probe["buf"] or "-"))
    cells = list(probe["targets"])
    if probe["empty"] is not None:
        cells.append(probe["empty"])
    cells.extend(BG)
    if probe["fates"]:
        emit("FATES %s %s" % (probe["name"], " ".join("(%d,%d)=%s" % (cell[0], cell[1], fate_word(probe, cell)) for cell in cells)))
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
        emit("CAP %s rung %s" % (probe["name"], probe["cap_rung"]))
    if probe["dial"]:
        emit_dial(probe)


def emit_drive(name):
    emit("DRIVE %s column 6 %s" % (name, " ".join("%d %+d" % (bond, sign) for bond, sign in DRIVE)))
    return DRIVE


def emit_raised(name, tau):
    raised = [(i, float(tau[i])) for i in range(NB) if float(tau[i]) != TAU0]
    emit("RAISED %s %s" % (name, " ".join("%d %.6f" % (i, value) for i, value in raised) or "none"))
    return raised


def guard_probe(name, level, raised_bonds):
    bonds = emit_drive(name)
    if tuple(bonds) != DRIVE:
        STATE["line_stop"] = True
        require(False, "letter1 drive %s" % name)
    tau = np.full(NB, TAU0)
    for bond in raised_bonds:
        tau[bond] = float(level)
    raised = emit_raised(name, tau)
    expect = [(bond, float(tau[bond])) for bond in raised_bonds]
    if raised != expect:
        STATE["line_stop"] = True
        require(False, "letter1 raised %s got %s" % (name, raised))
    return tau


def blank_probe(name, scope, level, pattern, overshoot):
    return {
        "name": name, "scope": scope, "level": float(level), "status": "ok", "held": None,
        "fates": {}, "passed": False, "other": [], "stray": (), "index": None, "zero": None,
        "E": None, "cross": "not turned", "buf": None, "labels": None, "set": None,
        "overshoot": overshoot, "whole": {}, "release": None, "start_ok": False,
        "start_set": None, "start_E": None, "start_index": None, "start_zero": None,
        "cap_rung": None, "dial": None, "targets": pattern["targets"], "empty": pattern["empty"],
        "kind": pattern["kind"], "code": pattern["code"],
    }


def finish_probe(probe):
    emit_probe(probe)
    STATE["probes"].append(probe)
    return probe


def run_probe(name, scope, pattern, level, overshoot, dial):
    if scope != "replay" and not letter1_open():
        return None
    tau = guard_probe(name, level, pattern["raised"])
    setting = make_setting("%s %.6f" % (name, float(level)), tau)
    _phase, rec = settle(pattern["ph"], setting)
    probe = blank_probe(name, scope, level, pattern, overshoot)
    probe.update({
        "start_set": rec["set"], "start_E": rec["E"], "start_index": rec["index"], "start_zero": rec["zero"],
    })
    if rec["capped"]:
        probe["status"] = "CAP-HIT"
        probe["cap_rung"] = "start"
        if dial:
            probe["dial"] = {"clean": False, "stuck": [], "slope": False, "kb": None, "dx": {}, "dk": {}, "k2": {}, "fall": {}, "scored": None}
        return finish_probe(probe)
    if not formed(rec, pattern["expect"]):
        probe["status"] = "START-FAILED"
        if dial:
            probe["dial"] = {"clean": False, "stuck": [], "slope": False, "kb": None, "dx": {}, "dk": {}, "k2": {}, "fall": {}, "scored": None}
        return finish_probe(probe)
    probe["start_ok"] = True
    turned = do_turn(rec["ph"], setting, dial)
    if turned["capped"]:
        probe["status"] = "CAP-HIT"
        probe["cap_rung"] = turned["rung"]
        probe["cross"] = turned["cross"]
        if dial:
            probe["dial"] = {"clean": False, "stuck": [], "slope": turned["slope"], "kb": None, "dx": {}, "dk": {}, "k2": {}, "fall": {}, "scored": None}
        return finish_probe(probe)
    ph = turned["ph"]
    net = turned["net"]
    cross = turned["cross"]
    dial_rec = None
    if dial:
        require(set(turned["snaps"]) >= set(("6.2", "2pi", "Return")), "dial snaps %s" % name)
        kb = {}
        for key in ("6.2", "2pi", "Return"):
            sph, samp = turned["snaps"][key]
            kb[key] = stiffness(sph, samp, setting)
        dx, dk, k2, fall = dial_numbers(kb, pattern["targets"])
        turn_set = tuple(int(x) for x in L.dset(ph))
        turn_fates, _stray = fates_of(pattern["expect"], turn_set, pattern["targets"], pattern["empty"])
        stuck = [cell for cell in pattern["targets"] if turn_fates[cell] == "NOT ERASED"]
        clean = turn_set == pattern["expect"] and (not turned["slope"])
        scored = scored_dial(dx, dk, k2, pattern["targets"]) if clean else None
        dial_rec = {
            "clean": clean, "stuck": stuck, "slope": turned["slope"], "kb": kb,
            "dx": dx, "dk": dk, "k2": k2, "fall": fall, "scored": scored,
        }
    if overshoot:
        over = do_overshoot(ph, setting, name)
        probe["release"] = over["release"]
        if over["capped"]:
            probe["status"] = "CAP-HIT"
            probe["cap_rung"] = over["rung"]
            probe["cross"] = cross + " || " + over["cross"]
            probe["dial"] = dial_rec
            return finish_probe(probe)
        ph = over["ph"]
        net = net + over["net"]
        cross = cross + " || " + over["cross"]
    index, zero, _ev = L.index_zero(ph, setting)
    end = tuple(int(x) for x in L.dset(ph))
    fates, stray = fates_of(pattern["expect"], end, pattern["targets"], pattern["empty"])
    held_cells = [cell for cell in pattern["targets"] if fates[cell] == "NOT ERASED"]
    whole = {}
    if overshoot:
        end_set = set(end)
        for cell in pattern["targets"]:
            if fates[cell] == "NOT ERASED":
                whole[cell] = "WHOLE" if face_set(cell) <= end_set else "PARTIAL"
    passed, other = pass_rule(fates, stray, int(index), int(zero), False, True, pattern["targets"], pattern["empty"])
    probe.update({
        "status": "ok", "held": bool(held_cells), "fates": fates, "passed": passed,
        "other": other, "stray": stray, "index": int(index), "zero": int(zero),
        "E": float(L.energy(ph, L.A0, setting)), "cross": cross, "buf": phase_buf(ph),
        "labels": labels_of(net), "set": end, "whole": whole, "dial": dial_rec,
    })
    return finish_probe(probe)


def lowest_held(probes, targets):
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


def close_bisect(name, ending, lo, hi, mid, probes, targets):
    flags = []
    if ending == "LINE":
        flags = monotone_flags(probes, lo, hi)
        emit("BISECT %s LINE lo %.6f hi %.6f mid %.6f flags %d" % (name, lo, hi, mid, len(flags)))
        for level, why in flags:
            emit("NON-MONOTONE %s level %.6f %s" % (name, level, why))
    else:
        emit("BISECT %s %s" % (name, ending))
    held = lowest_held(probes, targets)
    if held is None:
        text = "none"
    else:
        cells = " ".join("(%d,%d)" % cell for cell in targets if held["fates"].get(cell) == "NOT ERASED") or "none"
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
        return close_bisect(name, low["status"], None, None, None, probes, pattern["targets"])
    high = one(hi, False)
    if high is None:
        return None
    if high["status"] != "ok":
        return close_bisect(name, high["status"], None, None, None, probes, pattern["targets"])
    if not ((not low["held"]) and high["held"]):
        lo, hi = WIDE_LO, WIDE_HI
        emit("WIDEN %s" % name)
        low = one(lo, True)
        if low is None:
            return None
        high = one(hi, True)
        if high is None:
            return None
        if low["status"] != "ok" or high["status"] != "ok":
            status = low["status"] if low["status"] != "ok" else high["status"]
            return close_bisect(name, status, lo, hi, None, probes, pattern["targets"])
        if (not low["held"]) and (not high["held"]):
            return close_bisect(name, "NO-FLIP-HIGH", lo, hi, None, probes, pattern["targets"])
        if low["held"] and high["held"]:
            return close_bisect(name, "NO-FLIP-LOW", lo, hi, None, probes, pattern["targets"])
        if low["held"] and (not high["held"]):
            return close_bisect(name, "REVERSED", lo, hi, None, probes, pattern["targets"])
    while hi - lo > 0.0001:
        mid = (lo + hi) / 2.0
        probe = one(mid, False)
        if probe is None:
            return None
        if probe["status"] != "ok":
            return close_bisect(name, probe["status"], lo, hi, None, probes, pattern["targets"])
        if probe["held"]:
            hi = mid
        else:
            lo = mid
    return close_bisect(name, "LINE", lo, hi, (lo + hi) / 2.0, probes, pattern["targets"])


def file_path(name):
    folder, _expect = FILES[name]
    return folder + _SEP + name


def check_files():
    arrays = {}
    for name, (folder, expect) in FILES.items():
        path = folder + _SEP + name
        if not exists(path):
            emit("HASH %s FAIL missing" % name)
            stop("hash %s" % name)
        got, _raw = sha_path(path)
        if got != expect:
            emit("HASH %s FAIL %s" % (name, got))
            stop("hash %s" % name)
        emit("HASH %s PASS" % name)
    for name, expect in BUFFERS.items():
        arr = np.load(file_path(name))
        got = hashlib.sha256(np.ascontiguousarray(arr).tobytes()).hexdigest()
        if got != expect:
            emit("BUFFER %s FAIL" % name)
            stop("buffer %s" % name)
        emit("BUFFER %s PASS" % name)
        arrays[name] = np.array(arr, dtype=float, copy=True)
    return arrays


def library_check():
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
    path = file_path("SHAPE_LIB.py")
    got, _raw = sha_path(path)
    require(got == FILES["SHAPE_LIB.py"][1], "library import hash")
    if TAU not in sys.path:
        sys.path.insert(0, TAU)
    import SHAPE_LIB as lib
    L = lib
    loaded, _raw = sha_path(lib.__file__)
    require(loaded == FILES["SHAPE_LIB.py"][1], "loaded library %s" % lib.__file__)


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
    STATE["clean_setting"] = clean
    return clean


def build_bases(parked, ground, setting):
    p3, _rec = settle(parked, setting)
    require(p3 is not None, "P3")
    g, rec_g = settle(ground, setting)
    require(formed(rec_g, ()), "G form")
    require(abs(rec_g["E"] - GROUND_ANISO) <= 1e-9, "G energy")
    emit("BASE G E %.12f buf %s" % (rec_g["E"], rec_g["buf"]))
    at = L.A0.copy()
    at[16] = L.A0[16] + np.pi
    xt, _lab, capped = do_relax(p3, at, setting)
    require(not capped and xt is not None, "X tilt")
    x, rec_x = settle(xt, setting)
    require(x is not None, "X")
    emit("BASE X labels %s E %.12f" % (rec_x["labels"], rec_x["E"]))
    return g, rec_g, x


def get_pattern(name, kind, code, setting, ground, tilt, cache):
    cells = stored_cells(kind, code)
    key = (kind, cells)
    targets, empty, raised, _lab = pattern_fields(kind)
    if key in cache:
        src = cache[key]
        built = {
            "name": name, "kind": kind, "code": code, "cells": cells,
            "ph": src["ph"].copy(), "expect": src["expect"], "rec": src["rec"],
            "targets": targets, "empty": empty, "raised": raised,
        }
        cache[name] = built
        emit("PATTERN %s borrowed %s %s" % (name, kind, code))
        return built
    acc = build_sum(cells, ground, tilt)
    ph, rec = settle(acc, setting)
    expect = face_union(cells)
    require(ph is not None and formed(rec, expect), "pattern %s" % name)
    built = {
        "name": name, "kind": kind, "code": code, "cells": cells,
        "ph": ph.copy(), "expect": expect, "rec": rec,
        "targets": targets, "empty": empty, "raised": raised,
    }
    cache[key] = built
    cache[name] = built
    emit("PATTERN %s %s %s cells %s E %.12f buf %s" % (
        name, kind, code, " ".join("(%d,%d)" % cell for cell in cells), rec["E"], rec["buf"]))
    return built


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


def values_close(left, right, tol):
    if left is None or right is None:
        return False
    if math.isinf(left) or math.isinf(right):
        return math.isinf(left) and math.isinf(right)
    return abs(left - right) <= tol


def kb_match(old, fresh, tol):
    if not old or not fresh:
        return False
    for rung in ("6.2", "2pi", "Return"):
        if rung not in old or rung not in fresh:
            return False
        for bond in KB_BONDS:
            if not values_close(old[rung][bond], fresh[rung][bond], tol):
                return False
    return True


def dial_replay(setting, ground, tilt, cache):
    built = get_pattern("B12", "triple", "100011", setting, ground, tilt, cache)
    probe = run_probe("B12", "letter0", built, 0.980, False, True)
    require(probe is not None and probe["status"] == "ok", "b12 status")
    # Triple's B12 dial is the one-turn Return. Its drive bonds stay crossed, so that
    # face set is not the clean start. The published sets are the stuck cells and the
    # kept crossings. k_b and D_x pin the phase.
    require(probe["start_ok"] and tuple(probe["start_set"]) == tuple(built["expect"]), "b12 start set")
    fates = probe["fates"]
    require(all(fates.get(cell) == "NOT ERASED" for cell in LINE), "b12 targets")
    require(all(fates.get(cell) == "KEPT" for cell in BG), "b12 crossings")
    require(probe["stray"] == (), "b12 stray")
    end_set = set(probe["set"])
    missing = tuple(face for face in built["expect"] if face not in end_set)
    extra = tuple(face for face in probe["set"] if face not in set(built["expect"]))
    emit("SET B12 end %s missing %s extra %s labels %s" % (probe["set"], missing, extra, probe["labels"]))
    require(probe["dial"]["stuck"] == [(6, 0), (6, 4), (6, 8)], "b12 stuck")
    require(probe["dial"]["slope"] is False, "b12 slope")
    parsed = parse_triple_outcome(open(TRIPLE_OUTCOME, "r", encoding="utf-8").read())
    block = parsed["B12"]
    require(block["slope"] == "no", "b12 file slope")
    for cell, expect in B12_DX.items():
        require(abs(block["dx"][cell] - expect) <= 1e-12, "b12 file dx")
        require(values_close(probe["dial"]["dx"][cell], block["dx"][cell], 1e-6), "b12 dx (%d,%d)" % cell)
    for bond, expect in B12_K2.items():
        require(abs(block["kb"]["2pi"][bond] - expect) <= 1e-12, "b12 file k2")
    require(kb_match(block["kb"], probe["dial"]["kb"], 1e-9), "b12 kb")
    emit("DIALREPLAY B12 PASS set-match slope-no")


def run_anchor(row, setting, ground, tilt, cache):
    name, kind, code, start_e, turn_e, over_e, _s1, _s2, _s3 = row
    built = get_pattern(name, kind, code, setting, ground, tilt, cache)
    STATE["patterns"][name] = built
    targets, empty, _raised, lab_expect = pattern_fields(kind)
    bonds = emit_drive(name)
    require(tuple(bonds) == DRIVE, "letter0 drive %s" % name)
    raised = emit_raised(name, setting.tau)
    require(raised == [], "letter0 raised %s" % name)
    require(abs(built["rec"]["E"] - start_e) <= 1e-9, "anchor start %s" % name)
    STATE["anchor_start"][name] = built["rec"]["E"]
    STATE["anchor_table"][name] = start_e
    emit("ANCHOR START %s E %.12f buf %s" % (name, built["rec"]["E"], built["rec"]["buf"]))
    turned = do_turn(built["ph"], setting, False)
    require(not turned["capped"] and turned["ph"] is not None, "anchor turn %s" % name)
    ph = turned["ph"]
    index, zero, _ev = L.index_zero(ph, setting)
    end = tuple(int(v) for v in L.dset(ph))
    fates, stray = fates_of(built["expect"], end, targets, empty)
    passed, other = pass_rule(fates, stray, int(index), int(zero), False, False, targets, empty)
    energy = float(L.energy(ph, L.A0, setting))
    labels = labels_of(turned["net"])
    require(passed and all(fates[cell] == "ERASED" for cell in targets), "anchor pass %s %s" % (name, other))
    require(abs(energy - turn_e) <= 1e-9, "anchor end %s" % name)
    require(labels == lab_expect, "anchor labels %s %s" % (name, labels))
    emit("ANCHOR END %s E %.12f labels %s buf %s" % (name, energy, labels, phase_buf(ph)))
    emit("ANCHOR CROSS %s %s" % (name, turned["cross"]))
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
    if name == "B20":
        require(abs(start_e - (-980.853194417774)) <= 1e-9, "b20 table start")
        require(abs(turn_e - (-990.608123794710)) <= 1e-9, "b20 table turn")
        require(abs(over_e - (-990.608123794709)) <= 1e-9, "b20 table over")
    if over["release"] is None:
        emit("ANCHOR RELEASE %s none" % name)
    else:
        rel, rung, pass_name = over["release"]
        emit("ANCHOR RELEASE %s %.6f rung %s pass %s E %.12f buf %s" % (name, rel, rung, pass_name, energy2, phase_buf(over["ph"])))
    emit("ANCHOR OVER %s cross %s" % (name, over["cross"]))


def pace(label, mark):
    emit("PACE %s wall %.3f s runs %d" % (label, time.time() - mark, STATE["runs"]))
    return time.time()


def run_part_b():
    mark = time.time()
    names = ["P%02d" % i for i in range(1, 21)] + ["K1", "K2"]
    done = True
    for name in names:
        if not letter1_open():
            done = False
            emit("CAP cut before B %s" % name)
            break
        probe = run_probe(name, "B", STATE["patterns"][name], DIAL_LEVEL, False, True)
        if probe is None:
            done = False
            emit("CAP cut during B %s" % name)
            break
        STATE["dials"][name] = probe
    if done:
        STATE["parts_done"].add("B")
    pace("B", mark)
    save_progress("B")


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
    save_progress(part)


def run_part_d():
    mark = time.time()
    plan = (
        ("P-none", (C_LO, C_HI), False),
        ("P-full", (C_LO, C_HI), False),
        ("B20", (D_TRIPLE_LO, D_TRIPLE_HI), True),
    )
    done = True
    for name, bracket, overshoot in plan:
        if not letter1_open():
            done = False
            emit("CAP cut before D %s" % name)
            break
        ending = bisect(name, STATE["patterns"][name], bracket, overshoot, "D")
        if ending is None:
            done = False
            emit("CAP cut during D %s" % name)
            break
        STATE["ends"]["D"][name] = ending
    if done:
        STATE["parts_done"].add("D")
    pace("D", mark)
    save_progress("D")


def run_part_e():
    mark = time.time()
    done = True
    for i in range(1, 21):
        name = "P%02d" % i
        if not letter1_open():
            done = False
            emit("CAP cut before E %s" % name)
            break
        probe = run_probe(name, "E", STATE["patterns"][name], E_LEVEL, False, True)
        if probe is None:
            done = False
            emit("CAP cut during E %s" % name)
            break
        STATE["parte"][name] = probe
    if done:
        STATE["parts_done"].add("E")
    pace("E", mark)
    save_progress("E")


def find_probe(name, scope, level):
    for probe in STATE["probes"]:
        if probe["name"] == name and probe["scope"] == scope and abs(probe["level"] - level) < 1e-12:
            return probe
    return None


def replay_match(old, fresh):
    return (old["status"] == fresh["status"] and old["fates"] == fresh["fates"] and old["set"] == fresh["set"]
            and old["labels"] == fresh["labels"] and old["cross"] == fresh["cross"] and old["whole"] == fresh["whole"])


def letter2():
    emit("LETTER2 BEGIN")
    p20 = find_probe("P20", "B", DIAL_LEVEL)
    if p20 is None:
        emit("REPLAY P20 Part B not run")
        STATE["letter2"].append("REPLAY P20 not run")
    else:
        fresh = run_probe("P20", "replay", STATE["patterns"]["P20"], DIAL_LEVEL, False, True)
        same = fresh is not None and replay_match(p20, fresh)
        kb_ok = fresh is not None and p20["dial"] and fresh["dial"] and kb_match(p20["dial"].get("kb"), fresh["dial"].get("kb"), 1e-9)
        buf_same = fresh is not None and fresh["buf"] == p20["buf"]
        emit("REPLAY P20 %s kb %s buf %s" % ("MATCH" if same else "DIFFER", "MATCH" if kb_ok else "DIFFER", "same" if buf_same else "differs"))
        if not (same and kb_ok):
            STATE["replay_ok"] = False
            STATE["letter2"].append("REPLAY P20 DIFFER")
        else:
            STATE["letter2"].append("REPLAY P20 MATCH buf %s" % ("same" if buf_same else "differs"))
    p05 = find_probe("P05", "A", A_LO)
    if p05 is None:
        emit("REPLAY P05 Part A 0.984 not run")
        STATE["letter2"].append("REPLAY P05 not run")
    else:
        fresh = run_probe("P05", "replay", STATE["patterns"]["P05"], A_LO, True, False)
        same = fresh is not None and replay_match(p05, fresh)
        buf_same = fresh is not None and fresh["buf"] == p05["buf"]
        emit("REPLAY P05 %s buf %s" % ("MATCH" if same else "DIFFER", "same" if buf_same else "differs"))
        if not same:
            STATE["replay_ok"] = False
            STATE["letter2"].append("REPLAY P05 DIFFER")
        else:
            STATE["letter2"].append("REPLAY P05 MATCH buf %s" % ("same" if buf_same else "differs"))
    for i in range(1, 21):
        name = "P%02d" % i
        if name not in STATE["ends"]["C"]:
            emit("COMPARE %s Part C not run" % name)
            STATE["letter2"].append("COMPARE %s not run" % name)
            continue
        old = find_probe(name, "B", DIAL_LEVEL)
        fresh = find_probe(name, "C", DIAL_LEVEL)
        if old is None or fresh is None:
            emit("COMPARE %s 0.990 missing" % name)
            STATE["letter2"].append("COMPARE %s missing" % name)
            continue
        same = replay_match(old, fresh)
        energy_ok = old["E"] is not None and fresh["E"] is not None and abs(old["E"] - fresh["E"]) <= 1e-9
        buf_same = old["buf"] == fresh["buf"]
        emit("COMPARE %s %s E %s buf %s" % (name, "MATCH" if same else "DIFFER", "MATCH" if energy_ok else "DIFFER", "same" if buf_same else "differs"))
        if not (same and energy_ok):
            STATE["replay_ok"] = False
            STATE["letter2"].append("COMPARE %s DIFFER" % name)
        else:
            STATE["letter2"].append("COMPARE %s MATCH buf %s" % (name, "same" if buf_same else "differs"))
    for name in anchor_ids():
        pattern = STATE["patterns"].get(name)
        measured = STATE["anchor_start"].get(name)
        table = STATE["anchor_table"].get(name)
        if pattern is None or measured is None or table is None:
            STATE["replay_ok"] = False
            emit("ANCHOR-E %s missing" % name)
            STATE["letter2"].append("ANCHOR-E %s missing" % name)
            continue
        live = pattern["rec"]["E"]
        ok = abs(live - measured) <= 1e-9 and abs(measured - table) <= 1e-9
        if not ok:
            STATE["replay_ok"] = False
            emit("ANCHOR-E %s DIFFER %.12f %.12f %.12f" % (name, live, measured, table))
            STATE["letter2"].append("ANCHOR-E %s DIFFER" % name)
        else:
            emit("ANCHOR-E %s MATCH" % name)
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


def exact_equal(left, right):
    if math.isinf(left) or math.isinf(right):
        return math.isinf(left) and math.isinf(right)
    return left == right


def dial_equal(left, right):
    if math.isinf(left) or math.isinf(right):
        return math.isinf(left) and math.isinf(right)
    return abs(left - right) <= 1e-8 * max(1.0, abs(left), abs(right))


def average_ranks(vals, equal):
    def sort_key(i):
        value = vals[i]
        if math.isinf(value):
            return (1, 0.0)
        return (0, value)
    order = sorted(range(len(vals)), key=sort_key)
    ranks = [0.0] * len(vals)
    i = 0
    n = len(vals)
    while i < n:
        j = i + 1
        while j < n and equal(vals[order[j - 1]], vals[order[j]]):
            j += 1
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


def spearman(xs, ys, equal_x, equal_y):
    if len(xs) != len(ys) or len(xs) < 2:
        return None
    return pearson(average_ranks(list(xs), equal_x), average_ranks(list(ys), equal_y))


def fmt_rho(value):
    if value is None:
        return "undefined"
    return "%.6f" % value


def parse_cells(text):
    cells = []
    token = ""
    reading = False
    for ch in text:
        if ch == "(":
            reading = True
            token = ""
        elif ch == ")" and reading:
            bits = token.split(",")
            cells.append((int(bits[0]), int(bits[1])))
            reading = False
        elif reading:
            token += ch
    return cells


def parse_triple_outcome(text):
    codes = dict(TB_REPS)
    blocks = {}
    name = None
    for line in text.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "REP" and len(parts) > 5 and parts[2] == "overshoot":
            name = parts[1]
            one_at = parts.index("one-turn")
            blocks[name] = {
                "code": codes[name],
                "over": float(parts[4]) if parts[3] == "LINE" else None,
                "one": float(parts[one_at + 2]) if parts[one_at + 1] == "LINE" else None,
                "stuck": [], "dx": {}, "dk": {}, "kb": {}, "slope": None,
            }
        elif parts[0] == "DIALREP" and name == parts[1]:
            stuck_at = parts.index("stuck")
            dial_at = parts.index("dial")
            blocks[name]["stuck"] = parse_cells(" ".join(parts[stuck_at + 1:dial_at]))
            blocks[name]["slope"] = parts[parts.index("slope") + 1]
        elif parts[0] == "DXREP" and name == parts[1]:
            cell = parse_cells(parts[2])[0]
            blocks[name]["dx"][cell] = float(parts[3])
            blocks[name]["dk"][cell] = float(parts[5])
        elif parts[0] == "KBREP" and name == parts[1]:
            rung = parts[2]
            bonds = {}
            i = 3
            while i + 1 < len(parts):
                bonds[int(parts[i])] = float(parts[i + 1])
                i += 2
            blocks[name]["kb"][rung] = bonds
    return blocks


def scorer_rows(blocks):
    rows = []
    for name, _code in TB_REPS:
        block = blocks[name]
        stuck = block["stuck"]
        dxs = [block["dx"][cell] for cell in stuck]
        dks = [block["dk"][cell] for cell in stuck]
        k2 = [block["kb"]["2pi"][bond] for bond in (10, 106, 202)]
        rows.append({
            "name": name,
            "over": block["over"],
            "one": block["one"],
            "dx": sum(dxs) / float(len(dxs)),
            "dk": sum(dks) / float(len(dks)),
            "k2": sum(k2) / float(len(k2)),
            "max": max(dxs),
            "n2": float(block["code"][:3].count("1")),
        })
    return rows


def scorer_errors():
    errs = []
    try:
        blocks = parse_triple_outcome(open(TRIPLE_OUTCOME, "r", encoding="utf-8").read())
        if len(blocks) != 20:
            return ["scorer blocks %d" % len(blocks)]
        rows = scorer_rows(blocks)
        subsets = {"all": rows, "nob10": [row for row in rows if row["name"] != "B10"]}
        got = {}
        for label, subset in subsets.items():
            for key, field in (("over", "over"), ("one", "one")):
                lines = [row[field] for row in subset]
                for reading in ("dx", "dk", "k2", "max", "n2"):
                    if label == "nob10" and reading == "n2":
                        continue
                    rho = spearman([row[reading] for row in subset], lines, exact_equal, exact_equal)
                    if rho is None:
                        errs.append("scorer undefined %s %s %s" % (reading, key, label))
                        continue
                    got[(reading, key, label)] = "%.3f" % rho
        for key, expect in EXPECT_SCORER.items():
            if got.get(key) != expect:
                errs.append("scorer %s got %s want %s" % (key, got.get(key), expect))
    except Exception as ex:
        errs.append("scorer %s" % ex)
    return errs


def rep_names():
    return ["P%02d" % i for i in range(1, 21)]


def code_map():
    return dict(build_reps()[0])


def end_of(part, name):
    return STATE["ends"].get(part, {}).get(name)


def line_mid(name, part):
    ed = end_of(part, name)
    if ed is None or ed["ending"] != "LINE":
        return None
    return ed["mid"]


def dial_scored(name):
    probe = STATE["dials"].get(name)
    if probe is None or not probe.get("dial") or not probe["dial"].get("clean"):
        return None
    return probe["dial"]["scored"]


def qualifying(part):
    names = []
    for name in rep_names():
        if dial_scored(name) is None:
            continue
        if line_mid(name, part) is None:
            continue
        names.append(name)
    return names


def rho_on(names, value_of, part, equal_value):
    if len(names) < 2:
        return None
    return spearman([value_of(name) for name in names], [line_mid(name, part) for name in names], equal_value, exact_equal)


def count_value(name, which):
    n2, ns, n10, nall = counts_of(code_map()[name])
    return {"N2": n2, "Ns": ns, "N10": n10, "Nall": nall}[which]


def ad_value(name, key):
    return dial_scored(name)[key]


def share_pairs(groups, names):
    have = set(names)
    pairs = []
    for members in groups:
        got = [name for name in members if name in have]
        for i in range(len(got)):
            for j in range(i + 1, len(got)):
                pairs.append((got[i], got[j]))
    return pairs


def share_of(pairs, value_of, part, value_equal):
    conc = disc = tied = 0
    rows = []
    for a, b in pairs:
        va, vb = value_of(a), value_of(b)
        la, lb = line_mid(a, part), line_mid(b, part)
        if value_equal(va, vb) or la == lb:
            kind = "tie"
            tied += 1
        elif (va > vb and la < lb) or (vb > va and lb < la):
            kind = "concordant"
            conc += 1
        else:
            kind = "discordant"
            disc += 1
        rows.append((a, b, kind))
    n = conc + disc + tied
    if n == 0:
        return None, conc, disc, tied, rows
    return (conc + 0.5 * tied) / n, conc, disc, tied, rows


def share_holds(conc, tied, n):
    return 5 * (2 * conc + tied) >= 7 * n


def grouped_by(which):
    groups = {}
    order = []
    for name in rep_names():
        key = count_value(name, which)
        if key not in groups:
            order.append(key)
            groups[key] = []
        groups[key].append(name)
    return [groups[key] for key in order]


def probe_breaks_a(probe):
    if probe["status"] != "ok":
        return probe["status"]
    if not probe["start_ok"]:
        return "start"
    if probe["index"] != 0 or probe["zero"] != 1:
        return "spectrum"
    if probe["stray"]:
        return "stray"
    for cell in BG:
        if probe["fates"].get(cell) != "KEPT":
            return "crossing %s" % (cell,)
    if probe["empty"] is not None and probe["fates"].get(probe["empty"]) != "EMPTY":
        return "empty"
    if probe["overshoot"]:
        for cell, kind in probe["whole"].items():
            if kind == "PARTIAL":
                return "partial %s" % (cell,)
    return None


def a_probes():
    chosen = []
    for probe in STATE["probes"]:
        if probe["scope"] in ("A", "C", "D"):
            chosen.append(probe)
        elif probe["scope"] == "B" and probe.get("dial") and probe["dial"].get("clean") and probe["name"] in rep_names():
            chosen.append(probe)
    return chosen


def fmt_end(ed):
    if ed is None:
        return "not-measured"
    if ed["ending"] == "LINE":
        return "LINE %.6f" % ed["mid"]
    return ed["ending"]


def contamination_reason(probe):
    if probe is None:
        return "not-run"
    if probe["status"] != "ok":
        return probe["status"]
    dial = probe.get("dial") or {}
    if dial.get("clean"):
        return "CLEAN"
    bits = []
    if dial.get("slope"):
        bits.append("slope")
    if probe["set"] != STATE["patterns"][probe["name"]]["expect"]:
        bits.append("set")
    if not bits:
        bits.append("contaminated")
    return " ".join(bits)


def range_of(values):
    if not values:
        return "none"
    return "%.6f %.6f" % (min(values), max(values))


def boot_seed(label):
    digest = hashlib.sha256(label.encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "little")


def bootstrap(names, part, count_name, label):
    n = len(names)
    if n < 2:
        return "BOOT %s skipped n %d" % (label, n)
    seed = boot_seed(label)
    rng = np.random.default_rng(np.random.SeedSequence([0xAD1A, seed]))
    draws = rng.integers(0, n, size=(10000, n))
    diffs = []
    skipped = 0
    ads = [ad_value(name, "ad1") for name in names]
    lines = [line_mid(name, part) for name in names]
    counts = [float(count_value(name, count_name)) for name in names]
    for draw in draws:
        idx = [int(i) for i in draw]
        rho_ad = spearman([ads[i] for i in idx], [lines[i] for i in idx], dial_equal, exact_equal)
        rho_count = spearman([counts[i] for i in idx], [lines[i] for i in idx], exact_equal, exact_equal)
        if rho_ad is None or rho_count is None:
            skipped += 1
            continue
        diffs.append(rho_ad - rho_count)
    if not diffs:
        return "BOOT %s n %d skipped %d no-diff seed %d" % (label, n, skipped, seed)
    arr = np.array(diffs, dtype=float)
    lo, hi = np.percentile(arr, [2.5, 97.5])
    return "BOOT %s n %d used %d skipped %d mean %.6f p2.5 %.6f p97.5 %.6f seed %d" % (
        label, n, len(diffs), skipped, float(arr.mean()), float(lo), float(hi), seed)


def score_lines():
    lines = []
    names = rep_names()
    codes = code_map()
    part_a_done = "A" in STATE["parts_done"]
    part_b_done = "B" in STATE["parts_done"]
    part_c_done = "C" in STATE["parts_done"]
    part_d_done = "D" in STATE["parts_done"]
    part_e_done = "E" in STATE["parts_done"]
    over_names = qualifying("A") if part_a_done else []
    one_names = qualifying("C") if part_c_done else []
    line_names = [name for name in names if part_a_done and line_mid(name, "A") is not None]

    breaks = []
    for probe in a_probes():
        why = probe_breaks_a(probe)
        if why:
            breaks.append("%s %s %.6f %s" % (probe["scope"], probe["name"], probe["level"], why))
    incomplete_a = not (part_a_done and part_b_done and part_c_done and part_d_done)
    if breaks:
        lines.append("A miss %s" % " ".join(breaks))
    elif incomplete_a:
        lines.append("A na unfinished")
    else:
        lines.append("A hold exceptions 0")

    repeats = ("P-none", "P-full", "B20")
    missing_repeat = any(end_of("D", name) is None for name in repeats)
    missing_copy = any(name not in STATE["dials"] or src not in STATE["dials"] for name, src in COPY_OF)
    if (not part_d_done) or missing_repeat or (not part_b_done) or missing_copy:
        lines.append("B na unfinished")
    else:
        hard = False
        soft = False
        bits = []
        for name in repeats:
            ed = end_of("D", name)
            if ed["ending"] in ("REVERSED", "START-FAILED"):
                soft = True
                bits.append("%s %s" % (name, ed["ending"]))
            elif ed["ending"] != "LINE":
                hard = True
                bits.append("%s %s" % (name, ed["ending"]))
            elif abs(ed["mid"] - REPEAT_KNOWN[name]) > 0.0003:
                hard = True
                bits.append("%s %.6f" % (name, ed["mid"]))
        for name, src in COPY_OF:
            why = copy_mismatch(name, src)
            if why:
                hard = True
                bits.append("%s %s" % (name, why))
        if soft:
            lines.append("B na %s" % " ".join(bits))
        elif hard:
            lines.append("B miss %s" % " ".join(bits))
        else:
            lines.append("B hold")

    if not part_b_done or any(name not in STATE["dials"] for name in names):
        lines.append("C na unfinished")
        contaminated = []
    else:
        contaminated = [name for name in names if not STATE["dials"][name]["dial"]["clean"]]
        if len(contaminated) <= 2:
            lines.append("C hold %d %s" % (len(contaminated), " ".join(contaminated) or "none"))
        else:
            lines.append("C miss %d %s" % (len(contaminated), " ".join(contaminated)))

    def rho_statement(letter, key, part, chosen, ready, bound):
        if not ready:
            return "%s na unfinished" % letter
        if len(chosen) < 16:
            return "%s na n %d" % (letter, len(chosen))
        rho = rho_on(chosen, lambda name: ad_value(name, key), part, dial_equal)
        if rho is None:
            return "%s na undefined n %d" % (letter, len(chosen))
        if bound == "le":
            status = "hold" if rho <= -0.5 else "miss"
        else:
            status = "hold" if (-0.3 < rho < 0.3) else "miss"
        return "%s %s rho %s n %d" % (letter, status, fmt_rho(rho), len(chosen))

    lines.append(rho_statement("D", "ad1", "A", over_names, part_a_done and part_b_done, "le"))
    lines.append(rho_statement("E", "ad1", "C", one_names, part_c_done and part_b_done, "le"))
    if not (part_a_done and part_b_done and part_c_done):
        lines.append("F na unfinished")
    elif len(over_names) < 16 or len(one_names) < 16:
        lines.append("F na n %d %d" % (len(over_names), len(one_names)))
    else:
        rho_over = rho_on(over_names, lambda name: ad_value(name, "ad2"), "A", dial_equal)
        rho_one = rho_on(one_names, lambda name: ad_value(name, "ad2"), "C", dial_equal)
        if rho_over is None or rho_one is None:
            lines.append("F na undefined")
        elif rho_over <= -0.5 and rho_one <= -0.5:
            lines.append("F hold over %s one %s n %d %d" % (fmt_rho(rho_over), fmt_rho(rho_one), len(over_names), len(one_names)))
        else:
            lines.append("F miss over %s one %s n %d %d" % (fmt_rho(rho_over), fmt_rho(rho_one), len(over_names), len(one_names)))
    if not (part_a_done and part_b_done and part_c_done):
        lines.append("G na unfinished")
    elif len(over_names) < 16 or len(one_names) < 16:
        lines.append("G na n %d %d" % (len(over_names), len(one_names)))
    else:
        rho_over = rho_on(over_names, lambda name: ad_value(name, "mx"), "A", dial_equal)
        rho_one = rho_on(one_names, lambda name: ad_value(name, "mx"), "C", dial_equal)
        if rho_over is None or rho_one is None:
            lines.append("G na undefined")
        elif (-0.3 < rho_over < 0.3) and (-0.3 < rho_one < 0.3):
            lines.append("G hold over %s one %s n %d %d" % (fmt_rho(rho_over), fmt_rho(rho_one), len(over_names), len(one_names)))
        else:
            lines.append("G miss over %s one %s n %d %d" % (fmt_rho(rho_over), fmt_rho(rho_one), len(over_names), len(one_names)))
    if not part_a_done:
        lines.append("H na unfinished")
    elif len(line_names) < 16:
        lines.append("H na n %d" % len(line_names))
    else:
        rho = rho_on(line_names, lambda name: float(count_value(name, "N2")), "A", exact_equal)
        if rho is None:
            lines.append("H na undefined n %d" % len(line_names))
        elif rho <= -0.5:
            lines.append("H hold rho %s n %d" % (fmt_rho(rho), len(line_names)))
        else:
            lines.append("H miss rho %s n %d" % (fmt_rho(rho), len(line_names)))

    def head(letter, part, chosen, ready):
        if not ready:
            return "%s na unfinished" % letter
        if len(chosen) < 16:
            return "%s na n %d" % (letter, len(chosen))
        rho_ad = rho_on(chosen, lambda name: ad_value(name, "ad1"), part, dial_equal)
        rho_n2 = rho_on(chosen, lambda name: float(count_value(name, "N2")), part, exact_equal)
        rho_ns = rho_on(chosen, lambda name: float(count_value(name, "Ns")), part, exact_equal)
        if rho_ad is None or rho_n2 is None or rho_ns is None:
            return "%s na undefined n %d" % (letter, len(chosen))
        ok = rho_ad <= -0.5 and rho_ad <= rho_n2 and rho_ad <= rho_ns
        return "%s %s AD1 %s N2 %s Ns %s n %d" % (letter, "hold" if ok else "miss", fmt_rho(rho_ad), fmt_rho(rho_n2), fmt_rho(rho_ns), len(chosen))

    lines.append(head("I", "A", over_names, part_a_done and part_b_done))
    lines.append(head("J", "C", one_names, part_c_done and part_b_done))

    def share_statement(letter, part, chosen, ready):
        if not ready:
            return "%s na unfinished" % letter
        pairs = share_pairs(EXPECT_STRATA.values(), chosen)
        share, conc, disc, tied, _rows = share_of(pairs, lambda name: ad_value(name, "ad1"), part, dial_equal)
        n = conc + disc + tied
        if n < 20 or share is None:
            return "%s na pairs %d" % (letter, n)
        status = "hold" if share_holds(conc, tied, n) else "miss"
        return "%s %s share %.6f concordant %d discordant %d tied %d pairs %d" % (letter, status, share, conc, disc, tied, n)

    lines.append(share_statement("K", "A", over_names, part_a_done and part_b_done))
    lines.append(share_statement("L", "C", one_names, part_c_done and part_b_done))

    lines.append("PARTS %s" % " ".join(part for part in ("B", "A", "D", "C", "E") if part in STATE["parts_done"]))
    lines.append("CAP %s" % ("yes" if STATE["cap"] else "no"))
    for name in names:
        n2, ns, n10, nall = counts_of(codes[name])
        probe = STATE["dials"].get(name)
        dial = probe["dial"] if probe else None
        scored = dial["scored"] if dial and dial["clean"] else None
        lines.append("ROW %s %s N2 %d Ns %d N10 %d Nall %d A %s C %s dial %s" % (
            name, codes[name], n2, ns, n10, nall, fmt_end(end_of("A", name)), fmt_end(end_of("C", name)),
            contamination_reason(probe)))
        if dial and dial.get("kb"):
            for cell in PAIR_TARGETS:
                lines.append("ROWDX %s (%d,%d) %s Dk %s K2pi %s fall %s" % (
                    name, cell[0], cell[1], fmt_k(dial["dx"][cell]), fmt_k(dial["dk"][cell]),
                    fmt_k(dial["k2"][cell]), fmt_k(dial["fall"][cell])))
            for rung in ("6.2", "2pi", "Return"):
                lines.append("ROWKB %s %s %s" % (name, rung, " ".join("%d %s" % (bond, fmt_k(dial["kb"][rung][bond])) for bond in KB_BONDS)))
        if scored:
            lines.append("ROWAD %s AD1 %s AD2 %s AD3 %s MAX %s MIN %s" % (
                name, fmt_k(scored["ad1"]), fmt_k(scored["ad2"]), fmt_k(scored["ad3"]), fmt_k(scored["mx"]), fmt_k(scored["mn"])))
            if not values_close(scored["ad2"], scored["ad3"], 0.0):
                lines.append("ROWAD3 %s differs AD2 %s AD3 %s" % (name, fmt_k(scored["ad2"]), fmt_k(scored["ad3"])))
    for name, src in COPY_OF:
        lines.append("COPY %s beside %s %s" % (name, src, copy_report(name, src)))
    for part, label in (("A", "overshoot"), ("C", "one-turn")):
        ranked = []
        for name in names:
            mid = line_mid(name, part) if part in STATE["parts_done"] or end_of(part, name) else None
            ed = end_of(part, name)
            ranked.append((name, ed, mid))
        ranked.sort(key=lambda item: (1 if item[2] is None else 0, 0.0 if item[2] is None else item[2], item[0]))
        lines.append("SORTED %s" % label)
        for name, ed, _mid in ranked:
            n2, ns, _n10, _nall = counts_of(codes[name])
            lines.append("SORTED %s %s %s N2 %d Ns %d" % (label, name, fmt_end(ed), n2, ns))
        for which in ("N2", "Ns"):
            for members in grouped_by(which):
                mids = [line_mid(name, part) for name in members if line_mid(name, part) is not None]
                key = count_value(members[0], which)
                lines.append("RANGE %s %s %d %s" % (label, which, key, range_of(mids)))
    for label, key, chosen, part in (
        ("overshoot", "ad1", over_names, "A"), ("one-turn", "ad1", one_names, "C"),
        ("overshoot", "ad2", over_names, "A"), ("one-turn", "ad2", one_names, "C"),
        ("overshoot", "ad3", over_names, "A"), ("one-turn", "ad3", one_names, "C"),
        ("overshoot", "mx", over_names, "A"), ("one-turn", "mx", one_names, "C"),
        ("overshoot", "mn", over_names, "A"), ("one-turn", "mn", one_names, "C"),
    ):
        rho = rho_on(chosen, lambda name, key=key: ad_value(name, key), part, dial_equal) if chosen else None
        lines.append("RHO %s %s %s n %d" % (label, key, fmt_rho(rho), len(chosen)))
    for label, which, chosen, part in (
        ("overshoot", "N2", over_names, "A"), ("one-turn", "N2", one_names, "C"),
        ("overshoot", "Ns", over_names, "A"), ("one-turn", "Ns", one_names, "C"),
        ("overshoot", "N10", over_names, "A"), ("one-turn", "N10", one_names, "C"),
        ("overshoot", "Nall", over_names, "A"), ("one-turn", "Nall", one_names, "C"),
        ("overshoot-lines", "N2", line_names, "A"),
    ):
        rho = rho_on(chosen, lambda name, which=which: float(count_value(name, which)), part, exact_equal) if chosen else None
        lines.append("RHO %s %s %s n %d" % (label, which, fmt_rho(rho), len(chosen)))
    clean_names = [name for name in names if dial_scored(name) is not None]
    for left, right in (("ad1", "mx"), ("ad1", "mn")):
        rho = spearman(
            [ad_value(name, left) for name in clean_names],
            [ad_value(name, right) for name in clean_names],
            dial_equal, dial_equal) if len(clean_names) >= 2 else None
        lines.append("RHO dial %s %s %s n %d" % (left, right, fmt_rho(rho), len(clean_names)))
    excluded = []
    for name in names:
        reasons = []
        if name not in STATE["dials"] or not STATE["dials"][name]["dial"]["clean"]:
            reasons.append("dial %s" % contamination_reason(STATE["dials"].get(name)))
        if end_of("A", name) is None or end_of("A", name)["ending"] != "LINE":
            reasons.append("overshoot %s" % fmt_end(end_of("A", name)))
        if end_of("C", name) is None or end_of("C", name)["ending"] != "LINE":
            reasons.append("one-turn %s" % fmt_end(end_of("C", name)))
        if reasons:
            excluded.append("%s %s" % (name, "; ".join(reasons)))
            lines.append("EXCL %s %s" % (name, "; ".join(reasons)))
    for part, label, chosen in (("A", "overshoot", over_names), ("C", "one-turn", one_names)):
        all_mids = [line_mid(name, part) for name in names if line_mid(name, part) is not None]
        kept = [line_mid(name, part) for name in chosen]
        lines.append("SPAN %s all %s kept %s" % (label, range_of(all_mids), range_of(kept)))
    for name in names:
        probe = STATE["dials"].get(name)
        if probe is None or not probe.get("dial") or not probe["dial"].get("kb"):
            lines.append("LEAD %s omitted" % name)
            continue
        dial = probe["dial"]
        stuck = dial["stuck"]
        if stuck:
            lines.append("LEAD %s stuck %s meanDx %s meanDk %s meanK %s maxDx %s" % (
                name, " ".join("(%d,%d)" % cell for cell in stuck),
                fmt_k(mean_of([dial["dx"][cell] for cell in stuck])),
                fmt_k(mean_of([dial["dk"][cell] for cell in stuck])),
                fmt_k(mean_of([dial["k2"][cell] for cell in PAIR_TARGETS])),
                fmt_k(max(dial["dx"][cell] for cell in stuck))))
        else:
            lines.append("LEAD %s omitted no-stuck meanK %s" % (name, fmt_k(mean_of([dial["k2"][cell] for cell in PAIR_TARGETS])) if dial["k2"] else "-"))
        for cell in PAIR_TARGETS:
            diff = dial["fall"].get(cell)
            if diff is not None and 0.0 < diff < 1e-6:
                lines.append("TINY %s (%d,%d) fall %.12e Dx %s" % (name, cell[0], cell[1], diff, fmt_k(dial["dx"][cell])))
    if part_b_done:
        for label, count_name, text in BOOT_LABELS:
            chosen = over_names if label == "overshoot" else one_names
            part = "A" if label == "overshoot" else "C"
            if (label == "overshoot" and not part_a_done) or (label == "one-turn" and not part_c_done):
                lines.append("BOOT %s skipped unfinished" % text)
            else:
                lines.append(bootstrap(chosen, part, count_name, text))
    lines.append("PARTE heading Part E (0.985)")
    if not part_e_done and not STATE["parte"]:
        lines.append("PARTE not-run")
    else:
        if not part_e_done:
            lines.append("PARTE cut")
        for name in names:
            probe = STATE["parte"].get(name)
            if probe is None:
                lines.append("PARTE %s not-run" % name)
                continue
            dial = probe["dial"]
            scored = dial["scored"] if dial and dial["clean"] else None
            if scored:
                lines.append("PARTE %s CLEAN AD1 %s AD2 %s MAX %s MIN %s" % (
                    name, fmt_k(scored["ad1"]), fmt_k(scored["ad2"]), fmt_k(scored["mx"]), fmt_k(scored["mn"])))
            else:
                lines.append("PARTE %s CONTAMINATED %s" % (name, contamination_reason(probe)))
        for key in ("ad1", "ad2", "mx", "mn"):
            for part, label in (("A", "overshoot"), ("C", "one-turn")):
                chosen = []
                values = []
                mids = []
                for name in names:
                    probe = STATE["parte"].get(name)
                    if probe is None or not probe["dial"]["clean"]:
                        continue
                    if line_mid(name, part) is None:
                        continue
                    chosen.append(name)
                    values.append(probe["dial"]["scored"][key])
                    mids.append(line_mid(name, part))
                rho = spearman(values, mids, dial_equal, exact_equal) if len(chosen) >= 2 else None
                lines.append("PARTE RHO %s %s %s n %d" % (key, label, fmt_rho(rho), len(chosen)))
    for part, label, chosen in (("A", "overshoot", over_names), ("C", "one-turn", one_names)):
        if not chosen:
            lines.append("SHARE %s none" % label)
            continue
        pair_sets = (
            ("N2Ns", list(EXPECT_STRATA.values()), lambda name: ad_value(name, "ad1"), dial_equal),
            ("N2", grouped_by("N2"), lambda name: ad_value(name, "ad1"), dial_equal),
            ("Ns", grouped_by("Ns"), lambda name: ad_value(name, "ad1"), dial_equal),
            ("N10", list(EXPECT_STRATA.values()), lambda name: float(count_value(name, "N10")), exact_equal),
        )
        for tag, groups, value_of, equal in pair_sets:
            pairs = share_pairs(groups, chosen)
            share, conc, disc, tied, rows = share_of(pairs, value_of, part, equal)
            n = conc + disc + tied
            lines.append("SHARE %s %s %s concordant %d discordant %d tied %d pairs %d" % (
                label, tag, "none" if share is None else "%.6f" % share, conc, disc, tied, n))
            for a, b, kind in rows:
                lines.append("PAIR %s %s %s %s" % (label, tag, kind, "%s %s" % (a, b)))
    for name in ("P-none", "P-full", "B20"):
        ed = end_of("D", name)
        if ed is None or ed["ending"] != "LINE":
            lines.append("REPEAT %s %s known %.6f" % (name, fmt_end(ed), REPEAT_KNOWN[name]))
        else:
            lines.append("REPEAT %s LINE %.6f known %.6f diff %+.6f" % (name, ed["mid"], REPEAT_KNOWN[name], ed["mid"] - REPEAT_KNOWN[name]))
    for probe in STATE["probes"]:
        if probe["scope"] == "letter0":
            continue
        ed_flags = []
        if probe["status"] != "ok":
            lines.append("FLAG %s %s %s level %.6f rung %s" % (probe["status"], probe["scope"], probe["name"], probe["level"], probe["cap_rung"] or "-"))
        for cell, kind in probe.get("whole", {}).items():
            if kind == "PARTIAL":
                lines.append("FLAG PARTIAL %s %s (%d,%d)" % (probe["scope"], probe["name"], cell[0], cell[1]))
        if probe["empty"] is not None and probe["fates"].get(probe["empty"]) == "WRITTEN":
            lines.append("FLAG WRITTEN %s %s" % (probe["scope"], probe["name"]))
        if probe["stray"]:
            lines.append("FLAG STRAY %s %s %s" % (probe["scope"], probe["name"], probe["stray"]))
        if probe["status"] == "ok" and probe["other"]:
            lines.append("FLAG PASS-OTHER %s %s %s" % (probe["scope"], probe["name"], ",".join(probe["other"])))
        ed_flags.extend(probe.get("flags", []))
    for part in ("A", "C", "D"):
        for name, ed in STATE["ends"][part].items():
            for level, why in ed["flags"]:
                lines.append("FLAG NON-MONOTONE %s %s level %.6f %s" % (part, name, level, why))
    if STATE["max_release"] is None:
        lines.append("RELEASE none")
    else:
        rel, rung, pass_name, name = STATE["max_release"]
        lines.append("RELEASE %.6f rung %s pass %s probe %s" % (rel, rung, pass_name, name))
    if not part_e_done:
        lines.append("NOTE Part E (0.985) is the unscored dial reading. Statement E is the one-turn rank claim.")
    else:
        lines.append("NOTE Part E (0.985) is the unscored dial reading. Statement E is the one-turn rank claim.")
    lines.append("NOTE Pip confirmed 0.989278 is pattern_lines item C5 probing (6,0).")
    return lines


def copy_mismatch(name, src):
    copy = STATE["dials"][name]
    rep = STATE["dials"][src]
    if bool(copy["dial"]["clean"]) != bool(rep["dial"]["clean"]):
        return "cleanliness"
    if not copy["dial"].get("kb") or not rep["dial"].get("kb"):
        return "kb-missing"
    for rung in ("6.2", "2pi", "Return"):
        for bond in KB_BONDS:
            if not values_close(copy["dial"]["kb"][rung][bond], rep["dial"]["kb"][rung][BOND_MIRROR[bond]], 1e-8):
                return "kb"
    pairs = (((6, 0), (6, 8)), ((6, 8), (6, 0)))
    for left, right in pairs:
        if not values_close(copy["dial"]["dx"].get(left), rep["dial"]["dx"].get(right), 1e-5):
            return "dx"
    return None


def copy_report(name, src):
    if name not in STATE["dials"] or src not in STATE["dials"]:
        return "not-run"
    why = copy_mismatch(name, src)
    copy = STATE["dials"][name]["dial"]
    rep = STATE["dials"][src]["dial"]
    dx = "na"
    if copy.get("dx") and rep.get("dx"):
        d0 = copy["dx"].get((6, 0))
        d8 = rep["dx"].get((6, 8))
        if d0 is not None and d8 is not None and not (math.isinf(d0) or math.isinf(d8)):
            dx = "%+.6e" % (d0 - d8)
        else:
            dx = "%s vs %s" % (fmt_k(d0), fmt_k(d8))
    return "match" if why is None else ("mismatch " + why + " dx(6,0)-(6,8) " + dx)


def parse_marks(text):
    found = {}
    for line in text.splitlines():
        parts = [part.strip() for part in line.strip().strip("|").split("|")]
        if len(parts) == 2 and parts[0] in PRIORS and parts[1] in ("T", "F"):
            found[parts[0]] = parts[1]
    if "".join(found.get(letter, "") for letter in PRIORS) != EXPECT_MARK_ROW:
        return None
    return found


def credit_block():
    text = open(LETTER, "r", encoding="utf-8").read()
    start = text.index("**Credit is blended.**")
    stop_at = text.index("**What it builds on**")
    return text[start:stop_at].rstrip()


def named_meanings():
    text = open(LETTER, "r", encoding="utf-8").read()
    start = text.index("## What each answer means")
    stop_at = text.index("## Not this file")
    return text[start:stop_at].rstrip()


def decide_verdict():
    if STATE["stop"] or STATE["line_stop"] or not STATE["replay_ok"]:
        return "INCONCLUSIVE"
    if STATE["cap"] and "A" not in STATE["parts_done"]:
        return "INCONCLUSIVE"
    return "READ"


def write_outcome(stamp, wall):
    try:
        letter3 = score_lines()
    except Exception:
        letter3 = ["SCORE FAIL", traceback.format_exc()]
        STATE["verdict"] = "INCONCLUSIVE"
    if STATE["verdict"] is None:
        STATE["verdict"] = decide_verdict()
    marks = STATE["marks"] or {}
    judged = []
    hits = 0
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
                hits += 1
            else:
                judged.append("PRIOR %s mark %s miss %s" % (letter, mark, status))
    judged.append("HITS %d of 12" % hits)
    lines = [
        "# OUTCOME — averaged_dial",
        "",
        "Seal %s" % HASH,
        "Marks %s" % MARKS_HASH,
        "Table %s" % EXPECT_TABLE,
        "Script %s" % (STATE["script"] or "-"),
        "Verdict %s" % STATE["verdict"],
        "Wall %.3f s" % wall,
        "ET %s" % stamp,
        "Relaxations %d" % STATE["runs"],
        "Mark row %s" % " ".join("%s=%s" % (letter, marks.get(letter, "")) for letter in PRIORS),
        "Choices: K/L threshold 0.70; Part E (0.985) unscored; Choice 8 not run.",
        "Pip confirmed 0.989278 is pattern_lines item C5 probing (6,0).",
        "Part E (0.985) is the unscored dial reading. Statement E is the one-turn rank claim.",
    ]
    if STATE["stop"]:
        lines.append("Stop %s" % STATE["stop"])
    if STATE["cap"]:
        lines.append("Cap reached. Parts done %s" % " ".join(sorted(STATE["parts_done"])))
    lines.append("Python %s" % sys.version.split()[0])
    lines.append("NumPy %s" % np.__version__)
    lines.append("Threads %s" % THREADS)
    lines.append("Library %s" % (STATE["library"] or "-"))
    lines.append("g %s" % ("-" if STATE["g096"] is None else "%.16f" % STATE["g096"]))
    lines.append("")
    lines.append("## Credit")
    try:
        lines.append(credit_block())
    except Exception:
        lines.append("CREDIT unread")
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
    if b"\r" in raw:
        raw = raw.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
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
    emit("VERDICT %s" % (STATE["verdict"] or "-"))
    if code == 0 and not STATE["stop"]:
        emit("DONE")
    else:
        emit("FAILED")
    if SESS is not None:
        SESS.close()
        SESS = None
    if exists(SESSION):
        digest, raw = sha_path(SESSION)
        n, cr, lf = counts(raw)
        print("SESSION %s bytes %d CR %d LF %d" % (digest, n, cr, lf), flush=True)
    raise SystemExit(code)


def seal_errors():
    errs = []
    digest, raw = sha_path(LETTER)
    if digest != EXPECT_LETTER:
        errs.append("letter hash %s" % digest)
    if counts(raw) != LETTER_COUNTS:
        errs.append("letter counts %s" % (counts(raw),))
    digest, raw = sha_path(MARKS)
    if digest != EXPECT_MARKS:
        errs.append("marks hash %s" % digest)
    if counts(raw) != MARKS_COUNTS:
        errs.append("marks counts %s" % (counts(raw),))
    marks = parse_marks(open(MARKS, "r", encoding="utf-8").read())
    if marks is None:
        errs.append("marks row")
    return errs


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
    SESS = open(SESSION, "w", encoding="utf-8", newline="\n", buffering=1)
    emit("SEAL %s" % HASH)
    emit("MARKS %s" % MARKS_HASH)
    require(HASH == EXPECT_LETTER and (n, cr, lf) == LETTER_COUNTS, "letter hash")
    require(MARKS_HASH == EXPECT_MARKS and (mn, mcr, mlf) == MARKS_COUNTS, "marks hash")
    STATE["marks"] = parse_marks(open(MARKS, "r", encoding="utf-8").read())
    require(STATE["marks"] is not None, "marks parse")
    emit("MARK ROW %s" % " ".join("%s=%s" % (key, STATE["marks"][key]) for key in PRIORS))
    got, _raw = sha_path(__file__)
    STATE["script"] = got
    emit("SCRIPT %s" % got)
    emit("PYTHON %s" % sys.version.split()[0])
    emit("NUMPY %s" % np.__version__)
    emit("THREADS %s" % THREADS)
    emit("TABLE %s" % EXPECT_TABLE)
    arrays = check_files()
    for err in table_errors():
        emit("CODE %s" % err)
    require(not table_errors(), "code check")
    emit("CODE PASS hash %s" % EXPECT_TABLE)
    for err in anchor_errors():
        emit("ANCHORTABLE %s" % err)
    require(not anchor_errors(), "anchor table")
    emit("ANCHORTABLE PASS rows 25")
    for err in scorer_errors():
        emit("SCORER %s" % err)
    require(not scorer_errors(), "scorer check")
    emit("SCORER PASS")
    load_library()
    library_check()
    clean = settings_check(arrays["GROUND_chiralA_H05.npy"])
    ground, ground_rec, tilt = build_bases(arrays["PARKED_3x2_t060.npy"], arrays["GROUND_chiralA_H05.npy"], clean)
    cache = {}
    b06 = get_pattern("TB06", "triple", "100010", clean, ground, tilt, cache)
    stiffness_check(ground, ground_rec, b06, clean)
    dial_replay(clean, ground, tilt, cache)
    mark = time.time()
    for row in anchor_rows():
        run_anchor(row, clean, ground, tilt, cache)
    pace("anchors", mark)
    emit("LETTER0 PASS")
    save_progress("letter0")
    run_part_b()
    run_bisect_part("A", rep_names(), (A_LO, A_HI), True)
    run_part_d()
    run_bisect_part("C", rep_names(), (C_LO, C_HI), False)
    run_part_e()
    letter2()
    finish(0)


def fate_selftest():
    errs = []
    start = face_union(stored_cells("pair", "100000"))
    end = start
    fates, stray = fates_of(start, end, PAIR_TARGETS, EMPTY)
    if fates[(6, 0)] != "NOT ERASED" or fates[(6, 8)] != "NOT ERASED" or fates[EMPTY] != "EMPTY":
        errs.append("fate clean")
    if any(fates[cell] != "KEPT" for cell in BG) or stray:
        errs.append("fate kept")
    bare = tuple(face for face in start if face not in face_set((6, 0)) and face not in face_set((6, 8)))
    fates, stray = fates_of(start, bare, PAIR_TARGETS, EMPTY)
    if fates[(6, 0)] != "ERASED" or fates[(6, 8)] != "ERASED" or stray:
        errs.append("fate erased")
    written = tuple(sorted(set(bare) | face_set(EMPTY)))
    fates, _stray = fates_of(start, written, PAIR_TARGETS, EMPTY)
    if fates[EMPTY] != "WRITTEN":
        errs.append("fate written")
    passed, other = pass_rule(fates, (), 0, 1, False, True, PAIR_TARGETS, EMPTY)
    if passed or not any("WRITTEN" in bit for bit in other):
        errs.append("pass written")
    return errs


def rank_selftest():
    errs = []
    rho = spearman([1.0, 2.0, 3.0], [3.0, 2.0, 1.0], exact_equal, exact_equal)
    if rho is None or abs(rho + 1.0) > 1e-12:
        errs.append("spearman")
    if spearman([1.0, 1.0, 1.0], [4.0, 5.0, 6.0], exact_equal, exact_equal) is not None:
        errs.append("spread")
    ranks = average_ranks([1.0, 1.0 + 5e-9, 3.0], dial_equal)
    if ranks[0] != ranks[1] or ranks[0] == ranks[2]:
        errs.append("dial tie %s" % ranks)
    ranks = average_ranks([1.0, math.inf, math.inf], dial_equal)
    if not (ranks[1] == ranks[2] == 2.5 and ranks[0] == 1.0):
        errs.append("inf tie %s" % ranks)
    value, diff = dx_of(2.0, 2.0)
    if value != math.inf:
        errs.append("dx inf")
    value, diff = dx_of(3.0, 1.0)
    if abs(value - (1.0 / ((3.0 - 1.0) / (TP - 6.2)))) > 1e-12 or abs(diff - 2.0) > 1e-12:
        errs.append("dx finite")
    if not share_holds(14, 0, 20) or share_holds(13, 0, 20):
        errs.append("share threshold")
    if not share_holds(13, 2, 20):
        errs.append("share ties")
    return errs


def preview():
    errs = []
    errs.extend(seal_errors())
    errs.extend(table_errors())
    errs.extend(anchor_errors())
    errs.extend(scorer_errors())
    errs.extend(fate_selftest())
    errs.extend(rank_selftest())
    if not H_geometry_ok():
        errs.append("geometry")
    try:
        seed = boot_seed(BOOT_LABELS[0][2])
        rng = np.random.default_rng(np.random.SeedSequence([0xAD1A, seed]))
        draw = rng.integers(0, 4, size=(3, 4))
        if draw.shape != (3, 4):
            errs.append("seed shape")
    except Exception as ex:
        errs.append("seed %s" % ex)
    digest, _raw = sha_path(__file__)
    print("PREVIEW script %s" % digest)
    print("PREVIEW table %s" % EXPECT_TABLE)
    if errs:
        print("PREVIEW FAIL %d" % len(errs))
        for err in errs:
            print("PREVIEW %s" % err)
        raise SystemExit(1)
    print("PREVIEW PASS")


if __name__ == "__main__":
    try:
        run()
    except SystemExit:
        raise
    except Exception:
        emit("FAILED")
        emit(traceback.format_exc())
        if not IN_FINISH:
            STATE["stop"] = "exception"
            STATE["verdict"] = "INCONCLUSIVE"
            try:
                finish(1)
            except SystemExit:
                raise
        raise SystemExit(1)
