"""DESK CHECK (unsealed): the first pattern sweep. Decision log: DECISION_LOG_pattern_sweep.md (SHA-256 22d6b1cf...c5e3),
written and hashed before this script. Point B (tau 0.96, Jv/Jh 0.817), T = 0, the clean row except the junctions named.
For each job: the stored pattern varies; the erased line (row 0 by E-R0's drive, or column 6 by E-C6's) and the method stay
fixed. The target cells' slip-last tau is bisected until the bracket is 0.0001 wide or less: the level where the target's fate
flips from ERASED (below) to NOT ERASED (above). Every probe also records the other cells' fates and whether the run ends as
the pass rule says (stored line cells erased, empty line cells still empty, every off-line cell kept, index 0, one zero mode).
Built as ES_ANCHORS.py / CW_TS_ANCHORS.py build starts and turns.
Usage: python3 PATTERN_SWEEP.py W w OUTFILE   (runs jobs j with j % W == w)   |   python3 PATTERN_SWEEP.py list"""
import sys, hashlib, numpy as np
sys.path.insert(0, '/home/claude/cw')
assert hashlib.sha256(open('/home/claude/cw/SHAPE_LIB.py', 'rb').read()).hexdigest() == '1d412410f242ec034a234f651a11048fe05d76c97ce553e0ae24d9038c56de75'
import SHAPE_LIB as L
A0 = L.A0; NB = L.NB; N = 12; VB = np.arange(1, NB, 2); TP = 2 * np.pi
RUNGS = [k / 10 for k in range(1, 63)] + [TP]
H = lambda x, y: 2 * ((x % N) + N * (y % N)); V = lambda x, y: H(x, y) + 1; F = lambda x, y: (x % N) + N * (y % N)
def faces(c): X, Y = c; return {F(X - 1, Y), F(X, Y), F(X - 1, Y - 1), F(X, Y - 1)}
GX = (2, 6, 10); GY = (0, 4, 8); ALL = [(x, y) for y in GY for x in GX]
DRIVES = {'ER0': [(H(x - 1, 0), +1) for x in GX], 'EC6': [(H(6, y), -1) for y in GY]}
LINE = {'ER0': [(x, 0) for x in GX], 'EC6': [(6, y) for y in GY]}
def slip(drv, c): X, Y = c; return H(X, Y) if drv == 'ER0' else H(X - 1, Y)
JC = np.ones(NB); JC[VB] = 0.817
def setting(over):
    tau = np.full(NB, 0.96)
    for b, v in over.items(): tau[b] = v
    return L.Setting('ps', J=JC.copy(), tau=tau)
def shift(ph, dx, dy):
    out = np.empty_like(ph)
    for s in range(N * N): x, y = s % N, s // N; out[((x + dx) % N) + N * ((y + dy) % N)] = ph[s]
    return out
def tag(t): return 'Return' if t is None else ('2pi' if abs(t - TP) < 1e-12 else '%.1f' % t)
def turn(start, S, bonds):
    ph, steps = start.copy(), []
    for t in RUNGS + [None]:
        A = A0.copy()
        if t is not None:
            for b, g in bonds: A[b] += g * t
        ph, lab, _ = L.relax(ph, A, S); steps.append((lab.copy(), tag(t)))
    return ph, steps
def cname(c): return '(%d,%d)' % c
R0 = [(2, 0), (6, 0), (10, 0)]; C6 = [(6, 0), (6, 4), (6, 8)]
def r0_bg():
    bg = {'none': [], 'all': [(x, y) for x in GX for y in (4, 8)]}
    for x in GX:
        bg['own-%d' % x] = [(x, 4), (x, 8)]; bg['others-%d' % x] = [(xx, y) for xx in GX if xx != x for y in (4, 8)]; bg['half-%d' % x] = [(x, 4)]
    return bg
def c6_bg():
    bg = {'none': [], 'all': [(x, y) for y in GY for x in (2, 10)]}
    for y in GY:
        bg['own-%d' % y] = [(2, y), (10, y)]; bg['others-%d' % y] = [(x, yy) for yy in GY if yy != y for x in (2, 10)]; bg['half-%d' % y] = [(10, y)]
    return bg
def jobs():
    J = []
    for name, extra in r0_bg().items():
        for t in R0: J.append(('row', 'R0 ' + name, tuple(sorted(R0 + extra)), 'ER0', (t,), (0.978, 0.990)))
    for name, extra in c6_bg().items():
        for t in C6: J.append(('col', 'C6 ' + name, tuple(sorted(C6 + extra)), 'EC6', (t,), (0.976, 0.988)))
    full = tuple(sorted(ALL))
    for name, cells in (('C6 none', tuple(sorted(C6))), ('C6 all', full)):
        J.append(('joint', name, cells, 'EC6', ((6, 0), (6, 8)), (0.970, 0.982)))
        J.append(('joint', name, cells, 'EC6', ((6, 0), (6, 4), (6, 8)), (0.962, 0.976)))
    occ = (('R0 empty(2,0) rest-stored', tuple(sorted(c for c in ALL if c != (2, 0))), 'ER0', ((6, 0), (10, 0))),
           ('R0 empty(2,0) nothing-else', ((6, 0), (10, 0)), 'ER0', ((6, 0), (10, 0))),
           ('C6 empty(6,4) rest-stored', tuple(sorted(c for c in ALL if c != (6, 4))), 'EC6', ((6, 0), (6, 8))),
           ('C6 empty(6,4) nothing-else', ((6, 0), (6, 8)), 'EC6', ((6, 0), (6, 8))))
    for name, cells, drv, tg in occ:
        J.append(('clean', name, tuple(sorted(cells)), drv, (), None))
        for t in tg: J.append(('occ', name, tuple(sorted(cells)), drv, (t,), (0.978, 0.990) if drv == 'ER0' else (0.976, 0.988)))
    return J
class Desk:
    def __init__(self):
        self.S = setting({})
        self.gr = L.relax(np.load('/home/claude/cw/GROUND_chiralA_H05.npy'), A0, self.S)[0]
        p3 = L.relax(np.load('/home/claude/cw/PARKED_3x2_t060.npy'), A0, self.S)[0]
        At = A0.copy(); At[16] += np.pi; x = L.relax(p3, At, self.S)[0]; self.x0 = L.relax(x, A0, self.S)[0]
        self.tw = {c: shift(self.x0, c[0] - 10, c[1]) - shift(self.gr, c[0] - 10, c[1]) for c in ALL}; self.clean = {}
    def start(self, cells):
        if cells not in self.clean:
            st = L.relax(self.gr + sum((self.tw[c] for c in cells), np.zeros_like(self.gr)), A0, self.S)[0]
            i, z, _ = L.index_zero(st, self.S); want = set().union(*[faces(c) for c in cells]) if cells else set()
            self.clean[cells] = (st, set(L.dset(st)) == want and i == 0 and z == 1, L.energy(st, A0, self.S))
        return self.clean[cells]
    def probe(self, cells, drv, over):
        st0, ok0, _ = self.start(cells); S1 = setting(over); st = L.relax(st0, A0, S1)[0]; s0 = set(L.dset(st))
        want0 = set().union(*[faces(c) for c in cells]) if cells else set(); formed = s0 == want0
        ph, steps = turn(st, S1, DRIVES[drv]); s1 = set(L.dset(ph)); i, z, _ = L.index_zero(ph, S1)
        fate = {}
        for c in ALL:
            f = faces(c)
            if c in LINE[drv]: fate[c] = ('ERASED' if not (f & s1) else 'NOT-ERASED') if c in cells else ('EMPTY' if not (f & s1) else 'WRITTEN')
            else: fate[c] = 'KEPT' if (f & s1) == (f & s0) else 'CHANGED'
        line_stored = [c for c in LINE[drv] if c in cells]
        want = s0 - set().union(*[faces(c) for c in line_stored]) if line_stored else s0
        ok = formed and s1 == want and i == 0 and z == 1
        cross = ' | '.join('%s: %s' % (tg, L.fmt(L.as_dict(lab))) for lab, tg in steps if lab.any())
        stray = sorted(s1 - s0 - set().union(*[faces(c) for c in ALL]))
        return dict(formed=formed, ok=ok, fate=fate, index=i, zero=z, cross=cross, stray=stray, E=L.energy(ph, A0, S1))
def describe(r, drv):
    off = [cname(c) for c in ALL if c not in LINE[drv] and r['fate'][c] != 'KEPT']
    wr = [cname(c) for c in LINE[drv] if r['fate'][c] == 'WRITTEN']
    return 'line %s | off-line changed %s | written %s | stray %s | index %d zero %d | %s' % (
        ' '.join('%s %s' % (cname(c), r['fate'][c]) for c in LINE[drv]), ' '.join(off) or '-', ' '.join(wr) or '-', r['stray'] or '-',
        r['index'], r['zero'], 'PASS' if r['ok'] else 'FAIL')
if __name__ == '__main__':
    JOBS = jobs()
    if sys.argv[1] == 'list':
        for j, jb in enumerate(JOBS): print(j, jb[0], jb[1], jb[3], ' '.join(cname(c) for c in jb[4]))
        print(len(JOBS), 'jobs'); sys.exit()
    W, w, outf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; D = Desk()
    with open(outf, 'w') as fo:
        def say(s): fo.write(s + '\n'); fo.flush()
        for j, (kind, name, cells, drv, tg, rng) in enumerate(JOBS):
            if j % W != w: continue
            st0, ok0, e0 = D.start(cells)
            say('START job %d %s cells %s %s E %.12f' % (j, name, ' '.join(cname(c) for c in cells), 'rests' if ok0 else 'DOES-NOT-REST', e0))
            if not ok0: say('SKIP job %d start does not rest' % j); continue
            if kind == 'clean':
                r = D.probe(cells, drv, {}); say('CLEAN job %d %s %s | %s | crossings %s' % (j, name, drv, describe(r, drv), r['cross'])); continue
            def held(x):
                r = D.probe(cells, drv, {slip(drv, c): x for c in tg}); h = any(r['fate'][c] == 'NOT-ERASED' for c in tg)
                say('PROBE job %d %s %s target %s level %.6f %s | %s | crossings %s' % (j, name, drv, ' '.join(cname(c) for c in tg), x,
                    'HELD' if h else 'SLIPPED', describe(r, drv), r['cross']))
                return h
            lo, hi = rng; widened = False
            hlo, hhi = held(lo), held(hi)
            if hlo or not hhi:
                widened = True; lo, hi = 0.960, 0.998; hlo, hhi = held(lo), held(hi)
            if hlo or not hhi:
                say('LINE job %d %s %s target %s NO-FLIP in [%.3f, %.3f] (held at lo %s, held at hi %s)' % (j, name, drv, ' '.join(cname(c) for c in tg), lo, hi, hlo, hhi)); continue
            n = 0
            while hi - lo > 0.0001 + 1e-12:
                mid = (lo + hi) / 2; n += 1
                if held(mid): hi = mid
                else: lo = mid
            say('LINE job %d %s %s target %s slipped-at %.6f held-at %.6f mid %.6f%s' % (j, name, drv, ' '.join(cname(c) for c in tg), lo, hi, (lo + hi) / 2, ' (range widened)' if widened else ''))
