"""run_row_erase.py -- PREDICTION_row_erase.md

New code, listed in this header:
- the row knob on bonds 0, 2, ..., 22, and the vertical row knob used only
  on the clean row
- the row shift and the two-bit start, the letter's rule
- one run's Down, Up, and Return path, including an off-grid lambda
- the shared prefix, with Letter 2 rerun from scratch
- classes, Unchanged, and the line-0 erase of the two-bit start
- the collapse bisection to below 1e-3
- g, Spearman's rho with average ranks, and the "< 0.1" bottom rank
- the draws, the batch means, and the score of Tom's priors

Reused from run_pi_margin.py where the rule is the same: seal before the
session, file and buffer hashes, streamed library check, relax cap, chi-sum,
spectrum versus index_zero, buffer hash, and the draw clip.
Reused from ROW_COLLATERAL_CHECK.py where the rule is the same: the row shift.
The check scripts are not imported.

Run machinery, not physics: os, sys, subprocess, datetime, time, traceback.
Imports: numpy, hashlib, math, and SHAPE_LIB after its file hash is checked.
SciPy is not imported. No other project file is imported.

NOTE, fixed before the first relaxation. A "< 0.1" collapse level sorts below
every finite collapse level for the median, the minimum, and the maximum.
Those levels share the bottom rank. When the two middle values of an even
count are "< 0.1" and a number, the median is reported as that pair.
The shared prefix is used. A bisection upper end of 1.0 is the start itself
and is not a knob relaxation. A replay miss includes a return-buffer mismatch.
The weakest-Ic bond is the lowest bond index when Ic ties.
PACE draw9 counts relaxations from draw 0 through draw 9.
"""
import datetime
import hashlib
import math
import os
import subprocess
import sys
import time
import traceback

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LETTER = "PREDICTION_row_erase.md"
PROMPT = "FOR_GROK_row_erase.md"
EXPECT_LETTER = "77ebbf97b50ae086e360de77311aaaa454cab372a51d329c67c548b865b70d42"
EXPECT_PROMPT = "2da7a63058bfe5dccf17320bf41e2d815f753b5cc7f03cee3af7eefb09eb6a54"
FILES = {
    "drawing_card_v2.py": "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    "SHAPE_LIB.py": "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75",
    "SHAPE_LIB_CHECK.py": "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77",
    "CRITERIA_plain_ffxy.md": "8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828",
    "PREDICTION_uniform_array_v2.md": "78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9",
    "PREDICTION_pi_margin.md": "a8d545cdb1f16572cf996d245a961aad9fc9695e706a2e31b7da89bc5cea8371",
    "OUTCOME_pi_margin.md": "a57d142817378ac61489d0ba22d1ab3bfad17ac40562a987908fd527616190a4",
    "run_pi_margin.py": "83236da30304fb22d7490b82faa78e02bcea3e8ac0898c0db191a3dae155bf05",
    "CELL_P3_CHECK.py": "35fbb82e60fafca1f3a7254520a6148c0254dd87cf98607b77d33681a99d9ad6",
    "ROW_KNOB_CHECK.py": "d010cba5e5c267e4b0c9fc64015b65784d07185827e21cdc823231cdb69567ec",
    "ROW_KNOB_CHECK.out": "7afdf56b42c41235902cc883740e76d2c66ac4b2b749565519ffee0b400eea15",
    "ROW_COLLATERAL_CHECK.py": "e7b7db146047ca0f72255b85b811fcc340b98fe9d3189e1ed5293692b5a1f2df",
    "ROW_COLLATERAL_CHECK.out": "cf8010499deb46cf4c0174edb7d5b181f84dc7c7ef8069f47eeb0704ebb4c244",
    "TWO_BIT_RULE_CHECK.py": "955c5719f573c467546c11e145e2ee1579c79b3b35af2619221659cab0d60408",
    "TWO_BIT_RULE_CHECK.out": "1aff5cb7c22d973d4188e3621dc168e8806457563b0b6b2e35338b8d2e53020f",
    "GROUND_chiralA_H05.npy": "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    "PARKED_3x2_t060.npy": "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d",
}
BUFFERS = {
    "GROUND_chiralA_H05.npy": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "PARKED_3x2_t060.npy": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
P3SET = [8, 9, 10, 140, 141, 142]
LEFT = [8, 9, 140, 141]
RIGHT = [9, 10, 141, 142]
LINE4 = [45, 46, 57, 58]
X0_L2 = [21, 22, 33, 34]
X0_L4 = [45, 46, 57, 58]
X0_L10 = [117, 118, 129, 130]
P3_L2 = [20, 21, 22, 32, 33, 34]
TWO = [9, 10, 45, 46, 57, 58, 141, 142]
X0_LAB = ((18, 1), (20, -1))
P3_LAB = ((16, -1), (18, 1), (20, -1))
V_LAB = ((21, 1), (285, -1))
ROWH = [2 * x for x in range(12)]
ROWV = [2 * x + 1 for x in range(12)] + [2 * (x + 132) + 1 for x in range(12)]
ROWH_SET = set(ROWH)
GRID = [k / 10 for k in range(9, 0, -1)]
GRID_MAP = {k / 10: k for k in range(1, 10)}
CLEAN_P3_E = -1132.725561290245
CLEAN_G_E = -1138.056800749073
X0_READ = -1133.989965055457
TWO_E = -1130.098700406819
G_TARGET = 1.6064915440790137
TOL = 1e-9
BIS = 1e-3
TOM = {"A": True, "B": True, "C": True, "D": True, "E": True, "F": True}
TH = np.linspace(0.0, math.pi, 400001)
BLOCK = {"X0": (18, 20), "P3": (16, 18, 20)}

T0 = time.time()
SESS = None
HASH = None
L = None
IN_FINISH = False
G_CACHE = {}
STATE = {
    "stop": None,
    "library": None,
    "runs": 0,
    "clips": 0,
    "xi0": None,
    "eta0": None,
    "rows": [],
    "clean": None,
    "replay_ok": True,
    "replay_notes": [],
    "seed0": None,
    "seed49": None,
    "verdict": None,
    "score": None,
    "batch": None,
    "g094": None,
    "knob1": None,
    "repro": [],
    "seal_recheck": None,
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


def seed_of(label):
    return int(hashlib.sha256((HASH + ":" + label).encode("ascii")).hexdigest()[:16], 16)


def g(tau):
    key = float(tau)
    got = G_CACHE.get(key)
    if got is None:
        got = float(np.max(np.sin(TH) / np.sqrt(1.0 - key * np.sin(TH / 2.0) ** 2)))
        G_CACHE[key] = got
    return got


def fmt_E(E):
    if E is None:
        return "-"
    return "%.12f" % E


def fmt_l1(l1):
    if l1 is None or (isinstance(l1, float) and math.isnan(l1)):
        return "-"
    return "%.12f" % l1


def fmt_set(s):
    if s is None:
        return "-"
    return "[" + ", ".join(str(int(x)) for x in s) + "]"


def fmt_labels(pairs):
    if pairs is None:
        return "-"
    if len(pairs) == 0:
        return "none"
    if L is None:
        return " ".join("%d %+d" % (b, k) for b, k in pairs)
    return L.fmt({b: k for b, k in pairs})


def fmt_level(v):
    if v is None:
        return "< 0.1"
    return "%.17g" % float(v)


def nclip(x, lo, hi):
    return int(np.count_nonzero((x < lo) | (x > hi)))


def lam_of(ev):
    above = ev[ev > TOL]
    return float(above[0]) if above.size else float("nan")


def phase_buf(ph):
    return hashlib.sha256(np.ascontiguousarray(ph).tobytes()).hexdigest()


def chi_step(ph0, ph1, lab):
    d = (L.chi(ph1) - L.chi(ph0)).astype(np.int64)
    pred = np.asarray(lab, dtype=np.int64) @ np.asarray(L.WIND, dtype=np.int64)
    return bool(np.array_equal(d, pred))


def labels_of(labs):
    return tuple((int(b), int(labs[b])) for b in np.flatnonzero(labs))


def classify(set_, start_set, index, zero, capped, chi_ok):
    if capped or (not chi_ok) or index is None or index >= 1 or zero is None or zero >= 2:
        return "Unclassified"
    if set_ == start_set:
        return "Kept"
    if set_ == []:
        return "Empty"
    if set_ == LEFT:
        return "Left"
    if set_ == RIGHT:
        return "Right"
    if set_ == P3SET:
        return "P3"
    if set_ == LINE4:
        return "Line 4"
    return "Other"


def capped_run(lam):
    return {
        "lam": float(lam), "class": "Unclassified", "unchanged": False, "bottom": None,
        "E": None, "set": None, "index": None, "zero": None, "l1": None,
        "labels": None, "buf": None, "capped": True, "chi_ok": False,
    }


def lowest_above(lam):
    above = [x for x in GRID if x > lam]
    if not above:
        return None
    return above[-1]


def up_of(lam):
    return [k / 10 for k in range(1, 10) if (k / 10) > lam]


def path_of(lam):
    g_above = lowest_above(lam)
    if g_above is None:
        down = [lam]
    else:
        down = [x for x in GRID if x >= g_above]
        down.append(lam)
    return down, up_of(lam)


def avg_ranks(vals):
    n = len(vals)
    order = sorted(range(n), key=lambda i: vals[i])
    out = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        avg = 0.5 * ((i + 1) + (j + 1))
        for k in range(i, j + 1):
            out[order[k]] = avg
        i = j + 1
    return out


def pearson(x, y):
    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    x = x - x.mean()
    y = y - y.mean()
    den = math.sqrt(float((x * x).sum() * (y * y).sum()))
    if den == 0.0:
        return None
    return float((x * y).sum() / den)


def spearman(xs, ys):
    rx = avg_ranks(list(xs))
    ry = avg_ranks(list(ys))
    if len(set(rx)) == 1 or len(set(ry)) == 1:
        return None
    return pearson(rx, ry)


def rho_pair(levels, values):
    n = len(levels)
    n_lt = sum(v is None for v in levels)
    if n < 3 or n_lt * 4 > n:
        return None
    xs = [(-math.inf if v is None else float(v)) for v in levels]
    return spearman(xs, [float(v) for v in values])


def bisect_from(lo, hi, run_at):
    unresolved = False
    guard = 0
    lower_lam = lo
    upper_lam = hi
    while not (upper_lam - lower_lam < BIS):
        if guard >= 40:
            unresolved = True
            break
        mid = (upper_lam + lower_lam) / 2.0
        if not (lower_lam < mid < upper_lam):
            unresolved = True
            break
        guard += 1
        rec = run_at(mid)
        if rec["unchanged"]:
            upper_lam = mid
        else:
            lower_lam = mid
    return (upper_lam + lower_lam) / 2.0, lower_lam, upper_lam, guard, unresolved


def level_key(v):
    if v is None:
        return -math.inf
    return float(v)


def collapse_stats(vals):
    keys = [level_key(v) for v in vals]
    n_lt = sum(v is None for v in vals)
    if not keys:
        return {"n": 0, "n_lt": 0, "min": None, "max": None, "med": None,
                "med_kind": "empty", "med_hi": None}
    xs = sorted(keys)

    def show(x):
        if math.isinf(x) and x < 0:
            return None
        return x

    m = len(xs)
    if m % 2:
        mid = xs[m // 2]
        if math.isinf(mid) and mid < 0:
            kind, med, med_hi = "lt", None, None
        else:
            kind, med, med_hi = "num", mid, None
    else:
        a, b = xs[m // 2 - 1], xs[m // 2]
        a_lt = math.isinf(a) and a < 0
        b_lt = math.isinf(b) and b < 0
        if a_lt and b_lt:
            kind, med, med_hi = "lt", None, None
        elif a_lt:
            kind, med, med_hi = "between", None, b
        else:
            kind, med, med_hi = "num", 0.5 * (a + b), None
    return {"n": m, "n_lt": n_lt, "min": show(xs[0]), "max": show(xs[-1]),
            "med": med, "med_kind": kind, "med_hi": med_hi}


def fmt_stat(st):
    if st["med_kind"] == "lt":
        med = "< 0.1"
    elif st["med_kind"] == "between":
        med = "between < 0.1 and %.17g" % st["med_hi"]
    elif st["med_kind"] == "empty":
        med = "-"
    else:
        med = "%.17g" % st["med"]
    return "n %d lt %d med %s min %s max %s" % (
        st["n"], st["n_lt"], med, fmt_level(st["min"]), fmt_level(st["max"]))


def check_files():
    arrays = {}
    for name, exp in FILES.items():
        path = os.path.join(HERE, name)
        if not os.path.exists(path):
            emit("HASH %s FAIL missing" % name)
            stop("hash %s" % name)
        got, _raw = sha_file(name)
        if got != exp:
            emit("HASH %s FAIL %s" % (name, got))
            stop("hash %s" % name)
        emit("HASH %s PASS" % name)
    for name, exp in BUFFERS.items():
        arr = np.load(os.path.join(HERE, name))
        got = hashlib.sha256(np.ascontiguousarray(arr).tobytes()).hexdigest()
        if got != exp:
            emit("BUFFER %s FAIL %s" % (name, got))
            stop("buffer %s" % name)
        emit("BUFFER %s PASS" % name)
        arrays[name] = arr
    return arrays


def library_check():
    proc = subprocess.Popen(
        [sys.executable, "-u", os.path.join(HERE, "SHAPE_LIB_CHECK.py")],
        cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, encoding="utf-8")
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
    STATE["library"] = "FAIL %s" % last
    stop("library check")


def knob(S, bonds, lam):
    J = np.array(S.J, dtype=float, copy=True)
    J[list(bonds)] *= float(lam)
    return L.Setting(
        "k", J=J, w=np.array(S.w, dtype=float, copy=True),
        tau=np.array(S.tau, dtype=float, copy=True),
        beta=np.array(S.beta, dtype=float, copy=True))


def make_setting(name, J, tau):
    return L.Setting(
        name, J=np.array(J, dtype=float, copy=True), w=np.zeros(L.NB),
        tau=np.array(tau, dtype=float, copy=True), beta=np.zeros(L.NB))


def shift(ph, m):
    if m % 2 != 0:
        raise ValueError("odd row shift")
    out = np.empty_like(ph)
    n = 12
    for s in range(n * n):
        x = s % n
        y = s // n
        out[x + n * ((y + m) % n)] = ph[s]
    return out


def step(ph, labs, bad, Srelax, A=None):
    STATE["runs"] += 1
    if A is None:
        A = L.A0
    try:
        q, lab, _n = L.relax(ph, A, Srelax)
    except RuntimeError as ex:
        if "relax cap" not in str(ex):
            raise
        return ph, labs, bad, True
    ok = chi_step(ph, q, lab)
    labs = labs + lab
    bad = bad or (not ok)
    return q, labs, bad, False


def measure_return(ph, labs, bad, bottom, start_set, S, lam):
    i, z, ev = L.index_zero(ph, S)
    pairs = labels_of(labs)
    s = [int(f) for f in L.dset(ph)]
    cls = classify(s, start_set, i, z, False, not bad)
    return {
        "lam": float(lam), "class": cls, "unchanged": cls == "Kept" and pairs == (),
        "bottom": bottom, "E": float(L.energy(ph, L.A0, S)), "set": s,
        "index": i, "zero": z, "l1": lam_of(ev), "labels": pairs,
        "buf": phase_buf(ph), "capped": False, "chi_ok": not bad,
    }


def finish_from(ph, labs, bad, down_lams, up_lams, start_set, S, bonds, lam):
    ph = np.array(ph, dtype=float, copy=True)
    labs = np.zeros(L.NB, dtype=int) if labs is None else np.array(labs, dtype=int, copy=True)
    capped = False
    for lv in down_lams:
        ph, labs, bad, capped = step(ph, labs, bad, knob(S, bonds, lv))
        if capped:
            break
    bottom = None if capped else [int(x) for x in L.dset(ph)]
    if not capped:
        for lv in up_lams:
            ph, labs, bad, capped = step(ph, labs, bad, knob(S, bonds, lv))
            if capped:
                break
    if not capped:
        ph, labs, bad, capped = step(ph, labs, bad, S)
    if capped:
        rec = capped_run(lam)
        rec["bottom"] = bottom
        return rec
    return measure_return(ph, labs, bad, bottom, start_set, S, lam)


def run_level(start_ph, start_set, S, bonds, lam, snaps, use_prefix):
    if use_prefix:
        if lam in GRID_MAP:
            snap = snaps[GRID_MAP[lam]]
            if snap is None:
                return capped_run(lam)
            ph, labs, bad = snap
            return finish_from(ph, labs, bad, [], up_of(lam), start_set, S, bonds, lam)
        g_above = lowest_above(lam)
        if g_above is None:
            return finish_from(start_ph, None, False, [lam], up_of(lam), start_set, S, bonds, lam)
        snap = snaps[GRID_MAP[g_above]]
        if snap is None:
            return capped_run(lam)
        ph, labs, bad = snap
        return finish_from(ph, labs, bad, [lam], up_of(lam), start_set, S, bonds, lam)
    down, up = path_of(lam)
    return finish_from(start_ph, None, False, down, up, start_set, S, bonds, lam)


def down_walk(ph, S, bonds):
    ph = np.array(ph, dtype=float, copy=True)
    labs = np.zeros(L.NB, dtype=int)
    bad = False
    snaps = {}
    capped = False
    for k in range(9, 0, -1):
        if capped:
            snaps[k] = None
            continue
        ph, labs, bad, cap = step(ph, labs, bad, knob(S, bonds, k / 10))
        if cap:
            capped = True
            snaps[k] = None
            continue
        snaps[k] = (ph.copy(), labs.copy(), bad)
    return snaps


def run_line(tag, name, rec):
    return "RUN %s %s %.17g class %s bottom %s E %s set %s index %s zero %s lambda1 %s labels %s" % (
        tag, name, rec["lam"], rec["class"], fmt_set(rec["bottom"]), fmt_E(rec["E"]),
        fmt_set(rec["set"]), "-" if rec["index"] is None else rec["index"],
        "-" if rec["zero"] is None else rec["zero"], fmt_l1(rec["l1"]), fmt_labels(rec["labels"]))


def scan_start(ph, start_set, S, bonds, tag, name, with_bisect):
    snaps = down_walk(ph, S, bonds)
    grid = {}
    for k in range(9, 0, -1):
        rec = run_level(ph, start_set, S, bonds, k / 10, snaps, True)
        grid[k] = rec
        emit(run_line(tag, name, rec))
    collapse = None
    if with_bisect:
        collapse = do_bisect(ph, start_set, S, bonds, grid, snaps, tag, name)
    return {"grid": grid, "collapse": collapse, "start_set": list(start_set)}


def do_bisect(ph, start_set, S, bonds, grid, snaps, tag, name):
    k_fail = None
    for k in range(9, 0, -1):
        if not grid[k]["unchanged"]:
            k_fail = k
            break
    if k_fail is None:
        emit("COLLAPSE %s %s < 0.1" % (tag, name))
        return {"level": None, "lo": None, "hi": None, "first": None, "lower": None,
                "upper": None, "mids": [], "unresolved": False, "k_fail": None}
    lo = k_fail / 10
    lower = grid[k_fail]
    if k_fail == 9:
        hi = 1.0
        upper = None
    else:
        hi = (k_fail + 1) / 10
        upper = grid[k_fail + 1]
    mids = []
    unresolved = False
    guard = 0
    while not (hi - lo < BIS):
        if guard >= 40:
            unresolved = True
            emit("UNRESOLVED halvings %s %s" % (tag, name))
            break
        mid = (hi + lo) / 2.0
        if not (lo < mid < hi):
            unresolved = True
            emit("UNRESOLVED midpoint %s %s" % (tag, name))
            break
        guard += 1
        rec = run_level(ph, start_set, S, bonds, mid, snaps, True)
        mids.append(rec)
        emit(run_line(tag, name + "-bisect", rec))
        if rec["unchanged"]:
            hi = mid
            upper = rec
        else:
            lo = mid
            lower = rec
    level = (hi + lo) / 2.0
    emit("COLLAPSE %s %s level %.17g lo %.17g hi %.17g first %s lower %s unresolved %s" % (
        tag, name, level, lo, hi, lower_text(grid[k_fail]), lower_text(lower),
        "yes" if unresolved else "no"))
    return {"level": level, "lo": lo, "hi": hi, "first": grid[k_fail], "lower": lower,
            "upper": upper, "mids": mids, "unresolved": unresolved, "k_fail": k_fail}


def lower_text(rec):
    if rec is None:
        return "-"
    return "class %s set %s labels %s" % (rec["class"], fmt_set(rec["set"]), fmt_labels(rec["labels"]))


def settle_one(ph0, S, expect, need_clear):
    ph = np.array(ph0, dtype=float, copy=True)
    labs = np.zeros(L.NB, dtype=int)
    q, labs, bad, cap = step(ph, labs, False, S)
    if cap:
        rec = capped_run(1.0)
        rec["became"] = "capped"
        return rec, None, False
    i, z, ev = L.index_zero(q, S)
    pairs = labels_of(labs)
    s = [int(f) for f in L.dset(q)]
    rec = {
        "E": float(L.energy(q, L.A0, S)), "set": s, "index": i, "zero": z,
        "l1": lam_of(ev), "labels": pairs, "buf": phase_buf(q),
        "capped": False, "chi_ok": not bad,
    }
    ok = (not bad) and s == expect and i == 0 and z == 1 and ((not need_clear) or pairs == ())
    rec["became"] = "set %s index %s zero %s labels %s" % (
        fmt_set(s), i, z, fmt_labels(pairs))
    return rec, q, ok


def make_x0(p3, S):
    if p3 is None:
        rec = capped_run(1.0)
        rec["became"] = "no P3"
        return rec, None, False
    A = np.array(L.A0, dtype=float, copy=True)
    A[16] = float(L.A0[16]) + math.pi
    ph = np.array(p3, dtype=float, copy=True)
    labs = np.zeros(L.NB, dtype=int)
    q1, labs1, bad1, cap1 = step(ph, labs, False, S, A)
    if cap1:
        rec = capped_run(1.0)
        rec["became"] = "tilt capped"
        return rec, None, False
    q2, labs2, bad2, cap2 = step(q1, np.zeros(L.NB, dtype=int), False, S)
    if cap2:
        rec = capped_run(1.0)
        rec["became"] = "return capped"
        return rec, None, False
    i, z, ev = L.index_zero(q2, S)
    pairs = labels_of(labs2)
    s = [int(f) for f in L.dset(q2)]
    ok = (not bad1) and (not bad2) and s == RIGHT and i == 0 and z == 1
    rec = {
        "E": float(L.energy(q2, L.A0, S)), "set": s, "index": i, "zero": z,
        "l1": lam_of(ev), "labels": pairs, "buf": phase_buf(q2),
        "capped": False, "chi_ok": (not bad1) and (not bad2),
        "tilt_labels": labels_of(labs1),
        "became": "set %s index %s zero %s labels %s" % (fmt_set(s), i, z, fmt_labels(pairs)),
    }
    return rec, q2, ok


def line0_erased(rec):
    if rec["class"] != "Line 4" or rec["labels"] is None:
        return False
    return all(b in ROWH_SET for b, _k in rec["labels"])


def build_draw(k):
    gen = np.random.default_rng(seed_of("rowerase:%d" % k))
    xi = gen.standard_normal(L.NB)
    eta = gen.standard_normal(L.NB)
    j_raw = 1.0 + 0.05 * xi
    t_raw = 0.94 + 0.03 * eta
    c = nclip(j_raw, 0.5, 1.5) + nclip(t_raw, 0.80, 0.99)
    J = np.clip(j_raw, 0.5, 1.5)
    tau = np.clip(t_raw, 0.80, 0.99)
    return J, tau, xi, eta, c


def bond_check():
    ok = True
    for x in range(12):
        b = 2 * x
        name = L.bname(b)
        emit("BOND %d %s head %d tail %d" % (b, name, int(L.HD[b]), int(L.TL[b])))
        if name != "H(%d,0)" % x:
            ok = False
    for x in range(12):
        b0 = 2 * x + 1
        b1 = 2 * (x + 132) + 1
        n0, n1 = L.bname(b0), L.bname(b1)
        emit("BONDV %d %s %d %s" % (b0, n0, b1, n1))
        if n0 != "V(%d,0)" % x or n1 != "V(%d,11)" % x:
            ok = False
    if L.bname(21) != "V(10,0)" or L.bname(285) != "V(10,11)":
        ok = False
    if not ok:
        stop("bond names")
    emit("BONDS PASS")


def check_repro(name, grid, kind):
    bad = []
    for k in range(9, 0, -1):
        rec = grid[k]
        if kind == "K":
            ok = rec["unchanged"]
        elif kind == "X0":
            ok = rec["unchanged"] if k >= 5 else (
                rec["class"] == "Empty" and rec["index"] == 0 and rec["labels"] == X0_LAB)
        elif kind == "P3":
            ok = rec["unchanged"] if k >= 6 else (
                rec["class"] == "Empty" and rec["index"] == 0 and rec["labels"] == P3_LAB)
        elif kind == "TWO":
            ok = rec["unchanged"] if k >= 5 else (
                rec["class"] == "Line 4" and rec["set"] == LINE4 and rec["labels"] == X0_LAB)
        elif kind == "VX0":
            ok = rec["unchanged"] if k >= 6 else (
                rec["class"] == "Empty" and rec["index"] == 0 and rec["labels"] == V_LAB)
        else:
            ok = False
        if not ok:
            bad.append("%d class %s set %s index %s labels %s" % (
                k, rec["class"], fmt_set(rec["set"]), rec["index"], fmt_labels(rec["labels"])))
    if bad:
        emit("REPRO %s FAIL %s" % (name, " || ".join(bad)))
        STATE["repro"].append((name, False))
        return False
    emit("REPRO %s PASS" % name)
    STATE["repro"].append((name, True))
    return True


def same_meas(a, b):
    return a["E"] == b["E"] and a["set"] == b["set"] and a["labels"] == b["labels"] and a["buf"] == b["buf"] and a["capped"] == b["capped"]


def note_replay(line, ok):
    emit(line)
    STATE["replay_notes"].append(line)
    if not ok:
        STATE["replay_ok"] = False


def replay_level(ph, start_set, S, bonds, old):
    rec = run_level(ph, start_set, S, bonds, old["lam"], None, False)
    ok = same_meas(old, rec)
    note_replay("REPLAY lam %.17g %s buf %s old %s" % (
        old["lam"], "MATCH" if ok else "MISS", rec["buf"], old["buf"]), ok)
    return ok


def wire_of(J, tau):
    ics = {b: float(J[b]) * g(float(tau[b])) for b in ROWH}
    weak = min(ROWH, key=lambda b: (ics[b], b))
    info = {
        "J16": float(J[16]), "T16": float(tau[16]), "Ic16": ics[16],
        "J18": float(J[18]), "T18": float(tau[18]), "Ic18": ics[18],
        "J20": float(J[20]), "T20": float(tau[20]), "Ic20": ics[20],
        "weak": weak, "weakIc": ics[weak], "weakJ": float(J[weak]), "weakT": float(tau[weak]),
        "Ic": ics,
    }
    return info


def emit_wire(tag, info):
    emit("WIRE %s J16 %.17g T16 %.17g Ic16 %.17g J18 %.17g T18 %.17g Ic18 %.17g J20 %.17g T20 %.17g Ic20 %.17g weak %d %s Ic %.17g" % (
        tag, info["J16"], info["T16"], info["Ic16"], info["J18"], info["T18"], info["Ic18"],
        info["J20"], info["T20"], info["Ic20"], info["weak"], L.bname(info["weak"]), info["weakIc"]))


def batch_means(draws):
    J = np.vstack([d["J"] for d in draws])
    tau = np.vstack([d["tau"] for d in draws])
    knob_j = float(J[:, ROWH].mean())
    knob_t = float(tau[:, ROWH].mean())
    trio = [16, 18, 20]
    info = {
        "knobJ": knob_j, "knobT": knob_t,
        "trioJ": float(J[:, trio].mean()), "trioT": float(tau[:, trio].mean()),
        "J16": float(J[:, 16].mean()), "T16": float(tau[:, 16].mean()),
        "J18": float(J[:, 18].mean()), "T18": float(tau[:, 18].mean()),
        "J20": float(J[:, 20].mean()), "T20": float(tau[:, 20].mean()),
        "Jall": float(J.mean()), "Tall": float(tau.mean()),
    }
    emit("BATCH MEANS knobJ %.17g knobT %.17g trioJ %.17g trioT %.17g J16 %.17g T16 %.17g J18 %.17g T18 %.17g J20 %.17g T20 %.17g Jall %.17g Tall %.17g" % (
        info["knobJ"], info["knobT"], info["trioJ"], info["trioT"],
        info["J16"], info["T16"], info["J18"], info["T18"], info["J20"], info["T20"],
        info["Jall"], info["Tall"]))
    return info


def compact_scan(name, scanned):
    parts = []
    for k in range(9, 0, -1):
        rec = scanned["grid"][k]
        if rec["unchanged"]:
            parts.append("%.1f:K" % (k / 10))
        else:
            parts.append("%.1f:%s %s %s" % (k / 10, rec["class"], fmt_set(rec["set"]), fmt_labels(rec["labels"])))
    return "%s %s" % (name, " | ".join(parts))


def sheds_and_returns(tag, name, scanned):
    grid = scanned["grid"]
    k_fail = None
    for k in range(9, 0, -1):
        if not grid[k]["unchanged"]:
            k_fail = k
            break
    if k_fail is not None:
        for k in range(k_fail - 1, 0, -1):
            if grid[k]["unchanged"]:
                emit("RETURN %s %s %.1f" % (tag, name, k / 10))
    if name != "P3":
        return
    recs = list(grid.values())
    col = scanned["collapse"]
    if col is not None:
        recs = recs + col["mids"]
    for rec in recs:
        if rec["class"] in ("Left", "Right", "Line 4", "Other"):
            emit("SHED %s P3 %.17g class %s set %s labels %s" % (
                tag, rec["lam"], rec["class"], fmt_set(rec["set"]), fmt_labels(rec["labels"])))


def pace(label, t0, r0):
    dt = time.time() - t0
    nr = STATE["runs"] - r0
    per = dt / nr if nr else 0.0
    emit("PACE %s runs %d seconds %.3f per %.3f" % (label, nr, dt, per))


def mark_word(mark_true, holds, scorable):
    if not scorable:
        return "not scorable"
    good = holds if mark_true else (not holds)
    return "HIT" if good else "MISS"


def min_on(row, bonds, field):
    if field == "J":
        return min(float(row["J"][b]) for b in bonds)
    if field == "T":
        return min(float(row["tau"][b]) for b in bonds)
    return min(row["wire"]["Ic"][b] for b in bonds)


def score_all():
    scored = [row for row in STATE["rows"] if row["formed"]]
    left = [row for row in STATE["rows"] if not row["formed"]]
    emit("SCORED %d" % len(scored))
    for row in left:
        emit("LEFT OUT %d %s" % (row["k"], row["why"]))
    p3_levels = []
    row_levels = []
    for k in range(9, 0, -1):
        p3_bad = []
        row_bad = []
        for row in scored:
            prec = row["scans"]["P3"]["grid"][k]
            if prec["class"] != "Empty":
                p3_bad.append("%d:%s" % (row["k"], prec["class"]))
                row_bad.append("%d:P3 %s" % (row["k"], prec["class"]))
            xrec = row["scans"]["X0"]["grid"][k]
            if xrec["class"] != "Empty":
                row_bad.append("%d:X0 %s" % (row["k"], xrec["class"]))
            for key, label in (("ground", "ground"), ("P3-line2", "P3-line2"), ("X0-line10", "X0-line10")):
                rec = row["scans"][key]["grid"][k]
                if not rec["unchanged"]:
                    row_bad.append("%d:%s %s" % (row["k"], label, rec["class"]))
            tw = row["scans"]["two-bit"]["grid"][k]
            if not line0_erased(tw):
                row_bad.append("%d:two %s" % (row["k"], tw["class"]))
        lam = k / 10
        if not p3_bad:
            p3_levels.append(lam)
            emit("P3 LEVEL %.1f" % lam)
        else:
            emit("P3 EXCLUDE %.1f %s" % (lam, " ".join(p3_bad)))
        if not row_bad:
            row_levels.append(lam)
            emit("ROW LEVEL %.1f" % lam)
        else:
            emit("ROW EXCLUDE %.1f %s" % (lam, " ".join(row_bad)))
    x_levels = [row["scans"]["X0"]["collapse"]["level"] for row in scored]
    p_levels = [row["scans"]["P3"]["collapse"]["level"] for row in scored]
    x_stat = collapse_stats(x_levels)
    p_stat = collapse_stats(p_levels)
    emit("STAT X0 " + fmt_stat(x_stat))
    emit("STAT P3 " + fmt_stat(p_stat))
    a_miss = []
    for row in scored:
        col = row["scans"]["X0"]["collapse"]
        if col["level"] is None:
            a_miss.append("%d < 0.1" % row["k"])
            continue
        if col["first"]["class"] != "Empty" or col["lower"]["class"] != "Empty":
            a_miss.append("%d first %s lower %s" % (
                row["k"], col["first"]["class"], col["lower"]["class"]))
    a_holds = not a_miss
    emit("LIST A %s" % ("none" if not a_miss else " ".join(a_miss)))
    b_holds = len(p3_levels) > 0
    c_bad = []
    for row in scored:
        for k, rec in row["scans"]["ground"]["grid"].items():
            if not rec["unchanged"]:
                c_bad.append("%d %.1f %s %s" % (row["k"], k / 10, rec["class"], fmt_labels(rec["labels"])))
    c_holds = not c_bad
    emit("LIST C %s" % ("none" if not c_bad else " ".join(c_bad)))
    d_runs = []
    n_empty = 0
    for row in scored:
        for key, expect in (("X0", X0_LAB), ("P3", P3_LAB)):
            sc = row["scans"][key]
            seen = []
            for k in range(9, 0, -1):
                seen.append(("grid", k / 10, sc["grid"][k]))
            if sc["collapse"] is not None:
                for rec in sc["collapse"]["mids"]:
                    seen.append(("bisect", rec["lam"], rec))
            for kind, lam, rec in seen:
                if rec["class"] == "Empty":
                    n_empty += 1
                    d_runs.append((row["k"], key, kind, lam, rec, expect))
        for k, rec in row["scans"]["two-bit"]["grid"].items():
            if rec["class"] == "Line 4":
                d_runs.append((row["k"], "two-bit", "grid", k / 10, rec, X0_LAB))
    d_bad = []
    for k, key, kind, lam, rec, expect in d_runs:
        if rec["labels"] != expect:
            d_bad.append("%d %s %s %.17g %s" % (k, key, kind, lam, fmt_labels(rec["labels"])))
    if n_empty == 0:
        d_holds, d_sc = False, False
    else:
        d_holds, d_sc = (not d_bad), True
    emit("LIST D %s" % ("none" if not d_bad else " ".join(d_bad)))
    e_fail = False
    e_blind = False
    e_detail = []
    for key, bonds in BLOCK.items():
        levels = [row["scans"][key]["collapse"]["level"] for row in scored]
        ic_v = [min_on(row, bonds, "Ic") for row in scored]
        j_v = [min_on(row, bonds, "J") for row in scored]
        r_ic = rho_pair(levels, ic_v)
        r_j = rho_pair(levels, j_v)
        sc = r_ic is not None and r_j is not None
        e_detail.append((key, r_ic, r_j, sc))
        emit("E %s Ic %s J %s %s" % (
            key,
            "not-scorable" if r_ic is None else "%.17g" % r_ic,
            "not-scorable" if r_j is None else "%.17g" % r_j,
            "scorable" if sc else "not-scorable"))
        if sc and abs(r_ic) <= abs(r_j):
            e_fail = True
        if not sc:
            e_blind = True
    if e_fail:
        e_holds, e_sc = False, True
    elif e_blind:
        e_holds, e_sc = False, False
    else:
        e_holds, e_sc = True, True
    f_holds = len(row_levels) > 0
    for key, bonds in BLOCK.items():
        levels = [row["scans"][key]["collapse"]["level"] for row in scored]
        for scope, bs in (("block", bonds), ("row", tuple(ROWH))):
            for field, label in (("T", "tau"), ("J", "J"), ("Ic", "Ic")):
                vals = [min_on(row, bs, field) for row in scored]
                r = rho_pair(levels, vals)
                emit("RHO %s %s %s %s" % (key, scope, label, "not-scorable" if r is None else "%.17g" % r))
    r_xp = rho_pair(x_levels, [level_key(v) for v in p_levels])
    n_agree = 0
    for a, b in zip(x_levels, p_levels):
        if a is None and b is None:
            n_agree += 1
        elif a is not None and b is not None and a == b:
            n_agree += 1
    emit("AGREE %d of %d" % (n_agree, len(scored)))
    emit("RHO X0 P3 %s" % ("not-scorable" if r_xp is None else "%.17g" % r_xp))
    got = {
        "A": (a_holds, True), "B": (b_holds, True), "C": (c_holds, True),
        "D": (d_holds, d_sc), "E": (e_holds, e_sc), "F": (f_holds, True),
    }
    words = {}
    for key, mark in TOM.items():
        holds, sc = got[key]
        words[key] = mark_word(mark, holds, sc)
        emit("PRIOR Tom %s %s" % (key, words[key]))
    if (not STATE["replay_ok"]) or len(scored) < 30:
        verdict = "INCONCLUSIVE"
    else:
        verdict = "READ"
    emit("FILE " + verdict)
    STATE["score"] = {
        "scored": scored, "left": left, "p3_levels": p3_levels, "row_levels": row_levels,
        "x_stat": x_stat, "p_stat": p_stat, "words": words, "verdict": verdict,
        "a_miss": a_miss, "c_bad": c_bad, "d_bad": d_bad, "d_sc": d_sc,
        "e": e_detail, "n_agree": n_agree, "r_xp": r_xp, "got": got,
    }
    STATE["verdict"] = verdict


def write_outcome(stamp, wall):
    lines = []
    add = lines.append
    add("# OUTCOME — row erase")
    add("")
    add("Drafted by Pip on Nov 23 at Tom's request. The credit is blended: Tom's direction and coaching; Claude's find of the bias-free erase (L0_KNOBS_CHECK, Nov 23); Elsa's review, row-knob checks and reply; Pip drafting.")
    add("")
    add("Seal %s" % HASH)
    if STATE["stop"]:
        add("STOP %s" % STATE["stop"])
    add("Verdict %s" % (STATE["verdict"] or "INCONCLUSIVE"))
    add("Wall %.3f s" % wall)
    add("ET %s" % stamp)
    add("Relaxations %d" % STATE["runs"])
    if STATE["library"]:
        add("Library %s" % STATE["library"])
    if STATE["g094"] is not None:
        add("g(0.94) %.17g" % STATE["g094"])
    if STATE["batch"] is not None:
        b = STATE["batch"]
        add("Batch means knobJ %.17g knobT %.17g trioJ %.17g trioT %.17g J16 %.17g T16 %.17g J18 %.17g T18 %.17g J20 %.17g T20 %.17g Jall %.17g Tall %.17g" % (
            b["knobJ"], b["knobT"], b["trioJ"], b["trioT"], b["J16"], b["T16"],
            b["J18"], b["T18"], b["J20"], b["T20"], b["Jall"], b["Tall"]))
    if STATE["seed0"] is not None:
        add("seed rowerase:0 %d" % STATE["seed0"])
        add("seed rowerase:49 %d" % STATE["seed49"])
        add("XI0 %s" % " ".join(repr(float(x)) for x in STATE["xi0"][:3]))
        add("ETA0 %s" % " ".join(repr(float(x)) for x in STATE["eta0"][:3]))
        add("CLIP %d" % STATE["clips"])
    if STATE["knob1"] is not None:
        add("Knob lambda 1 %s" % STATE["knob1"])
    clean = STATE["clean"]
    if clean is not None:
        add("")
        add("## Clean starts")
        for name in ("P3", "ground", "X0", "X0-line2", "X0-line4", "X0-line10", "P3-line2", "two-bit"):
            st = clean["starts"][name]
            add("%s %s E %s set %s index %s zero %s labels %s" % (
                name, "PASS" if st["ok"] else "FAIL", fmt_E(st["rec"]["E"]),
                fmt_set(st["rec"]["set"]), st["rec"]["index"], st["rec"]["zero"],
                fmt_labels(st["rec"]["labels"])))
        add("")
        add("## Clean scans")
        for name, scanned in clean["scans"].items():
            add(compact_scan(name, scanned))
            col = scanned["collapse"]
            if col is not None:
                add("collapse %s %s" % (name, fmt_level(col["level"])))
        for name, ok in STATE["repro"]:
            add("REPRO %s %s" % (name, "PASS" if ok else "FAIL"))
    if STATE["score"] is not None:
        sc = STATE["score"]
        add("")
        add("## Letter 3")
        add("Scored %d" % len(sc["scored"]))
        for row in sc["left"]:
            add("Left out %d %s" % (row["k"], row["why"]))
        add("P3 levels %s" % (" ".join("%.1f" % v for v in sc["p3_levels"]) or "none"))
        add("Row levels %s" % (" ".join("%.1f" % v for v in sc["row_levels"]) or "none"))
        add("X0 " + fmt_stat(sc["x_stat"]))
        add("P3 " + fmt_stat(sc["p_stat"]))
        add("Agree %d rho %s" % (sc["n_agree"], "not-scorable" if sc["r_xp"] is None else "%.17g" % sc["r_xp"]))
        for key, word in sc["words"].items():
            add("Tom %s %s" % (key, word))
        add("FILE %s" % sc["verdict"])
        add("")
        add("## Draws")
        for row in STATE["rows"]:
            w = row.get("wire")
            add("draw %d formed %s" % (row["k"], "yes" if row["formed"] else "no"))
            if not row["formed"]:
                add("  %s" % row["why"])
            if w is not None:
                add("  J16 %.17g T16 %.17g Ic16 %.17g J18 %.17g T18 %.17g Ic18 %.17g J20 %.17g T20 %.17g Ic20 %.17g weak %d Ic %.17g" % (
                    w["J16"], w["T16"], w["Ic16"], w["J18"], w["T18"], w["Ic18"],
                    w["J20"], w["T20"], w["Ic20"], w["weak"], w["weakIc"]))
            for name, scanned in row["scans"].items():
                add("  " + compact_scan(name, scanned))
                col = scanned["collapse"]
                if col is not None:
                    if col["level"] is None:
                        add("  collapse %s < 0.1" % name)
                    else:
                        add("  collapse %s %s first %s lower %s" % (
                            name, fmt_level(col["level"]), lower_text(col["first"]), lower_text(col["lower"])))
    if STATE["replay_notes"]:
        add("")
        add("## Letter 2")
        for line in STATE["replay_notes"]:
            add(line)
    add("")
    raw = ("\n".join(lines) + "\n").encode("utf-8")
    with open(os.path.join(HERE, "OUTCOME_row_erase.md"), "wb") as fh:
        fh.write(raw)


def finish(code):
    global IN_FINISH, SESS
    if IN_FINISH:
        sys.exit(code)
    IN_FINISH = True
    try:
        digest, _raw = sha_file(LETTER)
        ok = digest == HASH
        STATE["seal_recheck"] = "PASS" if ok else "FAIL"
        emit("SEAL RECHECK %s %s" % (digest, STATE["seal_recheck"]))
        if not ok:
            STATE["verdict"] = "INCONCLUSIVE"
            code = 1
    except Exception:
        emit("SEAL RECHECK FAIL")
        STATE["verdict"] = "INCONCLUSIVE"
        code = 1
    if STATE["verdict"] is None:
        STATE["verdict"] = "INCONCLUSIVE"
    wall = time.time() - T0
    stamp = et_now()
    emit("WALL %.3f s" % wall)
    emit("ET " + stamp)
    write_outcome(stamp, wall)
    raw = open(os.path.join(HERE, "OUTCOME_row_erase.md"), "rb").read()
    emit("OUTCOME %s bytes %d CR %d LF %d" % (
        hashlib.sha256(raw).hexdigest(), len(raw), raw.count(b"\r"), raw.count(b"\n")))
    if code == 0:
        emit("DONE")
    if SESS is not None:
        SESS.close()
        SESS = None
    sess = open(os.path.join(HERE, "SESSION_row_erase.md"), "rb").read()
    print("SESSION %s bytes %d CR %d LF %d" % (
        hashlib.sha256(sess).hexdigest(), len(sess), sess.count(b"\r"), sess.count(b"\n")), flush=True)
    sys.exit(code)


def stop(msg):
    STATE["stop"] = msg
    STATE["verdict"] = "INCONCLUSIVE"
    emit("STOP " + msg)
    finish(1)


def energy_ok(rec, target):
    return rec["E"] is not None and abs(rec["E"] - target) <= TOL


def record_start(tag, name, rec, ok):
    emit("START %s %s %s E %s set %s index %s zero %s labels %s" % (
        tag, name, "PASS" if ok else "FAIL", fmt_E(rec["E"]), fmt_set(rec["set"]),
        rec["index"], rec["zero"], fmt_labels(rec["labels"])))


def build_clean(S, parked, ground):
    starts = {}
    phases = {}
    rec, ph, ok = settle_one(parked, S, P3SET, True)
    record_start("clean", "P3", rec, ok)
    if (not ok) or (not energy_ok(rec, CLEAN_P3_E)):
        stop("clean P3")
    starts["P3"] = {"rec": rec, "ok": True}
    phases["P3"] = ph
    rec, ph, ok = settle_one(ground, S, [], True)
    record_start("clean", "ground", rec, ok)
    if (not ok) or (not energy_ok(rec, CLEAN_G_E)):
        stop("clean ground")
    starts["ground"] = {"rec": rec, "ok": True}
    phases["ground"] = ph
    e_own = float(L.energy(ph, L.A0, S))
    e_knob = float(L.energy(ph, L.A0, knob(S, ROWH, 1.0)))
    gap = abs(e_own - e_knob)
    emit("KNOB1 own %.12f knob %.12f gap %.3e" % (e_own, e_knob, gap))
    if gap > TOL:
        stop("knob lambda 1")
    STATE["knob1"] = "PASS"
    rec, ph, ok = make_x0(phases["P3"], S)
    record_start("clean", "X0", rec, ok)
    emit("X0 E %s beside %.12f" % (fmt_E(rec["E"]), X0_READ))
    if not ok:
        stop("clean X0")
    starts["X0"] = {"rec": rec, "ok": True}
    phases["X0"] = ph
    for m, name, expect in ((2, "X0-line2", X0_L2), (4, "X0-line4", X0_L4), (10, "X0-line10", X0_L10)):
        rec, q, ok = settle_one(shift(phases["X0"], m), S, expect, True)
        record_start("clean", name, rec, ok)
        if (not ok) or (not energy_ok(rec, X0_READ)):
            stop("clean " + name)
        starts[name] = {"rec": rec, "ok": True}
        phases[name] = q
    rec, q, ok = settle_one(shift(phases["P3"], 2), S, P3_L2, True)
    record_start("clean", "P3-line2", rec, ok)
    if not ok:
        stop("clean P3-line2")
    starts["P3-line2"] = {"rec": rec, "ok": True}
    phases["P3-line2"] = q
    theta = phases["X0"] + (phases["X0-line4"] - phases["ground"])
    rec, q, ok = settle_one(theta, S, TWO, True)
    record_start("clean", "two-bit", rec, ok)
    if (not ok) or (not energy_ok(rec, TWO_E)):
        stop("clean two-bit")
    starts["two-bit"] = {"rec": rec, "ok": True}
    phases["two-bit"] = q
    return starts, phases


def build_draw_starts(S, parked, ground, clean_ph):
    starts = {}
    phases = {}
    why = []
    rec, ph, ok = settle_one(parked, S, P3SET, True)
    record_start("draw", "P3", rec, ok)
    starts["P3"] = {"rec": rec, "ok": ok}
    phases["P3"] = ph
    if not ok:
        why.append("P3 " + rec["became"])
    rec, ph, ok = settle_one(ground, S, [], True)
    record_start("draw", "ground", rec, ok)
    starts["ground"] = {"rec": rec, "ok": ok}
    phases["ground"] = ph
    if not ok:
        why.append("ground " + rec["became"])
    rec, ph, ok = make_x0(phases["P3"], S)
    record_start("draw", "X0", rec, ok)
    starts["X0"] = {"rec": rec, "ok": ok}
    phases["X0"] = ph
    if not ok:
        why.append("X0 " + rec["became"])
    rec, ph, ok = settle_one(shift(clean_ph["X0"], 10), S, X0_L10, True)
    record_start("draw", "X0-line10", rec, ok)
    starts["X0-line10"] = {"rec": rec, "ok": ok}
    phases["X0-line10"] = ph
    if not ok:
        why.append("X0-line10 " + rec["became"])
    rec, ph, ok = settle_one(shift(clean_ph["P3"], 2), S, P3_L2, True)
    record_start("draw", "P3-line2", rec, ok)
    starts["P3-line2"] = {"rec": rec, "ok": ok}
    phases["P3-line2"] = ph
    if not ok:
        why.append("P3-line2 " + rec["became"])
    theta = clean_ph["X0"] + (clean_ph["X0-line4"] - clean_ph["ground"])
    rec, ph, ok = settle_one(theta, S, TWO, False)
    record_start("draw", "two-bit", rec, ok)
    starts["two-bit"] = {"rec": rec, "ok": ok}
    phases["two-bit"] = ph
    if not ok:
        why.append("two-bit " + rec["became"])
    formed = not why
    return starts, phases, formed, "; ".join(why)


def scan_row(tag, phases, S, bonds_extra):
    order = (
        ("P3", "P3", P3SET, True),
        ("ground", "ground", [], False),
        ("X0", "X0", RIGHT, True),
        ("X0-line10", "X0-line10", X0_L10, False),
        ("P3-line2", "P3-line2", P3_L2, False),
        ("two-bit", "two-bit", TWO, False),
    )
    scans = {}
    for key, name, start_set, with_bisect in order:
        scans[name] = scan_start(phases[key], start_set, S, ROWH, tag, name, with_bisect)
        sheds_and_returns(tag, name, scans[name])
    for key, name, start_set in bonds_extra:
        scans[name] = scan_start(phases[key], start_set, S, ROWV if name.startswith("rowV") else ROWH, tag, name, False)
        sheds_and_returns(tag, name, scans[name])
    return scans


def do_letter2(row, parked, ground, clean_ph):
    k = row["k"]
    J2, tau2, _xi, _eta, _c = build_draw(k)
    jok = bool(np.array_equal(J2, row["J"]) and np.array_equal(tau2, row["tau"]))
    note_replay("REPLAY DRAW %d Jtau %s" % (k, "MATCH" if jok else "MISS"), jok)
    starts, phases, formed, why = build_draw_starts(row["S"], parked, ground, clean_ph)
    for name in ("P3", "ground", "X0", "X0-line10", "P3-line2", "two-bit"):
        old = row["starts"][name]["rec"]
        new = starts[name]["rec"]
        same = old.get("buf") == new.get("buf") and old.get("set") == new.get("set") and old.get("labels") == new.get("labels") and old.get("E") == new.get("E")
        note_replay("REPLAY START %d %s %s buf %s old %s" % (
            k, name, "MATCH" if same else "MISS", new.get("buf"), old.get("buf")), same)
    if not row["formed"]:
        old = row["starts"]["P3"]["rec"]
        new = starts["P3"]["rec"]
        same = old.get("buf") == new.get("buf") and old.get("set") == new.get("set") and old.get("labels") == new.get("labels") and old.get("E") == new.get("E")
        note_replay("REPLAY SETTLE %d %s buf %s old %s" % (
            k, "MATCH" if same else "MISS", new.get("buf"), old.get("buf")), same)
        return
    col = row["scans"]["X0"]["collapse"]
    if col["level"] is None:
        replay_level(row["phases"]["X0"], RIGHT, row["S"], ROWH, row["scans"]["X0"]["grid"][1])
    else:
        replay_level(row["phases"]["X0"], RIGHT, row["S"], ROWH, col["lower"])
        if col["hi"] == 1.0 or col["upper"] is None:
            buf = row["starts"]["X0"]["rec"]["buf"]
            note_replay("REPLAY lam 1 upper START %s buf %s" % ("MATCH", buf), True)
        else:
            replay_level(row["phases"]["X0"], RIGHT, row["S"], ROWH, col["upper"])
    replay_level(row["phases"]["P3"], P3SET, row["S"], ROWH, row["scans"]["P3"]["grid"][1])
    replay_level(row["phases"]["ground"], [], row["S"], ROWH, row["scans"]["ground"]["grid"][1])
    replay_level(row["phases"]["two-bit"], TWO, row["S"], ROWH, row["scans"]["two-bit"]["grid"][1])


def body():
    global SESS, HASH, L
    digest, raw = sha_file(LETTER)
    cr, lf = raw.count(b"\r"), raw.count(b"\n")
    print("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf), flush=True)
    SESS = open(os.path.join(HERE, "SESSION_row_erase.md"), "w", encoding="utf-8", newline="\n")
    SESS.write("SEAL %s bytes %d CR %d LF %d\n" % (digest, len(raw), cr, lf))
    SESS.flush()
    HASH = digest
    if digest != EXPECT_LETTER or len(raw) != 24310 or cr != 0 or lf != 209:
        stop("letter hash")
    self_raw = open(os.path.join(HERE, "run_row_erase.py"), "rb").read()
    emit("SCRIPT %s bytes %d CR %d LF %d" % (
        hashlib.sha256(self_raw).hexdigest(), len(self_raw), self_raw.count(b"\r"), self_raw.count(b"\n")))
    emit("Python %s" % sys.version.split()[0])
    emit("NumPy %s" % np.__version__)
    p_digest, p_raw = sha_file(PROMPT)
    p_cr, p_lf = p_raw.count(b"\r"), p_raw.count(b"\n")
    emit("PROMPT %s bytes %d CR %d LF %d" % (p_digest, len(p_raw), p_cr, p_lf))
    if p_digest != EXPECT_PROMPT or len(p_raw) != 9918 or p_cr != 0 or p_lf != 66:
        stop("prompt hash")
    emit("NOTE < 0.1 sorts below every finite collapse level for the median, minimum, and maximum. An even median that straddles < 0.1 and a number is reported as that pair.")
    emit("NOTE the shared prefix is used. A bisection upper end of 1.0 is the start and is not a knob relaxation. A return-buffer mismatch is a replay miss. The weakest-Ic bond is the lowest index on a tie.")
    gv = g(0.94)
    STATE["g094"] = gv
    emit("G 0.94 %.17g" % gv)
    if abs(gv - G_TARGET) > TOL:
        stop("g")
    arrays = check_files()
    sys.path.insert(0, HERE)
    import SHAPE_LIB as Lmod
    L = Lmod
    if L.NB != 288:
        stop("NB")
    bond_check()
    tlib = time.time()
    library_check()
    emit("LIBRARY SECONDS %.3f" % (time.time() - tlib))
    clean_S = L.setting("tau", 0.94, "all")
    parked = np.array(arrays["PARKED_3x2_t060.npy"], dtype=float, copy=True)
    ground = np.array(arrays["GROUND_chiralA_H05.npy"], dtype=float, copy=True)
    starts, phases = build_clean(clean_S, parked, ground)
    built = []
    clips = 0
    for k in range(50):
        Jk, tk, xi, eta, c = build_draw(k)
        clips += c
        built.append({"k": k, "J": Jk, "tau": tk, "xi": xi, "eta": eta})
    STATE["clips"] = clips
    STATE["xi0"] = built[0]["xi"]
    STATE["eta0"] = built[0]["eta"]
    STATE["seed0"] = seed_of("rowerase:0")
    STATE["seed49"] = seed_of("rowerase:49")
    emit("seed rowerase:0 %d" % STATE["seed0"])
    emit("seed rowerase:49 %d" % STATE["seed49"])
    emit("XI0 %s" % " ".join(repr(float(x)) for x in built[0]["xi"][:3]))
    emit("ETA0 %s" % " ".join(repr(float(x)) for x in built[0]["eta"][:3]))
    emit("CLIP %d" % clips)
    STATE["batch"] = batch_means(built)
    t_clean = time.time()
    r_clean = STATE["runs"]
    extra = (
        ("X0-line2", "X0-line2", X0_L2),
        ("X0-line4", "X0-line4", X0_L4),
        ("ground", "rowV-ground", []),
        ("X0", "rowV-X0", RIGHT),
        ("P3", "rowV-P3", P3SET),
    )
    scans = scan_row("clean", phases, clean_S, extra)
    repro_ok = True
    repro_ok &= check_repro("rowH ground", scans["ground"]["grid"], "K")
    repro_ok &= check_repro("rowH X0", scans["X0"]["grid"], "X0")
    repro_ok &= check_repro("rowH P3", scans["P3"]["grid"], "P3")
    repro_ok &= check_repro("rowH X0-line2", scans["X0-line2"]["grid"], "K")
    repro_ok &= check_repro("rowH X0-line4", scans["X0-line4"]["grid"], "K")
    repro_ok &= check_repro("rowH X0-line10", scans["X0-line10"]["grid"], "K")
    repro_ok &= check_repro("rowH P3-line2", scans["P3-line2"]["grid"], "K")
    repro_ok &= check_repro("rowH two-bit", scans["two-bit"]["grid"], "TWO")
    repro_ok &= check_repro("rowV ground", scans["rowV-ground"]["grid"], "K")
    repro_ok &= check_repro("rowV X0", scans["rowV-X0"]["grid"], "VX0")
    repro_ok &= check_repro("rowV P3", scans["rowV-P3"]["grid"], "K")
    STATE["clean"] = {"starts": starts, "phases": phases, "scans": scans, "S": clean_S}
    if not repro_ok:
        stop("reproduction")
    pace("clean", t_clean, r_clean)
    emit("LETTER0 PASS")
    emit("LETTER1 CLEAN")
    for name, scanned in scans.items():
        emit("REPRINT " + compact_scan(name, scanned))
    emit("ROW FLUSH clean")
    t_draws = time.time()
    r_draws = STATE["runs"]
    for item in built:
        k = item["k"]
        emit("DRAW RELAX %d" % k)
        S = make_setting("rowerase-%d" % k, item["J"], item["tau"])
        dst, dph, formed, why = build_draw_starts(S, parked, ground, phases)
        info = wire_of(item["J"], item["tau"])
        emit_wire("draw-%d" % k, info)
        row = {
            "k": k, "J": item["J"], "tau": item["tau"], "S": S, "starts": dst,
            "formed": formed, "why": why, "wire": info, "scans": {}, "phases": {},
        }
        if formed:
            row["phases"] = dph
            row["scans"] = scan_row("draw-%d" % k, dph, S, ())
            for name in ("X0", "two-bit"):
                bits = []
                for lv in range(9, 0, -1):
                    rec = row["scans"][name]["grid"][lv]
                    bits.append("%.1f:%s" % (lv / 10, rec["class"]))
                emit("LANDING draw-%d %s %s" % (k, name, " ".join(bits)))
        else:
            emit("ROW draw-%d LEFT OUT %s" % (k, why))
        if k not in (0, 49):
            row["phases"] = {}
        emit("ROW FLUSH %d" % k)
        STATE["rows"].append(row)
        if k == 9:
            pace("draw9", t_draws, r_draws)
    pace("letter1", t_draws, r_draws)
    for k in (0, 49):
        do_letter2(STATE["rows"][k], parked, ground, phases)
    score_all()
    finish(0)


def self_test():
    assert HASH is None
    assert abs(g(0.94) - G_TARGET) <= TOL
    lam = (4 / 10 + 5 / 10) / 2.0
    down, up = path_of(lam)
    assert down == [9 / 10, 8 / 10, 7 / 10, 6 / 10, 5 / 10, lam]
    assert up == [5 / 10, 6 / 10, 7 / 10, 8 / 10, 9 / 10]
    hi = (9 / 10 + 1.0) / 2.0
    down, up = path_of(hi)
    assert down == [hi] and up == []
    down, up = path_of(4 / 10)
    assert down == [9 / 10, 8 / 10, 7 / 10, 6 / 10, 5 / 10, 4 / 10]
    assert up == [5 / 10, 6 / 10, 7 / 10, 8 / 10, 9 / 10]
    assert down.count(4 / 10) == 1
    cut = (4 / 10 + 5 / 10) / 2.0

    def run_at(x, bound=cut):
        return {"unchanged": x >= bound}

    level, lo, hi_end, n, bad = bisect_from(4 / 10, 5 / 10, run_at)
    assert not bad and hi_end - lo < BIS and lo < cut <= hi_end and abs(level - cut) < BIS
    level, lo, hi_end, n, bad = bisect_from(9 / 10, 1.0, lambda x: run_at(x, 0.95))
    assert not bad and abs(level - 0.95) < BIS
    assert classify(LINE4, P3SET, 0, 1, False, True) == "Line 4"
    assert classify([1, 2], P3SET, 0, 1, False, True) == "Other"
    assert classify([], [], 0, 0, False, True) == "Kept"
    assert classify([], P3SET, 0, 0, False, True) == "Empty"
    assert classify(P3SET, P3SET, 1, 1, False, True) == "Unclassified"
    assert classify(RIGHT, RIGHT, 0, 1, False, True) == "Kept"
    rs = avg_ranks([-math.inf, -math.inf, 0.2, 0.4])
    assert rs[0] == rs[1] == 1.5 and rs[2] == 3 and rs[3] == 4
    assert spearman([1, 2, 3], [3, 2, 1]) == -1.0
    assert spearman([-math.inf, -math.inf], [1.0, 2.0]) is None
    assert rho_pair([None] * 13 + [0.2] * 37, list(range(50))) is None
    assert rho_pair([None] * 12 + [0.2] * 38, list(range(50))) is not None
    assert not (12 * 4 > 50)
    assert 13 * 4 > 50
    assert not (1 * 4 > 4)
    assert callable(do_bisect)
    st = collapse_stats([None, 0.2, 0.4, 0.6])
    assert st["min"] is None and st["max"] == 0.6 and st["n_lt"] == 1
    print("SELFTEST PASS")


if __name__ == "__main__":
    if os.environ.get("ROW_ERASE_SELFTEST") == "1":
        self_test()
        sys.exit(0)
    try:
        body()
    except SystemExit:
        raise
    except Exception:
        tb = traceback.format_exc()
        try:
            emit(tb)
        except Exception:
            print(tb, flush=True)
        if not IN_FINISH:
            stop("exception")
        sys.exit(1)
