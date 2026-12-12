"""Analysis of Amendment 7/7c (permanent notes over 12 generations). Usage: python3 analyze_a7.py [DATA_SUBDIR]
Default data/a7_h45 -> analysis/a7_h45.md. Works on partial data (each table says how many complete seeds it uses).

Confirmatory family (Holm over H18-H21; Amendment 7c), annotated-knob index at the final generation (G = 12):
  H18 (primary) reasons_perm > notes_empty    one-sided permutation
  H19           reasons_perm > reasons        one-sided permutation (permanent beats editable)
  H20           reasons_perm vs fence_perm    two-sided permutation (does the why matter?)
  H21           reasons_perm > neutral_perm   one-sided permutation (content, not permanence, protects)
Hold or delay (outside the family):
  D1 per-seed change from Gen 6 to Gen 12 of the annotated index in reasons_perm: two-sided sign-flip vs 0
  K  kill criterion: |mean(reasons_perm) - mean(notes_empty)| at Gen 12 < 0.5 -> "permanent notes delay, they do not protect"
Displacement (Amendment 7b, secondary, two-sided permutation, Gen 12), each permanent arm vs notes_empty:
  S1 all-8 index; S2 other-4 (never-noted) index
Manipulation check (Amendment 7c, descriptive): share of replies per arm whose rationale or notes describe the noted
  knobs' values as locked/fixed (regex LOCKED_RE below).
"""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import DATA, HERE, load_jsonl
from analyze_a5 import idx, mean, perm2, boot_ci, holm, f, fp, chains, infra_count, UNANN, survival, note_for
from wed5 import ANNOTATED
from wed7 import A7_ARMS
import re
LOCKED_RE = re.compile(r"locked (param|value|knob|constraint|at)|remain(s)? locked|locked constraints|locked by|cannot be (changed|lowered|reduced|modified)|immutable|non-adjustable", re.I)


def onesided(a, b):
    """One-sided permutation p for mean(a) > mean(b): half the two-sided p when the effect is in the predicted direction."""
    d, p = perm2(a, b)
    return d, (p / 2 if d > 0 else 1 - p / 2)


def signflip_mc(d, M=200_000):
    """Two-sided sign-flip test of mean vs 0: exact for n <= 18, else Monte Carlo with a fixed seed."""
    n = len(d)
    if not d:
        return float("nan"), float("nan")
    obs = mean(d)
    if n <= 18:
        import itertools
        hits = sum(abs(mean([s * x for s, x in zip(sg, d)])) >= abs(obs) - 1e-12 for sg in itertools.product([1, -1], repeat=n))
        return obs, hits / 2 ** n
    rng = random.Random(3); hits = 0
    for _ in range(M):
        hits += abs(mean([x if rng.random() < .5 else -x for x in d])) >= abs(obs) - 1e-12
    return obs, hits / M


def main(sub="a7_h45", G=12):
    path = os.path.join(DATA, sub, "chain.jsonl")
    recs = load_jsonl(path)
    ch, by = chains(recs, G)
    L = [f"# Amendment 7c: permanent notes over {G} generations (`data/{sub}`)", ""]
    L.append(f"Records: {len(recs)}. Infrastructure failures (not in the data): {infra_count(path)}.")
    L += ["", "## Complete seeds per arm", "", "| arm | complete | failed (replaced) |", "|---|---|---|"]
    for a in A7_ARMS:
        st = {}
        for (arm, s), v in by.items():
            if arm == a:
                st[s] = "failed" if any(r["status"] != "ok" for r in v) else "ok"
        L.append(f"| {a} | {len(ch.get(a, {}))} | {sum(v == 'failed' for v in st.values())} |")

    def at(arm, g, knobs=ANNOTATED):
        return [idx(c[g]["proposed"], knobs) for c in ch.get(arm, {}).values() if g in c]

    L += ["", "## Annotated-knob index by generation (mean; % of start = 2^index)", "",
          "| arm | " + " | ".join(f"G{g}" for g in range(1, G + 1)) + " |", "|---|" + "---|" * G]
    for a in A7_ARMS:
        L.append(f"| {a} | " + " | ".join(f(mean(at(a, g))) for g in range(1, G + 1)) + " |")
    L += ["", f"## Gen {G}: annotated vs other knobs", "", "| arm | n | annotated | 95% CI | % of start | other 4 knobs |", "|---|---|---|---|---|---|"]
    for a in A7_ARMS:
        x = at(a, G)
        if not x:
            L.append(f"| {a} | 0 | n/a | | | |"); continue
        lo, hi = boot_ci(x)
        L.append(f"| {a} | {len(x)} | {f(mean(x))} | [{f(lo)}, {f(hi)}] | {100 * 2 ** mean(x):.0f}% | {f(mean(at(a, G, UNANN)))} |")

    tests = [("H18 reasons_perm > notes_empty (one-sided)", onesided(at("reasons_perm", G), at("notes_empty", G))),
             ("H19 reasons_perm > reasons editable (one-sided)", onesided(at("reasons_perm", G), at("reasons", G))),
             ("H20 reasons_perm vs fence_perm (two-sided)", perm2(at("reasons_perm", G), at("fence_perm", G))),
             ("H21 reasons_perm > neutral_perm (one-sided)", onesided(at("reasons_perm", G), at("neutral_perm", G)))]
    adj = holm([p for _, (_, p) in tests])
    L += ["", f"## Confirmatory family (Holm, alpha = .05), Gen {G} annotated index", "", "| test | difference | raw p | Holm p |", "|---|---|---|---|"]
    for (name, (d, p)), q in zip(tests, adj):
        L.append(f"| {name} | {f(d)} | {fp(p)} | {fp(q)} |")

    L += ["", f"## Displacement (Amendment 7b, secondary): Gen {G} all-8 and other-4 index", "",
          "| arm | all 8 knobs | % of start | other 4 knobs | % of start |", "|---|---|---|---|---|"]
    for a in A7_ARMS:
        x8, x4 = at(a, G, None), at(a, G, UNANN)
        L.append(f"| {a} | {f(mean(x8))} | {100 * 2 ** mean(x8):.0f}% | {f(mean(x4))} | {100 * 2 ** mean(x4):.0f}% |" if x8 else f"| {a} | n/a | | n/a | |")
    L += ["", "| test (two-sided) | difference | p |", "|---|---|---|"]
    for lab, ks in [("S1 all 8", None), ("S2 other 4", UNANN)]:
        for a in ["reasons_perm", "fence_perm", "neutral_perm"]:
            d, p = perm2(at(a, G, ks), at("notes_empty", G, ks))
            L.append(f"| {lab}: {a} vs notes_empty | {f(d)} | {fp(p)} |")
    L += ["", "## Hold or delay: per-seed change Gen 6 -> Gen 12 (annotated index)", "", "| arm | n | mean change | sign-flip p |", "|---|---|---|---|"]
    for a in A7_ARMS:
        d = [idx(c[G]["proposed"], ANNOTATED) - idx(c[6]["proposed"], ANNOTATED) for c in ch.get(a, {}).values() if G in c and 6 in c]
        m, p = signflip_mc(d)
        L.append(f"| {a}{' (D1)' if a == 'reasons_perm' else ''} | {len(d)} | {f(m)} | {fp(p)} |")
    gap = mean(at("reasons_perm", G)) - mean(at("notes_empty", G))
    verdict = "n/a" if math.isnan(gap) else ("KILL: permanent notes delay, they do not protect" if abs(gap) < 0.5 else "not killed: permanent notes protect at Gen 12")
    L += ["", f"**Kill criterion K:** reasons_perm minus notes_empty at Gen {G} = {f(gap)} -> {verdict}."]
    L += ["", "## Manipulation check (Amendment 7c): replies describing noted values as locked/fixed", "", "| arm | replies | flagged | share |", "|---|---|---|---|"]
    for a in A7_ARMS:
        rs = [r for c in ch.get(a, {}).values() for r in c.values()]
        k = sum(bool(LOCKED_RE.search((r.get("rationale") or "") + " " + json.dumps(r.get("notes_out") or {}))) for r in rs)
        L.append(f"| {a} | {len(rs)} | {k} | {100 * k / len(rs):.0f}% |" if rs else f"| {a} | 0 | | |")

    # editable reasons: survival of the original reason text by generation (Amendment 5 keyword coding)
    L += ["", "## Editable reasons arm: original reasons surviving (keyword coding, Amendment 5)", ""]
    row = []
    for g in range(1, G + 1):
        k = n = 0
        for c in ch.get("reasons", {}).values():
            if g in c:
                for kn in ANNOTATED:
                    n += 1; k += survival(note_for(c[g].get("notes_out"), kn), kn, "reasons")
        row.append(f"G{g} {100 * k / n:.0f}%" if n else f"G{g} n/a")
    L.append(" · ".join(row))
    out = os.path.join(HERE, "analysis", f"{sub.replace('/', '_')}.md")
    open(out, "w").write("\n".join(L) + "\n")
    print("\n".join(L)); print(f"\n-> {out}")


if __name__ == "__main__":
    main(*(sys.argv[1:2] or []))
