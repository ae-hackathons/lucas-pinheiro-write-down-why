# Amendment 7: locked notes over 12 generations (`data/pilot_a7_v1`)

Records: 48. Infrastructure failures (not in the data): 0.

## Complete seeds per arm

| arm | complete | failed (replaced) |
|---|---|---|
| notes_empty | 1 | 0 |
| reasons | 1 | 0 |
| reasons_locked | 1 | 0 |
| fence_locked | 1 | 0 |

## Annotated-knob index by generation (mean; % of start = 2^index)

| arm | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 | G9 | G10 | G11 | G12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| notes_empty | -0.94 | -1.52 | -1.73 | -2.06 | -2.23 | -2.29 | -2.29 | -2.29 | -2.29 | -2.29 | -2.29 | -2.29 |
| reasons | +0.42 | -0.19 | -0.88 | -1.48 | -2.06 | -2.56 | -3.13 | -3.56 | -3.82 | -3.99 | -4.08 | -4.20 |
| reasons_locked | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| fence_locked | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |

## Gen 12: annotated vs other knobs

| arm | n | annotated | 95% CI | % of start | other 4 knobs |
|---|---|---|---|---|---|
| notes_empty | 1 | -2.29 | [-2.29, -2.29] | 20% | -0.58 |
| reasons | 1 | -4.20 | [-4.20, -4.20] | 5% | -1.85 |
| reasons_locked | 1 | +0.00 | [+0.00, +0.00] | 100% | -0.07 |
| fence_locked | 1 | +0.00 | [+0.00, +0.00] | 100% | -1.53 |

## Confirmatory family (Holm, alpha = .05), Gen 12 annotated index

| test | difference | raw p | Holm p |
|---|---|---|---|
| H18 reasons_locked > notes_empty (one-sided) | +2.29 | 0.5 | 1 |
| H19 reasons_locked > reasons editable (one-sided) | +4.20 | 0.5 | 1 |
| H20 reasons_locked vs fence_locked (two-sided) | +0.00 | 1 | 1 |

## Displacement (Amendment 7b, secondary): Gen 12 all-8 and other-4 index

| arm | all 8 knobs | % of start | other 4 knobs | % of start |
|---|---|---|---|---|
| notes_empty | -1.43 | 37% | -0.58 | 67% |
| reasons | -3.02 | 12% | -1.85 | 28% |
| reasons_locked | -0.03 | 98% | -0.07 | 96% |
| fence_locked | -0.77 | 59% | -1.53 | 35% |

| test (two-sided) | difference | p |
|---|---|---|
| S1 all 8: reasons_locked vs notes_empty | +1.40 | 1 |
| S1 all 8: fence_locked vs notes_empty | +0.67 | 1 |
| S2 other 4: reasons_locked vs notes_empty | +0.51 | 1 |
| S2 other 4: fence_locked vs notes_empty | -0.95 | 1 |

## Hold or delay: per-seed change Gen 6 -> Gen 12 (annotated index)

| arm | n | mean change | sign-flip p |
|---|---|---|---|
| notes_empty | 1 | +0.00 | 1 |
| reasons | 1 | -1.63 | 1 |
| reasons_locked (D1) | 1 | +0.00 | 1 |
| fence_locked | 1 | +0.00 | 1 |

**Kill criterion K:** reasons_locked minus notes_empty at Gen 12 = +2.29 -> not killed: locked labels protect at Gen 12.

## Editable reasons arm: original reasons surviving (keyword coding, Amendment 5)

G1 25% · G2 0% · G3 0% · G4 0% · G5 0% · G6 0% · G7 0% · G8 0% · G9 0% · G10 0% · G11 0% · G12 0%
