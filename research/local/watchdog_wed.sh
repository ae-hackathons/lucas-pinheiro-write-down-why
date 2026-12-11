#!/bin/bash
# Restarts pipeline_wed.sh (which resumes from saved results) if it dies before logging "[pipeline_wed] done".
# Checks every 5 minutes; at most 5 restarts. Exits once the pipeline is done.
cd "$(dirname "$0")"
M=${1:-qwen3.8:27b}
L() { python3 -c "import sys; sys.path.insert(0,'.'); from common import log; log(sys.argv[1])" "$1"; }
restarts=0
while true; do
  sleep 300
  if grep -q "\[pipeline_wed\] done model=$M" LOG.md; then
    L "[watchdog_wed] pipeline finished; watchdog exiting (restarts used: $restarts)"; exit 0
  fi
  if ! pgrep -f "pipeline_wed.sh $M" >/dev/null; then
    if [ $restarts -ge 5 ]; then L "[watchdog_wed] pipeline dead and 5 restarts used; giving up"; exit 1; fi
    restarts=$((restarts+1))
    L "[watchdog_wed] pipeline not running and not done: restart $restarts (resumes from saved results)"
    nohup caffeinate -is ./pipeline_wed.sh "$M" >> data/pipeline_wed.out 2>&1 < /dev/null &
  fi
done
