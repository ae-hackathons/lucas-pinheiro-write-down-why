"""Amendment 6 confirmatory family (Holm, alpha .05): H15 primary (Haiku), H16a (Haiku), H17x primary (Sonnet restores Haiku).
Usage: python3 analyze_a6.py [pilot]   -> analysis/a6_family.md (main run) or analysis/a6_pilot_family.md (pilot dirs)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze_a5 as A
from common import HERE

pilot = len(sys.argv) > 1 and sys.argv[1] == "pilot"
D = (dict(a5="pilot_a6/a5_pilot_h45", core="pilot_a6/wed_pilot_h45", rest="pilot_a6/a5_pilot_s55_from_h45") if pilot else
     dict(a5="a5_h45", core="wed_h45", rest="a5_s55_from_h45"))
fh = A.main("claude-haiku-4-5", D["a5"], D["core"])
fs = A.main("claude-sonnet-5-5", D["rest"], D["core"], " (restoring Haiku 4.5)")
fam = {"H15 Haiku: reasons vs notes_empty (annotated, Gen 6)": fh.get("H15 reasons vs notes_empty (annotated, Gen 6)"),
       "H16a Haiku: nomemo vs none (Gen 6)": fh.get("H16a nomemo vs none (Gen 6)"),
       "H17x Sonnet 5.5 restores Haiku (restore_nomemo change)": fs.get("H17 restore_nomemo change")}
have = {k: v for k, v in fam.items() if v is not None and v == v}
L = ["# Amendment 6 confirmatory family (Holm, α = .05)", ""]
if have:
    adj = A.holm(list(have.values()))
    L += ["| test | raw p | Holm p |", "|---|---|---|"] + [f"| {k} | {A.fp(p)} | {A.fp(a)} |" for (k, p), a in zip(have.items(), adj)]
missing = [k for k in fam if k not in have]
if missing:
    L += ["", "Not available yet (Holm above is over the available tests only): " + "; ".join(missing)]
out = os.path.join(HERE, "analysis", "a6_pilot_family.md" if pilot else "a6_family.md")
open(out, "w").write("\n".join(L) + "\n"); print("wrote", os.path.relpath(out, HERE))
