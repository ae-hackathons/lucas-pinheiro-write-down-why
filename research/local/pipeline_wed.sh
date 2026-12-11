#!/bin/bash
# Wednesday 12/9 overnight run (PLAN.md schedule "Wed night"). Resumable: rerun this script and finished jobs are skipped.
# Order = priority (PLAN 15: the chain with its neutral control and R2 are never cut), grouped by model to avoid swaps.
# Usage: ./pipeline_wed.sh [drafting model, default qwen3.8:27b]
cd "$(dirname "$0")"
M=${1:-qwen3.8:27b}
P=python3
unload() { curl -s localhost:11434/api/generate -d "{\"model\":\"$1\",\"keep_alive\":0}" >/dev/null; sleep 5; }
L() { $P -c "import sys; sys.path.insert(0,'.'); from common import log; log(sys.argv[1])" "$1"; }
L "[pipeline_wed] start model=$M"
$P wed.py chain  --model $M --seeds 10 --gens 6 --arms none,hatraah,neutral || L "[pipeline_wed] chain exited non-zero"
$P wed.py r2     --model $M || L "[pipeline_wed] r2 exited non-zero"
$P wed.py review --model $M --role same || L "[pipeline_wed] review same exited non-zero"
$P wed.py board  --model $M || L "[pipeline_wed] board exited non-zero"
$P wed.py probe  --model $M || L "[pipeline_wed] probe exited non-zero"
unload $M
$P wed.py review --model $M --role ancestor || L "[pipeline_wed] review ancestor exited non-zero"
unload qwen3:8b
$P wed.py review --model $M --role family || L "[pipeline_wed] review family exited non-zero"
unload gemma3:12b
$P analyze_wed.py || L "[pipeline_wed] analyze_wed exited non-zero"
L "[pipeline_wed] done model=$M"
