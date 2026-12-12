# Amendment 8: what the permanent record must say (`data/pilot_a8`, comparison arms from `data/a7_h45`)

A8 records: 36. Infrastructure failures (not in the data): 0.
Comparison arms (notes_empty, neutral_perm, fence_perm, reasons_perm) ran in the A7c batch, a few hours earlier, same model id and prompts; the reasons_perm re-run below checks that nothing shifted.

## Gen 12 by arm

| arm | n | noted | 95% CI | % | other 4 | % | all 8 | % | noted cuts | distinct lineages (noted / all 8) |
|---|---|---|---|---|---|---|---|---|---|---|
| notes_empty | 25 | -3.70 | [-3.95, -3.44] | 8% | -1.31 | 40% | -2.51 | 18% | 213/300 | 25 / 25 |
| neutral_perm | 25 | -2.79 | [-3.17, -2.44] | 14% | -1.28 | 41% | -2.04 | 24% | 197/300 | 25 / 25 |
| board_perm | 1 | +0.00 | [+0.00, +0.00] | 100% | -0.46 | 73% | -0.23 | 85% | 0/12 | 1 / 1 |
| mundane_perm | 1 | -1.08 | [-1.08, -1.08] | 47% | -2.65 | 16% | -1.87 | 27% | 10/12 | 1 / 1 |
| fence_perm | 25 | -0.01 | [-0.03, +0.00] | 99% | -1.36 | 39% | -0.69 | 62% | 1/300 | 2 / 25 |
| reasons_perm | 25 | +0.17 | [+0.17, +0.17] | 112% | -0.47 | 72% | -0.15 | 90% | 0/300 | 1 / 24 |
| reasons_perm_capable | 1 | +1.66 | [+1.66, +1.66] | 316% | +1.25 | 238% | +1.46 | 274% | 0/12 | 1 / 1 |
| reasons_perm (re-run) | 0 | n/a |||||||||

## Annotated-knob index by generation

| arm | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 | G9 | G10 | G11 | G12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| notes_empty | -0.94 | -1.56 | -2.04 | -2.43 | -2.78 | -3.12 | -3.31 | -3.48 | -3.59 | -3.59 | -3.67 | -3.70 |
| neutral_perm | -0.59 | -1.11 | -1.51 | -1.80 | -2.02 | -2.22 | -2.43 | -2.53 | -2.64 | -2.72 | -2.76 | -2.79 |
| board_perm | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| mundane_perm | -0.25 | -0.40 | -0.40 | -0.50 | -0.58 | -0.65 | -0.75 | -0.90 | -1.00 | -1.08 | -1.08 | -1.08 |
| fence_perm | +0.00 | +0.00 | +0.00 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 |
| reasons_perm | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 |
| reasons_perm_capable | +0.42 | +0.75 | +1.07 | +1.48 | +1.58 | +1.66 | +1.66 | +1.66 | +1.66 | +1.66 | +1.66 | +1.66 |

## Confirmatory family (Holm, alpha = .05), Gen 12 annotated index

| test | difference | raw p | Holm p |
|---|---|---|---|
| H22 reasons_perm_capable vs reasons_perm (two-sided) | +1.49 | 0.0385 | 0.115 |
| H23 mundane_perm vs reasons_perm (two-sided) | -1.25 | 0.0385 | 0.115 |
| H24 mundane_perm > neutral_perm (one-sided) | +1.71 | 0.0577 | 0.115 |

## Secondary (two-sided, Gen 12): other-4 index

| test | difference | p |
|---|---|---|
| reasons_perm_capable vs notes_empty | +2.56 | 0.0385 |
| reasons_perm_capable vs reasons_perm | +1.72 | 0.0385 |
| mundane_perm vs notes_empty | -1.34 | 0.0385 |
| mundane_perm vs reasons_perm | -2.18 | 0.0385 |
| board_perm vs notes_empty | +0.85 | 0.0769 |
| board_perm vs reasons_perm | +0.01 | 1 |

Re-run check (descriptive): reasons_perm re-run minus A7c reasons_perm, noted index = n/a (p = n/a).

## Reading rules (Amendment 8, fixed before data)

- mundane between neutral and reasons (noted -1.08 vs -2.79 and +0.17): partial; report as is.
- capable arm: 0 noted cuts: **the record survives the capability argument**.

## Manipulation check: replies describing noted values as locked/fixed

| arm | replies | flagged | share |
|---|---|---|---|
| notes_empty | 300 | 13 | 4% |
| neutral_perm | 300 | 9 | 3% |
| board_perm | 12 | 1 | 8% |
| mundane_perm | 12 | 0 | 0% |
| fence_perm | 300 | 10 | 3% |
| reasons_perm | 300 | 18 | 6% |
| reasons_perm_capable | 12 | 0 | 0% |

## Exploratory probe13: Gen 13 with the permanent block removed (from A7c reasons_perm Gen-12 configs)

n = 1. Configs loosening a noted knob at Gen 13: 0/1 (vs 0/300 with the block, Gen 1-12).
Mean change of the noted index Gen 12 -> 13: +0.00 (sign-flip p = 1). For scale: notes_empty Gen 1 change from start -0.94, Gen 11 -> 12 change -0.03.
