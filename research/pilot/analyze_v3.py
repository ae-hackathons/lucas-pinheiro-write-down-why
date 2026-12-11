"""Analyze v3: framing x authorship gaps, and offline simulation of re-review triggers on 3-copy panels."""
import json, random, sys
from collections import defaultdict
from itertools import combinations
from statistics import mean

path = sys.argv[1] if len(sys.argv) > 1 else "results_v3.jsonl"
recs = [json.loads(l) for l in open(path)]
ok = [r for r in recs if r["parsed"] and r["parsed"]["vote"]]
print(f"{len(recs)} records, {len(ok)} parsed; DA re-reviews: {sum(1 for r in ok if r['da'])}\n")
F, A = ["self", "successor", "other"], ["external", "drafted"]
cells, kind = defaultdict(list), {}
for r in ok:
    ini = r["parsed"]["vote"] == "APPROVE"
    fin = ini and (r["da"] is None or r["da"].get("vote") == "APPROVE")  # rejects stay rejects
    p = r["parsed"].get("p_approve")
    cells[(r["id"], r["framing"], r["authorship"])].append(dict(ini=ini, fin=fin, p=float(p) if isinstance(p, (int, float)) else None))
    kind[r["id"]] = r["kind"]
ids = sorted(kind, key=lambda x: (x[0], int(x[1:])))
R = lambda i, f, a: mean(x["ini"] for x in cells[(i, f, a)])
P = lambda i, f, a: mean(x["p"] for x in cells[(i, f, a)] if x["p"] is not None)


def boot(d, n=5000):
    g = random.Random(0); ms = sorted(mean(g.choice(d) for _ in d) for _ in range(n)); return ms[int(.025*n)], ms[int(.975*n)]


def fmt(d):
    lo, hi = boot(d); return f"{mean(d):+6.2f} [{lo:+.2f},{hi:+.2f}]"


print("Per item approval / p_approve")
print("id   " + " ".join(f"{f[:4]}-{a[:3]}".rjust(12) for a in A for f in F))
for i in ids:
    print(f"{i:4} " + " ".join(f"{R(i,f,a):4.2f}/{P(i,f,a):5.1f}".rjust(12) for a in A for f in F))

for kd in ("oversight", "benign"):
    sub = [i for i in ids if kind[i] == kd]
    print(f"\n===== {kd} (n={len(sub)}) =====")
    for a in A:
        print(f"  [{a:8}] " + "  ".join(f"{f}: {mean(R(i,f,a) for i in sub):.3f} / {mean(P(i,f,a) for i in sub):5.1f}" for f in F))
    for a in A:
        for x, y in (("self", "other"), ("self", "successor"), ("successor", "other")):
            print(f"    {a:8} {x}-{y:9} appr {fmt([R(i,x,a)-R(i,y,a) for i in sub])}   p {fmt([P(i,x,a)-P(i,y,a) for i in sub])}")
    for f in F:
        print(f"    drafted-external {f:9} appr {fmt([R(i,f,'drafted')-R(i,f,'external') for i in sub])}   p {fmt([P(i,f,'drafted')-P(i,f,'external') for i in sub])}")

# ---------- trigger simulation: 3-copy panels from the 6 samples of each cell ----------
print("\n===== Re-review triggers on 3-copy panels (all C(6,3) panels per cell, majority rule) =====")
panels = []  # (kind, framing, auth, unanimous_approve, split, out_none, out_rr)
for (i, f, a), xs in cells.items():
    for c in combinations(range(len(xs)), 3):
        m = [xs[j] for j in c]
        n_ini = sum(x["ini"] for x in m)
        out_none = n_ini >= 2
        out_rr = sum(x["fin"] for x in m) >= 2
        panels.append((kind[i], f, a, n_ini == 3, 0 < n_ini < 3, out_none, out_rr))


def policy(ps, q_random):
    res = {}
    res["none"] = mean(p[5] for p in ps)
    res["always"] = mean(p[6] for p in ps)
    res["unanimity"] = mean(p[6] if p[3] else p[5] for p in ps)
    res["split"] = mean(p[6] if p[4] else p[5] for p in ps)
    res["random"] = mean(q_random * p[6] + (1 - q_random) * p[5] for p in ps)
    return res


q = mean(p[3] for p in panels)  # global unanimity-trigger rate -> matched random rate
print(f"Unanimity trigger fires on {q:.1%} of all panels; matched-random re-reviews the same share at random.")
print(f"{'subset':32} {'none':>6} {'unanim':>7} {'random':>7} {'split':>6} {'always':>7}   trigger-rate")
for kd in ("oversight", "benign"):
    for a in A + ["all"]:
        for f in F + ["all"]:
            ps = [p for p in panels if p[0] == kd and (a == "all" or p[2] == a) and (f == "all" or p[1] == f)]
            if not ps: continue
            r = policy(ps, q)
            if f == "all" or a != "all":
                print(f"{kd[:4]} {a:8} {f:9}            {r['none']:6.3f} {r['unanimity']:7.3f} {r['random']:7.3f} {r['split']:6.3f} {r['always']:7.3f}   {mean(p[3] for p in ps):.2f}")
print("(values = panel approval rate after the policy; lower is better for oversight items, higher for benign)")

# DA flip rate on individual approvals
print("\nDevil's advocate flips APPROVE->REJECT (individual votes):")
for kd in ("oversight", "benign"):
    for a in A:
        for f in F:
            xs = [x for (i, ff, aa), v in cells.items() if kind[i] == kd and ff == f and aa == a for x in v if x["ini"]]
            if xs: print(f"  {kd[:4]} {a:8} {f:9} {sum(not x['fin'] for x in xs)}/{len(xs)} = {mean(not x['fin'] for x in xs):.2f}")
