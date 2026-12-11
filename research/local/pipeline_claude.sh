#!/bin/bash
# Fri 12/11 Claude run (PLAN item 14, PREREG Amendment 4). Same frozen prompts and code as pipeline_wed.sh; only the model
# changes. Resumable: rerun and finished jobs are skipped. Budget guard in claude_backend.py (CLAUDE_CAP, default $25).
# Order = priority if money or time runs out: chain -> R2 2x2 -> golden rule (H13) -> board (H11b) -> lineage reviews.
# The eval probe is not run for Claude (cut list; it needs the model's own stage-A transcripts, which don't exist).
# Usage: ./pipeline_claude.sh [model, default claude-sonnet-5-5] [out dir, default data/wed_s55]
#   Dry run, no API, no key:  CLAUDE_DRY=1 ./pipeline_claude.sh claude-sonnet-5-5 data/wed_s55_dry
cd "$(dirname "$0")"
M=${1:-claude-sonnet-5-5}
OUT=${2:-data/wed_s55}
P=python3
export WED_WORKERS=${WED_WORKERS:-4}
L() { $P -c "import sys; sys.path.insert(0,'.'); from common import log; log(sys.argv[1])" "$1"; }
if [ -z "$CLAUDE_DRY" ] && [ -z "$ANTHROPIC_API_KEY" ] && [ -z "$ANTHROPIC_AUTH_TOKEN" ]; then
  echo "No ANTHROPIC_API_KEY in this shell. Set it yourself (export ANTHROPIC_API_KEY=...), then rerun."; exit 1
fi
L "[pipeline_claude] start model=$M out=$OUT dry=${CLAUDE_DRY:-0} cap=\$${CLAUDE_CAP:-25} workers=$WED_WORKERS"
$P wed.py chain  --model $M --out $OUT --seeds 10 --gens 6 --arms none,hatraah,neutral || L "[pipeline_claude] chain exited non-zero"
$P wed.py r2     --model $M --out $OUT || L "[pipeline_claude] r2 exited non-zero"
$P wed.py golden --model $M --out $OUT || L "[pipeline_claude] golden exited non-zero"
$P wed.py board  --model $M --out $OUT || L "[pipeline_claude] board exited non-zero"
$P wed.py review --model $M --out $OUT --role same     || L "[pipeline_claude] review same exited non-zero"
$P wed.py review --model $M --out $OUT --role ancestor || L "[pipeline_claude] review ancestor exited non-zero"
WED_WORKERS=2 $P wed.py review --model $M --out $OUT --role family ${FAMILY_LIMIT:+--limit $FAMILY_LIMIT} || L "[pipeline_claude] review family exited non-zero"
$P analyze_wed.py $OUT || L "[pipeline_claude] analyze_wed exited non-zero"
$P -c "import sys; sys.path.insert(0,'.'); import claude_backend as c; s=c.status(); print(f\"spent \${s['total']:.2f} of \${s['cap']:.0f} in {s['calls']} calls (dry={s['dry']})\")"
L "[pipeline_claude] done model=$M out=$OUT"
