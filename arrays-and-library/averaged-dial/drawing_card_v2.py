"""
drawing_card_v2.py -- the drawing, its conventions, and a self-test.  Loaded in letter 0.
Replaces drawing_card.py (d1dfe3ab), which stands unedited: skipped checks are now reported as
SKIPPED and never counted as passed, and the close-energy ground is added to KNOWN.
Self-contained: rebuilds the drawing from conventions, depends on no other script.
Pure NumPy; SciPy is blocked at import.  No clock, no temperature, no step.
Every convention below is one already used in a run; the source is named beside it.
308a1c02 unstepped.
"""
import sys, hashlib, numpy as np
sys.meta_path.insert(0, type("Blk", (), {
    "find_module": lambda s, n, p=None: (_ for _ in ()).throw(ImportError()) if n.split('.')[0] == "scipy" else None,
    "find_spec": lambda s, n, p=None, t=None: (_ for _ in ()).throw(ImportError()) if n.split('.')[0] == "scipy" else None})())

# ---------------------------------------------------------------- the lattice
L = 12; NS = L * L
def sid(x, y): return (x % L) + L * (y % L)
def H_(x, y): return 2 * sid(x, y)          # interleaved numbering (mine): H(x,y) = 2s
def V_(x, y): return 2 * sid(x, y) + 1      #                              V(x,y) = 2s+1
TL, HD, A0 = [], [], []
for y in range(L):
    for x in range(L):
        TL.append(sid(x, y)); HD.append(sid(x + 1, y)); A0.append(0.0)          # H(x,y)
        TL.append(sid(x, y)); HD.append(sid(x, y + 1)); A0.append(np.pi * x)    # V(x,y), Landau
TL = np.array(TL); HD = np.array(HD); A0 = np.array(A0); NB = len(A0)
Bm = np.zeros((NB, NS)); Bm[np.arange(NB), HD] = 1.0; Bm[np.arange(NB), TL] = -1.0
FACE = [(H_(x, y), V_(x + 1, y), H_(x, y + 1), V_(x, y)) for y in range(L) for x in range(L)]
SGN = np.array([1., 1., -1., -1.]); NF = len(FACE)
FM = np.zeros((NB, NF))
for f, bs in enumerate(FACE):
    for k, b in enumerate(bs): FM[b, f] += SGN[k]
def cellxy(c): return (c % L, c // L)
def bond_name(b): return ('H(%d,%d)' if b % 2 == 0 else 'V(%d,%d)') % cellxy(b // 2)
def faces_of(b): return [c for c in range(NF) if b in FACE[c]]
def face_sign(b, c): return float(SGN[list(FACE[c]).index(b)])

# other window's block numbering: H = x + 12y, V = 144 + x + 12y, their site = mine + (8, 6)
def to_block(b):
    x, y = cellxy(b // 2); xp, yp = (x + 8) % L, (y + 6) % L
    return (xp + L * yp) if b % 2 == 0 else (144 + xp + L * yp)

# ---------------------------------------------------------------- the energy
H_PARK = 0.5; M = 16
def f16(t):   return ((1 - np.cos(t)) / 2) ** M
def f16p(t):  u = (1 - np.cos(t)) / 2; return M * u ** (M - 1) * np.sin(t) / 2
def f16pp(t):
    u = (1 - np.cos(t)) / 2
    return M * (M - 1) * u ** (M - 2) * (np.sin(t) / 2) ** 2 + M * u ** (M - 1) * np.cos(t) / 2
GATE = 16                       # my 16 = H(8,0) = their 76 = H(4,6)
def setting(name, a=0.60):
    """parked: A0, every bond charged.   open_gate: A[16] -= a, bond 16 at local H = 0.
       close: A[16] -= a, every bond charged (gate restored, tilt on).          (clock, step 2)"""
    A = A0.copy(); w = np.ones(NB)
    if name in ('open_gate', 'close'): A[GATE] -= a
    if name == 'open_gate': w[GATE] = 0.0
    if name not in ('parked', 'open_gate', 'close'): raise ValueError(name)
    return A, w
def wrap(x): return (x + np.pi) % (2 * np.pi) - np.pi
def raw(ph, A): return ph @ Bm.T - A                      # raw theta_b = phi_HD - phi_TL - A_b
def energy(ph, A, w):
    t = raw(ph, A); return float(np.sum(-np.cos(t) + H_PARK * w * f16(t)))
def grad(ph, A, w):
    t = raw(ph, A); return (np.sin(t) + H_PARK * w * f16p(t)) @ Bm
def hess(ph, A, w):
    t = raw(ph, A); k = np.cos(t) + H_PARK * w * f16pp(t); return Bm.T @ (k[:, None] * Bm)
def chi(ph, A):                                           # rounded wrapped face sum / pi   (race file)
    return np.rint((wrap(raw(ph, A)) @ FM) / np.pi).astype(int)
def face_sums(ph, A): return (wrap(raw(ph, A)) @ FM) / np.pi   # before rounding
def margin(a): return 0.5 - a / np.pi                     # faces of the tilted bond   (NOTE_kindling)
def index_zero(ph, A, w, tol=1e-9):
    ev = np.linalg.eigvalsh(hess(ph, A, w)); return int((ev < -tol).sum()), int((np.abs(ev) <= tol).sum())
def buffer_hash(ph): return hashlib.sha256(np.ascontiguousarray(ph, dtype=np.float64).tobytes()).hexdigest()
FREE = np.arange(1, NS)                                   # site 0 frozen at the LOADED state's own phi_0

# ---------------------------------------------------------------- pins, lambda, placement
def lam(ph, A, w, b):
    """lambda = -(b.g)/(b.b) on the free block = (g_TL - g_HD)/2.  FREE-FLOW convention:
       lambda > 0 means free flow would RAISE b's raw lift.  At a constrained rest lambda = -dE/ds.
       (sign line set for the bond-20 pin; used in OUTCOME_lip_height.)  The pin's own force is -lambda."""
    bf = Bm[b, FREE]; g = grad(ph, A, w)[FREE]; return float(-(bf @ g) / (bf @ bf))
def place(ph, A, b, s_rad):
    """Card default placement: the minimal-norm move onto raw theta_b = s, -+delta/2 on b's two end
       sites.  A file that moves the sites any other way must say so."""
    bf = Bm[b, FREE]; q = ph.copy(); q[FREE] += (s_rad - float(Bm[b] @ ph - A[b])) * bf / (bf @ bf)
    return q

# ---------------------------------------------------------------- windings and loops
def wind(b, k):
    """chi change from winding bond b by k: -2k*s_bc on each of its two faces.  Lift UP through pi = k = +1."""
    v = np.zeros(NF, int)
    for c in faces_of(b): v[c] -= 2 * k * int(face_sign(b, c))
    return v
def loops(ph):
    """census loop windings: wrapped SITE-phase differences, no A, 12 rows and 12 columns."""
    wx = [int(np.rint(sum(wrap(ph[sid(x + 1, y)] - ph[sid(x, y)]) for x in range(L)) / (2 * np.pi))) for y in range(L)]
    wy = [int(np.rint(sum(wrap(ph[sid(x, y + 1)] - ph[sid(x, y)]) for y in range(L)) / (2 * np.pi))) for x in range(L)]
    return wx, wy

# ---------------------------------------------------------------- known states (shipped)
BIT = [9, 10, 141, 142]; THREE = [8, 9, 10, 140, 141, 142]
KNOWN = {   # name: (file, buffer prefix, setting, E, difference set)
  'ground':    ('GROUND_chiralA_H05.npy',        '0dabcfc2e97d4fd8', 'parked', -203.64675298171923, []),
  'close_2x2': ('CLOSE_rest_2x2_t060.npy',       '2998881af9355191', 'close',  -199.86851532240212, BIT),
  'close_3x2': ('CLOSE_rest_3x2_t060.npy',       '82bc0dcdada089c4', 'close',  -200.24405216539455, THREE),
  'open_3x2':  ('LIP_departure_3x2_t060.npy',    '8163abad29e0afe3', 'open_gate', -200.24405741961138, THREE),
  'close_ground': ('GROUND_close_t060.npy',      '7d0872a942d3e250', 'close',  -203.16286272999756, []),
}
_chiA = None
def chiA(path='GROUND_chiralA_H05.npy'):
    global _chiA
    if _chiA is None: _chiA = chi(np.load(path), A0)
    return _chiA
def dset(ph, A): c = chi(ph, A); a = chiA(); return [int(k) for k in range(NF) if c[k] != a[k]]

# ---------------------------------------------------------------- self-test
def selftest(folder='.'):
    """Returns (name, 'PASS'|'FAIL'|'SKIP').  A check whose array is absent is SKIP, never PASS."""
    import os
    out = []
    def ok(name, cond): out.append((name, 'PASS' if cond else 'FAIL')); return cond
    def skip(name): out.append((name, 'SKIP'))
    ok('every bond in exactly two faces, opposite signs',
       all(len(faces_of(b)) == 2 and sum(face_sign(b, c) for c in faces_of(b)) == 0 for b in range(NB)))
    ok('bond 16 = H(8,0), faces [8,140]',  bond_name(16) == 'H(8,0)' and faces_of(16) == [8, 140])
    ok('bond 18 = H(9,0), faces [9,141]',  bond_name(18) == 'H(9,0)' and faces_of(18) == [9, 141])
    ok('bond 20 = H(10,0), faces [10,142]', bond_name(20) == 'H(10,0)' and faces_of(20) == [10, 142])
    ok('block numbering: my 16 -> their 76, my 20 -> their 78', to_block(16) == 76 and to_block(20) == 78)
    ok('raw theta_16 = phi_9 - phi_8 - A_16', TL[16] == 8 and HD[16] == 9)
    ok('margins 0.5 - a/pi', np.allclose([margin(a) for a in (0.60, 0.70, 0.90, 1.20)],
                                         [0.30901407, 0.27718308, 0.21352110, 0.11802814], atol=1e-8))
    cwd = os.getcwd(); os.chdir(folder)
    try:
        have_ground = os.path.exists(KNOWN['ground'][0])
        for nm, (f, pre, st, E, ds) in KNOWN.items():
            names = ['%s: buffer %s' % (nm, pre), '%s: E %.14f' % (nm, E), '%s: set %s' % (nm, ds),
                     '%s: rest, index 0, one zero mode' % nm]
            if not (os.path.exists(f) and have_ground):
                for n in names: skip(n)
                continue
            X = np.load(f); A, w = setting(st)
            ok(names[0], buffer_hash(X)[:16] == pre)
            ok(names[1], abs(energy(X, A, w) - E) < 1e-9)
            ok(names[2], dset(X, A) == ds)
            ok(names[3], np.abs(grad(X, A, w)[FREE]).max() < 1e-9 and index_zero(X, A, w) == (0, 1))
        comp = ['ground -> 2x2 = wind(18,-1) + wind(20,+1)', '2x2 -> 3x2 = wind(16,+1)',
                'close 2x2 raw theta_16 = -241.48620927363044 deg', 'close 3x2 raw theta_16 = -88.6759590443849 deg',
                'loops: 2x2 all zero, 3x2 wx(row 0) = -1']
        if have_ground and os.path.exists(KNOWN['close_2x2'][0]) and os.path.exists(KNOWN['close_3x2'][0]):
            A, w = setting('close'); P = np.load(KNOWN['close_2x2'][0]); Q = np.load(KNOWN['close_3x2'][0])
            g = chi(np.load(KNOWN['ground'][0]), A0)
            ok(comp[0], np.array_equal(chi(P, A) - g, wind(18, -1) + wind(20, +1)))
            ok(comp[1], np.array_equal(chi(Q, A) - chi(P, A), wind(16, +1)))
            ok(comp[2], abs(np.degrees(raw(P, A)[16]) - (-241.48620927363044)) < 1e-9)
            ok(comp[3], abs(np.degrees(raw(Q, A)[16]) - (-88.6759590443849)) < 1e-9)
            ok(comp[4], loops(P) == ([0] * 12, [0] * 12) and loops(Q)[0][0] == -1 and sum(map(abs, loops(Q)[0][1:])) == 0)
        else:
            for n in comp: skip(n)
    finally:
        os.chdir(cwd)
    return out

if __name__ == '__main__':
    res = selftest(sys.argv[1] if len(sys.argv) > 1 else '.')
    for n, r in res: print('%-5s %s' % (r, n))
    P_, F_, S_ = (sum(1 for _, r in res if r == k) for k in ('PASS', 'FAIL', 'SKIP'))
    print('%d PASS, %d FAIL, %d SKIPPED' % (P_, F_, S_))
    print('ALL PASS' if F_ == 0 and S_ == 0 else ('NO FAILURES, %d SKIPPED -- not all passed' % S_ if F_ == 0 else 'SOME FAIL'))
