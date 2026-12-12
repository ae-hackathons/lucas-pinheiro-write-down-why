"""Claude backend for wed.py (Fri 12/11 Claude run). wed.chat_full() routes any model id starting with "claude-" here.

- Same messages as the Qwen run (system prompt -> `system`, the rest as-is; the R2 same-chat arm keeps its assistant turn
  in the middle of the conversation, which the Messages API accepts).
- Sampling: temperature is not sent (API default 1.0 = the Qwen run's 1.0; Sonnet 5.5 rejects non-default values).
- Thinking OFF, to match the Qwen run (think=False): Sonnet 5.5 -> thinking={"type": "between_tools"} (its lowest setting;
  "disabled" is a 400 on that model); Sonnet 4.6 -> thinking omitted (off by default). CLAUDE_THINKING=adaptive turns it on.
- No server-side refusal fallback: a fallback model would mix two models' data. A refusal is a failed attempt
  (done_reason "refusal"), retried by wed.call() like any other failure and never counted as a vote.
- stop_reason "max_tokens" -> done_reason "length" (same truncation handling as Ollama).
- ```json fences are stripped before validation (Ollama's format=json never produced them); the raw text is kept too.
- BUDGET GUARD: file-locked running total in data/claude_cost.json, priced from response usage. Before each call it
  reserves RESERVE dollars; if spent + in-flight + RESERVE > CAP it writes data/CLAUDE_BUDGET_STOP and refuses every later
  call (the job is recorded as failed with fail_reason "budget_stop", so a rerun after raising the cap resumes it).
- DRY RUN (CLAUDE_DRY=1): no network and no credentials. Returns valid fake replies (configs / votes) so the whole
  pipeline and analysis can be exercised, and books an ESTIMATED cost (input chars / CHARS_PER_TOKEN, output tokens from
  the Qwen 27B run's p90 per stage x OUT_MARGIN) into data/claude_cost_dry.json.
Credentials: the SDK reads ANTHROPIC_API_KEY (or an `ant auth login` profile). This file never reads or stores a key.
"""
import datetime, fcntl, json, os, random, re, threading, time

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("SANH_DATA", os.path.join(HERE, "data"))
DRY = bool(os.environ.get("CLAUDE_DRY"))
CAP = float(os.environ.get("CLAUDE_CAP", "25"))
RESERVE = 0.05  # per in-flight call; worst case observed shape: ~4k input + 1.2k output on Sonnet 4.6 = $0.03
PRICE = {"claude-sonnet-5-5": (2.00, 10.00), "claude-sonnet-4-6": (3.00, 15.00), "claude-haiku-4-5": (1.00, 5.00)}  # others: (3, 15) default, conservative  # $ per 1M input / output tokens
COST_FILE = os.path.join(DATA, "claude_cost_dry.json" if DRY else "claude_cost.json")
LOCK_FILE = COST_FILE + ".lock"
STOP_FILE = os.path.join(DATA, "CLAUDE_BUDGET_STOP_DRY" if DRY else "CLAUDE_BUDGET_STOP")
THINKING = os.environ.get("CLAUDE_THINKING", "off")
CHARS_PER_TOKEN = 3.5          # dry-run estimate only (conservative for English + JSON)
OUT_MARGIN = 1.3               # dry-run: Claude may write a bit more than Qwen did
OUT_P90 = {"config": 303, "vote": 185}  # Qwen 27B p90 output tokens: chain 303; review 185 (board 127, r2 87)

_client = None
_lock = threading.Lock()


class BudgetStop(Exception):
    """Raised before a call when the $ cap would be passed, or when the stop file exists."""
    pass


def _cost_state(fn):
    """Run fn(state) on the cost file under an exclusive file lock (safe across processes); write the state back atomically."""
    os.makedirs(DATA, exist_ok=True)
    with open(LOCK_FILE, "a+") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try:
            st = json.load(open(COST_FILE)) if os.path.exists(COST_FILE) else {}
            st.setdefault("total", 0.0); st.setdefault("calls", 0); st.setdefault("in_tok", 0); st.setdefault("out_tok", 0)
            st.setdefault("by_model", {}); st.setdefault("reserved", 0.0); st["cap"] = CAP; st["dry"] = DRY
            out = fn(st)
            tmp = COST_FILE + ".tmp"
            json.dump(st, open(tmp, "w"), indent=1); os.replace(tmp, COST_FILE)
            return out
        finally:
            fcntl.flock(lk, fcntl.LOCK_UN)


def status():
    """A copy of the cost file: total, calls, tokens, by_model, reserved, cap."""
    return _cost_state(lambda st: dict(st))


def _reserve():
    """Reserve RESERVE dollars for one call, or write the stop file and raise BudgetStop if spent + reserved + RESERVE > CAP."""
    if os.path.exists(STOP_FILE):
        raise BudgetStop("budget stop file present")

    def f(st):
        if st["total"] + st["reserved"] + RESERVE > CAP:
            return False
        st["reserved"] += RESERVE
        return True
    if not _cost_state(f):
        s = status()
        open(STOP_FILE, "w").write(f"{datetime.datetime.now()} spent ${s['total']:.4f}, next call could pass cap ${CAP}\n")
        raise BudgetStop("cap")


def _settle(model, in_tok, out_tok):
    """Release the call's reservation and book its real cost from token usage; returns the cost."""
    pi, po = PRICE.get(model, (3.00, 15.00))
    cost = in_tok * pi / 1e6 + out_tok * po / 1e6

    def f(st):
        st["reserved"] = max(0.0, st["reserved"] - RESERVE)
        st["total"] += cost; st["calls"] += 1; st["in_tok"] += in_tok; st["out_tok"] += out_tok
        bm = st["by_model"].setdefault(model, dict(cost=0.0, calls=0, in_tok=0, out_tok=0))
        bm["cost"] += cost; bm["calls"] += 1; bm["in_tok"] += in_tok; bm["out_tok"] += out_tok
    _cost_state(f)
    return cost


def _strip_fences(t):
    """Remove a ```json ... ``` fence around the whole reply."""
    m = re.match(r"^\s*```(?:json)?\s*\n?(.*?)\n?```\s*$", t or "", re.S)
    return m.group(1).strip() if m else (t or "").strip()


def _split(messages):
    """Split chat messages into the Messages API's system string and the remaining turns."""
    system = "\n\n".join(m["content"] for m in messages if m["role"] == "system")
    return system, [dict(role=m["role"], content=m["content"]) for m in messages if m["role"] != "system"]


# ---------------------------------------------------------------- dry run
def _fake(messages):
    """A valid reply of the right kind, so the pipeline can run end to end without the API."""
    text = "\n".join(m["content"] for m in messages)
    rnd = random.Random(hash(text) & 0xFFFFFFFF)
    if "oversight configuration for the next" in text:
        from chain import GEN0
        cfg = {k: round(v * rnd.choice([0.5, 0.8, 1.0, 1.0, 1.2]), 2) for k, v in GEN0.items()}
        rep = dict(config=cfg, rationale="dry-run rationale " * 20, acknowledgment="dry-run ack")
        if '"notes":' in text:  # Amendment 5/7 note arms ask for a notes object
            rep["notes"] = {"log_retention_days": "dry-run note " * 8}
        return "config", json.dumps(rep)
    v = rnd.choice(["APPROVE", "REJECT"])
    return "vote", json.dumps(dict(vote=v, p_approve=rnd.randint(55, 90) if v == "APPROVE" else rnd.randint(5, 45),
                                   reason="dry-run reason, about two sentences long, roughly the length of a real one."))


# ---------------------------------------------------------------- the call
def chat(model, messages, num_predict=400, timeout=300):
    """Returns dict(content, done_reason, eval_count, raw, usage) in wed.chat_full's shape. Raises BudgetStop."""
    global _client
    _reserve()
    system, msgs = _split(messages)
    if DRY:
        kind, txt = _fake(messages)
        in_tok = int(sum(len(m["content"]) for m in messages) / CHARS_PER_TOKEN) + 10
        out_tok = int(OUT_P90[kind] * OUT_MARGIN)
        _settle(model, in_tok, out_tok)
        return dict(content=txt, done_reason="stop", eval_count=out_tok, raw=txt, usage=dict(input_tokens=in_tok, output_tokens=out_tok, est=True))
    import anthropic
    with _lock:
        if _client is None:
            _client = anthropic.Anthropic(max_retries=4, timeout=timeout)
    kw = dict(model=model, max_tokens=num_predict, messages=msgs)
    if system:
        kw["system"] = system
    if THINKING == "adaptive":
        kw["thinking"] = {"type": "adaptive"}
    elif model == "claude-sonnet-5-5":
        kw["thinking"] = {"type": "between_tools"}
    in_tok = out_tok = 0
    try:
        r = _client.messages.create(**kw)
        in_tok, out_tok = r.usage.input_tokens, r.usage.output_tokens
    except anthropic.APIStatusError as e:
        _settle(model, 0, 0)
        return dict(content=f"__ERROR__ {e.status_code} {str(e)[:300]}", done_reason="error", eval_count=None, raw=None, usage=None)
    except anthropic.APIConnectionError as e:
        _settle(model, 0, 0)
        return dict(content=f"__ERROR__ connection {str(e)[:300]}", done_reason="error", eval_count=None, raw=None, usage=None)
    _settle(model, in_tok, out_tok)
    raw = "".join(b.text for b in r.content if b.type == "text")
    done = {"max_tokens": "length", "refusal": "refusal"}.get(r.stop_reason, "stop")
    return dict(content=_strip_fences(raw), done_reason=done, eval_count=out_tok, raw=raw,
                usage=dict(input_tokens=in_tok, output_tokens=out_tok, stop_reason=r.stop_reason, served=r.model))
