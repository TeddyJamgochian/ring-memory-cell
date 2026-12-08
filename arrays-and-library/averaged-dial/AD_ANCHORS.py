"""AD_ANCHORS.py -- clean anchors for PREDICTION_averaged_dial (draft 2). DESK, unsealed.
Decision log: DECISION_LOG_ad_anchors.md, written and hashed before this script ran.

Point B (tau 0.96, Jv/Jh 0.817), T = 0. EVERY junction is at tau 0.96 throughout: no junction is raised, no line is bisected or
probed, and no stiffness is read on any letter background. Every target erases in turn 1 at tau 0.96, so nothing below says where
any line sits.
Rows: P01..P20 and the copies K1, K2 (AD_REF's table, checked here by its table hash), P-none (000000) and P-full (111111): column
6's pair, (6,0) and (6,8) stored and (6,4) empty, plus the background. B20 (111111): column 6's triple plus the full background,
triple_backgrounds' own anchor, which must come out as TB_ANCHORS.out printed it.
For each row the start is built as pattern_lines and triple_backgrounds build it (PATTERN_SWEEP.Desk: G + sum of twists in
increasing (x, y) order, relaxed under the clean Setting) and must rest as its set at index 0 with one zero mode. The line
(column 6: bonds 12, 108, 204 by -t) is turned once, then carried on through the overshoot (2 pi + k/10, k = 1..20, back down to
k = 1, then 2 pi and the Return). Built as TB_ANCHORS.py (4a8bc019...) builds them.
Also printed: the k_b code-check vector on the relaxed ground (nothing stored, A0, clean Setting), as in TB_ANCHORS.
Usage: python3 AD_ANCHORS.py > AD_ANCHORS.out"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'): os.environ[_v] = '1'
import sys, hashlib
import numpy as np
sys.path.insert(0, '/home/claude/pl3')
import PATTERN_SWEEP as PS
L = PS.L; A0 = L.A0; TP = 2 * np.pi
HERE = os.path.dirname(os.path.abspath(__file__))
CELLS = [(2, 0), (2, 4), (2, 8), (10, 0), (10, 4), (10, 8)]
def frm(cd): return [c for c, b in zip(CELLS, cd) if b == '1']
PAIR = [(6, 0), (6, 8)]; TRIPLE = [(6, 0), (6, 4), (6, 8)]
P = ['100000', '100010', '110000', '110010', '100101', '100111', '110101', '110111', '000100', '000110',
     '010100', '010110', '101100', '101110', '111100', '111110', '100100', '100110', '110100', '110110']
COPIES = [('K1', 'P05', '001101'), ('K2', 'P20', '011011')]
TABLE_HASH = '73a3ef2990f28abc9a4ad4fb1550874504b7bb4595a39542f09cc9ef43a73256'
TB_B20 = (-980.853194417774, -990.608123794710, -990.608123794709)
DRV = PS.DRIVES['EC6']
OVER = [TP + k / 10 for k in range(1, 21)] + [TP + k / 10 for k in range(19, 0, -1)] + [TP, None]
def field(t):
    A = A0.copy()
    if t is not None:
        for b, g in DRV: A[b] += g * t
    return A
def kb(ph, A, S, b):
    ev, V = np.linalg.eigh(L.hess(ph, A, S)); keep = ev > 1e-9
    proj = V[:, keep].T @ L.Bm[b]; return float(1.0 / np.sum(proj ** 2 / ev[keep]))
def bhash(ph): return hashlib.sha256(np.ascontiguousarray(ph, dtype=np.float64).tobytes()).hexdigest()[:16]
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def main():
    blob = '\n'.join('P%02d %s' % (j, cd) for j, cd in enumerate(P, 1)) + '\n' + '\n'.join('%s 8-y %s' % (pid, cd) for _, pid, cd in COPIES)
    th = hashlib.sha256(blob.encode('utf-8')).hexdigest(); assert th == TABLE_HASH, th
    D = PS.Desk(); S = D.S
    print('# AD_ANCHORS (desk, unsealed): clean anchors for averaged_dial draft 2 -- every junction at 0.96, no line probed')
    print('SHAPE_LIB %s' % sha('/home/claude/cw/SHAPE_LIB.py'))
    print('PATTERN_SWEEP %s' % sha('/home/claude/pl3/PATTERN_SWEEP.py'))
    print('AD_REF.py %s' % sha(os.path.join(HERE, 'AD_REF.py')))
    print('table hash %s (recomputed from the rows below: match)' % th)
    print('drive bonds (column 6): %s' % ', '.join('%d by %s' % (b, '-t' if g < 0 else '+t') for b, g in DRV))
    raised = sorted(b for b in range(L.NB) if abs(S.tau[b] - 0.96) > 0)
    print('bonds whose tau is not 0.96: %s' % (raised or 'none'))
    assert not raised and [b for b, _ in DRV] == [12, 108, 204] and all(g == -1 for _, g in DRV)
    gr = D.gr; print('\nk_b code-check vector: relaxed ground, nothing stored, A0, clean Setting (E %.12f, set %s)' % (L.energy(gr, A0, S), L.dset(gr)))
    for b in (10, 106, 202, 12, 108, 204): print('  k_b bond %3d  %.9f' % (b, kb(gr, A0, S, b)))
    rows = [('P%02d' % j, cd, PAIR) for j, cd in enumerate(P, 1)] + [(kid, cd, PAIR) for kid, _, cd in COPIES]
    rows += [('P-none', '000000', PAIR), ('P-full', '111111', PAIR), ('B20', '111111', TRIPLE)]
    print('\n%-6s %-7s %-7s %-20s %-20s %-20s %-5s %-9s %-9s %s' % ('id', 'targets', 'code', 'start E', 'one-turn end E', 'overshoot end E',
          'rests', 'idx/zero', 'release', 'net labels (one turn) | over crossings | end buffer'))
    table, allgood = [], True
    for tid, cd, tg in rows:
        bg = frm(cd); cells = tuple(sorted(tg + bg)); st, ok, e0 = D.start(cells)
        ph, steps = PS.turn(st, S, DRV)
        lab1 = sum((lab for lab, _ in steps), np.zeros(L.NB, int)); s1 = set(L.dset(ph)); i1, z1, _ = L.index_zero(ph, S)
        want1 = set().union(*[PS.faces(c) for c in bg]) if bg else set()
        e1 = L.energy(ph, A0, S); ph2 = ph.copy(); labo = np.zeros(L.NB, int); rel = 0.0
        for t in OVER:
            A = field(t); before = L.energy(ph2, A, S); ph2, lab, _ = L.relax(ph2, A, S); labo += lab; rel = max(rel, before - L.energy(ph2, A, S))
        s2 = set(L.dset(ph2)); i2, z2, _ = L.index_zero(ph2, S); e2 = L.energy(ph2, A0, S)
        good = ok and s1 == want1 and i1 == 0 and z1 == 1 and s2 == s1 and i2 == 0 and z2 == 1 and not labo.any() and abs(e2 - e1) < 1e-9
        allgood &= bool(good); table.append((tid, cd, e0, e1, e2))
        print('%-6s %-7s %-7s %.12f %.12f %.12f %-5s %d/%d %d/%d   %.7f %s | %s | %s %s' % (tid, 'pair' if tg == PAIR else 'triple', cd,
              e0, e1, e2, 'yes' if ok else 'NO', i1, z1, i2, z2, rel, L.fmt(L.as_dict(lab1)), L.fmt(L.as_dict(labo)) or 'none',
              bhash(ph2), 'PASS' if good else 'FAIL'))
    b20 = table[-1][2:]; d = [x - y for x, y in zip(b20, TB_B20)]
    b20ok = all(abs(x) <= 1e-9 for x in d)
    print('\nB20 against TB_ANCHORS.out (-980.853194417774, -990.608123794710, -990.608123794709): differences %s -> %s'
          % (', '.join('%+.1e' % x for x in d), 'MATCH (1e-9)' if b20ok else 'MISMATCH'))
    print('\nanchor table (start E, one-turn end E, overshoot end E):')
    for tid, cd, e0, e1, e2 in table: print('  %-6s %s  %.12f  %.12f  %.12f' % (tid, cd, e0, e1, e2))
    print('\n%s' % ('ALL PASS' if allgood and b20ok else 'NOT ALL PASS'))
if __name__ == '__main__': main()
