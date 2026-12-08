"""Gap-parity prediction runner.

Prediction: C:\\Users\\Georg\\Downloads\\PREDICTION_gap_parity (1).md
SHA-256 19995f7ac5551e1441c0cd865647ce9dd848da9d603f38447deb227c294536e2

The script imports no project module. drawing_card_v2.py and SAME.py are
read after their hashes match and executed. Three blocks are copied word
for word from run_pi_tilt_read.py. Each block's SHA-256 is taken over its
line range joined with LF, plus a final LF. Line 322 is blank.

Copied blocks, with the declared change already in the copy:
chi and raw at A0, gradient at A and w.
  relax       lines 234-279  0ef8d1d53704a6cba9a08c428346a51947e23936ec3af96db4587b8ef10a9cfb
  label_step  lines 282-299  5021130938bfedd1b1fc39962c8c40148af56be38d697d5cf5b6bafd910cf66a
  classify    lines 302-322  a0164f79fd50119c04a778dfdb2597300a712aae22b2fc2421fd928a1ccd398c

New code, listed here and defined below:
  gate-0 build half: open A=A0+a*b_x and w=0 on the wire, close the same
  tilt at w=1, park A0 and w=1. b_x = -(-1)^x.
  Part B erase half used for the 4-run construction only: opposite tilt,
  erase open at w=0.5, erase close at w=1, park A0 and w=1.
  Pair and P3+P3 by the v1 recipe: move P3 with S^k through SAME.act, add
  the two deviations from the ground, wrapped, align the global phase at a
  far site, relax parked.
  Per-map mirror gap, as in the middle-18 letter: the largest
  gauge-invariant bond-angle gap between a state's image under one kept map
  and the state itself.
  Counters for every A passed to chi, dset, and the crossing raw inside relax.
"""
import hashlib
import itertools
import json
import os
import sys
import time
import types

import numpy as np

PRED = r"C:\Users\Georg\Downloads\PREDICTION_gap_parity (1).md"
PRED_HASH = "19995f7ac5551e1441c0cd865647ce9dd848da9d603f38447deb227c294536e2"
DL = r"C:\Users\Georg\Downloads"
PI = r"C:\Users\Georg\wren-local\lab\pi_tilt_read\run_pi_tilt_read.py"
LAB = r"C:\Users\Georg\wren-local\lab\gap_parity"
SUMMARY = os.path.join(LAB, "gap_parity_summary.json")

EXPECT_FILES = {
    r"C:\Users\Georg\Downloads\drawing_card_v2.py":
        "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    r"C:\Users\Georg\Downloads\SAME.py":
        "93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b",
    PI: "5eba512b3e869cc30d5b41a03301bb98c7b61442b49d9f1cef522d8817fc5d03",
    r"C:\Users\Georg\Downloads\SPEC_open_gate_v2.md":
        "c6384f26b3debf648213b48dc81d2da3a48f7cb3f55c5936c740c5e12cee49d2",
    r"C:\Users\Georg\wren-local\lab\shape_steer\SESSION_w0_corner.md":
        "82f4e5b0d889a0f053c0551d74cf9d3e64407ac70cdd2d1cbb20e341e8b90440",
    r"C:\Users\Georg\wren-local\lab\shape_steer\SESSION_parity_unequal.md":
        "fa88913f0d024c5f36d3be83abaab4c88cf08863bc402cf002bc38c59408acf7",
    r"C:\Users\Georg\Downloads\GROUND_chiralA_H05.npy":
        "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    r"C:\Users\Georg\Downloads\PARKED_2x2.npy":
        "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857",
    r"C:\Users\Georg\Downloads\PARKED_3x2_t060.npy":
        "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d",
}
BUFFERS = {
    "GROUND": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "X0": "7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025",
    "P3": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
COPIES = (
    ("relax", 234, 279, "0ef8d1d53704a6cba9a08c428346a51947e23936ec3af96db4587b8ef10a9cfb"),
    ("label_step", 282, 299, "5021130938bfedd1b1fc39962c8c40148af56be38d697d5cf5b6bafd910cf66a"),
    ("classify", 302, 322, "a0164f79fd50119c04a778dfdb2597300a712aae22b2fc2421fd928a1ccd398c"),
)
TILTS = (0.20, 0.30, 0.45, 0.60)
A_TOK = {0.20: "0.20", 0.30: "0.30", 0.45: "0.45", 0.55: "0.55", 0.60: "0.60"}
EVEN_WALLS = ("H(2,0)", "H(3,0)", "H(8,0)", "H(9,0)")
FIVE_SET = [7, 8, 9, 10, 11, 139, 140, 141, 142, 143]
FOUR_SET = [1, 2, 3, 4, 133, 134, 135, 136]
P3P3_SET = [1, 2, 3, 8, 9, 10, 133, 134, 135, 140, 141, 142]
G1_SET = [0, 1, 2, 9, 10, 132, 133, 134, 141, 142]
SIX_SET = [0, 1, 2, 9, 10, 11, 132, 133, 134, 141, 142, 143]
G2_SET = [1, 2, 3, 9, 10, 133, 134, 135, 141, 142]
G3_SET = [2, 3, 4, 9, 10, 134, 135, 136, 141, 142]

D = None
SAME = None
A0 = None
AP = None
WP = None
WIRE = None
MAPS = None
GROUND = None
X0 = None
P3 = None
SMAP = None
QMAP = None
SEEN = {"chi": 0, "chi_bad": 0, "dset": 0, "dset_bad": 0, "raw": 0, "raw_bad": 0}
ROWS = []
LETTER2 = []
LOST = []
T0 = time.time()


LOGF = open(os.path.join(LAB, "gap_parity_stdout.log"), "w", encoding="utf-8", newline="\n", buffering=1)


def p(msg):
    print(msg, flush=True)
    LOGF.write(str(msg) + "\n")
    LOGF.flush()


def dump():
    out = {
        "rows": ROWS,
        "letter2": LETTER2,
        "lost": LOST,
        "seen": dict(SEEN),
        "wall_s": round(time.time() - T0, 3),
    }
    with open(SUMMARY, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=2)
        f.write("\n")


def stop(msg):
    p("STOP " + msg)
    dump()
    raise SystemExit(2)


def sha_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def is_A0(A):
    if A is D.A0:
        return True
    return isinstance(A, np.ndarray) and A.shape == D.A0.shape and bool(np.array_equal(A, D.A0))


def install_counters():
    orig_chi = D.chi
    orig_dset = D.dset
    orig_raw = D.raw

    def chi_checked(ph, A):
        SEEN["chi"] += 1
        if not is_A0(A):
            SEEN["chi_bad"] += 1
        return orig_chi(ph, A)

    def dset_checked(ph, A):
        SEEN["dset"] += 1
        if not is_A0(A):
            SEEN["dset_bad"] += 1
        return orig_dset(ph, A)

    def raw_checked(ph, A):
        if sys._getframe(1).f_code.co_name == "relax":
            SEEN["raw"] += 1
            if not is_A0(A):
                SEEN["raw_bad"] += 1
        return orig_raw(ph, A)

    D.chi = chi_checked
    D.dset = dset_checked
    D.raw = raw_checked


def load_copies():
    text = open(__file__, encoding="utf-8", newline="\n").read().split("\n")
    src = open(PI, "rb").read().split(b"\n")
    for name, lo, hi, expect in COPIES:
        i0 = text.index("# COPY %s" % name)
        i1 = text.index("# END %s" % name)
        body = "\n".join(text[i0 + 1:i1]) + "\n"
        chunk = b"\n".join(src[lo - 1:hi]) + b"\n"
        got = hashlib.sha256(chunk).hexdigest()
        if got != expect or body.encode("utf-8") != chunk:
            stop("copy %s hash %s match %s" % (name, got, body.encode("utf-8") == chunk))
        p("COPY %s lines %d-%d %s" % (name, lo, hi, got))
        exec(compile(body, "copy:%s" % name, "exec"), globals())


def b_of(x):
    return -((-1) ** x)


def setting_build(a, kind):
    A = A0.copy()
    w = np.ones(D.NB)
    if kind == "park":
        return A, w
    if kind not in ("open", "close"):
        raise ValueError(kind)
    for x, b in enumerate(WIRE):
        A[b] = A0[b] + a * b_of(x)
    if kind == "open":
        for b in WIRE:
            w[b] = 0.0
    return A, w


def setting_erase(a, kind):
    A = A0.copy()
    w = np.ones(D.NB)
    if kind == "park":
        return A, w
    if kind not in ("erase_open", "erase_close"):
        raise ValueError(kind)
    for x, b in enumerate(WIRE):
        A[b] = A0[b] - a * b_of(x)
    if kind == "erase_open":
        for b in WIRE:
            w[b] = 0.5
    return A, w


def push_A(g, A):
    delta = A - A0
    md = np.zeros(D.NB)
    md[g["bp"]] = g["o"] * g["eps"] * delta
    return A0 + md


def push_w(g, w):
    out = np.zeros(D.NB)
    out[g["bp"]] = w
    return out


def setting_kept(g, A, w):
    return float(np.max(np.abs(push_A(g, A) - A))) < 1e-12 and float(np.max(np.abs(push_w(g, w) - w))) < 1e-12


def chi_vec(ph):
    return D.chi(ph, A0).astype(int)


def signed(ph):
    d = chi_vec(ph) - chi_vec(GROUND)
    return [(int(i), int(d[i])) for i in range(D.NF) if d[i] != 0]


def set_of(ph):
    return [i for i, _s in signed(ph)]


def e12(ph):
    return float(D.energy(ph, AP, WP))


def e12s(ph):
    return "%.12f" % e12(ph)


def angle_gap(p, q):
    return float(np.degrees(np.abs(D.wrap(SAME.theta(p) - SAME.theta(q)))).max())


def index_zero(ph, A, w):
    ev = np.linalg.eigvalsh(D.hess(ph, A, w))
    tol = 1e-9
    return int((ev < -tol).sum()), int((np.abs(ev) <= tol).sum())


def rest_ok(ph):
    gmax = float(np.abs(D.grad(ph, AP, WP)).max())
    idx, zero = index_zero(ph, AP, WP)
    return gmax < 1e-9 and idx == 0 and zero == 1, gmax, idx, zero


def all_gaps(ph):
    th = SAME.theta(ph)
    return np.degrees(np.abs(D.wrap(MAPS["SGN"] * th[MAPS["PINV"]] - th)).max(axis=1))


def stabiliser_ids(ph):
    gaps = all_gaps(ph)
    return [i for i, g in enumerate(gaps) if float(g) <= 1e-4]


def map_key(i):
    nm, tx, ty, eps = MAPS["names"][i]
    return (nm, int(tx), int(ty), int(eps))


def labels_of(crossings):
    groups = []
    buckets = {}
    order = []
    for i, c in enumerate(crossings):
        if "pre" in c and "post" in c:
            key = (id(c["pre"]), id(c["post"]))
        else:
            key = ("solo", i)
        if key not in buckets:
            buckets[key] = []
            order.append(key)
        buckets[key].append(c)
    multi = False
    fail = False
    lab = []
    for key in order:
        grp = buckets[key]
        winds = [(int(c["bond"]), int(c["k"])) for c in grp if not c.get("fail") and "bond" in c]
        if any(c.get("fail") or "bond" not in c for c in grp):
            fail = True
            continue
        if len(winds) > 1:
            multi = True
        lab.extend(winds)
    return lab, multi, fail


def wind_sum(lab):
    s = np.zeros(D.NF, dtype=int)
    for b, k in lab:
        s += D.wind(int(b), int(k))
    return s


def apply_relax(ph, A, w):
    ph2, steps, ok, events, max_raw, _max_dw = relax(D, ph, A, w, A0)
    crossings, chi_fail, _thr, cut_ok = classify(D, events, max_raw)
    del events
    lab, multi, fail = labels_of(crossings)
    del crossings
    idx, zero = (None, None)
    if ok:
        idx, zero = index_zero(ph2, A, w)
    return {
        "ph": np.array(ph2, copy=True),
        "steps": int(steps),
        "ok": bool(ok),
        "chi_fail": bool(chi_fail or fail or not cut_ok),
        "labels": lab,
        "multi": bool(multi),
        "index": idx,
        "zero": zero,
        "max_raw": float(max_raw),
    }


def fmt_lab(labels):
    if not labels:
        return "none"
    return " ".join("%s k=%+d %s" % (D.bond_name(b), int(k), phase) for b, k, phase in labels)


def pair_names(labels):
    return sorted((D.bond_name(b), int(k)) for b, k, _phase in labels)


def far_site(cells):
    best, best_d = 0, -1
    for s in range(D.NS):
        x, y = s % 12, s // 12
        dmin = 99
        for c in cells:
            cx, cy = c % 12, c // 12
            dx = min(abs(x - cx), 12 - abs(x - cx))
            dy = min(abs(y - cy), 12 - abs(y - cy))
            dmin = min(dmin, dx + dy)
        if dmin > best_d:
            best_d, best = dmin, s
    return best, best_d


def deviation(ph, site):
    aligned = ph + (GROUND[site] - ph[site])
    return D.wrap(aligned - GROUND)


def find_map(name, tx, ty, eps):
    for g, nm in zip(MAPS["kept"], MAPS["names"]):
        if nm[0] == name and int(nm[1]) == tx and int(nm[2]) == ty and int(nm[3]) == eps:
            return g
    stop("missing map %s %d %d %d" % (name, tx, ty, eps))


def shift_p3(k):
    ph = P3.copy()
    for _ in range(k):
        ph = np.array(SAME.act(SMAP, ph), copy=True)
    return ph


def compose(tag, left, right, expect_set, expect_e):
    cells = set_of(left) + set_of(right)
    if len(cells) != len(set(cells)):
        return None, "overlap"
    site, dist = far_site(cells)
    raw = GROUND + deviation(left, site) + deviation(right, site)
    designed = (chi_vec(left) - chi_vec(GROUND)) + (chi_vec(right) - chi_vec(GROUND))
    p("RELAX construct %s" % tag)
    rec = apply_relax(raw, AP, WP)
    ph = rec["ph"]
    got = set_of(ph)
    ok_rest, gmax, idx, zero = rest_ok(ph)
    set_ok = got == expect_set and bool(np.array_equal(chi_vec(ph) - chi_vec(GROUND), designed))
    e_str = e12s(ph)
    e_ok = True if expect_e is None else e_str == expect_e
    p("  %s steps %d E %s set %s rest %s g %.3e idx %s zero %s far %d dist %d" % (
        tag, rec["steps"], e_str, got, ok_rest, gmax, idx, zero, site, dist))
    p("  chi %s" % signed(ph))
    if not (ok_rest and set_ok and e_ok and rec["ok"] and not rec["chi_fail"]):
        return None, "rest %s set %s E %s chi_fail %s" % (ok_rest, set_ok, e_str, rec["chi_fail"])
    return ph, None


def check_settings():
    a = 0.60
    Ao, wo = setting_build(a, "open")
    Ac, wc = setting_build(a, "close")
    Apk, wpk = setting_build(a, "park")
    Ae, we = setting_erase(a, "erase_open")
    Aec, wec = setting_erase(a, "erase_close")
    if float(np.max(np.abs(Apk - A0))) > 1e-12 or float(np.max(np.abs(wpk - 1))) > 1e-12:
        stop("park setting")
    for x, b in enumerate(WIRE):
        tilt = a * b_of(x)
        if abs(float(Ao[b] - A0[b]) - tilt) > 1e-12 or abs(float(wo[b])) > 1e-12:
            stop("build open x %d" % x)
        if abs(float(Ac[b] - A0[b]) - tilt) > 1e-12 or abs(float(wc[b]) - 1) > 1e-12:
            stop("build close x %d" % x)
        if abs(float(Ae[b] - A0[b]) + tilt) > 1e-12 or abs(float(we[b]) - 0.5) > 1e-12:
            stop("erase open x %d" % x)
        if abs(float(Aec[b] - A0[b]) + tilt) > 1e-12 or abs(float(wec[b]) - 1) > 1e-12:
            stop("erase close x %d" % x)
    off = [i for i in range(D.NB) if i not in WIRE]
    if float(np.max(np.abs(Ao[off] - A0[off]))) > 1e-12 or float(np.max(np.abs(wo[off] - 1))) > 1e-12:
        stop("build open off wire")
    p("SETTINGS PASS build w_open 0 erase w_e 0.5")


def maps_of_drive(a):
    hit = []
    for i, g in enumerate(MAPS["kept"]):
        ok = True
        for kind in ("open", "close", "park"):
            if not setting_kept(g, *setting_build(a, kind)):
                ok = False
                break
        if ok:
            hit.append(i)
    return hit


def check_drive_maps():
    base = None
    for a in TILTS:
        hit = maps_of_drive(a)
        keys = [map_key(i) for i in hit]
        parts = sorted(set(k[0] for k in keys))
        p("MAPS a=%s n=%d parts=%s" % (A_TOK[a], len(keys), parts))
        if base is None:
            base = keys
        if keys != base or len(keys) != 48 or parts != ["e", "mx", "my", "r180"]:
            stop("drive maps a=%s n=%d parts=%s" % (A_TOK[a], len(keys), parts))
    p("MAPS PASS 48 e mx my r180")


def print_wind():
    _ = D.dset(GROUND, A0)
    for x in range(12):
        b = 2 * x
        v = D.wind(b, 1)
        cells = [(int(i), int(v[i])) for i in range(D.NF) if v[i] != 0]
        p("WIND b=%d %s %s" % (b, D.bond_name(b), cells))


def polish(ph, tag, e_expect, set_expect):
    p("RELAX polish %s" % tag)
    rec = apply_relax(ph, AP, WP)
    out = rec["ph"]
    if set_of(out) != set_expect or e12s(out) != e_expect or signed(out) != signed(ph):
        stop("polish %s E %s set %s" % (tag, e12s(out), set_of(out)))
    ok, gmax, idx, zero = rest_ok(out)
    p("  polish %s steps %d E %s rest %s g %.3e idx %s zero %s" % (
        tag, rec["steps"], e12s(out), ok, gmax, idx, zero))
    if not ok:
        stop("polish %s not a rest" % tag)
    return out


def run_phases(ph0, a, kinds, setter, tag):
    ph = np.array(ph0, copy=True)
    chi0 = chi_vec(ph0)
    labels = []
    phases = {}
    snaps = {}
    unclassified = False
    chi_bad = False
    multi_any = False
    for kind in kinds:
        A, w = setter(a, kind)
        p("RELAX %s a=%s %s" % (tag, A_TOK[a], kind))
        rec = apply_relax(ph, A, w)
        ph = rec["ph"]
        new = [(b, k, kind) for b, k in rec["labels"]]
        labels.extend(new)
        if rec["multi"]:
            multi_any = True
            p("  MULTI %s %s %s" % (tag, A_TOK[a], fmt_lab(new)))
        if (not rec["ok"]) or (rec["index"] is not None and rec["index"] >= 1) or (
                rec["zero"] is not None and rec["zero"] >= 2):
            unclassified = True
        if rec["chi_fail"]:
            chi_bad = True
        total = wind_sum([(b, k) for b, k, _phs in labels])
        sum_ok = bool(np.array_equal(total, chi_vec(ph) - chi0)) and not chi_bad
        chi_sum = int(chi_vec(ph).sum())
        if not sum_ok or chi_sum != 0:
            chi_bad = True
        phases[kind] = {
            "steps": rec["steps"],
            "labels": [{"bond": D.bond_name(b), "k": int(k), "phase": kind} for b, k, _k in new],
            "sum_ok": bool(sum_ok and chi_sum == 0),
            "index": rec["index"],
            "zero": rec["zero"],
            "ok": rec["ok"],
            "multi": rec["multi"],
        }
        snaps[kind] = ph.copy()
        p("  %s %s steps %d E %s set %s sum %s idx %s zero %s" % (
            tag, kind, rec["steps"], e12s(ph), set_of(ph), phases[kind]["sum_ok"],
            rec["index"], rec["zero"]))
        p("    labels %s" % fmt_lab(new))
    return {
        "ph": snaps,
        "labels": labels,
        "phases": phases,
        "unclassified": unclassified,
        "chi_bad": chi_bad,
        "multi": multi_any,
        "final": ph,
    }


def category_of(ph0, got):
    if got["unclassified"]:
        return "Unclassified"
    ph = got["final"]
    same_set = set_of(ph) == set_of(ph0)
    same_e = abs(e12(ph) - e12(ph0)) < 1e-9
    same_ang = angle_gap(ph, ph0) <= 1e-4
    if same_set and same_e and same_ang:
        return "Unchanged"
    return "Changed"


def mirror_check(tag, a, own, snaps):
    worst = 0.0
    for kind, ph in snaps.items():
        gaps = all_gaps(ph)
        bad = []
        for i in own:
            gap = float(gaps[i])
            if gap > worst:
                worst = gap
            if gap > 1e-4:
                bad.append((map_key(i), gap))
        p("  MIRROR %s a=%s %s n=%d worst %.3e" % (tag, A_TOK[a], kind, len(own), float(gaps[own].max()) if own else 0.0))
        if bad:
            LETTER2.append("%s a=%s %s mirror %s" % (tag, A_TOK[a], kind, bad[:8]))
            p("  MIRROR FAIL %s a=%s %s %s" % (tag, A_TOK[a], kind, bad[:8]))
    return worst


def q_match(p_ph, q_ph):
    img = np.array(SAME.act(QMAP, p_ph), copy=True)
    gap = angle_gap(img, q_ph)
    de = abs(e12(p_ph) - e12(q_ph))
    chi_ok = signed(img) == signed(q_ph)
    ok = bool(gap <= 1e-4 and de < 1e-9 and chi_ok)
    return gap, de, chi_ok, ok


def require_anchor(tag, labels, e_str, expect_lab, expect_e, expect_set, got_set):
    got_lab = pair_names(labels)
    exp = sorted(expect_lab)
    if got_lab != exp or e_str != expect_e or (expect_set is not None and got_set != expect_set):
        stop("%s labels %s E %s set %s" % (tag, got_lab, e_str, got_set))
    p("ANCHOR PASS %s" % tag)


def row_record(arm, a, ph0, got, cat, mirror_worst):
    rec = {
        "arm": arm,
        "a": A_TOK[a],
        "category": cat,
        "E12": e12s(got["final"]),
        "start_E12": e12s(ph0),
        "set": set_of(got["final"]),
        "start_set": set_of(ph0),
        "chi": signed(got["final"]),
        "labels": [{"bond": D.bond_name(b), "k": int(k), "phase": phase} for b, k, phase in got["labels"]],
        "multi": got["multi"],
        "chi_bad": got["chi_bad"],
        "unclassified": got["unclassified"],
        "mirror_worst": mirror_worst,
        "steps": {k: v["steps"] for k, v in got["phases"].items()},
        "dE": abs(e12(got["final"]) - e12(ph0)),
        "angle": angle_gap(got["final"], ph0),
    }
    ROWS.append(rec)
    p("ROW %s a=%s %s E %s set %s labels %s" % (
        arm, A_TOK[a], cat, rec["E12"], rec["set"], fmt_lab(got["labels"])))
    return rec


def score():
    by = {(r["arm"], r["a"]): r for r in ROWS}

    def have(arm):
        return arm not in LOST

    e_rows = []
    for a in TILTS:
        e_rows.append(("4-run", A_TOK[a], "unchanged"))
        e_rows.append(("P3+P3", A_TOK[a], "unchanged"))
        e_rows.append(("g=1", A_TOK[a], "even-walls"))
    o_rows = [("g=1", "0.20", "odd-0.20"), ("g=1", "0.60", "odd-0.60")]
    e_hits = 0
    o_hits = 0
    e_miss_arms = []
    for arm, a, kind in e_rows:
        key = (arm, a)
        if not have(arm) or key not in by:
            p("SCORE E %s a=%s EXCLUDED" % (arm, a))
            continue
        r = by[key]
        labels = r["labels"]
        if r["category"] == "Unclassified" or r["chi_bad"]:
            p("SCORE E %s a=%s EXCLUDED %s labels %s landing %s" % (
                arm, a, r["category"], labels, r["set"]))
            continue
        if kind == "unchanged":
            hit = r["category"] == "Unchanged"
        else:
            hit = not any(item["bond"] in EVEN_WALLS for item in labels)
        e_hits += int(hit)
        if not hit:
            e_miss_arms.append(arm)
        word = "HIT" if hit else "MISS"
        p("SCORE E %s a=%s %s %s labels %s landing %s E %s" % (
            arm, a, word, r["category"], labels, r["set"], r["E12"]))
    for arm, a, kind in o_rows:
        key = (arm, a)
        if not have(arm) or key not in by:
            p("SCORE O %s a=%s EXCLUDED" % (arm, a))
            continue
        r = by[key]
        labels = r["labels"]
        if r["category"] == "Unclassified" or r["chi_bad"]:
            p("SCORE O %s a=%s EXCLUDED %s labels %s landing %s" % (
                arm, a, r["category"], labels, r["set"]))
            continue
        if kind == "odd-0.20":
            hit = any(item["bond"] in ("H(0,0)", "H(11,0)") for item in labels)
        else:
            hit = any(item["bond"] == "H(11,0)" and item["k"] == -1 for item in labels) and r["set"] == SIX_SET
        o_hits += int(hit)
        word = "HIT" if hit else "MISS"
        p("SCORE O %s a=%s %s %s labels %s landing %s E %s" % (
            arm, a, word, r["category"], labels, r["set"], r["E12"]))
    e_hold = e_hits == 12
    o_hold = o_hits == 2
    p("RULE E hits %d hold %s" % (e_hits, e_hold))
    p("RULE O hits %d hold %s" % (o_hits, o_hold))
    if e_hold:
        p("ANSWER E holds")
    only_four = bool(e_miss_arms) and set(e_miss_arms) == {"4-run"}
    if (not e_hold) and any(arm in ("P3+P3", "g=1") for arm in e_miss_arms):
        p("ANSWER E misses on P3+P3 or g=1")
    if only_four:
        p("ANSWER E misses only on the 4-run")
    if not o_hold:
        p("ANSWER O misses")
    if e_hold and o_hold:
        p("LETTER3 HOLD")
    else:
        p("LETTER3 MISS")


def main():
    global D, SAME, A0, AP, WP, WIRE, MAPS, GROUND, X0, P3, SMAP, QMAP
    hb = open(PRED, "rb").read()
    pred_h = hashlib.sha256(hb).hexdigest()
    if pred_h != PRED_HASH or hb.count(13) != 0:
        stop("prediction hash %s" % pred_h)
    p("PREDICTION %s" % pred_h)
    p("PREDICTION bytes %d CR %d LF %d" % (len(hb), hb.count(13), hb.count(10)))
    script_h = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
    p("SCRIPT %s" % script_h)
    py = sys.version.split()[0]
    p("Python %s numpy %s" % (py, np.__version__))
    if py != "3.12.10" or np.__version__ != "2.5.3":
        stop("versions %s %s" % (py, np.__version__))
    for path, expect in EXPECT_FILES.items():
        got = sha_file(path)
        p("FILE %s %s" % (os.path.basename(path), got))
        if got != expect:
            stop("file hash %s %s" % (path, got))
    os.chdir(DL)
    card_path = os.path.join(DL, "drawing_card_v2.py")
    same_path = os.path.join(DL, "SAME.py")
    card = types.ModuleType("drawing_card_v2")
    card.__file__ = card_path
    card.__name__ = "drawing_card_v2"
    sys.modules["drawing_card_v2"] = card
    exec(compile(open(card_path, encoding="utf-8").read(), card_path, "exec"), card.__dict__)
    D = card
    same = types.ModuleType("SAME")
    same.__file__ = same_path
    same.__name__ = "SAME"
    sys.modules["SAME"] = same
    exec(compile(open(same_path, encoding="utf-8").read(), same_path, "exec"), same.__dict__)
    SAME = same
    A0 = D.A0
    AP, WP = D.setting("parked")
    WIRE = [D.H_(x, 0) for x in range(12)]
    results = D.selftest(DL)
    fails = [n for n, r in results if r != "PASS"]
    p("CARD self-test FAIL %d SKIP %d" % (
        sum(1 for _n, r in results if r == "FAIL"),
        sum(1 for _n, r in results if r == "SKIP")))
    if any(r != "PASS" for _n, r in results):
        stop("card self-test %s" % fails[:8])
    install_counters()
    load_copies()
    MAPS = SAME.maps()
    n_kept = len(MAPS["kept"])
    n_rej = len(MAPS["rejected"])
    p("SAME kept %d rejected %d" % (n_kept, n_rej))
    if n_kept != 2304 or n_rej != 0:
        stop("SAME kept %d rejected %d" % (n_kept, n_rej))
    SMAP = find_map("e", 11, 0, -1)
    QMAP = find_map("mx", 7, 0, -1)
    check_settings()
    check_drive_maps()
    GROUND = np.load(os.path.join(DL, "GROUND_chiralA_H05.npy"))
    X0 = np.load(os.path.join(DL, "PARKED_2x2.npy"))
    P3 = np.load(os.path.join(DL, "PARKED_3x2_t060.npy"))
    bufs = {
        "GROUND": hashlib.sha256(np.ascontiguousarray(GROUND, dtype=np.float64).tobytes()).hexdigest(),
        "X0": hashlib.sha256(np.ascontiguousarray(X0, dtype=np.float64).tobytes()).hexdigest(),
        "P3": hashlib.sha256(np.ascontiguousarray(P3, dtype=np.float64).tobytes()).hexdigest(),
    }
    for nm, got in bufs.items():
        p("BUFFER %s %s" % (nm, got))
        if got != BUFFERS[nm]:
            stop("buffer %s %s" % (nm, got))
    print_wind()
    p("A0 before steps chi %d bad %d dset %d bad %d raw %d bad %d" % (
        SEEN["chi"], SEEN["chi_bad"], SEEN["dset"], SEEN["dset_bad"], SEEN["raw"], SEEN["raw_bad"]))

    g2, err = compose("pair-g2", X0, shift_p3(7), G2_SET, "-196.579060622518")
    if g2 is None:
        stop("pair-g2 %s" % err)
    g3, err = compose("pair-g3", X0, shift_p3(6), G3_SET, "-196.469385646103")
    if g3 is None:
        stop("pair-g3 %s" % err)
    g1, err = compose("pair-g1", X0, shift_p3(8), G1_SET, "-196.385057326035")
    if g1 is None:
        LOST.append("g=1")
        p("CONSTRUCTION FAIL g=1 %s" % err)
        g1 = None
    p3p3, err = compose("P3+P3", P3, shift_p3(7), P3P3_SET, None)
    if p3p3 is None:
        LOST.append("P3+P3")
        p("CONSTRUCTION FAIL P3+P3 %s" % err)
        p3p3 = None
    else:
        p("CONSTRUCTION P3+P3 E %s" % e12s(p3p3))

    GROUND = polish(GROUND, "ground", "-203.646752981719", [])
    X0 = polish(X0, "X0", "-200.455783854094", [9, 10, 141, 142])
    P3 = polish(P3, "P3", "-199.673205267194", [8, 9, 10, 140, 141, 142])

    built = run_phases(P3, 0.60, ("open", "close", "park"), setting_build, "anchor-i")
    require_anchor(
        "(i)", built["labels"], e12s(built["final"]),
        [("H(7,0)", -1), ("H(11,0)", -1)],
        "-198.342657798532", FIVE_SET, set_of(built["final"]))
    five = built["final"]
    ok5, gmax, idx, zero = rest_ok(five)
    if not ok5 or set_of(five) != FIVE_SET:
        LOST.append("5-run")
        p("CONSTRUCTION FAIL 5-run rest %s g %.3e idx %s zero %s set %s" % (
            ok5, gmax, idx, zero, set_of(five)))
        five = None
    else:
        p("CONSTRUCTION 5-run E %s rest %s idx %s zero %s" % (e12s(five), ok5, idx, zero))

    built2 = run_phases(g2, 0.60, ("open", "close", "park"), setting_build, "anchor-ii")
    require_anchor(
        "(ii)", built2["labels"], e12s(built2["final"]),
        [("H(4,0)", 1)], "-195.997086431786", None, set_of(built2["final"]))
    built3 = run_phases(g3, 0.20, ("open", "close", "park"), setting_build, "anchor-iii")
    require_anchor(
        "(iii)", built3["labels"], e12s(built3["final"]),
        [("H(2,0)", -1)], "-197.289888617669", None, set_of(built3["final"]))

    four = None
    if g3 is not None:
        ph = g3.copy()
        half_labels = {}
        half_ph = {}
        bad_c = False
        for half, kinds, setter in (
            ("build", ("open", "close", "park"), setting_build),
            ("erase", ("erase_open", "erase_close", "park"), setting_erase),
        ):
            got = run_phases(ph, 0.55, kinds, setter, "4-run-%s" % half)
            ph = got["final"]
            half_labels[half] = got["labels"]
            half_ph[half] = ph
            bad_c = bad_c or got["chi_bad"] or got["unclassified"]
        build_ok = (
            pair_names(half_labels["build"]) == [("H(1,0)", -1)]
            and e12s(half_ph["build"]) == "-195.997086431786")
        erase_ok = (
            pair_names(half_labels["erase"]) == sorted([("H(9,0)", 1), ("H(10,0)", -1)])
            and set_of(half_ph["erase"]) == FOUR_SET
            and e12s(half_ph["erase"]) == "-199.080477165937")
        ok4, gmax, idx, zero = rest_ok(half_ph["erase"])
        p("CONSTRUCTION 4-run build_ok %s erase_ok %s rest %s E %s set %s" % (
            build_ok, erase_ok, ok4, e12s(half_ph["erase"]), set_of(half_ph["erase"])))
        if build_ok and erase_ok and ok4 and not bad_c:
            four = half_ph["erase"]
        else:
            LOST.append("4-run")
            p("CONSTRUCTION FAIL 4-run")
    if g1 is not None:
        q = np.array(SAME.act(QMAP, g1), copy=True)
        gap, de, chi_ok, okq = q_match(g1, q)
        p("CONSTRUCTION Q gap %.3e dE %.3e chi %s E %s set %s" % (
            gap, de, chi_ok, e12s(q), set_of(q)))
        if not okq:
            LOST.append("Q")
            p("CONSTRUCTION FAIL Q")
            q = None
    else:
        q = None
    if len(LOST) > 1:
        stop("lost arms %s" % LOST)
    p("A0 end of letter 0 chi %d bad %d dset %d bad %d raw %d bad %d" % (
        SEEN["chi"], SEEN["chi_bad"], SEEN["dset"], SEEN["dset_bad"], SEEN["raw"], SEEN["raw_bad"]))
    if any(SEEN[k] for k in ("chi_bad", "dset_bad", "raw_bad")):
        stop("A0 bad calls %s" % SEEN)
    p("LETTER0 HOLD")

    starts = {"4-run": four, "P3+P3": p3p3, "g=1": g1, "Q": q, "5-run": five}
    own = {}
    for arm in ("4-run", "P3+P3", "5-run"):
        if starts[arm] is None:
            continue
        ids = stabiliser_ids(starts[arm])
        own[arm] = ids
        keys = [map_key(i) for i in ids if map_key(i) != ("e", 0, 0, 1)]
        p("OWN %s n=%d non-identity %s" % (arm, len(ids), keys))
    order = ["4-run", "P3+P3", "g=1", "Q", "5-run"]
    saved = {}
    for a in TILTS:
        saved[a] = {}
        for arm in order:
            ph0 = starts[arm]
            if ph0 is None:
                p("SKIP %s a=%s" % (arm, A_TOK[a]))
                continue
            got = run_phases(ph0, a, ("open", "close", "park"), setting_build, arm)
            cat = category_of(ph0, got)
            worst = None
            if arm in own:
                worst = mirror_check(arm, a, own[arm], got["ph"])
            if got["chi_bad"]:
                LETTER2.append("%s a=%s chi-sum" % (arm, A_TOK[a]))
                p("CHI-SUM FAIL %s a=%s" % (arm, A_TOK[a]))
            saved[a][arm] = got
            row_record(arm, a, ph0, got, cat, worst)
        if "g=1" in saved[a] and "Q" in saved[a]:
            for kind in ("open", "close", "park"):
                gap, de, chi_ok, okq = q_match(saved[a]["g=1"]["ph"][kind], saved[a]["Q"]["ph"][kind])
                p("QMATCH a=%s %s gap %.3e dE %.3e chi %s ok %s" % (
                    A_TOK[a], kind, gap, de, chi_ok, okq))
                if not okq:
                    LETTER2.append("Q a=%s %s gap %.3e dE %.3e" % (A_TOK[a], kind, gap, de))
        for arm in saved[a]:
            del saved[a][arm]["ph"]
    p("LETTER1 HOLD")
    if "g=1" not in LOST and "Q" in LOST:
        LETTER2.append("Q arm missing")
    if LETTER2 or any(SEEN[k] for k in ("chi_bad", "dset_bad", "raw_bad")):
        p("LETTER2 FAIL %s" % LETTER2)
        p("A0 calls chi %d bad %d dset %d bad %d raw %d bad %d" % (
            SEEN["chi"], SEEN["chi_bad"], SEEN["dset"], SEEN["dset_bad"], SEEN["raw"], SEEN["raw_bad"]))
        p("FAILED")
        dump()
        return
    p("LETTER2 HOLD")
    score()
    p("A0 calls chi %d bad %d dset %d bad %d raw %d bad %d" % (
        SEEN["chi"], SEEN["chi_bad"], SEEN["dset"], SEEN["dset_bad"], SEEN["raw"], SEEN["raw_bad"]))
    p("WALL %.3f" % (time.time() - T0))
    dump()
    p("DONE")


# COPY relax
def relax(D, ph, A, W, A0):
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 288-329
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    # DECLARED CHANGE (a): D.chi and D.raw use A0. D.grad uses A, W.
    """run_parkedB2.py lines 155-171 with the site-0 freeze, the single allowed wind,
    the refusal of chi changes and the step-halving deleted. Chi changes are logged."""
    ph = ph.copy()
    c0 = D.chi(ph, A0)
    al = 0.025
    acc = 0
    events = []
    max_raw = 0.0
    max_dw = 0.0
    for _ in range(4000000):
        g = D.grad(ph, A, W)
        if np.abs(g).max() < 1e-9:
            return ph, acc, True, events, max_raw, max_dw
        raw0 = D.raw(ph, A0)
        w0 = D.wrap(raw0)
        q = ph - al * g
        raw1 = D.raw(q, A0)
        draw = np.abs(raw1 - raw0)
        step_raw = float(draw.max())
        if step_raw > max_raw:
            max_raw = step_raw
        w1 = D.wrap(raw1)
        dw = w1 - w0
        step_dw = float(np.abs(dw).max())
        if step_dw > max_dw:
            max_dw = step_dw
        cq = D.chi(q, A0)
        dchi = cq - c0
        if (not np.array_equal(cq, c0)) or step_dw > np.pi:
            bonds = np.nonzero(np.abs(dw) > np.pi)[0]
            events.append({
                'dchi': dchi.copy(),
                'bonds_pi': [(int(b), float(dw[b])) for b in bonds],
                'pre': ph.copy(),
                'post': q.copy(),
            })
            c0 = cq
        ph = q
        acc += 1
        al = 0.025
    return ph, acc, False, events, max_raw, max_dw
# END relax

# COPY label_step
def label_step(D, bonds, dchi):
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 331-345
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    if len(bonds) == 0:
        return [] if not np.any(dchi) else None
    if len(bonds) > 8:
        return None
    found = []
    for ks in itertools.product((+1, -1), repeat=len(bonds)):
        s = np.zeros(D.NF, dtype=int)
        for b, k in zip(bonds, ks):
            s += D.wind(b, k)
        if np.array_equal(s, dchi):
            found.append(list(zip(bonds, ks)))
    if len(found) == 1:
        return found[0]
    return None
# END label_step

# COPY classify
def classify(D, events, max_raw):
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 347-363
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    thr = 2 * np.pi - max_raw
    crossings = []
    chi_fail = False
    cut_ok = max_raw < np.pi
    for evn in events:
        bonds = [b for b, dw in evn['bonds_pi'] if abs(dw) >= thr]
        labels = label_step(D, bonds, evn['dchi']) if cut_ok else None
        if labels is None:
            chi_fail = True
            crossings.append({'fail': True, 'bonds': bonds, 'pre': evn['pre'], 'post': evn['post']})
        else:
            for b, k in labels:
                crossings.append({'fail': False, 'bond': int(b), 'k': int(k), 'pre': evn['pre'], 'post': evn['post']})
            if len(labels) == 0 and np.any(evn['dchi']):
                chi_fail = True
    return crossings, chi_fail, thr, cut_ok

# END classify


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        import traceback
        p(traceback.format_exc())
        raise
