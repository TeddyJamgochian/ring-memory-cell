"""run_P3_tau.py -- PREDICTION_P3_tau.md

New code, listed in this header:
- continuation: twelve parking steps, each one starting from the rest the step before it ended on
- classes: P3 survival, and the landing classes X0, S(X0), Ground, Other, Unclassified
- draws: disorder:0 through disorder:49, v2's D-arm spreads, this letter's seeds

Run machinery, not physics: os, sys, subprocess, datetime, time.
Imports: numpy, hashlib, math, and SHAPE_LIB after its file hash is checked.
SHAPE_LIB_CHECK.py is run unmodified. It reads PLAIN_FFXY_PROBE.py. This script does not import that probe.
grad and crossings are taken inside relax. hess is taken inside index_zero.
The library search is not called.
"""
import datetime
import hashlib
import math
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LETTER = "PREDICTION_P3_tau.md"
EXPECT_LETTER = "5b206343263db1347e3ad46ee04504119ae1447ed3df563bca897be30869d354"
FILES = {
    "drawing_card_v2.py": "9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332",
    "SHAPE_LIB.py": "1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75",
    "SHAPE_LIB_CHECK.py": "235ecc0db8aba480ac6c500000f7e61030c305d81f35c1c182bd7e394a342d77",
    "PREDICTION_restore_noise.md": "52da555514e5e921badf15f410d1590edf6701213f46d50ad0f4dfc935afa755",
    "PREDICTION_uniform_array_v2.md": "78664457f955f135ef5a697a37b519ee2f8b8457e18380658d4df59bb7644bc9",
    "P3_TAU_DESK_CHECK.out": "dccb498c1ac5abf6dfdcee0593154922fda5cb0abc7129ac05c974d2f1400c9f",
    "PLAIN_FFXY_PROBE.py": "f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a",
    "GROUND_chiralA_H05.npy": "5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e",
    "PARKED_2x2.npy": "2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857",
    "PARKED_3x2_t060.npy": "6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d",
}
BUFFERS = {
    "GROUND_chiralA_H05.npy": "0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a",
    "PARKED_2x2.npy": "7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025",
    "PARKED_3x2_t060.npy": "624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c",
}
WS = [1, 0.5, 0.3, 0.2, 0.15, 0.1, 0.07, 0.05, 0.03, 0.02, 0.01, 0]
P3SET = [8, 9, 10, 140, 141, 142]
X0SET = [9, 10, 141, 142]
SX0SET = [8, 9, 140, 141]
METHOD_E = {
    "1": -199.673205267194,
    "0.5": -199.702310040492,
    "0.3": -199.725191961122,
    "0.2": -199.746208262958,
    "0.15": -203.646752981725,
}
CARD_E = {
    "ground": (-203.646752981719, []),
    "X0": (-200.455783854094, X0SET),
    "P3": (-199.673205267194, P3SET),
}
CLEAN_E = {
    "ground": (-1138.056800749073, []),
    "X0": (-1133.989965055457, X0SET),
}
TAUS = ["0.80", "0.85", "0.90", "0.97", "0.99"]
TAU_ORDER = ["0.80", "0.85", "0.90", "0.94", "0.97", "0.99"]
TOL = 1e-9

T0 = time.time()
SESS = None
HASH = None
L = None
WIRE = {}
STATE = {
    "stop": None,
    "clean": None,
    "single": None,
    "taus": {},
    "draws": [],
    "replay": None,
    "draw_replay": None,
    "xi0": None,
    "eta0": None,
    "clips": None,
    "library": None,
    "verdict": None,
    "priors": [],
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


def fmt_w(w):
    return format(float(w), "g")


def fmt_E(E):
    if E is None:
        return "-"
    return "%.12f" % E


def fmt_l1(l1):
    if l1 is None or (isinstance(l1, float) and math.isnan(l1)):
        return "-"
    return "%.12f" % l1


def fmt_set(s):
    if s is None:
        return "-"
    return "[" + ", ".join(str(int(x)) for x in s) + "]"


def fmt_lab(lab):
    if lab is None:
        return "-"
    return L.fmt(L.as_dict(lab))


def nclip(x, lo, hi):
    return int(np.count_nonzero((x < lo) | (x > hi)))


def classify(q, lab, capped, S):
    if capped or q is None:
        return {"class": "Unclassified", "survive": False, "E": None, "set": None,
                "index": None, "zero": None, "l1": None, "lab": None, "reason": "cap"}
    s = L.dset(q)
    i, z, ev = L.index_zero(q, S)
    E = float(L.energy(q, L.A0, S))
    above = ev[ev > TOL]
    l1 = float(above[0]) if above.size else float("nan")
    bare = not bool(np.any(lab))
    survive = s == P3SET and i == 0 and z == 1 and bare
    if s == P3SET and i == 0 and z == 1 and not bare:
        name, reason = "Unclassified", "P3 set with labels"
    elif i >= 1 or z >= 2:
        name, reason = "Unclassified", "index %d zero %d" % (i, z)
    elif survive:
        name, reason = "P3", ""
    elif s == X0SET and i == 0 and z == 1:
        name, reason = "X0", ""
    elif s == SX0SET and i == 0 and z == 1:
        name, reason = "S(X0)", ""
    elif s == [] and i == 0 and z == 1:
        name, reason = "Ground", ""
    elif i == 0 and z == 1:
        name, reason = "Other", ""
    else:
        name, reason = "Unclassified", "index %d zero %d" % (i, z)
    return {"class": name, "survive": survive, "E": E, "set": list(s), "index": i,
            "zero": z, "l1": l1, "lab": np.array(lab, copy=True), "reason": reason, "q": q.copy()}


def step_line(tag, w, rec):
    extra = (" " + rec["reason"]) if rec["reason"] else ""
    return "STEP %s w %s E %s set %s index %s zero %s lambda1 %s labels %s class %s%s" % (
        tag, fmt_w(w), fmt_E(rec["E"]), fmt_set(rec["set"]),
        "-" if rec["index"] is None else rec["index"],
        "-" if rec["zero"] is None else rec["zero"],
        fmt_l1(rec["l1"]), fmt_lab(rec["lab"]), rec["class"], extra)


def one_relax(ph, S):
    try:
        q, lab, _n = L.relax(ph, L.A0, S)
        return classify(q, lab, False, S)
    except RuntimeError as ex:
        if "relax cap" not in str(ex):
            raise
        return classify(None, None, True, S)


def setting_at(name, J, w, tau):
    ww = np.full(L.NB, float(w))
    if tau is None:
        return L.Setting(name, J=J, w=ww)
    return L.Setting(name, J=J, w=ww, tau=tau)


def continuation(tag, J, tau, ph0):
    ph = np.array(ph0, copy=True)
    steps = []
    for w in WS:
        S = setting_at("%s w=%s" % (tag, fmt_w(w)), J, w, tau)
        rec = one_relax(ph, S)
        rec["w"] = float(w)
        steps.append(rec)
        emit(step_line(tag, w, rec))
        if not rec["survive"]:
            break
        ph = rec["q"]
    emit("CONT END %s" % tag)
    return steps


def to_zero(steps):
    last = steps[-1]
    return bool(last["survive"] and last["w"] == 0 and len(steps) == len(WS))


def last_kept(steps):
    kept = [s["w"] for s in steps if s["survive"]]
    return kept[-1] if kept else None


def end_class(steps):
    if to_zero(steps):
        return "P3"
    return steps[-1]["class"]


def buf_hash(q):
    return hashlib.sha256(np.ascontiguousarray(q).tobytes()).hexdigest()


def same_step(a, b):
    if a["E"] != b["E"] or a["set"] != b["set"]:
        return False
    if a["lab"] is None or b["lab"] is None:
        return a["lab"] is None and b["lab"] is None
    return bool(np.array_equal(a["lab"], b["lab"]))


def build_draw(k):
    gen = np.random.default_rng(seed_of("disorder:%d" % k))
    xi = gen.standard_normal(L.NB)
    eta = gen.standard_normal(L.NB)
    j_raw = 1.0 + 0.05 * xi
    t_raw = 0.94 + 0.03 * eta
    c = nclip(j_raw, 0.5, 1.5) + nclip(t_raw, 0.80, 0.99)
    J = np.clip(j_raw, 0.5, 1.5)
    tau = np.clip(t_raw, 0.80, 0.99)
    return J, tau, xi, eta, c


def wire_text(J, tau):
    parts = []
    for name in ("H(8,0)", "H(9,0)", "H(10,0)"):
        b = WIRE[name]
        parts.append("%s J %.17g tau %.17g" % (name, float(J[b]), float(tau[b])))
    return " ".join(parts)


def loss_line(tag, steps):
    if to_zero(steps):
        return "%s kept through w 0" % tag
    last = steps[-1]
    kept = last_kept(steps)
    kept_s = "-" if kept is None else fmt_w(kept)
    return "%s lost at w %s last kept %s class %s E %s set %s labels %s" % (
        tag, fmt_w(last["w"]), kept_s, last["class"], fmt_E(last["E"]),
        fmt_set(last["set"]), fmt_lab(last["lab"]))


def write_outcome(stamp):
    lines = []
    add = lines.append
    add("PREDICTION_P3_tau.md")
    add("SEAL %s" % HASH)
    script_raw = open(os.path.join(HERE, "run_P3_tau.py"), "rb").read()
    add("SCRIPT %s bytes %d CR %d LF %d" % (
        hashlib.sha256(script_raw).hexdigest(), len(script_raw),
        script_raw.count(b"\r"), script_raw.count(b"\n")))
    add("LIBRARY %s" % FILES["SHAPE_LIB.py"])
    add("LIBRARY CHECK %s" % STATE["library"])
    add("Python %s" % sys.version.split()[0])
    add("NumPy %s" % np.__version__)
    add("WALL %.3f s" % (time.time() - T0))
    if STATE["xi0"] is not None:
        add("seed disorder:0 %d" % seed_of("disorder:0"))
        add("seed disorder:49 %d" % seed_of("disorder:49"))
        add("XI0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["xi0"]))
        add("ETA0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["eta0"]))
        add("CLIP %d" % STATE["clips"])
    if STATE["stop"]:
        add("STOP %s" % STATE["stop"])
    clean = STATE["clean"]
    if clean is not None:
        add("CLEAN")
        for rec in clean:
            add(step_line("clean-0.94", rec["w"], rec))
        add(loss_line("clean-0.94", clean))
        add("END CLASS %s" % end_class(clean))
    single = STATE["single"]
    if single is not None:
        add("SINGLE class %s E %s set %s index %s zero %s lambda1 %s labels %s" % (
            single["class"], fmt_E(single["E"]), fmt_set(single["set"]),
            single["index"], single["zero"], fmt_l1(single["l1"]), fmt_lab(single["lab"])))
    if STATE["taus"]:
        add("TAU SCAN")
        for name in TAU_ORDER:
            steps = STATE["taus"].get(name)
            if steps is None:
                continue
            add(loss_line("tau %s" % name, steps))
            if not to_zero(steps):
                last = steps[-1]
                add("tau %s landing class %s E %s labels %s" % (
                    name, last["class"], fmt_E(last["E"]), fmt_lab(last["lab"])))
    draws = STATE["draws"]
    if draws:
        nkeep = sum(1 for d in draws if to_zero(d["steps"]))
        add("DRAWS keep %d of %d" % (nkeep, len(draws)))
        for d in draws:
            if to_zero(d["steps"]):
                continue
            last = d["steps"][-1]
            add("DRAW %d lost at w %s class %s E %s labels %s %s" % (
                d["k"], fmt_w(last["w"]), last["class"], fmt_E(last["E"]),
                fmt_lab(last["lab"]), wire_text(d["J"], d["tau"])))
    rep = STATE["replay"]
    if rep is not None:
        add("REPLAY %s" % rep["word"])
        add("REPLAY HASH run %s" % rep["run"])
        add("REPLAY HASH replay %s" % rep["replay"])
    dr = STATE["draw_replay"]
    if dr is not None:
        add("DRAW REPLAY 0 %s" % dr["0"])
        add("DRAW REPLAY 49 %s" % dr["49"])
    if STATE["verdict"]:
        add("SCORE %s" % STATE["verdict"])
        add("VERDICT %s" % STATE["verdict"])
        if STATE["verdict"] == "NO" and clean is not None and not clean[0]["survive"]:
            add("P3 does not rest on these junctions even with the card's parking.")
        for p in STATE["priors"]:
            add(p)
    add("ET %s" % stamp)
    path = os.path.join(HERE, "OUTCOME_P3_tau.md")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")


def finish(code):
    stamp = et_now()
    emit("WALL %.3f s" % (time.time() - T0))
    emit("ET " + stamp)
    write_outcome(stamp)
    if code == 0:
        emit("DONE")
    if SESS is not None:
        SESS.close()
    sys.exit(code)


def stop(msg):
    STATE["stop"] = msg
    emit("STOP " + msg)
    finish(1)


def check_files():
    for name, exp in FILES.items():
        got, _raw = sha_file(name)
        if got != exp:
            emit("HASH %s FAIL %s" % (name, got))
            stop("hash %s" % name)
        emit("HASH %s PASS" % name)
    arrays = {}
    for name, exp in BUFFERS.items():
        arr = np.load(os.path.join(HERE, name))
        got = hashlib.sha256(arr.tobytes()).hexdigest()
        if got != exp:
            emit("BUFFER %s FAIL %s" % (name, got))
            stop("buffer %s" % name)
        emit("BUFFER %s PASS" % name)
        arrays[name] = arr
    return arrays


def library_check():
    py = sys.executable
    proc = subprocess.Popen(
        [py, "-u", os.path.join(HERE, "SHAPE_LIB_CHECK.py")],
        cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, encoding="utf-8")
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


def expect_rest(tag, ph, S, Eexp, setexp):
    rec = one_relax(ph, S)
    ok = (rec["E"] is not None and abs(rec["E"] - Eexp) <= TOL and rec["set"] == setexp
          and rec["index"] == 0 and rec["zero"] == 1 and rec["lab"] is not None
          and not bool(np.any(rec["lab"])))
    emit("CHECK %s E %s set %s index %s zero %s labels %s %s" % (
        tag, fmt_E(rec["E"]), fmt_set(rec["set"]), rec["index"], rec["zero"],
        fmt_lab(rec["lab"]), "PASS" if ok else "FAIL"))
    if not ok:
        stop("rest %s" % tag)
    return rec


def method_check(ph0, J):
    steps = continuation("method", J, None, ph0)
    if len(steps) != 5:
        stop("method length %d" % len(steps))
    for rec in steps[:4]:
        key = fmt_w(rec["w"])
        ok = rec["survive"] and abs(rec["E"] - METHOD_E[key]) <= TOL
        emit("METHOD w %s E %s %s" % (key, fmt_E(rec["E"]), "PASS" if ok else "FAIL"))
        if not ok:
            stop("method keep w %s" % key)
    last = steps[4]
    labels = {} if last["lab"] is None else L.as_dict(last["lab"])
    want = {WIRE["H(8,0)"]: -1, WIRE["H(9,0)"]: 1, WIRE["H(10,0)"]: -1}
    ok = (fmt_w(last["w"]) == "0.15" and (not last["survive"]) and last["class"] == "Ground"
          and abs(last["E"] - METHOD_E["0.15"]) <= TOL and labels == want)
    emit("METHOD w 0.15 E %s class %s labels %s %s" % (
        fmt_E(last["E"]), last["class"], fmt_lab(last["lab"]), "PASS" if ok else "FAIL"))
    if not ok:
        stop("method loss")


def score():
    clean = STATE["clean"]
    single = STATE["single"]
    clean_ok = to_zero(clean)
    if (not clean_ok) and clean[-1]["class"] == "Unclassified":
        verdict = "INCONCLUSIVE"
    elif not clean_ok:
        verdict = "NO"
    else:
        nkeep = sum(1 for d in STATE["draws"] if to_zero(d["steps"]))
        verdict = "YES" if nkeep == 50 else "PARTIAL"
    STATE["verdict"] = verdict
    emit("SCORE %s" % verdict)
    emit("VERDICT %s" % verdict)
    if verdict == "NO" and not clean[0]["survive"]:
        emit("P3 does not rest on these junctions even with the card's parking.")
    priors = []

    def prior(name, hit, detail):
        line = "PRIOR %s %s" % (name, "HIT" if hit else "MISS")
        if detail:
            line += " " + detail
        priors.append(line)
        emit(line)

    prior("P3 starts on these junctions", bool(clean[0]["survive"]), "")
    prior("The answer is yes on the clean array", clean_ok, "")
    higher_miss = []
    flags = {name: to_zero(STATE["taus"][name]) for name in TAU_ORDER}
    for i, name in enumerate(TAU_ORDER):
        if not flags[name]:
            continue
        for higher in TAU_ORDER[i + 1:]:
            if not flags[higher]:
                higher_miss.append("%s kept, %s lost" % (name, higher))
    prior("Higher tau never hurts", not higher_miss, "; ".join(higher_miss))
    want = end_class(clean)
    prior("One relaxation agrees", single["class"] == want,
          "continuation %s single %s" % (want, single["class"]))
    nkeep = sum(1 for d in STATE["draws"] if to_zero(d["steps"]))
    prior("Spreads rarely matter", nkeep >= 45, "%d of %d" % (nkeep, len(STATE["draws"])))
    STATE["priors"] = priors


def main():
    global SESS, HASH, L, WIRE
    digest, raw = sha_file(LETTER)
    cr, lf = raw.count(b"\r"), raw.count(b"\n")
    print("SEAL %s bytes %d CR %d LF %d" % (digest, len(raw), cr, lf), flush=True)
    SESS = open(os.path.join(HERE, "SESSION_P3_tau.md"), "w", encoding="utf-8", newline="\n")
    SESS.write("SEAL %s bytes %d CR %d LF %d\n" % (digest, len(raw), cr, lf))
    SESS.flush()
    HASH = digest
    if digest != EXPECT_LETTER or len(raw) != 13030 or cr != 0 or lf != 163:
        stop("letter hash")
    self_raw = open(os.path.join(HERE, "run_P3_tau.py"), "rb").read()
    emit("SCRIPT %s bytes %d CR %d LF %d" % (
        hashlib.sha256(self_raw).hexdigest(), len(self_raw),
        self_raw.count(b"\r"), self_raw.count(b"\n")))
    emit("Python %s" % sys.version.split()[0])
    emit("NumPy %s" % np.__version__)
    arrays = check_files()
    sys.path.insert(0, HERE)
    import SHAPE_LIB as lib
    L = lib
    if L.NB != 288:
        stop("bond count")
    for b in range(L.NB):
        name = L.bname(b)
        if name in ("H(8,0)", "H(9,0)", "H(10,0)"):
            WIRE[name] = b
    if set(WIRE) != {"H(8,0)", "H(9,0)", "H(10,0)"}:
        stop("wire bonds")
    library_check()
    card = L.setting("card")
    named = {
        "ground": arrays["GROUND_chiralA_H05.npy"],
        "X0": arrays["PARKED_2x2.npy"],
        "P3": arrays["PARKED_3x2_t060.npy"],
    }
    for name in ("ground", "X0", "P3"):
        Eexp, setexp = CARD_E[name]
        expect_rest("card " + name, named[name], card, Eexp, setexp)
    tau94 = L.setting("tau", 0.94, "all")
    for name in ("ground", "X0"):
        Eexp, setexp = CLEAN_E[name]
        expect_rest("tau0.94 " + name, named[name], tau94, Eexp, setexp)
    J1 = np.ones(L.NB)
    method_check(named["P3"], J1)
    clips = 0
    stored = []
    for k in range(50):
        J, tau, xi, eta, c = build_draw(k)
        stored.append((J, tau))
        clips += c
        if k == 0:
            STATE["xi0"] = xi[:3].copy()
            STATE["eta0"] = eta[:3].copy()
    STATE["clips"] = clips
    emit("seed disorder:0 %d" % seed_of("disorder:0"))
    emit("seed disorder:49 %d" % seed_of("disorder:49"))
    emit("XI0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["xi0"]))
    emit("ETA0 %.17g %.17g %.17g" % tuple(float(x) for x in STATE["eta0"]))
    emit("CLIP %d" % clips)
    emit("LETTER0 PASS")

    tau_clean = np.full(L.NB, 0.94)
    emit("LETTER1 clean")
    clean = continuation("clean-0.94", J1, tau_clean, named["P3"])
    STATE["clean"] = clean
    STATE["taus"]["0.94"] = clean
    emit("LETTER1 single")
    S0 = setting_at("single", J1, 0, tau_clean)
    single = one_relax(named["P3"], S0)
    STATE["single"] = single
    emit("SINGLE class %s E %s set %s index %s zero %s lambda1 %s labels %s" % (
        single["class"], fmt_E(single["E"]), fmt_set(single["set"]),
        single["index"], single["zero"], fmt_l1(single["l1"]), fmt_lab(single["lab"])))
    emit("CONT END single")
    for name in TAUS:
        emit("LETTER1 tau %s" % name)
        steps = continuation("tau-%s" % name, J1, np.full(L.NB, float(name)), named["P3"])
        STATE["taus"][name] = steps
    for k in range(50):
        emit("LETTER1 draw %d" % k)
        J, tau = stored[k]
        steps = continuation("draw-%d" % k, J, tau, named["P3"])
        STATE["draws"].append({"k": k, "steps": steps, "J": J, "tau": tau})
        emit(loss_line("draw-%d" % k, steps))

    emit("LETTER2")
    replay = continuation("replay-0.94", J1, tau_clean, named["P3"])
    match = len(replay) == len(clean) and all(same_step(a, b) for a, b in zip(clean, replay))
    run_q = clean[-1].get("q")
    rep_q = replay[-1].get("q")
    run_h = buf_hash(run_q) if run_q is not None else "-"
    rep_h = buf_hash(rep_q) if rep_q is not None else "-"
    word = "MATCH" if match and run_h == rep_h and run_h != "-" else "MISS"
    emit("REPLAY %s" % word)
    emit("REPLAY HASH run %s" % run_h)
    emit("REPLAY HASH replay %s" % rep_h)
    STATE["replay"] = {"word": word, "run": run_h, "replay": rep_h}
    d0 = {}
    for k in (0, 49):
        J2, tau2, _xi, _eta, _c = build_draw(k)
        ok = bool(np.array_equal(J2, stored[k][0]) and np.array_equal(tau2, stored[k][1]))
        d0[str(k)] = "MATCH" if ok else "MISS"
        emit("DRAW REPLAY %d %s" % (k, d0[str(k)]))
    STATE["draw_replay"] = d0
    if word != "MATCH" or d0["0"] != "MATCH" or d0["49"] != "MATCH":
        stop("letter 2")
    emit("LETTER2 PASS")
    emit("LETTER3")
    score()
    finish(0)


if __name__ == "__main__":
    main()
