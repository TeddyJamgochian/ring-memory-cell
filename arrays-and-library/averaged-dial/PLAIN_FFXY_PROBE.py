"""PLAIN_FFXY_PROBE.py -- the plain-FFXY probe, read against CRITERIA_plain_ffxy.md
(8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828), which was hashed before this ran.
Exploration, not sealed, T = 0 only. It steps off the carrier (w = 0 on every bond) with the user's go-ahead
of 2026-11-05. Energy per bond: -J_b cos(theta) + H w_b f16(theta), H = 0.5. Plain: w = 0. Card: J = 1, w = 1.
Junction lock: J on bonds 18, 20, 21, 285. Static energies and T = 0 runs only. No noise, no rate, no barrier;
nothing converts a climb. 308a1c02 unstepped. Imports drawing_card_v2 for its conventions only."""
import hashlib, sys, io, contextlib, time
OUT = '/mnt/user-data/outputs/'
CRIT_SHA = '8264f158a4717d3bcc355536f18e51688af28c675419c2eefe77a340b3c9e828'
T_START = time.time()
for _f in ('CRITERIA_plain_ffxy.md', 'drawing_card_v2.py', 'GROUND_chiralA_H05.npy', 'PARKED_2x2.npy', 'PLAIN_FFXY_PROBE.py'):
    print('%-24s %s' % (_f, hashlib.sha256(open(OUT + _f, 'rb').read()).hexdigest()))
assert hashlib.sha256(open(OUT + 'CRITERIA_plain_ffxy.md', 'rb').read()).hexdigest() == CRIT_SHA, 'criteria file changed'
import numpy as np
print('Python %s, NumPy %s' % (sys.version.split()[0], np.__version__))
sys.path.insert(0, OUT)
with contextlib.redirect_stdout(io.StringIO()):
    import drawing_card_v2 as D

# ------------------------------------------------------------------ the drawing, with a junction-strength array
A0, NB, NS, NF, HD, TL, Bm = D.A0, D.NB, D.NS, D.NF, D.HD, D.TL, D.Bm
H1 = np.array([np.flatnonzero(HD == s)[0] for s in range(NS)]); H2 = np.array([np.flatnonzero(HD == s)[1] for s in range(NS)])
T1 = np.array([np.flatnonzero(TL == s)[0] for s in range(NS)]); T2 = np.array([np.flatnonzero(TL == s)[1] for s in range(NS)])
C16 = 0.5 * D.H_PARK * D.M
LOCK = [18, 20, 21, 285]; X0SET = [9, 10, 141, 142]; TAU = 2 * np.pi; FREE = np.arange(1, NS)
WIND = np.array([D.wind(b, 1) for b in range(NB)])
CHIA = D.chiA(OUT + 'GROUND_chiralA_H05.npy').copy()
W_SET = {18: -1, 20: +1}; E_SET = {18: +1, 20: -1}
def wrap(x): return (x + np.pi) % TAU - np.pi
def setting(kind, v=None):
    J = np.ones(NB); w = np.zeros(NB)
    if kind == 'card': w[:] = 1.0
    elif kind == 'card_lock': w[:] = 1.0; w[LOCK] = v
    elif kind == 'plain_lock': J[LOCK] = v
    elif kind != 'plain': raise ValueError(kind)
    return J, w
def dEdth(th, J, w):
    u = 0.5 - 0.5 * np.cos(th); u2 = u * u; u4 = u2 * u2; u8 = u4 * u4
    return np.sin(th) * (J + C16 * w * (u8 * u4 * u2 * u))
def grad(ph, A, J, w):
    d = dEdth(ph[..., HD] - ph[..., TL] - A, J, w); return d[..., H1] + d[..., H2] - d[..., T1] - d[..., T2]
def energy(ph, A, J, w):
    th = ph[..., HD] - ph[..., TL] - A; return np.sum(-J * np.cos(th) + D.H_PARK * w * D.f16(th), axis=-1)
def hess(ph, A, J, w):
    th = ph @ Bm.T - A; k = J * np.cos(th) + D.H_PARK * w * D.f16pp(th); return Bm.T @ (k[:, None] * Bm)
def chi(ph): return np.rint((wrap(ph[HD] - ph[TL] - A0) @ D.FM) / np.pi).astype(int)
def dset(ph): c = chi(ph); return [int(f) for f in range(NF) if c[f] != CHIA[f]]
def cls(s): return 'Ground' if s == [] else ('X0' if s == X0SET else 'Other')
def index_zero(ph, J, w, tol=1e-9):
    ev = np.linalg.eigvalsh(hess(ph, A0, J, w)); return int((ev < -tol).sum()), int((np.abs(ev) <= tol).sum()), ev
def bname(b): return D.bond_name(b)
def as_dict(v): return {int(b): int(v[b]) for b in np.flatnonzero(v)}
def fmt(d): return ', '.join('%s %+d' % (bname(b), k) for b, k in sorted(d.items()) if k) or 'none'
def crossings(r0, r1):
    """per-bond crossings of +-pi in the A0 frame; lift UP through pi = +1"""
    return np.rint(((r1 - r0) - (wrap(r1) - wrap(r0))) / TAU).astype(int)
def relax(ph, A, J, w, tol=1e-9, step=0.025, cap=4_000_000):
    ph = ph.copy(); r = ph[HD] - ph[TL] - A0; lab = np.zeros(NB, int)
    for n in range(cap):
        g = grad(ph, A, J, w)
        if np.abs(g).max() < tol: return ph, lab, n
        ph = ph - step * g; r1 = ph[HD] - ph[TL] - A0; lab += crossings(r, r1); r = r1
    raise RuntimeError('relax cap reached')

# ------------------------------------------------------------------ the T = 0 one-clock run (sealed lock-cell T = 0 check)
def one_clock(ph0, J, w, dt=0.005, scale=1, hold=240000):
    NR = 24000 * scale; NH = NR + hold * scale; NE = NH + NR
    ph = ph0.copy(); A = A0.copy(); r = ph[HD] - ph[TL] - A0; c = chi(ph)
    lab = {p: np.zeros(NB, int) for p in ('write', 'hold', 'erase')}; events = []; quench = {}; bad = 0
    qpts = {NR: 'q0', NH: 'q1', NE: 'qE'}
    for n in range(NE):
        A[18] = A0[18]; A[20] = A0[20]; p = 'hold'
        if n < NR: a = TAU * n / NR; A[18] = A0[18] - a; A[20] = A0[20] + a; p = 'write'
        elif n >= NH: a = TAU * (n - NH) / NR; A[18] = A0[18] + a; A[20] = A0[20] - a; p = 'erase'
        ph = ph - dt * grad(ph, A, J, w)
        r1 = ph[HD] - ph[TL] - A0; k = crossings(r, r1); r = r1
        if k.any():
            c1 = chi(ph); bad += int(not np.array_equal(c1 - c, k @ WIND)); c = c1; lab[p] += k
            events.append('step %d t %.3f %-5s %s%s -> set %s' % (n + 1, (n + 1) * dt, p, ', '.join('%s k=%+d' % (bname(b), k[b]) for b in np.flatnonzero(k)),
                          ' (MULTI)' if np.count_nonzero(k) > 1 else '', dset(ph)))
        if (n + 1) in qpts:
            q, ql, it = relax(ph, A0, J, w); s = dset(q)
            quench[qpts[n + 1]] = dict(set=s, cls=cls(s), E=float(energy(q, A0, J, w)), lab=ql)
    net = {'write': as_dict(lab['write'] + quench['q0']['lab']), 'hold': as_dict(lab['hold'] + quench['q1']['lab']),
           'erase': as_dict(lab['erase'] + quench['qE']['lab'])}
    return dict(lab=lab, events=events, quench=quench, bad=bad, net=net,
                classes=[quench[q]['cls'] for q in ('q0', 'q1', 'qE')])
def show_clock(R, title):
    print('%s   chi-consistency failures %d' % (title, R['bad']))
    for e in R['events']: print('    ' + e)
    for q in ('q0', 'q1', 'qE'):
        Q = R['quench'][q]; print('    %s %-6s set %-18s E %.12f   quench labels %s' % (q, Q['cls'], Q['set'], Q['E'], fmt(as_dict(Q['lab']))))
    print('    net labels  write: %s | hold: %s | erase: %s' % (fmt(R['net']['write']), fmt(R['net']['hold']), fmt(R['net']['erase'])))
def landing(R):
    if R['classes'] != ['X0', 'X0', 'Ground']: return 'Miss'
    return 'Same' if (R['net']['write'] == W_SET and R['net']['erase'] == E_SET and not R['net']['hold']) else 'Other route'
def quasi_static(ph0, s, J, w, N=24):
    ph = ph0.copy(); lab = np.zeros(NB, int); log = []
    for k in range(1, N + 1):
        A = A0.copy()
        if k < N: a = TAU * k / N; A[18] += s * a; A[20] -= s * a
        ph, l, it = relax(ph, A, J, w); lab += l
        if l.any(): log.append('pump step %d/%d: %s -> set %s' % (k, N, fmt(as_dict(l)), dset(ph)))
    return ph, as_dict(lab), log

# ------------------------------------------------------------------ the fixed climb search
def newton(ph, J, w, it=300, tol=1e-11):
    ph = ph.copy()
    for _ in range(it):
        g = grad(ph, A0, J, w)[FREE]; gm = np.abs(g).max()
        if gm < tol: break
        try: d = np.linalg.solve(hess(ph, A0, J, w)[np.ix_(FREE, FREE)], g)
        except np.linalg.LinAlgError: break
        s = min(1.0, 0.2 / max(np.abs(d).max(), 1e-300))
        for _ in range(40):
            t2 = ph.copy(); t2[FREE] -= s * d
            if np.abs(grad(t2, A0, J, w)[FREE]).max() < gm: break
            s *= 0.5
        ph = t2
    return ph
def validate(sp, J, w, Ex0, delta=0.01):
    gmax = float(np.abs(grad(sp, A0, J, w)).max()); i, z, ev = index_zero(sp, J, w)
    out = dict(E=float(energy(sp, A0, J, w)), climb=float(energy(sp, A0, J, w) - Ex0), g=gmax, index=i, zero=z, ok=False)
    if not (gmax < 1e-9 and i == 1 and z == 1): return out
    v = np.linalg.eigh(hess(sp, A0, J, w))[1][:, 0]; sides = []
    r_sp = sp[HD] - sp[TL] - A0
    for sg in (+1, -1):
        p1 = sp + sg * delta * v
        q, lab, it = relax(p1, A0, J, w)
        lab = lab + crossings(r_sp, p1[HD] - p1[TL] - A0)         # a crossing inside the nudge counts too
        sides.append(dict(set=dset(q), E=float(energy(q, A0, J, w)), lab=lab))
    s0, s1 = sides
    if s0['set'] == X0SET and s1['set'] != X0SET: x, o = s0, s1
    elif s1['set'] == X0SET and s0['set'] != X0SET: x, o = s1, s0
    else: out['sides'] = [s0['set'], s1['set']]; return out
    th = wrap(r_sp); top = np.argsort(-np.abs(th))[:4]
    out.update(ok=True, other=o['set'], otherE=o['E'], net=as_dict(o['lab'] - x['lab']), unstable=float(ev.min()),
               top=', '.join('%s %.3f' % (bname(b), np.degrees(th[b])) for b in top))
    return out
def channel_endpoints(x0, gr, chan):
    a = x0 - x0[0]; b = gr - gr[0]; b = a + wrap(b - a)
    for m in (0, 1, -1, 2, -2):
        bb = b.copy(); bb[10] += TAU * m
        nz = as_dict(crossings(a[HD] - a[TL] - A0, bb[HD] - bb[TL] - A0))
        if (chan == 'H' and set(nz) == {18, 20}) or (chan == 'V' and set(nz) == {21, 285}): return a, bb, nz
    return a, None, None
def neb(pa, pb, J, w, nimg=33, kspr=1.0, itmax=4000, ftol=1e-5):
    T = np.array([pa + t * (pb - pa) for t in np.linspace(0, 1, nimg)])
    V = np.zeros_like(T); dt = 0.02; dtmax = 0.2; alpha = 0.1; npos = 0; fmax = np.inf
    for it in range(itmax):
        E = energy(T, A0, J, w); Gr = grad(T, A0, J, w); Gr[:, 0] = 0.0; peak = int(np.argmax(E[1:-1])) + 1; F = np.zeros_like(T)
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
        P = float((F * V).sum())                                        # FIRE, ASE order, step cap 0.05
        if P > 0:
            V = (1 - alpha) * V + alpha * np.linalg.norm(V) * F / max(np.linalg.norm(F), 1e-300)
            if npos > 5: dt = min(dt * 1.1, dtmax); alpha *= 0.99
            npos += 1
        else: V[:] = 0.0; dt *= 0.5; alpha = 0.1; npos = 0
        V += dt * F; dr = dt * V; m = np.abs(dr).max()
        if m > 0.05: dr *= 0.05 / m
        T[1:-1] += dr[1:-1]
    return T, energy(T, A0, J, w), it, fmax
def ef(x0, J, w, mode, sgn, itmax=1500, trust=0.1):
    ph = x0.copy(); ev, V = np.linalg.eigh(hess(ph, A0, J, w)[np.ix_(FREE, FREE)]); prev = sgn * V[:, mode]; ph[FREE] += 0.02 * prev
    for it in range(itmax):
        g = grad(ph, A0, J, w)[FREE]; ev, V = np.linalg.eigh(hess(ph, A0, J, w)[np.ix_(FREE, FREE)])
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
def search(x0, gr, J, w, label):
    Ex0 = float(energy(x0, A0, J, w)); found = []
    for chan in ('H', 'V'):
        a, b, nz = channel_endpoints(x0, gr, chan)
        if b is None: print('  %s NEB %s: no lift gives this channel' % (label, chan)); continue
        T, E, it, fmax = neb(a, b, J, w)
        mx = [i for i in range(1, len(E) - 1) if E[i] >= E[i - 1] and E[i] >= E[i + 1]]
        print('  %s NEB %s: straight-path windings %s; %d iterations, max force %.1e; interior maxima at images %s' % (label, chan, fmt(nz), it, fmax, mx))
        for i in mx:
            r = validate(newton(T[i], J, w), J, w, Ex0); r['src'] = 'NEB %s image %d' % (chan, i); found.append(r)
    for mode in range(6):
        for sg in (+1, -1):
            ph, it = ef(x0, J, w, mode, sg); r = validate(newton(ph, J, w), J, w, Ex0)
            r['src'] = 'EF mode %d%s (%d it)' % (mode, '+' if sg > 0 else '-', it); found.append(r)
    good = []
    for r in found:
        if r['ok']:
            print('  %s %-20s saddle %.12f climb %+.9f  VALID  -> set %s (E %.12f), net %s; largest |theta| %s'
                  % (label, r['src'], r['E'], r['climb'], r['other'], r['otherE'], fmt(r['net']), r['top']))
            if not any(abs(r['E'] - q['E']) < 1e-9 and r['net'] == q['net'] for q in good): good.append(r)
        else:
            print('  %s %-20s point  %.12f climb %+.9f  not validated (|g| %.1e, index %d, zero %d%s)'
                  % (label, r['src'], r['E'], r['climb'], r['g'], r['index'], r['zero'], (', sides %s' % r['sides']) if 'sides' in r else ''))
    low = min(good, key=lambda q: q['climb']) if good else None
    print('  %s: X0 rest %.12f; %d distinct validated exits; lowest climb %s' % (label, Ex0, len(good),
          ('%+.9f (saddle %.12f, %s, -> %s, net %s)' % (low['climb'], low['E'], low['src'], low['other'], fmt(low['net']))) if low else 'none'))
    return good, low

def rests(Jw, label):
    J, w = Jw; gr, gl, _ = relax(PG, A0, J, w); x0, xl, _ = relax(PX, A0, J, w); ok = True
    for nm, q, l, want in (('ground', gr, gl, []), ('X0', x0, xl, X0SET)):
        i, z, ev = index_zero(q, J, w); s = dset(q); ok &= (s == want and i == 0 and z == 1)
        print('  %s %-6s set %-18s E %.12f  index %d zero %d  lam_min %.9f  relax labels %s'
              % (label, nm, s, energy(q, A0, J, w), i, z, ev[np.abs(ev) > 1e-9].min(), fmt(as_dict(l))))
    return gr, x0, ok

G = np.load(OUT + 'GROUND_chiralA_H05.npy'); X0 = np.load(OUT + 'PARKED_2x2.npy')
PLAIN, CARD = setting('plain'), setting('card')

print('\n=== stop check 1: plain rests (record: ground -203.646752981726, 2x2 rest -200.455810878647)')
PG, gl, _ = relax(G, A0, *PLAIN); PX, xl, _ = relax(X0, A0, *PLAIN)
s1 = True
for nm, q, ref, want in (('ground', PG, -203.646752981726, []), ('X0', PX, -200.455810878647, X0SET)):
    i, z, ev = index_zero(q, *PLAIN); E = float(energy(q, A0, *PLAIN))
    ok = abs(E - ref) < 1e-9 and dset(q) == want and i == 0 and z == 1; s1 &= ok
    print('  plain %-6s set %-18s E %.12f  gap to record %+.1e  index %d zero %d  lam_min %.9f  %s'
          % (nm, dset(q), E, E - ref, i, z, ev[np.abs(ev) > 1e-9].min(), 'PASS' if ok else 'FAIL'))
if not s1: print('STOP: stop check 1 failed'); sys.exit(1)

print('\n=== stop check 2: integrator, card w = 1, against the sealed T = 0 check (t 69.310 and 1371.285)')
CG, _, _ = relax(G, A0, *CARD)
RC = one_clock(CG, *CARD); show_clock(RC, '  card w = 1, dt 0.005')
ev_ok = (len(RC['events']) == 2 and RC['events'][0].startswith('step 13862 t 69.310 write H(9,0) k=-1, H(10,0) k=+1 (MULTI)')
         and RC['events'][1].startswith('step 274257 t 1371.285 erase H(9,0) k=+1, H(10,0) k=-1 (MULTI)'))
print('  stop check 2: %s' % ('PASS' if ev_ok and landing(RC) == 'Same' else 'FAIL'))
if not (ev_ok and landing(RC) == 'Same'): print('STOP: stop check 2 failed'); sys.exit(1)

print('\n=== stop check 3: climb method (record saddles: plain -200.455400574837, card -200.028618745400)')
good_p, low_p = search(PX, PG, *PLAIN, 'plain')
CX, _, _ = relax(X0, A0, *CARD)
good_c, low_c = search(CX, CG, *CARD, 'card')
hit_p = any(abs(q['E'] + 200.455400574837) < 1e-9 for q in good_p); hit_c = any(abs(q['E'] + 200.028618745400) < 1e-9 for q in good_c)
climb_ok = hit_p and hit_c
print('  plain record saddle found: %s; card record saddle found: %s; stop check 3: %s' % (hit_p, hit_c, 'PASS' if climb_ok else 'FAIL (no climb is read)'))
R_U = low_c['climb'] if climb_ok else None

print('\n=== stage 2: write, hold and erase on plain FFXY (w = 0), T = 0')
RP = one_clock(PG, *PLAIN); show_clock(RP, '  plain, dt 0.005')
W2 = landing(RP); print('  STAGE 2 READING: %s' % W2)
print('  readings (cannot change stage 2):')
RP2 = one_clock(PG, *PLAIN, dt=0.0025, scale=2); show_clock(RP2, '  plain, dt 0.0025')
for s, nm, p0 in ((-1, 'write from the plain ground', PG), (+1, 'erase from the plain 2x2 rest', PX)):
    q, lab, log = quasi_static(p0, s, *PLAIN)
    print('  quasi-static N = 24, %s -> set %s, E %.12f, net %s; %s' % (nm, dset(q), energy(q, A0, *PLAIN), fmt(lab), '; '.join(log)))

verdict = None
if W2 == 'Miss':
    verdict = 'Drawing-dependent. The pump\'s write needs the parking term. (Stage 3 not run, per the order.)'
else:
    print('\n=== stage 3: junction lock at J = 2 on bonds 18, 20, 21, 285 (verdict setting)')
    J2 = setting('plain_lock', 2.0)
    gJ, xJ, rest_ok = rests(J2, 'J=2.0')
    print('  J-X0 released to J = 1 -> set %s' % dset(relax(xJ, A0, *PLAIN)[0]))
    RJ = one_clock(gJ, *J2); show_clock(RJ, '  J = 2, dt 0.005')
    pass_a = rest_ok and RJ['classes'] == RP['classes'] and RJ['net'] == RP['net']
    print('  (a) the pump passes the lock: %s' % pass_a)
    c = None; R_L = None
    if climb_ok:
        good_j, low_j = search(xJ, gJ, *J2, 'J=2.0'); c = low_j['climb'] if low_j else None
        CL = setting('card_lock', 2.0); gL, _, _ = relax(G, A0, *CL); xL, _, _ = relax(X0, A0, *CL)
        print('  card w = 2: X0 rest set %s E %.12f; ground E %.12f' % (dset(xL), energy(xL, A0, *CL), energy(gL, A0, *CL)))
        good_l, low_l = search(xL, gL, *CL, 'card w=2'); R_L = low_l['climb'] if low_l else None
    print('  (b) c(J=2) = %s   R_U = %s   R_L = %s' % (*(('%.9f' % v) if v is not None else 'unread' for v in (c, R_U, R_L)),))
    if not pass_a: verdict = 'Generic write, drawing-dependent hold. The junction lock blocks or bends the pump.'
    elif c is None or R_U is None or c < R_U: verdict = 'Generic write, drawing-dependent hold. The junction lock doesn\'t reach even the card\'s unlocked hold.'
    elif R_L is None or c < R_L: verdict = 'Generic write, partly generic hold.' + (' (R_L unread.)' if R_L is None else ' The junction lock replaces the parking term but not the card\'s lock.')
    elif W2 == 'Same': verdict = 'Generic. The parking term is not needed.'
    else: verdict = 'Generic, by another route.'
print('\n=== VERDICT (from CRITERIA_plain_ffxy.md, 8264f158...): %s' % verdict)

if W2 != 'Miss':
    print('\n=== readings at J = 1.5 and J = 4 (cannot change the verdict)')
    for Jv in (1.5, 4.0):
        JJ = setting('plain_lock', Jv); g_, x_, ok_ = rests(JJ, 'J=%.1f' % Jv)
        R_ = one_clock(g_, *JJ); show_clock(R_, '  J = %.1f, dt 0.005' % Jv); print('  J = %.1f lands: %s' % (Jv, landing(R_)))
        if climb_ok and dset(x_) == X0SET: search(x_, g_, *JJ, 'J=%.1f' % Jv)
        elif climb_ok: print('  J = %.1f: the plain 2x2 does not stay a rest under the lock, so no climb is read' % Jv)
print('\nwall %.0f s' % (time.time() - T_START))
