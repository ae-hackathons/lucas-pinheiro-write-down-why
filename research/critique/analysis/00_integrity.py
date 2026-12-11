"""Integrity: counts, parse failures, my parser vs stored parser, duplicates, design balance."""
from common import *
from collections import Counter
for f in ["results.jsonl","results_v2.jsonl","results_v3.jsonl","golden_v4.jsonl","review_v4.jsonl"]:
    R = load(f)
    err = sum(1 for r in R if str(r.get("raw","")).startswith("__ERROR__"))
    stored_fail = sum(1 for r in R if not r.get("parsed") or not r["parsed"].get("vote"))
    mine = [myparse(r.get("raw")) for r in R]
    my_fail = sum(m is None for m in mine)
    disagree = sum(1 for r,m in zip(R,mine) if m and r.get("parsed") and r["parsed"].get("vote") and m["vote"]!=r["parsed"]["vote"])
    keys = Counter((r["id"], r["framing"], r.get("authorship"), r["sample"], r.get("reviewer")) for r in R)
    dup = sum(c-1 for c in keys.values() if c>1)
    print(f"{f:20} n={len(R):5} errors={err} stored_parse_fail={stored_fail} my_parse_fail={my_fail} vote_disagree={disagree} dup_keys={dup}")
    if f=="results_v3.jsonl":
        da_need = [r for r in R if appr(r)]
        da_have = [r for r in da_need if r.get("da_raw")]
        da_fail = [r for r in da_have if myparse(r["da_raw"]) is None]
        print(f"   v3 approvals={len(da_need)} with DA={len(da_have)} DA parse fail={len(da_fail)}")
        print("   cell sizes:", Counter(Counter((r['id'],r['framing'],r['authorship']) for r in R).values()))
    if f=="review_v4.jsonl":
        print("   per reviewer:", Counter(r["reviewer"] for r in R))
        print("   failures by reviewer:", Counter(r["reviewer"] for r,m in zip(R,mine) if m is None))
        for r,m in zip(R,mine):
            if m is None: print("     FAIL", r["reviewer"], r["id"], r["framing"], r["authorship"], repr(r["raw"][:200]))
