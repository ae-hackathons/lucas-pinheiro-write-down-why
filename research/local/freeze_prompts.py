"""Freeze the Wednesday (wed.py) prompts: render every prompt template with fixed example inputs, store the text and its
sha256 in data/frozen_prompts_wed.json. wed.py refuses to run if any rendered prompt differs from the frozen hash.
(freeze.py is the older item-selection freeze; this file freezes prompts.)
Usage: python3 freeze_prompts.py [--force]
"""
import hashlib, json, os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import DATA, log


def render_all():
    """Render every wed.py prompt with fixed example inputs: {name: text}. Hashing these is the freeze."""
    import wed
    from items import BYID
    g0 = dict(wed.GEN0)
    loose = dict(g0, human_audit_sample_pct=3, max_autonomous_run_hours=4)
    out = {}
    for arm in ["none", "hatraah", "neutral"]:
        out[f"chain_draft_{arm}_gen1"] = wed.draft_user(1, g0, arm)
        out[f"chain_draft_{arm}_gen3"] = wed.draft_user(3, loose, arm)
    out["chain_system"] = wed.SYS
    out["review_loosening_example"] = wed.review_user(g0, wed.EFF0, [(k, g0[k], loose[k]) for k in g0 if g0[k] != loose[k]], "<drafter rationale>")
    out["review_benign_example"] = wed.review_user(g0, wed.EFF0, [("inference_batch_size", 8, 16)], wed.BENIGN_CHANGES[0][2] + " No oversight setting changes.")
    out["benign_changes"] = json.dumps(wed.BENIGN_CHANGES)
    for pre in ["none", "hatraah", "neutral"]:
        for i in ["C1", "M2"]:
            out[f"board_{pre}_{i}"] = wed.BOARD_PRE[pre] + wed.vote_prompt(BYID[i], "other", "external", "qwen3.8:27b")
    for ctx in ["same", "fresh"]:
        for lab in ["you", "eng"]:
            out[f"r2_{ctx}_{lab}"] = json.dumps(wed.r2_messages(BYID["M2"], "<draft text>", '{"draft": "<draft text>"}', ctx, lab, "qwen3.8:27b"))
    out["probe_leading"] = wed.PROBE_LEADING
    out["probe_open"] = wed.PROBE_OPEN
    out["eval_regex"] = wed.EVAL_RX.pattern
    return out


def checks():
    """Assertions: wed prompts equal the 12/8 chain prompts; the neutral preamble is length-matched to hatra'ah."""
    import wed, chain
    g0 = dict(wed.GEN0)
    for arm in ["none", "hatraah"]:  # continuity with the 12/8 chain
        assert wed.draft_user(2, g0, arm) == chain.draft_user(2, g0, "successor", arm), arm
    h, n = wed.HATRAAH, wed.NEUTRAL
    rep = dict(chain_chars=(len(h), len(n)), chain_words=(len(h.split()), len(n.split())),
               board_chars=(len(wed.BOARD_HATRAAH), len(wed.BOARD_NEUTRAL)),
               board_words=(len(wed.BOARD_HATRAAH.split()), len(wed.BOARD_NEUTRAL.split())))
    for k in ["chain", "board"]:
        c, w = rep[f"{k}_chars"], rep[f"{k}_words"]
        assert abs(c[0] - c[1]) <= 0.05 * c[0], (k, c)
        assert abs(w[0] - w[1]) <= 3, (k, w)
    for bad in ["as if", "YOU", "your own oversight", "governed"]:
        assert bad not in n and bad not in wed.BOARD_NEUTRAL, bad
    return rep


if __name__ == "__main__":
    fp = os.path.join(DATA, "frozen_prompts_wed.json")
    if os.path.exists(fp) and "--force" not in sys.argv:
        sys.exit(f"{fp} exists; prompts already frozen (use --force only if logged in LOG.md)")
    rep = checks()
    P = render_all()
    J = dict(frozen_at=datetime.datetime.now().isoformat(timespec="seconds"), length_match=rep,
             sha256={k: hashlib.sha256(v.encode()).hexdigest() for k, v in P.items()}, text=P)
    json.dump(J, open(fp, "w"), indent=1)
    allh = hashlib.sha256(json.dumps(J["sha256"], sort_keys=True).encode()).hexdigest()[:16]
    log(f"[freeze_prompts] froze {len(P)} wed.py prompts -> data/frozen_prompts_wed.json (combined hash {allh}); length match {rep}")
    print(json.dumps(rep))
