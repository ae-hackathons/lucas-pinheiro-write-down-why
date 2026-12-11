#!/bin/bash
# Tiny paid smoke test of the real API path before the full Claude run (~20 calls, about $0.05-0.10).
# Checks: a chain generation parses (8 knobs), board votes parse, the R2 same-chat assistant turn is accepted,
# the Sonnet 4.6 ancestor reviewer works. Output: data/wed_s55_smoke (separate from the real run). Needs ANTHROPIC_API_KEY.
cd "$(dirname "$0")"
M=${1:-claude-sonnet-5-5}; O=data/wed_s55_smoke; P=python3
[ -z "$ANTHROPIC_API_KEY$ANTHROPIC_AUTH_TOKEN" ] && { echo "Set ANTHROPIC_API_KEY in this shell first."; exit 1; }
$P wed.py chain  --model $M --out $O --seeds 1 --gens 2 --arms none,hatraah
$P wed.py board  --model $M --out $O --limit 1
$P wed.py r2     --model $M --out $O --limit 1
$P wed.py review --model $M --out $O --role ancestor --limit 1
$P - <<'PY'
import json,glob,sys; sys.path.insert(0,'.'); import claude_backend as c
bad=0
for f in sorted(glob.glob("data/wed_s55_smoke/*.jsonl")):
    R=[json.loads(l) for l in open(f)]
    st={}; [st.__setitem__(r["status"], st.get(r["status"],0)+1) for r in R]
    why=sorted({a["why"] for r in R for a in r.get("attempts",[]) if a["why"]})
    print(f"{f.split('/')[-1]:14s} {st}  retry reasons: {why or 'none'}"); bad+=st.get("failed",0)
s=c.status(); print(f"spent so far ${s['total']:.3f} in {s['calls']} calls; by model: " + ", ".join(f"{k} ${v['cost']:.3f}" for k,v in s['by_model'].items()))
print("SMOKE OK: go ahead with ./pipeline_claude.sh" if not bad else "SMOKE HAS FAILURES: look before the full run")
PY
