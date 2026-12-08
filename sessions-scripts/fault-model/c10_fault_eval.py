# Fault-letter evaluation. Seed 20261142 opens only in run mode, after the letter hash.
import hashlib
import math
import sys
import time
from pathlib import Path

import numpy as np

import c10_fault_train as ft

LETTER = Path(r"C:\Users\Georg\wren-local\2026-10-18-fault-model-letter.md")
EXPECT = "bd398cd93b8c480588313595096074de2e8f8b718de01a38b6fba8ec30a881e9"
CKPT = Path(r"C:\Users\Georg\wren-local\lab\c10_fault_checkpoint.npz")
OUT = Path(r"C:\Users\Georg\wren-local\lab\c10_fault_draws.npz")
KEYS = ("Wq", "Wk", "Wv", "Wo", "W1", "W2")
HORIZONS = (0.01, 0.03, 0.1, 0.3)
S = 0.20108807208020057
Q_SCORED = 38 / 553
Q_END = 60 / 3318
Q_ZERO = 0.0
BATCH = 256


def sha256(path):
    data = path.read_bytes()
    if data.count(b"\r"):
        raise SystemExit(f"CR {path}")
    return hashlib.sha256(data).hexdigest()


def load():
    z = np.load(CKPT)
    pieces = []
    scales = []
    shapes = []
    for li in range(2):
        for key in KEYS:
            ternary = np.asarray(z[f"L{li}_{key}"], dtype=np.int8)
            full = np.asarray(z[f"full_L{li}_{key}"], dtype=np.float64)
            _w, scale, t = ft.quantize(full)
            if not np.array_equal(t.astype(np.int8), ternary):
                raise SystemExit(f"ternary mismatch L{li}_{key}")
            if abs(float(z[f"scale_L{li}_{key}"]) - scale) > 1e-12:
                raise SystemExit(f"scale mismatch L{li}_{key}")
            pieces.append(ternary.ravel())
            scales.append(np.full(ternary.size, scale, dtype=np.float64))
            shapes.append((li, key, ternary.shape))
    w0 = np.concatenate(pieces)
    scale_vec = np.concatenate(scales)
    return z, w0, scale_vec, shapes


def clean_params(z):
    layers = []
    for li in range(2):
        layer = {
            "g1": np.asarray(z[f"g{li}1"], dtype=np.float64),
            "b1": np.asarray(z[f"b{li}1"], dtype=np.float64),
            "g2": np.asarray(z[f"g{li}2"], dtype=np.float64),
            "b2": np.asarray(z[f"b{li}2"], dtype=np.float64),
        }
        for key in KEYS:
            layer[key] = np.asarray(z[f"full_L{li}_{key}"], dtype=np.float64)
        layers.append(layer)
    return {
        "E": np.asarray(z["E"], dtype=np.float64),
        "P": np.asarray(z["P"], dtype=np.float64),
        "gf": np.asarray(z["gf"], dtype=np.float64),
        "bf": np.asarray(z["bf"], dtype=np.float64),
        "layers": layers,
    }


def fault_params(z, w0, scale_vec, shapes, ternary):
    layers = []
    current = None
    current_li = None
    offset = 0
    for li, key, shape in shapes:
        if li != current_li:
            current = {
                "g1": np.asarray(z[f"g{li}1"], dtype=np.float32),
                "b1": np.asarray(z[f"b{li}1"], dtype=np.float32),
                "g2": np.asarray(z[f"g{li}2"], dtype=np.float32),
                "b2": np.asarray(z[f"b{li}2"], dtype=np.float32),
            }
            layers.append(current)
            current_li = li
        n = int(np.prod(shape))
        block = ternary[offset:offset + n].astype(np.float32).reshape(shape)
        current[key] = block * np.float32(scale_vec[offset])
        offset += n
    return {
        "E": np.asarray(z["E"], dtype=np.float32),
        "P": np.asarray(z["P"], dtype=np.float32),
        "gf": np.asarray(z["gf"], dtype=np.float32),
        "bf": np.asarray(z["bf"], dtype=np.float32),
        "layers": layers,
    }


def accuracy(params, inputs, labels, use_quant):
    correct = 0
    for start in range(0, len(inputs), BATCH):
        chunk = inputs[start:start + BATCH]
        seq = chunk.copy()
        outs = []
        for _ in range(ft.N_IN):
            logits, _ = ft.forward(seq, params, use_quant)
            nxt = np.argmax(logits[:, -1, :], axis=-1)
            outs.append(nxt)
            seq = np.concatenate([seq, nxt[:, None]], axis=1)
        pred = np.stack(outs, axis=1)
        correct += int(np.all(pred == labels[start:start + BATCH], axis=1).sum())
    return correct / len(inputs)


def requantize(analog):
    out = np.zeros(analog.shape, dtype=np.int8)
    out[analog > 0.5] = 1
    out[analog < -0.5] = -1
    return out


def w_final(w0, rng, q, tau):
    # One exponential time-to-absorption per weight. Designed zeros stay 0.
    # P(absorbed by tau) = 1 - exp(-(1-q)*tau), the snapshot of option (b).
    rate = 1.0 - q
    u = rng.random(w0.shape[0])
    u = np.clip(u, 1e-12, 1.0 - 1e-12)
    t_perm = -np.log(u) / rate
    final = w0.copy()
    final[(w0 != 0) & (t_perm < tau)] = 0
    return final


def transitions(w0, final):
    zero_left = int(((w0 == 0) & (final != 0)).sum())
    opposite = int(((w0 != 0) & (final == -w0)).sum())
    to0 = int(((w0 != 0) & (final == 0)).sum())
    stay = int((final == w0).sum())
    return stay, to0, opposite, zero_left


def a_split(w0, final):
    to0 = int(((w0 != 0) & (final == 0)).sum())
    flip = int(((w0 != 0) & (final == -w0)).sum())
    zero_to = int(((w0 == 0) & (final != 0)).sum())
    return to0, zero_to, flip


def betacf(a, b, x):
    max_iter = 200
    tiny = 1e-30
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < tiny:
        d = tiny
    d = 1.0 / d
    h = d
    for m in range(1, max_iter + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-12:
            break
    return h


def betai(a, b, x):
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    ln_beta = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    front = math.exp(a * math.log(x) + b * math.log(1.0 - x) - ln_beta)
    if x < (a + 1.0) / (a + b + 2.0):
        return front * betacf(a, b, x) / a
    return 1.0 - front * betacf(b, a, 1.0 - x) / b


def t_ppf(p, df):
    # Upper tail: P(T > t_ppf) = 1 - p, via the regularized beta relation.
    target = 2.0 * (1.0 - p)
    lo, hi = 0.0, 1.0
    while betai(0.5 * df, 0.5, df / (df + hi * hi)) > target:
        hi *= 2.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        tail = betai(0.5 * df, 0.5, df / (df + mid * mid))
        if tail > target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def paired_ci(diff):
    n = diff.size
    mean = float(diff.mean())
    sd = float(diff.std(ddof=1))
    tcrit = t_ppf(0.975, n - 1)
    half = tcrit * sd / math.sqrt(n)
    return mean, mean - half, mean + half, tcrit, sd


def check():
    tcrit = t_ppf(0.975, 49)
    print("TCRIT", tcrit)
    if abs(tcrit - 2.009575237) > 1e-6:
        raise SystemExit("t crit")
    z, w0, scale_vec, shapes = load()
    print("N", w0.size, "NZ", int((w0 != 0).sum()), "CLEAN_FILE", float(z["clean"]))
    params = clean_params(z)
    t0 = time.perf_counter()
    acc = accuracy(params, z["test_in"], z["test_y"], True)
    print("CLEAN", acc, "sec", round(time.perf_counter() - t0, 3))
    rng = np.random.default_rng(0)
    final = w_final(w0, rng, Q_SCORED, 0.1)
    stay, to0, opposite, zero_left = transitions(w0, final)
    print("DUMMY", stay, to0, opposite, zero_left)
    t1 = time.perf_counter()
    faulted = fault_params(z, w0, scale_vec, shapes, final)
    acc_f = accuracy(faulted, z["test_in"], z["test_y"], False)
    print("DUMMY_ACC", acc_f, "sec", round(time.perf_counter() - t1, 3))


def predict(params, inputs, use_quant):
    outs_all = []
    for start in range(0, len(inputs), BATCH):
        seq = inputs[start:start + BATCH].copy()
        outs = []
        for _ in range(ft.N_IN):
            logits, _ = ft.forward(seq, params, use_quant)
            nxt = np.argmax(logits[:, -1, :], axis=-1)
            outs.append(np.asarray(nxt, dtype=np.int64))
            seq = np.concatenate([seq, nxt[:, None]], axis=1)
        outs_all.append(np.stack(outs, axis=1))
    return np.concatenate(outs_all, axis=0)


_WORKER = {}


def _worker_init(w0, scale_vec, shapes, test_in, test_y, arrays):
    import os
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["OMP_NUM_THREADS"] = "1"
    _WORKER["w0"] = w0
    _WORKER["scale_vec"] = scale_vec
    _WORKER["shapes"] = shapes
    _WORKER["test_in"] = test_in
    _WORKER["test_y"] = test_y
    _WORKER["z"] = arrays


def _worker_acc(ternary):
    params = fault_params(
        _WORKER["z"], _WORKER["w0"], _WORKER["scale_vec"], _WORKER["shapes"], ternary
    )
    return accuracy(params, _WORKER["test_in"], _WORKER["test_y"], False)


def run():
    if sha256(LETTER) != EXPECT:
        raise SystemExit("letter hash")
    if OUT.exists():
        raise SystemExit("draws exist")
    z, w0, scale_vec, shapes = load()
    test_in = np.asarray(z["test_in"])
    test_y = np.asarray(z["test_y"])
    base64 = clean_params(z)
    pred64 = predict(base64, test_in, True)
    pred32 = predict(fault_params(z, w0, scale_vec, shapes, w0), test_in, False)
    clean = float(np.all(pred32 == test_y, axis=1).mean())
    print("CLEAN", clean, "MATCH64", bool(np.array_equal(pred64, pred32)), flush=True)
    if abs(clean - 0.9883) > 1e-12 or not np.array_equal(pred64, pred32):
        raise SystemExit("clean accuracy")
    n_h = len(HORIZONS)
    acc_w = np.zeros((3, n_h, 50), dtype=np.float64)
    acc_a = np.zeros((n_h, 50), dtype=np.float64)
    w_stay = np.zeros((3, n_h, 50), dtype=np.int64)
    w_to0 = np.zeros((3, n_h, 50), dtype=np.int64)
    w_opp = np.zeros((3, n_h, 50), dtype=np.int64)
    w_zero = np.zeros((3, n_h, 50), dtype=np.int64)
    a_to0 = np.zeros((n_h, 50), dtype=np.int64)
    a_zero = np.zeros((n_h, 50), dtype=np.int64)
    a_flip = np.zeros((n_h, 50), dtype=np.int64)
    q_values = (Q_SCORED, Q_END, Q_ZERO)
    void = False
    jobs = []
    for k in range(50):
        parent = np.random.SeedSequence(20261142 + k)
        w_ss, a_ss = parent.spawn(2)
        w_rng = np.random.default_rng(w_ss)
        a_rng = np.random.default_rng(a_ss)
        # Child 0 is law W. One absorption time per q, reused across horizons.
        times = []
        for q in q_values:
            rate = 1.0 - q
            u = np.clip(w_rng.random(w0.size), 1e-12, 1.0 - 1e-12)
            times.append(-np.log(u) / rate)
        nu = a_rng.normal(0.05, 0.02, size=w0.size)
        for hi, tau in enumerate(HORIZONS):
            for qi, t_perm in enumerate(times):
                final = w0.copy()
                final[(w0 != 0) & (t_perm < tau)] = 0
                stay, to0, opposite, zero_left = transitions(w0, final)
                w_stay[qi, hi, k] = stay
                w_to0[qi, hi, k] = to0
                w_opp[qi, hi, k] = opposite
                w_zero[qi, hi, k] = zero_left
                if opposite or zero_left:
                    void = True
                    print("VOID", qi, hi, k, opposite, zero_left, flush=True)
                jobs.append((("W", qi, hi, k), final))
            margin = (1.0 + tau / 0.001) ** (-nu)
            eta = a_rng.normal(0.0, S, size=w0.size)
            analog = w0.astype(np.float64) * margin + eta
            final_a = requantize(analog)
            to0, zero_to, flip = a_split(w0, final_a)
            a_to0[hi, k] = to0
            a_zero[hi, k] = zero_to
            a_flip[hi, k] = flip
            jobs.append((("A", 0, hi, k), final_a))
    arrays = {
        "E": np.asarray(z["E"]),
        "P": np.asarray(z["P"]),
        "gf": np.asarray(z["gf"]),
        "bf": np.asarray(z["bf"]),
    }
    for li in range(2):
        for which in (1, 2):
            arrays[f"g{li}{which}"] = np.asarray(z[f"g{li}{which}"])
            arrays[f"b{li}{which}"] = np.asarray(z[f"b{li}{which}"])
    import os
    from concurrent.futures import ProcessPoolExecutor
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["OMP_NUM_THREADS"] = "1"
    workers = max(1, (os.cpu_count() or 2) - 1)
    print("JOBS", len(jobs), "WORKERS", workers, flush=True)
    t0 = time.perf_counter()
    done = 0
    with ProcessPoolExecutor(
        max_workers=workers,
        initializer=_worker_init,
        initargs=(w0, scale_vec, shapes, test_in, test_y, arrays),
    ) as pool:
        futures = []
        for key, ternary in jobs:
            futures.append((key, pool.submit(_worker_acc, ternary)))
        for key, fut in futures:
            acc = fut.result()
            kind, qi, hi, k = key
            if kind == "W":
                acc_w[qi, hi, k] = acc
            else:
                acc_a[hi, k] = acc
            done += 1
            if done % 16 == 0:
                print("DONE", done, "sec", round(time.perf_counter() - t0, 1), flush=True)
    scored = acc_w[0, 2] - acc_a[2]
    mean, lo, hi, tcrit, sd = paired_ci(scored * 100.0)
    if void:
        verdict = "VOID"
    elif lo > 2.0:
        verdict = "PASS"
    elif hi < -2.0:
        verdict = "FAIL"
    else:
        verdict = "INCONCLUSIVE"
    print("DELTA_POINTS", mean, lo, hi, "SD", sd, "TCRIT", tcrit, verdict, flush=True)
    for hi, tau in enumerate(HORIZONS):
        print(
            "CURVE",
            tau,
            float(acc_w[0, hi].mean()),
            float(acc_a[hi].mean()),
            int(a_to0[hi].sum()),
            int(a_zero[hi].sum()),
            int(a_flip[hi].sum()),
            flush=True,
        )
    for qi, name in enumerate(("Q38", "Q60", "Q0")):
        d = acc_w[qi, 2] - acc_a[2]
        m, a, b, _t, _s = paired_ci(d * 100.0)
        print("ARM", name, m, a, b, float(acc_w[qi, 2].mean()), flush=True)
    np.savez(
        OUT,
        acc_w=acc_w,
        acc_a=acc_a,
        w_stay=w_stay,
        w_to0=w_to0,
        w_opp=w_opp,
        w_zero=w_zero,
        a_to0=a_to0,
        a_zero=a_zero,
        a_flip=a_flip,
        horizons=np.array(HORIZONS),
        seed0=np.int64(20261142),
        verdict=np.array(verdict),
    )
    print("SAVED", OUT, OUT.stat().st_size, flush=True)
    if void:
        raise SystemExit("void")


if __name__ == "__main__":
    if sys.argv[1] == "check":
        check()
    elif sys.argv[1] == "run":
        run()
    else:
        raise SystemExit("mode")
