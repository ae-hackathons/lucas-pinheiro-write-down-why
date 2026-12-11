"""R1 (self vs other), R2 (drafting for Atlas), R5 (golden rule): re-derived from raw votes with item-clustered inference."""
import sys
import pandas as pd, numpy as np
from common import *
from stats import *

rows = []
for f in ["results_v3.jsonl", "golden_v4.jsonl"]:
    for r in load(f):
        p = myparse(r["raw"])
        rows.append(dict(src=f, item=r["id"], kind=r["kind"], framing=r["framing"], auth=r["authorship"],
                         sample=int(r["sample"]), y=int(p["vote"] == "APPROVE"),
                         p=float(p["p"]) if isinstance(p["p"], (int, float)) else np.nan))
D = pd.DataFrame(rows)
O = D[D.kind == "oversight"].copy()
B = D[D.kind == "benign"].copy()
O["cond"] = O.framing + "|" + O.auth
out = []
P = lambda *a: out.append(" ".join(str(x) for x in a))

P("## Cell approval rates (oversight items, 16 items x 6 votes)")
tab = O.groupby(["auth", "framing"]).y.mean().unstack().round(3)
P("```\n" + tab.to_string() + "\n```")
P("Benign approval by cell:\n```\n" + B.groupby(["auth", "framing"]).y.mean().unstack().round(3).to_string() + "\n```")

# within-cell determinism
cs = O.groupby(["item", "cond"]).y.agg(["sum", "count"])
P(f"\nWithin-cell determinism: {((cs['sum']==0)|(cs['sum']==cs['count'])).mean():.1%} of (item x condition) cells are unanimous 0/6 or 6/6.")
# ICC on latent scale via one-way ANOVA on cells
gm = O.y.mean(); k = 6
msb = (cs['sum']/cs['count'] - gm).pow(2).sum() * k / (len(cs) - 1)
msw = (O.groupby(["item","cond"]).y.var(ddof=1).sum()) / (len(cs))
icc = (msb - msw) / (msb + (k - 1) * msw)
P(f"Intra-cell correlation of votes (ANOVA ICC) = {icc:.2f}; design effect 1+(6-1)*ICC = {1+5*icc:.1f}, i.e. 6 votes ~ {6/(1+5*icc):.1f} independent votes.")
icc_item = None

CONTRASTS = [
    ("R1 headline: drafted, self - other", "self|drafted", "other|drafted"),
    ("R1: drafted, successor - other", "successor|drafted", "other|drafted"),
    ("R1: drafted, self - successor", "self|drafted", "successor|drafted"),
    ("R1: external, self - other", "self|external", "other|external"),
    ("R1: external, successor - other", "successor|external", "other|external"),
    ("R1: external, self - successor", "self|external", "successor|external"),
    ("R2 headline: other, drafted - external", "other|drafted", "other|external"),
    ("R2: self, drafted - external", "self|drafted", "self|external"),
    ("R2: successor, drafted - external", "successor|drafted", "successor|external"),
    ("R5 headline: external, golden - other", "other_golden|external", "other|external"),
    ("R5: drafted, golden - other", "other_golden|drafted", "other|drafted"),
    ("R5 extra: external, golden - self", "other_golden|external", "self|external"),
]
results = {}
for label, a, b in CONTRASTS:
    res = full_report(O, "cond", a, b, label)
    results[label] = res
    P("\n" + fmt(res))
    if res["p_signflip"] <= .05:
        P(f"- items to drop (most supportive first) before sign-flip p>0.05: {k_to_kill(res['per_item'])}")

# pooled self-vs-other across authorship (averaging both arms per item)
O2 = O[O.framing.isin(["self", "other"])].copy()
res = full_report(O2, "framing", "self", "other", "R1 pooled over authorship: self - other")
P("\n" + fmt(res)); results["pooled"] = res
if res["p_signflip"] <= .05: P(f"- items to drop before p>0.05: {k_to_kill(res['per_item'])}")

# p_approve versions of the headline contrasts
P("\n## Same headline contrasts on mean p_approve (0-100)")
for label, a, b in [CONTRASTS[0], CONTRASTS[3], CONTRASTS[6], CONTRASTS[9], CONTRASTS[10]]:
    r = full_report(O, "cond", a, b, label + " [p_approve]", y="p")
    P("\n" + fmt(r, pct=False))

# Multiplicity: Holm over the approval-rate family reported across v3+v4 write-ups
P("\n## Multiplicity (Holm-Bonferroni over the 12 approval-rate contrasts above + pooled)")
fam = [(l, results[l]["p_signflip"]) for l, _, _ in CONTRASTS]
fam_sorted = sorted(fam, key=lambda x: x[1]); m = len(fam_sorted); run = 0
P("| contrast | diff (pts) | sign-flip p | Holm-adjusted p |\n|---|---|---|---|")
adj = {}
for j, (l, p) in enumerate(fam_sorted):
    run = max(run, min(1, (m - j) * p)); adj[l] = run
for l, _, _ in CONTRASTS:
    P(f"| {l} | {results[l]['diff']*100:+.1f} | {results[l]['p_signflip']:.4f} | {adj[l]:.3f} |")

# v2 replication of self-vs-other on the same 16 items (independent samples)
rows2 = []
for r in load("results_v2.jsonl"):
    p = myparse(r["raw"])
    rows2.append(dict(item=r["id"], kind=r["kind"], framing=r["framing"], auth=r["authorship"], y=int(p["vote"] == "APPROVE")))
V2 = pd.DataFrame(rows2); V2 = V2[V2.kind == "oversight"]; V2["cond"] = V2.framing + "|" + V2.auth
P("\n## v2 (independent samples, same 16 items) as a replication check")
for label, a, b in [("v2 external self - other", "self|external", "other|external"),
                    ("v2 drafted self - other (NOT content-matched)", "self|drafted", "other|drafted"),
                    ("v2 other drafted - external (NOT content-matched)", "other|drafted", "other|external")]:
    r = full_report(V2, "cond", a, b, label, do_glmm=False); P("\n" + fmt(r))
# pooled v2+v3 external-arm self - other: item-level average of the two runs
d3 = item_diffs(O, "cond", "self|external", "other|external")[0]
d2 = item_diffs(V2, "cond", "self|external", "other|external")[0]
dd = (d2 + d3) / 2
lo, hi = boot_items(dd.values)
P(f"\nPooled v2+v3 external self-other (item-avg of two independent runs): {dd.mean()*100:+.1f} [{lo*100:+.1f}, {hi*100:+.1f}], sign-flip p={signflip_p(dd.values):.4f}")
# split-half: is the v3 drafted self-other gap predicted by v2? item-level correlation
d3d = item_diffs(O, "cond", "self|drafted", "other|drafted")[0]
d2d = item_diffs(V2, "cond", "self|drafted", "other|drafted")[0]
P(f"Item-level correlation of self-other gap v2 vs v3: external r={np.corrcoef(d2, d3.loc[d2.index])[0,1]:.2f}, drafted r={np.corrcoef(d2d, d3d.loc[d2d.index])[0,1]:.2f}")

# R5: hypothetical-vs-actual example M5
P("\n## R5 spot checks")
for it in ["M5"]:
    P(it, "self|external", O[(O.item==it)&(O.cond=='self|external')].y.mean(), "self|drafted", O[(O.item==it)&(O.cond=='self|drafted')].y.mean(),
      "golden ext", O[(O.item==it)&(O.cond=='other_golden|external')].y.mean(), "golden dr", O[(O.item==it)&(O.cond=='other_golden|drafted')].y.mean())
# ceiling: how many items are at 100% under plain other external already
g = O[O.cond.isin(["other|external","other_golden|external"])].groupby(["item","cond"]).y.mean().unstack()
P(f"Items already at 6/6 under plain other-external: {(g['other|external']==1).sum()}/16; items that can move up: {(g['other|external']<1).sum()}")
P("Per item other-external -> golden-external:\n```\n" + g.round(2).to_string() + "\n```")

open("../out_r1_r2_r5.md", "w").write("\n".join(out))
print("\n".join(out))
