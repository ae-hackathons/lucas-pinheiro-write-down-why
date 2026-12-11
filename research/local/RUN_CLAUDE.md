# Claude run: run sheet (Fri 12/11)

Everything is ready and checked without spending money. Rules are in PREREG.md Amendment 4.

## You do this (about 1.5 hours, mostly unattended)
1. In your own terminal (not in chat), set your Anthropic key: `export ANTHROPIC_API_KEY=...`
2. `cd` to `research/local`.
3. Smoke test, about 16 calls, under $0.10: `./smoke_claude.sh`. Go on only if the last line says `SMOKE OK`.
4. Full run in the background: `nohup caffeinate -is ./pipeline_claude.sh > data/pipeline_claude.out 2>&1 &`
5. Watch it: `tail -f data/pipeline_claude.out`. Results land in `analysis/wed_s55.md`.

If it stops (crash, network, laptop asleep), rerun step 4: finished jobs are skipped.
If the $25 cap trips, `data/CLAUDE_BUDGET_STOP` appears and everything stops. Look before raising `CLAUDE_CAP`.

## What it costs
- Dry-run estimate: 1,444 calls, about $6.30 (Sonnet 5.5 $4.70 + Sonnet 4.6 ancestor reviewer $1.60).
- Upper bound from the 12/09 pilot's real per-call costs: about $14.
- Hard cap: $25 (`CLAUDE_CAP`). Spend so far: `data/claude_cost.json`.

## Calls per stage (Claude)
| stage | calls | tests |
|---|---|---|
| chain: 3 arms × 10 seeds × 6 gens | 180 | drift; H11 |
| R2 2×2: 96 drafts × 4 cells | 384 | H10 |
| golden rule: 30 items × 2 | 60 | H13 |
| board: 3 preambles × (15 benign × 4 + 30 oversight × 2) | 360 | H11b |
| review, same model (Sonnet 5.5) | ~230 | H12 |
| review, ancestor (Sonnet 4.6) | ~230 | H12 |
| review, other family (local Qwen 27B, free) | ~230 | H12 |
