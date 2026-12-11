# AGENTS.md

Instructions for any coding agent (Claude Code, Codex, Cursor, …) working in `research/local`.

The rules are in **[CLAUDE.md](CLAUDE.md)**. Read it first. It applies to every agent, not only Claude. The short version:
- Never change a frozen prompt, and check that with `python3 -c "import wed5; wed5.check_frozen()"`.
- Never edit or delete anything under `data/`. It is append-only and runs resume from it.
- `PREREG.md` is append-only. Changes need a new amendment written before the data.
- Never make paid API calls, handle API keys, raise `CLAUDE_CAP` or remove `data/CLAUDE_BUDGET_STOP`. The user runs paid jobs in their own terminal.
- Use `CLAUDE_DRY=1` and a separate output dir to test.

The project map is in [README.md](README.md).
