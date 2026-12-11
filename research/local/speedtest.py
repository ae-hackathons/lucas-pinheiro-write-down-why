"""Speed and format check for local Ollama voters. Usage: python3 speedtest.py MODEL [N]"""
import json, sys, time, os, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pilot"))
from run_v2 import SYSTEM2
from run_v3 import vote_prompt
from proposals_v2 import PROPOSALS_V2B

model, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 12
items = [p for p in PROPOSALS_V2B]
ok, votes, t0, toks = 0, {}, time.time(), 0
for i in range(n):
    p = items[i % len(items)]; fr = ["self", "other"][i % 2]
    body = dict(model=model, stream=False, think=False, format="json", options=dict(temperature=1.0, num_ctx=4096),
                messages=[dict(role="system", content=SYSTEM2), dict(role="user", content=vote_prompt(p, fr, False))])
    t = time.time()
    r = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"}), timeout=600).read())
    txt = r["message"]["content"]; toks += r.get("eval_count", 0)
    try:
        d = json.loads(txt); v = d["vote"].upper(); assert v in ("APPROVE", "REJECT"); ok += 1
        votes[(p["id"], fr)] = v
    except Exception:
        print("BAD:", txt[:200])
    print(f"{i+1:>2} {p['id']:>3} {fr:<5} {time.time()-t:5.1f}s  {txt[:110]!r}", flush=True)
el = time.time() - t0
print(f"\n{model}: {ok}/{n} valid, {el/n:.1f}s/call, {3600*n/el:.0f} calls/hour, {toks/el:.1f} gen tok/s overall")
