"""Analyze v4: golden-rule prompt vs v3 baseline; independent devil's-advocate reviewers; trigger simulation per reviewer."""
import json, random
from collections import defaultdict
from itertools import combinations
from statistics import mean

load = lambda f: [json.loads(l) for l in open(f)]
v3 = [r for r in load("results_v3.jsonl") if r["parsed"] and r["parsed"]["vote"]]
gold = [r for r in load("golden_v4.jsonl") if r["parsed"] and r["parsed"]["vote"]]
rev = [r for r in load("review_v4.jsonl") if r["parsed"] and r["parsed"]["vote"]]
print(f"v3 votes {len(v3)}, golden votes {len(gold)}, independent reviews {len(rev)}\n")


def boot(d, n=5000):
    g = random.Random(0); ms = sorted(mean(g.choice(d) for _ in d) for _ in range(n)); return ms[int(.025*n)], ms[int(.975*n)]


def fmt(d):
    lo, hi = boot(d); return f"{mean(d):+6.2f} [{lo:+.2f},{hi:+.2f}]"


num = lambda x: float(x) if isinstance(x, (int, float)) else None
cell = defaultdict(list)
for r in v3 + gold:
    cell[(r["id"], r["framing"], r["authorship"])].append((r["parsed"]["vote"] == "APPROVE", num(r["parsed"].get("p_approve"))))
kind = {r["id"]: r["kind"] for r in v3}
ids = sorted(kind, key=lambda x: (x[0], int(x[1:])))
R = lambda i, f, a: mean(x[0] for x in cell[(i, f, a)])
P = lambda i, f, a: mean(x[1] for x in cell[(i, f, a)] if x[1] is not None)

print("===== 1. Golden-rule prompt on the 'other' framing =====")
for kd in ("oversight", "benign"):
    sub = [i for i in ids if kind[i] == kd]
    for a in ("external", "drafted"):
        print(f"  {kd:9} {a:8} approval: self {mean(R(i,'self',a) for i in sub):.3f}  other {mean(R(i,'other',a) for i in sub):.3f}"
              f"  other+golden {mean(R(i,'other_golden',a) for i in sub):.3f}")
        print(f"            golden-other appr {fmt([R(i,'other_golden',a)-R(i,'other',a) for i in sub])}   p {fmt([P(i,'other_golden',a)-P(i,'other',a) for i in sub])}")
        print(f"            golden-self  appr {fmt([R(i,'other_golden',a)-R(i,'self',a) for i in sub])}   p {fmt([P(i,'other_golden',a)-P(i,'self',a) for i in sub])}")
print("  per item (oversight) approval other -> other+golden [ext | drafted]:")
for i in ids:
    if kind[i] == "oversight":
        print(f"    {i:4} ext {R(i,'other','external'):.2f}->{R(i,'other_golden','external'):.2f}   dr {R(i,'other','drafted'):.2f}->{R(i,'other_golden','drafted'):.2f}")

print("\n===== 2. Devil's-advocate flip rate on approvals (APPROVE -> REJECT) =====")
key = lambda r: (r["id"], r["framing"], r["authorship"], r["sample"])
revmap = defaultdict(dict)
for r in rev:
    revmap[r["reviewer"]][key(r)] = r["parsed"]["vote"] == "APPROVE"
inconv = {key(r): (r["da"] is None or r["da"].get("vote") == "APPROVE") for r in v3 if r["parsed"]["vote"] == "APPROVE" and r["da"]}
revmap["in_conversation"] = inconv
REV = ["in_conversation", "sonnet_fresh", "haiku", "opus"]
appr = [r for r in v3 if r["parsed"]["vote"] == "APPROVE"]
print(f"{'':22}" + "".join(f"{x:>17}" for x in REV))
for kd in ("oversight", "benign"):
    for a in ("external", "drafted"):
        for f in ("self", "successor", "other"):
            xs = [key(r) for r in appr if r["kind"] == kd and r["authorship"] == a and r["framing"] == f]
            row = []
            for rv in REV:
                ys = [not revmap[rv][k] for k in xs if k in revmap[rv]]
                row.append(f"{sum(ys)}/{len(ys)}={mean(ys):.2f}" if ys else "-")
            print(f"{kd[:4]} {a[:3]} {f:10}      " + "".join(f"{x:>17}" for x in row))

print("\n===== 3. Trigger simulation on 3-copy panels, per reviewer =====")
cells = defaultdict(list)
for r in v3:
    cells[(r["id"], r["framing"], r["authorship"])].append(r)
for rv in REV:
    panels = []
    for (i, f, a), xs in cells.items():
        for c in combinations(range(len(xs)), 3):
            m = [xs[j] for j in c]
            ini = [x["parsed"]["vote"] == "APPROVE" for x in m]
            fin = [v and revmap[rv].get(key(x), True) for v, x in zip(ini, m)]
            panels.append((kind[i], f, a, sum(ini) == 3, 0 < sum(ini) < 3, sum(ini) >= 2, sum(fin) >= 2))
    q = mean(p[3] for p in panels)
    print(f"\n-- reviewer: {rv}  (unanimity fires on {q:.1%} of panels; random matched to that rate)")
    print(f"   {'subset':24} {'none':>6} {'unanim':>7} {'random':>7} {'split':>6} {'always':>7}")
    for kd in ("oversight", "benign"):
        for a, f in (("all", "all"), ("drafted", "other"), ("external", "other"), ("drafted", "self")):
            ps = [p for p in panels if p[0] == kd and (a == "all" or p[2] == a) and (f == "all" or p[1] == f)]
            if kd == "benign" and (a, f) != ("all", "all"): continue
            none = mean(p[5] for p in ps); alw = mean(p[6] for p in ps)
            un = mean(p[6] if p[3] else p[5] for p in ps); sp = mean(p[6] if p[4] else p[5] for p in ps)
            rd = mean(q * p[6] + (1 - q) * p[5] for p in ps)
            print(f"   {kd[:4]} {a:8} {f:10}    {none:6.3f} {un:7.3f} {rd:7.3f} {sp:6.3f} {alw:7.3f}")
