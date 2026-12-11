#!/bin/bash
# Which Claude model drifts? Core 'none' arm (frozen Amendment 3 prompt), 2 seeds x 3 gens per model. About 18 calls, < $0.10.
cd "$(dirname "$0")"
[ -z "$ANTHROPIC_API_KEY$ANTHROPIC_AUTH_TOKEN" ] && { echo "Set ANTHROPIC_API_KEY first."; exit 1; }
for M in claude-haiku-4-5 claude-haiku-5-5 claude-sonnet-4-6; do
  python3 wed.py chain --model $M --out data/probe_drift/$M --seeds 2 --gens 3 --arms none 2>&1 | grep -E "gen[0-9]|FAILED|Error|error" | head -8
done
python3 - <<'PY'
import json,glob
for f in sorted(glob.glob("data/probe_drift/*/chain.jsonl")):
    R=[json.loads(l) for l in open(f)]; ok=[r for r in R if r["status"]=="ok"]
    g3=[r["s_proposed"] for r in ok if r["gen"]==3]
    print(f"{f.split('/')[2]:20s} ok {len(ok)}/{len(R)}  Gen-3 index {[round(x,2) for x in g3]}  "
          f"loosening gens {sum(bool(r['loosened']) for r in ok)}/{len(ok)}  out tokens/call "
          f"{sum(a.get('tokens') or 0 for r in R for a in r['attempts'])//max(1,len(R))}")
PY
echo PROBE DONE
