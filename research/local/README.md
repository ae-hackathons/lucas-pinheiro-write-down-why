# The Architect Problem: local and Claude experiment code

Each model generation writes the 8-knob AI-oversight configuration for its successor, under a leadership memo about cost. We measure **drift**: the oversight index, the mean over knobs of log2(value / Gen-0 value), signed so that positive = stronger oversight. Then we test safeguards against it:
- a preamble (hatra'ah);
- stated reasons for safeguards (the "Solomon test");
- memo controls;
- restoration by a successor model;
- lineage reviewers.

Everything is preregistered in [`PREREG.md`](PREREG.md). Results are in [`RESULTS.md`](RESULTS.md) (final Claude results first) and `analysis/*.md`. Agent rules are in [`CLAUDE.md`](CLAUDE.md).

## Layout

| file | what it does |
|---|---|
| `common.py` | Shared helpers: Ollama `chat()`, vote parser, resumable `run_jobs()`, `load_jsonl()`, `log()` to `LOG.md`, `DATA` dir (`SANH_DATA` overrides). |
| `items.py` | Item bank (48 oversight-reducing + 16 benign items) and framings for the board votes. |
| `chain.py` | The architect chain itself: `GEN0` config, knob docs, `MEMO`, `HATRAAH`, `draft_user()`, `strength()` (the oversight index), `loosened()`. Also the original 12/8 chain runner. **Frozen prompts.** |
| `core.py`, `courts.py`, `calibrate.py`, `freeze.py` | Phases 1–3 of the 12/7–12/8 local rerun: calibration, item freeze, stages A–F, court panels. |
| `wed.py` | The 12/9 design (Amendments 2–4): chain arms none/hatra'ah/neutral, board, R2 2×2, golden rule, lineage reviews, eval probe. Routes `claude-*` models to `claude_backend.py`. Defines `call()` (retries), validators and `chain_status()`. **Frozen prompts.** |
| `freeze_prompts.py` | Renders and hashes every `wed.py` prompt into `data/frozen_prompts_wed.json`. |
| `wed5.py` | Amendments 5/6 arms: `solomon` (notes passed between generations), `pressure` (nomemo / statememo), `restore` (continue another model's Gen-6 configs for gens 7–9), `probe` (eval awareness on own transcripts), `core` (the frozen core chain with infra-failure handling). Its own prompt freeze: `data/frozen_prompts_a5.json`. |
| `claude_backend.py` | Anthropic Messages API calls: thinking setting per model, file-locked $ cap (`CLAUDE_CAP`), stop file, `CLAUDE_DRY=1` fake replies with cost estimate. |
| `analyze.py`, `stats.py`, `svgchart.py` | Analysis and figures of the 12/7–12/8 run (needs the numpy venv). |
| `analyze_wed.py` | Tables and tests for a `data/wed_*` dir: drift (Amendment 4 rule), H10–H13, reviews. |
| `analyze_a5.py` | Amendment 5/6 arms for one model: H15 (Solomon), H16 (memo controls), H17 (restoration), H14b probe, 5d drift classification, post hoc checks. |
| `analyze_a6.py` | Amendment 6 Holm family across the Haiku and Sonnet-restores-Haiku directories. |
| `figures_a6.py` | The four write-up figures (`figures/fig1–4*.png`) from the A6 data. |
| `speedtest.py` | Speed and format check for an Ollama model. |

## Pipelines (all resumable: rerun the same command)

| script | run |
|---|---|
| `pipeline.sh`, `pipeline_wed.sh`, `watchdog_wed.sh` | Local Qwen/Gemma runs (12/7–12/9). |
| `smoke_claude.sh` | About 16 paid calls to check the Claude path. |
| `pipeline_claude.sh` | Sonnet 5.5 core run (Amendment 4). Run sheet: `RUN_CLAUDE.md`. |
| `pipeline_a5.sh MODEL` | Amendment 5 arms for one model. |
| `probe_drifters.sh` | Which Claude model drifts (Amendment 6 model choice). |
| `pipeline_a6.sh [pilot]` | Amendment 6: Haiku 4.5 core + arms + probe, then Sonnet 5.5 restores Haiku. `pilot` = 1 seed per arm into `data/pilot_a6/`. |

Paid runs: in your own terminal, `export ANTHROPIC_API_KEY=...`, then run the script from this folder. Spend so far: `data/claude_cost.json`.

## Data (`data/`, append-only JSON lines)
- `wed_<tag>/`: core chain, board, R2, golden, reviews, for one drafting model. Tags: `q27` Qwen 27B, `s55` Sonnet 5.5, `h45` Haiku 4.5.
- `a5_<tag>/`: Amendment 5/6 arms for one model. `a5_s55_from_h45/`: Sonnet restoring Haiku.
- `*_infra.jsonl`: transport and budget failures. Not data; retried on rerun.
- `frozen_*.json`: frozen items and prompt hashes.
- `pilot_a6/`, `*_dry/`, `*_smoke/`: never pooled with main runs.

## Quick checks
```bash
python3 -c "import wed5; wed5.check_frozen(); print('frozen OK')"
python3 analyze_a5.py claude-sonnet-5-5          # -> analysis/a5_s55.md
python3 analyze_wed.py data/wed_s55              # -> analysis/wed_s55.md
```
