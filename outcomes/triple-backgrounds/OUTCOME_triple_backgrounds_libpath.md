# OUTCOME — triple_backgrounds

## Readings declared before the run

1. A widened bracket probes both ends again, including 0.960 when that end was already probed.
2. Inside one bisection, a halving that lands on a level already probed there reuses it. Parts A through D do not reuse each other's probes.
3. The pass rule is the letter's list. It does not add a chi-sum check.
4. Every overshoot release names its pass, up, down, 2π, or Return, along with its rung.
5. A Letter 2 buffer mismatch is printed and does not by itself fail the replay. Fates, set, net labels, and crossings must match, and B20's k_b must match to 1e-9.
6. If a Spearman rank list has no spread, ρ is undefined and that statement is not scorable.
7. If the k_b sum is 0, that value is reported as +∞ and the probe is not stopped.

Seal 3d5538fe34a23bdc826a630c187e606ad997acaaaeb87f384dde7c777d6c0c25
Marks b101fca74b83eedf5843264eef26ce4b035f919e8620c635fcf52d0425f06ce0
Verdict INCONCLUSIVE
Wall 0.280 s
ET 2026-12-01 18:58:04 -05:00
Relaxations 0
Stop library check
Python 3.12.10
NumPy 2.5.3
Threads OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
Library -
Script 502faeb1ab948854b94c785a2bddf7ca3bc1bd76a232f544f1cc2568880ce5aa
g -

## Letter 3
REP B01 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B01 not-read
REP B02 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B02 not-read
REP B03 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B03 not-read
REP B04 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B04 not-read
REP B05 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B05 not-read
REP B06 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B06 not-read
REP B07 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B07 not-read
REP B08 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B08 not-read
REP B09 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B09 not-read
REP B10 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B10 not-read
REP B11 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B11 not-read
REP B12 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B12 not-read
REP B13 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B13 not-read
REP B14 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B14 not-read
REP B15 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B15 not-read
REP B16 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B16 not-read
REP B17 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B17 not-read
REP B18 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B18 not-read
REP B19 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B19 not-read
REP B20 overshoot not-measured shift na one-turn not-measured shift na
DIALREP B20 not-read
COPY K1 not-measured beside B06 not-measured diff na
COPY K2 not-measured beside B09 not-measured diff na
COPY K3 not-measured beside B11 not-measured diff na
COPY K4 not-measured beside B16 not-measured diff na
COPY K5 not-measured beside B02 not-measured diff na
COPY K6 not-measured beside B12 not-measured diff na
SORTED 1 B01 not-measured
SORTED 2 B02 not-measured
SORTED 3 B03 not-measured
SORTED 4 B04 not-measured
SORTED 5 B05 not-measured
SORTED 6 B06 not-measured
SORTED 7 B07 not-measured
SORTED 8 B08 not-measured
SORTED 9 B09 not-measured
SORTED 10 B10 not-measured
SORTED 11 B11 not-measured
SORTED 12 B12 not-measured
SORTED 13 B13 not-measured
SORTED 14 B14 not-measured
SORTED 15 B15 not-measured
SORTED 16 B16 not-measured
SORTED 17 B17 not-measured
SORTED 18 B18 not-measured
SORTED 19 B19 not-measured
SORTED 20 B20 not-measured
LOW5 B01 B02 B03 B04 B05
REPEAT A B01 not-measured pattern 0.989711
REPEAT A B08 not-measured pattern 0.985977
REPEAT A B12 not-measured pattern 0.989336
REPEAT A B20 not-measured pattern 0.985719
REPEAT C B01 not-measured pattern 0.974961
REPEAT C B08 not-measured pattern 0.967539
REPEAT C B10 not-measured pattern 0.971445
REPEAT C B12 not-measured pattern 0.974961
REPEAT C B13 not-measured pattern 0.976289
REPEAT C B20 not-measured pattern 0.969180
RELEASEMAX none
RHOREAD min-overshoot unfinished
RHOREAD dial-oneturn unfinished
A na unfinished
B na unfinished
C na unfinished
D na unfinished
E na unfinished
F na unfinished
G na unfinished
H na unfinished
I na unfinished
J na unfinished
K na unfinished
PRIOR A not scorable mark T
PRIOR B not scorable mark T
PRIOR C not scorable mark T
PRIOR D not scorable mark T
PRIOR E not scorable mark T
PRIOR F not scorable mark T
PRIOR G not scorable mark T
PRIOR H not scorable mark T
PRIOR I not scorable mark F
PRIOR J not scorable mark T
PRIOR K not scorable mark T

## What each answer means (named before the run)
- **A holding.** The overshoot erases column 6 cleanly on every background tried, and no background leaves a target half-on.
- **B holding.** The run reproduces pattern_lines, so its lines and shifts share pattern_lines' base.
- **C holding.** The column's symmetries hold to the bisection's step, so the 20 representatives stand for all 64 backgrounds.
- **D holding.** Under the overshoot, the full grid is the column triple's worst background to within 0.0005, across all 64.
  - The column triple's erase spec under the overshoot is then one number: B20's line. That was 0.98572 in pattern_lines, about 0.0257 above the nominal τ.
  - **Missing:** pairs and singles on these backgrounds; row 0's triple; other lines; writes; speed; fab spread.
- **E holding.** The full grid is the worst background outright, not only within 0.0005.
- **F holding.** No background brings the overshoot triple line within 0.020 of the nominal τ.
- **G holding.** No background brings the one-turn triple line within 0.005 of the nominal τ. This keeps the one-turn record; the method is the overshoot.
- **H holding.** One-turn probes rank the backgrounds well enough to screen for the overshoot's worst case. They cost 65 relaxations against 106.
- **I holding.** On the triple, a shift that raises the line keeps 0.45 to 0.85 of its size under the overshoot, as the singles' raising shifts did (0.54 to 0.70). A static map that raises column lines would lean on that half of the lopsided shrink.
  - **Missing:** the lowering half. On the triple, almost every background lies above the full grid, so lowering shifts are too few and too small to score here.
- **J holding.** One probe per background, at a shared level, ranks the overshoot lines. The dial can then screen later searches (other lines, writes, the map) before any full bisection.
  - **Not holding** would mean the turned junction's side matters too much to leave out. The turned junctions' k_b, reported here, is where to look next.
- **K holding.** 0.980 sits above every one-turn triple line and below every overshoot one, so a single shared level serves the whole set.
- **For a fab.** A static trim cannot cancel a shift that changes with the stored data. If D holds, the overshoot leaves the column triple one worst case to meet. Whether a process can hold that margin, and what any answer means for a built device, is Tom's reading. Nothing here is a device result.

Nothing here is a device result.
