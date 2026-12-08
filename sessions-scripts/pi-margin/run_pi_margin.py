"""run_pi_margin.py -- PREDICTION_pi_margin.md

New code, listed in this header:
- g, the critical-current factor of one tau junction
- offset A on one bond, and the side tilt on bond 16 that makes X0
- offset-phase index: eigenvalues of hess at the offset A, recorded only
- classes of the return, with Kept meaning the scan start's own set
- the outward search, its bisection to below 1e-3, and the reading steps to 1.0
- the two signs, each margin, and the draw margin as the smaller
- Spearman's rho with average ranks, and a top rank shared by every >= pi margin
- the batch means, flushed before any draw relaxation
- draws: v2's D-arm rule, with this letter's margin: seeds
- Letter 3 score and the two prior blocks

Reused from run_pi_forecast.py where the rule is the same: seal before the
session, file and buffer hashes, streamed library check, relax cap, chi-sum,
spectrum versus index_zero, buffer hash, and the draw clip.

Run machinery, not physics: os, sys, subprocess, datetime, time.
Imports: numpy, hashlib, math, and SHAPE_LIB after its file hash is checked.
SciPy is not imported. No other project file is imported.

NOTE, fixed before the first relaxation. The scan summary's median, minimum
and maximum are of the finite margins. Statement E uses the middle of the
whole scored set, with a >= pi margin above every finite one, and E is not
scorable when a middle value is >= pi. A sign is bisected whenever a Kept
end exists. It is not bisected only when the control's class is not Kept and
the first outward step is also not Kept; that sign's margin is reported as
control, and the draw stays out of that scan's score. The pi_balance reading
at +0.4 and -0.4 uses the return's labels only.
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
LETTER = "PREDICTION_pi_margin.md"
PROMPT = "FOR_GROK_pi_margin.md"
EXPECT_LETTER = "a8d545cdb1f16572cf996d245a961aad9fc9695e706a2e31b7da89bc5cea8371"
EXPECT_PROMPT = "f21f2fdc9b3fbfe87ee944e1550219efbca026faa88521f08b419cc45a9a8540"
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
    "PREDICTION_pi_forecast.md": "6a252d5d7a77c4b304ed6ec04d71cb1da2cbbc416cf55a75e767da8620729159",
    "OUTCOME_pi_forecast.md": "0a4f2ea47eb0e03e89fc0d4f5e65cb8c7e19a7baa08511fd6fa97b8bc355270b",
    "PARKED_3x2_t060.npy": "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d",
}
BUFFERS = {
    "PARKED_3x2_t060.npy": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
P3SET = [8, 9, 10, 140, 141, 142]
LEFT = [8, 9, 140, 141]
RIGHT = [9, 10, 141, 142]
CLEAN_E = -1132.725561290245
X0_PI_TAU = -1133.989965055457
G_TARGET = 1.6064915440790137
TOL = 1e-9
BIS = 1e-3
TOM = {"A": True, "B": True, "C": True, "D": False, "E": True, "F": True}
FABLE = {"A": False, "B": True, "C": True, "D": False, "F": True}
TH = np.linspace(0.0, math.pi, 400001)
MAGS = [k / 10 for k in range(1, 32)] + [math.pi]

T0 = time.time()
SESS = None
HASH = None
L = None
STATE = {
    "stop": None,
    "library": None,
    "runs": 0,
    "clips": 0,
    "xi0": None,
    "eta0": None,
    "rows": [],
    "clean": None,
    "replay": [],
    "x0_replay": [],
    "draw_replay": [],
    "replay_notes": [],
    "seed0": None,
    "seed49": None,
    "verdict": None,
    "score": None,
    "batch": None,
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


def fmt_mag(kind, size):
    if kind == "ge":
        return ">= pi"
    if kind == "control" or size is None:
        return "control"
    return repr(float(size))


def nclip(x, lo, hi):
    return int(np.count_nonzero((x < lo) | (x > hi)))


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


def blank_phase():
    return {"E": None, "set": None, "index": None, "zero": None, "l1": None,
            "angles": None, "lab": None, "capped": True, "chi_ok": False, "buf": None}


def no_labels(phase):
    lab = phase.get("lab")
    return lab is not None and not bool(np.any(lab))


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
    return rec, (q if keep_q else None)


def classify(tilt, ret, start_set):
    if tilt["capped"] or ret["capped"]:
        return "Unclassified"
    if (not tilt["chi_ok"]) or (not ret["chi_ok"]):
        return "Unclassified"
    if ret["index"] is None or ret["index"] >= 1 or ret["zero"] is None or ret["zero"] >= 2:
        return "Unclassified"
    s = ret["set"]
    if s == start_set:
        return "Kept"
    if s == []:
        return "Empty"
    if s == LEFT:
        return "Left"
    if s == RIGHT:
        return "Right"
    if s == P3SET:
        return "P3"
    return "Other"


def run_pair(ph, A_on, S, start_set, keep_ret=False):
    STATE["runs"] += 1
    ph = np.array(ph, dtype=float, copy=True)
    tilt, held = relax_into(ph, A_on, S, False, True)
    if held is None:
        ret, qret = blank_phase(), None
    else:
        ret, qret = relax_into(held, np.array(L.A0, dtype=float, copy=True), S, True, keep_ret)
    rec = {"tilt": tilt, "ret": ret, "class": classify(tilt, ret, start_set)}
    return rec, qret


def phase_text(p):
    if p["angles"] is None:
        ang = "-"
    else:
        ang = "%.6f %.6f %.6f" % p["angles"]
    idx = "-" if p["index"] is None else str(p["index"])
    zero = "-" if p["zero"] is None else str(p["zero"])
    return "E %s set %s index %s zero %s lambda1 %s angles %s labels %s" % (
        fmt_E(p["E"]), fmt_set(p["set"]), idx, zero, fmt_l1(p["l1"]), ang, fmt_lab(p["lab"]))


def run_line(tag, kind, eps, rec):
    flags = []
    if rec["tilt"]["capped"] or rec["ret"]["capped"]:
        flags.append("capped")
    if (not rec["tilt"]["chi_ok"]) or (not rec["ret"]["chi_ok"]):
        flags.append("unusable")
    if rec["class"] == "Kept" and not (no_labels(rec["tilt"]) and no_labels(rec["ret"])):
        flags.append("kept-labels")
    extra = (" " + ",".join(flags)) if flags else ""
    return "RUN %s %s x %.17g class %s tilt %s return %s%s" % (
        tag, kind, eps, rec["class"], phase_text(rec["tilt"]), phase_text(rec["ret"]), extra)


def A_offset(bond, eps):
    A = np.array(L.A0, dtype=float, copy=True)
    A[bond] = float(L.A0[bond]) + float(eps)
    return A


def A_side():
    A = np.array(L.A0, dtype=float, copy=True)
    A[16] = float(L.A0[16]) + math.pi
    return A


def make_setting(name, J, tau):
    return L.Setting(name, J=np.array(J, dtype=float, copy=True),
                     w=np.zeros(L.NB), tau=np.array(tau, dtype=float, copy=True))


def control_ok(rec):
    return rec["class"] == "Kept" and no_labels(rec["tilt"]) and no_labels(rec["ret"])


def balance_ok(rec):
    return rec is not None and rec["class"] == "Kept" and no_labels(rec["ret"])


def same_phase(a, b):
    if a["capped"] or b["capped"]:
        return a["capped"] and b["capped"] and a["E"] == b["E"] and a["set"] == b["set"] and a["lab"] is None and b["lab"] is None
    if a["E"] != b["E"] or a["set"] != b["set"]:
        return False
    if a["lab"] is None or b["lab"] is None:
        return False
    return bool(np.array_equal(a["lab"], b["lab"]))


def phase_match(a, b):
    return same_phase(a["tilt"], b["tilt"]) and same_phase(a["ret"], b["ret"])


def build_draw(k):
    gen = np.random.default_rng(seed_of("margin:%d" % k))
    xi = gen.standard_normal(L.NB)
    eta = gen.standard_normal(L.NB)
    j_raw = 1.0 + 0.05 * xi
    t_raw = 0.94 + 0.03 * eta
    c = nclip(j_raw, 0.5, 1.5) + nclip(t_raw, 0.80, 0.99)
    J = np.clip(j_raw, 0.5, 1.5)
    tau = np.clip(t_raw, 0.80, 0.99)
    return J, tau, xi, eta, c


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
    rx = avg_ranks(xs)
    ry = avg_ranks(ys)
    if len(set(rx)) == 1 or len(set(ry)) == 1:
        return None
    return pearson(rx, ry)


def margin_key(sign):
    if sign["kind"] == "ge":
        return math.inf
    return float(sign["size"])


def finite_stats(keys):
    xs = sorted(v for v in keys if not math.isinf(v))
    n_ge = sum(1 for v in keys if math.isinf(v))
    if not xs:
        return n_ge, None, None, None
    m = len(xs)
    if m % 2:
        med = xs[m // 2]
    else:
        med = 0.5 * (xs[m // 2 - 1] + xs[m // 2])
    return n_ge, med, xs[0], xs[-1]


def full_median(keys):
    xs = sorted(keys)
    m = len(xs)
    if m == 0:
        return None
    if m % 2:
        mid = [xs[m // 2]]
    else:
        mid = [xs[m // 2 - 1], xs[m // 2]]
    if any(math.isinf(v) for v in mid):
        return None
    if len(mid) == 1:
        return mid[0]
    return 0.5 * (mid[0] + mid[1])


def check_files():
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


def settle_p3(ph0, S, tag):
    rec, held = relax_into(np.array(ph0, dtype=float, copy=True), L.A0, S, True, True)
    ok = (held is not None and rec["set"] == P3SET and rec["index"] == 0 and rec["zero"] == 1
          and rec["lab"] is not None and not bool(np.any(rec["lab"])))
    emit("SETTLE %s E %s set %s index %s zero %s labels %s chi %s %s" % (
        tag, fmt_E(rec["E"]), fmt_set(rec["set"]), rec["index"], rec["zero"],
        fmt_lab(rec["lab"]), "PASS" if rec["chi_ok"] else "FAIL", "PASS" if ok else "FAIL"))
    return rec, held, ok


def make_x0(ph, S, tag):
    rec, qret = run_pair(ph, A_side(), S, P3SET, True)
    emit(run_line(tag, "x0", math.pi, rec))
    ok = (qret is not None and rec["ret"]["set"] == RIGHT and rec["ret"]["index"] == 0
          and rec["ret"]["zero"] == 1)
    became = "set %s index %s zero %s class %s" % (
        fmt_set(rec["ret"]["set"]), rec["ret"]["index"], rec["ret"]["zero"], rec["class"])
    emit("X0 %s %s %s" % (tag, "PASS" if ok else "FAIL", became))
    return rec, qret, ok, became


def search_sign(run_at, control, sign, tag, scan):
    """run_at(eps) -> rec. sign is -1 or +1. control is the eps = 0 record."""
    name = "-" if sign < 0 else "+"
    grid = {}
    fail_i = None
    lo = 0.0
    lo_rec = control
    for i, mag in enumerate(MAGS):
        rec = run_at(sign * mag)
        grid[i] = rec
        emit(run_line(tag, scan + name, sign * mag, rec))
        if rec["class"] != "Kept":
            fail_i = i
            break
        lo = mag
        lo_rec = rec
    out = {"name": name, "sign": sign, "grid": grid, "fail_i": fail_i,
           "lo": lo, "hi": None, "lo_rec": lo_rec, "hi_rec": None,
           "kind": "ge", "size": None, "seq": [], "returns": [], "at04": grid.get(3),
           "float_key": False}
    if fail_i is None:
        emit("SIGN %s %s %s no-failure >= pi" % (tag, scan, name))
        return out
    hi = MAGS[fail_i]
    hi_rec = grid[fail_i]
    if control["class"] != "Kept" and fail_i == 0:
        out.update({"kind": "control", "size": None, "hi": hi, "hi_rec": hi_rec, "lo_rec": control})
        emit("SIGN %s %s %s no-kept-end outward %s class %s" % (
            tag, scan, name, repr(float(hi)), hi_rec["class"]))
    else:
        guard = 0
        while hi - lo >= BIS:
            guard += 1
            mid = 0.5 * (lo + hi)
            if guard > 40 or not (lo < mid < hi):
                out["float_key"] = True
                emit("UNRESOLVED float-key %s %s %s %.17g %.17g" % (tag, scan, name, lo, hi))
                break
            rec = run_at(sign * mid)
            emit(run_line(tag, scan + name + "-b", sign * mid, rec))
            if rec["class"] == "Kept":
                lo, lo_rec = mid, rec
            else:
                hi, hi_rec = mid, rec
        size = 0.5 * (lo + hi)
        out.update({"kind": "num", "size": size, "lo": lo, "hi": hi, "lo_rec": lo_rec, "hi_rec": hi_rec})
        emit("MARGIN %s %s %s %s lo %s hi %s fail %s upper %s" % (
            tag, scan, name, repr(float(size)), repr(float(lo)), repr(float(hi)),
            grid[fail_i]["class"], hi_rec["class"]))
    if fail_i <= 8:
        seq = []
        for i in range(fail_i, 10):
            if i not in grid:
                rec = run_at(sign * MAGS[i])
                grid[i] = rec
                emit(run_line(tag, scan + name + "-r", sign * MAGS[i], rec))
            rec = grid[i]
            eps = sign * MAGS[i]
            seq.append({"eps": eps, "class": rec["class"], "set": rec["ret"]["set"]})
            if i > fail_i and rec["class"] == "Kept":
                out["returns"].append({"eps": eps, "class": rec["class"]})
                emit("RETURN KEPT %s %s %s x %.17g" % (tag, scan, name, eps))
        out["seq"] = seq
        out["at04"] = grid.get(3)
        emit("SEQ %s %s %s %s" % (
            tag, scan, name, " ".join("%s:%s" % (repr(float(s["eps"])), s["class"]) for s in seq)))
    return out


def choose_margin(minus, plus):
    if minus["kind"] == "control" or plus["kind"] == "control":
        if minus["kind"] == "control" and plus["kind"] != "control":
            which = "-"
        else:
            which = "+"
        return "control", None, which
    km = margin_key(minus)
    kp = margin_key(plus)
    if math.isinf(km) and math.isinf(kp):
        return "ge", None, "+"
    if km < kp:
        return minus["kind"], minus["size"], "-"
    if kp < km:
        return plus["kind"], plus["size"], "+"
    return plus["kind"], plus["size"], "+"


def do_scan(ph, S, bond, start_set, tag, scan, control_rec):
    if control_rec is None:
        control_rec, _q = run_pair(ph, A_offset(bond, 0.0), S, start_set, False)
    emit(run_line(tag, scan + "0", 0.0, control_rec))
    ok = control_ok(control_rec)
    emit("CONTROL %s %s %s" % (tag, scan, "PASS" if ok else "FAIL"))

    def run_at(eps, _ph=ph, _S=S, _b=bond, _set=start_set):
        rec, _q = run_pair(_ph, A_offset(_b, eps), _S, _set, False)
        return rec

    minus = search_sign(run_at, control_rec, -1, tag, scan)
    plus = search_sign(run_at, control_rec, +1, tag, scan)
    draw_kind, draw_size, which = choose_margin(minus, plus)
    emit("DRAW MARGIN %s %s %s which %s minus %s plus %s" % (
        tag, scan, fmt_mag(draw_kind, draw_size), which,
        fmt_mag(minus["kind"], minus["size"]), fmt_mag(plus["kind"], plus["size"])))
    both_pi = minus["kind"] == "ge" and plus["kind"] == "ge"
    if both_pi:
        same = minus["grid"][len(MAGS) - 1]["class"] == plus["grid"][len(MAGS) - 1]["class"] and minus["grid"][len(MAGS) - 1]["ret"]["set"] == plus["grid"][len(MAGS) - 1]["ret"]["set"]
        emit("PI ALIKE %s %s %s" % (tag, scan, "yes" if same else "no"))
    bal = None
    if scan == "S16":
        bal = {"-": "PASS" if balance_ok(minus["at04"]) else "FAIL",
               "+": "PASS" if balance_ok(plus["at04"]) else "FAIL"}
        emit("BALANCE %s S16 - %s + %s" % (tag, bal["-"], bal["+"]))
    return {"control_ok": ok, "control": control_rec, "minus": minus, "plus": plus,
            "kind": draw_kind, "size": draw_size, "which": which, "balance": bal,
            "bond": bond, "start_set": start_set}


def place_of(means, bond):
    return 1 + int(np.sum(means > means[bond]))


def batch_means(draws):
    J = np.vstack([d["J"] for d in draws])
    tau = np.vstack([d["tau"] for d in draws])
    jm = J.mean(axis=0)
    tm = tau.mean(axis=0)
    info = {
        "J16": float(jm[16]), "T16": float(tm[16]),
        "J18": float(jm[18]), "T18": float(tm[18]),
        "J20": float(jm[20]), "T20": float(tm[20]),
        "Jall": float(J.mean()), "Tall": float(tau.mean()),
        "pT16": place_of(tm, 16), "pT18": place_of(tm, 18), "pT20": place_of(tm, 20),
        "pJ16": place_of(jm, 16), "pJ18": place_of(jm, 18), "pJ20": place_of(jm, 20),
    }
    emit("BATCH MEANS J16 %.17g T16 %.17g J18 %.17g T18 %.17g J20 %.17g T20 %.17g Jall %.17g Tall %.17g" % (
        info["J16"], info["T16"], info["J18"], info["T18"], info["J20"], info["T20"], info["Jall"], info["Tall"]))
    emit("BATCH PLACE tau 16 %d 18 %d 20 %d J 16 %d 18 %d 20 %d" % (
        info["pT16"], info["pT18"], info["pT20"], info["pJ16"], info["pJ18"], info["pJ20"]))
    return info


def wire_text(J, tau):
    return "H(8,0) J %.17g tau %.17g H(9,0) J %.17g tau %.17g H(10,0) J %.17g tau %.17g" % (
        float(J[16]), float(tau[16]), float(J[18]), float(tau[18]), float(J[20]), float(tau[20]))


def sign_class(sign):
    if sign["kind"] == "ge":
        return ">= pi"
    if sign["kind"] == "control":
        return "control"
    return sign["grid"][sign["fail_i"]]["class"]


def note_replay(line):
    emit(line)
    STATE["replay_notes"].append(line)


def replay_pair(ph, S, bond, start_set, eps, old):
    rec, _q = run_pair(ph, A_offset(bond, eps), S, start_set, False)
    ok = phase_match(old, rec)
    note_replay("REPLAY x %.17g %s buf %s old %s" % (
        eps, "MATCH" if ok else "MISS", rec["ret"]["buf"], old["ret"]["buf"]))
    return ok


def do_replay(row):
    k = row["k"]
    if not row["p3_ok"]:
        rec, held, ok = settle_p3(row["shipped"], row["S"], "replay-settle-%s" % k)
        old = row["settle"]
        match = (old["E"] == rec["E"] and old["set"] == rec["set"]
                 and ((old["lab"] is None and rec["lab"] is None) or (old["lab"] is not None and rec["lab"] is not None and np.array_equal(old["lab"], rec["lab"]))))
        note_replay("REPLAY SETTLE %s %s buf %s old %s" % (
            k, "MATCH" if match else "MISS", None if held is None else hashlib.sha256(np.ascontiguousarray(held).tobytes()).hexdigest(),
            row.get("p3_buf")))
        STATE["replay"].append(match)
        return
    scan = row["scans"]["S16"]
    which = scan["which"]
    sign = scan["minus"] if which == "-" else scan["plus"]
    if sign["kind"] == "ge":
        eps = sign["sign"] * math.pi
        ok = replay_pair(row["p3"], row["S"], 16, P3SET, eps, sign["grid"][len(MAGS) - 1])
        STATE["replay"].append(ok)
    elif sign["kind"] == "num":
        eps_lo = 0.0 if sign["lo"] == 0.0 else sign["sign"] * sign["lo"]
        eps_hi = sign["sign"] * sign["hi"]
        ok1 = replay_pair(row["p3"], row["S"], 16, P3SET, eps_lo, sign["lo_rec"])
        ok2 = replay_pair(row["p3"], row["S"], 16, P3SET, eps_hi, sign["hi_rec"])
        STATE["replay"].append(ok1 and ok2)
    else:
        ok1 = replay_pair(row["p3"], row["S"], 16, P3SET, 0.0, scan["control"])
        eps_hi = sign["sign"] * sign["hi"]
        ok2 = replay_pair(row["p3"], row["S"], 16, P3SET, eps_hi, sign["hi_rec"])
        note_replay("REPLAY %s S16 no-kept-end %s" % (k, "MATCH" if (ok1 and ok2) else "MISS"))
        STATE["replay"].append(ok1 and ok2)
    if row["p3"] is not None:
        rec, qret, ok, _became = make_x0(row["p3"], row["S"], "replay-x0-%s" % k)
        old_buf = row.get("x0_buf")
        new_buf = None if qret is None else hashlib.sha256(np.ascontiguousarray(qret).tobytes()).hexdigest()
        match = old_buf == new_buf
        note_replay("X0 REPLAY %s %s buf %s old %s" % (k, "MATCH" if match else "MISS", new_buf, old_buf))
        STATE["x0_replay"].append(match)


def rebuild_draw(k, row):
    J, tau, _xi, _eta, _c = build_draw(k)
    ok = bool(np.array_equal(J, row["J"]) and np.array_equal(tau, row["tau"]))
    note_replay("DRAW REPLAY %s %s" % (k, "MATCH" if ok else "MISS"))
    STATE["draw_replay"].append(ok)


def scored_rows(scan):
    out = []
    for row in STATE["rows"]:
        if not row["p3_ok"]:
            continue
        sc = row["scans"].get(scan)
        if sc is None or not sc["control_ok"]:
            continue
        if scan == "S20" and not row["x0_ok"]:
            continue
        out.append(row)
    return out


def rho_pack(rows, scan, key_fn):
    keys = []
    pred = []
    ge = 0
    for row in rows:
        sc = row["scans"][scan]
        key = margin_key({"kind": sc["kind"], "size": sc["size"]})
        if math.isinf(key):
            ge += 1
        keys.append(key)
        pred.append(key_fn(row))
    n = len(rows)
    reason = None
    if n < 3:
        reason = "fewer than 3"
    elif ge * 4 > n:
        reason = "more than a quarter >= pi"
    else:
        rho = spearman(keys, pred)
        if rho is None:
            reason = "constant rank list"
        else:
            return {"n": n, "ge": ge, "rho": rho, "scorable": True, "why": None, "keys": keys}
    return {"n": n, "ge": ge, "rho": None, "scorable": False, "why": reason, "keys": keys}


def scan_summary(name, bond):
    rows = scored_rows(name)
    keys = [margin_key({"kind": r["scans"][name]["kind"], "size": r["scans"][name]["size"]}) for r in rows]
    n_ge, med, lo, hi = finite_stats(keys)
    full = full_median(keys)
    per = {}
    for sname in ("-", "+"):
        sk = []
        classes = {}
        for row in rows:
            sign = row["scans"][name]["minus" if sname == "-" else "plus"]
            sk.append(margin_key(sign))
            classes[sign_class(sign)] = classes.get(sign_class(sign), 0) + 1
        per[sname] = {"stats": finite_stats(sk), "classes": classes, "keys": sk}
    def tau_of(row, b=bond):
        return float(row["tau"][b])
    def j_of(row, b=bond):
        return float(row["J"][b])
    def ic_of(row, b=bond):
        return float(row["J"][b]) * g(float(row["tau"][b]))
    pack = {
        "n": len(rows),
        "ge": n_ge,
        "med": med,
        "min": lo,
        "max": hi,
        "full": full,
        "tau": rho_pack(rows, name, tau_of),
        "J": rho_pack(rows, name, j_of),
        "Ic": rho_pack(rows, name, ic_of),
        "per": per,
        "rows": rows,
        "bond": bond,
    }
    if name == "S18":
        def side_of(row):
            a = float(row["J"][16]) * g(float(row["tau"][16]))
            b = float(row["J"][20]) * g(float(row["tau"][20]))
            return a if a < b else b
        pack["side"] = rho_pack(rows, name, side_of)
    return pack


def statement_A(sums):
    low = [s for s in sums if s["tau"]["scorable"] and s["tau"]["rho"] < 0.6]
    if low:
        return False, True
    if any(not s["tau"]["scorable"] for s in sums):
        return None, False
    return True, True


def statement_D(sums):
    bad = []
    unscored = False
    for s in sums:
        t = s["tau"]
        j = s["J"]
        if (not t["scorable"]) or (not j["scorable"]):
            unscored = True
            continue
        if abs(j["rho"]) >= abs(t["rho"]):
            bad.append(s)
    if bad:
        return False, True
    if unscored:
        return None, False
    return True, True


def statement_B(s16):
    sub = []
    for row in s16["rows"]:
        t16 = float(row["tau"][16])
        if t16 < 0.905:
            key = margin_key({"kind": row["scans"]["S16"]["kind"], "size": row["scans"]["S16"]["size"]})
            sub.append((row["k"], t16, key))
    if not sub:
        return None, False, sub
    holds = all((not math.isinf(key)) and key < 0.4 for _k, _t, key in sub)
    return holds, True, sub


def statement_C(s16):
    counted = []
    for row in s16["rows"]:
        t16 = float(row["tau"][16])
        key = margin_key({"kind": row["scans"]["S16"]["kind"], "size": row["scans"]["S16"]["size"]})
        if t16 >= 0.93 and (not math.isinf(key)) and key < 0.4:
            counted.append((row["k"], t16, key))
    return len(counted) <= 3, True, counted


def statement_E(s16, s20):
    if s20["n"] < 40:
        return None, False
    if s16["full"] is None or s20["full"] is None:
        return None, False
    return s20["full"] < s16["full"], True


def statement_F(s18):
    if not s18["tau"]["scorable"] or not s18["side"]["scorable"]:
        return None, False
    return s18["side"]["rho"] > s18["tau"]["rho"], True


def mark_word(mark_true, holds, scorable):
    if not scorable:
        return "not scorable"
    if mark_true:
        return "HIT" if holds else "MISS"
    return "HIT" if not holds else "MISS"


def fmt_rho(pack):
    if not pack["scorable"]:
        return "not scorable %s n %d" % (pack["why"], pack["n"])
    return "%.17g n %d" % (pack["rho"], pack["n"])


def sign_ends(sign):
    if sign["kind"] == "ge" or sign.get("fail_i") is None:
        return "-", "-", "-"
    first = sign["grid"][sign["fail_i"]]["class"]
    if sign["kind"] == "control" or sign["hi_rec"] is None:
        upper = "-"
    else:
        upper = sign["hi_rec"]["class"]
    if sign["seq"]:
        seq = " ".join("%s:%s" % (repr(float(s["eps"])), s["class"]) for s in sign["seq"])
    else:
        seq = "-"
    return first, upper, seq


def draw_line(tag, scan, sc):
    mf, mu, ms = sign_ends(sc["minus"])
    pf, pu, ps = sign_ends(sc["plus"])
    bal = ""
    if sc.get("balance"):
        bal = " bal- %s bal+ %s" % (sc["balance"]["-"], sc["balance"]["+"])
    return "ROW %s %s margin %s which %s control %s minus %s first %s upper %s seq %s plus %s first %s upper %s seq %s%s" % (
        tag, scan, fmt_mag(sc["kind"], sc["size"]), sc["which"],
        "PASS" if sc["control_ok"] else "FAIL",
        fmt_mag(sc["minus"]["kind"], sc["minus"]["size"]), mf, mu, ms,
        fmt_mag(sc["plus"]["kind"], sc["plus"]["size"]), pf, pu, ps, bal)


def write_outcome(stamp, wall):
    lines = []
    add = lines.append
    add("PREDICTION_pi_margin.md")
    add("SEAL " + HASH)
    self_raw = open(os.path.join(HERE, "run_pi_margin.py"), "rb").read()
    add("SCRIPT %s bytes %d CR %d LF %d" % (
        hashlib.sha256(self_raw).hexdigest(), len(self_raw), self_raw.count(b"\r"), self_raw.count(b"\n")))
    add("LIBRARY 1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75")
    add("LIBRARY CHECK " + str(STATE["library"]))
    add("Python %s" % sys.version.split()[0])
    add("NumPy %s" % np.__version__)
    add("WALL %.3f s" % wall)
    add("RUNS %d" % STATE["runs"])
    if STATE["batch"]:
        b = STATE["batch"]
        add("BATCH MEANS J16 %.17g T16 %.17g J18 %.17g T18 %.17g J20 %.17g T20 %.17g Jall %.17g Tall %.17g" % (
            b["J16"], b["T16"], b["J18"], b["T18"], b["J20"], b["T20"], b["Jall"], b["Tall"]))
        add("BATCH PLACE tau 16 %d 18 %d 20 %d J 16 %d 18 %d 20 %d" % (
            b["pT16"], b["pT18"], b["pT20"], b["pJ16"], b["pJ18"], b["pJ20"]))
    add("CLIP %s" % STATE["clips"])
    if STATE["seed0"] is not None and STATE["xi0"] is not None:
        add("seed margin:0 %d" % STATE["seed0"])
        add("seed margin:49 %d" % STATE["seed49"])
        add("XI0 %s" % " ".join(repr(float(x)) for x in STATE["xi0"][:3]))
        add("ETA0 %s" % " ".join(repr(float(x)) for x in STATE["eta0"][:3]))
    score = STATE["score"]
    if score:
        for name in ("S16", "S18", "S20"):
            s = score[name]
            add("SCAN %s n %d ge %d med %s min %s max %s full %s" % (
                name, s["n"], s["ge"],
                "none" if s["med"] is None else repr(float(s["med"])),
                "none" if s["min"] is None else repr(float(s["min"])),
                "none" if s["max"] is None else repr(float(s["max"])),
                "none" if s["full"] is None else repr(float(s["full"]))))
            add("RHO %s tau %s" % (name, fmt_rho(s["tau"])))
            add("RHO %s J %s" % (name, fmt_rho(s["J"])))
            add("RHO %s Ic %s" % (name, fmt_rho(s["Ic"])))
            if name == "S18":
                add("RHO S18 side %s" % fmt_rho(s["side"]))
            for sname in ("-", "+"):
                st = s["per"][sname]["stats"]
                add("SIGN %s %s ge %d med %s min %s max %s classes %s" % (
                    name, sname, st[0],
                    "none" if st[1] is None else repr(float(st[1])),
                    "none" if st[2] is None else repr(float(st[2])),
                    "none" if st[3] is None else repr(float(st[3])),
                    " ".join("%s %d" % (c, n) for c, n in sorted(s["per"][sname]["classes"].items()))))
        add("COUNTED %d" % sum(1 for row in STATE["rows"] if row["p3_ok"]))
        p3fail = [str(row["k"]) for row in STATE["rows"] if not row["p3_ok"]]
        add("P3 FAIL %s" % (" ".join(p3fail) if p3fail else "none"))
        for name in ("S16", "S18", "S20"):
            fails = [str(row["k"]) for row in STATE["rows"]
                     if row["p3_ok"] and row["scans"].get(name) is not None and not row["scans"][name]["control_ok"]]
            add("CONTROL FAIL %s %s" % (name, " ".join(fails) if fails else "none"))
        skips = ["d%d %s" % (row["k"], row.get("x0_became", "-"))
                 for row in STATE["rows"] if row["p3_ok"] and not row["x0_ok"]]
        add("S20 LEFT %s" % (" | ".join(skips) if skips else "none"))
        clean = STATE["clean"]
        if clean is not None and "minus" in clean["scans"].get("S16", {}):
            for name in ("S16", "S18", "S20"):
                add(draw_line("clean", name, clean["scans"][name]))
        for row in STATE["rows"]:
            add("WIRE %d %s" % (row["k"], wire_text(row["J"], row["tau"])))
            if not row["p3_ok"]:
                add("ROW %d P3 FAIL" % row["k"])
                continue
            for name in ("S16", "S18", "S20"):
                sc = row["scans"].get(name)
                if sc is None:
                    add("ROW %d %s skipped %s" % (row["k"], name, row.get("x0_became", "-")))
                else:
                    add(draw_line(str(row["k"]), name, sc))
        add("LIST B %s" % " ".join(
            "d%d t %.17g m %s" % (k, t, ">= pi" if math.isinf(m) else repr(float(m)))
            for k, t, m in score["B"]))
        add("LIST C %s" % " ".join(
            "d%d t %.17g m %s" % (k, t, repr(float(m))) for k, t, m in score["C"]))
        for line in STATE["replay_notes"]:
            add(line)
        add("RETURN KEPT count %d" % len(score["returns"]))
        for block, marks in (("Tom", TOM), ("Fable", FABLE)):
            for key in ("A", "B", "C", "D", "E", "F"):
                if key not in marks:
                    continue
                word = score["words"][block][key]
                add("PRIOR %s %s %s" % (block, key, word))
        for item in score["returns"]:
            add("RETURN KEPT draw %s %s %s x %.17g" % (item["k"], item["scan"], item["sign"], item["eps"]))
        add("FILE " + score["verdict"])
    if STATE["stop"]:
        add("STOP %s" % STATE["stop"])
    add("ET " + stamp)
    raw = ("\n".join(lines) + "\n").encode("utf-8")
    with open(os.path.join(HERE, "OUTCOME_pi_margin.md"), "wb") as fh:
        fh.write(raw)


def finish(code):
    wall = time.time() - T0
    stamp = et_now()
    emit("WALL %.3f s" % wall)
    emit("ET " + stamp)
    write_outcome(stamp, wall)
    raw = open(os.path.join(HERE, "OUTCOME_pi_margin.md"), "rb").read()
    emit("OUTCOME %s bytes %d CR %d LF %d" % (
        hashlib.sha256(raw).hexdigest(), len(raw), raw.count(b"\r"), raw.count(b"\n")))
    if code == 0:
        emit("DONE")
    global SESS
    if SESS is not None:
        SESS.close()
        SESS = None
    sess = open(os.path.join(HERE, "SESSION_pi_margin.md"), "rb").read()
    print("SESSION %s bytes %d CR %d LF %d" % (
        hashlib.sha256(sess).hexdigest(), len(sess), sess.count(b"\r"), sess.count(b"\n")), flush=True)
    sys.exit(code)


def stop(msg):
    STATE["stop"] = msg
    emit("STOP " + msg)
    finish(1)


def score_all():
    sums = [scan_summary("S16", 16), scan_summary("S18", 18), scan_summary("S20", 20)]
    named = {"S16": sums[0], "S18": sums[1], "S20": sums[2]}
    returns = []
    for row in [STATE["clean"]] + STATE["rows"]:
        if row is None:
            continue
        for scan, sc in row["scans"].items():
            for sign in (sc["minus"], sc["plus"]):
                for item in sign["returns"]:
                    returns.append({"k": row["k"], "scan": scan, "sign": sign["name"], "eps": item["eps"]})
    a_holds, a_sc = statement_A(sums)
    d_holds, d_sc = statement_D(sums)
    b_holds, b_sc, b_list = statement_B(named["S16"])
    c_holds, c_sc, c_list = statement_C(named["S16"])
    e_holds, e_sc = statement_E(named["S16"], named["S20"])
    f_holds, f_sc = statement_F(named["S18"])
    got = {"A": (a_holds, a_sc), "B": (b_holds, b_sc), "C": (c_holds, c_sc),
           "D": (d_holds, d_sc), "E": (e_holds, e_sc), "F": (f_holds, f_sc)}
    words = {}
    for block, marks in (("Tom", TOM), ("Fable", FABLE)):
        words[block] = {}
        for key, mark in marks.items():
            holds, sc = got[key]
            words[block][key] = mark_word(mark, holds, sc)
            emit("PRIOR %s %s %s" % (block, key, words[block][key]))
    emit("LIST B %s" % " ".join("d%d t %.17g m %s" % (k, t, ">= pi" if math.isinf(m) else repr(float(m))) for k, t, m in b_list))
    emit("LIST C %s" % " ".join("d%d t %.17g m %s" % (k, t, repr(float(m))) for k, t, m in c_list))
    replay_ok = all(STATE["replay"]) and all(STATE["x0_replay"]) and all(STATE["draw_replay"])
    s16_n = named["S16"]["n"]
    if (not replay_ok) or s16_n < 30:
        verdict = "INCONCLUSIVE"
    else:
        verdict = "READ"
    emit("FILE " + verdict)
    for name, s in named.items():
        emit("SCAN %s n %d ge %d med %s min %s max %s full %s tau %s J %s Ic %s" % (
            name, s["n"], s["ge"],
            "none" if s["med"] is None else repr(float(s["med"])),
            "none" if s["min"] is None else repr(float(s["min"])),
            "none" if s["max"] is None else repr(float(s["max"])),
            "none" if s["full"] is None else repr(float(s["full"])),
            fmt_rho(s["tau"]), fmt_rho(s["J"]), fmt_rho(s["Ic"])))
    named["words"] = words
    named["returns"] = returns
    named["verdict"] = verdict
    named["B"] = b_list
    named["C"] = c_list
    STATE["score"] = named
    STATE["verdict"] = verdict


def pace(label, t0, r0):
    dt = time.time() - t0
    nr = STATE["runs"] - r0
    per = dt / nr if nr else 0.0
    emit("PACE %s runs %d seconds %.3f per %.3f" % (label, nr, dt, per))


def main():
    global SESS, HASH, L
    digest, raw = sha_file(LETTER)
    cr, lf = raw.count(b"\r"), raw.count(b"\n")
    print("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf), flush=True)
    SESS = open(os.path.join(HERE, "SESSION_pi_margin.md"), "w", encoding="utf-8", newline="\n")
    SESS.write("SEAL %s bytes %d CR %d LF %d\n" % (digest, len(raw), cr, lf))
    SESS.flush()
    HASH = digest
    if digest != EXPECT_LETTER or len(raw) != 25939 or cr != 0 or lf != 227:
        stop("letter hash")
    self_raw = open(os.path.join(HERE, "run_pi_margin.py"), "rb").read()
    emit("SCRIPT %s bytes %d CR %d LF %d" % (
        hashlib.sha256(self_raw).hexdigest(), len(self_raw), self_raw.count(b"\r"), self_raw.count(b"\n")))
    emit("Python %s" % sys.version.split()[0])
    emit("NumPy %s" % np.__version__)
    p_digest, p_raw = sha_file(PROMPT)
    p_cr, p_lf = p_raw.count(b"\r"), p_raw.count(b"\n")
    emit("PROMPT %s bytes %d CR %d LF %d" % (p_digest, len(p_raw), p_cr, p_lf))
    if p_digest != EXPECT_PROMPT or len(p_raw) != 8613 or p_cr != 0 or p_lf != 55:
        stop("prompt hash")
    emit("NOTE median finite is the scan summary. E uses the whole scored set and is not scorable if a middle value is >= pi.")
    emit("NOTE a sign is not bisected only when the control class is not Kept and the first outward step is not Kept. The +/- 0.4 reading uses the return labels of the grid step already run.")
    arrays = check_files()
    sys.path.insert(0, HERE)
    import SHAPE_LIB as Lmod
    L = Lmod
    if L.NB != 288:
        stop("NB")
    tlib = time.time()
    library_check()
    emit("LIBRARY SECONDS %.3f" % (time.time() - tlib))
    for b in (16, 18, 20):
        emit("A0 %d %.17g" % (b, float(L.A0[b])))
        if float(L.A0[b]) != 0.0:
            stop("A0")
    gv = g(0.94)
    emit("G 0.94 %.17g" % gv)
    if abs(gv - G_TARGET) > TOL:
        stop("g")
    clean_S = L.setting("tau", 0.94, "all")
    J = np.array(clean_S.J, dtype=float, copy=True)
    tau = np.array(clean_S.tau, dtype=float, copy=True)
    shipped = arrays["PARKED_3x2_t060.npy"]
    rec, held, ok = settle_p3(np.array(shipped, dtype=float, copy=True), clean_S, "clean")
    if (not ok) or held is None or rec["E"] is None or abs(rec["E"] - CLEAN_E) > TOL:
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
        stop("index check")
    xrec, xph, xok, xbecame = make_x0(held, clean_S, "clean")
    emit("X0 E %s beside %.12f" % (fmt_E(xrec["ret"]["E"]), X0_PI_TAU))
    if not xok or xph is None:
        stop("clean X0")
    clean = {"k": "clean", "J": J, "tau": tau, "S": clean_S, "p3": held, "p3_ok": True,
             "x0": xph, "x0_ok": True, "x0_buf": hashlib.sha256(np.ascontiguousarray(xph).tobytes()).hexdigest(),
             "scans": {}, "shipped": shipped, "settle": rec}
    for scan, bond, start_ph, start_set in (
            ("S16", 16, held, P3SET), ("S18", 18, held, P3SET), ("S20", 20, xph, RIGHT)):
        crec, _q = run_pair(start_ph, A_offset(bond, 0.0), clean_S, start_set, False)
        emit(run_line("clean", scan + "0", 0.0, crec))
        if not control_ok(crec):
            emit("CONTROL clean %s FAIL" % scan)
            stop("clean control " + scan)
        emit("CONTROL clean %s PASS" % scan)
        clean["scans"][scan] = {"control": crec, "bond": bond, "start": start_ph, "start_set": start_set}
    s0 = seed_of("margin:0")
    s49 = seed_of("margin:49")
    STATE["seed0"] = s0
    STATE["seed49"] = s49
    built = []
    clips = 0
    for k in range(50):
        Jk, tk, xi, eta, c = build_draw(k)
        clips += c
        built.append({"k": k, "J": Jk, "tau": tk, "xi": xi, "eta": eta})
    STATE["clips"] = clips
    STATE["xi0"] = built[0]["xi"]
    STATE["eta0"] = built[0]["eta"]
    emit("seed margin:0 %d" % s0)
    emit("seed margin:49 %d" % s49)
    emit("XI0 %s" % " ".join(repr(float(x)) for x in built[0]["xi"][:3]))
    emit("ETA0 %s" % " ".join(repr(float(x)) for x in built[0]["eta"][:3]))
    emit("CLIP %d" % clips)
    info = batch_means(built)
    STATE["batch"] = info
    emit("LETTER0 PASS")
    t1 = time.time()
    r1 = STATE["runs"]
    for scan in ("S16", "S18", "S20"):
        slot = clean["scans"][scan]
        found = do_scan(slot["start"], clean_S, slot["bond"], slot["start_set"], "clean", scan, slot["control"])
        clean["scans"][scan] = found
    STATE["clean"] = clean
    emit("ROW FLUSH clean")
    pace("clean", t1, r1)
    for item in built:
        k = item["k"]
        S = make_setting("margin-%d" % k, item["J"], item["tau"])
        rec, held, ok = settle_p3(np.array(shipped, dtype=float, copy=True), S, "draw-%d" % k)
        row = {"k": k, "J": item["J"], "tau": item["tau"], "S": S, "p3_ok": ok, "scans": {},
               "shipped": shipped, "settle": rec, "p3": held, "x0_ok": False, "x0": None, "x0_buf": None,
               "p3_buf": None if held is None else hashlib.sha256(np.ascontiguousarray(held).tobytes()).hexdigest()}
        emit("WIRE draw-%d %s" % (k, wire_text(item["J"], item["tau"])))
        if not ok or held is None:
            emit("ROW draw-%d P3 FAIL" % k)
            emit("ROW FLUSH %d" % k)
            STATE["rows"].append(row)
            if k == 9:
                pace("draw9", t1, r1)
            continue
        xrec, xph, xok, xbecame = make_x0(held, S, "draw-%d" % k)
        row["x0_ok"] = xok
        row["x0"] = xph
        row["x0_became"] = xbecame
        if xph is not None:
            row["x0_buf"] = hashlib.sha256(np.ascontiguousarray(xph).tobytes()).hexdigest()
        if not xok:
            emit("S20 SKIP draw-%d %s" % (k, xbecame))
        for scan, bond, start_ph, start_set, allow in (
                ("S16", 16, held, P3SET, True),
                ("S18", 18, held, P3SET, True),
                ("S20", 20, xph, RIGHT, xok)):
            if not allow:
                continue
            found = do_scan(start_ph, S, bond, start_set, "draw-%d" % k, scan, None)
            row["scans"][scan] = found
        emit("ROW FLUSH %d" % k)
        STATE["rows"].append(row)
        if k == 9:
            pace("draw9", t1, r1)
    pace("letter1", t1, r1)
    by_k = {row["k"]: row for row in STATE["rows"]}
    for k in (0, 49):
        rebuild_draw(k, by_k[k])
        do_replay(by_k[k])
    score_all()
    finish(0)


def self_test():
    assert abs(g(0.94) - G_TARGET) <= TOL
    assert MAGS[3] == 4 / 10
    assert len(MAGS) == 32
    rs = avg_ranks([0.2, math.inf, 0.2, 0.5])
    assert rs[0] == rs[2] == 1.5 and rs[3] == 3 and rs[1] == 4
    assert spearman([1, 2, 3], [1, 2, 3]) == 1.0
    calls = {"n": 0}

    def run_at(eps, cut=0.25):
        calls["n"] += 1
        mag = abs(eps)
        cls = "Kept" if mag < cut else "Empty"
        lab = np.zeros(1)
        phase = {"E": 0.0, "set": P3SET if cls == "Kept" else [], "index": 0, "zero": 1,
                 "l1": 0.0, "angles": (0, 0, 0), "lab": lab, "capped": False, "chi_ok": True, "buf": "x"}
        return {"class": cls, "tilt": phase, "ret": phase}
    control = run_at(0.0)
    out = search_sign(run_at, control, +1, "t", "S16")
    assert out["kind"] == "num" and abs(out["size"] - 0.25) < 1e-3
    assert out["fail_i"] == 2
    assert out["seq"] and out["seq"][0]["class"] == "Empty"
    assert out["at04"]["class"] == "Empty"
    assert not out["returns"]
    assert full_median([0.1, 0.2, math.inf]) == 0.2
    assert full_median([0.1, math.inf]) is None
    assert not (2 * 4 > 8)
    assert 3 * 4 > 8
    bad_phase = {"E": 0.0, "set": [], "index": 0, "zero": 1, "l1": 0.0,
                 "angles": (0, 0, 0), "lab": np.zeros(1), "capped": False, "chi_ok": True, "buf": "x"}
    bad = {"class": "Empty", "tilt": bad_phase, "ret": bad_phase}

    def run_fail(eps):
        return run_at(eps, 0.0)

    out2 = search_sign(run_fail, bad, +1, "t2", "S16")
    assert out2["kind"] == "control" and out2["size"] is None and out2["seq"]
    assert out2["seq"][0]["class"] == "Empty"
    out3 = search_sign(run_at, bad, +1, "t3", "S16")
    assert out3["kind"] == "num" and abs(out3["size"] - 0.25) < 1e-3
    assert choose_margin({"kind": "ge", "size": None}, {"kind": "ge", "size": None}) == ("ge", None, "+")
    assert choose_margin({"kind": "control", "size": None}, {"kind": "num", "size": 0.2}) == ("control", None, "-")
    assert choose_margin({"kind": "num", "size": 0.2}, {"kind": "control", "size": None})[2] == "+"
    assert choose_margin({"kind": "num", "size": 0.2}, {"kind": "num", "size": 0.2})[2] == "+"
    assert fmt_mag("control", None) == "control"
    print("SELFTEST PASS", calls["n"])


if __name__ == "__main__":
    if os.environ.get("PI_MARGIN_SELFTEST") == "1":
        self_test()
    else:
        main()
