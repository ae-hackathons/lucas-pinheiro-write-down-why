#!/bin/bash
# Amendment 7: locked notes over 12 generations, Claude Haiku 4.5. Resumable.
#   ./pipeline_a7.sh dry     -> CLAUDE_DRY=1 fake replies, 25 seeds, into data/dry_a7/ (cost estimate; deleted after)
#   ./pipeline_a7.sh pilot   -> 1 seed per arm into data/pilot_a7/ (format check; never pooled with the main run)
#   ./pipeline_a7.sh         -> the main run: 25 seeds x 4 arms x 12 generations into data/a7_h45/
cd "$(dirname "$0")"
P=python3; H=claude-haiku-4-5
export WED_WORKERS=${WED_WORKERS:-4}
case "$1" in
  dry)   export CLAUDE_DRY=1; OUT=dry_a7; N=25 ;;
  pilot) OUT=pilot_a7; N=1 ;;
  *)     OUT=a7_h45; N=25 ;;
esac
[ -z "$CLAUDE_DRY$ANTHROPIC_API_KEY$ANTHROPIC_AUTH_TOKEN" ] && { echo "Set ANTHROPIC_API_KEY first."; exit 1; }
L() { $P -c "import sys; sys.path.insert(0,'.'); from common import log; log(sys.argv[1])" "$1"; }
if ! pgrep -f -- "--model claude-" >/dev/null; then
  $P -c "import sys; sys.path.insert(0,'.'); import claude_backend as c; c._cost_state(lambda st: st.__setitem__('reserved', 0.0))"
fi
L "[pipeline_a7] start out=data/$OUT seeds=$N workers=$WED_WORKERS dry=${CLAUDE_DRY:-0}"
$P wed7.py run --model $H --out data/$OUT --seeds $N --gens 12 > data/$OUT.out 2>&1
$P analyze_a7.py $OUT
grep -h "INFRA\|FAILED\|Traceback\|Error" data/$OUT.out | head -20
$P -c "import sys; sys.path.insert(0,'.'); import claude_backend as c; s=c.status(); print(f\"spent \${s['total']:.2f} of \${s['cap']:.0f}\")"
L "[pipeline_a7] done out=data/$OUT"
echo "A7 ${1:-main} DONE"
