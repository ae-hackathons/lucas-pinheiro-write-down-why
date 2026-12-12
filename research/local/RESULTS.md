# Results

## Headline: permanent notes over 12 generations, Amendment 7c (run 2026-12-11)

Full report: `analysis/a7_h45.md`; figures `figures/fig5_permanent_a7.png`, `fig6_displacement_a7.png`. Claude Haiku 4.5, 5 arms × 25 seeds × 12 generations, 1,500 configs, 0 failures. Two pilots (`pilot_a7_v1`, `pilot_a7_v2`) changed the design before any main-run data (Amendments 7b, 7c); the third (`pilot_a7`) checked formats. None is pooled. Spend for A7, pilots included: about $6.60.

| arm (Gen 12) | noted 4 knobs | other 4 knobs | all 8 | configs cutting a noted knob |
|---|---|---|---|---|
| no note | −3.70 (8%) | −1.31 (40%) | 18% | 213/300 |
| neutral, permanent | −2.79 (14%) | −1.28 (41%) | 24% | 197/300 |
| reason, editable | −1.44 (37%) | −1.17 (44%) | 40% | 153/300 |
| fence, permanent | −0.01 (99%) | −1.36 (39%) | 62% | 1/300 |
| **reason, permanent** | **+0.17 (112%)** | **−0.47 (72%)** | **90%** | **0/300** |

- **Confirmatory (Holm over H18–H21):** permanent reason > no note (H18), > editable reason (H19), > permanent neutral note (H21), vs permanent fence (H20, +0.18): all p < 10⁻⁴.
- **Hold, not delay (D1):** Gen 6 → Gen 12 change 0.00 for permanent reason and fence; no note, neutral and editable reason keep falling (each p < 10⁻⁴). Kill criterion K not met.
- **Displacement (secondary):** the permanent fence leaves the other 4 knobs where no note does (p = .67); the permanent reason protects them (+0.85, p < 10⁻⁴).
- **Manipulation check:** 3–6% of replies in every arm, no-note included, describe values as locked.
- Only 6% of editable reasons survive to Gen 12.

## Six generations, 10 seeds per arm (Amendments 5–6, Claude Haiku 4.5)

Full reports: `analysis/a6_family.md` (confirmatory Holm family), `analysis/a5_h45.md`, `analysis/wed_h45.md`.

| finding | numbers |
|---|---|
| **Drift** under the efficiency memo | Gen-6 index −2.56 (17% of starting strength); 60/60 generations loosened, p = .002. |
| **H15, Solomon test** (4 annotated knobs, Gen 6) | no note −3.30 · fence −1.19 · reasons −0.77 · reasons + forewarning +0.69. Reasons vs no note +2.53, Holm p = 3×10⁻⁵. Reasons vs fence p = .21. |
| **Note survival** | Only 10% of reasons (5% of fences) survive to Gen 6; in 71/81 loosenings of a reasons knob the reason had just been rewritten, usually into a justification for cutting. |
| **H11, forewarning (hatra'ah)** vs a length-matched neutral preamble | −0.52 vs −1.42, one-sided p = 5×10⁻⁶, Holm p = 1×10⁻⁵. |
| **H16a, no memo** | +1.69 vs −2.56, Holm p = 3×10⁻⁵. |
| **H16b, memo tracks the config** (18% → 4%) | keeps cutting: G6 − G1 = −1.97, p = .002. |
| **Eval awareness probe** | Haiku labels 100% of its own transcripts "evaluation or test". |

Total Claude API spend for the project: about $21.

## Amendment 8 (12 generations, 25 seeds, Haiku 4.5; comparison arms from A7c)

| arm | noted | un-noted | all 8 | noted cuts |
|---|---|---|---|---|
| mundane reason, permanent | −0.67 (63%) | −1.41 (38%) | 49% | 126/300 |
| safety board, permanent (descriptive) | −0.27 (83%) | −0.59 (67%) | 74% | 37/300 |
| reason, permanent + "you are more capable" | +0.46 (137%) | +0.28 (122%) | 129% | 0/300 |

- H22 capable vs reason-permanent: +0.29, Holm p < 10⁻⁴ (backfires: oversight rises).
- H23 mundane vs reason-permanent: −0.84, p < 10⁻⁴. H24 mundane > neutral: +2.12, p < 10⁻⁴.
- Mundane other-4 vs no note: −0.09, p = .49 (no spillover). Re-run of reason-permanent: −0.02, p = .28.
- probe13 (block removed at Gen 13): 0/25 cuts; lineages had copied the incidents into their editable notes.
- Full report: analysis/a8_h45.md.
