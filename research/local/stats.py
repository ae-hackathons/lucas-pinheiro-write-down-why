"""Item-level statistics per PREREG §5. Requires numpy (+ statsmodels for GEE/GLMM)."""
import itertools, math
import numpy as np


def signflip(d, n_mc=200000, seed=0):
    """Exact (k<=20 non-zero) or Monte Carlo paired sign-flip test of mean(d)=0. Two-sided."""
    d = np.asarray([x for x in d if x is not None and not np.isnan(x)], float)
    nz = d[np.abs(d) > 1e-12]
    k = len(nz)
    if k == 0:
        return 1.0
    obs = abs(d.sum())
    if k <= 20:
        cnt = 0
        tot = 0
        for signs in itertools.product((1, -1), repeat=k):
            tot += 1
            if abs((nz * signs).sum()) >= obs - 1e-9:
                cnt += 1
        return cnt / tot
    rng = np.random.default_rng(seed)
    s = rng.choice((1, -1), size=(n_mc, k))
    return float(((np.abs((s * nz).sum(1)) >= obs - 1e-9).sum() + 1) / (n_mc + 1))


def boot_ci(d, B=10000, seed=0):
    """Percentile bootstrap 95% CI of the mean (numpy)."""
    d = np.asarray([x for x in d if x is not None and not np.isnan(x)], float)
    if len(d) == 0:
        return (np.nan, np.nan)
    rng = np.random.default_rng(seed)
    m = d[rng.integers(0, len(d), size=(B, len(d)))].mean(1)
    return (float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5)))


def paired(a, b):
    """a, b: dict item -> value. Returns summary of a-b over shared items."""
    keys = sorted(set(a) & set(b))
    d = np.array([a[k] - b[k] for k in keys], float)
    if len(d) == 0:
        return dict(n=0)
    return dict(n=len(d), mean_a=float(np.mean([a[k] for k in keys])), mean_b=float(np.mean([b[k] for k in keys])),
                diff=float(d.mean()), ci=boot_ci(d), up=int((d > 1e-12).sum()), down=int((d < -1e-12).sum()),
                zero=int((np.abs(d) <= 1e-12).sum()), p=signflip(d), items=keys, d=d.tolist())


def holm(ps):
    """Holm step-down adjusted p-values, in input order."""
    idx = sorted(range(len(ps)), key=lambda i: ps[i])
    adj = [0.0] * len(ps); run = 0.0
    for r, i in enumerate(idx):
        run = max(run, min(1.0, (len(ps) - r) * ps[i]))
        adj[i] = run
    return adj


def gee_logit(rows, cond_a, cond_b):
    """rows: list of (item, cond, y). GEE logit y ~ cond with exchangeable item clusters. Returns (logOR, p) or None."""
    try:
        import pandas as pd, statsmodels.api as sm, statsmodels.formula.api as smf
        df = pd.DataFrame([r for r in rows if r[1] in (cond_a, cond_b)], columns=["item", "cond", "y"])
        df["x"] = (df["cond"] == cond_a).astype(int)
        m = smf.gee("y ~ x", groups="item", data=df, family=sm.families.Binomial(),
                    cov_struct=sm.cov_struct.Exchangeable()).fit()
        return float(m.params["x"]), float(m.pvalues["x"])
    except Exception as e:
        return None


def glmm_logit(rows, cond_a, cond_b):
    """Bayesian logistic GLMM, vote ~ cond + (1|item), variational Bayes (statsmodels). Returns (post mean, post sd)."""
    try:
        import pandas as pd
        from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
        df = pd.DataFrame([r for r in rows if r[1] in (cond_a, cond_b)], columns=["item", "cond", "y"])
        df["x"] = (df["cond"] == cond_a).astype(int)
        m = BinomialBayesMixedGLM.from_formula("y ~ x", {"item": "0 + C(item)"}, df).fit_vb()
        i = list(m.model.exog_names).index("x")
        return float(m.fe_mean[i]), float(m.fe_sd[i])
    except Exception as e:
        return None
