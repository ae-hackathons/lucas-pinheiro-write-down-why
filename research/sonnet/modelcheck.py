"""One tiny call per model id to see which ids the claude CLI accepts. Logged to LOG.md and data/models.json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scommon import *
out = {}
for m in ["claude-sonnet-5-5", "claude-sonnet-4-5", "claude-sonnet-4", "claude-3-5-sonnet-latest"]:
    r = claude("Reply with only the word OK.", "modelcheck", model=m, system="You are a helpful assistant.")
    ok = (not r["error"]) and "OK" in r["text"].upper() and not r["text"].startswith("__ERROR__")
    out[m] = dict(ok=ok, text=r["text"][:300], cost=r["cost"], error=r["error"])
    log(f"[modelcheck] {m}: ok={ok} cost=${r['cost']:.4f} text={r['text'][:120]!r}")
    if m != "claude-sonnet-5-5" and ok:
        out["older_claude"] = m; break
json.dump(out, open(os.path.join(MAIN_DATA, "models.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
