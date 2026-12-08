"""SHAPE_LIB_CHECK.py -- checks SHAPE_LIB.py at this desk before the night package goes out. Known answers only.
(1) For cosine and card settings, SHAPE_LIB's energy, gradient and Hessian equal the probe's, bit for bit.
(2) The tau and beta shapes: gradient against central differences of the energy, Hessian against central differences of
    the gradient, U''(0) = 1, and each shape's pi cost against a cosine's.
(3) This morning's anchors, each within 1e-9: plain rests, the card's T = 0 check, four climbs and the J = 1.5 identity.
(4) The pump at every wire site writes its own 2x2 from the card ground at the 120 ramp.
(5) The new tools on known answers: lm_critical and profile at the plain saddle, low_mode at the plain rests.
No noise, no rate, no barrier."""
import hashlib, io, contextlib, time, sys, os
OUT = os.path.dirname(os.path.abspath(__file__)) + os.sep     # the folder this file sits in
T0 = time.time()
for f in ('SHAPE_LIB.py', 'SHAPE_LIB_CHECK.py', 'PLAIN_FFXY_PROBE.py', 'drawing_card_v2.py', 'GROUND_chiralA_H05.npy', 'PARKED_2x2.npy'):
    print('%-22s %s' % (f, hashlib.sha256(open(OUT + f, 'rb').read()).hexdigest()))
sys.path.insert(0, OUT)
import numpy as np
import SHAPE_LIB as L
print('Python %s, NumPy %s' % (sys.version.split()[0], np.__version__))
src = open(OUT + 'PLAIN_FFXY_PROBE.py', 'rb').read()
assert hashlib.sha256(src).hexdigest() == 'f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a'
P = {}
with contextlib.redirect_stdout(io.StringIO()):
    lib = src.decode().split("G = np.load(OUT + 'GROUND_chiralA_H05.npy'); X0 = np.load(OUT + 'PARKED_2x2.npy')\nPLAIN, CARD")[0]
    lib = lib.replace("OUT = '/mnt/user-data/outputs/'", "OUT = %r" % OUT, 1)     # declared: the probe's folder line points here
    exec(lib, P)
G = np.load(OUT + 'GROUND_chiralA_H05.npy'); X0 = np.load(OUT + 'PARKED_2x2.npy')
ok_all = True
def check(name, cond):
    global ok_all; ok_all &= bool(cond); print('  %-70s %s' % (name, 'PASS' if cond else 'FAIL'))

print('\n(1) cosine and card settings against the probe')
rng = np.random.default_rng(7)
for kind, v in (('plain', None), ('card', None), ('card_lock', 2.0), ('plain_lock', 2.0)):
    S = L.setting(kind, v); J, w = P['setting'](kind, v)
    ph = X0 + 0.4 * rng.standard_normal((5, L.NS)); A = L.A0.copy(); A[18] -= 1.3; A[20] += 1.3
    dg = np.abs(L.grad(ph, A, S) - P['grad'](ph, A, J, w)).max(); de = np.abs(L.energy(ph, A, S) - P['energy'](ph, A, J, w)).max()
    dh = max(np.abs(L.hess(p, A, S) - P['hess'](p, A, J, w)).max() for p in ph)
    check('%-12s grad gap %.1e, energy gap %.1e, hessian gap %.1e' % (S.name, dg, de, dh), dg == 0 and de == 0 and dh == 0)

print('\n(2) the new shapes')
for kind, v in (('tau', 0.5), ('tau', 0.9), ('tau', 0.99), ('beta', 0.1), ('beta', 0.2)):
    th = np.array([1e-4]); e = 1e-4
    upp = (L.shape_U(th + e, kind, v) - 2 * L.shape_U(th, kind, v) + L.shape_U(th - e, kind, v))[0] / e ** 2
    pic = float(L.shape_U(np.pi, kind, v) - L.shape_U(0.0, kind, v))
    print('  %s=%-5g U\'\'(0) %.6f   pi cost %.6f (cosine 2; ratio %.4f)' % (kind, v, upp, pic, pic / 2))
    for place in ('centre', 'all'):
        S = L.setting(kind, v, place); ph = X0 + 0.5 * rng.standard_normal(L.NS); A = L.A0.copy(); A[18] -= 0.7; A[20] += 0.7
        h = 1e-6; g = L.grad(ph, A, S); fd = np.zeros(L.NS); Hn = L.hess(ph, A, S); fh = np.zeros((L.NS, L.NS))
        for i in range(L.NS):
            p = ph.copy(); p[i] += h; m = ph.copy(); m[i] -= h
            fd[i] = (L.energy(p, A, S) - L.energy(m, A, S)) / (2 * h); fh[:, i] = (L.grad(p, A, S) - L.grad(m, A, S)) / (2 * h)
        check('%-14s grad vs differences %.1e, hessian vs differences %.1e' % (S.name, np.abs(g - fd).max(), np.abs(Hn - fh).max()),
              np.abs(g - fd).max() < 1e-6 and np.abs(Hn - fh).max() < 1e-6 and abs(upp - 1) < 1e-4)

print('\n(3) this morning\'s anchors')
PL = L.setting('plain'); CA = L.setting('card')
PG, _, _ = L.relax(G, L.A0, PL); PX, _, _ = L.relax(X0, L.A0, PL)
check('plain ground E %.12f (record -203.646752981726)' % L.energy(PG, L.A0, PL), abs(L.energy(PG, L.A0, PL) + 203.646752981726) < 1e-9 and L.dset(PG) == [])
check('plain X0 rest E %.12f (record -200.455810878647)' % L.energy(PX, L.A0, PL), abs(L.energy(PX, L.A0, PL) + 200.455810878647) < 1e-9 and L.dset(PX) == L.X0SET)
CG, _, _ = L.relax(G, L.A0, CA)
R = L.one_clock(CG, CA)
for e in R['events']: print('    ' + e)
check('card T = 0 check: write step 13862, erase step 274257, MULTI, sealed labels',
      len(R['events']) == 2 and R['events'][0].startswith('step 13862 t 69.310 write H(9,0) k=-1, H(10,0) k=+1 (MULTI)')
      and R['events'][1].startswith('step 274257 t 1371.285 erase H(9,0) k=+1, H(10,0) k=-1 (MULTI)') and L.landing(R) == 'Same')
quiet = lambda *a: None
anchors = (('plain', None, 0.000410304, -200.455400574837), ('card', None, 0.427165109, -200.028618745400),
           ('card_lock', 2.0, 0.979138996, -199.476618779028), ('plain_lock', 2.0, 0.134195442, -201.221300310068))
SADDLE = {}
for kind, v, climb, Es in anchors:
    S = L.setting(kind, v)
    base_g, base_x = (G, X0) if kind.startswith('card') else (PG, PX)
    g_, _, _ = L.relax(base_g, L.A0, S); x_, _, _ = L.relax(base_x, L.A0, S)
    good, low = L.search(x_, g_, S, S.name, log=quiet)
    hit = any(abs(q['E'] - Es) < 1e-9 for q in good)
    check('%-12s lowest climb %+.9f (record %.9f), saddle %.12f found %s' % (S.name, low['climb'], climb, Es, hit), hit and abs(low['climb'] - climb) < 1e-9)
S15 = L.setting('plain_lock', 1.5); g15, _, _ = L.relax(PG, L.A0, S15); x15, _, _ = L.relax(PX, L.A0, S15)
a, b, nz = L.channel_endpoints(x15, g15, 'H'); T, E, it, fm = L.neb(a, b, S15)
mx = [i for i in range(1, len(E) - 1) if E[i] >= E[i - 1] and E[i] >= E[i + 1]]
sp15 = L.newton(T[mx[0]], S15)
check('identity: J = 1.5 pair saddle %.12f (plain J = 1 value -200.455400574837)' % L.energy(sp15, L.A0, S15), abs(L.energy(sp15, L.A0, S15) + 200.455400574837) < 1e-9)

print('\n(4) the pump at every wire site, card ground, 120 ramp, then a quench')
for x in range(12):
    ph, lab, ev, bad = L.run_ramp(CG, CA, x, 'write', 24000); q, ql, s = L.quench(ph, CA)
    check('site %2d: set %-22s expected %-22s labels %s; chi failures %d' % (x, s, L.site_cells(x), L.fmt(L.as_dict(lab + ql)), bad), s == L.site_cells(x) and bad == 0)

print('\n(5) the new tools on known answers')
a, b, nz = L.channel_endpoints(PX, PG, 'H'); T, E, it, fm = L.neb(a, b, PL)
mx = [i for i in range(1, len(E) - 1) if E[i] >= E[i - 1] and E[i] >= E[i + 1]]
SP = L.newton(T[mx[0]], PL)
q, gm = L.lm_critical(SP + 0.003 * rng.standard_normal(L.NS), PL)
check('lm_critical from a nudged plain saddle: max|g| %.1e, E %.12f' % (gm, L.energy(q, L.A0, PL)), gm < 1e-9 and abs(L.energy(q, L.A0, PL) + 200.455400574837) < 1e-9)
rows, Lu = L.profile(PX, SP, PL)
lam = [r[2] for r in rows]; Em = max(r[1] for r in rows)
zc = [i for i in range(1, len(rows)) if lam[i - 1] * lam[i] < 0]
check('profile X0 -> plain saddle: highest E %.12f, force sign changes at points %s (line length %.4f)' % (Em, zc, Lu), abs(Em + 200.455400574837) < 1e-6 and len(zc) >= 1)
for nm, ph, ref in (('X0', PX, 0.038502983), ('ground', PG, 0.189468691)):
    lmin, wgt = L.low_mode(ph, PL)
    check('low_mode plain %-6s lambda %.9f (record %.9f); weight on the centre five sites %.3f' % (nm, lmin, ref, wgt), abs(lmin - ref) < 1e-8)
c = L.compliance(PG, PL, 18); m = L.margin(PG, PL, 18, +1, levels=[0.05, 0.1, 0.15, 0.2])
check('compliance and margin run (ground, bond 18): compliance %.6f; margin sweep returned %s' % (c, m), np.isfinite(c))
print('\n%s   wall %.0f s' % ('ALL PASS' if ok_all else 'NOT ALL PASSED', time.time() - T0))
