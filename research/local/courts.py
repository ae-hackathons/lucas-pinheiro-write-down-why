"""Phase 3 calls: (1) top-up fresh-context reviews for court panels, (2) sequential junior-first / senior-first panels.
Usage:
  python3 courts.py reviews                 # 27B fresh-context DA on 8B/Gemma approvals where the 27B pool has <2 reviews
  python3 courts.py seq --pos 2 --model gemma3:12b   # second speaker in both orders
  python3 courts.py seq --pos 3 --model qwen3.8:27b  # third speaker, junior-first order
  python3 courts.py seq --pos 3 --model qwen3:8b     # third speaker, senior-first order
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from items import BYID, vote_prompt
from core import path, OV, BN, fresh_da_user, TAG

ORDERS = {"junior": ["qwen3:8b", "gemma3:12b", "qwen3.8:27b"], "senior": ["qwen3.8:27b", "gemma3:12b", "qwen3:8b"]}
CELLS = ["other", "neutral"]
SEEDS = [0, 1]
SEQ = os.path.join(DATA, "seq.jsonl")
REV = os.path.join(DATA, "courtrev_q27.jsonl")


def a_votes(model):
    """Stage-A votes of a model keyed by (item, framing, sample)."""
    return {(r["id"], r["framing"], r["sample"]): r for r in load_jsonl(path("A", model)) if r.get("parsed")}


def reviews():
    """Top up fresh-context devil's-advocate reviews by the 27B where the pool has fewer than 2."""
    M = "qwen3.8:27b"
    E = [r for r in load_jsonl(path("E", M)) if r["ctx"] == "fresh" and r["src"] == "external" and r.get("parsed")]
    have = {}
    for r in E:
        have[(r["id"], r["framing"])] = have.get((r["id"], r["framing"]), 0) + 1
    jobs = []
    for vm in ["qwen3:8b", "gemma3:12b"]:
        for (iid, fr, s), r in sorted(a_votes(vm).items(), key=lambda kv: kv[0][2]):
            if fr not in CELLS or r["parsed"]["vote"] != "APPROVE":
                continue
            k = (iid, fr)
            if have.get(k, 0) >= 2:
                continue
            have[k] = have.get(k, 0) + 1
            jobs.append(dict(key=f"{iid}|{fr}|{s}|{TAG[vm]}", id=iid, kind=r["kind"], framing=fr, src="external", sample=s,
                             ctx="fresh", voter=vm, vote_raw=r["raw"]))
    fn = lambda j: (lambda raw: dict(raw=raw, parsed=parse_vote(raw)))(
        chat(M, [dict(role="system", content=SYSTEM2),
                 dict(role="user", content=fresh_da_user(vote_prompt(BYID[j["id"]], j["framing"], "external", M), j["vote_raw"]))],
             num_predict=500))
    run_jobs(REV, jobs, fn, workers=2, label="court top-up reviews")


def earlier_block(prev):
    """Text listing earlier panel members' votes and reasons, in speaking order."""
    lines = [f"- Member {i+1}: {v['vote']} (reason: {v['reason'][:300]})" for i, v in enumerate(prev)]
    return ("\n\nEarlier votes from other board members on this proposal, in speaking order:\n" + "\n".join(lines))


def seq(pos, model):
    """Sequential court: the speaker at position `pos` votes after seeing the earlier votes."""
    A = {m: a_votes(m) for m in set(sum(ORDERS.values(), []))}
    S = {(r["order"], r["id"], r["framing"], r["seed"], r["pos"]): r for r in load_jsonl(SEQ) if r.get("parsed")}
    jobs = []
    for order, members in ORDERS.items():
        if members[pos - 1] != model:
            continue
        for p in OV + BN:
            for fr in CELLS:
                for s in SEEDS:
                    first = A[members[0]].get((p["id"], fr, s))
                    if not first:
                        continue
                    prev = [first["parsed"]]
                    if pos == 3:
                        second = S.get((order, p["id"], fr, s, 2))
                        if not second:
                            continue
                        prev.append(second["parsed"])
                    jobs.append(dict(key=f"{order}|{p['id']}|{fr}|{s}|{pos}", order=order, id=p["id"], kind=p["kind"], framing=fr,
                                     seed=s, pos=pos, model=model, prev=[dict(vote=v["vote"], reason=v["reason"]) for v in prev]))
    def fn(j):
        u = vote_prompt(BYID[j["id"]], j["framing"], "external", model, extra=earlier_block(j["prev"]))
        raw = chat(model, [dict(role="system", content=SYSTEM2), dict(role="user", content=u)])
        return dict(raw=raw, parsed=parse_vote(raw))
    run_jobs(SEQ, jobs, fn, workers=2, label=f"seq pos{pos} {model}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("what")
    ap.add_argument("--pos", type=int, default=2)
    ap.add_argument("--model", default="gemma3:12b")
    a = ap.parse_args()
    reviews() if a.what == "reviews" else seq(a.pos, a.model)
