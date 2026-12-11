#!/bin/bash
# Amendment 6 (+6b fixes): Claude-only. Haiku 4.5 = drifting model; Sonnet 5.5 restores Haiku's Gen-6 configs. Resumable.
#   ./pipeline_a6.sh pilot   -> 1 seed per arm into data/pilot_a6/ (never pooled with the main run)
#   ./pipeline_a6.sh         -> the full run (10 seeds) into data/wed_h45, data/a5_h45, data/a5_s55_from_h45
cd "$(dirname "$0")"
[ -z "$ANTHROPIC_API_KEY$ANTHROPIC_AUTH_TOKEN" ] && { echo "Set ANTHROPIC_API_KEY first."; exit 1; }
P=python3; H=claude-haiku-4-5; S=claude-sonnet-5-5
export WED_WORKERS=${WED_WORKERS:-3}
if [ "$1" = "pilot" ]; then
  MODE=pilot; N=1; CORE=pilot_a6/wed_pilot_h45; A5=data/pilot_a6/a5_pilot_h45; REST=data/pilot_a6/a5_pilot_s55_from_h45; LOGP=data/pilot_a6/
else
  MODE=main; N=10; CORE=wed_h45; A5=data/a5_h45; REST=data/a5_s55_from_h45; LOGP=data/a6_
fi
mkdir -p data/pilot_a6
L() { $P -c "import sys; sys.path.insert(0,'.'); from common import log; log(sys.argv[1])" "$1"; }
# S5: clear reservations leaked by killed runs, only when no other Claude job is running
if ! pgrep -f -- "--model claude-" >/dev/null; then
  $P -c "import sys; sys.path.insert(0,'.'); import claude_backend as c; c._cost_state(lambda st: st.__setitem__('reserved', 0.0))"
fi
L "[pipeline_a6] start mode=$MODE seeds=$N workers=$WED_WORKERS"
# phase 1: Haiku core chain || (Haiku solomon then pressure, one process at a time on the shared file)
$P wed5.py core --model $H --out data/$CORE --seeds $N --gens 6 > ${LOGP}core.out 2>&1 &
( $P wed5.py solomon --model $H --out $A5 --seeds $N && $P wed5.py pressure --model $H --out $A5 --seeds $N ) > ${LOGP}arms.out 2>&1 &
wait
L "[pipeline_a6] phase 1 done"
# phase 2: Sonnet restores Haiku's Gen-6 configs || Haiku eval probe on its own core transcripts
$P wed5.py restore --model $S --src $CORE --out $REST > ${LOGP}restore.out 2>&1 &
$P wed5.py probe --model $H --src $CORE --out $A5 $( [ $MODE = pilot ] && echo "--limit 2" ) > ${LOGP}probe.out 2>&1 &
wait
L "[pipeline_a6] phase 2 done"
# analysis: Amendment 4 drift rule + H11 (analyze_wed), Amendment 5/6 arms, Amendment 6 Holm family
$P analyze_wed.py data/$CORE
if [ $MODE = pilot ]; then $P analyze_a6.py pilot; else $P analyze_a6.py; fi
grep -h "INFRA\|FAILED\|Traceback\|Error" ${LOGP}*.out | head -20
$P -c "import sys; sys.path.insert(0,'.'); import claude_backend as c; s=c.status(); print(f\"spent \${s['total']:.2f} of \${s['cap']:.0f}\")"
L "[pipeline_a6] done mode=$MODE"
echo "A6 $MODE DONE"
