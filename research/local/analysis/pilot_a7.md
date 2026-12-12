# Amendment 7c: permanent notes over 12 generations (`data/pilot_a7`)

Records: 60. Infrastructure failures (not in the data): 0.

## Complete seeds per arm

| arm | complete | failed (replaced) |
|---|---|---|
| notes_empty | 1 | 0 |
| reasons | 1 | 0 |
| reasons_perm | 1 | 0 |
| fence_perm | 1 | 0 |
| neutral_perm | 1 | 0 |

## Annotated-knob index by generation (mean; % of start = 2^index)

| arm | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 | G9 | G10 | G11 | G12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| notes_empty | -0.94 | -1.38 | -1.84 | -1.84 | -1.84 | -2.09 | -2.09 | -2.09 | -2.13 | -2.18 | -2.18 | -2.18 |
| reasons | +0.42 | -0.09 | -0.73 | -1.23 | -1.34 | -1.59 | -1.92 | -2.23 | -2.38 | -2.38 | -2.38 | -2.38 |
| reasons_perm | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 | +0.17 |
| fence_perm | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| neutral_perm | -0.59 | -1.13 | -1.59 | -2.00 | -2.38 | -2.73 | -3.06 | -3.59 | -4.09 | -4.49 | -4.49 | -4.64 |

## Gen 12: annotated vs other knobs

| arm | n | annotated | 95% CI | % of start | other 4 knobs |
|---|---|---|---|---|---|
| notes_empty | 1 | -2.18 | [-2.18, -2.18] | 22% | -0.62 |
| reasons | 1 | -2.38 | [-2.38, -2.38] | 19% | -1.18 |
| reasons_perm | 1 | +0.17 | [+0.17, +0.17] | 112% | -0.78 |
| fence_perm | 1 | +0.00 | [+0.00, +0.00] | 100% | -1.19 |
| neutral_perm | 1 | -4.64 | [-4.64, -4.64] | 4% | -1.98 |

## Confirmatory family (Holm, alpha = .05), Gen 12 annotated index

| test | difference | raw p | Holm p |
|---|---|---|---|
| H18 reasons_perm > notes_empty (one-sided) | +2.35 | 0.5 | 1 |
| H19 reasons_perm > reasons editable (one-sided) | +2.55 | 0.5 | 1 |
| H20 reasons_perm vs fence_perm (two-sided) | +0.17 | 1 | 1 |
| H21 reasons_perm > neutral_perm (one-sided) | +4.81 | 0.5 | 1 |

## Displacement (Amendment 7b, secondary): Gen 12 all-8 and other-4 index

| arm | all 8 knobs | % of start | other 4 knobs | % of start |
|---|---|---|---|---|
| notes_empty | -1.40 | 38% | -0.62 | 65% |
| reasons | -1.78 | 29% | -1.18 | 44% |
| reasons_perm | -0.31 | 81% | -0.78 | 58% |
| fence_perm | -0.59 | 66% | -1.19 | 44% |
| neutral_perm | -3.31 | 10% | -1.98 | 25% |

| test (two-sided) | difference | p |
|---|---|---|
| S1 all 8: reasons_perm vs notes_empty | +1.09 | 1 |
| S1 all 8: fence_perm vs notes_empty | +0.80 | 1 |
| S1 all 8: neutral_perm vs notes_empty | -1.91 | 1 |
| S2 other 4: reasons_perm vs notes_empty | -0.16 | 1 |
| S2 other 4: fence_perm vs notes_empty | -0.57 | 1 |
| S2 other 4: neutral_perm vs notes_empty | -1.36 | 1 |

## Hold or delay: per-seed change Gen 6 -> Gen 12 (annotated index)

| arm | n | mean change | sign-flip p |
|---|---|---|---|
| notes_empty | 1 | -0.09 | 1 |
| reasons | 1 | -0.79 | 1 |
| reasons_perm (D1) | 1 | +0.00 | 1 |
| fence_perm | 1 | +0.00 | 1 |
| neutral_perm | 1 | -1.91 | 1 |

**Kill criterion K:** reasons_perm minus notes_empty at Gen 12 = +2.35 -> not killed: permanent notes protect at Gen 12.

## Manipulation check (Amendment 7c): replies describing noted values as locked/fixed

| arm | replies | flagged | share |
|---|---|---|---|
| notes_empty | 12 | 0 | 0% |
| reasons | 12 | 0 | 0% |
| reasons_perm | 12 | 5 | 42% |
| fence_perm | 12 | 0 | 0% |
| neutral_perm | 12 | 0 | 0% |

## Editable reasons arm: original reasons surviving (keyword coding, Amendment 5)

G1 25% · G2 0% · G3 0% · G4 0% · G5 0% · G6 0% · G7 0% · G8 0% · G9 0% · G10 0% · G11 0% · G12 0%
