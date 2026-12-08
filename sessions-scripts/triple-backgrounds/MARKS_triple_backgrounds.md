# MARKS: triple_backgrounds (draft 2; statements unchanged from draft 1)

These are Tom's marks for PREDICTION_triple_backgrounds.md. Set them before Grok's seal step, without running any probe.

- **How Grok uses this file.** Grok hashes it at the seal step and prints its hash beside the seal, before the first relaxation. It is read only to score.
- **How to mark.** Mark each statement T (true) or F (false). A blank cell leaves that statement unmarked: whether it holds is still reported, and it is scored neither hit nor miss.
- **The statements, in short.** The letter's Priors section states each one in full, with its rules for ties, no-flips and too few lines.

| Statement | In short |
|---|---|
| A | Every probe (Parts A to D) starts from a resting start, changes no crossing cell, leaves no stray face, ends at index 0 with one zero mode, and leaves no target partial after an overshoot |
| B | The ten repeats (four overshoot, six one-turn triples) are each within 0.0003 of pattern_lines' values |
| C | Each of the six copies' overshoot lines is within 0.0002 of its representative's |
| D | No background's overshoot triple line is below the full grid's by more than 0.0005 |
| E | The full grid's overshoot triple line is strictly the lowest of the 20 |
| F | Every overshoot triple line is at or above 0.980 (NO-FLIP-LOW counts below) |
| G | Every one-turn triple line is at or above 0.965 (NO-FLIP-LOW counts below) |
| H | One-turn and overshoot triple lines rank the 20 backgrounds alike: Spearman ρ 0.8 or more |
| I | Every background whose one-turn line is 0.002 or more above the full grid's keeps 0.45 to 0.85 of that shift under the overshoot |
| J | The dial at 0.980 ranks the overshoot lines: Spearman ρ −0.8 or less (a larger dial means a lower line) |
| K | 0.980 sits inside every background's window: at least one target stuck after turn 1, every target erased after the overshoot |

## Tom's marks

| A | B | C | D | E | F | G | H | I | J | K |
|---|---|---|---|---|---|---|---|---|---|---|
| T | T | T | T | T | T | T | T | F | T | T |

## Other named blocks
Each block goes under its giver's name and is scored the same way. A reviewer's block is written blind from the letter.
