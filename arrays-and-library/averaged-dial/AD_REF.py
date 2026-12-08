"""AD_REF.py -- the reference table for PREDICTION_averaged_dial (draft 2). Combinatorics only: no relaxation, no probe, and no
lattice file is opened or imported.
Column 6's pair: the targets (6,0) and (6,8) are always stored, and the middle line cell (6,4) is always empty. A background is any
subset of the six crossing cells (2,0), (2,4), (2,8), (10,0), (10,4), (10,8); its code is six bits in that order, 1 meaning stored.
The one map of the 3x3 cell grid that keeps the targets, the empty cell and the turned line in place is y -> 8 - y (mod 12); it swaps
the two targets. A y-shift moves the targets, and an x-reflection about column 6 swaps the turned bonds with the slip-last bonds, so
neither is a symmetry here. A two-member class is represented by its larger code.
The representatives are the letter's own: five corner patterns Q1 to Q5 in the letter's order, each with the four settings of (2,4)
and (10,4) in the order (no, no), (no, yes), (yes, no), (yes, yes). Every check below is independent of that order.
Prints: the classes; pattern_lines' five measured classes; the corner patterns; the 20 representatives with N2, Ns, N10 and Nall; the
copies; the classes not run; the strata and their pair counts; the worst-case pairs left when backgrounds drop out; the table hash."""
import itertools, hashlib

CELLS = [(2, 0), (2, 4), (2, 8), (10, 0), (10, 4), (10, 8)]
CORNERS = [(2, 0), (2, 8), (10, 0), (10, 8)]
MIDDLE = [(2, 4), (10, 4)]
def mirror(bg): return frozenset((x, (8 - y) % 12) for x, y in bg)
def code(bg): return ''.join('1' if c in bg else '0' for c in CELLS)
def frm(cd): return frozenset(c for c, b in zip(CELLS, cd) if b == '1')
def name(bg): return ', '.join('(%d,%d)' % c for c in CELLS if c in bg) if bg else 'none'
def counts(bg):
    n2 = sum(c in bg for c in [(2, 0), (2, 4), (2, 8)]); ns = sum(c in bg for c in [(2, 0), (2, 8)])
    n10 = sum(c in bg for c in [(10, 0), (10, 4), (10, 8)]); return n2, ns, n10, n2 + n10

# the mirror on the targets, the empty cell and the line
assert mirror({(6, 0)}) == {(6, 8)} and mirror({(6, 8)}) == {(6, 0)} and mirror({(6, 4)}) == {(6, 4)}

ALLBG = [frozenset(c for c, b in zip(CELLS, bits) if b) for bits in itertools.product((0, 1), repeat=6)]
classes, seen = [], set()
for bg in sorted(ALLBG, key=code, reverse=True):
    if bg in seen: continue
    cl = sorted({bg, mirror(bg)}, key=code, reverse=True); seen |= set(cl); classes.append(cl)
fixed = sum(mirror(bg) == bg for bg in ALLBG)
ones = [cl for cl in classes if len(cl) == 1]; twos = [cl for cl in classes if len(cl) == 2]
assert len(ALLBG) == 64 and len(classes) == 40 and len(ones) == 16 and len(twos) == 24 and (64 + fixed) // 2 == 40
print('# AD_REF: column 6 pair backgrounds -- targets (6,0) and (6,8), (6,4) empty; combinatorics only, no relaxation')
print('cells in code order: %s' % ' '.join('(%d,%d)' % c for c in CELLS))
print('backgrounds %d | classes %d | one-member %d | two-member %d | codes fixed by y -> 8 - y: %d | Burnside (64 + %d) / 2 = %d'
      % (len(ALLBG), len(classes), len(ones), len(twos), fixed, fixed, (64 + fixed) // 2))

MEASURED = [('P-none', '000000'), ('P-full', '111111'), ('P-C3', '111000'), ('P-C2', '100011'), ('P-W', '101010')]
def cls_of(bg): return next(cl for cl in classes if bg in cl)
print()
print("pattern_lines' five measured classes (its pair lines)")
for nm, cd in MEASURED:
    cl = cls_of(frm(cd)); assert code(cl[0]) == cd
    print('  %-6s %s  %-34s %s' % (nm, cd, name(frm(cd)), 'one-member' if len(cl) == 1 else 'two-member, with %s' % code(cl[1])))
measured = {cd for _, cd in MEASURED}
un1 = [cl for cl in ones if code(cl[0]) not in measured]; un2 = [cl for cl in twos if code(cl[0]) not in measured]
print('unmeasured classes: %d = %d one-member + %d two-member' % (len(un1) + len(un2), len(un1), len(un2)))
assert (len(un1), len(un2)) == (12, 23)

print()
print('corner patterns: the stored subset of (2,0), (2,8), (10,0), (10,8). The mirror maps corner patterns to corner patterns and')
print('leaves (2,4) and (10,4) alone, so a background is its own mirror exactly when its corner pattern is.')
cps = [frozenset(c for c, b in zip(CORNERS, bits) if b) for bits in itertools.product((0, 1), repeat=4)]
cpcl, cseen = [], set()
for cp in sorted(cps, key=code, reverse=True):
    if cp in cseen: continue
    cl = sorted({cp, mirror(cp)}, key=code, reverse=True); cseen |= set(cl); cpcl.append(cl)
cp_two = [cl for cl in cpcl if len(cl) == 2]
print('  corner-pattern classes: %d one-member, %d two-member' % (sum(len(cl) == 1 for cl in cpcl), len(cp_two)))
def members(cp):  # the four backgrounds of a corner pattern, in the letter's middle-row order
    return [frozenset(cp | {m for m, on in zip(MIDDLE, s) if on}) for s in ((0, 0), (0, 1), (1, 0), (1, 1))]
Q = [('Q1', [(2, 0)]), ('Q2', [(2, 0), (10, 0), (10, 8)]), ('Q3', [(10, 0)]), ('Q4', [(2, 0), (2, 8), (10, 0)]), ('Q5', [(2, 0), (10, 0)])]
complete = []
for cl in cp_two:
    cp = cl[0]; mem = members(cp); left = [b for b in mem if code(b) not in measured]
    q = next((qn for qn, qc in Q if frozenset(qc) == cp), 'sixth (left out)')
    if len(left) == 4: complete.append(cp)
    print('  %-17s %-26s mirror %-26s unmeasured %d of 4%s' % (q, name(cp), name(cl[1]), len(left),
          '' if len(left) == 4 else '  (measured: %s)' % ' '.join(code(b) for b in mem if code(b) in measured)))
assert sorted(map(code, complete)) == sorted(code(frozenset(qc)) for _, qc in Q)

print()
print('the 20 representatives (letter order)')
print('  %-4s %-6s %-30s %-3s %-6s %-6s %-3s %-3s %-3s %s' % ('id', 'code', 'background', 'Q', '(2,4)', '(10,4)', 'N2', 'Ns', 'N10', 'Nall'))
REPS = []
for qn, qc in Q:
    for bg in members(frozenset(qc)):
        pid = 'P%02d' % (len(REPS) + 1); n2, ns, n10, na = counts(bg); REPS.append((pid, bg))
        print('  %-4s %-6s %-30s %-3s %-6s %-6s %-3d %-3d %-3d %d' % (pid, code(bg), name(bg), qn, 'yes' if (2, 4) in bg else 'no',
              'yes' if (10, 4) in bg else 'no', n2, ns, n10, na))
reps = [bg for _, bg in REPS]
assert len(reps) == 20 and len({frozenset(cls_of(bg)) for bg in reps}) == 20
assert all(mirror(bg) != bg and code(bg) > code(mirror(bg)) and code(bg) not in measured for bg in reps)
assert {code(cls_of(bg)[0]) for bg in reps} == {code(cl[0]) for cl in un2} - {'100001', '110001', '110011'}
print('  checks: 20 distinct classes; each the larger code of a two-member class; none measured; with the sixth pattern\'s three,')
print('  they are all 23 unmeasured two-member classes')

print()
print('copies (y -> 8 - y: (6,0) and (6,8) trade places)')
COPIES = [('K1', 'P05'), ('K2', 'P20')]
copy_lines = []
for kid, pid in COPIES:
    bg = dict(REPS)[pid]; cp = mirror(bg); assert cp != bg and cls_of(cp) == cls_of(bg)
    print('  %s  copy of %s  %s -> %s  %s' % (kid, pid, code(bg), code(cp), name(cp))); copy_lines.append('%s 8-y %s' % (pid, code(cp)))

print()
print('not run')
print('  one-member unmeasured (%d): %s' % (len(un1), ', '.join(code(cl[0]) for cl in un1)))
print('  sixth corner pattern, unmeasured (3): 100001, 110001, 110011')
print('  measured by pattern_lines (5): %s' % ', '.join(cd for _, cd in MEASURED))

print()
cnt = {pid: counts(bg) for pid, bg in REPS}; ids = [pid for pid, _ in REPS]
def strata(key):
    st = {}
    for pid in ids: st.setdefault(key(cnt[pid]), []).append(pid)
    return st
def npairs(st): return sum(len(v) * (len(v) - 1) // 2 for v in st.values())
S = strata(lambda c: (c[0], c[1]))
print('strata by (N2, Ns)')
for k in sorted(S): print('  N2 %d Ns %d: %-36s %2d backgrounds, %2d pairs' % (k[0], k[1], ' '.join(S[k]), len(S[k]), len(S[k]) * (len(S[k]) - 1) // 2))
same_all = [(a, b) for v in S.values() for a, b in itertools.combinations(v, 2) if cnt[a][3] == cnt[b][3]]
assert all(cnt[a][2] == cnt[b][2] for a, b in same_all)
print('pairs inside strata by (N2, Ns): %d | by N2 alone: %d | by Ns alone: %d' % (npairs(S), npairs(strata(lambda c: c[0])), npairs(strata(lambda c: c[1]))))
print('pairs inside (N2, Ns) strata that also share Nall (and so N10): %d: %s' % (len(same_all), ', '.join('%s/%s' % p for p in same_all)))
print('N10 inside the two six-member strata: %s' % ' | '.join(' '.join('%s:%d' % (p, cnt[p][2]) for p in S[k]) for k in sorted(S) if len(S[k]) == 6))
print('group sizes: N2 %s | Ns %s | N10 %s | Nall %s' % tuple(
    ' '.join('%d:%d' % (k, len(v)) for k, v in sorted(strata(f).items())) for f in (lambda c: c[0], lambda c: c[1], lambda c: c[2], lambda c: c[3])))
worst = []
for k in range(0, 6):
    worst.append(min(npairs({s: [p for p in v if p not in drop] for s, v in S.items()}) for drop in map(set, itertools.combinations(ids, k))))
print('pairs left inside (N2, Ns) strata when k backgrounds drop out, worst case: %s' % ' | '.join('k=%d %d' % kv for kv in enumerate(worst)))
assert npairs(S) == 34 and worst[:4] == [34, 29, 24, 20]

blob = '\n'.join('%s %s' % (pid, code(bg)) for pid, bg in REPS) + '\n' + '\n'.join(copy_lines)
print()
print('table hash: the 20 lines "Pnn CODE" in id order, then %s, joined by "\\n", no newline at the end, UTF-8:' % ' and '.join('"%s"' % l for l in copy_lines))
print('  %s' % hashlib.sha256(blob.encode('utf-8')).hexdigest())
print('ALL PASS')
