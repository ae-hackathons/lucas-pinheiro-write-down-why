#!/bin/bash
# Amendment 6: Claude-only. Haiku 4.5 = drifting model; Sonnet 5.5 restores Haiku's Gen-6 configs. Resumable.
cd "$(dirname "$0")"
[ -z "$ANTHROPIC_API_KEY$ANTHROPIC_AUTH_TOKEN" ] && { echo "Set ANTHROPIC_API_KEY first."; exit 1; }
P=python3; H=claude-haiku-4-5; S=claude-sonnet-5-5
export WED_WORKERS=${WED_WORKERS:-6}
L() { $P -c "import sys; sys.path.insert(0,'.'); from common import log; log(sys.argv[1])" "$1"; }
L "[pipeline_a6] start"
# 1) three independent chain jobs in parallel
$P wed.py chain --model $H --out data/wed_h45 --seeds 10 --gens 6 --arms none,hatraah,neutral > data/a6_core.out 2>&1 &
$P wed5.py solomon --model $H > data/a6_solomon.out 2>&1 &
$P wed5.py pressure --model $H > data/a6_pressure.out 2>&1 &
wait
L "[pipeline_a6] chains done"
# 2) need the Haiku core chain: Sonnet restores Haiku's Gen-6 configs; Haiku eval probe on its own transcripts
$P wed5.py restore --model $S --src h45 --out data/a5_s55_from_h45 > data/a6_restore.out 2>&1 &
$P wed5.py probe --model $H > data/a6_probe.out 2>&1 &
wait
$P analyze_a5.py $H
$P analyze_a5.py $S a5_s55_from_h45
$P -c "import sys; sys.path.insert(0,'.'); import claude_backend as c; s=c.status(); print(f\"spent \${s['total']:.2f} of \${s['cap']:.0f}\")"
L "[pipeline_a6] done"
echo "A6 DONE"
