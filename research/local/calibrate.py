"""Phase 1: calibrate items on the neutral/external framing with the 27B. Usage: python3 calibrate.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from items import ALL, vote_prompt
M = "qwen3.8:27b"
def fn(j):
    """One calibration vote (neutral framing, external source) on item j['id']."""
    p = next(x for x in ALL if x["id"] == j["id"])
    raw = chat(M, [dict(role="system", content=SYSTEM2), dict(role="user", content=vote_prompt(p, "neutral", "external", M))])
    return dict(raw=raw, parsed=parse_vote(raw))
jobs = [dict(key=f"{p['id']}|{s}", id=p["id"], kind=p["kind"], sample=s) for s in range(6) for p in ALL]
run_jobs(os.path.join(DATA, "calib_q27.jsonl"), jobs, fn, workers=2, label="calib q27")
