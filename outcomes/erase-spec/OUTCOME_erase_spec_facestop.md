# OUTCOME — erase_spec

## Readings declared before the run

These readings were declared before the seal. This run uses them.

1. "Within" 0.0005, 0.002, and 0.003 includes the endpoint: the absolute difference is <= the band. Fate comparisons stay strict >.
2. Equal slip-last values are ordered by increasing Y when a rank is reported. A tie does not put one of two equal cells in the called set and the other out.
3. The return test subtracts the phase at site 0 and wraps the difference into (-pi, pi].
4. A cancel is a bond with a nonzero label on some rung and a zero net. The lost-cell side, loss rung, and bonds are the reader copied from the sealed tau_point script.
5. A PRED line uses the letter's example fields. Each tau is printed with %.17g. PRED-HASH is the SHA-256 of those lines joined by a newline, with no trailing newline.
6. Statement E is scored by the reading fixed in the letter: no run is Unclassified, and no off-line cell is CHANGED. A stray face outside the nine cells is reported as Stray.
7. A designed row whose start does not rest fails J or K. Designed rows have no left-out list.
8. A Letter 0 stop ends the file INCONCLUSIVE, and the draws do not start.
9. The settings check and the clean row run once.
10. Letter 2 recomputes the whole PRED block. The flag's word "part" is not the text this run follows.
11. DR6 relaxes G under its own Setting so the return test has that row's G. That is one relaxation past the table's one start.
12. Table gaps. These files sit beside the library. The check opens them. The letter's hash table does not list them. PLAIN_FFXY_PROBE.py f02d5d4afe866626127cdce16144bc465865138215b350a4bae640e24ab1915a. PARKED_2x2.npy 2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857.

The credit is blended: Tom's direction, including the hold-versus-slip letter on fresh seeds with sizes from 0.20 to 0.40 and every cell's fate written before the run, counting by event, the call to test the joint assumption before sealing, his checks of every desk zip against the raw job lines, his weighing of the triple line for a fab, the two untested areas (mixed levels across a column's three cells, and the row band from 0.9828 to 0.9833), the swap of draft 1's 0.20 set for a 0.30 set whose physical columns share an offset, and his check of draft 2; Elsa's desk checks (role ray scans, joint check and sweeps, anchors), the rule as stated, the correlated set's draw model, the line allowances' calibration, and this text; Grok's tau_point run and its outcome, which this builds on; and the reviewers' notes on the earlier desk checks. It builds on tau_point (seal d7784c7d…ee33, outcome 6ee353f3…4d74), pattern_write (seal 959a3f19…85d3, outcome 8a53ec01…2ca8) and the v2 draw rule (78664457…4bc9). Grok hashes this file before the script's first relaxation, and that hash is both the seal and the root of every seed.

Seal 973b7fe367175037f5eba53cee073c0e9633c81cea5a4ed47a4b65d4a7563c21
Marks 385051d2e0b3c202d84b211ea5c5bd35052ee906844d9daa9ccd58001f8e2cf6
Verdict INCONCLUSIVE
Wall 234.950 s
ET 2026-11-30 17:08:38 -05:00
Relaxations 0
STOP faces (2, 4)
Python 3.12.10
NumPy 2.5.3
Library ALL PASS   wall 235 s
SCRIPT bef9f250b053ca2efd267b3518639149e601e7aa386091f4991bc2a947d170c8
TAU_POINT SCRIPT ad2321b4385e0c7fa1add1787c8eeb6ef8ded40b5f51e2f5dffc69429c3778e8
DR6 extra G relaxations 0

## Letter 0

## Letter 3
VERDICT INCONCLUSIVE
LETTER2 PASS

## What each answer means (named before the run)
- **A, B and C holding.** On fresh τ-only draws to size 0.40, with the junctions either independent or sharing a column offset, the line erase at point B ends as the rule calls, within line counts that the desk scans' measurement width alone would rarely exceed (CAL_ALLOWANCES.out). A miss on A, B or C says the spec is off by more than the scans could resolve, or is missing a part; D, F and M say which.
  - **Missing:** the differing cells say where. Each one's v_j − L_j or τ − 0.9833 says whether it sits at a line or far from one.
  - If A misses while B and C hold, the shared offset added the errors. The rank of each differing cell says whether the triple line was involved.
- **D holding.** The rule's only errors are within 0.0005 of a line, where the scans' step and the turned junction's shift already leave room.
  - **Missing:** a cell more than 0.0005 from every line went the other way. Something the rule leaves out moved it: another junction of the cell or line, another line's cells, or the stored pattern.
- **E holding.** Turning one line in the erase sense never touched a cell off that line, in any set.
- **F holding.** The pair and triple lines found on E-C6's clean row hold on fresh draws, with unequal levels and on all three columns, wherever a line is decided clearly (more than 0.0005 from every line).
  - **Missing:** the joint lines sit somewhere else on spread draws. The listed lines say whether they sit higher or lower.
- **G holding.** The counting part of the spec is needed: without it, more column cells would be called wrong.
  - **Not scorable:** the draws never put two or three column cells between the lines, so the joint part was not tested by the draws. J still tests it on the designed rows.
- **H holding.** Within this letter, the row erase does not depend on whether the rest of the grid is stored. Only two patterns are compared: D1 1111 and D0 1100.
- **I holding.** The new lines, column 2 and row 8, follow the rule as the old lines do. The full grid is symmetric under a shift by four sites, so a miss here would point at something the shift does not carry.
- **J holding.** Mixed levels in a column follow the counting rule:
  - a stiff top cell does not pull a second cell at 0.9740 into holding (DC1);
  - one stiff cell plus two cells between the triple and pair lines hold together (DC2), and they do not when the two are under the triple line (DC3);
  - an unequal triple holds or slips on its lowest cell's side of the triple line (DC4 and DC5);
  - unequal pairs, columns 2 and 10, and the single line on column 2 behave as on column 6;
  - the turned junction and the verticals do not move a call made 0.0014 or more from the line (DI1, DI2).

  **Missing:** the rows that fail say which part of the counting rule is wrong. If DC1 fails, a stiff top cell pulls the pair line lower than the 0.97562 seen with the top cell at 0.9810.
- **K holding.** The row band 0.9828 to 0.9831 shows no joint effect: pairs and triples there, on all three rows and with only row 0 stored, all erase. Stiff cells do not pull cells in the band into holding (DR7, DR8), and row 8's single line sits where row 0's and row 4's do (DR9, DR10).
  - Above 0.98312 a single cell can already fail (the scans' bracket runs to 0.98344), so the designed rows probe the band only up to 0.9831. The rest of it is the single line's own uncertainty, and it lies inside the near band.
  - **Missing:** rows have a joint effect too, in a band the joint check did not reach.
- **L holding.** More spread never turns a cell that held back into one that slips.
- **M holding.** The draws place the triple line within 0.0005 of 0.9691, for lowest cells next to every mix of levels the three sets produced, most of them from C 0.30. By the plain map's arithmetic, that is the line a fab meets first at tight spread.
  - **Missing:** the exceptions say which side.
    - Lowest cells that held below 0.9686 put the line lower, or show it moving with the other two cells' levels; DC13 and DC14 bear on this.
    - Lowest cells that slipped above 0.9696 put it higher.
- **C 0.30's correlation of 0.5** is a design choice, made to put many lines near the triple line. It is not a claim about any process's correlation.
- **If C 0.30's PRED count of lowest cells within 0.002 of 0.9691 is under 6,** the set put fewer lines near the triple line than designed, and M rests mostly on I 0.30 and I 0.40. Letter 3 says so, whatever M reads.
- **DX1 and DX2 (readings).** How far a weak turned junction (0.93) moves each line. A NOT ERASED fate in either says that, at that level, the spec's one-junction form errs on the side of calling a cell erased.
- **For a fab.** These answers place the lines, count where each one bound on these draws, and say whether one junction per cell is enough to call a cell's fate. The triple line sits 0.0091 above the nominal τ. Whether a process can hold it, and what any answer means for a built device, is Tom's reading after the run. Nothing here is a device result.

Nothing here is a device result.
