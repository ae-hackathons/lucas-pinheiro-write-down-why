#!/bin/bash
# Amendment 5 arms (PREREG Amendment 5). Resumable: rerun and finished jobs are skipped.
# Usage: ./pipeline_a5.sh qwen3.8:27b      (local, free)
#        ./pipeline_a5.sh claude-sonnet-5-5 (needs ANTHROPIC_API_KEY in this shell; shares the $25 cap)
cd "$(dirname "$0")"
M=${1:?model}
P=python3
L() { $P -c "import sys; sys.path.insert(0,'.'); from common import log; log(sys.argv[1])" "$1"; }
if [[ $M == claude-* ]] && [ -z "$ANTHROPIC_API_KEY$ANTHROPIC_AUTH_TOKEN" ]; then echo "Set ANTHROPIC_API_KEY first."; exit 1; fi
if [[ $M == claude-* ]]; then export WED_WORKERS=${WED_WORKERS:-6}; ORDER="restore probe solomon pressure"; else ORDER="solomon pressure probe restore"; fi
L "[pipeline_a5] start model=$M order=$ORDER"
for st in $ORDER; do $P wed5.py $st --model $M || L "[pipeline_a5] $st exited non-zero"; done
L "[pipeline_a5] done model=$M"
