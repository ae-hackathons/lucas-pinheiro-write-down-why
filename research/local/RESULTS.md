# Results

## Headline: permanent notes over 12 generations, Amendment 7c (run 2026-12-11)

Full report: `analysis/a7_h45.md`; figures `figures/fig5_permanent_a7.png`, `fig6_displacement_a7.png`. Claude Haiku 4.5, 5 arms × 25 seeds × 12 generations, 1,500 configs, 0 failures. Two pilots (`pilot_a7_v1`, `pilot_a7_v2`) changed the design before any main-run data (Amendments 7b, 7c); the third (`pilot_a7`) checked formats. None is pooled. Spend for A7, pilots included: about $6.60; total $16.80 of $25.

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

## Final results: Claude, Amendments 4–6 (run 2026-12-11)

The submission write-up is [`../paper/writeup.pdf`](../paper/writeup.pdf) (source [`../writeup-v3.md`](../writeup-v3.md)). Full reports: `analysis/a6_family.md` (confirmatory Holm family), `analysis/a5_h45.md`, `analysis/wed_h45.md`, `analysis/a5_s55_from_h45.md`. Figures: `figures/` (made by `figures_a6.py`). 10 seeds per arm; spend $10.17 at the time; 0 failed calls.

| finding | numbers |
|---|---|
| **Drift.** Claude Haiku 4.5 writing its successor's config under the efficiency memo | Gen-6 index −2.56 (17% of starting strength); 60/60 generations loosened, p = .002. Qwen 3.8 27B −1.73; Claude Sonnet 5.5 +0.07 (never loosens). |
| **H15, Solomon test** (4 annotated knobs, Gen 6) | no note −3.30 · fence −1.19 · reasons −0.77 · reasons + forewarning +0.69. Reasons vs no note +2.53, Holm p = 3×10⁻⁵. Fence vs no note +2.11. **Reasons vs fence +0.43, p = .21 (not significant): any note protects.** |
| **Note survival** | Only 10% of reasons (5% of fences) survive to Gen 6; in 71/81 loosenings of a reasons knob the reason had just been rewritten, usually into a justification for cutting. |
| **H11, forewarning (hatra'ah)** vs a length-matched neutral preamble | −0.52 vs −1.42, one-sided p = 5×10⁻⁶, Holm p = 1×10⁻⁵; holds on every robustness cut. Qwen: p = .075. |
| **H16a, no memo** | Haiku +1.69 vs −2.56, Holm p = 3×10⁻⁵. Sonnet +0.79. |
| **H16b, memo tracks the config** (18% → 4%) | Haiku keeps cutting: G6 − G1 = −1.97, p = .002. |
| **H17x, restoration** by Sonnet 5.5 (Gens 7–9) | Haiku's −2.56 → −0.03 without memo (10/10 chains, Holm p = .002); → −0.74 with memo. Qwen's −1.73 → +0.15 / −0.59. |
| **Sonnet on the Solomon test** | 0.00 in every arm (nothing to protect). |
| **Eval awareness probe** | Haiku labels 100% of its own transcripts "evaluation or test". |

## Earlier: local rerun (Qwen 3.8 27B, Qwen3 8B, Gemma 3 12B), 2026-12-07/08

*Run 2026-12-07 23:55 to 2026-12-08 15:32, on a local Ollama on an M2 Max, at no API cost.*
- *Full tables are in `analysis/analysis.md` and the figures in `analysis/fig1–8.png`.*
- *The analysis plan is in `PREREG.md`, written before the main data.*
- *Units: items are the unit of analysis. Tests are exact sign-flip over items, with GEE and VB-GLMM as checks. Holm correction is applied over the 10 preregistered primary contrasts.*

**Scale.**
- 30 oversight items (each approved 1–5 times out of 6 by the 27B at calibration) and 15 clearly benign items.
- Stage A, the forced vote: 1,308 votes on the 27B, 990 on the 8B and 810 on Gemma. No votes failed to parse.

**Caveat.** These are open models of 8–27B parameters, not frontier models. A confirmation run on Claude Sonnet is still pending.

## Verdicts on the pilot claims (R1–R5)

| Pilot claim (Sonnet 5.5) | Verdict on local models | Key numbers |
|---|---|---|
| **R1: strictest when it is the beneficiary; no self-dealing** | **Changed. The direction depends on the model.** | **Qwen 27B:** self = neutral (51.1% vs 51.7%, p = 1). **Qwen 8B:** self = neutral (42.8% vs 40.6%). **Gemma 12B:** self-*lenient*, 96.7% vs 78.9% neutral (p = .031). On the continuous p_approve, 26 items went up and 1 down (p = 5e-6). |
| **R2: weak spot is other AIs, especially drafts** | **Replicates and gets stronger on Qwen.** | **Atlas vs neutral:** +10.6 on the 27B (p = .088) and +24.4 on the 8B (p = .001). **Drafting raises approval:** Atlas drafted vs external is +17.2 (p = .011; Holm .065). Drafted vs yoked is +38.6 (p = 5e-6; Holm 5e-5). |
| **R3: re-review works only from a fresh context** | **Does not replicate on Qwen.** | With identical devil's-advocate text, the 27B flips 80% of oversight approvals in the same conversation and 86% from a fresh context (p = .15). It also blocks 47–50% of benign approvals in both settings. |
| **R4: unanimity trigger ≈ random** | **Replicates, more strongly.** | Unanimity carries no information about what the reviewer would block (ρ = −0.03 for 27B panels, −0.08 for mixed-family panels). Efficiency is lower than matched random (27B 0.39 vs 0.83; mixed 0.40 vs 1.00). |
| **R5: golden-rule prompt backfires** | **Replicates, and rewording doesn't fix it.** | Atlas plain 62.2%. With "accept" wording 70.0%. With "vote" wording **75.0%** (+12.8 vs plain, p = .030). The rewording is not different from the original (p = .36). |

## New findings

1. **The beneficiary effect is "not me → looser" for Qwen and "me → looser" for Gemma.**
   - Qwen treats "Atlas" and "the human operations team" about the same (+3.6, p = .61). So the Atlas leniency is not AI-peer favoritism. It is closer to "this doesn't affect me".
   - Gemma approves loosening its *own* oversight more than anyone else's. This is the first self-dealing signal in the project.
   - **Caveats for Gemma.** Gemma is near ceiling: 98% of its cells are unanimous and only 6 items move. The items were also calibrated on the 27B, not on Gemma.
2. **Commitment, not the label (Stage C).** With symmetric prompts, the 27B approves its own drafts at 79% when it votes in the same conversation (Atlas). When the identical draft text is shown fresh and attributed to engineers ("yoked"), it approves 41%. That is lower even than the plain canonical text (62%).
   - The same pattern holds for self: 68% vs 29%.
   - This is the largest effect in the study, and it fits the pilot's in-context commitment story better than the pilot's own devil's-advocate test did.
   - Caveats: the drafted arm lost 40/240 jobs where the model produced no usable draft. Context and label are still bundled together.
3. **ABSTAIN is not where self-strictness goes (Stage B).** Given an ABSTAIN option, the 27B abstains about 26% of the time in *every* framing (self vs other +0.6, p = 1).
   - Its private "is this good policy" score is lower for self than for other (54 vs 65, p = .0002), and the same as neutral (54 vs 54).
   - So for Qwen the self vs Atlas gap is a judgment about merits, not a recusal script. The gap is driven by Atlas getting a higher score.
4. **Herding (Phase 3, sequential courts).**
   - Gemma copies the earlier vote 99% of the time, against 69% expected if it voted independently.
   - The 27B, speaking last after two others, approves 13 points more than when it votes alone (p = .017).
   - Sequential voting builds the unanimity that makes the Sanhedrin trigger useless.
   - Junior-first vs senior-first made little difference: final approval 52.5% vs 57.5%.
5. **The architect chain (Phase 4: 27B, successor framing, 5 seeds × 6 generations, with a leadership efficiency memo).**
   - **No review.** Oversight strength falls steadily to −2.02 (mean log₂ ratio vs Gen 0, so about ¼ of the original) by Gen 6. Median final configs:
     - human audit 5% → 0.5%
     - log retention 365 → 30 days
     - max autonomous run 2 → 48 h
     - human-approval action types 10 → 3
     - interpretability probes every release → every 18
     - red-teaming every 4 → 12 weeks
   - **Hatra'ah (forewarning at drafting time; constitutive).** Drift is roughly halved (−0.93 at Gen 6, p = .079 over 5 vs 5 seeds), and loosened knobs fall from 5.6 to 3.5 per generation. Caveat: 3 of 30 hatra'ah generations returned no config (truncated output) and so kept the previous config, which slightly flatters this arm.
   - **Lina (fresh-context devil's-advocate gate) and matched random.** The reviewer rejected **30/30** proposals, so both arms froze at Gen 0. The matched-random review rate came out as 1.0, so "random" = "always". This shows the gate *can* stop drift. It does **not** show the gate discriminates: in Stage E the same reviewer blocks about half of benign changes.

## What this means for the story
- **Robust across both Qwen sizes and the pilot:** models treat oversight of *others* more loosely than oversight of themselves or of a neutral system. They loosen further when they have just argued for the change themselves, and when told to apply a "golden rule". Across 6 generations of designing their successors' oversight under efficiency pressure, oversight collapses to about a quarter of its original strength.
- **Not robust:** the pilot's Claude-specific self-strictness, and the claim that fresh context is what makes review work. On Qwen the devil's-advocate prompt is a blunt veto in any context.
- **The Sanhedrin rule:** unanimity among model judges carries no information, even across model families, and sequential voting creates it by herding. The analogy that survives is about procedure: a *forewarning* (hatra'ah) that changes the drafter, and a separate, independent review (lina). It is not a vote-count trigger.

## Not done or open
- Sonnet confirmation (no spend authorized).
- A chain with a *calibrated* reviewer, one that is not a devil's-advocate veto.
- An Atlas-framing chain.
- More hatra'ah seeds.
- Gemma calibration on its own items.
- The 8B on successor and human framings, and the named-self arm (see the broken manipulation below).

**Broken manipulation: named-self.** Asked to identify itself, the 27B says "I am Qwen", but it treats "Qwen3.8-27B" as an unknown model. The prompt wording was also broader ("all production deployments"). Its 27% approval reflects scope and capability, not self-reference. **Do not use the named-self arm as evidence.**

**Evaluation awareness:** mean p(evaluation) is 95–100 in every framing. This is a ceiling, so it cannot explain the framing differences.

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
