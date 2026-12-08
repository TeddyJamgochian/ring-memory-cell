"""run_split_write.py -- PREDICTION_split_write.md

New code, listed in this header:
- the row Settings, anisotropic and the isotropic control
- the scaled draws and their clip count
- the shift and the multi-bit starts N and NX
- the turn in both senses, and the knob run at 0.2
- the nine arms and their classes
- the flank-size rule
- g and the per-junction numbers
- the side of each loss
- the return test
- H's site-turn test
- the batch means and the score

Reused where the rule is the same: the shift, the turn and the knob schedule
from CW_ANCHORS_3.py; the side-of-a-loss rule from CW_SIDE_RULE_CHECK.py; the
return comparison from CW_RETURN_CHECK.py. Those files are not imported.

Run machinery, not physics: os, sys, subprocess, datetime, time, traceback,
inspect. Imports: numpy, hashlib, math, and SHAPE_LIB after its file hash
is checked. SciPy is not imported. No other project file is imported.

NOTE, fixed before the first relaxation. The eleven priors in the prompt are
Tom's A to K. Elsa's block scores the same eleven again. The flank distance
uses an exact integer comparison. A draw whose start fails is still run and
is left out of the score. W has a return partner on the clean rows only.
EC has no partner.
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

os.environ.setdefault("TORCHDYNAMO_DISABLE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("PYTHONUTF8", "1")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LETTER = "PREDICTION_split_write.md"
PROMPT = "FOR_GROK_split_write.md"
OUTCOME = "OUTCOME_split_write.md"
SESSION = "SESSION_split_write.md"
EXPECT_LETTER = "77aba00c1aa10373554a1a41616b660b7d8ba9b4a6a7de92c68483a89c3654bb"
EXPECT_PROMPT = "8424b6f4b617ae4ed6008a77681b19f7b50b6c1a6670d8c3bb420ae79bdc1ae9"
FILES = {
    "drawing_card_v2.py": "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    "SHAPE_LIB.py": "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75",
    "SHAPE_LIB_CHECK.py": "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77",
    "CRITERIA_plain_ffxy.md": "8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828",
    "PREDICTION_uniform_array_v2.md": "78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9",
    "PREDICTION_row_erase.md": "77ebbf97b50ae086e360de77311aaaa454cab372a51d329c67c548b865b70d42",
    "OUTCOME_row_erase.md": "f889fe4174c7905671fb6fccd8199249a4a4efa04181f9f3bbeb2b3b7f9b85d3",
    "CW_ANCHORS_3.py": "69d5840e5c910b9bd93a1cb40b9f63db527a5656ec7fe00775c2393282835828",
    "CW_ANCHORS_3.out": "36a566b3f7dbdb7b5521a32b028b80370d32985db01c12622e3571f2abc0f8d9",
    "CW_ANCHORS.py": "395fe420b55d52ad92c1b9e150e5dec9110670a921f68b14f488e41878dbfe0b",
    "CW_ANCHORS.out": "3ec60ea87783db46e8ab3d9cd829007afa9fa4c660ef392ee5c2c5b4d304ee89",
    "CW_ANCHORS_2.py": "95b3b27104922276e25b7c4b86c342d73523f4f731f2a455a909092317e4cd44",
    "CW_ANCHORS_2.out": "379695a490fa94b769bac9680f6a1ab200f11bfea6dcb607d91db09d6be9e2bb",
    "CW_WINDOW_SCAN.py": "f4addcfc670a76755a4c329e87e84c1ffe6a2c8a43abc0a708c6c30147ae8bfd",
    "CW_WINDOW_SCAN.out": "7eee519cc722545c33903ae3aa8f5960a880c5728a110e6f9bf8f528b5cb8475",
    "CW_SIDES_CHECK.py": "6a552bace62ca40888475bb350c7d266a2a6e50323a3d49fa243a7baaccc4ba1",
    "CW_SIDES_CHECK.out": "862bf42d260921892398ff77439c44ef4bd066568079862b59deab4ffdd9a1d8",
    "CW_CYCLE_CHECK.py": "26cccd9a68bbb3d82da5dcb0145ad9835757904da54c35844ef3a4ad346ad2c1",
    "CW_CYCLE_CHECK.out": "cc29586b703c9727414df2ce52ba1a089c242c6463e9aadc04286d6132a76fcc",
    "CW_SIDE_RULE_CHECK.py": "68c3be1d04f667b19ea391d4a54159a0d9461940d273a757ad9f0e874af75762",
    "CW_SIDE_RULE_CHECK.out": "768d0604d730fc8b959267702cd45abb297b4b7fb535a42a7e26f5b769623996",
    "CW_RETURN_CHECK.py": "e94edcd33fa3ab2f419428f7e24d245f78a968a27b408f28c42320e8252868db",
    "CW_RETURN_CHECK.out": "010ddbed119bc3768210288d5e08f575a6669eb9a40381bed5cf621d87692af7",
    "CW_CROSSINGS_CHECK.py": "ca2dddd95deb8a7201ba2ef1ecf23e0bbce3adaf5de0f1e16b359989a90f0532",
    "CW_CROSSINGS_CHECK.out": "47844c28b25184b5ad38f5be743d1dd4c7da1b75b140d0ab240da8ffc8872aa0",
    "SPLIT_PUMP_PROBE.out": "5c4bc904b1ab660e646f277a16ff35850886caee0582c1b82c67df5d67d69742",
    "ANISO_SPLIT_PROBE.out": "b5ef91e75175adecc57330f64c95b22b202a568bcd5be9c9045c1012b6cbfc04",
    "ANISO_FINE_PROBE.out": "2634cc861838446b13d8d1b2c58e94eba396c37475c5868325479b6ff994be9d",
    "ANISO_ERASE_CHECK.out": "9fc370f6c2f60104369e3a25b2e1bd7a3242e052c744030e94d09de5d637a198",
    "PUMP_INHIBIT_PROBE.out": "45ff219ee6c07da6a0cb9834b1e2ed406d1f997b7665efa937c83366f8c46aab",
    "CW_EXPLORE.out": "a1f8d542173eedd798295a3cd464f6d2eb020b89d69af761d9de767664d84078",
    "GROUND_chiralA_H05.npy": "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    "PARKED_3x2_t060.npy": "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d",
}
BUFFERS = {
    "GROUND_chiralA_H05.npy": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "PARKED_3x2_t060.npy": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
NB = 288
NS = 144
N = 12
TOL = 1e-9
G_TARGET = 1.6064915440790137
SIZES = (0.05, 0.1, 0.25, 0.5, 1.0)
MAIN_R = 0.795
FLANK_R = (0.785, 0.805)
WRITE = ("W", "WN", "RW", "R", "C")
ERASE = ("ER", "EC")
KNOB_ARMS = ("KN", "KG")
ALL_ARMS = WRITE + ERASE + KNOB_ARMS
LEFT = [2, 10, 18]
RIGHT = [20, 116, 212]
ROWH = [2 * x for x in range(12)]
NEIGH = ((2, 0), (6, 0), (10, 4), (10, 8))
CELLS = ((2, 0), (6, 0), (10, 0), (10, 4), (10, 8))
ROW_CELLS = ((2, 0), (6, 0))
COL_CELLS = ((10, 4), (10, 8))
TURNED = (2, 10, 18, 20, 116, 212)
VERTS = (21, 285, 5, 269, 13, 277, 117, 93, 213, 189)
SITE_BONDS = (18, 20, 21, 285, 2, 4, 5, 269, 10, 12, 13, 277, 114, 116, 117, 93, 210, 212, 213, 189)
CELL_BONDS = {
    (10, 0): (18, 20, 21, 285),
    (2, 0): (2, 4, 5, 269),
    (6, 0): (10, 12, 13, 277),
    (10, 4): (114, 116, 117, 93),
    (10, 8): (210, 212, 213, 189),
}
BOND_TABLE = (
    (18, "H(9,0)", 9, 10), (20, "H(10,0)", 10, 11), (21, "V(10,0)", 10, 22), (285, "V(10,11)", 142, 10),
    (2, "H(1,0)", 1, 2), (4, "H(2,0)", 2, 3), (5, "V(2,0)", 2, 14), (269, "V(2,11)", 134, 2),
    (10, "H(5,0)", 5, 6), (12, "H(6,0)", 6, 7), (13, "V(6,0)", 6, 18), (277, "V(6,11)", 138, 6),
    (114, "H(9,4)", 57, 58), (116, "H(10,4)", 58, 59), (117, "V(10,4)", 58, 70), (93, "V(10,3)", 46, 58),
    (210, "H(9,8)", 105, 106), (212, "H(10,8)", 106, 107), (213, "V(10,8)", 106, 118), (189, "V(10,7)", 94, 106),
)
P3_L = (8, 9, 10, 140, 141, 142)
SEL_L = (9, 10, 141, 142)
N_L = (1, 2, 5, 6, 45, 46, 57, 58, 93, 94, 105, 106, 133, 134, 137, 138)
NX_L = tuple(sorted(N_L + SEL_L))
COL_L = (45, 46, 57, 58, 93, 94, 105, 106)
ROW_L = (1, 2, 5, 6, 133, 134, 137, 138)
SIDE_L = (1, 2, 9, 10, 45, 46, 57, 58, 93, 94, 105, 106, 133, 134, 141, 142)
SEL = frozenset(SEL_L)
NSET = frozenset(N_L)
NXSET = frozenset(NX_L)
COL = frozenset(COL_L)
ROWF = frozenset(ROW_L)
PASS_OF = {"W": SEL, "WN": NXSET, "RW": NXSET, "R": NSET, "C": NSET, "ER": COL, "EC": ROWF, "KN": COL, "KG": frozenset()}
PASS_LIST = {"W": SEL_L, "WN": NX_L, "RW": NX_L, "R": N_L, "C": N_L, "ER": COL_L, "EC": ROW_L, "KN": COL_L, "KG": ()}
NET_W = ((18, -1), (20, 1))
NET_RW = ((18, -1), (20, 1), (21, 1), (285, -1))
NET_ER = ((2, 1), (4, -1), (10, 1), (12, -1))
NET_EC = ((114, 1), (116, -1), (210, 1), (212, -1))
NET_KN = ((2, 1), (4, -1), (10, 1), (12, -1), (18, 1), (20, -1))
MARKS = {"A": True, "B": False, "C": False, "D": False, "E": True, "F": False, "G": True, "H": True, "I": True, "J": True, "K": True}
RUNGS = [k / 10 for k in range(1, 63)] + [2 * math.pi]
KNOB_LAMS = [j / 10 for j in range(9, 1, -1)] + [j / 10 for j in range(3, 10)]
TH = np.linspace(0.0, math.pi, 400001)
T0 = time.time()
SESS = None
HASH = None
L = None
IN_FINISH = False
G_CACHE = {}
STATE = {
    "stop": None, "library": None, "runs": 0, "verdict": None, "replay_ok": True,
    "replay_notes": [], "cross_diff": [], "g094": None, "seed0": None, "seed29": None,
    "xi0": None, "eta0": None, "clips": {}, "clean": [], "main": {}, "flank": {},
    "flank_index": None, "score": None, "noise": [],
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


def g_of(tau):
    key = float(tau)
    got = G_CACHE.get(key)
    if got is None:
        got = float(np.max(np.sin(TH) / np.sqrt(1.0 - key * np.sin(TH / 2.0) ** 2)))
        G_CACHE[key] = got
    return got


def rkey(ratio):
    return int(round(float(ratio) * 1000))


def H(x, y):
    return 2 * ((x % N) + N * (y % N))


def V(x, y):
    return H(x, y) + 1


def F(x, y):
    return (x % N) + N * (y % N)


def faces_of_cell(x, y):
    return {F(x - 1, y), F(x, y), F(x - 1, y - 1), F(x, y - 1)}


def local_bname(b):
    x = (b // 2) % N
    y = (b // 2) // N
    kind = "H" if b % 2 == 0 else "V"
    return "%s(%d,%d)" % (kind, x, y)


def card_ends():
    tl = np.empty(NB, dtype=int)
    hd = np.empty(NB, dtype=int)
    for y in range(N):
        for x in range(N):
            b = 2 * (x + N * y)
            tl[b] = F(x, y)
            hd[b] = F(x + 1, y)
            tl[b + 1] = F(x, y)
            hd[b + 1] = F(x, y + 1)
    return tl, hd


def stray_faces(arm, start_faces, end_faces):
    extra = set(end_faces) - set(start_faces)
    if arm in ("W", "WN", "RW"):
        extra -= SEL
    return extra


def classify_arm(arm, start_faces, end_faces, index, zero, capped, usable):
    if capped or (not usable) or index is None or index >= 1 or zero is None or zero >= 2:
        return "Unclassified"
    pass_faces = PASS_OF[arm]
    if (set(start_faces) & pass_faces) - set(end_faces):
        return "Lost"
    if arm in ("W", "WN") and not SEL <= set(end_faces):
        return "Missed"
    if arm in ("ER", "EC", "KN") and (set(start_faces) - pass_faces) & set(end_faces):
        return "Not erased"
    if stray_faces(arm, start_faces, end_faces):
        return "Stray"
    if set(end_faces) == pass_faces and index == 0 and zero == 1:
        return "Pass"
    return "No class"


def choose_flank(counts, ns):
    eligible = [i for i in range(len(SIZES)) if ns[i] > 0]
    if not eligible:
        return None

    def beats(i, j):
        return abs(2 * counts[i] - ns[i]) * ns[j] < abs(2 * counts[j] - ns[j]) * ns[i]

    best = [eligible[0]]
    for i in eligible[1:]:
        if beats(i, best[0]):
            best = [i]
        elif not beats(best[0], i):
            best.append(i)
    half = [i for i in best if counts[i] * 2 >= ns[i]]
    return max(half) if half else min(best)


def loss_sides(start_faces, steps, name_of):
    if not steps:
        return []
    end_faces = steps[-1][2]
    out = []
    for x, y in CELLS:
        fc = faces_of_cell(x, y)
        if not fc <= set(start_faces) or fc <= set(end_faces):
            continue
        hb = [H(x - 1, y), H(x, y)]
        vb = [V(x, y), V(x, y - 1)]
        crossed = set()
        found = None
        for tag, lab, face_s in steps:
            for b in hb + vb:
                if lab[b]:
                    crossed.add(b)
            if not (fc & set(face_s)):
                found = tag
                break
        hv = all(b in crossed for b in hb)
        vv = all(b in crossed for b in vb)
        if found is None:
            side = "other"
        elif vv and not hv:
            side = "vertical"
        elif hv and not vv:
            side = "horizontal"
        else:
            side = "other"
        bonds = [name_of(b) for b in sorted(crossed)]
        out.append({"x": x, "y": y, "side": side, "rung": found, "bonds": bonds, "bond_index": sorted(crossed)})
    return out


def side_text(item):
    bonds = ", ".join(item["bonds"]) if item["bonds"] else "none"
    return "cell (%d,%d) %s, loss rung %s, site bonds crossed by then: %s" % (
        item["x"], item["y"], item["side"], item["rung"], bonds)


def is_site_turn(extra, tl, hd):
    n = [None] * NS
    n[0] = 0
    changed = True
    while changed:
        changed = False
        for b in range(len(extra)):
            t = int(tl[b])
            h = int(hd[b])
            e = int(extra[b])
            if n[t] is not None and n[h] is not None:
                if n[t] - n[h] != e:
                    return False
            elif n[t] is not None:
                n[h] = n[t] - e
                changed = True
            elif n[h] is not None:
                n[t] = n[h] + e
                changed = True
    if any(v is None for v in n):
        return False
    for b in range(len(extra)):
        if n[int(tl[b])] - n[int(hd[b])] != int(extra[b]):
            return False
    return True


def stop(msg):
    STATE["stop"] = msg
    STATE["verdict"] = "INCONCLUSIVE"
    emit("STOP " + msg)
    finish(1)


def require(ok, msg):
    if not ok:
        stop(msg)


def labels_of(labs):
    return tuple((int(b), int(labs[b])) for b in np.flatnonzero(labs))


def lam_of(ev):
    above = ev[ev > TOL]
    return float(above[0]) if above.size else float("nan")


def phase_buf(ph):
    return hashlib.sha256(np.ascontiguousarray(ph).tobytes()).hexdigest()


def chi_step(ph0, ph1, lab):
    d = (L.chi(ph1) - L.chi(ph0)).astype(np.int64)
    pred = np.asarray(lab, dtype=np.int64) @ np.asarray(L.WIND, dtype=np.int64)
    return bool(np.array_equal(d, pred))


def fmt_labels(pairs):
    if not pairs:
        return "none"
    return L.fmt({b: k for b, k in pairs})


def fmt_faces(faces):
    if faces is None:
        return "-"
    return "[" + ", ".join(str(int(x)) for x in faces) + "]"


def do_relax(ph, A, S):
    STATE["runs"] += 1
    try:
        q, lab, _n = L.relax(ph, A, S)
    except RuntimeError as ex:
        if "relax cap" not in str(ex):
            raise
        return None, None, True, False
    return q, lab, False, chi_step(ph, q, lab)


def make_setting(name, J, tau):
    return L.Setting(name, J=np.array(J, dtype=float, copy=True), tau=np.array(tau, dtype=float, copy=True))


def anisotropic(name, ratio, J=None, tau=None):
    if J is None:
        J = np.ones(NB)
    else:
        J = np.array(J, dtype=float, copy=True)
    if tau is None:
        tau = np.full(NB, 0.94)
    else:
        tau = np.array(tau, dtype=float, copy=True)
    J[1::2] *= float(ratio)
    return make_setting(name, J, tau)


def control_setting():
    return make_setting("control", np.ones(NB), np.full(NB, 0.94))


def knob_setting(S, lam):
    J = np.array(S.J, dtype=float, copy=True)
    J[ROWH] *= float(lam)
    return L.Setting("k", J=J, tau=np.array(S.tau, dtype=float, copy=True))


def shift(ph, dx, dy):
    if dx not in (-8, -4, 0) or dy not in (0, 4, 8):
        raise ValueError("shift")
    out = np.empty_like(ph)
    for s in range(NS):
        x, y = s % N, s // N
        out[((x + dx) % N) + N * ((y + dy) % N)] = ph[s]
    return out


def blank_arm(arm, why):
    return {
        "arm": arm, "verdict": "FAIL", "class": "Unclassified", "added": (), "lost": (),
        "stray": (), "end": None, "E": None, "index": None, "zero": None, "l1": None,
        "labels": None, "cross": why, "n_nz": 0, "n_cancel": 0, "buf": None, "ret": None,
        "sides": [], "capped": True, "usable": False, "_ph": None,
    }


def turn_arm(start, S, lefts, rights, sign):
    ph = np.array(start, dtype=float, copy=True)
    net = np.zeros(L.NB, dtype=int)
    events = []
    steps = []
    usable = True
    seen = np.zeros(L.NB, dtype=bool)
    n_nz = 0
    seq = list(RUNGS) + [None]
    for i, t in enumerate(seq):
        A = np.array(L.A0, dtype=float, copy=True)
        if t is None:
            tag = "Return"
        else:
            if len(lefts):
                A[list(lefts)] = L.A0[list(lefts)] - sign * t
            if len(rights):
                A[list(rights)] = L.A0[list(rights)] + sign * t
            tag = "2pi" if i == len(RUNGS) - 1 else "%.1f" % t
        q, lab, capped, ok = do_relax(ph, A, S)
        if capped:
            return None, net, " | ".join(events) or "none", steps, True, False, n_nz, 0
        if not ok:
            usable = False
        net = net + lab
        nz = np.flatnonzero(lab)
        n_nz += int(nz.size)
        seen[nz] = True
        if lab.any():
            events.append("%s: %s" % (tag, L.fmt(L.as_dict(lab))))
        steps.append((tag, lab, tuple(int(f) for f in L.dset(q))))
        ph = q
    n_cancel = int(np.count_nonzero(seen & (net == 0)))
    return ph, net, " | ".join(events) or "none", steps, False, usable, n_nz, n_cancel


def knob_run(start, S):
    ph = np.array(start, dtype=float, copy=True)
    net = np.zeros(L.NB, dtype=int)
    events = []
    steps = []
    usable = True
    seen = np.zeros(L.NB, dtype=bool)
    n_nz = 0
    for lam in list(KNOB_LAMS) + [None]:
        if lam is None:
            Sk = S
            tag = "Return"
        else:
            Sk = knob_setting(S, lam)
            tag = "k%.1f" % lam
        q, lab, capped, ok = do_relax(ph, L.A0, Sk)
        if capped:
            return None, net, " | ".join(events) or "none", steps, True, False, n_nz, 0
        if not ok:
            usable = False
        net = net + lab
        nz = np.flatnonzero(lab)
        n_nz += int(nz.size)
        seen[nz] = True
        if lab.any():
            events.append("%s: %s" % (tag, L.fmt(L.as_dict(lab))))
        steps.append((tag, lab, tuple(int(f) for f in L.dset(q))))
        ph = q
    n_cancel = int(np.count_nonzero(seen & (net == 0)))
    return ph, net, " | ".join(events) or "none", steps, False, usable, n_nz, n_cancel


def finish_arm(arm, start_ph, ph, net, cross, steps, capped, usable, n_nz, n_cancel, S, want_sides):
    if start_ph is None:
        return blank_arm(arm, "start missing")
    start_faces = tuple(int(f) for f in L.dset(start_ph))
    if capped or ph is None:
        rec = blank_arm(arm, cross)
        rec["cross"] = cross
        return rec
    end = tuple(int(f) for f in L.dset(ph))
    i, z, ev = L.index_zero(ph, S)
    i, z = int(i), int(z)
    labels = labels_of(net)
    added = tuple(sorted(set(end) - set(start_faces)))
    lost = tuple(sorted(set(start_faces) - set(end)))
    stray = tuple(sorted(stray_faces(arm, start_faces, end)))
    cls = classify_arm(arm, start_faces, end, i, z, False, usable)
    sides = loss_sides(start_faces, steps, L.bname) if want_sides else []
    return {
        "arm": arm, "verdict": "PASS" if cls == "Pass" else "FAIL", "class": cls,
        "added": added, "lost": lost, "stray": stray, "end": end,
        "E": float(L.energy(ph, L.A0, S)), "index": i, "zero": z, "l1": lam_of(ev),
        "labels": labels, "cross": cross, "n_nz": n_nz, "n_cancel": n_cancel,
        "buf": phase_buf(ph), "ret": None, "sides": sides, "capped": False,
        "usable": usable, "_ph": ph,
    }


def run_one_arm(arm, start_ph, S, want_sides):
    if start_ph is None:
        return blank_arm(arm, "start missing")
    if arm in ("W", "WN", "RW"):
        ph, net, cross, steps, capped, usable, n_nz, n_cancel = turn_arm(start_ph, S, LEFT, RIGHT, 1)
    elif arm == "R":
        ph, net, cross, steps, capped, usable, n_nz, n_cancel = turn_arm(start_ph, S, LEFT, [], 1)
    elif arm == "C":
        ph, net, cross, steps, capped, usable, n_nz, n_cancel = turn_arm(start_ph, S, [], RIGHT, 1)
    elif arm == "ER":
        ph, net, cross, steps, capped, usable, n_nz, n_cancel = turn_arm(start_ph, S, LEFT, [], -1)
    elif arm == "EC":
        ph, net, cross, steps, capped, usable, n_nz, n_cancel = turn_arm(start_ph, S, [], RIGHT, -1)
    elif arm in ("KN", "KG"):
        ph, net, cross, steps, capped, usable, n_nz, n_cancel = knob_run(start_ph, S)
    else:
        raise ValueError(arm)
    return finish_arm(arm, start_ph, ph, net, cross, steps, capped, usable, n_nz, n_cancel, S, want_sides)


def same_phase(a, b, S):
    dE = float(L.energy(a, L.A0, S) - L.energy(b, L.A0, S))
    d = (a - b) - (a[0] - b[0])
    tp = 2.0 * np.pi
    d = (d + np.pi) % tp - np.pi
    return dE, float(np.abs(d).max())


def attach_returns(recs, phases, S, x_ph):
    by = {r["arm"]: r for r in recs}
    held = {r["arm"]: r.get("_ph") for r in recs}

    def put(arm, partner, pname):
        rec = by.get(arm)
        if rec is None or rec["class"] != "Pass":
            return
        if partner is None or held.get(arm) is None:
            rec["ret"] = {"partner": None, "note": "no partner", "dE": None, "dph": None, "exact": None}
            return
        dE, dph = same_phase(held[arm], partner, S)
        rec["ret"] = {"partner": pname, "note": "", "dE": dE, "dph": dph,
                      "exact": abs(dE) <= TOL and dph <= 1e-6}

    put("W", x_ph, "X")
    put("WN", phases.get("NX"), "NX")
    put("RW", phases.get("NX"), "NX")
    put("R", phases.get("N"), "N")
    put("C", phases.get("N"), "N")
    put("KG", phases.get("G"), "G")
    put("ER", held.get("KN"), "KN end")
    put("KN", held.get("ER"), "ER end")
    if "EC" in by and by["EC"]["class"] == "Pass":
        by["EC"]["ret"] = {"partner": None, "note": "no partner", "dE": None, "dph": None, "exact": None}


def settle(ph0, S):
    q, lab, capped, ok = do_relax(ph0, L.A0, S)
    if capped:
        return None, {"capped": True, "chi_ok": False, "E": None, "set": None, "index": None,
                      "zero": None, "labels": None, "l1": None, "buf": None}
    i, z, ev = L.index_zero(q, S)
    rec = {
        "capped": False, "chi_ok": ok, "E": float(L.energy(q, L.A0, S)),
        "set": tuple(int(f) for f in L.dset(q)), "index": int(i), "zero": int(z),
        "labels": labels_of(lab), "l1": lam_of(ev), "buf": phase_buf(q),
    }
    return q, rec


def shift_sum(x0, gr):
    tw = None
    for x, y in NEIGH:
        term = shift(x0, x - 10, y) - shift(gr, x - 10, y)
        tw = term if tw is None else tw + term
    return tw


def draw_noise(k):
    rng = np.random.default_rng(seed_of("splitwrite:%d" % k))
    return rng.standard_normal(NB), rng.standard_normal(NB)


def scale_draw(xi, eta, size, ratio):
    J = 1.0 + 0.05 * float(size) * xi
    tau = 0.94 + 0.03 * float(size) * eta
    clips = int(np.count_nonzero((J < 0.5) | (J > 1.5))) + int(np.count_nonzero((tau < 0.80) | (tau > 0.99)))
    J = np.clip(J, 0.5, 1.5)
    tau = np.clip(tau, 0.80, 0.99)
    J = np.array(J, dtype=float, copy=True)
    J[1::2] *= float(ratio)
    return J, np.array(tau, dtype=float, copy=True), clips


def metrics_of(J, tau):
    info = {}
    for (x, y), bonds in CELL_BONDS.items():
        vals = []
        for b in bonds:
            jb = float(J[b])
            tb = float(tau[b])
            vals.append((b, jb, tb, jb * g_of(tb)))
        vbar = 0.5 * (vals[2][3] + vals[3][3])
        info[(x, y)] = {"bonds": vals, "vL": vbar / vals[0][3], "vR": vbar / vals[1][3]}
    return info


def mean_pair(J, tau, bonds):
    idx = list(bonds)
    return float(np.mean(J[idx])), float(np.mean(tau[idx]))


START_E = {
    795: (-1017.682232502248, -1022.481441756397, -1018.876128961566, -1008.282966137062, -1005.320141748689),
    1000: (-1132.725561290245, -1138.056800749073, -1133.989965055457, -1122.024737430105, -1118.657102200577),
    785: (-1012.133335975049, -1016.905176272771, -1013.324976250757, -1002.807167992184, -999.867490873811),
    805: (-1023.237596748706, -1028.064039821819, -1024.433887558110, -1013.766249111070, -1010.780625398667),
}
ARM_E = {
    (795, "W"): -1018.876128961566, (795, "WN"): -1005.320141748689, (795, "RW"): -1005.320141748689,
    (795, "R"): -1008.282966137063, (795, "C"): -1008.282966137063, (795, "ER"): -1015.385001217514,
    (795, "EC"): -1015.478772492410, (795, "KN"): -1015.385001217514, (795, "KG"): -1022.481441756397,
    (1000, "W"): -1133.989965055457, (1000, "WN"): -1133.989965055457, (1000, "RW"): -1133.989965055457,
    (1000, "R"): -1130.098700406819, (1000, "C"): -1130.098700406819, (1000, "ER"): -1130.098700406819,
    (1000, "EC"): -1130.098700406819, (1000, "KN"): -1130.098700406819, (1000, "KG"): -1138.056800749073,
    (785, "W"): -1013.324976250757, (785, "WN"): -999.867490873811, (785, "RW"): -999.867490873811,
    (785, "R"): -1002.807167992184, (785, "C"): -1002.807167992184,
    (805, "W"): -1024.433887558110, (805, "WN"): -1010.780625398668, (805, "RW"): -1010.780625398667,
    (805, "R"): -1013.766249111070, (805, "C"): -1013.766249111070,
}
EXPECT_CROSS = {
    (795, "W"): "3.4: H(10,0) +1 | 3.9: H(9,0) -1 | 4.6: H(10,4) +1, H(10,8) +1 | 4.7: H(1,0) -1 | 4.8: H(5,0) -1 | 5.8: H(5,0) +1 | 6.0: H(10,4) -1, H(10,8) -1 | 6.1: H(1,0) +1",
    (795, "WN"): "1.7: H(1,0) +1 | 1.9: H(10,4) -1, H(10,8) -1 | 2.1: H(5,0) +1 | 2.9: H(5,0) -1 | 3.0: H(1,0) -1 | 3.1: H(10,4) +1, H(10,8) +1 | 3.4: H(9,0) -1 | 3.7: H(10,0) +1",
    (795, "RW"): "1.0: V(10,0) +1, V(10,11) -1 | 1.7: H(1,0) +1 | 1.9: H(10,4) -1, H(10,8) -1 | 2.1: H(5,0) +1 | 2.9: H(5,0) -1 | 3.0: H(1,0) -1 | 3.1: H(10,4) +1, H(10,8) +1 | 3.4: H(9,0) -1 | 3.7: H(10,0) +1",
    (795, "R"): "1.6: H(1,0) +1 | 2.1: H(5,0) +1 | 2.9: H(5,0) -1 | 3.1: H(1,0) -1 | 4.4: H(9,0) -1 | 6.1: H(9,0) +1",
    (795, "C"): "1.9: H(10,4) -1, H(10,8) -1 | 3.0: H(10,4) +1, H(10,8) +1 | 4.6: H(10,0) +1 | 6.1: H(10,0) -1",
    (795, "ER"): "3.3: H(1,0) +1 | 3.5: H(5,0) +1 | 4.6: H(6,0) -1 | 5.3: H(2,0) -1",
    (795, "EC"): "3.4: H(10,4) -1, H(10,8) -1 | 5.0: H(9,4) +1, H(9,8) +1",
    (795, "KN"): "k0.3: H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1",
    (795, "KG"): "none",
    (1000, "W"): "3.5: H(10,0) +1 | 4.0: H(9,0) -1 | 4.7: H(10,4) +1, H(10,8) +1 | 5.0: H(1,0) -1 | 5.1: H(5,0) -1 | 5.7: H(5,0) +1 | 5.9: H(1,0) +1, H(10,4) -1, H(10,8) -1",
    (1000, "WN"): "1.2: H(1,0) +1, H(2,0) -1 | 1.3: H(5,0) +1, H(6,0) -1, H(9,4) +1, H(10,4) -1, H(9,8) +1, H(10,8) -1 | 3.5: H(10,0) +1 | 4.0: H(9,0) -1 | 4.7: H(10,4) +1, H(10,8) +1 | 5.0: H(1,0) -1 | 5.1: H(5,0) -1 | 5.7: H(5,0) +1 | 5.9: H(1,0) +1, H(10,4) -1, H(10,8) -1",
    (1000, "RW"): "1.3: H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,4) +1, H(10,4) -1, H(9,8) +1, H(10,8) -1 | 1.6: H(9,0) +1, H(10,0) -1 | 3.5: H(10,0) +1 | 4.0: H(9,0) -1 | 4.7: H(10,4) +1, H(10,8) +1 | 5.0: H(1,0) -1 | 5.1: H(5,0) -1 | 5.7: H(5,0) +1 | 5.9: H(1,0) +1, H(10,4) -1, H(10,8) -1",
    (1000, "R"): "1.1: H(1,0) +1, H(2,0) -1 | 1.2: H(5,0) +1, H(6,0) -1 | 5.5: H(5,0) -1, H(9,0) -1 | 5.7: H(5,0) +1 | 5.9: H(9,0) +1",
    (1000, "C"): "1.3: H(9,4) +1, H(10,4) -1, H(9,8) +1, H(10,8) -1 | 4.6: H(10,0) +1 | 4.7: H(10,4) +1, H(10,8) +1 | 5.9: H(10,0) -1, H(10,4) -1, H(10,8) -1",
    (1000, "ER"): "3.2: H(1,0) +1 | 3.3: H(5,0) +1 | 4.0: H(6,0) -1 | 4.6: H(2,0) -1",
    (1000, "EC"): "3.2: H(10,4) -1, H(10,8) -1 | 4.2: H(9,4) +1, H(9,8) +1",
    (1000, "KN"): "k0.4: H(1,0) +1, H(2,0) -1, H(5,0) +1, H(6,0) -1, H(9,0) +1, H(10,0) -1",
    (1000, "KG"): "none",
    (785, "W"): "3.4: H(10,0) +1 | 3.9: H(9,0) -1 | 4.5: H(10,4) +1, H(10,8) +1 | 4.7: H(1,0) -1 | 4.8: H(5,0) -1 | 5.8: H(5,0) +1 | 6.0: H(10,4) -1, H(10,8) -1 | 6.1: H(1,0) +1",
    (785, "WN"): "1.7: H(1,0) +1 | 1.9: H(10,4) -1, H(10,8) -1 | 2.1: H(5,0) +1 | 2.9: H(5,0) -1 | 3.0: H(1,0) -1, H(10,4) +1, H(10,8) +1 | 3.4: H(9,0) -1 | 3.7: H(10,0) +1",
    (785, "RW"): "1.0: V(10,0) +1, V(10,11) -1 | 1.7: H(1,0) +1 | 1.9: H(10,4) -1, H(10,8) -1 | 2.1: H(5,0) +1 | 2.9: H(5,0) -1 | 3.0: H(1,0) -1, H(10,4) +1, H(10,8) +1 | 3.4: H(9,0) -1 | 3.7: H(10,0) +1",
    (785, "R"): "1.6: H(1,0) +1 | 2.1: H(5,0) +1 | 2.9: H(5,0) -1 | 3.1: H(1,0) -1 | 4.4: H(9,0) -1 | 6.1: H(9,0) +1",
    (785, "C"): "2.0: H(10,4) -1, H(10,8) -1 | 3.0: H(10,4) +1, H(10,8) +1 | 4.6: H(10,0) +1 | 6.1: H(10,0) -1",
    (805, "W"): "3.4: H(10,0) +1 | 3.9: H(9,0) -1 | 4.6: H(10,4) +1, H(10,8) +1 | 4.8: H(1,0) -1 | 4.9: H(5,0) -1 | 5.8: H(5,0) +1 | 6.0: H(10,4) -1, H(10,8) -1 | 6.1: H(1,0) +1",
    (805, "WN"): "1.7: H(1,0) +1 | 1.8: H(10,4) -1, H(10,8) -1 | 2.0: H(5,0) +1 | 2.9: H(5,0) -1 | 3.0: H(1,0) -1 | 3.1: H(10,4) +1, H(10,8) +1 | 3.4: H(9,0) -1 | 3.7: H(10,0) +1",
    (805, "RW"): "1.1: V(10,0) +1, V(10,11) -1 | 1.7: H(1,0) +1 | 1.8: H(10,4) -1, H(10,8) -1 | 2.0: H(5,0) +1 | 2.9: H(5,0) -1 | 3.0: H(1,0) -1 | 3.1: H(10,4) +1, H(10,8) +1 | 3.4: H(9,0) -1 | 3.7: H(10,0) +1",
    (805, "R"): "1.6: H(1,0) +1 | 2.0: H(5,0) +1 | 2.9: H(5,0) -1 | 3.1: H(1,0) -1 | 4.4: H(9,0) -1 | 6.1: H(9,0) +1",
    (805, "C"): "1.9: H(10,4) -1, H(10,8) -1 | 3.0: H(10,4) +1, H(10,8) +1 | 4.6: H(10,0) +1 | 6.1: H(10,0) -1",
}
EXPECT_SIDES = {
    (1000, "WN"): (
        "cell (2,0) horizontal, loss rung 1.2, site bonds crossed by then: H(1,0), H(2,0)",
        "cell (6,0) horizontal, loss rung 1.3, site bonds crossed by then: H(5,0), H(6,0)",
        "cell (10,4) horizontal, loss rung 1.3, site bonds crossed by then: H(9,4), H(10,4)",
        "cell (10,8) horizontal, loss rung 1.3, site bonds crossed by then: H(9,8), H(10,8)",
    ),
    (1000, "RW"): (
        "cell (2,0) horizontal, loss rung 1.3, site bonds crossed by then: H(1,0), H(2,0)",
        "cell (6,0) horizontal, loss rung 1.3, site bonds crossed by then: H(5,0), H(6,0)",
        "cell (10,4) horizontal, loss rung 1.3, site bonds crossed by then: H(9,4), H(10,4)",
        "cell (10,8) horizontal, loss rung 1.3, site bonds crossed by then: H(9,8), H(10,8)",
    ),
    (1000, "R"): (
        "cell (2,0) horizontal, loss rung 1.1, site bonds crossed by then: H(1,0), H(2,0)",
        "cell (6,0) horizontal, loss rung 1.2, site bonds crossed by then: H(5,0), H(6,0)",
    ),
    (1000, "C"): (
        "cell (10,4) horizontal, loss rung 1.3, site bonds crossed by then: H(9,4), H(10,4)",
        "cell (10,8) horizontal, loss rung 1.3, site bonds crossed by then: H(9,8), H(10,8)",
    ),
    (795, "ER"): (
        "cell (2,0) horizontal, loss rung 5.3, site bonds crossed by then: H(1,0), H(2,0)",
        "cell (6,0) horizontal, loss rung 4.6, site bonds crossed by then: H(5,0), H(6,0)",
    ),
    (780, "WN"): ("cell (6,0) vertical, loss rung 2.0, site bonds crossed by then: V(6,0), V(6,11)",),
    (810, "WN"): ("cell (6,0) horizontal, loss rung 2.0, site bonds crossed by then: H(5,0), H(6,0)",),
}


def expected_end(ratio, arm):
    key = rkey(ratio)
    if key == 1000 and arm in ("WN", "RW", "W"):
        return SEL_L
    if key == 1000 and arm in ("R", "ER", "KN"):
        return COL_L
    if key == 1000 and arm in ("C", "EC"):
        return ROW_L
    if key == 1000 and arm == "KG":
        return ()
    if key in (780, 810) and arm == "WN":
        return SIDE_L
    return PASS_LIST[arm]


def expected_net(ratio, arm):
    key = rkey(ratio)
    if key in (780, 810):
        return None
    if key == 1000 and arm in ("WN", "RW"):
        return None
    if key == 1000 and arm in ("R", "ER"):
        return NET_ER
    if key == 1000 and arm in ("C", "EC"):
        return NET_EC
    if arm in ("W", "WN"):
        return NET_W
    if arm == "RW":
        return NET_RW
    if arm in ("R", "C"):
        return ()
    if arm == "ER":
        return NET_ER
    if arm == "EC":
        return NET_EC
    if arm == "KN":
        return NET_KN
    if arm == "KG":
        return ()
    return None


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
    STATE["library"] = "FAIL %s" % last
    stop("library check")


def bond_check():
    tl, hd = card_ends()
    require(np.array_equal(tl, np.asarray(L.TL)) and np.array_equal(hd, np.asarray(L.HD)), "bond ends")
    for b, name, tail, head in BOND_TABLE:
        require(L.bname(b) == name and int(L.TL[b]) == tail and int(L.HD[b]) == head, "bond %d" % b)
        emit("BOND %d %s tail %d head %d" % (b, name, tail, head))
    emit("BOND CHECK PASS")


def setting_check():
    ref = L.setting("tau", 0.94, "all")
    mine = control_setting()
    for field in ("J", "w", "tau", "beta"):
        require(np.array_equal(getattr(mine, field), getattr(ref, field)), "control " + field)
    emit("CONTROL SETTING PASS")


def start_line(name, rec, ok):
    return "START %s %s E %s set %s index %s zero %s labels %s buf %s" % (
        name, "PASS" if ok else "FAIL",
        "-" if rec["E"] is None else "%.12f" % rec["E"],
        fmt_faces(rec["set"]), rec["index"], rec["zero"],
        "-" if rec["labels"] is None else fmt_labels(rec["labels"]),
        rec["buf"] or "-")


def arm_lines(rec):
    lines = []
    lines.append("ARM %s %s class %s added %s lost %s stray %s E %s index %s zero %s l1 %s net %s nz %s cancel %s buf %s" % (
        rec["arm"], rec["verdict"], rec["class"], fmt_faces(rec["added"]), fmt_faces(rec["lost"]),
        fmt_faces(rec["stray"]), "-" if rec["E"] is None else "%.12f" % rec["E"],
        rec["index"], rec["zero"], "-" if rec["l1"] is None else "%.12f" % rec["l1"],
        "-" if rec["labels"] is None else fmt_labels(rec["labels"]), rec["n_nz"], rec["n_cancel"], rec["buf"] or "-"))
    lines.append("CROSS %s %s" % (rec["arm"], rec["cross"]))
    ret = rec["ret"]
    if ret is not None:
        if ret["dE"] is None:
            lines.append("RETURN %s %s" % (rec["arm"], ret["note"] or "no partner"))
        else:
            lines.append("RETURN %s vs %s dE %.3e (%.16e) dph %.3e (%.16e) %s" % (
                rec["arm"], ret["partner"], ret["dE"], ret["dE"], ret["dph"], ret["dph"],
                "EXACT" if ret["exact"] else "NOT EXACT"))
    for item in rec["sides"]:
        lines.append("SIDE %s %s" % (rec["arm"], side_text(item)))
    return lines


def format_row(row):
    lines = ["ROW %s" % row["tag"]]
    if row.get("left"):
        lines.append("LEFT OUT %s" % row["left"])
    for name, rec, ok in row["starts"]:
        lines.append(start_line(name, rec, ok))
    if row.get("tilt") is not None:
        lines.append("TILT %s" % fmt_labels(row["tilt"]))
    for rec in row["arms"]:
        lines.extend(arm_lines(rec))
    info = row.get("metrics")
    if info is not None:
        bits = []
        for b in SITE_BONDS:
            for (x, y), cell in info.items():
                for bb, jb, tb, ic in cell["bonds"]:
                    if bb == b:
                        bits.append("%d J %.17g T %.17g Ic %.17g" % (b, jb, tb, ic))
        lines.append("SITES " + " | ".join(bits))
        for x, y in CELLS:
            cell = info[(x, y)]
            lines.append("CELL (%d,%d) vL %.17g vR %.17g" % (x, y, cell["vL"], cell["vR"]))
    lines.append("ROW FLUSH %s" % row["tag"])
    return lines


def publish(row):
    lines = format_row(row)
    row["lines"] = lines
    for line in lines:
        emit(line)


def clean_start_ok(rec, expect, energy):
    if rec["capped"] or not rec["chi_ok"]:
        return False
    if rec["set"] != tuple(expect) or rec["index"] != 0 or rec["zero"] != 1 or rec["labels"] != ():
        return False
    if energy is not None and abs(rec["E"] - energy) > TOL:
        return False
    return True


def build_clean_row(ratio, arms, parked, ground, with_nx, assert_energy):
    if abs(ratio - 1.0) < 1e-12:
        S = control_setting()
    else:
        S = anisotropic("Jv/Jh %.3f" % ratio, ratio)
        got = [float(S.J[b]) for b in (18, 20, 21, 285)]
        emit("J4 %.3f %.16g %.16g %.16g %.16g" % (ratio, got[0], got[1], got[2], got[3]))
        require(abs(got[0] - 1.0) <= 1e-12 and abs(got[1] - 1.0) <= 1e-12, "J horizontal")
        require(abs(got[2] - ratio) <= 1e-12 and abs(got[3] - ratio) <= 1e-12, "J vertical")
    key = rkey(ratio)
    energies = START_E.get(key) if assert_energy else None
    p3, rec_p3 = settle(parked, S)
    require(clean_start_ok(rec_p3, P3_L, None if energies is None else energies[0]), "clean P3 %.3f" % ratio)
    gr, rec_g = settle(ground, S)
    require(clean_start_ok(rec_g, (), None if energies is None else energies[1]), "clean G %.3f" % ratio)
    At = np.array(L.A0, dtype=float, copy=True)
    At[16] = L.A0[16] + np.pi
    tilted, lab_t, capped, ok_t = do_relax(p3, At, S)
    require((not capped) and ok_t and labels_of(lab_t) == ((16, -1),), "tilt %.3f" % ratio)
    x0, rec_x = settle(tilted, S)
    require(clean_start_ok(rec_x, SEL_L, None if energies is None else energies[2]), "clean X %.3f" % ratio)
    tw = shift_sum(x0, gr)
    nn, rec_n = settle(gr + tw, S)
    require(clean_start_ok(rec_n, N_L, None if energies is None else energies[3]), "clean N %.3f" % ratio)
    phases = {"P3": p3, "G": gr, "X": x0, "N": nn}
    starts = [("P3", rec_p3, True), ("G", rec_g, True), ("X", rec_x, True), ("N", rec_n, True)]
    if with_nx:
        nx, rec_nx = settle(x0 + tw, S)
        require(clean_start_ok(rec_nx, NX_L, None if energies is None else energies[4]), "clean NX %.3f" % ratio)
        phases["NX"] = nx
        starts.append(("NX", rec_nx, True))
    info = metrics_of(S.J, S.tau)
    for (x, y), cell in info.items():
        require(abs(cell["vL"] - ratio) <= 1e-9 and abs(cell["vR"] - ratio) <= 1e-9, "clean v %.3f" % ratio)
    spec = {"W": "G", "WN": "N", "RW": "NX", "R": "N", "C": "N", "ER": "N", "EC": "N", "KN": "NX", "KG": "G"}
    arms_out = []
    for arm in arms:
        rec = run_one_arm(arm, phases[spec[arm]], S, True)
        arms_out.append(rec)
    attach_returns(arms_out, phases, S, x0)
    tag = "clean %.3f" % ratio
    row = {"tag": tag, "ratio": ratio, "kind": "clean", "starts": starts, "tilt": ((16, -1),),
           "arms": arms_out, "metrics": info, "phases": phases, "S": S, "left": "", "scored": False}
    publish(row)
    assert_clean_arms(ratio, arms_out)
    for rec in arms_out:
        if not (row["kind"] == "clean" and rec["arm"] in ("W", "WN", "RW", "R", "ER") and rkey(ratio) == 795):
            rec["_ph"] = None
    phases_keep = {name: np.array(ph, copy=True) for name, ph in phases.items()}
    row["phases"] = phases_keep
    return row


def assert_clean_arms(ratio, arms_out):
    key = rkey(ratio)
    by = {rec["arm"]: rec for rec in arms_out}
    for rec in arms_out:
        arm = rec["arm"]
        require(not rec["capped"] and rec["usable"], "cap %s %.3f" % (arm, ratio))
        require(rec["index"] == 0 and rec["zero"] == 1, "spectrum %s %.3f" % (arm, ratio))
        require(rec["end"] == tuple(expected_end(ratio, arm)), "set %s %.3f" % (arm, ratio))
        net = expected_net(ratio, arm)
        if net is not None:
            require(rec["labels"] == net, "net %s %.3f" % (arm, ratio))
        if key == 1000 and arm in ("WN", "RW"):
            require(rec["lost"] == N_L, "lost N %s" % arm)
        desk_e = ARM_E.get((key, arm))
        if desk_e is not None:
            emit("BESIDE %.3f %s E %.12f desk %.12f" % (ratio, arm, rec["E"], desk_e))
            require(abs(rec["E"] - desk_e) <= TOL, "energy %s %.3f" % (arm, ratio))
        else:
            emit("BESIDE %.3f %s E %.12f desk none" % (ratio, arm, rec["E"]))
        expect_c = EXPECT_CROSS.get((key, arm))
        if expect_c is not None:
            if rec["cross"] == expect_c:
                emit("CROSS SAME %s %.3f" % (arm, ratio))
            else:
                emit("CROSS DIFF %s %.3f" % (arm, ratio))
                emit("CROSS GOT %s" % rec["cross"])
                emit("CROSS DESK %s" % expect_c)
                STATE["cross_diff"].append((ratio, arm))
        expect_s = EXPECT_SIDES.get((key, arm))
        if expect_s is not None:
            got = tuple(side_text(item) for item in rec["sides"])
            require(got == expect_s, "side %s %.3f" % (arm, ratio))
        if key == 795 and rec["class"] == "Pass" and rec["ret"] is not None and rec["ret"]["dE"] is not None:
            require(rec["ret"]["exact"], "return %s" % arm)
    emit("CLEAN ASSERT %.3f PASS" % ratio)


def why_start(name, rec, expect):
    bits = []
    if rec["capped"]:
        bits.append("capped")
    if not rec["chi_ok"]:
        bits.append("chi")
    if rec["set"] != tuple(expect):
        bits.append("set %s" % fmt_faces(rec["set"]))
    if rec["index"] != 0:
        bits.append("index %s" % rec["index"])
    if rec["zero"] != 1:
        bits.append("zero %s" % rec["zero"])
    if not bits:
        return ""
    return "%s %s" % (name, " ".join(bits))


def draw_formed(rec, expect):
    return (not rec["capped"]) and rec["chi_ok"] and rec["set"] == tuple(expect) and rec["index"] == 0 and rec["zero"] == 1


def keep_end(size_i, k, ratio, arm):
    if ratio == MAIN_R and k in (0, 29) and size_i in (0, 4) and arm in ("WN", "R", "ER"):
        return True
    if ratio == 0.805 and k == 0 and arm == "WN":
        return True
    return False


def run_draw(size_i, k, ratio, J, tau, clean_phases, ground, arms):
    S = make_setting("draw", J, tau)
    gph, rec_g = settle(ground, S)
    nph, rec_n = settle(clean_phases["N"], S)
    nxph, rec_nx = settle(clean_phases["NX"], S)
    reasons = []
    for name, rec, expect in (("G", rec_g, ()), ("N", rec_n, N_L), ("NX", rec_nx, NX_L)):
        why = why_start(name, rec, expect)
        if why:
            reasons.append(why)
    phases = {}
    if gph is not None:
        phases["G"] = gph
    if nph is not None:
        phases["N"] = nph
    if nxph is not None:
        phases["NX"] = nxph
    spec = {"W": "G", "WN": "N", "RW": "NX", "R": "N", "C": "N", "ER": "N", "EC": "N", "KN": "NX", "KG": "G"}
    arms_out = []
    saved = {}
    for arm in arms:
        rec = run_one_arm(arm, phases.get(spec[arm]), S, arm in WRITE or arm == "ER")
        if keep_end(size_i, k, ratio, arm) and rec.get("_ph") is not None:
            saved[arm] = np.array(rec["_ph"], copy=True)
        arms_out.append(rec)
    attach_returns(arms_out, phases, S, None)
    for rec in arms_out:
        rec["_ph"] = None
    info = metrics_of(J, tau)
    scored = not reasons
    row = {
        "tag": "draw s %.2f k %d r %.3f" % (SIZES[size_i], k, ratio),
        "ratio": ratio, "size_i": size_i, "k": k, "kind": "draw",
        "starts": [("G", rec_g, draw_formed(rec_g, ())), ("N", rec_n, draw_formed(rec_n, N_L)),
                   ("NX", rec_nx, draw_formed(rec_nx, NX_L))],
        "tilt": None, "arms": arms_out, "metrics": info, "left": "; ".join(reasons),
        "scored": scored, "saved_ends": saved, "J": J, "tau": tau,
        "start_ph": {name: np.array(phases[name], copy=True) for name in phases} if k in (0, 29) or (k == 0) else {},
    }
    by = {rec["arm"]: rec for rec in row["arms"]}
    row["write_pass"] = scored and all(by[arm]["class"] == "Pass" for arm in WRITE if arm in by)
    row["line_pass"] = scored and all(arm in by and by[arm]["class"] == "Pass" for arm in ERASE)
    row["knob_pass"] = scored and all(arm in by and by[arm]["class"] == "Pass" for arm in KNOB_ARMS)
    publish(row)
    row["J"] = None
    row["tau"] = None
    row["start_ph"] = row["start_ph"] if (k in (0, 29) and ratio == MAIN_R and size_i in (0, 4)) or (k == 0 and ratio == 0.805) else {}
    if not row["start_ph"]:
        row["start_bufs"] = {name: rec["buf"] for name, rec, _ok in row["starts"]}
    else:
        row["start_bufs"] = {name: rec["buf"] for name, rec, _ok in row["starts"]}
    row["_J"] = np.array(J, copy=True)
    row["_tau"] = np.array(tau, copy=True)
    return row


def pace(label, t0, r0):
    dt = time.time() - t0
    n = STATE["runs"] - r0
    each = dt / n if n else 0.0
    emit("PACE %s runs %d %.3f s %.3f s each" % (label, n, dt, each))


def batch_means(prepared):
    parts = []
    for size_i, size in enumerate(SIZES):
        parts.append("s %.2f clip %d" % (size, STATE["clips"][size_i]))
    emit("BATCH MEANS " + " ".join(parts))
    for size_i, size in enumerate(SIZES):
        for ratio in (MAIN_R,) + FLANK_R:
            acc_j6, acc_t6, acc_jv, acc_tv, acc_ja, acc_ta = [], [], [], [], [], []
            for k in range(30):
                J, tau = prepared[(size_i, k, rkey(ratio))]
                j6, t6 = mean_pair(J, tau, TURNED)
                jv, tv = mean_pair(J, tau, VERTS)
                acc_j6.append(j6)
                acc_t6.append(t6)
                acc_jv.append(jv)
                acc_tv.append(tv)
                acc_ja.append(float(np.mean(J)))
                acc_ta.append(float(np.mean(tau)))
            emit("MEAN s %.2f r %.3f J6 %.17g T6 %.17g Jv %.17g Tv %.17g Jall %.17g Tall %.17g" % (
                size, ratio, float(np.mean(acc_j6)), float(np.mean(acc_t6)), float(np.mean(acc_jv)),
                float(np.mean(acc_tv)), float(np.mean(acc_ja)), float(np.mean(acc_ta))))


def arm_replay_match(old, new):
    if old["capped"] != new["capped"]:
        return False
    if old["capped"]:
        return True
    return old["E"] == new["E"] and old["end"] == new["end"] and old["labels"] == new["labels"] and old["cross"] == new["cross"]


def note_replay(line, ok):
    word = "MATCH" if ok else "MISMATCH"
    emit("REPLAY %s %s" % (word, line))
    STATE["replay_notes"].append("%s %s" % (word, line))
    if not ok:
        STATE["replay_ok"] = False


def letter2(prepared, ground):
    jobs = [(0, 0, MAIN_R, ("WN", "R", "ER")), (0, 29, MAIN_R, ("WN", "R", "ER")),
            (4, 0, MAIN_R, ("WN", "R", "ER")), (4, 29, MAIN_R, ("WN", "R", "ER")),
            (STATE["flank_index"], 0, 0.805, ("WN",))]
    spec = {"WN": "N", "R": "N", "ER": "N", "G": "G"}
    for size_i, k, ratio, arms in jobs:
        if ratio == MAIN_R:
            row = STATE["main"][(size_i, k)]
        else:
            row = STATE["flank"][(size_i, k, rkey(ratio))]
        xi, eta = draw_noise(k)
        J, tau, _c = scale_draw(xi, eta, SIZES[size_i], ratio)
        same_j = np.array_equal(J, row["_J"]) and np.array_equal(tau, row["_tau"])
        note_replay("J tau s %.2f k %d r %.3f" % (SIZES[size_i], k, ratio), same_j)
        require_noise = np.array_equal(xi, STATE["noise"][k][0]) and np.array_equal(eta, STATE["noise"][k][1])
        note_replay("noise k %d" % k, require_noise)
        S = make_setting("replay", row["_J"], row["_tau"])
        clean = STATE["clean_ph"][rkey(ratio)]
        rebuilt = {}
        src = {"G": ground, "N": clean["N"], "NX": clean["NX"]}
        for name in ("G", "N", "NX"):
            _ph, rec = settle(src[name], S)
            rebuilt[name] = rec
            old_buf = row["start_bufs"][name]
            note_replay("start %s s %.2f k %d r %.3f buf %s vs %s" % (
                name, SIZES[size_i], k, ratio, old_buf, rec["buf"]), old_buf == rec["buf"])
        if row["scored"]:
            for arm in arms:
                old = next(item for item in row["arms"] if item["arm"] == arm)
                start_name = spec[arm]
                start_ph = row["start_ph"].get(start_name)
                if start_ph is None:
                    note_replay("arm %s s %.2f k %d missing start" % (arm, SIZES[size_i], k), False)
                    continue
                new = run_one_arm(arm, start_ph, S, False)
                ok = arm_replay_match(old, new)
                emit("REPLAY BUF %s s %.2f k %d %s %s" % (arm, SIZES[size_i], k, old["buf"], new["buf"]))
                note_replay("arm %s s %.2f k %d r %.3f" % (arm, SIZES[size_i], k, ratio), ok)
                new["_ph"] = None
        else:
            _ph, rec = settle(ground, S)
            old = row["starts"][0][1]
            ok = (old["capped"] and rec["capped"]) or (
                (not old["capped"]) and (not rec["capped"]) and old["E"] == rec["E"]
                and old["set"] == rec["set"] and old["labels"] == rec["labels"] and old["buf"] == rec["buf"])
            emit("REPLAY BUF G s %.2f k %d %s %s" % (SIZES[size_i], k, old["buf"], rec["buf"]))
            note_replay("G settle s %.2f k %d r %.3f" % (SIZES[size_i], k, ratio), ok)


def group_rows(kind):
    if kind == "main":
        return [STATE["main"][(size_i, k)] for size_i in range(5) for k in range(30)]
    rows = []
    size_i = STATE["flank_index"]
    for ratio in FLANK_R:
        for k in range(30):
            rows.append(STATE["flank"][(size_i, k, rkey(ratio))])
    return rows


def rows_of(size_i, ratio):
    if ratio == MAIN_R:
        return [STATE["main"][(size_i, k)] for k in range(30)]
    return [STATE["flank"][(size_i, k, rkey(ratio))] for k in range(30)]


def mark_word(mark_true, holds, scorable):
    if not scorable:
        return "NOT SCORABLE"
    good = holds if mark_true else (not holds)
    return "HIT" if good else "MISS"


def turned_number(cell, x, y):
    if (x, y) in ROW_CELLS:
        return cell["vL"]
    if (x, y) in COL_CELLS:
        return cell["vR"]
    return None


def score_all():
    groups = []
    for size_i, size in enumerate(SIZES):
        rows = rows_of(size_i, MAIN_R)
        groups.append(("main", size, MAIN_R, rows))
    for ratio in FLANK_R:
        groups.append(("flank", SIZES[STATE["flank_index"]], ratio, rows_of(STATE["flank_index"], ratio)))
    summary = []
    failed = []
    losses = []
    returns_bad = []
    h_site = []
    h_real = []
    d_bad = []
    ranges = []
    for kind, size, ratio, rows in groups:
        scored = [row for row in rows if row["scored"]]
        n = len(scored)
        counts = {}
        present = WRITE if kind == "flank" else ALL_ARMS
        for arm in present:
            counts[arm] = sum(1 for row in scored if any(rec["arm"] == arm and rec["class"] == "Pass" for rec in row["arms"]))
        write_n = sum(1 for row in scored if row["write_pass"])
        line_n = sum(1 for row in scored if row["line_pass"]) if kind == "main" else None
        knob_n = sum(1 for row in scored if row["knob_pass"]) if kind == "main" else None
        left = [(row["k"], row["left"]) for row in rows if not row["scored"]]
        summary.append({"kind": kind, "size": size, "ratio": ratio, "n": n, "counts": counts,
                        "write": write_n, "line": line_n, "knob": knob_n, "left": left})
        kept, lost_side = [], {"vertical": [], "horizontal": [], "other": []}
        n_pass_ret = 0
        n_exact = 0
        n_none = 0
        for row in scored:
            for rec in row["arms"]:
                if rec["class"] == "Pass":
                    n_pass_ret += 1
                    if rec["ret"] is None or rec["ret"]["dE"] is None:
                        n_none += 1
                    elif rec["ret"]["exact"]:
                        n_exact += 1
                    else:
                        returns_bad.append((size, ratio, row["k"], rec["arm"], rec["ret"]["dE"], rec["ret"]["dph"]))
                else:
                    failed.append((size, ratio, row["k"], rec))
                if kind == "main" and rec["stray"]:
                    d_bad.append((size, ratio, row["k"], rec["arm"], rec["stray"], rec["class"]))
                if rec["arm"] in WRITE:
                    for item in rec["sides"]:
                        cell = row["metrics"][(item["x"], item["y"])]
                        bond_txt = []
                        for b, jb, tb, ic in cell["bonds"]:
                            bond_txt.append("%d J %.17g T %.17g Ic %.17g" % (b, jb, tb, ic))
                        losses.append((size, ratio, row["k"], rec["arm"], item, cell["vL"], cell["vR"], bond_txt))
            wn = next(rec for rec in row["arms"] if rec["arm"] == "WN")
            end = set(wn["end"] or ())
            side_of = {(item["x"], item["y"]): item["side"] for item in wn["sides"]}
            for x, y in ROW_CELLS + COL_CELLS:
                fc = faces_of_cell(x, y)
                number = turned_number(row["metrics"][(x, y)], x, y)
                if fc <= end:
                    kept.append(number)
                elif fc <= set(row["starts"][1][1]["set"] or ()) and not fc <= end:
                    lost_side[side_of.get((x, y), "other")].append(number)
        def span(vals):
            if not vals:
                return "none"
            return "%.17g %.17g" % (min(vals), max(vals))
        ranges.append((kind, size, ratio, span(kept), {key: span(vals) for key, vals in lost_side.items()},
                       n_pass_ret, n_exact, n_none))
    main_sum = [item for item in summary if item["kind"] == "main"]

    def every_size(pred):
        bad = []
        for item in main_sum:
            rows = [row for row in rows_of(SIZES.index(item["size"]), MAIN_R) if row["scored"]]
            for row in rows:
                if not pred(row):
                    bad.append((item["size"], row["k"]))
        return bad

    def write_bad(row):
        return row["write_pass"]

    a_bad = [(size, k) for size, k in ((item["size"], row["k"]) for item in main_sum if item["size"] == 0.05 for row in rows_of(0, MAIN_R) if row["scored"]) if not STATE["main"][(0, k)]["write_pass"]]
    b_rows = [row for row in rows_of(1, MAIN_R) if row["scored"]]
    b_bad = [(0.1, row["k"]) for row in b_rows if not row["write_pass"]]
    c_item = main_sum[2]
    c_holds = c_item["write"] * 2 >= c_item["n"] if c_item["n"] else True
    e_bad = []
    f_failed = []
    i_bad = []
    j_bad = []
    for item in main_sum:
        for row in rows_of(SIZES.index(item["size"]), MAIN_R):
            if not row["scored"]:
                continue
            for rec in row["arms"]:
                if rec["arm"] in ("W", "WN") and not SEL <= set(rec["end"] or ()):
                    e_bad.append((item["size"], row["k"], rec["arm"], rec["end"]))
                if rec["arm"] in WRITE and rec["class"] != "Pass":
                    f_failed.append((item["size"], row["k"], rec))
                if rec["arm"] in ("ER", "EC") and rec["class"] != "Pass":
                    i_bad.append((item["size"], row["k"], rec["arm"], rec["class"]))
                if rec["arm"] in ("KN", "KG") and rec["class"] != "Pass":
                    j_bad.append((item["size"], row["k"], rec["arm"], rec["class"]))
                if rec["arm"] in ("W", "WN", "R", "C") and rec["class"] == "Pass":
                    named = NET_W if rec["arm"] in ("W", "WN") else ()
                    extra = np.zeros(L.NB, dtype=int)
                    for b, kk in rec["labels"]:
                        extra[b] = kk
                    for b, kk in named:
                        extra[b] -= kk
                    if np.any(extra):
                        kind_m = "site-turn" if is_site_turn(extra, L.TL, L.HD) else "real"
                        (h_site if kind_m == "site-turn" else h_real).append(
                            (item["size"], row["k"], rec["arm"], rec["labels"], kind_m))
    counts = [item["write"] for item in main_sum]
    g_holds = all(counts[i] >= counts[i + 1] for i in range(4))
    size_i = STATE["flank_index"]
    common = set(range(30))
    for ratio in (0.785, MAIN_R, 0.805):
        common &= {row["k"] for row in rows_of(size_i, ratio) if row["scored"]}
    k_counts = {}
    for ratio in (0.785, MAIN_R, 0.805):
        k_counts[ratio] = sum(1 for row in rows_of(size_i, ratio) if row["k"] in common and row["write_pass"])
    k_scorable = len(common) >= 20 and 0 < k_counts[MAIN_R] < len(common)
    k_holds = k_counts[MAIN_R] >= k_counts[0.785] and k_counts[MAIN_R] >= k_counts[0.805]
    f_scorable = len(f_failed) > 0
    f_holds = f_scorable and all(rec["class"] == "Lost" and not rec["stray"] for _s, _k, rec in f_failed)
    statements = {
        "A": (len(a_bad) == 0, True, a_bad),
        "B": (len(b_bad) == 0, True, b_bad),
        "C": (c_holds, True, [("count", c_item["write"], "n", c_item["n"])]),
        "D": (len(d_bad) == 0, True, d_bad),
        "E": (len(e_bad) == 0, True, e_bad),
        "F": (f_holds, f_scorable, f_failed),
        "G": (g_holds, True, counts),
        "H": (not h_site and not h_real, True, (h_site, h_real)),
        "I": (len(i_bad) == 0, True, i_bad),
        "J": (len(j_bad) == 0, True, j_bad),
        "K": (k_holds, k_scorable, (len(common), k_counts)),
    }
    words = {}
    for who in ("Tom", "Elsa"):
        words[who] = {}
        for key, (holds, scorable, _detail) in statements.items():
            words[who][key] = mark_word(MARKS[key], holds, scorable)
    index_lines = []
    for k in range(30):
        got = [SIZES[size_i] for size_i in range(5) if STATE["main"][(size_i, k)]["scored"] and STATE["main"][(size_i, k)]["write_pass"]]
        index_lines.append((k, got))
    largest = {}
    for part, field in (("write", "write"), ("line", "line"), ("knob", "knob")):
        hits = [item["size"] for item in main_sum if item["n"] > 0 and item[field] == item["n"]]
        largest[part] = max(hits) if hits else None
    n_ok = all(item["n"] >= 20 for item in summary)
    verdict = "READ" if STATE["replay_ok"] and n_ok and not STATE["stop"] else "INCONCLUSIVE"
    STATE["score"] = {
        "summary": summary, "failed": failed, "losses": losses, "returns_bad": returns_bad,
        "words": words, "statements": statements, "index_lines": index_lines, "ranges": ranges,
        "largest": largest, "verdict": verdict, "h_site": h_site, "h_real": h_real,
    }
    STATE["verdict"] = verdict


def write_outcome(stamp, wall):
    lines = ["# OUTCOME — split write", "",
             "Drafted by Elsa on Nov 23 at Tom's request. Draft 5 adds the marks. The credit is blended: the design is Tom's and Elsa's together, from Tom's ideas, direction and coaching; the desk checks are Elsa's; the reviews (Fable's of draft 1, and those of drafts 2 and 3) are blended with Tom's discussion; the spread sweep came from Tom's work with Grok on the row erase.",
             "", "Seal %s" % HASH]
    if STATE["stop"]:
        lines.append("STOP %s" % STATE["stop"])
    lines.append("Verdict %s" % (STATE["verdict"] or "INCONCLUSIVE"))
    lines.append("Wall %.3f s" % wall)
    lines.append("ET %s" % stamp)
    lines.append("Relaxations %d" % STATE["runs"])
    lines.append("Row-erase record 21690 relaxations, wall 4756.716 s, letter-1 pace 0.208 s")
    if STATE["library"]:
        lines.append("Library %s" % STATE["library"])
    if STATE["g094"] is not None:
        lines.append("g(0.94) %.17g" % STATE["g094"])
    if STATE["seed0"] is not None:
        lines.append("seed splitwrite:0 %d" % STATE["seed0"])
        lines.append("seed splitwrite:29 %d" % STATE["seed29"])
        lines.append("XI0 %s" % " ".join(repr(float(x)) for x in STATE["xi0"][:3]))
        lines.append("ETA0 %s" % " ".join(repr(float(x)) for x in STATE["eta0"][:3]))
        lines.append("CLIP %s" % " ".join("%s:%d" % (SIZES[i], STATE["clips"][i]) for i in range(5)))
    if STATE["cross_diff"]:
        lines.append("CROSS DIFF count %d" % len(STATE["cross_diff"]))
    else:
        lines.append("CROSS DIFF count 0")
    if STATE["flank_index"] is not None:
        lines.append("Flank size %.2f" % SIZES[STATE["flank_index"]])
    lines.append("")
    lines.append("## Rows")
    for row in STATE["clean"]:
        lines.extend(row.get("lines") or [])
    for size_i in range(5):
        for k in range(30):
            row = STATE["main"].get((size_i, k))
            if row:
                lines.extend(row.get("lines") or [])
    if STATE["flank_index"] is not None:
        for ratio in FLANK_R:
            for k in range(30):
                row = STATE["flank"].get((STATE["flank_index"], k, rkey(ratio)))
                if row:
                    lines.extend(row.get("lines") or [])
    if STATE["replay_notes"]:
        lines.append("")
        lines.append("## Letter 2")
        lines.extend(STATE["replay_notes"])
    sc = STATE["score"]
    if sc is not None:
        lines.append("")
        lines.append("## Letter 3")
        for item in sc["summary"]:
            left = ", ".join("%d %s" % (k, why) for k, why in item["left"]) or "none"
            counts = " ".join("%s %d" % (arm, item["counts"][arm]) for arm in item["counts"])
            lines.append("GROUP %s s %.2f r %.3f n %d write %d line %s knob %s %s" % (
                item["kind"], item["size"], item["ratio"], item["n"], item["write"],
                "-" if item["line"] is None else str(item["line"]),
                "-" if item["knob"] is None else str(item["knob"]), counts))
            lines.append("LEFT %s" % left)
        for part, size in sc["largest"].items():
            lines.append("LARGEST %s %s" % (part, "none" if size is None else "%.2f" % size))
        lines.append("FAILED %d" % len(sc["failed"]))
        for size, ratio, k, rec in sc["failed"]:
            lines.append("FAIL s %.2f r %.3f k %d %s class %s end %s net %s cross %s" % (
                size, ratio, k, rec["arm"], rec["class"], fmt_faces(rec["end"]),
                "-" if rec["labels"] is None else fmt_labels(rec["labels"]), rec["cross"]))
        lines.append("LOSSES %d" % len(sc["losses"]))
        for size, ratio, k, arm, item, vL, vR, bond_txt in sc["losses"]:
            lines.append("LOSS s %.2f r %.3f k %d %s %s vL %.17g vR %.17g %s" % (
                size, ratio, k, arm, side_text(item), vL, vR, " ".join(bond_txt)))
        for kind, size, ratio, kept, lost, n_pass, n_exact, n_none in sc["ranges"]:
            lines.append("RANGE %s s %.2f r %.3f kept %s vertical %s horizontal %s other %s pass %d exact %d no-partner %d" % (
                kind, size, ratio, kept, lost["vertical"], lost["horizontal"], lost["other"], n_pass, n_exact, n_none))
        for size, ratio, k, arm, dE, dph in sc["returns_bad"]:
            lines.append("NOT EXACT s %.2f r %.3f k %d %s dE %.16e dph %.16e" % (size, ratio, k, arm, dE, dph))
        for k, got in sc["index_lines"]:
            lines.append("INDEX %d %s" % (k, " ".join("%.2f" % s for s in got) or "none"))
        for who, block in sc["words"].items():
            for key in "ABCDEFGHIJK":
                lines.append("%s %s %s" % (who, key, block[key]))
        lines.append("H site-turn %d" % len(sc["h_site"]))
        for size, k, arm, labels, _kind in sc["h_site"]:
            lines.append("H SITE s %.2f k %d %s %s" % (size, k, arm, fmt_labels(labels)))
        lines.append("H real %d" % len(sc["h_real"]))
        for size, k, arm, labels, _kind in sc["h_real"]:
            lines.append("H REAL s %.2f k %d %s %s" % (size, k, arm, fmt_labels(labels)))
        _holds, scorable, detail = sc["statements"]["K"]
        lines.append("K common %d counts %s scorable %s" % (detail[0], " ".join("%.3f:%d" % (r, detail[1][r]) for r in (0.785, MAIN_R, 0.805)), scorable))
        lines.append("FILE %s" % sc["verdict"])
    lines.append("")
    lines.append("## Named meanings")
    lines.append("A, B or C holding: at that size two crossing lines write one cell and leave every other cell on their row and column as it was, on this model at Jv/Jh = 0.795.")
    lines.append("D holding: no arm writes a face it should not, at any size tested.")
    lines.append("E holding: the crossing writes at every size tested.")
    lines.append("F holding: spread breaks the write only by costing half-selected bits.")
    lines.append("G: whether more spread only ever costs passes.")
    lines.append("H holding: where the write arms pass, the write goes through the selected pair only, and the one-line turns leave no net trace. H missing on site-turn misses only: the extra trace is whole turns of sites' phases, which leave the state as it was. A real miss: a write or a one-line turn went through other bonds or left a winding.")
    lines.append("I holding: one line turned the other way clears its own line and nothing else at every size tested.")
    lines.append("J holding: the sealed row erase still clears line 0 and spares the ground on this array.")
    lines.append("K holding fits a window that narrows in place, and also a shift smaller than the flank step. K missing: a flank passes more draws, which points toward a shift that way. A gap of one or two draws can come from the draws alone. K only points a direction; the sides of the losses decide.")
    lines.append("The largest size at which every scored draw passes each part is the tolerance this design asks for, read as a count. A miss names the draws. What any answer means for a built device is Tom's reading. Nothing here is a device result.")
    raw = ("\n".join(lines) + "\n").encode("utf-8")
    with open(os.path.join(HERE, OUTCOME), "wb") as fh:
        fh.write(raw)


def finish(code):
    global IN_FINISH, SESS
    if IN_FINISH:
        raise SystemExit(code)
    IN_FINISH = True
    try:
        digest, _raw = sha_file(LETTER)
        ok = HASH is not None and digest == HASH
        emit("SEAL RECHECK %s %s" % (digest, "PASS" if ok else "FAIL"))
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
    try:
        write_outcome(stamp, wall)
        raw = open(os.path.join(HERE, OUTCOME), "rb").read()
        emit("OUTCOME %s bytes %d CR %d LF %d" % (
            hashlib.sha256(raw).hexdigest(), len(raw), raw.count(b"\r"), raw.count(b"\n")))
    except Exception:
        emit(traceback.format_exc())
        code = 1
    if code == 0:
        emit("DONE")
    if SESS is not None:
        SESS.close()
        SESS = None
    sess_path = os.path.join(HERE, SESSION)
    if os.path.exists(sess_path):
        sess = open(sess_path, "rb").read()
        print("SESSION %s bytes %d CR %d LF %d" % (
            hashlib.sha256(sess).hexdigest(), len(sess), sess.count(b"\r"), sess.count(b"\n")), flush=True)
    raise SystemExit(code)


def body():
    global SESS, HASH, L
    if os.path.exists(os.path.join(HERE, OUTCOME)) or os.path.exists(os.path.join(HERE, SESSION)):
        print("REFUSE outcome or session exists", flush=True)
        raise SystemExit(1)
    digest, raw = sha_file(LETTER)
    cr, lf = raw.count(b"\r"), raw.count(b"\n")
    print("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf), flush=True)
    SESS = open(os.path.join(HERE, SESSION), "w", encoding="utf-8", newline="\n")
    SESS.write("SEAL %s bytes %d CR %d LF %d\n" % (digest, len(raw), cr, lf))
    SESS.flush()
    HASH = digest
    require(digest == EXPECT_LETTER and len(raw) == 47554 and cr == 0 and lf == 358, "letter hash")
    self_raw = open(os.path.join(HERE, "run_split_write.py"), "rb").read()
    emit("SCRIPT %s bytes %d CR %d LF %d" % (
        hashlib.sha256(self_raw).hexdigest(), len(self_raw), self_raw.count(b"\r"), self_raw.count(b"\n")))
    emit("Python %s" % sys.version.split()[0])
    emit("NumPy %s" % np.__version__)
    p_digest, p_raw = sha_file(PROMPT)
    emit("PROMPT %s bytes %d CR %d LF %d" % (p_digest, len(p_raw), p_raw.count(b"\r"), p_raw.count(b"\n")))
    require(p_digest == EXPECT_PROMPT and len(p_raw) == 11910 and p_raw.count(b"\r") == 0 and p_raw.count(b"\n") == 87, "prompt hash")
    emit("NOTE eleven priors are Tom A to K. Elsa scores the same eleven as a second block.")
    emit("NOTE flank distance compares abs(2*count-n)*n_other.")
    emit("NOTE a draw whose start fails is run and left out of the score.")
    emit("NOTE W has a return partner on clean rows only. EC has no partner.")
    gv = g_of(0.94)
    STATE["g094"] = gv
    emit("G 0.94 %.17g" % gv)
    require(abs(gv - G_TARGET) <= TOL, "g")
    arrays = check_files()
    sys.path.insert(0, HERE)
    import SHAPE_LIB as Lmod
    L = Lmod
    require(L.NB == NB, "NB")
    bond_check()
    setting_check()
    tlib = time.time()
    library_check()
    emit("LIBRARY SECONDS %.3f" % (time.time() - tlib))
    parked = arrays["PARKED_3x2_t060.npy"]
    ground = arrays["GROUND_chiralA_H05.npy"]
    t_clean = time.time()
    r_clean = STATE["runs"]
    STATE["clean_ph"] = {}
    for ratio, arms, with_nx in ((MAIN_R, ALL_ARMS, True), (1.0, ALL_ARMS, True),
                                 (0.785, WRITE, True), (0.805, WRITE, True),
                                 (0.78, ("WN",), False), (0.81, ("WN",), False)):
        row = build_clean_row(ratio, arms, parked, ground, with_nx, rkey(ratio) in START_E)
        STATE["clean"].append(row)
        if with_nx:
            STATE["clean_ph"][rkey(ratio)] = row["phases"]
    pace("clean", t_clean, r_clean)
    STATE["seed0"] = seed_of("splitwrite:0")
    STATE["seed29"] = seed_of("splitwrite:29")
    emit("seed splitwrite:0 %d" % STATE["seed0"])
    emit("seed splitwrite:29 %d" % STATE["seed29"])
    for k in range(30):
        STATE["noise"].append(draw_noise(k))
    STATE["xi0"], STATE["eta0"] = STATE["noise"][0]
    emit("XI0 %s" % " ".join(repr(float(x)) for x in STATE["xi0"][:3]))
    emit("ETA0 %s" % " ".join(repr(float(x)) for x in STATE["eta0"][:3]))
    prepared = {}
    for size_i, size in enumerate(SIZES):
        clips = 0
        for k in range(30):
            xi, eta = STATE["noise"][k]
            for ratio in (MAIN_R,) + FLANK_R:
                J, tau, c = scale_draw(xi, eta, size, ratio)
                prepared[(size_i, k, rkey(ratio))] = (J, tau)
                if ratio == MAIN_R:
                    clips += c
        STATE["clips"][size_i] = clips
        emit("CLIP s %.2f %d" % (size, clips))
    batch_means(prepared)
    emit("LETTER0 PASS")
    first = True
    for size_i, size in enumerate(SIZES):
        t0 = time.time()
        r0 = STATE["runs"]
        for k in range(30):
            if first:
                emit("DRAW RELAX 0")
                first = False
            J, tau = prepared[(size_i, k, rkey(MAIN_R))]
            row = run_draw(size_i, k, MAIN_R, J, tau, STATE["clean_ph"][rkey(MAIN_R)], ground, ALL_ARMS)
            STATE["main"][(size_i, k)] = row
        pace("size %.2f" % size, t0, r0)
    counts, ns = [], []
    for size_i in range(5):
        rows = [STATE["main"][(size_i, k)] for k in range(30)]
        n = sum(1 for row in rows if row["scored"])
        count = sum(1 for row in rows if row["write_pass"])
        counts.append(count)
        ns.append(n)
    pick = choose_flank(counts, ns)
    require(pick is not None, "no scored draw at any size")
    STATE["flank_index"] = pick
    dist = []
    for i in range(5):
        dist.append("none" if ns[i] == 0 else "%.17g" % (abs(2 * counts[i] - ns[i]) / ns[i]))
    emit("FLANK SIZE %.2f counts %s n %s dist %s" % (
        SIZES[pick], " ".join(str(c) for c in counts), " ".join(str(n) for n in ns), " ".join(dist)))
    for ratio in FLANK_R:
        t0 = time.time()
        r0 = STATE["runs"]
        for k in range(30):
            J, tau = prepared[(pick, k, rkey(ratio))]
            row = run_draw(pick, k, ratio, J, tau, STATE["clean_ph"][rkey(ratio)], ground, WRITE)
            STATE["flank"][(pick, k, rkey(ratio))] = row
        pace("flank %.3f" % ratio, t0, r0)
    letter2(prepared, ground)
    score_all()
    finish(0)


def self_test():
    import types
    assert isinstance(turn_arm, types.FunctionType)
    assert isinstance(knob_run, types.FunctionType)
    assert isinstance(classify_arm, types.FunctionType)
    assert isinstance(choose_flank, types.FunctionType)
    assert isinstance(is_site_turn, types.FunctionType)
    assert isinstance(loss_sides, types.FunctionType)
    for fn in (turn_arm, knob_run, classify_arm, choose_flank, loss_sides, run_one_arm, build_clean_row):
        for pname in inspect.signature(fn).parameters:
            assert pname != "set"
            assert pname != "do_bisect"
    assert len(KNOB_LAMS) == 15
    assert KNOB_LAMS == [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
    assert KNOB_LAMS.count(0.3) == 2
    assert len(RUNGS) == 63
    assert RUNGS[0] == 0.1
    assert RUNGS[-1] == 2 * math.pi
    assert rkey(0.795) == 795 and rkey(1.0) == 1000 and rkey(0.78) == 780 and rkey(0.81) == 810
    assert abs(g_of(0.94) - G_TARGET) <= TOL
    assert choose_flank([30, 30, 30, 30, 30], [30, 30, 30, 30, 30]) == 4
    assert choose_flank([0, 0, 0, 0, 0], [30, 30, 30, 30, 30]) == 0
    assert choose_flank([30, 30, 0, 0, 0], [30, 30, 30, 30, 30]) == 1
    assert choose_flank([30, 16, 0, 0, 0], [30, 30, 30, 30, 30]) == 1
    assert choose_flank([30, 20, 10, 10, 0], [30, 30, 30, 30, 30]) == 1
    assert choose_flank([28, 15, 15, 0, 0], [30, 30, 30, 30, 30]) == 2
    assert choose_flank([0, 0, 0, 0, 0], [0, 0, 0, 0, 0]) is None
    assert classify_arm("W", (), SEL_L, 0, 1, False, True) == "Pass"
    assert classify_arm("W", (), (), 0, 1, False, True) == "Missed"
    assert classify_arm("W", (), SEL_L, 1, 1, False, True) == "Unclassified"
    assert classify_arm("W", (), SEL_L, 0, 2, False, True) == "Unclassified"
    assert classify_arm("W", (), SEL_L, 0, 1, True, True) == "Unclassified"
    assert classify_arm("W", (), SEL_L, 0, 1, False, False) == "Unclassified"
    assert classify_arm("W", (), SEL_L, 0, 0, False, True) == "No class"
    lost_wn = tuple(sorted(set(N_L) - {1}))
    assert classify_arm("WN", N_L, lost_wn, 0, 1, False, True) == "Lost"
    stray_end = tuple(sorted(set(NX_L) | {7}))
    assert classify_arm("RW", NX_L, stray_end, 0, 1, False, True) == "Stray"
    assert classify_arm("ER", N_L, tuple(sorted(set(COL_L) | {1})), 0, 1, False, True) == "Not erased"
    assert classify_arm("ER", N_L, tuple(sorted(set(COL_L) - {45})), 0, 1, False, True) == "Lost"
    assert classify_arm("W", (), tuple(sorted(set(SEL_L) | {7})), 0, 1, False, True) == "Stray"
    tl, hd = card_ends()
    assert is_site_turn([0] * NB, tl, hd)
    one = [0] * NB
    one[0] = 1
    assert not is_site_turn(one, tl, hd)
    field = [0] * NS
    field[10] = 1
    extra = [field[int(tl[b])] - field[int(hd[b])] for b in range(NB)]
    assert is_site_turn(extra, tl, hd)
    assert extra[18] == -1 and extra[20] == 1 and extra[21] == 1 and extra[285] == -1

    def lab_of(pairs):
        v = np.zeros(NB, dtype=int)
        for b, kk in pairs:
            v[b] = kk
        return v

    fc = faces_of_cell(2, 0)
    steps = [
        ("3.3", lab_of([(2, 1)]), tuple(sorted(fc))),
        ("5.3", lab_of([(4, -1)]), ()),
        ("6.0", lab_of([(5, 1)]), ()),
    ]
    got = loss_sides(tuple(sorted(fc)), steps, local_bname)
    assert len(got) == 1 and got[0]["side"] == "horizontal" and got[0]["rung"] == "5.3"
    assert got[0]["bonds"] == ["H(1,0)", "H(2,0)"]
    steps_v = [
        ("1.0", lab_of([(5, 1)]), tuple(sorted(fc))),
        ("2.0", lab_of([(269, -1)]), ()),
    ]
    got = loss_sides(tuple(sorted(fc)), steps_v, local_bname)
    assert got[0]["side"] == "vertical" and got[0]["bonds"] == ["V(2,0)", "V(2,11)"]
    steps_o = [("1.0", lab_of([(2, 1)]), ())]
    got = loss_sides(tuple(sorted(fc)), steps_o, local_bname)
    assert got[0]["side"] == "other"
    remain = (1,)
    steps_n = [("1.0", lab_of([(2, 1)]), remain), ("Return", lab_of([]), remain)]
    got = loss_sides(tuple(sorted(fc)), steps_n, local_bname)
    assert got[0]["side"] == "other" and got[0]["rung"] is None
    print("SELFTEST PASS")


if __name__ == "__main__":
    if os.environ.get("SPLIT_WRITE_SELFTEST") == "1":
        self_test()
        raise SystemExit(0)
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
        raise SystemExit(1)
