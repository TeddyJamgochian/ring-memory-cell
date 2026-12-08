"""SHAPE_LIB.py -- the plain-FFXY probe's machinery, extended to per-bond junction shapes. For the 2026-11-05 night package.

Provenance. The search machinery (relax, crossings, newton, validate, channel_endpoints, neb, ef, search) is copied from
PLAIN_FFXY_PROBE.py (f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a) with ONE declared change:
every energy function takes a setting S in place of the pair (J, w). For a pure-cosine setting, grad evaluates the
probe's own expression, sin(th) * (J + C16 * w * u^15), so cosine and card results are the probe's to the bit.

New code, declared:
  * junction shapes, all at matched small-angle stiffness U''(0) = 1 (times J):
      cos   U = -cos(th)
      tau   U = -(4/tau) sqrt(1 - tau sin^2(th/2))        single-channel transparency tau, 0 < tau < 1
      beta  U = -(1 + 4 beta) cos(th) + beta cos(2 th)    second harmonic, beta > 0
    each bond's energy is J_b U_b(th) + H w_b f16(th), with H = 0.5 (the card's parking, w = 0 in plain settings);
  * the pair pump at any wire site x (row 0): write A[2(x-1)] = A0 - a b(x-1), A[2x] = A0 - a b(x), b(x) = -(-1)^x;
    erase with both signs flipped. At x = 10 this is the sealed pump: A[18] = A0 - a, A[20] = A0 + a;
  * lm_critical: Levenberg-Marquardt on |grad|^2, to decide whether a critical point exists near a start;
  * profile: energy along a line from a rest, relaxed orthogonally under a stiff penalty;
  * compliance across a bond, a static probe-current margin, and the lowest mode's weight near the centre site.
Static energies and T = 0 runs only. No noise, no rate, no barrier; nothing converts a climb. Imports drawing_card_v2
(conventions only) and numpy. SciPy is blocked by the card at import."""
import sys, io, os, contextlib
import numpy as np
OUT = os.path.dirname(os.path.abspath(__file__)) + os.sep     # the folder this file sits in
if OUT not in sys.path: sys.path.insert(0, OUT)
with contextlib.redirect_stdout(io.StringIO()):
    import drawing_card_v2 as D

# ------------------------------------------------------------------ the drawing (as in the probe)
A0, NB, NS, NF, HD, TL, Bm = D.A0, D.NB, D.NS, D.NF, D.HD, D.TL, D.Bm
H1 = np.array([np.flatnonzero(HD == s)[0] for s in range(NS)]); H2 = np.array([np.flatnonzero(HD == s)[1] for s in range(NS)])
T1 = np.array([np.flatnonzero(TL == s)[0] for s in range(NS)]); T2 = np.array([np.flatnonzero(TL == s)[1] for s in range(NS)])
C16 = 0.5 * D.H_PARK * D.M
LOCK = [18, 20, 21, 285]; X0SET = [9, 10, 141, 142]; TAU = 2 * np.pi; FREE = np.arange(1, NS)
WIND = np.array([D.wind(b, 1) for b in range(NB)])
CHIA = D.chiA(OUT + 'GROUND_chiralA_H05.npy').copy()
W_SET = {18: -1, 20: +1}; E_SET = {18: +1, 20: -1}
def wrap(x): return (x + np.pi) % TAU - np.pi
def bname(b): return D.bond_name(b)
def as_dict(v): return {int(b): int(v[b]) for b in np.flatnonzero(v)}
def fmt(d): return ', '.join('%s %+d' % (bname(b), k) for b, k in sorted(d.items()) if k) or 'none'

# ------------------------------------------------------------------ settings and junction shapes
class Setting:
    def __init__(self, name, J=None, w=None, tau=None, beta=None):
        self.name = name
        self.J = np.ones(NB) if J is None else J
        self.w = np.zeros(NB) if w is None else w
        self.tau = np.zeros(NB) if tau is None else tau
        self.beta = np.zeros(NB) if beta is None else beta
        self.tm = self.tau > 0; self.bm = self.beta != 0
        self.anyt = bool(self.tm.any()); self.anyb = bool(self.bm.any())
        self.tt = np.where(self.tm, self.tau, 0.5)            # safe tau on cosine bonds (never used there)
def setting(kind, v=None, place='centre'):
    """plain: w = 0, J = 1.   card: w = 1.   card_lock: w = 1, w = v on LOCK.   plain_lock: J = v on LOCK.
       tau / beta: the shape with parameter v on LOCK ('centre') or on every bond ('all'); w = 0, J = 1."""
    bonds = LOCK if place == 'centre' else list(range(NB))
    if kind == 'plain': return Setting('plain')
    if kind == 'card': return Setting('card', w=np.ones(NB))
    if kind == 'card_lock': w = np.ones(NB); w[LOCK] = v; return Setting('card w=%g' % v, w=w)
    if kind == 'plain_lock': J = np.ones(NB); J[LOCK] = v; return Setting('plain J=%g' % v, J=J)
    if kind == 'tau': t = np.zeros(NB); t[bonds] = v; return Setting('tau=%g %s' % (v, place), tau=t)
    if kind == 'beta': b = np.zeros(NB); b[bonds] = v; return Setting('beta=%g %s' % (v, place), beta=b)
    raise ValueError(kind)

def dEdth(th, S):
    u = 0.5 - 0.5 * np.cos(th); u2 = u * u; u4 = u2 * u2; u8 = u4 * u4
    d = np.sin(th) * (S.J + C16 * S.w * (u8 * u4 * u2 * u))            # the probe's expression
    if S.anyt:
        rt = np.sqrt(1.0 - S.tt * (0.5 - 0.5 * np.cos(th)))
        d = np.where(S.tm, S.J * np.sin(th) / rt + np.sin(th) * C16 * S.w * (u8 * u4 * u2 * u), d)
    if S.anyb:
        d = np.where(S.bm, S.J * ((1 + 4 * S.beta) * np.sin(th) - 2 * S.beta * np.sin(2 * th)) + np.sin(th) * C16 * S.w * (u8 * u4 * u2 * u), d)
    return d
def grad(ph, A, S):
    d = dEdth(ph[..., HD] - ph[..., TL] - A, S); return d[..., H1] + d[..., H2] - d[..., T1] - d[..., T2]
def energy(ph, A, S):
    th = ph[..., HD] - ph[..., TL] - A
    U = -np.cos(th)
    if S.anyt: U = np.where(S.tm, -(4.0 / S.tt) * np.sqrt(1.0 - S.tt * (0.5 - 0.5 * np.cos(th))), U)
    if S.anyb: U = np.where(S.bm, -(1 + 4 * S.beta) * np.cos(th) + S.beta * np.cos(2 * th), U)
    return np.sum(S.J * U + D.H_PARK * S.w * D.f16(th), axis=-1)
def curv(th, S):
    k = np.cos(th)
    if S.anyt:
        rt = np.sqrt(1.0 - S.tt * (0.5 - 0.5 * np.cos(th)))
        k = np.where(S.tm, np.cos(th) / rt + S.tt * np.sin(th) ** 2 / (4.0 * rt ** 3), k)
    if S.anyb: k = np.where(S.bm, (1 + 4 * S.beta) * np.cos(th) - 4 * S.beta * np.cos(2 * th), k)
    return S.J * k + D.H_PARK * S.w * D.f16pp(th)
def hess(ph, A, S):
    th = ph @ Bm.T - A; k = curv(th, S); return Bm.T @ (k[:, None] * Bm)
def shape_U(th, kind, v):
    """one junction's U(th) for a shape, for the letter-0 printout of stiffness and pi-cost"""
    if kind == 'cos': return -np.cos(th)
    if kind == 'tau': return -(4.0 / v) * np.sqrt(1.0 - v * np.sin(th / 2) ** 2)
    if kind == 'beta': return -(1 + 4 * v) * np.cos(th) + v * np.cos(2 * th)
def chi(ph): return np.rint((wrap(ph[HD] - ph[TL] - A0) @ D.FM) / np.pi).astype(int)
def dset(ph): c = chi(ph); return [int(f) for f in range(NF) if c[f] != CHIA[f]]
def cls(s): return 'Ground' if s == [] else ('X0' if s == X0SET else 'Other')
def index_zero(ph, S, tol=1e-9):
    ev = np.linalg.eigvalsh(hess(ph, A0, S)); return int((ev < -tol).sum()), int((np.abs(ev) <= tol).sum()), ev
def crossings(r0, r1):
    """per-bond crossings of +-pi in the A0 frame; lift UP through pi = +1"""
    return np.rint(((r1 - r0) - (wrap(r1) - wrap(r0))) / TAU).astype(int)
def relax(ph, A, S, tol=1e-9, step=0.025, cap=4_000_000):
    ph = ph.copy(); r = ph[HD] - ph[TL] - A0; lab = np.zeros(NB, int)
    for n in range(cap):
        g = grad(ph, A, S)
        if np.abs(g).max() < tol: return ph, lab, n
        ph = ph - step * g; r1 = ph[HD] - ph[TL] - A0; lab += crossings(r, r1); r = r1
    raise RuntimeError('relax cap reached')

# ------------------------------------------------------------------ the pair pump at a wire site
def bsign(x): return -1.0 if (x % 2 == 0) else 1.0           # b(x) = -(-1)^x
def site_cells(x):
    """the 2x2 written by the pump at wire site x: faces (x-1,0), (x,0), (x-1,11), (x,11)"""
    xl = (x - 1) % 12; xr = x % 12; return sorted([xl, xr, 132 + xl, 132 + xr])
def pump_bonds(x): return 2 * ((x - 1) % 12), 2 * (x % 12)
def run_ramp(ph0, S, site, mode, N, dt=0.005):
    """N Euler steps of the pump at `site` ('write' or 'erase'), a = 2 pi n / N for n < N; the setting returns to A0
       after the last step. Returns the unquenched end state, the run's crossing labels, the events, and chi checks."""
    bl, br = pump_bonds(site); sg = -1.0 if mode == 'write' else 1.0
    cl, cr = bsign(site - 1), bsign(site)
    ph = ph0.copy(); A = A0.copy(); r = ph[HD] - ph[TL] - A0; c = chi(ph); lab = np.zeros(NB, int); events = []; bad = 0
    for n in range(N):
        a = TAU * n / N
        A[bl] = A0[bl] + sg * a * cl; A[br] = A0[br] + sg * a * cr
        ph = ph - dt * grad(ph, A, S)
        r1 = ph[HD] - ph[TL] - A0; k = crossings(r, r1); r = r1
        if k.any():
            c1 = chi(ph); bad += int(not np.array_equal(c1 - c, k @ WIND)); c = c1; lab += k
            events.append((n + 1, (n + 1) * dt, as_dict(k), dset(ph)))
    return ph, lab, events, bad
def quench(ph, S):
    q, lab, it = relax(ph, A0, S); s = dset(q)
    return q, lab, s

def one_clock(ph0, S, site=10, dt=0.005, scale=1, hold=240000, N=24000):
    """the sealed lock-cell T = 0 check: write, hold at A0, erase, with quenches q0, q1, qE on copies"""
    NR = N * scale; NH = NR + hold * scale; NE = NH + NR
    bl, br = pump_bonds(site); cl, cr = bsign(site - 1), bsign(site)
    ph = ph0.copy(); A = A0.copy(); r = ph[HD] - ph[TL] - A0; c = chi(ph)
    lab = {p: np.zeros(NB, int) for p in ('write', 'hold', 'erase')}; events = []; quench_ = {}; bad = 0
    qpts = {NR: 'q0', NH: 'q1', NE: 'qE'}
    for n in range(NE):
        A[bl] = A0[bl]; A[br] = A0[br]; p = 'hold'
        if n < NR: a = TAU * n / NR; A[bl] = A0[bl] - a * cl; A[br] = A0[br] - a * cr; p = 'write'
        elif n >= NH: a = TAU * (n - NH) / NR; A[bl] = A0[bl] + a * cl; A[br] = A0[br] + a * cr; p = 'erase'
        ph = ph - dt * grad(ph, A, S)
        r1 = ph[HD] - ph[TL] - A0; k = crossings(r, r1); r = r1
        if k.any():
            c1 = chi(ph); bad += int(not np.array_equal(c1 - c, k @ WIND)); c = c1; lab[p] += k
            events.append('step %d t %.3f %-5s %s%s -> set %s' % (n + 1, (n + 1) * dt, p, ', '.join('%s k=%+d' % (bname(b), k[b]) for b in np.flatnonzero(k)),
                          ' (MULTI)' if np.count_nonzero(k) > 1 else '', dset(ph)))
        if (n + 1) in qpts:
            q, ql, it = relax(ph, A0, S); s = dset(q)
            quench_[qpts[n + 1]] = dict(set=s, cls=cls(s), E=float(energy(q, A0, S)), lab=ql)
    net = {'write': as_dict(lab['write'] + quench_['q0']['lab']), 'hold': as_dict(lab['hold'] + quench_['q1']['lab']),
           'erase': as_dict(lab['erase'] + quench_['qE']['lab'])}
    return dict(lab=lab, events=events, quench=quench_, bad=bad, net=net, classes=[quench_[q]['cls'] for q in ('q0', 'q1', 'qE')])
def landing(R):
    if R['classes'] != ['X0', 'X0', 'Ground']: return 'Miss'
    return 'Same' if (R['net']['write'] == W_SET and R['net']['erase'] == E_SET and not R['net']['hold']) else 'Other route'

# ------------------------------------------------------------------ the fixed climb search (the probe's, with S)
def newton(ph, S, it=300, tol=1e-11):
    ph = ph.copy()
    for _ in range(it):
        g = grad(ph, A0, S)[FREE]; gm = np.abs(g).max()
        if gm < tol: break
        try: d = np.linalg.solve(hess(ph, A0, S)[np.ix_(FREE, FREE)], g)
        except np.linalg.LinAlgError: break
        s = min(1.0, 0.2 / max(np.abs(d).max(), 1e-300))
        for _ in range(40):
            t2 = ph.copy(); t2[FREE] -= s * d
            if np.abs(grad(t2, A0, S)[FREE]).max() < gm: break
            s *= 0.5
        ph = t2
    return ph
def validate(sp, S, Ex0, delta=0.01):
    gmax = float(np.abs(grad(sp, A0, S)).max()); i, z, ev = index_zero(sp, S)
    out = dict(E=float(energy(sp, A0, S)), climb=float(energy(sp, A0, S) - Ex0), g=gmax, index=i, zero=z, ok=False)
    if not (gmax < 1e-9 and i == 1 and z == 1): return out
    v = np.linalg.eigh(hess(sp, A0, S))[1][:, 0]; sides = []
    r_sp = sp[HD] - sp[TL] - A0
    for sg in (+1, -1):
        p1 = sp + sg * delta * v
        q, lab, it = relax(p1, A0, S)
        lab = lab + crossings(r_sp, p1[HD] - p1[TL] - A0)
        sides.append(dict(set=dset(q), E=float(energy(q, A0, S)), lab=lab))
    s0, s1 = sides
    if s0['set'] == X0SET and s1['set'] != X0SET: x, o = s0, s1
    elif s1['set'] == X0SET and s0['set'] != X0SET: x, o = s1, s0
    else: out['sides'] = [s0['set'], s1['set']]; return out
    th = wrap(r_sp); top = np.argsort(-np.abs(th))[:4]
    out.update(ok=True, other=o['set'], otherE=o['E'], net=as_dict(o['lab'] - x['lab']), unstable=float(ev.min()),
               maxdeg=float(np.degrees(np.abs(th)).max()), top=', '.join('%s %.3f' % (bname(b), np.degrees(th[b])) for b in top))
    return out
def channel_endpoints(x0, gr, chan):
    a = x0 - x0[0]; b = gr - gr[0]; b = a + wrap(b - a)
    for m in (0, 1, -1, 2, -2):
        bb = b.copy(); bb[10] += TAU * m
        nz = as_dict(crossings(a[HD] - a[TL] - A0, bb[HD] - bb[TL] - A0))
        if (chan == 'H' and set(nz) == {18, 20}) or (chan == 'V' and set(nz) == {21, 285}): return a, bb, nz
    return a, None, None
def neb(pa, pb, S, nimg=33, kspr=1.0, itmax=4000, ftol=1e-5):
    T = np.array([pa + t * (pb - pa) for t in np.linspace(0, 1, nimg)])
    V = np.zeros_like(T); dt = 0.02; dtmax = 0.2; alpha = 0.1; npos = 0; fmax = np.inf
    for it in range(itmax):
        E = energy(T, A0, S); Gr = grad(T, A0, S); Gr[:, 0] = 0.0; peak = int(np.argmax(E[1:-1])) + 1; F = np.zeros_like(T)
        for i in range(1, nimg - 1):
            tp = T[i + 1] - T[i]; tm = T[i] - T[i - 1]
            if E[i + 1] > E[i] > E[i - 1]: tau = tp
            elif E[i + 1] < E[i] < E[i - 1]: tau = tm
            else:
                dmax = max(abs(E[i + 1] - E[i]), abs(E[i - 1] - E[i])); dmin = min(abs(E[i + 1] - E[i]), abs(E[i - 1] - E[i]))
                tau = tp * dmax + tm * dmin if E[i + 1] > E[i - 1] else tp * dmin + tm * dmax
            tau = tau.copy(); tau[0] = 0.0; n = np.linalg.norm(tau)
            if n < 1e-14: continue
            tau /= n; g = Gr[i]; par = g @ tau
            f = (-g + 2 * par * tau) if i == peak else (-g + par * tau + kspr * (np.linalg.norm(tp) - np.linalg.norm(tm)) * tau)
            f[0] = 0.0; F[i] = f
        fmax = np.abs(F).max()
        if fmax < ftol: break
        P = float((F * V).sum())
        if P > 0:
            V = (1 - alpha) * V + alpha * np.linalg.norm(V) * F / max(np.linalg.norm(F), 1e-300)
            if npos > 5: dt = min(dt * 1.1, dtmax); alpha *= 0.99
            npos += 1
        else: V[:] = 0.0; dt *= 0.5; alpha = 0.1; npos = 0
        V += dt * F; dr = dt * V; m = np.abs(dr).max()
        if m > 0.05: dr *= 0.05 / m
        T[1:-1] += dr[1:-1]
    return T, energy(T, A0, S), it, fmax
def ef(x0, S, mode, sgn, itmax=1500, trust=0.1):
    ph = x0.copy(); ev, V = np.linalg.eigh(hess(ph, A0, S)[np.ix_(FREE, FREE)]); prev = sgn * V[:, mode]; ph[FREE] += 0.02 * prev
    for it in range(itmax):
        g = grad(ph, A0, S)[FREE]; ev, V = np.linalg.eigh(hess(ph, A0, S)[np.ix_(FREE, FREE)])
        if np.abs(g).max() < 1e-10 and (ev < -1e-9).sum() == 1: break
        k = int(np.argmax(np.abs(V.T @ prev))); vk = V[:, k] * np.sign(V[:, k] @ prev)
        gb = V.T @ g; lk = ev[k]; gk = gb[k]; mup = 0.5 * lk + 0.5 * np.sqrt(lk * lk + 4 * gk * gk)
        step = np.zeros(len(FREE)); den = lk - mup
        step += ((-gk / den) if abs(den) > 1e-12 else trust * (1.0 if gk >= 0 else -1.0)) * V[:, k]
        oth = np.arange(len(ev)) != k; lo = ev[oth]; go = gb[oth]
        aug = np.zeros((len(lo) + 1, len(lo) + 1)); aug[:-1, :-1] = np.diag(lo); aug[:-1, -1] = go; aug[-1, :-1] = go
        den = lo - np.linalg.eigvalsh(aug)[0]; den = np.where(np.abs(den) < 1e-12, 1e-12, den)
        step += V[:, oth] @ (-go / den)
        if not np.isfinite(step).all(): break
        n = np.linalg.norm(step)
        if n > trust: step *= trust / n
        ph[FREE] += step; prev = vk
    return ph, it
def search(x0, gr, S, label, nmodes=6, log=print):
    """CI-NEB on both pair channels (every interior band maximum refined by Newton) and eigenvector-following from the X0 rest
       along its nmodes softest modes, both ways. Returns the distinct validated exits, sorted by climb."""
    Ex0 = float(energy(x0, A0, S)); found = []
    for chan in ('H', 'V'):
        a, b, nz = channel_endpoints(x0, gr, chan)
        if b is None: log('  %s NEB %s: no lift gives this channel' % (label, chan)); continue
        T, E, it, fmax = neb(a, b, S)
        mx = [i for i in range(1, len(E) - 1) if E[i] >= E[i - 1] and E[i] >= E[i + 1]]
        log('  %s NEB %s: straight-path windings %s; %d iterations, max force %.1e; interior maxima at images %s' % (label, chan, fmt(nz), it, fmax, mx))
        for i in mx:
            r = validate(newton(T[i], S), S, Ex0); r['src'] = 'NEB %s image %d' % (chan, i); found.append(r)
    for mode in range(nmodes):
        for sg in (+1, -1):
            ph, it = ef(x0, S, mode, sg); r = validate(newton(ph, S), S, Ex0)
            r['src'] = 'EF mode %d%s (%d it)' % (mode, '+' if sg > 0 else '-', it); found.append(r)
    good = []
    for r in found:
        if r['ok']:
            log('  %s %-20s saddle %.12f climb %+.9f  VALID  -> set %s (E %.12f), net %s; largest |theta| %s'
                % (label, r['src'], r['E'], r['climb'], r['other'], r['otherE'], fmt(r['net']), r['top']))
            if not any(abs(r['E'] - q['E']) < 1e-9 and r['net'] == q['net'] for q in good): good.append(r)
        else:
            log('  %s %-20s point  %.12f climb %+.9f  not validated (|g| %.1e, index %d, zero %d%s)'
                % (label, r['src'], r['E'], r['climb'], r['g'], r['index'], r['zero'], (', sides %s' % r['sides']) if 'sides' in r else ''))
    good.sort(key=lambda q: q['climb'])
    low = good[0] if good else None
    log('  %s: X0 rest %.12f; %d distinct validated exits; lowest climb %s' % (label, Ex0, len(good),
        ('%+.9f (saddle %.12f, %s, -> %s, net %s, largest |theta| %.3f)' % (low['climb'], low['E'], low['src'], low['other'], fmt(low['net']), low['maxdeg'])) if low else 'none'))
    return good, low

# ------------------------------------------------------------------ new readings
def lm_critical(ph, S, it=600, tol=1e-11):
    """Levenberg-Marquardt on f = |grad|^2 / 2 over the free sites. Returns the end point and its max|grad|.
       A max|grad| that stalls well above 1e-9 means no critical point was found near the start."""
    ph = ph.copy(); mu = 1e-3; g = grad(ph, A0, S)[FREE]; f = 0.5 * g @ g; I = np.eye(len(FREE))
    for _ in range(it):
        if np.abs(g).max() < tol: break
        Hf = hess(ph, A0, S)[np.ix_(FREE, FREE)]
        d = np.linalg.solve(Hf @ Hf + mu * I, Hf @ g)
        t = ph.copy(); t[FREE] -= d; g2 = grad(t, A0, S)[FREE]; f2 = 0.5 * g2 @ g2
        if f2 < f: ph, g, f = t, g2, f2; mu = max(mu / 3.0, 1e-14)
        else: mu *= 4.0
        if mu > 1e12: break
    return ph, float(np.abs(grad(ph, A0, S)).max())
def profile(x0, p1, S, npts=41, K=400.0, ext=1.25):
    """energy along the line from rest x0 toward p1 (gauge fixed at site 0), each point relaxed orthogonally under the
       penalty K/2 (u.(ph - x0) - s)^2. Returns rows (s, E, lam): lam = K (u.(ph - x0) - s) is the force along u;
       a sign change of lam at s > 0 marks a critical point of E on the relaxed path."""
    a = x0 - x0[0]; b = p1 - p1[0]; b = a + wrap(b - a); u = b - a; u[0] = 0.0; Lu = np.linalg.norm(u); u = u / Lu
    rows = []; ph = a.copy()
    for s in np.linspace(0.0, ext * Lu, npts):
        for _ in range(200):
            c = u @ (ph - a) - s; g = grad(ph, A0, S) + K * c * u; g[0] = 0.0
            if np.abs(g).max() < 1e-11: break
            Hp = hess(ph, A0, S) + K * np.outer(u, u)
            try: d = np.linalg.solve(Hp[np.ix_(FREE, FREE)], g[FREE])
            except np.linalg.LinAlgError: break
            m = np.abs(d).max(); st = min(1.0, 0.1 / max(m, 1e-300)); ph = ph.copy(); ph[FREE] -= st * d
        c = u @ (ph - a) - s
        rows.append((float(s), float(energy(ph, A0, S)), float(K * c), float(np.abs(grad(ph, A0, S) + K * c * u)[FREE].max())))
    return rows, Lu
def compliance(ph, S, b):
    """two-terminal compliance across bond b in the linearised network (inverse stiffness seen by a source across b)"""
    Hf = hess(ph, A0, S)[np.ix_(FREE, FREE)]; e = Bm[b, FREE]; return float(e @ np.linalg.solve(Hf, e))
def margin(ph, S, b, sign, levels=None):
    """static probe-current margin across bond b: E_I = E - I (phi_HD - phi_TL). |I| rises through `levels` (default: steps
       of 0.0005 to 0.05, then 0.005 to 1.0), each rest continued from the last. Returns (largest |I| at which the rest kept
       its set, the first |I| at which it did not or None, the set the state relaxes to when the probe is released)."""
    if levels is None: levels = np.concatenate([np.arange(1, 101) * 0.0005, 0.05 + np.arange(1, 191) * 0.005])
    s0 = dset(ph); q = ph.copy(); last = 0.0
    for Im in levels:
        I = sign * float(Im); ok = False; p = q.copy()
        for n in range(2_000_000):
            g = grad(p, A0, S) - I * Bm[b]
            if np.abs(g).max() < 1e-9: ok = True; break
            p = p - 0.025 * g
            if n % 2000 == 0 and dset(p) != s0: break
        if not ok or dset(p) != s0:
            r, _, _ = relax(p, A0, S); return last, float(Im), dset(r)
        q = p; last = float(Im)
    return last, None, s0
def low_mode(ph, S, nb=(10, 9, 11, 22, 142)):
    """lowest nonzero Hessian eigenvalue and its weight on the centre site (10,0) and its four neighbours"""
    ev, V = np.linalg.eigh(hess(ph, A0, S)); i = int(np.argmax(ev > 1e-9)); v = V[:, i]
    return float(ev[i]), float((v[list(nb)] ** 2).sum())
