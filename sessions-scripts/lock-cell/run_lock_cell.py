"""Locked cell under noise. Sealed run of PREDICTION_lock_cell_final_v2.md.

Declared new code, in full:
- The lock. Bonds 18, 20, 21 and 285 carry w = 2 on L, LG and LX.
  Every other bond, and all four of those bonds on U, keep w = 1.
  The weights do not change during a run.
- The write and erase pumps on L and U only. Step n, t = n*dt,
  uses a = 2*pi*n/N_RAMP while n < N_RAMP, and
  a = 2*pi*(n - N_HOLD)/N_RAMP while N_HOLD <= n < N_HOLD + N_RAMP.
  Write: A[18] = A0 - a, A[20] = A0 + a.
  Erase: A[18] = A0 + a, A[20] = A0 - a.
  LG and LX stay on A0. After each pump the rows are on A0.
- The step kernel from FOR_GROK_lock_cell_batched.md: grad_rows, chi_rows,
  and TrialNoise. chi_rows also returns the A0 wrap, so label_step can see
  which bonds crossed. The chi formula is the one in that kernel.
- The step loop, the twelve quenches, the classes, the score, and the
  scoped A0 counter. The counter is installed after the card self-test and
  SAME.maps(), the same point as the write-hold run. Those two call chi on
  settings other than A0. Gradient, energy and Hessian calls are not counted.
- Readings stated here:
  - SPEC_centre_lock.md is the Downloads file. Its hash is the one the letter
    names. lab\\centre_lock has the session and does not have a copy of the spec.
  - PREDICTION_write_hold.md in the letter is the sealed file that was run,
    PREDICTION_write_hold (1).md, hash c4651460…861e.
  - The T = 0 check is one row of each arm.
  - A U loss, for the reading, is the first of q0..q10 whose class is not X0.
    qE is the scheduled erase.
  - The replay repeats the write pump in the 200-row batch and does not
    repeat the quenches. The compared state is the unquenched batch.
  - A throwaway numpy Generator(0) checks that blocked draws match
    one-at-a-time draws, including TrialNoise across a block boundary.
    It is not a spec seed.
  - The dt reading uses nfold 1: one fine draw from that blocked buffer
    per fine step.
  - The five-trial cap is a separate cap on each list: the write pair,
    the erase pair, and L's part of the hold.
"""
import datetime
import hashlib
import itertools
import json
import math
import os
import sys
import time
from datetime import timedelta, timezone

os.chdir(r"C:\Users\Georg\Downloads")
sys.path.insert(0, r"C:\Users\Georg\Downloads")
import numpy as np
import drawing_card_v2 as D
import SAME

ET = timezone(timedelta(hours=-5))
LETTER = r"C:\Users\Georg\Downloads\PREDICTION_lock_cell_final_v2.md"
EXPECT_SEAL = "a6e943cf51e0ef5e0477a6de7b5bf46686e3123004a8cb2fe1f878afd522bc7d"
OUT = r"C:\Users\Georg\wren-local\lab\lock_cell"
OUTCOME = os.path.join(OUT, "OUTCOME_lock_cell.md")
SESSION = os.path.join(OUT, "SESSION_lock_cell.md")
JSONL = os.path.join(OUT, "lock_cell_labels.jsonl")
QJSON = os.path.join(OUT, "lock_cell_quench.jsonl")
PI = r"C:\Users\Georg\wren-local\lab\pi_tilt_read\run_pi_tilt_read.py"
FILES = {
    r"C:\Users\Georg\Downloads\drawing_card_v2.py":
        "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    r"C:\Users\Georg\Downloads\SAME.py":
        "93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b",
    PI: "5eba512b3e869cc30d5b41a03301bb98c7b61442b49d9f1cef522d8817fc5d03",
    r"C:\Users\Georg\Downloads\PREDICTION_restore_noise.md":
        "52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755",
    r"C:\Users\Georg\Downloads\PREDICTION_write_hold (1).md":
        "c4651460969f9e21aee64d35976c9ea9f83ff0e5268ed4774ad0d50af2d9861e",
    r"C:\Users\Georg\Downloads\SPEC_centre_lock.md":
        "7190aee48fd11e8a40085d89b9a727c69ba0fa184abb33bea2da76efb945012c",
    r"C:\Users\Georg\wren-local\lab\centre_lock\SESSION_centre_lock.md":
        "e75278046efc4948ea8b50447e33afb996d60769679826d6dc68e9058351f7a2",
    r"C:\Users\Georg\Downloads\GROUND_chiralA_H05.npy":
        "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    r"C:\Users\Georg\Downloads\PARKED_2x2.npy":
        "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857",
}
COPY_EXPECT = {
    "relax": "0ef8d1d53704a6cba9a08c428346a51947e23936ec3af96db4587b8ef10a9cfb",
    "label_step": "5021130938bfedd1b1fc39962c8c40148af56be38d697d5cf5b6bafd910cf66a",
    "classify": "a0164f79fd50119c04a778dfdb2597300a712aae22b2fc2421fd928a1ccd398c",
}
BUF = {
    "ground": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "X0": "7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025",
}
E_X0 = -200.455783854094
E_GROUND = -203.646752981719
E_LOCK_X0 = -200.455757774829
E_LOCK_GROUND = -203.646752981719
X0_SET = [9, 10, 141, 142]
LOCK = (18, 20, 21, 285)
WRITE_PAIR = {(18, -1), (20, 1)}
ERASE_PAIR = {(18, 1), (20, -1)}
DT = 0.005
DT_F = 0.0025
T_NOISE = 0.05
N_RAMP = 24000
N_HOLD = 24000 + 2400000
N_TOTAL = N_HOLD + N_RAMP
N_TRIAL = 50
N_ROW = 200
ARMS = ("L", "U", "LG", "LX")
LOCKED_ARMS = ("L", "LG", "LX")
SKIP_RAW = {"grad", "energy", "hess"}
ENV = {
    "TORCHDYNAMO_DISABLE": "1",
    "OMP_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "NUMEXPR_NUM_THREADS": "1",
    "HF_HUB_OFFLINE": "1",
    "TRANSFORMERS_OFFLINE": "1",
    "CUBLAS_WORKSPACE_CONFIG": ":4096:8",
    "TOKENIZERS_PARALLELISM": "false",
    "PYTHONDONTWRITEBYTECODE": "1",
}

A0 = D.A0
NS = int(D.NS)
NF = int(D.NF)
NB = int(D.NB)
W1 = np.ones(NB, dtype=np.float64)
SEEN = {"chi": 0, "chi_bad": 0, "dset": 0, "dset_bad": 0, "raw": 0, "raw_bad": 0}
T0 = time.time()
SPEC_HASH = None
summary = {"printed": [], "labels": [], "quenches": []}
LABEL_FH = None
QUENCH_FH = None


def p(msg):
    text = str(msg)
    print(text, flush=True)
    summary["printed"].append(text)


def now_et():
    return datetime.datetime.now(ET).strftime("%Y-%m-%d %H:%M:%S -05:00")


def sha_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def file_stats(path):
    raw = open(path, "rb").read()
    return hashlib.sha256(raw).hexdigest(), len(raw), raw.count(b"\r"), raw.count(b"\n")


def seed_of(label):
    digest = hashlib.sha256((SPEC_HASH + ":" + label).encode("utf-8")).hexdigest()
    return int(digest[:16], 16)


def e12(ph):
    return float(D.energy(ph, A0, W1))


def e12s(value):
    return "%.12f" % float(value)


def lock_w(w_l=2.0):
    w = np.ones(NB, dtype=np.float64)
    w[list(LOCK)] = float(w_l)
    return w


def write_A(a, w):
    A = np.array(A0, dtype=np.float64, copy=True)
    A[18] = float(A0[18]) - a
    A[20] = float(A0[20]) + a
    return A, w


def erase_A(a, w):
    A = np.array(A0, dtype=np.float64, copy=True)
    A[18] = float(A0[18]) + a
    A[20] = float(A0[20]) - a
    return A, w


def stop(msg):
    p("STOP " + str(msg))
    summary["stop"] = str(msg)
    for fh in (LABEL_FH, QUENCH_FH):
        try:
            if fh is not None:
                fh.flush()
        except Exception:
            pass
    try:
        write_outputs()
    except Exception as exc:
        print("REPORT FAIL %s" % exc, flush=True)
    raise SystemExit(2)


def slice_hash(path, lo, hi):
    raw = open(path, "rb").read()
    if b"\r" in raw:
        stop("CR in %s" % path)
    lines = raw.split(b"\n")
    chunk = b"\n".join(lines[lo - 1:hi]) + b"\n"
    return hashlib.sha256(chunk).hexdigest()


def verify_copies():
    raw = open(__file__, "rb").read().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    text = raw.decode("utf-8")
    for name, lo, hi in (("relax", 234, 279), ("label_step", 282, 299), ("classify", 302, 322)):
        file_h = slice_hash(PI, lo, hi)
        if file_h != COPY_EXPECT[name]:
            stop("copy hash %s %s" % (name, file_h))
        mark = "# COPY %s " % name
        end = "# END COPY %s" % name
        i = text.find(mark)
        j = text.find(end)
        if i < 0 or j < 0 or j < i:
            stop("embedded copy missing %s" % name)
        body = text[i:j].split("\n", 1)[1]
        body_b = body.encode("utf-8") if body.endswith("\n") else (body + "\n").encode("utf-8")
        if hashlib.sha256(body_b).hexdigest() != file_h:
            stop("embedded copy differs %s" % name)
        p("COPY %s lines %d-%d sha256 %s" % (name, lo, hi, file_h))


def is_A0(A):
    if A is A0:
        return True
    return isinstance(A, np.ndarray) and A.shape == A0.shape and bool(np.array_equal(A, A0))


def install_counters():
    orig_chi, orig_dset, orig_raw = D.chi, D.dset, D.raw

    def chi_checked(ph, A):
        n = int(ph.shape[0]) if getattr(ph, "ndim", 1) == 2 else 1
        SEEN["chi"] += n
        if not is_A0(A):
            SEEN["chi_bad"] += n
        return orig_chi(ph, A)

    def dset_checked(ph, A):
        SEEN["dset"] += 1
        if not is_A0(A):
            SEEN["dset_bad"] += 1
        return orig_dset(ph, A)

    def raw_checked(ph, A):
        if sys._getframe(1).f_code.co_name not in SKIP_RAW:
            n = int(ph.shape[0]) if getattr(ph, "ndim", 1) == 2 else 1
            SEEN["raw"] += n
            if not is_A0(A):
                SEEN["raw_bad"] += n
        return orig_raw(ph, A)

    D.chi, D.dset, D.raw = chi_checked, dset_checked, raw_checked


def seen_bad():
    return any(SEEN[k] for k in ("chi_bad", "dset_bad", "raw_bad"))


def seen_line(tag):
    p("A0 %s chi %d bad %d dset %d bad %d raw %d bad %d" % (
        tag, SEEN["chi"], SEEN["chi_bad"], SEEN["dset"], SEEN["dset_bad"],
        SEEN["raw"], SEEN["raw_bad"]))


# COPY relax lines 234-279 sha256 0ef8d1d53704a6cba9a08c428346a51947e23936ec3af96db4587b8ef10a9cfb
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
# END COPY relax
# COPY label_step lines 282-299 sha256 5021130938bfedd1b1fc39962c8c40148af56be38d697d5cf5b6bafd910cf66a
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
# END COPY label_step
# COPY classify lines 302-322 sha256 a0164f79fd50119c04a778dfdb2597300a712aae22b2fc2421fd928a1ccd398c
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

# END COPY classify


assert D.M == 16
HD = np.asarray(D.HD)
TL = np.asarray(D.TL)
H1 = np.array([np.flatnonzero(HD == s)[0] for s in range(NS)])
H2 = np.array([np.flatnonzero(HD == s)[1] for s in range(NS)])
T1 = np.array([np.flatnonzero(TL == s)[0] for s in range(NS)])
T2 = np.array([np.flatnonzero(TL == s)[1] for s in range(NS)])
FB = np.array([np.flatnonzero(D.FM[:, f]) for f in range(NF)])
FS = np.array([D.FM[FB[f], f] for f in range(NF)])
C16 = 0.5 * D.H_PARK * D.M


def grad_rows(PH, A, W):
    th = PH[:, HD] - PH[:, TL] - A
    u = 0.5 - 0.5 * np.cos(th)
    u2 = u * u
    u4 = u2 * u2
    u8 = u4 * u4
    d = np.sin(th) * (1.0 + C16 * W * (u8 * u4 * u2 * u))
    return d[:, H1] + d[:, H2] - d[:, T1] - d[:, T2]


def chi_rows(PH):
    n = int(PH.shape[0])
    SEEN["chi"] += n
    SEEN["raw"] += n
    wr = D.wrap(PH[:, HD] - PH[:, TL] - A0)
    chi = np.rint((wr[:, FB] * FS).sum(axis=2) / np.pi).astype(int)
    return wr, chi


class TrialNoise:
    BLOCK = 4096

    def __init__(self, seeds, T, dt_f):
        self.g = [np.random.default_rng(s) for s in seeds]
        self.s = np.sqrt(2.0 * T * dt_f)
        self.buf = None
        self.pos = self.BLOCK

    def _fill(self):
        self.buf = np.stack([g.standard_normal((self.BLOCK, NS)) for g in self.g])
        self.pos = 0

    def coarse(self):
        if self.pos == self.BLOCK:
            self._fill()
        x = self.s * self.buf[:, self.pos] + self.s * self.buf[:, self.pos + 1]
        self.pos += 2
        return x

    def one(self):
        if self.pos == self.BLOCK:
            self._fill()
        x = self.s * self.buf[:, self.pos]
        self.pos += 1
        return x


def check_blocked_equals_scalar():
    rng_a = np.random.default_rng(0)
    rng_b = np.random.default_rng(0)
    block = rng_a.standard_normal((8, NS))
    scalar = np.vstack([rng_b.standard_normal(NS) for _ in range(8)])
    gap = float(np.max(np.abs(block - scalar)))
    p("STREAM blocked_equals_scalar %s maxabs %.3e" % (gap == 0.0, gap))
    if gap != 0.0:
        stop("blocked draws differ")
    # Generator(0) only. Not a spec seed. Cross one block refill.
    tn = TrialNoise([0], T_NOISE, DT_F)
    fresh = np.random.default_rng(0)
    scale = np.sqrt(2.0 * T_NOISE * DT_F)
    gap2 = 0.0
    n_dt = (TrialNoise.BLOCK + 2) // 2
    for _ in range(n_dt):
        got = tn.coarse()[0]
        acc = scale * fresh.standard_normal(NS) + scale * fresh.standard_normal(NS)
        gap2 = max(gap2, float(np.max(np.abs(got - acc))))
    p("STREAM trialnoise_equals_scalar %s maxabs %.3e dt_steps %d" % (gap2 == 0.0, gap2, n_dt))
    if gap2 != 0.0:
        stop("trialnoise draws differ")


def fmt_pairs(pairs):
    if not pairs:
        return "none"
    return " ".join("%s k=%+d" % (D.bond_name(b), int(k)) for b, k in pairs)


def class_of(ph, ok, index, zero):
    energy = e12(ph)
    cells = [int(i) for i in D.dset(ph, A0)]
    if (not ok) or index is None or index >= 1 or zero is None or zero >= 2:
        return "Unclassified", energy, cells
    if cells == X0_SET and abs(energy - E_X0) < 1e-9:
        return "X0", energy, cells
    if cells == [] and abs(energy - E_GROUND) < 1e-9:
        return "Ground", energy, cells
    return "Other", energy, cells


def quench_one(ph):
    ph2, steps, ok, events, max_raw, _max_dw = relax(D, ph, A0, W1, A0)
    crossings, chi_fail, _thr, cut_ok = classify(D, events, max_raw)
    groups = {}
    order = []
    failed = bool(chi_fail or not cut_ok)
    for c in crossings:
        if c.get("fail") or "bond" not in c:
            failed = True
            continue
        key = (id(c["pre"]), id(c["post"]))
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append((int(c["bond"]), int(c["k"])))
    grouped = [groups[key] for key in order]
    if ok:
        index, zero = D.index_zero(ph2, A0, W1)
    else:
        index, zero = None, None
    return {
        "ph": ph2, "steps": steps, "ok": ok, "failed": failed,
        "groups": grouped, "index": index, "zero": zero,
    }


def settle_one(ph, tag, energy, cells):
    out = quench_one(ph)
    if out["groups"] or out["failed"] or not out["ok"]:
        stop("settle %s" % tag)
    name, got_e, got_c = class_of(out["ph"], True, out["index"], out["zero"])
    p("SETTLE %s steps %d E %s set %s class %s index %s zero %s" % (
        tag, out["steps"], e12s(got_e), got_c, name, out["index"], out["zero"]))
    if name != tag or abs(got_e - energy) >= 1e-9 or got_c != cells:
        stop("settle class %s" % tag)
    if out["index"] != 0 or out["zero"] != 1:
        stop("settle mode %s" % tag)
    return out["ph"]


def record_label(item):
    item["arm"] = str(item["arm"])
    summary["labels"].append(item)
    if LABEL_FH is not None:
        LABEL_FH.write(json.dumps(item) + "\n")


def phase_of(n, n_ramp, n_hold):
    if n < n_ramp:
        return "write"
    if n_hold <= n < n_hold + n_ramp:
        return "erase"
    return "hold"


def integrate(PH, W, noise, dt, n_ramp, n_hold, n_total, quench_steps, save_steps,
              pump_rows, arm_of, trial_of, tag, nfold, keep_noise, track=None):
    if PH.dtype != np.float64 or not PH.flags.c_contiguous:
        PH = np.ascontiguousarray(PH, dtype=np.float64)
    n_row = PH.shape[0]
    quench_at = set(int(s) for s in quench_steps)
    save_at = set(int(s) for s in save_steps)
    wr, chi = chi_rows(PH)
    chi0 = chi.copy()
    winds = np.zeros((n_row, NF), dtype=np.int64)
    unusable = np.zeros(n_row, dtype=bool)
    saved = {}
    step = 0
    next_mark = 10000
    while step < n_total:
        n = step
        A = np.broadcast_to(A0, (n_row, NB)).copy()
        if pump_rows.any() and (n < n_ramp or n_hold <= n < n_hold + n_ramp):
            if n < n_ramp:
                a = (2.0 * np.pi * n) / float(n_ramp)
                sign = -1.0
            else:
                a = (2.0 * np.pi * (n - n_hold)) / float(n_ramp)
                sign = 1.0
            A[pump_rows, 18] = A0[18] + sign * a
            A[pump_rows, 20] = A0[20] - sign * a
        g = grad_rows(PH, A, W)
        if noise is None:
            inc = 0.0
        elif nfold == 2:
            inc = noise.coarse()
            if keep_noise is not None and step < keep_noise.shape[0]:
                keep_noise[step, 0, :] = inc[0]
                keep_noise[step, 1, :] = inc[1]
            inc = inc[trial_of]
        else:
            inc = noise.one()[trial_of]
        PH_new = PH - dt * g + inc
        wr1, chi1 = chi_rows(PH_new)
        if track is not None and n < n_ramp:
            diff = chi1[:100] != track["GCHI"]
            hit = diff[:, track["mask"]].all(axis=1) & (diff.sum(axis=1) == 4)
            for r in np.flatnonzero(hit):
                if track["first"][r] < 0:
                    track["first"][r] = step + 1
        changed = np.flatnonzero(np.any(chi1 != chi, axis=1))
        phase = phase_of(n, n_ramp, n_hold)
        for r in changed:
            dw = wr1[r] - wr[r]
            bonds = [int(b) for b in np.flatnonzero(np.abs(dw) > np.pi)]
            dchi = chi1[r] - chi[r]
            lab = label_step(D, bonds, dchi)
            if lab is None:
                unusable[r] = True
                record_label({
                    "tag": tag, "arm": arm_of[r], "trial": int(trial_of[r]),
                    "step": int(step + 1), "t": (step + 1) * dt, "phase": phase,
                    "fail": 1, "multi": 0, "pairs": [],
                })
                continue
            pairs = [(int(b), int(k)) for b, k in lab]
            for b, k in pairs:
                winds[r] += D.wind(b, k)
            item = {
                "tag": tag, "arm": arm_of[r], "trial": int(trial_of[r]),
                "step": int(step + 1), "t": (step + 1) * dt, "phase": phase,
                "fail": 0, "multi": int(len(pairs) > 1), "pairs": pairs,
            }
            record_label(item)
        if not np.array_equal(winds, (chi1 - chi0).astype(np.int64)):
            bad = np.flatnonzero(np.any(winds != (chi1 - chi0).astype(np.int64), axis=1))
            unusable[bad] = True
        PH = PH_new
        wr = wr1
        chi = chi1
        step += 1
        if step in save_at:
            saved[step] = PH.copy()
        if step in quench_at:
            p("PROGRESS %s quench step %d wall %.1f" % (tag, step, time.time() - T0))
            for r in range(n_row):
                q = quench_one(PH[r])
                run_ok = bool(np.array_equal(winds[r], (chi[r] - chi0[r]).astype(np.int64)))
                if not run_ok:
                    unusable[r] = True
                q_wind = np.zeros(NF, dtype=np.int64)
                q_fail = bool(q["failed"])
                for group in q["groups"]:
                    for b, k in group:
                        q_wind += D.wind(int(b), int(k))
                    record_label({
                        "tag": tag, "arm": str(arm_of[r]), "trial": int(trial_of[r]),
                        "step": int(step), "t": step * dt, "phase": "quench",
                        "fail": int(q_fail), "multi": int(len(group) > 1),
                        "pairs": [[int(b), int(k)] for b, k in group],
                    })
                q_chi = D.chi(q["ph"], A0) - D.chi(PH[r], A0)
                q_ok = (not q_fail) and bool(np.array_equal(q_wind, q_chi.astype(np.int64)))
                if not q_ok:
                    unusable[r] = True
                name, energy, cells = class_of(q["ph"], q["ok"], q["index"], q["zero"])
                rec = {
                    "tag": tag, "arm": str(arm_of[r]), "trial": int(trial_of[r]),
                    "step": int(step), "class": name, "E": energy, "set": cells,
                    "unusable": int(unusable[r]), "quench_steps": int(q["steps"]),
                    "chi_sum": bool(run_ok and q_ok),
                }
                summary["quenches"].append(rec)
                if QUENCH_FH is not None:
                    QUENCH_FH.write(json.dumps(rec) + "\n")
                p("CLASS %s arm %s trial %d step %d %s E %s set %s unusable %d" % (
                    tag, arm_of[r], int(trial_of[r]), step, name, e12s(energy),
                    cells, int(unusable[r])))
            if QUENCH_FH is not None:
                QUENCH_FH.flush()
            if LABEL_FH is not None:
                LABEL_FH.flush()
        if step >= next_mark or step == n_total:
            p("PROGRESS %s step %d/%d wall %.1f" % (tag, step, n_total, time.time() - T0))
            next_mark = step + 10000
    return {"ph": PH, "saved": saved, "unusable": unusable, "chi": chi,
            "first": None if track is None else track["first"]}


def qname_list(steps, n_ramp, n_hold):
    names = []
    for s in steps:
        if s == n_ramp:
            names.append("q0")
        elif s == n_hold + n_ramp:
            names.append("qE")
        else:
            # Hold quenches are 240000 steps apart after q0.
            m = (s - n_ramp) // 240000
            names.append("q%d" % m)
    return names


def pair_match(items, expected):
    got = []
    for item in items:
        if item.get("fail"):
            return False
        got.append((item["step"], tuple(tuple(x) for x in item["pairs"])))
    flat = []
    for _step, pairs in got:
        flat.extend(pairs)
    if set(flat) != expected or len(flat) != len(expected):
        return False
    if len(got) == 1 and set(got[0][1]) == expected:
        return True
    if len(got) == 2 and abs(got[0][0] - got[1][0]) == 1:
        return True
    return False


def k_lock_rest(ground, x0):
    w = lock_w(2.0)
    for tag, src, e_lock, e_park, cells in (
            ("ground", ground, E_LOCK_GROUND, E_GROUND, []),
            ("X0", x0, E_LOCK_X0, E_X0, X0_SET)):
        ph, steps, ok, events, _max_raw, _ = relax(D, src, A0, w, A0)
        _cross, chi_fail, _thr, cut_ok = classify(D, events, _max_raw)
        if events or chi_fail or not cut_ok or not ok:
            stop("lock rest %s" % tag)
        index, zero = D.index_zero(ph, A0, w)
        energy = float(D.energy(ph, A0, w))
        got = [int(i) for i in D.dset(ph, A0)]
        p("LOCKREST %s steps %d E %s set %s index %s zero %s" % (
            tag, steps, e12s(energy), got, index, zero))
        if abs(energy - e_lock) >= 1e-9 or got != cells or index != 0 or zero != 1:
            stop("lock rest value %s" % tag)
        ph2, steps2, ok2, events2, max_raw2, _ = relax(D, ph, A0, W1, A0)
        if events2 or not ok2:
            stop("release %s" % tag)
        rel = e12(ph2)
        got2 = [int(i) for i in D.dset(ph2, A0)]
        p("RELEASE %s steps %d E %s set %s" % (tag, steps2, e12s(rel), got2))
        if abs(rel - e_park) >= 1e-9 or got2 != cells:
            stop("release value %s" % tag)


def k_grad(ground, x0):
    rng = np.random.default_rng(seed_of("check:grad"))
    rows = [np.array(ground, dtype=np.float64, copy=True), np.array(x0, dtype=np.float64, copy=True)]
    for base in (ground, x0):
        for _ in range(4):
            rows.append(np.array(base, dtype=np.float64) + 0.1 * rng.standard_normal(NS))
    batch = np.vstack(rows)
    w_lock = lock_w(2.0)
    settings = [("parked", A0, W1), ("lock2", A0, w_lock)]
    for a in (0.5 * np.pi, np.pi, 1.5 * np.pi):
        for locked in (True, False):
            w = w_lock if locked else W1
            A, w = write_A(a, w)
            settings.append(("write a=%.6f lock=%d" % (a, int(locked)), A, w))
            A, w = erase_A(a, w_lock if locked else W1)
            settings.append(("erase a=%.6f lock=%d" % (a, int(locked)), A, w))
    p("KGRAD rows %d settings %d" % (batch.shape[0], len(settings)))
    for name, A, w in settings:
        A_rows = np.broadcast_to(A, (batch.shape[0], NB)).copy()
        W_rows = np.broadcast_to(w, (batch.shape[0], NB)).copy()
        got = grad_rows(batch, A_rows, W_rows)
        gap = 0.0
        for i in range(batch.shape[0]):
            gap = max(gap, float(np.max(np.abs(got[i] - D.grad(batch[i], A, w)))))
        _wr, chi_b = chi_rows(batch)
        chi_ok = True
        for i in range(batch.shape[0]):
            if not np.array_equal(chi_b[i], D.chi(batch[i], A0)):
                chi_ok = False
        p("KGRAD %s maxabs %.3e chi_equal %s" % (name, gap, chi_ok))
        if gap > 1e-9 or not chi_ok:
            stop("KGRAD %s" % name)


def arm_rows(names, n_trial):
    arm_of = []
    trial_of = []
    for name in names:
        for t in range(n_trial):
            arm_of.append(name)
            trial_of.append(t)
    return np.array(arm_of), np.array(trial_of, dtype=int)


def make_batch(ground, x0):
    PH = np.empty((N_ROW, NS), dtype=np.float64)
    PH[0:50] = ground
    PH[50:100] = ground
    PH[100:150] = ground
    PH[150:200] = x0
    W = np.ones((N_ROW, NB), dtype=np.float64)
    W[np.r_[0:50, 100:200][:, None], list(LOCK)] = 2.0
    pump = np.zeros(N_ROW, dtype=bool)
    pump[:100] = True
    arm_of, trial_of = arm_rows(ARMS, N_TRIAL)
    return PH, W, pump, arm_of, trial_of


def run_t0(ground, x0):
    PH = np.vstack([ground, ground, ground, x0]).astype(np.float64)
    W = np.ones((4, NB), dtype=np.float64)
    W[np.array([0, 2, 3])[:, None], list(LOCK)] = 2.0
    pump = np.array([True, True, False, False])
    arm_of = np.array(["L", "U", "LG", "LX"])
    trial_of = np.zeros(4, dtype=int)
    n_hold = N_RAMP + 240000
    n_total = n_hold + N_RAMP
    steps = [N_RAMP, n_hold, n_total]
    p("T0 START steps %s" % " ".join(str(s) for s in steps))
    out = integrate(
        PH, W, None, DT, N_RAMP, n_hold, n_total, steps, [],
        pump, arm_of, trial_of, "t0", 2, None)
    labels = [item for item in summary["labels"] if item["tag"] == "t0" and item["phase"] != "quench"]
    quench = [item for item in summary["quenches"] if item["tag"] == "t0"]
    by_arm = {name: [] for name in ARMS}
    for item in labels:
        by_arm[item["arm"]].append(item)
    ok = True
    for name in ("L", "U"):
        write = [item for item in by_arm[name] if item["phase"] == "write"]
        hold = [item for item in by_arm[name] if item["phase"] == "hold"]
        erase = [item for item in by_arm[name] if item["phase"] == "erase"]
        w_ok = pair_match(write, WRITE_PAIR)
        e_ok = pair_match(erase, ERASE_PAIR)
        p("T0 %s write_ok %s hold_n %d erase_ok %s" % (name, w_ok, len(hold), e_ok))
        p("T0 %s write %s" % (name, " | ".join(
            "t %.3f %s" % (item["t"], fmt_pairs(item["pairs"])) for item in write)))
        p("T0 %s erase %s" % (name, " | ".join(
            "t %.3f %s" % (item["t"], fmt_pairs(item["pairs"])) for item in erase)))
        if hold or not w_ok or not e_ok:
            ok = False
    for name in ("LG", "LX"):
        p("T0 %s run_labels %d" % (name, len(by_arm[name])))
        if by_arm[name]:
            ok = False
    want = {
        ("L", N_RAMP): "X0", ("L", n_hold): "X0", ("L", n_total): "Ground",
        ("U", N_RAMP): "X0", ("U", n_hold): "X0", ("U", n_total): "Ground",
        ("LG", N_RAMP): "Ground", ("LG", n_hold): "Ground", ("LG", n_total): "Ground",
        ("LX", N_RAMP): "X0", ("LX", n_hold): "X0", ("LX", n_total): "X0",
    }
    for rec in quench:
        exp = want[(rec["arm"], rec["step"])]
        p("T0 CLASS %s step %d %s E %s expect %s" % (
            rec["arm"], rec["step"], rec["class"], e12s(rec["E"]), exp))
        if rec["class"] != exp:
            ok = False
    if not ok:
        stop("T0")
    p("T0 PASS")
    return out


def binom_tail(k, n):
    den = 1 << n
    if k <= 0:
        num = den
    elif k > n:
        num = 0
    else:
        num = sum(math.comb(n, i) for i in range(k, n + 1))
    below = num * 100 < den
    return num, den, below


def records(tag, arm, step):
    return [r for r in summary["quenches"]
            if r["tag"] == tag and r["arm"] == arm and r["step"] == step]


def score_run():
    q_steps = [N_RAMP + 240000 * m for m in range(11)] + [N_TOTAL]
    names = qname_list(q_steps, N_RAMP, N_HOLD)
    lines = []
    # counts
    for name in ARMS:
        for qn, st in zip(names, q_steps):
            rows = records("run", name, st)
            c = {"X0": 0, "Ground": 0, "Other": 0, "Unclassified": 0}
            for r in rows:
                c[r["class"]] = c.get(r["class"], 0) + 1
            lines.append("COUNT %s %s X0 %d Ground %d Other %d Unclassified %d" % (
                name, qn, c["X0"], c["Ground"], c["Other"], c["Unclassified"]))
            for r in rows:
                if r["class"] in ("Other", "Unclassified"):
                    lines.append("DETAIL %s %s trial %d %s E %s set %s unusable %d" % (
                        name, qn, r["trial"], r["class"], e12s(r["E"]), r["set"], r["unusable"]))
    by = {}
    for name in ARMS:
        by[name] = {}
        for qn, st in zip(names, q_steps):
            by[name][qn] = {r["trial"]: r for r in records("run", name, st)}

    def bad(rec):
        return rec is None or rec["unusable"] or rec["class"] == "Unclassified"

    write_out = []
    w_trials = []
    wp_trials = []
    miss_w = []
    for t in range(N_TRIAL):
        L = by["L"]["q0"][t]
        G = by["LG"]["q0"][t]
        if bad(L) or bad(G):
            why = []
            if L["unusable"] or G["unusable"]:
                why.append("unusable")
            if L["class"] == "Unclassified" or G["class"] == "Unclassified":
                why.append("Unclassified")
            write_out.append((t, "+".join(why) or "excluded"))
            continue
        if L["class"] == "X0" and G["class"] != "X0":
            w_trials.append(t)
        elif L["class"] != "X0" and G["class"] == "X0":
            wp_trials.append(t)
        if L["class"] != "X0":
            miss_w.append(t)
    n_w = len(w_trials) + len(wp_trials)
    num_w, den_w, below_w = binom_tail(len(w_trials), n_w) if n_w else (1, 1, False)
    both = []
    neither = []
    for t in range(N_TRIAL):
        if any(t == x[0] for x in write_out):
            continue
        L = by["L"]["q0"][t]
        G = by["LG"]["q0"][t]
        if L["class"] == "X0" and G["class"] == "X0":
            both.append(t)
        elif L["class"] != "X0" and G["class"] != "X0":
            neither.append(t)
    scored_w = [t for t in range(N_TRIAL) if all(t != x[0] for x in write_out)]
    write_confirmed = (
        all(by["L"]["q0"][t]["class"] == "X0" for t in scored_w)
        and len(w_trials) > len(wp_trials)
        and below_w
        and len(scored_w) > 0)
    lines.append("WRITE w %d wprime %d n %d tail %d/%d below %s" % (
        len(w_trials), len(wp_trials), n_w, num_w, den_w, below_w))
    lines.append("WRITE trials %s" % w_trials)
    lines.append("WRITE reverse %s" % wp_trials)
    lines.append("WRITE both_X0 %s" % both)
    lines.append("WRITE neither %s" % neither)
    lines.append("WRITE excluded %s" % write_out)
    lines.append("WRITE miss %s" % miss_w)

    # L's part and h
    lpart_out = []
    lpart = []
    h_trials = []
    h_out = []
    miss_h = []
    for t in range(N_TRIAL):
        L0 = by["L"]["q0"][t]
        if L0["class"] != "X0":
            continue
        reasons = []
        if L0["unusable"]:
            reasons.append("unusable")
        for qn in ["q%d" % m for m in range(1, 11)]:
            rec = by["L"][qn][t]
            if rec["unusable"]:
                reasons.append("unusable")
            if rec["class"] == "Unclassified":
                reasons.append("Unclassified@" + qn)
        if reasons:
            lpart_out.append((t, "+".join(sorted(set(reasons)))))
            continue
        lpart.append(t)
        held = all(by["L"]["q%d" % m][t]["class"] == "X0" for m in range(1, 11))
        if not held:
            miss_h.append(t)
        U0 = by["U"]["q0"][t]
        U10 = by["U"]["q10"][t]
        if U0["class"] != "X0":
            h_out.append((t, "U not X0 at q0"))
        elif U10["unusable"] or U10["class"] == "Unclassified":
            h_out.append((t, "U unusable" if U10["unusable"] else "U Unclassified at q10"))
        elif U10["class"] != "X0":
            h_trials.append(t)
    lpart_holds = len(miss_h) == 0
    h = len(h_trials)
    hold_confirmed = lpart_holds and h >= 7
    lines.append("HOLD lpart %d holds %s h %d tail 1/%d" % (
        len(lpart), lpart_holds, h, 1 << h if h < 63 else 0))
    lines.append("HOLD lpart_trials %s" % lpart)
    lines.append("HOLD h_trials %s" % h_trials)
    lines.append("HOLD lpart_excluded %s" % lpart_out)
    lines.append("HOLD h_excluded %s" % h_out)
    lines.append("HOLD miss %s" % miss_h)

    erase_out = []
    e_trials = []
    ep_trials = []
    miss_e = []
    both_e = []
    neither_e = []
    for t in range(N_TRIAL):
        L = by["L"]["qE"][t]
        X = by["LX"]["qE"][t]
        if bad(L) or bad(X):
            why = []
            if L["unusable"] or X["unusable"]:
                why.append("unusable")
            if L["class"] == "Unclassified" or X["class"] == "Unclassified":
                why.append("Unclassified")
            erase_out.append((t, "+".join(why) or "excluded"))
            continue
        if L["class"] == "Ground" and X["class"] != "Ground":
            e_trials.append(t)
        elif L["class"] != "Ground" and X["class"] == "Ground":
            ep_trials.append(t)
        elif L["class"] == "Ground" and X["class"] == "Ground":
            both_e.append(t)
        else:
            neither_e.append(t)
        if L["class"] != "Ground":
            miss_e.append(t)
    n_e = len(e_trials) + len(ep_trials)
    num_e, den_e, below_e = binom_tail(len(e_trials), n_e) if n_e else (1, 1, False)
    scored_e = [t for t in range(N_TRIAL) if all(t != x[0] for x in erase_out)]
    erase_confirmed = (
        all(by["L"]["qE"][t]["class"] == "Ground" for t in scored_e)
        and len(e_trials) > len(ep_trials)
        and below_e
        and len(scored_e) > 0)
    lines.append("ERASE e %d eprime %d n %d tail %d/%d below %s" % (
        len(e_trials), len(ep_trials), n_e, num_e, den_e, below_e))
    lines.append("ERASE trials %s" % e_trials)
    lines.append("ERASE reverse %s" % ep_trials)
    lines.append("ERASE both_ground %s" % both_e)
    lines.append("ERASE neither %s" % neither_e)
    lines.append("ERASE excluded %s" % erase_out)
    lines.append("ERASE miss %s" % miss_e)

    fail_reasons = []
    if miss_w:
        fail_reasons.append("write miss %s" % miss_w)
    if miss_h:
        fail_reasons.append("hold miss %s" % miss_h)
    if miss_e:
        fail_reasons.append("erase miss %s" % miss_e)
    if n_w >= 10 and len(wp_trials) >= len(w_trials):
        fail_reasons.append("write control")
    if n_e >= 10 and len(ep_trials) >= len(e_trials):
        fail_reasons.append("erase control")
    excl_ok = len(write_out) <= 5 and len(erase_out) <= 5 and len(lpart_out) <= 5
    if fail_reasons:
        verdict = "FAIL"
    elif write_confirmed and hold_confirmed and erase_confirmed and excl_ok:
        verdict = "PASS"
    else:
        verdict = "INCONCLUSIVE"
    lines.append("CONFIRMED write %s hold %s erase %s exclusions_at_most_5 %s" % (
        write_confirmed, hold_confirmed, erase_confirmed, excl_ok))
    lines.append("VERDICT %s %s" % (verdict, "; ".join(fail_reasons)))
    lines.append("SUCCESSOR none")
    return lines, verdict, by, names, q_steps


def priors(by, names, q_steps):
    lines = []
    # same bit
    miss = []
    for t in range(N_TRIAL):
        if by["L"]["q0"][t]["class"] == "X0" and by["LX"]["q0"][t]["class"] == "X0":
            for qn in ["q%d" % m for m in range(1, 11)]:
                if by["L"][qn][t]["class"] != by["LX"][qn][t]["class"]:
                    miss.append(t)
                    break
    lines.append("PRIOR same_bit %s miss %s" % ("HIT" if not miss else "MISS", miss))
    # lock writes nothing
    lg_miss = [t for t in range(N_TRIAL)
               if any(by["LG"][qn][t]["class"] != "Ground" for qn in names)]
    lines.append("PRIOR lock_writes_nothing %s miss %s" % ("HIT" if not lg_miss else "MISS", lg_miss))
    # locked bonds in the hold, and LX's whole run
    def run_labels(arm, phase=None):
        out = []
        for item in summary["labels"]:
            if item["tag"] != "run" or item["arm"] != arm or item.get("phase") == "quench":
                continue
            if phase is not None and item["phase"] != phase:
                continue
            out.append(item)
        return out
    hold_hit = []
    for item in run_labels("L", "hold"):
        for b, k in item["pairs"]:
            if b in LOCK:
                hold_hit.append(item)
                break
    lx_hit = []
    for item in run_labels("LX"):
        for b, k in item["pairs"]:
            if b in LOCK:
                lx_hit.append(item)
                break
    lines.append("PRIOR locked_bond_hold %s L_hold %d LX_run %d" % (
        "HIT" if not hold_hit and not lx_hit else "MISS", len(hold_hit), len(lx_hit)))
    # pumps through the wire pair: nonzero net only on 18 and 20
    pump_miss = []
    for arm in ("L", "U"):
        for phase in ("write", "erase"):
            for t in range(N_TRIAL):
                net = {}
                for item in run_labels(arm, phase):
                    if item["trial"] != t or item.get("fail"):
                        continue
                    for b, k in item["pairs"]:
                        net[b] = net.get(b, 0) + int(k)
                nonzero = [b for b, k in net.items() if k != 0]
                if any(b not in (18, 20) for b in nonzero):
                    pump_miss.append((arm, phase, t, nonzero))
    lines.append("PRIOR wire_pair %s miss %s" % ("HIT" if not pump_miss else "MISS", pump_miss))
    other = [t for t in range(N_TRIAL) for qn in names if by["U"][qn][t]["class"] == "Other"]
    lines.append("PRIOR U_losses_ground %s other %s" % ("HIT" if not other else "MISS", other))
    u_miss = [t for t in range(N_TRIAL)
              if by["U"]["q0"][t]["class"] != "X0" or by["U"]["qE"][t]["class"] != "Ground"]
    lines.append("PRIOR U_write_erase %s miss %s" % ("HIT" if not u_miss else "MISS", u_miss))
    return lines


def readings(by, names, q_steps):
    lines = []
    # U losses on q0..q10
    qn = ["q%d" % m for m in range(11)]
    steps = {names[i]: q_steps[i] for i in range(len(names))}
    for t in range(N_TRIAL):
        first = None
        for name in qn:
            if by["U"][name][t]["class"] != "X0":
                first = name
                break
        if first is None:
            continue
        hi = steps[first]
        lo = 0 if first == "q0" else steps["q%d" % (int(first[1:]) - 1)]
        net = {b: 0 for b in LOCK}
        for item in summary["labels"]:
            if item["tag"] != "run" or item["arm"] != "U" or item["trial"] != t:
                continue
            if item.get("phase") == "quench":
                continue
            if not (lo < item["step"] <= hi):
                continue
            for b, k in item["pairs"]:
                if b in net:
                    net[b] += int(k)
        bits = " ".join("%d:%+d" % (b, net[b]) for b in LOCK)
        lines.append("ULOST trial %d %s class %s net %s" % (
            t, first, by["U"][first][t]["class"], bits))
    # first write-pump step whose set is X0
    return lines


def label_tallies():
    lines = []
    tally = {}
    for item in summary["labels"]:
        if item["tag"] != "run":
            continue
        kind = "quench" if item.get("phase") == "quench" else "run"
        for b, k in item["pairs"]:
            key = (item["arm"], kind, item["phase"] if kind == "run" else "quench",
                   int(b), int(k))
            tally[key] = tally.get(key, 0) + 1
    for key in sorted(tally):
        arm, kind, phase, b, k = key
        lines.append("TALLY %s %s %s %s k=%+d n %d" % (
            arm, kind, phase, D.bond_name(b), k, tally[key]))
    n_lock = 0
    for item in summary["labels"]:
        if item["tag"] != "run" or item["arm"] not in LOCKED_ARMS:
            continue
        for b, k in item["pairs"]:
            if b in LOCK:
                n_lock += 1
                lines.append("LOCKLABEL arm %s trial %d t %.6f %s k=%+d multi %d phase %s" % (
                    item["arm"], item["trial"], item["t"], D.bond_name(b), int(k),
                    int(item["multi"]), item["phase"]))
    lines.append("LOCKLABEL count %d" % n_lock)
    return lines


def first_x0_lines(first):
    lines = []
    for arm, offset in (("L", 0), ("U", 50)):
        for t in range(N_TRIAL):
            step = int(first[offset + t])
            if step < 0:
                lines.append("FIRSTX0 %s trial %d none" % (arm, t))
            else:
                lines.append("FIRSTX0 %s trial %d step %d t %.3f" % (arm, t, step, step * DT))
    return lines


def pump_nets():
    lines = []
    for arm in ("L", "U"):
        for phase in ("write", "erase"):
            for t in range(N_TRIAL):
                net = {}
                for item in summary["labels"]:
                    if item["tag"] != "run" or item["arm"] != arm or item["trial"] != t:
                        continue
                    if item.get("phase") != phase:
                        continue
                    for b, k in item["pairs"]:
                        net[b] = net.get(b, 0) + int(k)
                text = " ".join("%s:%+d" % (D.bond_name(b), net[b]) for b in sorted(net) if net[b])
                lines.append("PUMPNET %s %s trial %d %s" % (arm, phase, t, text or "none"))
    return lines


def write_outputs():
    report = summary.get("report", [])
    body = ["# Outcome — locked cell", "",
            "Sealed run of PREDICTION_lock_cell_final_v2.md.",
            "Seal %s." % SPEC_HASH,
            "Script %s." % summary.get("script"),
            "ET %s." % now_et(),
            ""]
    body.extend(report)
    body.append("")
    summary["wall"] = time.time() - T0
    body.append("Wall %.3f s." % summary["wall"])
    body.append("")
    body.append("File hashes are the FILE lines on stdout, printed after this file was closed.")
    body.append("")
    open(OUTCOME, "w", encoding="utf-8", newline="\n").write("\n".join(body))
    sess = ["# Session log — locked cell", "",
            "Seal %s." % SPEC_HASH,
            "Script %s." % summary.get("script"),
            "ET %s." % now_et(),
            ""]
    sess.extend(summary.get("printed", []))
    for row in report:
        if row not in summary.get("printed", []):
            sess.append(row)
    sess.append("")
    sess.append("Wall %.3f s." % summary["wall"])
    sess.append("")
    sess.append("File hashes are the FILE lines on stdout, printed after this file was closed.")
    sess.append("")
    open(SESSION, "w", encoding="utf-8", newline="\n").write("\n".join(sess))


def main():
    global SPEC_HASH, LABEL_FH, QUENCH_FH
    digest, nbyte, cr, lf = file_stats(LETTER)
    p("FILE SPEC %s bytes %d CR %d LF %d" % (digest, nbyte, cr, lf))
    if digest != EXPECT_SEAL or nbyte != 19474 or cr != 0:
        stop("seal hash")
    SPEC_HASH = digest
    summary["script"] = sha_file(__file__)
    p("SCRIPT %s" % summary["script"])
    if sys.version.split()[0] != "3.12.10":
        stop("python %s" % sys.version)
    if np.__version__ != "2.5.3":
        stop("numpy %s" % np.__version__)
    p("Python %s numpy %s" % (sys.version.split()[0], np.__version__))
    if "scipy" in sys.modules:
        stop("scipy imported")
    p("SciPy not imported")
    for key, val in ENV.items():
        if os.environ.get(key) != val:
            stop("env %s" % key)
    for bond, name in ((18, "H(9,0)"), (20, "H(10,0)"), (21, "V(10,0)"), (285, "V(10,11)")):
        if D.bond_name(bond) != name:
            stop("bond %s" % bond)
    p("LOCK bonds 18 H(9,0), 20 H(10,0), 21 V(10,0), 285 V(10,11), w = 2")
    verify_copies()
    for path, expect in FILES.items():
        got = sha_file(path)
        p("FILE %s %s" % (path, got))
        if got != expect:
            stop("file hash %s" % path)
    card = D.selftest(r"C:\Users\Georg\Downloads")
    nfail = sum(1 for _, r in card if r == "FAIL")
    nskip = sum(1 for _, r in card if r == "SKIP")
    p("CARD self-test FAIL %d SKIP %d" % (nfail, nskip))
    if nfail or nskip:
        stop("card")
    maps = SAME.maps()
    p("SAME kept %d rejected %d" % (len(maps["kept"]), len(maps["rejected"])))
    if len(maps["kept"]) != 2304 or len(maps["rejected"]) != 0:
        stop("SAME")
    install_counters()
    p("A0 counters start after card and SAME")
    ground = np.load(r"C:\Users\Georg\Downloads\GROUND_chiralA_H05.npy")
    x0 = np.load(r"C:\Users\Georg\Downloads\PARKED_2x2.npy")
    for tag, ph in (("ground", ground), ("X0", x0)):
        got = hashlib.sha256(np.ascontiguousarray(ph, dtype=np.float64).tobytes()).hexdigest()
        p("BUFFER %s %s" % (tag, got))
        if got != BUF[tag]:
            stop("buffer %s" % tag)
    ground = settle_one(ground, "Ground", E_GROUND, [])
    x0 = settle_one(x0, "X0", E_X0, X0_SET)
    p("K0 PASS")
    p("K1 PASS")
    seen_line("after K0")
    check_blocked_equals_scalar()
    k_lock_rest(ground, x0)
    k_grad(ground, x0)
    seen_line("after checks")
    if seen_bad():
        stop("A0 bad before T0")
    for path in (JSONL, QJSON):
        if os.path.exists(path):
            os.remove(path)
    LABEL_FH = open(JSONL, "w", encoding="utf-8", newline="\n")
    QUENCH_FH = open(QJSON, "w", encoding="utf-8", newline="\n")
    run_t0(ground, x0)
    p("SEED trial:0 %d" % seed_of("trial:0"))
    p("SEED trial:1 %d" % seed_of("trial:1"))
    p("SEED check:grad %d" % seed_of("check:grad"))
    seen_line("after T0")
    if seen_bad():
        stop("A0 bad before the run")
    p("LETTER0 PASS")
    # Letter 1
    PH, W, pump, arm_of, trial_of = make_batch(ground, x0)
    seeds = [seed_of("trial:%d" % k) for k in range(N_TRIAL)]
    noise = TrialNoise(seeds, T_NOISE, DT_F)
    # Fill once so the first three normals are the start of the stream the run uses.
    noise._fill()
    p("NORMALS trial0 first3 %.17g %.17g %.17g" % tuple(float(x) for x in noise.buf[0, 0, :3]))
    p("FIRSTDRAW trial0 %s" % " ".join("%.17g" % float(x) for x in noise.buf[0, 0, :]))
    p("FIRSTDRAW trial1 %s" % " ".join("%.17g" % float(x) for x in noise.buf[1, 0, :]))
    keep = np.empty((5000, 2, NS), dtype=np.float64)
    q_steps = [N_RAMP + 240000 * m for m in range(11)] + [N_TOTAL]
    p("GRID steps %d quenches %s" % (N_TOTAL, " ".join(str(s) for s in q_steps)))
    p("LETTER1 START")
    # GCHI for the first-X0 reading, from the same chi_rows formula.
    _wr, gchi = chi_rows(np.asarray(ground, dtype=np.float64)[None, :])
    GCHI = gchi[0]
    x0_mask = np.zeros(NF, dtype=bool)
    x0_mask[X0_SET] = True
    first = np.full(100, -1, dtype=int)
    out = integrate(
        PH, W, noise, DT, N_RAMP, N_HOLD, N_TOTAL, q_steps, [N_RAMP],
        pump, arm_of, trial_of, "run", 2, keep,
        {"GCHI": GCHI, "mask": x0_mask, "first": first})
    saved_q0 = out["saved"][N_RAMP]
    p("LETTER1 DONE wall %.1f" % (time.time() - T0))
    seen_line("after letter1")
    # Letter 2
    p("REPLAY START")
    PH2, W2, pump2, arm2, trial2 = make_batch(ground, x0)
    noise2 = TrialNoise(seeds, T_NOISE, DT_F)
    rep = integrate(
        PH2, W2, noise2, DT, N_RAMP, N_HOLD, N_RAMP, [], [N_RAMP],
        pump2, arm2, trial2, "replay", 2, None)
    same = bool(np.array_equal(rep["saved"][N_RAMP][0], saved_q0[0]))
    buf = hashlib.sha256(np.ascontiguousarray(saved_q0[0]).tobytes()).hexdigest()
    p("REPLAY bit_equal %s trial0 %s" % (same, buf))
    if not same:
        stop("replay")
    # noise slots
    fresh = [np.random.default_rng(s) for s in seeds[:2]]
    scale = np.sqrt(2.0 * T_NOISE * DT_F)
    gap = 0.0
    for j in range(5000):
        acc = np.zeros((2, NS), dtype=np.float64)
        for _fine in range(2):
            for t in range(2):
                acc[t] += scale * fresh[t].standard_normal(NS)
        gap = max(gap, float(np.max(np.abs(acc - keep[j]))))
    p("NOISESLOT maxabs %.3e equal %s" % (gap, gap == 0.0))
    if gap != 0.0:
        stop("noise slot")
    # dt reading, trials 0-4 of L, through q1
    p("DT READING START")
    PHF = np.vstack([ground] * 5).astype(np.float64)
    WF = np.ones((5, NB), dtype=np.float64)
    WF[:, list(LOCK)] = 2.0
    pumpF = np.ones(5, dtype=bool)
    armF = np.array(["L"] * 5)
    trialF = np.arange(5)
    noiseF = TrialNoise([seeds[t] for t in range(5)], T_NOISE, DT_F)
    n_ramp_f = int(round(120.0 / DT_F))
    n_q1_f = int(round(1320.0 / DT_F))
    dtf = integrate(
        PHF, WF, noiseF, DT_F, n_ramp_f, n_q1_f + 1, n_q1_f, [n_ramp_f, n_q1_f], [],
        pumpF, armF, trialF, "dtf", 1, None)
    run_q = {("q0", t): records("run", "L", N_RAMP) for t in range(5)}
    # classes side by side
    for t in range(5):
        for qlabel, st_run, st_f in (("q0", N_RAMP, n_ramp_f), ("q1", N_RAMP + 240000, n_q1_f)):
            a = [r for r in summary["quenches"] if r["tag"] == "run" and r["arm"] == "L"
                 and r["trial"] == t and r["step"] == st_run][0]
            b = [r for r in summary["quenches"] if r["tag"] == "dtf" and r["trial"] == t
                 and r["step"] == st_f][0]
            p("DT trial %d %s dt_class %s dt_E %s fine_class %s fine_E %s" % (
                t, qlabel, a["class"], e12s(a["E"]), b["class"], e12s(b["E"])))
    # Letter 3
    lines, verdict, by, names, q_steps = score_run()
    lines.extend(priors(by, names, q_steps))
    lines.extend(readings(by, names, q_steps))
    lines.extend(first_x0_lines(out["first"]))
    lines.extend(pump_nets())
    lines.extend(label_tallies())
    seen_line("end")
    lines.append("A0 end chi %d bad %d dset %d bad %d raw %d bad %d" % (
        SEEN["chi"], SEEN["chi_bad"], SEEN["dset"], SEEN["dset_bad"], SEEN["raw"], SEEN["raw_bad"]))
    if seen_bad():
        lines.append("A0 BAD")
    summary["report"] = lines
    for row in lines:
        if row.startswith("LOCKLABEL arm"):
            continue
        p(row)
    LABEL_FH.flush()
    LABEL_FH.close()
    QUENCH_FH.flush()
    QUENCH_FH.close()
    write_outputs()
    for path, title in ((OUTCOME, "OUTCOME"), (SESSION, "SESSION")):
        d, n, c, l = file_stats(path)
        print("FILE %s %s bytes %d CR %d LF %d ET %s" % (
            title, d, n, c, l, now_et()), flush=True)
    print("WALL %.3f" % summary["wall"], flush=True)
    print("DONE", flush=True)



if __name__ == "__main__":
    main()
