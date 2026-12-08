"""Transparency cell under noise. Sealed run of PREDICTION_tau_cell.md.

Declared new code, in full below. Nothing here is imported from another run.
- The step kernel from the build prompt: grad_rows, chi_rows, TrialNoise.
  Parking is not in the kernel. TB is the per-bond transparency.
- The step loop around that kernel, for one batch of 200 rows.
- The write and erase pumps on K and U only. Step n uses
  a = 2*pi*n/N_RAMP while n < N_RAMP, and
  a = 2*pi*(n - N_HOLD)/N_RAMP while N_HOLD <= n < N_HOLD + N_RAMP.
  Write: A[18] = A0 - a, A[20] = A0 + a.
  Erase: A[18] = A0 + a, A[20] = A0 - a.
  KG and KX stay on A0. After each pump the rows are on A0.
- The quenches, the classes, the score, and the scoped A0 counter.
  Gradient, energy and Hessian calls are not counted.
  chi, sets and crossings are counted. Each of those uses A0.
- Pump prior, as the two sentences in letter 3:
  a pump whose set changes is hit when its net run labels sit on bonds
  18 and 20 only. A pump that starts on the Ground and does not change
  the set is hit when its net is empty or the full turn
  H(9,0)+1, H(10,0)-1, V(10,0)-1, V(10,11)+1.
  A write that leaves the Ground is the first sentence.
- Replay buffer hash: SHA-256 of the float64 bytes of that row.
- U loss reading: the first quench among q0..q10 whose class is not X0,
  and the run labels on bonds 18, 20, 21 and 285 since the quench before.
  qE is the scheduled erase.
"""
import datetime
import hashlib
import math
import os
import subprocess
import sys
import time
import traceback
from datetime import timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

ET = timezone(timedelta(hours=-5))
EXPECT_SEAL = "8b4262709a0f20309f387d862e681990223e81cdfb1f15f466492a0841fb0494"
EXPECT = {
    "drawing_card_v2.py": "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    "SHAPE_LIB.py": "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75",
    "SHAPE_LIB_CHECK.py": "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77",
    "PLAIN_FFXY_PROBE.py": "f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a",
    "CRITERIA_plain_ffxy.md": "8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828",
    "PREDICTION_restore_noise.md": "52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755",
    "PREDICTION_write_hold.md": "c4651460969f9e21aee64d35976c9ea9f83ff0e5268ed4774ad0d50af2d9861e",
    "PREDICTION_lock_cell_final_v2.md": "a6e943cf51e0ef5e0477a6de7b5bf46686e3123004a8cb2fe1f878afd522bc7d",
    "SPEC_controlled_write_shapes_read.md": "c61f0872bef53e8d84b392e9f32a565a8a9add9e5b79d0d46db087af1c176c0d",
    "VERIFY_tau_centre_saddle.out": "4c5a70dd5d25c9b1dceafe79540ded193640d3e9431e12daf1de9d5156463aec",
    "RING_CONTINUATION.out": "3d5f41c5fe7fa5afcce7c093f3af0aa88703c98e9abcd23374827b56c26a812a",
    "TAU_KERNEL_CHECK.out": "917f8ed00da3ccba09b55e9777323afa420d944bb6ab0c4b78f5b45969312e4f",
    "PILOT_tau_cell.out": "21b1bc3c09e5954a69e56426dbf9e850a9ce3ed0741f39a647eb9e2fd20876b1",
    "GROUND_chiralA_H05.npy": "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    "PARKED_2x2.npy": "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857",
}
BUF = {
    "GROUND_chiralA_H05.npy": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "PARKED_2x2.npy": "7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025",
}
NIGHT = "OUTCOME_controlled_write_shapes_read.md"
NIGHT_EXPECT = "9b16450f06bf5509013f1de00d0749b285b9aeeaf382b7457fef872d33ee74f3"
OUTCOME = os.path.join(HERE, "OUTCOME_tau_cell.md")
SESSION = os.path.join(HERE, "SESSION_tau_cell.md")
PART0 = os.path.join(HERE, "part0_stdout.log")

DT = 0.005
DT_F = 0.0025
T_NOISE = 0.05
N_RAMP = 24000
N_HOLD = 24000 + 2400000
N_TOTAL = N_HOLD + N_RAMP
N_HOLD_T0 = 24000 + 240000
N_TOTAL_T0 = N_HOLD_T0 + N_RAMP
N_TRIAL = 50
N_ROW = 200
LOCK = (18, 20, 21, 285)
X0_SET = [9, 10, 141, 142]
WRITE_NET = {18: -1, 20: 1}
ERASE_NET = {18: 1, 20: -1}
FULL_TURN = {18: 1, 20: -1, 21: -1, 285: 1}
E_K_X0 = -213.740028833383
E_K_G = -217.385086507317
E_U_X0 = -228.194222286132
E_U_G = -231.625043365420
ARMS = ("K", "U", "KG", "KX")
Q_STEPS = [N_RAMP + 240000 * m for m in range(11)] + [N_TOTAL]
Q_NAMES = ["q%d" % m for m in range(11)] + ["qE"]

if sys.platform == "win32":
    import ctypes
    ctypes.windll.kernel32.SetProcessAffinityMask(
        ctypes.windll.kernel32.GetCurrentProcess(), 1)

T0 = time.time()
REPORT = []
SESS = None
SEEN = {"chi": 0, "chi_bad": 0, "set": 0, "set_bad": 0, "cross": 0, "cross_bad": 0}
SPEC_HASH = None


def now_et():
    return datetime.datetime.now(ET).strftime("%Y-%m-%d %H:%M:%S -05:00")


def emit(msg, keep=True):
    text = str(msg)
    print(text, flush=True)
    if SESS is not None:
        SESS.write(text + "\n")
    if keep:
        REPORT.append(text)


def detail(msg):
    if SESS is not None:
        SESS.write(str(msg) + "\n")


def flush_sess():
    if SESS is not None:
        SESS.flush()


def sha_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def file_stats(path):
    raw = open(path, "rb").read()
    return hashlib.sha256(raw).hexdigest(), len(raw), raw.count(b"\r"), raw.count(b"\n")


def e12(value):
    return "%.12f" % float(value)


def seed_of(label):
    digest = hashlib.sha256((SPEC_HASH + ":" + label).encode("utf-8")).hexdigest()
    return int(digest[:16], 16)


def arm_of(r):
    return ARMS[r // N_TRIAL]


def trial_of(r):
    return r % N_TRIAL


def buf_hash(ph):
    return hashlib.sha256(np.ascontiguousarray(ph, dtype=np.float64).tobytes()).hexdigest()


def finish(word, code):
    body = "\n".join(REPORT) + "\n"
    with open(OUTCOME, "w", newline="\n", encoding="utf-8") as fh:
        fh.write(body)
    if SESS is not None:
        SESS.flush()
        SESS.close()
    for path in (OUTCOME, SESSION):
        digest, nbyte, cr, lf = file_stats(path)
        print("FILE %s %s bytes %d CR %d LF %d ET %s" % (
            os.path.basename(path), digest, nbyte, cr, lf, now_et()), flush=True)
    print("WALL %.3f" % (time.time() - T0), flush=True)
    print(word, flush=True)
    raise SystemExit(code)


def stop(msg):
    emit("LETTER FAIL %s" % msg)
    finish("STOP", 2)


def check_inputs():
    global SPEC_HASH
    digest, nbyte, cr, lf = file_stats(os.path.join(HERE, "PREDICTION_tau_cell.md"))
    emit("SEAL %s bytes %d CR %d LF %d" % (digest, nbyte, cr, lf))
    if digest != EXPECT_SEAL or nbyte != 21193 or cr != 0 or lf != 244:
        stop("seal")
    SPEC_HASH = digest
    digest, nbyte, cr, lf = file_stats(__file__)
    emit("SCRIPT %s bytes %d CR %d LF %d" % (digest, nbyte, cr, lf))
    for name, exp in EXPECT.items():
        got = sha_file(os.path.join(HERE, name))
        emit("HASH %s %s" % (name, got))
        if got != exp:
            stop("hash %s" % name)
    got = sha_file(os.path.join(HERE, NIGHT))
    emit("NIGHT %s %s" % (NIGHT, got))
    if got != NIGHT_EXPECT:
        stop("night outcome")
    emit("LIBRARY %s" % EXPECT["SHAPE_LIB.py"])


def run_shape_check():
    proc = subprocess.run(
        [sys.executable, "-u", os.path.join(HERE, "SHAPE_LIB_CHECK.py")],
        cwd=HERE, capture_output=True)
    raw = proc.stdout
    err = proc.stderr
    with open(PART0, "wb") as fh:
        fh.write(raw)
        if err:
            fh.write(b"\n")
            fh.write(err)
    text = raw.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n")
    ok = any(line.startswith("ALL PASS") for line in text.splitlines())
    bad = any(line.startswith("NOT ALL PASSED") for line in text.splitlines())
    tail = "\n".join(text.splitlines()[-8:])
    emit("SHAPE_LIB_CHECK exit %d" % proc.returncode)
    for line in tail.splitlines():
        emit("SHAPE_LIB_CHECK %s" % line)
    if proc.returncode != 0 or bad or not ok:
        stop("SHAPE_LIB_CHECK")
    emit("SHAPE_LIB_CHECK ALL PASS")


def install_counters():
    orig_chi, orig_dset, orig_cross = L.chi, L.dset, L.crossings

    def chi_checked(ph):
        n = int(ph.shape[0]) if getattr(ph, "ndim", 1) == 2 else 1
        SEEN["chi"] += n
        return orig_chi(ph)

    def dset_checked(ph):
        SEEN["set"] += 1
        return orig_dset(ph)

    def cross_checked(r0, r1):
        n = 1 if getattr(r0, "ndim", 1) == 1 else int(r0.shape[0])
        SEEN["cross"] += n
        return orig_cross(r0, r1)

    L.chi = chi_checked
    L.dset = dset_checked
    L.crossings = cross_checked


def a0_line():
    emit("A0 chi %d bad %d set %d bad %d cross %d bad %d" % (
        SEEN["chi"], SEEN["chi_bad"], SEEN["set"], SEEN["set_bad"],
        SEEN["cross"], SEEN["cross_bad"]))


def is_a0(A):
    return A is L.A0 or (isinstance(A, np.ndarray) and A.shape == L.A0.shape and bool(np.array_equal(A, L.A0)))


def require_a0(A, kind):
    if not is_a0(A):
        SEEN[kind] += 1


def net_dict(vec):
    return {int(b): int(vec[b]) for b in np.flatnonzero(vec)}


def add_counts(counts, arm, source, phase, vec):
    for b in np.flatnonzero(vec):
        s = int(vec[b])
        if s > 0:
            key = (arm, source, phase, int(b), 1)
            counts[key] = counts.get(key, 0) + s
        elif s < 0:
            key = (arm, source, phase, int(b), -1)
            counts[key] = counts.get(key, 0) + (-s)


def classify_copy(ph, S, e_x0, e_g):
    require_a0(L.A0, "set_bad")
    try:
        q, lab, it = L.relax(ph, L.A0, S)
    except RuntimeError as exc:
        return {"class": "Unclassified", "E": None, "set": None, "lab": None,
                "it": None, "index": None, "zero": None, "reason": str(exc)}
    idx, nz, ev = L.index_zero(q, S)
    s = L.dset(q)
    E = float(L.energy(q, L.A0, S))
    if idx >= 1 or nz >= 2:
        return {"class": "Unclassified", "E": E, "set": s, "lab": lab,
                "it": it, "index": idx, "zero": nz,
                "reason": "index %d zero %d" % (idx, nz)}
    if s == X0_SET and abs(E - e_x0) <= 1e-9:
        name = "X0"
    elif s == [] and abs(E - e_g) <= 1e-9:
        name = "Ground"
    else:
        name = "Other"
    return {"class": name, "E": E, "set": s, "lab": lab, "it": it,
            "index": idx, "zero": nz, "reason": ""}


def energies_for(r):
    if arm_of(r) == "U":
        return E_U_X0, E_U_G, SU
    return E_K_X0, E_K_G, SK


def settled_starts():
    plain = L.setting("plain")
    G = np.load(os.path.join(HERE, "GROUND_chiralA_H05.npy"))
    X = np.load(os.path.join(HERE, "PARKED_2x2.npy"))
    for name, arr in (("GROUND_chiralA_H05.npy", G), ("PARKED_2x2.npy", X)):
        got = buf_hash(arr)
        emit("BUFFER %s %s" % (name, got))
        if got != BUF[name]:
            stop("buffer %s" % name)
    g_plain, _, _ = L.relax(G, L.A0, plain)
    x_plain, _, _ = L.relax(X, L.A0, plain)
    emit("plain ground E %s set %s" % (e12(L.energy(g_plain, L.A0, plain)), L.dset(g_plain)))
    emit("plain X0 E %s set %s" % (e12(L.energy(x_plain, L.A0, plain)), L.dset(x_plain)))
    out = {}
    spec = {
        ("tau", 0.9, "ground"): (g_plain, SK, E_K_G, []),
        ("tau", 0.9, "X0"): (x_plain, SK, E_K_X0, X0_SET),
        ("tau", 0.5, "ground"): (g_plain, SU, E_U_G, []),
        ("tau", 0.5, "X0"): (x_plain, SU, E_U_X0, X0_SET),
    }
    for key, (src, S, e_want, set_want) in spec.items():
        q, _, it = L.relax(src, L.A0, S)
        s = L.dset(q)
        E = float(L.energy(q, L.A0, S))
        idx, nz, ev = L.index_zero(q, S)
        emit("settled %s E %s set %s index %d zero %d relax %d" % (
            key, e12(E), s, idx, nz, it))
        if abs(E - e_want) > 1e-9 or s != set_want or idx != 0 or nz != 1:
            stop("settled %s" % (key,))
        out[key] = q.copy()
    return out


def gradient_check(starts):
    rng = np.random.default_rng(seed_of("check:grad"))
    order = [("tau", 0.9, "ground"), ("tau", 0.9, "X0"), ("tau", 0.5, "ground"), ("tau", 0.5, "X0")]
    rows = []
    for key in order:
        base = starts[key]
        for _copy in range(4):
            rows.append(base + 0.1 * rng.standard_normal(NS))
    PH = np.stack(rows)
    emit("grad batch rows %d order %s" % (PH.shape[0], order))
    drives = [("A0", 0.0)]
    for a in (0.5 * np.pi, np.pi, 1.5 * np.pi):
        drives.append(("write", a))
        drives.append(("erase", a))
    worst = 0.0
    for place, tau, S in (("centre", 0.9, SK), ("centre", 0.5, SU)):
        TB = np.tile(S.tau, (PH.shape[0], 1))
        for mode, a in drives:
            A = np.tile(np.asarray(L.A0, dtype=np.float64), (PH.shape[0], 1))
            if mode == "write":
                A[:, 18] = L.A0[18] - a
                A[:, 20] = L.A0[20] + a
            elif mode == "erase":
                A[:, 18] = L.A0[18] + a
                A[:, 20] = L.A0[20] - a
            gb = grad_rows(PH, A, TB)
            gap = 0.0
            identical = True
            for r in range(PH.shape[0]):
                ref = L.grad(PH[r], A[r], S)
                d = np.max(np.abs(gb[r] - ref))
                gap = max(gap, float(d))
                if not np.array_equal(gb[r], ref):
                    identical = False
            cb = chi_rows(PH)
            SEEN["chi"] += int(PH.shape[0])
            chi_ok = all(np.array_equal(cb[r], L.chi(PH[r])) for r in range(PH.shape[0]))
            emit("grad tau=%g %s a=%.6f gap %.3e identical %s chi %s" % (
                tau, mode, a, gap, identical, chi_ok))
            worst = max(worst, gap)
            if gap > 1e-9 or not chi_ok:
                stop("gradient")
    emit("grad worst gap %.3e" % worst)


def phase_of(n, n_hold):
    if n < N_RAMP:
        return "write"
    if n >= n_hold:
        return "erase"
    return "hold"


def apply_A(A, n, n_hold):
    A[:, 18] = L.A0[18]
    A[:, 20] = L.A0[20]
    if n < N_RAMP:
        a = L.TAU * n / N_RAMP
        A[:100, 18] = L.A0[18] - a
        A[:100, 20] = L.A0[20] + a
    elif n >= n_hold:
        a = L.TAU * (n - n_hold) / N_RAMP
        A[:100, 18] = L.A0[18] + a
        A[:100, 20] = L.A0[20] - a


def integrate(PH, n_hold, n_total, quench_at, noise, fatal_chi, save_x, snaps_on, log_events):
    A = np.tile(np.asarray(L.A0, dtype=np.float64), (N_ROW, 1))
    c_prev = chi_rows(PH)
    SEEN["chi"] += N_ROW
    lab_phase = np.zeros((N_ROW, 3, NB), dtype=np.int64)
    cum = np.zeros((N_ROW, NB), dtype=np.int64)
    snaps = np.full(N_ROW, -1, dtype=np.int64)
    unusable = np.zeros(N_ROW, dtype=bool)
    x_save = np.zeros((2, 5000, NS), dtype=np.float64) if save_x else None
    fine0 = None
    saved_q0 = None
    recs = []
    centre_hits = []
    phase_index = {"write": 0, "hold": 1, "erase": 2}
    counts = {}
    multi = {arm: 0 for arm in ARMS}
    lock_idx = np.array(LOCK)
    prev_lock = np.zeros((N_ROW, 4), dtype=np.int64)
    t0_events = {r: [] for r in range(N_ROW)} if log_events else None
    W = np.rint(np.asarray(L.WIND)).astype(np.int64)
    mask = np.zeros(NF, dtype=bool)
    mask[X0_SET] = True
    names = {step: Q_NAMES[i] for i, step in enumerate(Q_STEPS)}
    if n_total == N_TOTAL_T0:
        names = {N_RAMP: "q0", N_HOLD_T0: "q1", N_TOTAL_T0: "qE"}
    for n in range(n_total):
        apply_A(A, n, n_hold)
        if noise is None:
            x = None
            PH_new = PH - DT * grad_rows(PH, A, TB)
        else:
            x = noise.coarse()
            PH_new = PH - DT * grad_rows(PH, A, TB) + x[TRIAL]
            if save_x and n < 5000:
                x_save[0, n] = x[0]
                x_save[1, n] = x[1]
            if n == 0 and save_x:
                fine0 = np.array(noise.buf[:, 0], dtype=np.float64, copy=True)
        c = chi_rows(PH_new)
        SEEN["chi"] += N_ROW
        changed = np.flatnonzero(np.any(c != c_prev, axis=1))
        if changed.size:
            r0 = PH[changed][:, HD] - PH[changed][:, TL] - A0v
            r1 = PH_new[changed][:, HD] - PH_new[changed][:, TL] - A0v
            kk = L.crossings(r0, r1)
            pred = kk.astype(np.int64) @ W
            actual = c[changed].astype(np.int64) - c_prev[changed].astype(np.int64)
            bad = np.any(pred != actual, axis=1)
            phase = phase_of(n, n_hold)
            pi = phase_index[phase]
            step = n + 1
            tt = step * DT
            for i, r in enumerate(changed):
                r = int(r)
                k = kk[i]
                lab_phase[r, pi] += k
                cum[r] += k
                arm = arm_of(r)
                add_counts(counts, arm, "run", phase, k)
                multi_flag = int(np.count_nonzero(k) > 1)
                if multi_flag:
                    multi[arm] += 1
                if bad[i]:
                    unusable[r] = True
                    emit("UNUSABLE arm %s trial %d step %d" % (arm, trial_of(r), step))
                    if fatal_chi:
                        stop("chi-sum T0")
                nz = np.flatnonzero(k)
                if log_events:
                    t0_events[r].append((step, phase, net_dict(k), multi_flag))
                if nz.size:
                    detail("LABEL step %d t %.3f %s trial %d %s %s%s" % (
                        step, tt, arm, trial_of(r), phase,
                        ", ".join("%s k=%+d" % (L.bname(int(b)), int(k[b])) for b in nz),
                        " MULTI" if multi_flag else ""))
                for b in nz:
                    if int(b) in LOCK and arm in ("K", "KG", "KX"):
                        line = "CENTRE step %d t %.3f %s trial %d %s %s k=%+d%s" % (
                            step, tt, arm, trial_of(r), phase, L.bname(int(b)), int(k[b]),
                            " MULTI" if multi_flag else "")
                        emit(line)
                        centre_hits.append(line)
            if snaps_on and n < N_RAMP:
                diff = c != CHIA
                is_x0 = np.all(diff == mask, axis=1)
                hit = np.flatnonzero(is_x0 & (snaps < 0) & (np.arange(N_ROW) < 100))
                if hit.size:
                    snaps[hit] = step
        elif snaps_on and n < N_RAMP:
            diff = c != CHIA
            is_x0 = np.all(diff == mask, axis=1)
            hit = np.flatnonzero(is_x0 & (snaps < 0) & (np.arange(N_ROW) < 100))
            if hit.size:
                snaps[hit] = n + 1
        PH = PH_new
        c_prev = c
        step = n + 1
        if step in quench_at:
            qname = names[step]
            if qname == "q0" and saved_q0 is None:
                saved_q0 = PH[0].copy()
            buckets = {arm: {"X0": 0, "Ground": 0, "Other": 0, "Unclassified": 0} for arm in ARMS}
            for r in range(N_ROW):
                e_x0, e_g, S = energies_for(r)
                rec = classify_copy(PH[r], S, e_x0, e_g)
                arm = arm_of(r)
                buckets[arm][rec["class"]] += 1
                qlab = rec["lab"]
                if qlab is not None:
                    add_counts(counts, arm, "quench", qname, qlab)
                now_lock = cum[r, lock_idx]
                delta = now_lock - prev_lock[r]
                prev_lock[r] = now_lock.copy()
                centre_since = {int(LOCK[i]): int(delta[i]) for i in range(4) if int(delta[i])}
                row = {
                    "arm": arm, "trial": trial_of(r), "quench": qname, "step": step,
                    "class": rec["class"], "E": rec["E"], "set": rec["set"],
                    "unusable": bool(unusable[r]), "reason": rec["reason"],
                    "qlab": None if qlab is None else net_dict(qlab),
                    "centre_since": centre_since, "index": rec["index"], "zero": rec["zero"],
                }
                if rec["class"] != "Unclassified" and rec["zero"] not in (None, 1):
                    emit("DETAIL %s %s trial %d class %s index %s zero %s" % (
                        arm, qname, trial_of(r), rec["class"], rec["index"], rec["zero"]))
                recs.append(row)
                if rec["class"] in ("Other", "Unclassified"):
                    emit("DETAIL %s %s trial %d %s E %s set %s unusable %d %s" % (
                        arm, qname, trial_of(r), rec["class"],
                        "none" if rec["E"] is None else e12(rec["E"]),
                        rec["set"], int(unusable[r]), rec["reason"]))
                if qlab is not None and np.any(qlab):
                    detail("QLABEL %s %s trial %d %s" % (
                        arm, qname, trial_of(r), L.fmt(net_dict(qlab))))
            for arm in ARMS:
                c = buckets[arm]
                emit("COUNT %s %s X0 %d Ground %d Other %d Unclassified %d" % (
                    arm, qname, c["X0"], c["Ground"], c["Other"], c["Unclassified"]))
            emit("QUENCH %s step %d t %.3f wall %.1f" % (
                qname, step, step * DT, time.time() - T0))
            flush_sess()
        if step % 100000 == 0:
            emit("STEP %d t %.3f wall %.1f" % (step, step * DT, time.time() - T0), keep=False)
            flush_sess()
    return {
        "PH": PH, "lab_phase": lab_phase, "cum": cum, "snaps": snaps,
        "unusable": unusable, "x_save": x_save, "fine0": fine0,
        "saved_q0": saved_q0, "recs": recs, "counts": counts,
        "multi": multi, "t0_events": t0_events, "centre_hits": centre_hits,
    }


def pair_form(events, want):
    if not events:
        return False, "none"
    bonds = {}
    steps = []
    multis = []
    for step, phase, kd, multi_flag in events:
        steps.append(step)
        multis.append(multi_flag)
        for b, s in kd.items():
            bonds[b] = bonds.get(b, 0) + int(s)
    if bonds != want:
        return False, "net %s" % bonds
    if len(events) == 1 and multis[0]:
        return True, "MULTI step %d" % steps[0]
    if len(events) == 2 and abs(steps[0] - steps[1]) == 1 and not multis[0] and not multis[1]:
        return True, "consecutive %d %d" % (steps[0], steps[1])
    return False, "form steps %s" % steps


def t0_check(gK, gU, xK):
    PH = np.zeros((N_ROW, NS), dtype=np.float64)
    PH[:50] = gK
    PH[50:100] = gU
    PH[100:150] = gK
    PH[150:] = xK
    out = integrate(
        PH, N_HOLD_T0, N_TOTAL_T0,
        {N_RAMP, N_HOLD_T0, N_TOTAL_T0},
        None, True, False, False, True)
    want_class = {
        ("K", "q0"): "X0", ("K", "q1"): "X0", ("K", "qE"): "Ground",
        ("U", "q0"): "X0", ("U", "q1"): "X0", ("U", "qE"): "Ground",
        ("KG", "q0"): "Ground", ("KG", "q1"): "Ground", ("KG", "qE"): "Ground",
        ("KX", "q0"): "X0", ("KX", "q1"): "X0", ("KX", "qE"): "X0",
    }
    by = {}
    for rec in out["recs"]:
        by[(rec["arm"], rec["trial"], rec["quench"])] = rec
    ok = True
    for arm, base in (("K", 0), ("U", 50), ("KG", 100), ("KX", 150)):
        ev0 = out["t0_events"][base]
        for k in range(N_TRIAL):
            r = base + k
            if out["t0_events"][r] != ev0:
                emit("T0 diverge %s trial %d" % (arm, k))
                ok = False
            for qn in ("q0", "q1", "qE"):
                rec = by[(arm, k, qn)]
                exp = want_class[(arm, qn)]
                if k == 0:
                    emit("T0 CLASS %s %s %s E %s set %s expect %s" % (
                        arm, qn, rec["class"],
                        "none" if rec["E"] is None else e12(rec["E"]),
                        rec["set"], exp))
                if rec["class"] != exp or rec["unusable"]:
                    ok = False
        write_ev = [e for e in ev0 if e[1] == "write"]
        hold_ev = [e for e in ev0 if e[1] == "hold"]
        erase_ev = [e for e in ev0 if e[1] == "erase"]
        if arm in ("K", "U"):
            wok, wform = pair_form(write_ev, WRITE_NET)
            eok, eform = pair_form(erase_ev, ERASE_NET)
            emit("T0 LABELS %s write %s %s" % (arm, wok, wform))
            emit("T0 LABELS %s hold %d" % (arm, len(hold_ev)))
            emit("T0 LABELS %s erase %s %s" % (arm, eok, eform))
            for e in ev0:
                emit("T0 EVENT %s step %d %s %s%s" % (
                    arm, e[0], e[1], e[2], " MULTI" if e[3] else ""))
            if not wok or not eok or hold_ev:
                ok = False
        else:
            emit("T0 LABELS %s events %d" % (arm, len(ev0)))
            if ev0:
                ok = False
    if not ok:
        stop("T0")
    emit("T0 PASS")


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


def index_recs(recs):
    by = {arm: {} for arm in ARMS}
    for rec in recs:
        by[rec["arm"]].setdefault(rec["quench"], {})[rec["trial"]] = rec
    return by


def score_run(recs):
    by = index_recs(recs)
    lines = []

    def bad(rec):
        return rec["unusable"] or rec["class"] == "Unclassified"

    write_out, w_trials, wp_trials, miss_w = [], [], [], []
    both, neither = [], []
    for t in range(N_TRIAL):
        K = by["K"]["q0"][t]
        G = by["KG"]["q0"][t]
        if bad(K) or bad(G):
            why = []
            if K["unusable"] or G["unusable"]:
                why.append("unusable")
            if K["class"] == "Unclassified" or G["class"] == "Unclassified":
                why.append("Unclassified")
            write_out.append((t, "+".join(why)))
            continue
        if K["class"] == "X0" and G["class"] != "X0":
            w_trials.append(t)
        elif K["class"] != "X0" and G["class"] == "X0":
            wp_trials.append(t)
        elif K["class"] == "X0" and G["class"] == "X0":
            both.append(t)
        else:
            neither.append(t)
        if K["class"] != "X0":
            miss_w.append(t)
    n_w = len(w_trials) + len(wp_trials)
    num_w, den_w, below_w = binom_tail(len(w_trials), n_w) if n_w else (1, 1, False)
    scored_w = [t for t in range(N_TRIAL) if all(t != x[0] for x in write_out)]
    write_confirmed = (
        bool(scored_w)
        and all(by["K"]["q0"][t]["class"] == "X0" for t in scored_w)
        and len(w_trials) > len(wp_trials)
        and below_w)
    lines.append("WRITE w %d wprime %d n %d tail %d/%d below %s" % (
        len(w_trials), len(wp_trials), n_w, num_w, den_w, below_w))
    lines.append("WRITE trials %s" % w_trials)
    lines.append("WRITE reverse %s" % wp_trials)
    lines.append("WRITE both_X0 %s" % both)
    lines.append("WRITE neither %s" % neither)
    lines.append("WRITE excluded %s" % write_out)
    lines.append("WRITE miss %s" % miss_w)

    lpart_out, lpart, h_trials, h_out, miss_h = [], [], [], [], []
    for t in range(N_TRIAL):
        K0 = by["K"]["q0"][t]
        if K0["class"] != "X0" or K0["unusable"]:
            if K0["class"] == "X0" and K0["unusable"]:
                lpart_out.append((t, "unusable"))
            continue
        reasons = []
        for m in range(1, 11):
            rec = by["K"]["q%d" % m][t]
            if rec["unusable"]:
                reasons.append("unusable")
            if rec["class"] == "Unclassified":
                reasons.append("Unclassified@q%d" % m)
        if reasons:
            lpart_out.append((t, "+".join(sorted(set(reasons)))))
            continue
        lpart.append(t)
        held = all(by["K"]["q%d" % m][t]["class"] == "X0" for m in range(1, 11))
        if not held:
            miss_h.append(t)
        U0 = by["U"]["q0"][t]
        U10 = by["U"]["q10"][t]
        if U0["unusable"] or U0["class"] != "X0":
            why = "U unusable" if U0["unusable"] else "U not X0 at q0"
            h_out.append((t, why))
        elif U10["unusable"] or U10["class"] == "Unclassified":
            h_out.append((t, "U unusable" if U10["unusable"] else "U Unclassified at q10"))
        elif U10["class"] != "X0":
            h_trials.append(t)
    lpart_holds = len(miss_h) == 0
    h = len(h_trials)
    hold_confirmed = lpart_holds and h >= 7
    lines.append("HOLD lpart %d holds %s h %d tail 1/2^%d" % (
        len(lpart), lpart_holds, h, h))
    lines.append("HOLD lpart_trials %s" % lpart)
    lines.append("HOLD h_trials %s" % h_trials)
    lines.append("HOLD lpart_excluded %s" % lpart_out)
    lines.append("HOLD h_excluded %s" % h_out)
    lines.append("HOLD miss %s" % miss_h)

    erase_out, e_trials, ep_trials, miss_e = [], [], [], []
    both_e, neither_e = [], []
    for t in range(N_TRIAL):
        K = by["K"]["qE"][t]
        X = by["KX"]["qE"][t]
        if bad(K) or bad(X):
            why = []
            if K["unusable"] or X["unusable"]:
                why.append("unusable")
            if K["class"] == "Unclassified" or X["class"] == "Unclassified":
                why.append("Unclassified")
            erase_out.append((t, "+".join(why)))
            continue
        if K["class"] == "Ground" and X["class"] != "Ground":
            e_trials.append(t)
        elif K["class"] != "Ground" and X["class"] == "Ground":
            ep_trials.append(t)
        elif K["class"] == "Ground" and X["class"] == "Ground":
            both_e.append(t)
        else:
            neither_e.append(t)
        if K["class"] != "Ground":
            miss_e.append(t)
    n_e = len(e_trials) + len(ep_trials)
    num_e, den_e, below_e = binom_tail(len(e_trials), n_e) if n_e else (1, 1, False)
    scored_e = [t for t in range(N_TRIAL) if all(t != x[0] for x in erase_out)]
    erase_confirmed = (
        bool(scored_e)
        and all(by["K"]["qE"][t]["class"] == "Ground" for t in scored_e)
        and len(e_trials) > len(ep_trials)
        and below_e)
    lines.append("ERASE e %d eprime %d n %d tail %d/%d below %s" % (
        len(e_trials), len(ep_trials), n_e, num_e, den_e, below_e))
    lines.append("ERASE trials %s" % e_trials)
    lines.append("ERASE reverse %s" % ep_trials)
    lines.append("ERASE both_Ground %s" % both_e)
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
    lines.append("FAIL_REASONS %s" % fail_reasons)
    lines.append("VERDICT %s" % verdict)
    for line in lines:
        emit(line)
    return verdict, by


def on_support(bonds, allowed):
    return set(bonds) <= set(allowed)


def priors(by, run, snaps):
    same_miss = []
    for t in range(N_TRIAL):
        if by["K"]["q0"][t]["class"] == "X0" and by["KX"]["q0"][t]["class"] == "X0":
            for m in range(1, 11):
                qn = "q%d" % m
                if by["K"][qn][t]["class"] != by["KX"][qn][t]["class"]:
                    same_miss.append(t)
                    break
    emit("PRIOR same_bit %s miss %s" % ("HIT" if not same_miss else "MISS", same_miss))
    kg_miss = []
    for t in range(N_TRIAL):
        for qn in Q_NAMES:
            if by["KG"][qn][t]["class"] != "Ground":
                kg_miss.append((t, qn, by["KG"][qn][t]["class"]))
                break
    emit("PRIOR junctions_write_nothing %s miss %s" % ("HIT" if not kg_miss else "MISS", kg_miss))
    centre_k, centre_kx = [], []
    for line in run["centre_hits"]:
        if " K " in " %s " % line and " hold " in line:
            centre_k.append(line)
        if " KX " in line:
            centre_kx.append(line)
    centre_hit = not centre_k and not centre_kx
    emit("PRIOR centre_junction %s K_hold %d KX %d" % (
        "HIT" if centre_hit else "MISS", len(centre_k), len(centre_kx)))
    pump_miss = []
    for arm, base in (("K", 0), ("U", 50)):
        for t in range(N_TRIAL):
            r = base + t
            for phase, start_q, end_q, start_set in (
                ("write", None, "q0", []),
                ("erase", "q10", "qE", None),
            ):
                pi = {"write": 0, "erase": 2}[phase]
                net = net_dict(run["lab_phase"][r, pi])
                end = by[arm][end_q][t]
                if start_q is None:
                    start_cls, s0 = "Ground", []
                else:
                    start = by[arm][start_q][t]
                    start_cls, s0 = start["class"], start["set"]
                changed = end["set"] != s0
                if start_cls == "Ground" and not changed:
                    ok = (net == {} or net == FULL_TURN)
                    rule = "ground-unchanged"
                elif changed:
                    ok = on_support(net, (18, 20))
                    rule = "set-changed"
                else:
                    ok = on_support(net, (18, 20))
                    rule = "unchanged"
                if not ok:
                    pump_miss.append((arm, t, phase, rule, start_cls, s0, end["set"], net))
    emit("PRIOR wire_pair %s miss %d" % ("HIT" if not pump_miss else "MISS", len(pump_miss)))
    for item in pump_miss:
        emit("PRIOR wire_pair trial %s" % (item,))
    other_u = []
    for t in range(N_TRIAL):
        for qn in Q_NAMES:
            if by["U"][qn][t]["class"] == "Other":
                other_u.append((t, qn, by["U"][qn][t]["set"]))
    emit("PRIOR U_losses_ground %s miss %s" % ("HIT" if not other_u else "MISS", other_u))
    u_write_miss = [t for t in range(N_TRIAL) if by["U"]["q0"][t]["class"] != "X0"]
    emit("PRIOR U_write %s miss %s" % ("HIT" if not u_write_miss else "MISS", u_write_miss))
    step_miss = []
    for t in range(N_TRIAL):
        sk = int(snaps[t])
        su = int(snaps[50 + t])
        if sk < 0 or su < 0 or abs(sk - su) > 1:
            step_miss.append((t, sk, su))
    emit("PRIOR write_step %s miss %s" % ("HIT" if not step_miss else "MISS", step_miss))
    for arm, base in (("K", 0), ("U", 50)):
        emit("SNAP %s %s" % (arm, [int(snaps[base + t]) for t in range(N_TRIAL)]))


def u_loss_reading(by):
    order = ["q%d" % m for m in range(11)]
    for t in range(N_TRIAL):
        first = None
        for qn in order:
            if by["U"][qn][t]["class"] != "X0":
                first = qn
                break
        if first is None:
            continue
        emit("U_LOSS trial %d first %s centre_since %s" % (
            t, first, by["U"][first][t]["centre_since"]))


def pump_nets(run):
    for arm, base in (("K", 0), ("U", 50)):
        for t in range(N_TRIAL):
            r = base + t
            emit("PUMPNET %s trial %d step %d write %s erase %s" % (
                arm, t, int(run["snaps"][r]),
                net_dict(run["lab_phase"][r, 0]),
                net_dict(run["lab_phase"][r, 2])))


def count_lines(counts):
    for key in sorted(counts, key=lambda k: (k[0], k[1], k[2], k[3], -k[4])):
        arm, source, phase, bond, sign = key
        emit("LABELS %s %s %s %s sign %+d count %d" % (
            arm, source, phase, L.bname(bond), sign, counts[key]))


def letter2(saved_q0, x_save, fine0, gK):
    emit("SHARED k=0 %s" % fine0[0].tobytes().hex())
    emit("SHARED k=1 %s" % fine0[1].tobytes().hex())
    emit("SHARED preview k=0 %.17g %.17g %.17g" % tuple(fine0[0, :3]))
    emit("SHARED preview k=1 %.17g %.17g %.17g" % tuple(fine0[1, :3]))
    noise = TrialNoise([seed_of("trial:%d" % k) for k in range(N_TRIAL)], T_NOISE, DT_F)
    PH = np.zeros((N_ROW, NS), dtype=np.float64)
    PH[:50] = gK
    PH[50:100] = gU_global
    PH[100:150] = gK
    PH[150:] = xK_global
    out = integrate(PH, N_HOLD, N_RAMP, set(), noise, False, False, False, False)
    same = bool(np.array_equal(out["PH"][0], saved_q0))
    digest = buf_hash(out["PH"][0])
    emit("REPLAY row0 %s match %s saved %s" % (digest, same, buf_hash(saved_q0)))
    s = math.sqrt(2.0 * T_NOISE * DT_F)
    mx = 0.0
    for k in (0, 1):
        g = np.random.default_rng(seed_of("trial:%d" % k))
        for j in range(5000):
            xo = s * g.standard_normal(NS) + s * g.standard_normal(NS)
            mx = max(mx, float(np.max(np.abs(xo - x_save[k, j]))))
    emit("NOISE_SLOT largest_difference %.3e" % mx)
    if not same or mx != 0.0:
        stop("letter 2")
    emit("LETTER2 checks PASS")
    dt_read(gK)


def dt_read(gK):
    n_fine_ramp = int(round(120.0 / DT_F))
    n_fine_q1 = int(round(1320.0 / DT_F))
    s = math.sqrt(2.0 * T_NOISE * DT_F)
    PH = np.tile(gK, (5, 1))
    gens = [np.random.default_rng(seed_of("trial:%d" % k)) for k in range(5)]
    TB5 = np.tile(SK.tau, (5, 1))
    A = np.tile(np.asarray(L.A0, dtype=np.float64), (5, 1))
    got = {}
    for n in range(n_fine_q1):
        A[:, 18] = L.A0[18]
        A[:, 20] = L.A0[20]
        if n < n_fine_ramp:
            a = L.TAU * n / n_fine_ramp
            A[:, 18] = L.A0[18] - a
            A[:, 20] = L.A0[20] + a
        xi = np.stack([g.standard_normal(NS) for g in gens])
        PH = PH - DT_F * grad_rows(PH, A, TB5) + s * xi
        step = n + 1
        if step == n_fine_ramp or step == n_fine_q1:
            qn = "q0" if step == n_fine_ramp else "q1"
            for k in range(5):
                rec = classify_copy(PH[k], SK, E_K_X0, E_K_G)
                got[(k, qn)] = rec["class"]
            emit("DT_READ %s wall %.1f" % (qn, time.time() - T0))
            flush_sess()
    for k in range(5):
        emit("DT_READ trial %d q0 %s q1 %s" % (k, got[(k, "q0")], got[(k, "q1")]))


def main():
    global SESS, SPEC_HASH, np, L, D, NS, NB, NF, HD, TL, A0v, CHIA
    global SK, SU, TB, TRIAL, grad_rows, chi_rows, TrialNoise
    global gU_global, xK_global
    SESS = open(SESSION, "w", newline="\n", encoding="utf-8")
    emit("start ET %s" % now_et())
    check_inputs()
    import numpy as np
    emit("Python %s NumPy %s SciPy imported False" % (sys.version.split()[0], np.__version__))
    import SHAPE_LIB as L
    run_shape_check()
    install_counters()
    D = L.D
    assert D.M == 16
    HD, TL, NS = D.HD, D.TL, D.NS
    NB = int(L.NB)
    NF = int(L.NF)
    H1 = np.array([np.flatnonzero(HD == s)[0] for s in range(NS)])
    H2 = np.array([np.flatnonzero(HD == s)[1] for s in range(NS)])
    T1 = np.array([np.flatnonzero(TL == s)[0] for s in range(NS)])
    T2 = np.array([np.flatnonzero(TL == s)[1] for s in range(NS)])
    FB = np.array([np.flatnonzero(D.FM[:, f]) for f in range(D.NF)])
    FS = np.array([D.FM[FB[f], f] for f in range(D.NF)])

    def grad_rows(PH, A, TB_):
        """PH (R,144); A, TB (R,288). Junction energy -(4/tau) sqrt(1 - tau sin^2(th/2)) where TB = tau > 0,
           -cos(th) where TB = 0 (there the expression below is sin(th) exactly)."""
        th = PH[:, HD] - PH[:, TL] - A
        d = np.sin(th) / np.sqrt(1.0 - TB_ * (0.5 - 0.5 * np.cos(th)))
        return d[:, H1] + d[:, H2] - d[:, T1] - d[:, T2]

    def chi_rows(PH):
        """chi at A0 for every row, as L.chi."""
        wr = D.wrap(PH[:, HD] - PH[:, TL] - D.A0)
        return np.rint((wr[:, FB] * FS).sum(axis=2) / np.pi).astype(int)

    class TrialNoise:
        """One generator per trial. Fine step j of trial k uses normals 144j to 144j+143 of trial k's stream.
        Drawn in blocks of BLOCK fine steps (BLOCK even, so a dt step's two fine draws never straddle blocks)."""
        BLOCK = 4096
        def __init__(self, seeds, T, dt_f):
            self.g = [np.random.default_rng(s) for s in seeds]
            self.s = np.sqrt(2.0 * T * dt_f); self.buf = None; self.pos = self.BLOCK
        def coarse(self):
            """(K,144): each trial's dt-step increment, the sum of its two fine increments sqrt(2T dt_f)*xi."""
            if self.pos == self.BLOCK:
                self.buf = np.stack([g.standard_normal((self.BLOCK, NS)) for g in self.g]); self.pos = 0
            x = self.s * self.buf[:, self.pos] + self.s * self.buf[:, self.pos + 1]; self.pos += 2
            return x

    globals().update(grad_rows=grad_rows, chi_rows=chi_rows, TrialNoise=TrialNoise)
    A0v = np.asarray(L.A0, dtype=np.float64)
    CHIA = np.asarray(L.CHIA)
    SK = L.setting("tau", 0.9, "centre")
    SU = L.setting("tau", 0.5, "centre")
    globals().update(SK=SK, SU=SU, A0v=A0v, CHIA=CHIA, NS=NS, NB=NB, NF=NF, HD=HD, TL=TL)
    TB = np.zeros((N_ROW, NB), dtype=np.float64)
    TB[:50] = SK.tau
    TB[50:100] = SU.tau
    TB[100:] = SK.tau
    TRIAL = np.tile(np.arange(N_TRIAL), 4)
    globals().update(TB=TB, TRIAL=TRIAL)
    emit("seed trial:0 %d" % seed_of("trial:0"))
    emit("seed trial:1 %d" % seed_of("trial:1"))
    emit("seed check:grad %d" % seed_of("check:grad"))
    g0 = np.random.default_rng(seed_of("trial:0"))
    n3 = g0.standard_normal(3)
    emit("trial0 first3 %.17g %.17g %.17g" % (n3[0], n3[1], n3[2]))
    starts = settled_starts()
    gradient_check(starts)
    gK = starts[("tau", 0.9, "ground")]
    xK = starts[("tau", 0.9, "X0")]
    gU = starts[("tau", 0.5, "ground")]
    gU_global = gU
    xK_global = xK
    globals().update(gU_global=gU, xK_global=xK)
    emit("T0 start")
    t0_check(gK, gU, xK)
    a0_line()
    if SEEN["chi_bad"] or SEEN["set_bad"] or SEEN["cross_bad"]:
        stop("A0 letter 0")
    emit("LETTER0 PASS")
    flush_sess()
    PH = np.zeros((N_ROW, NS), dtype=np.float64)
    PH[:50] = gK
    PH[50:100] = gU
    PH[100:150] = gK
    PH[150:] = xK
    noise = TrialNoise([seed_of("trial:%d" % k) for k in range(N_TRIAL)], T_NOISE, DT_F)
    emit("LETTER1 start")
    run = integrate(
        PH, N_HOLD, N_TOTAL, set(Q_STEPS), noise, False, True, True, False)
    emit("LETTER1 complete")
    by_main = index_recs(run["recs"])
    pump_nets(run)
    u_loss_reading(by_main)
    count_lines(run["counts"])
    emit("MULTI %s" % run["multi"])
    a0_line()
    if SEEN["chi_bad"] or SEEN["set_bad"] or SEEN["cross_bad"]:
        stop("A0 letter 1")
    emit("LETTER2 start")
    letter2(run["saved_q0"], run["x_save"], run["fine0"], gK)
    for k in range(5):
        q0 = by_main["K"]["q0"][k]
        q1 = by_main["K"]["q1"][k]
        emit("DT_COARSE trial %d q0 %s q1 %s" % (k, q0["class"], q1["class"]))
    emit("LETTER3 start")
    verdict, by_main = score_run(run["recs"])
    priors(by_main, run, run["snaps"])
    emit("OVERALL %s" % verdict)
    finish("DONE", 0)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        traceback.print_exc()
        try:
            emit("LETTER FAIL exception")
            finish("STOP", 2)
        except Exception:
            print("STOP", flush=True)
            raise
