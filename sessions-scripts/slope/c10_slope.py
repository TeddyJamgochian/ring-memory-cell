# Sigma-slope clock. PREDICTION_c10_fourth_ring_slope.md
# Integrator matches the step 8 step. Seed 20261138 opens after the checks.
import hashlib
import math
import time
from pathlib import Path

import numpy as np

DESK = Path(r"C:\Users\Georg\OneDrive\Desktop\wren\PREDICTION_c10_fourth_ring_slope.md")
DOWN = Path(r"C:\Users\Georg\Downloads\PREDICTION_c10_fourth_ring_slope.md")
NPZ = Path(r"C:\Users\Georg\OneDrive\Desktop\wren\lab\c10_fourth_ring_slope.npz")
EXPECT = "236bdb940190ba79dc98359e92214aba4f691c882ea8d731761034545d2c3e63"
SIGMAS = np.array([0.33, 0.36, 0.39, 0.42, 0.45], dtype=np.float64)
TEMPS = SIGMAS ** 2 / 2.0

def sha256(path):
    b = path.read_bytes()
    if b.count(b"\r"):
        raise SystemExit(f"CR {path}")
    return hashlib.sha256(b).hexdigest()

def ring_edges(base):
    return [(base + i, base + (i + 1) % 10) for i in range(10)]

edges = ring_edges(0) + ring_edges(10) + ring_edges(20) + ring_edges(30)
edges += [(0, 10), (10, 20), (20, 30)]
if len(edges) != 43:
    raise SystemExit("edges")
ea = np.array([a for a, b in edges], dtype=np.int64)
eb = np.array([b for a, b in edges], dtype=np.int64)
M = np.zeros((43, 40), dtype=np.float64)
for e, (a, b) in enumerate(edges):
    M[e, a] = 1.0
    M[e, b] = -1.0

def wrap(x):
    return (x + np.pi) % (2.0 * np.pi) - np.pi

def winding(theta, nodes):
    ang = np.asarray(theta, dtype=np.float64)[..., list(nodes)]
    succ = np.concatenate([ang[..., 1:], ang[..., :1]], axis=-1)
    return np.rint(np.sum(wrap(succ - ang), axis=-1) / (2.0 * np.pi)).astype(np.int64)

def four(theta):
    return np.stack(
        [
            winding(theta, range(0, 10)),
            winding(theta, range(10, 20)),
            winding(theta, range(20, 30)),
            winding(theta, range(30, 40)),
        ],
        axis=-1,
    )

def largest_edges(theta):
    out = []
    for nodes in (range(0, 10), range(10, 20), range(20, 30), range(30, 40)):
        ang = theta[..., list(nodes)]
        succ = np.concatenate([ang[..., 1:], ang[..., :1]], axis=-1)
        out.append(np.max(np.abs(wrap(succ - ang)), axis=-1))
    return np.stack(out, axis=-1)

def chi2_ppf_df1(p):
    lo, hi = 0.0, 1.0
    while math.erf(math.sqrt(0.5 * hi)) < p:
        hi *= 2.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if math.erf(math.sqrt(0.5 * mid)) < p:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)

def chi2_cdf_even(x, df):
    m = df // 2
    lam = 0.5 * x
    if x <= 0.0 or m <= 0:
        return 0.0
    log_term = -lam
    logs = [log_term]
    for j in range(1, m):
        log_term += math.log(lam) - math.log(j)
        logs.append(log_term)
    top = max(logs)
    surv = math.exp(top) * sum(math.exp(v - top) for v in logs)
    if surv >= 1.0:
        return 0.0
    return 1.0 - surv

def chi2_ppf_even(p, df):
    lo, hi = 0.0, 1.0
    while chi2_cdf_even(hi, df) < p:
        hi *= 2.0
        if hi > 1e8:
            raise SystemExit("ppf bound")
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if chi2_cdf_even(mid, df) < p:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)

try:
    from scipy.stats import chi2 as scipy_chi2
    def chi2_ppf(p, df):
        return float(scipy_chi2.ppf(p, df))
    print("CHI2 scipy")
except Exception:
    def chi2_ppf(p, df):
        if df == 1:
            return chi2_ppf_df1(p)
        if df % 2 == 0:
            return chi2_ppf_even(p, df)
        raise SystemExit("df")
    print("CHI2 gamma")

def norm_ppf(p):
    target = 2.0 * p - 1.0
    lo, hi = 0.0, 1.0
    while math.erf(hi) < target:
        hi *= 2.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if math.erf(mid) < target:
            lo = mid
        else:
            hi = mid
    return math.sqrt(2.0) * 0.5 * (lo + hi)

def newton_poisson(T, y, E, a0, b0, steps=50):
    X = np.column_stack([np.ones(len(T)), -1.0 / np.asarray(T, dtype=np.float64)])
    beta = np.array([a0, b0], dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    offset = np.log(np.asarray(E, dtype=np.float64))

    def pack(point):
        eta = offset + X @ point
        mu = np.exp(np.clip(eta, -745.0, 700.0))
        return eta, mu, float(np.sum(y * eta - mu))

    for _ in range(steps):
        eta, mu, base = pack(beta)
        H = X.T @ (X * mu[:, None])
        score = X.T @ (y - mu)
        try:
            direction = np.linalg.solve(H, score)
        except np.linalg.LinAlgError:
            direction = score
        step = 1.0
        accepted = None
        for _ls in range(60):
            trial = beta + step * direction
            _, _, val = pack(trial)
            if val >= base - 1e-12:
                accepted = trial
                break
            step *= 0.5
        if accepted is None:
            return beta, None, mu, False
        move = accepted - beta
        beta = accepted
        if float(np.max(np.abs(move))) < 1e-12:
            eta, mu, _ = pack(beta)
            H = X.T @ (X * mu[:, None])
            return beta, np.linalg.inv(H), mu, True
    return beta, None, mu, False

q1 = chi2_ppf(0.975, 1)
q2_hi = chi2_ppf(0.975, 2)
q2_lo = chi2_ppf(0.025, 2)
z975 = norm_ppf(0.975)
print("CHI2", q1, q2_hi, q2_lo, "Z", z975)
if abs(q1 - 5.023886187) > 1e-6:
    raise SystemExit("chi2 df1")
if abs(q2_hi - (-2.0 * math.log(0.025))) > 1e-9 or abs(q2_lo - (-2.0 * math.log(0.975))) > 1e-9:
    raise SystemExit("chi2 df2")
if abs(z975 - 1.95996398454) > 1e-8:
    raise SystemExit("normal")

T_b = np.array([0.05, 0.08, 0.10])
E_b = np.array([1000.0, 2000.0, 1500.0])
mu_b = E_b * np.exp(-2.0 - 0.5 / T_b)
one, _, _, ok_one = newton_poisson(T_b, mu_b, E_b, -2.0, 0.5, steps=1)
if (not ok_one) or float(np.max(np.abs(one - np.array([-2.0, 0.5])))) >= 1e-8:
    raise SystemExit("fit one step")
rec, _, _, ok_rec = newton_poisson(T_b, mu_b, E_b, -5.0, 0.699, steps=50)
if (not ok_rec) or abs(rec[0] + 2.0) > 1e-6 or abs(rec[1] - 0.5) > 1e-6:
    raise SystemExit(f"fit recover {rec}")
print("FIT BENCH", rec[0], rec[1])

plus = np.deg2rad(np.arange(10, dtype=np.float64) * 36.0)
minus = np.deg2rad(np.array([0, 324, 288, 252, 216, 180, 144, 108, 72, 36], dtype=np.float64))
seat_h1 = np.zeros(40, dtype=np.float64)
seat_h1[:10] = plus
seat_h4 = np.zeros(40, dtype=np.float64)
seat_h4[30:] = minus
w_h1 = int(four(seat_h1)[0])
w_h4 = int(four(seat_h4)[3])
seat_edge = float(largest_edges(np.tile(minus, 4))[0])
print("SEAT H1", w_h1, "H4", w_h4, "edge", seat_edge)
if w_h1 != 1 or w_h4 != -1 or not seat_edge <= np.pi / 2:
    raise SystemExit("seat")

bench = np.random.default_rng(0)
probe = bench.normal(size=40)
loop = np.zeros(40, dtype=np.float64)
for a, b in edges:
    s = np.sin(probe[b] - probe[a])
    loop[a] += s
    loop[b] -= s
mat = np.sin(probe[eb] - probe[ea]) @ M
force_max = float(np.max(np.abs(loop - mat)))
print("FORCE", force_max)
if not force_max < 1e-9:
    raise SystemExit("force")

P = 4.0
mask = np.zeros(40, dtype=np.float64)
mask[30:] = 1.0
targets_h4 = np.zeros(40, dtype=np.float64)
targets_h4[30:] = minus
pump = P * np.sin(targets_h4 - probe) * mask
expect_pump = np.zeros(40, dtype=np.float64)
expect_pump[30:] = P * np.sin(minus - probe[30:])
pump_max = float(np.max(np.abs(pump - expect_pump)))
print("PUMP", pump_max)
if not pump_max < 1e-9 or float(np.max(np.abs(pump[:30]))) != 0.0:
    raise SystemExit("pump")

DT = 0.01
state_capture = {round(t / DT): t for t in (20.0, 40.0, 60.0)}
print("CAPTURE", state_capture)
if state_capture != {2000: 20.0, 4000: 40.0, 6000: 60.0}:
    raise SystemExit("capture")
checkpoint_times = list(range(60, 2001))
if len(checkpoint_times) != 1941 or checkpoint_times[0] != 60 or checkpoint_times[-1] != 2000:
    raise SystemExit("checkpoints")
if any(checkpoint_times[i + 1] - checkpoint_times[i] != 1 for i in range(1940)):
    raise SystemExit("checkpoint step")
if not np.allclose(TEMPS, [0.05445, 0.0648, 0.07605, 0.0882, 0.10125]):
    raise SystemExit("temps")
print("TEMPS", TEMPS)

h_desk = sha256(DESK)
h_down = sha256(DOWN)
print("HASH", h_desk, h_down)
if h_desk != EXPECT or h_down != EXPECT:
    raise SystemExit("hash")
if NPZ.exists():
    raise SystemExit("npz exists")

rng = np.random.default_rng(20261138)
raw = rng.uniform(0.0, 2.0 * np.pi, size=(500, 40))
theta = raw.copy()
theta[:, 0:30] = np.tile(plus, 3)
sigma0 = 0.30
scale0 = sigma0 * np.sqrt(DT)
saved = {}
t0 = time.perf_counter()
for k in range(1, 6001):
    d = np.sin(theta[..., eb] - theta[..., ea])
    F = d @ M
    if 2001 <= k <= 4000:
        F = F + P * np.sin(targets_h4 - theta) * mask
    noise = rng.standard_normal((500, 40))
    theta = theta + F * DT + scale0 * noise
    if k in state_capture:
        saved[k] = theta.copy()
print(f"STEP 6000 t 60 sec {time.perf_counter() - t0:.1f}", flush=True)

theta5 = np.stack([theta.copy() for _ in range(5)], axis=0)
wind_ckpt = np.full((1941, 5, 500, 4), 99, dtype=np.int64)
wind_ckpt[0] = four(theta5)
scale = SIGMAS * np.sqrt(DT)
for k in range(6001, 200001):
    d = np.sin(theta5[..., eb] - theta5[..., ea])
    F = d @ M
    noise = rng.standard_normal((500, 40))
    theta5 = theta5 + F * DT + scale[:, None, None] * noise
    if k % 100 == 0:
        t_now = int(round(k * DT))
        wind_ckpt[t_now - 60] = four(theta5)
    if k % 40000 == 0:
        print(f"STEP {k} t {k * DT:.0f} sec {time.perf_counter() - t0:.1f}", flush=True)

for key in (2000, 4000, 6000):
    if key not in saved:
        raise SystemExit(f"miss {key}")
if np.any(wind_ckpt == 99):
    raise SystemExit("checkpoint hole")
theta_reset = saved[2000]
theta_off = saved[4000]
theta_60 = saved[6000]
theta_end = theta5.copy()
wind_off = four(theta_off)
if not np.array_equal(wind_ckpt[0, 0], four(theta_60)):
    raise SystemExit("wind 60")
if not np.all(wind_ckpt[0] == wind_ckpt[0, 0]):
    raise SystemExit("shared 60")
if not np.array_equal(wind_ckpt[-1], four(theta_end)):
    raise SystemExit("wind 2000")
edge_max = largest_edges(theta_reset)
np.savez(
    NPZ,
    theta_reset=theta_reset,
    theta_off=theta_off,
    theta_60=theta_60,
    theta_2000=theta_end,
    wind_off=wind_off,
    wind_ckpt=wind_ckpt,
    edge_max=edge_max,
    times=np.array(checkpoint_times, dtype=np.int64),
    sigmas=SIGMAS,
    temps=TEMPS,
    seed=np.int64(20261138),
    sigma_reset=np.float64(sigma0),
)
print("SAVED", NPZ, "sec", round(time.perf_counter() - t0, 1), flush=True)

HARNESS_API = 1
QUARTER = np.pi / 2.0
TARGET = np.array([1, 1, 1, -1], dtype=np.int64)
CONFORM = {(1, 0), (-1, 0)}

def run_trial(arm, trial, streams, ctx):
    window = ctx["read"]["window"]
    if window != "integer":
        raise ValueError(window)
    dt = float(arm["params"]["dt"])
    times = [float(t) for t in ctx["checkpoints"]]
    capture = {round(t / dt): t for t in times}
    if len(times) != 1941 or times[0] != 60.0 or times[-1] != 2000.0:
        raise SystemExit("trial times")
    if capture[6000] != 60.0 or capture[200000] != 2000.0:
        raise SystemExit("trial capture")
    wind = arm["wind"][trial]
    failed_reset = bool(arm["failed"][trial])
    write_unsettled = int(wind[0, 3]) != int(arm["h4_off"][trial])
    at_target = bool(np.array_equal(wind[0], TARGET))
    included = at_target and (not failed_reset) and (not write_unsettled)
    slips, later = [], []
    if included:
        for ring in range(4):
            base = int(wind[0, ring])
            first = None
            for i in range(1, 1941):
                now = int(wind[i, ring])
                if first is None:
                    if now != base:
                        first = i
                        slips.append((ring, base, now, 60 + i))
                elif now != int(wind[i - 1, ring]):
                    later.append((ring, int(wind[i - 1, ring]), now, 60 + i))
    readout = None
    windings_at = {times[i]: [int(v) for v in wind[i]] for i in range(1941)}
    extra = {
        "failed_reset": failed_reset,
        "write_unsettled": write_unsettled,
        "included": included,
        "slips": slips,
        "later": later,
    }
    return {
        "readout": readout,
        "checkpoints": windings_at,
        "read_angle": None,
        "read_halves": None,
        "extra": extra,
    }

try:
    run_trial({}, 0, {}, {"read": {}})
    raise SystemExit("missing window did not raise")
except KeyError:
    print("HARNESS missing-window KeyError")
try:
    run_trial({}, 0, {}, {"read": {"window": "30"}})
    raise SystemExit("bad window did not raise")
except ValueError:
    print("HARNESS bad-window ValueError")

ctx = {"checkpoints": checkpoint_times, "read": {"window": "integer"}}
failed = (edge_max > QUARTER).any(axis=-1)
fail_rows = []
for trial in np.flatnonzero(failed):
    for ring in np.flatnonzero(edge_max[trial] > QUARTER):
        fail_rows.append((int(trial), int(ring), int(four(theta_reset)[trial, ring])))
print("FAIL ROWS", len(fail_rows))
for row in fail_rows:
    print("FAIL", row[0], "ring", row[1], "w", row[2])

def garwood(n, exposure):
    if n == 0:
        clo, chi = 0.0, 0.5 * chi2_ppf(0.975, 2)
    else:
        clo = 0.5 * chi2_ppf(0.025, 2 * n)
        chi = 0.5 * chi2_ppf(0.975, 2 * n + 2)
    return clo / exposure, chi / exposure

slip_counts = []
exposures = []
forbidden = 0
for s, sigma in enumerate(SIGMAS):
    arm = {
        "params": {"dt": 0.01},
        "wind": np.transpose(wind_ckpt[:, s], (1, 0, 2)),
        "h4_off": wind_off[:, 3],
        "failed": failed,
    }
    n_fail = n_unset = n_inc = 0
    per = [0, 0, 0, 0]
    rows = []
    later_rows = []
    for trial in range(500):
        out = run_trial(arm, trial, {}, ctx)
        ex = out["extra"]
        n_fail += int(ex["failed_reset"])
        n_unset += int(ex["write_unsettled"])
        n_inc += int(ex["included"])
        for ring, src, dst, seen in ex["slips"]:
            per[ring] += 1
            rows.append((trial, ring, src, dst, seen))
            if (src, dst) not in CONFORM:
                forbidden += 1
        for ring, src, dst, seen in ex["later"]:
            later_rows.append((trial, ring, src, dst, seen))
            if (src, dst) not in CONFORM:
                forbidden += 1
    base = wind_ckpt[0, s]
    differ = wind_ckpt[1:, s] != base
    at = np.all(wind_ckpt[0, s] == TARGET, axis=1)
    unset = wind_ckpt[0, s, :, 3] != wind_off[:, 3]
    inc = at & (~failed) & (~unset)
    if int(inc.sum()) != n_inc or int(failed.sum()) != n_fail or int(unset.sum()) != n_unset:
        raise SystemExit("count mismatch")
    has = differ.any(axis=0) & inc[:, None]
    if int(has.sum()) != len(rows):
        raise SystemExit("slip mismatch")
    risk = np.full((500, 4), 1940, dtype=np.int64)
    first = np.argmax(differ, axis=0) + 1
    risk = np.where(differ.any(axis=0), first, 1940)
    exposure = int(risk[inc].sum())
    # time check against harness rows
    for trial, ring, src, dst, seen in rows:
        if int(base[trial, ring]) != src or seen - 60 != int(first[trial, ring]):
            raise SystemExit(f"row {trial} {ring}")
    slip_counts.append(len(rows))
    exposures.append(exposure)
    lo, hi = garwood(len(rows), exposure) if exposure else (None, None)
    print("SIGMA", sigma)
    print("INCLUDED", n_inc, "FAIL", n_fail, "UNSET", n_unset)
    print("PER", per, "TOTAL", len(rows), "E", exposure)
    print("RATE", len(rows), exposure, (len(rows) / exposure) if exposure else None)
    print("INTERVAL", lo, hi)
    print("LATER", len(later_rows))
    for trial, ring, src, dst, seen in rows:
        print(f"SLIP {sigma} {trial} {ring} {src} {dst} {seen}")
    for trial, ring, src, dst, seen in later_rows:
        print(f"LATER {sigma} {trial} {ring} {src} {dst} {seen}")

print("FORBIDDEN", forbidden)
y = np.array(slip_counts, dtype=np.float64)
E = np.array(exposures, dtype=np.float64)
print("FIT INPUT", y.tolist(), E.tolist())
if float(y.sum()) == 0 or np.any(E <= 0):
    print("FIT none")
else:
    beta, cov, mu, ok = newton_poisson(TEMPS, y, E, -5.0, 0.699, steps=50)
    print("FIT OK", ok)
    if ok:
        a, b = float(beta[0]), float(beta[1])
        se = math.sqrt(float(cov[1, 1]))
        half = z975 * se
        print("A", a)
        print("B", b, b - half, b + half)
        print("RESIDUAL", (y - mu).tolist())
        gap = abs(b - 0.699)
        if gap <= 0.070:
            sentence = "PASS"
        elif gap > 0.140:
            sentence = "FAIL"
        else:
            sentence = "INCONCLUSIVE"
        print("DOOR", sentence, gap)
print("ZERO", "PASS" if forbidden == 0 else "FAIL")
