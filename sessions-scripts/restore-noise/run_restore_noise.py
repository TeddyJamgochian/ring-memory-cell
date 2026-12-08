"""Restore cycle under noise. Sealed run.

Prediction: C:\\Users\\Georg\\Downloads\\PREDICTION_restore_noise.md
Seal SHA-256 52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755
14088 bytes, CR 0, LF 180. That hash is the root of every seed.
The letter is not edited.

Copied blocks, word for word from run_pi_tilt_read.py. Each SHA-256 is over
the line range joined with LF, plus a final LF. Line 322 is blank.
Declared change, already in the copy: chi and raw at A0, gradient at A and w.
  relax       lines 234-279  0ef8d1d53704a6cba9a08c428346a51947e23936ec3af96db4587b8ef10a9cfb
  label_step  lines 282-299  5021130938bfedd1b1fc39962c8c40148af56be38d697d5cf5b6bafd910cf66a
  classify    lines 302-322  a0164f79fd50119c04a778dfdb2597300a712aae22b2fc2421fd928a1ccd398c

New code, listed here and defined below:
  Cycle settings. open16: A[16] = A0[16] - 0.60, w[16] = 0. close16: same A,
  w[16] = 1. open20 and close20 do the same on bond 20. parked: A = A0, w = 1.
  Every other bond stays at A0 with w = 1. Each phase is 200 time units.
  One cycle is open16, close16, parked, open20, close20, parked.
  Arms R and G run that cycle. Arms P and G0 stay parked for the same time.
  Batched gradient. For ph of shape (N, 144),
    t = ph @ Bm.T - A
    g = (sin t + H w f16'(t)) @ Bm
  with the card's f16'. It must match D.grad on every row to 1e-9.
  Batched chi at A0. wrap(raw(ph, A0)) @ FM / pi, rounded. It must equal
  D.chi on every row. A row whose chi changes is sent to label_step alone.
  Bonds passed in are those with |delta wrap| > pi.
  Integrator, from the race-clock Dynamics block and this letter's scale.
  dphi = -grad E * dt + noise, Euler-Maruyama, every site free.
  T = 0.05, dt = 0.005, dt_f = 0.0025.
  Each fine increment is sqrt(2 T dt_f) * xi.
  Each dt step applies one drift of size dt and adds two fine increments.
  A dt_f step applies one drift of size dt_f and adds one fine increment.
  Trial k uses default_rng(seed("trial:" + str(k))). Fine step j uses
  standard normals 144 j through 144 j + 143. The four arms share trial k's
  draws. Draws are taken in blocks; the blocked stream is printed beside
  three one-at-a-time fine steps from a fresh generator.
  Letter-0 test batch: four settled starts, four displaced copies each,
  displacements 0.1 * standard normal per site, from seed("check:grad").
  Quench: copy, then the copied relax at the parked setting. Its labels
  stay apart from the run's. The run continues from the unquenched state.
  Classes, in order, Unclassified first: cap, index >= 1, or a second zero
  mode. Then Kept, Slipped, Ground, Grown, Other.
  Score at the end of cycle 5. The binomial tail is math.comb over 2**n.
"""
import hashlib
import itertools
import json
import math
import os
import sys
import time
import types
from datetime import datetime, timezone, timedelta

import numpy as np

SEAL = "52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755"
PRED = r"C:\Users\Georg\Downloads\PREDICTION_restore_noise.md"
DL = r"C:\Users\Georg\Downloads"
PI = r"C:\Users\Georg\wren-local\lab\pi_tilt_read\run_pi_tilt_read.py"
LAB = r"C:\Users\Georg\wren-local\lab\restore_noise"
LOG_PATH = os.path.join(LAB, "restore_noise_stdout.log")
OUTCOME = os.path.join(LAB, "OUTCOME_restore_noise.md")
SESSION = os.path.join(LAB, "SESSION_restore_noise.md")
CHECKPOINT = os.path.join(LAB, "restore_noise_checkpoint.json")
ET = timezone(timedelta(hours=-5))

EXPECT_FILES = {
    PRED: SEAL,
    os.path.join(DL, "drawing_card_v2.py"):
        "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    os.path.join(DL, "SAME.py"):
        "93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b",
    PI: "5eba512b3e869cc30d5b41a03301bb98c7b61442b49d9f1cef522d8817fc5d03",
    r"C:\Users\Georg\wren-local\restore_cycle.py":
        "c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62",
    r"C:\Users\Georg\wren-local\OUTCOME_restore_cycle.md":
        "387e9569e5b16a8434dcb94ea257d917c8a1d0a6bd323537c231ff4b8cb17919",
    os.path.join(DL, "PREDICTION_race_clock_v2.md"):
        "d83d44d6c1e20ed309db47eec821aa2f48f9df1d368f0b41fcedc70795fe03ac",
    r"C:\Users\Georg\OneDrive\Desktop\wren\PREDICTION_race_clock_v2.md":
        "d83d44d6c1e20ed309db47eec821aa2f48f9df1d368f0b41fcedc70795fe03ac",
    os.path.join(DL, "GROUND_chiralA_H05.npy"):
        "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    os.path.join(DL, "PARKED_2x2.npy"):
        "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857",
    os.path.join(DL, "PARKED_3x2_t060.npy"):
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
T_NOISE = 0.05
DT = 0.005
DT_F = 0.0025
PHASE_TIME = 200.0
N_CYCLE = 5
N_TRIAL = 50
CHUNK = 256
E_P3 = -199.673205267194
KEPT_SET = [8, 9, 10, 140, 141, 142]
X0_SET = [9, 10, 141, 142]
SX_SET = [8, 9, 140, 141]
CLASS_NAMES = ("Kept", "Slipped", "Ground", "Grown", "Other", "Unclassified")
PHASES = ("open16", "close16", "parked", "open20", "close20", "parked")
ARM_ORDER = ("R", "P", "G", "G0")

D = None
SAME = None
A0 = None
NS = None
NF = None
SCALE = None
SEEN = {"chi": 0, "chi_bad": 0, "dset": 0, "dset_bad": 0, "raw": 0, "raw_bad": 0}
LABELS = []
ARMS = {}
FIRST_DRAW = {}
R_CYCLE1 = None
R_CYCLE1_CLASS = None
SCRIPT_HASH = None
T0 = time.time()
LOGF = None


def p(msg):
    print(msg, flush=True)
    if LOGF is not None:
        LOGF.write(str(msg) + "\n")
        LOGF.flush()


def now_et():
    return datetime.now(ET).strftime("%Y-%m-%d %H:%M:%S -05:00")


def sha_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def seed_of(label):
    digest = hashlib.sha256((SEAL + ":" + label).encode("utf-8")).hexdigest()
    return int(digest[:16], 16)


def stop(msg):
    p("STOP " + msg)
    p("FAILED")
    try:
        write_reports("STOP", msg)
    except Exception as exc:
        p("REPORT FAIL %s" % exc)
    raise SystemExit(2)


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


def setting(name):
    A = A0.copy()
    w = np.ones(D.NB)
    if name in ("open16", "close16"):
        A[16] -= 0.60
    if name in ("open20", "close20"):
        A[20] -= 0.60
    if name == "open16":
        w[16] = 0.0
    if name == "open20":
        w[20] = 0.0
    if name not in ("open16", "close16", "parked", "open20", "close20"):
        raise ValueError(name)
    return A, w


def e12(ph, A, w):
    return float(D.energy(ph, A, w))


def e12s(value):
    return "%.12f" % value


def batched_grad(ph, A, w):
    theta = ph @ D.Bm.T - A
    return (np.sin(theta) + D.H_PARK * w * D.f16p(theta)) @ D.Bm


def batched_wrap_chi(ph):
    n = int(ph.shape[0])
    SEEN["raw"] += n
    SEEN["chi"] += n
    theta = ph @ D.Bm.T - A0
    wrapped = (theta + np.pi) % (2 * np.pi) - np.pi
    chi = np.rint((wrapped @ D.FM) / np.pi).astype(int)
    return wrapped, chi


def make_rngs(n):
    return [np.random.default_rng(seed_of("trial:%d" % k)) for k in range(n)]


def draw_normals(rngs, n_fine):
    out = np.empty((n_fine, len(rngs), NS), dtype=np.float64)
    for k, rng in enumerate(rngs):
        out[:, k, :] = rng.standard_normal((n_fine, NS))
    return out


def column_run(cells):
    present = set(int(c) for c in cells)
    cols = []
    for x in range(12):
        a = x
        b = 132 + x
        if a in present or b in present:
            if a in present and b in present:
                cols.append(x)
            else:
                return False
    covered = set()
    for x in cols:
        covered.add(x)
        covered.add(132 + x)
    if covered != present or len(cols) < 4:
        return False
    if not (8 in cols and 9 in cols and 10 in cols):
        return False
    colset = sorted(set(cols))
    if len(colset) != len(cols):
        return False
    n = len(colset)
    doubled = colset + [c + 12 for c in colset]
    for i in range(n):
        if doubled[i + n - 1] - doubled[i] == n - 1:
            return True
    return False


def classify_state(ph, converged, index, zero, A, w):
    energy = e12(ph, A, w)
    dset = list(D.dset(ph, A0))
    if (not converged) or (index is not None and index >= 1) or (zero is not None and zero >= 2):
        return "Unclassified", energy, dset, None
    if dset == KEPT_SET and abs(energy - E_P3) < 1e-9:
        return "Kept", energy, dset, None
    if dset == X0_SET:
        return "Slipped", energy, dset, "X0"
    if dset == SX_SET:
        return "Slipped", energy, dset, "S(X0)"
    if dset == []:
        return "Ground", energy, dset, None
    if column_run(dset):
        return "Grown", energy, dset, None
    return "Other", energy, dset, None


def quench_one(ph, A, w):
    ph2, steps, ok, events, max_raw, _max_dw = relax(D, ph, A, w, A0)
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
    labels = []
    multi = []
    for key in order:
        grp = groups[key]
        if len(grp) > 1:
            multi.append(grp)
        labels.extend(grp)
    if ok:
        index, zero = D.index_zero(ph2, A, w)
    else:
        index, zero = None, None
    chi_q = D.chi(ph2, A0)
    return {
        "ph": ph2,
        "steps": int(steps),
        "ok": bool(ok),
        "labels": labels,
        "multi": multi,
        "failed": failed,
        "index": index,
        "zero": zero,
        "chi": chi_q,
        "max_raw": float(max_raw),
    }


def mark_unusable(arm, trial, why):
    rec = ARMS[arm]
    if not rec["unusable"][trial]:
        rec["unusable"][trial] = True
        rec["why"][trial] = why


def note_run_label(arm, trial, cycle, phase, bond, k, multi):
    LABELS.append({
        "kind": "run",
        "arm": arm,
        "trial": int(trial),
        "cycle": int(cycle),
        "phase": phase,
        "bond": int(bond),
        "k": int(k),
        "multi": bool(multi),
        "name": D.bond_name(int(bond)),
    })


def note_quench_label(arm, trial, cycle, bond, k, multi):
    LABELS.append({
        "kind": "quench",
        "arm": arm,
        "trial": int(trial),
        "cycle": int(cycle),
        "phase": "quench",
        "bond": int(bond),
        "k": int(k),
        "multi": bool(multi),
        "name": D.bond_name(int(bond)),
    })


def label_rows(arm, cycle, phase, chi0, chi1, wrap0, wrap1, t_in_phase, winds, failed):
    dchi = chi1 - chi0
    changed = np.flatnonzero(np.any(dchi != 0, axis=1))
    dw = wrap1 - wrap0
    crossings = []
    for i in changed:
        i = int(i)
        bonds = [int(b) for b in np.flatnonzero(np.abs(dw[i]) > np.pi)]
        lab = label_step(D, bonds, dchi[i])
        if lab is None:
            mark_unusable(arm, i, "label failed cycle %d %s t=%.3f bonds %s" % (
                cycle, phase, t_in_phase, bonds))
            continue
        multi = len(lab) > 1
        shown = " ".join("%s k=%+d" % (D.bond_name(b), int(k)) for b, k in lab)
        if multi or arm == "T0":
            p("CROSS arm %s trial %d cycle %d phase %s t=%.3f %s" % (
                arm, i, cycle, phase, t_in_phase, shown))
        for b, k in lab:
            winds[i] += D.wind(int(b), int(k))
            note_run_label(arm, i, cycle, phase, b, k, multi)
        crossings.append((i, t_in_phase, [(D.bond_name(b), int(k)) for b, k in lab]))
    return crossings


def integrate(ph, arm, rngs, noise, dt, nfold, n_per, n_cycles, cycle_on, save_cycle1, record=True):
    """nfold is 2 when each dt step adds two fine increments, else 1.

    record False reruns the same updates and draws without chi, labels, or quench.
    """
    global R_CYCLE1
    A_park, w_park = setting("parked")
    if record:
        wrapped, chi = batched_wrap_chi(ph)
        chi_start = chi.copy()
        winds = np.zeros((ph.shape[0], NF), dtype=int)
        failed = ARMS[arm]["unusable"]
    captured = arm in FIRST_DRAW
    for cycle in range(1, n_cycles + 1):
        seen_parked = 0
        for phase in PHASES:
            tag = phase
            if phase == "parked":
                seen_parked += 1
                if seen_parked == 2:
                    tag = "parked2"
            A, w = setting(phase if cycle_on else "parked")
            remaining = n_per
            step_no = 0
            phase_labels = 0
            while remaining:
                m = min(CHUNK, remaining)
                n_fine = m * nfold
                xi = draw_normals(rngs, n_fine) if noise else None
                if noise and not captured:
                    FIRST_DRAW[arm] = SCALE * xi[0].copy()
                    captured = True
                for s in range(m):
                    g = batched_grad(ph, A, w)
                    ph -= dt * g
                    if noise:
                        if nfold == 2:
                            ph += SCALE * (xi[2 * s] + xi[2 * s + 1])
                        else:
                            ph += SCALE * xi[s]
                    step_no += 1
                    if record:
                        wrap1, chi1 = batched_wrap_chi(ph)
                        t_in = step_no * dt
                        got = label_rows(
                            arm, cycle, tag, chi, chi1, wrapped, wrap1, t_in, winds, failed)
                        phase_labels += len(got)
                        wrapped, chi = wrap1, chi1
                remaining -= m
                if step_no == n_per or (step_no // 5000) != ((step_no - m) // 5000):
                    nun = int(np.count_nonzero(ARMS[arm]["unusable"])) if record else 0
                    p("PROGRESS arm %s cycle %d phase %s step %d/%d labels %d unusable %d wall %.1f" % (
                        arm, cycle, tag, step_no, n_per, phase_labels, nun, time.time() - T0))
        if save_cycle1 and cycle == 1 and arm == "R" and nfold == 2 and abs(dt - DT) < 1e-15:
            R_CYCLE1 = np.array(ph[0], copy=True)
        if not record:
            continue
        q_steps = 0
        q_cap = 0
        for i in range(ph.shape[0]):
            chi_before = chi[i].copy()
            q = quench_one(ph[i], A_park, w_park)
            q_steps += q["steps"]
            if not q["ok"]:
                q_cap += 1
            if q["steps"] >= 100000:
                p("QUENCH long arm %s trial %d cycle %d steps %d" % (arm, i, cycle, q["steps"]))
            wq = np.zeros(NF, dtype=int)
            multi_ids = set()
            for grp in q["multi"]:
                for b, k in grp:
                    multi_ids.add((b, k))
                p("MULTI quench arm %s trial %d cycle %d %s" % (
                    arm, i, cycle, " ".join("%s k=%+d" % (D.bond_name(b), k) for b, k in grp)))
            for b, k in q["labels"]:
                wq += D.wind(b, k)
                note_quench_label(arm, i, cycle, b, k, (b, k) in multi_ids)
            chi_ok = (not q["failed"]) and int(q["chi"].sum()) == 0 and bool(np.array_equal(wq, q["chi"] - chi_before))
            if not chi_ok:
                mark_unusable(arm, i, "quench chi-sum cycle %d steps %d" % (cycle, q["steps"]))
            cls, energy, dset, sub = classify_state(
                q["ph"], q["ok"], q["index"], q["zero"], A_park, w_park)
            ARMS[arm]["class"][cycle - 1][i] = cls
            ARMS[arm]["E"][cycle - 1][i] = energy
            ARMS[arm]["set"][cycle - 1][i] = dset
            ARMS[arm]["sub"][cycle - 1][i] = sub
            p("CLASS arm %s trial %d cycle %d %s E %s set %s sub %s unusable %d quench_steps %d" % (
                arm, i, cycle, cls, e12s(energy), dset, sub,
                int(ARMS[arm]["unusable"][i]), q["steps"]))
        run_ok = True
        for i in range(ph.shape[0]):
            good = int(chi[i].sum()) == 0 and bool(np.array_equal(winds[i], chi[i] - chi_start[i]))
            if not good:
                run_ok = False
                mark_unusable(arm, i, "run chi-sum cycle %d" % cycle)
        p("QUENCH arm %s cycle %d steps_sum %d cap %d chi_sum %s" % (
            arm, cycle, q_steps, q_cap, run_ok))
        checkpoint()
    return ph


def fresh_arm(n):
    return {
        "class": [[None] * n for _ in range(N_CYCLE)],
        "E": [[None] * n for _ in range(N_CYCLE)],
        "set": [[None] * n for _ in range(N_CYCLE)],
        "sub": [[None] * n for _ in range(N_CYCLE)],
        "unusable": np.zeros(n, dtype=bool),
        "why": [None] * n,
    }


def checkpoint():
    payload = {
        "wall_s": round(time.time() - T0, 3),
        "seen": dict(SEEN),
        "arms": {},
        "n_labels": len(LABELS),
    }
    for name, rec in ARMS.items():
        payload["arms"][name] = {
            "class": rec["class"],
            "unusable": [bool(x) for x in rec["unusable"]],
            "why": rec["why"],
        }
    with open(CHECKPOINT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(payload, f, indent=2)
        f.write("\n")


def counts_at(arm, cycle):
    rec = ARMS[arm]
    out = {name: 0 for name in CLASS_NAMES}
    for cls in rec["class"][cycle - 1]:
        if cls in out:
            out[cls] += 1
    return out


def tail_fraction(n, r):
    num = sum(math.comb(n, k) for k in range(r, n + 1))
    den = 1 << n
    g = math.gcd(num, den)
    return num // g, den // g


def score_pair():
    excluded = []
    r = p_ = both_kept = neither = 0
    for k in range(N_TRIAL):
        reasons = []
        if ARMS["R"]["unusable"][k]:
            reasons.append("R unusable: %s" % ARMS["R"]["why"][k])
        if ARMS["P"]["unusable"][k]:
            reasons.append("P unusable: %s" % ARMS["P"]["why"][k])
        if ARMS["R"]["class"][4][k] == "Unclassified":
            reasons.append("R Unclassified")
        if ARMS["P"]["class"][4][k] == "Unclassified":
            reasons.append("P Unclassified")
        if reasons:
            excluded.append((k, "; ".join(reasons)))
            continue
        rk = ARMS["R"]["class"][4][k] == "Kept"
        pk = ARMS["P"]["class"][4][k] == "Kept"
        if rk and not pk:
            r += 1
        elif pk and not rk:
            p_ += 1
        elif rk and pk:
            both_kept += 1
        else:
            neither += 1
    n = r + p_
    L = n + neither
    if n == 0:
        num, den, below = None, None, False
    else:
        num, den = tail_fraction(n, r)
        below = num * 100 < den
    return {
        "r": r, "p": p_, "n": n, "L": L,
        "both_kept": both_kept, "neither": neither,
        "num": num, "den": den, "below": below,
        "excluded": excluded,
    }


def score_ground():
    excluded = []
    w_g = w_g0 = 0
    for k in range(N_TRIAL):
        reasons = []
        if ARMS["G"]["unusable"][k]:
            reasons.append("G unusable: %s" % ARMS["G"]["why"][k])
        if ARMS["G0"]["unusable"][k]:
            reasons.append("G0 unusable: %s" % ARMS["G0"]["why"][k])
        if ARMS["G"]["class"][4][k] == "Unclassified":
            reasons.append("G Unclassified")
        if ARMS["G0"]["class"][4][k] == "Unclassified":
            reasons.append("G0 Unclassified")
        if reasons:
            excluded.append((k, "; ".join(reasons)))
            continue
        if ARMS["G"]["class"][4][k] != "Ground":
            w_g += 1
        if ARMS["G0"]["class"][4][k] != "Ground":
            w_g0 += 1
    return w_g, w_g0, excluded


def label_counts(kind, arm):
    counts = {}
    for row in LABELS:
        if row["kind"] != kind or row["arm"] != arm:
            continue
        key = (row["name"], int(row["k"]))
        counts[key] = counts.get(key, 0) + 1
    return counts


def fmt_counts(counts):
    if not counts:
        return "none"
    parts = []
    for (name, k), n in sorted(counts.items()):
        parts.append("%s k=%+d x%d" % (name, k, n))
    return " ".join(parts)


def grown_other_lines():
    lines = []
    for arm in ARM_ORDER:
        rec = ARMS[arm]
        for cycle in range(1, N_CYCLE + 1):
            for i in range(N_TRIAL):
                cls = rec["class"][cycle - 1][i]
                if cls in ("Grown", "Other"):
                    lines.append("SET arm %s trial %d cycle %d %s E %s set %s" % (
                        arm, i, cycle, cls, e12s(rec["E"][cycle - 1][i]), rec["set"][cycle - 1][i]))
    return lines


def verdict_of(sc, w_g, w_g0):
    write_fail = w_g > w_g0
    repair_fail = sc["n"] >= 10 and sc["p"] >= sc["r"]
    if write_fail or repair_fail:
        reasons = []
        if write_fail:
            reasons.append("W_G > W_G0")
        if repair_fail:
            reasons.append("n>=10 and p>=r")
        return "FAIL", ", ".join(reasons)
    if sc["n"] > 0 and sc["r"] > sc["p"] and sc["below"] and w_g <= w_g0:
        return "PASS", "r>p, tail below 0.01, W_G<=W_G0"
    return "INCONCLUSIVE", "otherwise"


def successor_of(name, sc):
    if name == "INCONCLUSIVE" and sc["L"] < 10:
        return "successor runs this design unchanged at T = 0.10, with seeds from its own hash"
    if name == "INCONCLUSIVE":
        return "no next file"
    return "this design has no successor"


def file_stats(path):
    b = open(path, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b), b.count(b"\r"), b.count(b"\n")


def write_reports(status, note, letters=None, score=None, ground=None, dt_lines=None):
    lines = []
    lines.append("# OUTCOME — the restore cycle under noise")
    lines.append("")
    lines.append("ET %s" % now_et())
    lines.append("Seal %s" % SEAL)
    lines.append("Script %s" % SCRIPT_HASH)
    lines.append("Python %s NumPy %s" % (sys.version.split()[0], np.__version__))
    lines.append("Wall %.3f s" % (time.time() - T0))
    lines.append("Status %s" % status)
    if note:
        lines.append("Note %s" % note)
    if letters:
        for row in letters:
            lines.append(row)
    lines.append("")
    lines.append("## Letter 0")
    lines.append("Input hashes and block hashes are in the stdout log.")
    lines.append("A0 calls chi %d bad %d dset %d bad %d raw %d bad %d" % (
        SEEN["chi"], SEEN["chi_bad"], SEEN["dset"], SEEN["dset_bad"], SEEN["raw"], SEEN["raw_bad"]))
    if score is not None and ground is not None:
        w_g, w_g0, gex = ground
        name, why = verdict_of(score, w_g, w_g0)
        lines.append("")
        lines.append("## Score")
        lines.append("r %d p %d n %d L %d" % (score["r"], score["p"], score["n"], score["L"]))
        if score["num"] is None:
            lines.append("tail undefined n=0")
        else:
            lines.append("tail %d/%d below_0.01 %s" % (score["num"], score["den"], score["below"]))
        lines.append("W_G %d W_G0 %d" % (w_g, w_g0))
        lines.append("both_kept %d neither %d" % (score["both_kept"], score["neither"]))
        if score["excluded"] or gex:
            lines.append("Excluded (R, P):")
            for k, why_ex in score["excluded"]:
                lines.append("- trial %d %s" % (k, why_ex))
            lines.append("Excluded (G, G0):")
            for k, why_ex in gex:
                lines.append("- trial %d %s" % (k, why_ex))
        else:
            lines.append("Excluded: none")
        lines.append("Verdict %s (%s)" % (name, why))
        lines.append("Successor: %s" % successor_of(name, score))
        lines.append("Prior r>=p %s" % ("HIT" if score["r"] >= score["p"] else "MISS"))
        lines.append("Prior W_G=W_G0=0 %s" % ("HIT" if w_g == 0 and w_g0 == 0 else "MISS"))
    if ARMS:
        lines.append("")
        lines.append("## Class counts")
        for arm in ARM_ORDER:
            if arm not in ARMS:
                continue
            for cycle in range(1, N_CYCLE + 1):
                c = counts_at(arm, cycle)
                lines.append("COUNT arm %s cycle %d %s" % (
                    arm, cycle, " ".join("%s %d" % (nm, c[nm]) for nm in CLASS_NAMES)))
        lines.append("")
        lines.append("## Labels")
        for arm in ARM_ORDER:
            if arm not in ARMS:
                continue
            lines.append("RUN %s %s" % (arm, fmt_counts(label_counts("run", arm))))
            lines.append("QUENCH %s %s" % (arm, fmt_counts(label_counts("quench", arm))))
        lines.append("")
        lines.append("## Grown and Other")
        extra = grown_other_lines()
        if extra:
            lines.extend(extra)
        else:
            lines.append("none")
    if dt_lines:
        lines.append("")
        lines.append("## Letter 2 dt reading")
        lines.extend(dt_lines)
    lines.append("")
    lines.append("## Full label list")
    if LABELS:
        for row in LABELS:
            lines.append("LABEL %s arm %s trial %d cycle %d phase %s %s k=%+d multi %d" % (
                row["kind"], row["arm"], row["trial"], row["cycle"], row["phase"],
                row["name"], row["k"], int(row["multi"])))
    else:
        lines.append("none")
    lines.append("")
    body = "\n".join(lines) + "\n"
    with open(OUTCOME, "w", encoding="utf-8", newline="\n") as f:
        f.write(body)
    session = ["# SESSION — the restore cycle under noise", "", "ET %s" % now_et(), ""]
    session.append(body)
    with open(SESSION, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(session))
    for path in (OUTCOME, SESSION):
        digest, nbyte, cr, lf = file_stats(path)
        p("FILE %s %s bytes %d CR %d LF %d ET %s" % (
            os.path.basename(path), digest, nbyte, cr, lf, now_et()))


def check_block_draws():
    s0 = seed_of("trial:0")
    one = np.empty((3, NS), dtype=np.float64)
    rng = np.random.default_rng(s0)
    for j in range(3):
        for i in range(NS):
            one[j, i] = rng.standard_normal()
    rng = np.random.default_rng(s0)
    blocked = rng.standard_normal((3, NS))
    gap = float(np.max(np.abs(one - blocked)))
    same = bool(np.array_equal(one, blocked))
    p("BLOCK equal %s maxabs %.3e" % (same, gap))
    for j in range(3):
        p("BLOCK step %d one %r blocked %r" % (j, float(one[j, 0]), float(blocked[j, 0])))
    if not same:
        stop("blocked normals differ from one-at-a-time draws")


def settle_one(ph, tag, e_expect, set_expect):
    A, w = setting("parked")
    p("RELAX settle %s" % tag)
    out = quench_one(ph, A, w)
    if out["labels"] or out["failed"] or not out["ok"]:
        stop("settle %s steps %d labels %s failed %s ok %s" % (
            tag, out["steps"], out["labels"], out["failed"], out["ok"]))
    cls, energy, dset, _sub = classify_state(out["ph"], True, out["index"], out["zero"], A, w)
    p("  settle %s steps %d E %s set %s index %s zero %s" % (
        tag, out["steps"], e12s(energy), dset, out["index"], out["zero"]))
    if dset != set_expect or abs(energy - e_expect) >= 1e-9:
        stop("settle %s E %s set %s" % (tag, e12s(energy), dset))
    if out["index"] != 0 or out["zero"] != 1:
        stop("settle %s index %s zero %s" % (tag, out["index"], out["zero"]))
    return out["ph"]


def grad_check(starts):
    rng = np.random.default_rng(seed_of("check:grad"))
    rows = []
    for base in starts:
        for _ in range(4):
            rows.append(base + 0.1 * rng.standard_normal(NS))
    batch = np.stack(rows)
    names = ("parked", "open16", "close16", "open20", "close20")
    for name in names:
        A, w = setting(name)
        got = batched_grad(batch, A, w)
        gap = 0.0
        for i in range(batch.shape[0]):
            ref = D.grad(batch[i], A, w)
            gap = max(gap, float(np.max(np.abs(got[i] - ref))))
        chi_b = batched_wrap_chi(batch)[1]
        chi_ok = True
        for i in range(batch.shape[0]):
            if not np.array_equal(chi_b[i], D.chi(batch[i], A0)):
                chi_ok = False
        p("GRAD %s maxabs %.3e chi_equal %s" % (name, gap, chi_ok))
        if gap > 1e-9 or not chi_ok:
            stop("batched check %s gap %.3e chi %s" % (name, gap, chi_ok))


def run_labels_of(arm, trial, cycle=None, phase=None):
    out = []
    for row in LABELS:
        if row["kind"] != "run" or row["arm"] != arm or row["trial"] != trial:
            continue
        if cycle is not None and row["cycle"] != cycle:
            continue
        if phase is not None and row["phase"] != phase:
            continue
        out.append((row["phase"], row["name"], int(row["k"])))
    return out


def letter0_batch(named):
    order = ("X0", "S(X0)", "P3", "ground")
    batch = np.stack([named[nm] for nm in order])
    # A one-cycle T=0 batch is not an arm of the score. Labels go to arm T0.
    ARMS["T0"] = fresh_arm(4)
    integrate(
        batch, "T0", rngs=None, noise=False, dt=DT, nfold=1,
        n_per=int(round(PHASE_TIME / DT)), n_cycles=1, cycle_on=True, save_cycle1=False)
    expect = {
        "X0": ("Kept", [("open16", "H(8,0)", 1)]),
        "S(X0)": ("Kept", [("open20", "H(10,0)", 1)]),
        "P3": ("Kept", []),
        "ground": ("Ground", []),
    }
    ok = True
    for i, nm in enumerate(order):
        cls = ARMS["T0"]["class"][0][i]
        labs = run_labels_of("T0", i)
        qlabs = [row for row in LABELS if row["kind"] == "quench" and row["arm"] == "T0" and row["trial"] == i]
        p("T0 %s class %s E %s set %s labels %s quench_labels %d unusable %d" % (
            nm, cls, e12s(ARMS["T0"]["E"][0][i]), ARMS["T0"]["set"][0][i],
            labs, len(qlabs), int(ARMS["T0"]["unusable"][i])))
        want_cls, want_labs = expect[nm]
        if cls != want_cls or labs != want_labs or qlabs or ARMS["T0"]["unusable"][i]:
            ok = False
    if not ok:
        p("LETTER0 MISS")
        stop("T=0 landing")
    p("LETTER0 HOLD")


def run_arm(name, ph0, cycle_on):
    ARMS[name] = fresh_arm(N_TRIAL)
    ph = np.repeat(ph0[None, :], N_TRIAL, axis=0)
    rngs = make_rngs(N_TRIAL)
    n_per = int(round(PHASE_TIME / DT))
    if n_per != 40000:
        stop("coarse steps %d" % n_per)
    integrate(
        ph, name, rngs=rngs, noise=True, dt=DT, nfold=2,
        n_per=n_per, n_cycles=N_CYCLE, cycle_on=cycle_on, save_cycle1=True)
    return ph


def letter2(named_p3):
    ok = True
    base = FIRST_DRAW.get("R")
    if base is None:
        p("DRAW missing")
        return False, []
    for arm in ARM_ORDER:
        got = FIRST_DRAW.get(arm)
        same = got is not None and bool(np.array_equal(got, base))
        p("DRAW arm %s equal_to_R %s" % (arm, same))
        if not same:
            ok = False
    for k in (0, 1):
        row = base[k]
        p("DRAW k=%d hash %s" % (k, hashlib.sha256(np.ascontiguousarray(row).tobytes()).hexdigest()))
        p("DRAW k=%d %s" % (k, " ".join("%.17g" % float(x) for x in row)))
    if R_CYCLE1 is None:
        p("REPLAY missing state")
        return False, []
    ph = np.repeat(named_p3[None, :], N_TRIAL, axis=0)
    integrate(
        ph, "replay", make_rngs(N_TRIAL), noise=True, dt=DT, nfold=2,
        n_per=40000, n_cycles=1, cycle_on=True, save_cycle1=False, record=False)
    got = ph[0]
    same = bool(np.array_equal(got, R_CYCLE1))
    digest = D.buffer_hash(got)
    p("REPLAY trial0 equal %s hash %s" % (same, digest))
    if not same:
        ok = False
    n_fine = int(round(PHASE_TIME / DT_F))
    if n_fine != 80000:
        stop("fine steps %d" % n_fine)
    ARMS["dtf"] = fresh_arm(5)
    # The fresh_arm store has 5 cycles; the fine reading is one cycle.
    ph = np.repeat(named_p3[None, :], 5, axis=0)
    saved_labels = LABELS[:]
    del LABELS[:]
    integrate(
        ph, "dtf", make_rngs(5), noise=True, dt=DT_F, nfold=1,
        n_per=n_fine, n_cycles=1, cycle_on=True, save_cycle1=False)
    del LABELS[:]
    LABELS.extend(saved_labels)
    dt_lines = []
    for k in range(5):
        coarse_cls = ARMS["R"]["class"][0][k]
        coarse_e = e12s(ARMS["R"]["E"][0][k])
        coarse_set = ARMS["R"]["set"][0][k]
        fine_cls = ARMS["dtf"]["class"][0][k]
        fine_e = e12s(ARMS["dtf"]["E"][0][k])
        fine_set = ARMS["dtf"]["set"][0][k]
        line = "DT trial %d coarse %s E %s set %s | fine %s E %s set %s" % (
            k, coarse_cls, coarse_e, coarse_set, fine_cls, fine_e, fine_set)
        p(line)
        dt_lines.append(line)
    return ok, dt_lines


def main():
    global D, SAME, A0, NS, NF, SCALE, SCRIPT_HASH, LOGF
    os.makedirs(LAB, exist_ok=True)
    LOGF = open(LOG_PATH, "w", encoding="utf-8", newline="\n", buffering=1)
    p("ET %s" % now_et())
    py = sys.version.split()[0]
    p("Python %s numpy %s" % (py, np.__version__))
    if py != "3.12.10" or np.__version__ != "2.5.3":
        stop("versions %s %s" % (py, np.__version__))
    raw = open(PRED, "rb").read()
    got = hashlib.sha256(raw).hexdigest()
    p("SEAL %s bytes %d CR %d LF %d" % (got, len(raw), raw.count(b"\r"), raw.count(b"\n")))
    if got != SEAL or len(raw) != 14088 or raw.count(b"\r") != 0:
        stop("letter seal")
    SCRIPT_HASH = sha_file(__file__)
    p("SCRIPT %s" % SCRIPT_HASH)
    for path, expect in EXPECT_FILES.items():
        have = sha_file(path)
        p("FILE %s %s" % (path, have))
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
    SAME = same
    if "scipy" in sys.modules:
        stop("scipy imported")
    p("SciPy not imported")
    A0 = D.A0
    NS = int(D.NS)
    NF = int(D.NF)
    SCALE = float(np.sqrt(2.0 * T_NOISE * DT_F))
    results = D.selftest(DL)
    nfail = sum(1 for _n, r in results if r == "FAIL")
    nskip = sum(1 for _n, r in results if r == "SKIP")
    p("CARD self-test FAIL %d SKIP %d" % (nfail, nskip))
    if nfail or nskip:
        stop("card self-test")
    install_counters()
    load_copies()
    maps = SAME.maps()
    p("SAME kept %d rejected %d" % (len(maps["kept"]), len(maps["rejected"])))
    if len(maps["kept"]) != 2304 or len(maps["rejected"]) != 0:
        stop("SAME maps")
    hits = [i for i, nm in enumerate(maps["names"]) if nm == ("e", 11, 0, -1)]
    if len(hits) != 1:
        stop("S map hits %d" % len(hits))
    S = maps["kept"][hits[0]]
    for key, expect in (
        ("trial:0", None),
        ("trial:1", None),
        ("check:grad", None),
    ):
        p("SEED %s %d" % (key, seed_of(key)))
    rng0 = np.random.default_rng(seed_of("trial:0"))
    normals = rng0.standard_normal(3)
    p("NORMALS trial0 %r %r %r" % (float(normals[0]), float(normals[1]), float(normals[2])))
    check_block_draws()
    ground = np.load(os.path.join(DL, "GROUND_chiralA_H05.npy"))
    x0 = np.load(os.path.join(DL, "PARKED_2x2.npy"))
    p3 = np.load(os.path.join(DL, "PARKED_3x2_t060.npy"))
    for nm, arr, key in (("GROUND", ground, "GROUND"), ("X0", x0, "X0"), ("P3", p3, "P3")):
        buf = hashlib.sha256(np.ascontiguousarray(arr, dtype=np.float64).tobytes()).hexdigest()
        p("BUFFER %s %s" % (nm, buf))
        if buf != BUFFERS[key]:
            stop("buffer %s" % nm)
    p("A0 before steps chi %d bad %d dset %d bad %d raw %d bad %d" % (
        SEEN["chi"], SEEN["chi_bad"], SEEN["dset"], SEEN["dset_bad"], SEEN["raw"], SEEN["raw_bad"]))
    ground = settle_one(ground, "ground", -203.646752981719, [])
    p3 = settle_one(p3, "P3", E_P3, KEPT_SET)
    x0 = settle_one(x0, "X0", -200.455783854094, X0_SET)
    sx = settle_one(np.array(SAME.act(S, x0), copy=True), "S(X0)", -200.455783854094, SX_SET)
    grad_check((ground, p3, x0, sx))
    letter0_batch({"ground": ground, "P3": p3, "X0": x0, "S(X0)": sx})
    p("A0 end of letter 0 chi %d bad %d dset %d bad %d raw %d bad %d" % (
        SEEN["chi"], SEEN["chi_bad"], SEEN["dset"], SEEN["dset_bad"], SEEN["raw"], SEEN["raw_bad"]))
    if any(SEEN[k] for k in ("chi_bad", "dset_bad", "raw_bad")):
        stop("A0 bad calls")
    p("LETTER1 start")
    run_arm("R", p3, True)
    run_arm("P", p3, False)
    run_arm("G", ground, True)
    run_arm("G0", ground, False)
    p("LETTER1 HOLD")
    ok2, dt_lines = letter2(p3)
    if not ok2:
        p("LETTER2 MISS")
        write_reports("LETTER2 MISS", "shared draw or replay", letters=[
            "LETTER0 HOLD", "LETTER1 HOLD", "LETTER2 MISS"], dt_lines=dt_lines)
        p("FAILED")
        return
    p("LETTER2 HOLD")
    sc = score_pair()
    w_g, w_g0, gex = score_ground()
    name, why = verdict_of(sc, w_g, w_g0)
    p("SCORE r %d p %d n %d L %d" % (sc["r"], sc["p"], sc["n"], sc["L"]))
    if sc["num"] is None:
        p("TAIL undefined")
    else:
        p("TAIL %d/%d below %s" % (sc["num"], sc["den"], sc["below"]))
    p("W_G %d W_G0 %d" % (w_g, w_g0))
    for k, why_ex in sc["excluded"]:
        p("EXCLUDED RP trial %d %s" % (k, why_ex))
    for k, why_ex in gex:
        p("EXCLUDED GG trial %d %s" % (k, why_ex))
    p("VERDICT %s %s" % (name, why))
    p("SUCCESSOR %s" % successor_of(name, sc))
    p("PRIOR r>=p %s" % ("HIT" if sc["r"] >= sc["p"] else "MISS"))
    p("PRIOR writes %s" % ("HIT" if w_g == 0 and w_g0 == 0 else "MISS"))
    for arm in ARM_ORDER:
        for cycle in range(1, N_CYCLE + 1):
            c = counts_at(arm, cycle)
            p("COUNT arm %s cycle %d %s" % (
                arm, cycle, " ".join("%s %d" % (nm, c[nm]) for nm in CLASS_NAMES)))
    for arm in ARM_ORDER:
        p("RUN %s %s" % (arm, fmt_counts(label_counts("run", arm))))
        p("QUENCH %s %s" % (arm, fmt_counts(label_counts("quench", arm))))
    for line in grown_other_lines():
        p(line)
    p("LETTER3 %s" % name)
    p("A0 calls chi %d bad %d dset %d bad %d raw %d bad %d" % (
        SEEN["chi"], SEEN["chi_bad"], SEEN["dset"], SEEN["dset_bad"], SEEN["raw"], SEEN["raw_bad"]))
    if any(SEEN[k] for k in ("chi_bad", "dset_bad", "raw_bad")):
        p("A0 BAD")
    write_reports("DONE", None, letters=[
        "LETTER0 HOLD", "LETTER1 HOLD", "LETTER2 HOLD", "LETTER3 %s" % name,
    ], score=sc, ground=(w_g, w_g0, gex), dt_lines=dt_lines)
    p("WALL %.3f" % (time.time() - T0))
    p("DONE")


# relax lines 234-279 SHA-256 0ef8d1d53704a6cba9a08c428346a51947e23936ec3af96db4587b8ef10a9cfb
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

# label_step lines 282-299 SHA-256 5021130938bfedd1b1fc39962c8c40148af56be38d697d5cf5b6bafd910cf66a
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

# classify lines 302-322 SHA-256 a0164f79fd50119c04a778dfdb2597300a712aae22b2fc2421fd928a1ccd398c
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
        p("FAILED")
        raise
