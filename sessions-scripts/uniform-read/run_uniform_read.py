"""Uniform array under noise, with a flux read. Sealed run of PREDICTION_uniform_read.md.

Built from run_uniform_array_v2.py (4a97a7e9128fbe3bfd4565f08c0441b9cd9b985581a16b52fe5f518c2b2f8f53).
The letter is PREDICTION_uniform_read.md, seal fdbb49687587856319363aa4f944c0ee55e52605d2e1d636c1ee49ad35769732,
35447 bytes, CR 0, LF 441. Outputs are OUTCOME_uniform_read.md and SESSION_uniform_read.md.

Changes from the v2 script:
- The seal, the letter-0 hash table, and the printed v2 outcome hash.
  Tau-cell and v1 files are not required.
- The read. Face 10, bonds 20, 21, 23 and 44, orientations +1, -1, +1, -1.
  At read step i, A_b = A0_b + (0.3/4) * FM[b,10] * s_i.
  s_i is 0 for i < 2000, (i-2000)/200 for i < 2200, 1 for i < 4200,
  and 1-(i-4200)/200 for i < 4400.
  m_10 is (1/4) sum FM[b,10] * J_b * sin(theta) / sqrt(1 - tau * sin(theta/2)^2),
  theta = phi_HD - phi_TL - A_b, after the step, under that step's A.
  The signal is the mean of m_10 over i = 2200..4199.
  Below 0 calls X0, above 0 calls Ground, and exactly 0 is a miss.
- The schedule. R0 is steps 24000..28399 on D, U, C and S.
  DG and DX run fifty reads back to back from step 24000.
  R_m, m = 1..10, is steps 19600+240000*m .. 23999+240000*m on every arm.
  RE starts when the erase pump ends. The run ends at step 2452400.
  A read is not applied on a pump step.
- Quenches q0, r0, rT, p1..p10, q1..q10, qE, rE.
  Part 1 still uses only q0, q1..q10 and qE.
- A label during a read is phase "read". Write, hold and erase are the other three.
- Letter 0 adds the static m_10 check, the batched m_10 check at A0 and at full drive,
  and the T = 0 check on the short schedule, reads included.
- Part 1 is v2's score. Part 2 scores the reads. The overall verdict uses both.
- Letter 2 replays the write and R0 in the same 300-row batch and compares trial 0
  at q0 and at r0, and trial 0's R0 signal. The dt reading keeps each read's length
  in time and averages the hold's 4000 fine steps.
- Priors added here: scored reads in D, DG, DX and C at least 0.6 from zero;
  scored reads in U and S at least 0.5 from zero; no run label during a read in
  D, DG, DX, C or S; h at least 20. The same-bit prior runs from r0 through q10.
  The clean prior takes every quench from q0 through q10, then Ground at qE and rE.
- D's centre-junction prior is the hold from step 244000 until the erase, reads included.
  DX's is the whole run, the train included.
- Seeds are trial:k, disorder:k and check:grad, rooted at this letter's hash.
  The read draws no random numbers.

Unchanged from v2. Nothing here is imported from another run.
- The step kernel grad_rows, chi_rows, TrialNoise. Bond energy is
  JB * -(4/TB) sqrt(1 - TB sin^2(th/2)), TB > 0 on every bond.
  There is no parking term and no inertia.
- The disorder draws. Trial k draws xi then eta from seed("disorder:k").
  D, DG and DX clip J = 1 + 0.05 xi to [0.5, 1.5] and tau = 0.94 + 0.03 eta
  to [0.80, 0.99]. S uses 0.10 on the same xi. U reuses D's J and sets tau = 0.80.
  C is J = 1 and tau = 0.94. Clip counts are taken before clipping.
- The pumps. D, U, C and S take them. DG and DX stay on A0 during a pump.
  Write: A[18] = A0 - a, A[20] = A0 + a, a = 2*pi*n/N_RAMP.
  Erase: the signs reverse and a starts at the erase step.
- The classes against each row's own rests, and the scoped A0 counter.
  Gradient, energy, Hessian and m_10 calls are not counted.
- Letter 0 exclusions. A D trial whose rest or T = 0 landing misses is left out of
  every D count. A landing matches when the classes and the pump nets are the named
  ones, at any steps, with no other bond labelled. A U trial is left out of h only.
  An S trial is reported. The file stops if C misses, if DG or DX misses in a trial
  still in D's counts, or if more than 5 D trials are left out.
- Replay buffer hash: SHA-256 of the float64 bytes of that row.
- A loss is the first pre-erase quench whose class is not X0.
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
EXPECT_SEAL = "fdbb49687587856319363aa4f944c0ee55e52605d2e1d636c1ee49ad35769732"
EXPECT = {
    "drawing_card_v2.py": "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    "SHAPE_LIB.py": "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75",
    "SHAPE_LIB_CHECK.py": "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77",
    "PREDICTION_restore_noise.md": "52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755",
    "PREDICTION_uniform_array_v2.md": "78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9",
    "UNIFORM_KERNEL_CHECK.out": "b7a7bc6e72a171e7a2abb3f749cd22ecf2a30a89c061f3670f235a06b58f391e",
    "CRITERIA_read_explore.md": "af6fb3fe53409137876ef704adfa4394ed2305a4b3ab8abfeba0d337a23b8a1e",
    "READ_EXPLORE_REPORT.md": "8b3c871cfe0ac27926ebec6bbf412502e981f51d329c22f96201aa8283a697f3",
    "READ_EXPLORE_DYNAMIC.py": "d9b58d5817ff6bc2048eb40222470dcb1ba42c2b087f9c7a52885af2cd2f3f14",
    "READ_EXPLORE_DYNAMIC_B.out": "25d6ba916e45fb3d04a7764b190c7561d361cddead0773ddaefd4cd713040db6",
    "READ_EXPLORE_DYNAMIC_B5_inertia.out": "99dddb3d5cdd47d2d6676722b5dbf6dc66e5c423596e3701d3aa4eedfb86cf6d",
    "STATIC_read_flux.out": "377062ad891bf942318785edd9f600fc3a65827a3ece020b2775d9d953db0909",
    "PILOT_read.out": "d1ec9ac4a51dcd9bfbbd1e9a627d0eea719fbd55e35f1a251d792f910ef8b1aa",
    "GROUND_chiralA_H05.npy": "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    "PARKED_2x2.npy": "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857",
}
V2_OUTCOME = "feb2809b04dd9c50dee5a53e440ea09e1ebec42f019054247a5d4df0f37896a3"
BUF = {
    "GROUND_chiralA_H05.npy": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "PARKED_2x2.npy": "7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025",
}
OUTCOME = os.path.join(HERE, "OUTCOME_uniform_read.md")
SESSION = os.path.join(HERE, "SESSION_uniform_read.md")
PART0 = os.path.join(HERE, "part0_stdout.log")

DT = 0.005
DT_F = 0.0025
T_NOISE = 0.05
N_RAMP = 24000
N_READ = 4400
DELTA = 0.3
N_HOLD = 24000 + 2400000
N_QE = N_HOLD + N_RAMP
N_TOTAL = N_QE + N_READ
N_HOLD_T0 = 24000 + 240000
N_QE_T0 = N_HOLD_T0 + N_RAMP
N_TOTAL_T0 = N_QE_T0 + N_READ
N_TRIAL = 50
N_ROW = 300
M10_C_X = -0.697102275793
M10_C_G = 0.761457536224
LOCK = (18, 20, 21, 285)
X0_SET = [9, 10, 141, 142]
WRITE_NET = {18: -1, 20: 1}
ERASE_NET = {18: 1, 20: -1}
FULL_TURN = {18: 1, 20: -1, 21: -1, 285: 1}
E_C_G = -1138.056800749073
E_C_X = -1133.989965055457
ARMS = ("D", "U", "DG", "DX", "C", "S")
BASE = {"D": 0, "U": 50, "DG": 100, "DX": 150, "C": 200, "S": 250}
Q_ORDER = (
    ["q0", "r0", "rT"]
    + [name for m in range(1, 11) for name in ("p%d" % m, "q%d" % m)]
    + ["qE", "rE"])
LOSS_Q = [q for q in Q_ORDER if q not in ("qE", "rE")]
SAME_Q = [q for q in Q_ORDER if q not in ("q0", "qE", "rE")]
CLEAN_X0 = [q for q in Q_ORDER if q not in ("qE", "rE")]
T0_Q = ("q0", "r0", "rT", "p1", "q1", "qE", "rE")
T0_WANT = {"q0": "X0", "r0": "X0", "rT": "X0", "p1": "X0", "q1": "X0", "qE": "Ground", "rE": "Ground"}
CENTRE_ARMS = ("D", "DG", "DX", "C", "S")
PUMP_ARMS = ("D", "U", "C", "S")
TRAIN_ARMS = ("DG", "DX")
READ_ARMS = ("D", "DG", "DX", "C", "S")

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
REST_FAIL_D = set()
REST_FAIL_U = set()
REST_FAIL_S = set()
L0_STATIC_MISS = []
L0_READ_MISS = []
L0_STRADDLE = []
READ_B = None
READ_FM = None
HD = None
TL = None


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
    digest, nbyte, cr, lf = file_stats(os.path.join(HERE, "PREDICTION_uniform_read.md"))
    line = "SEAL %s bytes %d CR %d LF %d" % (digest, nbyte, cr, lf)
    print(line, flush=True)
    if digest != EXPECT_SEAL or nbyte != 35447 or cr != 0 or lf != 441:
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
    got = sha_file(os.path.join(HERE, "OUTCOME_uniform_array_v2.md"))
    emit("V2_OUTCOME %s" % got)
    if got != V2_OUTCOME:
        stop("v2 outcome")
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
        gen = np.random.default_rng(seed_of("disorder:%d" % k))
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
        TB[BASE["U"] + k] = 0.80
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
    global REST_FAIL_D, REST_FAIL_U, REST_FAIL_S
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
    REST_FAIL_D.update(FAIL_D)
    REST_FAIL_U.update(FAIL_U)
    REST_FAIL_S.update(FAIL_S)
    return settings, g_rest, x_rest, eg, ex


def s_of(i):
    if i < 2000:
        return 0.0
    if i < 2200:
        return (i - 2000) / 200.0
    if i < 4200:
        return 1.0
    return 1.0 - (i - 4200) / 200.0


def s_fine(j):
    if j < 4000:
        return 0.0
    if j < 4400:
        return (j - 4000) / 400.0
    if j < 8400:
        return 1.0
    return 1.0 - (j - 8400) / 400.0


def quench_map(n_hold, n_total):
    q = {24000: "q0", 28400: "r0", 244000: "rT"}
    for m in range(1, 11):
        p = 19600 + 240000 * m
        qq = 24000 + 240000 * m
        if qq <= n_hold and p < n_total:
            q[p] = "p%d" % m
            q[qq] = "q%d" % m
    qe = n_hold + N_RAMP
    if qe <= n_total and qe not in q:
        q[qe] = "qE"
    if n_total not in q:
        q[n_total] = "rE"
    return q


def read_groups(n, n_hold):
    """Reads active at step index n. Each item is (arms, name, local i)."""
    if 24000 <= n < 28400:
        i = n - 24000
        return [(PUMP_ARMS, "R0", i), (TRAIN_ARMS, "T1", i)]
    if 28400 <= n < 244000:
        off = n - 24000
        j = off // N_READ
        i = off - j * N_READ
        if 1 <= j <= 49:
            return [(TRAIN_ARMS, "T%d" % (j + 1), i)]
        return []
    if n >= 259600:
        rel = n - 19600
        m = rel // 240000
        i = rel - m * 240000
        if 1 <= m <= 10 and 0 <= i < N_READ:
            end = 19600 + 240000 * m + N_READ
            if end <= n_hold:
                return [(ARMS, "R%d" % m, i)]
    re0 = n_hold + N_RAMP
    if re0 <= n < re0 + N_READ:
        return [(ARMS, "RE", n - re0)]
    return []


def brackets_of(name):
    if name.startswith("T"):
        return "q0", "rT"
    if name == "R0":
        return "q0", "r0"
    if name == "RE":
        return "qE", "rE"
    m = int(name[1:])
    return "p%d" % m, "q%d" % m


def read_names(arm, short):
    if arm in TRAIN_ARMS:
        names = ["T%d" % j for j in range(1, 51)]
        if short:
            return names + ["R1", "RE"]
        return names + ["R%d" % m for m in range(1, 11)] + ["RE"]
    if short:
        return ["R0", "R1", "RE"]
    return ["R0"] + ["R%d" % m for m in range(1, 11)] + ["RE"]


def call_of(signal):
    if signal < 0.0:
        return "X0"
    if signal > 0.0:
        return "Ground"
    return "zero"


def rest_failed(arm, t):
    if arm in ("D", "DG", "DX"):
        return t in REST_FAIL_D
    if arm == "U":
        return t in REST_FAIL_U
    if arm == "S":
        return t in REST_FAIL_S
    return False


def m10_rows(PH, A, TB, JB):
    th = PH[:, HD] - PH[:, TL] - A
    up = np.sin(th) / np.sqrt(1.0 - TB * (0.5 - 0.5 * np.cos(th)))
    acc = np.zeros(PH.shape[0], dtype=np.float64)
    for b, fm in zip(READ_B, READ_FM):
        acc = acc + float(fm) * JB[:, b] * up[:, b]
    return acc / 4.0


def m10_ref(ph, A, tb, jb):
    acc = 0.0
    for b, fm in zip(READ_B, READ_FM):
        th = float(ph[int(HD[b])] - ph[int(TL[b])] - float(A[int(b)]))
        up = math.sin(th) / math.sqrt(1.0 - float(tb[int(b)]) * (math.sin(0.5 * th) ** 2))
        acc += float(fm) * float(jb[int(b)]) * up
    return acc / 4.0


def static_read(g_rest, x_rest):
    A = np.asarray(L.A0, dtype=np.float64)
    for r in range(N_ROW):
        arm = arm_of(r)
        k = trial_of(r)
        mx = m10_ref(x_rest[r], A, TB[r], JB[r])
        mg = m10_ref(g_rest[r], A, TB[r], JB[r])
        emit("M10 %s trial %d X0 %s ground %s" % (arm, k, e12(mx), e12(mg)))
        if arm == "C":
            if abs(mx - M10_C_X) > 1e-9 or abs(mg - M10_C_G) > 1e-9:
                stop("static C m10")
        elif arm in ("D", "U", "S") and not (mx < 0.0 and mg > 0.0):
            L0_STATIC_MISS.append((arm, k))
            emit("STATIC MISS %s trial %d" % (arm, k))
    emit("STATIC MISS totals %s" % L0_STATIC_MISS)


def gradient_check(JB, TB, g_rest, x_rest):
    rng = np.random.default_rng(seed_of("check:grad"))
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
    drives.append(("read", 1.0))
    worst = 0.0
    for mode, a in drives:
        A = np.tile(np.asarray(L.A0, dtype=np.float64), (PH.shape[0], 1))
        if mode == "write":
            A[:, 18] = L.A0[18] - a
            A[:, 20] = L.A0[20] + a
        elif mode == "erase":
            A[:, 18] = L.A0[18] + a
            A[:, 20] = L.A0[20] - a
        elif mode == "read":
            shift = DELTA / 4.0
            for b, fm in zip(READ_B, READ_FM):
                A[:, int(b)] = L.A0[int(b)] + shift * float(fm)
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
    m_worst = 0.0
    for mode in ("A0", "read"):
        A = np.tile(np.asarray(L.A0, dtype=np.float64), (PH.shape[0], 1))
        if mode == "read":
            shift = DELTA / 4.0
            for b, fm in zip(READ_B, READ_FM):
                A[:, int(b)] = L.A0[int(b)] + shift * float(fm)
        mb = m10_rows(PH, A, TB_b, JB_b)
        gap = 0.0
        for i in range(PH.shape[0]):
            ref = m10_ref(PH[i], A[i], TB_b[i], JB_b[i])
            gap = max(gap, abs(float(mb[i]) - ref))
        emit("m10 %s gap %.3e" % (mode, gap))
        m_worst = max(m_worst, gap)
        if gap > 1e-9:
            stop("m10")
    emit("m10 worst gap %.3e" % m_worst)


def phase_name(n, n_hold, reading):
    if reading:
        return "read"
    if n < N_RAMP:
        return "write"
    if n_hold <= n < n_hold + N_RAMP:
        return "erase"
    return "hold"


def apply_A(A, n, n_hold, groups):
    A[:, 18] = A0v[18]
    A[:, 20] = A0v[20]
    A[:, 21] = A0v[21]
    A[:, 23] = A0v[23]
    A[:, 44] = A0v[44]
    if n < N_RAMP:
        a = L.TAU * n / N_RAMP
        A[PUMP_ROWS, 18] = A0v[18] - a
        A[PUMP_ROWS, 20] = A0v[20] + a
    elif n_hold <= n < n_hold + N_RAMP:
        a = L.TAU * (n - n_hold) / N_RAMP
        A[PUMP_ROWS, 18] = A0v[18] + a
        A[PUMP_ROWS, 20] = A0v[20] - a
    for arms, _name, i in groups:
        s = s_of(i)
        if s == 0.0:
            continue
        shift = (DELTA / 4.0) * s
        for arm in arms:
            sl = slice(BASE[arm], BASE[arm] + N_TRIAL)
            for b, fm in zip(READ_B, READ_FM):
                A[sl, int(b)] = A0v[int(b)] + shift * float(fm)


def integrate(PH, n_hold, n_total, quench_at, noise, save_x, snaps_on, log_labels, official):
    A = np.tile(np.asarray(L.A0, dtype=np.float64), (N_ROW, 1))
    c_prev = chi_rows(PH)
    SEEN["chi"] += N_ROW
    lab_phase = np.zeros((N_ROW, 4, NB), dtype=np.int64)
    cum = np.zeros((N_ROW, NB), dtype=np.int64)
    snaps = np.full(N_ROW, -1, dtype=np.int64)
    unusable = np.zeros(N_ROW, dtype=bool)
    x_save = np.zeros((2, 5000, NS), dtype=np.float64) if save_x else None
    fine0 = None
    saved_q0 = None
    saved_r0 = None
    recs = []
    counts = {}
    multi = {arm: 0 for arm in ARMS}
    t0_events = {r: [] for r in range(N_ROW)} if log_labels and not official else None
    outside = {arm: 0 for arm in CENTRE_ARMS}
    centre_d_hold = []
    centre_dx = []
    read_hits = []
    signals = {}
    hold_sum = {}
    phase_index = {"write": 0, "hold": 1, "erase": 2, "read": 3}
    W = np.rint(np.asarray(L.WIND)).astype(np.int64)
    mask = np.zeros(NF, dtype=bool)
    mask[X0_SET] = True
    names = quench_map(n_hold, n_total)
    lock_idx = np.array(LOCK)
    prev_lock = np.zeros((N_ROW, 4), dtype=np.int64)
    for n in range(n_total):
        groups = read_groups(n, n_hold)
        reading = np.zeros(N_ROW, dtype=bool)
        for arms, _name, _i in groups:
            for arm in arms:
                reading[BASE[arm]:BASE[arm] + N_TRIAL] = True
        in_pump_time = n < N_RAMP or (n_hold <= n < n_hold + N_RAMP)
        if in_pump_time and np.any(reading & PUMP_ROWS):
            stop("read overlaps a pump at step %d" % (n + 1))
        apply_A(A, n, n_hold, groups)
        if noise is None:
            x = None
            PH_new = PH - DT * grad_rows(PH, A, TB, JB)
        else:
            x = noise.coarse()
            PH_new = PH - DT * grad_rows(PH, A, TB, JB) + x[TRIAL]
            if save_x and n < 5000:
                x_save[0, n] = x[0]
                x_save[1, n] = x[1]
            if n == 0 and save_x:
                fine0 = np.array(noise.buf[:, 0], dtype=np.float64, copy=True)
        if groups:
            mval = m10_rows(PH_new, A, TB, JB)
            for arms, name, i_local in groups:
                for arm in arms:
                    key = (arm, name)
                    sl = slice(BASE[arm], BASE[arm] + N_TRIAL)
                    if i_local == 0:
                        hold_sum[key] = np.zeros(N_TRIAL, dtype=np.float64)
                    if 2200 <= i_local <= 4199:
                        hold_sum[key] += mval[sl]
                    if i_local == N_READ - 1:
                        mean = hold_sum[key] / 2000.0
                        for t in range(N_TRIAL):
                            signals[(arm, t, name)] = float(mean[t])
                        del hold_sum[key]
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
            step = n + 1
            tt = step * DT
            for i, r in enumerate(changed):
                r = int(r)
                phase = phase_name(n, n_hold, bool(reading[r]))
                pi = phase_index[phase]
                kvec = kk[i]
                lab_phase[r, pi] += kvec
                cum[r] += kvec
                arm = arm_of(r)
                add_counts(counts, arm, "run", phase, kvec)
                multi_flag = int(np.count_nonzero(kvec) > 1)
                if multi_flag:
                    multi[arm] += 1
                if bad[i]:
                    unusable[r] = True
                    emit("UNUSABLE arm %s trial %d step %d" % (arm, trial_of(r), step))
                nz = np.flatnonzero(kvec)
                if phase == "read" and arm in READ_ARMS and nz.size:
                    read_hits.append((arm, trial_of(r), step, [int(b) for b in nz]))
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
                            in_pump = (n < N_RAMP or (n_hold <= n < n_hold + N_RAMP)) and arm in PUMP_ARMS
                            if not in_pump:
                                outside[arm] += 1
                            if arm == "D" and 244000 <= n < n_hold:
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
        if step == 24000:
            saved_q0 = PH[0].copy()
        if step == 28400:
            saved_r0 = PH[0].copy()
        if step in quench_at:
            qname = names[step]
            buckets = {arm: {"X0": 0, "Ground": 0, "Other": 0, "Unclassified": 0} for arm in ARMS}
            for r in range(N_ROW):
                rec = classify_copy(PH[r], SETTINGS[r], None if math.isnan(EX[r]) else EX[r], None if math.isnan(EG[r]) else EG[r])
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
                recs.append(row)
                if rec["class"] in ("Other", "Unclassified") or (rec["zero"] not in (None, 1) and rec["class"] != "Unclassified"):
                    emit("DETAIL %s %s trial %d %s E %s set %s unusable %d zero %s %s" % (
                        arm, qname, trial_of(r), rec["class"],
                        "none" if rec["E"] is None else e12(rec["E"]),
                        rec["set"], int(unusable[r]), rec["zero"], rec["reason"]))
                if qlab is not None and np.any(qlab):
                    detail("QLABEL %s %s trial %d %s" % (
                        arm, qname, trial_of(r), L.fmt(net_dict(qlab))))
            for arm in ARMS:
                bucket = buckets[arm]
                emit("COUNT %s %s X0 %d Ground %d Other %d Unclassified %d" % (
                    arm, qname, bucket["X0"], bucket["Ground"], bucket["Other"], bucket["Unclassified"]))
            emit("QUENCH %s step %d t %.3f wall %.1f" % (qname, step, step * DT, time.time() - T0))
            flush_sess()
        if step % 100000 == 0:
            emit("STEP %d t %.3f wall %.1f" % (step, step * DT, time.time() - T0), keep=False)
            flush_sess()
    return {
        "PH": PH, "lab_phase": lab_phase, "cum": cum, "snaps": snaps,
        "unusable": unusable, "x_save": x_save, "fine0": fine0,
        "saved_q0": saved_q0, "saved_r0": saved_r0, "recs": recs, "counts": counts,
        "multi": multi, "t0_events": t0_events, "outside": outside,
        "centre_d_hold": centre_d_hold, "centre_dx": centre_dx,
        "signals": signals, "read_hits": read_hits,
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
    if any(by[(arm, k, qn)]["class"] != T0_WANT[qn] or by[(arm, k, qn)]["unusable"] for qn in T0_WANT):
        return False, "class"
    write_ev = [e for e in events if e[1] == "write"]
    quiet_ev = [e for e in events if e[1] in ("hold", "read")]
    erase_ev = [e for e in events if e[1] == "erase"]
    wok, wform = pair_form(write_ev, WRITE_NET)
    eok, eform = pair_form(erase_ev, ERASE_NET)
    if not wok or not eok or quiet_ev:
        return False, "labels write %s %s erase %s %s quiet %d" % (wok, wform, eok, eform, len(quiet_ev))
    return True, "write %s erase %s" % (wform, eform)


def quiet_ok(by, events, arm, k, cls):
    if any(by[(arm, k, qn)]["class"] != cls or by[(arm, k, qn)]["unusable"] for qn in T0_Q):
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
    qmap = quench_map(N_HOLD_T0, N_TOTAL_T0)
    out = integrate(
        PH, N_HOLD_T0, N_TOTAL_T0, set(qmap),
        None, False, False, True, False)
    by = {}
    for rec in out["recs"]:
        by[(rec["arm"], rec["trial"], rec["quench"])] = rec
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
    for qn in T0_Q:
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
    c_read_bad = False
    for arm in ARMS:
        for k in range(N_TRIAL):
            for name in read_names(arm, True):
                sig = out["signals"][(arm, k, name)]
                qa, qb = brackets_of(name)
                ca = by[(arm, k, qa)]["class"]
                cb = by[(arm, k, qb)]["class"]
                call = call_of(sig)
                emit("T0 READ %s trial %d %s signal %s call %s %s %s" % (
                    arm, k, name, e12(sig), call, ca, cb))
                both = ca in ("X0", "Ground", "Other") and cb in ("X0", "Ground", "Other")
                if both and ca != cb:
                    L0_STRADDLE.append((arm, k, name, sig, ca, cb))
                    emit("T0 STRADDLE %s trial %d %s" % (arm, k, name))
                    if arm == "C":
                        c_read_bad = True
                elif ca == cb and ca in ("X0", "Ground"):
                    if call != ca:
                        L0_READ_MISS.append((arm, k, name, sig, call, ca))
                        emit("T0 READMISS %s trial %d %s" % (arm, k, name))
                        if arm == "C":
                            c_read_bad = True
                elif arm == "C":
                    c_read_bad = True
                    emit("T0 READMISS %s trial %d %s unscored %s %s" % (arm, k, name, ca, cb))
    emit("T0 SIGNALS %d" % len(out["signals"]))
    emit("T0 READMISS %d" % len(L0_READ_MISS))
    emit("T0 STRADDLE %d" % len(L0_STRADDLE))
    if c_miss or c_read_bad:
        stop("T0 C")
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
            miss_w.append(t)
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
            miss_h.append(t)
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
            miss_e.append(t)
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
    emit("VERDICT_PART1 %s" % verdict)
    return verdict, by, h


def on_support(bonds, allowed):
    return set(bonds) <= set(allowed)


def priors(by, run, h, scored):
    same_miss = []
    for t in range(N_TRIAL):
        if by["D"]["q0"][t]["class"] == "X0" and by["DX"]["q0"][t]["class"] == "X0":
            for qn in SAME_Q:
                if by["D"][qn][t]["class"] != by["DX"][qn][t]["class"]:
                    same_miss.append(t)
                    break
    emit("PRIOR same_bit %s miss %s" % ("HIT" if not same_miss else "MISS", same_miss))
    dg_miss = []
    for t in range(N_TRIAL):
        for qn in Q_ORDER:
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
        for qn in Q_ORDER:
            if by["U"][qn][t]["class"] == "Other":
                other_u.append((t, qn, by["U"][qn][t]["set"]))
    emit("PRIOR U_losses_ground %s miss %s" % ("HIT" if not other_u else "MISS", other_u))
    u_write_miss = [t for t in range(N_TRIAL) if t not in FAIL_U and by["U"]["q0"][t]["class"] != "X0"]
    emit("PRIOR U_write %s miss %s" % ("HIT" if not u_write_miss else "MISS", u_write_miss))
    c_miss = []
    for t in range(N_TRIAL):
        for qn in CLEAN_X0:
            if by["C"][qn][t]["class"] != "X0":
                c_miss.append((t, qn, by["C"][qn][t]["class"]))
                break
        else:
            for qn in ("qE", "rE"):
                if by["C"][qn][t]["class"] != "Ground":
                    c_miss.append((t, qn, by["C"][qn][t]["class"]))
                    break
    emit("PRIOR clean %s miss %s" % ("HIT" if not c_miss else "MISS", c_miss))
    s_miss = [t for t in range(N_TRIAL) if t not in FAIL_S and by["S"]["q0"][t]["class"] != "X0"]
    emit("PRIOR stress_write %s miss %s" % ("HIT" if not s_miss else "MISS", s_miss))
    emit("PRIOR U_loses_widely %s h %d" % ("HIT" if h >= 20 else "MISS", h))
    far_miss = []
    ctrl_miss = []
    for item in scored:
        dist = abs(item["signal"])
        if item["arm"] in ("D", "DG", "DX", "C") and dist < 0.6:
            far_miss.append((item["arm"], item["trial"], item["name"], e12(item["signal"])))
        if item["arm"] in ("U", "S") and dist < 0.5:
            ctrl_miss.append((item["arm"], item["trial"], item["name"], e12(item["signal"])))
    emit("PRIOR clear_of_zero %s miss %s" % ("HIT" if not far_miss else "MISS", far_miss))
    emit("PRIOR clear_of_zero_controls %s miss %s" % ("HIT" if not ctrl_miss else "MISS", ctrl_miss))
    hits = run["read_hits"]
    emit("PRIOR no_read_label %s n %d" % ("HIT" if not hits else "MISS", len(hits)))
    for arm, trial, step, bonds in hits:
        emit("PRIOR no_read_label %s trial %d step %d bonds %s" % (arm, trial, step, bonds))


def centre_text(arm, t):
    r = BASE[arm] + t
    return " ".join("%d J %.17g tau %.17g" % (b, JB[r, b], TB[r, b]) for b in LOCK)


def loss_reading(by):
    found = {arm: [] for arm in ("D", "U", "S")}
    order = LOSS_Q
    inside = []
    between = []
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
            if arm == "U":
                if first == "r0" or (first.startswith("q") and first != "q0"):
                    inside.append(t)
                else:
                    between.append(t)
    emit("U_LOSS_PLACE inside %s between %s" % (inside, between))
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
    for arm in PUMP_ARMS:
        base = BASE[arm]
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


def score_reads(by, signals):
    qstep = {name: step for step, name in quench_map(N_HOLD, N_TOTAL).items()}
    scored = []
    misses = list(L0_STATIC_MISS)
    straddles = []
    unscored = []
    for arm, t in L0_STATIC_MISS:
        emit("READMISS static %s trial %d" % (arm, t))
    for arm, t, name, sig, call, cls in L0_READ_MISS:
        misses.append((arm, t))
        emit("READMISS T0 %s trial %d %s signal %s call %s class %s" % (
            arm, t, name, e12(sig), call, cls))
    for arm, t, name, sig, ca, cb in L0_STRADDLE:
        emit("STRADDLE T0 %s trial %d %s signal %s %s %s" % (
            arm, t, name, e12(sig), ca, cb))
        if arm in ("D", "DG", "DX") and not rest_failed(arm, t):
            straddles.append((arm, t, name))
    for arm in ARMS:
        for t in range(N_TRIAL):
            mark = None
            for qn in Q_ORDER:
                if by[arm][qn][t]["unusable"]:
                    mark = qn
                    break
            for name in read_names(arm, False):
                key = (arm, t, name)
                if key not in signals:
                    stop("missing signal %s trial %d %s" % (arm, t, name))
                sig = signals[key]
                qa, qb = brackets_of(name)
                ca = by[arm][qa][t]["class"]
                cb = by[arm][qb][t]["class"]
                call = call_of(sig)
                detail("READ %s trial %d %s signal %s call %s %s %s" % (
                    arm, t, name, e12(sig), call, ca, cb))
                if rest_failed(arm, t):
                    unscored.append((arm, t, name, "starts fail letter 0"))
                    continue
                if mark is not None and qstep[qb] >= qstep[mark]:
                    unscored.append((arm, t, name, "unusable at %s" % mark))
                    continue
                both = ca in ("X0", "Ground", "Other") and cb in ("X0", "Ground", "Other")
                if both and ca != cb:
                    emit("STRADDLE %s trial %d %s signal %s %s %s" % (
                        arm, t, name, e12(sig), ca, cb))
                    if arm in ("D", "DG", "DX"):
                        straddles.append((arm, t, name))
                    continue
                if ca == "Unclassified" or cb == "Unclassified":
                    unscored.append((arm, t, name, "Unclassified"))
                    continue
                if ca == "Other" and cb == "Other":
                    unscored.append((arm, t, name, "Other"))
                    continue
                if ca == cb and ca in ("X0", "Ground"):
                    if call != ca:
                        misses.append((arm, t))
                        emit("READMISS %s trial %d %s signal %s call %s class %s" % (
                            arm, t, name, e12(sig), call, ca))
                    else:
                        scored.append({
                            "arm": arm, "trial": t, "name": name,
                            "signal": sig, "class": ca})
                    continue
                unscored.append((arm, t, name, "%s/%s" % (ca, cb)))
    for arm in ARMS:
        for cls in ("X0", "Ground"):
            rows = [s for s in scored if s["arm"] == arm and s["class"] == cls]
            if not rows:
                emit("READSCORE %s %s n 0" % (arm, cls))
                continue
            nearest = min(rows, key=lambda s: abs(s["signal"]))
            vals = [s["signal"] for s in rows]
            emit("READSCORE %s %s n %d min %s max %s nearest %s trial %d %s" % (
                arm, cls, len(rows), e12(min(vals)), e12(max(vals)),
                e12(nearest["signal"]), nearest["trial"], nearest["name"]))
    for arm in TRAIN_ARMS:
        for t in range(N_TRIAL):
            a = signals.get((arm, t, "T1"))
            b = signals.get((arm, t, "T50"))
            if a is None or b is None:
                continue
            emit("TRAIN %s trial %d first %s last %s" % (arm, t, e12(a), e12(b)))
    n_x0 = sum(1 for s in scored if s["class"] == "X0")
    n_g = sum(1 for s in scored if s["class"] == "Ground")
    for row in unscored:
        emit("UNSCORED %s trial %d %s reason %s" % row)
    emit("READSCORED X0 %d Ground %d" % (n_x0, n_g))
    emit("READMISS n %d" % len(misses))
    emit("STRADDLE_DDX n %d" % len(straddles))
    emit("UNSCORED n %d" % len(unscored))
    if misses or straddles:
        verdict = "FAIL"
    elif n_x0 >= 1000 and n_g >= 1000:
        verdict = "PASS"
    else:
        verdict = "INCONCLUSIVE"
    emit("VERDICT_PART2 %s" % verdict)
    return verdict, scored


def letter2(saved_q0, saved_r0, main_signals, x_save, fine0, g_rest, x_rest, by_main):
    emit("SHARED k=0 %s" % fine0[0].tobytes().hex())
    emit("SHARED k=1 %s" % fine0[1].tobytes().hex())
    emit("SHARED preview k=0 %.17g %.17g %.17g" % tuple(fine0[0, :3]))
    emit("SHARED preview k=1 %.17g %.17g %.17g" % tuple(fine0[1, :3]))
    noise = TrialNoise([seed_of("trial:%d" % k) for k in range(N_TRIAL)], T_NOISE, DT_F)
    PH = np.zeros((N_ROW, NS), dtype=np.float64)
    for arm in ARMS:
        sl = slice(BASE[arm], BASE[arm] + N_TRIAL)
        PH[sl] = x_rest[sl] if arm == "DX" else g_rest[sl]
    out = integrate(PH, N_HOLD, 28400, set(), noise, False, False, False, False)
    same_q = bool(np.array_equal(out["saved_q0"], saved_q0))
    same_r = bool(np.array_equal(out["saved_r0"], saved_r0))
    sig = out["signals"][("D", 0, "R0")]
    saved_sig = main_signals[("D", 0, "R0")]
    sig_ok = sig == saved_sig
    emit("REPLAY q0 %s match %s saved %s" % (buf_hash(out["saved_q0"]), same_q, buf_hash(saved_q0)))
    emit("REPLAY r0 %s match %s saved %s" % (buf_hash(out["saved_r0"]), same_r, buf_hash(saved_r0)))
    emit("REPLAY R0 signal %.17g saved %.17g match %s" % (sig, saved_sig, sig_ok))
    s = math.sqrt(2.0 * T_NOISE * DT_F)
    mx = 0.0
    for k in (0, 1):
        g = np.random.default_rng(seed_of("trial:%d" % k))
        for j in range(5000):
            xo = s * g.standard_normal(NS) + s * g.standard_normal(NS)
            mx = max(mx, float(np.max(np.abs(xo - x_save[k, j]))))
    emit("NOISE_SLOT largest_difference %.3e" % mx)
    draw_ok = True
    for k in (0, 49):
        gen = np.random.default_rng(seed_of("disorder:%d" % k))
        xi = gen.standard_normal(NB)
        eta = gen.standard_normal(NB)
        j_d = np.clip(1.0 + 0.05 * xi, 0.5, 1.5)
        t_d = np.clip(0.94 + 0.03 * eta, 0.80, 0.99)
        j_s = np.clip(1.0 + 0.10 * xi, 0.5, 1.5)
        ok_d = np.array_equal(JB[k], j_d) and np.array_equal(TB[k], t_d)
        ok_u = np.array_equal(JB[BASE["U"] + k], j_d) and np.array_equal(TB[BASE["U"] + k], np.full(NB, 0.80))
        ok_s = np.array_equal(JB[BASE["S"] + k], j_s) and np.array_equal(TB[BASE["S"] + k], t_d)
        emit("DRAW_REPLAY trial %d D %s U %s S %s" % (k, ok_d, ok_u, ok_s))
        draw_ok = draw_ok and ok_d and ok_u and ok_s
    if not same_q or not same_r or not sig_ok or mx != 0.0 or not draw_ok:
        stop("letter 2")
    emit("LETTER2 checks PASS")
    dt_read(g_rest, by_main, main_signals)


def dt_read(g_rest, by_main, signals):
    marks = {48000: "q0", 56800: "r0", 519200: "p1", 528000: "q1"}
    scale = math.sqrt(2.0 * T_NOISE * DT_F)
    PH = np.array(g_rest[:5], copy=True)
    gens = [np.random.default_rng(seed_of("trial:%d" % k)) for k in range(5)]
    JB5 = np.array(JB[:5], copy=True)
    TB5 = np.array(TB[:5], copy=True)
    A = np.tile(np.asarray(L.A0, dtype=np.float64), (5, 1))
    got = {}
    hold = {"R0": np.zeros(5), "R1": np.zeros(5)}
    fine_sig = {}
    for n in range(528000):
        A[:, 18] = A0v[18]
        A[:, 20] = A0v[20]
        A[:, 21] = A0v[21]
        A[:, 23] = A0v[23]
        A[:, 44] = A0v[44]
        if n < 48000:
            a = L.TAU * n / 48000.0
            A[:, 18] = A0v[18] - a
            A[:, 20] = A0v[20] + a
        name = None
        j = None
        if 48000 <= n < 56800:
            name, j = "R0", n - 48000
        elif 519200 <= n < 528000:
            name, j = "R1", n - 519200
        if name is not None and s_fine(j) != 0.0:
            shift = (DELTA / 4.0) * s_fine(j)
            for b, fm in zip(READ_B, READ_FM):
                A[:, int(b)] = A0v[int(b)] + shift * float(fm)
        xi = np.stack([g.standard_normal(NS) for g in gens])
        PH = PH - DT_F * grad_rows(PH, A, TB5, JB5) + scale * xi
        if name is not None and 4400 <= j <= 8399:
            hold[name] += m10_rows(PH, A, TB5, JB5)
        if name is not None and j == 8799:
            fine_sig[name] = hold[name] / 4000.0
        step = n + 1
        if step in marks:
            qn = marks[step]
            for k in range(5):
                rec = classify_copy(PH[k], SETTINGS[k], EX[k], EG[k])
                got[(k, qn)] = rec["class"]
            emit("DT_READ %s wall %.1f" % (qn, time.time() - T0))
            flush_sess()
    for k in range(5):
        emit("DT_READ trial %d q0 %s/%s r0 %s/%s p1 %s/%s q1 %s/%s R0 %s/%s R1 %s/%s" % (
            k,
            got[(k, "q0")], by_main["D"]["q0"][k]["class"],
            got[(k, "r0")], by_main["D"]["r0"][k]["class"],
            got[(k, "p1")], by_main["D"]["p1"][k]["class"],
            got[(k, "q1")], by_main["D"]["q1"][k]["class"],
            e12(fine_sig["R0"][k]), e12(signals[("D", k, "R0")]),
            e12(fine_sig["R1"][k]), e12(signals[("D", k, "R1")])))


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
    fb = [int(b) for b in np.flatnonzero(D.FM[:, 10])]
    fs = [float(x) for x in D.FM[fb, 10]]
    emit("FACE10 bonds %s fm %s" % (fb, fs))
    if fb != [20, 21, 23, 44] or fs != [1.0, -1.0, 1.0, -1.0]:
        stop("face 10")
    globals().update(READ_B=np.array(fb, dtype=int), READ_FM=np.array(fs, dtype=np.float64))
    PUMP_ROWS = np.zeros(N_ROW, dtype=bool)
    PUMP_ROWS[:100] = True
    PUMP_ROWS[200:] = True
    TRIAL = np.tile(np.arange(N_TRIAL), 6)
    JB, TB = build_draws()
    globals().update(JB=JB, TB=TB, TRIAL=TRIAL, PUMP_ROWS=PUMP_ROWS)
    SETTINGS, g_rest, x_rest, EG, EX = settled_starts(JB, TB)
    globals().update(SETTINGS=SETTINGS, EG=EG, EX=EX)
    static_read(g_rest, x_rest)
    gradient_check(JB, TB, g_rest, x_rest)
    emit("seed trial:0 %d" % seed_of("trial:0"))
    emit("seed trial:1 %d" % seed_of("trial:1"))
    emit("seed disorder:0 %d" % seed_of("disorder:0"))
    emit("seed check:grad %d" % seed_of("check:grad"))
    g0 = np.random.default_rng(seed_of("trial:0"))
    n3 = g0.standard_normal(3)
    emit("trial0 first3 %.17g %.17g %.17g" % (n3[0], n3[1], n3[2]))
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
    noise = TrialNoise([seed_of("trial:%d" % k) for k in range(N_TRIAL)], T_NOISE, DT_F)
    emit("LETTER1 start")
    run = integrate(PH, N_HOLD, N_TOTAL, set(quench_map(N_HOLD, N_TOTAL)), noise, True, True, True, True)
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
    letter2(run["saved_q0"], run["saved_r0"], run["signals"], run["x_save"], run["fine0"], g_rest, x_rest, by_main)
    emit("LETTER3 start")
    part1, by_main, h = score_run(run["recs"])
    part2, scored = score_reads(by_main, run["signals"])
    if part1 == "FAIL" or part2 == "FAIL":
        overall = "FAIL"
    elif part1 == "PASS" and part2 == "PASS":
        overall = "PASS"
    else:
        overall = "INCONCLUSIVE"
    emit("OVERALL %s" % overall)
    priors(by_main, run, h, scored)
    climbs(found, g_rest, x_rest)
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
