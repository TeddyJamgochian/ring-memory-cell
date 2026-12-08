# Ternary decoder for the fault letter. Seed 20261140 is opened only by train.
import math
import sys
from pathlib import Path

import numpy as np

D = 64
HEADS = 4
HD = D // HEADS
MLP = 256
VOCAB = 16
N_IN = 8
EPS = 1e-5
CKPT = Path(r"C:\Users\Georg\wren-local\lab\c10_fault_checkpoint.npz")


def quantize(W):
    scale = float(np.mean(np.abs(W)))
    if scale < 1e-12:
        scale = 1e-12
    ternary = np.clip(np.rint(W / scale), -1.0, 1.0)
    return scale * ternary, scale, ternary


def softmax(x, axis=-1):
    z = x - np.max(x, axis=axis, keepdims=True)
    e = np.exp(z)
    return e / np.sum(e, axis=axis, keepdims=True)


def ln_fwd(x, g, b):
    mu = np.mean(x, axis=-1, keepdims=True)
    var = np.mean((x - mu) ** 2, axis=-1, keepdims=True)
    inv = 1.0 / np.sqrt(var + EPS)
    xhat = (x - mu) * inv
    y = g * xhat + b
    return y, (xhat, inv, g, x, mu)


def ln_bwd(dy, cache):
    xhat, inv, g, x, mu = cache
    n = x.shape[-1]
    dxhat = dy * g
    dvar = np.sum(dxhat * (x - mu) * (-0.5) * inv ** 3, axis=-1, keepdims=True)
    dmu = np.sum(dxhat * (-inv), axis=-1, keepdims=True) + dvar * np.mean(-2.0 * (x - mu), axis=-1, keepdims=True)
    dx = dxhat * inv + dvar * 2.0 * (x - mu) / n + dmu / n
    dg = np.sum(dy * xhat, axis=tuple(range(dy.ndim - 1)))
    db = np.sum(dy, axis=tuple(range(dy.ndim - 1)))
    return dx, dg, db


def split_heads(t):
    b, s, _ = t.shape
    return t.reshape(b, s, HEADS, HD).transpose(0, 2, 1, 3)


def merge_heads(t):
    b, h, s, hd = t.shape
    return t.transpose(0, 2, 1, 3).reshape(b, s, h * hd)


def init_params(rng):
    def m(shape):
        return rng.normal(0.0, 0.02, size=shape)

    layers = []
    for _ in range(2):
        layers.append({
            "g1": np.ones(D), "b1": np.zeros(D),
            "Wq": m((D, D)), "Wk": m((D, D)), "Wv": m((D, D)), "Wo": m((D, D)),
            "g2": np.ones(D), "b2": np.zeros(D),
            "W1": m((D, MLP)), "W2": m((MLP, D)),
        })
    return {
        "E": m((VOCAB, D)),
        "P": m((16, D)),
        "gf": np.ones(D),
        "bf": np.zeros(D),
        "layers": layers,
    }


def apply_w(W, use_quant):
    if not use_quant:
        return W, 1.0, W
    return quantize(W)


def forward(tokens, params, use_quant):
    b, s = tokens.shape
    x = params["E"][tokens] + params["P"][:s]
    caches = []
    for layer in params["layers"]:
        h, c1 = ln_fwd(x, layer["g1"], layer["b1"])
        Wq, sq, tq = apply_w(layer["Wq"], use_quant)
        Wk, sk, tk = apply_w(layer["Wk"], use_quant)
        Wv, sv, tv = apply_w(layer["Wv"], use_quant)
        Wo, so, to = apply_w(layer["Wo"], use_quant)
        Q = split_heads(h @ Wq)
        K = split_heads(h @ Wk)
        V = split_heads(h @ Wv)
        scores = Q @ np.swapaxes(K, -1, -2) / math.sqrt(HD)
        causal = np.triu(np.ones((s, s), dtype=bool), k=1)
        scores = np.where(causal, -1e9, scores)
        probs = softmax(scores, axis=-1)
        ctx = merge_heads(probs @ V)
        attn = ctx @ Wo
        x1 = x + attn
        h2, c2 = ln_fwd(x1, layer["g2"], layer["b2"])
        W1, s1, t1 = apply_w(layer["W1"], use_quant)
        hidden = h2 @ W1
        relu_mask = hidden > 0
        hidden_a = hidden * relu_mask
        W2, s2, t2 = apply_w(layer["W2"], use_quant)
        mlp = hidden_a @ W2
        x2 = x1 + mlp
        caches.append({
            "x": x, "h": h, "c1": c1, "Wq": Wq, "Wk": Wk, "Wv": Wv, "Wo": Wo,
            "Q": Q, "K": K, "V": V, "probs": probs, "ctx": ctx,
            "x1": x1, "h2": h2, "c2": c2, "W1": W1, "W2": W2,
            "relu_mask": relu_mask, "hidden_a": hidden_a,
        })
        x = x2
    h, cf = ln_fwd(x, params["gf"], params["bf"])
    logits = h @ params["E"].T
    caches.append({"h": h, "cf": cf, "x": x})
    return logits, caches


def loss_and_grad(tokens, labels, params, use_quant):
    logits, caches = forward(tokens, params, use_quant)
    b = tokens.shape[0]
    picked = logits[:, 7:15, :]
    logp = picked - np.max(picked, axis=-1, keepdims=True)
    logp = logp - np.log(np.sum(np.exp(logp), axis=-1, keepdims=True))
    oh = np.eye(VOCAB)[labels]
    npos = labels.size
    loss = float(-np.sum(oh * logp) / npos)
    dlogits = np.zeros_like(logits)
    dlogits[:, 7:15, :] = (np.exp(logp) - oh) / npos
    grads = {k: np.zeros_like(v) for k, v in params.items() if k != "layers"}
    grads["layers"] = []
    final = caches[-1]
    dh, dgf, dbf = ln_bwd(dlogits @ params["E"], final["cf"])
    grads["gf"] += dgf
    grads["bf"] += dbf
    grads["E"] += dlogits.reshape(-1, VOCAB).T @ final["h"].reshape(-1, D)
    dx = dh
    for li in range(1, -1, -1):
        layer = params["layers"][li]
        c = caches[li]
        dmlp = dx
        dhidden_a = dmlp @ c["W2"].T
        dW2 = c["hidden_a"].reshape(-1, MLP).T @ dmlp.reshape(-1, D)
        dhidden = dhidden_a * c["relu_mask"]
        dh2 = dhidden @ c["W1"].T
        dW1 = c["h2"].reshape(-1, D).T @ dhidden.reshape(-1, MLP)
        dx1_ln, dg2, db2 = ln_bwd(dh2, c["c2"])
        dx1 = dx + dx1_ln
        dattn = dx1
        dctx = dattn @ c["Wo"].T
        dWo = c["ctx"].reshape(-1, D).T @ dattn.reshape(-1, D)
        dctx_h = split_heads(dctx)
        V = c["V"]
        probs = c["probs"]
        dV = np.swapaxes(probs, -1, -2) @ dctx_h
        dprobs = dctx_h @ np.swapaxes(V, -1, -2)
        dscores = probs * (dprobs - np.sum(dprobs * probs, axis=-1, keepdims=True))
        scale = 1.0 / math.sqrt(HD)
        dQ = dscores @ c["K"] * scale
        dK = np.swapaxes(dscores, -1, -2) @ c["Q"] * scale
        dQ = merge_heads(dQ)
        dK = merge_heads(dK)
        dV = merge_heads(dV)
        h = c["h"]
        dWq = h.reshape(-1, D).T @ dQ.reshape(-1, D)
        dWk = h.reshape(-1, D).T @ dK.reshape(-1, D)
        dWv = h.reshape(-1, D).T @ dV.reshape(-1, D)
        dh = dQ @ c["Wq"].T + dK @ c["Wk"].T + dV @ c["Wv"].T
        dx_ln, dg1, db1 = ln_bwd(dh, c["c1"])
        dx = dx1 + dx_ln
        # embedding and position from the residual stream at layer 0 only, accumulated below
        grads["layers"].append({
            "g1": dg1, "b1": db1, "Wq": dWq, "Wk": dWk, "Wv": dWv, "Wo": dWo,
            "g2": dg2, "b2": db2, "W1": dW1, "W2": dW2,
        })
        c["dx_out"] = dx
    grads["layers"].reverse()
    # dx at the input of layer 0 is the current dx
    dx0 = dx
    for pos in range(tokens.shape[1]):
        np.add.at(grads["E"], tokens[:, pos], dx0[:, pos])
        grads["P"][pos] += np.sum(dx0[:, pos], axis=0)
    return loss, grads


def sgd_step(params, grads, mom, vel, step, lr):
    b1, b2, eps = 0.9, 0.999, 1e-8

    def apply(p, g, m, v):
        m[:] = b1 * m + (1 - b1) * g
        v[:] = b2 * v + (1 - b2) * (g * g)
        mh = m / (1 - b1 ** step)
        vh = v / (1 - b2 ** step)
        p -= lr * mh / (np.sqrt(vh) + eps)

    for key in ("E", "P", "gf", "bf"):
        apply(params[key], grads[key], mom[key], vel[key])
    for layer, gl, ml, vl in zip(params["layers"], grads["layers"], mom["layers"], vel["layers"]):
        for key in layer:
            apply(layer[key], gl[key], ml[key], vl[key])


def zero_like_params(params):
    out = {k: np.zeros_like(v) for k, v in params.items() if k != "layers"}
    out["layers"] = [{k: np.zeros_like(v) for k, v in layer.items()} for layer in params["layers"]]
    return out


def batch(rng, n):
    tokens_in = rng.integers(0, VOCAB, size=(n, N_IN))
    labels = np.sort(tokens_in, axis=1)
    prefix = np.concatenate([tokens_in, labels[:, :-1]], axis=1)
    return prefix, labels


def check():
    rng = np.random.default_rng(0)
    params = init_params(rng)
    tokens, labels = batch(rng, 4)
    loss, grads = loss_and_grad(tokens, labels, params, use_quant=False)
    eps = 1e-5
    W = params["layers"][0]["Wq"]
    g = grads["layers"][0]["Wq"]
    i, j = 3, 5
    old = W[i, j]
    W[i, j] = old + eps
    lp, _ = loss_and_grad(tokens, labels, params, use_quant=False)
    W[i, j] = old - eps
    lm, _ = loss_and_grad(tokens, labels, params, use_quant=False)
    W[i, j] = old
    fd = (lp - lm) / (2 * eps)
    print("GRAD", float(g[i, j]), fd, abs(float(g[i, j]) - fd))
    if abs(float(g[i, j]) - fd) > 1e-6:
        raise SystemExit("grad")
    print("CHECK", loss)


def train():
    if CKPT.exists():
        raise SystemExit("checkpoint exists")
    ss = np.random.SeedSequence(20261140)
    train_rng = np.random.default_rng(ss.spawn(1)[0])
    test_rng = np.random.default_rng(ss.spawn(1)[0])
    init_rng = np.random.default_rng(ss.spawn(1)[0])
    params = init_params(init_rng)
    test_in = test_rng.integers(0, VOCAB, size=(10000, N_IN))
    test_y = np.sort(test_in, axis=1)
    mom = zero_like_params(params)
    vel = zero_like_params(params)
    lr = 3e-3
    best = 0.0
    for step in range(1, 4001):
        tokens, labels = batch(train_rng, 64)
        loss, grads = loss_and_grad(tokens, labels, params, use_quant=True)
        sgd_step(params, grads, mom, vel, step, lr)
        if step % 200 == 0:
            acc = accuracy(params, test_in[:512], test_y[:512])
            best = max(best, acc)
            print(f"STEP {step} loss {loss:.4f} acc {acc:.4f}", flush=True)
            if acc >= 0.97:
                break
    acc = accuracy(params, test_in, test_y)
    print("CLEAN", acc)
    ternary = {}
    scales = {}
    for li, layer in enumerate(params["layers"]):
        for key in ("Wq", "Wk", "Wv", "Wo", "W1", "W2"):
            Wq, scale, t = quantize(layer[key])
            ternary[f"L{li}_{key}"] = t.astype(np.int8)
            scales[f"L{li}_{key}"] = np.float64(scale)
    CKPT.parent.mkdir(parents=True, exist_ok=True)
    np.savez(
        CKPT,
        E=params["E"], P=params["P"], gf=params["gf"], bf=params["bf"],
        test_in=test_in, test_y=test_y, clean=np.float64(acc),
        **ternary, **{f"scale_{k}": v for k, v in scales.items()},
        **{f"full_L{li}_{key}": layer[key] for li, layer in enumerate(params["layers"]) for key in layer if key.startswith("W")},
        **{f"g{li}{which}": layer[f"g{which}"] for li, layer in enumerate(params["layers"]) for which in (1, 2)},
        **{f"b{li}{which}": layer[f"b{which}"] for li, layer in enumerate(params["layers"]) for which in (1, 2)},
    )
    print("CKPT", CKPT, CKPT.stat().st_size)


def accuracy(params, inputs, labels):
    correct = 0
    bs = 64
    for start in range(0, len(inputs), bs):
        chunk = inputs[start:start + bs]
        seq = chunk.copy()
        outs = []
        for _ in range(N_IN):
            logits, _ = forward(seq, params, use_quant=True)
            nxt = np.argmax(logits[:, -1, :], axis=-1)
            outs.append(nxt)
            seq = np.concatenate([seq, nxt[:, None]], axis=1)
        pred = np.stack(outs, axis=1)
        correct += int(np.all(pred == labels[start:start + bs], axis=1).sum())
    return correct / len(inputs)


if __name__ == "__main__":
    if sys.argv[1] == "check":
        check()
    elif sys.argv[1] == "train":
        train()
    else:
        raise SystemExit("mode")
