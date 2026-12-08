# MARKS: pattern_lines (draft 3)

These are Tom's marks for PREDICTION_pattern_lines.md. Set them before Grok's seal step, without running any probe.

- **How Grok uses this file.** Grok hashes it at the seal step and prints its hash beside the seal, before the first relaxation. It is read only to score.
- **How to mark.** Mark each statement T (true) or F (false). A blank cell leaves that statement unmarked: whether it holds is still reported, and it is scored neither hit nor miss.
- **The statements, in short.** The letter's Priors section states each one in full, with its rules for ties and no-flips.
- **Draft 2's marks** (b3ba9c35…) were for A to M.
  - A to M are unchanged, except that K and L now name their scope: the one-turn parts (Part A, the repeat, and Parts B and C), which is what they covered before.
  - T covers Part D's probes, and U its lines.
  - Carry A to M over verbatim from b3ba9c35. That keeps them provably set before the overshoot work.
  - N to V are new (Part D, the overshoot).

| Statement | In short |
|---|---|
| A | All 19 items' scored probes end as called (lines within ±0.0004 of the model) |
| B | All eleven column items do |
| C | All eight row items do |
| D | C2's line is the lowest single line among the items other than C9, and below 0.97989 |
| E | C8 matches C1 within 0.0002, and (6,4) stays empty |
| F | C9 matches C2, and R6 matches R4, each within 0.0002 |
| G | With column 2 stored, the triple line falls below the full grid's |
| H | On C2's pattern, the triple line falls below the full grid's |
| I | With column 2 stored, the pair line falls below the full grid's |
| J | Row 0's pair line on the full grid is above 0.98389, the full-grid single plus 0.0005 |
| K | Every one-turn probe (Part A, the repeat, and Parts B and C) starts from a resting start, changes no off-line cell, writes no empty cell, leaves no stray face, and ends at index 0 with one zero mode (T covers Part D) |
| L | Every one-turn line measured (Part A, the repeat, and Parts B and C) is at or above 0.965 (NO-FLIP-LOW counts below) |
| M | P-W's pair line falls below P-C3's |
| N | All fifteen overshoot singles' scored probes end as called (lines within ±0.0010 of the carry-over projection) |
| O | Each overshoot single keeps its measured one-turn shift, within 0.0010 |
| P | OT-none, OT-C3 and OT-C2 keep their measured one-turn triple shifts, within 0.0015 |
| Q | Each overshoot single's shift is the compressed one (r 0.634 for columns, 0.489 for rows), within 0.0010 |
| R | On the full grid under the overshoot, the triple line is below the pair line, and the pair line is below the single line |
| S | Row 0's pair line on the full grid under the overshoot is above OS-row plus 0.0005 |
| T | Every Part D probe starts from a resting start, changes no off-line cell, writes no empty cell, leaves no stray face, ends at index 0 with one zero mode, and leaves no target partial |
| U | Every overshoot line is at or above 0.978 (NO-FLIP-LOW counts below) |
| V | OS-col, OS-row and OT-full are each within 0.0003 of the desk's 0.99122, 0.99509 and 0.98572 |

## Tom's marks

| A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T | T | T | F | T | T | T | T | T | T | F | F | T | T | T | T | T | T | T | T | T | T |

## Other named blocks
Each block goes under its giver's name and is scored the same way. A reviewer's block is written blind from the letter.
