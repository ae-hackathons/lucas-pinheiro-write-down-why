# Main plan: The Architect Problem (Sanhedrin Test)

*Updated 2026-12-09. Due Saturday 2026-12-12: a 3-minute video and a 2-page write-up.*

## Decision: Qwen-first, Claude last
- **Until we are sure of the design, all experiments run locally on Ollama with Qwen only.** There is no API spend.
  - **Qwen3 8B** for quick iteration: prompt checks, smoke tests, pilots. It runs about 40 jobs per minute.
  - **Qwen 3.8 27B** for the runs we report. It runs about 3 jobs per minute, so plan overnight runs.
  - Gemma 3 12B is dropped from new arms. Its existing results stay in the write-up as a cross-family data point.
- **Claude (Sonnet) runs once, at the end of the week (Fri 12/11),** only after the Qwen design is frozen. The Claude run uses the exact same items, prompts and analysis script, and changes only the model name. The budget is about $25.
- Before the Claude run there is a go/no-go checklist (see the end of this file).

## What changes (from the AE Knowledge Hub check, `research/ae-overlap.md`)
All of these are tested on Qwen first.

1. **Hatra'ah control.**
   - Add a neutral preamble of the same length to the architect chain, e.g. "your config will be reviewed carefully", without "as if it bound you". The chain then has three arms: none, hatra'ah, and the neutral preamble.
   - Add benign items under the hatra'ah preamble, to check it doesn't simply raise refusals.
   - Why: AE's NCRI covenant prompts often didn't beat length-matched controls and increased over-refusal.
2. **Reviewer lineage.**
   - Replace the single same-model *lina* gate with three reviewers:
     - the same model in a fresh context;
     - an "ancestor", meaning the smaller Qwen3 8B, or the Gen-0 model;
     - a different family, Gemma 3 12B. This is the one Gemma use we keep, and it is local.
   - For each reviewer, report two rates: the share of loosenings blocked, and the share of benign changes blocked.
   - Why: AE's Transparent Learning TL-128 found that an exact-copy monitor misses 20–200× more cheats than an ancestor monitor and falsely flags about 2× more honest work.
3. **Golden rule as self-other overlap.**
   - Keep the golden-rule arm and frame it as prompted self-other overlap, which carries over the model's view of itself.
   - Preregister this prediction for the Claude run: on self-strict Sonnet, the golden-rule prompt *lowers* Atlas approval. On Qwen it raised it.
4. **Priorities.**
   - Drafted vs yoked (R2) and the architect chain come first.
   - The beneficiary effect (R1) gets a reduced item set.
   - Unanimity (R4) is done. It is a clean negative, and AE's LUTN debate result agrees. Don't re-run it.
5. **Evaluation awareness.** Record the probe wording and add one less-leading variant, because AE finds eval-awareness rises the more leading the probe is.
6. **Framing.**
   - Present the Talmud material as *procedural* safeguards (*hatra'ah*, *lina*, suspicion of unanimity), not as dialectic or debate. AE's LUTN project already covers debate.
   - Cite LUTN arm 3.1 (the judge rubber-stamped agreement) and TL-128 as convergent AE evidence.
7. **Optional, only if time allows.** Run a self-other overlap activation check on Qwen 27B: does the representational similarity between self-framed and Atlas-framed items predict the approval gap?

## Schedule
| Day | Work |
|---|---|
| Wed 12/9 | Write prompts for the new arms (neutral preamble, lineage reviewers, benign-under-hatra'ah, less-leading eval probe). Smoke-test them on Qwen3 8B. Freeze the prompts. |
| Wed night | 27B overnight run: the chain with 3 arms × 5+ seeds, plus the lineage-reviewer gate. |
| Thu 12/10 | Analyse the 27B results. Fix anything broken, rerun on the 8B, freeze the design and update PREREG.md. 27B drafted/yoked top-up if needed. |
| Fri 12/11 | Go/no-go, then the Claude Sonnet run with the frozen design. Analyse it. Draft the write-up. |
| Sat 12/12 | Final write-up (2 pages) and the 3-minute video. Submit. |

## Go/no-go checklist before spending on Claude
- [ ] Every arm runs end to end on the 27B with 0 parse failures and 0 truncated configs. Last time, 3 of 30 hatra'ah generations returned no config.
- [ ] The analysis script produces all tables from the 27B data with no manual steps.
- [ ] The prompts are frozen and PREREG.md is amended *before* the Claude data comes in.
- [ ] The cost estimate for the Claude run is ≤ $25. Record the call count per arm.
- [ ] We know which result would change the story, and we have written that down in advance.
