"""Write-hold sealed run. The letter is not edited.

Letter: C:\\Users\\Georg\\Downloads\\PREDICTION_write_hold (1).md
That file says it is ready for sealing. It is the file this script hashes.
PREDICTION_write_hold.md is the earlier draft and is not this run.

Copied blocks, word for word from run_pi_tilt_read.py. Each SHA-256 is over
the line range joined with LF, plus a final LF. Line 322 is blank.
Declared change, already in the copy: chi and raw at A0, gradient at A and w.
  relax       lines 234-279  0ef8d1d53704a6cba9a08c428346a51947e23936ec3af96db4587b8ef10a9cfb
  label_step  lines 282-299  5021130938bfedd1b1fc39962c8c40148af56be38d697d5cf5b6bafd910cf66a
  classify    lines 302-322  a0164f79fd50119c04a778dfdb2597300a712aae22b2fc2421fd928a1ccd398c

New code, listed here and defined below:
  Write at site (10, 0): A[18] = A0[18] - a, A[20] = A0[20] + a.
  Erase flips both signs. Every other bond stays at A0. w = 1 on all 288 bonds.
  Step n uses a = 2*pi*n*dt/T_ramp while n*dt < T_ramp, and A0 after that.
  T_ramp = 120, dt = 0.005, T = 0.05, dt_f = 0.0025.
  The pump is the steps with n*dt < T_ramp. q0 is the copy relaxed at that end.
  Later steps stay at A0, the same dt, through five holds of 1200.
  Batched gradient: theta = phi @ Bm.T - A, with A one setting per row.
  It matches D.grad to 1e-9 on the letter-0 rows, and on one mixed pair
  (write at pi beside erase at pi) so a per-row A is checked before the run.
  Batched chi is wrap(raw at A0) @ FM / pi, rounded. It equals D.chi on each row.
  A row whose chi changes is labelled with the copied label_step, one row at a time.
  Bonds with |delta wrap| > pi go to label_step. More than one winding is MULTI.
  Integrator, Euler-Maruyama: one drift of size dt, plus the sum of two fine
  increments. Each fine increment is sqrt(2*T*dt_f)*xi.
  Trial k uses default_rng(seed("trial:" + str(k))). Fine step j uses normals
  144*j through 144*j+143. W, E, G0 and X0P share those draws.
  Draws are blocked per chunk. Trial 0's first three fine steps are printed
  once from a fresh generator, one step at a time, beside the blocked draw.
  Letter-0 rows, from seed("check:grad"), in order: the settled ground,
  four copies displaced by 0.1*standard_normal(144), the settled X0, four
  copies displaced the same way.
  Settings checked: parked, and write and erase at a = pi/2, pi, 3*pi/2.
  W records the first pump step whose difference set equals [9, 10, 141, 142].
  Six quenches, each a copy, at t = 120, 1320, 2520, 3720, 4920, 6120.
  The noisy state is the unquenched one. Quench labels stay apart from run labels.
  Classes, Unclassified first: cap, index >= 1, or a second zero mode.
  Then X0 if the set is [9, 10, 141, 142] and |E + 200.455783854094| < 1e-9.
  Then Ground if the set is [] and |E + 203.646752981719| < 1e-9.
  Anything else is Other. Other is named when its set is S(X0)
  [8, 9, 140, 141], X0 one column right [10, 11, 142, 143],
  P3 [8, 9, 10, 140, 141, 142], or P3 one column right [9, 10, 11, 141, 142, 143].
  A write miss is a W trial whose set never equals X0's during the pump, or
  whose q0 class is not X0 while X0P's q0 class is X0.
  A shared loss is a W trial whose set did equal X0's during the pump, whose
  q0 class is not X0, and whose X0P q0 class is not X0.
  w counts scored trials whose W class is X0 and whose G0 class is not X0.
  w' counts the swap: G0 is X0 and W is not.
  e counts scored trials whose E class is Ground and whose X0P class is not.
  e' counts the swap.
  Tails are P(X >= count) for X binomial(n, 1/2), by math.comb, exact.
  The A0 counter counts chi, dset, and raw calls whose caller is not grad,
  energy, or hess. The batched chi path counts its own rows. Bad calls must be 0.
"""
import hashlib
import itertools
import math
import os
import sys
import time
import traceback
import types
from collections import Counter
from datetime import datetime, timedelta, timezone

import numpy as np

SEAL = "c4651460969f9e21aee64d35976c9ea9f83ff0e5268ed4774ad0d50af2d9861e"
PRED = r"C:\Users\Georg\Downloads\PREDICTION_write_hold (1).md"
DL = r"C:\Users\Georg\Downloads"
PI = r"C:\Users\Georg\wren-local\lab\pi_tilt_read\run_pi_tilt_read.py"
LAB = r"C:\Users\Georg\wren-local\lab\write_hold"
LOG_PATH = os.path.join(LAB, "write_hold_stdout.log")
SESSION = os.path.join(LAB, "SESSION_write_hold.md")
OUTCOME = os.path.join(LAB, "OUTCOME_write_hold.md")
ET = timezone(timedelta(hours=-5))

EXPECT_FILES = {
    PRED: SEAL,
    os.path.join(DL, "drawing_card_v2.py"):
        "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    os.path.join(DL, "SAME.py"):
        "93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b",
    PI: "5eba512b3e869cc30d5b41a03301bb98c7b61442b49d9f1cef522d8817fc5d03",
    os.path.join(DL, "PREDICTION_restore_noise.md"):
        "52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755",
    os.path.join(DL, "SPEC_aimed_write.md"):
        "c251c8e7aaf684f5eb5b2db3670b18103c89da998505db87836fcc685c7c40c2",
    os.path.join(LAB, "..", "aimed_write", "SESSION_aimed_write.md"):
        "ea72d11df4b899fd9fe09810888b7d501ea863705fb488432b39792c3a5424f1",
    os.path.join(LAB, "..", "aimed_write", "run_aimed_write.py"):
        "d76b3ccc44f77557cab4797db5b144418efdb921015b2d8ce7edaec6fd4d33be",
    os.path.join(DL, "GROUND_chiralA_H05.npy"):
        "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    os.path.join(DL, "PARKED_2x2.npy"):
        "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857",
}
BUFFERS = {
    "GROUND": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "X0": "7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025",
}
COPIES = (
    ("relax", 234, 279, "0ef8d1d53704a6cba9a08c428346a51947e23936ec3af96db4587b8ef10a9cfb"),
    ("label_step", 282, 299, "5021130938bfedd1b1fc39962c8c40148af56be38d697d5cf5b6bafd910cf66a"),
    ("classify", 302, 322, "a0164f79fd50119c04a778dfdb2597300a712aae22b2fc2421fd928a1ccd398c"),
)
E_GROUND = -203.646752981719
E_X0 = -200.455783854094
X0_SET = [9, 10, 141, 142]
SX_SET = [8, 9, 140, 141]
SET_RIGHT = [10, 11, 142, 143]
P3_SET = [8, 9, 10, 140, 141, 142]
P3_RIGHT = [9, 10, 11, 141, 142, 143]
NAMED_OTHER = {
    tuple(SX_SET): "S(X0)",
    tuple(SET_RIGHT): "X0 one column right",
    tuple(P3_SET): "P3",
    tuple(P3_RIGHT): "P3 one column right",
}
WRITE_PAIR = ((18, -1), (20, 1))
ERASE_PAIR = ((18, 1), (20, -1))
ARMS = ("W", "E", "G0", "X0P")
CLASS_NAMES = ("Unclassified", "X0", "Ground", "Other")
DT = 0.005
DT_F = 0.0025
T_NOISE = 0.05
T_RAMP = 120.0
HOLD = 1200.0
N_TRIAL = 50
CHUNK = 256
SKIP_RAW = {"grad", "energy", "hess"}

D = None
A0 = None
W1 = None
NS = None
NF = None
SCALE = None
CHI_G = None
X0_BOOL = None
LOGF = None
REPORT = []
SEEN = {"chi": 0, "chi_bad": 0, "dset": 0, "dset_bad": 0, "raw": 0, "raw_bad": 0}
T0 = time.time()
OUTPUTS_DONE = False


def p(msg, keep=True):
    text = str(msg)
    print(text, flush=True)
    if LOGF is not None:
        LOGF.write(text + "\n")
        LOGF.flush()
    if keep:
        REPORT.append(text)


def now_et():
    return datetime.now(ET).strftime("%Y-%m-%d %H:%M:%S -05:00")


def sha_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def file_stats(path):
    raw = open(path, "rb").read()
    return hashlib.sha256(raw).hexdigest(), len(raw), raw.count(b"\r"), raw.count(b"\n")


def seed_of(label):
    digest = hashlib.sha256((SEAL + ":" + label).encode("utf-8")).hexdigest()
    return int(digest[:16], 16)


def write_outputs(code):
    global OUTPUTS_DONE
    if OUTPUTS_DONE:
        p(code, keep=False)
        return
    body = "\n".join(REPORT) + "\n"
    open(OUTCOME, "w", encoding="utf-8", newline="\n").write(body)
    digest, nbyte, cr, lf = file_stats(OUTCOME)
    p("FILE OUTCOME_write_hold.md %s bytes %d CR %d LF %d ET %s" % (
        digest, nbyte, cr, lf, now_et()), keep=False)
    LOGF.flush()
    lines = open(LOG_PATH, encoding="utf-8").read().split("\n")
    sess = "\n".join(line for line in lines if not line.startswith("PROGRESS"))
    if not sess.endswith("\n"):
        sess += "\n"
    open(SESSION, "w", encoding="utf-8", newline="\n").write(sess)
    digest, nbyte, cr, lf = file_stats(SESSION)
    p("FILE SESSION_write_hold.md %s bytes %d CR %d LF %d ET %s" % (
        digest, nbyte, cr, lf, now_et()), keep=False)
    OUTPUTS_DONE = True
    p(code, keep=False)


def stop(msg):
    p("STOP " + msg)
    try:
        write_outputs("FAILED")
    except Exception as exc:
        p("REPORT FAIL %s" % exc, keep=False)
        print("FAILED", flush=True)
    raise SystemExit(2)


def is_A0(A):
    if A is A0:
        return True
    return isinstance(A, np.ndarray) and A.shape == A0.shape and bool(np.array_equal(A, A0))


def install_counters():
    orig_chi = D.chi
    orig_dset = D.dset
    orig_raw = D.raw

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


def e12(ph):
    return float(D.energy(ph, A0, W1))


def e12s(value):
    return "%.12f" % value


def batched_grad(ph, A, w):
    theta = ph @ D.Bm.T - A
    return (np.sin(theta) + D.H_PARK * w * D.f16p(theta)) @ D.Bm


def batched_wrap_chi(ph):
    shape = ph.shape
    flat = np.reshape(ph, (-1, shape[-1]))
    n = int(flat.shape[0])
    SEEN["chi"] += n
    SEEN["raw"] += n
    theta = flat @ D.Bm.T - A0
    wrapped = (theta + np.pi) % (2.0 * np.pi) - np.pi
    chi = np.rint((wrapped @ D.FM) / np.pi).astype(int)
    return wrapped.reshape(shape[:-1] + (D.NB,)), chi.reshape(shape[:-1] + (D.NF,))


def write_A(a):
    A = np.array(A0, dtype=np.float64, copy=True)
    A[18] = float(A0[18]) - a
    A[20] = float(A0[20]) + a
    return A


def erase_A(a):
    A = np.array(A0, dtype=np.float64, copy=True)
    A[18] = float(A0[18]) + a
    A[20] = float(A0[20]) - a
    return A


def fill_A(buf, names, n, dt, t_ramp):
    buf[:] = A0
    if n * dt < t_ramp:
        a = (2.0 * np.pi * n * dt) / t_ramp
        phase = "pump"
        for i, name in enumerate(names):
            if name == "W":
                buf[i, 18] = float(A0[18]) - a
                buf[i, 20] = float(A0[20]) + a
            elif name == "E":
                buf[i, 18] = float(A0[18]) + a
                buf[i, 20] = float(A0[20]) - a
    else:
        a = 0.0
        phase = "hold"
    return phase, a


def drift(ph, A_arms, dt):
    k, narm, ns = ph.shape
    nb = A_arms.shape[1]
    A = np.broadcast_to(A_arms, (k, narm, nb)).copy().reshape(k * narm, nb)
    flat = ph.reshape(k * narm, ns)
    g = batched_grad(flat, A, W1)
    flat -= dt * g


def make_rngs(n):
    return [np.random.default_rng(seed_of("trial:%d" % k)) for k in range(n)]


def draw_normals(rngs, n_fine):
    out = np.empty((n_fine, len(rngs), NS), dtype=np.float64)
    for k, rng in enumerate(rngs):
        out[:, k, :] = rng.standard_normal((n_fine, NS))
    return out


def fmt_pairs(pairs):
    return " ".join("%s k=%+d" % (D.bond_name(b), int(k)) for b, k in pairs)


def class_of(ph, ok, index, zero):
    energy = e12(ph)
    cells = list(D.dset(ph, A0))
    if (not ok) or index is None or index >= 1 or zero is None or zero >= 2:
        return "Unclassified", energy, cells, None
    if cells == X0_SET and abs(energy - E_X0) < 1e-9:
        return "X0", energy, cells, None
    if cells == [] and abs(energy - E_GROUND) < 1e-9:
        return "Ground", energy, cells, None
    return "Other", energy, cells, NAMED_OTHER.get(tuple(cells))


def quench_one(ph):
    ph2, steps, ok, events, max_raw, _max_dw = relax(D, ph, A0, W1, A0)
    crossings, chi_fail, _thr, cut_ok = classify(D, events, max_raw)
    del events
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
    chi_q = D.chi(ph2, A0)
    return {
        "ph": ph2,
        "steps": int(steps),
        "ok": bool(ok),
        "groups": grouped,
        "failed": failed,
        "index": index,
        "zero": zero,
        "chi": chi_q,
    }


def pack(n_trial, ground, x0, arms):
    ph = np.empty((n_trial, len(arms), NS), dtype=np.float64)
    for i, name in enumerate(arms):
        ph[:, i, :] = x0 if name in ("E", "X0P") else ground
    return ph


def integrate(ph, arms, rngs, noise, dt, t_ramp, nfold, n_total, quench_steps,
              record, scale, print_labels, save_q0, q1_step, tag):
    if not ph.flags.c_contiguous or ph.dtype != np.float64:
        stop("ph layout")
    k, narm, _ns = ph.shape
    if narm != len(arms):
        stop("arm width")
    quench_at = set(int(s) for s in quench_steps)
    q_of = {int(s): i for i, s in enumerate(quench_steps)}
    A_buf = np.empty((narm, D.NB), dtype=np.float64)
    w_index = arms.index("W") if "W" in arms else None
    x_index = arms.index("X0P") if "X0P" in arms else None
    first = np.full(k, -1, dtype=int)
    saved_q0 = None
    q1_w = None
    q1_x = None
    first_draw = None
    labels = []
    tally_run = Counter()
    tally_q = Counter()
    multi_run = Counter()
    multi_q = Counter()
    unusable = {a: np.zeros(k, dtype=bool) for a in arms}
    why = {a: [None] * k for a in arms}
    classes = {a: [[] for _ in quench_steps] for a in arms}
    energies = {a: [[] for _ in quench_steps] for a in arms}
    sets = {a: [[] for _ in quench_steps] for a in arms}
    subs = {a: [[] for _ in quench_steps] for a in arms}
    chi_ok_q = {a: [[] for _ in quench_steps] for a in arms}
    q_steps = {a: [[] for _ in quench_steps] for a in arms}

    def mark(arm, trial, reason):
        if not unusable[arm][trial]:
            unusable[arm][trial] = True
            why[arm][trial] = reason

    if record:
        _wrap0, chi = batched_wrap_chi(ph)
        chi_start = chi.copy()
        winds = np.zeros((k, narm, NF), dtype=int)
        wrapped = _wrap0
    else:
        chi = chi_start = winds = wrapped = None
    step_no = 0
    next_mark = 20000
    while step_no < n_total:
        m = min(CHUNK, n_total - step_no)
        n_fine = m * nfold
        xi = draw_normals(rngs, n_fine) if noise else None
        if noise and first_draw is None:
            first_draw = xi[0].copy()
        for s in range(m):
            n = step_no
            phase, a = fill_A(A_buf, arms, n, dt, t_ramp)
            drift(ph, A_buf, dt)
            if noise:
                if nfold == 2:
                    extra = scale * (xi[2 * s] + xi[2 * s + 1])
                else:
                    extra = scale * xi[s]
                ph += extra[:, None, :]
            step_no += 1
            if not record:
                continue
            wrap1, chi1 = batched_wrap_chi(ph)
            dchi = chi1 - chi
            dw = wrap1 - wrapped
            changed = np.argwhere(np.any(dchi != 0, axis=-1))
            for rec in changed:
                t = int(rec[0])
                ai = int(rec[1])
                bonds = [int(b) for b in np.flatnonzero(np.abs(dw[t, ai]) > np.pi)]
                lab = label_step(D, bonds, dchi[t, ai])
                arm = arms[ai]
                if lab is None:
                    mark(arm, t, "label failed step %d bonds %s" % (step_no, bonds))
                    if print_labels:
                        p("LABEL run arm %s trial %d step %d FAIL bonds %s" % (
                            arm, t, step_no, bonds), keep=False)
                    continue
                pairs = tuple((int(b), int(kk)) for b, kk in lab)
                multi = len(pairs) > 1
                for b, kk in pairs:
                    winds[t, ai] += D.wind(b, kk)
                    tally_run[(arm, phase, D.bond_name(b), int(kk))] += 1
                if multi:
                    multi_run[arm] += 1
                item = (arm, t, step_no, phase, multi, pairs, float(a))
                labels.append(item)
                if print_labels:
                    p("LABEL run arm %s trial %d step %d t %.6f a %.6f phase %s multi %d %s" % (
                        arm, t, step_no, step_no * dt, a, phase, int(multi), fmt_pairs(pairs)),
                      keep=False)
            if phase == "pump" and w_index is not None:
                neq = chi1[:, w_index, :] != CHI_G
                hit = np.all(neq == X0_BOOL, axis=1)
                new = hit & (first < 0)
                if np.any(new):
                    first[new] = step_no
            chi = chi1
            wrapped = wrap1
            if save_q0 and saved_q0 is None and step_no == save_q0 and w_index is not None:
                saved_q0 = np.array(ph[0, w_index], copy=True)
            if q1_step is not None and step_no == q1_step and w_index is not None and x_index is not None:
                q1_w = np.array(ph[:, w_index, :], copy=True)
                q1_x = np.array(ph[:, x_index, :], copy=True)
            if step_no in quench_at:
                qi = q_of[step_no]
                p("PROGRESS %s quench q %d step %d wall %.1f" % (
                    tag, qi, step_no, time.time() - T0), keep=False)
                for ai, arm in enumerate(arms):
                    for t in range(k):
                        chi_before = chi[t, ai].copy()
                        q = quench_one(ph[t, ai])
                        wq = np.zeros(NF, dtype=int)
                        for pairs in q["groups"]:
                            pairs_t = tuple((int(b), int(kk)) for b, kk in pairs)
                            multi = len(pairs_t) > 1
                            if multi:
                                multi_q[arm] += 1
                            for b, kk in pairs_t:
                                wq += D.wind(b, kk)
                                tally_q[(arm, D.bond_name(b), int(kk))] += 1
                            if print_labels:
                                p("LABEL quench arm %s trial %d q %d multi %d %s" % (
                                    arm, t, qi, int(multi), fmt_pairs(pairs_t)), keep=False)
                        q_chi_ok = (not q["failed"]) and int(q["chi"].sum()) == 0 and bool(
                            np.array_equal(wq, q["chi"] - chi_before))
                        run_ok = int(chi[t, ai].sum()) == 0 and bool(
                            np.array_equal(winds[t, ai], chi[t, ai] - chi_start[t, ai]))
                        if not run_ok:
                            mark(arm, t, "run chi-sum q %d" % qi)
                        if not q_chi_ok:
                            mark(arm, t, "quench chi-sum q %d steps %d" % (qi, q["steps"]))
                        name, energy, cells, sub = class_of(
                            q["ph"], q["ok"], q["index"], q["zero"])
                        classes[arm][qi].append(name)
                        energies[arm][qi].append(energy)
                        sets[arm][qi].append(cells)
                        subs[arm][qi].append(sub)
                        chi_ok_q[arm][qi].append(bool(run_ok and q_chi_ok))
                        q_steps[arm][qi].append(q["steps"])
                        p("CLASS %s arm %s q %d trial %d %s E %s set %s sub %s unusable %d quench_steps %d chi_sum %s" % (
                            tag, arm, qi, t, name, e12s(energy), cells, sub,
                            int(unusable[arm][t]), q["steps"], bool(run_ok and q_chi_ok)))
        if step_no >= next_mark or step_no == n_total:
            p("PROGRESS %s step %d/%d wall %.1f" % (
                tag, step_no, n_total, time.time() - T0), keep=False)
            next_mark = step_no + 20000
    return {
        "ph": ph,
        "first": first,
        "saved_q0": saved_q0,
        "q1_w": q1_w,
        "q1_x": q1_x,
        "first_draw": first_draw,
        "labels": labels,
        "tally_run": tally_run,
        "tally_q": tally_q,
        "multi_run": multi_run,
        "multi_q": multi_q,
        "unusable": unusable,
        "why": why,
        "class": classes,
        "E": energies,
        "set": sets,
        "sub": subs,
        "chi_ok": chi_ok_q,
        "q_steps": q_steps,
    }


def settle_one(ph, tag, e_expect, set_expect):
    p("RELAX settle %s" % tag)
    out = quench_one(ph)
    if out["groups"] or out["failed"] or not out["ok"]:
        stop("settle %s steps %d groups %s failed %s ok %s" % (
            tag, out["steps"], out["groups"], out["failed"], out["ok"]))
    name, energy, cells, _sub = class_of(out["ph"], True, out["index"], out["zero"])
    p("SETTLE %s steps %d E %s set %s class %s index %s zero %s" % (
        tag, out["steps"], e12s(energy), cells, name, out["index"], out["zero"]))
    if cells != set_expect or abs(energy - e_expect) >= 1e-9:
        stop("settle %s E %s set %s" % (tag, e12s(energy), cells))
    if out["index"] != 0 or out["zero"] != 1:
        stop("settle %s index %s zero %s" % (tag, out["index"], out["zero"]))
    return out["ph"]


def check_grid(dt, t_ramp, n_ramp, n_hold):
    if int(round(t_ramp / dt)) != n_ramp:
        stop("grid ramp %s" % dt)
    if int(round(HOLD / dt)) != n_hold:
        stop("grid hold %s" % dt)
    if not ((n_ramp - 1) * dt < t_ramp) or (n_ramp * dt < t_ramp):
        stop("grid edge %s" % dt)
    p("GRID dt %.4f n_ramp %d n_hold %d end %.6f" % (dt, n_ramp, n_hold, n_ramp * dt))


def check_block():
    s0 = seed_of("trial:0")
    one = np.empty((3, NS), dtype=np.float64)
    rng = np.random.default_rng(s0)
    for j in range(3):
        one[j] = rng.standard_normal(NS)
    rng = np.random.default_rng(s0)
    blocked = rng.standard_normal((3, NS))
    same = bool(np.array_equal(one, blocked))
    gap = float(np.max(np.abs(one - blocked)))
    p("BLOCK equal %s maxabs %.3e" % (same, gap))
    for j in range(3):
        p("BLOCK step %d one %s" % (j, " ".join("%.17g" % float(x) for x in one[j])))
        p("BLOCK step %d blocked %s" % (j, " ".join("%.17g" % float(x) for x in blocked[j])))
    if not same:
        stop("blocked normals differ from one-step draws")


def grad_check(ground, x0):
    rng = np.random.default_rng(seed_of("check:grad"))
    rows = []
    for base in (ground, x0):
        rows.append(np.array(base, dtype=np.float64, copy=True))
        for _ in range(4):
            rows.append(base + 0.1 * rng.standard_normal(NS))
    batch = np.stack(rows)
    p("CHECK rows %d" % int(batch.shape[0]))
    settings = [("parked", np.array(A0, copy=True))]
    for a in (0.5 * np.pi, np.pi, 1.5 * np.pi):
        settings.append(("write a=%.6f" % a, write_A(float(a))))
        settings.append(("erase a=%.6f" % a, erase_A(float(a))))
    for name, A in settings:
        got = batched_grad(batch, A, W1)
        gap = 0.0
        for i in range(batch.shape[0]):
            gap = max(gap, float(np.max(np.abs(got[i] - D.grad(batch[i], A, W1)))))
        _w, chi_b = batched_wrap_chi(batch)
        chi_ok = True
        for i in range(batch.shape[0]):
            if not np.array_equal(chi_b[i], D.chi(batch[i], A0)):
                chi_ok = False
        p("GRAD %s maxabs %.3e chi_equal %s" % (name, gap, chi_ok))
        if gap > 1e-9 or not chi_ok:
            stop("grad check %s" % name)
    pair = batch[:2]
    mixed = np.stack([write_A(float(np.pi)), erase_A(float(np.pi))])
    got = batched_grad(pair, mixed, W1)
    gap = 0.0
    for i in range(2):
        gap = max(gap, float(np.max(np.abs(got[i] - D.grad(pair[i], mixed[i], W1)))))
    p("GRAD mixed maxabs %.3e" % gap)
    if gap > 1e-9:
        stop("grad mixed")


def seen_line(tag):
    p("A0 %s chi %d bad %d dset %d bad %d raw %d bad %d" % (
        tag, SEEN["chi"], SEEN["chi_bad"], SEEN["dset"], SEEN["dset_bad"],
        SEEN["raw"], SEEN["raw_bad"]))


def bad_seen():
    return any(SEEN[k] for k in ("chi_bad", "dset_bad", "raw_bad"))


def pair_match(labels, arm, expect):
    rows = [item for item in labels if item[0] == arm]
    got = []
    steps = []
    for arm_n, trial, step, phase, multi, pairs, a in rows:
        del arm_n, trial, phase, multi, a
        for b, k in pairs:
            got.append((int(b), int(k)))
            steps.append(int(step))
    if sorted(got) != sorted(expect):
        return False, rows
    if not expect:
        return True, rows
    uniq = sorted(set(steps))
    if len(uniq) == 1 or (len(uniq) == 2 and uniq[1] - uniq[0] == 1):
        return True, rows
    return False, rows


def t0_check(ground, x0, n_ramp):
    ph = pack(1, ground, x0, ARMS)
    out = integrate(
        ph, ARMS, rngs=[], noise=False, dt=DT, t_ramp=T_RAMP, nfold=1,
        n_total=n_ramp, quench_steps=[n_ramp], record=True, scale=SCALE,
        print_labels=True, save_q0=None, q1_step=None, tag="T0")
    expect = {
        "W": ("X0", WRITE_PAIR),
        "E": ("Ground", ERASE_PAIR),
        "G0": ("Ground", ()),
        "X0P": ("X0", ()),
    }
    ok = True
    for arm, (want_cls, want_pairs) in expect.items():
        got_cls = out["class"][arm][0][0]
        match, rows = pair_match(out["labels"], arm, want_pairs)
        p("T0 %s class %s E %s set %s match %s unusable %d" % (
            arm, got_cls, e12s(out["E"][arm][0][0]), out["set"][arm][0][0],
            match, int(out["unusable"][arm][0])))
        for row in rows:
            p("T0 LABEL %s step %d phase %s multi %d a %.6f %s" % (
                row[0], row[2], row[3], int(row[4]), row[6], fmt_pairs(row[5])))
        q_tally = sum(v for (a, _b, _k), v in out["tally_q"].items() if a == arm)
        if got_cls != want_cls or not match or out["unusable"][arm][0] or q_tally:
            ok = False
    if not ok:
        p("LETTER0 MISS")
        stop("T=0 landing")
    p("LETTER0 HOLD")
    return out


def fmt_tally(counter, kind, arms):
    lines = []
    for arm in arms:
        parts = []
        for key, n in sorted(counter.items(), key=lambda kv: (kv[0][0], kv[0][1:])):
            if key[0] != arm:
                continue
            if kind == "run":
                _arm, phase, bond, k = key
                parts.append("%s k=%+d %s x%d" % (bond, k, phase, n))
            else:
                _arm, bond, k = key
                parts.append("%s k=%+d x%d" % (bond, k, n))
        lines.append("%s %s %s" % (kind.upper(), arm, " ".join(parts) if parts else "none"))
    return lines


def tail_fraction(n, r):
    if n <= 0:
        return None, None, False
    num = sum(math.comb(n, k) for k in range(r, n + 1))
    den = 1 << n
    g = math.gcd(num, den)
    return num // g, den // g, (num // g) * 100 < (den // g)


def score(run):
    first = run["first"]
    cls = run["class"]
    misses = []
    shared = []
    for k in range(N_TRIAL):
        rules = []
        if int(first[k]) < 0:
            rules.append("never X0 during the pump")
        if cls["W"][0][k] != "X0" and cls["X0P"][0][k] == "X0":
            rules.append("not X0 at q0 while X0P is X0")
        if rules:
            misses.append((k, rules))
        if int(first[k]) >= 0 and cls["W"][0][k] != "X0" and cls["X0P"][0][k] != "X0":
            shared.append(k)
    shared_set = set(shared)

    def exclusions(arm_a, arm_b, use_shared):
        out = []
        for k in range(N_TRIAL):
            reasons = []
            for arm in (arm_a, arm_b):
                if run["unusable"][arm][k]:
                    reasons.append("%s unusable: %s" % (arm, run["why"][arm][k]))
                if cls[arm][0][k] == "Unclassified":
                    reasons.append("%s Unclassified" % arm)
            if use_shared and k in shared_set:
                reasons.append("shared loss")
            if reasons:
                out.append((k, "; ".join(reasons)))
        return out

    ex_w = exclusions("W", "G0", True)
    ex_e = exclusions("E", "X0P", False)
    drop_w = {k for k, _r in ex_w}
    drop_e = {k for k, _r in ex_e}
    w = w_p = e = e_p = 0
    for k in range(N_TRIAL):
        if k not in drop_w:
            wk = cls["W"][0][k] == "X0"
            gk = cls["G0"][0][k] == "X0"
            if wk and not gk:
                w += 1
            elif gk and not wk:
                w_p += 1
        if k not in drop_e:
            ek = cls["E"][0][k] == "Ground"
            xk = cls["X0P"][0][k] == "Ground"
            if ek and not xk:
                e += 1
            elif xk and not ek:
                e_p += 1
    n_w = w + w_p
    n_e = e + e_p
    tw, dw, bw = tail_fraction(n_w, w)
    te, de, be = tail_fraction(n_e, e)
    miss_scored = [k for k, _rules in misses if k not in drop_w]
    erase_bad = [k for k in range(N_TRIAL) if k not in drop_e and cls["E"][0][k] != "Ground"]
    reasons = []
    if miss_scored:
        reasons.append("scored write miss")
    if erase_bad:
        reasons.append("scored erase not ground")
    if n_w >= 10 and w_p >= w:
        reasons.append("control matches write")
    if n_e >= 10 and e_p >= e:
        reasons.append("control matches erase")
    write_ok = (not miss_scored) and w > w_p and bw
    erase_ok = (not erase_bad) and e > e_p and be
    if reasons:
        verdict = "FAIL"
    elif write_ok and erase_ok and len(ex_w) <= 5 and len(ex_e) <= 5:
        verdict = "PASS"
    else:
        verdict = "INCONCLUSIVE"
    return {
        "misses": misses,
        "shared": shared,
        "ex_w": ex_w,
        "ex_e": ex_e,
        "w": w, "w_p": w_p, "n_w": n_w, "tw": tw, "dw": dw, "bw": bw,
        "e": e, "e_p": e_p, "n_e": n_e, "te": te, "de": de, "be": be,
        "erase_bad": erase_bad,
        "verdict": verdict,
        "why": "; ".join(reasons) if reasons else verdict,
    }


def priors(run):
    cls = run["class"]
    both = [k for k in range(N_TRIAL) if cls["W"][0][k] == "X0" and cls["X0P"][0][k] == "X0"]
    same_miss = []
    for k in both:
        for q in range(1, 6):
            if cls["W"][q][k] != cls["X0P"][q][k]:
                same_miss.append((k, q, cls["W"][q][k], cls["X0P"][q][k]))
    g0_miss = [k for k in range(N_TRIAL) if any(cls["G0"][q][k] != "Ground" for q in range(6))]
    e_miss = [k for k in range(N_TRIAL) if any(cls["E"][q][k] != "Ground" for q in range(1, 6))]
    other_miss = []
    for arm in ("W", "X0P"):
        for q in range(6):
            for k in range(N_TRIAL):
                if cls[arm][q][k] == "Other":
                    other_miss.append((arm, q, k, run["sub"][arm][q][k], run["set"][arm][q][k]))
    p("PRIOR same-bit %s trials %s" % ("HIT" if not same_miss else "MISS", " ".join(str(k) for k in both)))
    for k, q, cw, cx in same_miss:
        p("PRIOR same-bit trial %d q %d W %s X0P %s" % (k, q, cw, cx))
    p("PRIOR noise-writes-nothing %s" % ("HIT" if not g0_miss else "MISS"))
    if g0_miss:
        p("PRIOR noise-writes-nothing trials %s" % " ".join(str(k) for k in g0_miss))
    p("PRIOR erased-stays %s" % ("HIT" if not e_miss else "MISS"))
    if e_miss:
        p("PRIOR erased-stays trials %s" % " ".join(str(k) for k in e_miss))
    p("PRIOR losses-to-ground %s" % ("HIT" if not other_miss else "MISS"))
    for arm, q, k, sub, cells in other_miss:
        p("PRIOR other arm %s q %d trial %d name %s set %s" % (arm, q, k, sub, cells))
    return both


def gap_q1(run, both):
    if run["q1_w"] is None or not both:
        p("GAP q1 trials %d" % len(both))
        return
    worst = -1.0
    who = None
    for k in both:
        tp = D.wrap(D.raw(run["q1_w"][k], A0))
        tq = D.wrap(D.raw(run["q1_x"][k], A0))
        gap = float(np.degrees(np.max(np.abs(D.wrap(tp - tq)))))
        if gap > worst:
            worst = gap
            who = k
    p("GAP q1 max_deg %.6e trial %d n %d" % (worst, who, len(both)))


def lists_of(run):
    for arm in ARMS:
        for q in range(6):
            buckets = {name: [] for name in CLASS_NAMES}
            for k, name in enumerate(run["class"][arm][q]):
                buckets[name].append(k)
            p("COUNT arm %s q %d %s" % (
                arm, q, " ".join("%s %d" % (name, len(buckets[name])) for name in CLASS_NAMES)))
            for name in CLASS_NAMES:
                p("LIST arm %s q %d %s %s" % (
                    arm, q, name, " ".join(str(k) for k in buckets[name])))


def dt_reading(ground, run, n_ramp_f, n_hold_f):
    ph = pack(5, ground, ground, ("W",))
    out = integrate(
        ph, ("W",), make_rngs(5), noise=True, dt=DT_F, t_ramp=T_RAMP, nfold=1,
        n_total=n_ramp_f + n_hold_f, quench_steps=[n_ramp_f, n_ramp_f + n_hold_f],
        record=True, scale=SCALE, print_labels=False, save_q0=None, q1_step=None,
        tag="dtf")
    for k in range(5):
        p("DT trial %d coarse q0 %s E %s set %s | fine q0 %s E %s set %s" % (
            k, run["class"]["W"][0][k], e12s(run["E"]["W"][0][k]), run["set"]["W"][0][k],
            out["class"]["W"][0][k], e12s(out["E"]["W"][0][k]), out["set"]["W"][0][k]))
        p("DT trial %d coarse q1 %s E %s set %s | fine q1 %s E %s set %s" % (
            k, run["class"]["W"][1][k], e12s(run["E"]["W"][1][k]), run["set"]["W"][1][k],
            out["class"]["W"][1][k], e12s(out["E"]["W"][1][k]), out["set"]["W"][1][k]))


def main():
    global D, A0, W1, NS, NF, SCALE, CHI_G, X0_BOOL, LOGF
    os.makedirs(LAB, exist_ok=True)
    LOGF = open(LOG_PATH, "w", encoding="utf-8", newline="\n", buffering=1)
    raw = open(PRED, "rb").read()
    got = hashlib.sha256(raw).hexdigest()
    p("SEAL %s bytes %d CR %d LF %d" % (got, len(raw), raw.count(b"\r"), raw.count(b"\n")))
    if got != SEAL or raw.count(b"\r") != 0:
        stop("letter seal")
    p("ET %s" % now_et())
    py = sys.version.split()[0]
    p("Python %s numpy %s" % (py, np.__version__))
    if py != "3.12.10" or np.__version__ != "2.5.3":
        stop("versions %s %s" % (py, np.__version__))
    script_hash = sha_file(__file__)
    p("SCRIPT %s" % script_hash)
    for path, expect in EXPECT_FILES.items():
        have = sha_file(path)
        p("FILE %s %s" % (os.path.normpath(path), have))
        if have != expect:
            stop("file hash %s" % path)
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
    if "scipy" in sys.modules:
        stop("scipy imported")
    p("SciPy not imported")
    A0 = D.A0
    NS = int(D.NS)
    NF = int(D.NF)
    W1 = np.ones(D.NB, dtype=np.float64)
    SCALE = float(np.sqrt(2.0 * T_NOISE * DT_F))
    results = D.selftest(DL)
    nfail = sum(1 for _n, r in results if r == "FAIL")
    nskip = sum(1 for _n, r in results if r == "SKIP")
    p("CARD self-test FAIL %d SKIP %d" % (nfail, nskip))
    if nfail or nskip:
        stop("card self-test")
    install_counters()
    load_copies()
    maps = same.maps()
    p("SAME kept %d rejected %d" % (len(maps["kept"]), len(maps["rejected"])))
    if len(maps["kept"]) != 2304 or len(maps["rejected"]) != 0:
        stop("SAME maps")
    w1 = write_A(1.0)
    e1 = erase_A(1.0)
    p("WRITE a=1 A18 %.1f A20 %.1f" % (w1[18], w1[20]))
    p("ERASE a=1 A18 %.1f A20 %.1f" % (e1[18], e1[20]))
    if w1[18] != -1.0 or w1[20] != 1.0 or e1[18] != 1.0 or e1[20] != -1.0:
        stop("pump signs")
    if not np.array_equal(np.delete(w1, [18, 20]), np.delete(A0, [18, 20])):
        stop("pump other bonds")
    n_ramp = int(round(T_RAMP / DT))
    n_hold = int(round(HOLD / DT))
    n_total = n_ramp + 5 * n_hold
    n_ramp_f = int(round(T_RAMP / DT_F))
    n_hold_f = int(round(HOLD / DT_F))
    check_grid(DT, T_RAMP, n_ramp, n_hold)
    check_grid(DT_F, T_RAMP, n_ramp_f, n_hold_f)
    if n_total != 1224000 or n_ramp_f + n_hold_f != 528000:
        stop("step count %d %d" % (n_total, n_ramp_f + n_hold_f))
    for key in ("trial:0", "trial:1", "check:grad"):
        p("SEED %s %d" % (key, seed_of(key)))
    rng0 = np.random.default_rng(seed_of("trial:0"))
    normals = rng0.standard_normal(3)
    p("NORMALS trial0 %.17g %.17g %.17g" % (float(normals[0]), float(normals[1]), float(normals[2])))
    check_block()
    ground = np.load(os.path.join(DL, "GROUND_chiralA_H05.npy"))
    x0 = np.load(os.path.join(DL, "PARKED_2x2.npy"))
    for nm, arr, key in (("GROUND", ground, "GROUND"), ("X0", x0, "X0")):
        buf = hashlib.sha256(np.ascontiguousarray(arr, dtype=np.float64).tobytes()).hexdigest()
        p("BUFFER %s %s" % (nm, buf))
        if buf != BUFFERS[key]:
            stop("buffer %s" % nm)
    seen_line("before steps")
    ground = settle_one(ground, "ground", E_GROUND, [])
    x0 = settle_one(x0, "X0", E_X0, X0_SET)
    CHI_G = D.chi(ground, A0).copy()
    X0_BOOL = np.zeros(NF, dtype=bool)
    X0_BOOL[X0_SET] = True
    if not np.array_equal(D.chi(x0, A0) != CHI_G, X0_BOOL):
        stop("X0 mask")
    grad_check(ground, x0)
    t0_check(ground, x0, n_ramp)
    seen_line("end of letter 0")
    if bad_seen():
        p("A0 BAD")
        stop("A0 bad calls")
    p("LETTER1 start")
    init = pack(N_TRIAL, ground, x0, ARMS)
    ph = init.copy()
    quenches = [n_ramp + i * n_hold for i in range(6)]
    p("QUENCH steps %s" % " ".join(str(s) for s in quenches))
    run = integrate(
        ph, ARMS, make_rngs(N_TRIAL), noise=True, dt=DT, t_ramp=T_RAMP, nfold=2,
        n_total=n_total, quench_steps=quenches, record=True, scale=SCALE,
        print_labels=True, save_q0=n_ramp, q1_step=n_ramp + n_hold, tag="run")
    p("LETTER1 HOLD")
    seen_line("end of letter 1")
    if bad_seen():
        p("A0 BAD")
        stop("A0 bad calls")
    p("LETTER2 start")
    draws = run["first_draw"]
    if draws is None or draws.shape != (N_TRIAL, NS):
        p("LETTER2 MISS")
        stop("shared draw missing")
    ok2 = True
    for k in (0, 1):
        digest = hashlib.sha256(np.ascontiguousarray(draws[k]).tobytes()).hexdigest()
        p("DRAW k=%d shared W E G0 X0P hash %s" % (k, digest))
        p("DRAW k=%d %s" % (k, " ".join("%.17g" % float(x) for x in draws[k])))
    ph_r = init.copy()
    replay = integrate(
        ph_r, ARMS, make_rngs(N_TRIAL), noise=True, dt=DT, t_ramp=T_RAMP, nfold=2,
        n_total=n_ramp, quench_steps=[], record=False, scale=SCALE,
        print_labels=False, save_q0=None, q1_step=None, tag="replay")
    if run["saved_q0"] is None:
        same = False
        digest = "none"
    else:
        same = bool(np.array_equal(ph_r[0, 0], run["saved_q0"]))
        digest = hashlib.sha256(np.ascontiguousarray(ph_r[0, 0]).tobytes()).hexdigest()
    p("REPLAY trial0 equal %s hash %s" % (same, digest))
    if not same:
        ok2 = False
    dt_reading(ground, run, n_ramp_f, n_hold_f)
    if not ok2:
        p("LETTER2 MISS")
        stop("replay")
    p("LETTER2 HOLD")
    for k in range(N_TRIAL):
        step = "none" if int(run["first"][k]) < 0 else str(int(run["first"][k]))
        p("WTRIAL %d first %s q0 %s" % (k, step, run["class"]["W"][0][k]))
    sc = score(run)
    p("SCORE w %d w' %d n_w %d" % (sc["w"], sc["w_p"], sc["n_w"]))
    if sc["tw"] is None:
        p("TAIL write undefined")
    else:
        p("TAIL write %d/%d below %s" % (sc["tw"], sc["dw"], sc["bw"]))
    p("SCORE e %d e' %d n_e %d" % (sc["e"], sc["e_p"], sc["n_e"]))
    if sc["te"] is None:
        p("TAIL erase undefined")
    else:
        p("TAIL erase %d/%d below %s" % (sc["te"], sc["de"], sc["be"]))
    for k, rules in sc["misses"]:
        p("MISS trial %d scored %s %s" % (k, str(k not in {i for i, _r in sc["ex_w"]}), "; ".join(rules)))
    if not sc["misses"]:
        p("MISS none")
    for k in sc["shared"]:
        p("SHARED trial %d" % k)
    if not sc["shared"]:
        p("SHARED none")
    for k, reason in sc["ex_w"]:
        p("EXCLUDED W G0 trial %d %s" % (k, reason))
    if not sc["ex_w"]:
        p("EXCLUDED W G0 none")
    for k, reason in sc["ex_e"]:
        p("EXCLUDED E X0P trial %d %s" % (k, reason))
    if not sc["ex_e"]:
        p("EXCLUDED E X0P none")
    p("VERDICT %s %s" % (sc["verdict"], sc["why"]))
    p("SUCCESSOR none")
    both = priors(run)
    gap_q1(run, both)
    lists_of(run)
    for line in fmt_tally(run["tally_run"], "run", ARMS):
        p(line)
    for line in fmt_tally(run["tally_q"], "quench", ARMS):
        p(line)
    p("MULTI run %s" % " ".join("%s %d" % (a, run["multi_run"][a]) for a in ARMS))
    p("MULTI quench %s" % " ".join("%s %d" % (a, run["multi_q"][a]) for a in ARMS))
    p("LETTER3 %s" % sc["verdict"])
    seen_line("end")
    if bad_seen():
        p("A0 BAD")
        stop("A0 bad calls")
    p("WALL %.3f" % (time.time() - T0))
    p("ET end %s" % now_et())
    write_outputs("DONE")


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
        err = traceback.format_exc()
        try:
            p(err)
            p("FAILED", keep=False)
        except Exception:
            print(err, flush=True)
            print("FAILED", flush=True)
        raise SystemExit(1)
