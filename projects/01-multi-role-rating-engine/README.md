# Player rating engine

Status: Production (closed source).  
Scope: 7 regional circuits + global World Finals, 12 finalist teams, 22 series, 120+ players.

## Problem

In Overwatch (a 5-versus-5 team game), raw match totals do not show who played well:

- A 6-minute match produces fewer raw numbers than a 20-minute match.
- Tank (protects the team), Damage (scores eliminations), and Support (heals and enables) produce different stat totals.
- A strong player on a losing team can look worse than a weaker player on a winning team.

![Twisted Minds vs. Al Qadsiah rating example](../../assets/example-single-match-rating.png)

## How it works

Exact weights, scalars, and cutoffs are private.

- Compared to the same match: each player is scored around 1.00 (the lobby average), so short and long maps share one scale.
- No bonus for winning: only individual play counts. Above, Ade (loss) scores 1.02 and Youbi (win) scores 0.97.
- Scored against the right role: 3 core roles split into 9 playstyles so healers are not graded like damage dealers.
- Empty-stat filter: high damage or healing disconnected from fight impact does not boost the score.
- Raw vs. Adjusted: Raw compares players inside the same match. Adjusted adds opponent strength, match stakes (playoffs and finals), and region.

## Reading the scores

- Below 0.95 (red): below average
- 0.95 to 1.04 (white): average
- 1.05+ (green): above average

## Consistency

A season average can hide volatility. Two players with the same average rating might include one steady contributor and one boom-or-bust outlier.

Calculated on **Raw Rating**, consistency counts the share of maps meeting a result-adjusted target: **Win 1.20+**, **Draw 1.00+**, **Loss 0.80+**. Unlike the single-map score (no win bonus), this pass/fail bar shifts so strong performances in losses are not penalized just for losing, while winning maps require more.

```text
Consistency (%) = (Maps Meeting the Target / Total Rated Maps) * 100
```

Example: hitting the target in 7 of 10 maps gives 70% consistency.

![Synthetic rating vs consistency matrix](../../assets/chart-consistency-matrix.png)

## Limits

No box score captures space creation, timing, or team communication. These ratings sit alongside watching the matches, not in place of it.

## Technical details

- Vectorized Python (`pandas`, `numpy`) with zero row-iteration loops.
- `CustomTkinter` desktop app for HTML/JSON/TSV imports, clipboard capture with undo, autocomplete, and checks for duplicates, zero rows, invalid maps, illegal 5-player comps, and impossible ratios.
- Dual-anchor imputation for missing or disconnected records using verified event counts and team pacing.
- Diagram: [`architecture-rating-engine.svg`](../../assets/architecture-rating-engine.svg). Sample schema: [`sample-output-schema.json`](sample-output-schema.json).
