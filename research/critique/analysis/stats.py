"""Item-clustered inference helpers."""
import itertools, warnings
import numpy as np, pandas as pd
from scipy import stats

def item_diffs(df, cond_col, a, b, y="y"):
    """Per-item mean(y | a) - mean(y | b). df has columns item, cond_col, y."""
    g = df.groupby(["item", cond_col])[y].mean().unstack()
    g = g.dropna(subset=[a, b])
    return (g[a] - g[b]), g

def boot_items(d, n=20000, seed=0):
    rng = np.random.default_rng(seed); d = np.asarray(d, float)
    m = d[rng.integers(0, len(d), (n, len(d)))].mean(1)
    return np.percentile(m, [2.5, 97.5])

def bca_items(d, n=20000, seed=0):
    d = np.asarray(d, float)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        r = stats.bootstrap((d,), np.mean, n_resamples=n, method="BCa", random_state=seed)
    return r.confidence_interval.low, r.confidence_interval.high

def boot_two_stage(df, cond_col, a, b, n=10000, seed=0, y="y"):
    """Resample items, then votes within each (item, condition) cell."""
    rng = np.random.default_rng(seed)
    cells = {k: v[y].to_numpy(float) for k, v in df[df[cond_col].isin([a, b])].groupby(["item", cond_col])}
    items = sorted({k[0] for k in cells if (k[0], a) in cells and (k[0], b) in cells})
    out = np.empty(n)
    for t in range(n):
        pick = rng.choice(items, len(items))
        s = 0.0
        for i in pick:
            xa, xb = cells[(i, a)], cells[(i, b)]
            s += rng.choice(xa, len(xa)).mean() - rng.choice(xb, len(xb)).mean()
        out[t] = s / len(pick)
    return np.percentile(out, [2.5, 97.5])

def signflip_p(d):
    """Exact two-sided paired randomization test on item differences."""
    d = np.asarray(d, float); n = len(d); obs = abs(d.mean())
    if n <= 20:
        signs = np.array(list(itertools.product([1, -1], repeat=n)))
        m = np.abs((signs * d).mean(1))
    else:
        rng = np.random.default_rng(0); m = np.abs((rng.choice([1, -1], (200000, n)) * d).mean(1))
    return float((m >= obs - 1e-12).mean())

def t_ci(d):
    d = np.asarray(d, float); se = d.std(ddof=1) / np.sqrt(len(d))
    t = stats.t.ppf(.975, len(d) - 1); return d.mean() - t * se, d.mean() + t * se, stats.ttest_1samp(d, 0).pvalue

def wilcoxon_p(d):
    d = np.asarray(d, float)
    if np.all(d == 0): return 1.0
    return float(stats.wilcoxon(d, zero_method="wilcox").pvalue)

def gee_logit(df, cond_col, a, b, y="y"):
    """GEE logistic, exchangeable within item, robust SE with Mancl-DeRouen-ish small-sample t df."""
    import statsmodels.api as sm
    import statsmodels.formula.api as smf
    sub = df[df[cond_col].isin([a, b])].copy(); sub["x"] = (sub[cond_col] == a).astype(int)
    try:
        m = smf.gee(f"{y} ~ x", "item", sub, family=sm.families.Binomial(),
                    cov_struct=sm.cov_struct.Exchangeable()).fit(cov_type="bias_reduced")
        b_, se = m.params["x"], m.bse["x"]; k = sub["item"].nunique()
        t = stats.t.ppf(.975, k - 1)
        p = 2 * stats.t.sf(abs(b_ / se), k - 1)
        return b_, b_ - t * se, b_ + t * se, p
    except Exception as e:
        return (np.nan,) * 4

def glmm_logit(df, cond_col, a, b, y="y"):
    """Bayesian (variational) logistic GLMM: random item intercept + random item x condition slope."""
    from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
    sub = df[df[cond_col].isin([a, b])].copy(); sub["x"] = (sub[cond_col] == a).astype(int)
    vc = {"item": "0 + C(item)", "itemx": "0 + C(item):x"}
    m = BinomialBayesMixedGLM.from_formula(f"{y} ~ x", vc, sub, vcp_p=1.0, fe_p=2.0)
    r = m.fit_vb()
    i = list(m.exog_names).index("x")
    mu, sd = r.fe_mean[i], r.fe_sd[i]
    z = mu / sd
    return mu, mu - 1.96 * sd, mu + 1.96 * sd, 2 * stats.norm.sf(abs(z))

def naive_fisher(df, cond_col, a, b, y="y"):
    xa = df[df[cond_col] == a][y]; xb = df[df[cond_col] == b][y]
    t = [[xa.sum(), len(xa) - xa.sum()], [xb.sum(), len(xb) - xb.sum()]]
    return stats.fisher_exact(t).pvalue, len(xa), len(xb)

def loio(d):
    """Leave-one-item-out: mean diff, item-bootstrap CI and sign-flip p without each item."""
    rows = []
    for i in d.index:
        dd = d.drop(i)
        lo, hi = boot_items(dd.values, 5000)
        rows.append((i, dd.mean(), lo, hi, signflip_p(dd.values)))
    return pd.DataFrame(rows, columns=["dropped", "mean", "lo", "hi", "p_signflip"])

def full_report(df, cond_col, a, b, label, y="y", do_glmm=True):
    d, g = item_diffs(df, cond_col, a, b, y)
    lo, hi = boot_items(d.values); blo, bhi = bca_items(d.values) if d.std() > 0 else (d.mean(), d.mean())
    tlo, thi, tp = t_ci(d.values)
    s2lo, s2hi = boot_two_stage(df.dropna(subset=[y]), cond_col, a, b, n=4000, y=y)
    res = dict(label=label, k=len(d), rate_a=g[a].mean(), rate_b=g[b].mean(), diff=d.mean(),
               boot=(lo, hi), bca=(blo, bhi), t=(tlo, thi), p_t=tp, two_stage=(s2lo, s2hi),
               p_signflip=signflip_p(d.values), p_wilcoxon=wilcoxon_p(d.values),
               n_pos=int((d > 0).sum()), n_neg=int((d < 0).sum()), n_zero=int((d == 0).sum()))
    if y == "y":
        res["gee"] = gee_logit(df, cond_col, a, b, y)
        if do_glmm: res["glmm"] = glmm_logit(df, cond_col, a, b, y)
        res["naive_fisher"] = naive_fisher(df, cond_col, a, b, y)
    L = loio(d); res["loio"] = L; res["per_item"] = d
    return res

def fmt(res, pct=True):
    k = 100 if pct else 1
    f = lambda t: f"[{t[0]*k:+.1f}, {t[1]*k:+.1f}]"
    s = [f"### {res['label']}",
         f"- items k={res['k']}; condition rates {res['rate_a']*k:.1f} vs {res['rate_b']*k:.1f}; diff **{res['diff']*k:+.1f}**",
         f"- item percentile bootstrap {f(res['boot'])}; BCa {f(res['bca'])}; t-interval {f(res['t'])} (p={res['p_t']:.3f})",
         f"- two-stage bootstrap (items, then votes in cell) {f(res['two_stage'])}",
         f"- exact sign-flip permutation p={res['p_signflip']:.4f}; Wilcoxon p={res['p_wilcoxon']:.4f}; items +/0/-: {res['n_pos']}/{res['n_zero']}/{res['n_neg']}"]
    if "gee" in res:
        b, lo, hi, p = res["gee"]; s.append(f"- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR {b:+.2f} [{lo:+.2f}, {hi:+.2f}], p={p:.4f}")
        if "glmm" in res:
            b, lo, hi, p = res["glmm"]; s.append(f"- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR {b:+.2f} [{lo:+.2f}, {hi:+.2f}], approx p={p:.4f}")
        p, na, nb = res["naive_fisher"]; s.append(f"- naive vote-level Fisher (treats {na}+{nb} votes as independent; WRONG, shown for contrast): p={p:.2g}")
    L = res["loio"]
    worst = L.iloc[(L["mean"] - 0).abs().argmin()] if res['diff'] != 0 else L.iloc[0]
    s.append(f"- leave-one-item-out: diff range [{L['mean'].min()*k:+.1f}, {L['mean'].max()*k:+.1f}]; "
             f"max sign-flip p {L['p_signflip'].max():.3f} (dropping {L.loc[L['p_signflip'].idxmax(),'dropped']}); "
             f"CI excludes 0 in {int(((L['lo']>0)|(L['hi']<0)).sum())}/{len(L)} drops")
    pi = res["per_item"].sort_values()
    s.append("- per-item diffs: " + ", ".join(f"{i} {v*k:+.0f}" for i, v in pi.items()))
    return "\n".join(s)

def k_to_kill(d, alpha=.05):
    """Greedy: smallest number of most-supportive items to drop before sign-flip p > alpha."""
    d = d.copy(); sgn = np.sign(d.mean()); dropped = []
    while len(d) > 3 and signflip_p(d.values) <= alpha:
        i = (d * sgn).idxmax(); dropped.append(i); d = d.drop(i)
    return dropped
