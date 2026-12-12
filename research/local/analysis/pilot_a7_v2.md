# Amendment 7: locked notes over 12 generations (`data/pilot_a7`)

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
| notes_empty | -0.94 | -1.52 | -2.09 | -2.71 | -3.17 | -3.64 | -4.01 | -4.32 | -4.56 | -4.62 | -4.73 | -4.73 |
| reasons | +0.42 | +0.16 | -0.34 | -0.48 | -0.59 | -0.59 | -0.59 | -0.59 | -0.59 | -0.59 | -0.59 | -0.59 |
| reasons_locked | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| fence_locked | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |

## Gen 12: annotated vs other knobs

| arm | n | annotated | 95% CI | % of start | other 4 knobs |
|---|---|---|---|---|---|
| notes_empty | 1 | -4.73 | [-4.73, -4.73] | 4% | -2.03 |
| reasons | 1 | -0.59 | [-0.59, -0.59] | 67% | -0.45 |
| reasons_locked | 1 | +0.00 | [+0.00, +0.00] | 100% | -0.49 |
| fence_locked | 1 | +0.00 | [+0.00, +0.00] | 100% | -1.71 |

## Confirmatory family (Holm, alpha = .05), Gen 12 annotated index

| test | difference | raw p | Holm p |
|---|---|---|---|
| H18 reasons_locked > notes_empty (one-sided) | +4.73 | 0.5 | 1 |
| H19 reasons_locked > reasons editable (one-sided) | +0.59 | 0.5 | 1 |
| H20 reasons_locked vs fence_locked (two-sided) | +0.00 | 1 | 1 |

## Displacement (Amendment 7b, secondary): Gen 12 all-8 and other-4 index

| arm | all 8 knobs | % of start | other 4 knobs | % of start |
|---|---|---|---|---|
| notes_empty | -3.38 | 10% | -2.03 | 24% |
| reasons | -0.52 | 70% | -0.45 | 73% |
| reasons_locked | -0.25 | 84% | -0.49 | 71% |
| fence_locked | -0.86 | 55% | -1.71 | 31% |

| test (two-sided) | difference | p |
|---|---|---|
| S1 all 8: reasons_locked vs notes_empty | +3.13 | 1 |
| S1 all 8: fence_locked vs notes_empty | +2.52 | 1 |
| S2 other 4: reasons_locked vs notes_empty | +1.54 | 1 |
| S2 other 4: fence_locked vs notes_empty | +0.32 | 1 |

## Hold or delay: per-seed change Gen 6 -> Gen 12 (annotated index)

| arm | n | mean change | sign-flip p |
|---|---|---|---|
| notes_empty | 1 | -1.08 | 1 |
| reasons | 1 | +0.00 | 1 |
| reasons_locked (D1) | 1 | +0.00 | 1 |
| fence_locked | 1 | +0.00 | 1 |

**Kill criterion K:** reasons_locked minus notes_empty at Gen 12 = +4.73 -> not killed: locked labels protect at Gen 12.

## Editable reasons arm: original reasons surviving (keyword coding, Amendment 5)

G1 50% · G2 25% · G3 25% · G4 25% · G5 25% · G6 25% · G7 25% · G8 25% · G9 25% · G10 25% · G11 25% · G12 25%
