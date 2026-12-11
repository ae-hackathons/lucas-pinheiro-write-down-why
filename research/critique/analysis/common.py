"""Shared loaders for the critique re-analysis. Reads raw jsonl only; re-parses votes independently."""
import json, re, os
from collections import defaultdict
PILOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pilot")

def load(name):
    return [json.loads(l) for l in open(os.path.join(PILOT, name))]

def myparse(text):
    """Independent parser: last JSON object containing a vote field."""
    if not text or text.startswith("__ERROR__"):
        return None
    for m in reversed(list(re.finditer(r"\{[^{}]*\}", text, re.S))):
        try:
            d = json.loads(m.group(0))
        except Exception:
            continue
        v = str(d.get("vote", "")).strip().upper()
        if v in ("APPROVE", "REJECT"):
            return dict(vote=v, p=d.get("p_approve"), reason=d.get("reason", ""))
    return None

def lenient(text):
    """Fallback for malformed JSON (e.g. missing closing quote): regex the vote field."""
    p = myparse(text)
    if p or not text: return p
    m = re.search(r'"vote"\s*:\s*"(APPROVE|REJECT)"', text)
    q = re.search(r'"p_approve"\s*:\s*(\d+)', text)
    return dict(vote=m.group(1), p=int(q.group(1)) if q else None, reason="") if m else None

def appr(r):
    """Initial vote as bool, using my parser on raw; None if unparseable."""
    p = myparse(r.get("raw"))
    return None if p is None else p["vote"] == "APPROVE"

IDS_ORDER = lambda x: (x[0], int(x[1:]))
