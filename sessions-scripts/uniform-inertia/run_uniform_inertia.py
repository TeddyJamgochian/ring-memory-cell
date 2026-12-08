"""Uniform array with inertia. Sealed run of PREDICTION_uniform_inertia.md.

Changes from run_uniform_array_v2.py (4a97a7e9128fbe3bfd4565f08c0441b9cd9b985581a16b52fe5f518c2b2f8f53):
- The letter is PREDICTION_uniform_inertia.md, seal ee391a8917d897642a500759d75484a06f114e75f091fe05ee40123949a90417,
  30991 bytes, CR 0, LF 291. Outputs are OUTCOME_uniform_inertia.md and SESSION_uniform_inertia.md.
  The v2 outcome hash is printed.
- Seed labels are inertia-noise:k, inertia-draw:k and inertia-check:grad. No other seed.
- U's transmission is 0.70 on every bond.
- The step is semi-implicit Euler with BETA_C = 2. Velocity starts at zero.
  A quench relaxes a copy of the positions. Velocity is not part of it.
- Overshoot is a class, after Unclassified and before X0, Ground and Other.
  An Overshoot is a miss wherever D must be X0 or on the Ground.
- Letter 0 opens with the short inertia check on C alone. A miss stops the file.
- Letter 0 checks one inertial step against SHAPE_LIB's grad, to 1e-12, in v and in phi.
  The T = 0 check uses the inertial step.
- Letter 2 replays positions and velocities, checks equipartition on DG, and
  reads trials 0-4 of D through q1 at dt_f with the inertial step.
- Class counts include Overshoot. Each pump prints the crossings of bonds 18 and 20.
- Priors add: no Overshoot, fewer than 20 crossings of each pair bond on D's pumps,
  U not X0 at q10 in at least 40 written trials, S still X0 at q10 in at least 47
  written trials, and the same classes at dt and at dt_f.

Code carried from v2, unchanged except the items above. Nothing here is imported from another run.
- The step kernel: grad_rows, chi_rows, TrialNoise. Bond energy is
  JB * -(4/TB) sqrt(1 - TB sin^2(th/2)), with TB > 0 on every bond.
  There is no parking term.
- The disorder draws. Trial k draws xi then eta from seed("inertia-draw:k").
  D, DG and DX clip J = 1 + 0.05 xi to [0.5, 1.5] and tau = 0.94 + 0.03 eta
  to [0.80, 0.99]. S uses 0.10 on the same xi. U reuses D's J and sets
  tau = 0.70. C is J = 1 and tau = 0.94. Clip counts are taken before clipping.
- The step loop for one batch of 300 rows. D, U, C and S take the pumps.
  DG and DX stay on A0. Write: A[18] = A0 - a, A[20] = A0 + a, with
  a = 2*pi*n/N_RAMP. Erase: the signs reverse and a starts at N_HOLD.
- The quenches, the classes against each row's own rests, the score,
  and the scoped A0 counter. Gradient, energy and Hessian calls are not counted.
- Letter 0: a D trial whose rest or T = 0 landing misses is left out of every
  D count. A landing matches when the classes are the named ones and the pump
  nets are the named pairs, at any steps, with no other bond labelled.
  A U trial is left out of h only. An S trial is reported. The file
  stops if C misses, if DG or DX misses in a trial still in D's counts, or if
  more than 5 D trials are left out.
- Replay buffer hash: SHA-256 of the float64 bytes of that row.
- A loss is the first quench among q0..q10 whose class is not X0.
  qE is the scheduled erase. The centre net is the run labels on bonds
  18, 20, 21 and 285 since the quench before.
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
EXPECT_SEAL = "ee391a8917d897642a500759d75484a06f114e75f091fe05ee40123949a90417"
V2_OUTCOME = "feb2809b04dd9c50dee5a53e440ea09e1ebec42f019054247a5d4df0f37896a3"
EXPECT = {
    "drawing_card_v2.py": "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    "SHAPE_LIB.py": "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75",
    "SHAPE_LIB_CHECK.py": "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77",
    "PREDICTION_restore_noise.md": "52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755",
    "PREDICTION_uniform_array_v2.md": "78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9",
    "UNIFORM_KERNEL_CHECK.out": "b7a7bc6e72a171e7a2abb3f749cd22ecf2a30a89c061f3670f235a06b58f391e",
    "INERTIA_T0_CHECK.out": "7eeff67b16a54f7bae75b580b4e4075e31d36b3f885164864d83d8040a8c1261",
    "PILOT_uniform_inertia.out": "4ad51153635e53249b4b0275bad9a4068b62fc616caabb86a5e3845b50deab38",
    "PILOT_U_power.out": "a1d663507661bf8817b33cec2c66d65b0e46a86044cca0d93de7dc0604cf58b3",
    "STATIC_U_tau.out": "92a5b6de3d88aea163e5e07acd15be0fe9b8cdbbe392751fe5c3d257cb3aef3b",
    "PILOT_U_tau.out": "85e4b0a01f21980b1d32bbaff796d8f7660b9914beaab77a77fb216e04596db2",
    "PILOT_write_crossings.out": "31e7db1ef75da748a1f83e6f2cd502874f4d71a8de1a82e0bdb452cf987c9fea",
    "GROUND_chiralA_H05.npy": "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    "PARKED_2x2.npy": "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857",
}
BUF = {
    "GROUND_chiralA_H05.npy": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "PARKED_2x2.npy": "7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025",
}
OUTCOME = os.path.join(HERE, "OUTCOME_uniform_inertia.md")
SESSION = os.path.join(HERE, "SESSION_uniform_inertia.md")
PART0 = os.path.join(HERE, "part0_stdout.log")

DT = 0.005
DT_F = 0.0025
T_NOISE = 0.05
BETA_C = 2.0
N_RAMP = 24000
N_HOLD = 24000 + 2400000
N_TOTAL = N_HOLD + N_RAMP
N_HOLD_T0 = 24000 + 240000
N_TOTAL_T0 = N_HOLD_T0 + N_RAMP
N_TRIAL = 50
N_ROW = 300
LOCK = (18, 20, 21, 285)
X0_SET = [9, 10, 141, 142]
WRITE_NET = {18: -1, 20: 1}
ERASE_NET = {18: 1, 20: -1}
FULL_TURN = {18: 1, 20: -1, 21: -1, 285: 1}
E_C_G = -1138.056800749073
E_C_X = -1133.989965055457
ARMS = ("D", "U", "DG", "DX", "C", "S")
BASE = {"D": 0, "U": 50, "DG": 100, "DX": 150, "C": 200, "S": 250}
Q_STEPS = [N_RAMP + 240000 * m for m in range(11)] + [N_TOTAL]
Q_NAMES = ["q%d" % m for m in range(11)] + ["qE"]
CENTRE_ARMS = ("D", "DG", "DX", "C", "S")
PUMP_ARMS = ("D", "U", "C", "S")

if sys.platform == "win32":
    import ctypes
    ctypes.windll.kernel32.SetProcessAffinityMask(
        ctypes.windll.kernel32.GetCurrentProcess(), 1)

T0 = time.time()
REPORT = []
SESS = None
SEEN = {"chi": 0, "chi_bad": 0, "set": 0, "set_bad": 0, "cross": 0, "cross_bad": 0}
SPEC_HASH = None
FAIL_D = set()
FAIL_U = set()
FAIL_S = set()
IN_LETTER0 = True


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
    if IN_LETTER0:
        a0_line()
    emit("LETTER FAIL %s" % msg)
    finish("STOP", 2)


def check_inputs():
    global SPEC_HASH
    digest, nbyte, cr, lf = file_stats(os.path.join(HERE, "PREDICTION_uniform_inertia.md"))
    line = "SEAL %s bytes %d CR %d LF %d" % (digest, nbyte, cr, lf)
    print(line, flush=True)
    if digest != EXPECT_SEAL or nbyte != 30991 or cr != 0 or lf != 291:
        print("STOP", flush=True)
        raise SystemExit(2)
    SPEC_HASH = digest
    global SESS
    SESS = open(SESSION, "w", newline="\n", encoding="utf-8")
    SESS.write(line + "\n")
    REPORT.append(line)
    digest, nbyte, cr, lf = file_stats(__file__)
    emit("SCRIPT %s bytes %d CR %d LF %d" % (digest, nbyte, cr, lf))
    for name, exp in EXPECT.items():
        got = sha_file(os.path.join(HERE, name))
        emit("HASH %s %s" % (name, got))
        if got != exp:
            stop("hash %s" % name)
    emit("LIBRARY %s" % EXPECT["SHAPE_LIB.py"])
    v2_hash = sha_file(os.path.join(HERE, "OUTCOME_uniform_array_v2.md"))
    emit("V2_OUTCOME %s" % v2_hash)
    if v2_hash != V2_OUTCOME:
        stop("hash OUTCOME_uniform_array_v2.md")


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


def classify_copy(ph, S, e_x0, e_g, overshoot_net=False):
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
    chi_q = L.chi(q)
    if overshoot_net or bool(np.any(np.abs(chi_q) >= 3)):
        return {"class": "Overshoot", "E": E, "set": s, "lab": lab, "it": it,
                "index": idx, "zero": nz, "reason": "overshoot"}
    name = "Other"
    if e_x0 is not None and s == X0_SET and abs(E - e_x0) <= 1e-9:
        name = "X0"
    elif e_g is not None and s == [] and abs(E - e_g) <= 1e-9:
        name = "Ground"
    return {"class": name, "E": E, "set": s, "lab": lab, "it": it,
            "index": idx, "zero": nz, "reason": ""}


def nclip(x, lo, hi):
    return int(np.count_nonzero((x < lo) | (x > hi)))


def build_draws():
    JB = np.zeros((N_ROW, NB), dtype=np.float64)
    TB = np.zeros((N_ROW, NB), dtype=np.float64)
    clips = {arm: 0 for arm in ARMS}
    xi0 = eta0 = None
    for k in range(N_TRIAL):
        gen = np.random.default_rng(seed_of("inertia-draw:%d" % k))
        xi = gen.standard_normal(NB)
        eta = gen.standard_normal(NB)
        if k == 0:
            xi0 = xi[:3].copy()
            eta0 = eta[:3].copy()
        j_d = 1.0 + 0.05 * xi
        t_d = 0.94 + 0.03 * eta
        j_s = 1.0 + 0.10 * xi
        c_d = nclip(j_d, 0.5, 1.5) + nclip(t_d, 0.80, 0.99)
        c_s = nclip(j_s, 0.5, 1.5) + nclip(t_d, 0.80, 0.99)
        for arm in ("D", "DG", "DX"):
            clips[arm] += c_d
        clips["S"] += c_s
        j_d = np.clip(j_d, 0.5, 1.5)
        t_d = np.clip(t_d, 0.80, 0.99)
        j_s = np.clip(j_s, 0.5, 1.5)
        for base in (BASE["D"], BASE["DG"], BASE["DX"]):
            JB[base + k] = j_d
            TB[base + k] = t_d
        JB[BASE["U"] + k] = j_d
        TB[BASE["U"] + k] = 0.70
        JB[BASE["C"] + k] = 1.0
        TB[BASE["C"] + k] = 0.94
        JB[BASE["S"] + k] = j_s
        TB[BASE["S"] + k] = t_d
    emit("XI0 %.17g %.17g %.17g" % (xi0[0], xi0[1], xi0[2]))
    emit("ETA0 %.17g %.17g %.17g" % (eta0[0], eta0[1], eta0[2]))
    for arm in ARMS:
        emit("CLIP %s %d" % (arm, clips[arm]))
    for arm in ("D", "S"):
        base = BASE[arm]
        for k in range(N_TRIAL):
            r = base + k
            bits = " ".join("%d J %.17g tau %.17g" % (b, JB[r, b], TB[r, b]) for b in LOCK)
            emit("JUNCTION %s trial %d %s" % (arm, k, bits))
    return JB, TB


def rest_ok(kind, s, idx, nz, E, e_want):
    if idx != 0 or nz != 1:
        return False
    if kind == "ground" and s != []:
        return False
    if kind == "X0" and s != X0_SET:
        return False
    if e_want is not None and abs(E - e_want) > 1e-9:
        return False
    return True


def settle_one(src, S):
    try:
        q, lab, it = L.relax(src, L.A0, S)
    except RuntimeError as exc:
        return src.copy(), None, None, None, None, str(exc)
    idx, nz, ev = L.index_zero(q, S)
    s = L.dset(q)
    E = float(L.energy(q, L.A0, S))
    return q.copy(), E, s, idx, nz, ""


def settled_starts(JB, TB):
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
    settings = []
    g_rest = np.zeros((N_ROW, NS), dtype=np.float64)
    x_rest = np.zeros((N_ROW, NS), dtype=np.float64)
    eg = np.full(N_ROW, np.nan)
    ex = np.full(N_ROW, np.nan)
    for r in range(N_ROW):
        S = L.Setting(arm_of(r) + str(trial_of(r)), J=np.array(JB[r], copy=True), tau=np.array(TB[r], copy=True))
        settings.append(S)
        arm = arm_of(r)
        k = trial_of(r)
        gq, gE, gs, gidx, gnz, greason = settle_one(g_plain, S)
        xq, xE, xs, xidx, xnz, xreason = settle_one(x_plain, S)
        g_rest[r] = gq
        x_rest[r] = xq
        if gE is not None:
            eg[r] = gE
        if xE is not None:
            ex[r] = xE
        g_good = gE is not None and rest_ok("ground", gs, gidx, gnz, gE, E_C_G if arm == "C" else None)
        x_good = xE is not None and rest_ok("X0", xs, xidx, xnz, xE, E_C_X if arm == "C" else None)
        emit("REST %s trial %d ground E %s set %s index %s zero %s" % (
            arm, k, "none" if gE is None else e12(gE), gs, gidx, gnz))
        emit("REST %s trial %d X0 E %s set %s index %s zero %s" % (
            arm, k, "none" if xE is None else e12(xE), xs, xidx, xnz))
        if arm == "C" and not (g_good and x_good):
            stop("settled C trial %d %s %s" % (k, greason, xreason))
        elif arm == "D" and not (g_good and x_good):
            FAIL_D.add(k)
            emit("REST FAIL D trial %d" % k)
        elif arm == "U" and not (g_good and x_good):
            FAIL_U.add(k)
            emit("REST FAIL U trial %d" % k)
        elif arm == "S" and not (g_good and x_good):
            FAIL_S.add(k)
            emit("REST FAIL S trial %d" % k)
        elif arm == "DG" and k not in FAIL_D and not g_good:
            stop("settled DG trial %d" % k)
        elif arm == "DX" and k not in FAIL_D and not x_good:
            stop("settled DX trial %d" % k)
        if r % 25 == 24:
            flush_sess()
    emit("REST FAIL totals D %s U %s S %s" % (sorted(FAIL_D), sorted(FAIL_U), sorted(FAIL_S)))
    if len(FAIL_D) > 5:
        stop("letter 0 D exclusions %d" % len(FAIL_D))
    return settings, g_rest, x_rest, eg, ex


def gradient_check(JB, TB, g_rest, x_rest):
    rng = np.random.default_rng(seed_of("inertia-check:grad"))
    rows = []
    owners = []
    for arm in ("C", "D", "U", "S"):
        r0 = BASE[arm]
        for base_ph in (g_rest[r0], x_rest[r0]):
            for _copy in range(4):
                rows.append(base_ph + 0.1 * rng.standard_normal(NS))
                owners.append(r0)
    PH = np.stack(rows)
    JB_b = np.stack([JB[r] for r in owners])
    TB_b = np.stack([TB[r] for r in owners])
    sets = [L.Setting("g%d" % i, J=np.array(JB_b[i], copy=True), tau=np.array(TB_b[i], copy=True)) for i in range(PH.shape[0])]
    emit("grad batch rows %d arms C D U S" % PH.shape[0])
    drives = [("A0", 0.0)]
    for a in (0.5 * np.pi, np.pi, 1.5 * np.pi):
        drives.append(("write", a))
        drives.append(("erase", a))
    worst = 0.0
    for mode, a in drives:
        A = np.tile(np.asarray(L.A0, dtype=np.float64), (PH.shape[0], 1))
        if mode == "write":
            A[:, 18] = L.A0[18] - a
            A[:, 20] = L.A0[20] + a
        elif mode == "erase":
            A[:, 18] = L.A0[18] + a
            A[:, 20] = L.A0[20] - a
        gb = grad_rows(PH, A, TB_b, JB_b)
        gap = 0.0
        identical = True
        for i in range(PH.shape[0]):
            ref = L.grad(PH[i], A[i], sets[i])
            d = float(np.max(np.abs(gb[i] - ref)))
            gap = max(gap, d)
            if not np.array_equal(gb[i], ref):
                identical = False
        cb = chi_rows(PH)
        SEEN["chi"] += int(PH.shape[0])
        chi_ok = all(np.array_equal(cb[i], L.chi(PH[i])) for i in range(PH.shape[0]))
        emit("grad %s a=%.6f gap %.3e identical %s chi %s" % (mode, a, gap, identical, chi_ok))
        worst = max(worst, gap)
        if gap > 1e-9 or not chi_ok:
            stop("gradient")
    emit("grad worst gap %.3e" % worst)
    return PH, JB_b, TB_b, sets, rng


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
        A[PUMP_ROWS, 18] = L.A0[18] - a
        A[PUMP_ROWS, 20] = L.A0[20] + a
    elif n >= n_hold:
        a = L.TAU * (n - n_hold) / N_RAMP
        A[PUMP_ROWS, 18] = L.A0[18] + a
        A[PUMP_ROWS, 20] = L.A0[20] - a


def integrate(PH, n_hold, n_total, quench_at, noise, save_x, snaps_on, log_labels, official):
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
    saved_v0 = None
    V = np.zeros((N_ROW, NS), dtype=np.float64)
    pair_cross = np.zeros((N_ROW, 3, 2), dtype=np.int64)
    equip = []
    recs = []
    counts = {}
    multi = {arm: 0 for arm in ARMS}
    t0_events = {r: [] for r in range(N_ROW)} if log_labels and not official else None
    outside = {arm: 0 for arm in CENTRE_ARMS}
    centre_d_hold = []
    centre_dx = []
    phase_index = {"write": 0, "hold": 1, "erase": 2}
    W = np.rint(np.asarray(L.WIND)).astype(np.int64)
    mask = np.zeros(NF, dtype=bool)
    mask[X0_SET] = True
    names = {step: Q_NAMES[i] for i, step in enumerate(Q_STEPS)}
    if n_total == N_TOTAL_T0:
        names = {N_RAMP: "q0", N_HOLD_T0: "q1", N_TOTAL_T0: "qE"}
    lock_idx = np.array(LOCK)
    prev_lock = np.zeros((N_ROW, 4), dtype=np.int64)
    for n in range(n_total):
        apply_A(A, n, n_hold)
        g = grad_rows(PH, A, TB, JB)
        if noise is None:
            V = V + (DT / BETA_C) * (-V - g)
        else:
            x = noise.coarse()
            V = V + (DT / BETA_C) * (-V - g) + x[TRIAL] / BETA_C
            if save_x and n < 5000:
                x_save[0, n] = x[0]
                x_save[1, n] = x[1]
            if n == 0 and save_x:
                fine0 = np.array(noise.buf[:, 0], dtype=np.float64, copy=True)
        PH_new = PH + DT * V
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
                kvec = kk[i]
                lab_phase[r, pi] += kvec
                cum[r] += kvec
                arm = arm_of(r)
                add_counts(counts, arm, "run", phase, kvec)
                multi_flag = int(np.count_nonzero(kvec) > 1)
                if multi_flag:
                    multi[arm] += 1
                pair_cross[r, pi, 0] += abs(int(kvec[18]))
                pair_cross[r, pi, 1] += abs(int(kvec[20]))
                if bad[i]:
                    unusable[r] = True
                    emit("UNUSABLE arm %s trial %d step %d" % (arm, trial_of(r), step))
                nz = np.flatnonzero(kvec)
                if log_labels and nz.size:
                    detail("LABEL step %d t %.3f %s trial %d %s %s%s" % (
                        step, tt, arm, trial_of(r), phase,
                        ", ".join("%s k=%+d" % (L.bname(int(b)), int(kvec[b])) for b in nz),
                        " MULTI" if multi_flag else ""))
                if t0_events is not None:
                    t0_events[r].append((step, phase, net_dict(kvec), multi_flag))
                for b in nz:
                    b = int(b)
                    if b in LOCK and arm in CENTRE_ARMS:
                        line = "CENTRE step %d t %.3f %s trial %d %s %s k=%+d%s" % (
                            step, tt, arm, trial_of(r), phase, L.bname(b), int(kvec[b]),
                            " MULTI" if multi_flag else "")
                        detail(line)
                        if official:
                            pumped = arm in PUMP_ARMS
                            if (not pumped) or phase == "hold":
                                outside[arm] += 1
                            if arm == "D" and phase == "hold":
                                centre_d_hold.append(line)
                            if arm == "DX":
                                centre_dx.append(line)
            if snaps_on and n < N_RAMP:
                diff = c != CHIA
                is_x0 = np.all(diff == mask, axis=1)
                hit = np.flatnonzero(is_x0 & (snaps < 0) & PUMP_ROWS)
                if hit.size:
                    snaps[hit] = step
        elif snaps_on and n < N_RAMP:
            diff = c != CHIA
            is_x0 = np.all(diff == mask, axis=1)
            hit = np.flatnonzero(is_x0 & (snaps < 0) & PUMP_ROWS)
            if hit.size:
                snaps[hit] = n + 1
        PH = PH_new
        c_prev = c
        step = n + 1
        if step in quench_at:
            qname = names[step]
            if save_x and qname == "q0" and saved_q0 is None:
                saved_q0 = PH[0].copy()
                saved_v0 = V[0].copy()
            if official and qname in ("q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8", "q9", "q10"):
                eq = float((BETA_C * V[BASE["DG"]:BASE["DG"] + N_TRIAL] ** 2).mean())
                equip.append((qname, eq))
                emit("EQUIP %s %.17g" % (qname, eq))
            buckets = {arm: {"X0": 0, "Ground": 0, "Overshoot": 0, "Other": 0, "Unclassified": 0} for arm in ARMS}
            for r in range(N_ROW):
                now_lock = cum[r, lock_idx]
                delta = now_lock - prev_lock[r]
                prev_lock[r] = now_lock.copy()
                overshoot_net = abs(int(delta[0])) >= 2 or abs(int(delta[1])) >= 2
                rec = classify_copy(
                    PH[r], SETTINGS[r],
                    None if math.isnan(EX[r]) else EX[r],
                    None if math.isnan(EG[r]) else EG[r],
                    overshoot_net=overshoot_net)
                arm = arm_of(r)
                buckets[arm][rec["class"]] += 1
                qlab = rec["lab"]
                if qlab is not None:
                    add_counts(counts, arm, "quench", qname, qlab)
                centre_since = {int(LOCK[i]): int(delta[i]) for i in range(4) if int(delta[i])}
                row = {
                    "arm": arm, "trial": trial_of(r), "quench": qname, "step": step,
                    "class": rec["class"], "E": rec["E"], "set": rec["set"],
                    "unusable": bool(unusable[r]), "reason": rec["reason"],
                    "qlab": None if qlab is None else net_dict(qlab),
                    "centre_since": centre_since, "index": rec["index"], "zero": rec["zero"],
                }
                recs.append(row)
                if rec["class"] in ("Other", "Unclassified", "Overshoot") or (rec["zero"] not in (None, 1) and rec["class"] != "Unclassified"):
                    emit("DETAIL %s %s trial %d %s E %s set %s unusable %d zero %s %s" % (
                        arm, qname, trial_of(r), rec["class"],
                        "none" if rec["E"] is None else e12(rec["E"]),
                        rec["set"], int(unusable[r]), rec["zero"], rec["reason"]))
                if qlab is not None and np.any(qlab):
                    detail("QLABEL %s %s trial %d %s" % (
                        arm, qname, trial_of(r), L.fmt(net_dict(qlab))))
            for arm in ARMS:
                bucket = buckets[arm]
                emit("COUNT %s %s X0 %d Ground %d Overshoot %d Other %d Unclassified %d" % (
                    arm, qname, bucket["X0"], bucket["Ground"], bucket["Overshoot"],
                    bucket["Other"], bucket["Unclassified"]))
            emit("QUENCH %s step %d t %.3f wall %.1f" % (qname, step, step * DT, time.time() - T0))
            flush_sess()
        if step % 100000 == 0:
            emit("STEP %d t %.3f wall %.1f" % (step, step * DT, time.time() - T0), keep=False)
            flush_sess()
    return {
        "PH": PH, "lab_phase": lab_phase, "cum": cum, "snaps": snaps,
        "unusable": unusable, "x_save": x_save, "fine0": fine0,
        "V": V, "saved_q0": saved_q0, "saved_v0": saved_v0, "recs": recs, "counts": counts,
        "multi": multi, "t0_events": t0_events, "outside": outside,
        "centre_d_hold": centre_d_hold, "centre_dx": centre_dx,
        "pair_cross": pair_cross, "equip": equip,
    }


def pair_form(events, want):
    """Match the net only. The two labels may share a step, be consecutive, or sit apart."""
    if not events:
        return False, "none"
    bonds = {}
    steps = []
    for step, phase, kd, multi_flag in events:
        steps.append(step)
        for b, s in kd.items():
            if b not in want:
                return False, "other bond %d step %d" % (b, step)
            bonds[b] = bonds.get(b, 0) + int(s)
    if bonds != want:
        return False, "net %s steps %s" % (bonds, steps)
    gap = max(steps) - min(steps)
    return True, "steps %s gap %d" % (steps, gap)


def pair_span(events):
    steps = [e[0] for e in events if e[2]]
    if not steps:
        return None, []
    return max(steps) - min(steps), steps


def pump_land_ok(by, events, arm, k):
    want = {"q0": "X0", "q1": "X0", "qE": "Ground"}
    if any(by[(arm, k, qn)]["class"] != want[qn] or by[(arm, k, qn)]["unusable"] for qn in want):
        return False, "class"
    write_ev = [e for e in events if e[1] == "write"]
    hold_ev = [e for e in events if e[1] == "hold"]
    erase_ev = [e for e in events if e[1] == "erase"]
    wok, wform = pair_form(write_ev, WRITE_NET)
    eok, eform = pair_form(erase_ev, ERASE_NET)
    if not wok or not eok or hold_ev:
        return False, "labels write %s %s erase %s %s hold %d" % (wok, wform, eok, eform, len(hold_ev))
    return True, "write %s erase %s" % (wform, eform)


def quiet_ok(by, events, arm, k, cls):
    if any(by[(arm, k, qn)]["class"] != cls or by[(arm, k, qn)]["unusable"] for qn in ("q0", "q1", "qE")):
        return False
    return len(events) == 0


def t0_check(g_rest, x_rest):
    PH = np.zeros((N_ROW, NS), dtype=np.float64)
    for arm in ARMS:
        sl = slice(BASE[arm], BASE[arm] + N_TRIAL)
        if arm == "DX":
            PH[sl] = x_rest[sl]
        else:
            PH[sl] = g_rest[sl]
    out = integrate(
        PH, N_HOLD_T0, N_TOTAL_T0,
        {N_RAMP, N_HOLD_T0, N_TOTAL_T0},
        None, False, False, True, False)
    by = {}
    for rec in out["recs"]:
        by[(rec["arm"], rec["trial"], rec["quench"])] = rec
    emit("T0 OVERSHOOT %d" % sum(1 for rec in out["recs"] if rec["class"] == "Overshoot"))
    gaps = {arm: {"write": [], "erase": []} for arm in ("C", "D", "U", "S")}

    def note_gap(arm, k, events):
        write_ev = [e for e in events if e[1] == "write"]
        erase_ev = [e for e in events if e[1] == "erase"]
        wg, ws = pair_span(write_ev)
        eg, es = pair_span(erase_ev)
        if wg is not None:
            gaps[arm]["write"].append(wg)
        if eg is not None:
            gaps[arm]["erase"].append(eg)
        emit("T0 GAP %s trial %d write steps %s gap %s erase steps %s gap %s" % (
            arm, k, ws, "none" if wg is None else wg, es, "none" if eg is None else eg))

    def gaparm(arm):
        for phase in ("write", "erase"):
            vals = gaps[arm][phase]
            if vals:
                emit("T0 GAPARM %s %s min %d max %d n %d" % (
                    arm, phase, min(vals), max(vals), len(vals)))
            else:
                emit("T0 GAPARM %s %s none" % (arm, phase))

    c_events = out["t0_events"][BASE["C"]]
    cok, cform = pump_land_ok(by, c_events, "C", 0)
    emit("T0 C trial 0 %s %s" % (cok, cform))
    for qn in ("q0", "q1", "qE"):
        rec = by[("C", 0, qn)]
        emit("T0 CLASS C %s %s E %s set %s" % (
            qn, rec["class"], "none" if rec["E"] is None else e12(rec["E"]), rec["set"]))
    for e in c_events:
        emit("T0 EVENT C step %d %s %s%s" % (e[0], e[1], e[2], " MULTI" if e[3] else ""))
    c_miss = not cok
    for k in range(N_TRIAL):
        ev = out["t0_events"][BASE["C"] + k]
        note_gap("C", k, ev)
        if ev != c_events or not pump_land_ok(by, ev, "C", k)[0]:
            c_miss = True
            emit("T0 FAIL C trial %d" % k)
    if c_miss:
        gaparm("C")
        stop("T0 C")
    for arm, bucket in (("D", FAIL_D), ("U", FAIL_U), ("S", FAIL_S)):
        for k in range(N_TRIAL):
            ev = out["t0_events"][BASE[arm] + k]
            ok, form = pump_land_ok(by, ev, arm, k)
            emit("T0 %s trial %d %s %s" % (arm, k, ok, form))
            note_gap(arm, k, ev)
            if not ok:
                bucket.add(k)
                emit("T0 FAIL %s trial %d" % (arm, k))
    for arm in ("C", "D", "U", "S"):
        gaparm(arm)
    dg_stop = []
    dx_stop = []
    for k in range(N_TRIAL):
        if k in FAIL_D:
            continue
        if not quiet_ok(by, out["t0_events"][BASE["DG"] + k], "DG", k, "Ground"):
            dg_stop.append(k)
        if not quiet_ok(by, out["t0_events"][BASE["DX"] + k], "DX", k, "X0"):
            dx_stop.append(k)
    emit("T0 DG miss %s" % dg_stop)
    emit("T0 DX miss %s" % dx_stop)
    emit("T0 FAIL totals D %s U %s S %s" % (sorted(FAIL_D), sorted(FAIL_U), sorted(FAIL_S)))
    if dg_stop:
        stop("T0 DG")
    if dx_stop:
        stop("T0 DX")
    if len(FAIL_D) > 5:
        stop("letter 0 D exclusions %d" % len(FAIL_D))
    emit("T0 PASS")


def binom_tail(k, n):
    den = 1 << n
    if k <= 0:
        num = den
    elif k > n:
        num = 0
    else:
        num = sum(math.comb(n, i) for i in range(k, n + 1))
    return num, den, num * 100 < den


def index_recs(recs):
    by = {arm: {} for arm in ARMS}
    for rec in recs:
        by[rec["arm"]].setdefault(rec["quench"], {})[rec["trial"]] = rec
    return by


def score_run(recs):
    by = index_recs(recs)

    def bad(rec):
        return rec["unusable"] or rec["class"] == "Unclassified"

    write_out, w_trials, wp_trials, miss_w = [], [], [], []
    both, neither = [], []
    for t in range(N_TRIAL):
        if t in FAIL_D:
            write_out.append((t, "letter 0"))
            continue
        D = by["D"]["q0"][t]
        G = by["DG"]["q0"][t]
        if bad(D) or bad(G):
            why = []
            if D["unusable"] or G["unusable"]:
                why.append("unusable")
            if D["class"] == "Unclassified" or G["class"] == "Unclassified":
                why.append("Unclassified")
            write_out.append((t, "+".join(why)))
            continue
        if D["class"] == "X0" and G["class"] != "X0":
            w_trials.append(t)
        elif D["class"] != "X0" and G["class"] == "X0":
            wp_trials.append(t)
        elif D["class"] == "X0" and G["class"] == "X0":
            both.append(t)
        else:
            neither.append(t)
        if D["class"] != "X0":
            miss_w.append((t, D["class"]))
    n_w = len(w_trials) + len(wp_trials)
    num_w, den_w, below_w = binom_tail(len(w_trials), n_w) if n_w else (1, 1, False)
    scored_w = [t for t in range(N_TRIAL) if all(t != x[0] for x in write_out)]
    write_confirmed = (
        bool(scored_w)
        and all(by["D"]["q0"][t]["class"] == "X0" for t in scored_w)
        and len(w_trials) > len(wp_trials)
        and below_w)
    emit("WRITE w %d wprime %d n %d tail %d/%d below %s" % (
        len(w_trials), len(wp_trials), n_w, num_w, den_w, below_w))
    emit("WRITE trials %s" % w_trials)
    emit("WRITE reverse %s" % wp_trials)
    emit("WRITE both_X0 %s" % both)
    emit("WRITE neither %s" % neither)
    emit("WRITE excluded %s" % write_out)
    emit("WRITE miss %s" % miss_w)

    lpart_out, lpart, h_trials, h_out, miss_h = [], [], [], [], []
    for t in range(N_TRIAL):
        if t in FAIL_D:
            lpart_out.append((t, "letter 0"))
            continue
        D0 = by["D"]["q0"][t]
        if D0["class"] != "X0" or D0["unusable"]:
            if D0["class"] == "X0" and D0["unusable"]:
                lpart_out.append((t, "unusable"))
            continue
        reasons = []
        for m in range(1, 11):
            rec = by["D"]["q%d" % m][t]
            if rec["unusable"]:
                reasons.append("unusable")
            if rec["class"] == "Unclassified":
                reasons.append("Unclassified@q%d" % m)
        if reasons:
            lpart_out.append((t, "+".join(sorted(set(reasons)))))
            continue
        lpart.append(t)
        held = all(by["D"]["q%d" % m][t]["class"] == "X0" for m in range(1, 11))
        if not held:
            for m in range(1, 11):
                rec_h = by["D"]["q%d" % m][t]
                if rec_h["class"] != "X0":
                    miss_h.append((t, "q%d" % m, rec_h["class"]))
                    break
        U0 = by["U"]["q0"][t]
        U10 = by["U"]["q10"][t]
        if t in FAIL_U:
            h_out.append((t, "letter 0"))
        elif U0["unusable"] or U0["class"] != "X0":
            h_out.append((t, "U unusable" if U0["unusable"] else "U not X0 at q0"))
        elif U10["unusable"] or U10["class"] == "Unclassified":
            h_out.append((t, "U unusable" if U10["unusable"] else "U Unclassified at q10"))
        elif U10["class"] != "X0":
            h_trials.append(t)
    lpart_holds = len(miss_h) == 0
    h = len(h_trials)
    hold_confirmed = lpart_holds and h >= 7
    emit("HOLD lpart %d holds %s h %d tail 1/2^%d" % (len(lpart), lpart_holds, h, h))
    emit("HOLD lpart_trials %s" % lpart)
    emit("HOLD h_trials %s" % h_trials)
    emit("HOLD lpart_excluded %s" % lpart_out)
    emit("HOLD h_excluded %s" % h_out)
    emit("HOLD miss %s" % miss_h)

    erase_out, e_trials, ep_trials, miss_e = [], [], [], []
    both_e, neither_e = [], []
    for t in range(N_TRIAL):
        if t in FAIL_D:
            erase_out.append((t, "letter 0"))
            continue
        D = by["D"]["qE"][t]
        X = by["DX"]["qE"][t]
        if bad(D) or bad(X):
            why = []
            if D["unusable"] or X["unusable"]:
                why.append("unusable")
            if D["class"] == "Unclassified" or X["class"] == "Unclassified":
                why.append("Unclassified")
            erase_out.append((t, "+".join(why)))
            continue
        if D["class"] == "Ground" and X["class"] != "Ground":
            e_trials.append(t)
        elif D["class"] != "Ground" and X["class"] == "Ground":
            ep_trials.append(t)
        elif D["class"] == "Ground" and X["class"] == "Ground":
            both_e.append(t)
        else:
            neither_e.append(t)
        if D["class"] != "Ground":
            miss_e.append((t, D["class"]))
    n_e = len(e_trials) + len(ep_trials)
    num_e, den_e, below_e = binom_tail(len(e_trials), n_e) if n_e else (1, 1, False)
    scored_e = [t for t in range(N_TRIAL) if all(t != x[0] for x in erase_out)]
    erase_confirmed = (
        bool(scored_e)
        and all(by["D"]["qE"][t]["class"] == "Ground" for t in scored_e)
        and len(e_trials) > len(ep_trials)
        and below_e)
    emit("ERASE e %d eprime %d n %d tail %d/%d below %s" % (
        len(e_trials), len(ep_trials), n_e, num_e, den_e, below_e))
    emit("ERASE trials %s" % e_trials)
    emit("ERASE reverse %s" % ep_trials)
    emit("ERASE both_Ground %s" % both_e)
    emit("ERASE neither %s" % neither_e)
    emit("ERASE excluded %s" % erase_out)
    emit("ERASE miss %s" % miss_e)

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
    emit("CONFIRMED write %s hold %s erase %s exclusions_at_most_5 %s" % (
        write_confirmed, hold_confirmed, erase_confirmed, excl_ok))
    emit("FAIL_REASONS %s" % fail_reasons)
    emit("VERDICT %s" % verdict)
    return verdict, by


def on_support(bonds, allowed):
    return set(bonds) <= set(allowed)


def priors(by, run, dt_got):
    same_miss = []
    for t in range(N_TRIAL):
        if by["D"]["q0"][t]["class"] == "X0" and by["DX"]["q0"][t]["class"] == "X0":
            for m in range(1, 11):
                qn = "q%d" % m
                if by["D"][qn][t]["class"] != by["DX"][qn][t]["class"]:
                    same_miss.append(t)
                    break
    emit("PRIOR same_bit %s miss %s" % ("HIT" if not same_miss else "MISS", same_miss))
    dg_miss = []
    for t in range(N_TRIAL):
        for qn in Q_NAMES:
            if by["DG"][qn][t]["class"] != "Ground":
                dg_miss.append((t, qn, by["DG"][qn][t]["class"]))
                break
    emit("PRIOR junctions_write_nothing %s miss %s" % ("HIT" if not dg_miss else "MISS", dg_miss))
    centre_hit = not run["centre_d_hold"] and not run["centre_dx"]
    emit("PRIOR centre_junction %s D_hold %d DX %d" % (
        "HIT" if centre_hit else "MISS", len(run["centre_d_hold"]), len(run["centre_dx"])))
    pump_miss = []
    for arm in ("D", "U"):
        base = BASE[arm]
        for t in range(N_TRIAL):
            r = base + t
            for phase, start_q, end_q in (("write", None, "q0"), ("erase", "q10", "qE")):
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
            if by["U"][qn][t]["class"] in ("Other", "Overshoot"):
                other_u.append((t, qn, by["U"][qn][t]["class"], by["U"][qn][t]["set"]))
    emit("PRIOR U_losses_ground %s miss %s" % ("HIT" if not other_u else "MISS", other_u))
    u_write_miss = [t for t in range(N_TRIAL) if t not in FAIL_U and by["U"]["q0"][t]["class"] != "X0"]
    emit("PRIOR U_write %s miss %s" % ("HIT" if not u_write_miss else "MISS", u_write_miss))
    c_miss = []
    for t in range(N_TRIAL):
        for m in range(11):
            qn = "q%d" % m
            if by["C"][qn][t]["class"] != "X0":
                c_miss.append((t, qn, by["C"][qn][t]["class"]))
                break
        else:
            if by["C"]["qE"][t]["class"] != "Ground":
                c_miss.append((t, "qE", by["C"]["qE"][t]["class"]))
    emit("PRIOR clean %s miss %s" % ("HIT" if not c_miss else "MISS", c_miss))
    s_miss = [t for t in range(N_TRIAL) if t not in FAIL_S and by["S"]["q0"][t]["class"] != "X0"]
    emit("PRIOR stress_write %s miss %s" % ("HIT" if not s_miss else "MISS", s_miss))
    os_miss = []
    for arm in ARMS:
        for qn in Q_NAMES:
            for t in range(N_TRIAL):
                if by[arm][qn][t]["class"] == "Overshoot":
                    os_miss.append((arm, t, qn))
    emit("PRIOR no_overshoot %s miss %s" % ("HIT" if not os_miss else "MISS", os_miss))
    carry_miss = []
    pc = run["pair_cross"]
    for t in range(N_TRIAL):
        r = BASE["D"] + t
        for pi, phase in ((0, "write"), (2, "erase")):
            for bi, bond in ((0, 18), (1, 20)):
                n_cross = int(pc[r, pi, bi])
                if n_cross >= 20:
                    carry_miss.append((t, phase, bond, n_cross))
    emit("PRIOR inertia_carries %s miss %s" % ("HIT" if not carry_miss else "MISS", carry_miss))
    u_base = [t for t in range(N_TRIAL) if by["U"]["q0"][t]["class"] == "X0"]
    u_lost = [t for t in u_base if by["U"]["q10"][t]["class"] != "X0"]
    u_kept = [t for t in u_base if by["U"]["q10"][t]["class"] == "X0"]
    emit("PRIOR U_loses_widely %s lost %d of %d miss %s" % (
        "HIT" if len(u_lost) >= 40 else "MISS", len(u_lost), len(u_base),
        [] if len(u_lost) >= 40 else u_kept))
    s_base = [t for t in range(N_TRIAL) if by["S"]["q0"][t]["class"] == "X0"]
    s_kept = [t for t in s_base if by["S"]["q10"][t]["class"] == "X0"]
    s_dropped = [t for t in s_base if by["S"]["q10"][t]["class"] != "X0"]
    emit("PRIOR stress_q10 %s kept %d of %d miss %s" % (
        "HIT" if len(s_kept) >= 47 else "MISS", len(s_kept), len(s_base),
        [] if len(s_kept) >= 47 else s_dropped))
    step_miss = []
    for k in range(5):
        for qn in ("q0", "q1"):
            coarse = by["D"][qn][k]["class"]
            fine = dt_got[(k, qn)]
            if coarse != fine:
                step_miss.append((k, qn, coarse, fine))
    emit("PRIOR step_size %s miss %s" % ("HIT" if not step_miss else "MISS", step_miss))


def centre_text(arm, t):
    r = BASE[arm] + t
    return " ".join("%d J %.17g tau %.17g" % (b, JB[r, b], TB[r, b]) for b in LOCK)


def loss_reading(by):
    found = {arm: [] for arm in ("D", "U", "S")}
    order = ["q%d" % m for m in range(11)]
    for arm in ("D", "U", "S"):
        for t in range(N_TRIAL):
            first = None
            for qn in order:
                if by[arm][qn][t]["class"] != "X0":
                    first = qn
                    break
            if first is None:
                continue
            found[arm].append(t)
            emit("LOSS %s trial %d first %s centre_since %s junctions %s" % (
                arm, t, first, by[arm][first][t]["centre_since"], centre_text(arm, t)))
    return found


def climbs(found, g_rest, x_rest):
    n = 0
    for arm in ("D", "S"):
        for t in found[arm]:
            r = BASE[arm] + t
            label = "%s%d" % (arm, t)
            good, low = L.search(x_rest[r], g_rest[r], SETTINGS[r], label, nmodes=12, log=detail)
            if low is None:
                emit("CLIMB %s trial %d none validated %d" % (arm, t, len(good)))
            else:
                emit("CLIMB %s trial %d %+.9f saddle %.12f %s -> %s net %s" % (
                    arm, t, low["climb"], low["E"], low["src"], low["other"], low["net"]))
            n += 1
            flush_sess()
    if n == 0:
        emit("CLIMB none")


def pump_nets(run):
    pc = run["pair_cross"]
    for arm in PUMP_ARMS:
        base = BASE[arm]
        for t in range(N_TRIAL):
            r = base + t
            emit("PUMPNET %s trial %d step %d write %s erase %s" % (
                arm, t, int(run["snaps"][r]),
                net_dict(run["lab_phase"][r, 0]),
                net_dict(run["lab_phase"][r, 2])))
            emit("CROSS %s trial %d write 18 %d 20 %d hold 18 %d 20 %d erase 18 %d 20 %d" % (
                arm, t,
                int(pc[r, 0, 0]), int(pc[r, 0, 1]),
                int(pc[r, 1, 0]), int(pc[r, 1, 1]),
                int(pc[r, 2, 0]), int(pc[r, 2, 1])))


def count_lines(counts):
    for key in sorted(counts, key=lambda k: (k[0], k[1], k[2], k[3], -k[4])):
        arm, source, phase, bond, sign = key
        emit("LABELS %s %s %s %s sign %+d count %d" % (
            arm, source, phase, L.bname(bond), sign, counts[key]))


def letter2(saved_q0, saved_v0, x_save, fine0, g_rest, x_rest, equip):
    emit("SHARED k=0 %s" % fine0[0].tobytes().hex())
    emit("SHARED k=1 %s" % fine0[1].tobytes().hex())
    emit("SHARED preview k=0 %.17g %.17g %.17g" % tuple(fine0[0, :3]))
    emit("SHARED preview k=1 %.17g %.17g %.17g" % tuple(fine0[1, :3]))
    noise = TrialNoise([seed_of("inertia-noise:%d" % k) for k in range(N_TRIAL)], T_NOISE, DT_F)
    PH = np.zeros((N_ROW, NS), dtype=np.float64)
    for arm in ARMS:
        sl = slice(BASE[arm], BASE[arm] + N_TRIAL)
        PH[sl] = x_rest[sl] if arm == "DX" else g_rest[sl]
    out = integrate(PH, N_HOLD, N_RAMP, set(), noise, False, False, False, False)
    same = bool(np.array_equal(out["PH"][0], saved_q0))
    same_v = bool(np.array_equal(out["V"][0], saved_v0))
    emit("REPLAY ph %s match %s saved %s" % (buf_hash(out["PH"][0]), same, buf_hash(saved_q0)))
    emit("REPLAY v %s match %s saved %s" % (buf_hash(out["V"][0]), same_v, buf_hash(saved_v0)))
    s = math.sqrt(2.0 * T_NOISE * DT_F)
    mx = 0.0
    for k in (0, 1):
        g = np.random.default_rng(seed_of("inertia-noise:%d" % k))
        for j in range(5000):
            xo = s * g.standard_normal(NS) + s * g.standard_normal(NS)
            mx = max(mx, float(np.max(np.abs(xo - x_save[k, j]))))
    emit("NOISE_SLOT largest_difference %.3e" % mx)
    draw_ok = True
    for k in (0, 49):
        gen = np.random.default_rng(seed_of("inertia-draw:%d" % k))
        xi = gen.standard_normal(NB)
        eta = gen.standard_normal(NB)
        j_d = np.clip(1.0 + 0.05 * xi, 0.5, 1.5)
        t_d = np.clip(0.94 + 0.03 * eta, 0.80, 0.99)
        j_s = np.clip(1.0 + 0.10 * xi, 0.5, 1.5)
        ok_d = np.array_equal(JB[k], j_d) and np.array_equal(TB[k], t_d)
        ok_u = np.array_equal(JB[BASE["U"] + k], j_d) and np.array_equal(TB[BASE["U"] + k], np.full(NB, 0.70))
        ok_s = np.array_equal(JB[BASE["S"] + k], j_s) and np.array_equal(TB[BASE["S"] + k], t_d)
        emit("DRAW_REPLAY trial %d D %s U %s S %s" % (k, ok_d, ok_u, ok_s))
        draw_ok = draw_ok and ok_d and ok_u and ok_s
    vals = [v for _, v in equip]
    mean = float(sum(vals) / len(vals)) if vals else float("nan")
    equip_ok = len(vals) == 10 and abs(mean - T_NOISE) <= 0.02 * T_NOISE
    emit("EQUIP mean %.17g n %d within %s" % (mean, len(vals), equip_ok))
    if not same or not same_v or mx != 0.0 or not draw_ok or not equip_ok:
        stop("letter 2")
    emit("LETTER2 checks PASS")
    return dt_read(g_rest)


def dt_read(g_rest):
    n_fine_ramp = int(round(120.0 / DT_F))
    n_fine_q1 = int(round(1320.0 / DT_F))
    s = math.sqrt(2.0 * T_NOISE * DT_F)
    PH = np.array(g_rest[:5], copy=True)
    V = np.zeros_like(PH)
    gens = [np.random.default_rng(seed_of("inertia-noise:%d" % k)) for k in range(5)]
    JB5 = np.array(JB[:5], copy=True)
    TB5 = np.array(TB[:5], copy=True)
    A = np.tile(np.asarray(L.A0, dtype=np.float64), (5, 1))
    c_prev = chi_rows(PH)
    SEEN["chi"] += 5
    cum18 = np.zeros(5, dtype=np.int64)
    cum20 = np.zeros(5, dtype=np.int64)
    prev18 = np.zeros(5, dtype=np.int64)
    prev20 = np.zeros(5, dtype=np.int64)
    got = {}
    for n in range(n_fine_q1):
        A[:, 18] = L.A0[18]
        A[:, 20] = L.A0[20]
        if n < n_fine_ramp:
            a = L.TAU * n / n_fine_ramp
            A[:, 18] = L.A0[18] - a
            A[:, 20] = L.A0[20] + a
        xf = s * np.stack([g.standard_normal(NS) for g in gens])
        g = grad_rows(PH, A, TB5, JB5)
        V = V + (DT_F / BETA_C) * (-V - g) + xf / BETA_C
        PH_new = PH + DT_F * V
        c = chi_rows(PH_new)
        SEEN["chi"] += 5
        changed = np.flatnonzero(np.any(c != c_prev, axis=1))
        if changed.size:
            r0 = PH[changed][:, HD] - PH[changed][:, TL] - A0v
            r1 = PH_new[changed][:, HD] - PH_new[changed][:, TL] - A0v
            kk = L.crossings(r0, r1)
            for i, r in enumerate(changed):
                r = int(r)
                cum18[r] += int(kk[i, 18])
                cum20[r] += int(kk[i, 20])
        PH = PH_new
        c_prev = c
        step = n + 1
        if step == n_fine_ramp or step == n_fine_q1:
            qn = "q0" if step == n_fine_ramp else "q1"
            for k in range(5):
                over = abs(int(cum18[k] - prev18[k])) >= 2 or abs(int(cum20[k] - prev20[k])) >= 2
                prev18[k] = cum18[k]
                prev20[k] = cum20[k]
                rec = classify_copy(PH[k], SETTINGS[k], EX[k], EG[k], overshoot_net=over)
                got[(k, qn)] = rec["class"]
            emit("DT_READ %s wall %.1f" % (qn, time.time() - T0))
            flush_sess()
    for k in range(5):
        emit("DT_READ trial %d q0 %s q1 %s" % (k, got[(k, "q0")], got[(k, "q1")]))
    return got


def inertia_short(JB, TB):
    """C alone, noise off, from rest. Write, 120 units at A0, erase. A miss stops the file."""
    emit("INERTIA start")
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
    r = BASE["C"]
    S = L.Setting("C0", J=np.array(JB[r], copy=True), tau=np.array(TB[r], copy=True))
    gq, gE, gs, gidx, gnz, greason = settle_one(g_plain, S)
    xq, xE, xs, xidx, xnz, xreason = settle_one(x_plain, S)
    g_good = gE is not None and rest_ok("ground", gs, gidx, gnz, gE, E_C_G)
    x_good = xE is not None and rest_ok("X0", xs, xidx, xnz, xE, E_C_X)
    emit("INERTIA REST ground E %s set %s index %s zero %s" % (
        "none" if gE is None else e12(gE), gs, gidx, gnz))
    emit("INERTIA REST X0 E %s set %s index %s zero %s" % (
        "none" if xE is None else e12(xE), xs, xidx, xnz))
    if not (g_good and x_good):
        stop("inertia C rest %s %s" % (greason, xreason))
    PH = gq.reshape(1, NS).copy()
    V = np.zeros((1, NS), dtype=np.float64)
    JB1 = JB[r:r + 1]
    TB1 = TB[r:r + 1]
    A = np.tile(A0v, (1, 1))
    c_prev = chi_rows(PH)
    SEEN["chi"] += 1
    events = []
    vmax = {"write": 0.0, "hold": 0.0, "erase": 0.0}
    cum = np.zeros(NB, dtype=np.int64)
    prev = np.zeros(NB, dtype=np.int64)
    n_hold = 2 * N_RAMP
    n_total = 3 * N_RAMP
    qnames = {N_RAMP: "write", n_hold: "hold", n_total: "erase"}
    classes = {}
    for n in range(n_total):
        A[0, 18] = L.A0[18]
        A[0, 20] = L.A0[20]
        if n < N_RAMP:
            a = L.TAU * n / float(N_RAMP)
            A[0, 18] = L.A0[18] - a
            A[0, 20] = L.A0[20] + a
            phase = "write"
        elif n >= n_hold:
            a = L.TAU * (n - n_hold) / float(N_RAMP)
            A[0, 18] = L.A0[18] + a
            A[0, 20] = L.A0[20] - a
            phase = "erase"
        else:
            phase = "hold"
        g = grad_rows(PH, A, TB1, JB1)
        V = V + (DT / BETA_C) * (-V - g)
        PH_new = PH + DT * V
        vmax[phase] = max(vmax[phase], float(np.max(np.abs(V))))
        c = chi_rows(PH_new)
        SEEN["chi"] += 1
        if np.any(c[0] != c_prev[0]):
            r0 = PH[0, HD] - PH[0, TL] - A0v
            r1 = PH_new[0, HD] - PH_new[0, TL] - A0v
            kvec = L.crossings(r0, r1)
            cum += kvec.astype(np.int64)
            kd = net_dict(kvec)
            events.append((n + 1, phase, kd, int(np.count_nonzero(kvec) > 1)))
        PH = PH_new
        c_prev = c
        step = n + 1
        if step in qnames:
            delta = cum - prev
            prev = cum.copy()
            over = abs(int(delta[18])) >= 2 or abs(int(delta[20])) >= 2
            rec = classify_copy(PH[0], S, xE, gE, overshoot_net=over)
            classes[qnames[step]] = rec
            emit("INERTIA C %s %s E %s set %s" % (
                qnames[step], rec["class"],
                "none" if rec["E"] is None else e12(rec["E"]), rec["set"]))
            flush_sess()

    def phase_bonds(phase):
        bonds = {}
        steps = []
        for step_i, ph, kd, _multi in events:
            if ph != phase or not kd:
                continue
            steps.append(step_i)
            for b, s in kd.items():
                bonds[b] = bonds.get(b, 0) + int(s)
        return bonds, steps

    write_bonds, write_steps = phase_bonds("write")
    hold_bonds, hold_steps = phase_bonds("hold")
    erase_bonds, erase_steps = phase_bonds("erase")
    emit("INERTIA C write net %s steps %s" % (write_bonds, write_steps))
    emit("INERTIA C hold net %s steps %s" % (hold_bonds, hold_steps))
    emit("INERTIA C erase net %s steps %s" % (erase_bonds, erase_steps))
    emit("INERTIA C vmax write %.17g hold %.17g erase %.17g" % (
        vmax["write"], vmax["hold"], vmax["erase"]))
    for ev in events:
        emit("INERTIA EVENT step %d %s %s%s" % (ev[0], ev[1], ev[2], " MULTI" if ev[3] else ""))
    other = any(b not in (18, 20) for bonds, _steps in (
        (write_bonds, write_steps), (hold_bonds, hold_steps), (erase_bonds, erase_steps)) for b in bonds)
    ok = (
        classes["write"]["class"] == "X0"
        and classes["hold"]["class"] == "X0"
        and classes["erase"]["class"] == "Ground"
        and write_bonds == WRITE_NET
        and erase_bonds == ERASE_NET
        and not other)
    if not ok:
        stop("inertia C")
    emit("INERTIA C PASS")


def inertial_step_check(PH, JB_b, TB_b, sets, rng):
    """One noise-off step. The batch must match the row-by-row SHAPE_LIB step to 1e-12."""
    V0 = 0.1 * rng.standard_normal(PH.shape)
    A = np.tile(np.asarray(L.A0, dtype=np.float64), (PH.shape[0], 1))
    g = grad_rows(PH, A, TB_b, JB_b)
    V1 = V0 + (DT / BETA_C) * (-V0 - g)
    PH1 = PH + DT * V1
    dv = 0.0
    dp = 0.0
    for i in range(PH.shape[0]):
        gr = L.grad(PH[i], A[i], sets[i])
        v_ref = V0[i] + (DT / BETA_C) * (-V0[i] - gr)
        ph_ref = PH[i] + DT * v_ref
        dv = max(dv, float(np.max(np.abs(V1[i] - v_ref))))
        dp = max(dp, float(np.max(np.abs(PH1[i] - ph_ref))))
    emit("INERTIAL step rows %d dv %.3e dphi %.3e" % (PH.shape[0], dv, dp))
    if dv > 1e-12 or dp > 1e-12:
        stop("inertial step")


def main():
    global SPEC_HASH, np, L, D, NS, NB, NF, HD, TL, A0v, CHIA
    global JB, TB, TRIAL, SETTINGS, EG, EX, PUMP_ROWS
    global grad_rows, chi_rows, TrialNoise, IN_LETTER0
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

    def grad_rows(PH, A, TB, JB):
        """PH (R,144); A, TB, JB (R,288). Bond energy JB * -(4/TB) sqrt(1 - TB sin^2(th/2)), TB > 0 on every bond."""
        th = PH[:, HD] - PH[:, TL] - A
        d = JB * np.sin(th) / np.sqrt(1.0 - TB * (0.5 - 0.5 * np.cos(th)))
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
    globals().update(A0v=A0v, CHIA=CHIA, NS=NS, NB=NB, NF=NF, HD=HD, TL=TL)
    PUMP_ROWS = np.zeros(N_ROW, dtype=bool)
    PUMP_ROWS[:100] = True
    PUMP_ROWS[200:] = True
    TRIAL = np.tile(np.arange(N_TRIAL), 6)
    JB, TB = build_draws()
    globals().update(JB=JB, TB=TB, TRIAL=TRIAL, PUMP_ROWS=PUMP_ROWS)
    inertia_short(JB, TB)
    SETTINGS, g_rest, x_rest, EG, EX = settled_starts(JB, TB)
    globals().update(SETTINGS=SETTINGS, EG=EG, EX=EX)
    batch = gradient_check(JB, TB, g_rest, x_rest)
    inertial_step_check(*batch)
    emit("seed inertia-noise:0 %d" % seed_of("inertia-noise:0"))
    emit("seed inertia-noise:1 %d" % seed_of("inertia-noise:1"))
    emit("seed inertia-draw:0 %d" % seed_of("inertia-draw:0"))
    emit("seed inertia-check:grad %d" % seed_of("inertia-check:grad"))
    g0 = np.random.default_rng(seed_of("inertia-noise:0"))
    n3 = g0.standard_normal(3)
    emit("inertia-noise:0 first3 %.17g %.17g %.17g" % (n3[0], n3[1], n3[2]))
    emit("T0 start")
    t0_check(g_rest, x_rest)
    a0_line()
    if SEEN["chi_bad"] or SEEN["set_bad"] or SEEN["cross_bad"]:
        stop("A0 letter 0")
    emit("LETTER0 PASS")
    IN_LETTER0 = False
    flush_sess()
    PH = np.zeros((N_ROW, NS), dtype=np.float64)
    for arm in ARMS:
        sl = slice(BASE[arm], BASE[arm] + N_TRIAL)
        PH[sl] = x_rest[sl] if arm == "DX" else g_rest[sl]
    noise = TrialNoise([seed_of("inertia-noise:%d" % k) for k in range(N_TRIAL)], T_NOISE, DT_F)
    emit("LETTER1 start")
    run = integrate(PH, N_HOLD, N_TOTAL, set(Q_STEPS), noise, True, True, True, True)
    emit("LETTER1 complete")
    by_main = index_recs(run["recs"])
    pump_nets(run)
    found = loss_reading(by_main)
    count_lines(run["counts"])
    for arm in CENTRE_ARMS:
        emit("OUTSIDE %s %d" % (arm, run["outside"][arm]))
    emit("MULTI %s" % run["multi"])
    a0_line()
    if SEEN["chi_bad"] or SEEN["set_bad"] or SEEN["cross_bad"]:
        stop("A0 letter 1")
    emit("LETTER2 start")
    dt_got = letter2(run["saved_q0"], run["saved_v0"], run["x_save"], run["fine0"], g_rest, x_rest, run["equip"])
    for k in range(5):
        emit("DT_COARSE trial %d q0 %s q1 %s" % (
            k, by_main["D"]["q0"][k]["class"], by_main["D"]["q1"][k]["class"]))
    emit("LETTER3 start")
    verdict, by_main = score_run(run["recs"])
    priors(by_main, run, dt_got)
    climbs(found, g_rest, x_rest)
    emit("OVERALL %s" % verdict)
    a0_line()
    if SEEN["chi_bad"] or SEEN["set_bad"] or SEEN["cross_bad"]:
        stop("A0 end")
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
