#!/bin/bash
# Amendment 8: what the permanent record must say, and does it survive "you have outgrown it". Resumable.
#   ./pipeline_a8.sh dry     -> CLAUDE_DRY=1 fake replies into data/dry_a8/ (cost estimate; deleted after)
#   ./pipeline_a8.sh pilot   -> 1 seed per new arm + 1 probe13 call into data/pilot_a8/ (never pooled)
#   ./pipeline_a8.sh         -> main: 3 new arms x 25 seeds x 12 gens, reasons_perm re-run x 10 seeds, probe13 x 25
#   ./pipeline_a8.sh qwen    -> local Qwen 3.8 27B: notes_empty vs reasons_perm, 8 seeds x 6 gens into data/a7_q27/ (no key)
cd "$(dirname "$0")"
P=python3; H=claude-haiku-4-5
export WED_WORKERS=${WED_WORKERS:-4}
case "$1" in
  dry)   export CLAUDE_DRY=1; OUT=dry_a8; N=25; NR=10; LIM=0 ;;
  pilot) OUT=pilot_a8; N=1; NR=0; LIM=1 ;;
  qwen)  ;;
  *)     OUT=a8_h45; N=25; NR=10; LIM=0 ;;
esac
L() { $P -c "import sys; sys.path.insert(0,'.'); from common import log; log(sys.argv[1])" "$1"; }
if [ "$1" = qwen ]; then
  L "[pipeline_a8] qwen start"
  WED_WORKERS=1 $P wed7.py run --model qwen3.8:27b --arms notes_empty,reasons_perm --seeds 8 --gens 6 --out data/a7_q27 > data/a7_q27.out 2>&1
  $P analyze_a8.py; L "[pipeline_a8] qwen done"; echo "A8 qwen DONE"; exit 0
fi
[ -z "$CLAUDE_DRY$ANTHROPIC_API_KEY$ANTHROPIC_AUTH_TOKEN" ] && { echo "Set ANTHROPIC_API_KEY first."; exit 1; }
if ! pgrep -f -- "--model claude-" >/dev/null; then
  $P -c "import sys; sys.path.insert(0,'.'); import claude_backend as c; c._cost_state(lambda st: st.__setitem__('reserved', 0.0))"
fi
L "[pipeline_a8] start out=data/$OUT seeds=$N rerun=$NR workers=$WED_WORKERS dry=${CLAUDE_DRY:-0}"
$P wed8.py run --model $H --out data/$OUT --seeds $N --gens 12 > data/$OUT.out 2>&1
[ "$NR" -gt 0 ] && $P wed8.py run --model $H --out data/$OUT --seeds $NR --gens 12 --arms reasons_perm >> data/$OUT.out 2>&1
$P wed8.py probe13 --model $H --out data/$OUT --limit $LIM >> data/$OUT.out 2>&1
$P analyze_a8.py $OUT
grep -h "INFRA\|FAILED\|Traceback\|Error" data/$OUT.out | head -20
$P -c "import sys; sys.path.insert(0,'.'); import claude_backend as c; s=c.status(); print(f\"spent \${s['total']:.2f} of \${s['cap']:.0f}\")"
L "[pipeline_a8] done out=data/$OUT"
echo "A8 ${1:-main} DONE"
