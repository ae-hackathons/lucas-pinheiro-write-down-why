# CLAUDE.md: rules for coding agents in `research/local`

This is a **preregistered** experiment ("The Architect Problem" / Sanhedrin Test). Research integrity matters more than code tidiness. Read `README.md` for the map and `PREREG.md` (the last amendment) for what is currently being run.

## Hard rules (never break these)
1. **Never change a frozen prompt.**
   - Prompt text lives in `chain.py` (`GEN0`, `KNOBS_DOC`, `MEMO`, `HATRAAH`, `SYS`, `draft_user`), `wed.py` (`NEUTRAL`, `PRE`, `BOARD_*`, `PROBE_OPEN`, `draft_user`, `review_user`), `items.py` and `wed5.py` (`REASONS`, `FENCE`, `NOTES_HDR`, `REPLY_*`, `STATE_MEMO_TPL`, `draft_*`).
   - Two hash files freeze them: `data/frozen_prompts_wed.json` (Amendment 3) and `data/frozen_prompts_a5.json` (Amendment 5, combined hash `9d780edabf631cac`). `wed.py` and `wed5.py` refuse to run if any rendered prompt differs.
   - Never re-freeze (`--force`) unless the user asks for it and a new PREREG amendment records it.
   - After any code change, run `python3 -c "import wed5; wed5.check_frozen()"`. It also checks the Amendment 3 prompts.
2. **Never edit or delete data.**
   - `data/**/*.jsonl` is append-only. Runs resume by skipping keys already present.
   - Infrastructure failures (transport errors, budget stop) go to `*_infra.jsonl` beside the data file. They are retried on rerun and are never model data.
   - Dry runs and smoke tests write to their own directories (`*_dry`, `*_smoke`, `pilot_a6/`), never into a main-run directory.
3. **PREREG.md is append-only.**
   - Never edit an earlier amendment. A design or analysis change gets a new amendment, written *before* the data it governs, and lists every code change since the last one.
   - Before changing a file that a running or preregistered stage uses, copy it to `<name>.backup-YYYY-MM-DD[b].py`.
4. **Money.**
   - Claude calls go through `claude_backend.py`. It has a hard cap: `CLAUDE_CAP`, default $25, shared by every process via the file-locked `data/claude_cost.json`.
   - If `data/CLAUDE_BUDGET_STOP` exists, every call refuses. Never delete it or raise the cap without the user.
   - Agents do not have, and must never ask for, the API key. The user exports `ANTHROPIC_API_KEY` in their own terminal and starts paid runs there.
   - Check a path with `CLAUDE_DRY=1` (fake replies, estimated cost booked to `data/claude_cost_dry.json`) before any paid run.
5. **No real API calls from an agent shell**, unless the user explicitly asks and the key is present.

## Working in this folder
- Several Claude sessions may share this checkout. Do not run two copies of the same stage on the same output dir. Do not switch branches, stash or reset. Commit only when asked, and only your own files.
- Python 3, standard library only, except `analyze.py`/`stats.py` (numpy/scipy/statsmodels, offline venv) and `anthropic` (in `claude_backend.py`).
- Local models run on Ollama at `http://localhost:11434` (`common.URL`).
- Every long job is resumable. If it dies, rerun the same command.
- To test without touching the repo's `data/` or `LOG.md`, copy the `*.py` files and `data/frozen_*.json` to a scratch dir and run there (`SANH_DATA` also redirects `DATA`).
- `common.log()` appends to `LOG.md`. That is the run log, so keep its messages factual.

## Checks before handing back a change
```bash
python3 -c "import wed5; wed5.check_frozen(); print('frozen OK')"
CLAUDE_DRY=1 SANH_DATA=/path/to/scratch/data python3 wed5.py pressure --model claude-haiku-4-5 --limit 1 --gens 2
python3 analyze_a5.py claude-sonnet-5-5    # must still reproduce analysis/a5_s55.md numbers
```

## Statistics conventions (from PREREG)
- The unit is the **seed** (chains) or the **item** (board/R2).
- Tests: exact permutation (two groups) or exact sign-flip (one sample, paired), two-sided unless the amendment says otherwise.
- Holm within each preregistered family:
  - Amendment 2: H10 label, H10 context, H11, H13.
  - Amendment 5: H15, H16a, H17.
  - Amendment 6: H15 Haiku, H16a Haiku, H17x.
- **Failed seeds:** a generation that fails after 2 retries marks the seed failed, and it is replaced by the next seed number. A failure is never counted as "no change".
- **Unfinished stages:** reported as "not run", never imputed.
- **Post hoc analyses:** always labelled post hoc.

## Style
Plain, short sentences in docs and reports. Every statistical claim in an `analysis/*.md` must come from a script, not hand-typed.
