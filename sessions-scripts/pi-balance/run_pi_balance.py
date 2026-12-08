"""run_pi_balance.py -- PREDICTION_pi_balance.md

New code, listed in this header:
- tilted A: middle pi plus an offset on bond 16; imbalance alone (no middle tilt);
  weaker J on bond 16 during the tilt; pure tip (+eps/2 on 16, -eps/2 on 20)
- tilt-phase index: eigenvalues of hess at the tilted A
- classes of the return: Left, Right, Empty, Kept, Other, Unclassified
- grid scan over eps, and over delta for the weaker-J reading
- bisection, including an Unclassified end and both halves when a midpoint matches neither end
- draws: v2's D-arm rule, with this letter's balance: seeds

Reused from run_pi_tau.py where the rule is the same: seal-before-session, file and buffer
hashes, streamed library check, relax cap, chi-sum, spectrum versus index_zero, buffer hash,
outcome and finish.

Run machinery, not physics: os, sys, subprocess, datetime, time.
Imports: numpy, hashlib, math, and SHAPE_LIB after its file hash is checked.
SciPy is not imported. The library search is not called.
"""
import datetime
import hashlib
import math
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LETTER = "PREDICTION_pi_balance.md"
PROMPT = "FOR_GROK_pi_balance.md"
EXPECT_LETTER = "0dd780ff01f3c479886988c3c8d0e8d0c711768e7ebafa6d18eae86c09305e08"
EXPECT_PROMPT = "543cd43a0a0483b456280a4a7cc033343a3778a0cbaa1b582ce9b87fa964a044"
FILES = {
    "drawing_card_v2.py": "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    "SHAPE_LIB.py": "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75",
    "SHAPE_LIB_CHECK.py": "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77",
    "CRITERIA_plain_ffxy.md": "8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828",
    "PREDICTION_uniform_array_v2.md": "78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9",
    "PREDICTION_pi_tau.md": "84daa3d5905eca9f0c809ba716ae5eca910211c7978abae380ada9ff5d094175",
    "OUTCOME_pi_tau.md": "6676e8b5588b38e32d239ff108ce0b481552e1d7deb0976c75d0338b70d5009c",
    "PARKED_3x2_t060.npy": "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d",
}
BUFFERS = {
    "PARKED_3x2_t060.npy": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
BONDS = (16, 18, 20)
BOND_NAME = {16: "H(8,0)", 18: "H(9,0)", 20: "H(10,0)"}
P3SET = [8, 9, 10, 140, 141, 142]
LEFT = [8, 9, 140, 141]
RIGHT = [9, 10, 141, 142]
CLEAN_E = -1132.725561290245
TILT_E = -1138.096970928477
RET_E = -1138.056800749073
TILT_LAB = {16: -1, 18: 1, 20: -1}
TOL = 1e-9
WIDTH = 1e-6
CLOSE = 1e-4
TOM = {"A": True, "B": True, "C": True, "D": False, "E": True, "F": False, "G": True}
FABLE = {"A": False, "B": True, "C": True, "D": True, "E": True, "F": True, "G": True}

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
    "pace": None,
    "clean": None,
    "weak": None,
    "tip": None,
    "draws": [],
    "replay": None,
    "draw_replay": None,
    "verdict": None,
    "priors": [],
    "measures": [],
    "l0": {},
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


def delta_grid():
    return [-0.2 + 0.02 * k for k in range(21)]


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
        return float("nan"), float("nan"), float("nan"), float("nan"), 0
    mean = float(a.mean())
    var = float(np.mean((a - mean) ** 2))
    return mean, math.sqrt(var), float(a.min()), float(a.max()), n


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


def fable_word(window):
    if window["edge_unresolved"]:
        return "unresolved"
    if window["open"]:
        return "does not close"
    if window["width"] is None:
        return "unresolved"
    if window["width"] >= CLOSE:
        return "does not close"
    return "closes"


def judge_row(ordered, switches, unresolved):
    uniq = []
    for p in ordered:
        if p["class"] not in uniq:
            uniq.append(p["class"])
    noswitch = uniq[0] if len(uniq) == 1 else None
    resolved = sorted(switches, key=lambda s: (s["mid"], s["lo"]))
    lower = resolved[0] if resolved else None
    upper = resolved[-1] if resolved else None
    same_point = False
    if resolved:
        same_point = resolved[0]["mid"] == resolved[-1]["mid"]
    return {"ordered": ordered, "switches": resolved, "unresolved": unresolved,
            "mono": is_monotonic(ordered), "window": empty_window(ordered, switches, unresolved),
            "lower": lower, "upper": upper, "same_point": same_point, "noswitch": noswitch}


def merge_iv(iv):
    if not iv:
        return []
    iv = sorted((float(a), float(b)) for a, b in iv)
    out = [[iv[0][0], iv[0][1]]]
    for lo, hi in iv[1:]:
        if lo <= out[-1][1]:
            if hi > out[-1][1]:
                out[-1][1] = hi
        else:
            out.append([lo, hi])
    return [(a, b) for a, b in out]


def intersect_iv(a, b):
    a = merge_iv(a)
    b = merge_iv(b)
    i = 0
    j = 0
    out = []
    while i < len(a) and j < len(b):
        lo = a[i][0] if a[i][0] > b[j][0] else b[j][0]
        hi = a[i][1] if a[i][1] < b[j][1] else b[j][1]
        if lo <= hi:
            out.append((lo, hi))
        if a[i][1] < b[j][1]:
            i += 1
        else:
            j += 1
    return out


def smallest_abs(intervals):
    best = None
    for lo, hi in intervals:
        if lo <= 0.0 <= hi:
            return 0.0
        cand = hi if hi < 0.0 else lo
        if best is None or abs(cand) < abs(best):
            best = cand
    return best


def regions_for(ordered, switches, unresolved, klass):
    sw = {(s["lo"], s["hi"]): s for s in switches}
    iv = []
    for p in ordered:
        if p["class"] == klass:
            iv.append((p["x"], p["x"]))
    for a, b in zip(ordered, ordered[1:]):
        lo, hi = a["x"], b["x"]
        if a["class"] == b["class"] == klass:
            iv.append((lo, hi))
        elif (lo, hi) in sw:
            s = sw[(lo, hi)]
            if s["lo_class"] == klass:
                iv.append((lo, s["mid"]))
            if s["hi_class"] == klass:
                iv.append((s["mid"], hi))
    return merge_iv(iv)


def steer_eps(rows, klass):
    acc = None
    n = 0
    for r in rows:
        if not r.get("counted", False):
            continue
        n += 1
        reg = regions_for(r["ordered"], r["switches"], r["unresolved"], klass)
        acc = reg if acc is None else intersect_iv(acc, reg)
    if n == 0 or not acc:
        return None
    return smallest_abs(acc)


def mirror_score(rows):
    sides = []
    for r in rows:
        if not r.get("counted", False):
            continue
        c = r["ordered"][0]["class"]
        if c in ("Left", "Right"):
            sides.append(c)
    if not sides:
        return {"holds": False, "word": "none", "n": 0}
    if all(s == sides[0] for s in sides):
        return {"holds": True, "word": sides[0], "n": len(sides)}
    return {"holds": False, "word": "mixed", "n": len(sides)}


def spread_groups(rows):
    groups = {}
    for r in rows:
        if not (r.get("counted") and r.get("mono") and r.get("control")):
            continue
        for s in r["switches"]:
            key = (s["lo_class"], s["hi_class"])
            groups.setdefault(key, []).append(s["mid"])
    return groups


def nearest_sides(mid, grid):
    below = [g for g in grid if g < mid]
    above = [g for g in grid if g > mid]
    if not below or not above:
        return None
    return (max(below), min(above))


def replay_choice(row, grid):
    if row["switches"]:
        mid = min(s["mid"] for s in row["switches"])
        return nearest_sides(mid, grid), "resolved"
    if row["noswitch"] is not None:
        return (float(grid[20]), float(grid[21])), "fallback"
    if row["unresolved"]:
        u = min(row["unresolved"], key=lambda z: (z["lo"], z["hi"]))
        return nearest_sides(0.5 * (u["lo"] + u["hi"]), grid), "unresolved"
    return None, "none"


def mirror_sign_word(a16, a20):
    diff = a16 - a20
    total = a16 + a20
    if abs(diff) < 1e-4:
        word = "equal"
    elif abs(total) < 1e-4:
        word = "opposite"
    else:
        word = "neither"
    return diff, total, word


def scan_axis(xs, run_at, emit_fn=None):
    if emit_fn is None:
        emit_fn = emit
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
            emit_fn("BISECT cap")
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
            emit_fn("UNRESOLVED end %.17g %s %.17g %s" % (lo, lc, hi, hc))
            continue
        if hi - lo < WIDTH:
            mid = 0.5 * (lo + hi)
            switches.append({"lo": lo, "hi": hi, "lo_class": lc, "hi_class": hc, "mid": mid,
                             "lo_rec": points[lo], "hi_rec": points[hi]})
            emit_fn("SWITCH %.17g %s|%s %.17g %.17g" % (mid, lc, hc, lo, hi))
            continue
        mid = 0.5 * (lo + hi)
        if not (lo < mid < hi):
            pack.update({"mid": mid, "mid_class": None, "why": "float-key"})
            unresolved.append(pack)
            emit_fn("UNRESOLVED float-key %.17g %s %.17g %s" % (lo, lc, hi, hc))
            continue
        if mid not in points:
            points[mid] = run_at(mid)
        mc = points[mid]["class"]
        if mc == "Unclassified":
            pack.update({"mid": mid, "mid_class": mc, "why": "midpoint"})
            unresolved.append(pack)
            emit_fn("UNRESOLVED midpoint %.17g %s %.17g %s" % (lo, lc, hi, hc))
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
            emit_fn("UNRESOLVED class-both %.17g %s %.17g %s" % (lo, lc, hi, hc))
    ordered = [{"x": x, "rec": points[x], "class": points[x]["class"]} for x in sorted(points)]
    judged = judge_row(ordered, switches, unresolved)
    judged["grid_same"] = sum(1 for x in xs if points[x]["same"])
    judged["grid_differ"] = sum(1 for x in xs if not points[x]["same"])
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
    if not tilt:
        return "-"
    a = tilt.get("angles")
    if not a:
        return "-"
    return "%.6f %.6f %.6f" % a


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


def A_tip(eps):
    A = np.array(L.A0, dtype=float, copy=True)
    A[18] = math.pi
    A[16] = float(L.A0[16]) + float(eps) / 2.0
    A[20] = float(L.A0[20]) - float(eps) / 2.0
    return A


def make_setting(name, J, tau):
    return L.Setting(name, J=np.array(J, dtype=float, copy=True),
                     w=np.zeros(L.NB), tau=np.array(tau, dtype=float, copy=True))


def weaken(J, delta):
    out = np.array(J, dtype=float, copy=True)
    out[16] = out[16] * (1.0 - float(delta))
    return out


def control_ok(rec):
    lab = rec["ret"]["lab"]
    return rec["class"] == "Kept" and lab is not None and not bool(np.any(lab))


def build_draw(k):
    gen = np.random.default_rng(seed_of("balance:%d" % k))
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


def check_files():
    for name, exp in FILES.items():
        got, _raw = sha_file(name)
        if got != exp:
            emit("HASH %s FAIL %s" % (name, got))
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


def finish_scan(tag, kind, judged, control, counted, why, J, tau):
    judged["tag"] = tag
    judged["kind"] = kind
    judged["control"] = control
    judged["counted"] = counted
    judged["why"] = why
    judged["J"] = J
    judged["tau"] = tau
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
    emit("SAME GRID %s same %d differ %d" % (tag, judged["grid_same"], judged["grid_differ"]))
    if control is None:
        ctrl_bit = "na"
    else:
        ctrl_bit = "1" if control else "0"
    emit("ROW END %s mono %d control %s counted %d switches %d unresolved %d" % (
        tag, 1 if judged["mono"] else 0, ctrl_bit, 1 if counted else 0,
        len(judged["switches"]), len(judged["unresolved"])))
    return judged


def do_eps(ph, J, tau, grid, reuse, tag, kind):
    Sret = make_setting(tag + "-ret", J, tau)

    def run_at(x):
        if kind == "tilt" and reuse is not None and float(x) == 0.0:
            emit("REUSE eps 0")
            return reuse
        if kind == "tilt":
            A = A_tilt(x)
            St = Sret
        elif kind == "weak":
            A = A_tilt(0.0)
            St = make_setting(tag + "-weak", weaken(J, x), tau)
        elif kind == "tip":
            A = A_tip(x)
            St = Sret
        else:
            raise RuntimeError("unknown kind")
        rec = run_pair(ph, A, St, Sret)
        emit(run_line(tag, kind, x, rec))
        return rec

    return scan_axis(grid, run_at)


def run_control(ph, J, tau, grid, tag):
    S = make_setting(tag + "-alone", J, tau)
    out = []
    for x in (grid[0], grid[-1]):
        rec = run_pair(ph, A_alone(x), S, S)
        emit(run_line(tag, "alone", x, rec))
        out.append(rec)
    ok = control_ok(out[0]) and control_ok(out[1])
    emit("CONTROL %s %s" % (tag, "PASS" if ok else "FAIL"))
    return ok, out[0], out[1]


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


def write_outcome(stamp, wall):
    lines = []
    add = lines.append
    add("PREDICTION_pi_balance.md")
    add("SEAL %s" % HASH)
    script_raw = open(os.path.join(HERE, "run_pi_balance.py"), "rb").read()
    add("SCRIPT %s bytes %d CR %d LF %d" % (
        hashlib.sha256(script_raw).hexdigest(), len(script_raw),
        script_raw.count(b"\r"), script_raw.count(b"\n")))
    add("LIBRARY %s" % FILES["SHAPE_LIB.py"])
    add("LIBRARY CHECK %s" % STATE["library"])
    add("Python %s" % sys.version.split()[0])
    add("NumPy %s" % np.__version__)
    add("WALL %.3f s" % wall)
    add("STD divisor n")
    add("NOTE index rule: return index >= 1 unclassifies. Tilt-phase index is recorded and does not unclassify.")
    add("NOTE fable width: width 0 is below 1e-4 and reads closes. The line names empty absent or empty present.")
    if STATE["xi0"] is not None:
        add("seed balance:0 %d" % seed_of("balance:0"))
        add("seed balance:49 %d" % seed_of("balance:49"))
        add("XI0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["xi0"]))
        add("ETA0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["eta0"]))
        add("CLIP %d" % STATE["clips"])
    l0 = STATE["l0"]
    if l0:
        add("LETTER0 settle %s" % l0.get("settle", "-"))
        add("LETTER0 index %s" % l0.get("index", "-"))
        add("LETTER0 eps0 %s" % l0.get("eps0", "-"))
        add("LETTER0 mirror %s" % l0.get("mirror", "-"))
    if STATE["pace"]:
        add(STATE["pace"])
    if STATE["stop"]:
        add("STOP %s" % STATE["stop"])

    def add_scan(title, row):
        if row is None:
            return
        add("%s ORDER %s" % (title, class_seq(row["ordered"])))
        add("%s WINDOW %s" % (title, window_text(row["window"])))
        if row["control"] is None:
            ctrl = "na"
        else:
            ctrl = "1" if row["control"] else "0"
        add("%s MONO %d CONTROL %s" % (title, 1 if row["mono"] else 0, ctrl))
        if row["noswitch"] is not None:
            add("%s NOSWITCH %s" % (title, row["noswitch"]))
        if row["lower"] is None:
            add("%s BOUND none" % title)
        else:
            add("%s BOUND lower %s" % (title, switch_text(row["lower"])))
            add("%s BOUND upper %s" % (title, switch_text(row["upper"])))
            if row["same_point"]:
                add("%s BOUND same-point" % title)
        for s in row["switches"]:
            add("%s SWITCH %s lo %s hi %s" % (
                title, switch_text(s), angle_text(s.get("lo_rec")), angle_text(s.get("hi_rec"))))
        for u in row["unresolved"]:
            add("%s UNRESOLVED %s %.17g %s %.17g %s" % (
                title, u["why"], u["lo"], u["lo_class"], u["hi"], u["hi_class"]))
        add("%s SAME GRID same %d differ %d" % (title, row["grid_same"], row["grid_differ"]))

    add_scan("CLEAN", STATE["clean"])
    if STATE["clean"] is not None:
        word = fable_word(STATE["clean"]["window"])
        empty = "present" if STATE["clean"]["window"]["empty"] else "absent"
        add("FABLE %s empty %s" % (word, empty))
    add_scan("WEAK", STATE["weak"])
    add_scan("TIP", STATE["tip"])
    if STATE["verdict"]:
        add("FILE %s" % STATE["verdict"])
    for line in STATE["measures"]:
        add(line)
    groups = spread_groups(STATE["draws"]) if STATE["draws"] else {}
    if STATE["verdict"]:
        if not groups:
            add("SPREAD none")
        for key in sorted(groups):
            mean, std, lo, hi, n = population_std(groups[key])
            add("SPREAD %s|%s n %d mean %.17g std %.17g min %.17g max %.17g" % (
                key[0], key[1], n, mean, std, lo, hi))
        add("STD divisor n")
    counted = [d for d in STATE["draws"] if d["counted"]]
    if STATE["draws"]:
        add("COUNT counted %d" % len(counted))
        add("COUNT monotonic %d" % sum(1 for d in counted if d["mono"]))
        add("COUNT monotonic-all %d" % sum(1 for d in STATE["draws"] if d["mono"]))
        nos = {}
        for d in counted:
            if d["noswitch"] is not None:
                nos[d["noswitch"]] = nos.get(d["noswitch"], 0) + 1
        if nos:
            add("COUNT noswitch " + " ".join("%s %d" % (k, nos[k]) for k in sorted(nos)))
        else:
            add("COUNT noswitch 0")
        add("COUNT unresolved %d" % sum(1 for d in counted if d["unresolved"]))
        add("COUNT open %d" % sum(1 for d in counted if d["window"]["open"]))
        add("COUNT control-fail %d" % sum(1 for d in STATE["draws"] if not d["control"]))
        for label, pool in (("counted", counted), ("all50", STATE["draws"])):
            n0 = 0
            nopen = 0
            rest = []
            other = 0
            for d in pool:
                w = d["window"]
                if not w["empty"]:
                    n0 += 1
                elif w["open"]:
                    nopen += 1
                elif w["width"] is not None:
                    rest.append(w["width"])
                else:
                    other += 1
            if rest:
                mean, _std, lo, hi, n = population_std(rest)
                add("WINDOW %s width0 %d open %d rest %d mean %.6e min %.6e max %.6e other %d" % (
                    label, n0, nopen, n, mean, lo, hi, other))
            else:
                add("WINDOW %s width0 %d open %d rest 0 other %d" % (label, n0, nopen, other))
        for d in STATE["draws"]:
            flags = []
            if not d["mono"]:
                flags.append("non-monotonic")
            if d["unresolved"]:
                flags.append("unresolved")
            if d["noswitch"] is not None:
                flags.append("no-switch")
            if not d["counted"]:
                flags.append("uncounted")
            add("DRAW %d %s control %s mono %d %s %s" % (
                d["k"], "counted" if d["counted"] else "uncounted",
                "PASS" if d["control"] else "FAIL", 1 if d["mono"] else 0,
                window_text(d["window"]), " ".join(flags)))
            if d["why"]:
                add("DRAW %d why %s" % (d["k"], d["why"]))
            add("DRAW %d WIRE %s" % (d["k"], wire_text(d["J"], d["tau"])))
            add("DRAW %d ORDER %s" % (d["k"], class_seq(d["ordered"])))
            if d["lower"] is None:
                add("DRAW %d BOUND none" % d["k"])
            else:
                add("DRAW %d BOUND lower %s" % (d["k"], switch_text(d["lower"])))
                add("DRAW %d BOUND upper %s" % (d["k"], switch_text(d["upper"])))
                if d["same_point"]:
                    add("DRAW %d BOUND same-point" % d["k"])
            for s in d["switches"]:
                add("DRAW %d SWITCH %s lo %s hi %s" % (
                    d["k"], switch_text(s), angle_text(s.get("lo_rec")), angle_text(s.get("hi_rec"))))
            for u in d["unresolved"]:
                add("DRAW %d UNRESOLVED %s %.17g %s %.17g %s" % (
                    d["k"], u["why"], u["lo"], u["lo_class"], u["hi"], u["hi_class"]))
    rep = STATE["replay"]
    if rep is not None:
        add("REPLAY %s %s" % (rep["kind"], rep["word"]))
        for item in rep["items"]:
            add("REPLAY eps %.17g %s" % (item["x"], item["word"]))
            add("REPLAY HASH run %s" % item["run"])
            add("REPLAY HASH replay %s" % item["replay"])
    dr = STATE["draw_replay"]
    if dr is not None:
        add("DRAW REPLAY 0 %s" % dr["0"])
        add("DRAW REPLAY 49 %s" % dr["49"])
    for p in STATE["priors"]:
        add(p)
    add("ET %s" % stamp)
    path = os.path.join(HERE, "OUTCOME_pi_balance.md")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")


def finish(code):
    wall = time.time() - T0
    stamp = et_now()
    emit("WALL %.3f s" % wall)
    emit("ET " + stamp)
    write_outcome(stamp, wall)
    raw = open(os.path.join(HERE, "OUTCOME_pi_balance.md"), "rb").read()
    emit("OUTCOME %s bytes %d CR %d LF %d" % (
        hashlib.sha256(raw).hexdigest(), len(raw), raw.count(b"\r"), raw.count(b"\n")))
    if code == 0:
        emit("DONE")
    global SESS
    if SESS is not None:
        SESS.close()
        SESS = None
    sess = open(os.path.join(HERE, "SESSION_pi_balance.md"), "rb").read()
    print("SESSION %s bytes %d CR %d LF %d" % (
        hashlib.sha256(sess).hexdigest(), len(sess), sess.count(b"\r"), sess.count(b"\n")), flush=True)
    sys.exit(code)


def stop(msg):
    STATE["stop"] = msg
    emit("STOP " + msg)
    finish(1)


def score(clean, draws):
    at0 = None
    for p in clean["ordered"]:
        if p["x"] == 0.0:
            at0 = p["class"]
            break
    reasons = []
    if at0 == "Unclassified":
        reasons.append("eps0 Unclassified")
    if not clean["control"]:
        reasons.append("control fail")
    if not clean["mono"]:
        reasons.append("non-monotonic")
    verdict = "INCONCLUSIVE" if reasons else "READ"
    STATE["verdict"] = verdict
    emit("FILE %s" % verdict)
    if reasons:
        emit("FILE REASON " + "; ".join(reasons))
    mirror = mirror_score(draws)
    left_eps = steer_eps(draws, "Left")
    right_eps = steer_eps(draws, "Right")
    emit("STEER Left %s" % ("none" if left_eps is None else "%.17g" % left_eps))
    emit("STEER Right %s" % ("none" if right_eps is None else "%.17g" % right_eps))
    emit("MIRROR %s n %d" % (mirror["word"], mirror["n"]))
    word = fable_word(clean["window"])
    empty = "present" if clean["window"]["empty"] else "absent"
    emit("FABLE %s empty %s" % (word, empty))
    holds = {}
    holds["A"] = word == "closes"
    classes = {p["class"] for p in clean["ordered"]}
    holds["B"] = {"Left", "Empty", "Right"} <= classes
    holds["C"] = mirror["holds"]
    holds["D"] = left_eps is not None and right_eps is not None
    holds["E"] = sum(1 for d in draws if d["mono"]) >= 40
    holds["F"] = all(d["control"] for d in draws) and len(draws) == 50
    holds["G"] = sum(1 for d in draws if not d["window"]["empty"]) < 10
    detail = {
        "A": "fable %s empty %s" % (word, empty),
        "B": "classes " + ",".join(sorted(classes)),
        "C": "mirror %s n %d" % (mirror["word"], mirror["n"]),
        "D": "Left %s Right %s" % (
            "none" if left_eps is None else "%.17g" % left_eps,
            "none" if right_eps is None else "%.17g" % right_eps),
        "E": "monotonic-all %d" % sum(1 for d in draws if d["mono"]),
        "F": "control-fail %d" % sum(1 for d in draws if not d["control"]),
        "G": "width0 %d" % sum(1 for d in draws if not d["window"]["empty"]),
    }
    for key in "ABCDEFG":
        emit("MEASURE %s %s" % (key, detail[key]))
        STATE["measures"].append("MEASURE %s %s" % (key, detail[key]))
    for block, marks in (("Tom", TOM), ("Fable", FABLE)):
        for key in "ABCDEFG":
            marked = marks[key]
            got = holds[key]
            hit = got if marked else (not got)
            line = "PRIOR %s %s %s" % (block, key, "HIT" if hit else "MISS")
            if not hit:
                line += " " + detail[key]
            emit(line)
            STATE["priors"].append(line)


def main():
    global SESS, HASH, L
    digest, raw = sha_file(LETTER)
    cr, lf = raw.count(b"\r"), raw.count(b"\n")
    print("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf), flush=True)
    SESS = open(os.path.join(HERE, "SESSION_pi_balance.md"), "w", encoding="utf-8", newline="\n")
    SESS.write("SEAL %s bytes %d CR %d LF %d\n" % (digest, len(raw), cr, lf))
    SESS.flush()
    HASH = digest
    if digest != EXPECT_LETTER or len(raw) != 17693 or cr != 0 or lf != 169:
        stop("letter hash")
    self_raw = open(os.path.join(HERE, "run_pi_balance.py"), "rb").read()
    emit("SCRIPT %s bytes %d CR %d LF %d" % (
        hashlib.sha256(self_raw).hexdigest(), len(self_raw),
        self_raw.count(b"\r"), self_raw.count(b"\n")))
    emit("Python %s" % sys.version.split()[0])
    emit("NumPy %s" % np.__version__)
    pdig, praw = sha_file(PROMPT)
    emit("PROMPT %s bytes %d CR %d LF %d" % (pdig, len(praw), praw.count(b"\r"), praw.count(b"\n")))
    if pdig != EXPECT_PROMPT or len(praw) != 5892 or praw.count(b"\r") != 0 or praw.count(b"\n") != 52:
        stop("prompt hash")
    emit("NOTE index rule: the class list unclassifies the return when the return ends at index >= 1. A tilt-phase index is recorded from hess at the tilted A and does not by itself unclassify.")
    emit("NOTE fable width: closes means width below 1e-4. Width 0 is below 1e-4, so the word is closes, and the same line says empty absent or empty present.")
    emit("NOTE std: the letter does not name the divisor. This run uses the population divisor n, and a single point has standard deviation 0.")
    grid = eps_grid()
    deltas = delta_grid()
    emit("GRID k20 %.17g k21 %.17g" % (grid[20], grid[21]))
    arrays = check_files()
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
    clean_S = L.setting("tau", 0.94, "all")
    J = np.array(clean_S.J, dtype=float, copy=True)
    tau = np.array(clean_S.tau, dtype=float, copy=True)
    stored = []
    clips = 0
    for k in range(50):
        Jk, tk, xi, eta, c = build_draw(k)
        stored.append((Jk, tk))
        clips += c
        if k == 0:
            STATE["xi0"] = np.array(xi[:3], copy=True)
            STATE["eta0"] = np.array(eta[:3], copy=True)
    STATE["clips"] = clips
    shipped = arrays["PARKED_3x2_t060.npy"]
    rec, held, ok = settle_clean(np.array(shipped, dtype=float, copy=True), clean_S)
    STATE["l0"]["settle"] = "PASS" if ok else "FAIL"
    if not ok or held is None:
        stop("clean start")
    i0, z0, ev0 = L.index_zero(held, clean_S)
    ev1 = np.linalg.eigvalsh(L.hess(held, np.array(L.A0, dtype=float, copy=True), clean_S))
    i1 = int((ev1 < -TOL).sum())
    z1 = int((np.abs(ev1) <= TOL).sum())
    gap = float(np.max(np.abs(ev0 - ev1)))
    index_ok = i0 == i1 and z0 == z1 and gap <= TOL
    emit("INDEX CHECK index %d/%d zero %d/%d gap %.3e %s" % (
        i0, i1, z0, z1, gap, "PASS" if index_ok else "FAIL"))
    STATE["l0"]["index"] = "PASS" if index_ok else "FAIL"
    if not index_ok:
        stop("tilt index check")
    eps0 = run_pair(held, A_tilt(0.0), clean_S, clean_S)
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
    STATE["l0"]["eps0"] = "PASS" if eps_ok else "FAIL"
    if not eps_ok:
        stop("pi_tau answer")
    a16, _a18, a20 = eps0["tilt"]["angles"]
    diff, total, word = mirror_sign_word(a16, a20)
    emit("MIRROR SIGN a16 %.6f a20 %.6f diff %.6f sum %.6f %s" % (a16, a20, diff, total, word))
    STATE["l0"]["mirror"] = "%s diff %.6f sum %.6f" % (word, diff, total)
    emit("seed balance:0 %d" % seed_of("balance:0"))
    emit("seed balance:49 %d" % seed_of("balance:49"))
    emit("XI0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["xi0"]))
    emit("ETA0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["eta0"]))
    emit("CLIP %d" % clips)
    emit("LETTER0 PASS")

    t1 = time.time()
    pairs_at = STATE["pairs"]
    emit("LETTER1 clean")
    ctrl, _cn, _cp = run_control(held, J, tau, grid, "clean")
    main_row = do_eps(held, J, tau, grid, eps0, "clean", "tilt")
    main_row = finish_scan("clean", "tilt", main_row, ctrl, True, "", J, tau)
    STATE["clean"] = main_row
    emit("LETTER1 weaker-J")
    weak = do_eps(held, J, tau, deltas, None, "weak", "weak")
    weak = finish_scan("weak", "weak", weak, None, True, "", J, tau)
    STATE["weak"] = weak
    emit("LETTER1 pure-tip")
    tip = do_eps(held, J, tau, grid, None, "tip", "tip")
    tip = finish_scan("tip", "tip", tip, None, True, "", J, tau)
    STATE["tip"] = tip
    done = STATE["pairs"] - pairs_at
    main_pairs = 2 + len(main_row["ordered"]) - 1
    elapsed = time.time() - t1
    per = elapsed / done if done else 0.0
    remain = per * main_pairs * 50
    pace = "PACE pairs %d seconds %.3f per %.3f draw-pairs %d remain-estimate %.0f" % (
        done, elapsed, per, main_pairs, remain)
    STATE["pace"] = pace
    emit(pace)

    for k in range(50):
        emit("LETTER1 draw %d" % k)
        Jk, tk = stored[k]
        S = make_setting("draw-%d" % k, Jk, tk)
        ph, counted, why = draw_start(np.array(shipped, dtype=float, copy=True), S, k)
        dctrl, _a, _b = run_control(ph, Jk, tk, grid, "draw-%d" % k)
        row = do_eps(ph, Jk, tk, grid, None, "draw-%d" % k, "tilt")
        row = finish_scan("draw-%d" % k, "tilt", row, dctrl, counted, why, Jk, tk)
        row["k"] = k
        STATE["draws"].append(row)
        del ph

    emit("LETTER2")
    choice, how = replay_choice(main_row, grid)
    if choice is None:
        STATE["replay"] = {"kind": how, "word": "MISS", "items": []}
        stop("letter 2 no replay target")
    items = []
    all_ok = True
    emit("REPLAY mode %s" % how)
    if how == "fallback":
        emit("REPLAY fallback grid k 21 eps %.17g named 0.02" % grid[21])
    if how == "unresolved":
        emit("REPLAY grid nearest unresolved")
    for x in choice:
        if x not in main_row["by_x"]:
            STATE["replay"] = {"kind": how, "word": "MISS", "items": items}
            stop("letter 2 missing grid")
        fresh = run_pair(held, A_tilt(x), clean_S, clean_S)
        emit(run_line("replay", "tilt", x, fresh))
        stored_rec = main_row["by_x"][x]
        match = same_phase(stored_rec["tilt"], fresh["tilt"]) and same_phase(stored_rec["ret"], fresh["ret"])
        run_h = stored_rec["ret"]["buf"] if stored_rec["ret"]["buf"] else "-"
        rep_h = fresh["ret"]["buf"] if fresh["ret"]["buf"] else "-"
        word = "MATCH" if match else "MISS"
        if run_h != rep_h:
            emit("REPLAY HASH DIFFER %.17g" % x)
        emit("REPLAY eps %.17g %s" % (x, word))
        emit("REPLAY HASH run %s" % run_h)
        emit("REPLAY HASH replay %s" % rep_h)
        items.append({"x": x, "word": word, "run": run_h, "replay": rep_h})
        if word != "MATCH":
            all_ok = False
    STATE["replay"] = {"kind": how, "word": "MATCH" if all_ok else "MISS", "items": items}
    drep = {}
    for k in (0, 49):
        J2, tau2, _xi, _eta, _c = build_draw(k)
        ok = bool(np.array_equal(J2, stored[k][0]) and np.array_equal(tau2, stored[k][1]))
        drep[str(k)] = "MATCH" if ok else "MISS"
        emit("DRAW REPLAY %d %s" % (k, drep[str(k)]))
    STATE["draw_replay"] = drep
    if (not all_ok) or drep["0"] != "MATCH" or drep["49"] != "MATCH":
        stop("letter 2")
    emit("LETTER2 PASS")
    emit("LETTER3")
    score(main_row, STATE["draws"])
    finish(0)


if __name__ == "__main__":
    main()
