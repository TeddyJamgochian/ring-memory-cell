"""run_pi_forecast.py -- PREDICTION_pi_forecast.md

New code, listed in this header:
- g, the critical-current factor of one tau junction
- the side forecast and the three-way forecast
- the forecast table and its SHA-256, flushed before any draw relaxation
- the dead band g0, chosen from pi_balance's 50 draws before any new draw
- the reader of OUTCOME_pi_balance.md (SWITCH, ORDER, and WIRE lines)
- tilted A: middle pi, plus an offset on bond 16; imbalance alone for Letter 2
- tilt-phase index: eigenvalues of hess at the tilted A
- classes of the return: Left, Right, Empty, Kept, Other, Unclassified
- the eps grid and the bisection, including an Unclassified end and both halves
- draws: v2's D-arm rule, with this letter's forecast: seeds
- Letter 1 score, Letter 2 fits as written, Letter 3 replays

The class-at-0 rule is the one in BALANCE_CROSSINGS_CHECK.py: the class after
every switch whose midpoint is strictly below 0, or the row's single class
when it has no switch. That script parses a box table. This outcome is SWITCH
lines, so the reader is new and the rule is the script's.

Reused from run_pi_balance.py where the rule is the same: seal-before-session,
file and buffer hashes, streamed library check, relax cap, chi-sum, spectrum
versus index_zero, buffer hash, grid, bisection, monotonic test, classes.

Run machinery, not physics: os, sys, subprocess, datetime, time.
Imports: numpy, hashlib, math, and SHAPE_LIB after its file hash is checked.
SciPy is not imported. No other project file is imported.
"""
import datetime
import hashlib
import math
import os
import re
import subprocess
import sys
import time
from collections import Counter
from math import comb

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LETTER = "PREDICTION_pi_forecast.md"
PROMPT = "FOR_GROK_pi_forecast.md"
EXPECT_LETTER = "6a252d5d7a77c4b304ed6ec04d71cb1da2cbbc416cf55a75e767da8620729159"
EXPECT_PROMPT = "08194be2023e56f08740198aaa35cee3f1aab5d43f3dafd0ea21dd97c5fd990a"
FILES = {
    "drawing_card_v2.py": "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    "SHAPE_LIB.py": "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75",
    "SHAPE_LIB_CHECK.py": "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77",
    "CRITERIA_plain_ffxy.md": "8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828",
    "PREDICTION_uniform_array_v2.md": "78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9",
    "PREDICTION_pi_tau.md": "84daa3d5905eca9f0c809ba716ae5eca910211c7978abae380ada9ff5d094175",
    "OUTCOME_pi_tau.md": "6676e8b5588b38e32d239ff108ce0b481552e1d7deb0976c75d0338b70d5009c",
    "PREDICTION_pi_balance.md": "0dd780ff01f3c479886988c3c8d0e8d0c711768e7ebafa6d18eae86c09305e08",
    "OUTCOME_pi_balance.md": "e956fd3c355949480afef905a5b2ce75a0d305454098759354860dbb71d1a372",
    "BALANCE_CROSSINGS_CHECK.py": "5785fdab9240359f3cbe276c29f5906d26d98558407db8617d57cc0f0d23d6bc",
    "PARKED_3x2_t060.npy": "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d",
}
BUFFERS = {
    "PARKED_3x2_t060.npy": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
SOFT = ("OUTCOME_pi_balance.md", "BALANCE_CROSSINGS_CHECK.py")
BONDS = (16, 18, 20)
BOND_NAME = {16: "H(8,0)", 18: "H(9,0)", 20: "H(10,0)"}
P3SET = [8, 9, 10, 140, 141, 142]
LEFT = [8, 9, 140, 141]
RIGHT = [9, 10, 141, 142]
CLEAN_E = -1132.725561290245
TILT_E = -1138.096970928477
RET_E = -1138.056800749073
TILT_LAB = {16: -1, 18: 1, 20: -1}
G_TARGET = 1.6064915440790137
TOL = 1e-9
WIDTH = 1e-6
TOM = {"A": True, "B": False, "C": True, "D": True, "E": True, "F": True, "G": True}
FITS = (
    ("Left|Empty", -0.056, 1.627),
    ("Empty|Right", 0.073, 2.446),
    ("Kept|Right", 0.018, 1.891),
)
FIT_NAMES = {name for name, _a, _b in FITS}
TH = np.linspace(0.0, math.pi, 400001)

T0 = time.time()
SESS = None
HASH = None
L = None
STATE = {
    "stop": None,
    "library": None,
    "xi0": None,
    "eta0": None,
    "clips": None,
    "pairs": 0,
    "g0": None,
    "g0_count": None,
    "g0_count0": None,
    "g0_why": None,
    "forecast_hash": None,
    "forecast_flushed": False,
    "blob": None,
    "draws": [],
    "ph": [],
    "l2": [],
    "grid0_miss": [],
    "replay": None,
    "draw_replay": None,
    "forecast_replay": None,
    "verdict": None,
    "reasons": [],
    "priors": [],
    "l0": {},
    "score": {},
    "pace": None,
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


def eps_grid():
    return [-0.4 + 0.02 * k for k in range(41)]


def g(tau):
    return float(np.max(np.sin(TH) / np.sqrt(1.0 - float(tau) * np.sin(TH / 2.0) ** 2)))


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


def fmt_lab(lab):
    if lab is None or L is None:
        return "-"
    return L.fmt(L.as_dict(lab))


def lab_map(lab):
    if lab is None:
        return None
    return {int(b): int(lab[b]) for b in np.flatnonzero(lab)}


def nclip(x, lo, hi):
    return int(np.count_nonzero((x < lo) | (x > hi)))


def population_std(xs):
    a = np.asarray(list(xs), dtype=np.float64)
    n = int(a.size)
    if n == 0:
        return float("nan"), 0
    mean = float(a.mean())
    var = float(np.mean((a - mean) ** 2))
    return math.sqrt(var), n


def sign_tail(hits, n):
    if n <= 0:
        return float("nan")
    return sum(comb(n, i) for i in range(hits, n + 1)) / 2 ** n


def side_of(ic16, ic20):
    if ic16 < ic20:
        return "Right"
    if ic16 > ic20:
        return "Left"
    return "Empty"


def three_of(gap, side, g0):
    if abs(gap) <= g0:
        return "Empty"
    return side


def forecast_line(k, ic16, ic20, gap, side, three):
    return "%d,%s,%s,%s,%s,%s" % (
        k, repr(float(ic16)), repr(float(ic20)), repr(float(gap)), side, three)


def is_monotonic(ordered):
    seq = [p["class"] for p in ordered if p["class"] != "Unclassified"]
    if not seq:
        return True
    runs = []
    for c in seq:
        if not runs or runs[-1] != c:
            runs.append(c)
    if len(runs) != len(set(runs)):
        return False
    if "Left" in runs and "Right" in runs and "Empty" in runs:
        iE = runs.index("Empty")
        iL = runs.index("Left")
        iR = runs.index("Right")
        if not (min(iL, iR) < iE < max(iL, iR)):
            return False
    return True


def empty_window(ordered, switches, unresolved):
    empty_pts = [p for p in ordered if p["class"] == "Empty"]
    if not empty_pts:
        return {"empty": False, "open": False, "open_lo": False, "open_hi": False,
                "width": 0.0, "edge_unresolved": False, "low": None, "high": None}
    first_e = empty_pts[0]["x"]
    last_e = empty_pts[-1]["x"]
    open_lo = ordered[0]["class"] == "Empty"
    open_hi = ordered[-1]["class"] == "Empty"
    edge = False
    for u in unresolved:
        ends = ((u["lo"], u["lo_class"]), (u["hi"], u["hi_class"]))
        empty_ends = [e for e in ends if e[1] == "Empty"]
        other = [e for e in ends if e[1] != "Empty"]
        if len(empty_ends) == 1 and len(other) == 1:
            ex = empty_ends[0][0]
            if ex == first_e or ex == last_e:
                edge = True
    low = None
    high = None
    for s in switches:
        if s["hi_class"] == "Empty" and s["lo_class"] != "Empty" and s["hi"] == first_e:
            low = s
        if s["lo_class"] == "Empty" and s["hi_class"] != "Empty" and s["lo"] == last_e:
            high = s
    width = None
    if (not open_lo) and (not open_hi) and low is not None and high is not None:
        width = high["mid"] - low["mid"]
    return {"empty": True, "open": open_lo or open_hi, "open_lo": open_lo, "open_hi": open_hi,
            "width": width, "edge_unresolved": edge, "low": low, "high": high}


def judge_row(ordered, switches, unresolved):
    uniq = []
    for p in ordered:
        if p["class"] not in uniq:
            uniq.append(p["class"])
    noswitch = uniq[0] if len(uniq) == 1 else None
    resolved = sorted(switches, key=lambda s: (s["mid"], s["lo"]))
    lower = resolved[0] if resolved else None
    upper = resolved[-1] if resolved else None
    same_point = bool(resolved) and resolved[0]["mid"] == resolved[-1]["mid"]
    return {"ordered": ordered, "switches": resolved, "unresolved": unresolved,
            "mono": is_monotonic(ordered), "window": empty_window(ordered, switches, unresolved),
            "lower": lower, "upper": upper, "same_point": same_point, "noswitch": noswitch}


def scan_axis(xs, run_at):
    xs = [float(x) for x in xs]
    points = {}
    for x in xs:
        points[x] = run_at(x)
    q = []
    for a, b in zip(xs, xs[1:]):
        if points[a]["class"] != points[b]["class"]:
            q.append((a, b))
    unresolved = []
    switches = []
    seen = set()
    steps = 0
    while q:
        steps += 1
        if steps > 10000:
            emit("BISECT cap")
            for lo, hi in q:
                unresolved.append({"lo": lo, "hi": hi, "lo_class": points[lo]["class"],
                                   "hi_class": points[hi]["class"], "mid": None,
                                   "mid_class": None, "why": "bisect-cap"})
            break
        lo, hi = q.pop(0)
        if (lo, hi) in seen:
            continue
        seen.add((lo, hi))
        lc = points[lo]["class"]
        hc = points[hi]["class"]
        pack = {"lo": lo, "hi": hi, "lo_class": lc, "hi_class": hc}
        if lc == "Unclassified" or hc == "Unclassified":
            pack.update({"mid": None, "mid_class": None, "why": "end"})
            unresolved.append(pack)
            emit("UNRESOLVED end %.17g %s %.17g %s" % (lo, lc, hi, hc))
            continue
        if hi - lo < WIDTH:
            mid = 0.5 * (lo + hi)
            switches.append({"lo": lo, "hi": hi, "lo_class": lc, "hi_class": hc, "mid": mid,
                             "lo_rec": points[lo], "hi_rec": points[hi]})
            emit("SWITCH %.17g %s|%s %.17g %.17g" % (mid, lc, hc, lo, hi))
            continue
        mid = 0.5 * (lo + hi)
        if not (lo < mid < hi):
            pack.update({"mid": mid, "mid_class": None, "why": "float-key"})
            unresolved.append(pack)
            emit("UNRESOLVED float-key %.17g %s %.17g %s" % (lo, lc, hi, hc))
            continue
        if mid not in points:
            points[mid] = run_at(mid)
        mc = points[mid]["class"]
        if mc == "Unclassified":
            pack.update({"mid": mid, "mid_class": mc, "why": "midpoint"})
            unresolved.append(pack)
            emit("UNRESOLVED midpoint %.17g %s %.17g %s" % (lo, lc, hi, hc))
            continue
        if mc == lc and mc != hc:
            q.append((mid, hi))
        elif mc == hc and mc != lc:
            q.append((lo, mid))
        elif mc != lc and mc != hc:
            q.append((lo, mid))
            q.append((mid, hi))
        else:
            pack.update({"mid": mid, "mid_class": mc, "why": "class-both"})
            unresolved.append(pack)
            emit("UNRESOLVED class-both %.17g %s %.17g %s" % (lo, lc, hi, hc))
    ordered = [{"x": x, "rec": points[x], "class": points[x]["class"]} for x in sorted(points)]
    judged = judge_row(ordered, switches, unresolved)
    judged["by_x"] = points
    return judged


def class_seq(ordered):
    return ",".join(p["class"] for p in ordered)


def window_text(w):
    if not w["empty"]:
        return "width 0"
    bits = []
    if w["open_lo"]:
        bits.append("open-low")
    if w["open_hi"]:
        bits.append("open-high")
    if w["width"] is not None:
        bits.append("width %.6e" % w["width"])
    elif not w["open"]:
        bits.append("width unresolved")
    if w["edge_unresolved"]:
        bits.append("edge-unresolved")
    return " ".join(bits)


def switch_text(s):
    return "mid %.17g %s|%s lo %.17g hi %.17g" % (
        s["mid"], s["lo_class"], s["hi_class"], s["lo"], s["hi"])


def angle_text(rec):
    if not rec:
        return "-"
    tilt = rec.get("tilt")
    if not tilt or not tilt.get("angles"):
        return "-"
    return "%.6f %.6f %.6f" % tilt["angles"]


def ret_angle_text(rec):
    if not rec or not rec.get("ret") or not rec["ret"].get("angles"):
        return "-"
    return "%.6f %.6f %.6f" % rec["ret"]["angles"]


def blank_phase():
    return {"E": None, "set": None, "index": None, "zero": None, "l1": None,
            "angles": None, "lab": None, "capped": True, "chi_ok": False, "buf": None}


def lam_of(ev):
    above = ev[ev > TOL]
    return float(above[0]) if above.size else float("nan")


def angle_deg(ph, b):
    th = float(L.wrap(ph[L.HD[b]] - ph[L.TL[b]] - L.A0[b]))
    return th * 180.0 / math.pi


def chi_ok(ph0, ph1, lab):
    d = (L.chi(ph1) - L.chi(ph0)).astype(np.int64)
    pred = np.asarray(lab, dtype=np.int64) @ np.asarray(L.WIND, dtype=np.int64)
    return bool(np.array_equal(d, pred))


def measure(q, lab, A, S, ph0, use_zero):
    if use_zero:
        i, z, ev = L.index_zero(q, S)
        l1 = lam_of(ev)
    else:
        ev = np.linalg.eigvalsh(L.hess(q, A, S))
        i = int((ev < -TOL).sum())
        z = int((np.abs(ev) <= TOL).sum())
        l1 = lam_of(ev)
    E = float(L.energy(q, A, S))
    s = [int(f) for f in L.dset(q)]
    angles = (angle_deg(q, 16), angle_deg(q, 18), angle_deg(q, 20))
    buf = hashlib.sha256(np.ascontiguousarray(q).tobytes()).hexdigest()
    lab = np.array(lab, copy=True)
    return {"E": E, "set": s, "index": i, "zero": z, "l1": l1, "angles": angles,
            "lab": lab, "capped": False, "chi_ok": chi_ok(ph0, q, lab), "buf": buf}


def relax_into(ph, A, S, use_zero, keep_q):
    try:
        q, lab, _n = L.relax(ph, A, S)
    except RuntimeError as ex:
        if "relax cap" not in str(ex):
            raise
        return blank_phase(), None
    rec = measure(q, lab, A, S, ph, use_zero)
    held = q if keep_q else None
    return rec, held


def classify(tilt, ret):
    capped = tilt["capped"] or ret["capped"]
    unusable = (not tilt["chi_ok"]) or (not ret["chi_ok"])
    if capped or unusable or (ret["index"] is not None and ret["index"] >= 1) or (ret["zero"] is not None and ret["zero"] >= 2):
        return "Unclassified"
    s = ret["set"]
    if s == LEFT:
        return "Left"
    if s == RIGHT:
        return "Right"
    if s == []:
        return "Empty"
    if s == P3SET:
        return "Kept"
    return "Other"


def run_pair(ph, A_on, S_on, S_ret):
    STATE["pairs"] += 1
    tilt, held = relax_into(ph, A_on, S_on, False, True)
    if held is None:
        ret = blank_phase()
    else:
        ret, _drop = relax_into(held, L.A0, S_ret, True, False)
    same = tilt["set"] is not None and ret["set"] is not None and tilt["set"] == ret["set"]
    return {"tilt": tilt, "ret": ret, "class": classify(tilt, ret), "same": bool(same)}


def phase_text(p):
    if p["angles"] is None:
        ang = "-"
    else:
        ang = "%.6f %.6f %.6f" % p["angles"]
    idx = "-" if p["index"] is None else str(p["index"])
    zero = "-" if p["zero"] is None else str(p["zero"])
    return "E %s set %s index %s zero %s lambda1 %s angles %s labels %s" % (
        fmt_E(p["E"]), fmt_set(p["set"]), idx, zero, fmt_l1(p["l1"]), ang, fmt_lab(p["lab"]))


def run_line(tag, kind, x, rec):
    flags = []
    if rec["tilt"]["capped"] or rec["ret"]["capped"]:
        flags.append("capped")
    if (not rec["tilt"]["chi_ok"]) or (not rec["ret"]["chi_ok"]):
        flags.append("unusable")
    extra = (" " + ",".join(flags)) if flags else ""
    return "RUN %s %s x %.17g class %s same %d tilt %s return %s%s" % (
        tag, kind, x, rec["class"], 1 if rec["same"] else 0,
        phase_text(rec["tilt"]), phase_text(rec["ret"]), extra)


def A_tilt(eps):
    A = np.array(L.A0, dtype=float, copy=True)
    A[18] = math.pi
    A[16] = float(L.A0[16]) + float(eps)
    return A


def A_alone(eps):
    A = np.array(L.A0, dtype=float, copy=True)
    A[16] = float(L.A0[16]) + float(eps)
    return A


def make_setting(name, J, tau):
    return L.Setting(name, J=np.array(J, dtype=float, copy=True),
                     w=np.zeros(L.NB), tau=np.array(tau, dtype=float, copy=True))


def control_ok(rec):
    lab = rec["ret"]["lab"]
    return rec["class"] == "Kept" and lab is not None and not bool(np.any(lab))


def build_draw(k):
    gen = np.random.default_rng(seed_of("forecast:%d" % k))
    xi = gen.standard_normal(L.NB)
    eta = gen.standard_normal(L.NB)
    j_raw = 1.0 + 0.05 * xi
    t_raw = 0.94 + 0.03 * eta
    c = nclip(j_raw, 0.5, 1.5) + nclip(t_raw, 0.80, 0.99)
    J = np.clip(j_raw, 0.5, 1.5)
    tau = np.clip(t_raw, 0.80, 0.99)
    return J, tau, xi, eta, c


def wire_text(J, tau):
    parts = []
    for b in BONDS:
        parts.append("%s J %.17g tau %.17g" % (BOND_NAME[b], float(J[b]), float(tau[b])))
    return " ".join(parts)


def same_phase(a, b):
    if a["capped"] or b["capped"]:
        return False
    if a["E"] != b["E"] or a["set"] != b["set"]:
        return False
    if a["lab"] is None or b["lab"] is None:
        return False
    return bool(np.array_equal(a["lab"], b["lab"]))


def phase_match(a, b):
    if a["capped"] and b["capped"]:
        return a["E"] == b["E"] and a["set"] == b["set"] and a["lab"] is None and b["lab"] is None
    return same_phase(a, b)


def check_files():
    soft_fail = []
    for name, exp in FILES.items():
        path = os.path.join(HERE, name)
        if not os.path.exists(path):
            emit("HASH %s FAIL missing" % name)
            if name in SOFT:
                soft_fail.append("%s missing" % name)
                continue
            stop("hash %s" % name)
        got, _raw = sha_file(name)
        if got != exp:
            emit("HASH %s FAIL %s" % (name, got))
            if name in SOFT:
                soft_fail.append("%s hash" % name)
                continue
            stop("hash %s" % name)
        emit("HASH %s PASS" % name)
    arrays = {}
    for name, exp in BUFFERS.items():
        arr = np.load(os.path.join(HERE, name))
        got = hashlib.sha256(arr.tobytes()).hexdigest()
        if got != exp:
            emit("BUFFER %s FAIL %s" % (name, got))
            stop("buffer %s" % name)
        emit("BUFFER %s PASS" % name)
        arrays[name] = arr
    return arrays, soft_fail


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


def read_balance(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    sw = {k: [] for k in range(50)}
    order = {}
    wire = {}
    sw_re = re.compile(r"DRAW (\d+) SWITCH mid ([-+0-9.eE]+) (\w+)\|(\w+)")
    ord_re = re.compile(r"DRAW (\d+) ORDER (.+)")
    wire_re = re.compile(
        r"DRAW (\d+) WIRE H\(8,0\) J ([-+0-9.eE]+) tau ([-+0-9.eE]+) "
        r"H\(9,0\) J ([-+0-9.eE]+) tau ([-+0-9.eE]+) "
        r"H\(10,0\) J ([-+0-9.eE]+) tau ([-+0-9.eE]+)")
    for line in lines:
        m = sw_re.match(line)
        if m:
            sw[int(m.group(1))].append((m.group(3), m.group(4), float(m.group(2))))
            continue
        m = ord_re.match(line)
        if m:
            order[int(m.group(1))] = m.group(2).split(",")
            continue
        m = wire_re.match(line)
        if m:
            wire[int(m.group(1))] = {
                "J16": float(m.group(2)), "t16": float(m.group(3)),
                "J18": float(m.group(4)), "t18": float(m.group(5)),
                "J20": float(m.group(6)), "t20": float(m.group(7)),
            }
    if len(order) != 50 or len(wire) != 50:
        return None
    def class_at(k):
        pts = sw[k]
        if not pts:
            uniq = list(dict.fromkeys(order[k]))
            if len(uniq) != 1:
                return None
            return uniq[0]
        classes = [pts[0][0]] + [hi for _lo, hi, _mid in pts]
        mids = [mid for _lo, _hi, mid in pts]
        return classes[sum(x < 0.0 for x in mids)]
    c0 = {}
    for k in range(50):
        c0[k] = class_at(k)
        if c0[k] is None:
            return None
    return {"class": c0, "wire": wire}


def three_way_count(c0, gap, ic16, ic20, g0):
    n = 0
    for k in range(50):
        if c0[k] in ("Kept", "Other", "Unclassified"):
            continue
        side = side_of(ic16[k], ic20[k])
        if three_of(gap[k], side, g0) == c0[k]:
            n += 1
    return n


def dead_band(soft_fail):
    if soft_fail:
        why = "hash " + "; ".join(soft_fail)
        emit("G0 FALLBACK %s" % why)
        STATE["g0"] = 0.0
        STATE["g0_why"] = why
        return
    path = os.path.join(HERE, "OUTCOME_pi_balance.md")
    parsed = read_balance(path)
    if parsed is None:
        emit("G0 FALLBACK tables")
        STATE["g0"] = 0.0
        STATE["g0_why"] = "tables"
        return
    c0 = parsed["class"]
    wire = parsed["wire"]
    gs = {}
    def cached(t):
        t = float(t)
        if t not in gs:
            gs[t] = g(t)
        return gs[t]
    ic16 = {k: wire[k]["J16"] * cached(wire[k]["t16"]) for k in range(50)}
    ic20 = {k: wire[k]["J20"] * cached(wire[k]["t20"]) for k in range(50)}
    gap = {k: math.log(ic16[k] / ic20[k]) for k in range(50)}
    counts = Counter(c0.values())
    sheds = [k for k in range(50) if c0[k] in ("Left", "Right")]
    hits = [k for k in sheds if (c0[k] == "Right") == (ic16[k] < ic20[k])]
    misses = [k for k in sheds if k not in hits]
    emit("REPRO classes Right %d Empty %d Left %d Kept %d" % (
        counts.get("Right", 0), counts.get("Empty", 0), counts.get("Left", 0), counts.get("Kept", 0)))
    emit("REPRO sheds %d lower-Ic %d" % (len(sheds), len(hits)))
    for k in misses:
        emit("REPRO miss %d %s gap %+.4f" % (k, c0[k], gap[k]))
    ok = (counts.get("Right", 0) == 21 and counts.get("Empty", 0) == 12
          and counts.get("Left", 0) == 16 and counts.get("Kept", 0) == 1
          and len(counts) == 4 and len(sheds) == 37 and len(hits) == 36
          and misses == [24] and ("%+.4f" % gap[24]) == "+0.0019")
    emit("REPRO %s" % ("PASS" if ok else "FAIL"))
    if not ok:
        emit("G0 FALLBACK reproduction")
        STATE["g0"] = 0.0
        STATE["g0_why"] = "reproduction"
        return
    cands = [0.0] + [abs(gap[k]) for k in range(50)]
    best_n = None
    best_g = None
    for cand in cands:
        n = three_way_count(c0, gap, ic16, ic20, cand)
        if best_n is None or n > best_n or (n == best_n and cand < best_g):
            best_n = n
            best_g = cand
    n0 = three_way_count(c0, gap, ic16, ic20, 0.0)
    STATE["g0"] = float(best_g)
    STATE["g0_count"] = int(best_n)
    STATE["g0_count0"] = int(n0)
    STATE["g0_why"] = None
    emit("G0 %.17g count %d count0 %d" % (best_g, best_n, n0))


def strength_of(J, tau, cache):
    t16 = float(tau[16])
    t20 = float(tau[20])
    if t16 not in cache:
        cache[t16] = g(t16)
    if t20 not in cache:
        cache[t20] = g(t20)
    ic16 = float(J[16]) * cache[t16]
    ic20 = float(J[20]) * cache[t20]
    gap = math.log(ic16 / ic20)
    side = side_of(ic16, ic20)
    three = three_of(gap, side, STATE["g0"])
    return ic16, ic20, gap, side, three


def blob_from(stored, cache):
    lines = []
    packs = []
    for k, (J, tau) in enumerate(stored):
        ic16, ic20, gap, side, three = strength_of(J, tau, cache)
        lines.append(forecast_line(k, ic16, ic20, gap, side, three))
        packs.append({"k": k, "J": J, "tau": tau, "ic16": ic16, "ic20": ic20,
                      "gap": gap, "side": side, "three": three})
    blob = ("\n".join(lines) + "\n").encode("utf-8")
    return blob, packs


def settle_clean(ph0, S):
    rec, held = relax_into(ph0, L.A0, S, True, True)
    ok = (held is not None and rec["set"] == P3SET and rec["index"] == 0 and rec["zero"] == 1
          and rec["lab"] is not None and not bool(np.any(rec["lab"]))
          and rec["E"] is not None and abs(rec["E"] - CLEAN_E) <= TOL)
    emit("SETTLE clean P3 E %s set %s index %s zero %s labels %s chi %s %s" % (
        fmt_E(rec["E"]), fmt_set(rec["set"]), rec["index"], rec["zero"],
        fmt_lab(rec["lab"]), "PASS" if rec["chi_ok"] else "FAIL", "PASS" if ok else "FAIL"))
    return rec, held, ok


def draw_start(shipped, S, k):
    rec, held = relax_into(shipped, L.A0, S, True, True)
    ok = (held is not None and rec["set"] == P3SET and rec["index"] == 0 and rec["zero"] == 1
          and rec["lab"] is not None and not bool(np.any(rec["lab"])))
    emit("SETTLE draw %d E %s set %s index %s zero %s labels %s chi %s %s" % (
        k, fmt_E(rec["E"]), fmt_set(rec["set"]), rec["index"], rec["zero"],
        fmt_lab(rec["lab"]), "PASS" if rec["chi_ok"] else "FAIL", "PASS" if ok else "FAIL"))
    if ok:
        return held, True, ""
    if held is not None:
        why = "set %s index %s zero %s" % (fmt_set(rec["set"]), rec["index"], rec["zero"])
        return held, False, why
    return np.array(shipped, dtype=float, copy=True), False, "cap"


def run_control(ph, J, tau, tag):
    S = make_setting(tag + "-alone", J, tau)
    out = []
    for x in (-0.4, 0.4):
        rec = run_pair(np.array(ph, dtype=float, copy=True), A_alone(x), S, S)
        emit(run_line(tag, "alone", x, rec))
        out.append(rec)
    ok = control_ok(out[0]) and control_ok(out[1])
    emit("CONTROL %s %s" % (tag, "PASS" if ok else "FAIL"))
    return ok


def finish_l2(k, judged, control, counted, why, J, tau, grid0):
    tag = "draw-%d" % k
    emit("ORDER %s %s" % (tag, class_seq(judged["ordered"])))
    emit("WINDOW %s %s" % (tag, window_text(judged["window"])))
    if judged["lower"] is None:
        emit("BOUND %s none" % tag)
    else:
        emit("BOUND %s lower %s" % (tag, switch_text(judged["lower"])))
        emit("BOUND %s upper %s" % (tag, switch_text(judged["upper"])))
        if judged["same_point"]:
            emit("BOUND %s same-point" % tag)
    if judged["noswitch"] is not None:
        emit("NOSWITCH %s %s" % (tag, judged["noswitch"]))
    for s in judged["switches"]:
        emit("SWITCH ANGLE %s %s lo %s hi %s" % (
            tag, switch_text(s), angle_text(s.get("lo_rec")), angle_text(s.get("hi_rec"))))
    for u in judged["unresolved"]:
        emit("UNRESOLVED ROW %s %.17g %s %.17g %s %s" % (
            tag, u["lo"], u["lo_class"], u["hi"], u["hi_class"], u.get("why")))
    emit("ROW END %s mono %d control %d counted %d switches %d unresolved %d class0 %s grid0 %s" % (
        tag, 1 if judged["mono"] else 0, 1 if control else 0, 1 if counted else 0,
        len(judged["switches"]), len(judged["unresolved"]), judged["class0"], grid0))
    judged["k"] = k
    judged["control"] = control
    judged["counted"] = counted
    judged["why"] = why
    judged["J"] = J
    judged["tau"] = tau
    judged["grid0"] = grid0
    return judged


def score_letter2(rows):
    use = [r for r in rows if r["counted"] and r["mono"] and r["control"]]
    buckets = {name: [] for name, _a, _b in FITS}
    other = {}
    for r in use:
        for s in r["switches"]:
            name = "%s|%s" % (s["lo_class"], s["hi_class"])
            if name in buckets:
                buckets[name].append((r["gap"], s["mid"]))
            else:
                other.setdefault(name, []).append((r["gap"], s["mid"]))
    out = []
    below = {}
    for name, a, b in FITS:
        pts = buckets[name]
        n = len(pts)
        if n == 0:
            emit("FIT %s n 0 too few" % name)
            below[name] = False
            out.append({"name": name, "n": 0, "too few": True})
            continue
        eps = [p for _g, p in pts]
        resid = [p - (a + b * gap) for gap, p in pts]
        raw, _n = population_std(eps)
        rsd, _n = population_std(resid)
        mean = float(np.mean(np.asarray(resid, dtype=np.float64)))
        few = n < 3
        word = " too few" if few else ""
        emit("FIT %s n %d raw-sd %.17g residual-sd %.17g mean-residual %.17g%s" % (
            name, n, raw, rsd, mean, word))
        below[name] = (not few) and (rsd < raw)
        out.append({"name": name, "n": n, "raw": raw, "resid": rsd, "mean": mean, "too few": few})
    for name in sorted(other):
        pts = other[name]
        eps = [p for _g, p in pts]
        raw, n = population_std(eps)
        emit("FIT READ %s n %d raw-sd %.17g" % (name, n, raw))
    n_counted = sum(1 for r in rows if r["counted"])
    n_mono = sum(1 for r in rows if r["mono"])
    n_pass = sum(1 for r in rows if r["control"])
    n_use = len(use)
    emit("L2 COUNT rows 50 counted %d monotonic %d control-pass %d used %d" % (
        n_counted, n_mono, n_pass, n_use))
    for r in rows:
        emit("L2 CLASS0 %d %s" % (r["k"], r["class0"]))
    return {"fits": out, "below": below, "used": n_use}


def score_letter1(draws):
    counted = [d for d in draws if d["counted"]]
    classes = Counter(d["landing"] for d in counted)
    for d in draws:
        if d["landing"] in ("Kept", "Other", "Unclassified"):
            emit("LIST %s %d gap %.17g counted %d" % (d["landing"], d["k"], d["gap"], 1 if d["counted"] else 0))
    emit("COUNT counted %d" % len(counted))
    for name in ("Left", "Right", "Empty", "Kept", "Other", "Unclassified"):
        emit("COUNT %s %d" % (name, classes.get(name, 0)))
    side_rows = [d for d in counted if d["landing"] in ("Left", "Right")]
    side_hits = [d for d in side_rows if d["landing"] == d["side"]]
    raw_hits = []
    for d in side_rows:
        raw = side_of(float(d["J"][16]), float(d["J"][20]))
        d["raw"] = raw
        if d["landing"] == raw:
            raw_hits.append(d)
    n_side = len(side_rows)
    h_side = len(side_hits)
    h_raw = len(raw_hits)
    tail = sign_tail(h_side, n_side)
    pct = (100.0 * h_side / n_side) if n_side else float("nan")
    pct_raw = (100.0 * h_raw / n_side) if n_side else float("nan")
    emit("SIDE hits %d of %d pct %.6f tail %.16e" % (h_side, n_side, pct, tail))
    emit("RAWJ hits %d of %d pct %.6f" % (h_raw, n_side, pct_raw))
    scored = [d for d in counted if d["landing"] in ("Left", "Right", "Empty")]
    three_hits = [d for d in scored if d["landing"] == d["three"]]
    n_scored = len(scored)
    h_three = len(three_hits)
    pct3 = (100.0 * h_three / n_scored) if n_scored else float("nan")
    emit("THREE hits %d of %d pct %.6f" % (h_three, n_scored, pct3))
    order = ("Left", "Right", "Empty")
    emit("TABLE three forecast landing " + " ".join(order))
    for fc in order:
        cells = []
        for land in order:
            cells.append(str(sum(1 for d in scored if d["three"] == fc and d["landing"] == land)))
        emit("TABLE %s %s" % (fc, " ".join(cells)))
    forecast_empty = [d for d in scored if d["three"] == "Empty"]
    land_empty = [d for d in scored if d["landing"] == "Empty"]
    if forecast_empty:
        fe_hit = sum(1 for d in forecast_empty if d["landing"] == "Empty")
        emit("EMPTY SHARE forecast %d of %d all %d of %d" % (
            fe_hit, len(forecast_empty), len(land_empty), n_scored))
        share_f = fe_hit / len(forecast_empty)
        share_a = len(land_empty) / n_scored if n_scored else float("nan")
    else:
        emit("EMPTY SHARE forecast none")
        share_f = None
        share_a = len(land_empty) / n_scored if n_scored else float("nan")
    for d in side_rows:
        if d["landing"] != d["side"]:
            emit("MISS side %d gap %.17g forecast %s landing %s %s" % (
                d["k"], d["gap"], d["side"], d["landing"], wire_text(d["J"], d["tau"])))
    for d in scored:
        if d["landing"] != d["three"]:
            emit("MISS three %d gap %.17g forecast %s landing %s %s" % (
                d["k"], d["gap"], d["three"], d["landing"], wire_text(d["J"], d["tau"])))
    kept_all = sum(1 for d in draws if d["landing"] == "Kept")
    emit("COUNT kept-all %d" % kept_all)
    return {
        "n_side": n_side, "h_side": h_side, "h_raw": h_raw,
        "n_scored": n_scored, "h_three": h_three,
        "share_f": share_f, "share_a": share_a,
        "kept_all": kept_all, "tail": tail,
    }


def priors(s1, s2):
    holds = {}
    holds["A"] = s1["n_side"] > 0 and s1["h_side"] * 10 >= 9 * s1["n_side"]
    holds["B"] = s1["h_side"] == s1["n_side"]
    holds["C"] = s1["n_side"] > 0 and s1["h_raw"] < s1["h_side"]
    holds["D"] = s1["share_f"] is not None and s1["share_f"] > s1["share_a"]
    holds["E"] = s1["n_scored"] > 0 and s1["h_three"] * 4 >= 3 * s1["n_scored"]
    holds["F"] = s1["kept_all"] >= 5
    holds["G"] = all(s2["below"].get(name, False) for name, _a, _b in FITS)
    detail = {
        "A": "side %d of %d" % (s1["h_side"], s1["n_side"]),
        "B": "side misses %d" % (s1["n_side"] - s1["h_side"]),
        "C": "raw %d ic %d" % (s1["h_raw"], s1["h_side"]),
        "D": "forecast-empty %s all %s" % (
            "none" if s1["share_f"] is None else "%.6f" % s1["share_f"],
            "na" if s1["share_a"] != s1["share_a"] else "%.6f" % s1["share_a"]),
        "E": "three %d of %d" % (s1["h_three"], s1["n_scored"]),
        "F": "kept-all %d" % s1["kept_all"],
        "G": " ".join("%s %s" % (name, "below" if s2["below"].get(name) else "not")
                      for name, _a, _b in FITS),
    }
    for key in "ABCDEFG":
        emit("MEASURE %s %s" % (key, detail[key]))
        marked = TOM[key]
        got = holds[key]
        hit = got if marked else (not got)
        line = "PRIOR Tom %s %s" % (key, "HIT" if hit else "MISS")
        if not hit:
            line += " " + detail[key]
        emit(line)
        STATE["priors"].append(line)


def verdict(s1):
    reasons = []
    if not STATE["forecast_flushed"]:
        reasons.append("forecast hash after a draw relaxation")
    if STATE["forecast_replay"] != "MATCH":
        reasons.append("forecast replay")
    if s1["n_side"] < 30:
        reasons.append("side landings %d" % s1["n_side"])
    word = "INCONCLUSIVE" if reasons else "READ"
    STATE["verdict"] = word
    STATE["reasons"] = reasons
    emit("FILE %s" % word)
    if reasons:
        emit("FILE REASON " + "; ".join(reasons))


def write_outcome(stamp, wall):
    lines = []
    add = lines.append
    add("PREDICTION_pi_forecast.md")
    add("SEAL %s" % HASH)
    script_raw = open(os.path.join(HERE, "run_pi_forecast.py"), "rb").read()
    add("SCRIPT %s bytes %d CR %d LF %d" % (
        hashlib.sha256(script_raw).hexdigest(), len(script_raw),
        script_raw.count(b"\r"), script_raw.count(b"\n")))
    add("LIBRARY %s" % FILES["SHAPE_LIB.py"])
    add("LIBRARY CHECK %s" % STATE["library"])
    add("Python %s" % sys.version.split()[0])
    add("NumPy %s" % np.__version__)
    add("WALL %.3f s" % wall)
    add("STD divisor n")
    if STATE["g0"] is not None:
        if STATE["g0_why"]:
            add("G0 FALLBACK %s" % STATE["g0_why"])
        else:
            add("G0 %.17g count %d count0 %d" % (STATE["g0"], STATE["g0_count"], STATE["g0_count0"]))
    if STATE["forecast_hash"]:
        add("FORECAST %s flushed %d" % (STATE["forecast_hash"], 1 if STATE["forecast_flushed"] else 0))
    if STATE["pace"]:
        add(STATE["pace"])
    if STATE["clips"] is not None:
        add("CLIP %d" % STATE["clips"])
    for d in STATE["draws"]:
        add("DRAW %d forecast %s three %s gap %.17g landing %s counted %d" % (
            d["k"], d["side"], d["three"], d["gap"], d.get("landing", "-"), 1 if d["counted"] else 0))
        add("DRAW %d WIRE %s" % (d["k"], wire_text(d["J"], d["tau"])))
        rec = d.get("rec")
        if rec:
            add("DRAW %d TILT %s" % (d["k"], phase_text(rec["tilt"])))
            add("DRAW %d RETURN %s" % (d["k"], phase_text(rec["ret"])))
    for r in STATE["l2"]:
        add("L2 %d class0 %s control %d mono %d counted %d window %s grid0 %s switches %d unresolved %d" % (
            r["k"], r["class0"], 1 if r["control"] else 0, 1 if r["mono"] else 0,
            1 if r["counted"] else 0, window_text(r["window"]), r["grid0"],
            len(r["switches"]), len(r["unresolved"])))
        for s in r["switches"]:
            add("L2 %d SWITCH %s" % (r["k"], switch_text(s)))
    if STATE["replay"] is not None:
        add("REPLAY phase %s" % STATE["replay"])
    if STATE["draw_replay"] is not None:
        add("REPLAY draw %s" % STATE["draw_replay"])
    if STATE["forecast_replay"] is not None:
        add("REPLAY forecast %s" % STATE["forecast_replay"])
    if STATE["verdict"]:
        add("FILE %s" % STATE["verdict"])
    for line in STATE["priors"]:
        add(line)
    if STATE["stop"]:
        add("STOP %s" % STATE["stop"])
    add("ET " + stamp)
    raw = ("\n".join(lines) + "\n").encode("utf-8")
    with open(os.path.join(HERE, "OUTCOME_pi_forecast.md"), "wb") as fh:
        fh.write(raw)


def finish(code):
    wall = time.time() - T0
    stamp = et_now()
    emit("WALL %.3f s" % wall)
    emit("ET " + stamp)
    write_outcome(stamp, wall)
    raw = open(os.path.join(HERE, "OUTCOME_pi_forecast.md"), "rb").read()
    emit("OUTCOME %s bytes %d CR %d LF %d" % (
        hashlib.sha256(raw).hexdigest(), len(raw), raw.count(b"\r"), raw.count(b"\n")))
    if code == 0:
        emit("DONE")
    global SESS
    if SESS is not None:
        SESS.close()
        SESS = None
    sess = open(os.path.join(HERE, "SESSION_pi_forecast.md"), "rb").read()
    print("SESSION %s bytes %d CR %d LF %d" % (
        hashlib.sha256(sess).hexdigest(), len(sess), sess.count(b"\r"), sess.count(b"\n")), flush=True)
    sys.exit(code)


def stop(msg):
    STATE["stop"] = msg
    emit("STOP " + msg)
    finish(1)


def main():
    global SESS, HASH, L
    digest, raw = sha_file(LETTER)
    cr, lf = raw.count(b"\r"), raw.count(b"\n")
    print("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf), flush=True)
    SESS = open(os.path.join(HERE, "SESSION_pi_forecast.md"), "w", encoding="utf-8", newline="\n")
    SESS.write("SEAL %s bytes %d CR %d LF %d\n" % (digest, len(raw), cr, lf))
    SESS.flush()
    HASH = digest
    if digest != EXPECT_LETTER or len(raw) != 19777 or cr != 0 or lf != 186:
        stop("letter hash")
    self_raw = open(os.path.join(HERE, "run_pi_forecast.py"), "rb").read()
    emit("SCRIPT %s bytes %d CR %d LF %d" % (
        hashlib.sha256(self_raw).hexdigest(), len(self_raw),
        self_raw.count(b"\r"), self_raw.count(b"\n")))
    emit("Python %s" % sys.version.split()[0])
    emit("NumPy %s" % np.__version__)
    pdig, praw = sha_file(PROMPT)
    emit("PROMPT %s bytes %d CR %d LF %d" % (pdig, len(praw), praw.count(b"\r"), praw.count(b"\n")))
    if pdig != EXPECT_PROMPT or len(praw) != 6092 or praw.count(b"\r") != 0 or praw.count(b"\n") != 50:
        stop("prompt hash")
    emit("NOTE class-at-0: SWITCH lines, class after every midpoint strictly below 0, or the single class when the row has no switch.")
    emit("NOTE std: population divisor n.")
    emit("NOTE sign tail: exact one-sided binomial P(X >= hits) at one half.")
    emit("NOTE grid0: index 20 is run again and compared with Letter 1 on E, set and labels. A mismatch is reported and the file goes on.")
    emit("NOTE mean residual: signed population mean of the switching point minus the written fit.")
    grid = eps_grid()
    emit("GRID k20 %.17g" % grid[20])
    if grid[20] != 0.0:
        stop("grid index 20")
    arrays, soft_fail = check_files()
    sys.path.insert(0, HERE)
    import SHAPE_LIB as lib
    L = lib
    if L.NB != 288:
        stop("bond count")
    library_check()
    for b in BONDS:
        emit("A0 b %d %.1f" % (b, float(L.A0[b])))
        if float(L.A0[b]) != 0.0:
            stop("A0 bond %d" % b)
    g94 = g(0.94)
    g80 = g(0.80)
    g99 = g(0.99)
    emit("G 0.94 %.16f" % g94)
    emit("G 0.80 %.16f" % g80)
    emit("G 0.99 %.16f" % g99)
    if abs(g94 - G_TARGET) > TOL:
        stop("g(0.94)")
    clean_S = L.setting("tau", 0.94, "all")
    J = np.array(clean_S.J, dtype=float, copy=True)
    tau = np.array(clean_S.tau, dtype=float, copy=True)
    shipped = arrays["PARKED_3x2_t060.npy"]
    _rec, held, ok = settle_clean(np.array(shipped, dtype=float, copy=True), clean_S)
    if not ok or held is None:
        stop("clean start")
    i0, z0, ev0 = L.index_zero(held, clean_S)
    ev1 = np.linalg.eigvalsh(L.hess(held, np.array(L.A0, dtype=float, copy=True), clean_S))
    i1 = int((ev1 < -TOL).sum())
    z1 = int((np.abs(ev1) <= TOL).sum())
    gap_ev = float(np.max(np.abs(ev0 - ev1)))
    index_ok = i0 == i1 and z0 == z1 and gap_ev <= TOL
    emit("INDEX CHECK index %d/%d zero %d/%d gap %.3e %s" % (
        i0, i1, z0, z1, gap_ev, "PASS" if index_ok else "FAIL"))
    if not index_ok:
        stop("tilt index check")
    eps0 = run_pair(np.array(held, dtype=float, copy=True), A_tilt(0.0), clean_S, clean_S)
    emit(run_line("letter0", "tilt", 0.0, eps0))
    got = lab_map(eps0["tilt"]["lab"])
    eps_ok = (eps0["class"] == "Empty" and eps0["ret"]["set"] == []
              and eps0["tilt"]["E"] is not None and abs(eps0["tilt"]["E"] - TILT_E) <= TOL
              and eps0["ret"]["E"] is not None and abs(eps0["ret"]["E"] - RET_E) <= TOL
              and got == TILT_LAB)
    emit("EPS0 tilt E %s labels %s return E %s set %s class %s %s" % (
        fmt_E(eps0["tilt"]["E"]), fmt_lab(eps0["tilt"]["lab"]),
        fmt_E(eps0["ret"]["E"]), fmt_set(eps0["ret"]["set"]), eps0["class"],
        "PASS" if eps_ok else "FAIL"))
    if not eps_ok:
        stop("pi_tau answer")
    ic16 = float(J[16]) * g(float(tau[16]))
    ic20 = float(J[20]) * g(float(tau[20]))
    gap = math.log(ic16 / ic20)
    side = side_of(ic16, ic20)
    # Gap 0 is Empty for every dead band. The band is chosen on the next step.
    three = "Empty" if gap == 0.0 else side
    clean_fc = (gap == 0.0 and side == "Empty" and three == "Empty" and eps0["class"] == "Empty")
    emit("CLEAN FORECAST gap %.17g side %s three %s %s" % (
        gap, side, three, "PASS" if clean_fc else "FAIL"))
    if not clean_fc:
        stop("clean forecast")
    dead_band(soft_fail)
    stored = []
    clips = 0
    for k in range(200):
        Jk, tk, xi, eta, c = build_draw(k)
        stored.append((Jk, tk))
        clips += c
        if k == 0:
            STATE["xi0"] = np.array(xi[:3], copy=True)
            STATE["eta0"] = np.array(eta[:3], copy=True)
    STATE["clips"] = clips
    emit("seed forecast:0 %d" % seed_of("forecast:0"))
    emit("seed forecast:199 %d" % seed_of("forecast:199"))
    emit("XI0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["xi0"]))
    emit("ETA0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["eta0"]))
    emit("CLIP %d" % clips)
    emit("LETTER0 PASS")

    cache = {}
    blob, packs = blob_from(stored, cache)
    digest_fc = hashlib.sha256(blob).hexdigest()
    STATE["forecast_hash"] = digest_fc
    STATE["blob"] = blob
    for line in blob.decode("utf-8").splitlines():
        emit(line)
    for p in packs:
        emit("READ %d J16 %.17g tau16 %.17g J20 %.17g tau20 %.17g" % (
            p["k"], float(p["J"][16]), float(p["tau"][16]), float(p["J"][20]), float(p["tau"][20])))
    emit("FORECAST HASH %s" % digest_fc)
    STATE["forecast_flushed"] = True

    t1 = time.time()
    for p in packs:
        k = p["k"]
        Jk, tk = p["J"], p["tau"]
        S = make_setting("draw-%d" % k, Jk, tk)
        ph, counted, why = draw_start(np.array(shipped, dtype=float, copy=True), S, k)
        frozen = np.array(ph, dtype=float, copy=True)
        rec = run_pair(np.array(frozen, dtype=float, copy=True), A_tilt(0.0), S, S)
        emit(run_line("draw-%d" % k, "tilt", 0.0, rec))
        p["counted"] = counted
        p["why"] = why
        p["landing"] = rec["class"]
        p["rec"] = rec
        p["ph"] = frozen
        STATE["draws"].append(p)
        emit("ROW END draw-%d counted %d class %s" % (k, 1 if counted else 0, rec["class"]))
    elapsed = time.time() - t1
    pace = "PACE letter1 draws 200 seconds %.3f per %.3f" % (elapsed, elapsed / 200.0)
    STATE["pace"] = pace
    emit(pace)
    s1 = score_letter1(STATE["draws"])
    STATE["score"] = s1

    emit("LETTER2")
    grid0_miss = []
    for p in STATE["draws"][:50]:
        k = p["k"]
        Jk, tk = p["J"], p["tau"]
        tag = "draw-%d" % k
        S = make_setting(tag, Jk, tk)
        ph = p["ph"]
        ctrl = run_control(ph, Jk, tk, tag)

        def run_at(x, ph=ph, S=S, tag=tag, stored_rec=p["rec"], k=k):
            rec = run_pair(np.array(ph, dtype=float, copy=True), A_tilt(x), S, S)
            emit(run_line(tag, "tilt", x, rec))
            if x == 0.0:
                match = phase_match(stored_rec["tilt"], rec["tilt"]) and phase_match(stored_rec["ret"], rec["ret"])
                word = "MATCH" if match else "MISMATCH"
                emit("GRID0 %d %s" % (k, word))
                if not match:
                    grid0_miss.append(k)
            return rec

        judged = scan_axis(grid, run_at)
        judged["class0"] = p["landing"]
        judged["gap"] = p["gap"]
        row = finish_l2(k, judged, ctrl, p["counted"], p["why"], Jk, tk,
                        "MISMATCH" if k in grid0_miss else "MATCH")
        STATE["l2"].append(row)
    STATE["grid0_miss"] = grid0_miss
    emit("GRID0 match %d mismatch %d" % (50 - len(grid0_miss), len(grid0_miss)))
    s2 = score_letter2(STATE["l2"])

    emit("LETTER3")
    phase_ok = True
    for k in (0, 199):
        p = STATE["draws"][k]
        S = make_setting("replay-%d" % k, p["J"], p["tau"])
        fresh = run_pair(np.array(p["ph"], dtype=float, copy=True), A_tilt(0.0), S, S)
        emit(run_line("replay-%d" % k, "tilt", 0.0, fresh))
        match = phase_match(p["rec"]["tilt"], fresh["tilt"]) and phase_match(p["rec"]["ret"], fresh["ret"])
        run_h = p["rec"]["ret"]["buf"] or "-"
        rep_h = fresh["ret"]["buf"] or "-"
        word = "MATCH" if match else "MISS"
        emit("REPLAY eps0 %d %s" % (k, word))
        emit("REPLAY HASH run %d %s" % (k, run_h))
        emit("REPLAY HASH replay %d %s" % (k, rep_h))
        if word != "MATCH":
            phase_ok = False
    STATE["replay"] = "MATCH" if phase_ok else "MISS"
    drep = {}
    for k in (0, 199):
        J2, tau2, _xi, _eta, _c = build_draw(k)
        ok = bool(np.array_equal(J2, STATE["draws"][k]["J"]) and np.array_equal(tau2, STATE["draws"][k]["tau"]))
        drep[str(k)] = "MATCH" if ok else "MISS"
        emit("DRAW REPLAY %d %s" % (k, drep[str(k)]))
    STATE["draw_replay"] = "MATCH" if drep["0"] == "MATCH" and drep["199"] == "MATCH" else "MISS"
    stored2 = []
    for k in range(200):
        J2, tau2, _xi, _eta, _c = build_draw(k)
        stored2.append((J2, tau2))
    blob2, _packs2 = blob_from(stored2, {})
    digest2 = hashlib.sha256(blob2).hexdigest()
    fc_ok = digest2 == STATE["forecast_hash"] and blob2 == STATE["blob"]
    STATE["forecast_replay"] = "MATCH" if fc_ok else "MISS"
    emit("FORECAST REPLAY %s" % STATE["forecast_replay"])
    emit("FORECAST REPLAY HASH %s" % digest2)
    verdict(s1)
    priors(s1, s2)
    finish(0)


def self_test():
    path = os.path.join(HERE, "OUTCOME_pi_balance.md")
    parsed = read_balance(path)
    if parsed is None:
        raise SystemExit("self-test parse")
    c0 = parsed["class"]
    counts = Counter(c0.values())
    if counts != {"Right": 21, "Empty": 12, "Left": 16, "Kept": 1}:
        raise SystemExit("self-test classes %s" % counts)
    if g(0.94) != G_TARGET:
        raise SystemExit("self-test g")
    if eps_grid()[20] != 0.0:
        raise SystemExit("self-test grid")
    tail = sign_tail(36, 37)
    if abs(tail - 2.8e-10) / 2.8e-10 > 0.05:
        raise SystemExit("self-test tail %s" % tail)
    print("SELFTEST PASS", flush=True)


if __name__ == "__main__":
    if os.environ.get("PI_FORECAST_SELFTEST") == "1":
        self_test()
    else:
        main()
